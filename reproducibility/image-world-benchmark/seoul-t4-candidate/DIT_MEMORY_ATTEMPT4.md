# Attempt 4 — full native warp completed; DiT memory barrier

Interactive Kaggle dual T4, 30 Dec 2026, SWM01. Actual pinned checkpoint: 225/225 model files, 102/102 licensed guardrail files, strict 592 tensors, both native text embedding cache hits. Native Wan VAE parity remained identical. Both actual warp parity inputs (5×3×32×48; 2×3×704×1280) had 0.0 max absolute image/mask difference. The original first chunk (77 frames, output [1,3,77,704,1280], range [-1,1]) warped successfully using original 154 group normalization. The model reached actual first DiT attention, not just a preflight.

At 10:01:53 UTC, first denoising operation failed in `minimal_v4_dit.py compute_qkv → turing_primitives.py apply_rotary_pos_emb` FP32 multiply. GPU0 requested 716 MiB, free 380.81 MiB, capacity 14.56 GiB, 13.34 GiB allocated and 251.62 MiB reserved unused. Session stopped and verified off. No completed denoising step or guarded video. Verified benchmark remains 91/101.

## Fifth compatibility candidate (not yet executed)
- Exact FP32 RoPE computation per 512 tokens, writes only into original unique Q/K inference storage, preserving the original cast. Avoids huge full-sequence FP32 temporary and unnecessary full upcasts. No change to frequencies or learned weights.
- Same original independent linear/GELU/linear MLP per 1024 tokens, preallocating output only. Early release of no-longer-used residual intermediates.
- Keep all 28 original trained DiT blocks on CPU between calls and stage one exact block on GPU0 at a time. No quantization or deletion of weights; disable autocast weight caching within the block to avoid retention. No gradient/training path.
- Mandatory GPU tests: exact rotary against original full FP32 reference, both formats, FP16 and FP32; original GPT2FeedForward parity within FP16 tolerance; exact parameter CPU→GPU roundtrip and repeat output. Prior VAE and warp tests remain mandatory. A parity failure aborts before actual generation.
- Original input, 1280×704, 149 frames, two chunks, 35 steps, guidance 7, seed 42, official text/video guardrails unchanged. Staging incurs data transfers and the dense full attention workload remains expensive on T4. Only proceed with additional benchmark cases after a successful reviewed first video and measured runtime/quota projection.

Static source replacement/assertion, AST and compile tests passed; this candidate has not yet executed on GPU.
Runner SHA256: 64cef07bb06e48ec457dea920dd7a62d828b3558d93bb1d6e4f11c661bcbf54d
Helper SHA256: 8ba35a413068db2a6dede828a36acd4d70e8b269e191f2b9b91bcf06e7551782
