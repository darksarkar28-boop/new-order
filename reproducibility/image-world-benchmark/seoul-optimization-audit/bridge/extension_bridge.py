"""Seoul-only functional building blocks for a future vidax bridge.

Inputs and parameters are explicit; no omitted CameraNet state or synthetic
conditioning. This is NOT a runnable end-to-end video model. The original
PyTorch raymap and scheduler are retained as parity oracles; caller must supply
their raymaps, exactly resized padding mask, main RoPE, frequencies, and
timestep. NumPy supports reference tests; a jax.numpy namespace can be supplied.
"""
from __future__ import annotations
import numpy as np

PATCH = {"net.x_embedder.proj.1.weight":("x_embedder_proj_1","kernel"),
         "net.mask_embedder.proj.1.weight":("mask_embedder_proj_1","kernel"),
         "net.la_embedder.proj.1.weight":("la_embedder_proj_1","kernel"),
         "net.ref_embedder.proj.1.weight":("ref_embedder_proj_1","kernel")}
CAMERA = {"net.camera_net.scale":("camera_net","scale")}
for stage in ("encode_first","encode_second"):
    for i,leaf in ((0,"kernel"),(1,"scale")):
        CAMERA[f"net.camera_net.{stage}.{i}.weight"]=("camera_net",stage,str(i),leaf)
        CAMERA[f"net.camera_net.{stage}.{i}.bias"]=("camera_net",stage,str(i),"bias")
for stage in ("final_proj","camera_proj"):
    CAMERA[f"net.camera_net.{stage}.weight"]=("camera_net",stage,"kernel")
    CAMERA[f"net.camera_net.{stage}.bias"]=("camera_net",stage,"bias")
EXTENSION={**PATCH,**CAMERA}

def extension_shape_ledger(entries):
    """Exhaustive Seoul-specific key check on the actual checkpoint ledger."""
    seen={r["key"]:r for r in entries}
    if len(seen)!=len(entries): raise ValueError("duplicate checkpoint keys")
    expected=set(EXTENSION)
    camera={k for k in seen if k.startswith("net.camera_net.")}
    missing=expected-set(seen); unexpected=camera-set(CAMERA)
    if missing or unexpected:
        raise ValueError(f"missing={sorted(missing)} unexpected={sorted(unexpected)}")
    expected_shapes={
        "net.x_embedder.proj.1.weight":(2048,136),
        "net.mask_embedder.proj.1.weight":(2048,4),
        "net.la_embedder.proj.1.weight":(2048,68),
        "net.ref_embedder.proj.1.weight":(2048,68),
        "net.camera_net.scale":(1,),
        "net.camera_net.encode_first.0.weight":(192,384,1,1),
        "net.camera_net.encode_second.0.weight":(96,192,1,1),
        "net.camera_net.final_proj.weight":(16,96,1,1),
        "net.camera_net.camera_proj.weight":(2048,16,1,2,2),
    }
    for stage,dim in (("encode_first",192),("encode_second",96)):
        for idx,suffix in ((0,"bias"),(1,"weight"),(1,"bias")):
            expected_shapes[f"net.camera_net.{stage}.{idx}.{suffix}"]=(dim,)
    for stage,dim in (("final_proj",16),("camera_proj",2048)):
        expected_shapes[f"net.camera_net.{stage}.bias"]=(dim,)
    for key,shape in expected_shapes.items():
        if tuple(seen[key]["shape"])!=shape:
            raise ValueError((key, seen[key]["shape"],shape))
    return [{"checkpoint_key":key,"checkpoint_shape":seen[key]["shape"],
             "flax_path":"/".join(EXTENSION[key])} for key in sorted(expected)]

def flax_layout(a):
    """Torch linear and convolution layouts to Flax; preserve dtype."""
    if a.ndim==2: return a.T
    if a.ndim==4: return a.transpose(2,3,1,0)
    if a.ndim==5: return a.transpose(2,3,4,1,0)
    if a.ndim==1: return a
    raise ValueError(f"unrecognized parameter rank {a.ndim}")

def patchify(x, patch=(1,2,2)):
    """B,C,T,H,W -> B,T',H',W',C*pt*ph*pw. Channel outermost."""
    b,c,t,h,w=x.shape; pt,ph,pw=patch
    if t%pt or h%ph or w%pw: raise ValueError("unaligned patch grid")
    return x.reshape(b,c,t//pt,pt,h//ph,ph,w//pw,pw).transpose(
        0,2,4,6,1,3,5,7).reshape(b,t//pt,h//ph,w//pw,c*pt*ph*pw)

def project(x, weight):
    p=patchify(x)
    if p.shape[-1]!=weight.shape[1]: raise ValueError("unexpected trained patch shape")
    return p.astype(weight.dtype) @ weight.T

def embed_main(latents, condition, warped, warp_mask, padding, weights, xp=np):
    """Exact channel order [latent, GT-mask, warped, padding]; zero warp on GT."""
    b,c,t,h,w=latents.shape
    if c!=16 or condition.shape!=(b,1,t,h,w) or warped.shape!=latents.shape or warp_mask.shape!=condition.shape or padding.shape!=(b,1,t,h,w):
        raise ValueError("bad main inputs; caller provides actual masks")
    inv=1-condition.astype(latents.dtype)
    x=xp.concatenate((latents,condition.astype(latents.dtype),warped.astype(latents.dtype)*inv,padding.astype(latents.dtype)),axis=1)
    return project(x,weights["net.x_embedder.proj.1.weight"])+project(warp_mask.astype(latents.dtype)*inv,weights["net.mask_embedder.proj.1.weight"])

def embed_aux(latents, weight, xp=np):
    """LA/refs each have their own trained 16+1 input projection."""
    b,n,c,t,h,w=latents.shape
    if c!=16 or t!=1: raise ValueError("expected single-frame auxiliary latent")
    z=xp.zeros((b,n,1,t,h,w),dtype=latents.dtype)
    x=xp.concatenate((latents,z),axis=2).reshape(b*n,c+1,t,h,w)
    y=project(x,weight)
    return y.reshape(b,n,y.shape[2],y.shape[3],y.shape[4])

def pixel_unshuffle(x, factor):
    b,c,h,w=x.shape
    if h%factor or w%factor: raise ValueError("raymap not divisible by factor")
    return x.reshape(b,c,h//factor,factor,w//factor,factor).transpose(
        0,1,3,5,2,4).reshape(b,c*factor*factor,h//factor,w//factor)

def temporal_mean(x,b,t,xp=np):
    y=x.reshape((b,t)+x.shape[1:]); p=t//2
    z=(y[:,:2*p:2]+y[:,1:2*p:2])*xp.asarray(.5,dtype=x.dtype)
    if t%2: z=xp.concatenate((z,y[:,-1:]),axis=1)
    return z.reshape((-1,)+x.shape[1:]),(t+1)//2

def _conv1(x,w,b,xp):
    if w.shape[2:]!=(1,1): raise ValueError("expected 1x1 conv")
    y=xp.einsum("bihw,oi->bohw",x,w[:,:,0,0])
    return y+b[None,:,None,None]

def _groupnorm(x,w,b,xp,eps=1e-5):
    n,c,h,wid=x.shape
    if c%2: raise ValueError("expected two groups")
    # FP32 statistics as in the PyTorch reference; output retains input dtype.
    y=x.astype(xp.float32).reshape(n,2,c//2,h,wid)
    y=y-y.mean(axis=(2,3,4),keepdims=True)
    y=y/xp.sqrt((y*y).mean(axis=(2,3,4),keepdims=True)+eps)
    return (y.reshape(x.shape)*w.astype(xp.float32)[None,:,None,None]+b.astype(xp.float32)[None,:,None,None]).astype(x.dtype)

def camera_encode(raymap, weights, xp=np, factor=8):
    """Native CameraNet operators; accepts real upstream Plucker raymaps."""
    b,t,c,h,w=raymap.shape
    prefix="net.camera_net."
    get=lambda n:weights[prefix+n]
    x=pixel_unshuffle(raymap.reshape(b*t,c,h,w),factor)
    for stage in ("encode_first","encode_second"):
        x=_conv1(x,get(stage+".0.weight"),get(stage+".0.bias"),xp)
        x=xp.maximum(_groupnorm(x,get(stage+".1.weight"),get(stage+".1.bias"),xp),0)
        x,t=temporal_mean(x,b,t,xp)
    x=_conv1(x,get("final_proj.weight"),get("final_proj.bias"),xp)
    x=x.reshape(b,t,x.shape[1],x.shape[2],x.shape[3]).transpose(0,2,1,3,4)
    v=get("camera_proj.weight"); patch=v.shape[2:]; y=patchify(x,patch) @ v.reshape(v.shape[0],-1).T
    return (y+get("camera_proj.bias"))*get("scale")

def auxiliary_angles(times,h,w,temporal_freqs,h_freqs,w_freqs,xp=np):
    """Exact per-example unrotated angle layout [t,h,w] duplicated as source."""
    b,t=times.shape
    tp=times.astype(xp.float32)[...,None]*temporal_freqs[None,None,:]
    hp=xp.arange(h,dtype=xp.float32)[:,None]*h_freqs[None,:]
    wp=xp.arange(w,dtype=xp.float32)[:,None]*w_freqs[None,:]
    half=xp.concatenate((xp.broadcast_to(tp[:,:,None,None,:],(b,t,h,w,tp.shape[-1])),
       xp.broadcast_to(hp[None,None,:,None,:],(b,t,h,w,hp.shape[-1])),
       xp.broadcast_to(wp[None,None,None,:,:],(b,t,h,w,wp.shape[-1]))),axis=-1)
    return xp.concatenate((half,half),axis=-1).reshape(b,t*h*w,1,1,2*half.shape[-1])

def join_tokens_and_angles(main,la,ref,main_angles,la_time,ref_indices,frequencies,xp=np,ref_offset=50,ref_stride=5):
    """Supply genuine main angles generated by upstream, never regenerate them incorrectly."""
    b,t,h,w,d=main.shape
    if la.shape!=(b,1,h,w,d) or ref.shape[0]!=b or ref.shape[2:]!=(h,w,d): raise ValueError("snapshot grid mismatch")
    if main_angles.ndim==4: main_angles=xp.broadcast_to(main_angles[None],(b,)+main_angles.shape)
    if main_angles.shape[:2]!=(b,t*h*w): raise ValueError("main angle length mismatch")
    la_angles=auxiliary_angles(la_time,h,w,*frequencies,xp=xp)
    ref_angles=auxiliary_angles(ref_offset+ref_indices*ref_stride,h,w,*frequencies,xp=xp)
    return xp.concatenate((main,la,ref),axis=1),xp.concatenate((main_angles,la_angles,ref_angles),axis=1)

def align_timestep_for_blocks(values, total_frames, xp=np):
    """Source accepts a singleton timestep shared over main+LA/ref. Preserve
    a full per-frame array only if it already covers all tokens; never invent
    undefined auxiliary timesteps for partial input."""
    if values.ndim==1: values=values[:,None]
    if values.shape[1]==1:return xp.broadcast_to(values,(values.shape[0],total_frames)+values.shape[2:])
    if values.shape[1]==total_frames:return values
    raise ValueError("unresolved timestep/auxiliary conditioning: parity required")

def unpatchify_main(output, main_frames, channels=16,patch=(1,2,2)):
    """Discard LA/reference outputs and use upstream's distinct (ph,pw,pt,C) order."""
    x=output[:,:main_frames];b,t,h,w,m=x.shape;pt,ph,pw=patch
    if m!=pt*ph*pw*channels:raise ValueError("unexpected final projection width")
    return x.reshape(b,t,h,w,ph,pw,pt,channels).transpose(0,7,1,6,2,4,3,5).reshape(b,channels,t*pt,h*ph,w*pw)
