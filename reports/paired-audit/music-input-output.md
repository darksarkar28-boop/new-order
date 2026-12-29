# Music generation: paired input → native output audit (16 completed original songs)

**Historical test:** 28 Dec 2026, Kaggle interactive Tesla T4, one GPU in a T4×2 session. **Audit:** 29 Dec 2026. Every record below is joined by the original WAV basename, and all 16 original lyric strings cross-match the stored generation/ASR metadata. This is not a fresh generation. These inputs were newly written original lyrics, not existing music. Each task takes style text and original lyrics; it produces native generated audio, not a speech transcript. No guide melody, existing recording or voice reference was supplied. Voice/gender was requested by the style text, not verified as identity-controlled timbre.

## Read this first

- The **input** is the complete text prompt and lyrics supplied to that model. The **output** is the model's native music recording; click the GitHub MP3 listening copy. The saved original 48 kHz stereo WAV digest is listed per case. MP3 is a compressed copy, not a different generation.
- Whisper large-v3 full-mix and Demucs-isolated vocal recognizer texts are the exact **published** independent ASR hypotheses. These are diagnostic approximations, not authoritative sung lyrics; music/singing and Demucs artifacts can confuse speech ASR. The stored diagnostic JSON explicitly caps texts at 500 characters. For capped hypotheses, the report reproduces the entire available 500-character text and labels it truncated; the remaining raw ASR text is not preserved in the published diagnostic file. The full-reference CER uses the entire original computed hypothesis and can exceed 100%. MMS forced-language speech ASR is shown for all seven Indic cases where actually run.
- One prompt/seed per language, 30-second fixed clips for Turbo/XL/Flash and variable native-length YuE2, not controlled across all families. Full-lyrics CER penalizes omitted lines, including lines that simply did not fit. Scores are diagnostic, not human-validated lyric accuracy. SongEval and AudioBox are neural predictions; human listening votes were **zero**. True peak and clipped/near-full-scale counts come from saved originals; no destructive edits. No measured relationship between quantization and a specific perceived robotic vocal quality is established.
- Exact sources: [notebook, cell 2](../../reproducibility/Music_Haru_Kaggle_Server_Fix.ipynb), [generation metadata](../music-per-sample.json), [Whisper diagnostics](../quality-audit/lyric-asr-diagnostics.json), [MMS diagnostic](../quality-audit/mms-indic-stem-asr.json), [quality audit JSON](../quality-audit/music_quality_audit.json), [full quality report](../quality-audit/README.md), [original WAV inventory](../original-wav-inventory.csv).

## Per-sample summary

| Test | Model | Native length | Generation wall | Whisper mix / stem CER | MMS stem CER | SongEval mean /5 | AudioBox CE / PQ | Audio |
|---|---|---:|---:|---:|---:|---:|---:|---|
| ace_step_ar | ACE-Step 1.5 Turbo Q8_0 GGUF | 30.00 s | 8.38 s | 33.02% / 33.96% | not tested | 3.33 | 7.93 / 8.60 | [Play MP3](../../audio/music/ace_step_ar.mp3) |
| ace_step_bn | ACE-Step 1.5 Turbo Q8_0 GGUF | 30.00 s | 7.75 s | 52.94% / 54.90% | 50.98% | 3.56 | 7.63 / 8.29 | [Play MP3](../../audio/music/ace_step_bn.mp3) |
| ace_step_en | ACE-Step 1.5 Turbo Q8_0 GGUF | 30.00 s | 15.59 s | 4.94% / 12.35% | not tested | 3.88 | 7.99 / 8.62 | [Play MP3](../../audio/music/ace_step_en.mp3) |
| ace_step_fr | ACE-Step 1.5 Turbo Q8_0 GGUF | 30.00 s | 8.33 s | 0.00% / 0.00% | not tested | 3.49 | 7.93 / 8.46 | [Play MP3](../../audio/music/ace_step_fr.mp3) |
| ace_step_hi | ACE-Step 1.5 Turbo Q8_0 GGUF | 30.00 s | 8.07 s | 58.33% / 59.26% | 68.52% | 3.53 | 7.79 / 8.41 | [Play MP3](../../audio/music/ace_step_hi.mp3) |
| ace_step_ko | ACE-Step 1.5 Turbo Q8_0 GGUF | 30.00 s | 8.02 s | 69.23% / 69.23% | not tested | 3.58 | 7.84 / 8.49 | [Play MP3](../../audio/music/ace_step_ko.mp3) |
| ace_step_ta | ACE-Step 1.5 Turbo Q8_0 GGUF | 30.00 s | 8.40 s | 46.21% / 50.00% | 43.18% | 3.53 | 7.68 / 8.28 | [Play MP3](../../audio/music/ace_step_ta.mp3) |
| ace_xl_bn | ACE-Step 1.5 XL Turbo Q8 DiT GGUF | 30.00 s | 12.17 s | 56.86% / 59.80% | 55.88% | 3.97 | 7.89 / 8.49 | [Play MP3](../../audio/music/ace_xl_bn.mp3) |
| ace_xl_hi | ACE-Step 1.5 XL Turbo Q8 DiT GGUF | 30.00 s | 21.55 s | 53.70% / 51.85% | 54.63% | 3.70 | 7.99 / 8.58 | [Play MP3](../../audio/music/ace_xl_hi.mp3) |
| ace_xl_ta | ACE-Step 1.5 XL Turbo Q8 DiT GGUF | 30.00 s | 13.31 s | 48.48% / 43.94% | 52.27% | 4.20 | 7.97 / 8.39 | [Play MP3](../../audio/music/ace_xl_ta.mp3) |
| flash_en | ACE Music V1 Flash Q4_0 GGUF | 30.00 s | 34.10 s | 8.64% / 8.64% | not tested | 3.91 | 8.06 / 8.43 | [Play MP3](../../audio/music/flash_en.mp3) |
| flash_es | ACE Music V1 Flash Q4_0 GGUF | 30.00 s | 32.86 s | 32.81% / 342.19% | not tested | 3.67 | 7.50 / 8.31 | [Play MP3](../../audio/music/flash_es.mp3) |
| flash_hi | ACE Music V1 Flash Q4_0 GGUF | 30.00 s | 31.28 s | 76.85% / 349.07% | 77.78% | 3.53 | 7.91 / 8.24 | [Play MP3](../../audio/music/flash_hi.mp3) |
| flash_ja | ACE Music V1 Flash Q4_0 GGUF | 30.00 s | 31.71 s | 29.09% / 30.91% | not tested | 3.92 | 7.82 / 8.57 | [Play MP3](../../audio/music/flash_ja.mp3) |
| yue2_en | YuE2-3B Q4_0 main + F16 VAE GGUF | 118.60 s | 148.89 s | 1382.72% / 416.05% | not tested | 4.13 | 7.80 / 8.26 | [Play MP3](../../audio/music/yue2_en.mp3) |
| yue2_zh | YuE2-3B Q4_0 main + F16 VAE GGUF | 58.48 s | 65.18 s | 72.73% / 77.27% | not tested | 4.16 | 7.82 / 8.44 | [Play MP3](../../audio/music/yue2_zh.mp3) |

## Complete record: each model run

### 1. ACE-Step 1.5 Turbo Q8_0 GGUF — Arabic (ace_step_ar.wav)

**Exact input style caption:**

```text
Arabic lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.
```

**Exact input lyrics (original):**

```text
[Verse]
قطرات المطر تطرق نافذتي
ضوء أصفر يسكن زقاقي
أطوي زورقاً من الورق
وأترك همومي تمضي مع الماء
[Chorus]
غداً يشرق صباح جديد
ويزهر الأمل في قلبي
```

**Settings:** `family=ace_step`, `task=gen`, `mode=offline`, CUDA GPU, `ace_step.mem_saver=true`; exact user caption in `text`, lyrics in `lyrics`, explicit `language=ar`, `task_route=text2music`, `duration_sec=30`, `num_inference_steps=8`, `options.use_cot_caption=false`, `seed=28301`. 

**Model-native output:** [Listen to ace_step_ar.mp3](../../audio/music/ace_step_ar.mp3) · 30.000000 s native, 48000 Hz, 2 channels · 8.38 s request wall time · original WAV SHA-256 `ba1e91ed46e2eb10ebb3230a9a1e0137d51f049ee9dade47363b5f673d4615f6`. Checkpoint: audio-cpp/audio.cpp-gguf @ `b0cc520b36ebcf0434a97184224a670677379895`. No synthetic replacement.

**Independent ASR of actual generated full mix (Whisper large-v3)**:

```text
 قطرات المطر تطرق نافذتي دوء أصفر يسكن زقاقي أطوي زورقا من الورق وأترك همومي تنضي مع الماء
```

**Independent ASR of actual Demucs-isolated vocal (Whisper)**:

```text
 قطرات المطر تطرق نافذتي ضوء أصفر يسكن زقاقي أطوي زرقا من الوري وأترك همومي تنضي مع الماء
```

**Secondary vocal ASR (MMS):** not tested for this recording.

**Observed measurements:** Whisper full reference CER mix 33.02%, stem 33.96%; MMS stem not tested; SongEval mean 3.33/5, musicality 3.38/5, naturalness 3.11/5; AudioBox enjoyment 7.93, production quality 8.60; true peak 0.01 dBTP; 12 near-fullscale samples (threshold |PCM| ≥0.9999).

**Correct-use verdict:** **Implementation valid, comparison-limited.** Correct text-to-music route, explicit language, 8-step distilled-turbo configuration; disabled caption rewrite intentionally. Nothing establishes wrong usage as the cause of audio quality. New longer-duration/multi-seed test is useful, not required to invalidate the original.

### 2. ACE-Step 1.5 Turbo Q8_0 GGUF — Bengali (ace_step_bn.wav)

**Exact input style caption:**

```text
Bengali lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.
```

**Exact input lyrics (original):**

```text
[Verse]
জানালাতে বৃষ্টির ফোঁটা
গলির আলো নরম হলুদ
কাগজ ভাঁজে ছোট্ট নৌকা
ভাসাই মনের চিন্তা দূর
[Chorus]
কালকে আসবে নতুন সকাল
আশা জাগে মনের ভিতর
```

**Settings:** `family=ace_step`, `task=gen`, `mode=offline`, CUDA GPU, `ace_step.mem_saver=true`; exact user caption in `text`, lyrics in `lyrics`, explicit `language=bn`, `task_route=text2music`, `duration_sec=30`, `num_inference_steps=8`, `options.use_cot_caption=false`, `seed=28301`. 

**Model-native output:** [Listen to ace_step_bn.mp3](../../audio/music/ace_step_bn.mp3) · 30.000000 s native, 48000 Hz, 2 channels · 7.75 s request wall time · original WAV SHA-256 `fef5648d846d915be2dd918943c2e632e255e0b6a7b60500c1ba8fea60a82192`. Checkpoint: audio-cpp/audio.cpp-gguf @ `b0cc520b36ebcf0434a97184224a670677379895`. No synthetic replacement.

**Independent ASR of actual generated full mix (Whisper large-v3)**:

```text
 জানালা তেপ্ষির ফোটা কলির হালো নরম হোলো কাগোছ ভাজে ছোটো লোগা ভাশাই মনের চিন্দার
```

**Independent ASR of actual Demucs-isolated vocal (Whisper)**:

```text
 চালালতে প্ষির ফোটা কলির হালো নরম হলো কাগোছ ভাজে ছোটো লোগা ভাশাই মনের চিন্দার
```

**Independent secondary vocal ASR (MMS-1B, forced ben adapter):**

```text
চালালাথে ফিরফোটা কলির আলনরম হলু কাগজ ভাজে চর্টনকা ভাষাই মনের চিন্নিদর
```

**Observed measurements:** Whisper full reference CER mix 52.94%, stem 54.90%; MMS stem 50.98%; SongEval mean 3.56/5, musicality 3.66/5, naturalness 3.48/5; AudioBox enjoyment 7.63, production quality 8.29; true peak 0.02 dBTP; 73 near-fullscale samples (threshold |PCM| ≥0.9999).

**Correct-use verdict:** **Implementation valid, comparison-limited.** Correct text-to-music route, explicit language, 8-step distilled-turbo configuration; disabled caption rewrite intentionally. Nothing establishes wrong usage as the cause of audio quality. New longer-duration/multi-seed test is useful, not required to invalidate the original.

### 3. ACE-Step 1.5 Turbo Q8_0 GGUF — English (ace_step_en.wav)

**Exact input style caption:**

```text
English lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.
```

**Exact input lyrics (original):**

```text
[Verse]
Rain taps softly on my window
Amber lights bloom down the lane
I fold the day into a paper boat
And send my little worries with the rain
[Chorus]
Tomorrow brings a new blue morning
I will start with gentle hope
```

**Settings:** `family=ace_step`, `task=gen`, `mode=offline`, CUDA GPU, `ace_step.mem_saver=true`; exact user caption in `text`, lyrics in `lyrics`, explicit `language=en`, `task_route=text2music`, `duration_sec=30`, `num_inference_steps=8`, `options.use_cot_caption=false`, `seed=28301`. 

**Model-native output:** [Listen to ace_step_en.mp3](../../audio/music/ace_step_en.mp3) · 30.000000 s native, 48000 Hz, 2 channels · 15.59 s request wall time · original WAV SHA-256 `4a6f5d4fab03817d94d4b7412a8b54b5a718e435bf7566d640efc2e22c2ce018`. Checkpoint: audio-cpp/audio.cpp-gguf @ `b0cc520b36ebcf0434a97184224a670677379895`. No synthetic replacement.

**Independent ASR of actual generated full mix (Whisper large-v3)**:

```text
 Rain taps softly on my window Amber lights bloom down the lane I fold the day into paper boat And send my little worries with the rain Tomorrow, new blue morning I will start with gentle hope
```

**Independent ASR of actual Demucs-isolated vocal (Whisper)**:

```text
 Rain taps softly on my window Amber lights bloom down the lane I fold the day into paper boat And set my little worries within the rain Tomorrow, new blue morning I will start with gentle hope Thank you.
```

**Secondary vocal ASR (MMS):** not tested for this recording.

**Observed measurements:** Whisper full reference CER mix 4.94%, stem 12.35%; MMS stem not tested; SongEval mean 3.88/5, musicality 3.93/5, naturalness 3.70/5; AudioBox enjoyment 7.99, production quality 8.62; true peak 0.02 dBTP; 4 near-fullscale samples (threshold |PCM| ≥0.9999).

**Correct-use verdict:** **Implementation valid, comparison-limited.** Correct text-to-music route, explicit language, 8-step distilled-turbo configuration; disabled caption rewrite intentionally. Nothing establishes wrong usage as the cause of audio quality. New longer-duration/multi-seed test is useful, not required to invalidate the original.

### 4. ACE-Step 1.5 Turbo Q8_0 GGUF — French (ace_step_fr.wav)

**Exact input style caption:**

```text
French lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.
```

**Exact input lyrics (original):**

```text
[Verse]
La pluie caresse ma fenêtre
Dans la ruelle un reflet doré
Je plie un bateau de papier
Pour laisser mes soucis s’éloigner
[Chorus]
Demain naîtra un matin nouveau
Je garderai l’espoir au chaud
```

**Settings:** `family=ace_step`, `task=gen`, `mode=offline`, CUDA GPU, `ace_step.mem_saver=true`; exact user caption in `text`, lyrics in `lyrics`, explicit `language=fr`, `task_route=text2music`, `duration_sec=30`, `num_inference_steps=8`, `options.use_cot_caption=false`, `seed=28301`. 

**Model-native output:** [Listen to ace_step_fr.mp3](../../audio/music/ace_step_fr.mp3) · 30.000000 s native, 48000 Hz, 2 channels · 8.33 s request wall time · original WAV SHA-256 `77fd1314d3ca437d730f75960eda16da7c9a71a3454ea86430e9ce525f882ef7`. Checkpoint: audio-cpp/audio.cpp-gguf @ `b0cc520b36ebcf0434a97184224a670677379895`. No synthetic replacement.

**Independent ASR of actual generated full mix (Whisper large-v3)**:

```text
 La pluie caresse ma fenêtre Dans la ruelle un reflet doré Je plie un bateau de papier Pour laisser mes soucis s'éloigner Demain naîtra un matin nouveau Je garderai l'espoir au chaud
```

**Independent ASR of actual Demucs-isolated vocal (Whisper)**:

```text
 La pluie caresse ma fenêtre Dans la ruelle un reflet doré Je plie un bateau de papier Pour laisser mes soucis s'éloigner Demain naîtra un matin nouveau Je garderai l'espoir au chaud
```

**Secondary vocal ASR (MMS):** not tested for this recording.

**Observed measurements:** Whisper full reference CER mix 0.00%, stem 0.00%; MMS stem not tested; SongEval mean 3.49/5, musicality 3.64/5, naturalness 3.29/5; AudioBox enjoyment 7.93, production quality 8.46; true peak 0.00 dBTP; 13 near-fullscale samples (threshold |PCM| ≥0.9999).

**Correct-use verdict:** **Implementation valid, comparison-limited.** Correct text-to-music route, explicit language, 8-step distilled-turbo configuration; disabled caption rewrite intentionally. Nothing establishes wrong usage as the cause of audio quality. New longer-duration/multi-seed test is useful, not required to invalidate the original.

### 5. ACE-Step 1.5 Turbo Q8_0 GGUF — Hindi (ace_step_hi.wav)

**Exact input style caption:**

```text
Hindi lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.
```

**Exact input lyrics (original):**

```text
[Verse]
खिड़की पर बारिश की बूंदें
गली में जलते पीले दीप
कागज़ की नाव बनाकर मैंने
चिंता भेजी पानी के बीच
[Chorus]
कल फिर नई सुबह आएगी
मन में उम्मीद जगाएगी
```

**Settings:** `family=ace_step`, `task=gen`, `mode=offline`, CUDA GPU, `ace_step.mem_saver=true`; exact user caption in `text`, lyrics in `lyrics`, explicit `language=hi`, `task_route=text2music`, `duration_sec=30`, `num_inference_steps=8`, `options.use_cot_caption=false`, `seed=28301`. 

**Model-native output:** [Listen to ace_step_hi.mp3](../../audio/music/ace_step_hi.mp3) · 30.000000 s native, 48000 Hz, 2 channels · 8.07 s request wall time · original WAV SHA-256 `3c2b3765b4839662fababc4e578ec3215e9ca3f99bc19153261471d09d1f8416`. Checkpoint: audio-cpp/audio.cpp-gguf @ `b0cc520b36ebcf0434a97184224a670677379895`. No synthetic replacement.

**Independent ASR of actual generated full mix (Whisper large-v3)**:

```text
 खेड़की पर बारिशी पूंडे गली में जलते भी लेदी कागस की नव बना करने
```

**Independent ASR of actual Demucs-isolated vocal (Whisper)**:

```text
 खेड़की पर बारिशी पूंडे गली में जलते भी लेदी खागस की नव बना करने
```

**Independent secondary vocal ASR (MMS-1B, forced hin adapter):**

```text
कृदके परबारिष पूंजे गलीमे ज0ते पीलेदी  गागसकी नोबन करणे
```

**Observed measurements:** Whisper full reference CER mix 58.33%, stem 59.26%; MMS stem 68.52%; SongEval mean 3.53/5, musicality 3.53/5, naturalness 3.33/5; AudioBox enjoyment 7.79, production quality 8.41; true peak -0.34 dBTP; 0 near-fullscale samples (threshold |PCM| ≥0.9999).

**Correct-use verdict:** **Implementation valid, comparison-limited.** Correct text-to-music route, explicit language, 8-step distilled-turbo configuration; disabled caption rewrite intentionally. Nothing establishes wrong usage as the cause of audio quality. New longer-duration/multi-seed test is useful, not required to invalidate the original.

### 6. ACE-Step 1.5 Turbo Q8_0 GGUF — Korean (ace_step_ko.wav)

**Exact input style caption:**

```text
Korean lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.
```

**Exact input lyrics (original):**

```text
[Verse]
창가에 내리는 작은 빗방울
골목에 피어나는 노란 불빛
종이배 하나를 접어 띄우고
오늘의 걱정을 물에 보내네
[Chorus]
내일은 새로운 아침이 와
작은 희망이 마음에 피어나
```

**Settings:** `family=ace_step`, `task=gen`, `mode=offline`, CUDA GPU, `ace_step.mem_saver=true`; exact user caption in `text`, lyrics in `lyrics`, explicit `language=ko`, `task_route=text2music`, `duration_sec=30`, `num_inference_steps=8`, `options.use_cot_caption=false`, `seed=28301`. 

**Model-native output:** [Listen to ace_step_ko.mp3](../../audio/music/ace_step_ko.mp3) · 30.000000 s native, 48000 Hz, 2 channels · 8.02 s request wall time · original WAV SHA-256 `4e91a65141c729949fd97e5192d0ed71979ec9c1abc60f49a283dff1349cdd08`. Checkpoint: audio-cpp/audio.cpp-gguf @ `b0cc520b36ebcf0434a97184224a670677379895`. No synthetic replacement.

**Independent ASR of actual generated full mix (Whisper large-v3)**:

```text
 창가에 내린 작은 빗방울 골목에 피어나는 노란 불빛
```

**Independent ASR of actual Demucs-isolated vocal (Whisper)**:

```text
 창가에 내린 작은 빗방울 골목에 피어나는 노란 불빛
```

**Secondary vocal ASR (MMS):** not tested for this recording.

**Observed measurements:** Whisper full reference CER mix 69.23%, stem 69.23%; MMS stem not tested; SongEval mean 3.58/5, musicality 3.68/5, naturalness 3.38/5; AudioBox enjoyment 7.84, production quality 8.49; true peak 0.10 dBTP; 77 near-fullscale samples (threshold |PCM| ≥0.9999).

**Correct-use verdict:** **Implementation valid, comparison-limited.** Correct text-to-music route, explicit language, 8-step distilled-turbo configuration; disabled caption rewrite intentionally. Nothing establishes wrong usage as the cause of audio quality. New longer-duration/multi-seed test is useful, not required to invalidate the original.

### 7. ACE-Step 1.5 Turbo Q8_0 GGUF — Tamil (ace_step_ta.wav)

**Exact input style caption:**

```text
Tamil lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.
```

**Exact input lyrics (original):**

```text
[Verse]
சாளரத்தில் மழைத்துளிகள்
வீதியெங்கும் மஞ்சள் ஒளி
காகிதத்தில் படகு செய்தேன்
கவலைகளை நீரில் விட்டேன்
[Chorus]
நாளை புதிய காலை வரும்
நம்பிக்கையுடன் என் மனம் மலரும்
```

**Settings:** `family=ace_step`, `task=gen`, `mode=offline`, CUDA GPU, `ace_step.mem_saver=true`; exact user caption in `text`, lyrics in `lyrics`, explicit `language=ta`, `task_route=text2music`, `duration_sec=30`, `num_inference_steps=8`, `options.use_cot_caption=false`, `seed=28301`. 

**Model-native output:** [Listen to ace_step_ta.mp3](../../audio/music/ace_step_ta.mp3) · 30.000000 s native, 48000 Hz, 2 channels · 8.40 s request wall time · original WAV SHA-256 `f84aa59e60533282ab158b08f454438cc115d9c4533f7dd9356af966f8e5513c`. Checkpoint: audio-cpp/audio.cpp-gguf @ `b0cc520b36ebcf0434a97184224a670677379895`. No synthetic replacement.

**Independent ASR of actual generated full mix (Whisper large-v3)**:

```text
 அவுரும் சாளருத்தில் மறைத் துளிகள் வைத்து எங்கும் மஞ்சல் லொலி காக்கிதத்தில் படக் சீதை கவலைகளை நீரில் விட்டே நாளை காலை வரும்
```

**Independent ASR of actual Demucs-isolated vocal (Whisper)**:

```text
 அவுரும், அவுரும், சாளருத்தில் மறைத் துளிகள் வைத்து என்கும் மஞ்சில் ஓளி, காக்கிதத்தில் படக் சீதை கவலைகளை நீரில் விட்டேன் நாளை காலை வரும்.
```

**Independent secondary vocal ASR (MMS-1B, forced tam adapter):**

```text
சாலரத்தின மரைத் துளிகள் ய்து என்கும் மஞ்சரொழிக காக்கிதத்தில் படகு செய்தை கவலைகளை நீடில் ரிட்ட் நாலைக் காலைவரும்
```

**Observed measurements:** Whisper full reference CER mix 46.21%, stem 50.00%; MMS stem 43.18%; SongEval mean 3.53/5, musicality 3.64/5, naturalness 3.44/5; AudioBox enjoyment 7.68, production quality 8.28; true peak 0.83 dBTP; 528 near-fullscale samples (threshold |PCM| ≥0.9999).

**Correct-use verdict:** **Implementation valid, comparison-limited.** Correct text-to-music route, explicit language, 8-step distilled-turbo configuration; disabled caption rewrite intentionally. Nothing establishes wrong usage as the cause of audio quality. New longer-duration/multi-seed test is useful, not required to invalidate the original.

### 8. ACE-Step 1.5 XL Turbo Q8 DiT GGUF — Bengali (ace_xl_bn.wav)

**Exact input style caption:**

```text
Bengali lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.
```

**Exact input lyrics (original):**

```text
[Verse]
জানালাতে বৃষ্টির ফোঁটা
গলির আলো নরম হলুদ
কাগজ ভাঁজে ছোট্ট নৌকা
ভাসাই মনের চিন্তা দূর
[Chorus]
কালকে আসবে নতুন সকাল
আশা জাগে মনের ভিতর
```

**Settings:** `family=ace_step`, `task=gen`, `mode=offline`, CUDA GPU, `ace_step.mem_saver=true`, `ace_step.dit_model_path=acestep-v15-xl-turbo`; caption in `text`, lyrics in `lyrics`, explicit `language=bn`, `task_route=text2music`, `duration_sec=30`, `num_inference_steps=8`, `options.use_cot_caption=false`, `seed=28301`. 

**Model-native output:** [Listen to ace_xl_bn.mp3](../../audio/music/ace_xl_bn.mp3) · 30.000000 s native, 48000 Hz, 2 channels · 12.17 s request wall time · original WAV SHA-256 `aad03df535ab854c6f3221a6c637eb3dbfa71f45b0e72a6c2824dee2d71f8aca`. Checkpoint: CaptainArni/audio.cpp-gguf @ `ac4d11eda6855ddedb16e42632e1a9376bfcfa81`. No synthetic replacement.

**Independent ASR of actual generated full mix (Whisper large-v3)**:

```text
 জানা নাতে প্রিষ্টের ফোটা গলি রালো নারন হলো কাবোজে ভাজে ছোটো নকা হাশাই জাগে মনের ধিতো দুর
```

**Independent ASR of actual Demucs-isolated vocal (Whisper)**:

```text
 জনালাতে প্রিষ্টে ফোটার গোলি রালো নারম হলো কাগোছে ভাজে ছোটো লকা হাশাই জাগে মনের ধিতা দুর
```

**Independent secondary vocal ASR (MMS-1B, forced ben adapter):**

```text
জানালাতে বিষ্টে কদা গলিরালনারঙ হল কাকজ ভাজে ছোট্ট ওনোকা ভাষা জাগে মনের দিত্তাদর
```

**Observed measurements:** Whisper full reference CER mix 56.86%, stem 59.80%; MMS stem 55.88%; SongEval mean 3.97/5, musicality 3.97/5, naturalness 3.90/5; AudioBox enjoyment 7.89, production quality 8.49; true peak 0.08 dBTP; 3 near-fullscale samples (threshold |PCM| ≥0.9999).

**Correct-use verdict:** **Implementation valid, comparison-limited.** Correct documented XL turbo option, explicit language, 8 steps; no demonstrated misuse. Quality is measured only for this converted checkpoint and this seed. Repeat longer/multi-seed for a fairer quality and lyric check.

### 9. ACE-Step 1.5 XL Turbo Q8 DiT GGUF — Hindi (ace_xl_hi.wav)

**Exact input style caption:**

```text
Hindi lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.
```

**Exact input lyrics (original):**

```text
[Verse]
खिड़की पर बारिश की बूंदें
गली में जलते पीले दीप
कागज़ की नाव बनाकर मैंने
चिंता भेजी पानी के बीच
[Chorus]
कल फिर नई सुबह आएगी
मन में उम्मीद जगाएगी
```

**Settings:** `family=ace_step`, `task=gen`, `mode=offline`, CUDA GPU, `ace_step.mem_saver=true`, `ace_step.dit_model_path=acestep-v15-xl-turbo`; caption in `text`, lyrics in `lyrics`, explicit `language=hi`, `task_route=text2music`, `duration_sec=30`, `num_inference_steps=8`, `options.use_cot_caption=false`, `seed=28301`. 

**Model-native output:** [Listen to ace_xl_hi.mp3](../../audio/music/ace_xl_hi.mp3) · 30.000000 s native, 48000 Hz, 2 channels · 21.55 s request wall time · original WAV SHA-256 `e5f46c190c071a32d36febf147bd73651a2c27b156815899d22e1f4af6e027ff`. Checkpoint: CaptainArni/audio.cpp-gguf @ `ac4d11eda6855ddedb16e42632e1a9376bfcfa81`. No synthetic replacement.

**Independent ASR of actual generated full mix (Whisper large-v3)**:

```text
 खिड़ की पर बारिश की बूले गली में जलते पीले दिन कागज की नाओं बना कर मैंने
```

**Independent ASR of actual Demucs-isolated vocal (Whisper)**:

```text
 खिड़ की पर बारिश की बूंदे गली में जलते पीले रेब कादज की नाव बना कर मैंने
```

**Independent secondary vocal ASR (MMS-1B, forced hin adapter):**

```text
खिड की परवारिश की भूगे गली में जलते पीले री कागज़ की नाव बनाकर मैणे   े
```

**Observed measurements:** Whisper full reference CER mix 53.70%, stem 51.85%; MMS stem 54.63%; SongEval mean 3.70/5, musicality 3.80/5, naturalness 3.47/5; AudioBox enjoyment 7.99, production quality 8.58; true peak 0.01 dBTP; 11 near-fullscale samples (threshold |PCM| ≥0.9999).

**Correct-use verdict:** **Implementation valid, comparison-limited.** Correct documented XL turbo option, explicit language, 8 steps; no demonstrated misuse. Quality is measured only for this converted checkpoint and this seed. Repeat longer/multi-seed for a fairer quality and lyric check.

### 10. ACE-Step 1.5 XL Turbo Q8 DiT GGUF — Tamil (ace_xl_ta.wav)

**Exact input style caption:**

```text
Tamil lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.
```

**Exact input lyrics (original):**

```text
[Verse]
சாளரத்தில் மழைத்துளிகள்
வீதியெங்கும் மஞ்சள் ஒளி
காகிதத்தில் படகு செய்தேன்
கவலைகளை நீரில் விட்டேன்
[Chorus]
நாளை புதிய காலை வரும்
நம்பிக்கையுடன் என் மனம் மலரும்
```

**Settings:** `family=ace_step`, `task=gen`, `mode=offline`, CUDA GPU, `ace_step.mem_saver=true`, `ace_step.dit_model_path=acestep-v15-xl-turbo`; caption in `text`, lyrics in `lyrics`, explicit `language=ta`, `task_route=text2music`, `duration_sec=30`, `num_inference_steps=8`, `options.use_cot_caption=false`, `seed=28301`. 

**Model-native output:** [Listen to ace_xl_ta.mp3](../../audio/music/ace_xl_ta.mp3) · 30.000000 s native, 48000 Hz, 2 channels · 13.31 s request wall time · original WAV SHA-256 `fc1e004665375c0f7000f3e6055752b9efc05feabff708a4710f13bd315f3016`. Checkpoint: CaptainArni/audio.cpp-gguf @ `ac4d11eda6855ddedb16e42632e1a9376bfcfa81`. No synthetic replacement.

**Independent ASR of actual generated full mix (Whisper large-v3)**:

```text
 சானரத்தில் மறைத் துளிப்பல் வீதியன் கும்மஞ்சல்லுடி காதிதத்தில் படகு செய்தேன் குவலை குவலை வீரில் பிட்டேன்
```

**Independent ASR of actual Demucs-isolated vocal (Whisper)**:

```text
 சானரத்தில் மரைத்துள்ளிக்கல் வீதியென்கும் மஞ்சல்லுடி காகிதத்தில் படகு செய்தேன் கவலைகளை வீரில் விட்டேன்
```

**Independent secondary vocal ASR (MMS-1B, forced tam adapter):**

```text
சரததிமரை தொளிகள் வீதி எங்கும் மன்ளடி காகிதத்தப்படகு செய்தேன் கவலைகளை வீறுுபிட்டு
```

**Observed measurements:** Whisper full reference CER mix 48.48%, stem 43.94%; MMS stem 52.27%; SongEval mean 4.20/5, musicality 4.30/5, naturalness 4.08/5; AudioBox enjoyment 7.97, production quality 8.39; true peak 0.50 dBTP; 64 near-fullscale samples (threshold |PCM| ≥0.9999).

**Correct-use verdict:** **Implementation valid, comparison-limited.** Correct documented XL turbo option, explicit language, 8 steps; no demonstrated misuse. Quality is measured only for this converted checkpoint and this seed. Repeat longer/multi-seed for a fairer quality and lyric check.

### 11. ACE Music V1 Flash Q4_0 GGUF — English (flash_en.wav)

**Exact input style caption:**

```text
English lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.
```

**Exact input lyrics (original):**

```text
[Verse]
Rain taps softly on my window
Amber lights bloom down the lane
I fold the day into a paper boat
And send my little worries with the rain
[Chorus]
Tomorrow brings a new blue morning
I will start with gentle hope
```

**Settings:** `family=ace_music`, `task=gen`, `mode=offline`, CUDA GPU, `ace_music.mem_saver_level=1`; caption in `text`, lyrics in `lyrics`, `options.duration_sec=30`, `seed=28301`. Language was left at documented `auto`; 15 inference steps and other runtime defaults were not overridden. 

**Model-native output:** [Listen to flash_en.mp3](../../audio/music/flash_en.mp3) · 30.000000 s native, 48000 Hz, 2 channels · 34.10 s request wall time · original WAV SHA-256 `8b861f419bff159c32264532530b47000b405a1773568b880cfe88ee4e89a4a6`. Checkpoint: audio-cpp/ACE-Music-V1-Flash-GGUF @ `61ee69f3f79198fad2618a53cb94059f6c5697f7`. No synthetic replacement.

**Independent ASR of actual generated full mix (Whisper large-v3)**:

```text
 Rain taps softly on my window Amber lights bloom down the lane I fold the day into a paper boat And send my little worries with the rain Tomorrow brings a new blue morning I will start
```

**Independent ASR of actual Demucs-isolated vocal (Whisper)**:

```text
 Rain taps softly on my window Amber lights bloom down the lane I fold the day into a paper boat And send my little worries with the rain Tomorrow brings a new blue morning I will start
```

**Secondary vocal ASR (MMS):** not tested for this recording.

**Observed measurements:** Whisper full reference CER mix 8.64%, stem 8.64%; MMS stem not tested; SongEval mean 3.91/5, musicality 3.89/5, naturalness 3.66/5; AudioBox enjoyment 8.06, production quality 8.43; true peak 0.04 dBTP; 92 near-fullscale samples (threshold |PCM| ≥0.9999).

**Correct-use verdict:** **Implementation valid, quality-constrained.** Auto language is supported, but the chosen Q4_0 package is lower precision than the v0.9.9 runtime's Q8_0 recommendation for lyric coverage. A Q8/F16 and explicit language retest is warranted. The old result is not invalid; causation has not been established.

### 12. ACE Music V1 Flash Q4_0 GGUF — Spanish (flash_es.wav)

**Exact input style caption:**

```text
Spanish lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.
```

**Exact input lyrics (original):**

```text
[Verse]
La lluvia golpea mi ventana
La calle brilla de color miel
Doblo un barco con papel
Y dejo mis dudas correr
[Chorus]
Mañana habrá un cielo nuevo
Con esperanza volveré
```

**Settings:** `family=ace_music`, `task=gen`, `mode=offline`, CUDA GPU, `ace_music.mem_saver_level=1`; caption in `text`, lyrics in `lyrics`, `options.duration_sec=30`, `seed=28301`. Language was left at documented `auto`; 15 inference steps and other runtime defaults were not overridden. 

**Model-native output:** [Listen to flash_es.mp3](../../audio/music/flash_es.mp3) · 30.000000 s native, 48000 Hz, 2 channels · 32.86 s request wall time · original WAV SHA-256 `b6c4a6edee938a232f16cb5c0e6ad630e0d44820bb49693fc5cb8573fa121529`. Checkpoint: audio-cpp/ACE-Music-V1-Flash-GGUF @ `61ee69f3f79198fad2618a53cb94059f6c5697f7`. No synthetic replacement.

**Independent ASR of actual generated full mix (Whisper large-v3)**:

```text
 La lluvia golpea mi ventana La calle brilla de color miel Doblo un barco con papel Y dejo mis dudas correr
```

**Independent ASR of actual Demucs-isolated vocal (Whisper)** — published first 500 chars only; hypothesis truncated, not available in full:

```text
 Uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh, uh,
```

**Secondary vocal ASR (MMS):** not tested for this recording.

**Observed measurements:** Whisper full reference CER mix 32.81%, stem 342.19%; MMS stem not tested; SongEval mean 3.67/5, musicality 3.66/5, naturalness 3.47/5; AudioBox enjoyment 7.50, production quality 8.31; true peak 0.94 dBTP; 30 near-fullscale samples (threshold |PCM| ≥0.9999).

**Correct-use verdict:** **Implementation valid, quality-constrained.** Auto language is supported, but the chosen Q4_0 package is lower precision than the v0.9.9 runtime's Q8_0 recommendation for lyric coverage. A Q8/F16 and explicit language retest is warranted. The old result is not invalid; causation has not been established.

### 13. ACE Music V1 Flash Q4_0 GGUF — Hindi (flash_hi.wav)

**Exact input style caption:**

```text
Hindi lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.
```

**Exact input lyrics (original):**

```text
[Verse]
खिड़की पर बारिश की बूंदें
गली में जलते पीले दीप
कागज़ की नाव बनाकर मैंने
चिंता भेजी पानी के बीच
[Chorus]
कल फिर नई सुबह आएगी
मन में उम्मीद जगाएगी
```

**Settings:** `family=ace_music`, `task=gen`, `mode=offline`, CUDA GPU, `ace_music.mem_saver_level=1`; caption in `text`, lyrics in `lyrics`, `options.duration_sec=30`, `seed=28301`. Language was left at documented `auto`; 15 inference steps and other runtime defaults were not overridden. 

**Model-native output:** [Listen to flash_hi.mp3](../../audio/music/flash_hi.mp3) · 30.000000 s native, 48000 Hz, 2 channels · 31.28 s request wall time · original WAV SHA-256 `479f7d8a62d0a6a45ecb730b77c5d42641b569eb3106d8290a7ea9cff09d1a81`. Checkpoint: audio-cpp/ACE-Music-V1-Flash-GGUF @ `61ee69f3f79198fad2618a53cb94059f6c5697f7`. No synthetic replacement.

**Independent ASR of actual generated full mix (Whisper large-v3)**:

```text
 किर्दी बरसवार पर दिश के बवोले गलायम में जितकारं तार दिल मादिश किते गर्बरत किसने के गार्ये बंजीश करें करें
```

**Independent ASR of actual Demucs-isolated vocal (Whisper)** — published first 500 chars only; hypothesis truncated, not available in full:

```text
 किर्दी बरसवार पिरदिश के बवोले गलायम निजित पारंतार दिल मादिश किते गर्बरत किसने गिलारे एबंजीश गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी गरी
```

**Independent secondary vocal ASR (MMS-1B, forced hin adapter):**

```text
किरि बरस ाढ परदश कोे गलायममजतकारन तारथ मादश कतेगरबडथ किसनेक गा0 ंज कग0
```

**Observed measurements:** Whisper full reference CER mix 76.85%, stem 349.07%; MMS stem 77.78%; SongEval mean 3.53/5, musicality 3.44/5, naturalness 3.33/5; AudioBox enjoyment 7.91, production quality 8.24; true peak 0.14 dBTP; 162 near-fullscale samples (threshold |PCM| ≥0.9999).

**Correct-use verdict:** **Implementation valid, quality-constrained.** Auto language is supported, but the chosen Q4_0 package is lower precision than the v0.9.9 runtime's Q8_0 recommendation for lyric coverage. A Q8/F16 and explicit language retest is warranted. The old result is not invalid; causation has not been established.

### 14. ACE Music V1 Flash Q4_0 GGUF — Japanese (flash_ja.wav)

**Exact input style caption:**

```text
Japanese lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.
```

**Exact input lyrics (original):**

```text
[Verse]
窓をたたく雨の音
路地にともる琥珀色
紙の舟に願いをのせ
小さな悩みを流して
[Chorus]
明日は新しい朝が来る
心に希望を咲かせよう
```

**Settings:** `family=ace_music`, `task=gen`, `mode=offline`, CUDA GPU, `ace_music.mem_saver_level=1`; caption in `text`, lyrics in `lyrics`, `options.duration_sec=30`, `seed=28301`. Language was left at documented `auto`; 15 inference steps and other runtime defaults were not overridden. 

**Model-native output:** [Listen to flash_ja.mp3](../../audio/music/flash_ja.mp3) · 30.000000 s native, 48000 Hz, 2 channels · 31.71 s request wall time · original WAV SHA-256 `a597704140eadb22841b509c49b0a7cc17fa3f3a4215dfdf42ce3703d8fb017a`. Checkpoint: audio-cpp/ACE-Music-V1-Flash-GGUF @ `61ee69f3f79198fad2618a53cb94059f6c5697f7`. No synthetic replacement.

**Independent ASR of actual generated full mix (Whisper large-v3)**:

```text
窓を叩く雨の音路地に灯る琥珀色紙の船に願いを乗せ小さな悩みを流して明日は新しい朝が来る
```

**Independent ASR of actual Demucs-isolated vocal (Whisper)**:

```text
窓を叩く雨の音路地に灯る琥珀色神の船に願いを乗せ小さな悩みを流して明日は新しい朝が来る
```

**Secondary vocal ASR (MMS):** not tested for this recording.

**Observed measurements:** Whisper full reference CER mix 29.09%, stem 30.91%; MMS stem not tested; SongEval mean 3.92/5, musicality 3.98/5, naturalness 3.77/5; AudioBox enjoyment 7.82, production quality 8.57; true peak 0.32 dBTP; 5 near-fullscale samples (threshold |PCM| ≥0.9999).

**Correct-use verdict:** **Implementation valid, quality-constrained.** Auto language is supported, but the chosen Q4_0 package is lower precision than the v0.9.9 runtime's Q8_0 recommendation for lyric coverage. A Q8/F16 and explicit language retest is warranted. The old result is not invalid; causation has not been established.

### 15. YuE2-3B Q4_0 main + F16 VAE GGUF — English (yue2_en.wav)

**Exact input style caption:**

```text
English lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.
```

**Exact input lyrics (original):**

```text
[Verse]
Rain taps softly on my window
Amber lights bloom down the lane
I fold the day into a paper boat
And send my little worries with the rain
[Chorus]
Tomorrow brings a new blue morning
I will start with gentle hope
```

**Settings:** `family=yue2`, `task=gen`, `mode=offline`, CUDA GPU, `yue2.model_gguf=yue2-3b-q4_0.gguf`, `yue2.vae_gguf=yue2-vae-f16.gguf`; original lyrics in **both** `text` and `lyrics` (lyrics is preferred, text fallback), caption in `options.style`, `options.cot=off`, `options.num_inference_steps=8`, `seed=28301`. Duration left to native model. 

**Model-native output:** [Listen to yue2_en.mp3](../../audio/music/yue2_en.mp3) · 118.598667 s native, 48000 Hz, 2 channels · 148.89 s request wall time · original WAV SHA-256 `20e1e0c60ce316e242e915dd2183e981bc2a8770e574fb441c8662652054fa1a`. Checkpoint: audio-cpp/Yue2-3B-GGUF @ `d4cc8d8747278ddc5fc702d54ceb577c6a36e0cb`. No synthetic replacement.

**Independent ASR of actual generated full mix (Whisper large-v3)** — published first 500 chars only; hypothesis truncated, not available in full:

```text
 We are now at Upper Session Road I fold the day into a paper bow And send my little worries with the rain Tomorrow brings a new blue morning I will start with gentle hope Oh, oh, oh, oh, oh, oh, oh, oh, oh, oh, oh, oh, oh, oh, oh, oh, oh, oh, oh, oh, oh. Hmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmm
```

**Independent ASR of actual Demucs-isolated vocal (Whisper)** — published first 500 chars only; hypothesis truncated, not available in full:

```text
 Rain taps softly on my window Amber lights bloom down the lane I fold the day into a paper boat and send my little worries with the rain tomorrow brings a new blue morning i will start with gentle hope Mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-mm-
```

**Secondary vocal ASR (MMS):** not tested for this recording.

**Observed measurements:** Whisper full reference CER mix 1382.72%, stem 416.05%; MMS stem not tested; SongEval mean 4.13/5, musicality 4.14/5, naturalness 3.89/5; AudioBox enjoyment 7.80, production quality 8.26; true peak -0.02 dBTP; 0 near-fullscale samples (threshold |PCM| ≥0.9999).

**Correct-use verdict:** **Implementation valid, quality-constrained.** Q4_0 main weights and cot=off are documented, but the publisher's full planning route (cot=full) was not tested and Q8/BF16 would be a stronger precision baseline. A default-mode plus precision-controlled retest is warranted. Long generated music and ASR insertions make lyric CER incomparable to 30 s clips.

### 16. YuE2-3B Q4_0 main + F16 VAE GGUF — Mandarin Chinese (yue2_zh.wav)

**Exact input style caption:**

```text
Mandarin Chinese lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.
```

**Exact input lyrics (original):**

```text
[Verse]
雨滴轻轻敲着窗
小巷灯火泛金黄
折只纸船放水上
让烦恼随流水远航
[Chorus]
明天又是新的晨光
把微笑种在心房
```

**Settings:** `family=yue2`, `task=gen`, `mode=offline`, CUDA GPU, `yue2.model_gguf=yue2-3b-q4_0.gguf`, `yue2.vae_gguf=yue2-vae-f16.gguf`; original lyrics in **both** `text` and `lyrics` (lyrics is preferred, text fallback), caption in `options.style`, `options.cot=off`, `options.num_inference_steps=8`, `seed=28301`. Duration left to native model. 

**Model-native output:** [Listen to yue2_zh.mp3](../../audio/music/yue2_zh.mp3) · 58.478667 s native, 48000 Hz, 2 channels · 65.18 s request wall time · original WAV SHA-256 `b79e1afb037ab6d428d5550ba2c15144721f2210a015bb9d54a42ee470fd1e35`. Checkpoint: audio-cpp/Yue2-3B-GGUF @ `d4cc8d8747278ddc5fc702d54ceb577c6a36e0cb`. No synthetic replacement.

**Independent ASR of actual generated full mix (Whisper large-v3)**:

```text
雨滴轻轻敲着窗小巷灯火泛金黄车直直顺风水上让烦恼随流水远航明天又是新的晨光把微笑种在心房MING PAO CANADA // MING PAO TORONTO
```

**Independent ASR of actual Demucs-isolated vocal (Whisper)**:

```text
雨滴轻轻敲着窗小巷灯火泛金黄车直直闪放水上让烦恼随流水远航明天又是新的晨光暴雨消种在心房MING PAO CANADA // MING PAO TORONTO
```

**Secondary vocal ASR (MMS):** not tested for this recording.

**Observed measurements:** Whisper full reference CER mix 72.73%, stem 77.27%; MMS stem not tested; SongEval mean 4.16/5, musicality 4.13/5, naturalness 3.96/5; AudioBox enjoyment 7.82, production quality 8.44; true peak 0.03 dBTP; 2 near-fullscale samples (threshold |PCM| ≥0.9999).

**Correct-use verdict:** **Implementation valid, quality-constrained.** Q4_0 main weights and cot=off are documented, but the publisher's full planning route (cot=full) was not tested and Q8/BF16 would be a stronger precision baseline. A default-mode plus precision-controlled retest is warranted. Long generated music and ASR insertions make lyric CER incomparable to 30 s clips.

## Implementation audit against publisher and exact runtime

| Family | What the original execution did | What the docs establish | Verdict / priority |
|---|---|---|---|
| ACE-Step 1.5 Turbo Q8_0 / XL Turbo Q8 DiT | 8 steps, explicit language, text2music, fixed target 30 s, same seed, caption rewriting disabled | [v0.9.9 ACE-Step docs](https://github.com/0xShug0/audio.cpp/blob/v0.9.9/docs/models/ace_step.md) support that route and those controls; distilled turbo uses 8 steps; [upstream valid languages](https://github.com/ACE-Music/ACE-Step-1.5/blob/main/acestep/constants.py) include Hindi/Bengali/Tamil plus other tested languages. [Publisher tutorial](https://github.com/ACE-Music/ACE-Step-1.5/blob/main/docs/en/Tutorial.md) distinguishes turbo vs SFT/base steps. | Valid historical runs. Short duration and one seed are experimental limitations; do not arbitrarily raise turbo steps past port cap. Alternative SFT/base tests would be separately identified configurations. |
| ACE Music V1 Flash Q4_0 | Caption + original lyrics, automatic language, target 30 s, default sampling controls, moderate memory saver | [exact v0.9.9 port](https://github.com/0xShug0/audio.cpp/blob/v0.9.9/docs/models/ace_music.md) recommends Q8_0 over Q4_0 for lyric coverage (in one matched English diagnostic, Q8 recovered all eight lines, Q4 six); supports explicit language and 15 default steps. [Official model card](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash) describes lyric-conditioned 48k generation across 30 languages, but test subset only EN/HI/JA/ES. | Quality-control retest prioritized; valid Q4 results retained. No proof auto language or Q4 alone caused poor audio. |
| YuE2-3B Q4_0 + F16 VAE | Original lyrics in text and lyrics, style caption in options, cot=off, native-length audio, 8 acoustic steps | [exact v0.9.9 port](https://github.com/0xShug0/audio.cpp/blob/v0.9.9/docs/models/yue2.md) documents lyrics preferred/text fallback, Q8 default main, F16 VAE, BF16 option, and cot=off or melody/full symbolic modes; [official model card](https://huggingface.co/m-a-p/YuE2-3B) default cot=full for melody/chord planning in original-precision workflow. | Valid lower-precision native generation, default full planning not exercised. Prioritize Q8/BF16 + cot=full controlled retest on EN/ZH, preserve ABC artifact where emitted. |

The [generic task API schema used by audio.cpp v0.9.9](https://github.com/0xShug0/audio.cpp/blob/v0.9.9/app/server/api.md#schema-taskrequest) explicitly forwards top-level lyrics, duration, language, seed and num_inference_steps shortcuts to the model request. Thus we found no evidence of these inputs being silently dropped. The code pinned the GGUF revisions and primary SHA-256 values, used one CUDA server at a time and verified finite/non-silent RIFF WAV PCM. Third-party conversions remain distinct from upstream unquantized checkpoints. The exact runtime/device, package, precision and settings should accompany every future result.

## Proposed quality-controlled reruns (not completed by this historical audit)

1. **More than one seed**: per matched language/model use seeds 28301 plus four predeclared new seeds; compare same original lyrics, captions and same GPU/precision if possible. Save exact request JSON, output WAV/native length, source/checkpoint/runtime hashes, human transcription and timing. Require correct model identity, finite non-silent signal, no substituted model, no lossy-limited or pitch-altered waveform passed off as raw.
2. **Flash priority**: run its documented Q8_0 package (or original official precision where supported) with explicit EN/HI/JA/ES language, same 15-step default, matched original caption/lyrics and seed; first run the old 30 s duration to isolate precision, then 60–90 s to allow full lyrics. Compare Q4 vs Q8, language auto vs explicit if testing root cause; if unsupported GPU/memory, record the blocker and do not claim a new score.
3. **YuE2 priority**: run Q8_0 or BF16 main + F16 VAE with exact original caption and lyrics, cot=off control and cot=full test, seed 28301; optionally matched full precision upstream supported GPU. Save any native symbolic plan as new original generated artifact, no pre-existing music. Compare generated length, intelligibility, artifacts and lyric delivery, not forced time-stretch. Do not compare its original 118.6/58.5 s output as if it were 30 s.
4. **ACE-Step Turbo/XL**: repeat 60–90 s with same original text inputs across HI/BN/TA/EN, explicit language and documented 8 steps, multiple seeds; use native Bilingual listeners. For quality-vs-speed add separately tagged official SFT or base models only if supported and requested.
5. **True accuracy and natural voice**: human bilingual lyric transcription aligned to actually sung segments; mark omitted lines separately from pronunciation and insertion errors. Run independent ASR again (speech ASR can hallucinate especially after source separation). Blind preference/naturalness and musicality ratings separately; matched level listening copies <= −1 dBTP without overwriting original. Measure generation speed, real-time factor, GPU memory, first audio, latency and licensing as distinct dimensions. No human votes invented.

## Current category winners, not universal ranking

- Speed and multilingual coverage: ACE-Step Turbo Q8_0 (7/7 clips, 9.22 s average per 30 s).
- Matched Indian-language predicted aesthetics: ACE-Step XL vs Turbo (HI/BN/TA, mean SongEval 3.958 vs 3.539); predicted musicality highest individual XL Tamil 4.296/5. Hindi lyric agreement favors XL in both ASR systems; Bengali favors Turbo; Tamil metric conflict persists.
- English audio: Flash vs Turbo inconclusive (Flash enjoyment and SongEval mean slightly higher; Turbo production quality, musicality and naturalness higher). No blind human listening votes.
- Long native generation: YuE2; English stem recognized the six original lines then repeated-humming ASR insertions distorted global CER. Its longer native duration is not apples-to-apples with fixed 30 s tracks.
