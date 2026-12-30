"""Memory-bound the exact upstream forward warp, preserving group-wide depth normalization."""
import ast
from pathlib import Path

MODEL = 'cosmos_predict2/_src/predict2/models/video2world_model_rectified_flow_warp_ref.py'
WARP = 'cosmos_predict2/_src/predict2/models/gen3c_warping/forward_warp_utils_pytorch.py'
SCRIPT = 'scripts/inference_ar.py'
KEYS = ('src_frames','src_depths','src_w2cs','src_intrinsics','target_w2cs','mask_b1hw')

def replace(s, a, b, n=1):
    assert s.count(a)==n, (a,s.count(a),n)
    return s.replace(a,b)

HELPER = '''
def seoul_grouped_forward_warp(frames, masks, depths, src, tgt, intrinsics, device, group_size, micro=1):
    """Use original FP32 warp operations and preserve its group-wide log-depth max."""
    n=frames.shape[0]
    rendered=[]
    valid=[]
    tf32=torch.backends.cuda.matmul.allow_tf32
    torch.backends.cuda.matmul.allow_tf32=False
    try:
        with torch.autocast("cuda",enabled=False):
            for start in range(0,n,group_size):
                end=min(start+group_size,n)
                peaks=[]
                for i in range(start,end,micro):
                    j=min(i+micro,end)
                    d=torch.clamp(torch.nan_to_num(depths[i:j].to(device).float(),nan=1e4),min=0,max=1e4)
                    k=intrinsics[i:j].to(device).float()
                    p=compute_transformed_points(d,src[i:j].to(device).float(),tgt[i:j].to(device).float(),k,True,k)
                    peaks.append(torch.log1p(torch.clamp(p[:,:,:,2,0].unsqueeze(1),min=0)).max())
                    del d,k,p
                shared_peak=torch.stack(peaks).max()
                for i in range(start,end,micro):
                    j=min(i+micro,end)
                    k=intrinsics[i:j].to(device).float()
                    w,m,_,_=forward_warp(
                        frame1=frames[i:j].to(device).float(),mask1=masks[i:j].to(device).float(),
                        depth1=depths[i:j].to(device).float(),transformation1=src[i:j].to(device).float(),
                        transformation2=tgt[i:j].to(device).float(),intrinsic1=k,intrinsic2=k,
                        is_image=True,is_depth=True,seoul_log_depth_max=shared_peak)
                    rendered.append(w.cpu());valid.append(m.cpu())
                    del w,m,k
                del shared_peak,peaks
    finally:
        torch.backends.cuda.matmul.allow_tf32=tf32
    return torch.cat(rendered,0),torch.cat(valid,0)
'''

def patch_warp(s):
    s=replace(s,'    boundary_mask=None,\n)', '    boundary_mask=None,\n    seoul_log_depth_max=None,\n)')
    s=replace(s,'warped_frame2, mask2 = bilinear_splatting(frame1, mask1, trans_depth1, flow12, None, is_image=is_image)',
        'warped_frame2, mask2 = bilinear_splatting(frame1, mask1, trans_depth1, flow12, None, is_image=is_image, seoul_log_depth_max=seoul_log_depth_max)')
    s=replace(s,'    depth_weight_scale=50,\n)', '    depth_weight_scale=50,\n    seoul_log_depth_max=None,\n)')
    s=replace(s,'exponent = log_depth1 / (log_depth1.max() + 1e-7) * depth_weight_scale',
        'exponent = log_depth1 / ((log_depth1.max() if seoul_log_depth_max is None else seoul_log_depth_max) + 1e-7) * depth_weight_scale')
    s += '\n'+HELPER
    ast.parse(s)
    return s

def patch_model(s):
    # Keep original 154-frame grouping, process one frame at a time on same GPU.
    a=s.index('        # Process in GPU-only chunks\n')
    b=s.index('        # Concat and reshape:',a)
    s=s[:a]+'''        if device.type != "cuda":
            raise RuntimeError("Seoul warp must execute on GPU")
        from cosmos_predict2._src.predict2.models.gen3c_warping.forward_warp_utils_pytorch import seoul_grouped_forward_warp
        warped_flat, mask_flat2 = seoul_grouped_forward_warp(
            frames_flat, mask_flat, depths_flat, src_w2cs_flat, tgt_w2cs_flat, intrinsics_flat,
            device, chunk_size, micro=1)
        print("SEOUL_WARP_MICROBATCH_COMPLETE", B, T, chunk_size, flush=True)

'''+s[b:]
    for k in KEYS:
        a=f'data_batch["{k}"].to(device).float()'
        s=replace(s,a,f'data_batch["{k}"].to("cpu").float()')
    s=replace(s,'        warped_flat = torch.cat(rendered_chunks, dim=0)             # [B*T, 3, H, W]\n','')
    s=replace(s,'            mask_flat2 = torch.cat(mask_chunks, dim=0).float()          # [B*T, 1, H, W]\n','')
    # Keep original framewise 8x8 pooling GPU FP32; only stage a frame at a time.
    s=replace(s,'''            mask_lat = mask_bt.reshape(
                B, T, 1, H // spatial_ds, spatial_ds, W // spatial_ds, spatial_ds
            ).mean(dim=(4, 6))''','''            mask_lat = torch.cat([
                mask_bt[:, t:t+1].to(device).reshape(
                    B, 1, 1, H // spatial_ds, spatial_ds, W // spatial_ds, spatial_ds
                ).mean(dim=(4, 6)).cpu() for t in range(T)
            ], dim=1)''')
    s=replace(s,'                warped_video = warped_video.to(device=latent_state.device)',
        '                warped_video = warped_video.to("cpu")')
    s=replace(s,'                    warped_latents = self.tokenizer.encode(warped_video_normalized)',
        '                    warped_latents = self.tokenizer.encode(warped_video_normalized).to(latent_state.device)')
    ast.parse(s)
    return s

def patch_script(s):
    # Prevent initial blanket device transfer from retaining huge warp-only inputs on GPU0.
    s=replace(s,'        data_batch = misc.to(data_batch, device="cuda")',
        '        warp_host = {k: data_batch.pop(k) for k in '+repr(KEYS)+' if k in data_batch}\n        data_batch = misc.to(data_batch, device="cuda")\n        data_batch.update(warp_host)\n        del warp_host')
    # Diagnostic visualization reproduces original 32-frame group, also in exact microbatches.
    a=s.index('    outs = []\n    for i in range(0, T, 32):')
    b=s.index('    u8 = ',a)
    s=s[:a]+'''    from cosmos_predict2._src.predict2.models.gen3c_warping.forward_warp_utils_pytorch import seoul_grouped_forward_warp
    warped, _ = seoul_grouped_forward_warp(sf, torch.ones(1,1,H,W).expand(T,-1,-1,-1),
        sd,sw,tw,si,dev,32,micro=1)
'''+s[b:]
    ast.parse(s)
    return s

def patch(root):
    for rel,func in ((WARP,patch_warp),(MODEL,patch_model),(SCRIPT,patch_script)):
        p=Path(root)/rel
        p.write_text(func(p.read_text()))

def parity(source,device,full=False):
    import importlib.util,torch
    spec=importlib.util.spec_from_file_location('actual_warp',Path(source)/WARP)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    torch.manual_seed(42)
    n,h,w=(2,704,1280) if full else (5,32,48)
    f=torch.rand(n,3,h,w)*2-1
    d=torch.rand(n,1,h,w)*10+1
    # Depth range deliberately differs by frame; shrinking group max is incorrect.
    d[-1]*=12
    mask=(torch.rand(n,1,h,w)>0.1).float()
    src=torch.eye(4).repeat(n,1,1)
    tgt=src.clone();tgt[:,0,3]=torch.linspace(-0.15,0.2,n);tgt[:,2,3]=0.25
    k=torch.tensor([[float(w),0.,w/2],[0.,float(h),h/2],[0.,0.,1.]]).repeat(n,1,1)
    tf32=torch.backends.cuda.matmul.allow_tf32
    torch.backends.cuda.matmul.allow_tf32=False
    try:
        with torch.no_grad(),torch.autocast("cuda",enabled=False):
            expected,em,_,_=m.forward_warp(f.to(device),mask.to(device),d.to(device),src.to(device),
                tgt.to(device),k.to(device),k.to(device),is_image=True,is_depth=True)
            got,gm=m.seoul_grouped_forward_warp(f,mask,d,src,tgt,k,device,154,micro=1)
            assert got.shape==expected.shape and torch.isfinite(got).all()
            torch.testing.assert_close(got,expected.cpu(),rtol=1e-3,atol=1e-3)
            torch.testing.assert_close(gm,em.cpu(),rtol=0,atol=0)
            print("SEOUL_WARP_GROUP_NORMALIZATION_PARITY_OK",device,tuple(got.shape),float((got-expected.cpu()).abs().max()),float((gm-em.cpu()).abs().max()),flush=True)
    finally: torch.backends.cuda.matmul.allow_tf32=tf32

if __name__=='__main__':
    import argparse
    a=argparse.ArgumentParser();a.add_argument('root');a.add_argument('--patch',action='store_true');a.add_argument('--parity')
    q=a.parse_args()
    if q.patch: patch(q.root)
    if q.parity:
        parity(q.root,q.parity)
        if q.parity.startswith('cuda'): parity(q.root,q.parity,full=True)
