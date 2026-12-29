"""Launch one or all pending English AI-speech Kaggle cases after music completes.
This launcher does not run any model until explicitly executed in a GPU notebook.
"""
from pathlib import Path
import argparse,hashlib,json,os,subprocess,sys,urllib.request,zipfile,time
ROOT=Path('/kaggle/temp/ai_3min_gpu')
OUT=Path('/kaggle/working/ai_3min')
REPO='https://raw.githubusercontent.com/darksarkar28-boop/new-order/'
FIX='92c3ba8dfdd0e744d10fbddf764eb4fefeac9a68'
PIN={'edgein':'149c29fca4e7a0815df897022c2a4ee2564a96ef','rush':'bcfc55a4909960d488d444a952c036cbc45739cc','haru':'f502704039429cfab42b7dab5c0b38e63cf33ea9'}
RUSH_FILES=['rush_ai3min.py','rush_finalize.py','rush_m1/asr_base/manifest.json','rush_m1/bundle/config.json','rush_m1/bundle/decode_contract.json','rush_m1/compare_voices.py','rush_m1/encode_audio.py','rush_m1/fetch_pinned.py','rush_m1/hf_manifest.json','rush_m1/qwen_base/manifest.json','rush_m1/thinker_brief.py','rush_m1/tts_base/manifest.json']
def run(args):
    print('AI3MIN_RUN',*[str(x) for x in args],flush=True)
    subprocess.run([str(x) for x in args],check=True)
def fetch(pin,path,target):
    target.parent.mkdir(parents=True,exist_ok=True)
    raw=urllib.request.urlopen(REPO+pin+'/'+path,timeout=90).read()
    target.write_bytes(raw)
    print('AI3MIN_FETCH',path,hashlib.sha256(raw).hexdigest(),flush=True)
def prepare():
    ROOT.mkdir(parents=True,exist_ok=True);OUT.mkdir(parents=True,exist_ok=True)
    inp=ROOT/'inputs';inp.mkdir(exist_ok=True)
    z=ROOT/'prompts.zip';fetch(FIX,'reports/ai-3min/inputs/prompts.zip',z)
    assert hashlib.sha256(z.read_bytes()).hexdigest()=='0478551e9999462e607712622ba23221785c91ed2a6e24ff116a201315ce3e4a'
    with zipfile.ZipFile(z) as f:
        assert f.testzip() is None
        allowed={f'prompt_{i:02}.wav' for i in range(1,13)}|{'prompts.json','male_reference.wav'}
        assert set(f.namelist())==allowed
        for n in allowed:(inp/n).write_bytes(f.read(n))
    j=json.loads((inp/'prompts.json').read_text())
    for r in j['prompts']:
        assert hashlib.sha256((inp/r['file']).read_bytes()).hexdigest()==r['sha256']
    assert hashlib.sha256((inp/'male_reference.wav').read_bytes()).hexdigest()==j['haru_male_reference']['sha256']
    print('AI3MIN_INPUTS_VERIFIED',len(j['prompts']),flush=True)
    return inp
def env(name):
    p=ROOT/(name+'-venv')
    if not (p/'bin/python').exists():run([sys.executable,'-m','uv','venv','--seed','--system-site-packages',p])
    py=p/'bin/python'
    run([py,'-c','import torch;assert torch.cuda.is_available();print(torch.__version__,torch.cuda.get_device_name(0))'])
    return py
def run_case(name,inp):
    if name=='edgein':
        p=ROOT/'edgein-code'
        for f in ['edgein_ai_3min.py','edgein_requirements.txt']:fetch(PIN[name],'reproducibility/ai-3min/'+f,p/f)
        py=env(name);run([py,'-m','pip','install','--no-cache-dir','-r',p/'edgein_requirements.txt'])
        run([py,p/'edgein_ai_3min.py','--input-dir',inp,'--input-manifest',inp/'prompts.json','--source-dir',ROOT/'edgein-source','--weights-dir',ROOT/'edgein-weights','--out',OUT/'edgein'])
    elif name=='rush':
        p=ROOT/'rush-code'
        for f in RUSH_FILES:fetch(PIN[name],'reproducibility/ai-3min/rush/'+f,p/f)
        py=env(name)
        run([py,p/'rush_ai3min.py','--manifest',inp/'prompts.json','--input-dir',inp,'--venv-python',py,'--work-dir',ROOT/'rush-work','--run-dir',OUT/'rush'])
    elif name=='haru':
        p=ROOT/'haru-code'
        for f in ['haru_colab_adapter.py','haru_ai_3min.py','requirements.sh']:fetch(PIN[name],'reproducibility/ai-3min/haru/'+f,p/f)
        base=ROOT/'haru-env'
        run(['bash',p/'requirements.sh',base])
        run([base/'venv/bin/python',p/'haru_ai_3min.py','--manifest',inp/'prompts.json','--male-reference',inp/'male_reference.wav','--output-dir',OUT/'Haru_AI_English'])
def main():
    a=argparse.ArgumentParser();a.add_argument('--model',choices=['all','edgein','rush','haru'],required=True);a.add_argument('--validate-input-only',action='store_true');args=a.parse_args()
    inp=prepare()
    if args.validate_input_only:return
    run(['nvidia-smi','--query-gpu=name,memory.total,memory.free','--format=csv'])
    names=['edgein','rush','haru'] if args.model=='all' else [args.model]
    for name in names:
        target=OUT/('Haru_AI_English' if name=='haru' else name)
        if target.exists():
            print('AI3MIN_EXISTS_REVIEW_BEFORE_RETRY',name,str(target),flush=True);continue
        marker=OUT/(name+'_launcher_status.json')
        start=time.time()
        try:
            run_case(name,inp)
            state={'case':name,'status':'exit0','elapsed_sec':time.time()-start}
        except Exception as e:
            state={'case':name,'status':'failed','error':str(e)[:500],'elapsed_sec':time.time()-start}
        marker.write_text(json.dumps(state,indent=2))
        print('AI3MIN_FAMILY_EXIT',json.dumps(state),flush=True)
    print('AI3MIN_CELL_TERMINAL',flush=True)
if __name__=='__main__':main()
