# Speech-to-speech: exact historical test pairs by actual checkpoint

The complete historical set contains 164 recorded rows (including blocked attempts, inferred ASR, short probes, and mixed-call recoveries), grouped into model/test suites. These are copied from the [verified historical pairing CSV](../input-output/speech-pairings.csv), not newly inferred. Empty information is labeled as not retained. The original [full evidence report](../input-output/speech-input-output.md) includes extra notes, timing and source details. Each source input was audio where indicated; synthetic callers are not the tested model. Independent ASR is fallible and distinct from model-emitted text. Historical role mixes and adjusted listening copies are not raw native voices.

## Rush-Omni-2B v1.9 — blocked-native

### Turn attempt

- **Input transcript:** Not retained.
- **Input audio:** Not retained.
- **Model-emitted reply:** Not retained / not generated.
- **Independent output ASR:** Not available.
- **Actual output:** Not retained.
- **Status:** blocked, no verified output. Upstream explicitly says required rush_audio_frontend helper absent, prior published M1 projector incompatible.
- **Evidence:** [Source record](../../reports/COMPLETE_AUDIO_MODEL_BENCHMARK.md).


## Mini-Omni2 — blocked-native

### Turn attempt

- **Input transcript:** Not retained.
- **Input audio:** Not retained.
- **Model-emitted reply:** Not retained / not generated.
- **Independent output ASR:** Not available.
- **Actual output:** Not retained.
- **Status:** blocked, no verified output. Checkpoint unavailable in original execution; no actual audio.
- **Evidence:** [Source record](../../reports/COMPLETE_AUDIO_MODEL_BENCHMARK.md).


## MiniCPM-o-4.5 AWQ — blocked-native

### Turn attempt

- **Input transcript:** Not retained.
- **Input audio:** Not retained.
- **Model-emitted reply:** Not retained / not generated.
- **Independent output ASR:** Not available.
- **Actual output:** Not retained.
- **Status:** blocked, no verified output. Weights loaded but matched CosyVoice2 decoder unavailable/mismatched; no native completed call.
- **Evidence:** [Source record](../../reports/COMPLETE_AUDIO_MODEL_BENCHMARK.md).

