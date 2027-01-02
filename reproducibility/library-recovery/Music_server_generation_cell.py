LYRICS={'en': ('English', '[Verse]\nRain taps softly on my window\nAmber lights bloom down the lane\nI fold the day into a paper boat\nAnd send my little worries with the rain\n[Chorus]\nTomorrow brings a new blue morning\nI will start with gentle hope'), 'hi': ('Hindi', '[Verse]\nखिड़की पर बारिश की बूंदें\nगली में जलते पीले दीप\nकागज़ की नाव बनाकर मैंने\nचिंता भेजी पानी के बीच\n[Chorus]\nकल फिर नई सुबह आएगी\nमन में उम्मीद जगाएगी'), 'bn': ('Bengali', '[Verse]\nজানালাতে বৃষ্টির ফোঁটা\nগলির আলো নরম হলুদ\nকাগজ ভাঁজে ছোট্ট নৌকা\nভাসাই মনের চিন্তা দূর\n[Chorus]\nকালকে আসবে নতুন সকাল\nআশা জাগে মনের ভিতর'), 'ta': ('Tamil', '[Verse]\nசாளரத்தில் மழைத்துளிகள்\nவீதியெங்கும் மஞ்சள் ஒளி\nகாகிதத்தில் படகு செய்தேன்\nகவலைகளை நீரில் விட்டேன்\n[Chorus]\nநாளை புதிய காலை வரும்\nநம்பிக்கையுடன் என் மனம் மலரும்'), 'zh': ('Mandarin Chinese', '[Verse]\n雨滴轻轻敲着窗\n小巷灯火泛金黄\n折只纸船放水上\n让烦恼随流水远航\n[Chorus]\n明天又是新的晨光\n把微笑种在心房'), 'ja': ('Japanese', '[Verse]\n窓をたたく雨の音\n路地にともる琥珀色\n紙の舟に願いをのせ\n小さな悩みを流して\n[Chorus]\n明日は新しい朝が来る\n心に希望を咲かせよう'), 'es': ('Spanish', '[Verse]\nLa lluvia golpea mi ventana\nLa calle brilla de color miel\nDoblo un barco con papel\nY dejo mis dudas correr\n[Chorus]\nMañana habrá un cielo nuevo\nCon esperanza volveré'), 'ko': ('Korean', '[Verse]\n창가에 내리는 작은 빗방울\n골목에 피어나는 노란 불빛\n종이배 하나를 접어 띄우고\n오늘의 걱정을 물에 보내네\n[Chorus]\n내일은 새로운 아침이 와\n작은 희망이 마음에 피어나'), 'fr': ('French', '[Verse]\nLa pluie caresse ma fenêtre\nDans la ruelle un reflet doré\nJe plie un bateau de papier\nPour laisser mes soucis s’éloigner\n[Chorus]\nDemain naîtra un matin nouveau\nJe garderai l’espoir au chaud'), 'ar': ('Arabic', '[Verse]\nقطرات المطر تطرق نافذتي\nضوء أصفر يسكن زقاقي\nأطوي زورقاً من الورق\nوأترك همومي تمضي مع الماء\n[Chorus]\nغداً يشرق صباح جديد\nويزهر الأمل في قلبي')}
CASES={'ace_step': ['en', 'hi', 'bn', 'ta', 'ko', 'fr', 'ar'], 'flash': ['en', 'hi', 'ja', 'es'], 'ace_xl': ['hi', 'bn', 'ta'], 'yue2': ['en', 'zh']}
LABELS={'ace_step': 'ACE-Step 1.5 Turbo Q8_0 GGUF', 'flash': 'ACE Music V1 Flash Q4_0 GGUF', 'ace_xl': 'ACE-Step 1.5 XL Turbo Q8 DiT GGUF', 'yue2': 'YuE2-3B Q4_0 main + F16 VAE GGUF'}

STYLE='Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.'
def model_paths(key):
 m=MODEL_MANIFEST[key];root=MODELS/key;root.mkdir(exist_ok=True)
 paths=[]
 for f in m['files']:
  p=root/f['path'];url='https://huggingface.co/'+m['repo']+'/resolve/'+m['revision']+'/'+f['path']
  paths.append(fetch(url,p,f['bytes'],f['sha256']))
 return paths,root

import requests,base64,socket
HTTP=requests.Session();HTTP.trust_env=False
def start_server(key,paths,folder):
 family='ace_step' if key in ('ace_step','ace_xl') else ('ace_music' if key=='flash' else 'yue2')
 model=folder if key=='yue2' else paths[0]
 with socket.socket() as sk:
  sk.bind(('127.0.0.1',0));port=sk.getsockname()[1]
 base=f'http://127.0.0.1:{port}'
 log=RESULT/f'{key}_server.log'
 args=[str(CLI),'--host','127.0.0.1','--port',str(port),'--no-ui','--backend','cuda','--threads','4','--task','gen','--mode','offline','--model-id','benchmark','--family',family,'--model',str(model),'--log']
 if key in ('ace_step','ace_xl'):args+=['--session-option','ace_step.mem_saver=true']
 if key=='ace_xl':args+=['--load-option','ace_step.dit_model_path=acestep-v15-xl-turbo']
 if key=='flash':args+=['--session-option','ace_music.mem_saver_level=1']
 if key=='yue2':args+=['--session-option','yue2.model_gguf=yue2-3b-q4_0.gguf','--session-option','yue2.vae_gguf=yue2-vae-f16.gguf']
 with log.open('w') as f: proc=subprocess.Popen(args,env=ENV,stdout=f,stderr=subprocess.STDOUT,cwd=RUN)
 started=time.monotonic()
 try:
  for i in range(180):
   if proc.poll() is not None:raise RuntimeError(f'Server exit {proc.returncode}: '+log.read_text(errors='replace')[-2500:])
   try:
    r=HTTP.get(base+'/health',timeout=2)
    if r.ok:
     print('SERVER READY',key,'after',round(time.monotonic()-started,2),'s',r.text[:250],flush=True)
     return proc,base,log
   except requests.RequestException:pass
   time.sleep(2)
  raise RuntimeError('Server readiness timeout')
 except BaseException:
  if proc.poll() is None:proc.terminate()
  raise
def generate_native(key,lang,base,log):
 name,lyric=LYRICS[lang];out=RESULT/f'{key}_{lang}.wav';meta=out.with_suffix('.json')
 if out.is_file() and meta.is_file():
  old=json.loads(meta.read_text())
  if old.get('status')=='native_audio_validated' and old.get('sha256')==sha(out):print('Already verified',key,lang,flush=True);return old
 caption=f'{name} lyrics, '+STYLE
 req={'seed':28301,'text':caption,'lyrics':lyric}
 if key in ('ace_step','ace_xl'):req.update({'language':lang,'task_route':'text2music','duration_sec':30,'num_inference_steps':8,'options':{'use_cot_caption':False}})
 elif key=='flash':req.update({'options':{'duration_sec':30}})
 else:req.update({'text':lyric,'options':{'style':caption,'cot':'off','num_inference_steps':8}})
 print('START',key,lang,flush=True);started=time.monotonic();d=None
 try:
  raw=HTTP.post(base+'/v1/tasks/run',json={'model':'benchmark','request':req},timeout=(10,1800))
  if not raw.ok:raise RuntimeError(f'HTTP {raw.status_code}: {raw.text[:1500]}')
  ans=raw.json();audio_b64=ans.get('audio');assert isinstance(audio_b64,str) and len(audio_b64)>10000,'No native audio returned'
  if audio_b64.startswith('data:'):audio_b64=audio_b64.split(',',1)[1]
  pcm=base64.b64decode(audio_b64,validate=True);assert pcm[:4]==b'RIFF','Expected WAV from native server'
  out.write_bytes(pcm);audio,sr=sf.read(out,dtype='float32',always_2d=True)
  assert sr>=16000 and len(audio)>sr*5 and np.isfinite(audio).all() and np.sqrt(np.mean(audio**2))>.0005
  d={'model':LABELS[key],'language':name,'language_code':lang,'prompt':caption,'lyrics':lyric,'native_seconds':len(audio)/sr,'sample_rate':sr,'channels':audio.shape[1],'peak':float(np.max(np.abs(audio))),'rms':float(np.sqrt(np.mean(audio**2))),'clipped_samples':int(np.sum(np.abs(audio)>=.9999)),'sha256':sha(out),'wall_seconds':time.monotonic()-started,'server_timing':ans.get('timing'),'status':'native_audio_validated','backend':'audio.cpp v0.9.9 CUDA server','checkpoint':MODEL_MANIFEST[key],'quality':'native waveform verified; sung language and lyrics need listening/ASR'}
 except Exception as e:
  d={'model':LABELS[key],'language':name,'language_code':lang,'lyrics':lyric,'status':'failed','error':f'{type(e).__name__}: {e}','wall_seconds':time.monotonic()-started}
  print('FAILED',key,lang,str(e),flush=True)
  if log.exists():print(log.read_text(errors='replace')[-2000:],flush=True)
 meta.write_text(json.dumps(d,ensure_ascii=False,indent=2));print('RESULT',key,lang,d['status'],d.get('native_seconds'),d.get('wall_seconds'),flush=True)
 return d
def stage(key):
 proc=None
 try:
  paths,folder=model_paths(key)
  proc,base,log=start_server(key,paths,folder)
  for lang in CASES[key]:
   if proc.poll() is not None:raise RuntimeError('model process stopped')
   generate_native(key,lang,base,log)
 except Exception as e:
  (RESULT/f'{key}_setup_error.json').write_text(json.dumps({'status':'failed','error':str(e)},indent=2))
  print('SETUP FAILED',key,str(e),flush=True)
 finally:
  if proc is not None and proc.poll() is None:
   proc.terminate()
   try:proc.wait(timeout=15)
   except subprocess.TimeoutExpired:proc.kill();proc.wait()
 print('Stage completed',key,flush=True)
