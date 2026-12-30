"""Interactive Kaggle dual-T4 single-case validation candidate.
Run only after real Wan VAE window-4 parity succeeds. Mandatory actual GPU native-cache parity before original inference.
No other benchmark cases rerun. No raw street panels exported.
"""
import argparse, ast, hashlib, json, os, pathlib, shutil, subprocess, sys, time
from pathlib import Path
PIN="a31efb591470e5803ef6d6d79fb5f21b2264fea5"
CANDIDATE="8cd611a5806791be13c8e2e658a014e2ff4b8581"
SEOUL_REV="d15271324c5e1890d03584bbaa4a372250706955"
REASON_REV="3210bec0495fdc7a8d3dbb8d58da5711eab4b423"
GUARD_REV="d6d4bfa899a71454a700907664f3e88f503950cf"
PROMPT="A natural daytime street-view camera trajectory along a peaceful urban street. Preserve the existing buildings, road markings, trees and spatial structure as the camera follows the supplied trajectory."

def sha(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for block in iter(lambda:f.read(8<<20),b""): h.update(block)
    return h.hexdigest()

def run(args,**kw):
    return subprocess.run([str(a) for a in args],check=True,**kw)

def install(target,packages,dependencies=False):
    target.mkdir(exist_ok=True,parents=True)
    run([sys.executable,"-m","pip","install","--disable-pip-version-check","--target",target]+([] if dependencies else ["--no-deps"])+packages)

def check_token():
    from huggingface_hub import hf_hub_url,get_hf_file_metadata
    token=os.environ.get("HF_TOKEN")
    if not token:
        from kaggle_secrets import UserSecretsClient
        for name in ("HF_Token","HF_TOKEN"):
            try: token=UserSecretsClient().get_secret(name)
            except Exception: pass
            if token: break
    if not token: raise RuntimeError("Attach authorized HF_Token securely in Kaggle Secrets")
    try:
        meta=get_hf_file_metadata(hf_hub_url("nvidia/Cosmos-Guardrail1","face_blur_filter/Resnet50_Final.pth",revision=GUARD_REV),token=token,timeout=20)
        assert meta.size
    except Exception: raise RuntimeError("Licensed guardrail checkpoint authorization did not pass") from None
    os.environ["HF_TOKEN"]=token
    print("GUARDRAIL_ACCESS_OK",meta.size,flush=True)

def gpu_preflight():
    # Isolate CUDA kernel test in a short subprocess to avoid retaining CUDA context in orchestrator.
    code="""import torch
from torch.nn.attention import sdpa_kernel,SDPBackend
assert torch.cuda.device_count()==2
for i in range(2):
 p=torch.cuda.get_device_properties(i)
 assert torch.cuda.get_device_capability(i)==(7,5) and p.total_memory>=14*2**30
 with torch.cuda.device(i):
  q=torch.randn(1,16,256,128,device=f'cuda:{i}',dtype=torch.float16)
  k=torch.randn_like(q);v=torch.randn_like(q)
  with sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):
   y=torch.nn.functional.scaled_dot_product_attention(q,k,v)
  with sdpa_kernel(SDPBackend.MATH):
   ref=torch.nn.functional.scaled_dot_product_attention(q.float(),k.float(),v.float()).half()
  torch.testing.assert_close(y,ref,atol=0.004,rtol=0.004)
  assert y.isfinite().all()
  print('T4_EFFICIENT_SDPA_OK',i,p.name,p.total_memory,float((y-ref).abs().max()),flush=True)
"""
    run([sys.executable,"-c",code])

def setup(root):
    from urllib.request import urlretrieve
    root.mkdir(exist_ok=True,parents=True)
    src=root/"source"
    if not src.exists():
        run(["git","clone","--filter=blob:none","--no-checkout","https://github.com/naver-ai/seoul-world-model.git",src])
        run(["git","-C",src,"fetch","origin",PIN]);run(["git","-C",src,"checkout","--detach",PIN])
    assert subprocess.check_output(["git","-C",src,"rev-parse","HEAD"],text=True).strip()==PIN
    base=f"https://raw.githubusercontent.com/darksarkar28-boop/new-order/{CANDIDATE}/reproducibility/image-world-benchmark/seoul-t4-candidate/"
    for f in ("torch_primitives.py","patch_candidate.py","patch_staged_generation.py","cached_reason1.py","staged_reason1.py"):
        urlretrieve(base+f,root/f)
    if not (root/"patch_complete").exists():
        run([sys.executable,root/"patch_candidate.py",src]);run([sys.executable,root/"patch_staged_generation.py",src]);(root/"patch_complete").touch()
    deps=root/"deps";msc=root/"msc"
    if not (root/"deps_complete").exists():
        install(deps,["transformers==4.51.3","tokenizers==0.21.4","huggingface-hub==0.36.0","hydra-core==1.3.2",
            "antlr4-python3-runtime==4.9.3","loguru","fvcore","iopath","yacs","termcolor","megatron-core==0.14.0",
            "better-profanity","retinaface-py","multi-storage-client==0.38.1","qwen-vl-utils","numpydantic","mediapy","ipdb",
            "pyinstrument","ftfy","decord","nvidia-ml-py","portalocker","webdataset","braceexpand",
            "diffusers==0.35.2","accelerate==1.11.0","peft==0.17.1","omegaconf==2.3.0","tyro==0.9.35","shtab==1.7.2","docstring-parser==0.17.0","typeguard==4.4.4"])
        install(msc,["multi-storage-client[boto3,google-cloud-storage,fsspec,observability-otel,msal]==0.38.1"],dependencies=True)
        (root/"deps_complete").touch()
    env=dict(os.environ,PYTHONPATH=":".join(map(str,[deps,msc,src,src/"packages/cosmos-oss",src/"packages/cosmos-cuda"])),
        USE_TF="0",USE_FLAX="0",HF_HOME=str(root/"hf"),HF_HUB_OFFLINE="0",TRANSFORMERS_OFFLINE="0",
        CUDA_VISIBLE_DEVICES="0,1",SEOUL_DUAL_T4="1",PYTHONUNBUFFERED="1")
    return src,env

HOST_CACHE_HELPER = '"""Exact storage-only adaptation of Wan2.1 causal feature cache."""\nimport ast\nfrom pathlib import Path\n\ndef patch_source(source):\n    helper="""CACHE_T = 2\n\ndef _seoul_cache_copy(x):\n    # Blocking copy, same dtype/values; existing operators restore device.\n    if os.environ.get("SEOUL_VAE_HOST_CACHE") == "1":\n        return x.detach().to("cpu", copy=True)\n    return x.clone()\n"""\n    rules=[\n        ("CACHE_T = 2", helper.rstrip(), 1),\n        ("cache_x = x[:, :, -CACHE_T:, :, :].clone()", "cache_x = _seoul_cache_copy(x[:, :, -CACHE_T:, :, :])", 6),\n        ("cache_x = x[:, :, -1:, :, :].clone()", "cache_x = _seoul_cache_copy(x[:, :, -1:, :, :])", 1),\n        ("feat_cache[idx] = x.clone()", "feat_cache[idx] = _seoul_cache_copy(x)", 1),\n        ("torch.cat([feat_cache[idx][:, :, -1:, :, :], x], 2)", "torch.cat([feat_cache[idx][:, :, -1:, :, :].to(x.device), x], 2)", 1),\n    ]\n    for before,after,count in rules:\n        assert source.count(before)==count,(before,source.count(before),count)\n        source=source.replace(before,after)\n    ast.parse(source)\n    return source\n\ndef gpu_parity(source_path):\n    import os,torch,time,torch.nn as nn,torch.nn.functional as F\n    from einops import rearrange\n    from huggingface_hub import hf_hub_download\n    raw=Path(source_path).read_text()\n    nodes=ast.parse(raw)\n    names={\'_seoul_cache_copy\',\'CausalConv3d\',\'RMS_norm\',\'Upsample\',\'Resample\',\'ResidualBlock\',\'AttentionBlock\',\'Encoder3d\',\'Decoder3d\',\'count_conv3d\',\'WanVAE_\'}\n    chosen=[n for n in nodes.body if isinstance(n,(ast.ClassDef,ast.FunctionDef)) and n.name in names]\n    assert len(chosen)==len(names)\n    ns={\'torch\':torch,\'nn\':nn,\'F\':F,\'rearrange\':rearrange,\'CACHE_T\':2,\'os\':os}\n    exec(compile(ast.Module(body=chosen,type_ignores=[]),\'<pinned-wan-hostcache>\',\'exec\'),ns)\n    ckpt=hf_hub_download(\'Wan-AI/Wan2.1-T2V-1.3B\',\'Wan2.1_VAE.pth\',revision=\'37ec512624d61f7aa208f7ea8140a131f93afc9a\',token=False)\n    with torch.device(\'meta\'):\n        model=ns[\'WanVAE_\'](dim=96,z_dim=16,dim_mult=[1,2,4,4],num_res_blocks=2,attn_scales=[],temperal_downsample=[False,True,True],dropout=0.0,temporal_window=4)\n    weights=torch.load(ckpt,map_location=\'cpu\',weights_only=True,mmap=True)\n    result=model.load_state_dict(weights,strict=True,assign=True)\n    assert not result.missing_keys and not result.unexpected_keys and len(model.state_dict())==194\n    model=model.to(device=\'cuda:1\',dtype=torch.float32).eval().requires_grad_(False);del weights\n    torch.manual_seed(42)\n    x=torch.rand(1,3,17,32,48,device=\'cuda:1\')*2-1\n    with torch.inference_mode():\n        os.environ[\'SEOUL_VAE_HOST_CACHE\']=\'0\'\n        ref=model.encode(x,[0.,1.]); recon=model.decode(ref,[0.,1.])\n        os.environ[\'SEOUL_VAE_HOST_CACHE\']=\'1\'\n        got=model.encode(x,[0.,1.])\n        actual=model.decode(got,[0.,1.])\n        for a,b in ((ref,got),(recon,actual)):\n            assert a.shape==b.shape and torch.isfinite(b).all()\n            torch.testing.assert_close(a,b,rtol=1e-3,atol=1e-3)\n        # Verify real device migration separately including immutable storage and values.\n        p=torch.randn(1,8,2,4,4,device=\'cuda:1\')\n        c=ns[\'_seoul_cache_copy\'](p)\n        assert c.device.type==\'cpu\' and c.dtype==p.dtype\n        torch.testing.assert_close(c.to(p.device),p,rtol=0,atol=0)\n        print(\'SEOUL_REAL_WAN_HOSTCACHE_GPU_PARITY_OK\',tuple(got.shape),tuple(actual.shape),\n            float((ref-got).abs().max()),float((recon-actual).abs().max()),flush=True)\n\nif __name__==\'__main__\':\n    import sys\n    gpu_parity(sys.argv[1])\n'

WARP_HELPER = '"""Memory-bound the exact upstream forward warp, preserving group-wide depth normalization."""\nimport ast\nfrom pathlib import Path\n\nMODEL = \'cosmos_predict2/_src/predict2/models/video2world_model_rectified_flow_warp_ref.py\'\nWARP = \'cosmos_predict2/_src/predict2/models/gen3c_warping/forward_warp_utils_pytorch.py\'\nSCRIPT = \'scripts/inference_ar.py\'\nKEYS = (\'src_frames\',\'src_depths\',\'src_w2cs\',\'src_intrinsics\',\'target_w2cs\',\'mask_b1hw\')\n\ndef replace(s, a, b, n=1):\n    assert s.count(a)==n, (a,s.count(a),n)\n    return s.replace(a,b)\n\nHELPER = \'\'\'\ndef seoul_grouped_forward_warp(frames, masks, depths, src, tgt, intrinsics, device, group_size, micro=1):\n    """Use original FP32 warp operations and preserve its group-wide log-depth max."""\n    n=frames.shape[0]\n    rendered=[]\n    valid=[]\n    tf32=torch.backends.cuda.matmul.allow_tf32\n    torch.backends.cuda.matmul.allow_tf32=False\n    try:\n        with torch.autocast("cuda",enabled=False):\n            for start in range(0,n,group_size):\n                end=min(start+group_size,n)\n                peaks=[]\n                for i in range(start,end,micro):\n                    j=min(i+micro,end)\n                    d=torch.clamp(torch.nan_to_num(depths[i:j].to(device).float(),nan=1e4),min=0,max=1e4)\n                    k=intrinsics[i:j].to(device).float()\n                    p=compute_transformed_points(d,src[i:j].to(device).float(),tgt[i:j].to(device).float(),k,True,k)\n                    peaks.append(torch.log1p(torch.clamp(p[:,:,:,2,0].unsqueeze(1),min=0)).max())\n                    del d,k,p\n                shared_peak=torch.stack(peaks).max()\n                for i in range(start,end,micro):\n                    j=min(i+micro,end)\n                    k=intrinsics[i:j].to(device).float()\n                    w,m,_,_=forward_warp(\n                        frame1=frames[i:j].to(device).float(),mask1=masks[i:j].to(device).float(),\n                        depth1=depths[i:j].to(device).float(),transformation1=src[i:j].to(device).float(),\n                        transformation2=tgt[i:j].to(device).float(),intrinsic1=k,intrinsic2=k,\n                        is_image=True,is_depth=True,seoul_log_depth_max=shared_peak)\n                    rendered.append(w.cpu());valid.append(m.cpu())\n                    del w,m,k\n                del shared_peak,peaks\n    finally:\n        torch.backends.cuda.matmul.allow_tf32=tf32\n    return torch.cat(rendered,0),torch.cat(valid,0)\n\'\'\'\n\ndef patch_warp(s):\n    s=replace(s,\'    boundary_mask=None,\\n)\', \'    boundary_mask=None,\\n    seoul_log_depth_max=None,\\n)\')\n    s=replace(s,\'warped_frame2, mask2 = bilinear_splatting(frame1, mask1, trans_depth1, flow12, None, is_image=is_image)\',\n        \'warped_frame2, mask2 = bilinear_splatting(frame1, mask1, trans_depth1, flow12, None, is_image=is_image, seoul_log_depth_max=seoul_log_depth_max)\')\n    s=replace(s,\'    depth_weight_scale=50,\\n)\', \'    depth_weight_scale=50,\\n    seoul_log_depth_max=None,\\n)\')\n    s=replace(s,\'exponent = log_depth1 / (log_depth1.max() + 1e-7) * depth_weight_scale\',\n        \'exponent = log_depth1 / ((log_depth1.max() if seoul_log_depth_max is None else seoul_log_depth_max) + 1e-7) * depth_weight_scale\')\n    s += \'\\n\'+HELPER\n    ast.parse(s)\n    return s\n\ndef patch_model(s):\n    # Keep original 154-frame grouping, process one frame at a time on same GPU.\n    a=s.index(\'        # Process in GPU-only chunks\\n\')\n    b=s.index(\'        # Concat and reshape:\',a)\n    s=s[:a]+\'\'\'        if device.type != "cuda":\n            raise RuntimeError("Seoul warp must execute on GPU")\n        from cosmos_predict2._src.predict2.models.gen3c_warping.forward_warp_utils_pytorch import seoul_grouped_forward_warp\n        warped_flat, mask_flat2 = seoul_grouped_forward_warp(\n            frames_flat, mask_flat, depths_flat, src_w2cs_flat, tgt_w2cs_flat, intrinsics_flat,\n            device, chunk_size, micro=1)\n        print("SEOUL_WARP_MICROBATCH_COMPLETE", B, T, chunk_size, flush=True)\n\n\'\'\'+s[b:]\n    for k in KEYS:\n        a=f\'data_batch["{k}"].to(device).float()\'\n        s=replace(s,a,f\'data_batch["{k}"].to("cpu").float()\')\n    s=replace(s,\'        warped_flat = torch.cat(rendered_chunks, dim=0)             # [B*T, 3, H, W]\\n\',\'\')\n    s=replace(s,\'            mask_flat2 = torch.cat(mask_chunks, dim=0).float()          # [B*T, 1, H, W]\\n\',\'\')\n    # Keep original framewise 8x8 pooling GPU FP32; only stage a frame at a time.\n    s=replace(s,\'\'\'            mask_lat = mask_bt.reshape(\n                B, T, 1, H // spatial_ds, spatial_ds, W // spatial_ds, spatial_ds\n            ).mean(dim=(4, 6))\'\'\',\'\'\'            mask_lat = torch.cat([\n                mask_bt[:, t:t+1].to(device).reshape(\n                    B, 1, 1, H // spatial_ds, spatial_ds, W // spatial_ds, spatial_ds\n                ).mean(dim=(4, 6)).cpu() for t in range(T)\n            ], dim=1)\'\'\')\n    s=replace(s,\'                warped_video = warped_video.to(device=latent_state.device)\',\n        \'                warped_video = warped_video.to("cpu")\')\n    s=replace(s,\'                    warped_latents = self.tokenizer.encode(warped_video_normalized)\',\n        \'                    warped_latents = self.tokenizer.encode(warped_video_normalized).to(latent_state.device)\')\n    ast.parse(s)\n    return s\n\ndef patch_script(s):\n    # Prevent initial blanket device transfer from retaining huge warp-only inputs on GPU0.\n    s=replace(s,\'        data_batch = misc.to(data_batch, device="cuda")\',\n        \'        warp_host = {k: data_batch.pop(k) for k in \'+repr(KEYS)+\' if k in data_batch}\\n        data_batch = misc.to(data_batch, device="cuda")\\n        data_batch.update(warp_host)\\n        del warp_host\')\n    # Diagnostic visualization reproduces original 32-frame group, also in exact microbatches.\n    a=s.index(\'    outs = []\\n    for i in range(0, T, 32):\')\n    b=s.index(\'    u8 = \',a)\n    s=s[:a]+\'\'\'    from cosmos_predict2._src.predict2.models.gen3c_warping.forward_warp_utils_pytorch import seoul_grouped_forward_warp\n    warped, _ = seoul_grouped_forward_warp(sf, torch.ones(1,1,H,W).expand(T,-1,-1,-1),\n        sd,sw,tw,si,dev,32,micro=1)\n\'\'\'+s[b:]\n    ast.parse(s)\n    return s\n\ndef patch(root):\n    for rel,func in ((WARP,patch_warp),(MODEL,patch_model),(SCRIPT,patch_script)):\n        p=Path(root)/rel\n        p.write_text(func(p.read_text()))\n\ndef parity(source,device,full=False):\n    import importlib.util,torch\n    spec=importlib.util.spec_from_file_location(\'actual_warp\',Path(source)/WARP)\n    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)\n    torch.manual_seed(42)\n    n,h,w=(2,704,1280) if full else (5,32,48)\n    f=torch.rand(n,3,h,w)*2-1\n    d=torch.rand(n,1,h,w)*10+1\n    # Depth range deliberately differs by frame; shrinking group max is incorrect.\n    d[-1]*=12\n    mask=(torch.rand(n,1,h,w)>0.1).float()\n    src=torch.eye(4).repeat(n,1,1)\n    tgt=src.clone();tgt[:,0,3]=torch.linspace(-0.15,0.2,n);tgt[:,2,3]=0.25\n    k=torch.tensor([[float(w),0.,w/2],[0.,float(h),h/2],[0.,0.,1.]]).repeat(n,1,1)\n    tf32=torch.backends.cuda.matmul.allow_tf32\n    torch.backends.cuda.matmul.allow_tf32=False\n    try:\n        with torch.no_grad(),torch.autocast("cuda",enabled=False):\n            expected,em,_,_=m.forward_warp(f.to(device),mask.to(device),d.to(device),src.to(device),\n                tgt.to(device),k.to(device),k.to(device),is_image=True,is_depth=True)\n            got,gm=m.seoul_grouped_forward_warp(f,mask,d,src,tgt,k,device,154,micro=1)\n            assert got.shape==expected.shape and torch.isfinite(got).all()\n            torch.testing.assert_close(got,expected.cpu(),rtol=1e-3,atol=1e-3)\n            torch.testing.assert_close(gm,em.cpu(),rtol=0,atol=0)\n            print("SEOUL_WARP_GROUP_NORMALIZATION_PARITY_OK",device,tuple(got.shape),float((got-expected.cpu()).abs().max()),float((gm-em.cpu()).abs().max()),flush=True)\n    finally: torch.backends.cuda.matmul.allow_tf32=tf32\n\nif __name__==\'__main__\':\n    import argparse\n    a=argparse.ArgumentParser();a.add_argument(\'root\');a.add_argument(\'--patch\',action=\'store_true\');a.add_argument(\'--parity\')\n    q=a.parse_args()\n    if q.patch: patch(q.root)\n    if q.parity:\n        parity(q.root,q.parity)\n        if q.parity.startswith(\'cuda\'): parity(q.root,q.parity,full=True)\n'

DIT_HELPER = '"""Exact storage/microbatch adaptation for T4 native DiT inference."""\nimport ast\nfrom pathlib import Path\nBASE=\'cosmos_predict2/_src/predict2/networks/\'\nPRIM=BASE+\'turing_primitives.py\'\nDIT=BASE+\'minimal_v4_dit.py\'\nBLOCK=BASE+\'minimal_v4_dit_warp_ref.py\'\nLA=BASE+\'minimal_v4_dit_warp_ref_LA.py\'\nSCRIPT=\'scripts/inference_ar.py\'\n\ndef rep(s,a,b,n=1):\n    assert s.count(a)==n,(a,s.count(a),n)\n    return s.replace(a,b)\n\nROPE=\'\'\'\ndef seoul_rope_inplace(t, freqs, tensor_format="sbhd", fused=False, chunk=512):\n    """Same FP32 rotary math, cast once into original unique Q/K storage."""\n    if torch.is_grad_enabled():\n        raise RuntimeError("Seoul in-place rotary is inference-only")\n    if tensor_format not in ("sbhd","bshd"): raise ValueError(tensor_format)\n    z=t.transpose(0,1) if tensor_format == "bshd" else t\n    if z.ndim!=4 or freqs.ndim!=4 or freqs.shape[0]!=z.shape[0] or freqs.shape[1:3]!=(1,1):\n        raise ValueError((z.shape,freqs.shape))\n    d=freqs.shape[-1]\n    if d%2 or not 0<d<=z.shape[-1]: raise ValueError(d)\n    for start in range(0,z.shape[0],chunk):\n        end=min(start+chunk,z.shape[0])\n        f=freqs[start:end].to(z.device,torch.float32)\n        a=z[start:end,...,:d].float()\n        left,right=a.chunk(2,dim=-1)\n        r=(a*f.cos()+torch.cat((-right,left),dim=-1)*f.sin()).to(z.dtype)\n        z[start:end,...,:d].copy_(r)\n    return t\n\'\'\'\n\ndef patch_primitive(s):\n    s += \'\\n\'+ROPE\n    ast.parse(s)\n    return s\n\ndef patch_dit(s):\n    s=rep(s,\'import TorchRMSNorm, apply_rotary_pos_emb\',\'import TorchRMSNorm, apply_rotary_pos_emb, seoul_rope_inplace\')\n    s=rep(s,\'\'\'                if self.use_wan_fp32_strategy:  # wan will force q and k to fp32 before rotary pos emb\n                    q = q.to(torch.float32)\n                    k = k.to(torch.float32)\n\'\'\',\'\'\'                # The rotary microkernel computes each block in FP32 and casts into\n                # Q/K\'s original storage, equivalent to the upstream full upcast.\n                if torch.is_grad_enabled():\n                    raise RuntimeError("Seoul memory candidate is inference-only")\n\'\'\')\n    for a,b in [(\'q_flat\',\'rope_flat\'),(\'k_flat\',\'rope_flat\'),(\'q\',\'rope_emb\'),(\'k\',\'rope_emb\')]:\n        s=rep(s,f\'{a} = apply_rotary_pos_emb({a}, {b}, tensor_format=self.qkv_format, fused=True)\',f\'{a} = seoul_rope_inplace({a}, {b}, tensor_format=self.qkv_format, fused=True)\')\n    s=rep(s,\'\'\'    def forward(self, x: torch.Tensor):\n        x = self.layer1(x)\n\n        x = self.activation(x)\n        x = self.layer2(x)\n        return x\n\'\'\',\'\'\'    def forward(self, x: torch.Tensor):\n        # Identical independent per-token MLP; no full-sequence hidden activation.\n        if torch.is_grad_enabled() or x.numel()//x.shape[-1] <= 1024:\n            return self.layer2(self.activation(self.layer1(x)))\n        flat=x.reshape(-1,x.shape[-1])\n        out=None\n        for i in range(0,flat.shape[0],1024):\n            v=self.layer2(self.activation(self.layer1(flat[i:i+1024])))\n            if out is None: out=torch.empty((flat.shape[0],v.shape[-1]),dtype=v.dtype,device=v.device)\n            out[i:i+1024].copy_(v)\n        return out.reshape(*x.shape[:-1],out.shape[-1])\n\'\'\')\n    ast.parse(s)\n    return s\n\ndef patch_block(s):\n    # These tensors have no remaining consumers once the residual is computed.\n    s=rep(s,\'        x_B_T_H_W_D = x_B_T_H_W_D + gate_self_attn_B_T_1_1_D * result_B_T_H_W_D\\n\',\n        \'        x_B_T_H_W_D = x_B_T_H_W_D + gate_self_attn_B_T_1_1_D * result_B_T_H_W_D\\n        del normalized_x_B_T_H_W_D, tokens_B_L_D, attn_output_B_L_D, result_B_T_H_W_D\\n\')\n    s=rep(s,\'        x_B_T_H_W_D = x_B_T_H_W_D + gate_cross_attn_B_T_1_1_D * result_B_T_H_W_D\\n\',\n        \'        x_B_T_H_W_D = x_B_T_H_W_D + gate_cross_attn_B_T_1_1_D * result_B_T_H_W_D\\n        del normalized_x_B_T_H_W_D, result_B_T_H_W_D\\n\')\n    ast.parse(s)\n    return s\n\ndef patch_la(s):\n    old=\'\'\'        for i, block in enumerate(self.blocks):\n            x_B_T_H_W_D = block(\n                x_B_T_H_W_D,\n                t_embedding_B_T_D,\n                context_input,\n                rope_emb_L_1_1_D=rope_emb_L_1_1_D,\n                adaln_lora_B_T_3D=adaln_lora_B_T_3D,\n                extra_per_block_pos_emb=extra_pos_emb,\n            )\n\'\'\'\n    new=\'\'\'        for i, block in enumerate(self.blocks):\n            if torch.is_grad_enabled(): raise RuntimeError("Seoul block staging is inference-only")\n            device=x_B_T_H_W_D.device\n            assert device.type == "cuda"\n            block.to(device)\n            try:\n                with torch.autocast("cuda",dtype=torch.float16,cache_enabled=False):\n                    x_B_T_H_W_D = block(\n                        x_B_T_H_W_D,\n                        t_embedding_B_T_D,\n                        context_input,\n                        rope_emb_L_1_1_D=rope_emb_L_1_1_D,\n                        adaln_lora_B_T_3D=adaln_lora_B_T_3D,\n                        extra_per_block_pos_emb=extra_pos_emb,\n                    )\n            finally:\n                # Original exact parameters kept on host between block invocations.\n                block.to("cpu")\n            if i==0 or (i+1)%7==0:\n                print("SEOUL_DIT_BLOCK_PROGRESS",i+1,len(self.blocks),torch.cuda.memory_allocated(device),flush=True)\n\'\'\'\n    s=rep(s,old,new)\n    ast.parse(s)\n    return s\n\ndef patch_script(s):\n    s=rep(s,\'    model.eval()\\n\',\'\'\'    model.eval()\n    assert len(model.net.blocks)==28\n    assert all(p.dtype in (torch.float16,torch.float32) for block in model.net.blocks for p in block.parameters()), "unexpected DiT parameter dtype"\n    for block in model.net.blocks: block.to("cpu")\n    torch.cuda.empty_cache()\n    print("SEOUL_DIT_BLOCK_HOST_STAGING_READY",len(model.net.blocks),flush=True)\n\'\'\')\n    ast.parse(s)\n    return s\n\ndef patch(root):\n    for rel,fn in ((PRIM,patch_primitive),(DIT,patch_dit),(BLOCK,patch_block),(LA,patch_la),(SCRIPT,patch_script)):\n        p=Path(root)/rel;p.write_text(fn(p.read_text()))\n\ndef parity(root):\n    import importlib.util,torch,torch.nn as nn\n    p=Path(root)/PRIM\n    spec=importlib.util.spec_from_file_location(\'real_prim\',p)\n    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)\n    torch.manual_seed(42)\n    with torch.no_grad(),torch.autocast(\'cuda\',dtype=torch.float16):\n        for dtype in (torch.float16,torch.float32):\n            for fmt in (\'sbhd\',\'bshd\'):\n                z=torch.randn(1027,2,4,128,device=\'cuda:0\',dtype=dtype)\n                if fmt==\'bshd\': z=z.transpose(0,1).contiguous()\n                f=torch.randn(1027,1,1,96,device=\'cuda:0\')\n                ref=m.apply_rotary_pos_emb(z.float(),f,tensor_format=fmt).to(dtype)\n                dst=z.clone();got=m.seoul_rope_inplace(dst,f,tensor_format=fmt)\n                assert got.data_ptr()==dst.data_ptr()\n                torch.testing.assert_close(got,ref,rtol=0,atol=0)\n                print(\'SEOUL_DIT_ROPE_PARITY_OK\',fmt,str(dtype),float((got-ref).abs().max()),flush=True)\n        tree=ast.parse((Path(root)/DIT).read_text())\n        cls=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name==\'GPT2FeedForward\')\n        import math\n        ns={\'torch\':torch,\'nn\':nn,\'math\':math}\n        exec(compile(ast.Module(body=[cls],type_ignores=[]),\'<pinned-feedforward>\',\'exec\'),ns)\n        ff=ns[\'GPT2FeedForward\'](128,512).eval().to(\'cuda:0\',dtype=torch.float16)\n        x=torch.randn(1,2057,128,device=\'cuda:0\',dtype=torch.float16)\n        ref=ff.layer2(ff.activation(ff.layer1(x)))\n        got=ff(x)\n        torch.testing.assert_close(got,ref,rtol=2e-3,atol=2e-3)\n        before={k:v.detach().cpu().clone() for k,v in ff.state_dict().items()}\n        ff.cpu().to(\'cuda:0\')\n        for k,v in ff.state_dict().items(): torch.testing.assert_close(v.cpu(),before[k],rtol=0,atol=0)\n        torch.testing.assert_close(ff(x),got,rtol=0,atol=0)\n        print(\'SEOUL_DIT_MLP_AND_WEIGHT_STAGING_PARITY_OK\',float((got-ref).abs().max()),flush=True)\nif __name__==\'__main__\':\n    import argparse\n    ap=argparse.ArgumentParser();ap.add_argument(\'root\');ap.add_argument(\'--patch\',action=\'store_true\');ap.add_argument(\'--parity\',action=\'store_true\')\n    a=ap.parse_args()\n    if a.patch: patch(a.root)\n    if a.parity: parity(a.root)\n'

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--root",type=Path,required=True)
    ap.add_argument("--phase",choices=("stage","smoke"),default="stage")
    args=ap.parse_args(); root=args.root
    check_token()
    gpu_preflight()
    root.mkdir(parents=True,exist_ok=True)
    if shutil.disk_usage(root).free<35*2**30 and not (root/"reason_cache.pt").is_file():
        raise RuntimeError("Insufficient free scratch for original weights; no inference")
    src,env=setup(root)
    # This changes only the internal causal temporal microbatch. The source
    # VAE already implements the 4-frame window and preserves the feature cache.
    # No changed input, latent shape, frame count, diffusion schedule, or guard.
    vae=src/"cosmos_predict2/_src/predict2/tokenizers/wan2pt1.py"
    marker=root/"vae4_observed"
    if not marker.exists():
        source=vae.read_text()
        old="        self.keep_encoder_cache = kwargs.get(\"keep_encoder_cache\", False)"
        assert source.count(old)==1
        source=source.replace(old,old+"\n        if os.environ.get(\"SEOUL_DUAL_T4\")==\"1\":\n            assert kwargs.get(\"temporal_window\")==4, kwargs.get(\"temporal_window\")\n            print(\"SEOUL_VAE_CAUSAL_WINDOW_4\", flush=True)")
        ast.parse(source); vae.write_text(source); marker.touch()
    # Exact source-level host cache copy, same FP32 weights/activations.
    helper=root/"vae_host_cache.py"
    helper.write_text(HOST_CACHE_HELPER)
    import importlib.util
    spec=importlib.util.spec_from_file_location("vae_host_cache",helper)
    adapter=importlib.util.module_from_spec(spec); spec.loader.exec_module(adapter)
    marker=root/"vae_host_cache_applied"
    if not marker.exists():
        source=adapter.patch_source(vae.read_text())
        vae.write_text(source); marker.touch()
    env["SEOUL_VAE_HOST_CACHE"]="1"
    env["PYTORCH_CUDA_ALLOC_CONF"]="expandable_segments:True"
    # Actual native Wan weights, real T4, small synthetic input only.
    # Abort before the benchmark on any mismatch; no substitute output.
    run([sys.executable,helper,vae],env=env,cwd=src)
    # Preserve original warp group normalization, bounded one-frame GPU workspace.
    warp_helper=root/"warp_microbatch.py"
    warp_helper.write_text(WARP_HELPER)
    if not (root/"warp_microbatch_applied").exists():
        run([sys.executable,warp_helper,src,"--patch"],env=env,cwd=src)
        (root/"warp_microbatch_applied").touch()
    run([sys.executable,warp_helper,src,"--parity","cuda:0"],env=env,cwd=src)
    # Bound DiT rotary/MLP temporaries and stage exact learned blocks on host.
    dit_helper=root/"dit_memory.py"
    dit_helper.write_text(DIT_HELPER)
    if not (root/"dit_memory_applied").exists():
        run([sys.executable,dit_helper,src,"--patch"],env=env,cwd=src)
        (root/"dit_memory_applied").touch()
    run([sys.executable,dit_helper,src,"--parity"],env=env,cwd=src)
    resident_helper=root/"resident_patch.py"
    resident_helper.write_text('"""Attempt 7: explicit resident FP16 blocks and strict measured attention.\nApplies only to the known attempt-6 patched source; never changes checkpoints,\nconditioning, resolution, steps, CFG, safety or VAE paths. Diagnostic only.\n"""\nimport ast\nfrom pathlib import Path\nBASE=\'cosmos_predict2/_src/predict2/\'\nLA=BASE+\'networks/minimal_v4_dit_warp_ref_LA.py\'\nDIT=BASE+\'networks/minimal_v4_dit.py\'\nMODEL=BASE+\'models/video2world_model_rectified_flow_warp_ref.py\'\n\ndef replace(s,a,b):\n    assert s.count(a)==1, (a[:100],s.count(a))\n    return s.replace(a,b)\n\ndef patch(root):\n    root=Path(root)\n    la=(root/LA).read_text()\n    start=la.index(\'        for i, block in enumerate(self.blocks):\\n            if torch.is_grad_enabled(): raise RuntimeError("Seoul block staging is inference-only")\')\n    end=la.index(\'            if intermediate_feature_ids\',start)\n    la=la[:start]+\'\'\'        # Keep the real learned FP16 blocks on device for the entire denoise stage.\n        if torch.is_grad_enabled(): raise RuntimeError("Resident test is inference only")\n        import time\n        device=x_B_T_H_W_D.device\n        assert device.type == "cuda"\n        if any(p.device != device for p in self.blocks.parameters()):\n            torch.cuda.empty_cache()\n            self.blocks.to(device=device)\n            torch.cuda.synchronize(device)\n            print("SEOUL_RESIDENT_BLOCKS_READY",sum(p.numel()*p.element_size() for p in self.blocks.parameters()),torch.cuda.mem_get_info(device),flush=True)\n        assert all(p.device==device and p.dtype in (torch.float16,torch.float32) for p in self.blocks.parameters())\n        torch.cuda.synchronize(device)\n        started=time.perf_counter()\n        for i, block in enumerate(self.blocks):\n            with torch.autocast("cuda",dtype=torch.float16,cache_enabled=False):\n                x_B_T_H_W_D = block(\n                    x_B_T_H_W_D, t_embedding_B_T_D, context_input,\n                    rope_emb_L_1_1_D=rope_emb_L_1_1_D,\n                    adaln_lora_B_T_3D=adaln_lora_B_T_3D,\n                    extra_per_block_pos_emb=extra_pos_emb,\n                )\n            torch.cuda.synchronize(device)\n            print("SEOUL_RESIDENT_BLOCK",i+1,len(self.blocks),round(time.perf_counter()-started,3),torch.cuda.max_memory_allocated(device),flush=True)\n\'\'\' + la[end:]\n    dit=(root/DIT).read_text()\n    dit=replace(dit,\'\'\'        with sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):\n            result_B_H_S_D = torch.nn.functional.scaled_dot_product_attention(\n                q_B_H_S_D, k_B_H_S_D, v_B_H_S_D, attn_mask=attn_mask\n            )\'\'\',\'\'\'        # Refuse non-FP16 input rather than silently using a slower or changed route.\n        assert q_B_H_S_D.dtype == k_B_H_S_D.dtype == v_B_H_S_D.dtype == torch.float16\n        import time\n        dev=q_B_H_S_D.device\n        torch.cuda.synchronize(dev)\n        st=time.perf_counter()\n        with sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):\n            assert not torch.backends.cuda.math_sdp_enabled()\n            result_B_H_S_D = torch.nn.functional.scaled_dot_product_attention(\n                q_B_H_S_D, k_B_H_S_D, v_B_H_S_D, attn_mask=attn_mask\n            )\n        torch.cuda.synchronize(dev)\n        print("SEOUL_STRICT_SDPA_PROFILE",tuple(q_B_H_S_D.shape),tuple(k_B_H_S_D.shape),str(q_B_H_S_D.dtype),round(time.perf_counter()-st,4),flush=True)\n        if not torch.isfinite(result_B_H_S_D).all().item():\n            raise FloatingPointError("non-finite efficient attention")\'\'\')\n    # Intentionally stop after exactly one full original paired CFG+schedule step.\n    mod=(root/MODEL).read_text()\n    mod=replace(mod,\'                print("SEOUL_DENOISE_STEP", step_idx+1, "memory", torch.cuda.memory_allocated(0), flush=True)\', \'\'\'                print("SEOUL_DENOISE_STEP", step_idx+1, "memory", torch.cuda.memory_allocated(0), flush=True)\n                if step_idx==0:\n                    raise RuntimeError("SEOUL_RESIDENT_PROBE_COMPLETE_NO_VIDEO")\'\'\')\n    for rel,src in ((LA,la),(DIT,dit),(MODEL,mod)):\n        ast.parse(src,filename=rel)\n        (root/rel).write_text(src)\n    print(\'SEOUL_RESIDENT_PROBE_PATCH_STATIC_OK\')\n\nif __name__==\'__main__\':\n    import sys\n    patch(sys.argv[1])\n')
    marker=root/"resident_profile_applied"
    if not marker.exists():
        run([sys.executable,resident_helper,src],env=env,cwd=src)
        marker.touch()
    dual_helper=root/"dual_cfg_patch.py"
    dual_helper.write_text('"""First-step-only two independent resident DiT CFG branches.\nApplies after resident_patch.py. Keeps original CFG arithmetic and timestep,\noriginal weights, safety and input pipeline. No claims of full-video parity.\n"""\nimport ast\nfrom pathlib import Path\nfrom resident_patch import replace\nBASE=\'cosmos_predict2/_src/predict2/\'\nLA=BASE+\'models/video2world_model_rectified_flow_warp_ref_LA.py\'\nDIT=BASE+\'networks/minimal_v4_dit.py\'\n\ndef patch(root):\n    root=Path(root)\n    p=root/LA;s=p.read_text()\n    s=replace(s,\'\'\'        condition: Text2WorldCondition,\n    ) -> DenoisePrediction:\n        """Denoise with warped video, reference image, and LA frame conditioning.\'\'\',\'\'\'        condition: Text2WorldCondition,\n        *, seoul_branch_net=None,\n    ) -> DenoisePrediction:\n        """Denoise with warped video, reference image, and LA frame conditioning.\'\'\')\n    s=replace(s,\'\'\'        net_output_B_C_T_H_W = self.net(\n            x_B_C_T_H_W=xt_B_C_T_H_W.to(**self.tensor_kwargs),\n            timesteps_B_T=timesteps_B_T,\n            **condition_dict,\n        ).float()\'\'\',\'\'\'        if seoul_branch_net is None:\n            net_output_B_C_T_H_W = self.net(\n                x_B_C_T_H_W=xt_B_C_T_H_W.to(**self.tensor_kwargs),\n                timesteps_B_T=timesteps_B_T,\n                **condition_dict,\n            ).float()\n        else:\n            target=next(seoul_branch_net.parameters()).device\n            caller=xt_B_C_T_H_W.device\n            def move(value):\n                if isinstance(value,torch.Tensor): return value.to(target,non_blocking=False)\n                if isinstance(value,dict): return {k:move(v) for k,v in value.items()}\n                if isinstance(value,tuple): return tuple(move(v) for v in value)\n                if isinstance(value,list): return [move(v) for v in value]\n                return value\n            with torch.cuda.device(target),torch.autocast("cuda",dtype=torch.float16,cache_enabled=False):\n                out=seoul_branch_net(\n                    x_B_C_T_H_W=xt_B_C_T_H_W.to(device=target,dtype=self.precision),\n                    timesteps_B_T=move(timesteps_B_T), **move(condition_dict),\n                ).float()\n                torch.cuda.synchronize(target)\n            net_output_B_C_T_H_W=out.to(caller,non_blocking=False)\'\'\')\n    before=\'\'\'        else:\n            def velocity_fn(noise: torch.Tensor, noise_x: torch.Tensor, timestep: torch.Tensor) -> torch.Tensor:\n                cond_v = self.denoise(noise, noise_x, timestep, condition)\n                uncond_v = self.denoise(noise, noise_x, timestep, uncondition)\n                velocity_pred = uncond_v + guidance * (cond_v - uncond_v)\n                return velocity_pred\'\'\'\n    after=\'\'\'        else:\n            # Condition tensors are finalized on GPU0; original VAE is idle on GPU1.\n            # Device-only staging outside denoising, not per layer or per step.\n            import copy, time\n            from concurrent.futures import ThreadPoolExecutor\n            from torch.nn.attention import sdpa_kernel, SDPBackend\n            assert not self.training and not self.net.is_context_parallel_enabled\n            assert self.precision==torch.float16 and torch.cuda.device_count()==2\n            wan=self.tokenizer.model\n            assert str(wan.device)=="cuda:1" and wan.dtype==torch.float32\n            # Diagnostic terminates after step 1. Host cache remains untouched and\n            # VAE has no consumers until decoder would run; no video may be written.\n            wan.model.to("cpu")\n            torch.cuda.empty_cache()\n            # Copy only the learned net, not the guardrails, VAE, scheduler or encoder.\n            # Copy while large blocks are on host, then place each on target GPU.\n            net1=copy.deepcopy(self.net).to("cuda:1").eval()\n            self.net.to("cuda:0")\n            for j,net in enumerate((self.net,net1)):\n                assert all(p.device==torch.device(f"cuda:{j}") and p.dtype in (torch.float16,torch.float32) for p in net.parameters())\n                print("SEOUL_DUAL_CFG_RESIDENT",j,sum(p.numel()*p.element_size() for p in net.parameters()),torch.cuda.mem_get_info(j),flush=True)\n            assert len(self.net.blocks)==len(net1.blocks)==28\n            # Enter backend context once, outside workers. No thread races on global SDPA flags.\n            def velocity_fn(noise: torch.Tensor, noise_x: torch.Tensor, timestep: torch.Tensor) -> torch.Tensor:\n                start=time.perf_counter()\n                def branch(item):\n                    net,cond=item\n                    with torch.inference_mode(),torch.cuda.device(0):\n                        return self.denoise(noise,noise_x,timestep,cond,seoul_branch_net=net)\n                with sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):\n                    with ThreadPoolExecutor(max_workers=2) as pool:\n                        cond_v,uncond_v=pool.map(branch,((self.net,condition),(net1,uncondition)))\n                torch.cuda.synchronize(0);torch.cuda.synchronize(1)\n                assert cond_v.device==uncond_v.device==noise_x.device\n                assert torch.isfinite(cond_v).all() and torch.isfinite(uncond_v).all()\n                velocity_pred = uncond_v + guidance * (cond_v - uncond_v)\n                print("SEOUL_DUAL_CFG_PAIRED_SECONDS",time.perf_counter()-start,flush=True)\n                return velocity_pred\'\'\'\n    s=replace(s,before,after);ast.parse(s);p.write_text(s)\n    p=root/DIT;s=p.read_text()\n    s=replace(s,\'\'\'        with sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):\n            assert not torch.backends.cuda.math_sdp_enabled()\n            result_B_H_S_D = torch.nn.functional.scaled_dot_product_attention(\n                q_B_H_S_D, k_B_H_S_D, v_B_H_S_D, attn_mask=attn_mask\n            )\'\'\',\'\'\'        assert not torch.backends.cuda.math_sdp_enabled()\n        assert torch.backends.cuda.mem_efficient_sdp_enabled()\n        result_B_H_S_D = torch.nn.functional.scaled_dot_product_attention(\n            q_B_H_S_D, k_B_H_S_D, v_B_H_S_D, attn_mask=attn_mask\n        )\'\'\')\n    ast.parse(s);p.write_text(s)\n    print(\'SEOUL_DUAL_CFG_PATCH_STATIC_OK; one real paired scheduler step, no video\')\nif __name__==\'__main__\':\n    import sys\n    patch(sys.argv[1])\n')
    dual_marker=root/"dual_cfg_profile_applied"
    if not dual_marker.exists():
        run([sys.executable,dual_helper,src],env=env,cwd=src)
        dual_marker.touch()
    # Determine the exact negative prompt from pinned source, never replace a prompt.
    tree=ast.parse((src/"scripts/inference_ar.py").read_text())
    negative=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="_DEFAULT_NEGATIVE_PROMPT" for t in n.targets))
    prompt_file=root/"prompts.json";prompt_file.write_text(json.dumps([PROMPT,negative]))
    # Real text guardrail on original user benchmark prompt. Final generation repeats every official guardrail.
    gate="""import sys,json
from cosmos_predict2._src.imaginaire.auxiliary.guardrail.common import presets
prompts=json.load(open(sys.argv[1]))
g=presets.create_text_guardrail_runner(offload_model_to_cpu=True)
assert [type(x).__name__ for x in g.safety_models]==['Blocklist','Qwen3Guard']
assert presets.run_text_guardrail(prompts[0],g), 'original prompt rejected or safety failed'
print("SEOUL_REAL_TEXT_GUARD_PASSED",flush=True)
"""
    saved=Path("/kaggle/working/seoul_t4_guarded/native_reason1_cache.pt")
    ledger=saved.with_suffix(".sha256")
    cache=root/"reason_cache.pt"
    if not cache.is_file() and saved.is_file() and ledger.is_file():
        assert sha(saved)==ledger.read_text().strip(), "staged native cache SHA mismatch"
        shutil.copy2(saved,cache)
    if not cache.is_file():
        run([sys.executable,"-c",gate,prompt_file],env=env,cwd=src)
        run([sys.executable,root/"staged_reason1.py","--prompts",prompt_file,"--output",root/"reason_cache.pt"],env=env,cwd=src)
        saved.parent.mkdir(parents=True,exist_ok=True)
        tmp=saved.with_suffix(".tmp")
        shutil.copy2(cache,tmp)
        os.replace(tmp,saved)
        ledger.write_text(sha(saved))
        print("SEOUL_STAGE1_EMBEDDINGS_SAVED",ledger.read_text(),flush=True)
    validate="""import sys,json,torch
p=torch.load(sys.argv[1],weights_only=True,map_location='cpu')
prompts=json.load(open(sys.argv[2]))
assert p['repo']=='nvidia/Cosmos-Reason1-7B' and p['revision']=='3210bec0495fdc7a8d3dbb8d58da5711eab4b423' and p['precision']=='fp16'
assert set(p['embeddings'])==set(prompts)
for x in p['embeddings'].values(): assert x.shape==(1,512,100352) and x.dtype==torch.float16 and x.isfinite().all()
print('SEOUL_REAL_NATIVE_CACHE_VALIDATED',flush=True)
"""
    run([sys.executable,"-c",validate,cache,prompt_file],env=env,cwd=src)
    if args.phase=="stage": return
    # Guarded end-to-end original SWM01. No unconstrained outputs are delivered.
    fetch="""import sys
from huggingface_hub import snapshot_download
p=snapshot_download('naver-ai/seoul-world-model',revision=sys.argv[1],allow_patterns=['model.pt','swm_sample/**'],token=False)
print(p)
"""
    snap=Path(subprocess.check_output([sys.executable,"-c",fetch,SEOUL_REV],env=env,cwd=src,text=True).strip().splitlines()[-1])
    ckpt=snap/"model.pt";assert sha(ckpt)=="35eba105d762868fa13c3709cf8aea3d4458dafb16203ce976b52082d134ed1f"
    data=snap/"swm_sample"; assert data.is_dir()
    out=root/"SWM01_upstream_private";out.mkdir(exist_ok=True)
    env.update(DATA_DIR=str(data),CKPT=str(ckpt),TRAJECTORY="straight",START_FRAME="route_00",PROMPT=PROMPT,
        SPEED="0.12",TURN_DEG="20",TURN_RATE="2.0",GROUP_TOL="2.0",SEOUL_REASON1_CACHE=str(root/"reason_cache.pt"))
    cmd=[sys.executable,"-m","torch.distributed.run","--nproc_per_node=1","--master_port=13337","-m","scripts.inference_ar",
        "--config=cosmos_predict2/_src/predict2/configs/video2world/config.py","--guidance=7.0","--num-steps=35","--n-samples=1","--num-chunks=2",
        "--fps=10","--seed=42",f"--output-dir={out}","--la-mode=normal","--","experiment=predict2_generate",
        f"checkpoint.load_path={ckpt}","checkpoint.strict_resume=True","model.config.precision=float16","model.config.ema.enabled=False","model.config.tokenizer.temporal_window=4","job.wandb_mode=disabled"]
    print("SEOUL_REQUESTED_VAE_CAUSAL_WINDOW",4,flush=True)
    started=time.monotonic()
    # The upstream guardrail checks must execute before any video is saved.
    run(cmd,env=env,cwd=src)
    video=out/"output.mp4";assert video.is_file() and video.stat().st_size>0
    probe=json.loads(subprocess.check_output(["ffprobe","-v","error","-count_frames","-show_streams","-of","json",str(video)],text=True))
    streams=probe["streams"];v=next(s for s in streams if s["codec_type"]=="video")
    assert (v["width"],v["height"])==(1280,704) and int(v["nb_read_frames"])==149
    assert v["avg_frame_rate"]=="10/1" and not any(s["codec_type"]=="audio" for s in streams)
    evidence=Path("/kaggle/working/seoul_t4_guarded/SWM01");evidence.mkdir(exist_ok=True,parents=True)
    shutil.copy2(video,evidence/"output.mp4")
    row={"case_id":"SWM01","prompt":PROMPT,"source_pin":PIN,"model_revision":SEOUL_REV,"reason_revision":REASON_REV,"compatibility_patch":CANDIDATE,
        "vae_temporal_window":4,"vae_feature_cache":"cpu_exact_fp32","warp_microbatch":1,"warp_normalization_group":154,"dit_rotary_token_window":512,"dit_mlp_token_window":1024,"dit_block_cpu_staging":True,"seed":42,"guidance":7,"steps":35,"resolution":[1280,704],"frames":149,"fps":10,"trajectory":"straight","start_frame":"route_00",
        "speed":0.12,"turn_deg":20,"turn_rate":2.0,"sha256":sha(evidence/"output.mp4"),"seconds":time.monotonic()-started,
        "status":"native_guarded_pending_review"}
    (evidence/"result.json").write_text(json.dumps(row,indent=2))
    print("SEOUL_SW01_CANDIDATE_REVIEW_REQUIRED",row["sha256"],row["seconds"],flush=True)
if __name__=="__main__": main()
