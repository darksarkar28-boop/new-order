"""Experimental GPU bridge inference using exact published Rush bridge and
the explicitly documented Qwen3-TTS-0.6B-CustomVoice talker. No fallback TTS.
"""
import pathlib,os,sys,json,time,resource
import torch,numpy as np,soundfile as sf
from safetensors.torch import load_file
root=pathlib.Path(__file__).resolve().parent;run=pathlib.Path(os.environ["RUSH_RUN_DIR"]);out=run/"voice_compare";out.mkdir(parents=True,exist_ok=True)
assert torch.cuda.is_available(),"CUDA required"; device=torch.device("cuda:0");model_dtype=torch.float32
sys.path.insert(0,str(root/"bundle/bridge_v2"))
from rush_e2e_hidden_bridge import ZeroInitHiddenBridge,HiddenBridgeConfig
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4);torch.set_num_interop_threads(1);torch.manual_seed(0)
def main():
 t=time.perf_counter()
 bridge=ZeroInitHiddenBridge(HiddenBridgeConfig(max_delta_ratio=.10)).eval()
 bridge.load_state_dict(load_file(root/"bundle/bridge_v2/bridge_5m_v2.safetensors"),strict=True)
 assert float(bridge.down_proj.weight.abs().max())>0
 bridge.to(device)
 print("Bridge 5M strict load",sum(p.numel() for p in bridge.parameters()),flush=True)
 tts=Qwen3TTSModel.from_pretrained(str(root/"tts_base"),device_map="cuda:0",dtype=model_dtype,attn_implementation="sdpa",local_files_only=True)
 print("Talker load seconds",time.perf_counter()-t,"voices",tts.get_supported_speakers(),flush=True)
 assert "ryan" in [s.lower() for s in tts.get_supported_speakers()]
 assert not any(p.is_meta for p in tts.model.parameters())
 rows=[json.loads(s) for s in (run/"thinker_brief/results.jsonl").read_text().splitlines()]
 with torch.inference_mode():
  for speaker,r in [(sp,r) for sp in ("Ryan",) for r in rows]:
   torch.cuda.reset_peak_memory_stats();start=time.perf_counter();i=r["turn"];text=r["response"]
   if (out/f"turn-{i:02}.json").exists():
    assert (out/f"Ryan_reply_{i:02}.wav").is_file();continue
   h=load_file(str(run/"thinker_brief"/f"hidden_{i:02}.safetensors"))["hidden"].float().to(device)
   ids=tts._tokenize_texts([tts._build_assistant_text(text)])[0][:,3:-5]
   assert ids.shape[1]>1 and h.shape[1]==2048
   # Published reference align_hidden_to_target_len: nearest by proportional token index.
   idx=(torch.arange(ids.shape[1],device=device)*h.shape[0]//ids.shape[1]).clamp(max=h.shape[0]-1)
   h=h[idx].unsqueeze(0)
   stats={"injected":False}
   def inject(module,args,result):
    if stats["injected"]:return result
    if args[0].shape==ids.shape and torch.equal(args[0].cpu(),ids.cpu()):
     old=result.float();fused=bridge(old,h);ratio=(fused-old).norm(dim=-1)/old.norm(dim=-1).clamp(min=1e-8)
     stats.update(injected=True,tokens=ids.shape[1],delta_max=float(ratio.max()),delta_mean=float(ratio.mean()))
     assert torch.isfinite(fused).all() and stats["delta_max"]<=.101 and stats["delta_max"]>0
     return fused.to(result.dtype)
    return result
   handle=tts.model.talker.get_text_embeddings().register_forward_hook(inject)
   try:
    print("TURN",i,"START",text,flush=True)
    waves,sr=tts.generate_custom_voice(text=text,speaker=speaker,language="English",non_streaming_mode=True,max_new_tokens=1056)
   finally: handle.remove()
   if not stats["injected"]:raise RuntimeError("Native bridge not applied: refusing to call plain TTS a Rush test")
   y=np.asarray(waves[0],dtype=np.float32);assert sr==24000 and np.isfinite(y).all() and len(y)>sr and np.max(abs(y))>.0001
   wav=out/f"{speaker}_reply_{i:02}.wav";sf.write(wav,y,sr)
   if np.max(abs(y))>=.999:raise RuntimeError("Native speech clips; refusing accepted turn")
   torch.cuda.synchronize();result={"speaker":speaker,"turn":i,"response":r["response"],"audio":wav.name,"duration":len(y)/sr,"seconds":time.perf_counter()-start,"bridge":stats,"peak_mib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,"peak_cuda_allocated_bytes":torch.cuda.max_memory_allocated(),"clipped_samples":int((abs(y)>=.999).sum())}
   print(json.dumps(result,ensure_ascii=False),flush=True)
   (out/f"turn-{i:02}.json").write_text(json.dumps(result,indent=2))
   with (out/"results.jsonl").open("a") as f:f.write(json.dumps(result,ensure_ascii=False)+"\n")
   import subprocess
   subprocess.check_call([sys.executable,str(root.parent/"rush_finalize.py"),"--manifest",os.environ["RUSH_MANIFEST"],"--input-dir",os.environ["S2S_INPUT_DIR"],"--run-dir",str(run),"--turn",str(i)])
if __name__=="__main__":main()
