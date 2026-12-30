"""Exact storage/microbatch adaptation for T4 native DiT inference."""
import ast
from pathlib import Path
BASE='cosmos_predict2/_src/predict2/networks/'
PRIM=BASE+'turing_primitives.py'
DIT=BASE+'minimal_v4_dit.py'
BLOCK=BASE+'minimal_v4_dit_warp_ref.py'
LA=BASE+'minimal_v4_dit_warp_ref_LA.py'
SCRIPT='scripts/inference_ar.py'

def rep(s,a,b,n=1):
    assert s.count(a)==n,(a,s.count(a),n)
    return s.replace(a,b)

ROPE='''
def seoul_rope_inplace(t, freqs, tensor_format="sbhd", fused=False, chunk=512):
    """Same FP32 rotary math, cast once into original unique Q/K storage."""
    if torch.is_grad_enabled():
        raise RuntimeError("Seoul in-place rotary is inference-only")
    if tensor_format not in ("sbhd","bshd"): raise ValueError(tensor_format)
    z=t.transpose(0,1) if tensor_format == "bshd" else t
    if z.ndim!=4 or freqs.ndim!=4 or freqs.shape[0]!=z.shape[0] or freqs.shape[1:3]!=(1,1):
        raise ValueError((z.shape,freqs.shape))
    d=freqs.shape[-1]
    if d%2 or not 0<d<=z.shape[-1]: raise ValueError(d)
    for start in range(0,z.shape[0],chunk):
        end=min(start+chunk,z.shape[0])
        f=freqs[start:end].to(z.device,torch.float32)
        a=z[start:end,...,:d].float()
        left,right=a.chunk(2,dim=-1)
        r=(a*f.cos()+torch.cat((-right,left),dim=-1)*f.sin()).to(z.dtype)
        z[start:end,...,:d].copy_(r)
    return t
'''

def patch_primitive(s):
    s += '\n'+ROPE
    ast.parse(s)
    return s

def patch_dit(s):
    s=rep(s,'import TorchRMSNorm, apply_rotary_pos_emb','import TorchRMSNorm, apply_rotary_pos_emb, seoul_rope_inplace')
    s=rep(s,'''                if self.use_wan_fp32_strategy:  # wan will force q and k to fp32 before rotary pos emb
                    q = q.to(torch.float32)
                    k = k.to(torch.float32)
''','''                # The rotary microkernel computes each block in FP32 and casts into
                # Q/K's original storage, equivalent to the upstream full upcast.
                if torch.is_grad_enabled():
                    raise RuntimeError("Seoul memory candidate is inference-only")
''')
    for a,b in [('q_flat','rope_flat'),('k_flat','rope_flat'),('q','rope_emb'),('k','rope_emb')]:
        s=rep(s,f'{a} = apply_rotary_pos_emb({a}, {b}, tensor_format=self.qkv_format, fused=True)',f'{a} = seoul_rope_inplace({a}, {b}, tensor_format=self.qkv_format, fused=True)')
    s=rep(s,'''    def forward(self, x: torch.Tensor):
        x = self.layer1(x)

        x = self.activation(x)
        x = self.layer2(x)
        return x
''','''    def forward(self, x: torch.Tensor):
        # Identical independent per-token MLP; no full-sequence hidden activation.
        if torch.is_grad_enabled() or x.numel()//x.shape[-1] <= 1024:
            return self.layer2(self.activation(self.layer1(x)))
        flat=x.reshape(-1,x.shape[-1])
        out=None
        for i in range(0,flat.shape[0],1024):
            v=self.layer2(self.activation(self.layer1(flat[i:i+1024])))
            if out is None: out=torch.empty((flat.shape[0],v.shape[-1]),dtype=v.dtype,device=v.device)
            out[i:i+1024].copy_(v)
        return out.reshape(*x.shape[:-1],out.shape[-1])
''')
    ast.parse(s)
    return s

def patch_block(s):
    # These tensors have no remaining consumers once the residual is computed.
    s=rep(s,'        x_B_T_H_W_D = x_B_T_H_W_D + gate_self_attn_B_T_1_1_D * result_B_T_H_W_D\n',
        '        x_B_T_H_W_D = x_B_T_H_W_D + gate_self_attn_B_T_1_1_D * result_B_T_H_W_D\n        del normalized_x_B_T_H_W_D, tokens_B_L_D, attn_output_B_L_D, result_B_T_H_W_D\n')
    s=rep(s,'        x_B_T_H_W_D = x_B_T_H_W_D + gate_cross_attn_B_T_1_1_D * result_B_T_H_W_D\n',
        '        x_B_T_H_W_D = x_B_T_H_W_D + gate_cross_attn_B_T_1_1_D * result_B_T_H_W_D\n        del normalized_x_B_T_H_W_D, result_B_T_H_W_D\n')
    ast.parse(s)
    return s

def patch_la(s):
    old='''        for i, block in enumerate(self.blocks):
            x_B_T_H_W_D = block(
                x_B_T_H_W_D,
                t_embedding_B_T_D,
                context_input,
                rope_emb_L_1_1_D=rope_emb_L_1_1_D,
                adaln_lora_B_T_3D=adaln_lora_B_T_3D,
                extra_per_block_pos_emb=extra_pos_emb,
            )
'''
    new='''        for i, block in enumerate(self.blocks):
            if torch.is_grad_enabled(): raise RuntimeError("Seoul block staging is inference-only")
            device=x_B_T_H_W_D.device
            assert device.type == "cuda"
            block.to(device)
            try:
                with torch.autocast("cuda",dtype=torch.float16,cache_enabled=False):
                    x_B_T_H_W_D = block(
                        x_B_T_H_W_D,
                        t_embedding_B_T_D,
                        context_input,
                        rope_emb_L_1_1_D=rope_emb_L_1_1_D,
                        adaln_lora_B_T_3D=adaln_lora_B_T_3D,
                        extra_per_block_pos_emb=extra_pos_emb,
                    )
            finally:
                # Original exact parameters kept on host between block invocations.
                block.to("cpu")
            if i==0 or (i+1)%7==0:
                print("SEOUL_DIT_BLOCK_PROGRESS",i+1,len(self.blocks),torch.cuda.memory_allocated(device),flush=True)
'''
    s=rep(s,old,new)
    ast.parse(s)
    return s

def patch_script(s):
    s=rep(s,'    model.eval()\n','''    model.eval()
    assert len(model.net.blocks)==28
    assert all(p.dtype in (torch.float16,torch.float32) for block in model.net.blocks for p in block.parameters()), "unexpected DiT parameter dtype"
    for block in model.net.blocks: block.to("cpu")
    torch.cuda.empty_cache()
    print("SEOUL_DIT_BLOCK_HOST_STAGING_READY",len(model.net.blocks),flush=True)
''')
    ast.parse(s)
    return s

def patch(root):
    for rel,fn in ((PRIM,patch_primitive),(DIT,patch_dit),(BLOCK,patch_block),(LA,patch_la),(SCRIPT,patch_script)):
        p=Path(root)/rel;p.write_text(fn(p.read_text()))

def parity(root):
    import importlib.util,torch,torch.nn as nn
    p=Path(root)/PRIM
    spec=importlib.util.spec_from_file_location('real_prim',p)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    torch.manual_seed(42)
    with torch.no_grad(),torch.autocast('cuda',dtype=torch.float16):
        for dtype in (torch.float16,torch.float32):
            for fmt in ('sbhd','bshd'):
                z=torch.randn(1027,2,4,128,device='cuda:0',dtype=dtype)
                if fmt=='bshd': z=z.transpose(0,1).contiguous()
                f=torch.randn(1027,1,1,96,device='cuda:0')
                ref=m.apply_rotary_pos_emb(z.float(),f,tensor_format=fmt).to(dtype)
                dst=z.clone();got=m.seoul_rope_inplace(dst,f,tensor_format=fmt)
                assert got.data_ptr()==dst.data_ptr()
                torch.testing.assert_close(got,ref,rtol=0,atol=0)
                print('SEOUL_DIT_ROPE_PARITY_OK',fmt,str(dtype),float((got-ref).abs().max()),flush=True)
        tree=ast.parse((Path(root)/DIT).read_text())
        cls=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=='GPT2FeedForward')
        import math
        ns={'torch':torch,'nn':nn,'math':math}
        exec(compile(ast.Module(body=[cls],type_ignores=[]),'<pinned-feedforward>','exec'),ns)
        ff=ns['GPT2FeedForward'](128,512).eval().to('cuda:0',dtype=torch.float16)
        x=torch.randn(1,2057,128,device='cuda:0',dtype=torch.float16)
        ref=ff.layer2(ff.activation(ff.layer1(x)))
        got=ff(x)
        torch.testing.assert_close(got,ref,rtol=2e-3,atol=2e-3)
        before={k:v.detach().cpu().clone() for k,v in ff.state_dict().items()}
        ff.cpu().to('cuda:0')
        for k,v in ff.state_dict().items(): torch.testing.assert_close(v.cpu(),before[k],rtol=0,atol=0)
        torch.testing.assert_close(ff(x),got,rtol=0,atol=0)
        print('SEOUL_DIT_MLP_AND_WEIGHT_STAGING_PARITY_OK',float((got-ref).abs().max()),flush=True)
if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('root');ap.add_argument('--patch',action='store_true');ap.add_argument('--parity',action='store_true')
    a=ap.parse_args()
    if a.patch: patch(a.root)
    if a.parity: parity(a.root)
