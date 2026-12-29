# Three-minute music and AI speech: input → output

Only exact inputs and actual output recordings. Pending means no new recording has been verified; older tests are not substituted.

## Original songs — Lantern in the Courtyard

| Model | Language | Exact lyrics and generation input | Native output |
|---|---|---|---|
| ACE-Step 1.5 XL Q8 DiT | English | [Exact input](music-inputs/ace_xl_en.json) | Pending verified output |
| ACE-Step 1.5 XL Q8 DiT | Hindi | [Exact input](music-inputs/ace_xl_hi.json) | Pending verified output |
| ACE-Step 1.5 XL Q8 DiT | Bengali | [Exact input](music-inputs/ace_xl_bn.json) | Pending verified output |
| ACE Music V1 Flash Q8 | English | [Exact input](music-inputs/flash_en.json) | Pending verified output |
| ACE Music V1 Flash Q8 | Hindi | [Exact input](music-inputs/flash_hi.json) | Pending verified output |
| MITYuE2 / YuE2-3B Q8 | English | [Exact input](music-inputs/yue2_en.json) | Pending verified output |

## AI speeches

The identical original spoken prompts ask each model to explain AI, learning from examples, benefits, limitations, responsible use and the future. Additional distinct prompts are used only if the native output is short.

| Model | Language | Exact spoken inputs | Native speech output |
|---|---|---|---|
| EdgeIn-Omni-2B | English | [Exact shared spoken inputs](inputs/README.md) | Pending verified output |
| Rush M1 (compatibility, Ryan) | English | [Exact shared spoken inputs](inputs/README.md) | Pending verified output |
| LFM2.5-Audio-1.5B Q4_0 | English | [Exact shared spoken inputs](inputs/README.md) | Native inference running; pending full verified output |
| Haru-4B | English | [Exact shared spoken inputs](inputs/README.md) + [male reference](inputs/male_reference.wav) | Pending verified output |

Unsupported target languages omitted. Speech output is the model's own native audio, not the Kokoro input voice; no padding or retiming to claim three minutes.
