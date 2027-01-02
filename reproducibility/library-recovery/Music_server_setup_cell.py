import os,sys,json,time,hashlib,subprocess,pathlib,shutil,tarfile,traceback
from pathlib import Path
import numpy as np, soundfile as sf
ROOT=Path('/kaggle/working/original_music_benchmark'); ROOT.mkdir(parents=True,exist_ok=True)
TEMP=Path('/kaggle/temp/original_music_benchmark');TEMP.mkdir(parents=True,exist_ok=True)
MODELS=TEMP/'weights';MODELS.mkdir(exist_ok=True)
RESULT=ROOT/'results';RESULT.mkdir(exist_ok=True)
RUN=TEMP/'runtime';RUN.mkdir(exist_ok=True)
os.environ['CUDA_VISIBLE_DEVICES']='0'
print(subprocess.check_output(['nvidia-smi','--query-gpu=name,memory.total,driver_version,compute_cap','--format=csv'],text=True),flush=True)
print('Disk',shutil.disk_usage(TEMP),flush=True)
assert subprocess.run(['nvidia-smi'],stdout=subprocess.DEVNULL).returncode==0
ASSETS={'audio-v0.9.9-bin-ubuntu-x64-cuda12.8-colab.tar.gz': {'url': 'https://github.com/0xShug0/audio.cpp/releases/download/v0.9.9/audio-v0.9.9-bin-ubuntu-x64-cuda12.8-colab.tar.gz', 'size': 238870287, 'sha256': '75d16b23bbfa6deca87ce5c9ca3933cf97831f0bbd7b6ea8738feb8b5e078312'}, 'audio-v0.9.9-cudart-ubuntu-x64-cuda12.8.tar.gz': {'url': 'https://github.com/0xShug0/audio.cpp/releases/download/v0.9.9/audio-v0.9.9-cudart-ubuntu-x64-cuda12.8.tar.gz', 'size': 787024834, 'sha256': 'b46bc4a875e74e773a216946a80b57f81c669a7181ec65975aae1d5671cbef41'}}
MODEL_MANIFEST={'ace_step': {'repo': 'audio-cpp/audio.cpp-gguf', 'revision': 'b0cc520b36ebcf0434a97184224a670677379895', 'files': [{'path': 'ACE-Step1.5-GGUF/turbo/ace-step-1.5-turbo-q8_0.gguf', 'bytes': 6185468096, 'sha256': '1f0015f81c10a1182531e6207c7aeaa060b8cad3470a2f88daa3cb74ed636e63'}]}, 'ace_xl': {'repo': 'CaptainArni/audio.cpp-gguf', 'revision': 'ac4d11eda6855ddedb16e42632e1a9376bfcfa81', 'files': [{'path': 'ACE-Step1.5-GGUF/xl-turbo-q8dit/ace-step-1.5-xl-turbo-q8dit.gguf', 'bytes': 10710565056, 'sha256': '60ddf6d4ebec685c89fb451af8a7983aca65c58baa6aa6e5e25d168b4b7613f8'}]}, 'flash': {'repo': 'audio-cpp/ACE-Music-V1-Flash-GGUF', 'revision': '61ee69f3f79198fad2618a53cb94059f6c5697f7', 'files': [{'path': 'ace-music-v1-flash-q4_0.gguf', 'bytes': 4889680864, 'sha256': 'f29daa96bcb624b4961ce24b92797cf33638bbb04cc28f921211d90a0b63a942'}]}, 'yue2': {'repo': 'audio-cpp/Yue2-3B-GGUF', 'revision': 'd4cc8d8747278ddc5fc702d54ceb577c6a36e0cb', 'files': [{'path': 'yue2-3b-q4_0.gguf', 'bytes': 2665641504, 'sha256': 'b80215b59a7fe41a4c76b6163c0ae1031672f892b5951d66fefaa2053a815029'}, {'path': 'yue2-vae-f16.gguf', 'bytes': 265218656, 'sha256': 'd4f4a05d8f291ae820cd1e43609da3fa91b56465810091a2b08c3350b751719d'}, {'path': 'sidecars/yue2-model-config.json', 'bytes': 959, 'sha256': None}, {'path': 'sidecars/yue2-generation-config.json', 'bytes': 466, 'sha256': None}, {'path': 'sidecars/yue2-qwen.tiktoken', 'bytes': 2561218, 'sha256': None}, {'path': 'sidecars/yue2-vae-config.json', 'bytes': 1378, 'sha256': None}]}}

def sha(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for x in iter(lambda:f.read(8*1024*1024),b''):h.update(x)
 return h.hexdigest()
def fetch(url,path,n,digest):
 path.parent.mkdir(parents=True,exist_ok=True)
 if path.is_file() and path.stat().st_size==n and (not digest or sha(path)==digest):return path
 if path.exists():path.unlink()
 partial=path.with_suffix(path.suffix+'.part')
 print('Downloading',path.name,n,flush=True)
 cmd=['curl','-fL','--retry','3','--retry-delay','5','--connect-timeout','30','--continue-at','-','--output',str(partial),url]
 subprocess.run(cmd,check=True)
 assert partial.stat().st_size==n,(path.name,partial.stat().st_size,n)
 if digest:assert sha(partial)==digest, 'checkpoint hash mismatch'
 partial.replace(path)
 return path
def asset_extract(name,target):
 a=ASSETS[name];p=fetch(a['url'],TEMP/name,a['size'],a['sha256']);target.mkdir(exist_ok=True,parents=True)
 with tarfile.open(p) as t: t.extractall(target,filter='data')
def setup_runtime():
 if not any(p.is_file() for p in RUN.rglob('audiocpp_server')):
  asset_extract('audio-v0.9.9-bin-ubuntu-x64-cuda12.8-colab.tar.gz',RUN)
 cands=[p for p in RUN.rglob('audiocpp_server') if p.is_file()];assert cands, 'Server executable not found in packaged release'
 cli=cands[0];cli.chmod(cli.stat().st_mode|0o111)
 env=os.environ.copy()
 dirs={str(p.parent) for p in RUN.rglob('*.so*') if p.is_file()}
 env['LD_LIBRARY_PATH']=':'.join(sorted(dirs))+':'+env.get('LD_LIBRARY_PATH','')
 ldd=subprocess.run(['ldd',str(cli)],env=env,capture_output=True,text=True).stdout
 if 'not found' in ldd:
  print(ldd,flush=True); asset_extract('audio-v0.9.9-cudart-ubuntu-x64-cuda12.8.tar.gz',RUN/'cudart')
  dirs={str(p.parent) for p in RUN.rglob('*.so*') if p.is_file()};env['LD_LIBRARY_PATH']=':'.join(sorted(dirs))+':'+env.get('LD_LIBRARY_PATH','')
  ldd=subprocess.run(['ldd',str(cli)],env=env,capture_output=True,text=True).stdout
 assert 'not found' not in ldd,ldd
 r=subprocess.run([str(cli),'--help'],env=env,capture_output=True,text=True);print('CLI',cli.name,'help exit',r.returncode,flush=True)
 (ROOT/'runtime_help.txt').write_text(r.stdout+r.stderr)
 assert r.returncode in (0,1) and 'model' in (r.stdout+r.stderr).lower()
 return cli,env
CLI,ENV=setup_runtime()
(ROOT/'model_manifest.json').write_text(json.dumps(MODEL_MANIFEST,indent=2))
print('Server runtime verified',flush=True)
