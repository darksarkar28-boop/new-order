import array, csv, hashlib, json, math, re, secrets, shutil, subprocess, wave
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parent
M=ROOT/'music'; O=ROOT/'results'; O.mkdir(exist_ok=True)
B=ROOT/'blind'; B.mkdir(exist_ok=True)
def loudness(p, duration=None):
 cmd=['ffmpeg','-hide_banner','-nostats','-i',str(p)]
 if duration: cmd+=['-t',str(duration)]
 cmd+=['-af','loudnorm=I=-14:TP=-1:LRA=11:print_format=json','-f','null','-']
 q=subprocess.run(cmd,capture_output=True,text=True,check=True)
 return json.loads(re.findall(r'\{[^{}]+\}',q.stderr)[-1])
def row(p, expected=None):
 with wave.open(str(p),'rb') as r:
  assert r.getsampwidth()==2; sr=r.getframerate(); n=r.getnframes(); ch=r.getnchannels()
  x=np.frombuffer(r.readframes(n),dtype='<i2').astype(np.float64)/32768.0
 sha=hashlib.sha256(p.read_bytes()).hexdigest()
 if expected: assert sha == expected['sha256'],p
 peak=np.max(np.abs(x)); count=int((np.abs(x)>=.9999).sum()); exact=int((np.abs(x)>=32767/32768).sum())
 vol=loudness(p)
 return {'file':p.name,'sha256':sha,'duration_s':n/sr,'sample_rate':sr,'channels':ch,'samples':int(x.size),'sample_peak':float(peak),'sample_peak_dbfs':20*math.log10(peak),'true_peak_dbtp':float(vol['input_tp']),'lufs_i':float(vol['input_i']),'loudness_range_lu':float(vol['input_lra']),'near_fullscale_samples':count,'exact_clip_samples':exact,'near_fullscale_pct':count/x.size*100,'generation_model':expected.get('model') if expected else 'Haru-4B','language':expected.get('language') if expected else 'English','generation_seconds':expected.get('wall_seconds') if expected else None}
rows=[]
for p in sorted(M.glob('*.wav')):
 j=json.loads(p.with_suffix('.json').read_text());r=row(p,j); rows.append(r);print(p.name,r['lufs_i'],r['true_peak_dbtp'],r['near_fullscale_samples'],flush=True)
haru=row(ROOT/'haru/Haru_4B_native_speech_2min.wav'); (O/'haru-waveform.json').write_text(json.dumps(haru,indent=2))
(O/'music-waveform.json').write_text(json.dumps(rows,indent=2,ensure_ascii=False))
with (O/'music-waveform.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
# Each candidate is a 30 s excerpt, generated for blind listening without overwriting original source.
matches={'English':['ace_step_en','flash_en','yue2_en'],'Hindi':['ace_step_hi','flash_hi','ace_xl_hi'],'Bengali':['ace_step_bn','ace_xl_bn'],'Tamil':['ace_step_ta','ace_xl_ta']}
key={};pair_rows=[]
for language, names in matches.items():
 ids=[]
 for name in names:
  p=M/(name+'.wav'); v=loudness(p,30); blind=secrets.token_hex(5); key[blind]=name;ids.append(blind)
  a=v
  filt=f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={a['input_i']}:measured_TP={a['input_tp']}:measured_LRA={a['input_lra']}:measured_thresh={a['input_thresh']}:offset={a['target_offset']}:linear=true:print_format=json"
  subprocess.run(['ffmpeg','-v','error','-y','-i',str(p),'-t','30','-af',filt,'-ar','48000','-ac','2','-c:a','pcm_s16le',str(B/(blind+'.wav'))],check=True)
  bv=loudness(B/(blind+'.wav'));pair_rows.append({'id':blind,'language':language,'lufs_i':float(bv['input_i']),'true_peak_dbtp':float(bv['input_tp'])})
 import random; random.SystemRandom().shuffle(ids); matches[language]=ids
(O/'blind-key.json').write_text(json.dumps(key,indent=2));(O/'blind-normalization.json').write_text(json.dumps(pair_rows,indent=2))
(B/'manifest.json').write_text(json.dumps(matches))
print('Haru:',haru,flush=True)
