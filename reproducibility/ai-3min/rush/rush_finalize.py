"""Validate and checkpoint genuine native Rush M1 compatibility speech, no audio editing."""
import argparse, hashlib, json, pathlib, shutil, struct, wave, zipfile
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def atomic_json(p,obj):
    t=p.with_suffix('.tmp'); t.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n');t.replace(p)
def inspect_wav(p):
    with wave.open(str(p)) as w:
        assert (w.getframerate(),w.getnchannels(),w.getsampwidth(),w.getcomptype())==(24000,1,2,'NONE')
        n=w.getnframes(); pcm=w.readframes(n)
    assert len(pcm)==n*2 and n>24000
    y=struct.unpack('<'+'h'*n,pcm);peak=max(abs(v) for v in y)
    clips=sum(abs(v)>=32767 for v in y);assert peak>80 and clips==0,(p,peak,clips)
    return pcm,{'duration_sec':n/24000,'samples':n,'sample_rate':24000,'peak_pcm16':peak,'clipping_samples':clips,'sha256':digest(p)}
def finalize(manifest,inputs,run,turn=None):
    prompts=json.loads(manifest.read_text())['prompts']; rows=[]; chunks=[]; members={manifest:'prompts.json'}
    for i,p in enumerate(prompts,1):
        folder=run/'voice_compare'; meta=folder/f'turn-{i:02}.json'; wav=folder/f'Ryan_reply_{i:02}.wav'
        if not meta.exists():break
        r=json.loads(meta.read_text());assert r['turn']==i and r['speaker']=='Ryan' and r['bridge']['injected'] and 0<r['bridge']['delta_max']<=.101
        assert r['response'].strip()
        pcm,w=inspect_wav(wav);assert abs(w['duration_sec']-r['duration'])<1e-6
        caller=inputs/p['file'];assert digest(caller)==p['sha256']
        e=run/'encoded'/f'turn-{i:02}.json';t=run/'thinker_brief'/f'turn-{i:02}.json'
        assert json.loads(t.read_text())['response']==r['response']
        row={**r,**w,'input_sha256':digest(caller),'input_filename':p['file'],'input_text_for_audit_only':p['text'],'encoder':json.loads(e.read_text()),'thinker':json.loads(t.read_text())}
        rows.append(row);chunks.append(pcm)
        for f in [meta,wav,e,t,run/'encoded'/f'audio_{i:02}.safetensors',run/'thinker_brief'/f'hidden_{i:02}.safetensors']:
            assert f.is_file();members[f]=str(f.relative_to(run))
        members[caller]='inputs/'+caller.name
    assert rows and (turn is None or rows[-1]['turn']==turn)
    joined=run/'rush-m1-ryan-ai-native.wav';tmp=joined.with_suffix('.tmp.wav')
    with wave.open(str(tmp),'wb') as w:
        w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000)
        for c in chunks:w.writeframes(c)
    tmp.replace(joined);_,stats=inspect_wav(joined)
    report={'model':'Rush M1 v0.3.0 experimental compatible audio-LoRA/thinker/hidden-bridge Ryan talker; NOT v1.9','language':'English','status':'target_met' if len(rows)>=6 and 165<=stats['duration_sec']<=205 else ('over_target' if stats['duration_sec']>205 else 'partial_or_short'),'sections':len(rows),'native_speech':stats,'sections_metrics':rows,'method':'Exact native WAV concatenation only. No padding, repeat, retime or external TTS. Input transcript only audit metadata; model receives audio. No independent ASR claimed.'}
    rp=run/'rush-m1-ai-report.json';atomic_json(rp,report)
    members[joined]=joined.name;members[rp]=rp.name
    dest=run/f'checkpoint-turn-{len(rows):02}.zip';temp=dest.with_suffix('.tmp')
    with zipfile.ZipFile(temp,'w',zipfile.ZIP_DEFLATED) as z:
        for p,name in members.items():z.write(p,name)
    with zipfile.ZipFile(temp) as z:assert z.testzip() is None
    temp.replace(dest)
    shutil.copyfile(dest,run/'rush-m1-ai-final-latest.zip')
    print('CHECKPOINT',dest,'SHA256',digest(dest),'NATIVE',stats['duration_sec'],flush=True)
    return report
if __name__=='__main__':
    a=argparse.ArgumentParser()
    for x in ('manifest','input-dir','run-dir'):a.add_argument('--'+x,required=True,type=pathlib.Path)
    a.add_argument('--turn',type=int);v=a.parse_args();finalize(v.manifest,v.input_dir,v.run_dir,v.turn)
