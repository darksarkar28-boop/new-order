# Seoul-only Kaggle TPU diagnostic
[Download the notebook](Seoul_Kaggle_TPU.ipynb).

**This is not an end-to-end TPU port.** NAVER’s CUDA/H100 path has no verified TPU implementation. The notebook runs real TPU JAX Pallas attention on representative shapes, checks sampled FP32 attention parity, optionally runs full-length attention and the genuine pretrained block-0 self-attention projections, records the exact ten original cases, and produces a downloadable evidence ZIP. No generated video is claimed.

1. Download the IPYNB, import to Kaggle, select TPU v5e-8, Internet on.
2. Run All interactively. If existing Kaggle JAX has no TPU/Pallas support, the diagnostic reports a failure and stops expanding the workload.
3. Optional existing HF_Token secret verifies Cosmos Guardrail1 metadata without exposing token. No weights or street references are included in the ZIP.
4. Download `/kaggle/working/seoul_tpu_diagnostics.zip` and stop your session. Send results to continue porting the real native model.

All source cells compiled locally, the ten-case manifest matched the pinned original runner exactly, and the sampled dense FP32 reference passed independent NumPy parity. Real TPU runtime and pretrained diagnostic have **not** been executed by the author. The optional trained-weight probe uses synthetic hidden states, not real model conditioning or a video. No model guardrails are disabled. Full inference needs a verified TPU port of the DiT, VAE, warp, Reason1, scheduler and safety models; see the notebook.

References: [official NAVER model card](https://huggingface.co/naver-ai/seoul-world-model), [JAX Pallas TPU kernel](https://github.com/jax-ml/jax/blob/main/jax/experimental/pallas/ops/tpu/flash_attention.py), [measured T4 runtime](../seoul-t4-candidate/ATTEMPT6_RUNTIME.md), [original 101-case notebook](../Consolidated_101_Kaggle.ipynb).

Notebook SHA-256: `7f575239050084bca2a411f3506f807797a5ece5e472bdd1ee78196937341085`.
