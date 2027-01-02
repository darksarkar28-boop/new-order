"""Experimental dual-T4 compatibility route; exact FlashWorld checkpoint and input cases."""
import argparse, hashlib, json, os, pathlib, random, shutil, subprocess, sys, time, platform
from pathlib import Path
parser=argparse.ArgumentParser()
parser.add_argument('--root',required=True,type=Path)
parser.add_argument('--single',default='')
parser.add_argument('--preflight-only',action='store_true')
args=parser.parse_args()
root=args.root.resolve()
manifest=json.loads((root/'weights_manifest.json').read_text())
out=root/'native_outputs';out.mkdir(exist_ok=True)
cache=Path('/kaggle/temp/compatibility_43/flashworld');cache.mkdir(parents=True,exist_ok=True)
def write_json(path,obj):
 p=path.with_suffix('.tmp'); p.write_text(json.dumps(obj,indent=2));p.replace(path)
def sha(path):
 h=hashlib.sha256()
 with open(path,'rb') as f:
  for block in iter(lambda:f.read(8<<20),b''):h.update(block)
 return h.hexdigest()
import torch
import psutil
gpu=torch.cuda.is_available()
vram=(torch.cuda.get_device_properties(0).total_memory if gpu else 0)
# conservative RAM/storage gates; upstream's temporary FP32 loads before model offload are large
inventory=dict(python=sys.version,torch=torch.__version__,cuda=torch.version.cuda,cuda_available=gpu,
  name=torch.cuda.get_device_name(0) if gpu else None,capability=torch.cuda.get_device_capability(0) if gpu else None,
  vram=vram,native_bf16=gpu and torch.cuda.get_device_capability(0)[0]>=8,
  available_host_ram=psutil.virtual_memory().available,total_host_ram=psutil.virtual_memory().total,
  free_disk=shutil.disk_usage(root).free,nvcc=shutil.which('nvcc'),ffmpeg=shutil.which('ffmpeg'))
write_json(out/'preflight.json',inventory);print(json.dumps(inventory,indent=2),flush=True)
assert torch.cuda.device_count()==2 and all(torch.cuda.get_device_capability(i)==(7,5) for i in range(2)), 'This experimental route requires dual T4'
assert all(torch.cuda.mem_get_info(i)[0]>=12*(2**30) for i in range(2)), 'Need 12GiB free per GPU'
assert inventory['available_host_ram']>=20*(2**30), 'Staged loader requires >=20GiB available normal RAM'
required=sum(f['bytes'] for f in manifest['base_files'] if not (f['name'].startswith('transformer/') and f['name'].endswith('.safetensors')))+manifest['checkpoint']['bytes']
assert shutil.disk_usage(cache).free>=required+4*(2**30), 'Not enough temporary disk for pinned used weights and runtime'
torch.backends.cuda.enable_flash_sdp(False)
torch.backends.cuda.enable_mem_efficient_sdp(True)
torch.backends.cuda.enable_math_sdp(True)
for i in range(2):
 q=torch.randn(1,8,512,128,device=f'cuda:{i}',dtype=torch.float16)
 y=torch.nn.functional.scaled_dot_product_attention(q,q,q)
 assert y.shape==q.shape and bool(y.isfinite().all())
 del q,y
torch.cuda.empty_cache()
assert inventory['nvcc'] and inventory['ffmpeg'], 'CUDA toolkit and FFmpeg are required'

if args.preflight_only:sys.exit(0)
assert torch.version.cuda, 'Real CUDA torch required'
from huggingface_hub import hf_hub_download
src=cache/'source'; modeldir=cache/'weights'/'wan_base';ckpt=cache/'weights'/'flashworld'
if not src.exists():
 subprocess.run(['git','clone','https://github.com/imlixinyang/FlashWorld.git',str(src)],check=True)
subprocess.run(['git','-C',str(src),'checkout','--detach',manifest['source_revision']],check=True)
assert subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD'],text=True).strip()==manifest['source_revision']
# Runtime smoke before the multi-GB checkpoint download. No fake kernel availability.
from gsplat import rasterization
with torch.inference_mode():
 device="cuda:0"; means=torch.tensor([[0.,0.,2.]],device=device); quats=torch.tensor([[1.,0.,0.,0.]],device=device)
 scales=torch.full((1,3),.1,device=device); opacities=torch.ones(1,device=device); colors=torch.ones(1,3,device=device)
 mat=torch.eye(4,device=device)[None]; K=torch.tensor([[[20.,0.,8.],[0.,20.,8.],[0.,0.,1.]]],device=device)
 pix,alpha,_=rasterization(means,quats,scales,opacities,colors,mat,K,16,16)
 assert pix.shape==(1,16,16,3) and bool(torch.isfinite(pix).all())
 q=torch.randn(32,32,device=device,dtype=torch.float32); q8=q.to(torch.float8_e4m3fn); y=q8.to(torch.float16)@q8.to(torch.float16)
 assert bool(torch.isfinite(y).all())
 del means,quats,scales,opacities,colors,mat,K,pix,alpha,q,q8,y
 torch.cuda.empty_cache()
print("Real T4 gsplat and FP8-to-FP16 arithmetic smoke passed.",flush=True)
def get(repo,rev,meta,dst):
 p=Path(hf_hub_download(repo_id=repo,revision=rev,filename=meta['name'],local_dir=dst,token=False))
 assert p.stat().st_size==meta['bytes'], p
 if meta['sha256']:assert sha(p)==meta['sha256'],p
 return p
used=[]
for f in manifest['base_files']:
 if f['name'].startswith('transformer/') and f['name'].endswith('.safetensors'):continue
 get(manifest['base_repo'],manifest['base_revision'],f,modeldir);used.append(f['name'])
write_json(out/'used_base_files.json',{'downloaded_and_sha_verified':used,'omitted':'Base transformer pretrained shards only: complete FlashWorld checkpoint loaded strictly onto meta-initialized architecture; no base transformer weights used in inference.'})
c=manifest['checkpoint'];checkpoint=get(c['repo'],c['revision'],c,ckpt)

# Apply explicit and auditable runtime compatibility edits; strict checkpoint loading preserved.
app=src/'app.py'; code=subprocess.check_output(['git','-C',str(src),'show','HEAD:app.py'],text=True)
def rep(s,a,b):
 assert s.count(a)==1,(a[:90],s.count(a))
 return s.replace(a,b,1)
code=rep(code,'try:\n    import spaces\n    GPU = spaces.GPU\n    mode = "Spaces"\nexcept ImportError:\n    def GPU(func):\n        return func\n    mode = "Local"','def GPU(func):\n    return func\nmode = "Local"')
code=rep(code,'model_id = "Wan-AI/Wan2.2-TI2V-5B-Diffusers"','model_id = '+repr(str(modeldir)))
code=rep(code,'torch.backends.cuda.enable_flash_sdp(True)','torch.backends.cuda.enable_flash_sdp(False)\ntorch.backends.cuda.enable_mem_efficient_sdp(True)\ntorch.backends.cuda.enable_math_sdp(True)')
# T5 on GPU1 only while encoding; cache all exact prompt embeddings then unload.
code=rep(code,'self.text_encoder = UMT5EncoderModel.from_pretrained(model_id, subfolder="text_encoder", torch_dtype=torch.float32).eval().requires_grad_(False).to(self.device if not self.offload_t5 else "cpu")',"""self.text_encoder = UMT5EncoderModel.from_pretrained(model_id, subfolder="text_encoder", torch_dtype=torch.float16, device_map={"":"cuda:1"}).eval().requires_grad_(False)
        self.vae_device=torch.device("cuda:1")
        texts=json.loads(os.environ["FLASHWORLD_EXACT_PROMPTS"])
        with torch.inference_mode():
            self._cached_text_embeds={t:self.encode_text([t]).cpu() for t in texts}
        del self.text_encoder
        import gc
        gc.collect();torch.cuda.empty_cache()
        self.encode_text=lambda ts:torch.cat([self._cached_text_embeds[t] for t in ts],dim=0).to(self.device)""")
code=rep(code,'text_input_ids = text_inputs.input_ids.to(self.device)','text_input_ids = text_inputs.input_ids.to("cuda:1")')
code=rep(code,'mask = text_inputs.attention_mask.to(self.device)','mask = text_inputs.attention_mask.to("cuda:1")')
# Construct only original shapes. Nonpersistent rope buffers are generated normally on CPU.
code=rep(code,'self.transformer = WanTransformer3DModel.from_pretrained(model_id, subfolder="transformer", torch_dtype=torch.float32).train().requires_grad_(False)',"""from accelerate import init_empty_weights
        with init_empty_weights(include_buffers=False):
            self.transformer = WanTransformer3DModel.from_config(WanTransformer3DModel.load_config(model_id,subfolder="transformer")).train().requires_grad_(False)""")
code=rep(code,'self.transformer.proj_out.weight.shape[1]) * 0.02','self.transformer.proj_out.weight.shape[1],device=weight.device) * 0.02')
code=rep(code,'torch.zeros(self.latent_patch_size ** 2, self.feat_dim)','torch.zeros(self.latent_patch_size ** 2, self.feat_dim,device=bias.device)')
code=rep(code,'state_dict = torch.load(ckpt_path, map_location="cpu", weights_only=False)','state_dict = torch.load(ckpt_path, map_location="cpu", weights_only=True, mmap=True)')
code=rep(code,'self.transformer.load_state_dict(state_dict["transformer"])','self.transformer.load_state_dict(state_dict["transformer"],strict=True,assign=True)\n            self.transformer.requires_grad_(False)')
code=rep(code,'self.recon_decoder.load_state_dict(state_dict["recon_decoder"])','self.recon_decoder.load_state_dict(state_dict["recon_decoder"],strict=True)\n            del state_dict\n            assert not any(p.is_meta for p in self.transformer.parameters()),"incomplete FlashWorld weights"')
# Keep original FP8 weight quantization, use FP16 compute fallback, not claimed native FP8.
code=code.replace('torch.bfloat16','torch.float16')
code=code.replace('self.device if not self.offload_vae else "cpu"','self.vae_device')
code=rep(code,'self.vae.to(self.vae_device).to(torch.float16)','self.vae.to(self.vae_device).to(torch.float16)')
# Render stays on transformer GPU; VAE and recon live on GPU1. Chunk independent reconstruction frames.
code=rep(code,'self.recon_decoder.to(self.vae_device).to(torch.float16)',"""self.recon_decoder.to(self.vae_device).to(torch.float16)
        original_reconstruct=self.recon_decoder.forward
        def chunk_reconstruct(feats,z,cameras):
            batch=cameras.shape[0]
            f=feats.reshape(batch,-1,*feats.shape[1:])
            zz=z.reshape(batch,-1,*z.shape[1:])
            assert batch==1 and f.shape[1]==cameras.shape[1]
            # original forward accepts B*T tensors and B,T cameras; one frame at a time, same weights
            pieces=[original_reconstruct(f[0,i:i+1],zz[0,i:i+1],cameras[:,i:i+1]) for i in range(cameras.shape[1])]
            result=torch.cat(pieces,dim=1)
            assert torch.isfinite(result).all()
            return result
        self.recon_decoder.forward=chunk_reconstruct""")
app.write_text(code)
cli=src/'cli.py';cli.write_text(subprocess.check_output(['git','-C',str(src),'show','HEAD:cli.py'],text=True).replace('torch.backends.cuda.enable_flash_sdp(True)','torch.backends.cuda.enable_flash_sdp(False)').replace('try:\n    import spaces\n    GPU = spaces.GPU\n    mode = "Spaces"\nexcept ImportError:\n    def GPU(func):\n        return func\n    mode = "Local"','def GPU(func):\n    return func\nmode = "Local"'))
for rel in ['models/transformer_wan.py','quant.py']:
 p=src/rel;s=subprocess.check_output(['git','-C',str(src),'show','HEAD:'+rel],text=True)
 s=s.replace('torch.bfloat16','torch.float16')
 if rel=='quant.py':
  # Compute scale in FP32 to avoid FP16 overflow before FP8 conversion; quantization equation unchanged.
  s=rep(s,'finfo = torch.finfo(torch.float8_e4m3fn)\n    # Calculate','tensor=tensor.float()\n    finfo = torch.finfo(torch.float8_e4m3fn)\n    # Calculate')
 p.write_text(s)
(out/'compatibility.patch').write_text(subprocess.check_output(['git','-C',str(src),'diff'],text=True))
os.environ['FLASHWORLD_EXACT_PROMPTS']=json.dumps(sorted(set('[Static] '+json.loads(p.read_text()).get('text_prompt','') for p in (root/'cases').glob('F*.json'))))

sys.path.insert(0,str(src));os.chdir(src)
os.environ['TORCH_CUDA_ARCH_LIST']='.'.join(map(str,inventory['capability']))
os.environ['MAX_JOBS']='2'
import numpy as np
from cli import process_generation_request
from app import GenerationSystem
# No optional SageAttention substitute; exact official FP8 processor handles hardware fallback.
torch.manual_seed(42);np.random.seed(42);random.seed(42)
torch.cuda.reset_peak_memory_stats()
t0=time.perf_counter()
system=GenerationSystem(ckpt_path=str(checkpoint),device=torch.device('cuda:0'),offload_t5=False,offload_transformer_during_vae=False,offload_vae=False)
torch.cuda.synchronize()
write_json(out/'run_metadata.json',dict(inventory=inventory,weights=manifest,source_patch=['pinned local base model path','weights_only=True restricted loading'],seed=42,mode='experimental_dual_t4_fp16_compatibility',offload_t5='precompute_on_GPU1_then_unload',offload_transformer_during_vae=False,offload_vae='GPU1_frame_chunks',load_seconds=time.perf_counter()-t0,load_peak_gpu_bytes=torch.cuda.max_memory_allocated()))
for casepath in sorted((root/'cases').glob('F*.json')):
 ID=casepath.stem
 if args.single and ID!=args.single:continue
 resultdir=out/ID;resultdir.mkdir(exist_ok=True)
 resultpath=resultdir/'result.json'
 if resultpath.exists():
  old=json.loads(resultpath.read_text())
  if old.get('success') and all((resultdir/k).exists() and sha(resultdir/k)==v for k,v in old['hashes'].items()):continue
 case=json.loads(casepath.read_text())
 image_path=(root/case['image_prompt']) if case['image_prompt'] else None
 if image_path:case['image_prompt']=str(image_path)
 torch.manual_seed(42);torch.cuda.manual_seed_all(42);np.random.seed(42);random.seed(42)
 torch.cuda.reset_peak_memory_stats()
 t0=time.perf_counter()
 try:
  with torch.no_grad():
   process_generation_request(case,system,str(resultdir),video=True,spz=True,ply=True,video_fps=15)
  torch.cuda.synchronize()
  elapsed=time.perf_counter()-t0
  files=['video.mp4','gaussians.ply','gaussians.spz']
  for name in files:assert (resultdir/name).stat().st_size>0,name
  probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(resultdir/'video.mp4')],text=True))
  streams=probe['streams'];assert len(streams)==1 and streams[0]['codec_type']=='video'
  duration=float(probe['format']['duration'])
  for j in range(5):
   subprocess.run(['ffmpeg','-v','error','-y','-ss',str(max(0,(duration-.1)*j/4)),'-i',str(resultdir/'video.mp4'),'-frames:v','1',str(resultdir/f'view{j+1}.png')],check=True)
  files += [f'view{j+1}.png' for j in range(5)]
  h={f:sha(resultdir/f) for f in files}
  write_json(resultpath,dict(success=True,id=ID,case=json.loads(casepath.read_text()),case_sha256=sha(casepath),input_sha256=sha(image_path) if image_path else None,seed=42,seconds_generation_render_export=elapsed,peak_gpu_bytes=torch.cuda.max_memory_allocated(),host_rss_bytes=psutil.Process().memory_info().rss,video_probe=probe,hashes=h,bytes={f:(resultdir/f).stat().st_size for f in files}))
  print(ID,elapsed,flush=True)
  archive=Path('/kaggle/working/compatibility_43/FlashWorld_compatibility_evidence.zip')
  tmp=archive.with_suffix('.tmp')
  shutil.make_archive(str(tmp),'zip',out);os.replace(str(tmp)+'.zip',archive)
 except Exception as exc:
  write_json(resultpath,dict(success=False,id=ID,error=repr(exc),seconds_until_error=time.perf_counter()-t0))
  raise
