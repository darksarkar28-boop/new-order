# Complete audio model benchmark — 26–29 December 2026 (IST)

> **New complete paired test audit:** [Read every recovered input and actual output, direct listening links, official correct-use audit, and new Kaggle retests](paired-audit/README.md). The older summaries below are preserved for comparison.

This is the single entry point for every audio-model family tried in this project, including unsuccessful checkpoint attempts, native output, synthetic input fixtures, translation comparisons, original music, and independent quality evaluations. Results are **historical measurements, not vendor claims**. No new model inference was run to create this report.

## 1. Executive leaderboard

| Task | Current best choice | What was actually measured | Important caveat |
|---|---|---|---|
| Best practical local CPU conversation speed | LFM2.5-Audio-1.5B Q4 | 103.72 s native speech / 83.22 s compute; RTF 0.802; about 1.25x playback speed | Separate earlier local first audio ~1.87 s; factual/repetition issues |
| Cleaner CPU speech in the matched tourism test | LFM2-Audio-1.5B Q8 | Independent ASR disagreement 14.3% vs LFM2.5's 24.2%; 68.32 s native / 80.55 s compute | ASR agreement does not measure factual correctness; not the fastest |
| Fastest measured matched GPU conversational generation | EdgeIn-Omni-2B FP16 | 6/6 replies, 82.88 s native / 79.57 s inference, RTF 0.960 | Fixed voice, not an independently confirmed adult male/female selector |
| Preferred male student voice | Rush M1 v0.3.0 Ryan | User liked male voice; 6/6 matched answers, 95.52 s native / 190.94 s talker time | Experimental compatibility checkpoint, not official v1.9; voice preference not blind MOS |
| Coherent stateful teacher role on CPU | LFM3-Audio-2B Q4 | 6 native replies, 76.80 s native, 171.07 s compute | Teacher role is a practical qualitative pick; male student is synthetic |
| Longest successful native-only conversation test | Haru-4B BF16 repaired | 25/25 accepted turns; 124.80 s native; 209.11 s inference; first audible mean 3.32 s | Bookshop topic, not identical environmental quiz; user previously disliked robotic voice |
| Independent speech intelligibility (Haru's own text) | Haru final bookshop output | 2.2409% final WER, 1.1995% CER; 21/25 turns exact; zero clipping | No comparable independent WER across every speech model; no overall naturalness winner |
| Alternative selectable English voice on GPU | Qwen2.5-Omni-3B NF4 | 6/6 Chelsie; Ethan short sample; 9.56 GiB peak VRAM | No matched female/male comparison; exact 3B BF16 failed long generation on T4 |
| Fastest measured speech translation | SeamlessM4T-v2-Large FP16 | 17.51 s GPU generation; 6/6 native Mandarin→English; 87.36 s native | Omits portions; worker 98.26 s; not an identical-hardware LIVoice comparison |
| Highest matched translation lexical completeness | LIVoice-Simul-4B INT4/INT8 CPU | Mean lexical F1 0.74894 vs M4T 0.66321 and Streaming 0.62966 | **Material meaning reversal: faucet on instead of off**; 7615.39 s worker; not best guaranteed accuracy |
| Streaming translation architecture | SeamlessStreaming | 6/6 matched native clips, T4 FP16; worker 224.36 s | End-to-end time includes overhead; no measured latency winner or deployment claim |
| Hindi/Bengali conversational or translation winner | Not decided | Earlier cascaded experiment had numeric/meaning errors; matched native HI/BN benchmark absent | Next priority; do not use unsupported models for these languages |
| Fastest original music generator | ACE-Step 1.5 Turbo Q8 | 9.22 s mean for 30 s; 7/7; EN/HI/BN/TA plus KO/FR/AR | Quality vs speed tradeoff; some clipping |
| Highest predicted music quality for HI/BN/TA | ACE-Step 1.5 XL Q8 DiT | SongEval mean 3.958 vs Turbo 3.539; musicality 4.022 vs 3.610; CE 7.951 vs 7.700 | Automated prediction only; no human MOS or universal winner |
| Strongest tested Hindi sung-lyric agreement | ACE-Step XL | Whisper vocal CER 51.9%, MMS 54.6%, both lower than Turbo/Flash | Speech ASR is a proxy; absolute error remains high |
| Strongest tested Bengali sung-lyric agreement | ACE-Step Turbo | Vocal Whisper CER 54.9%, MMS 51.0% vs XL 59.8%, 55.9% | XL wins predicted aesthetics instead |
| Tamil sung-lyric winner | Inconclusive | Whisper stem: XL 43.9% vs Turbo 50%; MMS: Turbo 43.2% vs XL 52.3% | XL highest predicted musicality (4.296/5) |
| English music quality | Flash vs Turbo, no decisive winner | Flash CE 8.063 vs Turbo 7.992; Turbo PQ 8.621 vs Flash 8.428; Flash SongEval mean 3.914 vs 3.884 | Different strengths and only one seed each; YuE2 longer |
| Long native music | YuE2-3B | 118.60 s EN and 58.48 s ZH; native generation | English ASR repetition/insertion outlier; EN/ZH only; noncommercial checkpoint |
| Fast synthetic TTS baseline (within earlier runs) | Kokoro-82M | 120 s in 51.16 s CPU; source voice Heart/Michael | Not an end-to-end speech-to-speech model; Hindi quality not established |

**My practical recommendation:** start with LFM2.5 for resource-constrained voice assistants, EdgeIn for a faster matched GPU dialogue, Rush Ryan for the preferred male voice (only M1 proven), Haru for additional duplex research, SeamlessM4T-v2 for fast speech translation, ACE-Step Turbo for draft music and ACE-Step XL for higher predicted Indian-language musical quality. These are category-specific decisions. No single model has won on every metric.

## 2. Speech conversation models — inputs, outputs, hardware and status

| Model/version | Exact test or intended task | Verified result | Listen / evidence |
|---|---|---|---|
| EdgeIn-Omni-2B official, local BF16 + T4 FP16 | English phone calls, ten English probes (initial 6 pass/2 partial/2 fail), Mandarin trials, environmental quizzes; 4-min teacher/student, male Kokoro Michael source; matched six female Heart questions | Official T4 6/6, 82.88 s/79.57 s; 4-min local 10 native responses 100.24 s in 354.41 s; local 2-min 7 turns, 59.04 s/148.23 s. Repetition/role slips; female teacher pitch changed in corrected listening version, not new native voice. | [4-min corrected](../audio/speech/EdgeIn-4min-corrected-female-teacher-male-student.mp3) · [Kaggle 2 min](../audio/speech/EdgeIn_Kaggle_Heart_120s.mp3) · [local exact turn audio/transcripts](../evidence/edgein-4min/) · [matched native turns](../evidence/edgein-kaggle-heart/) |
| Rush-Omni-2B M1 v0.3.0 compatibility | Spoken female Heart teacher, native Ryan student; four voice comparison (Vivian, Serena, Ryan, Aiden), local environmental and GPU matched | Local 6/6, 90.64 s native, 487.75 s staged CPU; local ASR 1/179 normalized word edits vs native emitted text; GPU 6/6 95.52 s native, talker 190.94 s and stages ~249.90 s. Ryan male preferred. | [local 2 min](../audio/speech/Rush-M1-environment-quiz-120s.mp3) · [GPU 2 min](../audio/speech/Rush_Kaggle_Ryan_Heart_120s.mp3) · [local evidence](../evidence/rush-local-environment/) · [GPU evidence](../evidence/rush-kaggle-heart/) |
| Rush-Omni-2B official advertised v1.9 | same goal, newer official checkpoint | **Blocked:** missing official frontend and mismatched projector keys; no verified native v1.9 audio. M1 is not v1.9. | [blocker and master report](MASTER_BENCHMARK_REPORT.md#2-native-speech-to-speech) |
| Haru-4B BF16 GPU and local Q4/Q6/Q8 attempts | Matched Heart questions (partial); short Heart/Serena references; extended bookshop using synthetic Michael reference | Repaired GPU 25/25 native replies, 124.80 s (120.006 s pitch-preserving listening), 209.11 s compute; mean first audible 3.32 s; final independent ASR WER 2.24%. Earlier 3/6 intelligible; earlier local low-resource attempts not proven real time. | [final 2 min model-only](../audio/speech/Haru-4B-native-120s.mp3) · [100 s](../audio/speech/Haru-4B-native-100s.mp3) · [partial quiz](../audio/speech/Haru_Kaggle_Heart_120s_partial.mp3) · [Heart](../audio/speech/Haru_4B_Heart_native_speech.mp3) · [Serena](../audio/speech/Haru_4B_Serena_native_speech.mp3) · [25 callers+native turns](../evidence/haru-bookshop-25/) |
| Qwen2.5-Omni-3B selective NF4 / FP16 speech decoder | English conversational caller, female Chelsie / male Ethan | 6/6 after repair; peak 9.56 GiB. Longer unquantized generation failed T4 VRAM. | [Chelsie 2 min](../audio/speech/Qwen-Chelsie-phone-120s.mp3) · [Ethan 7.5 s](../audio/speech/Qwen-Ethan-native.mp3) |
| LFM2-Audio-1.5B Q8 | Male synthetic caller tourism six prompts, environmental teacher quiz 5 native replies; CPU and GPU | Tourism 68.32 s native /80.55 s compute; 14.3% ASR disagreement. Environmental call 120 s, independent turns, repetition tail removed from listening mix and original turn preserved. | [environment](../audio/speech/LFM2-environment-oral-quiz-120s.mp3) · [GPU phone](../evidence/colab-phone-listening/LFM2-phone-120s.mp3) · [environment evidence](../evidence/lfm2-environment/) · [tourism evidence](../evidence/lfm2-tourism/) |
| LFM2.5-Audio-1.5B Q4 | Same tourism caller; environmental quiz 4 native questions; CPU/GPU | 103.72 s native /83.22 s compute; 24.2% disagreement; context reset and retest for malformed question 4. | [environment](../audio/speech/LFM2.5-environment-oral-quiz-120s.mp3) · [GPU phone](../evidence/colab-phone-listening/LFM2.5-phone-120s.mp3) · [environment evidence](../evidence/lfm25-environment/) · [tourism evidence](../evidence/lfm25-tourism/) |
| LFM3-Audio-2B Q4 | Six stateful male Michael student audio prompts, native teacher on water/environment, CPU/GPU | 76.80 s native/171.07 s compute; first audio 9.51 s mean; 6/6 genuine replies, no clipping. | [environment](../audio/speech/LFM3-environment-quiz-120s.mp3) · [GPU phone](../evidence/colab-phone-listening/LFM3-phone-120s.mp3) · [inputs/outputs/timing](../evidence/lfm3-environment/) |
| Mini-Omni2 | Six-question quiz planned | **Blocked:** checkpoint access; no native audio. | [master status](MASTER_BENCHMARK_REPORT.md#2-native-speech-to-speech) |
| MiniCPM-o-4.5 AWQ | Full GPU speech call planned | **Partial setup:** weights loaded; mismatched/missing CosyVoice2 decoder; no native completed call. | [master status](MASTER_BENCHMARK_REPORT.md#2-native-speech-to-speech) |

A "120 s recording" may contain both synthetic caller and native assistant or may be a pitch-preserving tempo-adjusted listening copy. It is not necessarily 120 s of original native model speech. The final Haru output is native-only. Native-output turn files in the evidence directories preserve saved unretimed replies. Earlier demonstrations may have used role correction or trimming; those are labeled, not presented as a different model voice.

### Exact shared English inputs 
The six Kokoro Heart adult-female source WAVs are identical across the matched EdgeIn, Rush and earlier Haru tests (43.477 s). Their original file digests were checked on recovery. See [exact WAVs, manifest and transcripts](../evidence/matched-heart-and-mandarin/). The male reference WAV is also archived (synthetic). This benchmark specifically asks the student to answer a female teacher; earlier reversed experiments are separate.

| Turn | Original question |
|---:|---|
| 1 | Good morning! Let's start our environmental science quiz. Why is the natural environment important to people and other living things? |
| 2 | Now explain climate change. What human activity is mostly responsible for recent global warming, and what is one effect we can see? |
| 3 | What happens when plastic waste enters the ocean? Explain one harmful effect and one way to reduce that pollution. |
| 4 | Why is biodiversity important for a healthy ecosystem? Give me one reason and one example of how we can protect it. |
| 5 | Let's talk about conservation. What are two simple ways to save water and energy at home? |
| 6 | Last question. What three practical changes are you going to make in your daily routine to protect the environment? |

### Earlier demonstrations and voice tests

- EdgeIn: English reasoning, numerical codes, memory, empathy, correction, Mandarin conversation; fixed high-register voice criticized by user. Earlier 2-minute environmental test 7 genuine turns, 59.04 s native/148.23 s compute (CPU); 4-minute recording is a later different run.
- Rush M1: Ryan and Serena had 0/42 word disagreement in a short voice test, Aiden 2/42; not enough to rank all voices. The environmental setup uses Ryan. No plain standalone TTS was passed off as Rush.
- Haru: earlier hosted 145.6 s female-reference conversation, male continuation failure, local Q4/Q6/Q8 resource constraints, final repaired 25-turn bookshop demonstrated; the exact six Heart questions still need a repaired full retest. Final caller recordings have been recovered from the run archive, but the saved float WAV file/data hashes do not equal the original runtime input SHA fields, so they are identified as saved caller recordings rather than verified byte-identical pre-inference fixtures. The 25 native replies and their independent transcripts are present.
- Qwen/old Colab: recovered final recordings preserved; exact original Qwen caller WAV bytes were not present in the recovered result ZIP. Do not reconstruct and claim byte equality.
- LFM2 and LFM2.5 tourism: see exact source text and original source hashes in each `call_inputs/fixtures.json`; the archive contained the manifest rather than original six caller WAVs. Local environmental input and output bytes are present. LFM3 stateful test supplies exact saved audio and per-turn source text.
- Documentation-based language support is not evidence of actual generation. English and Mandarin demonstrated for EdgeIn; LIVoice covers EN/ZH/JA/KO translation directions, not open-ended same-language dialogue. Rush, Haru and the other conversation models have not established Hindi or Bengali native conversational quality in this campaign. More language claims require model-specific upstream verification.

## 3. Native speech translation

All three tested systems received the same six synthetic Mandarin clips, total 104.8167 s. Exact original Mandarin, English target references, voice and SHA-256 are in [mandarin_manifest.json](../evidence/matched-heart-and-mandarin/translation/mandarin_manifest.json); the source audio is in the same evidence folder's ZIP volumes. See [complete source-reference-output transcript CSV](Translation_3_Model_Transcript_Comparison.csv).

| Model | Exact run | Gen/compute evidence | Native output | Score & limitation | Audio |
|---|---|---|---:|---|---|
| SeamlessM4T-v2-Large | T4 FP16 | 17.51 s generation; 98.26 s worker | 87.36 s, 89.16 s raw with gaps | lexical F1 0.66321; omitted portions incl numeric example | [89 s](../audio/translation/SeamlessM4T_v2_Mandarin_to_English_89s.mp3) |
| SeamlessStreaming | T4 FP16 | 224.36 s worker incl overhead | 100.325 s native; 102.125 s raw | F1 0.62966; omissions/recognition errors incl plant/wildlife content | [120 s](../audio/translation/SeamlessStreaming_Mandarin_to_English_120s.mp3) · [native turns and 16 kHz source](../evidence/seamless-streaming/) |
| LIVoice-Simul-4B | CPU INT4/INT8 staged | 7615.39 s worker | 124.44 s, 125.94 s raw | F1 0.74894; faucet ON instead of OFF, retained 2 L/min and 20 L/10 min quantities | [120 s](../audio/translation/LIVoice_Simul_4B_Mandarin_to_English_120s.mp3) · [six native clips and audit](../evidence/livoice-mandarin/) |
| LIVoice-Simul-0.6B | no separate verified official checkpoint at test time | N/A | None | no result; release watch separate, no substitution | — |

Lexical F1 measures token overlap with one reference; valid paraphrases can reduce it, and high overlap can hide a changed meaning. **No final translation accuracy or real-time latency winner is established.** M4T-v2 is the speed/practical pick from observed tests. Seamless is the next candidate for supported Hindi/Bengali→English, and reverse direction where documented. Prior LIVoice short multilingual and flight-announcement experiments verified official 4B translation capability but do not establish Hindi/Bengali or same-language dialogue.

## 4. Earlier TTS and cascade baselines

| Model | Input | Outcome |
|---|---|---|
| Kokoro-82M | Newly written bilingual dialogue; synthetic Heart/Michael reference input; English and Hindi listening baselines | 120 s in 51.16 s CPU; [bilingual listening](../audio/baselines/Hindi-English-2-minute-conversation-Kokoro.mp3). Not a dialogue intelligence model. |
| Chatterbox Multilingual V3 | Short Hindi/English original speech test | 13.9 s in 112.83 s CPU plus 34.94 s cold load; Hindi pronunciation/recognition problems; [sample](../audio/baselines/Chatterbox-V3-Hindi-English-comparison.mp3). |
| Marian machine translation | Transcribed Hindi/English text | Amount ₹1,200 changed to ₹1,000 and sentence omitted. Not native S2S. |
| NLLB-200 | Text translation | English→Hindi preserved amounts 1200 and 1800 better, reverse ASR quality weak. Research-only licensing caveat. |
| Whisper direct speech translation + TTS | Hindi audio → English translation text → TTS | Improved some facts but other mistranslations; [experimental combined pipeline audio](../audio/baselines/Experimental-automatic-Hindi-English-translation.mp3). No standalone conversational output claim. |

## 5. Music generation — all original samples and quality measurements

Kaggle T4 interactive, pinned audio.cpp v0.9.9 GGUF runtime. No protected song used; all prompts and lyrics original. See the [exact prompt, full lyric, runtime evidence and original SHA-256 per sample](music-per-sample.json) and [checkpoint manifest](../reproducibility/music-model-manifest.json). Input consists of original style/language prompt and lyrics, not an existing recording. All 16 lossless WAVs were verified and scored. The GitHub listening copies are MP3; original WAV hashes and byte counts are in [source inventory](original-wav-inventory.csv).

| Model | Language | Native seconds | Generation seconds | Output |
|---|---|---:|---:|---|
| ACE-Step 1.5 Turbo Q8_0 | Arabic | 30.00 | 8.38 | [Listen](../audio/music/ace_step_ar.mp3) |
| ACE-Step 1.5 Turbo Q8_0 | Bengali | 30.00 | 7.75 | [Listen](../audio/music/ace_step_bn.mp3) |
| ACE-Step 1.5 Turbo Q8_0 | English | 30.00 | 15.59 | [Listen](../audio/music/ace_step_en.mp3) |
| ACE-Step 1.5 Turbo Q8_0 | French | 30.00 | 8.33 | [Listen](../audio/music/ace_step_fr.mp3) |
| ACE-Step 1.5 Turbo Q8_0 | Hindi | 30.00 | 8.07 | [Listen](../audio/music/ace_step_hi.mp3) |
| ACE-Step 1.5 Turbo Q8_0 | Korean | 30.00 | 8.02 | [Listen](../audio/music/ace_step_ko.mp3) |
| ACE-Step 1.5 Turbo Q8_0 | Tamil | 30.00 | 8.40 | [Listen](../audio/music/ace_step_ta.mp3) |
| ACE-Step 1.5 XL Turbo Q8 DiT | Bengali | 30.00 | 12.17 | [Listen](../audio/music/ace_xl_bn.mp3) |
| ACE-Step 1.5 XL Turbo Q8 DiT | Hindi | 30.00 | 21.55 | [Listen](../audio/music/ace_xl_hi.mp3) |
| ACE-Step 1.5 XL Turbo Q8 DiT | Tamil | 30.00 | 13.31 | [Listen](../audio/music/ace_xl_ta.mp3) |
| ACE Music V1 Flash Q4_0 | English | 30.00 | 34.10 | [Listen](../audio/music/flash_en.mp3) |
| ACE Music V1 Flash Q4_0 | Spanish | 30.00 | 32.86 | [Listen](../audio/music/flash_es.mp3) |
| ACE Music V1 Flash Q4_0 | Hindi | 30.00 | 31.28 | [Listen](../audio/music/flash_hi.mp3) |
| ACE Music V1 Flash Q4_0 | Japanese | 30.00 | 31.71 | [Listen](../audio/music/flash_ja.mp3) |
| YuE2-3B Q4_0 main + F16 VAE | English | 118.60 | 148.89 | [Listen](../audio/music/yue2_en.mp3) |
| YuE2-3B Q4_0 main + F16 VAE | Mandarin Chinese | 58.48 | 65.18 | [Listen](../audio/music/yue2_zh.mp3) |

| Model variant | Tested coverage | Mean generation for 30 s | Strength | Caveat |
|---|---|---:|---|---|
| ACE-Step 1.5 Turbo Q8_0 | EN HI BN TA KO FR AR, 7/7 | 9.22 s | Speed, broad tested language coverage, practical MIT upstream | Tamil near-full-scale count 528 |
| ACE-Step 1.5 XL Turbo Q8 DiT | HI BN TA, 3/3 | 15.68 s | Best matched predicted aesthetics | Single seed per language |
| ACE Music V1 Flash Q4_0 | EN HI JA ES, 4/4 | 32.49 s | Strong English content enjoyment | Bengali/Tamil not listed in publisher's language metadata; conditional community license |
| MITYuE2 / YuE2-3B Q4_0 + F16 VAE | EN ZH, 2/2 | Not comparable (118.60/58.48s native generation) | Longer songs and symbolic workflow candidate | English ASR insertion/repetition outlier, CC BY-NC 4.0 checkpoint |

Ten actual languages tested across all models, not every supported language. Full per-song independent neural scores and mix/vocal/MMS ASR in [all 16 results](quality-audit/README.md#all-16-original-music-recordings). 13/16 positive estimated intersample true peaks, largest Flash Spanish +0.94 dBTP. Original output kept unchanged.

## 6. Evaluation models/tools that were also tested

| Tool/model | Actual input and validated outputs | Result/purpose |
|---|---|---|
| Whisper large-v3, PyTorch FP16 T4 | 16 original music mixes + 16 Demucs vocal stems + 25 Haru native turns and final audio | independent transcriptions and edit-distance diagnostics; [lyrics ASR](quality-audit/lyric-asr-diagnostics.json), [Haru](quality-audit/haru_2min_audit.json) |
| Earlier Whisper tiny.en/faster-whisper CPU int8 | conversation and translation outputs | independent ASR per turn where saved; not human reference |
| Demucs htdemucs v4.0.1 | 16 original WAV mixes | 16 vocal stems for ASR; separated vocals not new generated music |
| MMS-1B-all, official HI/BN/TA adapters | 7 Indic vocal stems | [7/7 secondary ASR](quality-audit/mms-indic-stem-asr.json) |
| AudioBox-Aesthetics | 16 songs + Haru 2 min | [17/17 scores](quality-audit/audiobox-aesthetics.json), CE, CU, PC, PQ |
| SongEval + MuQ-large-msd-iter | 16 exact original songs | [16/16 five-axis estimates](quality-audit/songeval.json); strict model load after isolating Transformers 4.48.3 |
| SHA-256 / PCM wave analysis / FFmpeg true peak & loudnorm | 16 songs and Haru | original identity, sample rate/frames, clipping, loudness and separate level-matched blind-test versions |

Automatic quality predictions cannot replace real listening. **Human ABX/preference/MOS votes: 0.** No invented MOS or production-level pass. ASR comparisons use exact reference text where available; speech recognition on singing is a weak pronunciation proxy and full-lyric CER penalizes 30 s excerpts. See [independent quality report](quality-audit/README.md) for methodology and exact scoring model revisions.

## 7. Evidence archive — inputs, outputs, transcripts and checksums

[Full evidence index CSV](evidence-index.csv) provides one row per recovered WAV or metadata asset, exact original SHA-256 and the GitHub artifact or ZIP containing it. Each ZIP is independently extractable and includes original saved WAV bytes. The three recovered Colab phone mixes are compressed listening copies linked to source WAV digests. These directories supplement the existing 36 MP3s and reports. The matched English and Mandarin fixtures were recovered from the benchmark notebook and manifest hashes verified; no new TTS was used to recreate inputs.

| Evidence suite | What to find |
|---|---|
| [Matched Heart and Mandarin](../evidence/matched-heart-and-mandarin/) | 6 English Heart teacher WAVs, 1 synthetic male reference, 6 Mandarin WAVs, input texts, references, original file hashes |
| [EdgeIn four-minute](../evidence/edgein-4min/) | 10 male source WAVs, 10 original native teacher replies, actual input texts and ASR, report |
| [EdgeIn matched GPU](../evidence/edgein-kaggle-heart/) | 6 separate native replies, independent ASR and model text, metrics; shared Heart inputs above |
| [Rush local](../evidence/rush-local-environment/) | 6 actual teacher WAVs and 6 Ryan replies, input questions and independent turn ASR |
| [Rush matched GPU](../evidence/rush-kaggle-heart/) | 6 native Ryan replies, independent ASR and metrics; shared Heart inputs above |
| [Haru 25 native turns](../evidence/haru-bookshop-25/) | 25 saved caller WAVs, 25 saved native responses and run metrics; runtime input digest caveat above |
| [LFM2 environment](../evidence/lfm2-environment/) | 6 saved input and 5 native teacher WAVs, per-turn metrics |
| [LFM2.5 environment](../evidence/lfm25-environment/) | 5 saved input and 4 native teacher WAVs, per-turn metrics |
| [LFM3 environment](../evidence/lfm3-environment/) | 6 saved input and 6 native teacher WAVs, text, ASR and stateful timings |
| [LFM2 tourism](../evidence/lfm2-tourism/) and [LFM2.5 tourism](../evidence/lfm25-tourism/) | 6 native replies each; exact source prompt text, original input hash manifest, not original caller WAVs |
| [SeamlessStreaming](../evidence/seamless-streaming/) | 6 saved 16 kHz source and 6 native translated WAVs; reference/scoring |
| [LIVoice Mandarin](../evidence/livoice-mandarin/) | 6 native translations, per-clip compute and ASR; shared Mandarin inputs above |
| [Recovered Colab phone mixes](../evidence/colab-phone-listening/) | 3 additional LFM2/LFM2.5/LFM3 MP3 listening copies and verification metadata |

[Audio output catalog](audio-output-catalog.md) lists all 39 published listening files with links and verified source WAV lengths, including all 16 music outputs. Not every historic failed probe retained an exact source and output pair. Older isolated smoke tests, original lossless final mixes and full diagnostic logs are not all mirrored publicly; this report marks missing inputs rather than inventing files. No personal audio, passwords, HF tokens, model weights, intermediate tensors or blind-test answer key published.

## 8. What to test next — prioritized plan, not started by this report

| Priority | Test | How to do it correctly | Acceptance criteria |
|---:|---|---|---|
| 1 | Hindi/Bengali speech translation | Same 6 Hindi + 6 Bengali source sentences per direction; SeamlessM4T-v2 vs SeamlessStreaming, same GPU/precision where supported; EN↔HI/BN separately. Include ₹1,200 vs ₹1,000, 2 L/min, 20 L/10 min, negation (tap OFF), place names, conversational and noisy input. | Save every source WAV, native output WAV, two independent ASR outputs, bilingual human reference; no changed amount/negation; report semantic accuracy, BLEU/chrF/COMET where appropriate, RTF, p50/p95 first audio; only supported directions. |
| 2 | Truly matched speech models | Same 6 exact Heart WAVs + one 2-min phone script and five additional unseen topics in English. Same T4×2 configuration and precision if feasible. For each record raw native reply WAV, transcript, start/end and first-audio time, GPU peak, memory, load time, clipping; male student native if available. | 6/6 intelligible, answer factual rubric, no role reversal, no invented fallback; actual blind male/female voice naturalness and p50/p95 latency; identify fixed voice rather than force unsupported selection. |
| 3 | Rush v1.9 unblock | Audit official model tree, entrypoint and tensor key schema, pin matching audio frontend/projector and acoustic head. Run same Heart test. | Strict checkpoint load and authentic 6/6 native output; label version and voice; M1 not a substitute. |
| 4 | Mini-Omni2 unblock | Resolve authoritative official files and checksum, validated tuple audio stream, SNAC codes, exact native generation. | Native audio 6/6, strict model load, no silent/invalid PCM. |
| 5 | MiniCPM-o-4.5 AWQ unblock | Pin exact upstream-compatible CosyVoice2 assets and dependency version; split GPU memory only if supported, verify official decoder. | Speech-only model call, 6/6 native replies and actual end-to-end timing; no synthetic replacement. |
| 6 | Haru matched quiz and voice | Replay 6 exact Heart inputs with repaired reference and adaptive frame windows, verify input and reference checksums (including float conversion lineage), male reference and alternatives; compare full model-only outputs. | Adult role/gender perceptually reviewed; 6/6 complete; record unaltered raw and optional listening mix; independent ASR/factual assessment. |
| 7 | Music quality: blind and multilingual | Level-matched blinded comparison of Turbo/XL/Flash; original exact prompt multiple seeds (>=5 for key languages), human native speakers for HI/BN/TA lyric transcriptions; English and more officially supported languages. Include 2-min and 5-min original music, genre and vocal variation. | Pairwise preference/MOS with confidence intervals; lyric coverage and aligned WER/CER, human pronunciation, peak <= -1 dBTP for listening copies, native generation speed and prompt adherence; no claim based solely on neural score. |
| 8 | LIVoice 0.6B and fair 4B GPU | Check separately published verified 0.6B model; only test on appropriate supported compute. 4B compare BF16-capable L4/A100 vs other translation models at same conditions. | Native output with exact checkpoint, real streaming first audio and throughput. If checkpoint absent, remain blocked, no substitution. |
| 9 | Production robustness | Noise, interruption/barge-in, silence, accents, 30-min conversation, context memory, long requests, repeated measurements and concurrent 1/4/8 sessions. Measure CPU & GPU power/memory/failure, recovery and model licenses. | Define latency/quality budgets before testing; require reproducible recordings, no crashes/silence/truncation and report cost. |

The expanded evidence catalog contains 77 recovered input WAV entries, 92 native turn WAV entries, 185 metadata entries and 3 additional Colab listening copies. Entries may include the same source content across suites; these are evidence records, not unique experiments. All 169 WAV entries are exact bytes from the saved archives, with source SHA-256 recorded. The complete record is split between the published GitHub archive and private lossless backups. This is a benchmark summary, not a deployment certification. No earlier paused PR or WebUniverse project has been restarted. 
