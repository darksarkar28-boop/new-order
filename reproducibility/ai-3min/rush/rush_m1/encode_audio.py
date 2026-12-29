"""Experimental GPU port of released M1 12.5 Hz audio feature path.
Uses official Qwen3-ASR encoder and exact Rush audio LoRA tensors.
The publisher's rush_audio_frontend helper is absent; no missing learned tensor is invented.
"""
import json,os,pathlib,sys,types,time
import numpy as np,soundfile as sf,torch
from torch import nn
from torch.nn import functional as F
from safetensors import safe_open
from safetensors.torch import load_file,save_file
from scipy.signal import resample_poly
from math import gcd
root=pathlib.Path(__file__).resolve().parent; run=pathlib.Path(os.environ["RUSH_RUN_DIR"]); out=run/"encoded";out.mkdir(parents=True,exist_ok=False)
assert torch.cuda.is_available(),"CUDA required"; device=torch.device("cuda:0")
inputs=pathlib.Path(os.environ["S2S_INPUT_DIR"]); pattern=os.environ.get("S2S_INPUT_PATTERN","teacher_{i:02}.wav")
torch.set_num_threads(4);torch.set_num_interop_threads(1)
# Import official wheel's encoder source without unrelated CLI/UI/ASR-language helpers.
p=root/"wheel_sources/qwen_asr"
for name,loc in [("qwen_asr",p),("qwen_asr.core",p/"core"),("qwen_asr.core.transformers_backend",p/"core"/"transformers_backend")]:
 x=types.ModuleType(name);x.__path__=[str(loc)];sys.modules[name]=x
from qwen_asr.core.transformers_backend.modeling_qwen3_asr import Qwen3ASRAudioEncoder
from qwen_asr.core.transformers_backend.configuration_qwen3_asr import Qwen3ASRAudioEncoderConfig
from transformers import WhisperFeatureExtractor
class ExactLoRA(nn.Module):
 def __init__(self,base,A,B,scale):
  super().__init__();self.base=base;self.register_buffer("A",A.float());self.register_buffer("B",B.float());self.scale=scale
  assert tuple(A.shape)==(A.shape[0],base.in_features) and tuple(B.shape)==(base.out_features,A.shape[0])
 def forward(self,x):
  y=self.base(x);return y+(F.linear(F.linear(x.float(),self.A),self.B)*self.scale).to(y.dtype)
def apply(model,path):
 a=load_file(path);pairs={}
 for key,val in a.items():
  assert key.startswith("base_model.model.");key=key.removeprefix("base_model.model.")
  module,which=key.rsplit(".lora_",1);which=which.split(".")[0]
  pairs.setdefault(module,{})[which]=val
 for name,pair in pairs.items():
  assert set(pair)=={"A","B"}
  m=model.get_submodule(name);parent,_,leaf=name.rpartition(".")
  setattr(model.get_submodule(parent),leaf,ExactLoRA(m,pair["A"],pair["B"],2.0))
 print("Audio LoRA strict pairs",len(pairs),"tensors",len(a),flush=True)
 return model
class SwiGLUConnector(nn.Module):
 # Same w_gate/w_up/w_down/RMSNorm layer equation in Rush repo lm_moe30b.py; matches M1 tensor schema.
 def __init__(self):
  super().__init__();self.w_gate=nn.Linear(896,2048,bias=False);self.w_up=nn.Linear(896,2048,bias=False);self.w_down=nn.Linear(2048,2048,bias=False);self.norm=nn.RMSNorm(2048,eps=1e-6)
 def forward(self,x):return self.norm(self.w_down(F.silu(self.w_gate(x))*self.w_up(x)))
def main():
 cfg=json.load(open(root/"asr_base/config.json"))["thinker_config"]["audio_config"]
 cfg=Qwen3ASRAudioEncoderConfig(**cfg);cfg._attn_implementation="eager"
 model=Qwen3ASRAudioEncoder(cfg)
 raw=root/"asr_base/model.safetensors"
 with safe_open(raw,framework="pt",device="cpu") as h:
  pref=next(k.split("audio_tower.")[0]+"audio_tower." for k in h.keys() if "audio_tower." in k)
  sd={k.removeprefix(pref):h.get_tensor(k) for k in h.keys() if k.startswith(pref)}
  print("Encoder prefix",pref,"state tensors",len(sd),flush=True)
  print(model.load_state_dict(sd,strict=True),flush=True)
 del sd
 model=model.eval().float()
 apply(model,root/"bundle/adapter/audio_lora/adapter_model.safetensors")
 proj=SwiGLUConnector().eval();proj.load_state_dict(load_file(root/"bundle/adapter/connector.safetensors"),strict=True)
 model.to(device);proj.to(device);torch.cuda.synchronize()
 extractor=WhisperFeatureExtractor.from_pretrained(root/"asr_base",local_files_only=True)
 hidden=[]
 h=model.ln_post.register_forward_hook(lambda mod,inp,out:hidden.append(out.detach()))
 with torch.inference_mode():
  rows=json.load(open(root/"quiz_prompts.json"))
  for row in rows:
   t=time.perf_counter();p=inputs/pattern.format(i=row["turn"]);a,sr=sf.read(p,dtype="float32")
   assert a.ndim==1 and sr==24000 and len(a)>sr/2 and np.isfinite(a).all() and np.max(abs(a))>.0001
   torch.cuda.reset_peak_memory_stats()
   g=gcd(sr,16000);w=resample_poly(a,16000//g,sr//g).astype("float32")
   n=int(np.ceil(len(w)/2560));w=np.pad(w,(0,n*2560-len(w)))
   m=extractor(w,sampling_rate=16000,padding=False,return_tensors="pt")["input_features"][0]
   m=m[:,:n*16];nmel=m.shape[1];hidden.clear()
   model(m.to(device),feature_lens=torch.tensor([nmel],dtype=torch.long,device=device))
   assert len(hidden)==1 and hidden[0].shape[-1]==896
   ae=proj(hidden[0]);assert ae.ndim==2 and ae.shape[-1]==2048 and torch.isfinite(ae).all()
   name=out/f"audio_{row['turn']:02}.safetensors";torch.cuda.synchronize();save_file({"audio_embeds":ae.to(torch.bfloat16).cpu().contiguous()},str(name));record={"turn":row["turn"],"audio_features":list(hidden[0].shape),"projected":list(ae.shape),"seconds":time.perf_counter()-t,"peak_cuda_allocated_bytes":torch.cuda.max_memory_allocated()}
   (out/f"turn-{row['turn']:02}.json").write_text(json.dumps(record,indent=2));print(json.dumps(record),flush=True)
 h.remove()
if __name__=="__main__":main()
