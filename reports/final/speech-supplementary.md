# Speech-to-speech: exact historical test pairs by actual checkpoint

The complete historical set contains 164 recorded rows (including blocked attempts, inferred ASR, short probes, and mixed-call recoveries), grouped into model/test suites. These are copied from the [verified historical pairing CSV](../input-output/speech-pairings.csv), not newly inferred. Empty information is labeled as not retained. The original [full evidence report](../input-output/speech-input-output.md) includes extra notes, timing and source details. Each source input was audio where indicated; synthetic callers are not the tested model. Independent ASR is fallible and distinct from model-emitted text. Historical role mixes and adjusted listening copies are not raw native voices.

## Subsequent corrective and long-form runs (not counted in 164 historical rows)

- [Haru repaired six-Heart actual inputs and native outputs](../paired-audit/retest-status.md#haru-4b--completed-corrective-six-heart-run-29-dec-2026): 5/6 audible; only one reasonably complete, two partial, three failed. Retain silence and imperfect raw outputs.
- [LFM2, LFM2.5, LFM3 official FP32 stateful retest](../paired-audit/lfm-corrective-input-output.md): 18/18 actual native replies, original source and output paired with emitted text and independent ASR.
- [Three-minute shared AI spoken prompts and original WAVs](../ai-3min/inputs/README.md); [exact prompt manifest](../ai-3min/inputs/prompts.json).
- [EdgeIn official FP16, 9 sections](../ai-3min/edgein-omni-2b.md), [Rush M1 Ryan, 6 sections](../ai-3min/rush-m1.md), [LFM2.5 official Q4, 6 sections including one partial](../ai-3min/lfm25-q4_0.md), [Haru official BF16, 12 sections](../ai-3min/haru-4b.md). Every per-section input, listening output and available emitted text/ASR is in those reports. No unsupported Hindi/Bengali substitution.
- [Correct native API and voice audit](../input-output/speech-usage-audit.md), [updated corrective ledger](../paired-audit/retest-status.md).
