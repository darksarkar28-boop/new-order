# Wan2.1 VAE: actual native-checkpoint window parity

30 Dec 2026, ~13:24 IST. Kaggle CPU interactive session, no GPU accelerator. The actual original staged embedding cache survived the GPU session reset (SHA-256 `1127adee4b05572fd16f672492e05b0c18d21cda370a5b10eef5858165576f46` verified). Actual source pinned `a31efb591470e5803ef6d6d79fb5f21b2264fea5`, Wan tokenizer file SHA-256 `885aaa3250f60f026b279f099dc08b2548d904604b839c57000c6c65a8d165bb`. Exact upstream Wan2.1 checkpoint `37ec512624d61f7aa208f7ea8140a131f93afc9a` fetched (508 MB) and strictly loaded into its original extracted native classes with **194/194 tensors**, no missing/unexpected. Same deterministic FP32 input with shape 1×3×33×32×48, seed 42; no changes to weights.

| Internal temporal window | Output latent shape | elapsed seconds |
|---|---|---:|
| 16 | 1×16×9×4×6 | 6.32245 |
| 4 | 1×16×9×4×6 | 3.70520 |

Maximum absolute difference **0.00000369549**, mean absolute difference **0.000000549227**. All latents finite, numerical close test rtol=0.001, atol=0.001 PASSED. Logged `REAL_WAN_TEMPORAL_WINDOW_PARITY_OK`. This is genuine native FP32 VAE numerical evidence for temporal microbatching, not end-to-end video evidence. Tested reduced-resolution synthetic input only to validate mathematical parity, never counted as benchmark output. The scheduled GPU retry runs the original 1280×704 SWM01 with window 4, complete native frame count, 35-step schedule and all official safeguards unchanged. Candidate runner pinned to commit `9eba3d2bb551fd0dd0a1a6d55b7d8ec98cad7137`; [code](run_smoke_vae4.py). The CPU session was stopped and UI confirmed OFF. Next check 13:49 IST. Total verified still 91/101, Seoul 0/10.