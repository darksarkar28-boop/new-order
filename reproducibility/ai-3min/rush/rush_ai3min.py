"""Kaggle GPU orchestrator for Rush M1 experimental native bridge, not v1.9."""
import argparse, hashlib, json, os,pathlib,shutil,subprocess,sys,tempfile,wave,zipfile
ROOT=pathlib.Path(__file__).resolve().parent
def cmd(argv,env=None,cwd=None):
    print('RUN',[str(x) for x in argv],flush=True)
    subprocess.run(list(map(str,argv)),check=True,env=env,cwd=cwd)
def read_manifest(path,inp):
    doc=json.loads(path.read_text());assert doc['schema']=='ai-speech-benchmark-inputs/v1' and doc['language']=='en'
    rows=doc['prompts'];assert [r['id'] for r in rows]==[f'{i:02}' for i in range(1,13)]
    for r in rows:
        assert r['file']==f"prompt_{r['id']}.wav";p=inp/r['file'];assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
        with wave.open(str(p)) as w:
            assert (w.getnchannels(),w.getsampwidth(),w.getframerate())==(1,2,24000)
            assert abs(w.getnframes()/24000-r['duration_sec'])<.02
    return [{'turn':int(r['id']),'question':r['text']} for r in rows]
def main():
    p=argparse.ArgumentParser();p.add_argument('--manifest',required=True,type=pathlib.Path);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--input-dir',type=pathlib.Path);g.add_argument('--input-zip',type=pathlib.Path);p.add_argument('--run-dir',required=True,type=pathlib.Path);p.add_argument('--venv-python',type=pathlib.Path,required=True);p.add_argument('--work-dir',required=True,type=pathlib.Path);a=p.parse_args()
    run=a.run_dir.resolve();assert not run.exists();run.mkdir(parents=True)
    manifest=a.manifest.resolve();work=a.work_dir.resolve();work.mkdir(parents=True,exist_ok=True);runner=work/'rush_m1';assert not runner.exists();shutil.copytree(ROOT/'rush_m1',runner,ignore=shutil.ignore_patterns('__pycache__'))
    shutil.copyfile(ROOT/'rush_finalize.py',work/'rush_finalize.py')
    if a.input_zip:
        inp=work/'inputs';inp.mkdir()
        with zipfile.ZipFile(a.input_zip) as z:
            expected={f'prompt_{i:02}.wav' for i in range(1,13)}
            assert set(z.namelist())==expected
            for name in expected:
                assert z.getinfo(name).file_size<10_000_000
                (inp/name).write_bytes(z.read(name))
    else:inp=a.input_dir.resolve()
    rows=read_manifest(manifest,inp);(runner/'quiz_prompts.json').write_text(json.dumps(rows))
    py=a.venv_python.absolute();cmd([py,'-c','import torch; assert torch.cuda.is_available(); print(torch.__version__,torch.cuda.get_device_name(0))'])
    env={k:v for k,v in os.environ.items() if k not in ('HF_TOKEN','HUGGING_FACE_HUB_TOKEN','HUGGINGFACEHUB_API_TOKEN','HUGGINGFACE_HUB_TOKEN','PYTHONPATH')}
    env.update(HF_HUB_DISABLE_IMPLICIT_TOKEN='1',RUSH_RUN_DIR=str(run),RUSH_MANIFEST=str(manifest),S2S_INPUT_DIR=str(inp),S2S_INPUT_PATTERN='prompt_{i:02}.wav',HF_HOME=str(work/'hf_cache'))
    compat=runner/'compat';wh=runner/'wheels';sources=runner/'wheel_sources'
    for d in (compat,wh,sources):d.mkdir()
    try:
        cmd([py,'-m','pip','install','--no-cache-dir','transformers==5.12.1','accelerate==1.16.0','scipy','soundfile==0.13.1','safetensors','numpy','socksio'],env)
        cmd([py,'-m','pip','install','--no-cache-dir','--target',compat,'--no-deps',*'transformers==4.57.6 huggingface_hub==0.36.2 tokenizers==0.22.2 requests urllib3 idna charset-normalizer librosa==0.11.0 numba llvmlite scikit-learn threadpoolctl soxr pooch lazy-loader audioread decorator msgpack platformdirs einops sox narwhals onnxruntime==1.23.2 flatbuffers protobuf coloredlogs humanfriendly'.split()],env)
        cmd([py,'-m','pip','download','--no-deps','-d',wh,'qwen-asr==0.0.6','qwen-tts==0.1.1'],env)
        for wheel in sorted(wh.glob('*.whl')):
            with zipfile.ZipFile(wheel) as z:
                for item in z.infolist():assert not pathlib.Path(item.filename).is_absolute() and '..' not in pathlib.Path(item.filename).parts
                z.extractall(sources)
        cmd([py,runner/'fetch_pinned.py'],env,cwd=runner)
        env.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1');legacy={**env,'PYTHONPATH':f'{compat}:{sources}'}
        cmd([py,runner/'encode_audio.py'],legacy,cwd=runner)
        for limit in range(6,13):
            env['RUSH_TURN_LIMIT']=str(limit);legacy['RUSH_TURN_LIMIT']=str(limit)
            cmd([py,runner/'thinker_brief.py'],env,cwd=runner)
            cmd([py,runner/'compare_voices.py'],legacy,cwd=runner)
            report=json.loads((run/'rush-m1-ai-report.json').read_text())
            if report['native_speech']['duration_sec']>=165:break
        print('FINAL',json.dumps({k:report[k] for k in ('status','sections','native_speech')}),flush=True)
    except BaseException as e:
        (run/'FAILED_OR_PARTIAL.txt').write_text(f'{type(e).__name__}: {e}\nExisting checkpoint archives preserved. No substitute audio.\n');raise
if __name__=='__main__':main()
