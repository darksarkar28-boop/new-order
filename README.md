# Audio model benchmark archive — December 2026

Consolidated reproducible results from the December 26–29 speech, translation and original multilingual music tests. This repository contains listening samples, the measured results, native model transcripts where available, known failures, and the reproducibility code (not model weights).

## Verdict
| Category | Winner / recommendation | Evidence and caveat |
|---|---|---|
| Music — overall practical starting point | **ACE-Step 1.5 Turbo Q8** | 7/7 original 30 s samples; fastest measured model, covers all four requested languages. This is a speed/coverage recommendation, not a blind listening-quality winner. |
| Music — expanded quality candidate | **ACE-Step 1.5 XL** | Hindi, Bengali and Tamil all succeeded; slower than Turbo; needs blind listening comparison. |
| Music — longer native generation | **YuE2-3B** | 118.60 s English and 58.48 s Mandarin; limited language coverage; noncommercial checkpoint license. |
| English speech, matched GPU conversation speed | **EdgeIn-Omni-2B** | 6/6 responses, 82.88 s native in 79.57 s inference. Fixed voice; user preferred Rush male voice. |
| Male conversational voice | **Rush M1 Ryan** | User preferred native Ryan; tested compatibility checkpoint, **not** verified newer official Rush v1.9. |
| Sustained English native dialogue | **Haru-4B (repaired)** | 25/25 accepted replies, 124.8 s native audio; 120.006 s listening file; mean first audible 3.32 s. Different topic from the matched six-question tests; no independent ASR for latest run. |
| Local CPU speed | **LFM2.5-Audio-1.5B Q4** | 103.72 s speech in 83.22 s compute; LFM2 had cleaner ASR in matched test. |
| Speech translation speed | **SeamlessM4T-v2-Large** | 6/6 Mandarin→English, 17.51 s generation on T4. |
| Speech translation completeness | **LIVoice-Simul-4B** | Highest measured lexical F1 (0.749), but material faucet ON/OFF reversal and slow CPU backend. |

## Contents

- [Full master report and unfinished work](reports/MASTER_BENCHMARK_REPORT.md)
- [Music per-sample metrics (CSV)](reports/music-results.csv) and [JSON](reports/music-per-sample.json)
- [Native audio samples](audio/): music, speech, translation, pipeline baselines.
- [Matched translation transcripts](reports/Translation_3_Model_Transcript_Comparison.csv).
- [Final Haru 25-turn metrics](reports/Haru-4B-25turn.json) and [2-minute speech](audio/speech/Haru-4B-native-120s.mp3).
- [Reproducibility code](reproducibility/) and [historical task status](reports/PROJECT_HISTORY.md).
- [Audio integrity and duration inventory](reports/audio-inventory.csv).

Repository audio files are compressed MP3 listening copies of the real generated WAVs, not regenerated content. Source WAV checksums and durations are preserved in the original inventory and native per-sample metrics; the original lossless WAVs were saved in the owner’s chat Library.

All music was generated from newly written lyrics and original prompts. No existing songs, artist imitation or recordings were used. Native speech tests use synthetic spoken inputs/references; listening mixes may contain both the synthetic caller and genuine native answers. The latest Haru sample is native model output only. No claim of perfect naturalness, pronunciation or production readiness is made.

Model outputs and benchmarking code are provided for evaluation. Review the upstream checkpoint licenses before any third-party commercial use or redistribution. No model weights, credentials, account secrets or personal recordings are included.


## Updated independent quality audit (29 Dec 2026)

[Full quality report and data](reports/quality-audit/README.md): 16/16 original recordings scored with both AudioBox and SongEval, 16/16 full-mix and stem Whisper ASR, 7/7 Indic MMS, and 25/25 Haru native turn independent ASR. **ACE-Step XL wins the matched Hindi/Bengali/Tamil automated enjoyment and musicality comparison**; Turbo remains the speed winner. Haru full-recording ASR disagreement was 2.24% WER against its own emitted text. No human blind listening responses yet; automated scores are not MOS. The earlier unscored-quality caveat is superseded in part by this dated audit.
