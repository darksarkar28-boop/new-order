"""Official native LiquidAI audio-to-audio matched retest, one model per process.

The six input files are synthetic Kokoro Heart teacher WAVs from the pinned
new-order benchmark. No text or separate TTS is provided to the native model.
Run through kaggle_lfm_retest.py, which installs the versioned environments.
"""
from __future__ import annotations
import argparse, hashlib, importlib.metadata, json, os, resource, shutil, time, traceback, zipfile
from pathlib import Path
import numpy as np
import soundfile as sf
import torch

SYSTEM = "Respond with interleaved text and audio."
SEED = 1731
SAMPLE_RATE = 24000
MODELS = {
    "lfm2": ("LiquidAI/LFM2-Audio-1.5B", "c798aad30dc3cd72e72970beab51326b8443bd94", {
        "model.safetensors": (2940723992,"d0cae5b6a1cbc308472535d6fa310fe446bb9ea601934a14db2366040a9fa129"),
        "tokenizer-e351c8d8-checkpoint125.safetensors": (384644900,"09b782f0629851a271227fb9d36db65c041790365f11bbe5d3d59369cf863f50")}),
    "lfm25": ("LiquidAI/LFM2.5-Audio-1.5B", "95d7e5a0ca706151aa7b7989275a902007a04cbe", {
        "model.safetensors": (2940723992,"f38bb74d9792030bbfaebf2df8aae24bb2c875685b7ab4f9b16903dbf9393c1e"),
        "audio_detokenizer/model.safetensors": (314137512,"d294aef1eacaab6dc7a5dab53fc88ac3fdd45c0a1994888489caaacf87d1ac70"),
        "tokenizer-e351c8d8-checkpoint125.safetensors": (384644900,"09b782f0629851a271227fb9d36db65c041790365f11bbe5d3d59369cf863f50")}),
    "lfm3": ("LiquidAI/LFM3-Audio-2B", "58b8831d765fdb2e68e67595b0ff638616c7f8ce", {
        "model.safetensors": (4004729320,"9abe5e402f163296e0988f94ad67f65dab61c723e260fea9374109b3775e28f7"),
        "audio_tokenizer/model.safetensors": (147143540,"45984a872fdcf0b94cd0ec68822bbf26f0c6fcb580cfaba0f7fa3ee60355137f")}),
}

def sha(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for b in iter(lambda:f.read(8*1024*1024),b""): h.update(b)
    return h.hexdigest()

def dump(path, value):
    path=Path(path); tmp=path.with_suffix(".tmp")
    tmp.write_text(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False)); os.replace(tmp,path)

def archive(directory):
    directory=Path(directory); p=directory.parent/(directory.name+".zip"); tmp=p.with_suffix(".tmp.zip")
    with zipfile.ZipFile(tmp,"w",zipfile.ZIP_DEFLATED) as z:
        for f in sorted(directory.rglob("*")):
            if f.is_file() and not f.name.endswith(".tmp"):z.write(f,f.relative_to(directory))
    os.replace(tmp,p); return str(p)

def checked_snapshot(key):
    from huggingface_hub import snapshot_download
    repo,rev,files=MODELS[key]
    p=Path(snapshot_download(repo_id=repo,revision=rev,token=False,
        allow_patterns=["*.json","*.jinja","*.py","*.safetensors","*.txt","LICENSE"]))
    actual={}
    for rel,(size,digest) in files.items():
        f=p/rel
        if f.stat().st_size!=size or sha(f)!=digest: raise RuntimeError(f"Weight mismatch: {rel}")
        actual[rel]={"bytes":size,"sha256":digest}
        print("verified",rel,size,digest,flush=True)
    return p,actual

def preflight(precision):
    if not torch.cuda.is_available():raise RuntimeError("GPU required; refusing silent CPU fallback")
    capability=torch.cuda.get_device_capability(0); props=torch.cuda.get_device_properties(0)
    # SM75/T4 lacks native BF16. FP32 promotes the original BF16 values exactly.
    # The optional FP16 experiment must be labeled, never substituted automatically.
    dtype={"fp32":torch.float32,"fp16":torch.float16,"bf16":torch.bfloat16}[precision]
    if dtype==torch.bfloat16 and capability<(8,0):raise RuntimeError("BF16 requires native CUDA support; use --precision fp32 on T4")
    torch.backends.cuda.matmul.allow_tf32=False
    torch.backends.cudnn.allow_tf32=False
    q=torch.randn(1,4,12,32,device="cuda",dtype=dtype); k=torch.randn(1,2,12,32,device="cuda",dtype=dtype)
    y=torch.nn.functional.scaled_dot_product_attention(q,k,k,is_causal=True,enable_gqa=True)
    torch.cuda.synchronize()
    if not torch.isfinite(y).all():raise RuntimeError("SDPA precision preflight produced nonfinite values")
    return dtype,{"name":props.name,"compute_capability":list(capability),"vram_bytes":props.total_memory,
                  "cuda":torch.version.cuda,"torch":torch.__version__,"sdpa_gqa_precision_preflight":True}
def package_versions():
    names=["liquid-audio","transformers","torch","torchaudio","accelerate","datasets","librosa","soundfile","huggingface-hub"]
    out={}
    for name in names:
        try:out[name]=importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:pass
    return out

def fixture_set(source,dest):
    manifest=json.loads((source/"manifest.json").read_text())
    expect=["teacher_%02d.wav"%i for i in range(1,7)]
    questions={q["audio"]:q["question"] for q in json.loads((source/"quiz_prompts.json").read_text())}
    dest.mkdir(parents=True,exist_ok=True)
    rows=[]
    for name in expect:
        original=source/name; h=sha(original)
        if h!=manifest[name]["sha256"]:raise RuntimeError("Input manifest hash mismatch: "+name)
        target=dest/name;shutil.copyfile(original,target)
        pcm,rate=sf.read(target,dtype="float32")
        if rate!=24000 or pcm.ndim!=1 or not np.isfinite(pcm).all() or not len(pcm):raise RuntimeError("Bad input "+name)
        rows.append({"path":str(target),"filename":name,"sha256":h,"question":questions[name],
                     "samples":len(pcm),"sample_rate":rate,"seconds":len(pcm)/rate})
    dump(dest/"input_manifest.json",[{k:v for k,v in x.items() if k!="path"} for x in rows])
    return rows

def output_wave(directory,row,pcm):
    pcm=np.asarray(pcm,dtype=np.float32).squeeze()
    if pcm.ndim!=1 or not len(pcm):raise ValueError("Expected nonempty mono PCM from native codec")
    if not np.isfinite(pcm).all():raise ValueError("Native codec emitted nonfinite PCM")
    path=directory/("reply_%02d_native.wav"%row["turn"]);tmp=directory/("reply_%02d.tmp.wav"%row["turn"])
    sf.write(tmp,pcm,SAMPLE_RATE,subtype="FLOAT");os.replace(tmp,path)
    row.update(native_wav=path.name,native_sha256=sha(path),native_seconds=len(pcm)/SAMPLE_RATE,
               native_frames=len(pcm),native_sample_rate=SAMPLE_RATE,native_peak=float(np.max(np.abs(pcm))),
               raw_clipped_samples=int(np.count_nonzero(np.abs(pcm)>=1)),raw_rms=float(np.sqrt(np.mean(pcm.astype(np.float64)**2))),
               audible_samples=int(np.count_nonzero(np.abs(pcm)>0.005)),
               audio_status="non_silent" if np.sqrt(np.mean(pcm.astype(np.float64)**2))>=0.001 else "silent_or_very_quiet")
    return row

def ensure_gpu(model):
    params=list(model.parameters())
    if not params or not all(p.device.type=="cuda" for p in params):raise RuntimeError("model not fully on allocated GPU")
    return {str(p.dtype):sum(q.numel() for q in params if q.dtype==p.dtype) for p in params}

def make_history_input(processor, model, past, paths):
    """Rebuild a source-only official template, splice exact generated tokens.

    The model's own return_audio_eos=True contract says the generated token IDs
    and full audio codes including EOS can be fed back as a prompt. We insert
    these exact IDs, not text-decoding or reencoding previous audio through ASR.
    Input features are created by the official processor from original user
    WAVs. Every <|mixed_start|> history slot must have exactly one matching
    appended native turn and one <|im_end|> closure.
    """
    messages=[{"role":"system","content":SYSTEM}]
    for path in paths:
        messages.extend([{"role":"user","content":[{"type":"audio","audio":str(path)}]},
             {"role":"assistant","content":"<|mixed_start|>"}])
    batch=processor.apply_chat_template(messages,continue_final_message=True,tokenize=True,
        return_dict=True,return_tensors="pt")
    ids=batch["input_ids"][0]
    if ids.ndim!=1:raise AssertionError("expected single prompt")
    mid=model.config.mixed_start_token_id
    # Publisher tokenizer special tokens are resolved explicitly.
    end=processor.tokenizer.convert_tokens_to_ids("<|im_end|>")
    positions=(ids==mid).nonzero(as_tuple=True)[0].tolist()
    if len(positions)!=len(paths) or len(past)!=len(paths)-1:raise RuntimeError("unexpected mixed-template layout")
    if positions[-1]!=len(ids)-1:raise RuntimeError("final assistant marker must be last token")
    chunks=[];cursor=0;codes=[]
    for i,(generated,frames) in enumerate(past):
        pos=positions[i]
        if pos+1>=len(ids) or int(ids[pos+1])!=end:raise RuntimeError("history marker not followed by turn end")
        if int(generated[-1])!=end:raise RuntimeError("historical assistant reply was truncated; cannot pretend dialogue continued")
        n=int((generated==model.config.audio_out_token_id).sum())
        if n!=frames.shape[0]:raise RuntimeError("history token / native audio code mismatch")
        chunks.extend([ids[cursor:pos+1],generated.cpu()])
        codes.append(frames.cpu());cursor=pos+2
    chunks.append(ids[cursor:])
    now=torch.cat(chunks,dim=0).view(1,-1)
    if set(batch.keys())-{"input_ids","attention_mask","input_features","feature_attention_mask"}:
        raise RuntimeError("unexpected sequence-aligned features: "+str(batch.keys()))
    batch["input_ids"]=now;batch["attention_mask"]=torch.ones_like(now)
    if codes:batch["audio_out_codes"]=torch.cat(codes,dim=0)
    return batch.to("cuda")

class FirstAudioFrame:
    """Records when model emits first native codec code; not audible latency."""
    def __init__(self,started):self.started=started;self.first=None;self.count=0
    def put(self,codes):
        if self.first is None:torch.cuda.synchronize();self.first=time.perf_counter()-self.started
        self.count+=1
    def end(self):pass

def run_older(key,dtype,checkpoint,inputs,out,report):
    import torchaudio
    from liquid_audio import LFM2AudioModel,LFM2AudioProcessor,ChatState,LFMModality
    t=time.perf_counter()
    # FP32 speech feature preprocessing is preserved by default, model and
    # state precision may be selected explicitly. CUDA FP32 is default on T4.
    p=LFM2AudioProcessor.from_pretrained(checkpoint,device="cuda").eval()
    m=LFM2AudioModel.from_pretrained(checkpoint,dtype=dtype,device="cuda").eval()
    weights=ensure_gpu(m);
    if any(q.is_floating_point() and q.dtype!=dtype for q in m.parameters()):raise RuntimeError("model parameters do not match requested precision")
    torch.cuda.synchronize()
    report.update(load_seconds=time.perf_counter()-t,model_parameter_dtypes=weights)
    # tokenizer/decoder use native publisher model assets, not external TTS.
    codec=p.mimi if key=="lfm2" else p.audio_detokenizer
    report["decoder"]=type(codec).__name__; ensure_gpu(codec); torch.cuda.synchronize()
    report["load_including_codec_seconds"]=time.perf_counter()-t
    state=ChatState(p,dtype=dtype);state.new_turn("system");state.add_text(SYSTEM);state.end_turn()
    for i,fixture in enumerate(inputs,1):
        row={"turn":i,"input":"inputs/"+fixture["filename"],"input_sha256":fixture["sha256"],
             "input_seconds":fixture["seconds"],"input_rate":fixture["sample_rate"],"input_text":fixture["question"],
             "history_turns":i-1,"native_voice":"default native dialogue voice; no gender selector used"}
        report["turns"].append(row)
        # No text from question manifest is passed to model. Input only audio,
        # native processor resamples to 16 kHz internally.
        signal,rate=sf.read(fixture["path"],dtype="float32")
        wav=torch.from_numpy(signal).unsqueeze(0)
        torch.cuda.synchronize();torch.cuda.reset_peak_memory_stats(); t=time.perf_counter()
        state.new_turn("user");state.add_audio(wav,rate);state.end_turn();state.new_turn("assistant")
        torch.cuda.synchronize();row["preprocess_seconds"]=time.perf_counter()-t
        text_out=[];audio=[];modality=[];first=None
        g=time.perf_counter()
        for tok in m.generate_interleaved(**state,max_new_tokens=512,audio_temperature=1.0,audio_top_k=4):
            tok=tok.detach().clone()
            if tok.numel()==1:
                text_out.append(tok.reshape(1));modality.append(LFMModality.TEXT)
            else:
                tok=tok.reshape(-1)
                if tok.numel()!=state.codebooks:raise RuntimeError("unexpected native codec token shape")
                if not bool((tok==2048).all()) and first is None:
                    torch.cuda.synchronize();first=time.perf_counter()-t
                audio.append(tok);modality.append(LFMModality.AUDIO_OUT)
        torch.cuda.synchronize();row["generation_seconds"]=time.perf_counter()-g
        row["first_native_code_seconds"]=first;row["generated_slots"]=len(modality)
        row["hit_generation_bound"]=len(modality)>=512
        tt=torch.stack(text_out,1) if text_out else state.text.new_empty((1,0))
        aa=torch.stack(audio,1) if audio else state.audio_out.new_empty((state.codebooks,0))
        text=p.text.decode(tt[0].tolist(),skip_special_tokens=True)
        row["model_text"]=text
        np.savez_compressed(out/("reply_%02d_tokens.npz"%i),text_ids=tt.cpu().numpy(),
                             audio_codes=aa.cpu().numpy(),modality=np.array(modality,dtype=np.int16))
        if not audio:raise RuntimeError("model did not generate native speech codes")
        # Preserve all generated codes (including EOS) in state. Remove only
        # actual EOS codeframes for native waveform decoding.
        eos=(aa==2048).all(dim=0);normal=aa[:,~eos]
        row["audio_end_frames"]=int(eos.sum());row["native_code_frames"]=normal.shape[1]
        if not normal.numel() or torch.any(normal<0) or torch.any(normal>=2048):
            raise RuntimeError("invalid native codec frames")
        decode_t=time.perf_counter()
        with torch.no_grad():
            codes=normal.unsqueeze(0)
            result=p.mimi.decode(codes)[0] if key=="lfm2" else p.decode(codes)
        torch.cuda.synchronize();row["decode_seconds"]=time.perf_counter()-decode_t
        row["waveform_available_seconds"]=time.perf_counter()-t
        output_wave(out,row,result.detach().float().cpu().numpy())
        row["peak_cuda_bytes"]=torch.cuda.max_memory_allocated();row["wall_seconds"]=time.perf_counter()-t
        row["status"]="complete" if (not row["hit_generation_bound"] and row["audio_status"]=="non_silent" and row["audio_end_frames"]>0) else "partial"
        # Exact official token history (model text AND audio), not new TTS.
        state.append(text=tt,audio_out=aa,modality_flag=torch.tensor(modality));state.end_turn()
        dump(out/("reply_%02d.json"%i),row);checkpoint_report(out,report)
        print(json.dumps(row,ensure_ascii=False),flush=True)
        if row["hit_generation_bound"] or row["audio_end_frames"]==0:raise RuntimeError("turn lacks a complete endpoint; stop instead of faking a completed state")
def run_lfm3(dtype,checkpoint,inputs,out,report):
    from transformers import AutoModelForMultimodalLM,AutoProcessor
    t=time.perf_counter()
    # The verified source commit is local and checksum-pinned; trust only
    # that commit's code, with all nested codec weights pinned too.
    m,loading=AutoModelForMultimodalLM.from_pretrained(str(checkpoint),dtype=dtype,
      device_map="cuda:0",trust_remote_code=True,attn_implementation="sdpa",local_files_only=True,
      output_loading_info=True)
    if loading.get("missing_keys") or loading.get("unexpected_keys") or loading.get("mismatched_keys") or loading.get("error_msgs"):
        dump(out/"loading_info.json",json.loads(json.dumps(loading,default=str)));raise RuntimeError("strict loading diagnostics not clean")
    m=m.eval();p=AutoProcessor.from_pretrained(str(checkpoint),trust_remote_code=True,local_files_only=True)
    decoder=p.audio_tokenizer.to(device="cuda",dtype=torch.float32).eval()
    report["model_parameter_dtypes"]=ensure_gpu(m);ensure_gpu(decoder)
    torch.cuda.synchronize();report.update(load_including_codec_seconds=time.perf_counter()-t,decoder=type(decoder).__name__)
    paths=[];past=[]
    for i,fixture in enumerate(inputs,1):
        row={"turn":i,"input":"inputs/"+fixture["filename"],"input_sha256":fixture["sha256"],
             "input_seconds":fixture["seconds"],"input_rate":fixture["sample_rate"],"input_text":fixture["question"],
             "history_turns":i-1,"native_voice":"default native dialogue voice; no gender selector used"}
        report["turns"].append(row)
        paths.append(fixture["path"])
        torch.cuda.synchronize();torch.cuda.reset_peak_memory_stats(); t=time.perf_counter()
        batch=make_history_input(p,m,past,paths)
        input_len=batch["input_ids"].shape[1]
        torch.cuda.synchronize();row["preprocess_seconds"]=time.perf_counter()-t
        first=FirstAudioFrame(t);g=time.perf_counter()
        with torch.no_grad():
            gen=m.generate(**batch,max_new_tokens=1024,audio_temperature=1.0,audio_top_k=128,
                audio_repetition_penalty=1.1,audio_repetition_window=4096,
                return_audio_eos=True,audio_streamer=first,return_dict_in_generate=True)
        torch.cuda.synchronize();row["generation_seconds"]=time.perf_counter()-g
        row["first_native_code_seconds"]=first.first
        ids=gen.sequences[0,input_len:int(gen.sequence_lengths[0])].clone()
        native_frames=gen.audio_codes[:1,:,:int(gen.audio_lengths[0])].clone()
        row["generated_slots"]=len(ids);row["hit_generation_bound"]=len(ids)>=1024
        row["model_text"]=p.decode(ids,skip_special_tokens=True)
        eoscode=m.config.audio_eos_code
        eos=(native_frames==eoscode).any(dim=1)[0]
        codes=native_frames[:,:,~eos]
        row["audio_end_frames"]=int(eos.sum());row["native_code_frames"]=int(codes.shape[-1])
        if not codes.numel():raise RuntimeError("model did not generate native speech")
        if torch.any(codes<0) or torch.any(codes>=m.config.codebook_size):raise RuntimeError("invalid native codec frame")
        np.savez_compressed(out/("reply_%02d_tokens.npz"%i),text_ids=ids.cpu().numpy(),audio_codes=native_frames.cpu().numpy())
        decode_t=time.perf_counter()
        with torch.no_grad(): wave=decoder.decode(codes).audio_values[0]
        torch.cuda.synchronize();row["decode_seconds"]=time.perf_counter()-decode_t
        row["waveform_available_seconds"]=time.perf_counter()-t
        output_wave(out,row,wave.detach().float().cpu().numpy())
        # Exact generated token and code history, including end-of-audio.
        end=p.tokenizer.convert_tokens_to_ids("<|im_end|>")
        ended=int(ids[-1])==end
        row["model_turn_end_token"]=ended
        row["peak_cuda_bytes"]=torch.cuda.max_memory_allocated();row["wall_seconds"]=time.perf_counter()-t
        row["status"]="complete" if (ended and row["audio_status"]=="non_silent") else "partial"
        dump(out/("reply_%02d.json"%i),row);checkpoint_report(out,report)
        print(json.dumps(row,ensure_ascii=False),flush=True)
        if not ended:raise RuntimeError("turn did not produce terminal token; retain partial native audio and stop stateful test")
        past.append((ids.cpu(),native_frames[0].T.contiguous().cpu()))
        del batch,gen,wave
def checkpoint_report(out,report):
    report["wall_seconds"]=time.perf_counter()-report["_start_perf_counter"]
    report["peak_rss_mib"]=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024
    dump(out/"run.json",{k:v for k,v in report.items() if not k.startswith("_")})
    archive(out)
def main():
    a=argparse.ArgumentParser();a.add_argument("--model",required=True,choices=MODELS);a.add_argument("--fixtures",type=Path,required=True)
    a.add_argument("--out",type=Path,required=True);a.add_argument("--precision",choices=["fp32","fp16","bf16"],default="fp32")
    args=a.parse_args();out=args.out;out.mkdir(parents=True,exist_ok=True)
    if (out/"run.json").exists():raise RuntimeError("Use new run output folder")
    repo,rev,_=MODELS[args.model]
    report={"model":repo,"revision":rev,"precision":args.precision,"planned_turns":6,
            "status":"in_progress","turns":[],"system":SYSTEM,"seed":SEED,"packages":package_versions(),
            "scope":"offline native audio-to-audio, full conversation state; no latency claim from frame timing",
            "timing_definitions":{"first_native_code_seconds":"first model audio code after starting preprocessing; not audible latency",
                                  "waveform_available_seconds":"complete model-native waveform decoded", "wall_seconds":"includes generation and decoding"},
            "_start_perf_counter":time.perf_counter()}
    try:
        dtype,report["gpu"]=preflight(args.precision)
        torch.manual_seed(SEED);torch.cuda.manual_seed_all(SEED)
        inputs=fixture_set(args.fixtures,out/"inputs")
        checkpoint,report["verified_model_files"]=checked_snapshot(args.model)
        checkpoint_report(out,report)
        if args.model=="lfm3":run_lfm3(dtype,checkpoint,inputs,out,report)
        else:run_older(args.model,dtype,checkpoint,inputs,out,report)
        report["status"]="complete" if len(report["turns"])==6 and all(x.get("status")=="complete" for x in report["turns"]) else "partial"
    except Exception as e:
        report["status"]="failed_or_partial";report["error"]=str(e);report["traceback"]=traceback.format_exc()
        print(report["traceback"],flush=True)
        raise
    finally:
        checkpoint_report(out,report)
        print("CHECKPOINT",out.parent/(out.name+".zip"),report["status"],flush=True)
if __name__=="__main__":main()
