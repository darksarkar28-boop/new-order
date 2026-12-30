"""Small CPU real-weight operator parity probe; no model inference or video.

Run after the SHA-verified checkpoint gate, using the same .pt. Both paths use
FP32-promoted actual checkpoint weights (not a TPU BF16 speed test). Inputs are
deterministic synthetic tensors, including raymaps, not benchmark camera poses.
"""
import argparse, hashlib, json
from pathlib import Path
import numpy as np
import torch
import torch.nn.functional as F
from extension_bridge import *

def verify(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(8<<20),b''):h.update(b)
    assert h.hexdigest()=='35eba105d762868fa13c3709cf8aea3d4458dafb16203ce976b52082d134ed1f'
def main():
    p=argparse.ArgumentParser();p.add_argument('--checkpoint',type=Path,required=True);p.add_argument('--ledger',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    assert not torch.cuda.is_available(),'CPU-only probe'
    verify(a.checkpoint)
    ledger=json.loads(a.ledger.read_text()); assert ledger['sha256']=='35eba105d762868fa13c3709cf8aea3d4458dafb16203ce976b52082d134ed1f'
    extension=extension_shape_ledger(ledger['entries'])
    obj=torch.load(a.checkpoint,weights_only=True,map_location='cpu',mmap=True)
    pt={k:obj[k].float().contiguous() for k in EXTENSION}; del obj
    host={k:v.numpy() for k,v in pt.items()}
    import jax
    import jax.numpy as jnp
    assert all(d.platform=='cpu' for d in jax.devices())
    jw={k:jnp.asarray(v) for k,v in host.items()}
    rng=np.random.default_rng(42); rows=[]
    def compare(name,ref,cand,atol=3e-5,rtol=3e-5):
        x=ref.detach().numpy() if isinstance(ref,torch.Tensor) else np.asarray(ref)
        y=np.asarray(cand); assert x.shape==y.shape
        d=np.abs(x-y)
        ok=bool(np.allclose(x,y,atol=atol,rtol=rtol) and np.isfinite(y).all())
        rows.append(dict(name=name,shape=list(x.shape),max_abs=float(d.max()),rmse=float(np.sqrt(np.mean(d*d))),atol=atol,rtol=rtol,pass_gate=ok))
        print(json.dumps(rows[-1]),flush=True)
    def patch_pt(x,w):
        B,C,T,H,W=x.shape
        return F.linear(x.reshape(B,C,T,H//2,2,W//2,2).permute(0,2,3,5,1,4,6).reshape(B,T,H//2,W//2,C*4),w)
    lat=rng.standard_normal((1,16,3,4,6),dtype=np.float32); warped=rng.standard_normal(lat.shape,dtype=np.float32)
    cond=np.zeros((1,1,3,4,6),np.float32);cond[:,:,0]=1; wm=rng.random(cond.shape,dtype=np.float32);pad=np.ones_like(cond)
    T=lambda x:torch.from_numpy(x);J=lambda x:jnp.asarray(x)
    x,co,wa,mask,pa=map(T,(lat,cond,warped,wm,pad));inv=1-co
    ref=patch_pt(torch.cat((x,co,wa*inv,pa),1),pt["net.x_embedder.proj.1.weight"])+patch_pt(mask*inv,pt["net.mask_embedder.proj.1.weight"])
    compare('main_patch_warp_mask',ref,embed_main(*map(J,(lat,cond,warped,wm,pad)),jw,jnp))
    for k,n in (('la',1),('ref',5)):
        v=rng.standard_normal((1,n,16,1,4,6),dtype=np.float32)
        key=f'net.{k}_embedder.proj.1.weight'
        aux=torch.cat((T(v),torch.zeros((1,n,1,1,4,6))),2).reshape(n,17,1,4,6)
        ans=patch_pt(aux,pt[key]).reshape(1,n,2,3,2048)
        compare(k+'_projection',ans,embed_aux(J(v),jw[key],jnp))
    # Native PyTorch camera path, including actual GroupNorm weights and all
    # trained convs; independent from NumPy/JAX implementation.
    ray=rng.standard_normal((1,5,6,32,32),dtype=np.float32)
    z=F.pixel_unshuffle(T(ray).reshape(5,6,32,32),8); b=1;frames=5
    get=lambda k:pt['net.camera_net.'+k]
    def pair(z,t):
        q=z.reshape(b,t,*z.shape[1:]); n=t//2
        r=.5*(q[:,:n*2:2]+q[:,1:n*2:2])
        if t%2:r=torch.cat((r,q[:,-1:]),1)
        return r.reshape(-1,*z.shape[1:]),r.shape[1]
    for stage in ('encode_first','encode_second'):
        z=F.conv2d(z,get(stage+'.0.weight'),get(stage+'.0.bias'))
        z=F.relu(F.group_norm(z,2,get(stage+'.1.weight'),get(stage+'.1.bias'),1e-5))
        z,frames=pair(z,frames)
    z=F.conv2d(z,get('final_proj.weight'),get('final_proj.bias'))
    z=z.reshape(b,frames,*z.shape[1:]).permute(0,2,1,3,4)
    z=F.conv3d(z,get('camera_proj.weight'),get('camera_proj.bias'),stride=(1,2,2)).permute(0,2,3,4,1)*get('scale')
    compare('camera_net',z,camera_encode(J(ray),jw,jnp),atol=2e-4,rtol=1e-4)
    # Converter preserves actual weights across tensor layout transforms.
    for k,v in host.items():
        q=flax_layout(v)
        inv=q.T if v.ndim==2 else q.transpose(3,2,0,1) if v.ndim==4 else q.transpose(4,3,0,1,2) if v.ndim==5 else q
        assert np.array_equal(inv,v),k
    result=dict(checkpoint_sha256=ledger['sha256'],extension_weight_keys=len(extension),jax_devices=[str(d) for d in jax.devices()],torch_version=torch.__version__,scope='actual pinned learned extension weights, CPU FP32 promotion, synthetic inputs only; no end-to-end Seoul output',rows=rows,layout_roundtrips=len(host),all_pass=all(r['pass_gate'] for r in rows))
    a.output.write_text(json.dumps(result,indent=2)+'\n')
    if not result['all_pass']:raise SystemExit(1)
    print('SEOUL_EXTENSION_REAL_WEIGHT_PARITY_COMPLETE',len(rows),flush=True)
if __name__=='__main__':main()
