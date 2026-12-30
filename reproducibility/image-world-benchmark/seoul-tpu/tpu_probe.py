
import argparse, json, time, sys, traceback, pathlib, hashlib, os, math, platform
import numpy as np
def dense_sample(q,k,v,idx):
    # q,k,v float32 inputs, attention over all keys with sampled query rows.
    qs=q[:,:,idx,:]
    score=np.einsum('bhid,bhjd->bhij',qs,k,optimize=True)/math.sqrt(q.shape[-1])
    score-=np.max(score,axis=-1,keepdims=True)
    prob=np.exp(score); prob/=np.sum(prob,axis=-1,keepdims=True)
    return np.einsum('bhij,bhjd->bhid',prob,v,optimize=True)
def tpu_setup():
    import jax, jax.numpy as jnp
    devices=jax.devices('tpu')
    assert devices and all(d.platform=='tpu' for d in devices),'No real TPU'
    dev=devices[0]
    x=jax.device_put(jnp.ones((128,128),dtype=jnp.bfloat16),dev)
    y=(x@x).block_until_ready()
    assert next(iter(y.devices())).platform=='tpu'
    np.testing.assert_allclose(np.asarray(y,dtype=np.float32),128.0)
    return jax,jnp,dev,devices
def flash(jax,jnp,q,k,v):
    from jax.experimental.pallas.ops.tpu.flash_attention import flash_attention, BlockSizes
    block=BlockSizes(block_q=128,block_k_major=128,block_k=128,block_b=1)
    return flash_attention(q,k,v,sm_scale=1/math.sqrt(q.shape[-1]),causal=False,block_sizes=block)
def measure(jax,jnp,dev,q,k,v):
    q,k,v=[jax.device_put(jnp.asarray(a,dtype=jnp.bfloat16),dev) for a in (q,k,v)]
    for a in (q,k,v): a.block_until_ready()
    assert all(next(iter(a.devices())).platform=='tpu' for a in (q,k,v))
    start=time.perf_counter(); z=flash(jax,jnp,q,k,v).block_until_ready()
    compile_first=time.perf_counter()-start
    start=time.perf_counter(); z=flash(jax,jnp,q,k,v).block_until_ready()
    steady=time.perf_counter()-start
    assert next(iter(z.devices())).platform=='tpu'
    assert z.shape==q.shape
    idx=sorted({0,q.shape[2]//2,q.shape[2]-1})
    obs=np.asarray(z[:,:,np.asarray(idx),:],dtype=np.float32)
    # Only materialize one head at a time for the FP32 sampled reference.
    ref=np.concatenate([dense_sample(*[np.asarray(a[:,h:h+1,:,:],dtype=np.float32) for a in (q,k,v)],idx) for h in range(q.shape[1])],axis=1)
    assert np.isfinite(obs).all() and np.isfinite(ref).all()
    np.testing.assert_allclose(obs,ref,rtol=0.04,atol=0.015)
    return dict(shape=list(q.shape),first_seconds=compile_first,steady_seconds=steady,
                sample_query_indices=idx,max_abs_error=float(np.max(np.abs(obs-ref))),
                cpu_reference='float32 over all keys, sampled queries; BF16 inputs quantized identically')
def synthetic(jax,jnp,dev,n,h):
    rng=np.random.default_rng(42)
    q,k,v=[rng.standard_normal((1,h,n,128),dtype=np.float32) for _ in range(3)]
    return measure(jax,jnp,dev,q,k,v)
def real_weight_probe(jax,jnp,dev):
    # This is actual pretrained block-0 Q/K/V and output projection with
    # deterministic synthetic token activations; not the full DiT block/model.
    from huggingface_hub import hf_hub_download
    import torch
    p=pathlib.Path(hf_hub_download('naver-ai/seoul-world-model',revision='d15271324c5e1890d03584bbaa4a372250706955',filename='model.pt',token=False))
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(8<<20),b''):h.update(b)
    assert h.hexdigest()=='35eba105d762868fa13c3709cf8aea3d4458dafb16203ce976b52082d134ed1f'
    try: state=torch.load(p,map_location='cpu',weights_only=True,mmap=True)
    except RuntimeError: state=torch.load(p,map_location='cpu',weights_only=True)
    required=['q_proj.weight','k_proj.weight','v_proj.weight','output_proj.weight','q_norm.weight','k_norm.weight']
    weights={}
    for key in required:
        name='net.blocks.0.self_attn.'+key
        assert name in state, 'Missing exact checkpoint tensor: '+name
        w=state[name]
        shape=(128,) if 'norm' in key else (2048,2048)
        assert tuple(w.shape)==shape,(name,tuple(w.shape))
        weights[key]=w.detach().float().numpy()
    del state
    rng=np.random.default_rng(42)
    X=rng.standard_normal((1,512,2048),dtype=np.float32)*0.1
    xs=jax.device_put(jnp.asarray(X,dtype=jnp.bfloat16),dev)
    def project(w): return (xs @ jax.device_put(jnp.asarray(w.T,dtype=jnp.bfloat16),dev)).reshape(1,512,16,128).transpose(0,2,1,3)
    q,k,v=[project(weights[a+'_proj.weight']) for a in 'qkv']
    def rms(a,w):
        f=a.astype(jnp.float32)
        ww=jax.device_put(jnp.asarray(w,dtype=jnp.float32),dev)
        return (f*jax.lax.rsqrt(jnp.mean(f*f,axis=-1,keepdims=True)+1e-6)*ww).astype(jnp.bfloat16)
    q,k=rms(q,weights['q_norm.weight']),rms(k,weights['k_norm.weight'])
    # Synthetic shared rotary frequencies; test exact split-half RoPE math.
    half=rng.standard_normal((1,1,512,64),dtype=np.float32)*0.1
    f=jax.device_put(jnp.asarray(np.concatenate([half,half],axis=-1)),dev)
    def rope(z):
        zf=z.astype(jnp.float32); l,r=jnp.split(zf,2,axis=-1)
        return (zf*jnp.cos(f)+jnp.concatenate([-r,l],axis=-1)*jnp.sin(f)).astype(jnp.bfloat16)
    q,k=rope(q),rope(k)
    att=measure(jax,jnp,dev,q,k,v)
    z=flash(jax,jnp,q,k,v).block_until_ready().transpose(0,2,1,3).reshape(1,512,2048)
    o=(z @ jax.device_put(jnp.asarray(weights['output_proj.weight'].T,dtype=jnp.bfloat16),dev)).block_until_ready()
    # FP32 reference on the actual, identically rounded intermediate and weight.
    z_cpu=np.asarray(z,dtype=np.float32)
    w_cpu=np.asarray(jnp.asarray(weights['output_proj.weight'],dtype=jnp.bfloat16),dtype=np.float32)
    # CPU sample output projection; no full-video inference.
    idx=[0,256,511]; ref=z_cpu[:,idx,:] @ w_cpu.T
    obs=np.asarray(o[:,np.asarray(idx),:],dtype=np.float32)
    np.testing.assert_allclose(obs,ref,rtol=0.06,atol=0.035)
    return dict(checkpoint_sha256=h.hexdigest(), tensors=required, attention=att,
                output_projection_sample_max_abs_error=float(np.max(np.abs(obs-ref))),
                note='pretrained projections and Q/K RMSNorm + rotary + attention; synthetic hidden states, not native video')
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--kind',choices=['synthetic','weights'],required=True);ap.add_argument('--tokens',type=int,default=512);ap.add_argument('--heads',type=int,default=16);ap.add_argument('--out',type=pathlib.Path,required=True);a=ap.parse_args()
    row={'kind':a.kind,'actual_video_outputs':0}
    try:
        jax,jnp,dev,devices=tpu_setup()
        row.update(jax_version=jax.__version__,runtime='TPU',devices=[str(d) for d in devices],python=platform.python_version())
        if a.kind=='synthetic':row.update(synthetic(jax,jnp,dev,a.tokens,a.heads))
        else:row.update(real_weight_probe(jax,jnp,dev))
        row['status']='pass'
    except Exception as e:
        row.update(status='failed',error_type=type(e).__name__,error=str(e)[:1200])
    a.out.write_text(json.dumps(row,indent=2)+'\n')
    print(json.dumps(row,indent=2),flush=True)
    return 0 if row['status']=='pass' else 1
if __name__=='__main__':sys.exit(main())
