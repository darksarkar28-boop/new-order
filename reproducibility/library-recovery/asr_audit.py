import csv, hashlib, json, re, time, unicodedata, statistics
from collections import Counter
from pathlib import Path
from faster_whisper import WhisperModel
from rapidfuzz.distance import Levenshtein
ROOT=Path(__file__).resolve().parent; O=ROOT/'results'; O.mkdir(exist_ok=True)
MODEL=ROOT/'models/whisper-large-v3'
def norm(s):
 s=re.sub(r'\[[^\]]*\]',' ',s)
 s=unicodedata.normalize('NFC',s).casefold()
 return ' '.join(''.join(c if unicodedata.category(c)[0] in ('L','M','N') else ' ' for c in s).split())
def scores(ref,hyp,lang):
 r,h=norm(ref),norm(hyp); rc,hc=r.replace(' ',''),h.replace(' ','')
 # Prefix error is diagnostic only, since the original lyric prompt may extend beyond 30s of generation.
 pref_len=min(len(rc),len(hc))
 return {'reference_normalized':r,'hypothesis_normalized':h,'reference_chars':len(rc),'recognized_chars':len(hc),'cer_full':Levenshtein.distance(rc,hc)/max(len(rc),1),'wer_full':Levenshtein.distance(r.split(),h.split())/max(len(r.split()),1) if lang not in ('zh','ja') else None,'prefix_cer_length_matched':Levenshtein.distance(rc[:pref_len],hc)/max(pref_len,1),'char_length_ratio':len(hc)/max(len(rc),1)}
def atomic(p,obj):
 q=p.with_suffix('.tmp');q.write_text(json.dumps(obj,ensure_ascii=False,indent=2));q.replace(p)
def tr(p,lang=None):
 t=time.monotonic(); seg,info=model.transcribe(str(p),language=lang,beam_size=3,temperature=0.0,condition_on_previous_text=False,vad_filter=False,task='transcribe')
 parts=[{'start':s.start,'end':s.end,'text':s.text,'avg_logprob':s.avg_logprob,'no_speech_prob':s.no_speech_prob} for s in seg]
 return {'transcript':' '.join(x['text'].strip() for x in parts).strip(),'language':info.language,'language_probability':info.language_probability if lang is None else None,'language_forced':lang,'seconds':time.monotonic()-t,'segments':parts}
model=WhisperModel(str(MODEL),device='cpu',compute_type='int8',cpu_threads=4,num_workers=1);print('MODEL READY',flush=True)
# Haru: verify separate model-generated text from all 25 native clips, as well as delivered listening mix.
hp=next((ROOT/'haru').glob('extended_*/run.json'));meta=json.loads(hp.read_text());result=[]
for r in meta['turns']:
 p=hp.parent/f"turn_{r['turn']:02d}_native.wav"
 if not p.exists() or not r['accepted']:continue
 output=O/f"haru-turn-{r['turn']:02d}.json"
 if output.exists(): result.append(json.loads(output.read_text()));continue
 a=tr(p,'en');a.update({'turn':r['turn'],'native_text':r['native_text'],**scores(r['native_text'],a['transcript'],'en')});result.append(a);atomic(output,a);print('HARU',r['turn'],round(a['wer_full'],3),a['transcript'],flush=True)
merged=O/'haru-final-asr.json'
if not merged.exists():
 a=tr(ROOT/'haru/Haru_4B_native_speech_2min.wav','en');ref=' '.join(x['native_text'] for x in meta['turns'] if x['accepted']);a.update(scores(ref,a['transcript'],'en'));w=norm(a['transcript']).split();tri=list(zip(w,w[1:],w[2:]));a['trigram_repeat_ratio']=(len(tri)-len(set(tri)))/max(len(tri),1);a['turn_count']=len(result);a['mean_per_turn_wer']=statistics.mean(x['wer_full'] for x in result) if result else None;a['turns']=result;a['interpretation']='ASR-to-native-model-text agreement; not human MOS or factual correctness.';atomic(merged,a);print('HARU COMPLETE',a['wer_full'],a['mean_per_turn_wer'],flush=True)
# Full-mix music ASR: preliminary only, not vocal isolated. Use detected language separately from forced-language lyric check.
for p in sorted((ROOT/'music').glob('*.wav')):
 output=O/(p.stem+'-asr.json')
 if output.exists():continue
 j=json.loads(p.with_suffix('.json').read_text()); lang=j['language_code']; auto=tr(p,None)
 forced=auto if auto['language']==lang else tr(p,lang)
 obj={'file':p.name,'model':j['model'],'expected_language':lang,'auto':auto,'selected':forced,'lyrics':j['lyrics'],'normalized_scores':scores(j['lyrics'],forced['transcript'],lang),'method':'Whisper large-v3, int8 CPU, full mix; no vocal separation yet. Diagnostic only; full lyric may extend beyond sample.'}
 atomic(output,obj);print('MUSIC',p.name,auto['language'],round(obj['normalized_scores']['cer_full'],3),forced['transcript'][:100],flush=True)
print('ASR DONE',flush=True)
