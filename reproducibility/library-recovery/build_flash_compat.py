from pathlib import Path
import json,base64,io,zipfile
# Preserve original exact camera case files and asset manifest, omit redundant transformer initialization
# files ONLY because strict full FlashWorld state_dict will replace every parameter.
runner=Path('flash_fixture/native_runner.py').read_text()
runner=runner.replace('"""Exact FlashWorld model reproduction; requires compatible high-memory native BF16 CUDA GPU."""','"""Experimental dual-T4 compatibility route; exact FlashWorld checkpoint and input cases."""')
runner=runner.replace("out=root/'native_outputs';out.mkdir(exist_ok=True)","out=root/'native_outputs';out.mkdir(exist_ok=True)\ncache=Path('/kaggle/temp/compatibility_43/flashworld');cache.mkdir(parents=True,exist_ok=True)")
runner=runner.replace("assert inventory['native_bf16'], 'Official BF16 autocast requires native BF16; Tesla T4/P100 unsupported by this pinned route'\nassert vram>=23*(2**30), 'Require nominal >=24GB GPU for documented T5 + transformer VAE offload route'\nassert inventory['available_host_ram']>=75*(2**30), 'Conservative 75GiB available host RAM required for FP32 models+20.9GB checkpoint loading'\nassert inventory['free_disk']>=85*(2**30), 'Conservative minimum 85GiB free storage for exact weights+export assets'", """assert torch.cuda.device_count()==2 and all(torch.cuda.get_device_capability(i)==(7,5) for i in range(2)), 'This experimental route requires dual T4'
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
torch.cuda.empty_cache()""")
runner=runner.replace("assert sys.version_info[:2] in [(3,10),(3,11),(3,12)], 'Pinned Torch 2.6 release requires compatible Python'","")
runner=runner.replace("assert torch.__version__.startswith('2.6.0'), 'Install official pinned requirements first'","assert torch.version.cuda, 'Real CUDA torch required'")
runner=runner.replace("src=root/'source'; modeldir=root/'weights'/'wan_base';ckpt=root/'weights'/'flashworld'","src=cache/'source'; modeldir=cache/'weights'/'wan_base';ckpt=cache/'weights'/'flashworld'")
runner=runner.replace("def get(repo,rev,meta,dst):", """# Runtime smoke before the multi-GB checkpoint download. No fake kernel availability.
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
def get(repo,rev,meta,dst):""")
runner=runner.replace("for f in manifest['base_files']:get(manifest['base_repo'],manifest['base_revision'],f,modeldir)","""used=[]
for f in manifest['base_files']:
 if f['name'].startswith('transformer/') and f['name'].endswith('.safetensors'):continue
 get(manifest['base_repo'],manifest['base_revision'],f,modeldir);used.append(f['name'])
write_json(out/'used_base_files.json',{'downloaded_and_sha_verified':used,'omitted':'Base transformer pretrained shards only: complete FlashWorld checkpoint loaded strictly onto meta-initialized architecture; no base transformer weights used in inference.'})""")
start=runner.index("# Exact official source")
end=runner.index("sys.path.insert",start)
patch=r'''
# Apply explicit and auditable runtime compatibility edits; strict checkpoint loading preserved.
app=src/'app.py'; code=subprocess.check_output(['git','-C',str(src),'show','HEAD:app.py'],text=True)
def rep(s,a,b):
 assert s.count(a)==1,(a[:90],s.count(a))
 return s.replace(a,b,1)
code=rep(code,'try:\n    import spaces\n    GPU = spaces.GPU\n    mode = "Spaces"\nexcept ImportError:\n    def GPU(func):\n        return func\n    mode = "Local"','def GPU(func):\n    return func\nmode = "Local"')
code=rep(code,'model_id = "Wan-AI/Wan2.2-TI2V-5B-Diffusers"','model_id = '+repr(str(modeldir)))
code=rep(code,'torch.backends.cuda.enable_flash_sdp(True)','torch.backends.cuda.enable_flash_sdp(False)\ntorch.backends.cuda.enable_mem_efficient_sdp(True)\ntorch.backends.cuda.enable_math_sdp(True)')
# T5 on GPU1 only while encoding; cache all exact prompt embeddings then unload.
code=rep(code,'self.text_encoder = UMT5EncoderModel.from_pretrained(model_id, subfolder="text_encoder", torch_dtype=torch.float32).eval().requires_grad_(False).to(self.device if not self.offload_t5 else "cpu")','''+'"""'+r'''self.text_encoder = UMT5EncoderModel.from_pretrained(model_id, subfolder="text_encoder", torch_dtype=torch.float16, device_map={"":"cuda:1"}).eval().requires_grad_(False)
        self.vae_device=torch.device("cuda:1")
        texts=json.loads(os.environ["FLASHWORLD_EXACT_PROMPTS"])
        with torch.inference_mode():
            self._cached_text_embeds={t:self.encode_text([t]).cpu() for t in texts}
        del self.text_encoder
        import gc
        gc.collect();torch.cuda.empty_cache()
        self.encode_text=lambda ts:torch.cat([self._cached_text_embeds[t] for t in ts],dim=0).to(self.device)'''+ '"""'+r''')
code=rep(code,'text_input_ids = text_inputs.input_ids.to(self.device)','text_input_ids = text_inputs.input_ids.to("cuda:1")')
code=rep(code,'mask = text_inputs.attention_mask.to(self.device)','mask = text_inputs.attention_mask.to("cuda:1")')
# Construct only original shapes. Nonpersistent rope buffers are generated normally on CPU.
code=rep(code,'self.transformer = WanTransformer3DModel.from_pretrained(model_id, subfolder="transformer", torch_dtype=torch.float32).train().requires_grad_(False)','''+'"""'+r'''from accelerate import init_empty_weights
        with init_empty_weights(include_buffers=False):
            self.transformer = WanTransformer3DModel.from_config(WanTransformer3DModel.load_config(model_id,subfolder="transformer")).train().requires_grad_(False)'''+ '"""'+r''')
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
code=rep(code,'self.recon_decoder.to(self.vae_device).to(torch.float16)','''+'"""'+r'''self.recon_decoder.to(self.vae_device).to(torch.float16)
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
        self.recon_decoder.forward=chunk_reconstruct'''+ '"""'+r''')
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
'''
runner=runner[:start]+patch+'\n'+runner[end:]
runner=runner.replace("system=GenerationSystem(ckpt_path=str(checkpoint),device=torch.device('cuda:0'),offload_t5=True,offload_transformer_during_vae=True,offload_vae=False)","system=GenerationSystem(ckpt_path=str(checkpoint),device=torch.device('cuda:0'),offload_t5=False,offload_transformer_during_vae=False,offload_vae=False)")
runner=runner.replace("mode='official_cli',offload_t5=True,offload_transformer_during_vae=True,offload_vae=False","mode='experimental_dual_t4_fp16_compatibility',offload_t5='precompute_on_GPU1_then_unload',offload_transformer_during_vae=False,offload_vae='GPU1_frame_chunks'")
runner=runner.replace("print(ID,elapsed,flush=True)","print(ID,elapsed,flush=True)\n  archive=Path('/kaggle/working/compatibility_43/FlashWorld_compatibility_evidence.zip')\n  tmp=archive.with_suffix('.tmp')\n  shutil.make_archive(str(tmp),'zip',out);os.replace(str(tmp)+'.zip',archive)")
# Check patch syntax and enforce actual repo matching statically via copied source
compile(runner,'flashworld_compat_runner.py','exec')
Path('flashworld_compat_runner.py').write_text(runner)
# Validate source edits using exact pinned source files without executing model code.
import shutil,subprocess,os
testsrc=Path('flash_patchcheck');shutil.copytree('flash_source',testsrc,dirs_exist_ok=True)
class Fake:
 @staticmethod
 def check_output(args,text=True):
  if 'diff' in args:return 'static check'
  if 'show' in args:return (Path('flash_source')/args[-1].split(':',1)[1]).read_text()
  raise ValueError(args)
o=Path('flash_patchcheck_evidence');o.mkdir(exist_ok=True)
exec(patch,dict(src=testsrc,modeldir=Path('/mock/weights'),root=Path('flash_fixture'),out=o,subprocess=Fake,os=os,json=json))
for f in ['app.py','cli.py','models/transformer_wan.py','quant.py']:compile((testsrc/f).read_text(),f,'exec')
# Embed original fixtures excluding large source data; exact case JSONs and original image inputs.
buf=io.BytesIO()
with zipfile.ZipFile(buf,'w',zipfile.ZIP_DEFLATED) as z:
 for p in Path('flash_fixture').rglob('*'):
  if p.is_file() and p.name!='native_runner.py':z.write(p,str(p.relative_to('flash_fixture')))
 z.writestr('compat_runner.py',runner)
b64=base64.b64encode(buf.getvalue()).decode()
cell=f'''import os,sys,pathlib,zipfile,base64,io,subprocess,shutil\nfrom pathlib import Path\nROOT=Path("/kaggle/working/compatibility_43/flashworld"); ROOT.mkdir(parents=True,exist_ok=True)\nwith zipfile.ZipFile(io.BytesIO(base64.b64decode({b64!r}))) as z:\n    assert z.testzip() is None\n    for member in z.infolist(): assert (ROOT/member.filename).resolve().is_relative_to(ROOT.resolve())\n    z.extractall(ROOT)\nos.environ["TORCH_CUDA_ARCH_LIST"]="7.5";os.environ["MAX_JOBS"]="2";os.environ["HF_HOME"]="/kaggle/temp/compatibility_43/flashworld/hf";os.environ["TMPDIR"]="/kaggle/temp/compatibility_43/flashworld/tmp";Path(os.environ["TMPDIR"]).mkdir(parents=True,exist_ok=True)\n# Preflight before dependencies/weights, actual free memory and disk; no fake native BF16 claim.\nsubprocess.run([sys.executable,str(ROOT/"compat_runner.py"),"--root",str(ROOT),"--preflight-only"],check=True)\n# Compatibility uses Kaggle's installed torch/CUDA to match nvcc; upstream component pins remain.\nsubprocess.run([sys.executable,"-m","pip","install","--no-cache-dir","--no-build-isolation","transformers==4.57.0","omegaconf==2.3.0","ninja","einops==0.8.1","moviepy==1.0.3","opencv-python","av","plyfile==1.1.2","ftfy==6.3.1","gradio==5.49.1","accelerate==1.10.1","nanobind==2.9.2","uvicorn==0.37.9","jaxtyping","rich","pandas","psutil","imageio[ffmpeg]","sentencepiece","git+https://github.com/huggingface/diffusers.git@447e8322f76efea55d4769cd67c372edbf0715b8","git+https://github.com/nerfstudio-project/gsplat.git@32f2a54d21c7ecb135320bb02b136b7407ae5712","git+https://github.com/nianticlabs/spz.git@a4fc69e7948c7152e807e6501d73ddc9c149ce37"],check=True)\n# One native scene must pass all output checks before proceeding to remaining 9.\nsubprocess.run([sys.executable,"-u",str(ROOT/"compat_runner.py"),"--root",str(ROOT)],check=True)\n'''
compile(cell,'flashworld_cell.py','exec')
Path('flashworld_compat_cell.py').write_text(cell)
print('Pinned exact source patch syntax check passed; no inference tested.')
