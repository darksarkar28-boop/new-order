# Complete paired input/output audit — 29 December 2026

**Start here.** The previous summary did not expose the actual input and output of every recorded test beside each other. This revised audit contains paired test rows, independently recognized audio, exact sources where recovered, and a separate correctness-of-use assessment.

| Section | What you can inspect |
|---|---|
| **[Speech-to-speech, all recoverable tests](../input-output/speech-input-output.md)** | 164 recorded rows across 26 suites: input script (or independent source ASR), actual model-emitted reply text, independent output ASR, input and output listening links, timing, status. |
| [Speech pairings CSV](../input-output/speech-pairings.csv) | Machine-readable rows, file and archive identifiers, original WAV checksums and direct links. |
| **[Speech translation and TTS — all recoverable cases](translation-input-output.md)** | Every shared Mandarin input and 18 native translation results, older English→Chinese smoke, 8 native EN output variants, all 12 Hindi/English cascade turns and TTS/translation text. |
| [Matched translation pairings CSV](translation-pairings.csv) | Exact source Mandarin/reference, actual model text where available, independent ASR and links. |
| **[Music generation — all 16 exact original prompts, lyrics and outputs](music-input-output.md)** | Each actual song prompt and lyrics, audio, source hashes, timing, generated vocal ASR, instrumental/music quality metrics, specific usage diagnosis. |
| [Music pairings CSV](music-input-output.csv) | All 16 original song records. |
| **[Official model usage audit](../input-output/speech-usage-audit.md)** | What was genuinely native, wrong/incomplete settings, precision/voice constraints, and specific publisher API references. |
| **[Corrective Kaggle retests (actual new outputs and status)](retest-status.md)** | Actual Haru results plus in-progress/remaining retests, direct source/output links. |
| [All previously recovered exact WAV checksums and direct audio](direct-audio-index.csv) · [older recovered recordings](historical-audio-index.csv) | Every listed GitHub MP3 can be opened directly without ZIP extraction. Original bytes remain separately in the existing evidence ZIPs where available. |
| [Earlier model benchmark and winner summary](../COMPLETE_AUDIO_MODEL_BENCHMARK.md) | Overall leaders and future research. Not a replacement for the actual paired evidence. |

## Important distinctions

- Input text describes the words originally spoken by a synthetic fixture or in an independent ASR transcription. Native speech-to-speech receives **audio**, not a text rewrite. If no exact input waveform or original transcript was retained, the report says so. Mixed-call ASR segments are not proof of original speaker identity.
- Actual emitted model text and independent ASR are different. Speech translation models have source, expected reference and actual output (which can be wrong). Text-only Marian/NLLB/Whisper stages are not native speech-to-speech.
- The 16 songs use exact original lyrics and prompts; the music itself is the native output. Singing ASR is only a diagnostic. Do not infer a definitive singing transcription or human preference from an automated ASR model.
- A model that failed to load or lacked a decoder has **no native output**. A missing input is not fabricated. A recording with robotic voice or factual errors remains in the archive, rather than replacing audio and falsely claiming improvement.
- Direct MP3 files are listening copies. Existing raw WAV checksums, model version and source commit are preserved. Public FLEURS read-speech fixtures are attributed to the CC BY 4.0 dataset; all generated song and synthetic-source recordings are original. Check upstream model licenses before redistribution/commercial use. No model weights or credentials are included.

## Current judgment

For the **matched six Heart quiz**, EdgeIn's genuine native output answered the questions best among fully proven runs on the same prompts (fixed voice, no confirmed male selector); Rush M1's Ryan is the preferred male-sounding output, with compatibility-version caveat. Haru's corrected new test produced 5/6 audible replies but factual/role failures. The 25-turn Haru bookshop result has good independent ASR agreement but answers a different task. LFM official stateful retest must finish before a new apples-to-apples claim. Qwen and other historical recordings remain individually inspectable.

For translation, SeamlessM4T-v2 remains measured fastest, but LIVoice has greater lexical overlap and a critical semantic reversal; neither is the definitive accuracy or voice winner. Earlier default-M4T settings were valid but under-tested. For music, Turbo is measured fastest and XL wins automated Indian-language aesthetics, not human MOS. Flash Q4 and YuE2 Q4/cot-off were supported quality-constrained modes, not proven misuse; Q8/full-planning retest is explicitly a controlled experiment.

**No universal best model or guaranteed natural voice exists in these data.** See the linked correction ledger for actual results, not just promises.
