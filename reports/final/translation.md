# Speech translation and text/TTS baselines — exact paired records

These 18 rows compare six identical original Mandarin audio inputs on three genuine translation models. “Reference” is the desired translation, not the model output. Model-emitted text and independent ASR are not interchangeable. See [full translation and TTS pairings](../paired-audit/translation-input-output.md) for earlier English→Chinese, eight native output variants and twelve Hindi/English cascade turns.

## LIVoice-Simul-4B

### Clip 1: Mandarin → English

- **Actual input:** 环境对每一个人都很重要。干净的空气、清洁的水和肥沃的土壤让人们能够健康地生活。森林和河流也为许多动物提供食物和住所。如果我们保护这些自然资源，下一代就能拥有更安全、更健康的生活。
- **Original audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/mandarin_01.mp3) · SHA-256 `8f4741daeb55e487f5f02ba721dc493f251fbfedb862fc833056e65a9e12d9dd`.
- **Expected translation:** The environment is important to everyone. Clean air, clean water and fertile soil allow people to live healthy lives. Forests and rivers also provide food and shelter for many animals. If we protect these natural resources, the next generation can have a safer, healthier life.
- **Emitted model text:** The environment is very important to everyone. Clean air, clean water, and fertile soil enable people to live healthily. Forests and rivers also provide food and shelter for many animals. If we protect these natural resources, the next generation can have a safer, healthier life.
- **Independent ASR of actual output:** the environment. It's very important to everyone. Clean air, clean water and fertile soil enable people to live healthily. Forests and rivers also provide food and shelter for many animals. If we protect these natural resources, the next generation can have a safer, healthier life.
- **Actual native output:** [Play output](../../audio/turns/livoice-mandarin/native-01.mp3) · 17.48s · lexical F1 0.9011.

### Clip 2: Mandarin → English

- **Actual input:** 近几十年来，人类大量燃烧煤炭、石油和天然气，释放了许多二氧化碳。这些气体使地球变暖。气候变化可能带来更频繁的热浪、严重的洪水和海平面上升。我们应该节约能源，并尽可能使用公共交通。
- **Original audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/mandarin_02.mp3) · SHA-256 `577ce6f8e30e90597fdae38800e5069cfa31fd94dac44b1024c73c6bfe64819a`.
- **Expected translation:** In recent decades, people have burned large amounts of coal, oil and natural gas, releasing much carbon dioxide. These gases warm the Earth. Climate change can bring more frequent heat waves, severe floods and rising sea levels. We should save energy and use public transport whenever possible.
- **Emitted model text:** In recent decades, humans have burned large amounts of coal, oil, and natural gas, releasing a lot of carbon dioxide. These gases have made the Earth warmer, and climate change may bring more frequent heat waves, severe flooding and rising sea levels. We should conserve energy, and use public transportation as much as possible.
- **Independent ASR of actual output:** If in recent decades, humans have burned large amounts of coal, oil, and natural gas releasing a lot of carbon dioxide, these gases have made the earth warmer and climate change may bring more frequent heatways, severe flooding and rising sea levels. We should conserve energy and use public transportation as much as possible.
- **Actual native output:** [Play output](../../audio/turns/livoice-mandarin/native-02.mp3) · 21.6s · lexical F1 0.7525.

### Clip 3: Mandarin → English

- **Actual input:** 塑料垃圾进入海洋后，很容易伤害海龟、海鸟和鱼类。它还可能变成越来越小的颗粒，进入食物链。请大家尽量使用可重复使用的水瓶和购物袋，不要把垃圾扔进河里，并参加社区的海滩清洁活动。
- **Original audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/mandarin_03.mp3) · SHA-256 `6506801d5bf6e92cdf53f7b0941b610e5525cecdc7d99315407d01c04822939d`.
- **Expected translation:** Plastic waste entering the ocean can easily harm sea turtles, seabirds and fish. It may also break into smaller particles and enter the food chain. Please use reusable water bottles and shopping bags whenever possible, never throw rubbish into rivers, and take part in community beach cleanups.
- **Emitted model text:** Plastic waste, after it enters the ocean, can easily harm sea turtles, seabirds and fish, and it may also turn into increasingly small particles, entering the food chain. Please use repeat-use water bottles and shopping bags as much as possible, and don't throw the trash into the river, and take part in the community's beach cleanup activity.
- **Independent ASR of actual output:** Plastic waste, after it enters the ocean, can easily harm sea turtles, seabirds and fish, and it may also turn into increasingly small particles, entering the food chain. Please use repeat-use water bottles and shopping bags as much as possible, and don't throw the trash into the river and take part in the community's beach cleanup activity.
- **Actual native output:** [Play output](../../audio/turns/livoice-mandarin/native-03.mp3) · 20.64s · lexical F1 0.7103.

### Clip 4: Mandarin → English

- **Actual input:** 生物多样性意味着一个地区拥有许多不同的植物、动物和微生物。蜜蜂帮助花朵授粉，树木为鸟儿提供住所，土壤中的生物则帮助分解落叶。我们可以种植本地植物，减少农药使用，并保护野生动物的栖息地。
- **Original audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/mandarin_04.mp3) · SHA-256 `3f13874a33ef79a1d242ab9c9ad3ca4dd2790c1ec280c5d1335098b1ea46ce9d`.
- **Expected translation:** Biodiversity means an area has many different plants, animals and microorganisms. Bees help pollinate flowers, trees provide shelter for birds, and organisms in the soil help break down fallen leaves. We can plant native species, reduce pesticide use and protect wildlife habitats.
- **Emitted model text:** Biodiversity means that a region has many different plants, animals and microorganisms, bees help flowers pollinate, trees provide a home for birds, and organisms in the soil help break down fallen leaves. We can plant local plants, reduce pesticide use, and protect the habitat of wildlife.
- **Independent ASR of actual output:** Biodiversity means that a region has many different plants, animals, and microorganisms. Bees help flowers pollinate, trees provide a home for birds, and organisms in the soil help break down fallen leaves. We can plant local plants, reduce pesticides use, and protect the habitat of wildlife.
- **Actual native output:** [Play output](../../audio/turns/livoice-mandarin/native-04.mp3) · 22.24s · lexical F1 0.7955.

### Clip 5: Mandarin → English

- **Actual input:** 在学校，我们可以通过小小的改变来节约水和电。离开教室时关灯，洗手后关紧水龙头，并及时报告漏水的地方。假设一个水龙头每分钟浪费两升水，那么十分钟就会浪费二十升水。请大家记住这个简单的例子。
- **Original audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/mandarin_05.mp3) · SHA-256 `3b9f999932a955c16392c030ff193c8cf86bfbd317d7fff5b08e3b44210e70ce`.
- **Expected translation:** At school, we can save water and electricity through small changes. Switch off lights when leaving a classroom, close taps tightly after washing your hands, and report leaks promptly. If a tap wastes two litres of water per minute, it will waste twenty litres in ten minutes. Please remember this simple example.
- **Emitted model text:** At school, we can save water and electricity by making small changes. When we leave the classroom, we turn off the lights, after washing our hands, we turn the faucet on, and promptly report the places that are leaking. Suppose a faucet that uses up two liters of water per minute, then in ten minutes, it would use up twenty liters of water. Please remember this simple example.
- **Independent ASR of actual output:** At school, we can save water and electricity by making small changes. When we leave the classroom, we turn off the lights. After washing our hands, we turn the faucet on and promptly report the places that are leaking. Suppose a faucet that uses up two liters of water per minute. Then in 10 minutes, it would use up 20 liters of water. Please remember the simple example.
- **Actual native output:** [Play output](../../audio/turns/livoice-mandarin/native-05.mp3) · 22.36s · lexical F1 0.5500.

### Clip 6: Mandarin → English

- **Actual input:** 请从今天开始选择三个实际行动。第一，走路或者骑自行车去附近的地方。第二，减少一次性塑料用品的使用。第三，不要浪费食物。每周记录自己的进展，并和同学分享经验。如果大家一起努力，就能为保护地球作出贡献。
- **Original audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/mandarin_06.mp3) · SHA-256 `3ce5caca7bc3db9831112f3644c3cd40334caec543fff1b5f63c962d10c6c2d2`.
- **Expected translation:** Choose three practical actions starting today. First, walk or cycle to nearby places. Second, reduce the use of single-use plastic products. Third, do not waste food. Record your progress every week and share your experiences with classmates. If everyone works together, we can contribute to protecting the Earth.
- **Emitted model text:** Please start today by choosing three practical actions. First, walk or ride a bike to places nearby. Second, reduce the use of disposable plastic products. Third, don't waste food. Every week, record your progress and share your experience with your classmates. If everyone works together, we can contribute to protecting the Earth.
- **Independent ASR of actual output:** Please start today by choosing three practical actions. First, talk or ride a bike to places nearby. Second, reduce the use of disposable plastic products. Third, don't waste food every week, record your progress and share your experience with your classmates if everyone works together. We can contribute to protecting the earth.
- **Actual native output:** [Play output](../../audio/turns/livoice-mandarin/native-06.mp3) · 20.12s · lexical F1 0.7843.

## SeamlessM4T-v2-Large

### Clip 1: Mandarin → English

- **Actual input:** 环境对每一个人都很重要。干净的空气、清洁的水和肥沃的土壤让人们能够健康地生活。森林和河流也为许多动物提供食物和住所。如果我们保护这些自然资源，下一代就能拥有更安全、更健康的生活。
- **Original audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/mandarin_01.mp3) · SHA-256 `8f4741daeb55e487f5f02ba721dc493f251fbfedb862fc833056e65a9e12d9dd`.
- **Expected translation:** The environment is important to everyone. Clean air, clean water and fertile soil allow people to live healthy lives. Forests and rivers also provide food and shelter for many animals. If we protect these natural resources, the next generation can have a safer, healthier life.
- **Emitted model text:** Not retained; see native output.
- **Independent ASR of actual output:** The environment is important for everyone, clean air, clean water and fertile soil allow people to live a healthy life. Forests and rivers also provide food and shelter for many animals. And if we protect these natural resources, the next generation will have a safer and healthier life.
- **Actual native output:** [Play output](../../audio/turns/seamless-m4t/translated_01_raw.mp3) · 16.06s · lexical F1 0.9032.

### Clip 2: Mandarin → English

- **Actual input:** 近几十年来，人类大量燃烧煤炭、石油和天然气，释放了许多二氧化碳。这些气体使地球变暖。气候变化可能带来更频繁的热浪、严重的洪水和海平面上升。我们应该节约能源，并尽可能使用公共交通。
- **Original audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/mandarin_02.mp3) · SHA-256 `577ce6f8e30e90597fdae38800e5069cfa31fd94dac44b1024c73c6bfe64819a`.
- **Expected translation:** In recent decades, people have burned large amounts of coal, oil and natural gas, releasing much carbon dioxide. These gases warm the Earth. Climate change can bring more frequent heat waves, severe floods and rising sea levels. We should save energy and use public transport whenever possible.
- **Emitted model text:** Not retained; see native output.
- **Independent ASR of actual output:** In recent decades, humans have been burning a lot of coal, oil and natural gas, releasing a lot of carbon dioxide, and these gases are warming the earth, and climate change could lead to more frequent heat waves, severe flooding and rising sea levels.
- **Actual native output:** [Play output](../../audio/turns/seamless-m4t/translated_02_raw.mp3) · 14.1s · lexical F1 0.6374.

### Clip 3: Mandarin → English

- **Actual input:** 塑料垃圾进入海洋后，很容易伤害海龟、海鸟和鱼类。它还可能变成越来越小的颗粒，进入食物链。请大家尽量使用可重复使用的水瓶和购物袋，不要把垃圾扔进河里，并参加社区的海滩清洁活动。
- **Original audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/mandarin_03.mp3) · SHA-256 `6506801d5bf6e92cdf53f7b0941b610e5525cecdc7d99315407d01c04822939d`.
- **Expected translation:** Plastic waste entering the ocean can easily harm sea turtles, seabirds and fish. It may also break into smaller particles and enter the food chain. Please use reusable water bottles and shopping bags whenever possible, never throw rubbish into rivers, and take part in community beach cleanups.
- **Emitted model text:** Not retained; see native output.
- **Independent ASR of actual output:** Plastic waste enters the ocean after it is easy to harm seabirds and fish, and it can become smaller and smaller particles in the food chain. Please try to use reusable water bottles and shopping bags, do not throw garbage into the river and participate in community beach cleaning activities.
- **Actual native output:** [Play output](../../audio/turns/seamless-m4t/translated_03_raw.mp3) · 16.02s · lexical F1 0.6186.

### Clip 4: Mandarin → English

- **Actual input:** 生物多样性意味着一个地区拥有许多不同的植物、动物和微生物。蜜蜂帮助花朵授粉，树木为鸟儿提供住所，土壤中的生物则帮助分解落叶。我们可以种植本地植物，减少农药使用，并保护野生动物的栖息地。
- **Original audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/mandarin_04.mp3) · SHA-256 `3f13874a33ef79a1d242ab9c9ad3ca4dd2790c1ec280c5d1335098b1ea46ce9d`.
- **Expected translation:** Biodiversity means an area has many different plants, animals and microorganisms. Bees help pollinate flowers, trees provide shelter for birds, and organisms in the soil help break down fallen leaves. We can plant native species, reduce pesticide use and protect wildlife habitats.
- **Emitted model text:** Not retained; see native output.
- **Independent ASR of actual output:** Biodiversity means that a region has many different plants, animals and microbes. Bees help pollinate flowers, trees provide shelter for birds, and the soil's organisms help decompose the leaves. We can grow local plants, reduce pesticide use, and protect wildlife.
- **Actual native output:** [Play output](../../audio/turns/seamless-m4t/translated_04_raw.mp3) · 15.38s · lexical F1 0.7470.

### Clip 5: Mandarin → English

- **Actual input:** 在学校，我们可以通过小小的改变来节约水和电。离开教室时关灯，洗手后关紧水龙头，并及时报告漏水的地方。假设一个水龙头每分钟浪费两升水，那么十分钟就会浪费二十升水。请大家记住这个简单的例子。
- **Original audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/mandarin_05.mp3) · SHA-256 `3b9f999932a955c16392c030ff193c8cf86bfbd317d7fff5b08e3b44210e70ce`.
- **Expected translation:** At school, we can save water and electricity through small changes. Switch off lights when leaving a classroom, close taps tightly after washing your hands, and report leaks promptly. If a tap wastes two litres of water per minute, it will waste twenty litres in ten minutes. Please remember this simple example.
- **Emitted model text:** Not retained; see native output.
- **Independent ASR of actual output:** In schools, we can save water and electricity by making small changes, turning off the lights when leaving the classroom, washing our hands, and closing the faucet and reporting the leakage in a timely manner.
- **Actual native output:** [Play output](../../audio/turns/seamless-m4t/translated_05_raw.mp3) · 11.06s · lexical F1 0.4138.

### Clip 6: Mandarin → English

- **Actual input:** 请从今天开始选择三个实际行动。第一，走路或者骑自行车去附近的地方。第二，减少一次性塑料用品的使用。第三，不要浪费食物。每周记录自己的进展，并和同学分享经验。如果大家一起努力，就能为保护地球作出贡献。
- **Original audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/mandarin_06.mp3) · SHA-256 `3ce5caca7bc3db9831112f3644c3cd40334caec543fff1b5f63c962d10c6c2d2`.
- **Expected translation:** Choose three practical actions starting today. First, walk or cycle to nearby places. Second, reduce the use of single-use plastic products. Third, do not waste food. Record your progress every week and share your experiences with classmates. If everyone works together, we can contribute to protecting the Earth.
- **Emitted model text:** Not retained; see native output.
- **Independent ASR of actual output:** Please start today by choosing three practical actions. First, walk or ride a bicycle to nearby places. Second, reduce the use of disposable plastic items. Third, don't waste food. Record your progress every week and share your experiences with your classmates.
- **Actual native output:** [Play output](../../audio/turns/seamless-m4t/translated_06_raw.mp3) · 14.74s · lexical F1 0.6593.

## SeamlessStreaming

### Clip 1: Mandarin → English

- **Actual input:** 环境对每一个人都很重要。干净的空气、清洁的水和肥沃的土壤让人们能够健康地生活。森林和河流也为许多动物提供食物和住所。如果我们保护这些自然资源，下一代就能拥有更安全、更健康的生活。
- **Original audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/mandarin_01.mp3) · SHA-256 `8f4741daeb55e487f5f02ba721dc493f251fbfedb862fc833056e65a9e12d9dd`.
- **Expected translation:** The environment is important to everyone. Clean air, clean water and fertile soil allow people to live healthy lives. Forests and rivers also provide food and shelter for many animals. If we protect these natural resources, the next generation can have a safer, healthier life.
- **Emitted model text:** Not retained; see native output.
- **Independent ASR of actual output:** Clean air is important for everyone. Clean water and fertile soil allow people to live. Healthy lives. Forests and rivers also provide food and shelter for many animals. If we protect these natural resources, the next generation will have a safer and healthier life.
- **Actual native output:** [Play output](../../audio/turns/seamless-streaming/translated_01_raw.mp3) · 18.12s · lexical F1 0.9213.

### Clip 2: Mandarin → English

- **Actual input:** 近几十年来，人类大量燃烧煤炭、石油和天然气，释放了许多二氧化碳。这些气体使地球变暖。气候变化可能带来更频繁的热浪、严重的洪水和海平面上升。我们应该节约能源，并尽可能使用公共交通。
- **Original audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/mandarin_02.mp3) · SHA-256 `577ce6f8e30e90597fdae38800e5069cfa31fd94dac44b1024c73c6bfe64819a`.
- **Expected translation:** In recent decades, people have burned large amounts of coal, oil and natural gas, releasing much carbon dioxide. These gases warm the Earth. Climate change can bring more frequent heat waves, severe floods and rising sea levels. We should save energy and use public transport whenever possible.
- **Emitted model text:** Not retained; see native output.
- **Independent ASR of actual output:** In recent decades, humans have burned a lot of coal, oil and natural gas, releasing a lot of carbon dioxide and these cases have warmed the earth and climate change may have led to more frequent heat waves, severe flooding and rising sea levels.
- **Actual native output:** [Play output](../../audio/turns/seamless-streaming/translated_02_raw.mp3) · 14.9s · lexical F1 0.6374.

### Clip 3: Mandarin → English

- **Actual input:** 塑料垃圾进入海洋后，很容易伤害海龟、海鸟和鱼类。它还可能变成越来越小的颗粒，进入食物链。请大家尽量使用可重复使用的水瓶和购物袋，不要把垃圾扔进河里，并参加社区的海滩清洁活动。
- **Original audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/mandarin_03.mp3) · SHA-256 `6506801d5bf6e92cdf53f7b0941b610e5525cecdc7d99315407d01c04822939d`.
- **Expected translation:** Plastic waste entering the ocean can easily harm sea turtles, seabirds and fish. It may also break into smaller particles and enter the food chain. Please use reusable water bottles and shopping bags whenever possible, never throw rubbish into rivers, and take part in community beach cleanups.
- **Emitted model text:** Not retained; see native output.
- **Independent ASR of actual output:** Plastic waste is easy to harm seabirds and fish after entering the ocean, and it can become smaller and smaller particles entering. The food chain. Please try to use reusable water bottles and shopping bags. Do not throw garbage into the river and participate in community reach cleanup activities.
- **Actual native output:** [Play output](../../audio/turns/seamless-streaming/translated_03_raw.mp3) · 17.5s · lexical F1 0.6250.

### Clip 4: Mandarin → English

- **Actual input:** 生物多样性意味着一个地区拥有许多不同的植物、动物和微生物。蜜蜂帮助花朵授粉，树木为鸟儿提供住所，土壤中的生物则帮助分解落叶。我们可以种植本地植物，减少农药使用，并保护野生动物的栖息地。
- **Original audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/mandarin_04.mp3) · SHA-256 `3f13874a33ef79a1d242ab9c9ad3ca4dd2790c1ec280c5d1335098b1ea46ce9d`.
- **Expected translation:** Biodiversity means an area has many different plants, animals and microorganisms. Bees help pollinate flowers, trees provide shelter for birds, and organisms in the soil help break down fallen leaves. We can plant native species, reduce pesticide use and protect wildlife habitats.
- **Emitted model text:** Not retained; see native output.
- **Independent ASR of actual output:** Biodiversity means that a region has too many different plant, animal and microbial, obese that help pollinate flowers and provide shelter for birds and organisms in the soil that help decompose. Leave.
- **Actual native output:** [Play output](../../audio/turns/seamless-streaming/translated_04_raw.mp3) · 15.371375s · lexical F1 0.5676.

### Clip 5: Mandarin → English

- **Actual input:** 在学校，我们可以通过小小的改变来节约水和电。离开教室时关灯，洗手后关紧水龙头，并及时报告漏水的地方。假设一个水龙头每分钟浪费两升水，那么十分钟就会浪费二十升水。请大家记住这个简单的例子。
- **Original audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/mandarin_05.mp3) · SHA-256 `3b9f999932a955c16392c030ff193c8cf86bfbd317d7fff5b08e3b44210e70ce`.
- **Expected translation:** At school, we can save water and electricity through small changes. Switch off lights when leaving a classroom, close taps tightly after washing your hands, and report leaks promptly. If a tap wastes two litres of water per minute, it will waste twenty litres in ten minutes. Please remember this simple example.
- **Emitted model text:** Not retained; see native output.
- **Independent ASR of actual output:** In school, we can save water and electricity by making small changes, turning off the lights when we leave the classroom and turning off the faucets after washing our hands and reporting the leakage in a timely. Thank you, Mother.
- **Actual native output:** [Play output](../../audio/turns/seamless-streaming/translated_05_raw.mp3) · 15.374s · lexical F1 0.4130.

### Clip 6: Mandarin → English

- **Actual input:** 请从今天开始选择三个实际行动。第一，走路或者骑自行车去附近的地方。第二，减少一次性塑料用品的使用。第三，不要浪费食物。每周记录自己的进展，并和同学分享经验。如果大家一起努力，就能为保护地球作出贡献。
- **Original audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/mandarin_06.mp3) · SHA-256 `3ce5caca7bc3db9831112f3644c3cd40334caec543fff1b5f63c962d10c6c2d2`.
- **Expected translation:** Choose three practical actions starting today. First, walk or cycle to nearby places. Second, reduce the use of single-use plastic products. Third, do not waste food. Record your progress every week and share your experiences with classmates. If everyone works together, we can contribute to protecting the Earth.
- **Emitted model text:** Not retained; see native output.
- **Independent ASR of actual output:** Choose three practical actions from today. Walk or ride a bicycle to near, by places and reduce the use of disposable plastic. Items. Don't waste food. Record your progress every week and share your experiences with your classmates.
- **Actual native output:** [Play output](../../audio/turns/seamless-streaming/translated_06_raw.mp3) · 19.06s · lexical F1 0.6136.

## Other actual runs

- [All earlier translation/TTS inputs and outputs](../paired-audit/translation-input-output.md), including Kokoro, Chatterbox, Marian, NLLB, Whisper cascade and short LIVoice runs. The cascade is not native S2S.
- [LIVoice earlier CPU smoke](../paired-audit/livoice-smoke/README.md) and [actual results](../paired-audit/livoice-smoke/LIVoice-CPU-smoke-results.json).
- [SeamlessM4T corrective test: 24 native WAVs (6 clips × 2 speakers × 2 decoding strategies) and Chatterbox V3 corrective test: 4 native WAVs](../paired-audit/translation-corrective-retest.md). Each exact input, actual output, ASR, settings and timing is enumerated there. [M4T machine data](../retests/m4t-corrective-results.json) · [Chatterbox machine data](../retests/chatterbox-v3-corrective-results.json).
- LIVoice-Simul-0.6B: no standalone verified weight checkpoint or native result. Hindi/Bengali same-input Seamless comparison not completed. None of the above establishes a human translation or naturalness winner.
