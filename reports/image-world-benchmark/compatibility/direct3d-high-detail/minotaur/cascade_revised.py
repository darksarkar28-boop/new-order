# Actual staged cascade with native _generate_stage, same generator and raw mesh tensors preserved across stage boundaries.
from direct3d import Direct3DV3Pipeline
from direct3d.utils.image import prepare_image
from direct3d.utils.mesh import export_mesh
from direct3d.utils import voxelization
from dual_geometry import install_two_device_geometry,reset_telemetry,finish_telemetry
from direct3d.models.sparse_dit import SparseDiT
d0=torch.device('cuda:0');d1=torch.device('cuda:1')
# Refuse silent slow math attention; both actual signatures already probed.
torch.backends.cuda.enable_flash_sdp(False);torch.backends.cuda.enable_math_sdp(False);torch.backends.cuda.enable_mem_efficient_sdp(True)
if hasattr(torch.backends.cuda,'enable_cudnn_sdp'):torch.backends.cuda.enable_cudnn_sdp(False)
atomic(WORK/'d3_attention_policy.json',dict(efficient=True,flash=False,math=False,cudnn=False))
def load_stage(r):
 mod=TMP/'official_geometry';mod.mkdir(exist_ok=True);folder=f'shape_transformers_{r}'
 for n in ('config.json','model_index.json',folder+'/config.json',folder+'/model.safetensors'):hf_hub_download(MODEL_REPO,n,revision=MODEL_REV,local_dir=mod,token=False)
 ck=mod/folder/'model.safetensors';size,digest,git=STAGE_WEIGHTS[r];assert ck.stat().st_size==size and sha(ck)==digest
 c=mod/folder/'config.json';b=c.read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==git
 orig=(mod/'model_index.json').read_bytes();assert hashlib.sha256(orig).hexdigest()=='d2ce24989e8d0fc65222423b7e311bd2b8f8b440a10ae2de61e20f7b5a3e843d'
 idx=json.loads(orig);filtered={k:v for k,v in idx.items() if not k.startswith('texture_transformers_')};assert set(idx)-set(filtered)=={'texture_transformers_1024'}
 dest=TMP/'geometry_config';dest.mkdir(exist_ok=True);(dest/folder).mkdir(exist_ok=True);shutil.copyfile(c,dest/folder/'config.json');shutil.copyfile(mod/'config.json',dest/'config.json');atomic(dest/'model_index.json',filtered)
 pipe=Direct3DV3Pipeline.from_single_file(ck,resolution=r,config_repo=dest,image_encoder=str(ENC),torch_dtype=torch.float16,local_files_only=True)
 routing=install_two_device_geometry(pipe);m=pipe._denoisers[r][1]
 keys=list(m.decoder.state_dict());restored={}
 with safe_open(str(ck),framework='pt',device='cpu') as z:
  names=set(z.keys());prefix=next(p for p in ('','model.','model.model.') if all(p+'decoder.'+k in names for k in keys))
  for k in keys:
   restored[k]=z.get_tensor(prefix+'decoder.'+k).float();assert bool(torch.isfinite(restored[k]).all())
 m.decoder.float();m.decoder.load_state_dict(restored,strict=True)
 for k,v in m.decoder.state_dict().items():assert v.device==d1 and v.dtype==torch.float32 and torch.equal(v.cpu(),restored[k]),k
 num=sum(v.numel() for v in restored.values());del restored;gc.collect()
 original=m.decoder.forward
 @torch.inference_mode()
 def wrapped(self,x,c,index,**kwargs):
  with torch.autocast('cuda',enabled=False),sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):
   raw=original(x.float(),c.float(),index,**kwargs);assert raw.dtype==torch.float32;return raw
 m.decoder.forward=types.MethodType(wrapped,m.decoder);print('D3_STAGE_LOADED',r,num,routing,flush=True)
 atomic(WORK/f'stage_{r}_weights.json',dict(repo=MODEL_REPO,revision=MODEL_REV,sha256=digest,decoder_fp32_elements=num,routing=routing))
 return pipe
# Mesh positions are exact raw native vertices and faces, no simplification before feeding the next stage.
def generate_cascade():
 coarse=trimesh.load(WORK/'minotaur_vecshape_coarse.glb',force='mesh',process=False)
 v=torch.tensor(coarse.vertices,dtype=torch.float32,device=d0);f=torch.tensor(coarse.faces,dtype=torch.int32,device=d0)
 pixels=prepare_image(Image.open(WORK/'clay_foreground.png'));generator=torch.Generator(device=d0).manual_seed(SETTINGS['seed'])
 completed=[];all_results=[];orig_patches=voxelization.mesh_patches
 resume=WORK/'resume_state';resume.mkdir(exist_ok=True)
 for r in SETTINGS['resolutions']:
  rp=WORK/f'stage_{r}_result.json';state=resume/f'stage_{r}_state.npz'
  if rp.is_file() and state.is_file():
   rr=json.loads(rp.read_text());assert sha(WORK/f'minotaur_{r}_raw.glb')==rr['raw']['sha256'] and sha(WORK/f'minotaur_{r}_2m.glb')==rr['practical']['sha256'] and sha(state)==rr['resume_state_sha256']
   with np.load(state,allow_pickle=False) as z:
    v=torch.tensor(z['v'],device=d0,dtype=torch.float32);f=torch.tensor(z['f'],device=d0,dtype=torch.int32);generator.set_state(torch.from_numpy(z['rng']).cpu())
   completed.append(r);all_results.append(rr);print('RESUME_VERIFIED',r,flush=True);continue
  p=load_stage(r);reset_telemetry(p);cfg=p._denoisers[r][0]['sampling'].copy();cfg.update(steps=SETTINGS['steps'],guidance_scale=SETTINGS['cfg'],time_shift=1.)
  trace=[];token_record=[]
  def wrapped_patches(*args,**kw):
   coords=orig_patches(*args,**kw);token_record.append(len(coords));print('D3_TOKENS',r,len(coords),flush=True);return coords
  voxelization.mesh_patches=wrapped_patches
  def step(stage,i,total):
   trace.append([int(stage),int(i),int(total)]);atomic(WORK/f'stage_{r}_progress.json',trace);print('D3_STEP',stage,i,total,flush=True)
  step(r,0,SETTINGS['steps']);t=time.perf_counter()
  try:
   with torch.inference_mode(),torch.cuda.device(d0):
    v,f=p._generate_stage(v,f,pixels,r,cfg,generator,None,SETTINGS['max_tokens'],step)
   torch.cuda.synchronize(d0);torch.cuda.synchronize(d1);seconds=time.perf_counter()-t
   tele=finish_telemetry(p,SETTINGS['steps'])
  finally:voxelization.mesh_patches=orig_patches
  # Preserve raw exact triangulation in export before computing decimation, not the input to subsequent stages.
  raw=export_mesh(v,f,None);rawstat=mesh_stat(raw.vertices,raw.faces);rawpath=WORK/f'minotaur_{r}_raw.glb';raw.export(rawpath);rawstat.update(sha256=sha(rawpath),bytes=rawpath.stat().st_size)
  del raw;gc.collect()
  simplified=export_mesh(v,f,2000000);stat=mesh_stat(simplified.vertices,simplified.faces);path=WORK/f'minotaur_{r}_2m.glb';simplified.export(path);stat.update(watertight=bool(simplified.is_watertight),sha256=sha(path),bytes=path.stat().st_size)
  # Native arrays and shared generator state for exact resume, separate from compact ZIP.
  state_tmp=resume/f'stage_{r}_state.tmp'
  with open(state_tmp,'wb') as stream:np.savez(stream,v=v.cpu().numpy(),f=f.cpu().numpy(),rng=generator.get_state().cpu().numpy())
  os.replace(state_tmp,state)
  result=dict(resume_state_sha256=sha(state),stage=r,sampling_seconds=seconds,sampling=cfg,token_count=token_record,raw=rawstat,practical=stat,telemetry=tele,previous_stage_raw=True)
  atomic(WORK/f'stage_{r}_result.json',result);completed.append(r);all_results.append(result);print('D3_RESULT',r,result,flush=True)
  del simplified,p;gc.collect()
  for i in (0,1):
   with torch.cuda.device(i):torch.cuda.empty_cache()
  status('cascade_stage_complete',completed=completed,results=all_results)
 return all_results
RESULTS=guard('high_detail_cascade',generate_cascade);assert len(RESULTS)==3;status('complete_high_detail_1536',results=RESULTS)
