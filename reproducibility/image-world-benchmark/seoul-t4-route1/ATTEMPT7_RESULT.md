# Seoul Route 1 — attempt 7 result (30 December 2026)

**Status: first real paired CFG scheduler step unverified; no Seoul video generated.** Overall benchmark remains **91/101**, Seoul **0/10**. This is a bounded actual-checkpoint diagnostic, separate from the successful synthetic native-shape kernel test.

## Exact configuration

- Kaggle interactive T4 ×2, Files only persistence, original SWM01 1280×704, 149 frames, original trajectory, seed 42, CFG 7, 35 steps/chunk ×2. The diagnostic intentionally stops after the first scheduler step. No batch, weight substitution, frame/step reduction or guardrail bypass.
- [Runner at exact commit 3ad76f0](https://github.com/darksarkar28-boop/new-order/blob/3ad76f0b48d687f6e16fd633045e77f558effafa/reproducibility/image-world-benchmark/seoul-t4-route1/run_dual_cfg_probe.py), SHA-256 `bd04424cbfddb8dfa4e3c2470945abce72a01c2667fb48277ef269ea26eccaf9`.
- [Kernel-only precursor](README.md): 91,520 tokens ×16 heads ×128, strict efficient FP16 attention, 6.11155 / 5.80652 s serial; simultaneous wall 5.62243 s, 6.10862 GiB allocated on each GPU (includes dummy checkpoint reservation); sampled serial/concurrent parity exact. Not actual trained model parity or full-step timing.

## Recovered actual GPU milestones

| Check | Actual result |
|---|---|
| Authorized Cosmos Guardrail1 access | Passed |
| Both T4 FP16 efficient SDPA checks | Passed; max absolute errors 0.00048828125 and 0.000244140625 |
| Real Wan VAE host cache and warp parity preflights | Exact 0.0; warp full-size two-frame preflight 704×1280 passed |
| RoPE reference parity | FP16/FP32 both layouts, max absolute 0.0 |
| MLP/weight staging parity | Max absolute 0.001953125 |
| Resident and dual CFG source patches | Static checks passed (not CUDA forward validation) |
| Reason1 cache | Native cache validated; both prompt cache hits |
| Strict learned DiT checkpoint | 592 learned state entries, 113 empty metadata entries verified; initial 28 block host staging ready |
| Full actual SWM01 warp | No completion marker in recovered log |
| Actual resident copies, paired forward/scheduler step | No resident or paired timing/step completion marker; FIRST_STEP_VERIFIED False |
| CUDA OOM/traceback | No such diagnostic in this attempt's recovered log |

The last two log lines were exact Reason1 cache hits. Therefore the run progressed to full original checkpoint load and conditioning setup, but **did not prove resident DiT execution**. It does not establish whether actual full-model residency would fit, how fast the actual paired step would be, or its output parity.

## Session and log recovery

Interactive editor disconnected (stale visible heartbeat at 45s; Active Events showed Running while both editors showed Starting). Reconnect/reload did not restore live output. GPU stop requested around 21:29 IST to protect quota, and the event subsequently cleared (0 Active Events verified before starting CPU recovery). Accelerator switched to None; recovery used CPU only, recovered and downloaded exact log, then CPU stop requested. No subsequent GPU attempt launched. Final cleanup confirmed CPU event Cancelled, Draft Session Off, Accelerator None, and 0 Active Events. Both GPU and CPU sessions are stopped.

- Recovered source log: 39,728 bytes, 430 splitlines (365 newline characters), SHA-256 `3b13a20304b582f7e2464c9ca6e798d94f1260cc7017a3e83aafcf959f281771`. Independently downloaded bytes match CPU's reported SHA exactly.
- [Filtered relevant milestones (23 original lines)](attempt7_milestones.txt), SHA-256 `63371d0ef18d2a24dc30f19e01993ca11bfd593f6ac3439caa81af38fe430899`. No unrelated raw setup output or secret values published.
- CPU read confirmed `FIRST_STEP_VERIFIED False`, `NO_GPU_INFERENCE`.

**Practical conclusion:** dual-T4 concurrency is real at the tested attention shape. The measured 5.62s simultaneous self-attention layer implies ~3h04m for 28 layers ×70 steps at that shape if timing persists, before other operations. This is not a measured end-to-end video duration; it does not support a 10–25 minute projection. Remaining requirement: stable interactive or other authorized accelerator runtime, genuine checked actual resident CFG step and model parity, then original full 70-step guarded generation. No unchanged retry is scheduled.
