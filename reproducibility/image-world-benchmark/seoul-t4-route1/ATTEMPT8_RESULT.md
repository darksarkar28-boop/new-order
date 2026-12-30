# Seoul attempt 8 — first actual resident dual-T4 paired denoising step

**31 Dec 2026 IST — real checkpoint diagnostic passed; 0/10 completed Seoul videos (91/101 overall).** This is the first successful real dual-resident CFG scheduler step, not a synthetic kernel result or an end-to-end video.

## Exact input and execution
- Kaggle interactive T4 ×2, Files only persistence, single original SWM01. No batch, no change to step count, original resolution or model.
- Official source commit `a31efb591470e5803ef6d6d79fb5f21b2264fea5`, checkpoint revision `d15271324c5e1890d03584bbaa4a372250706955` (model.pt SHA-256 `35eba105d762868fa13c3709cf8aea3d4458dafb16203ce976b52082d134ed1f`).
- Prompt: A natural daytime street-view camera trajectory along a peaceful urban street. Preserve the existing buildings, road markings, trees and spatial structure as the camera follows the supplied trajectory.
- `route_00`, straight, speed 0.12, turn 20°, turn rate 2°, group tolerance 2; seed 42; guidance 7; 1280×704, 149 frames at 10 fps, 35 original scheduler steps × 2 chunks. Diagnostic intentionally stopped after first scheduler step.
- Executed the [pinned actual dual CFG probe](run_dual_cfg_probe.py) (SHA-256 `bd04424cbfddb8dfa4e3c2470945abce72a01c2667fb48277ef269ea26eccaf9`) in a fresh source root, with 27-minute outer timeout and 15-second persistent heartbeats. No MATH fallback; separate copies of real net, strict efficient attention, original CFG formula. The original text gate and cached Reason1 prerequisites were preserved; final video guardrail was never reached.

## Verified exact output
| Gate | Result |
|---|---|
| Guardrail access | OK, authorized artifact 109497761 bytes |
| FP16 efficient SDPA both T4s | each max abs error 0.000244140625 against reference |
| Wan host-cache and RoPE parity | exact, four RoPE dtype/layout tests |
| MLP staging parity | max abs 0.001953125 |
| Learned checkpoint | 592 entries strictly loaded |
| Real warp | 77 frames completed, group normalization unchanged |
| Both resident model copies | 4,119,640,802 bytes each; initial free GPU0 9,809,231,872 B, GPU1 10,872,487,936 B |
| Full DiT forwards | Both branches 28/28 blocks; branch wall 273.802 s and 465.648 s (log order not an explicit GPU-ID mapping) |
| Finite branch outputs | Both passed the source's explicit `torch.isfinite` assertions before CFG velocity calculation |
| Actual paired CFG wall time | **470.299531022 s = 7m50.30s** |
| Original scheduler step | `SEOUL_DENOISE_STEP 1 memory 5110152192` |
| Completion | `RuntimeError: SEOUL_RESIDENT_PROBE_COMPLETE_NO_VIDEO` intentional diagnostic stop. No unexpected OOM or math fallback observed. No video file produced. |

## Why the 8–25 minute full-video target is not realistic on this hardware
The previous actual staged single-GPU paired scheduler step was 527.82 s. The new measured paired CFG time is 470.30 s (roughly **1.12×** speedup / **10.9%** less time; measurement boundaries differ, so treat this as indicative). 56 real dense FP16 self-attention calls at shape (1,16,91520,128): min 6.0783 s, median 12.0551 s, max 22.7843 s. The 56 cross-attention calls to 512 tokens were 0.0367–0.0545 s (median 0.047 s). These figures explain why two threads do not deliver the theoretical 1.8–1.9× on this actual run. It is a compute bottleneck, not a fallback or per-layer weight-offload issue after residency. The measured timings do not demonstrate full-model bit equivalence; exact original checkpoint, layer count and scheduler are retained, but any claim of numerical equivalence needs a full model comparison.

At 470.2995 s × 70 paired steps, conditional projection is **9h08m41s per original video**, before remaining setup/warp/decoding/guardrail cost. This is a first-step extrapolation, not a completed timing. Even one exact video exceeds the roughly four hours remaining at launch (25h28m / 30h consumed). Full lifecycle (VAE restoration, second chunk, final official video guardrail) was not executed and must be implemented and validated before full run. A faster supported accelerator (e.g. original H100 configuration) or genuine exact-kernel port with measured speed is needed; no reduction in steps/resolution without owner approval.

## Evidence and cleanup
- [24 exact safe milestone lines](attempt8_milestones.txt), 1174 bytes, SHA-256 `45c1a61f6a75e2c6d9128416018c69e2dc7082c031d5bc67d94d335c718719f5`.
- Raw actual log downloaded directly from Kaggle Output: 56,139 bytes, 673 split lines, SHA-256 `102af126c15ca47a2a8ab253be7e81625379bd9923506de162b0f0acaad80d95`. Heartbeat file downloaded separately: 753 bytes, 76 rows, SHA-256 `d7e4de3dcd6a7692964f91be0cfbe6ae5f4962a2b03db73723cfb41b6f977d6a`. Last recorded heartbeat 1127 s / 52,679 log bytes, followed by the final paired step and intentional stop. Raw private logs not published.
- After downloading both files, GPU Stop Session was accepted; editor indicated off and Active Event initially Cancelling. At the final 31 Dec IST check, Kaggle showed **Cancelled and 0 Active Events**. No additional run started. No CPU recovery necessary because the directly downloaded log contains actual terminal result.
- See [prior attempt 7](ATTEMPT7_RESULT.md) and [initial synthetic probe](README.md).
