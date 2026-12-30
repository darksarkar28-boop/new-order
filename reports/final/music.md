# Original music: exact input and audio output for every retained song

28 native original songs: 16 initial, six Q8 corrective, six long-form. All use newly written original lyrics, not a protected source or existing song. Original prompts and lyrics are shown; output is the linked native-generation MP3 (an encoded listening copy). Native WAV checksum, exact request/configuration, checkpoint, waveform and scoring evidence are in linked records. Ordinary speech ASR on singing is diagnostic only, not actual ground-truth lyrics. No universal human listening winner.

## Initial — ACE-Step 1.5 Turbo Q8_0 GGUF — Arabic

**Exact prompt:** Arabic lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact input lyrics:**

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

**Actual runtime settings:** `family=ace_step`, `task=gen`, `mode=offline`, CUDA GPU, `ace_step.mem_saver=true`; exact user caption in `text`, lyrics in `lyrics`, explicit `language=ar`, `task_route=text2music`, `duration_sec=30`, `num_inference_steps=8`, `options.use_cot_caption=false`, `seed=28301`.

**Output:** [Play the actual song](../../audio/music/ace_step_ar.mp3); 30s native, 8.376788906999991s generation; 48000Hz, 2 channels; WAV SHA-256 `ba1e91ed46e2eb10ebb3230a9a1e0137d51f049ee9dade47363b5f673d4615f6`.

**Model-use verdict:** Implementation valid, comparison-limited. Correct text-to-music route, explicit language, 8-step distilled-turbo configuration; disabled caption rewrite intentionally. Nothing establishes wrong usage as the cause of audio quality. New longer-duration/multi-seed test is useful, not required to invalidate the original.

[Original per-song full metadata](../music-per-sample.json) · [Quality audit and lyrics diagnostic](../quality-audit/README.md) · [Original comparison](../paired-audit/music-input-output.md).

## Initial — ACE-Step 1.5 Turbo Q8_0 GGUF — Bengali

**Exact prompt:** Bengali lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact input lyrics:**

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

**Actual runtime settings:** `family=ace_step`, `task=gen`, `mode=offline`, CUDA GPU, `ace_step.mem_saver=true`; exact user caption in `text`, lyrics in `lyrics`, explicit `language=bn`, `task_route=text2music`, `duration_sec=30`, `num_inference_steps=8`, `options.use_cot_caption=false`, `seed=28301`.

**Output:** [Play the actual song](../../audio/music/ace_step_bn.mp3); 30s native, 7.754929796000056s generation; 48000Hz, 2 channels; WAV SHA-256 `fef5648d846d915be2dd918943c2e632e255e0b6a7b60500c1ba8fea60a82192`.

**Model-use verdict:** Implementation valid, comparison-limited. Correct text-to-music route, explicit language, 8-step distilled-turbo configuration; disabled caption rewrite intentionally. Nothing establishes wrong usage as the cause of audio quality. New longer-duration/multi-seed test is useful, not required to invalidate the original.

[Original per-song full metadata](../music-per-sample.json) · [Quality audit and lyrics diagnostic](../quality-audit/README.md) · [Original comparison](../paired-audit/music-input-output.md).

## Initial — ACE-Step 1.5 Turbo Q8_0 GGUF — English

**Exact prompt:** English lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact input lyrics:**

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

**Actual runtime settings:** `family=ace_step`, `task=gen`, `mode=offline`, CUDA GPU, `ace_step.mem_saver=true`; exact user caption in `text`, lyrics in `lyrics`, explicit `language=en`, `task_route=text2music`, `duration_sec=30`, `num_inference_steps=8`, `options.use_cot_caption=false`, `seed=28301`.

**Output:** [Play the actual song](../../audio/music/ace_step_en.mp3); 30s native, 15.591699837000021s generation; 48000Hz, 2 channels; WAV SHA-256 `4a6f5d4fab03817d94d4b7412a8b54b5a718e435bf7566d640efc2e22c2ce018`.

**Model-use verdict:** Implementation valid, comparison-limited. Correct text-to-music route, explicit language, 8-step distilled-turbo configuration; disabled caption rewrite intentionally. Nothing establishes wrong usage as the cause of audio quality. New longer-duration/multi-seed test is useful, not required to invalidate the original.

[Original per-song full metadata](../music-per-sample.json) · [Quality audit and lyrics diagnostic](../quality-audit/README.md) · [Original comparison](../paired-audit/music-input-output.md).

## Initial — ACE-Step 1.5 Turbo Q8_0 GGUF — French

**Exact prompt:** French lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact input lyrics:**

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

**Actual runtime settings:** `family=ace_step`, `task=gen`, `mode=offline`, CUDA GPU, `ace_step.mem_saver=true`; exact user caption in `text`, lyrics in `lyrics`, explicit `language=fr`, `task_route=text2music`, `duration_sec=30`, `num_inference_steps=8`, `options.use_cot_caption=false`, `seed=28301`.

**Output:** [Play the actual song](../../audio/music/ace_step_fr.mp3); 30s native, 8.33203485499996s generation; 48000Hz, 2 channels; WAV SHA-256 `77fd1314d3ca437d730f75960eda16da7c9a71a3454ea86430e9ce525f882ef7`.

**Model-use verdict:** Implementation valid, comparison-limited. Correct text-to-music route, explicit language, 8-step distilled-turbo configuration; disabled caption rewrite intentionally. Nothing establishes wrong usage as the cause of audio quality. New longer-duration/multi-seed test is useful, not required to invalidate the original.

[Original per-song full metadata](../music-per-sample.json) · [Quality audit and lyrics diagnostic](../quality-audit/README.md) · [Original comparison](../paired-audit/music-input-output.md).

## Initial — ACE-Step 1.5 Turbo Q8_0 GGUF — Hindi

**Exact prompt:** Hindi lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact input lyrics:**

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

**Actual runtime settings:** `family=ace_step`, `task=gen`, `mode=offline`, CUDA GPU, `ace_step.mem_saver=true`; exact user caption in `text`, lyrics in `lyrics`, explicit `language=hi`, `task_route=text2music`, `duration_sec=30`, `num_inference_steps=8`, `options.use_cot_caption=false`, `seed=28301`.

**Output:** [Play the actual song](../../audio/music/ace_step_hi.mp3); 30s native, 8.06710329699996s generation; 48000Hz, 2 channels; WAV SHA-256 `3c2b3765b4839662fababc4e578ec3215e9ca3f99bc19153261471d09d1f8416`.

**Model-use verdict:** Implementation valid, comparison-limited. Correct text-to-music route, explicit language, 8-step distilled-turbo configuration; disabled caption rewrite intentionally. Nothing establishes wrong usage as the cause of audio quality. New longer-duration/multi-seed test is useful, not required to invalidate the original.

[Original per-song full metadata](../music-per-sample.json) · [Quality audit and lyrics diagnostic](../quality-audit/README.md) · [Original comparison](../paired-audit/music-input-output.md).

## Initial — ACE-Step 1.5 Turbo Q8_0 GGUF — Korean

**Exact prompt:** Korean lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact input lyrics:**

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

**Actual runtime settings:** `family=ace_step`, `task=gen`, `mode=offline`, CUDA GPU, `ace_step.mem_saver=true`; exact user caption in `text`, lyrics in `lyrics`, explicit `language=ko`, `task_route=text2music`, `duration_sec=30`, `num_inference_steps=8`, `options.use_cot_caption=false`, `seed=28301`.

**Output:** [Play the actual song](../../audio/music/ace_step_ko.mp3); 30s native, 8.022077572000057s generation; 48000Hz, 2 channels; WAV SHA-256 `4e91a65141c729949fd97e5192d0ed71979ec9c1abc60f49a283dff1349cdd08`.

**Model-use verdict:** Implementation valid, comparison-limited. Correct text-to-music route, explicit language, 8-step distilled-turbo configuration; disabled caption rewrite intentionally. Nothing establishes wrong usage as the cause of audio quality. New longer-duration/multi-seed test is useful, not required to invalidate the original.

[Original per-song full metadata](../music-per-sample.json) · [Quality audit and lyrics diagnostic](../quality-audit/README.md) · [Original comparison](../paired-audit/music-input-output.md).

## Initial — ACE-Step 1.5 Turbo Q8_0 GGUF — Tamil

**Exact prompt:** Tamil lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact input lyrics:**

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

**Actual runtime settings:** `family=ace_step`, `task=gen`, `mode=offline`, CUDA GPU, `ace_step.mem_saver=true`; exact user caption in `text`, lyrics in `lyrics`, explicit `language=ta`, `task_route=text2music`, `duration_sec=30`, `num_inference_steps=8`, `options.use_cot_caption=false`, `seed=28301`.

**Output:** [Play the actual song](../../audio/music/ace_step_ta.mp3); 30s native, 8.395626211999911s generation; 48000Hz, 2 channels; WAV SHA-256 `f84aa59e60533282ab158b08f454438cc115d9c4533f7dd9356af966f8e5513c`.

**Model-use verdict:** Implementation valid, comparison-limited. Correct text-to-music route, explicit language, 8-step distilled-turbo configuration; disabled caption rewrite intentionally. Nothing establishes wrong usage as the cause of audio quality. New longer-duration/multi-seed test is useful, not required to invalidate the original.

[Original per-song full metadata](../music-per-sample.json) · [Quality audit and lyrics diagnostic](../quality-audit/README.md) · [Original comparison](../paired-audit/music-input-output.md).

## Initial — ACE-Step 1.5 XL Turbo Q8 DiT GGUF — Bengali

**Exact prompt:** Bengali lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact input lyrics:**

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

**Actual runtime settings:** `family=ace_step`, `task=gen`, `mode=offline`, CUDA GPU, `ace_step.mem_saver=true`, `ace_step.dit_model_path=acestep-v15-xl-turbo`; caption in `text`, lyrics in `lyrics`, explicit `language=bn`, `task_route=text2music`, `duration_sec=30`, `num_inference_steps=8`, `options.use_cot_caption=false`, `seed=28301`.

**Output:** [Play the actual song](../../audio/music/ace_xl_bn.mp3); 30s native, 12.168628070999944s generation; 48000Hz, 2 channels; WAV SHA-256 `aad03df535ab854c6f3221a6c637eb3dbfa71f45b0e72a6c2824dee2d71f8aca`.

**Model-use verdict:** Implementation valid, comparison-limited. Correct documented XL turbo option, explicit language, 8 steps; no demonstrated misuse. Quality is measured only for this converted checkpoint and this seed. Repeat longer/multi-seed for a fairer quality and lyric check.

[Original per-song full metadata](../music-per-sample.json) · [Quality audit and lyrics diagnostic](../quality-audit/README.md) · [Original comparison](../paired-audit/music-input-output.md).

## Initial — ACE-Step 1.5 XL Turbo Q8 DiT GGUF — Hindi

**Exact prompt:** Hindi lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact input lyrics:**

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

**Actual runtime settings:** `family=ace_step`, `task=gen`, `mode=offline`, CUDA GPU, `ace_step.mem_saver=true`, `ace_step.dit_model_path=acestep-v15-xl-turbo`; caption in `text`, lyrics in `lyrics`, explicit `language=hi`, `task_route=text2music`, `duration_sec=30`, `num_inference_steps=8`, `options.use_cot_caption=false`, `seed=28301`.

**Output:** [Play the actual song](../../audio/music/ace_xl_hi.mp3); 30s native, 21.546049230999984s generation; 48000Hz, 2 channels; WAV SHA-256 `e5f46c190c071a32d36febf147bd73651a2c27b156815899d22e1f4af6e027ff`.

**Model-use verdict:** Implementation valid, comparison-limited. Correct documented XL turbo option, explicit language, 8 steps; no demonstrated misuse. Quality is measured only for this converted checkpoint and this seed. Repeat longer/multi-seed for a fairer quality and lyric check.

[Original per-song full metadata](../music-per-sample.json) · [Quality audit and lyrics diagnostic](../quality-audit/README.md) · [Original comparison](../paired-audit/music-input-output.md).

## Initial — ACE-Step 1.5 XL Turbo Q8 DiT GGUF — Tamil

**Exact prompt:** Tamil lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact input lyrics:**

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

**Actual runtime settings:** `family=ace_step`, `task=gen`, `mode=offline`, CUDA GPU, `ace_step.mem_saver=true`, `ace_step.dit_model_path=acestep-v15-xl-turbo`; caption in `text`, lyrics in `lyrics`, explicit `language=ta`, `task_route=text2music`, `duration_sec=30`, `num_inference_steps=8`, `options.use_cot_caption=false`, `seed=28301`.

**Output:** [Play the actual song](../../audio/music/ace_xl_ta.mp3); 30s native, 13.310600874999977s generation; 48000Hz, 2 channels; WAV SHA-256 `fc1e004665375c0f7000f3e6055752b9efc05feabff708a4710f13bd315f3016`.

**Model-use verdict:** Implementation valid, comparison-limited. Correct documented XL turbo option, explicit language, 8 steps; no demonstrated misuse. Quality is measured only for this converted checkpoint and this seed. Repeat longer/multi-seed for a fairer quality and lyric check.

[Original per-song full metadata](../music-per-sample.json) · [Quality audit and lyrics diagnostic](../quality-audit/README.md) · [Original comparison](../paired-audit/music-input-output.md).

## Initial — ACE Music V1 Flash Q4_0 GGUF — English

**Exact prompt:** English lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact input lyrics:**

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

**Actual runtime settings:** `family=ace_music`, `task=gen`, `mode=offline`, CUDA GPU, `ace_music.mem_saver_level=1`; caption in `text`, lyrics in `lyrics`, `options.duration_sec=30`, `seed=28301`. Language was left at documented `auto`; 15 inference steps and other runtime defaults were not overridden.

**Output:** [Play the actual song](../../audio/music/flash_en.mp3); 30s native, 34.09849793600006s generation; 48000Hz, 2 channels; WAV SHA-256 `8b861f419bff159c32264532530b47000b405a1773568b880cfe88ee4e89a4a6`.

**Model-use verdict:** Implementation valid, quality-constrained. Auto language is supported, but the chosen Q4_0 package is lower precision than the v0.9.9 runtime's Q8_0 recommendation for lyric coverage. A Q8/F16 and explicit language retest is warranted. The old result is not invalid; causation has not been established.

[Original per-song full metadata](../music-per-sample.json) · [Quality audit and lyrics diagnostic](../quality-audit/README.md) · [Original comparison](../paired-audit/music-input-output.md).

## Initial — ACE Music V1 Flash Q4_0 GGUF — Spanish

**Exact prompt:** Spanish lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact input lyrics:**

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

**Actual runtime settings:** `family=ace_music`, `task=gen`, `mode=offline`, CUDA GPU, `ace_music.mem_saver_level=1`; caption in `text`, lyrics in `lyrics`, `options.duration_sec=30`, `seed=28301`. Language was left at documented `auto`; 15 inference steps and other runtime defaults were not overridden.

**Output:** [Play the actual song](../../audio/music/flash_es.mp3); 30s native, 32.85749019599996s generation; 48000Hz, 2 channels; WAV SHA-256 `b6c4a6edee938a232f16cb5c0e6ad630e0d44820bb49693fc5cb8573fa121529`.

**Model-use verdict:** Implementation valid, quality-constrained. Auto language is supported, but the chosen Q4_0 package is lower precision than the v0.9.9 runtime's Q8_0 recommendation for lyric coverage. A Q8/F16 and explicit language retest is warranted. The old result is not invalid; causation has not been established.

[Original per-song full metadata](../music-per-sample.json) · [Quality audit and lyrics diagnostic](../quality-audit/README.md) · [Original comparison](../paired-audit/music-input-output.md).

## Initial — ACE Music V1 Flash Q4_0 GGUF — Hindi

**Exact prompt:** Hindi lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact input lyrics:**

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

**Actual runtime settings:** `family=ace_music`, `task=gen`, `mode=offline`, CUDA GPU, `ace_music.mem_saver_level=1`; caption in `text`, lyrics in `lyrics`, `options.duration_sec=30`, `seed=28301`. Language was left at documented `auto`; 15 inference steps and other runtime defaults were not overridden.

**Output:** [Play the actual song](../../audio/music/flash_hi.mp3); 30s native, 31.276115332000018s generation; 48000Hz, 2 channels; WAV SHA-256 `479f7d8a62d0a6a45ecb730b77c5d42641b569eb3106d8290a7ea9cff09d1a81`.

**Model-use verdict:** Implementation valid, quality-constrained. Auto language is supported, but the chosen Q4_0 package is lower precision than the v0.9.9 runtime's Q8_0 recommendation for lyric coverage. A Q8/F16 and explicit language retest is warranted. The old result is not invalid; causation has not been established.

[Original per-song full metadata](../music-per-sample.json) · [Quality audit and lyrics diagnostic](../quality-audit/README.md) · [Original comparison](../paired-audit/music-input-output.md).

## Initial — ACE Music V1 Flash Q4_0 GGUF — Japanese

**Exact prompt:** Japanese lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact input lyrics:**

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

**Actual runtime settings:** `family=ace_music`, `task=gen`, `mode=offline`, CUDA GPU, `ace_music.mem_saver_level=1`; caption in `text`, lyrics in `lyrics`, `options.duration_sec=30`, `seed=28301`. Language was left at documented `auto`; 15 inference steps and other runtime defaults were not overridden.

**Output:** [Play the actual song](../../audio/music/flash_ja.mp3); 30s native, 31.708656303999987s generation; 48000Hz, 2 channels; WAV SHA-256 `a597704140eadb22841b509c49b0a7cc17fa3f3a4215dfdf42ce3703d8fb017a`.

**Model-use verdict:** Implementation valid, quality-constrained. Auto language is supported, but the chosen Q4_0 package is lower precision than the v0.9.9 runtime's Q8_0 recommendation for lyric coverage. A Q8/F16 and explicit language retest is warranted. The old result is not invalid; causation has not been established.

[Original per-song full metadata](../music-per-sample.json) · [Quality audit and lyrics diagnostic](../quality-audit/README.md) · [Original comparison](../paired-audit/music-input-output.md).

## Initial — YuE2-3B Q4_0 main + F16 VAE GGUF — English

**Exact prompt:** English lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact input lyrics:**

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

**Actual runtime settings:** `family=yue2`, `task=gen`, `mode=offline`, CUDA GPU, `yue2.model_gguf=yue2-3b-q4_0.gguf`, `yue2.vae_gguf=yue2-vae-f16.gguf`; original lyrics in **both** `text` and `lyrics` (lyrics is preferred, text fallback), caption in `options.style`, `options.cot=off`, `options.num_inference_steps=8`, `seed=28301`. Duration left to native model.

**Output:** [Play the actual song](../../audio/music/yue2_en.mp3); 118.59866666666667s native, 148.893484758s generation; 48000Hz, 2 channels; WAV SHA-256 `20e1e0c60ce316e242e915dd2183e981bc2a8770e574fb441c8662652054fa1a`.

**Model-use verdict:** Implementation valid, quality-constrained. Q4_0 main weights and cot=off are documented, but the publisher's full planning route (cot=full) was not tested and Q8/BF16 would be a stronger precision baseline. A default-mode plus precision-controlled retest is warranted. Long generated music and ASR insertions make lyric CER incomparable to 30 s clips.

[Original per-song full metadata](../music-per-sample.json) · [Quality audit and lyrics diagnostic](../quality-audit/README.md) · [Original comparison](../paired-audit/music-input-output.md).

## Initial — YuE2-3B Q4_0 main + F16 VAE GGUF — Mandarin Chinese

**Exact prompt:** Mandarin Chinese lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact input lyrics:**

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

**Actual runtime settings:** `family=yue2`, `task=gen`, `mode=offline`, CUDA GPU, `yue2.model_gguf=yue2-3b-q4_0.gguf`, `yue2.vae_gguf=yue2-vae-f16.gguf`; original lyrics in **both** `text` and `lyrics` (lyrics is preferred, text fallback), caption in `options.style`, `options.cot=off`, `options.num_inference_steps=8`, `seed=28301`. Duration left to native model.

**Output:** [Play the actual song](../../audio/music/yue2_zh.mp3); 58.47866666666667s native, 65.1810648610001s generation; 48000Hz, 2 channels; WAV SHA-256 `b79e1afb037ab6d428d5550ba2c15144721f2210a015bb9d54a42ee470fd1e35`.

**Model-use verdict:** Implementation valid, quality-constrained. Q4_0 main weights and cot=off are documented, but the publisher's full planning route (cot=full) was not tested and Q8/BF16 would be a stronger precision baseline. A default-mode plus precision-controlled retest is warranted. Long generated music and ASR insertions make lyric CER incomparable to 30 s clips.

[Original per-song full metadata](../music-per-sample.json) · [Quality audit and lyrics diagnostic](../quality-audit/README.md) · [Original comparison](../paired-audit/music-input-output.md).

## Three-minute — ace_xl_180s_bn

**Actual model/precision:** ace_step, XL Turbo Q8 DiT mixed GGUF. Language: Bengali.

**Exact caption:** Bengali lyrics, Original three-minute warm acoustic indie pop with a natural expressive adult female lead vocal, clear native-language diction, gentle fingerpicked acoustic guitar, mellow piano, light drums and bass, 88 BPM, 4/4 feel, airy intro, two storytelling verses, building pre-choruses, a memorable warm chorus, a quiet bridge, short instrumental interlude, fuller final chorus and a gentle resolving outro. No other-language ad-libs, no imitation of an existing artist or song.

**Exact original lyrics:**

```text
[Intro]
হালকা সবুজ আকাশে জেগে ওঠে ভোর
দুয়ারের পাশে অপেক্ষায় একটি লণ্ঠন

[Verse 1]
বৃষ্টি ধুয়ে দিল পাথরের সব ধুলো
নীল পেয়ালায় জমল রুপালি ফোঁটা
সরু গলি ধরে ফিরি আমার ঘরে
জানালা খুলে যায় থেমে যায় ধোঁয়া
ভাঙা ফটকের পাশে বসে এক চড়ুই
ঠান্ডা হাওয়ায় ছড়ায় ভেজা মাটির গন্ধ

[Pre-Chorus]
শহরের মৃদু ব্যস্ততা শুনে নাও
ছোট ছোট চিন্তাগুলো থামতে দাও
আশার জন্য একটু জায়গা গড়ি
ধৈর্য আর মমতার বীজটি বুনি

[Chorus]
আজ রাতে উঠোনে এক লণ্ঠন জ্বালি
সোনালি আলোয় অন্ধকারটা সরাই
ভোরের বৃষ্টিতে একটি বীজ বুনি
ক্লান্ত এই মাটিকে আবার শ্বাস দিই
প্রতিটি কোমল পদক্ষেপ বদলায় দিন
পথে রেখে যাই মমতার এক পৃথিবী

[Verse 2]
প্রতিবেশী আনে বীজের ভরা ঝুড়ি
আগাছা সরিয়ে ধুয়ে নিই সব টব
একটি শিশু গুনছে নতুন পাতাগুলি
বয়স্ক বন্ধু বলে গ্রীষ্মদিনের গল্প
কাজটি ভাগ করি আর জল ঘুরিয়ে দিই
নতুন শিকড় পায় উষ্ণ মাটির ঘর

[Pre-Chorus]
শহরের মৃদু ব্যস্ততা শুনে নাও
ছোট ছোট চিন্তাগুলো থামতে দাও
আশার জন্য একটু জায়গা গড়ি
ধৈর্য আর মমতার বীজটি বুনি

[Chorus]
আজ রাতে উঠোনে এক লণ্ঠন জ্বালি
সোনালি আলোয় অন্ধকারটা সরাই
ভোরের বৃষ্টিতে একটি বীজ বুনি
ক্লান্ত এই মাটিকে আবার শ্বাস দিই
প্রতিটি কোমল পদক্ষেপ বদলায় দিন
পথে রেখে যাই মমতার এক পৃথিবী

[Bridge]
মেঘেরা ফিরলে ছায়াগুলো লম্বা হলে
একটি করে পাতার যত্ন নেব আমরা
হাত ক্লান্ত হলেও নদী বয়ে চলে
যা কিছু বড় করি শেখায় বড় হতে

[Instrumental Break]

[Final Chorus]
আজ রাতে উঠোনে এক লণ্ঠন জ্বালি
সোনালি আলোয় অন্ধকারটা সরাই
ভোরের বৃষ্টিতে একটি বীজ বুনি
ক্লান্ত এই মাটিকে আবার শ্বাস দিই
প্রতিটি কোমল পদক্ষেপ বদলায় দিন
পথে রেখে যাই মমতার এক পৃথিবী

[Outro]
ভোর এসে পৌঁছলে আমাদের খোলা দ্বারে
যা ছিল তার চেয়ে কিছু বেশি রেখে যাই
```

**Actual request and all settings:** [Verbatim compiled request, original lyrics, model manifest, runtime and SHA](../../reports/ai-3min/music-results/ace_xl_180s_bn.json) (request SHA-256 `d1aa2e069937efe0154c374887a5c28c004e90f506a272b77fa2575931cf0e2c`).

**Actual output:** [Play song](../../audio/music/ai-3min/ace_xl_180s_bn.mp3) · 180.00s native · 48000Hz / 2 channels; original WAV SHA-256 `901c75f3af870694a03047320285c5ac28b150b44455b27ae27dc93af1284091`.

**Validation:** CRC and original WAV/MP3 SHA matched; PCM16 48k stereo, waveform RMS and near-fullscale count recomputed; original caption/lyrics matched manifest. Exact Q8 DiT checkpoint retry verified before inference.

## Three-minute — ace_xl_180s_en

**Actual model/precision:** ace_step, XL Turbo Q8 DiT mixed GGUF. Language: English.

**Exact caption:** English lyrics, Original three-minute warm acoustic indie pop with a natural expressive adult female lead vocal, clear native-language diction, gentle fingerpicked acoustic guitar, mellow piano, light drums and bass, 88 BPM, 4/4 feel, airy intro, two storytelling verses, building pre-choruses, a memorable warm chorus, a quiet bridge, short instrumental interlude, fuller final chorus and a gentle resolving outro. No other-language ad-libs, no imitation of an existing artist or song.

**Exact original lyrics:**

```text
[Intro]
Morning starts beneath a pale green sky
A lantern waits beside the doorway

[Verse 1]
Rain has rinsed the dust from every stone
A small blue cup collects the silver drops
I take the narrow street that leads me home
While shutters open and the chimneys stop
A sparrow lands beside the broken gate
The air is cool, the pavement smells of clay

[Pre-Chorus]
Hear the quiet hurry of the town
Let the little worries settle down
We can build a place for hope to grow
With the patient kindness that we sow

[Chorus]
Light a lantern in the courtyard tonight
Let its amber glow make room for light
Plant a seed beneath the morning rain
Give the tired earth a breath again
Every gentle step can change the day
We can leave a kinder world along the way

[Verse 2]
Our neighbors bring a basket full of seeds
We clear the weeds and wash the empty pots
A child is counting all the growing leaves
An older friend recalls the summer plots
We share the work and pass the water round
New little roots are finding warmer ground

[Pre-Chorus]
Hear the quiet hurry of the town
Let the little worries settle down
We can build a place for hope to grow
With the patient kindness that we sow

[Chorus]
Light a lantern in the courtyard tonight
Let its amber glow make room for light
Plant a seed beneath the morning rain
Give the tired earth a breath again
Every gentle step can change the day
We can leave a kinder world along the way

[Bridge]
When the clouds return and shadows climb
We will tend the garden one leaf at a time
Hands may tire but still the rivers flow
The things we nurture teach us how to grow

[Instrumental Break]

[Final Chorus]
Light a lantern in the courtyard tonight
Let its amber glow make room for light
Plant a seed beneath the morning rain
Give the tired earth a breath again
Every gentle step can change the day
We can leave a kinder world along the way

[Outro]
When the morning finds our open door
Leave a little more than what was here before
```

**Actual request and all settings:** [Verbatim compiled request, original lyrics, model manifest, runtime and SHA](../../reports/ai-3min/music-results/ace_xl_180s_en.json) (request SHA-256 `47a323b28b9ef284a2e05541289e80c3e9f6895cebbd91af5a007e7aa69e856b`).

**Actual output:** [Play song](../../audio/music/ai-3min/ace_xl_180s_en.mp3) · 180.00s native · 48000Hz / 2 channels; original WAV SHA-256 `5917cf8eac0b14f5d6157b74471795ec1235b0b6327800571d1de087708179a5`.

**Validation:** CRC and original WAV/MP3 SHA matched; PCM16 48k stereo, waveform RMS and near-fullscale count recomputed; original caption/lyrics matched manifest. Exact Q8 DiT checkpoint retry verified before inference.

## Three-minute — ace_xl_180s_hi

**Actual model/precision:** ace_step, XL Turbo Q8 DiT mixed GGUF. Language: Hindi.

**Exact caption:** Hindi lyrics, Original three-minute warm acoustic indie pop with a natural expressive adult female lead vocal, clear native-language diction, gentle fingerpicked acoustic guitar, mellow piano, light drums and bass, 88 BPM, 4/4 feel, airy intro, two storytelling verses, building pre-choruses, a memorable warm chorus, a quiet bridge, short instrumental interlude, fuller final chorus and a gentle resolving outro. No other-language ad-libs, no imitation of an existing artist or song.

**Exact original lyrics:**

```text
[Intro]
हल्के हरे गगन में सुबह जागी
दरवाज़े के पास रखी है एक लालटेन

[Verse 1]
बारिश ने हर पत्थर की धूल धो डाली
नीले प्याले में चाँदी सी बूँदें भरी
संकरी गली से मैं घर की ओर चला
खिड़कियाँ खुलीं और धुआँ भी थम गया
टूटे फाटक पर गौरैया आ बैठी
ठंडी हवा में मिट्टी की खुशबू फैली

[Pre-Chorus]
शहर की धीमी हलचल को सुन लो
छोटी छोटी चिंताओं को थोड़ा रुकने दो
उम्मीद के लिए एक जगह बनाएँ
धीरज और दया के बीज लगाएँ

[Chorus]
आज रात आँगन में लालटेन जलाएँ
उसकी सुनहरी लौ से उजियारा फैलाएँ
सुबह की बारिश में एक बीज लगाएँ
थकी हुई धरती को साँस दिलाएँ
हर छोटा कदम बदल सकता है दिन
राह में छोड़ें एक बेहतर दुनिया

[Verse 2]
पड़ोसी बीजों की टोकरी ले आए
खरपतवार हटाकर खाली गमले धुलवाए
एक बच्चा गिनता है उगते पत्ते
बुज़ुर्ग सुनाते हैं गर्मियों के किस्से
मिलकर काम करें और बाँटें पानी
नई जड़ों को मिली मिट्टी सुहानी

[Pre-Chorus]
शहर की धीमी हलचल को सुन लो
छोटी छोटी चिंताओं को थोड़ा रुकने दो
उम्मीद के लिए एक जगह बनाएँ
धीरज और दया के बीज लगाएँ

[Chorus]
आज रात आँगन में लालटेन जलाएँ
उसकी सुनहरी लौ से उजियारा फैलाएँ
सुबह की बारिश में एक बीज लगाएँ
थकी हुई धरती को साँस दिलाएँ
हर छोटा कदम बदल सकता है दिन
राह में छोड़ें एक बेहतर दुनिया

[Bridge]
बादल लौटें और परछाइयाँ बढ़ जाएँ
एक एक पत्ते को हम सँभालते जाएँ
हाथ थकें फिर भी नदियाँ बहती जाएँ
जो चीज़ें पालें वो हमें बढ़ना सिखाएँ

[Instrumental Break]

[Final Chorus]
आज रात आँगन में लालटेन जलाएँ
उसकी सुनहरी लौ से उजियारा फैलाएँ
सुबह की बारिश में एक बीज लगाएँ
थकी हुई धरती को साँस दिलाएँ
हर छोटा कदम बदल सकता है दिन
राह में छोड़ें एक बेहतर दुनिया

[Outro]
सुबह हमारे खुले दर पर जब आए
जितना यहाँ था उससे ज़्यादा सौंप जाएँ
```

**Actual request and all settings:** [Verbatim compiled request, original lyrics, model manifest, runtime and SHA](../../reports/ai-3min/music-results/ace_xl_180s_hi.json) (request SHA-256 `85292b5684c9f7232d391f6b31554eb7279f2fdaede298424e6101ebe16534b6`).

**Actual output:** [Play song](../../audio/music/ai-3min/ace_xl_180s_hi.mp3) · 180.00s native · 48000Hz / 2 channels; original WAV SHA-256 `e68b99d8494f9db745aaa897eb690627ea3b4ad95a52d9e8417bbdda80983ec3`.

**Validation:** CRC and original WAV/MP3 SHA matched; PCM16 48k stereo, waveform RMS and near-fullscale count recomputed; original caption/lyrics matched manifest. Exact Q8 DiT checkpoint retry verified before inference.

## Three-minute — flash_q8_180s_explicit_en

**Actual model/precision:** ace_music, Q8_0. Language: English.

**Exact caption:** English lyrics, Original three-minute warm acoustic indie pop with a natural expressive adult female lead vocal, clear native-language diction, gentle fingerpicked acoustic guitar, mellow piano, light drums and bass, 88 BPM, 4/4 feel, airy intro, two storytelling verses, building pre-choruses, a memorable warm chorus, a quiet bridge, short instrumental interlude, fuller final chorus and a gentle resolving outro. No other-language ad-libs, no imitation of an existing artist or song.

**Exact original lyrics:**

```text
[Intro]
Morning starts beneath a pale green sky
A lantern waits beside the doorway

[Verse 1]
Rain has rinsed the dust from every stone
A small blue cup collects the silver drops
I take the narrow street that leads me home
While shutters open and the chimneys stop
A sparrow lands beside the broken gate
The air is cool, the pavement smells of clay

[Pre-Chorus]
Hear the quiet hurry of the town
Let the little worries settle down
We can build a place for hope to grow
With the patient kindness that we sow

[Chorus]
Light a lantern in the courtyard tonight
Let its amber glow make room for light
Plant a seed beneath the morning rain
Give the tired earth a breath again
Every gentle step can change the day
We can leave a kinder world along the way

[Verse 2]
Our neighbors bring a basket full of seeds
We clear the weeds and wash the empty pots
A child is counting all the growing leaves
An older friend recalls the summer plots
We share the work and pass the water round
New little roots are finding warmer ground

[Pre-Chorus]
Hear the quiet hurry of the town
Let the little worries settle down
We can build a place for hope to grow
With the patient kindness that we sow

[Chorus]
Light a lantern in the courtyard tonight
Let its amber glow make room for light
Plant a seed beneath the morning rain
Give the tired earth a breath again
Every gentle step can change the day
We can leave a kinder world along the way

[Bridge]
When the clouds return and shadows climb
We will tend the garden one leaf at a time
Hands may tire but still the rivers flow
The things we nurture teach us how to grow

[Instrumental Break]

[Final Chorus]
Light a lantern in the courtyard tonight
Let its amber glow make room for light
Plant a seed beneath the morning rain
Give the tired earth a breath again
Every gentle step can change the day
We can leave a kinder world along the way

[Outro]
When the morning finds our open door
Leave a little more than what was here before
```

**Actual request and all settings:** [Verbatim compiled request, original lyrics, model manifest, runtime and SHA](../../reports/ai-3min/music-results/flash_q8_180s_explicit_en.json) (request SHA-256 `c6b586352ec164ef7c849c9204043fb454a3eacc29ef2381505e86d17bbedb2f`).

**Actual output:** [Play song](../../audio/music/ai-3min/flash_q8_180s_explicit_en.mp3) · 179.80s native · 48000Hz / 2 channels; original WAV SHA-256 `754dca8d3bec21327ab7a319fc2f81c11639fbe48ae5f918caedf47bb12f1d48`.

**Validation:** CRC and original WAV/MP3 SHA matched; PCM16 48k stereo, waveform RMS and near-fullscale count recomputed; original caption/lyrics matched manifest.

## Three-minute — flash_q8_180s_explicit_hi

**Actual model/precision:** ace_music, Q8_0. Language: Hindi.

**Exact caption:** Hindi lyrics, Original three-minute warm acoustic indie pop with a natural expressive adult female lead vocal, clear native-language diction, gentle fingerpicked acoustic guitar, mellow piano, light drums and bass, 88 BPM, 4/4 feel, airy intro, two storytelling verses, building pre-choruses, a memorable warm chorus, a quiet bridge, short instrumental interlude, fuller final chorus and a gentle resolving outro. No other-language ad-libs, no imitation of an existing artist or song.

**Exact original lyrics:**

```text
[Intro]
हल्के हरे गगन में सुबह जागी
दरवाज़े के पास रखी है एक लालटेन

[Verse 1]
बारिश ने हर पत्थर की धूल धो डाली
नीले प्याले में चाँदी सी बूँदें भरी
संकरी गली से मैं घर की ओर चला
खिड़कियाँ खुलीं और धुआँ भी थम गया
टूटे फाटक पर गौरैया आ बैठी
ठंडी हवा में मिट्टी की खुशबू फैली

[Pre-Chorus]
शहर की धीमी हलचल को सुन लो
छोटी छोटी चिंताओं को थोड़ा रुकने दो
उम्मीद के लिए एक जगह बनाएँ
धीरज और दया के बीज लगाएँ

[Chorus]
आज रात आँगन में लालटेन जलाएँ
उसकी सुनहरी लौ से उजियारा फैलाएँ
सुबह की बारिश में एक बीज लगाएँ
थकी हुई धरती को साँस दिलाएँ
हर छोटा कदम बदल सकता है दिन
राह में छोड़ें एक बेहतर दुनिया

[Verse 2]
पड़ोसी बीजों की टोकरी ले आए
खरपतवार हटाकर खाली गमले धुलवाए
एक बच्चा गिनता है उगते पत्ते
बुज़ुर्ग सुनाते हैं गर्मियों के किस्से
मिलकर काम करें और बाँटें पानी
नई जड़ों को मिली मिट्टी सुहानी

[Pre-Chorus]
शहर की धीमी हलचल को सुन लो
छोटी छोटी चिंताओं को थोड़ा रुकने दो
उम्मीद के लिए एक जगह बनाएँ
धीरज और दया के बीज लगाएँ

[Chorus]
आज रात आँगन में लालटेन जलाएँ
उसकी सुनहरी लौ से उजियारा फैलाएँ
सुबह की बारिश में एक बीज लगाएँ
थकी हुई धरती को साँस दिलाएँ
हर छोटा कदम बदल सकता है दिन
राह में छोड़ें एक बेहतर दुनिया

[Bridge]
बादल लौटें और परछाइयाँ बढ़ जाएँ
एक एक पत्ते को हम सँभालते जाएँ
हाथ थकें फिर भी नदियाँ बहती जाएँ
जो चीज़ें पालें वो हमें बढ़ना सिखाएँ

[Instrumental Break]

[Final Chorus]
आज रात आँगन में लालटेन जलाएँ
उसकी सुनहरी लौ से उजियारा फैलाएँ
सुबह की बारिश में एक बीज लगाएँ
थकी हुई धरती को साँस दिलाएँ
हर छोटा कदम बदल सकता है दिन
राह में छोड़ें एक बेहतर दुनिया

[Outro]
सुबह हमारे खुले दर पर जब आए
जितना यहाँ था उससे ज़्यादा सौंप जाएँ
```

**Actual request and all settings:** [Verbatim compiled request, original lyrics, model manifest, runtime and SHA](../../reports/ai-3min/music-results/flash_q8_180s_explicit_hi.json) (request SHA-256 `fad49ed0ced998a28936479ae29829d6f0506fc269a8a2098b44b49283137d1e`).

**Actual output:** [Play song](../../audio/music/ai-3min/flash_q8_180s_explicit_hi.mp3) · 179.36s native · 48000Hz / 2 channels; original WAV SHA-256 `05dfcfae9d5a4e6d1e76c75e73b5acb263a3352ac4bb25398ac624a1d2c396e0`.

**Validation:** CRC and original WAV/MP3 SHA matched; PCM16 48k stereo, waveform RMS and near-fullscale count recomputed; original caption/lyrics matched manifest.

## Three-minute — yue2_q8_180s_cot_full_en

**Actual model/precision:** yue2, Q8_0 main + F16 VAE. Language: English.

**Exact caption:** English lyrics, Original three-minute warm acoustic indie pop with a natural expressive adult female lead vocal, clear native-language diction, gentle fingerpicked acoustic guitar, mellow piano, light drums and bass, 88 BPM, 4/4 feel, airy intro, two storytelling verses, building pre-choruses, a memorable warm chorus, a quiet bridge, short instrumental interlude, fuller final chorus and a gentle resolving outro. No other-language ad-libs, no imitation of an existing artist or song.

**Exact original lyrics:**

```text
[Intro]
Morning starts beneath a pale green sky
A lantern waits beside the doorway

[Verse 1]
Rain has rinsed the dust from every stone
A small blue cup collects the silver drops
I take the narrow street that leads me home
While shutters open and the chimneys stop
A sparrow lands beside the broken gate
The air is cool, the pavement smells of clay

[Pre-Chorus]
Hear the quiet hurry of the town
Let the little worries settle down
We can build a place for hope to grow
With the patient kindness that we sow

[Chorus]
Light a lantern in the courtyard tonight
Let its amber glow make room for light
Plant a seed beneath the morning rain
Give the tired earth a breath again
Every gentle step can change the day
We can leave a kinder world along the way

[Verse 2]
Our neighbors bring a basket full of seeds
We clear the weeds and wash the empty pots
A child is counting all the growing leaves
An older friend recalls the summer plots
We share the work and pass the water round
New little roots are finding warmer ground

[Pre-Chorus]
Hear the quiet hurry of the town
Let the little worries settle down
We can build a place for hope to grow
With the patient kindness that we sow

[Chorus]
Light a lantern in the courtyard tonight
Let its amber glow make room for light
Plant a seed beneath the morning rain
Give the tired earth a breath again
Every gentle step can change the day
We can leave a kinder world along the way

[Bridge]
When the clouds return and shadows climb
We will tend the garden one leaf at a time
Hands may tire but still the rivers flow
The things we nurture teach us how to grow

[Instrumental Break]

[Final Chorus]
Light a lantern in the courtyard tonight
Let its amber glow make room for light
Plant a seed beneath the morning rain
Give the tired earth a breath again
Every gentle step can change the day
We can leave a kinder world along the way

[Outro]
When the morning finds our open door
Leave a little more than what was here before
```

**Actual request and all settings:** [Verbatim compiled request, original lyrics, model manifest, runtime and SHA](../../reports/ai-3min/music-results/yue2_q8_180s_cot_full_en.json) (request SHA-256 `785da3e78bba29696ed76d42aad02f51418ea49607a0e860df67e618dd10a019`).

**Actual output:** [Play song](../../audio/music/ai-3min/yue2_q8_180s_cot_full_en.mp3) · 184.00s native · 48000Hz / 2 channels; original WAV SHA-256 `9ee68e98edb5d052aaf44d8a3a45a334474c3e818158ef6925c20f9ae7a217cc`.

**Validation:** CRC and original WAV/MP3 SHA matched; PCM16 48k stereo, waveform RMS and near-fullscale count recomputed; original caption/lyrics matched manifest.

## Q8 corrective — flash_q8_explicit_en

**Actual model/precision:** ace_music, Q8_0. Language: English.

**Exact caption:** English lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact original lyrics:**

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

**Actual request and all settings:** [Verbatim compiled request, original lyrics, model manifest, runtime and SHA](../../reports/paired-audit/music-q8-cases/flash_q8_explicit_en.json) (request SHA-256 `34f7f8945c0e5b279090a860931dacc5e4d5e56d4f18013abbd05d2620c1ecce`).

**Actual output:** [Play song](../../audio/music/corrective-q8/flash_q8_explicit_en.mp3) · 30.00s native · 48000Hz / 2 channels; original WAV SHA-256 `930dac42c39ecddf25a1dcab735e65bc01d0331c81ac48f4ca12f1089259341e`.

**Validation:** Exact WAV SHA and independent waveform checks recorded; see case file.

## Q8 corrective — flash_q8_explicit_es

**Actual model/precision:** ace_music, Q8_0. Language: Spanish.

**Exact caption:** Spanish lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact original lyrics:**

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

**Actual request and all settings:** [Verbatim compiled request, original lyrics, model manifest, runtime and SHA](../../reports/paired-audit/music-q8-cases/flash_q8_explicit_es.json) (request SHA-256 `338819a4e53091d9235aaad8ffebffe543fff06e797a6799a33c887d6ee0861f`).

**Actual output:** [Play song](../../audio/music/corrective-q8/flash_q8_explicit_es.mp3) · 30.00s native · 48000Hz / 2 channels; original WAV SHA-256 `493fc4d817af457c0527a4f8faaad1cc6dccde460e22f575929a3173d169c5a5`.

**Validation:** Exact WAV SHA and independent waveform checks recorded; see case file.

## Q8 corrective — flash_q8_explicit_hi

**Actual model/precision:** ace_music, Q8_0. Language: Hindi.

**Exact caption:** Hindi lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact original lyrics:**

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

**Actual request and all settings:** [Verbatim compiled request, original lyrics, model manifest, runtime and SHA](../../reports/paired-audit/music-q8-cases/flash_q8_explicit_hi.json) (request SHA-256 `26b7c285cd6d554fefeac49f6eabbc3271381994bafb1e367f205f04ff7b3193`).

**Actual output:** [Play song](../../audio/music/corrective-q8/flash_q8_explicit_hi.mp3) · 29.88s native · 48000Hz / 2 channels; original WAV SHA-256 `8ddb2ae654d75d2e714d37a7fe3595f0fb6e972bf9692ca777a4b970214da8c3`.

**Validation:** Exact WAV SHA and independent waveform checks recorded; see case file.

## Q8 corrective — flash_q8_explicit_ja

**Actual model/precision:** ace_music, Q8_0. Language: Japanese.

**Exact caption:** Japanese lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact original lyrics:**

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

**Actual request and all settings:** [Verbatim compiled request, original lyrics, model manifest, runtime and SHA](../../reports/paired-audit/music-q8-cases/flash_q8_explicit_ja.json) (request SHA-256 `233ee37db0202bf6ec8514fed0c8c7bb1ac392024211134345354b9e0f48479a`).

**Actual output:** [Play song](../../audio/music/corrective-q8/flash_q8_explicit_ja.mp3) · 30.00s native · 48000Hz / 2 channels; original WAV SHA-256 `87bdbf42bb1a476c818e5636498ad67378c4e21647d77dca12c61b15add6645b`.

**Validation:** Exact WAV SHA and independent waveform checks recorded; see case file.

## Q8 corrective — yue2_q8_cot_full_en

**Actual model/precision:** yue2, Q8_0 main + F16 VAE. Language: English.

**Exact caption:** English lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact original lyrics:**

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

**Actual request and all settings:** [Verbatim compiled request, original lyrics, model manifest, runtime and SHA](../../reports/paired-audit/music-q8-cases/yue2_q8_cot_full_en.json) (request SHA-256 `c9ce20229dd04c6aeab6f69739a0268c0d61060e7a8fa8797c15660204b47576`).

**Actual output:** [Play song](../../audio/music/corrective-q8/yue2_q8_cot_full_en.mp3) · 59.88s native · 48000Hz / 2 channels; original WAV SHA-256 `7545b5408c5313db09ff1011e5020d020915d1bec373dd68077f629dc98b84b8`.

**Validation:** Exact WAV SHA and independent waveform checks recorded; see case file.

## Q8 corrective — yue2_q8_cot_full_zh

**Actual model/precision:** yue2, Q8_0 main + F16 VAE. Language: Mandarin Chinese.

**Exact caption:** Mandarin Chinese lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Exact original lyrics:**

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

**Actual request and all settings:** [Verbatim compiled request, original lyrics, model manifest, runtime and SHA](../../reports/paired-audit/music-q8-cases/yue2_q8_cot_full_zh.json) (request SHA-256 `1eb158121473d6e983702e21e82a7c6041f2fecedd829e2f5e4fe2447853b2b3`).

**Actual output:** [Play song](../../audio/music/corrective-q8/yue2_q8_cot_full_zh.mp3) · 49.96s native · 48000Hz / 2 channels; original WAV SHA-256 `8d9e7d453282658e3179ce99226199a2db122ad64376b40b5a9bd56dadb4ca54`.

**Validation:** Exact WAV SHA and independent waveform checks recorded; see case file.

## Correctness of use

Initial Turbo/XL used correct native text-to-music routes. Flash Q4 and YuE2 Q4 were supported lower-precision choices; Q8 runs corrected the comparison limitations (explicit language and full score planning for YuE2), not a guarantee of better listener quality. See [corrective details](../paired-audit/music-q8-corrective.md) and [long-form manifest and runner](../../reproducibility/retests/MUSIC_3MIN_README.md). ACE-Step XL supplies EN/HI/BN; Flash verified EN/HI long-form; YuE2 EN only among requested languages; the unsupported cases were omitted rather than translated or substituted. Near-full-scale/clipping metrics are preserved; blind human listening remains pending.
