# @title 9. LIVoice-Simul-4B: one matched Mandarin clip per native CPU checkpoint
# Change only LIVOICE_TURN from 1 through 6 after saving the previous actual output.
LIVOICE_TURN=1
assert 1<=LIVOICE_TURN<=6
LIVOICE=B.fresh(f'translation_livoice_turn{LIVOICE_TURN:02}')
try:
    from kaggle_secrets import UserSecretsClient
    src=B.git_pinned('https://github.com/Tencent/LIVoice-Simul.git','3744e42bc8dee275a18905ac76632b5a3c290d4e',B.WORK/'livoice-src')
    weights=B.WORK/'livoice_weights'
    print('EXPLICIT CPU test: genuine native translation; speed is not comparable to GPU.',flush=True)
    cpu=B.VENV/'livoice_cpu';py=cpu/'bin/python'
    cpu_runner=ADAPTERS/'livoice_cpu'
    if not py.exists():B.shell([sys.executable,'-m','uv','venv','--seed','--python','3.12',cpu])
    marker=cpu/'deps-verified'
    if not marker.exists():
        B.shell([py,'-m','pip','install','--no-cache-dir','--index-url','https://download.pytorch.org/whl/cpu','torch==2.9.1','torchaudio==2.9.1'])
        B.shell([py,'-m','pip','install','--no-cache-dir','-r',cpu_runner/'cpu-requirements.txt','-c',cpu_runner/'cpu-constraints.txt','safetensors','psutil','socksio'])
        B.shell([py,'-c','import torch,torchaudio,numpy,soundfile; assert torch.__version__=="2.9.1+cpu"'])
        marker.write_text('verified')
    # Download and SHA-verify official checkpoint once per live session.
    if not (weights/'download_verified.json').exists():
        token=UserSecretsClient().get_secret('HF_TOKEN')
        if not token:raise RuntimeError('Attach a read-only Kaggle HF_TOKEN secret with approved LIVoice repository access.')
        try:
            subprocess.run([str(py),str(ADAPTERS/'livoice_gpu_adapter.py'),'--fetch-only','--explicit-cpu-fetch','--model-dir',str(weights)],env={**B.public_env(),'HF_TOKEN':token},check=True)
        finally:del token
    # Native code/weights are unmodified apart from allowing one clip and preserving its index.
    original=(cpu_runner/'run_cpu_batch.py').read_text()
    edits=[
        ('nargs=6,type=pathlib.Path','nargs="+",type=pathlib.Path'),
        ('a=p.parse_args()','p.add_argument("--start-index",type=int,default=1)\n    a=p.parse_args()'),
        ('enumerate(a.teacher_wavs,1)','enumerate(a.teacher_wavs,a.start_index)'),
        ('if report["native_files"]==6 else','if report["native_files"]==len(a.teacher_wavs) else'),
        ('/6 native CPU translations','/{len(a.teacher_wavs)} native CPU translations')]
    for before,after in edits:
        assert original.count(before)==1,before
        original=original.replace(before,after)
    single=cpu_runner/'run_cpu_checkpoint.py';single.write_text(original)
    B.run_worker([py,single,'--model-dir',weights,'--source-dir',src,'--teacher-wavs',ZH[LIVOICE_TURN-1],'--start-index',str(LIVOICE_TURN),'--source-lang','zh','--target-lang','en','--output-dir',LIVOICE],LIVOICE,['native-*.wav'],extra_env={'HF_HUB_OFFLINE':'1','TRANSFORMERS_OFFLINE':'1'})
except Exception as e:failure('LIVoice-Simul-4B individual checkpoint',LIVOICE,e)
finally:
    try:B.finalize_translation('LIVoice-Simul-4B explicit CPU checkpoint',LIVOICE,sorted(LIVOICE.glob('native-*.wav')))
    except Exception as e:failure('LIVoice finalization',LIVOICE,e)
    LIV_ZIP=B.pack(LIVOICE)
    print('Preserving verified temporary model for next clip within this runtime; back up native WAV and report now.')
