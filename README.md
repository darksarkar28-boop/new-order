# Model benchmark archive — December 2026 / January 2027

**Latest complete handoff (2 January 2027): [All model tests, exact source/output evidence, code, file inventory and remaining work](reports/final/HANDOFF_2027-01-02.md).** [2,012-file pre-handoff snapshot](reports/final/repository-file-inventory-2027-01-02.csv). **Seoul remains unfinished and paused (0 finished videos; 5/12 experimental steps verified before cancellation).**
**Final consolidated report (30 December): [All models, exact input prompts, actual outputs, correct usage, quality/speed winners and remaining tests](reports/final/README.md).** Includes every recoverable historical speech turn, 28 original music results, translation and TTS, plus all 101 image/world cases (91 verified, 10 Seoul blocked).

**Newest evidence-first audit:** [Every recovered input and actual output, direct audio, and corrective Kaggle test results](reports/paired-audit/README.md). Start with this page for paired tests instead of the earlier summary. Includes exact original music prompts/lyrics, full conversation/translation transcripts, independently recognized output, missing or failed cases, and the current retest ledger.

**Start here:** [Complete benchmark report and recommendations](reports/COMPLETE_AUDIO_MODEL_BENCHMARK.md). This is the consolidated record of speech-to-speech, speech translation, TTS, original music and independent quality evaluation through 29 December 2026. It includes actual inputs, native output, failed attempts, hardware, timed runs, responsible comparisons and the next experiment roadmap.

## Current winners by purpose

| Purpose | Best measured option |
|---|---|
| Local CPU conversation speed | LFM2.5-Audio-1.5B Q4 (1.25× playback speed in matched tourism test) |
| Cleaner matched CPU ASR | LFM2-Audio-1.5B Q8 |
| Matched GPU conversational speed | EdgeIn-Omni-2B FP16 (6/6, 82.88 native sec in 79.57 compute sec) |
| Preferred male voice | Rush M1 Ryan (experimental v0.3.0 compatibility, not verified v1.9) |
| Long native-only dialogue | Haru-4B repaired BF16 (25/25; independently measured 2.24% WER vs native text) |
| Speech translation speed | SeamlessM4T-v2-Large (T4, 17.51 s generation) |
| Translation lexical overlap | LIVoice-Simul-4B (0.749 F1; serious faucet ON/OFF reversal; CPU very slow) |
| Music speed and draft coverage | ACE-Step 1.5 Turbo Q8 (9.22 s average per 30 s) |
| Predicted Indian-language music quality | ACE-Step XL (HI/BN/TA; SongEval mean 3.958 vs Turbo 3.539) |
| Hindi/Bengali translation / human voice MOS / overall winner | Not established; see recommended next tests |

## Explore

- [Complete consolidated report](reports/COMPLETE_AUDIO_MODEL_BENCHMARK.md)
- [All 39 published listening outputs](reports/audio-output-catalog.md) and [audio directory](audio/)
- [Exact recovered input/turn evidence and SHA-256 index](reports/evidence-index.csv); [evidence folders](evidence/)
- [Original music prompts and lyrics](reports/music-per-sample.json), [timing CSV](reports/music-results.csv), [independent quality audit](reports/quality-audit/README.md)
- [Six matched translation transcripts](reports/Translation_3_Model_Transcript_Comparison.csv)
- [Haru independent ASR](reports/quality-audit/haru_2min_audit.json)
- [Prior detailed master report](reports/MASTER_BENCHMARK_REPORT.md) and [reproducibility code](reproducibility/).
- [Original WAV identity inventory](reports/original-wav-inventory.csv), [MP3 inventory](reports/audio-inventory.csv) (original 36-file archive).

Listening copies are compressed MP3 from actual generated audio; recovered per-turn WAVs are archived losslessly in independently extractable ZIP files. Input speech is synthetic, not personal recordings; native audio and synthetic conversation parts are explicitly distinguished. Earlier source files that were not recovered are marked, not recreated and claimed as exact. All music was original. No model weights, credentials, private recordings or blind-test answer key included. No universal winner, human MOS, licensing guarantee or production deployment is claimed.
