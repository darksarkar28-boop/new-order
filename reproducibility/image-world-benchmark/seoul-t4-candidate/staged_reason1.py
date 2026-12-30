"""Candidate staged Reason1 text embedding loader for Seoul's exact source.
Requires the already patched pinned source on PYTHONPATH and real dual T4.
This module does not initialize generation or replace guardrails.
"""
import argparse, json, os, hashlib, time
from pathlib import Path
import torch
from safetensors import safe_open

REPO="nvidia/Cosmos-Reason1-7B"
REV="3210bec0495fdc7a8d3dbb8d58da5711eab4b423"

def build_meta(tokenizer, dtype="float16"):
    from cosmos_predict2._src.predict2.text_encoders.reason1 import QwenVLBaseModel
    from cosmos_predict2._src.reason1.configs.default.model_config_qwen import QwenModelConfig,QwenVisionConfig
    c=QwenModelConfig(tokenizer_type="Qwen/Qwen2.5-VL-7B-Instruct",name_or_path="Qwen/Qwen2.5-VL-7B-Instruct",hidden_size=3584,
        intermediate_size=18944,max_window_layers=28,num_attention_heads=28,num_hidden_layers=28,num_key_value_heads=4,
        tie_word_embeddings=False,vocab_size=152064,vision_config=QwenVisionConfig(out_hidden_size=3584),output_hidden_states=True,precision=dtype)
    assert c._attn_implementation=="sdpa" and c.vision_config._attn_implementation=="sdpa"
    with torch.device("meta"):
        model=QwenVLBaseModel(c,tokenizer)
    return model

def target_device(key):
    if key.startswith("visual."): return 1
    if key.startswith("model.layers."): return 0 if int(key.split(".")[2])<14 else 1
    if key.startswith(("model.embed_tokens.","model.rotary_emb.")): return 0
    if key.startswith(("model.norm.","lm_head.")): return 1
    raise ValueError(f"unmapped model key: {key}")

def load_staged(snap, tokenizer):
    from accelerate import dispatch_model
    from accelerate.utils import set_module_tensor_to_device
    assert torch.cuda.device_count()==2 and all(torch.cuda.get_device_capability(i)==(7,5) for i in range(2))
    torch.backends.cuda.enable_flash_sdp(False)
    torch.backends.cuda.enable_mem_efficient_sdp(True)
    torch.backends.cuda.enable_math_sdp(True)
    model=build_meta(tokenizer)
    indexed=json.loads((snap/"model.safetensors.index.json").read_text())["weight_map"]
    expected=model.state_dict()
    assert set(indexed)==set(expected), "Reason1 index did not exactly match model"
    seen=set()
    start=time.monotonic()
    for name in sorted(set(indexed.values())):
        with safe_open(snap/name,framework="pt",device="cpu") as shard:
            keys=set(shard.keys())
            assert keys=={k for k,v in indexed.items() if v==name}, f"shard inventory mismatch {name}"
            for key in sorted(keys):
                tensor=shard.get_tensor(key)
                assert tensor.shape==expected[key].shape, (key,tensor.shape,expected[key].shape)
                assert tensor.is_floating_point(), (key,tensor.dtype)
                device=target_device(key)
                set_module_tensor_to_device(model,key,device=torch.device(f"cuda:{device}"),value=tensor,dtype=torch.float16)
                seen.add(key)
                del tensor
        print("REASON1_SHARD_LOADED",name,len(seen),flush=True)
    assert seen==set(expected)
    # Nonpersistent rotary frequencies are derived by the original source.
    # Recreate only derived buffers; never silently initialize missing checkpoint tensors.
    for name,module in model.named_modules():
        if hasattr(module,"inv_freq") and module.inv_freq.is_meta:
            from cosmos_predict2._src.reason1.networks.qwen2_5_vl import Qwen2_5_VLRotaryEmbedding,Qwen2_5_VisionRotaryEmbedding
            assert isinstance(module,(Qwen2_5_VLRotaryEmbedding,Qwen2_5_VisionRotaryEmbedding)), name
            module.init_weights(torch.device("cpu"))
            if hasattr(module,"original_inv_freq"): module.original_inv_freq=module.inv_freq
    assert not any(p.is_meta for p in model.parameters())
    assert not any(b.is_meta for b in model.buffers())
    mapping={"visual":1,"model.embed_tokens":0,"model.rotary_emb":0,"model.norm":1,"lm_head":1,**{f"model.layers.{i}":0 if i<14 else 1 for i in range(28)}}
    model=dispatch_model(model,device_map=mapping,main_device=torch.device("cuda:0"))
    model.eval()
    print("REASON1_ALL_SHAPES_AND_KEYS_VERIFIED",len(seen),"elapsed",time.monotonic()-start,flush=True)
    for i in range(2):
        print("GPU_MEMORY",i,torch.cuda.memory_allocated(i),torch.cuda.max_memory_allocated(i),flush=True)
    return model

@torch.inference_mode()
def one_embedding(model,prompt):
    # The official TextEncoder uses this exact template, truncation/padding to 512,
    # model hidden states [1:], per-state mean normalization, then full concatenation.
    conv=[{"role":"system","content":[{"type":"text","text":"You are a helpful assistant who will provide prompts to an image generator."}]},
          {"role":"user","content":[{"type":"text","text":prompt}]}]
    output=model.tokenizer.apply_chat_template(conv,tokenize=True,add_generation_prompt=False,add_vision_id=False)
    ids=output["input_ids"].tolist()[:512]
    ids += [model.tokenizer.pad_id]*(512-len(ids))
    ids=torch.tensor([ids],dtype=torch.long,device="cuda:0")
    _,out=model(ids,{})
    from cosmos_predict2._src.predict2.text_encoders.text_encoder import TextEncoder
    states=out["hidden_states"]
    assert len(states)==29,len(states)
    normalized=[TextEncoder.mean_normalize(x.to("cuda:0")) for x in states[1:]]
    emb=torch.cat(normalized,dim=-1)
    assert emb.shape==(1,512,28*3584) and emb.isfinite().all(),tuple(emb.shape)
    return emb.cpu()

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--prompts",type=Path,required=True,help="JSON list of exact positive/negative prompt strings")
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    assert torch.cuda.device_count()==2
    from huggingface_hub import snapshot_download
    from cosmos_predict2._src.reason1.tokenizer.processor import build_tokenizer
    snap=Path(snapshot_download(REPO,revision=REV,allow_patterns=["*.safetensors","*.json","*.txt","*.model","*.jinja"],token=False))
    # The upstream processor resolves its real pinned tokenizer via checkpoint_db.
    tokenizer=build_tokenizer("Qwen/Qwen2.5-VL-7B-Instruct")
    model=load_staged(snap,tokenizer)
    prompts=json.loads(args.prompts.read_text())
    assert isinstance(prompts,list) and all(isinstance(x,str) for x in prompts)
    outputs={}
    for text in dict.fromkeys(prompts):
        t=time.monotonic(); outputs[text]=one_embedding(model,text)
        print("REASON1_EMBEDDING",hashlib.sha256(text.encode()).hexdigest(),tuple(outputs[text].shape),time.monotonic()-t,flush=True)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    tmp=args.output.with_suffix(".tmp")
    torch.save({"repo":REPO,"revision":REV,"precision":"fp16","embeddings":outputs},tmp)
    os.replace(tmp,args.output)
if __name__=="__main__": main()
