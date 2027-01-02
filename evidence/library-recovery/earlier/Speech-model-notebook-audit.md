# 10-model speech benchmark — audit and verification

Updated 27 December 2026 (IST). The original three non-credential attachments were reviewed: the diagnostic report, notebook instructions, and master Colab notebook. The token file is not part of this deliverable and no token is embedded. Local Colab outputs only: no Google Drive mount.

## Verification
- Original notebook JSON contains 14 cells (13 executable cells) and 12 embedded Python runner/helper scripts; all compile. Syntax validity alone does not establish real inference.
- Revised notebook contains 15 cells, including local-result export. All 14 code cells and the embedded runner scripts compile; nbformat schema validation passed.
- 13 CPU helper unit tests passed: existing genuine native WAV, empty/silent/NaN/invalid sample rate, invalid metadata/duration/corrupt WAV, refusal to stitch incomplete conversation, preserved partial run, six-turn resume and atomic metadata.
- Seven EdgeIn synthetic event validation tests passed (separate from model execution); the previous EdgeIn and Rush archives were checked for valid non-silent PCM. No model accuracy is inferred from these harness tests.
- Reconnected the Tesla T4 GPU (14.56 GiB, no native BF16). Started a fresh Qwen native six-turn retest with the larger talker budget, same clean English caller, strict checkpoint validation and raw waveform checks. The complete runtime results are not yet established in this report.

## Model-by-model correction / limitation
| Model | Important correction | Evidence / remaining limitation |
|---|---|---|
| Qwen2.5-Omni-3B | Pinned checkpoint, explicit audio speaker loading, talker max 2048, guarded prompt slicing and native output | Previous native results truncated at 10.24 s; fresh run started, not yet verified. |
| Mini-Omni2 | Streaming tuples and native save path; validate SNAC codes rather than silently clamping; correct dependencies | Static compiled; GPU and 2-minute conversation pending. Independent prompts are not a stateful memory test. |
| EdgeIn-Omni-2B | Real event schema (`pcm`, `rate`, terminal text), pinned revisions, reject silent or malformed audio | Prior native CPU fixture/archives verified; T4 runner not verified. |
| Rush-2B | Report missing frontend/checkpoint API mismatch rather than returning successful status | Earlier M1 v0.3 staged speech works; publisher's v1.9 is not proven runnable. |
| MiniCPM-o-4.5 AWQ | Pin compatible decoder package, preflight actual CosyVoice2 import before weights, correct native chat args | GPU speech not yet produced; import/pin candidate needs runtime confirmation. |
| Haru-4B | Strict known checkpoint mapping, proper initialization/card/start/step, no weight-reset fallback, finite frame checks and GPU precision preflight | Earlier actual HF hosted short female reply; long call and T4 BF16 emulation unverified. |
| LFM2-Audio-1.5B | Use native Mimi decoder and append interleaved native chat state | Prior six genuine turns ran on T4; revised runner not yet rerun. |
| LFM2.5-Audio-1.5B | Correct processor/device/dtype and preserve native token history | Prior six genuine turns ran on T4; revised runner not yet rerun. |
| LFM3-Audio-2B | Actual multimodal class and native codec, output lengths and fail-closed decode | Prior six genuine turns ran on T4; revised runner not yet rerun. US/UK gender prompts are probes, not verified voice controls. |
| LIVoice-Simul-4B | Correct official pinned offline CLI, language pair and ODE steps, non-silent WAV/result checks, narrowly scoped HF secret | Previous verified CPU EN→ZH smoke; official BF16 GPU path not native on T4. No verified 2-min translation yet. |
| LIVoice-Simul-0.6B | Keep translation-only EN↔ZH | Separate public checkpoint not found at the last check; technical report is not a weight release. |

## Reporting rules
A process exit or a WAV file alone is not a successful inference. Require native non-silent finite output, genuine checkpoint/model identity, actual duration and independent transcript evaluation; distinguish failed, partial, source-validated and fully executed tests. Do not claim naturalness from pitch statistics alone. The 120-second comparison may use pitch-preserving tempo only when real complete audio is close to the target. Preserve raw output. Google Drive was explicitly skipped; download completed results from the runtime promptly using the official export UI, before disconnect. If delivery fails, say so.

## Official references checked
- Mini-Omni2 source: https://github.com/gpt-omni/mini-omni2/blob/main/inference.py
- MiniCPM publisher compatibility update: https://huggingface.co/openbmb/MiniCPM-o-4_5/commit/d59117d19ddb8a28a62f1b5f4e3b34ac48d510a4
- Rush source: https://github.com/Shiyao-Huang/rush
- Haru source: https://github.com/higurashi-ai/Haru/blob/91b2450779f1afdf1a877d7e3ff08c519ab50995/haru/haru/session.py
- LIVoice official CLI: https://github.com/Tencent/LIVoice-Simul/blob/3744e42bc8dee275a18905ac76632b5a3c290d4e/inference/infer_common.py
- LIVoice technical report: https://huggingface.co/papers/2612.26159
