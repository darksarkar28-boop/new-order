# Seoul World Model v1 — dual-T4 feasibility audit (30 Dec 2026)

**Status: 0/10 native Seoul outputs verified. No Seoul GPU run started in this check.** The preceding FlashWorld run is still active; no duplicate Kaggle session was launched. This is a source review, not proof that a new compatibility path works.

## Pinned source evidence

- [NAVER official README, pinned a31efb5](https://github.com/naver-ai/seoul-world-model/blob/a31efb591470e5803ef6d6d79fb5f21b2264fea5/README.md): tested on H100; approximately 4.1 GB BF16 SWM checkpoint, 7B Reason1 text encoder and Wan2.1 VAE. Noncommercial checkpoint/sample license plus NVIDIA license.
- [Pinned inference documentation](https://github.com/naver-ai/seoul-world-model/blob/a31efb591470e5803ef6d6d79fb5f21b2264fea5/INFERENCE.md#guardrails): mandatory text and video safety checks and face pixelation on the saved output. Official guardrail checkpoints require authorized Hugging Face access; no route without them.
- [Pinned Qwen2.5-VL implementation](https://github.com/naver-ai/seoul-world-model/blob/a31efb591470e5803ef6d6d79fb5f21b2264fea5/cosmos_predict2/_src/reason1/networks/qwen2_5_vl.py#L68) contains a real FlashAttention 2 availability assertion and a configurable attention implementation. [FlashAttention upstream](https://github.com/Dao-AILab/flash-attention) describes its supported CUDA architectures. T4 is SM75 and does not provide the native BF16 support required by the original runner.
- [Pinned DiT source](https://github.com/naver-ai/seoul-world-model/blob/a31efb591470e5803ef6d6d79fb5f21b2264fea5/cosmos_predict2/_src/predict2/networks/minimal_v4_dit.py) offers a torch attention backend, but RMSNorm and rotary embedding still call Transformer Engine. The official network config uses minimal_a2a.
- [Pinned text encoder](https://github.com/naver-ai/seoul-world-model/blob/a31efb591470e5803ef6d6d79fb5f21b2264fea5/cosmos_predict2/_src/predict2/text_encoders/text_encoder.py) instantiates a meta model then places it on CUDA and loads its checkpoint. Its 7B text encoder plus generator, VAE and activation memory cannot be assumed to fit on one 15GB T4. This is a feasibility inference, not a measured OOM.
- [Official inference script](https://github.com/naver-ai/seoul-world-model/blob/a31efb591470e5803ef6d6d79fb5f21b2264fea5/scripts/inference_ar.py) loads and checks guardrails before model generation and checks the final complete video before export. Guardrail class defaults to CPU offloading; that is a legitimate upstream feature, not a safety bypass.

## Next safe route
1. Prefer a real available H100-class native BF16 environment, with user-authorized access to the exact pinned Cosmos-Guardrail1 weights. No paid resources are authorized.
2. A genuine T4 experiment would first need accurate FP16/FP32 attention and rotary/RMSNorm replacements with strict checkpoint matching and real numerical/kernel tests, staged exact text embeddings / VAE / denoiser placement, and measured RAM/VRAM/disk gates for the original 77-frame chunks at 704×1280. Do not assert flash attention availability, bypass guardrails, alter the exact input cases, skip face pixelation, or run an unsupported shim merely to obtain an output. The current review does not establish a runnable T4 path.
3. Before any actual model run, verify guardrail access, device compatibility, and resources. First guarded smoke case SWM01 only, with the original 2 chunks, seed 42, 35 steps, guidance 7, 10 fps. Retain only guarded output; visually review before publishing. Only then continue SWM02–SWM10.

The exact 10 cases remain in the [original notebook](../../../../reproducibility/image-world-benchmark/Consolidated_101_Kaggle.ipynb). No raw reference street images or unguarded visualization are published.
