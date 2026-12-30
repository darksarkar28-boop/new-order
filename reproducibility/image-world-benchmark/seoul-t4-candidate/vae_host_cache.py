"""Exact storage-only adaptation of Wan2.1 causal feature cache."""
import ast
from pathlib import Path

def patch_source(source):
    helper="""CACHE_T = 2

def _seoul_cache_copy(x):
    # Blocking copy, same dtype/values; existing operators restore device.
    if os.environ.get("SEOUL_VAE_HOST_CACHE") == "1":
        return x.detach().to("cpu", copy=True)
    return x.clone()
"""
    rules=[
        ("CACHE_T = 2", helper.rstrip(), 1),
        ("cache_x = x[:, :, -CACHE_T:, :, :].clone()", "cache_x = _seoul_cache_copy(x[:, :, -CACHE_T:, :, :])", 6),
        ("cache_x = x[:, :, -1:, :, :].clone()", "cache_x = _seoul_cache_copy(x[:, :, -1:, :, :])", 1),
        ("feat_cache[idx] = x.clone()", "feat_cache[idx] = _seoul_cache_copy(x)", 1),
        ("torch.cat([feat_cache[idx][:, :, -1:, :, :], x], 2)", "torch.cat([feat_cache[idx][:, :, -1:, :, :].to(x.device), x], 2)", 1),
    ]
    for before,after,count in rules:
        assert source.count(before)==count,(before,source.count(before),count)
        source=source.replace(before,after)
    ast.parse(source)
    return source

def gpu_parity(source_path):
    import os,torch,time,torch.nn as nn,torch.nn.functional as F
    from einops import rearrange
    from huggingface_hub import hf_hub_download
    raw=Path(source_path).read_text()
    nodes=ast.parse(raw)
    names={'_seoul_cache_copy','CausalConv3d','RMS_norm','Upsample','Resample','ResidualBlock','AttentionBlock','Encoder3d','Decoder3d','count_conv3d','WanVAE_'}
    chosen=[n for n in nodes.body if isinstance(n,(ast.ClassDef,ast.FunctionDef)) and n.name in names]
    assert len(chosen)==len(names)
    ns={'torch':torch,'nn':nn,'F':F,'rearrange':rearrange,'CACHE_T':2,'os':os}
    exec(compile(ast.Module(body=chosen,type_ignores=[]),'<pinned-wan-hostcache>','exec'),ns)
    ckpt=hf_hub_download('Wan-AI/Wan2.1-T2V-1.3B','Wan2.1_VAE.pth',revision='37ec512624d61f7aa208f7ea8140a131f93afc9a',token=False)
    with torch.device('meta'):
        model=ns['WanVAE_'](dim=96,z_dim=16,dim_mult=[1,2,4,4],num_res_blocks=2,attn_scales=[],temperal_downsample=[False,True,True],dropout=0.0,temporal_window=4)
    weights=torch.load(ckpt,map_location='cpu',weights_only=True,mmap=True)
    result=model.load_state_dict(weights,strict=True,assign=True)
    assert not result.missing_keys and not result.unexpected_keys and len(model.state_dict())==194
    model=model.to(device='cuda:1',dtype=torch.float32).eval().requires_grad_(False);del weights
    torch.manual_seed(42)
    x=torch.rand(1,3,17,32,48,device='cuda:1')*2-1
    with torch.inference_mode():
        os.environ['SEOUL_VAE_HOST_CACHE']='0'
        ref=model.encode(x,[0.,1.]); recon=model.decode(ref,[0.,1.])
        os.environ['SEOUL_VAE_HOST_CACHE']='1'
        got=model.encode(x,[0.,1.])
        actual=model.decode(got,[0.,1.])
        for a,b in ((ref,got),(recon,actual)):
            assert a.shape==b.shape and torch.isfinite(b).all()
            torch.testing.assert_close(a,b,rtol=1e-3,atol=1e-3)
        # Verify real device migration separately including immutable storage and values.
        p=torch.randn(1,8,2,4,4,device='cuda:1')
        c=ns['_seoul_cache_copy'](p)
        assert c.device.type=='cpu' and c.dtype==p.dtype
        torch.testing.assert_close(c.to(p.device),p,rtol=0,atol=0)
        print('SEOUL_REAL_WAN_HOSTCACHE_GPU_PARITY_OK',tuple(got.shape),tuple(actual.shape),
            float((ref-got).abs().max()),float((recon-actual).abs().max()),flush=True)

if __name__=='__main__':
    import sys
    gpu_parity(sys.argv[1])
