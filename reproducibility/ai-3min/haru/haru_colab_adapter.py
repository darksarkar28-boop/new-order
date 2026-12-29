"""Pinned Haru-4B native audio-to-audio runner. No ASR/TTS substitution.
CUDA execution is a target, not a confirmed T4 result.
"""
from __future__ import annotations
import argparse, json, os, time, gc
from pathlib import Path
import numpy as np
import soundfile as sf
import torch
from safetensors import safe_open
from tokenizers import Tokenizer
from transformers.initialization import no_init_weights
from haru import DuplexConfig, DuplexSession, HaruModel
from haru.config import HaruConfig
from haru.audio import prepare_reference
from haru.models.loaders import resolve_checkpoint, weight_files
from haru.prompt import card_templates, render_card

MODEL = "higurashi-ai/Haru-4B"
REV = "8d6e83bcd3701a76fc27a764965665da1df7da78"
SOURCE = "91b2450779f1afdf1a877d7e3ff08c519ab50995"
SR, FRAME = 24000, 3200

def check(name, t):
    if not all(torch.isfinite(piece).all().item() for piece in t.reshape(-1).split(1_048_576)):
        raise FloatingPointError(f"Nonfinite {name} ({t.dtype}, {tuple(t.shape)})")
    return t

def read_input(path):
    y,sr=sf.read(path, dtype="float32")
    if sr != SR or y.ndim != 1 or not len(y) or not np.isfinite(y).all():
        raise ValueError(f"Expected finite mono {SR} Hz WAV: {path}")
    return y

@torch.inference_mode()
def load_model(mode="bf16"):
    if not torch.cuda.is_available(): raise RuntimeError("CUDA GPU is required")
    print("GPU:",torch.cuda.get_device_name(),torch.cuda.get_device_capability(),torch.cuda.mem_get_info(),flush=True)
    # Actual kernel preflight: T4 has no native BF16 tensor cores. Do not assume
    # the installed PyTorch/CUDA stack supports BF16 emulation.
    dtype=torch.bfloat16 if mode=="bf16" else torch.float16
    q=torch.randn(8,32,device="cuda",dtype=dtype)
    check("matmul preflight",q@q.T)
    y=torch.randn(1,4,32,device="cuda",dtype=dtype)
    w=torch.randn(4,1,3,device="cuda",dtype=dtype)
    check("conv preflight",torch.nn.functional.conv1d(y,w,groups=4))
    torch.cuda.synchronize()
    ckpt=resolve_checkpoint(MODEL, revision=REV)
    with no_init_weights():
        model=HaruModel(HaruConfig.from_file(ckpt/"config.json"))
    expected={k:(tuple(v.shape),v.dtype) for k,v in model.state_dict().items()}
    state={}
    for path in weight_files(ckpt):
        with safe_open(str(path),framework="pt",device="cpu") as source:
            for name in source.keys():
                key=name.replace(".mlp.expert_bias",".mlp.gate.expert_bias")
                if key in state or key not in expected: raise RuntimeError(f"Unexpected/duplicate checkpoint key {key}")
                v=source.get_tensor(name)
                if tuple(v.shape)!=expected[key][0]: raise RuntimeError(f"Shape mismatch {key}")
                # Keep the codec/head fully FP32; their direct-call boundaries
                # are explicitly type-correct. No blind module-name promotion.
                target=(torch.float32 if key.startswith(("codec.","head.")) or key in ("latent_scale","latent_bias") else dtype) if v.is_floating_point() else expected[key][1]
                if not v.is_floating_point() and target != v.dtype: raise RuntimeError(f"Integer dtype mismatch {key}")
                moved=v.to(device="cuda",dtype=target)
                check(key,moved) if moved.is_floating_point() else None
                state[key]=moved
                del v,moved
    if set(expected)!=set(state): raise RuntimeError(f"Missing keys: {sorted(set(expected)-set(state))}")
    loaded=model.load_state_dict(state,strict=True,assign=True)
    assert not loaded.missing_keys and not loaded.unexpected_keys
    del state
    for mod in model.modules():
        for name in mod._non_persistent_buffers_set:
            b=mod._buffers.get(name)
            if b is not None:
                if b.device.type=="meta": raise RuntimeError(f"Unmaterialized buffer {name}")
                mod._buffers[name]=b.to("cuda")
    model.tokenizer=Tokenizer.from_file(str(ckpt/"tokenizer.json"))
    model.eval().requires_grad_(False)
    model.lm.config._attn_implementation="eager"
    assert all(p.device.type=="cuda" for p in model.parameters())
    sample=model.head.sample
    def sample_safe(hidden,noise,*a,**kw):
        return check("MeanFlow latent",sample(hidden.float(),noise.float(),*a,**kw))
    model.head.sample=sample_safe
    # Logits are computed before narrowing, in bounded FP32 chunks.
    def logits(hidden):
        check("LM hidden",hidden)
        return check("text logits",torch.cat([hidden.float()@part.float().T for part in model.output_embedding.split(4096,dim=0)],dim=-1))
    model.logits=logits
    gc.collect(); torch.cuda.empty_cache()
    print(f"Strict checkpoint: {len(expected)} matching tensors; precision {mode}; VRAM {torch.cuda.memory_allocated()/2**30:.2f} GiB",flush=True)
    return model

def frame_audio(frame, index):
    y=np.asarray(frame.audio,dtype=np.float32).reshape(-1)
    if frame.index!=index or len(y)!=FRAME or not np.isfinite(y).all():
        raise RuntimeError(f"Invalid native frame #{index}")
    return y

def wav(path,y):
    # Genuine waveform only. Keep raw model PCM as float, not normalized/clipped.
    tmp=path.with_name(path.stem+".tmp.wav")
    sf.write(tmp,y,SR,subtype="FLOAT")
    os.replace(tmp,path)

def json_atomic(path,value):
    tmp=path.with_suffix(".tmp.json")
    tmp.write_text(json.dumps(value,indent=2,ensure_ascii=False,allow_nan=False))
    os.replace(tmp,path)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--teacher-wavs",nargs=6,type=Path,required=True)
    p.add_argument("--male-reference",type=Path,help="Optional synthetic/consented male voice reference >=3 s; no reference means voice unverified")
    p.add_argument("--output-dir",type=Path,required=True)
    p.add_argument("--precision",choices=["bf16","fp16"],default="bf16",help="T4 BF16 is emulation-dependent; FP16 is experimental and may overflow")
    p.add_argument("--tail-seconds",type=float,default=12.0)
    p.add_argument("--seed",type=int,default=1234)
    args=p.parse_args()
    out=args.output_dir; out.mkdir(parents=True,exist_ok=True)
    if (out/"turn_01_raw.wav").exists(): raise FileExistsError("Use a new run folder; a duplex session cannot skip cached frames")
    if not 0<=args.tail_seconds<=30: raise ValueError("Tail must be 0 to 30 seconds")
    teacher=[read_input(path) for path in args.teacher_wavs]
    ref=None
    if args.male_reference is not None:
        ref=prepare_reference(read_input(args.male_reference),max_seconds=15)
        if len(ref)<3*SR: raise ValueError("Male reference should contain at least three seconds of speech")
    voice_conditioning="synthetic_male_reference" if ref is not None else "card_only_voice_unverified"
    card=render_card({"persona":"Daniel is a male English-speaking pupil speaking naturally to his teacher, listens carefully and gives short spoken answers.","name":"Daniel","gender":"male","other_name":"Teacher","relationship":"Teacher and student","situation":"The teacher speaks first in an English lesson. Respond directly when the teacher finishes."},card_templates()["templates"]["en"])
    model=load_model(args.precision)
    sess=DuplexSession(model,system_prompt=card,reference=ref,config=DuplexConfig(seed=args.seed,codec_backend="torch",speak_first=False))
    rows=[]; user_timeline=[]; model_timeline=[]
    try:
        with torch.inference_mode():
            t0=time.monotonic(); first=sess.start(); torch.cuda.synchronize()
            startup=time.monotonic()-t0
            initial=frame_audio(first,0); wav(out/"frame000_initial_model.wav",initial)
            idx=1
            model_timeline.append(initial)
            for n,caller in enumerate(teacher,1):
                pad=(-len(caller))%FRAME+round(args.tail_seconds*SR/FRAME)*FRAME
                aligned=np.pad(caller,(0,pad))
                parts=[]; texts=[]; first_audio=None
                torch.cuda.reset_peak_memory_stats()
                t0=time.monotonic()
                for i in range(0,len(aligned),FRAME):
                    frame=sess.step(aligned[i:i+FRAME])
                    y=frame_audio(frame,idx); idx+=1
                    parts.append(y); texts.append(frame.text or "")
                    if first_audio is None and np.max(np.abs(y))>0.008:
                        first_audio=time.monotonic()-t0
                    if frame.done: raise RuntimeError("Native session ended early")
                torch.cuda.synchronize()
                elapsed=time.monotonic()-t0
                reply=np.concatenate(parts)
                aud=int(np.count_nonzero(np.abs(reply)>0.008))
                status="native_audio_pending_asr" if aud>=SR//5 else "silent_or_unusable"
                wav(out/f"turn_{n:02d}_teacher.wav",caller)
                wav(out/f"turn_{n:02d}_raw.wav",reply)
                user_timeline.append(aligned); model_timeline.append(reply)
                # Preserve native overlapping streams, input frame n aligns with model n.
                left=np.concatenate(user_timeline+[np.zeros(FRAME,dtype=np.float32)])
                right=np.concatenate(model_timeline)
                wav(out/"full_duplex_stereo.wav",np.column_stack([left,right]))
                wav(out/"model_only_raw.wav",right)
                row={"turn":n,"status":status,"source":str(args.teacher_wavs[n-1]),"native_text":"".join(texts),"voice_conditioning":voice_conditioning,"teacher_s":len(caller)/SR,"model_window_s":len(reply)/SR,"audible_sample_fraction":aud/len(reply),"gen_s":elapsed,"first_audible_frame_wall_s":first_audio,"timeline_rtf_compute_over_audio":elapsed/(len(reply)/SR),"peak_vram_allocated_gib":torch.cuda.max_memory_allocated()/2**30,"native_peak":float(np.max(np.abs(reply))),"samples_abs_ge_0_999":int(np.count_nonzero(np.abs(reply)>=.999)),"dc_offset":float(reply.mean())}
                rows.append(row)
                json_atomic(out/f"turn_{n:02d}.json",row)
                json_atomic(out/"run.json",{"model":MODEL,"revision":REV,"source_commit":SOURCE,"precision":args.precision,"start_seconds":startup,"status":"in_progress","turns":rows})
                print(row,flush=True)
        status="six_native_waveforms_pending_asr" if all(r["status"]=="native_audio_pending_asr" for r in rows) else "partial_or_unusable"
        json_atomic(out/"run.json",{"model":MODEL,"revision":REV,"source_commit":SOURCE,"precision":args.precision,"status":status,"turns":rows})
    except Exception as e:
        json_atomic(out/"run_failed.json",{"model":MODEL,"revision":REV,"status":"failed","error":str(e),"turns":rows})
        raise
    finally:
        del sess,model;gc.collect();torch.cuda.empty_cache()

if __name__=="__main__":main()
