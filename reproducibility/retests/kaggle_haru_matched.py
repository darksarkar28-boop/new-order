# Interactive Kaggle GPU retest; no paid resource, token, or external publication.
# This runs only the exact six Heart WAV inputs. Results remain local until backed up.
import sys,subprocess,os,zipfile,json,hashlib,time,shutil
from pathlib import Path
repo=Path('/kaggle/temp/paired_audit_repo');base='https://github.com/darksarkar28-boop/new-order.git'
R=Path('/kaggle/working/paired_retests');R.mkdir(exist_ok=True,parents=True)
H=Path('/kaggle/temp/paired_haru');H.mkdir(exist_ok=True,parents=True)
def shell(args,**kw): print('RUN',list(map(str,args))[:4],flush=True);return subprocess.run(list(map(str,args)),check=True,**kw)
def archive():
  tmp=R/'Haru_matched_checkpoint.tmp.zip'; dst=R/'Haru_matched_checkpoint.zip'
  with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as z:
    for p in (R/'haru').glob('*'):
      if p.is_file():z.write(p,p.relative_to(R))
  os.replace(tmp,dst)
if not repo.exists():shell(['git','clone','--depth','1',base,repo])
else:shell(['git','-C',repo,'pull','--ff-only'])
print('Report source',subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip(),flush=True)
fx=H/'fixtures';fx.mkdir(exist_ok=True)
source=repo/'evidence/matched-heart-and-mandarin'
for p in sorted(source.glob('audio-*.zip')):
  with zipfile.ZipFile(p) as z:
    for n in z.namelist():
      if n.startswith('teacher_') or n=='male_reference.wav':
        (fx/n).write_bytes(z.read(n))
shutil.copy2(source/'manifest.json',fx/'manifest.json')
manifest=json.loads((fx/'manifest.json').read_text())
for f,m in manifest.items(): assert hashlib.sha256((fx/f).read_bytes()).hexdigest()==m['sha256']
print('EXACT MATCHED FIXTURES VERIFIED',len(manifest),flush=True)
src=H/'source';commit='91b2450779f1afdf1a877d7e3ff08c519ab50995'
if not src.exists():shell(['git','clone','https://github.com/higurashi-ai/Haru.git',src])
shell(['git','-C',src,'checkout','--detach',commit])
assert subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD'],text=True).strip()==commit
shell([sys.executable,'-m','pip','install','-q','uv'])
venv=H/'venv';py=venv/'bin/python'
if not py.exists():shell([sys.executable,'-m','uv','venv','--seed','--system-site-packages','--python',sys.executable,venv])
shell([py,'-c','import torch; assert torch.cuda.is_available(); print(torch.__version__,torch.cuda.get_device_name(0),torch.cuda.get_device_capability(0))'])
shell([py,'-m','pip','install','--no-cache-dir','torch>=2.6','transformers>=5.16',src/'haru'])
out=R/'haru';out.mkdir(exist_ok=True)
env=os.environ.copy();env['HF_HOME']=str(H/'hf_cache');env['CUDA_VISIBLE_DEVICES']='0';env.pop('HF_TOKEN',None)
try:
  with (out/'worker.log').open('w') as log:
    worker=subprocess.Popen([str(py),str(repo/'reproducibility/retests/haru_matched_heart.py'),'--fixtures',str(fx),'--out',str(out),'--precision','bf16'],stdout=log,stderr=subprocess.STDOUT,env=env)
    last=0
    while worker.poll() is None:
      time.sleep(15); text=(out/'worker.log').read_text(errors='replace')
      if len(text)>last:print(text[last:][-2000:],flush=True);last=len(text)
      if (out/'run.json').exists():archive()
    print('Haru worker exit',worker.returncode,flush=True)
  (out/'worker_status.json').write_text(json.dumps({'exit':worker.returncode}))
finally:
  archive()
  print('CHECKPOINT',R/'Haru_matched_checkpoint.zip',flush=True)
