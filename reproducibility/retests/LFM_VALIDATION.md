# Corrective native LFM matched retest

The official checkpoints are the full original BF16 weights, verified by the model commit revision and all model/codec SHA-256 digests. For Kaggle Tesla T4 (SM75) default is CUDA **FP32**, an exact promotion of the stored BF16 values, rather than claiming native BF16 or substituting a quantized model. A runtime SDPA/GQA precision preflight and GPU-resident parameter checks are required. Output quality, throughput and memory are **not yet measured** by these scripts. No gender selection, post-processed voice, or separate TTS substitution is used.

## Launch

In an Internet-enabled Kaggle interactive T4 x2 notebook, download the two published scripts from their actual public commit into a staging folder, then:

```bash
python /kaggle/temp/lfm/kaggle_lfm_retest.py --worker /kaggle/temp/lfm/lfm_native_worker.py --models lfm2 lfm25 lfm3 --precision fp32
```

Can also run one model at a time via `--models lfm2` etc. Every process is separate, with its isolated dependency environment and a checkpoint archive after each completed turn. GPU defaults to index 0; `--gpu 1` selects the second T4 if genuinely available. No implicit fallback, no silent substitution, no paid service.

Inputs: [pinned original benchmark](https://github.com/darksarkar28-boop/new-order/tree/4d4324a9c876bf820fbc84b1795a9bd0a3547b94/evidence/matched-heart-and-mandarin). Only the original six female Heart WAVs enter conversation turns, via the supported native audio processor. The teacher transcript is evidence only and not fed as user text. The natural student answer is the default model-native voice, not gender-conditioned by an unsupported voice parameter. This is an offline stateful multi-turn response benchmark, not simultaneous full duplex.

## Primary sources confirmed

- [LFM2-Audio-1.5B pinned official card](https://huggingface.co/LiquidAI/LFM2-Audio-1.5B/blob/c798aad30dc3cd72e72970beab51326b8443bd94/README.md)
- [LFM2.5-Audio-1.5B pinned official card](https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B/blob/95d7e5a0ca706151aa7b7989275a902007a04cbe/README.md)
- [Publisher liquid-audio 1.3.0](https://pypi.org/project/liquid-audio/1.3.0/) wheel SHA256 ffa7c2dec3fd908b7ed322c2a68d7efd1ee2d28e7c6f0de0cae0f94bac1820e7. Source explicitly supports `dtype` for both `LFM2AudioModel.from_pretrained` and `ChatState`, FP32 preprocessor, `LFM2AudioProcessor.from_pretrained(...device="cuda")`, `generate_interleaved`, `append` and native Mimi/2.5 detokenizer. The 4.57.6 Transformers source includes `set_attn_implementation` and LFM2 cache/generation API.
- [LFM3-Audio-2B pinned official card](https://huggingface.co/LiquidAI/LFM3-Audio-2B/blob/58b8831d765fdb2e68e67595b0ff638616c7f8ce/README.md)
- [LFM3 model implementation](https://huggingface.co/LiquidAI/LFM3-Audio-2B/blob/58b8831d765fdb2e68e67595b0ff638616c7f8ce/modeling_lfm3_audio.py) documents `return_audio_eos=True` allowing exact generated speech token frames and placeholders to be fed back as a prompt; those EOS frames must be removed before native codec decode. This script creates all user audio features from the official processor on their unchanged WAV paths and inserts exact model-produced IDs plus codeframes in each preceding assistant turn, never ASR text or reencoded model output. LFM3 provider's documented mixed-start and audio sampling parameters used. Transformers v5.20.2 includes the official named auto class.
- All six recovered fixture source SHA-256 entries matched the existing benchmark. Static checks: both scripts compile; original fixture ZIP extraction/checksum verification executed successfully; PyPI version and upstream source checks passed. No model weights downloaded on the local computer, no GPU inference attempted here.

The model archives include original inputs, raw native float WAV, generated text, actual tokens, durations, model-code (not audible) timing, waveform-complete timing, CUDA peak memory, per-turn status and error details. A partial/truncated turn is kept rather than falsely claimed complete or continued as a clean conversation. Independent ASR and listening should be performed on native output as a separate evaluation.
