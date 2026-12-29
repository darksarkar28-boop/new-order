# Speech-to-speech and speech translation benchmark

**28 December 2026 — Kaggle interactive notebook.** Audio is native model output, not text-to-speech substitution. The conversation tests share six synthetic Kokoro Heart questions for the female teacher (43.477 s); the translation tests share the exact six Mandarin inputs (104.8167 s). The models were assessed separately because conversational agents and translators solve different tasks.

## 1. Speech-to-speech conversation (English)

| Model | Native response completion | Native response audio | Measured performance | Verdict |
|---|---:|---:|---|---|
| EdgeIn-Omni-2B, official T4 FP16 | 6/6 | 82.88 s | 79.57 s inference; 127.08 s worker | Fastest of these two fully completed GPU conversations. Fixed voice; male role not verified. |
| Rush-Omni-2B, experimental M1 v0.3.0 compatibility, T4 FP32 talker | 6/6 | 95.52 s | 190.94 s talker compute, ~249.90 s worker stages | Ryan male native voice matched the requested male student role; more natural for the listener's preference. Not the unverified official newer v1.9. |
| Haru-4B, native GPU test | 3/6 intelligible | 116 s full timeline, including silence | 182.03 s worker | Partial quality failure; two nearly silent replies and incomplete fragments. Later two genuine hosted Heart / Serena samples were short and still weak on relevance. Not recommended for this scenario. |

**Recommendation:** Rush M1 Ryan for male voice/role; EdgeIn for measured speed. Haru did not pass the sustained dialogue quality test. None of these tests establishes production real-time latency on a different hardware platform.

## 2. Native speech translation (Mandarin → English)

| Model/backend | Clips | Native speech | Raw recording | Worker / compute time | Mean lexical F1 (ASR-to-reference) |
|---|---:|---:|---:|---|---:|
| LIVoice-Simul-4B, CPU INT4/INT8 strict staged | 6/6 | 124.44 s | 125.94 s | 7615.39 s worker; 6535.51 s thinker/talker + 1066.41 s decoder | 0.74894 |
| SeamlessM4T-v2-Large, T4 FP16 offline | 6/6 | 87.36 s | 89.16 s | 17.51 s generation; 98.26 s worker incl setup/load | 0.66321 |
| SeamlessStreaming, official T4 FP16 SimulEval | 6/6 | 100.325 s | 102.125 s | 224.36 s worker incl model startup/download/evaluation; not isolated inference | 0.62966 |

All native translation outputs had zero clipped samples. LIVoice's 120.002 s listening version is the original six native outputs with five 0.3 s gaps, speed adjusted slightly (pitch preserving 1.0495×). No synthesized substitute or silent padding. Streaming's 120 s listening version used tempo 0.8510; M4T's original 89.16 s is retained because its output is shorter. The lexical overlap score is a diagnostic and penalizes paraphrases; it is not an accuracy percentage. ASR pronunciation errors may differ from model-generated text.

### Factual review

| Source clip | LIVoice | M4T-v2 | SeamlessStreaming |
|---|---|---|---|
| 1 Environment | Key facts retained | Key facts retained | Opening environment fact weakened; wording broken by pauses |
| 2 Climate change | Conserving energy and using public transport retained | Final conservation advice omitted | Same omission; gas wording misrecognized |
| 3 Plastic pollution | Sea turtles, birds, fish and cleanup advice retained | Sea turtles omitted | Sea turtles omitted; cleanup wording unclear |
| 4 Biodiversity | Pollination, soil and all three conservation measures retained | Core facts and measures retained | Truncates final conservation measures; garbled ASR |
| 5 Water/energy | Preserves 2 L/min and 20 L/10 min, but says turn faucet **on** instead of **off** (material semantic reversal) | Correct tap direction, quantitative example omitted | Correct tap direction, quantitative example omitted; odd closing phrase |
| 6 Three actions | All action and collective-effort closing retained in model text; ASR hears “talk” for “walk” | Collective-effort closing omitted | Collective-effort closing omitted |

**Best translation completeness in this specific benchmark:** LIVoice, with important warning about the faucet instruction. **Best measured practical speed on available Kaggle hardware:** SeamlessM4T-v2. **For genuine streaming architecture:** SeamlessStreaming was tested using official streaming inference, but quality was weaker and the reported elapsed time includes overhead; no direct latency ranking from this run. LIVoice used CPU because T4 does not have native BF16 needed by its documented implementation. The CPU timing cannot be used as a GPU benchmark. No result should be treated as error-free.

The associated verified ZIP contains the six individual native checkpoint archives, full raw WAV, 120-second WAV, and per-turn report. The CSV includes the exact common references and ASR transcripts for direct comparison.
