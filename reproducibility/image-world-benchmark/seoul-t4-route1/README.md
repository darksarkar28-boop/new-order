# Seoul: user-proposed resident FP16 dual-T4 route — measured kernel probe

**Latest attempt 8 (31 Dec IST):** [Actual dual-resident checkpoint result](ATTEMPT8_RESULT.md). Both real copies and one original paired CFG step passed in **470.30 s**; 70-step projection ≈9h09m plus overhead, no full video. The historical synthetic-only results below precede that real test.

30 Dec 2026, Kaggle interactive T4 x2, initial quota reported 4 hours remaining (25h19m/30h displayed). Original benchmark still 91/101; Seoul 0/10. The actual prior attempt used strict EFFICIENT_ATTENTION already, not MATH fallback (see [patch](../seoul-t4-candidate/patch_staged_generation.py)). It staged all 28 learned blocks through CPU per forward (see [source](../seoul-t4-candidate/dit_memory_observed.py)). Both GPUs passed FP16 kernel parity earlier; real full warp and one paired CFG scheduler step in 527.82s were verified. The new test isolates the proposed kernel/parallelism improvement before spending remaining quota on model inference.

## Actual measured result

Synthetic Q/K/V of native-shape estimate `[1,16,91520,128]`, BSHD underlying storage/stride, FP16, no math fallback, 4,119,827,119-byte dummy resident allocation per GPU to simulate checkpoint footprint, **not model weights**. No full model or video generated in this kernel diagnostic. Random seeds fixed. All actual attention outputs finite, sampled output parity serial vs parallel per GPU exactly 0.0.

| Test | Seconds | Peak allocated GiB |
|---|---:|---:|
| GPU0 sequential | 6.11155 | 6.10862 |
| GPU1 sequential | 5.80652 | 6.10862 |
| GPU0 parallel | 5.51574 | 6.10862 |
| GPU1 parallel | 5.61016 | 6.10862 |
| Concurrent total wall | 5.62243 | — |

Both GPUs can concurrently execute the strict FP16 attention kernel with the simulated footprint. Full DiT residency (actual parameters, normalization, activations, MLP, VAE and camera conditioning) remains a separate real test. The sampled parity is **not proof of full-model bit equivalence**. The shape is based on 20 main + 1 lookahead + 5 reference frames × 44 × 80 latent patch grid; actual model shapes will be printed during the profiling run.

At 5.62243s per simultaneous self-attention layer, 28 × 70 ≈ 11,020s or ~3h04m of **self-attention alone** for a video if those timings persist. Cross attention, projections, MLP, warp, VAE, guardrails and startup are additional. Therefore the proposed 8–25 minutes is not supported by the observed timing. The theoretical NVIDIA T4 65 FP16 TFLOPS does not guarantee actual kernel throughput. [NVIDIA specs](https://www.nvidia.com/en-us/data-center/tesla-t4/), [PyTorch strict SDPA](https://docs.pytorch.org/docs/stable/generated/torch.nn.attention.sdpa_kernel.html).

## Next one-step real checkpoint gate

- [Exact executed synthetic probe](native_shape_probe.py), [recorded results](probe_results.json).
- [Single-GPU resident real DiT candidate](run_resident_probe.py), [patch](resident_patch.py).
- [Dual independent resident CFG candidate](run_dual_cfg_probe.py), [dual patch](dual_cfg_patch.py). Original exact pinned source/checkpoint, original SWM01, exact 35 steps/chunk ×2, seed, resolution and guardrails preserved. Both branches maintain separate actual net instances to avoid mutating a shared model; condition and outputs transfer explicitly; strict SDPA context wraps both workers; FP32 VAE parks on host only after conditions are prepared. The diagnostic explicitly stops after the **first** completed original paired scheduler step (no final video). Full run needs lifecycle restoration of VAE/second chunk, complete end-to-end parity and approved runtime budget. Do not treat source validation as CUDA verification.
- All candidate Python sources compile; the patches applied cleanly to an independent pinned source tree after the exact attempt-6 source patches. No actual resident full checkpoint forward or new video yet.

Use a fresh root for any actual diagnostic (not earlier attempt source) and a bounded subprocess (e.g. 25 min timeout), preserve log, report true OOM/backend error or real paired step. Do not auto-retry unchanged failures; never claim a full 70-step video from the probe.
