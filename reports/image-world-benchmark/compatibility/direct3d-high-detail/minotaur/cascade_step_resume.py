# Exact upstream SDF sampler math remains unchanged. For stage 1536 only,
# atomically checkpoint the post-step latent and generator, then resume at exact t.
import hashlib, json, os, time, torch
from pathlib import Path
from direct3d.schedulers import x0_prediction_sampler as sampler
import direct3d.pipeline as pipeline_module

STEP_ROOT=WORK/'step_resume';STEP_ROOT.mkdir(exist_ok=True)
STEP_RESUME_START={}
STEP_META={}
def tensor_sha(t):
    t=t.detach().contiguous().cpu()
    return hashlib.sha256(t.numpy().tobytes()).hexdigest()
def step_identity(resolution,index,cond,initial_rng,shape,patch_size,steps,guidance_scale,cfg_interval,clamp_range,time_shift):
    return dict(resolution=resolution,shape=list(shape),index_sha256=tensor_sha(index),cond_sha256=tensor_sha(cond),
                initial_rng_sha256=initial_rng,patch_size=patch_size,steps=steps,guidance_scale=guidance_scale,
                cfg_interval=list(cfg_interval),clamp_range=list(clamp_range),time_shift=time_shift,
                model_revision=MODEL_REV,source_revision=SOURCE_REV,
                stage_weights_sha256=STAGE_WEIGHTS[resolution][1],
                input_state_sha256=json.loads((WORK/'stage_1024_result.json').read_text())['resume_state_sha256'],
                precision=SETTINGS['precision'])
def load_step(meta,latents,generator):
    r=meta['resolution'];p=STEP_ROOT/f'stage_{r}_latest.pt'
    if not p.exists():
        STEP_RESUME_START[r]=0;return 0,latents
    ck=torch.load(p,map_location='cpu',weights_only=True)
    assert ck['identity']==meta,'Step checkpoint identity mismatch; no automatic restart'
    n=int(ck['completed']);assert 0<n<=meta['steps']
    x=ck['latents'];assert list(x.shape)==meta['shape'] and x.dtype==latents.dtype and bool(torch.isfinite(x).all())
    assert tensor_sha(x)==ck['latent_sha256'] and tensor_sha(ck['rng'])==ck['rng_sha256']
    generator.set_state(ck['rng'])
    STEP_RESUME_START[r]=n
    print('STEP_RESUME_VERIFIED',r,n,'of',meta['steps'],flush=True)
    return n,x.to(latents.device)
def save_step(meta,n,latents,generator):
    r=meta['resolution'];p=STEP_ROOT/f'stage_{r}_latest.pt';tmp=STEP_ROOT/f'stage_{r}_latest.tmp'
    x=latents.detach().contiguous().cpu();rng=generator.get_state().cpu()
    assert bool(torch.isfinite(x).all())
    obj=dict(identity=meta,completed=n,latents=x,rng=rng,latent_sha256=tensor_sha(x),rng_sha256=tensor_sha(rng))
    with tmp.open('wb') as f:
        torch.save(obj,f);f.flush();os.fsync(f.fileno())
    os.replace(tmp,p)
    print('STEP_DURABLE',r,n,p.stat().st_size,obj['latent_sha256'],flush=True)
def build_sampler_source(source):
    assert source.count('    latents = torch.randn(shape, dtype=torch.float32, device=device, generator=generator)')==1
    source=source.replace('    latents = torch.randn(shape, dtype=torch.float32, device=device, generator=generator)',
                         '    initial_rng = tensor_sha(generator.get_state()) if resolution == 1536 and occupied is None else None\n    latents = torch.randn(shape, dtype=torch.float32, device=device, generator=generator)')
    old='    for i in trange(steps, desc=f"{label} shape={shape}"):'
    new='''    start = 0
    meta = None
    if initial_rng is not None:
        meta = step_identity(resolution, latents_index, cond, initial_rng, shape, patch_size, steps, guidance_scale, cfg_interval, clamp_range, time_shift)
        start, latents = load_step(meta, latents, generator)
    for i in trange(start, steps, initial=start, total=steps, desc=f"{label} shape={shape}"):'''
    assert source.count(old)==1;source=source.replace(old,new)
    old='        if on_sampling_step is not None:\n            on_sampling_step(resolution, i + 1, steps)'
    new='        if meta is not None:\n            save_step(meta, i + 1, latents, generator)\n'+old
    assert source.count(old)==1;return source.replace(old,new)
p=Path(sampler.__file__)
raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()=='2809e41970ed449d137b30da6eb46abe058efd47d25783bf5b4c5e9bfe9eeddc'
for name in ('tensor_sha','step_identity','load_step','save_step'):
    sampler.__dict__[name]=globals()[name]
original_sampler=sampler.sample_x0
exec(compile(build_sampler_source(raw.decode()),str(p),'exec'),sampler.__dict__)
# Native tiny deterministic smoke: uninterrupted original vs checkpoint, forced
# interruption after two steps, and exact resumed output + RNG equality.
import tempfile
class TinyModel:
    out_channels=1
    def __call__(self,state,index,layout,t,context):
        return state*.6+context.flatten()[0]*.1+t*.2
def smoke():
    global STEP_ROOT
    saved=STEP_ROOT
    with tempfile.TemporaryDirectory() as tmp:
        STEP_ROOT=Path(tmp)
        try:
            idx=torch.tensor([[0,0,0,0],[0,1,1,1]],dtype=torch.int32)
            cond=torch.tensor([[.3,.4]],dtype=torch.float32)
            kw=dict(patch_size=2,steps=4,guidance_scale=4.,cfg_interval=(0.1,0.9),resolution=1536)
            g0=torch.Generator().manual_seed(7);ref=original_sampler(TinyModel(),idx,cond,g0,**kw)
            class Interrupted(Exception):pass
            def cancel(r,i,n):
                if i==2:raise Interrupted()
            g1=torch.Generator().manual_seed(7)
            try:sampler.sample_x0(TinyModel(),idx,cond,g1,on_sampling_step=cancel,**kw)
            except Interrupted:pass
            else:raise AssertionError('expected artificial interruption')
            g2=torch.Generator().manual_seed(7);out=sampler.sample_x0(TinyModel(),idx,cond,g2,**kw)
            assert torch.equal(ref,out) and torch.equal(g0.get_state(),g2.get_state())
            assert STEP_RESUME_START[1536]==2
        finally:
            STEP_ROOT=saved;STEP_RESUME_START.clear()
    atomic(WORK/'step_resume_smoke.json',dict(original_vs_interrupted_resumed_bit_equal=True,rng_equal=True))
    print('STEP_RESUME_SMOKE_VERIFIED',flush=True)
smoke()
pipeline_module.sample_x0=sampler.sample_x0
# Run the previous independently pinned and SHA-verified cascade, changing only
# telemetry counts for this process if it resumes after a persisted substep.
cascade_url='https://raw.githubusercontent.com/darksarkar28-boop/new-order/d27bab78e4e942b0938fcb9599de06a6a491d224/reports/image-world-benchmark/compatibility/direct3d-high-detail/minotaur/cascade_revised.py'
cascade_bytes=urllib.request.urlopen(cascade_url,timeout=60).read()
assert hashlib.sha256(cascade_bytes).hexdigest()=='ac87cc195911ae4517bc34afbeedb4df73084d8fb02d5b238605ccc3b8fd2761'
source=cascade_bytes.decode();old="   tele=finish_telemetry(p,SETTINGS['steps'])"
new="""   prior=STEP_RESUME_START.get(r,0);remaining=SETTINGS['steps']-prior
   tele=finish_telemetry(p,remaining) if remaining else {'all_steps_restored_from_verified_durable_latent':True,'forward_count':0}
   tele['previously_completed_steps']=prior;tele['new_steps']=remaining"""
assert source.count(old)==1;source=source.replace(old,new)
exec(compile(source,'cascade_step_resumable_inner','exec'))
