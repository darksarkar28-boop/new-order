"""Second-stage source candidate for real dual-T4 guarded Seoul inference.
Apply after patch_candidate.py on the exact source pin. No guardrail bypass.
"""
import argparse, ast
from pathlib import Path
import shutil

def patch(root):
    files={}
    def change(rel, old, new, expect=1):
        p=root/rel
        t=files.get(p,p.read_text())
        assert t.count(old)==expect,(rel,old,t.count(old))
        files[p]=t.replace(old,new)
    base="cosmos_predict2/_src/"
    model=base+"predict2/models/text2world_model_rectified_flow.py"
    change(model,"            self.text_encoder = TextEncoder(self.config.text_encoder_config)",
'''            if os.environ.get("SEOUL_REASON1_CACHE"):
                from cosmos_predict2._src.predict2.text_encoders.cached_reason1 import CachedReason1
                self.text_encoder = CachedReason1(os.environ["SEOUL_REASON1_CACHE"], self.config.text_encoder_config)
            else:
                self.text_encoder = TextEncoder(self.config.text_encoder_config)''')
    dit=base+"predict2/networks/minimal_v4_dit.py"
    change(dit, """    result_B_H_S_D = torch.nn.functional.scaled_dot_product_attention(
        q_B_H_S_D, k_B_H_S_D, v_B_H_S_D, attn_mask=attn_mask
    )""", """    if q_B_H_S_D.is_cuda:
        from torch.nn.attention import sdpa_kernel, SDPBackend
        with sdpa_kernel(SDPBackend.EFFICIENT_ATTENTION):
            result_B_H_S_D = torch.nn.functional.scaled_dot_product_attention(
                q_B_H_S_D, k_B_H_S_D, v_B_H_S_D, attn_mask=attn_mask
            )
    else:
        result_B_H_S_D = torch.nn.functional.scaled_dot_product_attention(
            q_B_H_S_D, k_B_H_S_D, v_B_H_S_D, attn_mask=attn_mask
        )""")
    # Explicitly retain FP16 net compute; other caller precision not changed.
    inf="scripts/inference_ar.py"
    change(inf,"with torch.cuda.amp.autocast(dtype=torch.bfloat16):","with torch.cuda.amp.autocast(dtype=model.precision):")
    # Fail early on non-finite denoising state rather than producing corrupted frames.
    warp=base+"predict2/models/video2world_model_rectified_flow_warp_ref.py"
    change(warp,"        for _, t in enumerate(timesteps_iter):","        for step_idx, t in enumerate(timesteps_iter):")
    change(warp,"            latents = temp_x0.squeeze(0)","""            latents = temp_x0.squeeze(0)
            if step_idx == 0 or (step_idx + 1) % 5 == 0:
                if not torch.isfinite(latents).all().item():
                    raise FloatingPointError(f"non-finite latent at step {step_idx+1}")
                print("SEOUL_DENOISE_STEP", step_idx+1, "memory", torch.cuda.memory_allocated(0), flush=True)""")
    vae=base+"predict2/tokenizers/wan2pt1.py"
    change(vae,"import time\n","import time\nimport os\n")
    change(vae,"            dtype=torch.bfloat16,\n            is_amp=False,","""            dtype=torch.float32 if os.environ.get("SEOUL_DUAL_T4") == "1" else torch.bfloat16,
            device="cuda:1" if os.environ.get("SEOUL_DUAL_T4") == "1" else "cuda",
            is_amp=False,""")
    change(vae,"        latents = self.model.encode(state, clear_encoder_cache=not self.keep_encoder_cache)","""        caller_device = state.device
        state = state.to(self.model.device)
        latents = self.model.encode(state, clear_encoder_cache=not self.keep_encoder_cache)""")
    change(vae,"            return (latents - self.model.img_mean.type_as(latents)) / self.model.img_std.type_as(latents)","            return ((latents - self.model.img_mean.type_as(latents)) / self.model.img_std.type_as(latents)).to(caller_device)")
    change(vae,"""            return (latents - self.model.video_mean[:, :, :num_frames].type_as(latents)) / self.model.video_std[
                :, :, :num_frames
            ].type_as(latents)""","""            return ((latents - self.model.video_mean[:, :, :num_frames].type_as(latents)) / self.model.video_std[
                :, :, :num_frames
            ].type_as(latents)).to(caller_device)""")
    change(vae,"    def decode(self, latent: torch.Tensor) -> torch.Tensor:\n        num_frames = latent.shape[2]","    def decode(self, latent: torch.Tensor) -> torch.Tensor:\n        caller_device = latent.device\n        latent = latent.to(self.model.device)\n        num_frames = latent.shape[2]")
    change(vae,"        return recon\n\n    def get_latent_num_frames","        return recon.to(caller_device)\n\n    def get_latent_num_frames")
    loader=base+"predict2/utils/model_loader.py"
    change(loader,"            model.load_state_dict(local_state_dict, strict=False)","""            if os.environ.get("SEOUL_DUAL_T4") == "1":
                actual = model.state_dict()
                expected_extra = {f"net.blocks.{i}.{attn}.{norm}._extra_state" for i in range(28) for attn in ("self_attn","cross_attn") for norm in ("q_norm","k_norm")} | {"net.t_embedding_norm._extra_state"}
                extra = set(local_state_dict) - set(actual)
                assert extra == expected_extra and set(actual) <= set(local_state_dict), (len(actual), len(local_state_dict))
                assert len(actual) == 592
                for k in extra:
                    item = local_state_dict[k]
                    assert item.dtype == torch.uint8 and item.numel() == 5
                    assert bytes(item.detach().cpu().flatten().tolist()).hex() == "80047d942e"
                # Exactly 113 five-byte serialized empty dictionaries from original
                # TE normalization modules are non-weight metadata. The native
                # checkpoint is not modified. All real tensors load strictly.
                filtered = {k: local_state_dict[k] for k in actual}
                assert all(actual[k].shape == filtered[k].shape for k in actual)
                print("SEOUL_TE_EMPTY_METADATA_VERIFIED",len(extra), flush=True)
                result = model.load_state_dict(filtered, strict=True)
                assert not result.missing_keys and not result.unexpected_keys
                print("SEOUL_STRICT_DIT_LOAD_OK", len(actual), flush=True)
            else:
                model.load_state_dict(local_state_dict, strict=False)""")
    # Import training-only fused optimizers only when actually used.
    for rel in ("imaginaire/utils/optim_instantiate.py","predict2/utils/optim_instantiate.py"):
        file=base+rel
        p=root/file
        line=next(l for l in p.read_text().splitlines() if l.startswith("from ") and "import FusedAdam" in l)
        change(file,line+"\n","")
        change(file,"        opt_cls = FusedAdam","        "+line+"\n        opt_cls = FusedAdam")
    # Real official safeguards stay in place. Promote BF16 text guard to float32
    # and abort on exceptions: upstream currently fails open, which is not accepted.
    g=base+"imaginaire/auxiliary/guardrail/qwen3guard/qwen3guard.py"
    change(g,"        self.dtype = torch.bfloat16","        self.dtype = torch.float32")
    change(g,'            return True, "Unexpected error occurred when running Qwen3Guard guardrail."','            return False, "Unexpected error occurred when running Qwen3Guard guardrail."')
    video_guard=base+"imaginaire/auxiliary/guardrail/video_content_safety_filter/video_content_safety_filter.py"
    change(video_guard, '                class_name = CLASS_IDX_TO_NAME.get(predicted_class, "Unknown")', '                class_name = CLASS_IDX_TO_NAME.get(predicted_class, "Unknown")\n                if class_name == "Unknown": raise RuntimeError("unrecognized safety classification")')
    change(video_guard, '                log.warning(f"Warning: Failed to run safety classifier on frame_number {frame_number}. Exception: {e}")\n                continue', '                log.warning(f"Warning: Failed to run safety classifier on frame_number {frame_number}. Exception: {e}")\n                raise RuntimeError("video safety classifier failed; output withheld") from e')
    change(inf, '    checked = guardrails.check_video(torch.cat(all_generated_frames, dim=1))', '    if os.environ.get("SEOUL_DUAL_T4") == "1":\n        assert args.n_samples == 1, "staged runner requires one sample per process"\n        model.net.cpu()\n        torch.cuda.empty_cache()\n    checked = guardrails.check_video(torch.cat(all_generated_frames, dim=1))')
    for p,t in files.items(): ast.parse(t,filename=str(p))
    for p,t in files.items(): p.write_text(t)
    shutil.copyfile(Path(__file__).with_name("cached_reason1.py"),root/base/"predict2/text_encoders/cached_reason1.py")
    print("STAGED_GENERATION_PATCH_STATIC_OK",len(files),"files; official guardrails still called, fail-closed text error")
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("root",type=Path);patch(ap.parse_args().root)
