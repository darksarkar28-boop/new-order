# Seoul World Model: sixth dual-T4 attempt — measured completion feasibility

**Status: blocked on practical runtime and repeated interactive reconnection failures.** 91/101 benchmark cases remain verified, Seoul 0/10. No Seoul video is published. The sixth attempt completed a real full-resolution transformer scheduler iteration; this is substantial compatibility progress, not a completed sample.

## Exact configuration
- Notebook: [interactive Kaggle editor](https://www.kaggle.com/code/mojamsardar/consolidated-image-and-world-model-benchmark/edit); T4 ×2, no batch. CUDA device memory 15,360 MiB each. Last UI quota at start approximately 5 hours remaining.
- Pinned runner and monitor: commit `197fca780fd650a96228244db4848cbfd5ebbfcc`; [runner](https://github.com/darksarkar28-boop/new-order/blob/197fca780fd650a96228244db4848cbfd5ebbfcc/reproducibility/image-world-benchmark/seoul-t4-candidate/run_smoke_vae4_hostcache_warp1_dit_observed.py), [monitor](https://github.com/darksarkar28-boop/new-order/blob/197fca780fd650a96228244db4848cbfd5ebbfcc/reproducibility/image-world-benchmark/seoul-t4-candidate/persistent_monitor.py).
- Original case SWM01: route_00, straight, speed 0.12, turn 20; prompt: “A natural daytime street-view camera trajectory along a peaceful urban street. Preserve the existing buildings, road markings, trees and spatial structure as the camera follows the supplied trajectory.” 1280×704, 149 intended output frames, 10 fps, guidance 7, seed 42, 35 scheduler steps per chunk, 2 chunks. FP16/FP32 T4 compatibility; original trained weights and all upstream guardrail calls preserved.
- Upstream model revision `d15271324c5e1890d03584bbaa4a372250706955`; pinned source `a31efb591470e5803ef6d6d79fb5f21b2264fea5`. Original VAE and authorized Cosmos Guardrail1. No checkpoint replacement or reduced steps/resolution.

## Verified evidence (30 December 2026)
| Stage | Result |
|---|---|
| Real CUDA SDPA and licensed guardrail access | Passed |
| Native VAE host cache and warp group normalization | GPU parity exact 0.0 |
| Rotary pos embeddings | FP16 and FP32, both layout variants exact 0.0 |
| MLP weight staging parity | Passed, maximum FP16 absolute difference 0.001953125 |
| Strict DiT checkpoint load | 592 learned state entries; verified 113 empty extra-state metadata entries |
| Native full-resolution geometric warp | 77 frames at 704×1280 |
| Conditional transformer forward | 28/28 blocks completed |
| Unconditional transformer forward | 28/28 blocks completed |
| First scheduler step | **1/35, 527.82 seconds**, tqdm reported 08:47 |
| Next scheduler step | First forward through block 21/28; not completed |
| Guarded output MP4 / result.json | Both absent in post-stop CPU audit |
| CPU recovery | Verified no GPU binary, both run log and heartbeat recovered and downloaded |

Persistent telemetry sampled every 30 seconds. GPU0 remained at or near 100% utilization from 11:24–11:36 UTC (16:54–17:06 IST); GPU1 had earlier reached 100% while running the VAE. At 11:36:09 UTC, process was running, GPU0 was 100% at 10,471 MiB, GPU1 0% at 1,097 MiB. Browser reconnect reported a starting session despite a Running Active Event; the failed reconnection was diagnosed for roughly five minutes, reloaded once and then stopped to protect quota. GPU session cancellation subsequently verified; CPU recovery session was stopped after evidence was downloaded.

## Measured runtime projection
The [pinned velocity function](https://github.com/naver-ai/seoul-world-model/blob/a31efb591470e5803ef6d6d79fb5f21b2264fea5/cosmos_predict2/_src/predict2/models/video2world_model_rectified_flow_warp_ref_LA.py#L496-L512) uses two denoiser forwards per ordinary classifier-free guidance step (conditional and unconditional). Therefore 35 × 2 chunks × 2 forwards = **140 model forwards per case**, or 70 paired scheduler steps. At the measured first-step rate:
- First chunk alone: 35 × 527.82 s ≈ 5 h 8 min.
- Both chunks: 70 × 527.82 s = 36,947.4 s ≈ **10 h 16 min** for denoising, before setup, warping, decoding and final video guardrails.
- Ten cases: illustrative 102.6 hours of denoising at the same rate. Not a measured end-to-end prediction; only one full step was actually timed.
- Even the approximately five hours available before this retry would require 257 s per paired step or faster, excluding overhead. An unchanged retry is not a reasonable use of remaining GPU quota.

The first-step computation was real and passed memory compatibility; the original 149-frame two-chunk benchmark is not complete. No independent quality ranking for Seoul. Recommended continuation: the [upstream tested H100 80GB configuration](https://huggingface.co/naver-ai/seoul-world-model#step-1-installation) with authorized guardrails and sufficient compute, or a separately validated exact faster implementation. No paid compute launched. No further unchanged T4 generation retries.

## Recovered source evidence
- [Filtered milestone log](attempt6_milestones.txt) contains only exact relevant lines from the recovered original log, not a fabricated or edited model output.
- [Actual heartbeat JSONL](attempt6_heartbeat.jsonl) is the full 46-record recovered telemetry file, 4,868 bytes, SHA-256 `e9bae467ae733a0b9655fe7d125fbc57c2d6b541f50d1897770e2c59e90e95e5`.
- Original complete subprocess log recovered 39,011 bytes, SHA-256 `afece77f6137618a30805b5e0f19f97107fd759724d6513a85ac6ac5b1b3ee57`. Only benchmark milestones published rather than unrelated full installation/session logs.
- [Previous attempt](MONITORING_ATTEMPT5.md); [consolidated 91 verified results](../../../reports/image-world-benchmark/README.md).
