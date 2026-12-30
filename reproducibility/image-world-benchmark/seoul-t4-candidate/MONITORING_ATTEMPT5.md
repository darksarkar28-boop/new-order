# Attempt 5 — actual DiT parity passed; Kaggle live connection lost

30 Dec 2026, interactive dual-T4, original SWM01. Started at the user's immediate request (15:50 IST). Actual GPU gates:
- Native Wan encode/decode parity max diff 0.0/0.0.
- Warp parity both (5,3,32,48) and native-size (2,3,704,1280), image/mask max diff 0.0/0.0.
- Original rotary reference: sbhd and bshd FP16 and FP32 all max diff 0.0.
- Original GPT2FeedForward token-chunk parity max diff 0.001953125 within declared FP16 tolerance; parameter device roundtrip and repeat output passed.
- 225 model files, 102 authorized guardrail files; strict 592 DiT tensors, exact native Reason1 cache hits, 28 blocks staged on host.

The Kaggle Interactive Session remained listed Running, but after the browser reconnected its draft showed "Session is starting..." and the last visible current log was the exact embeddings cache, around 10:27 UTC. No subsequent warp or completed denoise marker was recoverable. Reopening once and using the existing active-event editor link did not restore metrics/live logs. Stopped the existing session from Active Events to avoid blindly consuming remaining GPU quota. Draft off verified; no completed output claimed. 91/101 verified unchanged. This was an observation/connection failure, not a verified new model failure.

## Observable retry
Same parity-gated fifth math and original inputs/parameters, adding only progress prints after block 1 and every seventh DiT block. A persistent monitor tees genuine subprocess stdout/stderr to a unique timestamped log under /kaggle/working/seoul_t4_guarded/telemetry and independently records process state and actual nvidia-smi GPU utilization and memory every 30 seconds to JSONL. Logs are flushed, important markers and heartbeat fsynced. Files contain no credential values intentionally and aren't automatically published. Recover and inspect exact logs if browser reconnect fails, rather than assuming the process is stalled. No duplicate session and no changes to model settings, prompts, safety gates or inference precision. Static exact patches and compilation checked, actual retry pending.

Observed runner SHA256: 59f719a28e524fcc40964e80f2399aa17e49549f5c7ab3f6ae8f4274cc983b2a
Monitor SHA256: e99744008ed0642c2b8c9483391c3684ff2c67ab91dc9f5be6ebe66e0394341d
