"""Experimental M1 GPU inference from exact released base+LoRA+projected audio.
The public v1.9 server is incompatible with M1 tensor names; use documented M1
decode contract and direct audio embeddings. This is a compatibility port.
"""
import pathlib,json,time,resource,os
import torch
from torch import nn
from torch.nn import functional as F
from safetensors.torch import load_file,save_file
from transformers import AutoModelForImageTextToText,AutoTokenizer,LogitsProcessor
root=pathlib.Path(__file__).resolve().parent;run=pathlib.Path(os.environ["RUSH_RUN_DIR"]);out=run/"thinker_brief";out.mkdir(parents=True,exist_ok=True)
assert torch.cuda.is_available(),"CUDA required"; device=torch.device("cuda:0"); model_dtype=torch.bfloat16 if torch.cuda.get_device_capability(0)[0] >= 8 and torch.cuda.is_bf16_supported() else torch.float16
print("GPU dtype",str(model_dtype),flush=True)
torch.set_num_threads(4);torch.set_num_interop_threads(1)
class ExactLoRA(nn.Module):
 def __init__(self,base,A,B,scale):
  super().__init__();self.base=base;self.register_buffer("A",A.float());self.register_buffer("B",B.float());self.scale=scale;self.calls=0
  self.in_features=base.in_features;self.out_features=base.out_features
  assert tuple(A.shape)==(A.shape[0],self.in_features) and tuple(B.shape)==(self.out_features,A.shape[0])
 @property
 def weight(self):return self.base.weight
 @property
 def bias(self):return self.base.bias
 def forward(self,x):
  self.calls+=1;y=self.base(x);return y+(F.linear(F.linear(x.float(),self.A),self.B)*self.scale).to(y.dtype)
def apply(model,path):
 a=load_file(path);pairs={}
 for key,val in a.items():
  assert key.startswith("base_model.model.model.layers.");key=key.removeprefix("base_model.model.")
  key=key.replace("model.layers.","model.language_model.layers.",1)
  module,which=key.rsplit(".lora_",1);which=which.split(".")[0];pairs.setdefault(module,{})[which]=val
 modules=[]
 for name,pair in pairs.items():
  assert set(pair)=={"A","B"}
  m=model.get_submodule(name);parent,_,leaf=name.rpartition(".")
  wrapper=ExactLoRA(m,pair["A"],pair["B"],2.0).to(device)
  setattr(model.get_submodule(parent),leaf,wrapper);modules.append(wrapper)
 print("Text LoRA strict pairs",len(pairs),"tensors",len(a),flush=True)
 assert len(pairs)==78
 return modules
class WindowPenalty(LogitsProcessor):
 def __init__(self,penalty=1.08,window=48):self.penalty=penalty;self.window=window
 def __call__(self,input_ids,scores):
  if torch.isnan(scores).any() or torch.isposinf(scores).any() or not torch.isfinite(scores).any():raise RuntimeError("Non-finite GPU generation logits")
  ids=input_ids[:,-self.window:]
  vals=scores.gather(1,ids);vals=torch.where(vals<0,vals*self.penalty,vals/self.penalty)
  return scores.scatter(1,ids,vals)
def main():
 t=time.perf_counter()
 model,info=AutoModelForImageTextToText.from_pretrained(root/"qwen_base",dtype=model_dtype,device_map={"":"cuda:0"},local_files_only=True,output_loading_info=True,attn_implementation="sdpa")
 # Transformers may return expected tied alias; no learned missing parameter allowed.
 print("Base loading info",info,flush=True)
 if info.get("missing_keys") or info.get("unexpected_keys") or info.get("mismatched_keys") or info.get("error_msgs"):raise RuntimeError("Base checkpoint not strictly loaded")
 assert not any(p.is_meta for p in model.parameters())
 mods=apply(model,root/"bundle/adapter/llm_lora/adapter_model.safetensors");model.eval()
 tok=AutoTokenizer.from_pretrained(root/"qwen_base",local_files_only=True)
 emb=model.get_input_embeddings()
 contract=json.load(open(root/"bundle/decode_contract.json"))
 def tokens(text):return tok.encode(text,add_special_tokens=False)
 def embed(text):return emb(torch.tensor(tokens(text),dtype=torch.long,device=device)).detach()
 print("Load seconds",time.perf_counter()-t,flush=True)
 rows=json.load(open(root/"quiz_prompts.json"))[:int(os.environ["RUSH_TURN_LIMIT"])]
 # User content from audio only. The system and assistant template are published M1 decode contract.
 with torch.inference_mode():
  history=[embed("<|im_start|>system\n"+contract["system_prompt"]+" You are a male speaker presenting a coherent talk on artificial intelligence for a general audience. Respond naturally in English to each spoken request as the next section of the presentation. Aim for 55 to 70 words of substantial explanation, avoid markdown and questions, do not repeat previous sections."+"<|im_end|>\n")]
  for r in rows:
   torch.cuda.reset_peak_memory_stats();t=time.perf_counter();i=r["turn"];feats=load_file(str(run/"encoded"/f"audio_{i:02}.safetensors"))["audio_embeds"].to(device=device,dtype=model_dtype)
   history.extend([embed("<|im_start|>user\n"),feats,embed("<|im_end|>\n")])
   previous=out/f"turn-{i:02}.json"
   if previous.exists():
    old=json.load(open(previous));assert old["turn"]==i and (out/f"hidden_{i:02}.safetensors").is_file()
    history.extend([embed("<|im_start|>assistant\n"+old["response"]+"<|im_end|>\n")]);continue
   suffix=embed(contract["assistant_prefix"])
   te=torch.cat([*history,suffix],dim=0).unsqueeze(0)
   print("TURN",i,"prompt_len",te.shape[1],"audio_embeds",list(feats.shape),flush=True)
   generated=model.generate(inputs_embeds=te,attention_mask=torch.ones(te.shape[:2],dtype=torch.long,device=device),
      max_new_tokens=144,do_sample=False,logits_processor=[WindowPenalty()],pad_token_id=tok.pad_token_id or tok.eos_token_id,
      output_hidden_states=True,return_dict_in_generate=True,use_cache=True)
   ids=generated.sequences[0].tolist()
   hs=generated.hidden_states
   # For inputs_embeds generation, sequence normally consists of generated tokens only.
   if len(ids)!=len(hs):ids=ids[-len(hs):]
   assert len(ids)==len(hs) and len(ids)>0
   # Closed-think template: retain spoken tokens, strip terminal/control tokens.
   use=[j for j,k in enumerate(ids) if k not in tok.all_special_ids]
   response=tok.decode([ids[j] for j in use],skip_special_tokens=True).strip()
   if not response or "<tool_call>" in response or "<think>" in response:raise RuntimeError("No clean spoken reply")
   hidden=torch.stack([hs[j][-1][0,-1].detach().float().cpu() for j in use],dim=0).contiguous()
   assert hidden.shape==(len(use),2048) and torch.isfinite(hidden).all()
   save_file({"hidden":hidden,"token_ids":torch.tensor([ids[j] for j in use],dtype=torch.long)},str(out/f"hidden_{i:02}.safetensors"))
   torch.cuda.synchronize();record={"turn":i,"caller":r["question"],"response":response,"num_tokens":len(use),"seconds":time.perf_counter()-t,"peak_mib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,"peak_cuda_allocated_bytes":torch.cuda.max_memory_allocated()}
   (out/f"turn-{i:02}.json").write_text(json.dumps(record,indent=2))
   with (out/"results.jsonl").open("a") as f:f.write(json.dumps(record,ensure_ascii=False)+"\n")
   print(json.dumps(record,ensure_ascii=False),flush=True)
   history.extend([embed("<|im_start|>assistant\n"+response+"<|im_end|>\n")])
   del generated,hs,hidden,te
  print("LoRA modules invoked",sum(x.calls>0 for x in mods),"/",len(mods),flush=True)
  assert all(x.calls>0 for x in mods)
if __name__=="__main__":main()
