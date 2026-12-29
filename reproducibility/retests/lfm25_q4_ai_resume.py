#!/usr/bin/env python3
"""Continue verified LFM2.5 Q4_0 native AI presentation. NEVER infer prompts 01–03.

Standard library only, optional ffmpeg for listening MP3; no GPU dependency.
On a writable local Linux x64 or Kaggle CPU runtime:
 python lfm25_q4_ai_resume.py --out /kaggle/working/lfm25_q4_ai_cont --cache /kaggle/temp/lfm25_q4_ai_cache
All prior 109.18s native PCM is fetched byte-identically from the public archive.
New actual native responses use prompts 04–06; 07–12 only if combined <165s.
"""
from __future__ import annotations
import argparse, array, base64, concurrent.futures, hashlib, json, math, os
import shutil, socket, struct, subprocess, sys, time, traceback, urllib.request, zipfile
from pathlib import Path

REPO="LiquidAI/LFM2.5-Audio-1.5B-GGUF"
REV="7d525f883a077e20afb782f2ff618edcae0e39e4"
HUB=f"https://huggingface.co/{REPO}/resolve/{REV}/"
ARCHIVE_COMMIT="34eca47f38cf4380fa533a2e822f35f4d8fe2dee"
GIT_ROOT=f"https://raw.githubusercontent.com/darksarkar28-boop/new-order/{ARCHIVE_COMMIT}/"
SYSTEM="Respond with interleaved text and audio."
RATE=24000
WEIGHTS={
"LFM2.5-Audio-1.5B-Q4_0.gguf":(695750880,"3583bee853be20331ca342b0593fefd8acc43fb61a41ec6f1a1dc7465823e0d8"),
"mmproj-LFM2.5-Audio-1.5B-Q4_0.gguf":(219511136,"6b483682c263b100f8cc8022d61507e446b1d320b9febc328e7960f72d03f7ea"),
"tokenizer-LFM2.5-Audio-1.5B-Q4_0.gguf":(50546112,"01ec6afe4578bb1e02a4d43d87e7e5827d6b3d94d2d36912ee931b9c3050f1c1"),
"vocoder-LFM2.5-Audio-1.5B-Q4_0.gguf":(108986560,"423cfcb054f41b69a5706226c243abc96d2531c3aff1121f7a2ed17149b79c95"),
"runners/llama-liquid-audio-ubuntu-x64.zip":(13241089,"e587627538182b23b7aa3a37fdeea7a858b4edf38aeaa89637cc87300d209d3e"),
}
OLD={
"01":("7fcd2ba3dfd43ee21539b84c1d9e85d1f90fb106",742560),
"02":("06cbf876a25b1787e156d424fee4e7bb3d4db511",879360),
"03":("db6947d4665d7c4c273f462dea7b19bdf0bac56f",998400),
}
MANIFEST_BLOB="67b4349b31165b050a834f10c656436053fd2d54"
OLD_METRICS_BLOB="a71d5f32cea1be61c9816c3c27fc74ae23ed63b5"

def sha(p):
 h=hashlib.sha256()
 with Path(p).open("rb") as f:
  for b in iter(lambda:f.read(4*1024*1024),b""):h.update(b)
 return h.hexdigest()

def gitblob(p):
 p=Path(p);h=hashlib.sha1(("blob "+str(p.stat().st_size)+"\0").encode())
 with p.open("rb") as f:
  for b in iter(lambda:f.read(4*1024*1024),b""):h.update(b)
 return h.hexdigest()

def checked(p,size=None,digest=None,blob=None):
 return p.is_file() and (size is None or p.stat().st_size==size) and (digest is None or sha(p)==digest) and (blob is None or gitblob(p)==blob)

def atomic_json(p,x):
 p=Path(p);tmp=p.with_suffix(".tmp.json")
 tmp.write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False)+"\n")
 os.replace(tmp,p)

def atomic_bytes(p,b):
 p=Path(p);tmp=p.with_suffix(p.suffix+".tmp")
 tmp.write_bytes(b);os.replace(tmp,p)

def fetch(url,p,size=None,digest=None,blob=None):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
 if checked(p,size,digest,blob):return p
 tmp=p.with_suffix(p.suffix+".download")
 for attempt in range(3):
  try:
   count=0;next_log=64*1024*1024
   with urllib.request.urlopen(url,timeout=120) as r,tmp.open("wb") as f:
    for b in iter(lambda:r.read(4*1024*1024),b""):
     f.write(b);count+=len(b)
     if count>=next_log:print("DOWNLOAD",p.name,count,size,flush=True);next_log+=64*1024*1024
   if not checked(tmp,size,digest,blob):raise RuntimeError("checksum mismatch "+p.name)
   os.replace(tmp,p);print("VERIFIED",p.name,p.stat().st_size,sha(p),flush=True);return p
  except Exception as e:
   tmp.unlink(missing_ok=True)
   print("FETCH FAILED",p.name,attempt+1,str(e),flush=True)
   if attempt==2:raise
   time.sleep(3)

def restore_models(cache):
 model=cache/"model";model.mkdir(parents=True,exist_ok=True)
 def one(item):
  f,(size,digest)=item
  return fetch(HUB+f,model/Path(f).name,size,digest)
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:list(ex.map(one,WEIGHTS.items()))
 runner=cache/"runner";runner.mkdir(exist_ok=True)
 with zipfile.ZipFile(model/"llama-liquid-audio-ubuntu-x64.zip") as z:
  # Pinned archive hash, additionally reject archive path traversal.
  for i in z.infolist():
   if Path(i.filename).is_absolute() or ".." in Path(i.filename).parts:raise ValueError(i.filename)
  z.extractall(runner)
 exe=runner/"llama-liquid-audio-ubuntu-x64"/"llama-liquid-audio-server"
 exe.chmod(exe.stat().st_mode|0o111)
 version=subprocess.check_output([str(exe),"--version"],stderr=subprocess.STDOUT,text=True)
 if "7641 (68d8edf2)" not in version:raise RuntimeError("Unexpected publisher runner build")
 return model,exe,version.strip()

def read_native_wav(p):
 b=Path(p).read_bytes()
 assert b[:4]==b"RIFF" and b[8:12]==b"WAVE",p
 pos=12;fmt=None;data=None
 while pos+8<=len(b):
  k=b[pos:pos+4];n=struct.unpack_from("<I",b,pos+4)[0];chunk=b[pos+8:pos+8+n]
  if k==b"fmt ":fmt=struct.unpack_from("<HHIIHH",chunk,0)
  if k==b"data":data=chunk
  pos+=8+n+(n&1)
 if not fmt or fmt[0]!=3 or fmt[1]!=1 or fmt[2]!=RATE or fmt[5]!=32 or data is None or len(data)%4:
  raise RuntimeError("Expected mono 24kHz native float32 WAV "+str(p))
 return data

def write_native_wav(p,raw):
 if len(raw)%4:raise ValueError("nonaligned float32 PCM")
 fmt=struct.pack("<HHIIHH",3,1,RATE,RATE*4,4,32)
 chunks=b"fmt "+struct.pack("<I",len(fmt))+fmt+b"fact"+struct.pack("<II",4,len(raw)//4)+b"data"+struct.pack("<I",len(raw))+raw
 atomic_bytes(p,b"RIFF"+struct.pack("<I",len(chunks)+4)+b"WAVE"+chunks)

def pcm_metrics(raw):
 a=array.array("f");a.frombytes(raw)
 if sys.byteorder!="little":a.byteswap()
 if not a:return {"native_samples":0,"native_seconds":0,"rms":0,"peak":0,"near_fullscale_samples":0}
 if not all(math.isfinite(x) for x in a):raise ValueError("nonfinite native output")
 active=0
 for i in range(0,len(a),480):
  sub=a[i:i+480]
  if math.sqrt(sum(x*x for x in sub)/len(sub))>.004:active+=len(sub)
 return {"native_samples":len(a),"native_seconds":len(a)/RATE,"rms":math.sqrt(sum(x*x for x in a)/len(a)),
         "peak":max(abs(x) for x in a),"near_fullscale_samples":sum(abs(x)>=.999 for x in a),"active_rms_seconds":active/RATE}

def make_mp3(wav,p):
 if not shutil.which("ffmpeg"):return None
 tmp=p.with_suffix(".tmp.mp3")
 subprocess.run(["ffmpeg","-v","error","-threads","1","-y","-i",str(wav),"-c:a","libmp3lame","-b:a","64k",str(tmp)],check=True)
 os.replace(tmp,p)
 return {"file":p.name,"sha256":sha(p),"bytes":p.stat().st_size}

def restore_inputs(out):
 inp=out/"inputs";inp.mkdir(exist_ok=True)
 p=fetch(GIT_ROOT+"reports/ai-3min/inputs/prompts.json",inp/"prompts.json",blob=MANIFEST_BLOB)
 j=json.loads(p.read_text())
 assert j["schema"]=="ai-speech-benchmark-inputs/v1"
 # No prompt 01–03 enters the continuation runtime.
 for row in j["prompts"][3:]:
  fetch(GIT_ROOT+"reports/ai-3min/inputs/"+row["file"],inp/row["file"],digest=row["sha256"])
 prev=out/"previous_verified";prev.mkdir(exist_ok=True)
 oldmeta=fetch(GIT_ROOT+"reports/ai-3min/lfm25-q4_0-metrics.json",prev/"metrics.json",blob=OLD_METRICS_BLOB)
 old=json.loads(oldmeta.read_text());assert abs(old["native_duration"]-109.18)<1e-9
 for n,(blob,samples) in OLD.items():
  name=f"output_{n}_native.wav"
  p=fetch(GIT_ROOT+"audio/speech/ai-3min/lfm25-q4_0/"+name,prev/name,blob=blob)
  assert len(read_native_wav(p))==samples*4
 return j,old

def peak_rss(proc):
 if not proc:return None
 try:
  return int(next(x.split()[1] for x in Path(f"/proc/{proc.pid}/status").read_text().splitlines() if x.startswith("VmHWM:")))/1024
 except Exception:return None

def archive(out,final=False):
 dest=out.parent/(out.name+("_final.zip" if final else "_checkpoint.zip"))
 tmp=dest.with_suffix(".tmp.zip")
 with zipfile.ZipFile(tmp,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=5) as z:
  for p in sorted(out.rglob("*")):
   if not p.is_file() or ".tmp" in p.name or p.suffix==".download":continue
   rel=p.relative_to(out)
   # Previous WAVs already live at pinned GitHub commit. New native evidence,
   # metrics, and combined outputs are always checkpointed after each turn.
   if rel.parts[0]=="previous_verified" and p.suffix==".wav":continue
   z.write(p,rel)
 if zipfile.ZipFile(tmp).testzip() is not None:raise RuntimeError("bad checkpoint ZIP")
 os.replace(tmp,dest);print("CHECKPOINT",dest,sha(dest),flush=True)

class NativeServer:
 def __init__(self,exe,model,out,port,threads,context,session):
  self.session=session;self.url=f"http://127.0.0.1:{port}";self.log_path=out/f"session_{session:02d}_server.log"
  self.argv=[str(exe),"-m",str(model/"LFM2.5-Audio-1.5B-Q4_0.gguf"),
   "-mm",str(model/"mmproj-LFM2.5-Audio-1.5B-Q4_0.gguf"),
   "-mv",str(model/"vocoder-LFM2.5-Audio-1.5B-Q4_0.gguf"),
   "--tts-speaker-file",str(model/"tokenizer-LFM2.5-Audio-1.5B-Q4_0.gguf"),
   "--host","127.0.0.1","--port",str(port),"-t",str(threads),"-tb",str(threads),
   "-c",str(context),"--parallel","1","--n-gpu-layers","0","--seed","1731"]
  env=os.environ.copy();env.update(OMP_NUM_THREADS=str(threads),OPENBLAS_NUM_THREADS=str(threads),MKL_NUM_THREADS=str(threads))
  self.log=self.log_path.open("w")
  t=time.monotonic()
  self.proc=subprocess.Popen(self.argv,stdout=self.log,stderr=subprocess.STDOUT,env=env)
  self.first=True
  try:
   while time.monotonic()-t<180:
    if self.proc.poll() is not None:raise RuntimeError(f"publisher server exited {self.proc.returncode}")
    try:
     with socket.create_connection(("127.0.0.1",port),timeout=1):break
    except OSError:time.sleep(.5)
   else:raise RuntimeError("native server never bound loopback")
   self.load_seconds=time.monotonic()-t
  except Exception:self.stop();raise
  print("SERVER READY",session,self.load_seconds,flush=True)

 def stop(self):
  if self.proc.poll() is None:
   self.proc.terminate()
   try:self.proc.wait(timeout=10)
   except subprocess.TimeoutExpired:self.proc.kill();self.proc.wait()
  self.log.close()

 def call(self,prompt,path,out,max_tokens):
  idx=prompt["id"]
  assert int(idx)>=4
  if sha(path)!=prompt["sha256"]:raise RuntimeError("source WAV hash mismatch")
  reset=self.first;self.first=False
  messages=[]
  if reset:messages.append({"role":"system","content":SYSTEM})
  messages.append({"role":"user","content":[{"type":"input_audio","input_audio":{"data":base64.b64encode(path.read_bytes()).decode(),"format":"wav"}}]})
  data={"model":"","messages":messages,"stream":True,"max_tokens":max_tokens,"reset_context":reset}
  req=urllib.request.Request(self.url+"/v1/chat/completions",data=json.dumps(data).encode(),
   headers={"Content-Type":"application/json","Accept":"text/event-stream"},method="POST")
  t=time.monotonic();first_text=None;first_audio=None;finish=None;error=None;texts=[];parts=[]
  events=out/f"output_{idx}.events.jsonl";rawpartial=out/f"output_{idx}.tmp.pcm"
  # Preserve each actual acoustic chunk as received; do not manufacture speech
  # or use output text to synthesize a replacement.
  with events.open("w") as ev,rawpartial.open("wb") as pcmfile:
   try:
    with urllib.request.urlopen(req,timeout=300) as response:
     for line in response:
      if not line.startswith(b"data:"):continue
      body=line[5:].strip()
      if body==b"[DONE]":break
      event=json.loads(body)
      if "error" in event:raise RuntimeError(str(event["error"]))
      choices=event.get("choices",[])
      if not choices:continue
      choice=choices[0];delta=choice.get("delta") or {};now=time.monotonic()-t;info={"elapsed_seconds":now}
      if delta.get("content"):
       if first_text is None:first_text=now
       texts.append(delta["content"]);info["text"]=delta["content"]
      if delta.get("audio_chunk"):
       raw=base64.b64decode(delta["audio_chunk"]["data"],validate=True)
       if len(raw)%4:raise RuntimeError("nonaligned native float32")
       a=array.array("f");a.frombytes(raw)
       if sys.byteorder!="little":a.byteswap()
       if not all(math.isfinite(x) for x in a):raise RuntimeError("nonfinite native audio")
       if raw:
        if first_audio is None:first_audio=now
        parts.append(raw);pcmfile.write(raw);pcmfile.flush()
       info["audio_samples"]=len(raw)//4;info["audio_sha256"]=hashlib.sha256(raw).hexdigest()
      if choice.get("finish_reason") is not None:
       finish=choice["finish_reason"];info["finish_reason"]=finish
      if len(info)>1:ev.write(json.dumps(info,ensure_ascii=False)+"\n");ev.flush()
      if finish is not None:break
   except Exception as e:error=f"{type(e).__name__}: {e}"
  raw=b"".join(parts);m=pcm_metrics(raw)
  row={"section":idx,"session":self.session,"reset_context":reset,"input_file":prompt["file"],"input_seconds":prompt["duration_sec"],
   "input_sha256":prompt["sha256"],"input_text":prompt["text"],"max_tokens":max_tokens,"model_text":"".join(texts),
   "first_text_seconds":first_text,"first_native_audio_seconds":first_audio,"finish_reason":finish,"wall_seconds":time.monotonic()-t,
   "server_peak_rss_mib":peak_rss(self.proc),"error":error,"native_sample_rate":RATE,**m}
  wave=out/f"output_{idx}_native.wav"
  if raw:
   write_native_wav(wave,raw);row.update(native_audio_file=wave.name,native_audio_sha256=sha(wave),native_audio_git_blob=gitblob(wave))
   if make_mp3(wave,out/f"output_{idx}_native.mp3"):row["listening_mp3"]=f"output_{idx}_native.mp3"
  row["status"]="complete" if finish=="stop" and error is None and m["rms"]>=.001 else "partial_or_failed"
  atomic_json(out/f"output_{idx}.json",row)
  # Only remove temp PCM after native WAV and report are durable.
  rawpartial.unlink(missing_ok=True)
  print(json.dumps(row,ensure_ascii=False),flush=True)
  return row

def existing_turn(out,prompt):
 idx=prompt["id"]
 p=out/f"output_{idx}.json"
 # Salvage actual acoustic chunks from a locally interrupted generation, if durable.
 partial=out/f"output_{idx}.tmp.pcm"
 if not p.is_file() and partial.is_file() and partial.stat().st_size>=4*RATE:
  raw=partial.read_bytes();m=pcm_metrics(raw)
  logs=out/f"output_{idx}.events.jsonl";events=[]
  if logs.is_file():
   for line in logs.read_text().splitlines():
    try:events.append(json.loads(line))
    except json.JSONDecodeError:continue
  wave=out/f"output_{idx}_native.wav";write_native_wav(wave,raw)
  r={"section":idx,"session":"interrupted_previous_runtime","status":"partial_recovered_no_terminal","finish_reason":None,
     "error":"interrupted prior session; durable genuine native chunks recovered, not regenerated",
     "input_file":prompt["file"],"input_seconds":prompt["duration_sec"],"input_text":prompt["text"],"input_sha256":prompt["sha256"],
     "model_text":"".join(x.get("text","") for x in events),"native_sample_rate":RATE,
     "wall_seconds":max((x.get("elapsed_seconds",0) for x in events),default=None),
     "native_audio_file":wave.name,"native_audio_sha256":sha(wave),"native_audio_git_blob":gitblob(wave),**m}
  if make_mp3(wave,out/f"output_{idx}_native.mp3"):r["listening_mp3"]=f"output_{idx}_native.mp3"
  atomic_json(p,r);partial.unlink(missing_ok=True);return r
 if not p.is_file():return None
 r=json.loads(p.read_text());wave=out/r.get("native_audio_file","")
 if wave.is_file() and r.get("native_seconds",0)>0 and sha(wave)==r.get("native_audio_sha256") and len(read_native_wav(wave))==4*r["native_samples"]:
  return r
 return None

def combine(out,report):
 raws=[]
 for idx in ("01","02","03"):
  raws.append(read_native_wav(out/"previous_verified"/f"output_{idx}_native.wav"))
 for r in sorted(report["new_turns"],key=lambda r:int(r["section"])):
  if r.get("native_seconds",0)>0:
   p=out/"new"/r["native_audio_file"];assert sha(p)==r["native_audio_sha256"];raws.append(read_native_wav(p))
 data=b"".join(raws);native=out/"lfm25_ai_model_only_raw.wav";write_native_wav(native,data)
 report["native_seconds"]=len(data)/(RATE*4)
 report["new_native_seconds"]=sum(r.get("native_seconds",0) for r in report["new_turns"])
 report["combined_raw_wav"]={"file":native.name,"sha256":sha(native),"git_blob":gitblob(native),"pcm_sha256":hashlib.sha256(data).hexdigest(),"bytes":native.stat().st_size}
 report["combined_listening_mp3"]=make_mp3(native,out/"lfm25_ai_model_only.mp3")
 report["edits"]="Exact raw native float32 PCM samples concatenated in source order: no padding, trimming, gain, repetition, voice replacement, pitch or tempo change. MP3 for listening only."
 atomic_json(out/"run.json",report)

def main():
 a=argparse.ArgumentParser();a.add_argument("--out",type=Path,required=True);a.add_argument("--cache",type=Path,required=True)
 a.add_argument("--port",type=int,default=18331);a.add_argument("--threads",type=int,default=3)
 a.add_argument("--context",type=int,default=16384);a.add_argument("--max-tokens",type=int,default=768)
 args=a.parse_args()
 if not 1<=args.threads<=3:raise ValueError("use only 1–3 CPU threads")
 if args.context<16384:raise ValueError("continuation needs 16384+ context")
 if hasattr(os,"sched_getaffinity"):
  affinity=sorted(os.sched_getaffinity(0))[:args.threads];os.sched_setaffinity(0,set(affinity))
 else:affinity=[]
 os.environ.update(OMP_NUM_THREADS=str(args.threads),OPENBLAS_NUM_THREADS=str(args.threads),MKL_NUM_THREADS=str(args.threads))
 out=args.out.resolve();out.mkdir(parents=True,exist_ok=True);new=out/"new";new.mkdir(exist_ok=True)
 cache=args.cache.resolve();cache.mkdir(parents=True,exist_ok=True)
 manifest,old=restore_inputs(out)
 model,exe,version=restore_models(cache)
 report={"schema":"lfm25-q4-native-ai-presentation-continuation/v1","model":REPO,"revision":REV,"runner_version":version,
   "model_files":{k:{"bytes":v[0],"sha256":v[1]} for k,v in WEIGHTS.items()},"verified_previous_commit":ARCHIVE_COMMIT,
   "prior_native_seconds":109.18,"prior_turns":old["turns"],"new_turns":[],"sessions":[],
   "language":"English only","system_prompt":SYSTEM,"threads":args.threads,"cpu_affinity":affinity,
   "context":args.context,"seed":1731,"requested_target_range":[165,205],"native_only":True,
   "status":"running","reason_for_restart":"Prior official server exhausted audio tokenizer context during section 03; new session begins at 04 only."}
 # Preserve old valid local checkpoints if a process has resumed.
 if (out/"run.json").is_file():
  prior=json.loads((out/"run.json").read_text())
  if prior.get("verified_previous_commit")==ARCHIVE_COMMIT:report["sessions"]=prior.get("sessions",[])
 srv=None
 try:
  for prompt in manifest["prompts"][3:]:
   idx=prompt["id"]
   assert int(idx)>=4
   oldrow=existing_turn(new,prompt)
   if oldrow:
    report["new_turns"].append(oldrow);print("RECOVERED",idx,oldrow["native_seconds"],flush=True)
   else:
    # Context cannot be restored from an earlier native waveform; keep native
    # state within an active session, reset only if previous session stopped/fails.
    for attempt in range(2):
     if srv is None:
      session=len(report["sessions"])+1
      srv=NativeServer(exe,model,out,args.port,args.threads,args.context,session)
      report["sessions"].append({"session":session,"first_section":idx,"load_seconds":srv.load_seconds,"context":args.context,
        "reason":"fresh continuation; prior native tokenizer failure" if session==1 else "prior session ended, failed or was interrupted; no synthetic reconstruction"})
     r=srv.call(prompt,out/"inputs"/prompt["file"],new,args.max_tokens)
     if r["status"]=="complete":
      report["new_turns"].append(r);break
     # Do not rerun any substantive captured native output, even if no stop.
     if r["native_seconds"]>0:
      report["new_turns"].append(r);srv.stop();srv=None;break
     srv.stop();srv=None
     if attempt==1:report["new_turns"].append(r)
   combine(out,report);archive(out)
   print("TOTAL_NATIVE",report["native_seconds"],"NEW",report["new_native_seconds"],flush=True)
   if int(idx)>=6 and report["native_seconds"]>=165:break
  core={r["section"] for r in report["new_turns"] if r.get("native_seconds",0)>0}
  if {"04","05","06"}<=core and report.get("native_seconds",0)>=165:
   report["status"]="duration_complete_with_prior_partial_turn" if all(r["status"]=="complete" for r in report["new_turns"]) else "duration_complete_with_partial_turns"
  else:report["status"]="partial"
 except Exception as e:
  report["status"]="failed_or_partial";report["failure"]=str(e);report["traceback"]=traceback.format_exc();print(report["traceback"],flush=True)
  raise
 finally:
  if srv:srv.stop()
  combine(out,report);archive(out,final=True)
  print("FINAL",report["status"],report["native_seconds"],out,flush=True)
if __name__=="__main__":main()
