# Corrective native speech translation and exact Chatterbox V3 retest — 29 December 2026

**Executed, recovered, and independently verified.** These are real new Kaggle T4 results (interactive runtime). Both GPU workers exited 0. All 28 original native FLOAT WAVs match the result SHA-256, recorded frame count, sample rate, RMS and peak independently decoded from the recovered archives. All 28 are finite, non-silent, and unretimed. All 28 separately encoded MP3 listening copies are accessible directly; each native WAV is also available individually, without requiring local workspace access. No model weights, private logs or intermediate token arrays are published.

- [Machine-readable M4T results and independent ASR](../retests/m4t-corrective-results.json).
- [Machine-readable Chatterbox V3 results and independent ASR](../retests/chatterbox-v3-corrective-results.json).
- [Reproducible corrective runner](../../reproducibility/retests/translation_retest.py) and [launch instructions](../../reproducibility/retests/translation_retest_README.md).

## 1. SeamlessM4T-v2-Large — native Mandarin speech → English speech

This tests the exact same six previously used Mandarin source WAVs (104.8167 seconds total) from Kokoro v1.1 zh zf_001. Their original bytes were independently recovered from the published fixture archive and SHA-256 matched to every inference record. Original 24 kHz source was correctly polyphase-resampled to 16 kHz; the output is native 16 kHz speech, not a TTS replacement. Official model `facebook/seamless-m4t-v2-large@a9a2b5db56668902d716030f9b6c50ca7ae993b4`, Transformers 4.51.3, FP16 on Tesla T4. All ten checkpoint files checked against publisher SHA/Git blob metadata. Strict load returned zero missing, unexpected, mismatched or error keys. Source and target languages were documented.

The corrected runner returned intermediate model text and unit tokens as well as the actual waveform length, and compared the original default decoding with bounded text beam4 (text_num_beams=4, text_max_new_tokens=256). Speaker IDs 0 and 2 were checked within the official 200-speaker range. Both IDs generated **identical text and unit tokens** on each same-input/strategy pair; the speaker changes only the native vocoder voice, not translation content. IDs are not verified male/female labels.

| Strategy | Speaker ID | Outputs | Native speech | GPU generation | Mean model-text lexical F1 vs reference | Mean ASR lexical F1 vs reference | Mean per-turn ASR WER vs model's own text |
|---|---:|---:|---:|---:|---:|---:|---:|
| default | 0 | 6/6 | 87.28 s | 16.45 s | 0.6685 | 0.6685 | 0.00% |
| default | 2 | 6/6 | 87.28 s | 14.95 s | 0.6685 | 0.6692 | 1.84% |
| beam4 | 0 | 6/6 | 90.48 s | 17.71 s | 0.6838 | 0.6804 | 0.35% |
| beam4 | 2 | 6/6 | 90.48 s | 17.42 s | 0.6838 | 0.6804 | 0.35% |

24/24 native outputs; total 355.52 seconds audio, 66.53 seconds measured GPU generation across all four variants. Zero near-fullscale samples; highest peak 0.876. Speaker0 default's new six ASR outputs normalized exactly to model-emitted text. This confirms that the earlier semantic omissions were already in the generated translation text, not merely in the voice synthesizer or playback. Beam4 improved the mean lexical overlap only slightly (0.6685 → 0.6838 for emitted text); it recovered turtle content and the "two liters per minute" statement but still omitted the twenty-liter/ten-minute result, public transport/energy advice and final contribution sentence. No voice setting fixed omissions. These word-overlap/ASR agreement diagnostics are **not human translation accuracy, voice-quality or MOS scores**. No subjective speaker-naturalness winner declared.

### Every exact source input and every variant output

Each turn below displays the actual Mandarin supplied to generate the original input WAV, one reference translation, then the actual model-emitted text and independently recognized spoken output for both speakers and both strategies. ASR is CPU int8 faster-whisper tiny.en, fixed English, beam 5, no VAD; exact WAV SHA linked in the metrics JSON. Punctuation and ASR spelling can differ.

### Input 1 — mandarin_01.wav

**Original source:** [Listen to exact-source MP3 copy](../../audio/turns/matched-heart-and-mandarin/mandarin_01.mp3) · 16.853 s · original source WAV SHA-256 `8f4741daeb55e487f5f02ba721dc493f251fbfedb862fc833056e65a9e12d9dd`.

**Mandarin input:** 环境对每一个人都很重要。干净的空气、清洁的水和肥沃的土壤让人们能够健康地生活。森林和河流也为许多动物提供食物和住所。如果我们保护这些自然资源，下一代就能拥有更安全、更健康的生活。

**Expected English reference:** The environment is important to everyone. Clean air, clean water and fertile soil allow people to live healthy lives. Forests and rivers also provide food and shelter for many animals. If we protect these natural resources, the next generation can have a safer, healthier life.

#### Original default decoding

**Actual model-emitted translation (both speakers, identical tokens):** The environment is important for everyone, clean air, clean water and fertile soil allow people to live healthy lives, forests and rivers also provide food and shelter for many animals, and if we protect these natural resources, the next generation will have a safer and healthier life.

- **Speaker 0:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-default-speaker0-turn01.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-default-speaker0-turn01.wav) · 15.98 s; GPU 3.962 s. **Independent ASR:** The environment is important for everyone, clean air, clean water and fertile soil allow people to live healthy lives. Forests and rivers also provide food and shelter for many animals. And if we protect these natural resources, the next generation will have a safer and healthier life.
- **Speaker 2:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-default-speaker2-turn01.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-default-speaker2-turn01.wav) · 15.98 s; GPU 2.417 s. **Independent ASR:** The environment is important for everyone, clean air, clean water and fertile soil allow people to live healthy lives. Forests and rivers also provide food and shelter for many animals. And if we protect these natural resources, the next generation will have a safer and healthier life.

#### Text beam4 corrective decoding

**Actual model-emitted translation (both speakers, identical tokens):** The environment is important for everyone. Clean air, clean water and fertile soil allow people to live healthy lives. Forests and rivers also provide food and shelter for many animals. If we protect these natural resources, the next generation will have a safer and healthier life.

- **Speaker 0:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-beam4-speaker0-turn01.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-beam4-speaker0-turn01.wav) · 16.16 s; GPU 2.806 s. **Independent ASR:** The environment is important for everyone. Clean air, clean water and fertile soil allow people to live healthy lives. Forests and rivers also provide food and shelter for many animals. If we protect these natural resources, the next generation will have a safer and healthier life.
- **Speaker 2:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-beam4-speaker2-turn01.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-beam4-speaker2-turn01.wav) · 16.16 s; GPU 2.739 s. **Independent ASR:** The environment is important for everyone. Clean air, clean water and fertile soil allow people to live healthy lives. Forests and rivers also provide food and shelter for many animals. If we protect these natural resources, the next generation will have a safer and healthier life.

### Input 2 — mandarin_02.wav

**Original source:** [Listen to exact-source MP3 copy](../../audio/turns/matched-heart-and-mandarin/mandarin_02.mp3) · 17.408 s · original source WAV SHA-256 `577ce6f8e30e90597fdae38800e5069cfa31fd94dac44b1024c73c6bfe64819a`.

**Mandarin input:** 近几十年来，人类大量燃烧煤炭、石油和天然气，释放了许多二氧化碳。这些气体使地球变暖。气候变化可能带来更频繁的热浪、严重的洪水和海平面上升。我们应该节约能源，并尽可能使用公共交通。

**Expected English reference:** In recent decades, people have burned large amounts of coal, oil and natural gas, releasing much carbon dioxide. These gases warm the Earth. Climate change can bring more frequent heat waves, severe floods and rising sea levels. We should save energy and use public transport whenever possible.

#### Original default decoding

**Actual model-emitted translation (both speakers, identical tokens):** In recent decades, humans have been burning a lot of coal, oil and natural gas, releasing a lot of carbon dioxide, and these gases are warming the Earth, and climate change could lead to more frequent heat waves, severe flooding, and rising sea levels.

- **Speaker 0:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-default-speaker0-turn02.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-default-speaker0-turn02.wav) · 14.10 s; GPU 2.398 s. **Independent ASR:** In recent decades, humans have been burning a lot of coal, oil and natural gas, releasing a lot of carbon dioxide, and these gases are warming the earth, and climate change could lead to more frequent heat waves, severe flooding and rising sea levels.
- **Speaker 2:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-default-speaker2-turn02.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-default-speaker2-turn02.wav) · 14.10 s; GPU 2.353 s. **Independent ASR:** In recent decades, humans have been burning a lot of coal, oil and natural gas, releasing a lot of carbon dioxide, and these gases are warming the earth, and climate change could lead to more frequent heat waves severe flooding and rising sea levels.

#### Text beam4 corrective decoding

**Actual model-emitted translation (both speakers, identical tokens):** In the last few decades, humans have been burning a lot of coal, oil and natural gas, releasing a lot of carbon dioxide, and these gases are warming the Earth, and climate change could lead to more frequent heat waves, severe flooding, and rising sea levels.

- **Speaker 0:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-beam4-speaker0-turn02.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-beam4-speaker0-turn02.wav) · 14.22 s; GPU 2.677 s. **Independent ASR:** In the last few decades, humans have been burning a lot of coal, oil and natural gas, releasing a lot of carbon dioxide, and these gases are warming the earth, and climate change could lead to more frequent heat waves, severe flooding and rising sea levels.
- **Speaker 2:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-beam4-speaker2-turn02.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-beam4-speaker2-turn02.wav) · 14.22 s; GPU 2.626 s. **Independent ASR:** In the last few decades, humans have been burning a lot of coal, oil and natural gas, releasing a lot of carbon dioxide, and these gases are warming the earth, and climate change could lead to more frequent heat waves, severe flooding and rising sea levels.

### Input 3 — mandarin_03.wav

**Original source:** [Listen to exact-source MP3 copy](../../audio/turns/matched-heart-and-mandarin/mandarin_03.mp3) · 16.469 s · original source WAV SHA-256 `6506801d5bf6e92cdf53f7b0941b610e5525cecdc7d99315407d01c04822939d`.

**Mandarin input:** 塑料垃圾进入海洋后，很容易伤害海龟、海鸟和鱼类。它还可能变成越来越小的颗粒，进入食物链。请大家尽量使用可重复使用的水瓶和购物袋，不要把垃圾扔进河里，并参加社区的海滩清洁活动。

**Expected English reference:** Plastic waste entering the ocean can easily harm sea turtles, seabirds and fish. It may also break into smaller particles and enter the food chain. Please use reusable water bottles and shopping bags whenever possible, never throw rubbish into rivers, and take part in community beach cleanups.

#### Original default decoding

**Actual model-emitted translation (both speakers, identical tokens):** Plastic waste enters the ocean after it is easy to harm seabirds and fish, and it can become smaller and smaller particles in the food chain. Please try to use reusable water bottles and shopping bags, do not throw garbage into the river and participate in community beach cleaning activities.

- **Speaker 0:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-default-speaker0-turn03.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-default-speaker0-turn03.wav) · 16.02 s; GPU 2.691 s. **Independent ASR:** Plastic waste enters the ocean after it is easy to harm seabirds and fish, and it can become smaller and smaller particles in the food chain. Please try to use reusable water bottles and shopping bags, do not throw garbage into the river and participate in community beach cleaning activities.
- **Speaker 2:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-default-speaker2-turn03.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-default-speaker2-turn03.wav) · 16.02 s; GPU 2.709 s. **Independent ASR:** Plastic waste enters the ocean after it is easy to harm seabirds and fish, and it can become smaller and smaller particles in the food chain. Please try to use reusable water bottles and shopping bags, do not throw garbage into the river and participate in community beach cleaning activities.

#### Text beam4 corrective decoding

**Actual model-emitted translation (both speakers, identical tokens):** Plastic waste enters the ocean after it's easy to harm turtles, seabirds and fish, and it can become smaller and smaller particles in the food chain. Please try to use reusable water bottles and shopping bags, don't throw garbage into the river, and participate in community beach cleaning activities.

- **Speaker 0:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-beam4-speaker0-turn03.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-beam4-speaker0-turn03.wav) · 16.16 s; GPU 3.215 s. **Independent ASR:** Plastic waste enters the ocean after it's easy to harm turtles, seabirds and fish, and it can become smaller and smaller particles in the food chain. Please try to use reusable water bottles and shopping bags. Don't throw garbage into the river and participate in community beach cleaning activities.
- **Speaker 2:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-beam4-speaker2-turn03.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-beam4-speaker2-turn03.wav) · 16.16 s; GPU 3.112 s. **Independent ASR:** Plastic waste enters the ocean after it's easy to harm turtles, seabirds and fish, and it can become smaller and smaller particles in the food chain. Please try to use reusable water bottles and shopping bags don't throw garbage into the river and participate in community beach cleaning activities.

### Input 4 — mandarin_04.wav

**Original source:** [Listen to exact-source MP3 copy](../../audio/turns/matched-heart-and-mandarin/mandarin_04.mp3) · 17.237 s · original source WAV SHA-256 `3f13874a33ef79a1d242ab9c9ad3ca4dd2790c1ec280c5d1335098b1ea46ce9d`.

**Mandarin input:** 生物多样性意味着一个地区拥有许多不同的植物、动物和微生物。蜜蜂帮助花朵授粉，树木为鸟儿提供住所，土壤中的生物则帮助分解落叶。我们可以种植本地植物，减少农药使用，并保护野生动物的栖息地。

**Expected English reference:** Biodiversity means an area has many different plants, animals and microorganisms. Bees help pollinate flowers, trees provide shelter for birds, and organisms in the soil help break down fallen leaves. We can plant native species, reduce pesticide use and protect wildlife habitats.

#### Original default decoding

**Actual model-emitted translation (both speakers, identical tokens):** Biodiversity means that a region has many different plants, animals and microbes. Bees help pollinate flowers, trees provide shelter for birds, and the soil's organisms help decompose the leaves. We can grow local plants, reduce pesticide use, and protect wildlife.

- **Speaker 0:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-default-speaker0-turn04.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-default-speaker0-turn04.wav) · 15.38 s; GPU 2.640 s. **Independent ASR:** Biodiversity means that a region has many different plants, animals and microbes. Bees help pollinate flowers, trees provide shelter for birds, and the soil's organisms help decompose the leaves. We can grow local plants, reduce pesticide use, and protect wildlife.
- **Speaker 2:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-default-speaker2-turn04.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-default-speaker2-turn04.wav) · 15.38 s; GPU 2.631 s. **Independent ASR:** Biodiversity means that a region has many different plants, animals and microbes. Bees help pollinate flowers, trees provide shelter for birds, and the soil organisms help decompose the leaves. We can grow local plants, reduce pesticide use and protect wildlife.

#### Text beam4 corrective decoding

**Actual model-emitted translation (both speakers, identical tokens):** Biodiversity means that a region has many different plants, animals and microbes. Bees help pollinate flowers, trees provide shelter for birds, and organisms in the soil help decompose leaves. We can grow local plants, reduce the use of pesticides, and protect wildlife.

- **Speaker 0:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-beam4-speaker0-turn04.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-beam4-speaker0-turn04.wav) · 15.60 s; GPU 3.041 s. **Independent ASR:** Biodiversity means that a region has many different plants, animals and microbes. Bees help pollinate flowers, trees provide shelter for birds, and organisms in the soil help decompose leaves. We can grow local plants, reduce the use of pesticides, and protect wildlife.
- **Speaker 2:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-beam4-speaker2-turn04.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-beam4-speaker2-turn04.wav) · 15.60 s; GPU 2.993 s. **Independent ASR:** Biodiversity means that a region has many different plants, animals and microbes. Bees help pollinate flowers, trees provide shelter for birds, and organisms in the soil help decompose leaves. We can grow local plants, reduce the use of pesticides, and protect wildlife.

### Input 5 — mandarin_05.wav

**Original source:** [Listen to exact-source MP3 copy](../../audio/turns/matched-heart-and-mandarin/mandarin_05.mp3) · 17.600 s · original source WAV SHA-256 `3b9f999932a955c16392c030ff193c8cf86bfbd317d7fff5b08e3b44210e70ce`.

**Mandarin input:** 在学校，我们可以通过小小的改变来节约水和电。离开教室时关灯，洗手后关紧水龙头，并及时报告漏水的地方。假设一个水龙头每分钟浪费两升水，那么十分钟就会浪费二十升水。请大家记住这个简单的例子。

**Expected English reference:** At school, we can save water and electricity through small changes. Switch off lights when leaving a classroom, close taps tightly after washing your hands, and report leaks promptly. If a tap wastes two litres of water per minute, it will waste twenty litres in ten minutes. Please remember this simple example.

#### Original default decoding

**Actual model-emitted translation (both speakers, identical tokens):** In schools, we can save water and electricity by making small changes, turning off the lights when leaving the classroom, washing our hands, and closing the faucet and reporting the leakage in a timely manner.

- **Speaker 0:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-default-speaker0-turn05.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-default-speaker0-turn05.wav) · 11.06 s; GPU 2.237 s. **Independent ASR:** In schools we can save water and electricity by making small changes, turning off the lights when leaving the classroom, washing our hands and closing the faucet and reporting the leakage in a timely manner.
- **Speaker 2:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-default-speaker2-turn05.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-default-speaker2-turn05.wav) · 11.06 s; GPU 2.225 s. **Independent ASR:** In schools we can save water and electricity by making small changes, turning off the lights when leaving the classroom, washing our hands, and closing the faucet and reporting the leakage in a time be matter.

#### Text beam4 corrective decoding

**Actual model-emitted translation (both speakers, identical tokens):** In school, we can save water and electricity by making small changes. When we leave the classroom, turn off the lights, wash our hands, close the faucet, and report the leak in a timely manner. Let's say a faucet wastes two liters of water per minute.

- **Speaker 0:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-beam4-speaker0-turn05.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-beam4-speaker0-turn05.wav) · 13.60 s; GPU 3.247 s. **Independent ASR:** In school, we can save water and electricity by making small changes. When we leave the classroom, turn off the lights, wash our hands, close the faucet, and report the leak in a timely manner. Let's say a faucet weighs two liters of water per minute.
- **Speaker 2:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-beam4-speaker2-turn05.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-beam4-speaker2-turn05.wav) · 13.60 s; GPU 3.200 s. **Independent ASR:** In school, we can save water and electricity by making small changes. When we leave the classroom, turn off the lights, wash our hands, close the faucet, and report the leak in a timely manner. Let's say a faucet weighs two liters of water per minute.

### Input 6 — mandarin_06.wav

**Original source:** [Listen to exact-source MP3 copy](../../audio/turns/matched-heart-and-mandarin/mandarin_06.mp3) · 19.249 s · original source WAV SHA-256 `3ce5caca7bc3db9831112f3644c3cd40334caec543fff1b5f63c962d10c6c2d2`.

**Mandarin input:** 请从今天开始选择三个实际行动。第一，走路或者骑自行车去附近的地方。第二，减少一次性塑料用品的使用。第三，不要浪费食物。每周记录自己的进展，并和同学分享经验。如果大家一起努力，就能为保护地球作出贡献。

**Expected English reference:** Choose three practical actions starting today. First, walk or cycle to nearby places. Second, reduce the use of single-use plastic products. Third, do not waste food. Record your progress every week and share your experiences with classmates. If everyone works together, we can contribute to protecting the Earth.

#### Original default decoding

**Actual model-emitted translation (both speakers, identical tokens):** Please start today by choosing three practical actions: first, walk or ride a bicycle to nearby places, second, reduce the use of disposable plastic items, third, don't waste food, record your progress every week and share your experiences with your classmates.

- **Speaker 0:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-default-speaker0-turn06.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-default-speaker0-turn06.wav) · 14.74 s; GPU 2.519 s. **Independent ASR:** Please start today by choosing three practical actions. First, walk or ride a bicycle to nearby places. Second, reduce the use of disposable plastic items. Third, don't waste food. Record your progress every week and share your experiences with your classmates.
- **Speaker 2:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-default-speaker2-turn06.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-default-speaker2-turn06.wav) · 14.74 s; GPU 2.614 s. **Independent ASR:** Please start today by choosing three practical actions. First, walk or ride a bicycle to nearby places. Second, reduce the use of disposable plastic items. Third, don't waste food. Record your progress every week and share your experiences with your classmates.

#### Text beam4 corrective decoding

**Actual model-emitted translation (both speakers, identical tokens):** Please start today by choosing three practical actions: first, walk or ride a bicycle to nearby places, second, reduce the use of disposable plastic items, third, don't waste food, record your progress every week, and share your experiences with your classmates.

- **Speaker 0:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-beam4-speaker0-turn06.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-beam4-speaker0-turn06.wav) · 14.74 s; GPU 2.728 s. **Independent ASR:** Please start today by choosing three practical actions. First, walk or ride a bicycle to nearby places. Second, reduce the use of disposable plastic items. Third, don't waste food. Record your progress every week and share your experiences with your classmates.
- **Speaker 2:** [Listen to actual generated speech](../../audio/retests/m4t-corrective/m4t-beam4-speaker2-turn06.mp3) · [Original native FLOAT WAV](../../evidence/retests/m4t-corrective/native/m4t-beam4-speaker2-turn06.wav) · 14.74 s; GPU 2.751 s. **Independent ASR:** Please start today by choosing three practical actions. First, walk or ride a bicycle to nearby places. Second, reduce the use of disposable plastic items. Third, don't waste food. Record your progress every week and share your experiences with your classmates.

## 2. Chatterbox Multilingual V3 — exact English and Hindi TTS, not speech-to-speech

The previous short Chatterbox comparison was labeled V3 but lacked logged explicit checkpoint selector. Its official default without a selector is V2. This actual corrective run explicitly used `t3_model='v3'`, the pinned source commit `cc812d31d4a9b05452a1b906b086f5417a4cbd4a`, checkpoint `ResembleAI/chatterbox@5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18` and official `t3_mtl23ls_v3.safetensors`, S3Gen and built-in `conds.pt`. Six checkpoint files checksum-verified, official FP32 inference on T4. The actual publisher's `PerthImplicitWatermarker` was used; all four original unmodified FLOAT WAVs returned 1.0 on the official watermark detector. No replacement TTS or external reference.

Two exact earlier input **texts** were rendered with correct language IDs, default CFG 0.5 and controlled CFG 0.3 (EN) / 0 (HI), constant exaggeration 0.5 and seed 0. These are text-to-speech outputs; Chatterbox does not translate or answer questions itself. An independent audio transcript indicates what the recognizer heard, not a model-generated answer text. 4/4 native WAVs, total 27.52 seconds, 40.10 seconds generation (first English sample includes first-inference overhead). No human listening/MOS test yet.

### Exact English input text

Hi Arjun! I finally found a train to Jaipur for Saturday morning. It leaves New Delhi at seven fifteen. Does that work for you?

#### default · CFG 0.5

- [Listen to actual generated voice](../../audio/retests/chatterbox-v3-corrective/chatterbox-v3-en-default-turn01.mp3) · [Original native FLOAT WAV](../../evidence/retests/chatterbox-v3-corrective/native/chatterbox-v3-en-default-turn01.wav)
- Native 6.84 s; GPU 20.73 s; peak 0.9919; count ≥0.999 absolute amplitude: 0; official watermark detector 1.000.
- **Independent ASR (tiny.en, English forced):** Hi, Arjun. I finally found a train to Jaipur for Saturday morning. It leaves New Deli at 715. Does that work for you?

#### controlled · CFG 0.3

- [Listen to actual generated voice](../../audio/retests/chatterbox-v3-corrective/chatterbox-v3-en-controlled-turn01.mp3) · [Original native FLOAT WAV](../../evidence/retests/chatterbox-v3-corrective/native/chatterbox-v3-en-controlled-turn01.wav)
- Native 6.64 s; GPU 6.24 s; peak 0.9922; count ≥0.999 absolute amplitude: 0; official watermark detector 1.000.
- **Independent ASR (tiny.en, English forced):** Hi, Arjun. I finally found a train to Jaipur for Saturday morning. It leaves new Deli at 715. Does that work for you?

### Exact Hindi input text

हाँ, यह समय बिल्कुल ठीक है। बस ध्यान रखना कि हमें स्टेशन पर आधा घंटा पहले पहुँचना है। मैं सुबह छह बजे घर से निकल जाऊँगा।

#### default · CFG 0.5

- [Listen to actual generated voice](../../audio/retests/chatterbox-v3-corrective/chatterbox-v3-hi-default-turn02.mp3) · [Original native FLOAT WAV](../../evidence/retests/chatterbox-v3-corrective/native/chatterbox-v3-hi-default-turn02.wav)
- Native 6.92 s; GPU 6.53 s; peak 1.0174; count ≥0.999 absolute amplitude: 1; official watermark detector 1.000.
- **Independent ASR (multilingual tiny, Hindi forced):** Yes, yes, in this we have to keep on doing good. We must keep on doing good, but we must keep on doing good. I will keep on doing good.

#### controlled · CFG 0

- [Listen to actual generated voice](../../audio/retests/chatterbox-v3-corrective/chatterbox-v3-hi-controlled-turn02.mp3) · [Original native FLOAT WAV](../../evidence/retests/chatterbox-v3-corrective/native/chatterbox-v3-hi-controlled-turn02.wav)
- Native 7.12 s; GPU 6.60 s; peak 0.9831; count ≥0.999 absolute amplitude: 0; official watermark detector 1.000.
- **Independent ASR (multilingual tiny, Hindi forced):** High asa me bilkulti khe bhas diandukna khi amestation par ataganta pehri bhochna hai me sube che bhaji kharsinika jonga

Both English outputs were recognized as the complete Jaipur train question (minor "New Deli" spelling and 7:15 formatting). Hindi default's independent ASR yielded unrelated repetitive English-like text; controlled CFG0 gave a phonetic Latin-script approximation of the Hindi sentence. This suggests a useful controlled-setting direction, but the multilingual tiny ASR is too weak here to certify intelligibility, correct Hindi pronunciation or a voice winner. A stronger Hindi recognizer and bilingual blind listening are needed.

**Waveform safety:** three Chatterbox raw WAVs had zero near-fullscale samples. Hindi default had one FLOAT sample above ±1 (peak 1.0174); the native file is unchanged. Its separate MP3 listening copy uses −1 dB gain only, to avoid clipping at playback; all other listening copies have no gain adjustment. Neither EQ, time manipulation nor watermark removal was performed. Watermark results apply to original raw WAVs; the MP3 copies were not independently watermark-tested.

## 3. Conclusion and follow-up

- Native M4T use is verified and voice control now tested validly. Speaker choice changes the vocoder sound without changing translation; compare the two native audio variants by listening. For completeness, sentence-aligned source windows and quantified semantic checks remain useful; do not claim perfect translation or a voice quality winner based on overlap alone.
- Explicit Chatterbox V3 is genuinely working. English is a reasonable TTS starting point, and CFG0 is the more promising Hindi sample in this small test, not proven best. Retest Hindi with independent large-v3 ASR and native Hindi listeners, then evaluate language-appropriate synthetic reference voices and longer text.
- Preserve both failed/malformed outputs and corrected variants. Nothing in this retest establishes real-time dialogue, general translation accuracy, or subjective sound quality across models.

All raw originals and listening copies are linked above. Exact prior input transcripts and outputs remain in [the historical paired speech translation report](translation-input-output.md).
