# Seoul SWM1 — 1 January 2027 single-clip dual T4 attempt

**Result: failed; zero completed denoising steps, no video.** This is an experimental one-chunk test, separate from the original 70-step benchmark (still 0/10).

## Exact input
- Original official source commit: `a31efb591470e5803ef6d6d79fb5f21b2264fea5`.
- Official checkpoint revision: `d15271324c5e1890d03584bbaa4a372250706955`; SHA-256 `35eba105d762868fa13c3709cf8aea3d4458dafb16203ce976b52082d134ed1f`.
- Prompt: "A natural daytime street-view camera trajectory along a peaceful urban street. Preserve the existing buildings, road markings, trees and spatial structure as the camera follows the supplied trajectory."
- Official route_00 reference images, depth/pose/trajectory conditioning; seed 42, CFG 7, 1 chunk, 12 experimental denoising steps, 1280×704, intended 77 frames at 10 fps, silent.
- Interactive Kaggle dual Tesla T4, exact [notebook](../../../reproducibility/image-world-benchmark/seoul-one-clip/Seoul_One_Clip_Dual_T4.ipynb), no batch run.

## Verified actual milestones
| Stage | Result |
|---|---|
| Native Wan host-cache GPU parity | exact 0.0 |
| Warp group normalization and RoPE parity | exact 0.0 |
| MLP parity | 0.001953125 |
| Native text guardrail | passed |
| Reason1 | 4/4 shards, 729 keys, embeddings cached |
| Official DiT | strict load: 592 keys, 28-block host staging |
| Forward warp | 77 frames, [1,3,77,704,1280], range [-1,1] |
| Dual CFG residency | 4,119,640,802 bytes per device; free VRAM 9,809,231,872 and 10,872,487,936 bytes respectively |
| Denoising | 0/12; first step failed after about 4 seconds |
| Final output | return code 1; total runner elapsed 840.053 seconds; result.json absent, no MP4 |

## Failure and next test
The first CFG forward reached the look-ahead raymap camera embedding (`minimal_v4_dit_warp_ref_LA.py:651`), then `camera_net.py:159` (`self.encode_first(features)`), where `F.conv2d` reported `torch.AcceleratorError: CUDA error: an illegal memory access was encountered`. CUDA errors can surface asynchronously, so this trace does not establish the root kernel. No evidence of an out-of-memory error or a missing checkpoint.

A fresh GPU diagnostic should use synchronous CUDA launch, verify finite and contiguous camera/raymap tensors, isolate the exact official camera convolution with the same weights, shapes and dtype on each T4, test serial vs threaded CFG, and compare FP16 vs FP32 reference numerics and cuDNN modes. Do not remove camera conditioning or substitute outputs. Only resume full denoising after actual-shape checks pass. This is a proposed diagnostic, not a verified fix.

The session was stopped at approximately 26 minutes and confirmed Cancelled, zero active events. The remaining quota was insufficient for a risk-free relaunch with the existing ~94-minute denoising projection plus setup, debugging, decode and guardrail. No raw reference panels or private logs are published.
