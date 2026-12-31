# Official Direct3D-V3 1.1 albedo checkpoint on exact finished 1024 geometry.
# This is model-native color prediction and UV baking, not projected RGB or post-colored clay.
import gc, math, types, inspect
import torch, numpy as np, trimesh
from PIL import Image
from safetensors import safe_open
from torch.nn.attention import sdpa_kernel, SDPBackend
from direct3d import Direct3DV3Pipeline
from direct3d.models.sparse_dit import SparseDiT
from direct3d.texture.surface import Surface
from direct3d.texture.bake import bake_texture
from direct3d.utils.image import prepare_texture_image
from direct3d.schedulers import x0_prediction_sampler as sam
from dual_geometry import _dual_forward
TEX=WORK/'native_texture_1024';TEX.mkdir(exist_ok=True)
d0,d1=torch.device('cuda:0'),torch.device('cuda:1')
TEX_WEIGHT='eda525e125fe5af79297b2767462d0e17fc9af3489f24558ea490741614e5493'
TEX_CONFIG='479aecc46cbf78ecaefa6896c272bcfbc0503508'
TEX_SETTINGS=dict(texture_resolution=1024,texture_size=4096,num_inference_steps=15,guidance_scale=2.0,time_shift=2.0,seed=2026)
def tex_status(s,**extra):
    atomic(TEX/'status.json',dict(status=s,settings=TEX_SETTINGS,source_revision=SOURCE_REV,model_revision=MODEL_REV,**extra));print('TEXTURE_STATUS',s,extra,flush=True)
def ts(t):
    return hashlib.sha256(t.detach().contiguous().cpu().numpy().tobytes()).hexdigest()
def install():
    run([sys.executable,'-m','pip','install','--no-deps','xatlas==0.0.11','opencv-python-headless'])
    source=TMP/'nvdiffrast';repo_fetch('https://github.com/NVlabs/nvdiffrast.git','253ac4fcea7de5f396371124af597e6cc957bfae',source)
    run([sys.executable,'-m','pip','install','--no-build-isolation','--no-deps',str(TMP/'direct3d/third_party/texture_voxelization'),str(source)])
    import direct3d_texture_voxelization, xatlas, cv2
    import nvdiffrast.torch as dr
    with torch.cuda.device(d0):
        ctx=dr.RasterizeCudaContext(device=d0)
        tri=torch.tensor([[[-.8,-.8,0.,1.],[.8,-.8,0.,1.],[0.,.8,0.,1.]]],device=d0)
        faces=torch.tensor([[0,1,2]],dtype=torch.int32,device=d0)
        raster,_=dr.rasterize(ctx,tri,faces,(64,64),grad_db=False)
        assert torch.isfinite(raster).all() and (raster[...,3]>0).any()
    tex_status('native_texture_dependencies_and_raster_verified')
def load_texture():
    mod=TMP/'official_albedo';mod.mkdir(exist_ok=True)
    folder='texture_transformers_1024'
    for n in ('config.json','model_index.json',folder+'/config.json',folder+'/model.safetensors'):
        hf_hub_download(MODEL_REPO,n,revision=MODEL_REV,local_dir=mod,token=False)
    ck=mod/folder/'model.safetensors';assert ck.stat().st_size==6291460884 and sha(ck)==TEX_WEIGHT
    b=(mod/folder/'config.json').read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==TEX_CONFIG
    assert sha(mod/'model_index.json')=='d2ce24989e8d0fc65222423b7e311bd2b8f8b440a10ae2de61e20f7b5a3e843d'
    pipe=Direct3DV3Pipeline.from_single_file(ck,config_repo=mod,image_encoder=str(ENC),torch_dtype=torch.float16,local_files_only=True,texture_only=True,texture_resolution=1024)
    cfg,m=pipe._texture_stage;assert cfg['resolution']==1024 and cfg['denoiser']['in_channels']==3 and cfg['sampling']['steps']==15 and cfg['sampling']['guidance_scale']==2.
    assert type(m) is SparseDiT and m.depth==22 and m.cam_decoder is None and hashlib.sha256(Path(inspect.getsourcefile(SparseDiT)).read_bytes()).hexdigest()=='ff4fb6fe11d2949938aace7d2e7d7da99347b100b673e471efebc6d9601ea829'
    assert all(p.device.type=='cpu' and p.dtype==torch.float16 for p in m.parameters())
    split=m.depth//2+1
    m.x_embedder.to(d0);m.t_embedder.to(d0)
    for i,b in enumerate(m.blocks):b.to(d0 if i<split else d1)
    m.decoder.to(d1);m._dual_devices=(d0,d1);m._dual_split=split;m._dual_telemetry={'first_forward_complete':False,'forward_count':0,'block_calls':[0,0],'decoder_calls':0}
    m.forward=types.MethodType(_dual_forward,m)
    counts=[0,0]
    for name,p in list(m.named_parameters())+list(m.named_buffers()):
        expected=d0 if name.startswith(('x_embedder.','t_embedder.')) or (name.startswith('blocks.') and int(name.split('.')[1])<split) else d1
        assert p.device==expected,(name,p.device,expected);counts[expected.index]+=p.numel()
    keys=list(m.decoder.state_dict());restored={}
    with safe_open(str(ck),framework='pt',device='cpu') as z:
        names=set(z.keys());prefix=next(p for p in ('','model.','model.model.') if all(p+'decoder.'+k in names for k in keys))
        for k in keys:restored[k]=z.get_tensor(prefix+'decoder.'+k).float();assert bool(torch.isfinite(restored[k]).all())
    m.decoder.float();m.decoder.load_state_dict(restored,strict=True)
    for k,v in m.decoder.state_dict().items():assert v.device==d1 and v.dtype==torch.float32 and torch.equal(v.cpu(),restored[k])
    num=sum(v.numel() for v in restored.values());del restored;gc.collect()
    original=m.decoder.forward
    @torch.inference_mode()
    def decoder(self,x,c,index,**kwargs):
        with torch.autocast('cuda',enabled=False),sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):
            raw=original(x.float(),c.float(),index,**kwargs);assert raw.dtype==torch.float32;return raw
    m.decoder.forward=types.MethodType(decoder,m.decoder)
    def bh(i):
        def hook(_m,_a,o):
            assert o.device==(d0 if i<split else d1) and torch.isfinite(o).all()
            m._dual_telemetry['block_calls'][0 if i<split else 1]+=1
        return hook
    for i,b in enumerate(m.blocks):b.register_forward_hook(bh(i))
    def dh(_m,_a,o):
        assert o.device==d1 and torch.isfinite(o).all();m._dual_telemetry['decoder_calls']+=1
    def mh(_m,_a,o):
        assert o.device==d0 and torch.isfinite(o).all();m._dual_telemetry['forward_count']+=1
    m.decoder.register_forward_hook(dh);m.register_forward_hook(mh)
    pipe.device=d0
    tex_status('native_albedo_weights_verified',checkpoint_sha256=TEX_WEIGHT,decoder_fp32_elements=num,device_split=counts)
    return pipe,cfg,m
def prep_sampler(mesh_sha,rgb_sha):
    # Load pristine native sampler from verified source file, injecting only
    # atomic save/resume after each completed albedo update (no equation changes).
    raw=Path(sam.__file__).read_bytes();assert hashlib.sha256(raw).hexdigest()=='2809e41970ed449d137b30da6eb46abe058efd47d25783bf5b4c5e9bfe9eeddc'
    p=TEX/'latest_latent.pt'
    def identity(index,cond,occupied,initial_rng,shape,patch_size,steps,guidance_scale,cfg_interval,clamp_range,time_shift):
        return dict(index=ts(index),cond=ts(cond),occupied=ts(occupied),initial_rng=initial_rng,shape=list(shape),patch_size=patch_size,steps=steps,guidance_scale=guidance_scale,cfg_interval=list(cfg_interval),clamp_range=list(clamp_range),time_shift=time_shift,mesh_sha=mesh_sha,rgb_sha=rgb_sha,weights=TEX_WEIGHT,model_revision=MODEL_REV,source_revision=SOURCE_REV)
    def load(meta,latents,generator):
        if not p.exists():return 0,latents
        ck=torch.load(p,map_location='cpu',weights_only=True)
        assert ck['identity']==meta and 0<int(ck['completed'])<=meta['steps'],'Texture step identity mismatch'
        assert ts(ck['latents'])==ck['latent_sha'] and ts(ck['rng'])==ck['rng_sha'] and torch.isfinite(ck['latents']).all() and list(ck['latents'].shape)==meta['shape']
        generator.set_state(ck['rng']);n=int(ck['completed']);print('ALBEDO_RESUME_VERIFIED',n,flush=True);return n,ck['latents'].to(latents.device)
    def save(meta,n,latents,generator):
        x=latents.detach().contiguous().cpu();rng=generator.get_state().cpu();assert torch.isfinite(x).all()
        tmp=p.with_suffix('.tmp')
        with tmp.open('wb') as f:
            torch.save(dict(identity=meta,completed=n,latents=x,rng=rng,latent_sha=ts(x),rng_sha=ts(rng)),f);f.flush();os.fsync(f.fileno())
        os.replace(tmp,p);print('ALBEDO_STEP_DURABLE',n,p.stat().st_size,flush=True)
        atomic(TEX/'progress.json',dict(completed=n,total=meta['steps']))
    source=raw.decode();old='    latents = torch.randn(shape, dtype=torch.float32, device=device, generator=generator)'
    assert source.count(old)==1;source=source.replace(old,'    initial_rng = tex_ts(generator.get_state()) if occupied is not None else None\n'+old)
    old='    for i in trange(steps, desc=f"{label} shape={shape}"):'
    new='''    start=0
    meta=None
    if occupied is not None:
        meta=tex_identity(latents_index,cond,occupied,initial_rng,shape,patch_size,steps,guidance_scale,cfg_interval,clamp_range,time_shift)
        start,latents=tex_load(meta,latents,generator)
    print("TEXTURE_PATCH_COUNT",num_patches,flush=True)
    for i in trange(start,steps,initial=start,total=steps,desc=f"{label} shape={shape}"):'''
    assert source.count(old)==1;source=source.replace(old,new)
    old='        if on_sampling_step is not None:\n            on_sampling_step(resolution, i + 1, steps)'
    assert source.count(old)==1;source=source.replace(old,'        if meta is not None:tex_save(meta,i+1,latents,generator)\n'+old)
    sam.__dict__.update(tex_ts=ts,tex_identity=identity,tex_load=load,tex_save=save)
    exec(compile(source,'native_albedo_sampler_resume','exec'),sam.__dict__)
def main():
    # Interim native 1024 mesh is complete; texture conditioning uses original RGB foreground.
    rr=json.loads((WORK/'stage_1024_result.json').read_text())
    path=WORK/'minotaur_1024_2m.glb';assert sha(path)==rr['practical']['sha256']
    rgb=WORK/'rgb_foreground.png';rgb_sha=sha(rgb)
    mesh=trimesh.load(path,force='mesh',process=False);assert len(mesh.faces)==rr['practical']['triangles']
    tex_status('input_geometry_and_rgb_verified',mesh_sha256=sha(path),rgb_sha256=rgb_sha,faces=len(mesh.faces))
    install()
    for i in (0,1):
        with torch.cuda.device(i):torch.cuda.empty_cache();torch.cuda.reset_peak_memory_stats(i)
    pipe,cfg,m=load_texture()
    with torch.cuda.device(d0):
        surface=Surface(mesh,d0,resolution=1024)
    n=len(surface.coords);assert n>0
    tex_status('native_surface_voxelization_complete',occupied_voxels=n)
    cache=TEX/'native_colors.npz'
    if cache.exists():
        with np.load(cache,allow_pickle=False) as z:
            assert str(z['mesh_sha'])==sha(path) and str(z['rgb_sha'])==rgb_sha and str(z['coords_sha'])==ts(surface.coords)
            colors=torch.as_tensor(z['colors'],device=d0);assert colors.shape==(n,3) and torch.isfinite(colors).all()
        print('ALBEDO_COLORS_RESTORED',flush=True)
    else:
        with Image.open(rgb) as im:pixels=prepare_texture_image(im,cfg['image_size'])
        with torch.cuda.device(d1):
            pipe._encoder.to(d1)
            with torch.autocast('cuda',dtype=pipe.dtype):
                context=pipe._encoder(pixels,cfg['image_size'])
            assert context.device==d1 and torch.isfinite(context).all();context=context.to(d0);pipe._encoder.cpu()
        prep_sampler(sha(path),rgb_sha)
        gen=torch.Generator(device=d0).manual_seed(TEX_SETTINGS['seed']);start=time.perf_counter()
        with torch.cuda.device(d0),torch.autocast('cuda',dtype=pipe.dtype),sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):
            colors=sam.sample_albedo(m,surface.coords,context,gen,resolution=1024,patch_size=cfg['denoiser']['patch_size'],steps=15,guidance_scale=2.,cfg_interval=cfg['sampling']['cfg_interval'],time_shift=2.)
        torch.cuda.synchronize(d0);torch.cuda.synchronize(d1)
        assert colors.shape==(n,3) and torch.isfinite(colors).all() and colors.min()>=0 and colors.max()<=1
        with cache.with_suffix('.tmp').open('wb') as f:np.savez_compressed(f,colors=colors.cpu().numpy(),mesh_sha=sha(path),rgb_sha=rgb_sha,coords_sha=ts(surface.coords))
        os.replace(cache.with_suffix('.tmp'),cache)
        tex_status('native_albedo_colors_complete',seconds=time.perf_counter()-start,colors_sha256=sha(cache),telemetry=m._dual_telemetry)
    del m,pipe;gc.collect()
    for i in (0,1):
        with torch.cuda.device(i):torch.cuda.empty_cache()
    tex_status('native_4k_uv_bake_started',faces=len(mesh.faces))
    start=time.perf_counter()
    with torch.cuda.device(d0):out=bake_texture(surface,colors,4096)
    assert len(out.faces)==len(mesh.faces) and out.visual.kind=='texture'
    for i in range(0,len(mesh.faces),65536):
        assert np.array_equal(out.vertices[out.faces[i:i+65536]],mesh.vertices[mesh.faces[i:i+65536]]),'Mesh changed in UV unwrap'
    mat=out.visual.material;im=mat.baseColorTexture;assert im.size==(4096,4096)
    a=np.asarray(im);assert a.ndim==3 and a.std()>5 and np.isfinite(a).all()
    tex=TEX/'minotaur_native_albedo_4096.png';im.save(tex)
    glb=TEX/'minotaur_1024_native_4k_albedo.glb';out.export(glb)
    reloaded=trimesh.load(glb,force='mesh',process=False)
    assert reloaded.visual.kind=='texture' and reloaded.visual.material.baseColorTexture.size==(4096,4096) and len(reloaded.faces)==len(out.faces)
    stats=dict(geometry_stage=1024,texture_resolution=1024,texture_size=4096,vertex_count=len(out.vertices),triangle_count=len(out.faces),glb_sha256=sha(glb),glb_bytes=glb.stat().st_size,albedo_sha256=sha(tex),albedo_bytes=tex.stat().st_size,rgb_input_sha256=rgb_sha,mesh_input_sha256=sha(path),weight_sha256=TEX_WEIGHT,bake_seconds=time.perf_counter()-start,color_std=float(a.std()))
    atomic(TEX/'result.json',stats)
    tex_status('complete_native_textured_glb',**stats)
try:main()
except Exception as e:
    tex_status('blocked_native_texture',error_type=type(e).__name__,error=scrub(e));raise
