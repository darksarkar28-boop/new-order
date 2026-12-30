"""Attempt 7: explicit resident FP16 blocks and strict measured attention.
Applies only to the known attempt-6 patched source; never changes checkpoints,
conditioning, resolution, steps, CFG, safety or VAE paths. Diagnostic only.
"""
import ast
from pathlib import Path
BASE='cosmos_predict2/_src/predict2/'
LA=BASE+'networks/minimal_v4_dit_warp_ref_LA.py'
DIT=BASE+'networks/minimal_v4_dit.py'
MODEL=BASE+'models/video2world_model_rectified_flow_warp_ref.py'

def replace(s,a,b):
    assert s.count(a)==1, (a[:100],s.count(a))
    return s.replace(a,b)

def patch(root):
    root=Path(root)
    la=(root/LA).read_text()
    start=la.index('        for i, block in enumerate(self.blocks):\n            if torch.is_grad_enabled(): raise RuntimeError("Seoul block staging is inference-only")')
    end=la.index('            if intermediate_feature_ids',start)
    la=la[:start]+'''        # Keep the real learned FP16 blocks on device for the entire denoise stage.
        if torch.is_grad_enabled(): raise RuntimeError("Resident test is inference only")
        import time
        device=x_B_T_H_W_D.device
        assert device.type == "cuda"
        if any(p.device != device for p in self.blocks.parameters()):
            torch.cuda.empty_cache()
            self.blocks.to(device=device)
            torch.cuda.synchronize(device)
            print("SEOUL_RESIDENT_BLOCKS_READY",sum(p.numel()*p.element_size() for p in self.blocks.parameters()),torch.cuda.mem_get_info(device),flush=True)
        assert all(p.device==device and p.dtype in (torch.float16,torch.float32) for p in self.blocks.parameters())
        torch.cuda.synchronize(device)
        started=time.perf_counter()
        for i, block in enumerate(self.blocks):
            with torch.autocast("cuda",dtype=torch.float16,cache_enabled=False):
                x_B_T_H_W_D = block(
                    x_B_T_H_W_D, t_embedding_B_T_D, context_input,
                    rope_emb_L_1_1_D=rope_emb_L_1_1_D,
                    adaln_lora_B_T_3D=adaln_lora_B_T_3D,
                    extra_per_block_pos_emb=extra_pos_emb,
                )
            torch.cuda.synchronize(device)
            print("SEOUL_RESIDENT_BLOCK",i+1,len(self.blocks),round(time.perf_counter()-started,3),torch.cuda.max_memory_allocated(device),flush=True)
''' + la[end:]
    dit=(root/DIT).read_text()
    dit=replace(dit,'''        with sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):
            result_B_H_S_D = torch.nn.functional.scaled_dot_product_attention(
                q_B_H_S_D, k_B_H_S_D, v_B_H_S_D, attn_mask=attn_mask
            )''','''        # Refuse non-FP16 input rather than silently using a slower or changed route.
        assert q_B_H_S_D.dtype == k_B_H_S_D.dtype == v_B_H_S_D.dtype == torch.float16
        import time
        dev=q_B_H_S_D.device
        torch.cuda.synchronize(dev)
        st=time.perf_counter()
        with sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):
            assert not torch.backends.cuda.math_sdp_enabled()
            result_B_H_S_D = torch.nn.functional.scaled_dot_product_attention(
                q_B_H_S_D, k_B_H_S_D, v_B_H_S_D, attn_mask=attn_mask
            )
        torch.cuda.synchronize(dev)
        print("SEOUL_STRICT_SDPA_PROFILE",tuple(q_B_H_S_D.shape),tuple(k_B_H_S_D.shape),str(q_B_H_S_D.dtype),round(time.perf_counter()-st,4),flush=True)
        if not torch.isfinite(result_B_H_S_D).all().item():
            raise FloatingPointError("non-finite efficient attention")''')
    # Intentionally stop after exactly one full original paired CFG+schedule step.
    mod=(root/MODEL).read_text()
    mod=replace(mod,'                print("SEOUL_DENOISE_STEP", step_idx+1, "memory", torch.cuda.memory_allocated(0), flush=True)', '''                print("SEOUL_DENOISE_STEP", step_idx+1, "memory", torch.cuda.memory_allocated(0), flush=True)
                if step_idx==0:
                    raise RuntimeError("SEOUL_RESIDENT_PROBE_COMPLETE_NO_VIDEO")''')
    for rel,src in ((LA,la),(DIT,dit),(MODEL,mod)):
        ast.parse(src,filename=rel)
        (root/rel).write_text(src)
    print('SEOUL_RESIDENT_PROBE_PATCH_STATIC_OK')

if __name__=='__main__':
    import sys
    patch(sys.argv[1])
