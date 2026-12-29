# Music and Haru audio quality audit — 29 December 2026

## Result
All requested saved recordings were evaluated; no music was regenerated. 16/16 original song SHA-256 hashes checked; Whisper large-v3 full mix and isolated-vocal transcriptions 16/16; Demucs htdemucs vocals 16/16; AudioBox-Aesthetics 17/17 (16 songs plus Haru); MMS 7/7 matched Hindi/Bengali/Tamil stems; SongEval 16/16. Haru's 25 native replies and final 120.006s model-only recording were independently transcribed. Human blind listening votes: **0** (test pack prepared). Scores below are model predictions, not human MOS.

### Recommendations
- **Best predicted quality for the three matched Indian languages: ACE-Step 1.5 XL.** It beats Turbo on AudioBox enjoyment and SongEval five-axis mean for Hindi, Bengali and Tamil, plus matched mean production quality. Tamil XL is the highest SongEval sample (mean 4.205/5, musicality 4.296, naturalness 4.079). One prompt/seed is not a universal or human listening winner.
- **Fastest generation and most tested languages: ACE-Step 1.5 Turbo.** 7/7 songs; 9.22s average per 30s. XL 15.68s; Flash 32.49s.
- **English:** Flash has highest AudioBox CE (8.063), but Turbo higher PQ (8.621), musicality and naturalness. Flash marginally higher SongEval mean (3.914 vs 3.884). No decisive winner. Longer YuE2 English scores high on SongEval, but duration differs and extreme ASR insertion/repetition makes lyric fidelity inconclusive.
- **Lyrics:** Hindi XL is best of the three on both stem Whisper and MMS. Bengali Turbo slightly better than XL on both recognizers despite lower aesthetics. Tamil mixed: stem Whisper favors XL; MMS favors Turbo. Turbo French had zero CER on full mix and vocal stem, one short example.
- **Haru:** 2.24% whole-recording word disagreement, 1.20% CER against its own emitted text, mean 1.48% per-turn WER, zero clipped samples. AudioBox PQ 8.004. This supports intelligibility, not response correctness or natural human voice.

## Matched-language aesthetics (higher is generally better)

| Matched group | AudioBox CE | AudioBox PQ | SongEval mean of 5 | Musicality | Naturalness |
|---|---:|---:|---:|---:|---:|
| Turbo, HI/BN/TA | 7.700 | 8.326 | 3.539 | 3.610 | 3.416 |
| XL, HI/BN/TA | 7.951 | 8.486 | 3.958 | 4.022 | 3.817 |
| Turbo, EN/HI | 7.889 | 8.514 | 3.708 | 3.731 | 3.511 |
| Flash, EN/HI | 7.985 | 8.333 | 3.722 | 3.666 | 3.498 |

AudioBox CE = content enjoyment, CU = content usefulness, PC = production complexity, PQ = production quality. Higher PC is not inherently better. SongEval mean is an unweighted derived summary, not a model-provided global rating.

## All 16 original music recordings

CER = character edit distance divided by the normalized entire supplied lyric character count; lower generally indicates better transcription agreement. Full-reference CER may penalize excerpts that never sing the entire prompt. CER can exceed 100% due to hallucinated/repeated insertions; Flash ES/HI stem and YuE2 EN are notable outliers, not human-verified pronunciation errors. Both recognizers are principally speech ASR, not validated singing ASR. Forced language decoding was used where needed; no independent automatic language-ID claim for PyTorch fallback. WER is omitted for Chinese/Japanese; see JSON/CSV for all axes and exact rates.

| Original WAV | Duration s | CE | PQ | SongEval mean | Musicality | Naturalness | Whisper mix CER | Whisper stem CER | MMS stem CER | True peak dBTP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ace_step_ar.wav | 30.0 | 7.93 | 8.60 | 3.33 | 3.38 | 3.11 | 33.0% | 34.0% | — | +0.01 |
| ace_step_bn.wav | 30.0 | 7.63 | 8.29 | 3.56 | 3.66 | 3.48 | 52.9% | 54.9% | 51.0% | +0.02 |
| ace_step_en.wav | 30.0 | 7.99 | 8.62 | 3.88 | 3.93 | 3.70 | 4.9% | 12.3% | — | +0.02 |
| ace_step_fr.wav | 30.0 | 7.93 | 8.46 | 3.49 | 3.64 | 3.29 | 0.0% | 0.0% | — | +0.00 |
| ace_step_hi.wav | 30.0 | 7.79 | 8.41 | 3.53 | 3.53 | 3.33 | 58.3% | 59.3% | 68.5% | -0.34 |
| ace_step_ko.wav | 30.0 | 7.84 | 8.49 | 3.58 | 3.68 | 3.38 | 69.2% | 69.2% | — | +0.10 |
| ace_step_ta.wav | 30.0 | 7.68 | 8.28 | 3.53 | 3.64 | 3.44 | 46.2% | 50.0% | 43.2% | +0.83 |
| ace_xl_bn.wav | 30.0 | 7.89 | 8.49 | 3.97 | 3.97 | 3.90 | 56.9% | 59.8% | 55.9% | +0.08 |
| ace_xl_hi.wav | 30.0 | 7.99 | 8.58 | 3.70 | 3.80 | 3.47 | 53.7% | 51.9% | 54.6% | +0.01 |
| ace_xl_ta.wav | 30.0 | 7.97 | 8.39 | 4.20 | 4.30 | 4.08 | 48.5% | 43.9% | 52.3% | +0.50 |
| flash_en.wav | 30.0 | 8.06 | 8.43 | 3.91 | 3.89 | 3.66 | 8.6% | 8.6% | — | +0.04 |
| flash_es.wav | 30.0 | 7.50 | 8.31 | 3.67 | 3.66 | 3.47 | 32.8% | 342.2% | — | +0.94 |
| flash_hi.wav | 30.0 | 7.91 | 8.24 | 3.53 | 3.44 | 3.33 | 76.9% | 349.1% | 77.8% | +0.14 |
| flash_ja.wav | 30.0 | 7.82 | 8.57 | 3.92 | 3.98 | 3.77 | 29.1% | 30.9% | — | +0.32 |
| yue2_en.wav | 118.6 | 7.80 | 8.26 | 4.13 | 4.14 | 3.89 | 1382.7% | 416.0% | — | -0.02 |
| yue2_zh.wav | 58.5 | 7.82 | 8.44 | 4.16 | 4.13 | 3.96 | 72.7% | 77.3% | — | +0.03 |

### Loudness and clipping
13/16 songs have positive estimated intersample true peaks; largest Flash Spanish +0.94 dBTP. Turbo Tamil has 528 near-full-scale samples, the largest count (not a human audible-clipping judgment). Loudness range -16.35 to -10.01 LUFS. Original WAVs unchanged. Ten separate 30s matched blind candidates in English/Hindi/Bengali/Tamil use two-pass FFmpeg loudnorm, approximately -14 LUFS and all <= -1 dBTP; randomized IDs. No human votes yet. ABX identifies discrimination; preference and lyric/naturalness ratings are separate. Blind key intentionally not published.

## Haru independent speech audit
- 25/25 turns, mean turn WER 1.4821%. Whole recording WER 2.2409%, CER 1.1995%, normalized reference and recognized characters each 1584. Trigram repetition diagnostic 1.4124%; 21/25 turns normalized exactly match native model text, 4 turn mismatches.
- Examples: “short novels” recognized as “short thommels”, “paperback” as “paper pack”. ASR or pronunciation error; no perfect-articulation claim.
- 120.006s, 24 kHz mono, sample peak 0.950, true peak -0.18 dBTP, -21.01 LUFS, zero clipping; AudioBox CE 6.184, CU 7.436, PC 1.401, PQ 8.004. Cross-domain speech/music scores should not be ranked directly.
- This audit assesses bookshop native-only output. The matched six-turn environmental quiz after repaired Haru references/alternative guidance is future testing, not completed in Session 1.

## Methods
Exact original generated inputs, no protected music or training-dataset recordings fetched.
- [Whisper large-v3](https://huggingface.co/openai/whisper-large-v3), official PyTorch FP16 CUDA; exact upstream fallback worked after CT2 GPU failure. Full-mix and stem results separate.
- [Demucs v4.0.1](https://github.com/facebookresearch/demucs), official htdemucs pretrained, GPU1, no shifts. Newer API missing in pip version; official pretrained.get_model and apply_model worked.
- [AudioBox](https://github.com/facebookresearch/audiobox-aesthetics) source 2618e9d451b456e9328b39495b5e6234678aa550, [checkpoint](https://huggingface.co/facebook/audiobox-aesthetics) revision 9b1dd8e5df9af7216e836a98974fe3b82c56ded6, SHA-verified safetensors, FP32 CUDA; 17/17.
- [MMS](https://huggingface.co/facebook/mms-1b-all) revision 3d33597edbdaaba14a8e858e2c8caa76e3cec0cd, checksum-verified base+hin/ben/tam adapters, FP32 CUDA; 7/7. Diagnostic secondary singing ASR.
- [SongEval](https://github.com/ASLP-lab/SongEval) source 848fb2ff3a2a9d64dcb20d46f07238c28abd7add, official Git checkpoint blob verified; [MuQ](https://huggingface.co/OpenMuQ/MuQ-large-msd-iter) revision 0562a57814f6f8bbd9fdea0a25921a2fce1a841a, SHA verified. Initial modern Transformers failed due legacy config and absent hidden states; isolated Transformers 4.48.3, unmodified MuQ, both strict state loads, scored 16/16. FP32 CUDA T4. Noncommercial evaluation only; check upstream license for commercial use.

## Remaining work
Session 1 automated quality audit complete. Human preference/ABX, additional seeds, expert lyric transcriptions and matched Haru environmental run remain; no human votes or broad quality claims invented. Other S2S and translation tracks not restarted.

## Artifacts
[Music CSV](music_quality_audit.csv), [JSON](music_quality_audit.json), [AudioBox](audiobox-aesthetics.json), [SongEval](songeval.json), [MMS](mms-indic-stem-asr.json), [Haru ASR](haru_2min_audit.json), [waveform CSV](music-waveform.csv), [Haru waveform](haru-waveform.json), [blind normalization](blind-normalization.json). 
Prior [music MP3 copies](../../audio/music/), [Haru](../../audio/speech/Haru-4B-native-120s.mp3), [master report](../MASTER_BENCHMARK_REPORT.md). Original WAVs and complete audit ZIP preserved privately.
