# Master benchmark and handoff report

> **New primary report:** [Complete audio model benchmark, category leaderboard, exact input/output evidence and testing roadmap](COMPLETE_AUDIO_MODEL_BENCHMARK.md). This earlier report is retained as a chronological record; its statements about missing independent scoring are superseded by the 29 December quality audit.

**Scope:** Audio-model work completed in this conversation through 29 December 2026 (IST). The original goals were genuine speech-to-speech conversations, comparisons of speech translation models, female teacher/male student voice roles and original music in English, Hindi, Bengali, Tamil and additional supported languages. All results below distinguish actual runs from published capabilities and failed attempts.

## 1. Music: four checkpoint variants, 16 completed tests

Kaggle interactive T4 x2; one CUDA GPU used per model; native audio.cpp v0.9.9 runtime and pinned community GGUF conversions. All original WAV outputs were downloaded, checked against the reported SHA-256 and confirmed non-silent, 48 kHz stereo PCM. 14 samples are 30 seconds, two YuE2 samples use native lengths. All use original lyrics about rain, a paper boat and hope; styles matched as closely as the models permit.

| Model/test checkpoint | Actual tested languages | Passed | Wall time | Recommendation |
|---|---|---:|---|---|
| ACE-Step 1.5 Turbo Q8_0 | English, Hindi, Bengali, Tamil, Korean, French, Arabic | 7/7 | 7.75–15.59 s / 30 s | **Winner: speed & requested language coverage** |
| ACE Music V1 Flash Q4_0 | English, Hindi, Japanese, Spanish | 4/4 | 31.28–34.10 s / 30 s | Quality candidate; Bengali/Tamil not listed in the upstream language metadata |
| ACE-Step 1.5 XL Turbo Q8 DiT | Hindi, Bengali, Tamil | 3/3 | 12.17–21.55 s / 30 s | Quality/expressiveness candidate, requires matched listening |
| MITYuE2 / YuE2-3B Q4_0 + F16 VAE | English, Mandarin | 2/2 | 148.89 s/118.60 s; 65.18 s/58.48 s | Longer native music, only EN/ZH in model card |

**Winner:** ACE-Step Turbo for practical generation speed and multilingual coverage in this test. The waveform and request language were verified, but the sung lyrics/language and subjective audio quality were not independently scored. Therefore there is no defensible "best sounding" winner or lyric-accuracy ranking. More rigorous blind listening and independent multilingual singing ASR would be the next step if needed. Some generated WAVs contain limited clipped samples; the metrics retain these rather than silently editing the results.

### Listen to all 16 original songs

| Song | File |
|---|---|
| Turbo English | [MP3](../audio/music/ace_step_en.mp3) |
| Turbo Hindi | [MP3](../audio/music/ace_step_hi.mp3) |
| Turbo Bengali | [MP3](../audio/music/ace_step_bn.mp3) |
| Turbo Tamil | [MP3](../audio/music/ace_step_ta.mp3) |
| Turbo Korean | [MP3](../audio/music/ace_step_ko.mp3) |
| Turbo French | [MP3](../audio/music/ace_step_fr.mp3) |
| Turbo Arabic | [MP3](../audio/music/ace_step_ar.mp3) |
| Flash English | [MP3](../audio/music/flash_en.mp3) |
| Flash Hindi | [MP3](../audio/music/flash_hi.mp3) |
| Flash Japanese | [MP3](../audio/music/flash_ja.mp3) |
| Flash Spanish | [MP3](../audio/music/flash_es.mp3) |
| XL Hindi | [MP3](../audio/music/ace_xl_hi.mp3) |
| XL Bengali | [MP3](../audio/music/ace_xl_bn.mp3) |
| XL Tamil | [MP3](../audio/music/ace_xl_ta.mp3) |
| YuE2 English | [MP3](../audio/music/yue2_en.mp3) |
| YuE2 Mandarin | [MP3](../audio/music/yue2_zh.mp3) |

GitHub hosts compressed MP3 listening copies; source WAVs were preserved in the owner’s chat Library. Timings and source hashes describe the original model-native WAV, not MP3 encoding.

Detailed original prompt, lyric, timings, wave metrics, checkpoint revision, source file hashes and precision: [music-per-sample.json](music-per-sample.json). The tested subset is ten distinct languages, not every language claimed by each publisher.

### Published language coverage and license pointers
- [ACE Music Flash](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash): model-card metadata lists 30 languages (EN, ZH, JA, KO, ES, PT, FR, DE, RU, IT, TH, VI, ID, SV, PL, MS, UK, RO, TL, HU, TR, DA, CS, HI, NL, SR, AF, BG, NO, EL), not Bengali/Tamil. Community license is conditional; check current terms before use as an app/API or commercial product.
- [ACE-Step 1.5](https://github.com/ACE-Music/ACE-Step-1.5): published language constants include English/Hindi/Bengali/Tamil and many others. MIT upstream; see checkpoint-specific license.
- [YuE2-3B](https://huggingface.co/m-a-p/YuE2-3B): English and Mandarin; CC BY-NC 4.0 model. Full source and conversion credits are in the manifest. These are evaluation outputs, not a commercial license grant.

## 2. Native speech-to-speech

| Model | Test status | Evidence / measured result | Limitation |
|---|---|---|---|
| EdgeIn-Omni-2B | Completed local + GPU | Official T4 FP16 6/6, 82.88 s in 79.57 s inference; local 10 English cases, Mandarin trials and 4-min dialogue | English & Mandarin; fixed native voice; female teacher pitch adjusted post-process in four-minute sample (not a new model voice). |
| Rush-Omni-2B | Experimental M1 completed | Kaggle Ryan male 6/6, 95.52 s native, 190.94 s talker, ~249.90 s stages; local environmental quiz 6/6, ~90.64 s native | Actual M1 v0.3.0 compatibility path, **not advertised v1.9**. Newer official server's missing frontend and mismatched tensors remain blocked. |
| Haru-4B | Completed final GPU retest | 25/25 accepted native replies, 124.80 s native; 128.64 s with gaps →120.006 s at 1.072x pitch-preserving tempo; zero clipping in listening mix, no resets; 209.11 s turn compute; 3.32 s mean first audible | Earlier 3/6 intelligible test failed; corrected reference checksum, adaptive response window, extended bookshop test. No independent ASR for final run. Local quantized run remained resource/quality constrained. |
| Qwen2.5-Omni-3B | Completed GPU selective NF4 | 6/6 native replies after quantization and speech-decoder repair, 9.56 GiB peak; 120-second Chelsie recording and short Ethan sample | Initial BF16 exceeded T4 VRAM at longer decoding; female/male tests not equivalent. |
| LFM2-Audio-1.5B | Completed CPU/GPU | Matched tourism: 68.32 s native / 80.55 s compute; environmental test 120 s listening version; cleaner ASR than LFM2.5 (14.3% vs 24.2% disagreement) | Separate turns not persistent session; some repetition. |
| LFM2.5-Audio-1.5B | Completed CPU/GPU | Matched tourism: 103.72 s native / 83.22 s; 1.25x playback speed; Q4 first audio ~1.87 s in prior test; environmental 120 s | Some recognition, repetition and factual errors. |
| LFM3-Audio-2B | Completed CPU/GPU | Stateful 6/6, 76.80 s native, 171.07 s compute, first audio 9.51 s average | Female-like output; no verified male selector. |
| Mini-Omni2 | Blocked | Setup/validation kit prepared | Exact checkpoint access blocked; no native audio, do not substitute. |
| MiniCPM-o-4.5 AWQ | Partial setup | GPU weights loaded | CosyVoice2 decoder missing/mismatched, no full native call. |

**Matched GPU speed winner:** EdgeIn. **Male voice winner (user's preference):** Rush Ryan, experimental M1. **Sustained native reply count:** Haru's repaired test, 25/25; not a same-input comparison. **CPU speed:** LFM2.5; **cleaner matched ASR:** LFM2. All comparisons retain hardware and input differences.

### Listening recordings
- [EdgeIn four-minute corrected teacher/student](../audio/speech/EdgeIn-4min-corrected-female-teacher-male-student.mp3) and [matched Kaggle 2 min](../audio/speech/EdgeIn_Kaggle_Heart_120s.mp3).
- [Rush Ryan Kaggle 2 min](../audio/speech/Rush_Kaggle_Ryan_Heart_120s.mp3) and [local environmental quiz](../audio/speech/Rush-M1-environment-quiz-120s.mp3).
- [Haru final 2 min model-only](../audio/speech/Haru-4B-native-120s.mp3), [earlier clean 100 s](../audio/speech/Haru-4B-native-100s.mp3), [prior partial GPU](../audio/speech/Haru_Kaggle_Heart_120s_partial.mp3), [Heart short](../audio/speech/Haru_4B_Heart_native_speech.mp3), [Serena short](../audio/speech/Haru_4B_Serena_native_speech.mp3).
- [LFM2](../audio/speech/LFM2-environment-oral-quiz-120s.mp3), [LFM2.5](../audio/speech/LFM2.5-environment-oral-quiz-120s.mp3), [LFM3](../audio/speech/LFM3-environment-quiz-120s.mp3).
- [Qwen Chelsie](../audio/speech/Qwen-Chelsie-phone-120s.mp3), [Qwen Ethan](../audio/speech/Qwen-Ethan-native.mp3).

In mixed conversations, Kokoro Heart or Michael provides synthetic teacher/student prompts; actual model-native reply audio remains labeled. Earlier environmental topics included climate change, plastic pollution, biodiversity, conservation and practical actions. The latest native-only Haru run is a bookshop conversation using a male Michael reference.

## 3. Speech translation (same six Mandarin clips to English)

| Model | Result | Timings | Lexical F1 (ASR vs reference) |
|---|---|---|---:|
| LIVoice-Simul-4B | 6/6, 124.44s native | CPU INT4/INT8 staged worker 7615.39s | **0.74894** |
| SeamlessM4T-v2-Large | 6/6, 87.36s native | T4 FP16 generation 17.51s, worker 98.26s | 0.66321 |
| SeamlessStreaming | 6/6, 100.325s native | T4 FP16 official streaming SimulEval worker 224.36s (overhead included) | 0.62966 |
| LIVoice-Simul-0.6B | No separately published verified checkpoint | Not tested | N/A |

**Completeness winner:** LIVoice-Simul-4B, but material faucet ON instead of OFF reversal; retained numerical water-saving example. **Practical GPU speed winner:** M4T-v2. **Streaming architectural candidate:** SeamlessStreaming. These are lexical-overlap diagnostics, not accuracy percentages. CPU and GPU timing are not apples-to-apples.

Audio: [LIVoice](../audio/translation/LIVoice_Simul_4B_Mandarin_to_English_120s.mp3), [M4T-v2 raw 89s](../audio/translation/SeamlessM4T_v2_Mandarin_to_English_89s.mp3), [Streaming 120s](../audio/translation/SeamlessStreaming_Mandarin_to_English_120s.mp3). Exact reference and independent ASR text are in [translation CSV](Translation_3_Model_Transcript_Comparison.csv).

LIVoice-Simul-4B is a *translation* model covering English, Chinese, Japanese and Korean directions; it is not English→English general conversation and Hindi is unsupported. The 0.6B paper claims a smaller system, but no standalone checked weights were available. Do not claim a result. Seamless models should be tested separately on any additional documented target/source languages, e.g. Hindi/Bengali, if requested.

## 4. Earlier speech baselines
- [Kokoro-82M Hindi-English conversation](../audio/baselines/Hindi-English-2-minute-conversation-Kokoro.mp3) (~120 s, 51.16 s generation): synthetic TTS baseline, not native conversational S2S.
- [Chatterbox multilingual V3 comparison](../audio/baselines/Chatterbox-V3-Hindi-English-comparison.mp3) (13.9 s in 113 s CPU), Hindi pronunciation issues.
- [Experimental Hindi-English translation](../audio/baselines/Experimental-automatic-Hindi-English-translation.mp3): cascaded ASR/translation/TTS. Marian changed ₹1,200 to ₹1,000 and omitted a sentence; NLLB-200 improved amount preservation, Whisper direct translation still mistranslated. These are not a genuine native S2S substitute.

## 5. What remains

**Completed:** 16/16 original requested music cases; ten languages represented; 25/25 Haru final accepted replies and full two-minute native-only output; six comparison models on Kaggle, including three matched translations; five smaller-model environmental speech demos plus Qwen. All results were backed up in chat before the Kaggle GPU session was stopped. No benchmark schedule still needed.

**Open technical work (optional, not falsely counted as completed):**
1. Run blind listening and language-fidelity tests of 16 songs if a sound-quality winner rather than speed/coverage is required. Test the remaining published languages only if the full language matrix is desired.
2. Official Rush-Omni-2B newer release: missing/mismatched official components; obtain matching upstream frontend and projector/checkpoint, then retest. M1 works but is not that version.
3. Mini-Omni2: official authorized weights access needs resolving; no native result.
4. MiniCPM-o-4.5 AWQ: repair matching voice decoder/pinned deps and complete genuine two-minute GPU call.
5. LIVoice-Simul-0.6B: wait for verified standalone official checkpoint; a release watch was requested separately. No model substitution.
6. Haru latest success is conversational, but native-only voice naturalness and final-turn audio transcript need independent ASR/listening; test alternative voices if still robotic. Local Q6/Q4 real-time performance not established.
7. Translate additional supported languages and matched longer English/Indian-language cases if needed. A few earlier TTS and translated speech examples remain weak. No claim of production-ready integration or real-time equivalence.

## 6. Reproducibility and limitations
The notebooks were run in interactive Kaggle mode, never batch. The music CUDA runtime uses pinned checksums. The original Haru notebook URL/checksum mismatch (v1.0 release path with v1.1 expected digest) was repaired in the separate `Haru_Kaggle_reference_fix.py`; the final extension produced genuine 124.8 s native audio, no padding. Only clips, curated reports and code are published; raw archive backups are retained separately. No audio from protected songs, HF tokens, model weights, or personal account recordings.


## 7. Independent quality audit update — 29 December 2026

[Results and detailed methodology](quality-audit/README.md). All requested automated music quality audits completed, 16/16 Whisper mix/vocal, 17/17 AudioBox (including Haru), 16/16 SongEval, 7/7 Indic MMS; Haru 25 turns and final WAV independently transcribed (2.24% WER vs native text). ACE-Step XL is matched Indian-language predicted aesthetic winner; Turbo remains fastest. Human ABX/preference ratings have not been collected. The prior quality/ASR pending sections are historical and superseded by this update; the matched environmental Haru run and other blocked speech/translation tracks remain separate.
