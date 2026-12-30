# FINAL BENCHMARK REPORT — 30 December 2026 (IST)

**Owner:** Vaibhav Pareta · **Scope:** all recorded speech-to-speech, speech translation, TTS, original music, image generation and world-model tests in this conversation through the 30 December checkpoint, plus earlier project handoffs. This report consolidates recovered evidence; it did not rerun inference. The existing repository was inspected at commit `e891dd4ae6b8d2dbc5acbc768b0c5a50932ac1c8`. Failed, silent, unsupported, incomplete and not-retained cases are not silently removed or counted as valid outputs.

## 1. Open the exact input and actual output

| Category | Exact inputs and actual outputs to inspect | Status |
|---|---|---|
| Speech conversation: EdgeIn | [Every recovered EdgeIn turn, source, actual reply and audio](speech-edgein.md) | Native English/Mandarin; quality and role issues documented |
| Speech conversation: Rush | [Every recovered Rush M1 turn and all voice trials](speech-rush.md) | M1 native compatibility only; newer v1.9 blocked |
| Speech conversation: Haru | [Every historical Haru input/output, Q4/Q6, reference and 25-turn run](speech-haru.md) | Native BF16 works; mixed success on quiz and AI speech |
| Speech conversation: LiquidAI | [Every LFM2/2.5/3 historical input/output](speech-lfm.md) | Native CPU and GPU |
| Speech conversation: Qwen | [Chelsie and Ethan recovered audio and transcript](speech-qwen.md) | Native NF4/FP16 output, some original inputs not recovered |
| Speech models blocked | [Rush v1.9, Mini-Omni2, MiniCPM-o-4.5](speech-blocked.md) | No verified native output |
| New corrective speech + ~3-minute speech | [All subsequent exact model/turn links](speech-supplementary.md) | 18 LFM corrected native replies, Haru six-Heart retest, 4 long-form model outputs |
| Speech translation / TTS | [Actual source, expected text, emitted model text, ASR and audio](translation.md) | Three matched translation models, cascade and 28 corrective outputs |
| Music | [All 28 original songs: exact caption, original input lyrics, settings and actual output](music.md) | 16 initial + 6 Q8 retests + 6 long-form |
| Image and world generation | [All 101 exact case inputs and native output links](image-world.md) · [machine-readable ledger](image-world-cases.json) | 91/101 native cases verified |
| Correct model usage | [Source/API audit](../input-output/speech-usage-audit.md) · [retest results](../paired-audit/retest-status.md) | Correctness and remaining caveats |
| Independent quality | [Quality audit results and evidence](../quality-audit/README.md) | Automated scoring; human MOS not done |

These links open GitHub files directly. **No local workspace needed.** Every historical row preserves its status and exact retained source/output. The 164 historical conversation rows include failure/ASR-only rows, not 164 successful generations. Additional corrective and long-form records are separately linked, not double-counted. Historical source WAV hashes and [evidence index](../evidence-index.csv) identify the original files; MP3 copies are listening encodes. No model weights, authentication tokens or private recordings are included.

## 2. Native speech-to-speech by model

The principal controlled six-turn benchmark uses the exact same [Kokoro Heart teacher input WAVs and prompts](../../evidence/matched-heart-and-mandarin/) (43.477s of synthetic female speech). The user wanted a female teacher asking questions and a male student replying. Only user preference and documented native voice choices establish a voice setting; no pitch-based gender guarantee. Examples of the actual six spoken input scripts:

1. Good morning! Let's start our environmental science quiz. Why is the natural environment important to people and other living things?
2. Now explain climate change. What human activity is mostly responsible for recent global warming, and what is one effect we can see?
3. What happens when plastic waste enters the ocean? Explain one harmful effect and one way to reduce that pollution.
4. Why is biodiversity important for a healthy ecosystem? Give me one reason and one example of how we can protect it.
5. Let's talk about conservation. What are two simple ways to save water and energy at home?
6. Last question. What three practical changes are you going to make in your daily routine to protect the environment?

The spoken WAVs, not these printed words, are the actual model inputs. Separate phone dialogues, student/teacher role inversions, long presentations, bookshop and tourism tests remain visible in their own records.

| Actual model / runtime | What was fed to the model | Actual output / evidence | Was it used correctly? |
|---|---|---|---|
| EdgeIn-Omni-2B official BF16 CPU / FP16 T4 | English phone, reasoning, memory and environmental audio; Mandarin probes; six identical female Heart inputs | 6/6 matched native replies, 82.88s native / 79.57s compute; [actual mixed call](../../audio/speech/EdgeIn_Kaggle_Heart_120s.mp3), [every reply](speech-edgein.md). 4-minute revised mix has 10 native answers, 100.24s native; [corrected mix](../../audio/speech/EdgeIn-4min-corrected-female-teacher-male-student.mp3). | Official audio→audio API, but fixed native output voice; pitch/formant changes in corrected mix are postprocessing, not native voice selection. English and Chinese tested; no Hindi/Bengali claim. |
| Rush M1 v0.3.0 compatibility | Synthetic spoken English phone and same six Heart questions; native talker tests Vivian, Serena, Ryan, Aiden | 6/6 T4, 95.52s native /190.94s talker compute; [Ryan matched call](../../audio/speech/Rush_Kaggle_Ryan_Heart_120s.mp3), [all exact tests](speech-rush.md). | Genuine learned M1 hidden bridge and named talker; experimental compatibility, **not official Rush v1.9** or proven live duplex. Ryan preferred by owner. |
| Haru-4B BF16 / Q4/Q6 local | Heart/Serena/Michael synthetic references, same six spoken quiz questions, distinct bookshop 25-turn dialogue | [25/25 final bookshop native replies](../../audio/speech/Haru-4B-native-120s.mp3); 124.80s native, 209.11s compute, 2.24% independent ASR WER vs emitted text. [Every historical turn](speech-haru.md); [corrective Heart retest](../paired-audit/retest-status.md#haru-4b--completed-corrective-six-heart-run-29-dec-2026) 5/6 audible, only one reasonably complete. | Earlier fixed response window was inadequate; repaired official character card/reference/adaptive window and strict load. T4 BF16 emulated, not native BF16 hardware. Q4 degraded speech; Q6 better but not consistently intelligible. No guarantee of naturalness. |
| Qwen2.5-Omni-3B selective NF4 thinker / native FP16 decoder | English spoken phone dialogue, Chelsie and Ethan native speaker selection; original per-turn source WAV bytes not recovered | 6/6 Chelsie, 9.56 GiB peak, [2-min Chelsie](../../audio/speech/Qwen-Chelsie-phone-120s.mp3), [short Ethan](../../audio/speech/Qwen-Ethan-native.mp3), [recovered actual ASR](speech-qwen.md). | Genuine native audio; higher-precision long generation OOM. Correct canonical Qwen audio system message and native speaker API needed on future same-input retest; exact historical input/settings not fully auditable. |
| LFM2-Audio-1.5B Q8 local + official FP32 T4 | Spoken tourism and environment tests, later exact six Heart questions | CPU tourism 68.32s native/80.55s; corrected GPU 6/6, 109.28s/150.39s; [older exact pairs](speech-lfm.md), [new direct native outputs](../paired-audit/lfm-corrective-input-output.md). | Earlier turn resets/trimmed repetition in mix disclosed. New official stateful interleaved API, exact BF16 weights promoted to FP32 for T4; no voice substitution. |
| LFM2.5-Audio-1.5B Q4 local + official FP32 T4 | Same tourism and environmental spoken fixtures, then six Heart inputs | CPU tourism 103.72s/83.22s; corrected GPU 6/6, 103.84s/131.90s; [all pairs](speech-lfm.md), [new outputs](../paired-audit/lfm-corrective-input-output.md). | Official GGUF/interleaved audio; earlier malformed turn reset disclosed; English-only chat, no proven gender selector. |
| LFM3-Audio-2B Q4 local + official FP32 T4 | Stateful male student environment inputs, then common Heart teacher audio | CPU 76.80s/171.07s; corrected GPU 6/6, 120.08s/124.83s; [all pairs](speech-lfm.md), [new outputs](../paired-audit/lfm-corrective-input-output.md). | Genuine official audio chat; TTS voice settings do not prove chat voice settings. English chat distinct from ASR/translation support. |
| Rush v1.9 / Mini-Omni2 / MiniCPM-o-4.5 AWQ | Planned same spoken quiz | **None**: v1.9 frontend/projector mismatch; Mini-Omni2 checkpoint unavailable to run; MiniCPM weights loaded but native decoder missing/mismatched. [Blocked records](speech-blocked.md). | Need exact matching upstream components. No fake native outputs, no replacement TTS. |

For the LFM corrective benchmark first audio-code latency is not first audible latency; actual waveform-available seconds and independent ASR are published in [the exact retest](../paired-audit/lfm-corrective-input-output.md). Models don't all run on identical hardware and decoding settings in earlier experiments. 

### Exact 3-minute AI speech benchmark

One shared set of 12 original [spoken inputs with exact text and SHA](../ai-3min/inputs/prompts.json), [actual WAVs](../ai-3min/inputs/README.md). The first six prompts cover AI basics, learning, applications, limitations, responsible use and future; extra sections only for short native output. Example prompt 01: “Begin a clear spoken presentation about artificial intelligence for a general audience. Explain what AI is and give a simple everyday example. Speak naturally, in English, for about thirty seconds. Do not ask me a question.”

| Actual model | Exact used sections, text and every actual reply | Model-only speech (not padded) | Quality caveat |
|---|---|---|---|
| EdgeIn-Omni-2B FP16 | [01–09, all native outputs and independent ASR](../ai-3min/edgein-omni-2b.md) | [178.88s](../../audio/speech/ai-3min/edgein/EdgeIn_English_AI_178.88s.mp3) | Asked follow-up despite instruction; 0.61% ASR disagreement vs emitted text |
| Rush M1 Ryan | [01–06 exact and actual native output](../ai-3min/rush-m1.md) | [249.52s full](../../audio/speech/ai-3min/rush-m1/Rush_M1_full_249.52s.mp3), [167.60s excerpt](../../audio/speech/ai-3min/rush-m1/Rush_M1_first_four_167.60s.mp3) | Over target; excerpt is complete first four sections, not a forced 180s |
| LFM2.5 Q4_0 official | [01–06 exact and actual native output](../ai-3min/lfm25-q4_0.md) | [239.24s full](../../audio/speech/ai-3min/lfm25-q4_0/LFM25_Q4_English_AI_239.24s.mp3), [199.80s first five](../../audio/speech/ai-3min/lfm25-q4_0/lfm25_first5_199.80s.mp3) | Section 03 partial tokenizer failure; resume reset recorded |
| Haru-4B BF16 | [01–12 exact, all native outputs and ASR](../ai-3min/haru-4b.md) | [159.87s](../../audio/speech/ai-3min/haru/Haru_AI_English_native_speech_159.87s.mp3) | 20.13s short; section 02 echoed reference, other weak responses; 4.48% ASR disagreement |

Only English was generated for these four models. Bengali and Hindi support was not established for the conversational task, so omitted, not replaced. All four produced actual outputs; not all are successful 180s length or content benchmarks.

## 3. Speech translation, TTS, and earlier text cascades

Actual shared source: [six Mandarin source WAVs and exact text/reference manifest](../../evidence/matched-heart-and-mandarin/translation/mandarin_manifest.json), total 104.8167s. Output is English. First source begins “环境对每一个人都很重要。干净的空气、清洁的水和肥沃的土壤让人们能够健康地生活。” Full exact source and actual entire output are in [translation case report](translation.md), not just an expected translation.

| Actual model | Input and settings | Actual generated result |
|---|---|---|
| SeamlessM4T-v2-Large FP16 T4 | 6 Mandarin WAVs → English; official S2ST | [89s mix, 87.36s native](../../audio/translation/SeamlessM4T_v2_Mandarin_to_English_89s.mp3), generation 17.51s, worker 98.26s, F1 .66321; omissions. [All 24 speaker/beam corrective outputs and ASR](../paired-audit/translation-corrective-retest.md) |
| SeamlessStreaming FP16 T4 | same 6 input WAVs → English, streaming architecture | [120s listening mix, 100.325s native](../../audio/translation/SeamlessStreaming_Mandarin_to_English_120s.mp3), worker 224.36s, F1 .62966; omissions. Offline total not live latency. |
| LIVoice-Simul-4B CPU INT4/INT8 | same 6 Mandarin WAVs → English; short multilingual translation earlier | [120s listening, 124.44s native](../../audio/translation/LIVoice_Simul_4B_Mandarin_to_English_120s.mp3), worker 7615.39s, F1 .74894, **meaning reversal faucet ON/OFF**. [Older short native tests](../paired-audit/livoice-smoke/README.md) |
| LIVoice-Simul-0.6B | EN↔ZH translation requested | No standalone verified official checkpoint/output at checkpoint. Not conversational same-language S2S. |
| Kokoro-82M | Original bilingual English/Hindi script → synthetic speech, Heart/Michael fixtures for other tests | [120s bilingual conversation](../../audio/baselines/Hindi-English-2-minute-conversation-Kokoro.mp3), 51.16s CPU. TTS only, not dialogue intelligence. |
| Chatterbox Multilingual V3 | Exact original bilingual prompts → synthetic speech | [13.9s comparison](../../audio/baselines/Chatterbox-V3-Hindi-English-comparison.mp3), 112.83s CPU, then [4 explicit V3 corrective outputs](../paired-audit/translation-corrective-retest.md). Hindi quality issues. |
| Marian | Text translated from earlier Hindi/English script | Changed ₹1,200 to ₹1,000 and omitted sentence. [Exact source/output cascade](../paired-audit/translation-input-output.md). |
| NLLB-200 | Transcribed source text → translated text | Preserved 1200 and 1800 better in English→Hindi; reverse weak. [Exact pairs](../paired-audit/translation-input-output.md). |
| Whisper direct translation + TTS | Hindi audio → translated English text → synthesized speech | [Experimental audio](../../audio/baselines/Experimental-automatic-Hindi-English-translation.mp3). Improved some facts, mistranslated others; not standalone native S2S. |

M4T-v2/Streaming have documented Hindi/Bengali directions; matched HI/BN↔EN still pending. LIVoice translation directions covered EN/ZH/JA/KO, not HI/BN. Corrective M4T source WAV hashes, 16kHz resample, strict weights and native output confirmed; speaker switch changed acoustic voice, not emitted text/units. [Exact corrective settings](../paired-audit/translation-corrective-retest.md). Text output is not the same as audio recognition or desired reference.

## 4. Original music: all 28 outputs

[Every exact caption and full original lyric alongside actual generated song, per checkpoint/language](music.md).

| Actual checkpoint | Inputs / language | Output | Usage and conclusion |
|---|---|---|---|
| ACE-Step 1.5 Turbo Q8_0 | Original rain/paper-boat/hope lyrics and style; AR BN EN FR HI KO TA | 7/7, 30s each, 9.22s average | Correct native text-to-music 8 steps, explicit language, fastest measured short-song draft |
| ACE-Step 1.5 XL Q8 DiT | Same short HI BN TA concept and captions; later original 3min EN HI BN | 3/3 short + 3/3 long | 12.17–21.55s/30s, best predicted Indian-language aesthetics, 180s each long form |
| ACE Music v1 Flash Q4_0 then Q8_0 | Original EN HI JA ES short captions/lyrics; EN/HI long form | 4/4 initial, 4/4 corrective, 2/2 long | Low precision supported; retest Q8, explicit language. Bengali not verified/supported in chosen route. |
| MITYuE2 / YuE2-3B Q4 + F16 VAE then Q8 with full planning | EN/ZH original lyrics, later EN long-form | 2/2 original, 2/2 corrective, 1/1 long | Native lyrics/style score planning, full CoT correction. HI/BN unsupported; no imitation of existing songs. |

All six three-minute actual generated songs (original concept **Lantern in the Courtyard**):

| Model | Language | Exact original input / request / settings | Actual output |
|---|---|---|---|
| ACE-Step XL Q8 | English | [Exact](../ai-3min/music-results/ace_xl_180s_en.json) | [180.00s](../../audio/music/ai-3min/ace_xl_180s_en.mp3) |
| ACE-Step XL Q8 | Hindi | [Exact](../ai-3min/music-results/ace_xl_180s_hi.json) | [180.00s](../../audio/music/ai-3min/ace_xl_180s_hi.mp3) |
| ACE-Step XL Q8 | Bengali | [Exact](../ai-3min/music-results/ace_xl_180s_bn.json) | [180.00s](../../audio/music/ai-3min/ace_xl_180s_bn.mp3) |
| Flash Q8 | English | [Exact](../ai-3min/music-results/flash_q8_180s_explicit_en.json) | [179.80s](../../audio/music/ai-3min/flash_q8_180s_explicit_en.mp3) |
| Flash Q8 | Hindi | [Exact](../ai-3min/music-results/flash_q8_180s_explicit_hi.json) | [179.36s](../../audio/music/ai-3min/flash_q8_180s_explicit_hi.mp3) |
| YuE2 Q8 full CoT | English | [Exact](../ai-3min/music-results/yue2_q8_180s_cot_full_en.json) | [184.00s](../../audio/music/ai-3min/yue2_q8_180s_cot_full_en.mp3) |

Initial 16 original WAVs verified finite/non-silent; independent Whisper large-v3 full mix and Demucs stem diagnostic, MMS Indic 7/7, AudioBox 17/17 including Haru, SongEval 16/16. Some clipping/near-full-scale samples. SongEval XL matched HI/BN/TA mean 3.958 vs Turbo 3.539; AudioBox CE 7.951 vs 7.700. Hindi lyric diagnostics favored XL, Bengali favored Turbo, Tamil mixed. None of these substitutes for singing-capable ASR or blind bilingual human listening. [Full metrics](../quality-audit/README.md), [corrective Q8 evidence](../paired-audit/music-q8-corrective.md).

## 5. Image generation and world models

[Every exact input prompt/source image, seed/settings, and actual native PNG/video for all 101 requested cases](image-world.md). [Original notebook](../../reproducibility/image-world-benchmark/Consolidated_101_Kaggle.ipynb).

| Actual model | Input and method | Actual output | Status |
|---|---|---|---|
| MOSS community merged 4-step Q4_0 | 20 text prompts + 15 image+prompt edits (five source images), seed42, Euler, CFG1, 4 steps, 512×512, edit strength .55 | 35 native PNGs, exact SHA | **35/35** |
| MOSS Base UD-Q4_K_XL | 8 text + 15 image edits, same paired settings except 50 steps and CFG3 | 23 native PNGs, exact SHA | **23/23** |
| SeFi-Image 1B Turbo | 11 exact text prompts; 4 steps, CFG1, seed42, 1024², T4×2 compatibility FP16 text / FP32 DiT/VAE | 11 native PNGs, ~18–22s generation, pseudo-text/grid artifacts | **11/11** |
| SeFi-Image 1B Base | 12 exact prompts; 50 steps, CFG4, seed42, 1024², same explicit compatibility | 12 native PNGs; ~397s in initial recovered Base samples, cleaner subjective appearance | **12/12** |
| FlashWorld | 5 original text + camera paths, 5 text+reference image + camera paths, pinned original weights on T4 FP16 compatibility | 10 native 704×480 ~23.07s videos, 50 views, 10 native SPZ and PLY scene SHA verified; median 100.27s generation/render/export | **10/10**; raw 3D binaries not in GitHub, backed up separately |
| Seoul World Model v1 | 10 exact street-view reference/trajectory cases, baseline shape 1280×704/149 frames, 10fps, seed42, 35 steps×2 chunks, guidance7 | No generated MP4. Sixth T4 attempt achieved full warp and exactly one scheduler step 527.82s, projected 10h16m denoising/video. | **0/10**, blocked on practical hardware/runtime |
| **Overall** | | | **91/101 (90.1%) verified** |

For every case the new case ledger links exact prompt, source image if available, actual artifact, and original generation evidence; native output is not replaced with synthetic example. MOSS community paired median 9.049s vs Base 96.394s, median per-case 10.84× including model load (different checkpoint/precision/steps). SeFi Base visually cleaner than Turbo, not a blind ranking. FlashWorld correct native scene path includes documented source patch; SPZ/PLY hashes were checked, not downloadable from GitHub as raw large files. Seoul's original CUDA/BF16 route expects H100 80GB and authorized mandatory guardrail. The [T4 attempt log](../../reproducibility/image-world-benchmark/seoul-t4-candidate/ATTEMPT6_RUNTIME.md) and [TPU diagnostic notebook](../../reproducibility/image-world-benchmark/seoul-tpu/Seoul_Kaggle_TPU.ipynb) record exactly what did/did not run. TPU notebook has not produced any video and requires genuine port work. No guardrail bypass or fake inference.

## 6. Best model by actual measured use case

| Need | Best measured or preferred choice | Caveat |
|---|---|---|
| Low-resource local voice speed | LFM2.5 Q4 (103.72s audio in 83.22s CPU) | Factual/repetition weaknesses |
| Matched GPU native dialogue speed | EdgeIn (82.88s in 79.57s) | Fixed voice; user dislikes some samples |
| Preferred male conversational voice | Rush M1 Ryan | User preference, not human blind score; v1.9 not proven |
| Same-input LFM GPU comparison | LFM3 (120.08s in 124.83s, ASR disagreement 3.22%) | Not identical model size, no MOS |
| Strong long native dialogue example | Haru repaired 25-turn bookshop | Different prompt; matched quiz partial |
| AI 3-min closest target | EdgeIn 178.88s | Not all content constraints followed |
| Translation speed | SeamlessM4T-v2 (17.51s T4) | Output omissions; HI/BN matched test absent |
| Translation lexical overlap | LIVoice 4B (F1 .749) | Severe semantic reversal; much slower CPU, no overall win |
| Music generation speed | ACE-Step Turbo Q8 (9.22s/30s avg) | One test per language |
| Indian-language predicted music aesthetics / 3-min coverage | ACE-Step XL Q8 (HI/BN/TA predicted metrics; EN/HI/BN long songs) | No human MOS winner |
| Paired image generation speed | MOSS community 4-step (10.84× paired median speedup) | Not isolated precision/step comparison |
| SeFi sample visual cleanliness | SeFi Base | Subjective, slower |
| Verified 3D scene generation | FlashWorld | No successful Seoul comparator |

## 7. Remaining work (not hidden by report)

1. **Seoul:** ten full output videos; H100-class native route or validated complete TPU port, authorized guardrail, run true 1280×704/149-frame cases. TPU diagnostic only provided, no full native TPU claim.
2. **Speech:** official Rush v1.9, Mini-Omni2 and MiniCPM-o-4.5 native output blockers. Retest matched six Heart prompts on Qwen with official speaker API; Haru repaired six Heart run still partial; voice naturalness and gender perception need real listener evaluation.
3. **LIVoice 0.6B:** standalone weights not verified at cutoff; no substitute. **Hindi/Bengali ↔ English** compare SeamlessM4T-v2 vs Streaming on identical authorized inputs, keep numbers and negation; don't substitute Mandarin for that required task.
4. **Quality:** human blinded speech intelligibility/naturalness scores, singing lyric fidelity by bilingual listeners, blind level-matched music comparison, multi-seed image prompt-adherence and geometry tests. Corrected experiments do not establish global quality winners.
5. **Exact recovery limitations:** old Qwen and some earlier phone fixture bytes unavailable; ASR-derived scripts marked; original large FlashWorld native 3D binary blobs backed up but not hosted in this Git repository; raw Seoul source street images not distributed.

No additional Kaggle GPU runs were launched for this report; monitoring and computation for the completed benchmark were stopped at handoff. The earlier unrelated GitHub PR and WebUniverse projects were deliberately not restarted: [project history](../PROJECT_HISTORY.md) records original four-repo 322 PR work, tera-rrj PR #69 checkpoint (stopped at owner request), and WebUniverse 23/24 calibration handback. Those are historical activities, not a new live repo audit or new model test.

**Primary reproducibility sources:** [Speech API audit](../input-output/speech-usage-audit.md), [paired raw evidence index](../evidence-index.csv), [original audio report](../COMPLETE_AUDIO_MODEL_BENCHMARK.md), [paired audit](../paired-audit/README.md), [quality audit](../quality-audit/README.md), [3-minute originals](../ai-3min/README.md), [consolidated image/world report](../image-world-benchmark/README.md), [runners and notebooks](../../reproducibility/). Exact input and output links above are the authoritative evidence, not impressions about the audio or images.
