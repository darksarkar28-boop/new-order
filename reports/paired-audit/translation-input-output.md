# Speech translation, TTS and cascaded translation: exact input → output

This is an inventory of previously generated recordings, not a reconstructed test. Original source wording, expected translations, explicitly model-emitted text, and independent ASR of the actual recording are separate fields. Every direct listening link is a compressed copy of a saved waveform.

## Shared six Mandarin→English native speech translation inputs

All three native translation models received the exact six Kokoro zf_001 Mandarin 24kHz audio files (104.8167 seconds). The Meta encoders received the properly resampled 16kHz signal; no intermediary standalone TTS generated their outputs.

### Input 01

**Actual source audio:** [Play Mandarin input](../../audio/turns/matched-heart-and-mandarin/mandarin_01.mp3) — 16.853s, original SHA-256 `8f4741daeb55e487f5f02ba721dc493f251fbfedb862fc833056e65a9e12d9dd`

**Exact source Mandarin text:** 环境对每一个人都很重要。干净的空气、清洁的水和肥沃的土壤让人们能够健康地生活。森林和河流也为许多动物提供食物和住所。如果我们保护这些自然资源，下一代就能拥有更安全、更健康的生活。

**Expected English reference:** The environment is important to everyone. Clean air, clean water and fertile soil allow people to live healthy lives. Forests and rivers also provide food and shelter for many animals. If we protect these natural resources, the next generation can have a safer, healthier life.

#### LIVoice-Simul-4B

**Actual native output audio:** [Play native output](../../audio/turns/livoice-mandarin/native-01.mp3) — 17.480s

**Actual model-emitted text:** The environment is very important to everyone. Clean air, clean water, and fertile soil enable people to live healthily. Forests and rivers also provide food and shelter for many animals. If we protect these natural resources, the next generation can have a safer, healthier life.

**Independent ASR of actual audio:** the environment. It's very important to everyone. Clean air, clean water and fertile soil enable people to live healthily. Forests and rivers also provide food and shelter for many animals. If we protect these natural resources, the next generation can have a safer, healthier life.

**Lexical F1 vs reference:** 0.90110 (not semantic accuracy or naturalness)

#### SeamlessM4T-v2-Large

**Actual native output audio:** [Play native output](../../audio/turns/seamless-m4t/translated_01_raw.mp3) — 16.060s

**Actual model-emitted text:** Intermediate text was not saved in this run; do not infer it from ASR.

**Independent ASR of actual audio:** The environment is important for everyone, clean air, clean water and fertile soil allow people to live a healthy life. Forests and rivers also provide food and shelter for many animals. And if we protect these natural resources, the next generation will have a safer and healthier life.

**Lexical F1 vs reference:** 0.90323 (not semantic accuracy or naturalness)

#### SeamlessStreaming

**Actual native output audio:** [Play native output](../../audio/turns/seamless-streaming/translated_01_raw.mp3) — 18.120s

**Actual model-emitted text:** Intermediate text was not saved in this run; do not infer it from ASR.

**Independent ASR of actual audio:** Clean air is important for everyone. Clean water and fertile soil allow people to live. Healthy lives. Forests and rivers also provide food and shelter for many animals. If we protect these natural resources, the next generation will have a safer and healthier life.

**Lexical F1 vs reference:** 0.92135 (not semantic accuracy or naturalness)

### Input 02

**Actual source audio:** [Play Mandarin input](../../audio/turns/matched-heart-and-mandarin/mandarin_02.mp3) — 17.408s, original SHA-256 `577ce6f8e30e90597fdae38800e5069cfa31fd94dac44b1024c73c6bfe64819a`

**Exact source Mandarin text:** 近几十年来，人类大量燃烧煤炭、石油和天然气，释放了许多二氧化碳。这些气体使地球变暖。气候变化可能带来更频繁的热浪、严重的洪水和海平面上升。我们应该节约能源，并尽可能使用公共交通。

**Expected English reference:** In recent decades, people have burned large amounts of coal, oil and natural gas, releasing much carbon dioxide. These gases warm the Earth. Climate change can bring more frequent heat waves, severe floods and rising sea levels. We should save energy and use public transport whenever possible.

#### LIVoice-Simul-4B

**Actual native output audio:** [Play native output](../../audio/turns/livoice-mandarin/native-02.mp3) — 21.600s

**Actual model-emitted text:** In recent decades, humans have burned large amounts of coal, oil, and natural gas, releasing a lot of carbon dioxide. These gases have made the Earth warmer, and climate change may bring more frequent heat waves, severe flooding and rising sea levels. We should conserve energy, and use public transportation as much as possible.

**Independent ASR of actual audio:** If in recent decades, humans have burned large amounts of coal, oil, and natural gas releasing a lot of carbon dioxide, these gases have made the earth warmer and climate change may bring more frequent heatways, severe flooding and rising sea levels. We should conserve energy and use public transportation as much as possible.

**Lexical F1 vs reference:** 0.75248 (not semantic accuracy or naturalness)

#### SeamlessM4T-v2-Large

**Actual native output audio:** [Play native output](../../audio/turns/seamless-m4t/translated_02_raw.mp3) — 14.100s

**Actual model-emitted text:** Intermediate text was not saved in this run; do not infer it from ASR.

**Independent ASR of actual audio:** In recent decades, humans have been burning a lot of coal, oil and natural gas, releasing a lot of carbon dioxide, and these gases are warming the earth, and climate change could lead to more frequent heat waves, severe flooding and rising sea levels.

**Lexical F1 vs reference:** 0.63736 (not semantic accuracy or naturalness)

#### SeamlessStreaming

**Actual native output audio:** [Play native output](../../audio/turns/seamless-streaming/translated_02_raw.mp3) — 14.900s

**Actual model-emitted text:** Intermediate text was not saved in this run; do not infer it from ASR.

**Independent ASR of actual audio:** In recent decades, humans have burned a lot of coal, oil and natural gas, releasing a lot of carbon dioxide and these cases have warmed the earth and climate change may have led to more frequent heat waves, severe flooding and rising sea levels.

**Lexical F1 vs reference:** 0.63736 (not semantic accuracy or naturalness)

### Input 03

**Actual source audio:** [Play Mandarin input](../../audio/turns/matched-heart-and-mandarin/mandarin_03.mp3) — 16.469s, original SHA-256 `6506801d5bf6e92cdf53f7b0941b610e5525cecdc7d99315407d01c04822939d`

**Exact source Mandarin text:** 塑料垃圾进入海洋后，很容易伤害海龟、海鸟和鱼类。它还可能变成越来越小的颗粒，进入食物链。请大家尽量使用可重复使用的水瓶和购物袋，不要把垃圾扔进河里，并参加社区的海滩清洁活动。

**Expected English reference:** Plastic waste entering the ocean can easily harm sea turtles, seabirds and fish. It may also break into smaller particles and enter the food chain. Please use reusable water bottles and shopping bags whenever possible, never throw rubbish into rivers, and take part in community beach cleanups.

#### LIVoice-Simul-4B

**Actual native output audio:** [Play native output](../../audio/turns/livoice-mandarin/native-03.mp3) — 20.640s

**Actual model-emitted text:** Plastic waste, after it enters the ocean, can easily harm sea turtles, seabirds and fish, and it may also turn into increasingly small particles, entering the food chain. Please use repeat-use water bottles and shopping bags as much as possible, and don't throw the trash into the river, and take part in the community's beach cleanup activity.

**Independent ASR of actual audio:** Plastic waste, after it enters the ocean, can easily harm sea turtles, seabirds and fish, and it may also turn into increasingly small particles, entering the food chain. Please use repeat-use water bottles and shopping bags as much as possible, and don't throw the trash into the river and take part in the community's beach cleanup activity.

**Lexical F1 vs reference:** 0.71028 (not semantic accuracy or naturalness)

#### SeamlessM4T-v2-Large

**Actual native output audio:** [Play native output](../../audio/turns/seamless-m4t/translated_03_raw.mp3) — 16.020s

**Actual model-emitted text:** Intermediate text was not saved in this run; do not infer it from ASR.

**Independent ASR of actual audio:** Plastic waste enters the ocean after it is easy to harm seabirds and fish, and it can become smaller and smaller particles in the food chain. Please try to use reusable water bottles and shopping bags, do not throw garbage into the river and participate in community beach cleaning activities.

**Lexical F1 vs reference:** 0.61856 (not semantic accuracy or naturalness)

#### SeamlessStreaming

**Actual native output audio:** [Play native output](../../audio/turns/seamless-streaming/translated_03_raw.mp3) — 17.500s

**Actual model-emitted text:** Intermediate text was not saved in this run; do not infer it from ASR.

**Independent ASR of actual audio:** Plastic waste is easy to harm seabirds and fish after entering the ocean, and it can become smaller and smaller particles entering. The food chain. Please try to use reusable water bottles and shopping bags. Do not throw garbage into the river and participate in community reach cleanup activities.

**Lexical F1 vs reference:** 0.62500 (not semantic accuracy or naturalness)

### Input 04

**Actual source audio:** [Play Mandarin input](../../audio/turns/matched-heart-and-mandarin/mandarin_04.mp3) — 17.237s, original SHA-256 `3f13874a33ef79a1d242ab9c9ad3ca4dd2790c1ec280c5d1335098b1ea46ce9d`

**Exact source Mandarin text:** 生物多样性意味着一个地区拥有许多不同的植物、动物和微生物。蜜蜂帮助花朵授粉，树木为鸟儿提供住所，土壤中的生物则帮助分解落叶。我们可以种植本地植物，减少农药使用，并保护野生动物的栖息地。

**Expected English reference:** Biodiversity means an area has many different plants, animals and microorganisms. Bees help pollinate flowers, trees provide shelter for birds, and organisms in the soil help break down fallen leaves. We can plant native species, reduce pesticide use and protect wildlife habitats.

#### LIVoice-Simul-4B

**Actual native output audio:** [Play native output](../../audio/turns/livoice-mandarin/native-04.mp3) — 22.240s

**Actual model-emitted text:** Biodiversity means that a region has many different plants, animals and microorganisms, bees help flowers pollinate, trees provide a home for birds, and organisms in the soil help break down fallen leaves. We can plant local plants, reduce pesticide use, and protect the habitat of wildlife.

**Independent ASR of actual audio:** Biodiversity means that a region has many different plants, animals, and microorganisms. Bees help flowers pollinate, trees provide a home for birds, and organisms in the soil help break down fallen leaves. We can plant local plants, reduce pesticides use, and protect the habitat of wildlife.

**Lexical F1 vs reference:** 0.79545 (not semantic accuracy or naturalness)

#### SeamlessM4T-v2-Large

**Actual native output audio:** [Play native output](../../audio/turns/seamless-m4t/translated_04_raw.mp3) — 15.380s

**Actual model-emitted text:** Intermediate text was not saved in this run; do not infer it from ASR.

**Independent ASR of actual audio:** Biodiversity means that a region has many different plants, animals and microbes. Bees help pollinate flowers, trees provide shelter for birds, and the soil's organisms help decompose the leaves. We can grow local plants, reduce pesticide use, and protect wildlife.

**Lexical F1 vs reference:** 0.74699 (not semantic accuracy or naturalness)

#### SeamlessStreaming

**Actual native output audio:** [Play native output](../../audio/turns/seamless-streaming/translated_04_raw.mp3) — 15.371s

**Actual model-emitted text:** Intermediate text was not saved in this run; do not infer it from ASR.

**Independent ASR of actual audio:** Biodiversity means that a region has too many different plant, animal and microbial, obese that help pollinate flowers and provide shelter for birds and organisms in the soil that help decompose. Leave.

**Lexical F1 vs reference:** 0.56757 (not semantic accuracy or naturalness)

### Input 05

**Actual source audio:** [Play Mandarin input](../../audio/turns/matched-heart-and-mandarin/mandarin_05.mp3) — 17.600s, original SHA-256 `3b9f999932a955c16392c030ff193c8cf86bfbd317d7fff5b08e3b44210e70ce`

**Exact source Mandarin text:** 在学校，我们可以通过小小的改变来节约水和电。离开教室时关灯，洗手后关紧水龙头，并及时报告漏水的地方。假设一个水龙头每分钟浪费两升水，那么十分钟就会浪费二十升水。请大家记住这个简单的例子。

**Expected English reference:** At school, we can save water and electricity through small changes. Switch off lights when leaving a classroom, close taps tightly after washing your hands, and report leaks promptly. If a tap wastes two litres of water per minute, it will waste twenty litres in ten minutes. Please remember this simple example.

#### LIVoice-Simul-4B

**Actual native output audio:** [Play native output](../../audio/turns/livoice-mandarin/native-05.mp3) — 22.360s

**Actual model-emitted text:** At school, we can save water and electricity by making small changes. When we leave the classroom, we turn off the lights, after washing our hands, we turn the faucet on, and promptly report the places that are leaking. Suppose a faucet that uses up two liters of water per minute, then in ten minutes, it would use up twenty liters of water. Please remember this simple example.

**Independent ASR of actual audio:** At school, we can save water and electricity by making small changes. When we leave the classroom, we turn off the lights. After washing our hands, we turn the faucet on and promptly report the places that are leaking. Suppose a faucet that uses up two liters of water per minute. Then in 10 minutes, it would use up 20 liters of water. Please remember the simple example.

**Lexical F1 vs reference:** 0.55000 (not semantic accuracy or naturalness)

#### SeamlessM4T-v2-Large

**Actual native output audio:** [Play native output](../../audio/turns/seamless-m4t/translated_05_raw.mp3) — 11.060s

**Actual model-emitted text:** Intermediate text was not saved in this run; do not infer it from ASR.

**Independent ASR of actual audio:** In schools, we can save water and electricity by making small changes, turning off the lights when leaving the classroom, washing our hands, and closing the faucet and reporting the leakage in a timely manner.

**Lexical F1 vs reference:** 0.41379 (not semantic accuracy or naturalness)

#### SeamlessStreaming

**Actual native output audio:** [Play native output](../../audio/turns/seamless-streaming/translated_05_raw.mp3) — 15.374s

**Actual model-emitted text:** Intermediate text was not saved in this run; do not infer it from ASR.

**Independent ASR of actual audio:** In school, we can save water and electricity by making small changes, turning off the lights when we leave the classroom and turning off the faucets after washing our hands and reporting the leakage in a timely. Thank you, Mother.

**Lexical F1 vs reference:** 0.41304 (not semantic accuracy or naturalness)

### Input 06

**Actual source audio:** [Play Mandarin input](../../audio/turns/matched-heart-and-mandarin/mandarin_06.mp3) — 19.249s, original SHA-256 `3ce5caca7bc3db9831112f3644c3cd40334caec543fff1b5f63c962d10c6c2d2`

**Exact source Mandarin text:** 请从今天开始选择三个实际行动。第一，走路或者骑自行车去附近的地方。第二，减少一次性塑料用品的使用。第三，不要浪费食物。每周记录自己的进展，并和同学分享经验。如果大家一起努力，就能为保护地球作出贡献。

**Expected English reference:** Choose three practical actions starting today. First, walk or cycle to nearby places. Second, reduce the use of single-use plastic products. Third, do not waste food. Record your progress every week and share your experiences with classmates. If everyone works together, we can contribute to protecting the Earth.

#### LIVoice-Simul-4B

**Actual native output audio:** [Play native output](../../audio/turns/livoice-mandarin/native-06.mp3) — 20.120s

**Actual model-emitted text:** Please start today by choosing three practical actions. First, walk or ride a bike to places nearby. Second, reduce the use of disposable plastic products. Third, don't waste food. Every week, record your progress and share your experience with your classmates. If everyone works together, we can contribute to protecting the Earth.

**Independent ASR of actual audio:** Please start today by choosing three practical actions. First, talk or ride a bike to places nearby. Second, reduce the use of disposable plastic products. Third, don't waste food every week, record your progress and share your experience with your classmates if everyone works together. We can contribute to protecting the earth.

**Lexical F1 vs reference:** 0.78431 (not semantic accuracy or naturalness)

#### SeamlessM4T-v2-Large

**Actual native output audio:** [Play native output](../../audio/turns/seamless-m4t/translated_06_raw.mp3) — 14.740s

**Actual model-emitted text:** Intermediate text was not saved in this run; do not infer it from ASR.

**Independent ASR of actual audio:** Please start today by choosing three practical actions. First, walk or ride a bicycle to nearby places. Second, reduce the use of disposable plastic items. Third, don't waste food. Record your progress every week and share your experiences with your classmates.

**Lexical F1 vs reference:** 0.65934 (not semantic accuracy or naturalness)

#### SeamlessStreaming

**Actual native output audio:** [Play native output](../../audio/turns/seamless-streaming/translated_06_raw.mp3) — 19.060s

**Actual model-emitted text:** Intermediate text was not saved in this run; do not infer it from ASR.

**Independent ASR of actual audio:** Choose three practical actions from today. Walk or ride a bicycle to near, by places and reduce the use of disposable plastic. Items. Don't waste food. Record your progress every week and share your experiences with your classmates.

**Lexical F1 vs reference:** 0.61364 (not semantic accuracy or naturalness)

## Correct-use audit: three matched models

- **LIVoice-Simul-4B:** actual native experimental CPU INT4/INT8, checkpoint revision a132ea1882f9787da1471b8dc01e9df801d59fed and official source 3744e42bc8dee275a18905ac76632b5a3c290d4e. Source 1920ms chunks and default argmax on Mandarin→English align with official documentation; source speaker condition/official CosyVoice3 decoder with 5 ODE steps. Six outputs 124.44 s, 7615.39 s staged CPU worker, no clipping. The faucet ON rather than OFF error appears in native translation text BEFORE decoder: pronunciation settings cannot fix semantics. Earlier 5/10 step comparison had lower low-amplitude fractions for two 10-step variants, not proof of better voice. True BF16 GPU path requires a supported accelerator (T4 has no native BF16); official real-time server should be measured separately on L4/A100 when available. No Hindi/Bengali or English-to-English mode. [Official pinned source](https://github.com/Tencent/LIVoice-Simul/blob/3744e42bc8dee275a18905ac76632b5a3c290d4e/README.md).
- **M4T-v2:** correct pinned model revision a9a2b5db56668902d716030f9b6c50ca7ae993b4, Transformers 4.51.3, 24→16k polyphase, FP16, speaker ID 0, generate_speech=True. Strict load logs showed no mismatch. Only one voice/default decoding; intermediate translated text not saved. This is incomplete coverage rather than proven wrong sampling. New controlled retest uses valid IDs 0 and 2 (verify config), return_intermediate_token_ids=True, adequate text_max_new_tokens, and optional beam4. Output WAV, exact native text, intermediate tokens and source hash all retained. [Official generation API](https://huggingface.co/docs/transformers/v4.51.3/model_doc/seamless_m4t_v2).
- **SeamlessStreaming:** pinned official SimulEval/streaming_evaluate s2st, correct 16 kHz input; native 100.325s, 224.36s elapsed incl orchestration. Default 320ms segments, threshold .5, no early stop, max_len_b=100, min unit chunk 50. T4 FP16 differs from published FP32 evaluation, not an incorrect API. Separate SeamlessExpressive is a different model, not a switch that makes the same checkpoint expressive. Retest FP32 if fits and actual threshold/flush comparisons. [Official streaming CLI](https://github.com/facebookresearch/seamless_communication/blob/90e2b57ac4d82fa2bfaa25caeffe39ceb8b2ebec/src/seamless_communication/cli/streaming/README.md).
- [Official language capability table](https://github.com/facebookresearch/seamless_communication/blob/90e2b57ac4d82fa2bfaa25caeffe39ceb8b2ebec/docs/m4t/README.md): Hindi, Bengali, English and Mandarin support speech+text input/output; Tamil source speech but text-only output. Hindi/Bengali matched native tests are still not among these 18 results.
- **LIVoice 0.6B:** no separate verified public checkpoint, no audio inference; request blocked. English→English dialogue was discussed but not a supported translation direction. Do not substitute another model.

## Earlier English→Chinese LIVoice smoke

**Exact source words:** Flight seven thirty to Tokyo is not canceled. It moved to gate number twelve at nine forty-five.

**Actual synthetic input:** [Play original 6.08s English input](../../audio/turns/livoice-older/LIVoice-input-English.mp3)

**Actual native output:** [Play 7.64s Mandarin output](../../audio/turns/livoice-older/LIVoice-output-Chinese.mp3)

**Model-emitted Chinese:** 飞往东京的730航班没有取消，它改到了12号登机口，时间是9点45分。

**Independent ASR:** 飛往東京的730航班沒有取消,他改到了12號登記口,時間是9.45分。

**Measured:** 191 speech tokens; source prompt 152 tokens; thinker/talker 208.19s, decoder 32.08s, ASR 4.01s. Key facts 730, Tokyo, not canceled, gate 12 and 9:45 preserved.

## Earlier native English-output variants (Mandarin/Japanese/Korean)

Source: **Google FLEURS** (CC BY 4.0; [dataset card](https://huggingface.co/datasets/google/fleurs), revision 70bb2e84b976b7e960aa89f1c648e09c59f894dd, [license](https://creativecommons.org/licenses/by/4.0/)). Three exact saved public corpus read-speech recordings are compressed to MP3 here; original recording IDs and text follow. No real speaker voice cloning was used; neutral and synthetic Flite reference options were decoded from the same native speech tokens.

- Mandarin: [Play exact saved input/reference](../../audio/turns/livoice-older/cmn_natural.mp3)
- Japanese: [Play exact saved input/reference](../../audio/turns/livoice-older/ja_natural.mp3)
- Korean: [Play exact saved input/reference](../../audio/turns/livoice-older/ko_natural.mp3)
- Synthetic male reference: [Play exact saved input/reference](../../audio/turns/livoice-older/rms.mp3)
- Synthetic female reference: [Play exact saved input/reference](../../audio/turns/livoice-older/slt.mp3)

- Mandarin neutral 5 steps: [Play actual native output](../../audio/turns/livoice-older/LIVoice-English-01-neutral-5-steps.mp3).
- Mandarin neutral 10 steps: [Play actual native output](../../audio/turns/livoice-older/LIVoice-English-02-neutral-10-steps.mp3).
- Mandarin synthetic female reference: [Play actual native output](../../audio/turns/livoice-older/LIVoice-English-03-female-reference.mp3).
- Mandarin synthetic male reference: [Play actual native output](../../audio/turns/livoice-older/LIVoice-English-04-male-reference.mp3).
- Japanese neutral 5 steps: [Play actual native output](../../audio/turns/livoice-older/LIVoice-Japanese-to-English-05-neutral-5-steps.mp3).
- Japanese neutral 10 steps: [Play actual native output](../../audio/turns/livoice-older/LIVoice-Japanese-to-English-06-neutral-10-steps.mp3).
- Korean neutral 5 steps: [Play actual native output](../../audio/turns/livoice-older/LIVoice-Korean-to-English-07-neutral-5-steps.mp3).
- Korean neutral 10 steps: [Play actual native output](../../audio/turns/livoice-older/LIVoice-Korean-to-English-08-neutral-10-steps.mp3).

### Original complete source/translation/transcript evidence

#### Original model evaluation

## Configuration
- Original Tencent checkpoint revision `a132ea1882f9787da1471b8dc01e9df801d59fed`; 27 files and 15,077,805,763 bytes integrity-verified.
- Official source revision `3744e42bc8dee275a18905ac76632b5a3c290d4e`. CPU-only, BF16 compute with 631 in-memory INT4 matrices, 545 raw tensors, one tied alias; all 1,176 learned checkpoint tensors consumed, no missing tensors.
- 1920 ms source chunks, default argmax for Mandarin, WRITE threshold 0.2 for Japanese and Korean. All 3 examples completed EOS.
- Same generated speech tokens for each decoder variant, seed 0. Official CosyVoice3 decoding; no replacement translator or externally synthesized output. Neutral = no speaker embedding or acoustic prompt. Female/male reference variants use a synthetic Flite prompt rather than a real benchmark speaker. Those are an experimental decoder comparison, not the default source-speaker pipeline.
- Independent ASR: faster-whisper-tiny, English. Its transcription is a rough intelligibility check, not human listening or a voice quality rating.
- Source: Google FLEURS, CC BY 4.0, revision 70bb2e84b976b7e960aa89f1c648e09c59f894dd; https://huggingface.co/datasets/google/fleurs . Natural audio only; neutral output or synthetic voice prompts prevent reproducing benchmark speaker timbre.

## Translation accuracy

### cmn_natural
Dataset config: cmn_hans_cn; sentence ID: 1805; recording: 10112798408996336578.wav.
- Input: Scotturb 403 路公共汽车定期发车前往辛特拉 (Sintra)，在罗卡角停靠。
- Reference: Scotturb Bus 403 travels regularly to Sintra, stopping at Cabo da Roca.
- Model: For the 403 bus route, buses depart regularly to New Delhi, and stop at the corner of the road.
- Source: 7.62s; generated speech: 7.32s; 183 speech tokens; warm thinker/talker: 195.5s.

### ja_natural
Dataset config: ja_jp; sentence ID: 1731; recording: 10203675650837159328.wav.
- Input: 群島や湖では、必ずしもヨットは必要ありません。
- Reference: In the archipelagos and lakes you do not necessarily need a yacht.
- Model: At the Guntoya Lake, you don’t necessarily need a yacht.
- Source: 6.96s; generated speech: 3.84s; 96 speech tokens; warm thinker/talker: 208.1s.

### ko_natural
Dataset config: ko_kr; sentence ID: 1959; recording: 10162998993480425742.wav.
- Input: 그래도 관계자의 조언을 듣고 모든 표지판을 지키고, 안전 경고에 세심한 주의를 기울여야 합니다.
- Reference: Still, take advice from authorities, obey all signs, and pay close attention to safety warnings.
- Model: Still, after listening to the staff's advice, all the signs were put up, and we need to pay close attention to safety warnings.
- Source: 7.02s; generated speech: 7.84s; 196 speech tokens; warm thinker/talker: 305.1s.

Chinese: serious place-name errors (Sintra became New Delhi, Cabo da Roca became a road corner). Japanese: archipelagos and lakes misinterpreted as a specific lake; yacht negation preserved. Korean: safety message largely retained, but obey signs became all signs were put up. These are translation errors, not just decoder quality issues.

## Audio measurements
| Variant | Duration | Peak | Low amplitude (<0.005) | Clipped | Decoder process | Independent ASR |
|---|---:|---:|---:|---:|---:|---|
| cmn_natural_neutral_10 | 7.32s | 0.970 | 22.3% | 0.00% | 36.1s | For the 403 bus route, buses depart regularly to New Delhi and stop at the corner of the road. |
| cmn_natural_neutral_5 | 7.32s | 0.990 | 24.8% | 0.00% | 34.0s | For the 403 bus route, buses depart regularly to New Delhi and stop at the corner of the road. |
| cmn_natural_synthetic_female_10 | 7.32s | 0.834 | 32.4% | 0.00% | 64.1s | for the 403 bus route, buses depart regularly to New Delhi, and stop at the corner of the road. |
| cmn_natural_synthetic_male_10 | 7.32s | 0.472 | 34.9% | 0.00% | 50.1s | full the 403 bus route, buses depart regularly to New Delhi, and stop at the corner of the road. |
| ja_natural_neutral_10 | 3.84s | 0.896 | 13.1% | 0.00% | 28.2s | At the gun toy lake, you don't necessarily need a yacht. |
| ja_natural_neutral_5 | 3.84s | 0.908 | 13.0% | 0.00% | 28.2s | At the gun toy lake, you don't necessarily need a yacht. |
| ko_natural_neutral_10 | 7.84s | 0.446 | 22.9% | 0.00% | 40.1s | Still, after listening to the staff's advice, all the signs were put up, then we need to pay close attention to safety warnings. |
| ko_natural_neutral_5 | 7.84s | 0.415 | 26.0% | 0.00% | 30.0s | Still, after listening to the staff's advice, all the signs were put up, then we need to pay close attention to safety warnings. |

## Recommendation and limitations
- Neutral 10-step is the first variant to listen to: clear independent ASR and no clipping, with lower low-amplitude fraction than neutral 5-step on Chinese and Korean. The Japanese pair is effectively tied. Synthetic female conditioning retained the same words; synthetic male conditioning showed a small ASR error on the initial word. Do not treat amplitude as an objective naturalness score.
- Five and ten steps decode the same tokens, so translation errors remain. Actual human A/B preference is needed to rank naturalness. INT4 CPU tests may differ from official GPU BF16.
- Warm thinker/talker averaged about 32.8 seconds of compute/wall time per second of source for these three samples, excluding decoder; not realtime. A 120-second dialogue would require roughly an hour or more of CPU inference on this setup, plus additional decoding. No two-minute dialogue was completed in this run.
- Three short sentences are not a representative translation benchmark. No Hindi or English-to-English mode tested, as neither is officially supported.

## Hindi–English cascaded translation and TTS — all 12 turns

- Actual bilingual synthetic original: [Listen](../../audio/turns/baseline-older/Hindi-English-2-minute-conversation-Kokoro.mp3).
- English scripted reference: [Listen](../../audio/turns/baseline-older/English-2-minute-reference-conversation.mp3).
- Hindi scripted reference: [Listen](../../audio/turns/baseline-older/Hindi-2-minute-reference-conversation.mp3).
- Chatterbox sample (first two scripts): [Listen](../../audio/turns/baseline-older/Chatterbox-V3-Hindi-English-comparison.mp3).
- Actual automated hybrid translation rendered by Kokoro: [Listen](../../audio/turns/baseline-older/Experimental-automatic-Hindi-English-translation.mp3).

The exact original 12 input scripts, expected text, intermediate ASR, Marian, NLLB and direct Whisper actual text outputs follow. No original individual input WAVs were saved; the genuine combined source is linked. Marian and NLLB are TEXT translation models, Whisper is speech-to-text/translation. Only final hybrid compound output was rendered by Kokoro, not native speech from those models.

### Original Hindi–English CPU conversation experiment

## Voice quality
- Kokoro-82M: locally rendered a 119.99-second alternating dialogue in 51.16 seconds (12 turns, 24 kHz mono). Separate full English and Hindi reference renders are both approximately 120 seconds. These three are scripted voice-quality samples, not automatic speech translation.
- Chatterbox Multilingual V3: generated the exact same first two turns as a 13.90-second comparison, 112.83 seconds of generation plus approximately 34.94 seconds cold model load. Both models generated valid 24 kHz audio, but the independent Whisper-small transcript exposed Hindi recognition/pronunciation errors in both. The English comparison was accurately recognized. No subjective human listening score was measured.
- Next quality-focused voice candidate: AI4Bharat Indic Parler-TTS (supports Hindi and English). Gated, not downloaded/tested here. Kokoro is the faster demonstrated CPU TTS option, not a proven quality winner.

## Translation quality
- Tested: faster-whisper-small ASR, Helsinki-NLP Marian (both directions), NLLB-200 distilled 600M, and Whisper direct speech translation to English.
- Marian failed: mistranslated Jaipur as Delhi, 1200 as 1000, dropped clauses and seriously corrupted Hindi-to-English content.
- NLLB from English speech ASR preserved 1200 and 1800, Jaipur and 7:15; some clauses and phrasing were imperfect. NLLB is a noncommercial research model, not selected for a commercial product.
- Hindi ASR exhibited spelling and lexical errors; NLLB translated those errors into unrelated meanings such as “video bath” and “hot tub.” Clean reference text translated substantially better, demonstrating that Hindi speech recognition is a major bottleneck.
- Whisper direct Hindi→English improved several turns (station half an hour early, six in the morning, ₹5,000 budget, water bottle and cap), but confused Hawa Mahal with airport and badly mistranslated the sister/exam turn. This is an experimental translation, NOT ready for production.
- Hybrid audio: English→Hindi uses NLLB from Whisper ASR; Hindi→English uses Whisper direct. No hand corrections to the model outputs. The separate reference audio is the accurate script.
- For next-stage commercial-quality testing, consider an appropriately licensed, stronger Hindi recognizer (AI4Bharat IndicConformer or Whisper large-v3), authorized AI4Bharat IndicTrans2 / Indic-Translate, and natural Hindi/English TTS. Evaluate on consenting real speakers, not just synthetic speech.

Sources:
- https://huggingface.co/hexgrad/Kokoro-82M
- https://huggingface.co/ResembleAI/chatterbox
- https://huggingface.co/ai4bharat/indic-parler-tts
- https://huggingface.co/facebook/nllb-200-distilled-600M
- https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- https://huggingface.co/Helsinki-NLP/opus-mt-en-hi
- https://huggingface.co/Helsinki-NLP/opus-mt-hi-en

## Actual per-turn test evidence

### Turn 1: EN → HI

Script: Hi Arjun! I finally found a train to Jaipur for Saturday morning. It leaves New Delhi at seven fifteen. Does that work for you?

Reference: नमस्ते अर्जुन! शनिवार सुबह जयपुर जाने वाली ट्रेन मिल गई। वह नई दिल्ली से सात बजकर पंद्रह मिनट पर निकलती है। क्या यह समय तुम्हारे लिए ठीक है?

ASR: Hi, Arjun. I finally found a train to Jaipur for Saturday morning. It leaves New Delhi at 7.15. Does that work for you?

Marian: हाय, अग्ननन. मुझे आखिरकार शनिवार सुबह 715 के लिए दिल्ली के लिए एक ट्रेन मिली. यह 715 में नई दिल्ली छोड़ देता है. क्या यह आपके लिए काम करता है?

NLLB from clean source: हैलो अर्जुन, आखिरकार शनिवार सुबह जयपुर की ट्रेन मिल गई। यह नई दिल्ली से सात पंद्रह बजे निकलती है। क्या यह आपके लिए काम करता है?

NLLB from ASR: हैलो अर्जुन, आखिरकार मुझे शनिवार सुबह जयपुर की ट्रेन मिली। यह नई दिल्ली से 7.15 बजे निकलती है। क्या यह आपके लिए काम करता है?

Final experimental output: हैलो अर्जुन, आखिरकार मुझे शनिवार सुबह जयपुर की ट्रेन मिली। यह नई दिल्ली से 7.15 बजे निकलती है। क्या यह आपके लिए काम करता है?

### Turn 2: HI → EN

Script: हाँ, यह समय बिल्कुल ठीक है। बस ध्यान रखना कि हमें स्टेशन पर आधा घंटा पहले पहुँचना है। मैं सुबह छह बजे घर से निकल जाऊँगा।

Reference: Yes, that time is perfect. Just remember we have to reach the station half an hour early. I will leave home at six in the morning.

ASR: आ, यह समय बिलकुल ठीक है, बस द्यान रखना कि हमें स्टेशन पर आदा गंता पहले पहुचना है, मैं सुबहाच छै है, बजे गर से निकल जाूंगा.

Marian: Come on, it's just the right time, just to keep The Rinan that we have to get off the 'Adatra at the station first, I'll get out of the morning, we'll get out of the girls at noon.

NLLB from clean source: Yes, it's perfectly fine. Just keep in mind that we have to arrive at the station half an hour early. I'll be leaving at 6:00 in the morning.

NLLB from ASR: Come on, it 's a good time, just keep in mind that we have to get to the station before Ada Ganta, I 'll be out in the morning.

Final experimental output: Yes, this time is absolutely right. Just keep in mind that we have to reach the station half an hour earlier. I am leaving from home at 6 in the morning.

### Turn 3: EN → HI

Script: Perfect. I checked the hotel too. It's near the old city, and breakfast is included. We don't need to pay anything extra for breakfast.

Reference: बढ़िया। मैंने होटल भी देख लिया है। वह पुराने शहर के पास है और नाश्ता शामिल है। नाश्ते के लिए हमें अलग से कुछ नहीं देना होगा।

ASR: Perfect, I check the hotel too. It's near the old city and breakfast is included. We don't need to pay anything extra for breakfast.

Marian: ठीक है, मैं होटल की भी जाँच. यह पुराने शहर के पास है और नाश्ते शामिल है. हमें नाश्ते के लिए कुछ अतिरिक्त भुगतान करने की जरूरत नहीं है.

NLLB from clean source: मैंने होटल में भी जाँच की, यह पुराने शहर के पास है, और नाश्ता शामिल है. हमें नाश्ता के लिए कुछ भी अतिरिक्त भुगतान करने की जरूरत नहीं है.

NLLB from ASR: यह पुराने शहर के पास है और नाश्ता शामिल है. हम नाश्ता के लिए कुछ भी अतिरिक्त भुगतान करने की जरूरत नहीं है.

Final experimental output: यह पुराने शहर के पास है और नाश्ता शामिल है. हम नाश्ता के लिए कुछ भी अतिरिक्त भुगतान करने की जरूरत नहीं है.

### Turn 4: HI → EN

Script: बहुत अच्छा! मैं पहली बार जयपुर जा रहा हूँ। मुझे हवा महल देखना है और वहाँ की मशहूर कचौड़ी भी चखनी है।

Reference: Great! This is my first time visiting Jaipur. I want to see Hawa Mahal and try the famous local kachori as well.

ASR: बहुत अच्छा, मैं पहली बार जैएपृ जारहा हूँ, मुझे हवा महल देखना है, और वहां की मशूर कचोडी भी चकनी है.

Marian: Well, I'm going to fly the first time, I need to look at the air palace, and there's also the morphine shit.

NLLB from clean source: Great! I am going to Jaipur for the first time. I want to see the wind palace and the famous bowl there.

NLLB from ASR: Very well, I'm first time in Jaipur, I want to see the Wind Palace, and the famous Kachodi there.

Final experimental output: Very good! I am going to Jaipur for the first time. I want to see the airport and also the famous Kachori Chakni.

### Turn 5: EN → HI

Script: Absolutely! Let's keep Saturday afternoon free for the market. On Sunday, we can visit Amber Fort before it gets crowded. I'll bring my camera.

Reference: बिल्कुल! शनिवार दोपहर बाज़ार के लिए खाली रखते हैं। रविवार को भीड़ होने से पहले आमेर किला देख सकते हैं। मैं अपना कैमरा लाऊँगी।

ASR: Absolutely. Let's keep Saturday afternoon free for the market. On Sunday, we can visit Amber Fort before it gets crowded. I'll bring my camera.

Marian: ठीक है. चलो शनिवार दोपहर को बाजार के लिए मुक्त रखने के लिए। रविवार, हम एम्बर की भेंट कर सकते हैं इससे पहले कि यह भीड़ हो जाए। मैं अपने कैमरा लाने के लिए ले जाऊँगा।

NLLB from clean source: चलो शनिवार की दोपहर को बाजार के लिए खाली रखें। रविवार को, हम एम्बर किले का दौरा कर सकते हैं इससे पहले कि यह भीड़ हो। मैं अपना कैमरा लाऊंगा।

NLLB from ASR: चलो शनिवार की दोपहर को बाजार के लिए खाली रखें रविवार को हम एम्बर किले का दौरा कर सकते हैं इससे पहले कि यह भीड़ हो। मैं अपना कैमरा लाऊंगा।

Final experimental output: चलो शनिवार की दोपहर को बाजार के लिए खाली रखें रविवार को हम एम्बर किले का दौरा कर सकते हैं इससे पहले कि यह भीड़ हो। मैं अपना कैमरा लाऊंगा।

### Turn 6: HI → EN

Script: ठीक है। लेकिन रविवार दोपहर मुझे अपनी बहन से वीडियो पर बात करनी है। उसकी परीक्षा सोमवार को है, इसलिए मैं उसे शुभकामनाएँ देना चाहता हूँ।

Reference: Okay. But I need to video call my sister on Sunday afternoon. Her exam is on Monday, so I want to wish her good luck.

ASR: तीक है लेकिन रविवार दोपहर मुझे आपनी भहन से वीडियो पर बाथ करनी है, उसकी परिक्षा सुम्वार को है, इसलिये मैं उसे शुबकामनाए देना चाहता हूँ.

Marian: But on Sunday afternoon I have to play on the video you want to play on, his plans to come up, so I want to let him play.

NLLB from clean source: Okay. But on Sunday afternoon I have to talk to my sister on video. Her exam is on Monday, so I want to wish her the best.

NLLB from ASR: I have to take a video bath with my sister-in-law on Sunday afternoon, her exam is for Sumwar, so I want to congratulate her.

Final experimental output: Okay, but Ravivar Dupar wants to talk to his sister about the video. His test is 100 times better, so I want to give him good news.

### Turn 7: EN → HI

Script: Of course, take your time. We can have lunch after your call. I found a small restaurant with vegetarian food and really good reviews.

Reference: ज़रूर, आराम से बात करना। तुम्हारी कॉल के बाद हम दोपहर का खाना खा सकते हैं। मुझे एक छोटा शाकाहारी रेस्तराँ मिला है जिसकी समीक्षाएँ अच्छी हैं।

ASR: Of course, take your time. We can have lunch after your call. I found a small restaurant with vegetarian food and really good reviews.

Marian: हम आपके फोन के बाद दोपहर का खाना खा सकते हैं ।

NLLB from clean source: बेशक, अपना समय लें. हम अपने कॉल के बाद दोपहर का भोजन कर सकते हैं. मैं शाकाहारी भोजन और वास्तव में अच्छी समीक्षा के साथ एक छोटे से रेस्तरां मिला.

NLLB from ASR: बेशक, अपना समय लें. हम अपने कॉल के बाद दोपहर का भोजन कर सकते हैं. मैं शाकाहारी भोजन और वास्तव में अच्छी समीक्षा के साथ एक छोटे से रेस्तरां मिला.

Final experimental output: बेशक, अपना समय लें. हम अपने कॉल के बाद दोपहर का भोजन कर सकते हैं. मैं शाकाहारी भोजन और वास्तव में अच्छी समीक्षा के साथ एक छोटे से रेस्तरां मिला.

### Turn 8: HI → EN

Script: वाह, यह तो बहुत बढ़िया है। हमारे पूरे सफर का बजट करीब पाँच हजार रुपये है। क्या टिकट और होटल उसी में आ जाएँगे?

Reference: Wow, that's great. Our budget for the whole trip is around five thousand rupees. Will the tickets and hotel fit within that?

ASR: वाहा यह तो बहुत बड़िया है, हमारे पूरे सफर का बजजत करीब पाँच हजार रुप्ये है, क्या तिकत और होतल उसी में आजाएंगे?

Marian: And it's so great, it's about five thousand like our whole journey, will it be there today?

NLLB from clean source: Wow, that's great. Our entire travel budget is about 5000 rupees. Will tickets and hotels come in the same?

NLLB from ASR: It is so big, the budget of our whole journey is about five thousand rupees, will the tricks and tribulations come to it?

Final experimental output: Wow! This is very good. Our budget for the entire journey is around 5000 rupees. Will the ticket and hotel come in it?

### Turn 9: EN → HI

Script: Yes. The tickets cost twelve hundred rupees, and the hotel is eighteen hundred. That leaves enough for food, local transport, and a few souvenirs.

Reference: हाँ। टिकट बारह सौ रुपये के हैं और होटल अठारह सौ का है। खाना, स्थानीय यात्रा और कुछ यादगार चीज़ें खरीदने के लिए काफ़ी पैसे बचेंगे।

ASR: Yes, the tickets cost 1200 rupees, and the hotel is 1800. That leaves enough for food, local transport, and a few souvenirs.

Marian: जी हाँ, टिकट १,००० रुपए खर्च करते हैं, और होटल १८०० है ।

NLLB from clean source: हां. टिकटों की कीमत 1200 रुपये है, और होटल की कीमत 1800 रुपये है. यह भोजन, स्थानीय परिवहन और कुछ स्मृति चिन्ह के लिए पर्याप्त है।

NLLB from ASR: हां, टिकटों की कीमत 1200 रुपये है, और होटल 1800 रुपये है, जो भोजन, स्थानीय परिवहन और कुछ स्मृति चिन्ह के लिए पर्याप्त है।

Final experimental output: हां, टिकटों की कीमत 1200 रुपये है, और होटल 1800 रुपये है, जो भोजन, स्थानीय परिवहन और कुछ स्मृति चिन्ह के लिए पर्याप्त है।

### Turn 10: HI → EN

Script: फिर तो चिंता की कोई बात नहीं है। मैं पानी की बोतल और एक छोटा बैग रख लूँगा। मौसम गर्म हुआ तो टोपी भी काम आएगी।

Reference: Then there is nothing to worry about. I'll pack a water bottle and a small bag. A cap will also be useful if it gets hot.

ASR: फिर तो चींता की कोई बात नहीं है, मैं पानी की बोतल और एक चोटा बेग रख लुंगा, मोसम गर्म हुँआ तो तोपी भी काम आएगी.

Marian: Then there's nothing to fly, I'll take a bottle of water and a wound bottle, Motty hot so that it can be used.

NLLB from clean source: Then there is no need to worry. I will keep a water bottle and a small bag. If the weather warms up, the hat will also be useful.

NLLB from ASR: Then don 't worry, I'll put a bottle of water and a hot tub, and if the weather is hot, the cannon will work.

Final experimental output: Then there is nothing to worry about. I will keep a bottle of water and a small bag. The weather is hot, so even a cap will be useful.

### Turn 11: EN → HI

Script: Good idea. One last thing, please don't forget your identity card. The train conductor might ask for it. I'll send you the booking details tonight.

Reference: अच्छा विचार है। एक आखिरी बात, अपना पहचान पत्र मत भूलना। ट्रेन में टिकट जाँचने वाला उसे माँग सकता है। आज रात मैं बुकिंग की जानकारी भेज दूँगी।

ASR: Good idea! One last thing, please don't forget your identity card. The train conductor might ask for it. I'll send you the booking details tonight.

Marian: एक आखिरी बात है, कृपया अपने पहचान कार्ड को मत भूल जाओ. ट्रेन अध्यक्ष इसके लिए पूछ सकता है. मैं तुम्हें आज रात बुकिंग जानकारी भेज देंगे.

NLLB from clean source: एक आखिरी बात, कृपया अपनी पहचान पत्र मत भूलना. ट्रेन कंडक्टर इसे पूछ सकता है. मैं आपको बुकिंग विवरण आज रात भेज दूंगा.

NLLB from ASR: एक आखिरी बात, कृपया अपना पहचान पत्र न भूलें. ट्रेन कंडक्टर इसे पूछ सकता है. मैं आपको बुकिंग विवरण आज रात भेज दूंगा.

Final experimental output: एक आखिरी बात, कृपया अपना पहचान पत्र न भूलें. ट्रेन कंडक्टर इसे पूछ सकता है. मैं आपको बुकिंग विवरण आज रात भेज दूंगा.

### Turn 12: HI → EN

Script: बिल्कुल, मैं पहचान पत्र रख लूँगा। यात्रा का इंतज़ार है! शनिवार सुबह स्टेशन पर मिलते हैं। तुम पहुँचो तो मुझे फोन कर देना।

Reference: Definitely, I'll pack my identity card. I am looking forward to the trip! See you at the station Saturday morning. Call me when you arrive.

ASR: बिल्कुल मैं पहेचान पत्र रख्लुंगा यात्रा का इंजार है शनिवार सुभह स्टेशन पर मिलते हैं तुम पहुंचो तो मुझे पहुन कर देना

Marian: Of course I've got a copy of the earlier letter set out on Saturday Suppen Station so you'll get me back here.

NLLB from clean source: Sure, I'll keep my I.D. waiting for the trip. See you at the station on Saturday morning. Call me when you get there.

NLLB from ASR: Well, I'm going to keep an I.D. I'm looking forward to the trip. See you at the Subha station on Saturday.

Final experimental output: Absolutely, I am waiting for you to keep your identity in mind. You can meet me at the station in the morning. If you reach, call me.

## Correct-use check: earlier cascade

Kokoro provides synthetic TTS and documented English/Hindi/Mandarin language-specific paths; no conversational model. Hindi pronunciation errors are not evidence of wrong usage API. [Official Kokoro](https://github.com/hexgrad/kokoro). Chatterbox Multilingual V3 must explicitly select `t3_model="v3"` (unselected default can be V2), language_id en/hi; prior labeled V3 but exact call/hash missing. New retest explicitly selects V3 and pins official source/checkpoint/Perth watermark, uses same opening two scripts, default and controlled CFG/exaggeration, raw audio unchanged. [Official Chatterbox card](https://huggingface.co/ResembleAI/chatterbox). Marian changed 1200→1000; direct Whisper Hindi-to-English mistranslated place and other facts; NLLB clean vs recognized source highlights propagated ASR errors; NLLB is research/noncommercial text translation. Retest larger multilingual Whisper (not turbo for translation), forced language tags eng_Latn/hin_Deva, clean/ASR matched controls. [Whisper](https://github.com/openai/whisper), [NLLB](https://huggingface.co/facebook/nllb-200-distilled-600M). Indic Parler-TTS only proposed/gated, no verified outputs.

See [retest scripts](../../reproducibility/retests/) and current [corrective results](retest-status.md) for later runs; do not mistake the setup for a new result.
