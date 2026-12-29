import gc,json,time,argparse,hashlib,subprocess
from pathlib import Path
import numpy as np, soundfile as sf, torch
from haru import DuplexSession,DuplexConfig
from haru.audio import prepare_reference
from haru.prompt import card_templates,render_card
from haru_colab_adapter import load_model,frame_audio,wav,json_atomic,read_input,SR,FRAME,MODEL,REV,SOURCE
p=argparse.ArgumentParser();p.add_argument('--fixtures',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--precision',default='bf16');a=p.parse_args()
O=a.out;O.mkdir(parents=True,exist_ok=True);assert not (O/'run.json').exists(),'new output dir required'
F=a.fixtures;inputs=sorted(F.glob('teacher_*.wav'));assert len(inputs)==6
manifest=json.loads((F/'manifest.json').read_text())
for file in inputs+[F/'male_reference.wav']: assert hashlib.sha256(file.read_bytes()).hexdigest()==manifest[file.name]['sha256'],file.name
ref=prepare_reference(read_input(F/'male_reference.wav'),max_seconds=15);assert len(ref)>=3*SR
card=render_card({'persona':'Daniel is a first-year male student. He listens to his female teacher and answers her environmental-science questions naturally in two concise spoken sentences, with no repeated greeting. He is friendly and attentive.','name':'Daniel','gender':'male','other_name':'Teacher','relationship':'Student and teacher','situation':'An English oral examination on the environment. The female teacher speaks first; respond directly in natural conversational English without narrating.'},card_templates()['templates']['en'])
model=load_model(a.precision);sess=None;idx=0;reset_count=0;rows=[];accepted=[];fail_streak=0
def start():
 global sess,idx,reset_count
 if sess is not None:del sess;gc.collect();torch.cuda.empty_cache()
 sess=DuplexSession(model,system_prompt=card,reference=ref,config=DuplexConfig(seed=1731+reset_count,codec_backend='torch',speak_first=False))
 first=sess.start();wav(O/f'session_{reset_count:02d}_first.wav',frame_audio(first,0));idx=1
def active(y):return np.sqrt(np.mean(y.astype(np.float64)**2))>0.004 and np.count_nonzero(np.abs(y)>.008)>FRAME*.015
def checkpoint():
 json_atomic(O/'run.json',{'model':MODEL,'revision':REV,'source':SOURCE,'precision':a.precision,'status':'in_progress','turns':rows,'accepted_native_s':sum(len(x)/SR for x in accepted),'session_resets':reset_count})
 if accepted:
  signal=np.concatenate([x for i,z in enumerate(accepted) for x in ([np.zeros(int(.16*SR),np.float32),z] if i else [z])]);wav(O/'model_only_raw.wav',signal)
with torch.inference_mode():
 start()
 for n,path in enumerate(inputs,1):
  caller=read_input(path);padded=np.pad(caller,(0,(-len(caller))%FRAME));parts=[];texts=[];alive=True;t=time.monotonic();seen=0;quiet=0;first=None
  def step(x):
   global idx
   f=sess.step(x);y=frame_audio(f,idx);idx+=1;parts.append(y);texts.append(f.text or '');return y,not f.done
  for j in range(0,len(padded),FRAME):
   y,alive=step(padded[j:j+FRAME]);seen+=int(active(y));quiet=0 if active(y) else quiet+1
   if first is None and active(y):first=time.monotonic()-t
   if not alive:break
  if alive:
   for k in range(round(26*SR/FRAME)):
    y,alive=step(np.zeros(FRAME,np.float32));heard=active(y);seen+=int(heard);quiet=0 if heard else quiet+1
    if first is None and heard:first=time.monotonic()-t
    if not alive or (seen>=10 and quiet>=10) or (seen<4 and k>=round(18*SR/FRAME)):break
  torch.cuda.synchronize();reply=np.concatenate(parts);wav(O/f'turn_{n:02d}_raw.wav',reply);wav(O/f'turn_{n:02d}_caller.wav',caller)
  mask=[k for k,y in enumerate(parts) if active(y)];utterance=''.join(texts).strip();candidate=None
  if len(mask)>=8 and len(utterance.split())>=5:
   lo=max(mask[0]-1,0);hi=min(mask[-1]+2,len(parts));candidate=reply[lo*FRAME:hi*FRAME]
  exact=utterance.casefold().strip(' .!?');duplicate=any(exact==r.get('native_text','').casefold().strip(' .!?') for r in rows if r.get('accepted'))
  ok=candidate is not None and len(candidate)>=2*SR and not duplicate
  if ok:accepted.append(candidate);wav(O/f'turn_{n:02d}_native.wav',candidate);fail_streak=0
  else:fail_streak+=1
  row={'turn':n,'input_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'native_text':utterance,'accepted':bool(ok),'native_span_s':len(candidate)/SR if candidate is not None else 0,'input_s':len(caller)/SR,'timeline_s':len(reply)/SR,'first_audible_s':first,'elapsed_s':time.monotonic()-t,'model_peak':float(np.max(np.abs(reply))),'raw_clipped_samples':int(np.sum(np.abs(reply)>=1)),'session':reset_count};rows.append(row);checkpoint();print(row,flush=True)
  
  if not alive or fail_streak>=2:
   reset_count+=1;fail_streak=0;start()
if not accepted:raise RuntimeError('No usable native speech; raw per-turn files preserved')
raw=O/'model_only_raw.wav';y,sr=sf.read(raw,dtype='float32');duration=len(y)/sr
final=O/'Haru_native_speech_actual.wav';factor=1
peak=float(np.max(np.abs(y)));gain=min(1,.95/max(peak,1e-9));temp=O/'native_listening_source.wav';sf.write(temp,y*gain,sr,subtype='PCM_16')
subprocess.run(['ffmpeg','-v','error','-y','-i',str(temp),'-af',f'atempo={factor:.9f}',str(final)],check=True)
final_pcm,rate=sf.read(final,dtype='float32');meta={'model':MODEL,'revision':REV,'source':SOURCE,'precision':a.precision,'status':'native_output_pending_independent_ASR','turns':rows,'accepted_native_seconds':sum(len(z)/SR for z in accepted),'raw_duration':duration,'listening_seconds':len(final_pcm)/rate,'pitch_preserving_tempo':factor,'gain':gain,'session_resets':reset_count,'native_only':True,'clipped_samples_listening':int(np.sum(np.abs(final_pcm)>=.999))};json_atomic(O/'run.json',meta);print(meta,flush=True)
