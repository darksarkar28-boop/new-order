# Seoul TPU availability and native checkpoint bridge — 31 December 2026

## Live Kaggle access and compute

- Previous wildlife run F11/F12 was backed up and stopped; the editor showed 0 active events before the following checks.
- Interactive accelerator menu offered GPU T4 ×2 and TPU v5e-8. GPU quota displayed **26:36 / 30 hrs**, leaving 3h24m.
- Selecting TPU v5e-8 displayed the Kaggle dialog: **"Persona couldn't verify your identity"** / "Your identity couldn't be verified by Persona. If you feel this is in error, contact support." This is an account-level verification blocker, not a model incompatibility. No TPU was allocated, no TPU device performance or quota was measured, and no identity-verification workaround was attempted.
- The CPU-only interactive session (accelerator None) was used for exact checkpoint inspection and small numerical tests, not video generation. No GPU quota was consumed by these checks.

## Verified real model checkpoint

Original `naver-ai/seoul-world-model` revision `d15271324c5e1890d03584bbaa4a372250706955`, model.pt 4,119,827,119 bytes, SHA-256 `35eba105d762868fa13c3709cf8aea3d4458dafb16203ce976b52082d134ed1f`. Download 29.90 s on observed CPU session; full metadata cell 50.716 s. Read safely with `torch.load(weights_only=True, map_location="cpu", mmap=True)` after SHA validation.

| Group | Actual checkpoint entries | Elements |
|---|---:|---:|
| Stock Cosmos-compatible key/shape candidates | 568 | 2,059,027,456 |
| Seoul main, mask, LA and ref projections | 4 | 565,248 |
| Seoul CameraNet learnable weights | 13 | 227,697 |
| RoPE buffers/scalar bookkeeping, preserved | 7 | 175 |
| Verified empty TransformerEngine metadata | 113 | 565 |
| **Learned model entries** | **585** | **2,059,820,401 (2.059820401B)** |
| **Total checkpoint entries** | **705** | **2,059,821,141** |

The [actual checkpoint ledger](bridge/checkpoint_gate_actual.json) (SHA-256 `be6a20226345edd02538a061e4af7287503dff8880273648e849470c166f8707`) contains every key, shape, dtype and element count. The [strict mapping plan](bridge/strict_mapping_plan_actual.json) accounts for all 705 keys, 585 unique learned target paths and all 120 nonlearned records, zero unrecognized names; the four deliberate missing/unknown/wrong-shape/duplicate tests rejected corrupted manifests. This proves a static mapping plan, **not** that a full Flax model has been instantiated. The seven nonlearned entries are preserved in the ledger, not dropped. The stock engine alone cannot consume the 17 learned Seoul-specific tensors.

## Genuine extension parity (actual model weights, CPU FP32)

The [extension bridge](bridge/extension_bridge.py) implements main channel and warp-mask handling, LA/reference projections, exact channel-outermost patchify, source CameraNet pixel-unshuffle/conv/groupnorm/temporal means/projection/scale, per-example auxiliary RoPE, token concatenation and main-only output layout. Eight synthetic CPU unit tests passed.

The [actual weight parity script](bridge/actual_parity_probe.py) re-read the exact full checkpoint and compared PyTorch reference mathematics against JAX CPU with the 17 actual learned extension tensors promoted from BF16 to FP32; no zero/substitute weights. All 17 layout roundtrips exactly preserved the values. It used small synthetic input tensors, including explicit nonzero raymaps, not real posed sample video.

| Actual trained operation | Max absolute difference | Status |
|---|---:|---|
| Main patch projection, GT-mask/warp-mask | 3.5763e-7 | PASS |
| Lookahead projection | 2.3842e-7 | PASS |
| Reference projection | 2.9802e-7 | PASS |
| CameraNet entire encoder and output projection | 8.1491e-10 | PASS |

[Actual parity JSON](bridge/actual_extension_parity.json), SHA-256 `83e18d0e5a599178f51fff4c7d643838a729c68d4941a1c9a60dfcf4d436c705`. This is operator-level FP32 parity, not proof of BF16 TPU tolerance, pose-raymap parity, scientific video quality or complete system behavior.

## Genuine first-block arithmetic parity, actual checkpoint

The [block0 script](bridge/block0_parity.py) executed all 20 actual trained block0 tensors in two independent CPU FP32 math paths, with 2 batch items, 26 temporal slots and a deliberately tiny 1×2 spatial grid. It used synthetic timestep/AdaLN embeddings and cross context; it is not a complete full-resolution scheduler step. The three actual BF16 RoPE buffers exactly matched the upstream formulas after BF16 rounding. Per-batch auxiliary angle values, including distinct LA/ref times, matched exactly.

| Numerical comparison | Maximum absolute difference | Status |
|---|---:|---|
| Actual-buffer auxiliary RoPE | 0.0 | PASS |
| Self attention | 6.5565e-7 | PASS |
| Cross attention | 1.5646e-7 | PASS |
| MLP | 1.6689e-6 | PASS |
| Full first block output | 5.2452e-6 | PASS |

[Original measured JSON](bridge/block0_parity.json), SHA-256 `0e8e7736345d7014d1f333792f7f362f0e228188e2bd9a89fe54dfc4a3403e0f`. Across the two actual trained-weight CPU gates, **9/9 operator/block comparisons pass**. These aren't real native 91,520-token attention timing, BF16 TPU parity, real video inference or whole-model Flax validation. Both checkpoint and test outputs recovered before stopping the CPU session.

## Remaining tasks before true video generation

1. Unlock Kaggle TPU access through the provider's legitimate identity verification/support. Preserve the existing GPU quota; no paid hardware or batch job.
2. Integrate these explicit weights/ops into the actual vidax Flax runtime, maintain main FPS-dependent RoPE and exact stored BF16 range values, and verify true original pose/raymap, reference/LA timings, attention, timestep embedding, scheduler and final projection. Stock vidax's SP mode expects frame divisibility and replicated weights; combined CFG2×TP2×SP2 requires actual sharding/routing validation, not an assumed speedup.
3. Real-shape full first paired scheduler-step with the same original conditioning/seed and guardrails; then attempt native 1280×704, 149 final frames, 70 paired denoising steps. Actual full step and video remain unverified.
4. T4 fallback: instrument real attention kernel dispatch/tensor utilization; WorldCache is a separately labeled approximate quality benchmark, not a lossless replacement.

No new Seoul video was generated in this run; original 10 cases remain pending.
