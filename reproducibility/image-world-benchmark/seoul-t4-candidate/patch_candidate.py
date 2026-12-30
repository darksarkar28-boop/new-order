"""Source adaptation for the pinned Seoul tree. Does not modify guardrails.
Only prepares primitive/attention source changes; not an end-to-end runner.
"""
from pathlib import Path
import argparse, hashlib, shutil, ast

def patch(root):
    mods={}
    def change(rel, old, new, expect=1):
        p=root/rel
        t=mods.get(p,p.read_text())
        assert t.count(old)==expect, (rel,old,t.count(old))
        mods[p]=t.replace(old,new)
    base="cosmos_predict2/_src/"
    q=base+"reason1/networks/qwen2_5_vl.py"
    change(q,'assert is_flash_attn_2_available(), "flash_attn_2 not available. run pip install flash_attn"','''# SDPA is an upstream implementation and does not require FlashAttention.
# Reject the FlashAttention classes explicitly if a caller selects them on an unsupported installation.''')
    change(q,'class Qwen2_5_VLVisionFlashAttention2(nn.Module):\n    def __init__(self, dim: int, num_heads: int = 16) -> None:\n        super().__init__()', 'class Qwen2_5_VLVisionFlashAttention2(nn.Module):\n    def __init__(self, dim: int, num_heads: int = 16) -> None:\n        if not is_flash_attn_2_available(): raise RuntimeError("FlashAttention2 unavailable")\n        super().__init__()')
    change(q,'class Qwen2_5_VLFlashAttention2(Qwen2_5_VLAttention):','class Qwen2_5_VLFlashAttention2(Qwen2_5_VLAttention):') # scoped assertion that class exists
    change(q,'        self._flash_attn_uses_top_left_mask = not is_flash_attn_greater_or_equal_2_10()','        if not is_flash_attn_2_available(): raise RuntimeError("FlashAttention2 unavailable")\n        self._flash_attn_uses_top_left_mask = not is_flash_attn_greater_or_equal_2_10()')
    config=base+"reason1/configs/default/model_config_qwen.py"
    change(config,'_attn_implementation: str = "flash_attention_2"','_attn_implementation: str = "sdpa"',2)
    # Keep TE import in the explicit TE branch; use own tested norm/rope elsewhere.
    dit=base+"predict2/networks/minimal_v4_dit.py"
    change(dit,'import transformer_engine as te','from cosmos_predict2._src.predict2.networks.turing_primitives import TorchRMSNorm, apply_rotary_pos_emb')
    change(dit,'if Version(te.__version__) >= Version("2.8.0"):\n    from transformer_engine.pytorch.attention.rope import apply_rotary_pos_emb\nelse:\n    from transformer_engine.pytorch.attention import apply_rotary_pos_emb\n','')
    change(dit,'te.pytorch.RMSNorm','TorchRMSNorm',4)
    warp=base+"predict2/networks/minimal_v4_dit_warp_ref.py"
    change(warp,'import transformer_engine as te','from cosmos_predict2._src.predict2.networks.turing_primitives import TorchRMSNorm')
    change(warp,'te.pytorch.RMSNorm','TorchRMSNorm')
    net=base+"predict2/configs/video2world/defaults/net.py"
    change(net,'atten_backend="minimal_a2a"','atten_backend="torch"',2)
    # Optimizer is irrelevant to inference; keep real import at point of use rather than faking the package.
    opt=base+"reason1/parallelisms/optimizer.py"
    change(opt,'from cosmos_predict2._src.reason1.utils.fused_adam import FusedAdam\n','')
    change(opt,'    elif name == "FusedAdam":\n        optimizer = FusedAdam(', '    elif name == "FusedAdam":\n        from cosmos_predict2._src.reason1.utils.fused_adam import FusedAdam\n        optimizer = FusedAdam(')
    for p,t in mods.items(): ast.parse(t,filename=str(p))
    for p,t in mods.items(): p.write_text(t)
    shutil.copyfile(Path(__file__).with_name("torch_primitives.py"),root/base/"predict2/networks/turing_primitives.py")
    print("STATIC_SOURCE_ADAPTATION_OK",len(mods),"files; no guardrails changed")
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("root",type=Path);args=p.parse_args();patch(args.root)
