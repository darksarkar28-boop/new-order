"""Haru-4B pinned native S2S benchmark; no generated script, ASR/TTS substitutes or duration editing.
Input prompts are shared byte-identical WAVs. Only original model frames are exported.
"""
from __future__ import annotations
import argparse, hashlib, json, math, os, time, zipfile
from pathlib import Path
import numpy as np
import torch
from haru_colab_adapter import (MODEL, REV, SOURCE, SR, FRAME, DuplexSession, DuplexConfig,
    prepare_reference, render_card, card_templates, read_input, load_model, frame_audio, wav, json_atomic)

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def active(frame):
    return np.sqrt(np.mean(frame.astype(np.float64)**2)) >= 0.0025 and np.max(np.abs(frame)) >= .008

def backup(out):
    zpath=out.parent/(out.name+'.zip')
    tmp=zpath.with_suffix('.tmp.zip')
    with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=3) as z:
        for path in sorted(out.rglob('*')):
            if path.is_file() and '.tmp.' not in path.name:
                z.write(path,path.relative_to(out))
    os.replace(tmp,zpath)

def start(model,ref,seed):
    card=render_card({"persona":"Daniel, an adult male English-speaking AI educator. Speak in natural, clear English. He is presenting a coherent public mini-lecture about artificial intelligence. Answer the spoken cues with complete explanatory sections, not dialogue, not questions. Avoid filler and repetition, and continue until each section's idea is complete.",
      "name":"Daniel","gender":"male","other_name":"Producer","relationship":"Presenter and producer",
      "situation":"The producer provides one spoken direction at a time. Daniel gives the requested distinct spoken presentation section."},card_templates()["templates"]["en"])
    sess=DuplexSession(model,system_prompt=card,reference=ref,config=DuplexConfig(seed=seed,codec_backend="torch",speak_first=False))
    initial=frame_audio(sess.start(),0)
    return sess,initial,1

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--manifest',required=True,type=Path)
    p.add_argument('--male-reference',required=True,type=Path)
    p.add_argument('--output-dir',required=True,type=Path)
    p.add_argument('--precision',choices=['bf16','fp16'],default='bf16')
    p.add_argument('--target-seconds',type=float,default=180)
    p.add_argument('--max-tail-seconds',type=float,default=45)
    p.add_argument('--seed',type=int,default=1234)
    a=p.parse_args()
    assert 5<=a.max_tail_seconds<=60 and 165<=a.target_seconds<=205
    manifest=json.loads(a.manifest.read_text()); root=a.manifest.parent
    assert manifest['language']=='en'
    prompts=manifest['prompts']; assert len(prompts)>=6
    paths=[]
    for r in prompts:
        path=(root/r['file']).resolve(); assert path.parent==root.resolve()
        h=r.get('sha256') or r.get('wav_sha256')
        if not h: raise ValueError(f"Missing input hash for {r['file']}")
        if sha(path)!=h: raise RuntimeError(f"Input hash mismatch for {path}")
        paths.append(path)
    ref=prepare_reference(read_input(a.male_reference),max_seconds=15)
    assert len(ref)>=3*SR
    out=a.output_dir; out.mkdir(parents=True,exist_ok=True)
    assert not any(out.iterdir()), 'Use a fresh run directory'
    meta={'model':MODEL,'revision':REV,'source_commit':SOURCE,'precision':a.precision,
          'manifest_sha256':sha(a.manifest),'reference_sha256':sha(a.male_reference),
          'reference':'synthetic male Michael conditioned only, not included in outputs',
          'target_seconds':a.target_seconds,'target_range_seconds':[165,205],
          'status':'starting','turns':[]}
    rows=meta['turns']; selected=[]; duration=0.; active_duration=0.
    (out/'input_manifest.json').write_text(a.manifest.read_text())
    json_atomic(out/'run.json',meta); backup(out)
    model=load_model(a.precision)
    try:
        with torch.inference_mode():
            sess,initial,idx=start(model,ref,a.seed); wav(out/'session_01_initial.wav',initial)
            session=1; consecutive_silent=0
            for n,(item,path) in enumerate(zip(prompts,paths),1):
                if n>6 and duration>=165: break
                caller=read_input(path)
                input_aligned=np.pad(caller,(0,(-len(caller))%FRAME))
                input_frames=len(input_aligned)//FRAME
                parts=[]; flags=[]; texts=[]; error=None; end=False; first_audio=None
                quiet_after_input=0; active_count=0
                torch.cuda.reset_peak_memory_stats(); t0=time.monotonic()
                try:
                    for i in range(input_frames+math.ceil(a.max_tail_seconds*SR/FRAME)):
                        signal=input_aligned[i*FRAME:(i+1)*FRAME] if i<input_frames else np.zeros(FRAME,np.float32)
                        frame=sess.step(signal); y=frame_audio(frame,idx); idx+=1
                        parts.append(y); texts.append(frame.text or '')
                        aud=active(y); flags.append(aud); active_count+=int(aud)
                        if aud and first_audio is None:
                            torch.cuda.synchronize(); first_audio=time.monotonic()-t0
                        if i>=input_frames:
                            quiet_after_input=0 if aud else quiet_after_input+1
                            if active_count>=4 and quiet_after_input>=15: break
                            if active_count<4 and quiet_after_input>=90: break
                        if frame.done: end=True; break
                    torch.cuda.synchronize()
                except Exception as e: error=f'{type(e).__name__}: {e}'
                elapsed=time.monotonic()-t0
                raw=np.concatenate(parts) if parts else np.array([],np.float32)
                base=out/f'turn_{n:02d}'
                row={'turn':n,'prompt_id':str(item['id']),'prompt_text':item.get('text',''),
                     'input_sha256':sha(path),'session':session,'native_text':''.join(texts),
                     'native_text_chunks':texts,'elapsed_s':elapsed,'first_audio_s':first_audio,
                     'raw_model_s':len(raw)/SR,'active_frames':active_count,
                     'active_frame_seconds':active_count*FRAME/SR,'finished_native_session':end,
                     'input_fully_consumed':len(parts)>=input_frames,'error':error,
                     'peak_vram_gib':torch.cuda.max_memory_allocated()/2**30}
                if len(raw):
                    rp=base.with_name(base.name+'_raw.wav'); wav(rp,raw); row['raw_sha256']=sha(rp)
                    row['native_peak']=float(np.max(np.abs(raw)))
                    row['samples_abs_ge_0_999']=int(np.count_nonzero(np.abs(raw)>=.999))
                ix=np.flatnonzero(flags)
                if len(ix)>=4 and len(parts)>=input_frames and not error:
                    start_frame=max(0,int(ix[0])-1); stop_frame=min(len(parts),int(ix[-1])+2)
                    span=raw[start_frame*FRAME:stop_frame*FRAME].copy()
                    sp=base.with_name(base.name+'_speech_span.wav'); wav(sp,span)
                    row.update(status='native_audio_pending_asr',speech_span_s=len(span)/SR,
                          speech_span_start_sample=start_frame*FRAME,speech_span_end_sample=stop_frame*FRAME,
                          speech_span_sha256=sha(sp))
                    selected.append(span); duration+=len(span)/SR; active_duration+=active_count*FRAME/SR
                    consecutive_silent=0
                else:
                    row.update(status='partial_or_unusable',speech_span_s=0)
                    consecutive_silent+=1
                if selected: wav(out/'Haru_AI_English_native_speech.wav',np.concatenate(selected))
                rows.append(row); json_atomic(base.with_suffix('.json'),row)
                meta.update(status='in_progress',selected_speech_span_seconds=duration,
                            threshold_active_seconds=active_duration,accepted_turns=len(selected))
                if selected: meta['combined_sha256']=sha(out/'Haru_AI_English_native_speech.wav')
                json_atomic(out/'run.json',meta); backup(out); print(row,flush=True)
                if error or end or consecutive_silent>=2:
                    del sess; torch.cuda.empty_cache()
                    session+=1
                    sess,initial,idx=start(model,ref,a.seed+session)
                    wav(out/f'session_{session:02d}_initial.wav',initial)
                    consecutive_silent=0
            meta['status']='duration_in_range_pending_independent_asr' if 165<=duration<=205 else 'duration_shortfall_or_overrun_pending_independent_asr'
            meta['duration_shortfall_s']=max(0.,a.target_seconds-duration)
    except Exception as e:
        meta['status']='failed_partial'; meta['error']=str(e); raise
    finally:
        json_atomic(out/'run.json',meta); backup(out)
    print(json.dumps(meta,ensure_ascii=False),flush=True)

if __name__=='__main__': main()
