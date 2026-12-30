# Attempt 3 — exact VAE host cache succeeded; new GPU warp bottleneck

**Observed 30 December 2026, interactive Kaggle T4 ×2 (SWM01).** Host-cache native Wan checkpoint test passed with identical FP32 encode and decode outputs (both max abs diff 0.0; latent [1,16,5,4,6], decoded [1,3,17,32,48]). Exact model 225/225 files, licensed guardrail snapshot 102/102, 592 strict DiT weights/buffers, and both native cached Reason1 prompt embeddings verified.

The full run passed the former VAE encoder failure point but failed at 09:19:16 UTC in `_gpu_warp_from_ingredients → forward_warp → compute_transformed_points → torch.matmul(trans_4d, world_points_homo)` on GPU0: additional 1.04 GiB requested, 848.81 MiB free, 14.56 GiB total, 13.08 GiB allocated, 77.18 MiB reserved unused. Draft GPU session stopped and verified off. No denoising/video completed. 91/101 benchmark cases remain verified, Seoul 0/10.

## Next candidate (not yet executed)
The pinned upstream code's actual warp group default is 154 frames. A naive reduction of this group size changes the shared log-depth maximum in original bilinear splatting, potentially changing rendered content. Instead:
- Preserve the exact original group-wide normalization using a two-pass GPU microbatch: first compute maximum projected log depth across the original group, then pass that same scalar to the unchanged original bilinear splatting algorithm in one-frame GPU chunks.
- Keep only warp-specific full source tensors on host; transfer each frame on demand. Store rendered frames and masks on host, preserve native GPU FP32 spatial mask pooling and causal VAE behavior; send the resulting latent back to the original DiT device.
- Also preserve the original 32-frame normalization groups in the diagnostic visualization path. No change to model weights, input dataset, prompts, original resolution, frames, seed, sampling steps, guidance, or official guardrails.
- Fail closed unless actual pinned warp function numerical parity passes on GPU0, including varied-depth small input and two native-size 1280×704 frames. Require finite comparable outputs (rtol=atol=0.001) and identical validity masks.
- Existing host-cache actual native VAE GPU parity remains mandatory. No inference output is claimed from parity.

AST and exact replacement/compilation checks passed locally. No GPU parity or output from this new warp candidate yet.

Runner SHA256: e7cf20c6245691e4648fb57c9c0d5f74e392e47007f146d43c35de3dcce0913a
Helper SHA256: 5f9fa4d918260f9d45ff335d0756b3cd3d66f1b5cc5975524aeef6a5fbcdb092
