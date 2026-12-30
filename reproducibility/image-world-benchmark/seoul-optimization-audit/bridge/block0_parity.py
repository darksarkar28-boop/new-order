"""CPU FP32 real-weight first-block arithmetic test, tiny spatial grid.
Not full video, not a native-shape TPU or full scheduler test.
"""
from pathlib import Path
import argparse, hashlib, json
import numpy as np
import torch
import torch.nn.functional as F
import jax
import jax.numpy as jnp
from extension_bridge import auxiliary_angles

def main():
    p=argparse.ArgumentParser();p.add_argument('--checkpoint',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    assert not torch.cuda.is_available() and all(d.platform=='cpu' for d in jax.devices())
    sha=hashlib.sha256()
    with a.checkpoint.open('rb') as f:
        for chunk in iter(lambda:f.read(8<<20),b''):sha.update(chunk)
    assert sha.hexdigest()=='35eba105d762868fa13c3709cf8aea3d4458dafb16203ce976b52082d134ed1f'
    sd=torch.load(a.checkpoint,weights_only=True,map_location='cpu',mmap=True)
    prefix='net.blocks.0.'
    pt={k[len(prefix):]:v.float().contiguous() for k,v in sd.items() if k.startswith(prefix) and not k.endswith('._extra_state')}
    assert len(pt)==20
    seq=sd['net.pos_embedder.seq'].float(); sr=sd['net.pos_embedder.dim_spatial_range'].float();tr=sd['net.pos_embedder.dim_temporal_range'].float()
    # Keep actual stored BF16 RoPE buffer values, promoted to FP32. The
    # independent expected formula is checked separately, not silently used.
    exact_buffers={'seq':bool(torch.equal(seq,torch.arange(128,dtype=torch.float32))),
      'spatial_range_bf16':bool(torch.equal(sr,(torch.arange(0,42,2).float()/42).to(torch.bfloat16).float())),
      'temporal_range_bf16':bool(torch.equal(tr,(torch.arange(0,44,2).float()/44).to(torch.bfloat16).float()))}
    assert all(exact_buffers.values()),exact_buffers
    del sd
    jw={k:jnp.asarray(w.numpy()) for k,w in pt.items()}
    rng=np.random.default_rng(55); b,t,h,w,d=2,26,1,2,2048; heads=16;hd=128; seq_len=t*h*w
    x=rng.standard_normal((b,t,h,w,d),dtype=np.float32)*.1
    emb=rng.standard_normal((b,t,d),dtype=np.float32)*.1
    lora=rng.standard_normal((b,t,3*d),dtype=np.float32)*.1
    ctx=rng.standard_normal((b,5,1024),dtype=np.float32)*.1
    # Test distinct temporal indices for each batch; main 0..19, actual LA
    # 20 or 24, reference offset 50 + stride 5 times provided indices.
    main_t=np.broadcast_to(np.arange(20,dtype=np.float32),(b,20))
    times=np.concatenate((main_t,np.array([[20],[24]],np.float32),50+5*np.array([[0,1,2,3,4],[4,3,2,1,0]],np.float32)),1)
    angle_freqs=(1/(10000.0**tr),1/((10000.0*3.0**(42/40))**sr),1/((10000.0*3.0**(42/40))**sr))
    # Separate torch outer/broadcast oracle, not JAX angle implementation.
    theta=[]
    for ti in torch.from_numpy(times):
        ta=torch.outer(ti,angle_freqs[0])[:,None,None].expand(t,h,w,-1)
        ha=torch.outer(torch.arange(h).float(),angle_freqs[1])[None,:,None].expand(t,h,w,-1)
        wa=torch.outer(torch.arange(w).float(),angle_freqs[2])[None,None,:].expand(t,h,w,-1)
        theta.append(torch.cat([ta,ha,wa]*2,dim=-1).reshape(seq_len,1,hd))
    theta_pt=torch.stack(theta)
    theta_j=auxiliary_angles(jnp.asarray(times),h,w,*[jnp.asarray(v.numpy()) for v in angle_freqs],xp=jnp).reshape(b,seq_len,1,hd)
    rows=[]
    def compare(name,a,b,atol=1e-4,rtol=1e-4):
        av=a.detach().numpy() if isinstance(a,torch.Tensor) else np.asarray(a)
        bv=np.asarray(b); assert av.shape==bv.shape
        delta=np.abs(av-bv)
        ok=bool(np.isfinite(bv).all() and np.allclose(av,bv,atol=atol,rtol=rtol))
        row=dict(name=name,shape=list(av.shape),max_abs=float(delta.max()),rmse=float(np.sqrt(np.mean(delta*delta))),atol=atol,rtol=rtol,pass_gate=ok)
        rows.append(row);print(json.dumps(row),flush=True)
    compare('actual_buffer_auxiliary_rope',theta_pt,theta_j,atol=2e-5,rtol=2e-6)
    # Reference math implements the upstream BlockWarpRef sequence with
    # original weight tensors: LayerNorm, AdaLN LoRA, self/cross attention,
    # q/k RMSNorm, half-rotation, residual gates, exact GELU MLP.
    def rms_pt(z,s):return z*torch.rsqrt((z*z).mean(-1,keepdim=True)+1e-6)*s
    def rot_pt(z,phi):a,b=z.chunk(2,dim=-1);return z*phi.cos()+torch.cat((-b,a),dim=-1)*phi.sin()
    def attention_pt(y,kvs,n,phi):
        q=F.linear(y,pt[n+'.q_proj.weight']).reshape(b,-1,heads,hd)
        k=F.linear(kvs,pt[n+'.k_proj.weight']).reshape(b,-1,heads,hd)
        v=F.linear(kvs,pt[n+'.v_proj.weight']).reshape(b,-1,heads,hd)
        q=rms_pt(q,pt[n+'.q_norm.weight']);k=rms_pt(k,pt[n+'.k_norm.weight'])
        if phi is not None:q,k=rot_pt(q,phi),rot_pt(k,phi)
        z=F.scaled_dot_product_attention(q.transpose(1,2),k.transpose(1,2),v.transpose(1,2)).transpose(1,2).reshape(b,-1,d)
        return F.linear(z,pt[n+'.output_proj.weight'])
    def rms_j(z,s):return z*jax.lax.rsqrt(jnp.mean(z*z,-1,keepdims=True)+1e-6)*s
    def rot_j(z,phi):a,b=jnp.split(z,2,-1);return z*jnp.cos(phi)+jnp.concatenate((-b,a),-1)*jnp.sin(phi)
    def linear_j(z,k):return z @ jw[k].T
    def attention_j(y,kvs,n,phi):
        q=linear_j(y,n+'.q_proj.weight').reshape(b,-1,heads,hd)
        k=linear_j(kvs,n+'.k_proj.weight').reshape(b,-1,heads,hd)
        v=linear_j(kvs,n+'.v_proj.weight').reshape(b,-1,heads,hd)
        q=rms_j(q,jw[n+'.q_norm.weight']);k=rms_j(k,jw[n+'.k_norm.weight'])
        if phi is not None:q,k=rot_j(q,phi),rot_j(k,phi)
        # Explicit softmax is a CPU mathematical oracle, not TPU fused attention.
        scores=jnp.einsum('bqhd,bkhd->bhqk',q,k)/np.sqrt(hd)
        z=jnp.einsum('bhqk,bkhd->bqhd',jax.nn.softmax(scores,axis=-1),v).reshape(b,-1,d)
        return linear_j(z,n+'.output_proj.weight')
    a_pt=torch.from_numpy(x);a_j=jnp.asarray(x);ept=torch.from_numpy(emb);ej=jnp.asarray(emb);lpt=torch.from_numpy(lora);lj=jnp.asarray(lora);cpt=torch.from_numpy(ctx);cj=jnp.asarray(ctx)
    for kind in ('self_attn','cross_attn','mlp'):
        n='adaln_modulation_'+kind
        shift,scale,gate=(F.linear(F.linear(F.silu(ept),pt[n+'.1.weight']),pt[n+'.2.weight'])+lpt).chunk(3,dim=-1)
        sj,kj,gj=jnp.split(linear_j(linear_j(jax.nn.silu(ej),n+'.1.weight'),n+'.2.weight')+lj,3,-1)
        a_norm=F.layer_norm(a_pt,(d,),eps=1e-6)*(1+scale[:,:,None,None])+shift[:,:,None,None]
        mu=a_j.mean(-1,keepdims=True);q=(a_j-mu);norm_j=q*jax.lax.rsqrt((q*q).mean(-1,keepdims=True)+1e-6)
        j_norm=norm_j*(1+kj[:,:,None,None])+sj[:,:,None,None]
        if kind=='mlp':
            result=F.linear(F.gelu(F.linear(a_norm,pt['mlp.layer1.weight'])),pt['mlp.layer2.weight'])
            rj=linear_j(jax.nn.gelu(linear_j(j_norm,'mlp.layer1.weight'),approximate=False),'mlp.layer2.weight')
        else:
            q=a_norm.reshape(b,-1,d);qj=j_norm.reshape(b,-1,d)
            result=attention_pt(q,q if kind=='self_attn' else cpt,kind,theta_pt if kind=='self_attn' else None).reshape(b,t,h,w,d)
            rj=attention_j(qj,qj if kind=='self_attn' else cj,kind,theta_j if kind=='self_attn' else None).reshape(b,t,h,w,d)
        compare(kind+'_weighted_output',result,rj,atol=5e-4,rtol=3e-4)
        a_pt=a_pt+gate[:,:,None,None]*result;a_j=a_j+gj[:,:,None,None]*rj
    compare('block0_final',a_pt,a_j,atol=7e-4,rtol=4e-4)
    res=dict(checkpoint_sha256=sha.hexdigest(),scope='actual block0 trained weights, CPU FP32; synthetic 2 batches x 26 frames x1x2 grid, synthetic per-frame AdaLN/context; not actual input, full shape, BF16, TPU or scheduler',actual_buffers=exact_buffers,block0_keys=len(pt),rows=rows,all_pass=all(x['pass_gate'] for x in rows))
    a.output.write_text(json.dumps(res,indent=2)+'\n')
    assert res['all_pass'];print('SEOUL_BLOCK0_SYNTHETIC_PARITY_COMPLETE',flush=True)
if __name__=='__main__':main()
