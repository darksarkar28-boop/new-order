# Three-minute music and AI speech: input → output

All ten requested supported model/language cases now have verified actual output audio. Native duration is measured; Haru fell short of 180 seconds and longer recordings have explicitly labeled listening excerpts. No older tests or other models substituted.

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
| EdgeIn-Omni-2B | English | [Exact nine spoken inputs](edgein-omni-2b.md) | [Listen (178.88s)](../../audio/speech/ai-3min/edgein/EdgeIn_English_AI_178.88s.mp3) · [Per-section exact output](edgein-omni-2b.md) |
| Rush M1 (compatibility, Ryan) | English | [Exact six inputs](rush-m1.md) | [~3 min excerpt (167.60s)](../../audio/speech/ai-3min/rush-m1/Rush_M1_first_four_167.60s.mp3) · [Full native (249.52s)](../../audio/speech/ai-3min/rush-m1/Rush_M1_full_249.52s.mp3) |
| LFM2.5-Audio-1.5B Q4_0 | English | [Exact shared spoken inputs](inputs/README.md) | [~3 min excerpt (199.80s)](../../audio/speech/ai-3min/lfm25-q4_0/lfm25_first5_199.80s.mp3) · [Full native (239.24s)](../../audio/speech/ai-3min/lfm25-q4_0/LFM25_Q4_English_AI_239.24s.mp3) · [Exact input/output](lfm25-q4_0.md) |
| Haru-4B | English | [Exact 12 spoken inputs](haru-4b.md) + [male reference](inputs/male_reference.wav) | [Listen (159.87s; short of target)](../../audio/speech/ai-3min/haru/Haru_AI_English_native_speech_159.87s.mp3) · [Per-section exact output](haru-4b.md) |

Unsupported target languages omitted. Speech output is the model's own native audio, not the Kokoro input voice; no padding or retiming to claim three minutes.
