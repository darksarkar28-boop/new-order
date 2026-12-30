# Seoul dual-T4 kernel profiling gate — 31 Dec 2026 (IST)
Status: **PASS for native-shape synthetic FP16 kernel dispatch; no Seoul video generated.**

## Exact input and method
Interactive Kaggle GPU T4 ×2 only, single cell, no batch. Prior events: 0. Script [t4_kernel_profile.py](./t4_kernel_profile.py), source commit b68258d5c872903a10d177a9a868fe9d4a900c6a and SHA-256 51e8284da3183a162dd197524571e6f11f026a7be6af395dc424abffb3887645 verified before execution. Each GPU reserved 4,119,827,119 bytes to model the DiT checkpoint's storage and used seed 42 synthetic Q/K/V of shape [1,16,91520,128], stride [187432960,128,2048,1], FP16. Strict PyTorch SDPA EFFICIENT_ATTENTION with MATH disabled, finite output required on all calls. No loaded actual DiT, no guardrail run, prompt, scheduler, or video in this synthetic test.

## Measured outputs
| Mode | GPU 0 | GPU 1 |
|---|---:|---:|
| Serial | 5.289179 s | 5.479864 s |
| Profiled | 6.249981 s | 8.894599 s |
| Concurrent | 5.867874 s | 5.973349 s |

Concurrent wall time **5.985326 s**, 1.799× speedup vs sum of serial timings. Both GPUs profiled **fmha_cutlassF_f16_aligned_32x128_rf_sm75** (CUTLASS FP16 Turing). All six timed calls passed finite output checks; both warmups also passed. Kernel names prove fused dispatch, not hardware instruction counts or actual Seoul speed. GPU memory 6,395 MiB at final snapshot; 100% GPU utilization observed during serial phases. 60.23 s wrapper duration, exit 0, no timeout. The actual passed source and output files are linked below.

## Why this is important
This refutes the premise that the observed slow video denoiser was necessarily silently using math SDPA. Historical actual full-resolution model attempt 8 had strict FP16 efficient attention and dual resident DiT, but measured 470.30 s for one paired step, vs 527.82 s previously. Actual self-attention across the 56 branch/block calls had median 12.055 s (6.078–22.784 s). Cross-attention, projections, MLPs and transfers add further cost. Even if all 28 sequential self-attention stages in both CFG branches ran in parallel at the present synthetic pair time, that component alone would illustratively take ~167.6 s per paired step, or ~3.26 hours for 70 paired steps. This is a projection, not a measured lower bound or end-to-end estimate. The proposed 8–25s total step budget is inconsistent with these measured per-layer timings absent substantial further algorithmic or hardware improvement.

## Next options
- Exact route: TPU port has passed 9/9 actual-weight small CPU operator/block parity gates; actual TPU allocation was refused by Kaggle's Persona identity verification. Need authorized TPU access, complete real Flax tree/scheduler and full-resolution parity. See [TPU gate](./TPU_GATE_RESULT.md).
- WorldCache could reduce repeated denoising computations, but is approximate and has not been validated with Seoul's camera/reprojection/conditioning path. A separate quality-validated experiment (not labeled original 70 exact steps) is warranted only with appropriate GPU time. Do not repeat an unchanged full T4 run.
- Other newer accelerated hardware could improve the exact route; no paid compute launched. Original 10 Seoul video cases remain 0/10.

## Raw evidence
- [profile_result.json](./t4-profile-actual/profile_result.json) SHA-256 4aeff5caa9b30603a94c59d74643e061fcdf406589f97f78905fc3db71147ed2
- [profile.log](./t4-profile-actual/profile.log) SHA-256 1d19442ede5cfbec403853385a7f0b9be14dc4dfafbbfa56d465fe31560aa29a
- [heartbeat.jsonl](./t4-profile-actual/heartbeat.jsonl) SHA-256 7183f25ae1ff04d4d215a5cda99d5032dc465eb9101ec50cb6fac943f516ff77
- [status.json](./t4-profile-actual/status.json) SHA-256 16a24305bffbc9c41554d64407d750fe835747f0a277f4ac31b134d4c9bd071a

Downloaded every artifact before stopping the GPU. Kaggle editor confirmed off and server event cancelling on the first check. No other sessions launched.
