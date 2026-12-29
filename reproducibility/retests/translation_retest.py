#!/usr/bin/env python3
"""Corrective native audio retests (M4T-v2 S2ST and Chatterbox Multilingual V3 TTS).
Run subcommands in separate isolated Python 3.11 environments, CUDA T4 supported.
Each turn saves unretimed floating-point WAV as generated plus metadata immediately.
"""
import argparse, hashlib, json, os, random, re, time
from pathlib import Path
import numpy as np
import soundfile as sf
import torch
from huggingface_hub import HfApi, snapshot_download

M4T_REPO = "facebook/seamless-m4t-v2-large"
M4T_REV = "a9a2b5db56668902d716030f9b6c50ca7ae993b4"
CHAT_REPO = "ResembleAI/chatterbox"
CHAT_REV = "5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18"
CHAT_SOURCE = "cc812d31d4a9b05452a1b906b086f5417a4cbd4a"
PERTH_SOURCE = "ff1c8ac55a976971245cdd53c18d6131ca00d993"
CHAT_FILES = ["ve.pt","s3gen.pt","t3_mtl23ls_v3.safetensors",
              "grapheme_mtl_merged_expanded_v1.json","conds.pt","Cangjie5_TC.json"]
CHAT_INPUTS = [
 ("en","Hi Arjun! I finally found a train to Jaipur for Saturday morning. It leaves New Delhi at seven fifteen. Does that work for you?"),
 ("hi","हाँ, यह समय बिल्कुल ठीक है। बस ध्यान रखना कि हमें स्टेशन पर आधा घंटा पहले पहुँचना है। मैं सुबह छह बजे घर से निकल जाऊँगा।")
]
# Exact original source-file hashes (copied from prior Mandarin experiment; never regenerate inputs).
EXPECTED_SHA = [
 "8f4741daeb55e487f5f02ba721dc493f251fbfedb862fc833056e65a9e12d9dd",
 "577ce6f8e30e90597fdae38800e5069cfa31fd94dac44b1024c73c6bfe64819a",
 "6506801d5bf6e92cdf53f7b0941b610e5525cecdc7d99315407d01c04822939d",
 "3f13874a33ef79a1d242ab9c9ad3ca4dd2790c1ec280c5d1335098b1ea46ce9d",
 "3b9f999932a955c16392c030ff193c8cf86bfbd317d7fff5b08e3b44210e70ce",
 "3ce5caca7bc3db9831112f3644c3cd40334caec543fff1b5f63c962d10c6c2d2"
]
def sha(p):
    with Path(p).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def atomic_json(p, row):
    p=Path(p); tmp=p.with_name(p.name+".tmp")
    tmp.write_text(json.dumps(row,ensure_ascii=False,allow_nan=False,indent=2))
    os.replace(tmp,p)
def seed(s):
    random.seed(s); np.random.seed(s); torch.manual_seed(s); torch.cuda.manual_seed_all(s)
def env():
    assert torch.cuda.is_available(),"CUDA GPU required; no CPU fallback"
    return {"cuda":torch.version.cuda,"torch":torch.__version__,
            "gpu":torch.cuda.get_device_name(0),"gpu_capability":torch.cuda.get_device_capability(0)}
def check_audio(a,sr):
    assert a.ndim==1 and sr>0 and len(a)>sr//4 and np.isfinite(a).all(), "invalid native waveform"
    rms=float(np.sqrt(np.mean(np.square(a,dtype=np.float64))))
    peak=float(np.max(np.abs(a)))
    assert rms>1e-4 and peak>1e-3, "silent native output"
    return dict(sample_rate=int(sr),frames=int(len(a)),duration_s=len(a)/sr,
                rms=rms,peak=peak,near_fullscale=int(np.sum(np.abs(a)>=0.999)))
def save_native(p,a,sr):
    p=Path(p); a=np.asarray(a,dtype=np.float32)
    metrics=check_audio(a,sr); tmp=p.with_name(p.stem+".tmp.wav")
    sf.write(tmp,a,sr,subtype="FLOAT")
    recovered,actual_sr=sf.read(tmp,dtype="float32")
    assert actual_sr==sr and np.array_equal(recovered,a), "WAV changed on save"
    os.replace(tmp,p)
    return dict(**metrics,output_file=p.name,output_sha256=sha(p),wav_subtype="FLOAT")
def verify_snapshot(repo_id,rev,paths,cache_dir,manifest_out):
    # Only public official checkpoint. Resolve exact recorded revision and verify it before use.
    assert re.fullmatch(r"[0-9a-f]{40}",rev)
    info=HfApi().model_info(repo_id,revision=rev,files_metadata=True,token=False)
    assert info.sha==rev, (info.sha,rev)
    siblings={s.rfilename:s for s in info.siblings}
    assert all(k in siblings for k in paths), sorted(set(paths)-set(siblings))
    snap=Path(snapshot_download(repo_id,revision=rev,allow_patterns=paths,
                                cache_dir=cache_dir,token=False))
    rows=[]
    for name in paths:
        m=siblings[name]; f=snap/name
        digest=sha(f); size=f.stat().st_size; assert m.size is not None and size==m.size,(name,size,m.size)
        lfs=getattr(m,"lfs",None)
        expected=getattr(lfs,"sha256",None)
        if isinstance(lfs,dict):expected=lfs.get("sha256")
        if expected:
            assert digest==expected,(name,digest,expected)
        else:
            blob=getattr(m,"blob_id",None)
            if blob and re.fullmatch(r"[a-f0-9]{40}",blob):
                h=hashlib.sha1(f"blob {size}\0".encode())
                with f.open("rb") as fh:
                    for b in iter(lambda:fh.read(4*1024*1024),b""):h.update(b)
                assert h.hexdigest()==blob,(name,h.hexdigest(),blob)
            else:raise RuntimeError(f"No publisher hash metadata for {name}")
        rows.append(dict(path=name,bytes=size,sha256=digest,official_lfs_sha256=expected,official_git_blob=getattr(m,"blob_id",None)))
    atomic_json(manifest_out,dict(repo=repo_id,revision=rev,verified_files=rows))
    return snap
def init_dir(args):
    args.out.mkdir(parents=True,exist_ok=True)
    atomic_json(args.out/"environment.json",env())
def m4t(args):
    from scipy.signal import resample_poly
    from transformers import AutoProcessor, SeamlessM4Tv2Model, __version__ as transformers_version
    assert transformers_version=="4.51.3",transformers_version
    # Strict input identity preflight BEFORE any model loading.
    folder=args.fixtures
    manifest=json.loads((folder/"mandarin_manifest.json").read_text())
    assert len(manifest)==6
    inputs=[]
    for i,m in enumerate(manifest,1):
        name=f"mandarin_{i:02d}.wav"; p=folder/name
        assert m["filename"]==name and m["sha256"]==EXPECTED_SHA[i-1] and sha(p)==EXPECTED_SHA[i-1],name
        x,sr=sf.read(p,dtype="float32")
        assert sr==24000 and x.ndim==1 and np.isfinite(x).all() and np.max(np.abs(x))>1e-4
        # Official Seamless expects samples at 16 kHz, not mislabeled 24kHz.
        x16=resample_poly(x,2,3).astype(np.float32)
        inputs.append((m,p,x16))
    init_dir(args)
    info=HfApi().model_info(M4T_REPO,revision=M4T_REV,files_metadata=True,token=False)
    names=[s.rfilename for s in info.siblings]
    # Download official transformers checkpoint only: no redundant fairseq2 weights.
    paths=[n for n in names if "/" not in n and
           (n.endswith(".safetensors") or n.endswith(".json") or n=="sentencepiece.bpe.model")]
    required={"config.json","generation_config.json","preprocessor_config.json","tokenizer_config.json","sentencepiece.bpe.model"}
    assert required.issubset(paths) and any(n.endswith(".safetensors") for n in paths),paths
    snap=verify_snapshot(M4T_REPO,M4T_REV,paths,args.cache_dir,args.out/"checkpoint-manifest.json")
    t=time.monotonic()
    processor=AutoProcessor.from_pretrained(str(snap),local_files_only=True)
    model,loading=SeamlessM4Tv2Model.from_pretrained(str(snap),local_files_only=True,
           torch_dtype=torch.float16,low_cpu_mem_usage=True,use_safetensors=True,output_loading_info=True)
    assert not any(loading.get(k) for k in ("missing_keys","unexpected_keys","mismatched_keys","error_msgs")),loading
    model=model.to("cuda").eval();torch.cuda.synchronize()
    speakers=[0,2]; n=int(model.config.vocoder_num_spkrs)
    assert all(0<=i<n for i in speakers),(speakers,n)
    sr=int(model.config.sampling_rate)
    atomic_json(args.out/"configuration.json",dict(repo=M4T_REPO,revision=M4T_REV,
      transformers=transformers_version,dtype="float16",speech_sample_rate=sr,
      source_rate=16000,speaker_ids=speakers,vocoder_num_spkrs=n,load_seconds=time.monotonic()-t,
      loading_info=loading,generation_config=model.generation_config.to_dict(),
      note="Speaker numbers are identifiers, not verified gender labels"))
    # Default generation on both voices isolates speaker effect; optional second pass tests omissions.
    strategies=[("default",{})]
    if args.quality_pass:strategies.append(("beam4",dict(text_num_beams=4,text_max_new_tokens=256)))
    rows=[]
    for s_name,options in strategies:
        for i,(m,p,x16) in enumerate(inputs,1):
            for speaker in speakers:
                stem=f"m4t-{s_name}-speaker{speaker}-turn{i:02d}"
                seed(0); b=processor(audios=x16,sampling_rate=16000,return_tensors="pt")
                b={k:v.to(device="cuda",dtype=torch.float16) if v.is_floating_point() else v.to("cuda") for k,v in b.items()}
                torch.cuda.synchronize();torch.cuda.reset_peak_memory_stats(); t=time.monotonic()
                with torch.inference_mode():
                    ret=model.generate(**b,tgt_lang="eng",speaker_id=speaker,generate_speech=True,
                          return_intermediate_token_ids=True,**options)
                torch.cuda.synchronize(); wall=time.monotonic()-t
                length=int(ret.waveform_lengths.detach().cpu().reshape(-1)[0].item())
                waveform=ret.waveform.detach().cpu().float().reshape(-1).numpy()
                assert 0<length<=len(waveform),(length,len(waveform))
                waveform=waveform[:length]
                text_ids=ret.sequences[0].detach().cpu().tolist()
                unit_ids=ret.unit_sequences[0].detach().cpu().tolist()
                text=processor.decode(text_ids,skip_special_tokens=True)
                assert isinstance(text,str) and text.strip() and unit_ids,stem
                metrics=save_native(args.out/(stem+".wav"),waveform,sr)
                row=dict(model=M4T_REPO,revision=M4T_REV,task="native_s2st",source_language="cmn",
                     target_language="eng",source_file=p.name,source_sha256=sha(p),
                     input_text=m["source_mandarin"],reference_english=m["reference_english"],
                     source_seconds=m["seconds"],encoder_input_frames=len(x16),encoder_input_sr=16000,
                     speaker_id=speaker,strategy=s_name,generation_kwargs=options,seed=0,
                     model_text=text,text_token_ids=text_ids,unit_token_ids=unit_ids,
                     waveform_length=length,native_compute_s=wall,peak_cuda_gib=torch.cuda.max_memory_allocated()/2**30,
                     **metrics)
                rows.append(row);atomic_json(args.out/(stem+".json"),row);atomic_json(args.out/"results.json",rows)
                print(stem,row["duration_s"],row["model_text"],flush=True)
    assert len(rows)==6*len(speakers)*len(strategies)
def chat(args):
    import importlib.metadata as im
    import inspect
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS, _resolve_multilingual_t3_model
    import perth
    # Validate source package metadata for git-install. Do not accept a PyPI default V2.
    for pkg,expected in [("chatterbox-tts",CHAT_SOURCE),("resemble-perth",PERTH_SOURCE)]:
        d=im.distribution(pkg); direct=d.read_text("direct_url.json")
        assert direct is not None,(pkg,"provenance unavailable")
        obj=json.loads(direct); assert obj.get("vcs_info",{}).get("commit_id")==expected,(pkg,obj)
    assert _resolve_multilingual_t3_model("v3")=="t3_mtl23ls_v3.safetensors"
    assert "t3_model" in inspect.signature(ChatterboxMultilingualTTS.from_local).parameters
    init_dir(args)
    ckpt=verify_snapshot(CHAT_REPO,CHAT_REV,CHAT_FILES,args.cache_dir,args.out/"checkpoint-manifest.json")
    seed(0); t=time.monotonic()
    # Explicit local snapshot V3 selector; keeps official S3Gen path and mandatory Perth watermark.
    model=ChatterboxMultilingualTTS.from_local(str(ckpt),device="cuda",t3_model="v3")
    assert isinstance(model.watermarker,perth.PerthImplicitWatermarker)
    assert type(model.watermarker).__name__=="PerthImplicitWatermarker",type(model.watermarker)
    assert model.conds is not None and int(model.sr)==24000
    assert all(code in model.get_supported_languages() for code,_ in CHAT_INPUTS)
    torch.cuda.synchronize()
    atomic_json(args.out/"configuration.json",dict(repo=CHAT_REPO,revision=CHAT_REV,
        code_commit=CHAT_SOURCE,perth_commit=PERTH_SOURCE,t3_checkpoint="t3_mtl23ls_v3.safetensors",
        voice="official built-in conds.pt, no external reference",precision="official default (FP32)",
        watermark=type(model.watermarker).__name__,load_seconds=time.monotonic()-t))
    rows=[]
    for i,(lang,text) in enumerate(CHAT_INPUTS,1):
        for variant,cfg in [("default",0.5),("controlled",0.3 if lang=="en" else 0.0)]:
            seed(0);stem=f"chatterbox-v3-{lang}-{variant}-turn{i:02d}"
            kwargs=dict(language_id=lang,exaggeration=0.5,cfg_weight=cfg,temperature=0.8,
                        repetition_penalty=1.2,min_p=0.05,top_p=1.0)
            torch.cuda.synchronize();torch.cuda.reset_peak_memory_stats();t=time.monotonic()
            with torch.inference_mode(): wav=model.generate(text,**kwargs)
            torch.cuda.synchronize();wall=time.monotonic()-t
            y=wav.detach().cpu().float().squeeze().numpy()
            metrics=save_native(args.out/(stem+".wav"),y,int(model.sr))
            # Verify the saved exact waveform carries the official watermark, without altering audio.
            saved,sr=sf.read(args.out/(stem+".wav"),dtype="float32")
            score=np.asarray(model.watermarker.get_watermark(saved,sample_rate=sr,round=False),dtype=float)
            assert np.isfinite(score).all() and score.size>0
            row=dict(model=CHAT_REPO,revision=CHAT_REV,source_commit=CHAT_SOURCE,task="text_to_speech",
                 t3_model="v3",voice="official built-in default",input_text=text,language_id=lang,
                 generation_kwargs=kwargs,variant=variant,seed=0,native_compute_s=wall,
                 peak_cuda_gib=torch.cuda.max_memory_allocated()/2**30,
                 watermark_class=type(model.watermarker).__name__,watermark_scores=score.reshape(-1).tolist(),
                 watermark_detected=bool(np.mean(score)>=0.5),**metrics)
            rows.append(row);atomic_json(args.out/(stem+".json"),row);atomic_json(args.out/"results.json",rows)
            print(stem,row["duration_s"],row["watermark_scores"],flush=True)
    assert len(rows)==4
def main():
    p=argparse.ArgumentParser();p.add_argument("model",choices=["m4t","chatterbox"]);p.add_argument("--out",type=Path,required=True)
    p.add_argument("--fixtures",type=Path);p.add_argument("--cache-dir",default=None);p.add_argument("--quality-pass",action="store_true")
    args=p.parse_args();assert not args.quality_pass or args.model=="m4t"
    if args.model=="m4t":
        assert args.fixtures is not None
        m4t(args)
    else:chat(args)
if __name__=="__main__":main()
