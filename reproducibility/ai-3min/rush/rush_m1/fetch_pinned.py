"""Official public pinned model acquisition, no alternate sources or credentials."""
import pathlib,json,hashlib
from huggingface_hub import snapshot_download,HfApi
root=pathlib.Path(__file__).resolve().parent
def verify(path,files):
 for f in files:
  p=path/f['rfilename'];assert p.stat().st_size==f['size'],p
  lfs=(f.get('lfs') or {}).get('sha256')
  h=hashlib.sha256() if lfs else hashlib.sha1(f'blob {f["size"]}\0'.encode())
  with p.open('rb') as data:
   while b:=data.read(8*1024**2):h.update(b)
  assert h.hexdigest()==(lfs or f['blobId']),p
  print('VERIFIED',p.name,f['size'],flush=True)
def download(repo,rev,folder,files):
 info=HfApi().model_info(repo,revision=rev,token=False)
 assert info.sha==rev and not info.gated
 print('PUBLIC PINNED',repo,rev,sum(f['size'] for f in files),flush=True)
 snapshot_download(repo,revision=rev,local_dir=str(folder),allow_patterns=[f['rfilename'] for f in files],token=False,max_workers=1)
 verify(folder,files)
 (folder/'DOWNLOAD_VERIFIED').write_text(repo+'\n'+rev+'\n')
m=json.load(open(root/'hf_manifest.json'))
required={'config.json','decode_contract.json','adapter/audio_lora/adapter_model.safetensors','adapter/audio_lora/adapter_config.json','adapter/llm_lora/adapter_model.safetensors','adapter/llm_lora/adapter_config.json','adapter/connector.safetensors','bridge_v2/bridge_5m_v2.safetensors','bridge_v2/rush_e2e_hidden_bridge.py'}
files=[f for f in m['siblings'] if f['rfilename'] in required];assert {f['rfilename'] for f in files}==required
download(m['id'],m['sha'],root/'bundle',files)
for sub in ('asr_base','qwen_base','tts_base'):
 m=json.load(open(root/sub/'manifest.json'));download(m['repo'],m['revision'],root/sub,m['files'])
print('RUSH ALL CHECKPOINTS VERIFIED',flush=True)
