# Three-minute music and AI speech: input → output

Only exact inputs and actual output recordings. Pending means no new recording has been verified; older tests are not substituted.

## Original songs — Lantern in the Courtyard

| Model | Language | Exact lyrics and generation input | Native output |
|---|---|---|---|
| ACE-Step 1.5 XL Q8 DiT | English | [Exact actual input](music-results/ace_xl_180s_en.json) | [Listen (180.00s)](../../audio/music/ai-3min/ace_xl_180s_en.mp3) |
| ACE-Step 1.5 XL Q8 DiT | Hindi | [Exact actual input](music-results/ace_xl_180s_hi.json) | [Listen (180.00s)](../../audio/music/ai-3min/ace_xl_180s_hi.mp3) |
| ACE-Step 1.5 XL Q8 DiT | Bengali | [Exact actual input](music-results/ace_xl_180s_bn.json) | [Listen (180.00s)](../../audio/music/ai-3min/ace_xl_180s_bn.mp3) |
| ACE Music V1 Flash Q8 | English | [Exact actual input](music-results/flash_q8_180s_explicit_en.json) | [Listen (179.80s)](../../audio/music/ai-3min/flash_q8_180s_explicit_en.mp3) |
| ACE Music V1 Flash Q8 | Hindi | [Exact actual input](music-results/flash_q8_180s_explicit_hi.json) | [Listen (179.36s)](../../audio/music/ai-3min/flash_q8_180s_explicit_hi.mp3) |
| MITYuE2 / YuE2-3B Q8 | English | [Exact actual input](music-results/yue2_q8_180s_cot_full_en.json) | [Listen (184.00s)](../../audio/music/ai-3min/yue2_q8_180s_cot_full_en.mp3) |

## AI speeches

The identical original spoken prompts ask each model to explain AI, learning from examples, benefits, limitations, responsible use and the future. Additional distinct prompts are used only if the native output is short.

| Model | Language | Exact spoken inputs | Native speech output |
|---|---|---|---|
| EdgeIn-Omni-2B | English | [Exact shared spoken inputs](inputs/README.md) | Pending verified output |
| Rush M1 (compatibility, Ryan) | English | [Exact shared spoken inputs](inputs/README.md) | Pending verified output |
| LFM2.5-Audio-1.5B Q4_0 | English | [Exact shared spoken inputs](inputs/README.md) | [Listen to verified 109.18s partial (3 sections)](lfm25-q4_0.md); remaining sections pending |
| Haru-4B | English | [Exact shared spoken inputs](inputs/README.md) + [male reference](inputs/male_reference.wav) | Pending verified output |

Unsupported target languages omitted. Speech output is the model's own native audio, not the Kokoro input voice; no padding or retiming to claim three minutes.
