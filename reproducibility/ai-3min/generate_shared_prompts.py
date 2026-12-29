import json,hashlib,zipfile,os,time
from pathlib import Path
import soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
from importlib.metadata import version
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
j=json.loads(Path('prompts.json').read_text())
engine=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
j['input_model']={'release':'https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.1','onnx_sha256':sha('kokoro-v1.0.onnx'),'voice_file_sha256':sha('voices-v1.0.bin'),'version':version('kokoro-onnx'),'lang':'en-us','speed':1.0,'sample_format':'PCM_16'}
for q in j['prompts']:
    a,sr=engine.create(q['text'],voice='af_heart',speed=1.0,lang='en-us')
    assert sr==24000 and len(a) and np.isfinite(a).all() and np.sqrt(np.mean(a*a))>0.003
    sf.write(q['file'],a,sr,subtype='PCM_16')
    q.update(sha256=sha(q['file']),duration_sec=len(a)/sr,sample_rate=sr)
    print(q['id'],q['duration_sec'],q['sha256'],flush=True)
ref="Hello, my name is Michael. I enjoy explaining new ideas clearly and naturally. Let's explore a fascinating subject together."
a,sr=engine.create(ref,voice='am_michael',speed=1.0,lang='en-us')
sf.write('male_reference.wav',a,sr,subtype='PCM_16')
j['haru_male_reference']={'file':'male_reference.wav','voice':'am_michael','text':ref,'sha256':sha('male_reference.wav'),'duration_sec':len(a)/sr,'sample_rate':sr}
Path('prompts.final.json').write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
os.replace('prompts.final.json','prompts.json')
with zipfile.ZipFile('prompts.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for q in j['prompts']:z.write(q['file'],q['file'])
    z.write('male_reference.wav','male_reference.wav'); z.write('prompts.json','prompts.json')
with zipfile.ZipFile('prompts.zip') as z: assert z.testzip() is None
print('PROMPTS_READY',sha('prompts.zip'),flush=True)
