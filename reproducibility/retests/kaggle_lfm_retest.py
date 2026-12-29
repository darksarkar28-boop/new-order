"""Kaggle interactive orchestrator: LFM2, LFM2.5, LFM3.

Use a T4 x2 session, Internet On. Run each model in its own isolated environment.
No standalone TTS, no HF private token, no publication, no CPU fallback.
On T4 use FP32 (lossless promotion of stored BF16 weights); model runtime checks
GPU precision and memory in each model. Each completed turn backs up a ZIP.
"""
from __future__ import annotations
import argparse, hashlib, json, os, subprocess, sys, time, traceback, urllib.request, zipfile
from pathlib import Path
ROOT=Path("/kaggle/working/lfm_corrective_retests")
TEMP=Path("/kaggle/temp/lfm_corrective_retests")
FIXTURE_REV="4d4324a9c876bf820fbc84b1795a9bd0a3547b94"
FIXTURE_BASE=f"https://raw.githubusercontent.com/darksarkar28-boop/new-order/{FIXTURE_REV}/evidence/matched-heart-and-mandarin/"
LIQUID_WHEEL_URL="https://files.pythonhosted.org/packages/13/a3/110efc19018f27a455055311fc7bb7b2781e39b2deee257ede9cb29e5b33/liquid_audio-1.3.0-py3-none-any.whl"
LIQUID_WHEEL_SHA="ffa7c2dec3fd908b7ed322c2a68d7efd1ee2d28e7c6f0de0cae0f94bac1820e7"
PACKAGES_OLDER=["transformers==4.57.6","accelerate==1.12.0","datasets==4.8.4","librosa==0.11.0","soundfile==0.13.1"]
PACKAGES_LFM3=["transformers==5.20.2","accelerate==1.12.0","librosa==0.11.0","soundfile==0.13.1"]
def sha(p):
    h=hashlib.sha256()
    with Path(p).open("rb") as f:
        for b in iter(lambda:f.read(8*1024*1024),b""):h.update(b)
    return h.hexdigest()
def fetch(url,path,checksum=None):
    path=Path(path);path.parent.mkdir(exist_ok=True,parents=True)
    if path.exists() and (checksum is None or checksum==sha(path)):return path
    tmp=path.with_suffix(path.suffix+".partial")
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url,timeout=120) as r,tmp.open("wb") as f:
                while b:=r.read(4*1024*1024):f.write(b)
            digest=sha(tmp)
            if checksum and digest!=checksum:raise RuntimeError("Checksum mismatch downloading "+str(path))
            os.replace(tmp,path);return path
        except Exception:
            tmp.unlink(missing_ok=True)
            if attempt==2:raise
            time.sleep(2)
def restore_fixtures(path):
    path=Path(path);path.mkdir(exist_ok=True,parents=True)
    for name in ("manifest.json","quiz_prompts.json"):
        fetch(FIXTURE_BASE+name,path/name)
    names={f"teacher_{i:02d}.wav" for i in range(1,7)}
    for n in ("audio-01.zip","audio-02.zip"):
        zpath=fetch(FIXTURE_BASE+n,path/n)
        with zipfile.ZipFile(zpath) as z:
            for name in z.namelist():
                if name in names:(path/name).write_bytes(z.read(name))
    j=json.loads((path/"manifest.json").read_text())
    for name in sorted(names):
        if not (path/name).exists() or sha(path/name)!=j[name]["sha256"]:raise RuntimeError("Input hash mismatch: "+name)
        print("EXACT INPUT",name,j[name]["sha256"],flush=True)
    return path
def run(command,env=None,logfile=None):
    command=list(map(str,command));print("RUN",command[:6],flush=True)
    if logfile is None:return subprocess.run(command,check=True,env=env)
    with Path(logfile).open("a") as log:
        p=subprocess.Popen(command,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,bufsize=1)
        for line in p.stdout:
            print(line,end="",flush=True);log.write(line);log.flush()
        if p.wait()!=0:raise subprocess.CalledProcessError(p.returncode,command)
def archive(directory):
    p=directory.parent/(directory.name+".zip");tmp=p.with_suffix(".tmp.zip")
    with zipfile.ZipFile(tmp,"w",zipfile.ZIP_DEFLATED) as z:
        for f in sorted(directory.rglob("*")):
            if f.is_file() and not f.name.endswith(".tmp"):z.write(f,f.relative_to(directory))
    os.replace(tmp,p)
def one(key,worker,fixtures,precision,gpu):
    out=ROOT/(key+"_"+time.strftime("%Y%m%d-%H%M%S"));out.mkdir(exist_ok=False,parents=True)
    status={"model_key":key,"precision_requested":precision,"source_fixture_revision":FIXTURE_REV,
            "selected_gpu_index":gpu,"status":"setup","started":time.time()}
    env=os.environ.copy()
    # Avoid accidental use of any private HF token. The three checkpoints are public.
    env.pop("HF_TOKEN",None);env.pop("HUGGING_FACE_HUB_TOKEN",None)
    env.update(HF_HOME=str(TEMP/"hf-cache"),HF_HUB_DISABLE_IMPLICIT_TOKEN="1",
               CUDA_VISIBLE_DEVICES=str(gpu),TOKENIZERS_PARALLELISM="false",PYTHONUNBUFFERED="1")
    log=out/"setup.log"
    try:
        # Reuse the installed Kaggle CUDA torch. New isolated environments,
        # not global pip install, prevent mixing LFM3 and older transformers APIs.
        venv=TEMP/("venv-"+key)
        if not (venv/"bin/python").exists():
            run([sys.executable,"-m","uv","venv","--seed","--system-site-packages","--python",sys.executable,venv],env,log)
        py=venv/"bin/python"
        run([py,"-c","import torch,torchaudio,sys; assert sys.version_info >= (3,12); assert torch.cuda.is_available(); print(torch.__version__,torch.version.cuda,torch.cuda.get_device_name(0))"],env,log)
        if key=="lfm3":packages=PACKAGES_LFM3
        else:
            wheel=fetch(LIQUID_WHEEL_URL,TEMP/"liquid_audio-1.3.0-py3-none-any.whl",LIQUID_WHEEL_SHA)
            packages=[*PACKAGES_OLDER,str(wheel)]
        run([py,"-m","pip","install","--disable-pip-version-check","--no-cache-dir",*packages],env,log)
        run([py,"-m","pip","freeze"],env,out/"packages.log")
        status["status"]="running"
        (out/"orchestrator_status.json").write_text(json.dumps(status,indent=2))
        run([py,worker,"--model",key,"--fixtures",fixtures,"--out",out,"--precision",precision],env,out/"worker.log")
        actual=json.loads((out/"run.json").read_text())
        status["status"]=actual["status"]
    except Exception as e:
        status.update(status="failed_or_partial",error=str(e),traceback=traceback.format_exc())
        print(status["traceback"],flush=True)
    finally:
        status["ended"]=time.time()
        (out/"orchestrator_status.json").write_text(json.dumps(status,indent=2))
        archive(out)
        print("BACKUP",str(out)+".zip",status["status"],flush=True)
    return status
def main():
    parser=argparse.ArgumentParser();parser.add_argument("--worker",type=Path,required=True)
    parser.add_argument("--models",nargs="+",choices=["lfm2","lfm25","lfm3"],default=["lfm2","lfm25","lfm3"])
    parser.add_argument("--precision",choices=["fp32","fp16","bf16"],default="fp32")
    parser.add_argument("--gpu",type=int,default=0);args=parser.parse_args()
    if not args.worker.is_file():raise FileNotFoundError(args.worker)
    ROOT.mkdir(parents=True,exist_ok=True);TEMP.mkdir(parents=True,exist_ok=True)
    fx=restore_fixtures(TEMP/"fixtures")
    run([sys.executable,"-m","pip","install","--disable-pip-version-check","uv==0.9.24"])
    results=[]
    for key in args.models:
        results.append(one(key,args.worker,fx,args.precision,args.gpu))
        (ROOT/"retest_summary.json").write_text(json.dumps(results,indent=2))
    print("SUMMARY",json.dumps(results,indent=2),flush=True)
if __name__=="__main__":main()
