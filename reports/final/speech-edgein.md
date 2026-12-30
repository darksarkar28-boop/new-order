# Speech-to-speech: exact historical test pairs by actual checkpoint

The complete historical set contains 164 recorded rows (including blocked attempts, inferred ASR, short probes, and mixed-call recoveries), grouped into model/test suites. These are copied from the [verified historical pairing CSV](../input-output/speech-pairings.csv), not newly inferred. Empty information is labeled as not retained. The original [full evidence report](../input-output/speech-input-output.md) includes extra notes, timing and source details. Each source input was audio where indicated; synthetic callers are not the tested model. Independent ASR is fallible and distinct from model-emitted text. Historical role mixes and adjusted listening copies are not raw native voices.

## EdgeIn-Omni-2B FP16 — edgein-kaggle-heart

### Turn 1

- **Input transcript:** Good morning! Let's start our environmental science quiz. Why is the natural environment important to people and other living things?
- **Input audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/teacher_01.mp3); original WAV SHA-256 `3debba502c8a82edc9fc4c4339513798a07862756b02d057b3f1a99b1045a20d`; 7.914666666666666s.
- **Model-emitted reply:** The natural environment provides essential resources like clean air, water, and food that sustain all living things. It also offers vital services such as climate regulation and soil formation that support human life and biodiversity.
- **Independent output ASR:** The natural environment provides essential resources like clean air, water and food that sustain all living things. It also offers vital services such as climate regulation and soil formation that support human life and biodiversity.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-kaggle-heart/native-01.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/EdgeIn_Kaggle_Heart_120s.mp3); native WAV SHA-256 `55444bebb83a30e57d876f3f1b702ea7fd48fa359e1c9e684ca863f5bad363f5`; 14.48s native/recorded output; 13.857097925000062s compute.
- **Status:** native output. Independent ASR transcription of saved native audio; male voice not assured.
- **Evidence:** [Source record](../../evidence/edgein-kaggle-heart/report.json) · [Source WAV archive](../../evidence/matched-heart-and-mandarin/audio-01.zip) · [Output WAV archive](../../evidence/edgein-kaggle-heart/audio-02.zip).

### Turn 2

- **Input transcript:** Now explain climate change. What human activity is mostly responsible for recent global warming, and what is one effect we can see?
- **Input audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/teacher_02.mp3); original WAV SHA-256 `b093ff9a599d693796f06762a4dddd533719dff03a0d60b2593d64b67372be3e`; 8.64s.
- **Model-emitted reply:** Human activities like burning fossil fuels release greenhouse gases that trap heat in the atmosphere. One clear effect is the rising global temperatures causing more frequent and intense heatwaves across the planet.
- **Independent output ASR:** Human activities like burning fossil fuels release greenhouse gases that trap heat in the atmosphere. One clear effect is the rising global temperatures causing more frequent and intense heat waves across the planet.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-kaggle-heart/native-02.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/EdgeIn_Kaggle_Heart_120s.mp3); native WAV SHA-256 `60255fd517f9b916965ff12a7877400ec3f8822448265de66ff549ffc296b40f`; 13.28s native/recorded output; 12.575728017000074s compute.
- **Status:** native output. Independent ASR transcription of saved native audio; male voice not assured.
- **Evidence:** [Source record](../../evidence/edgein-kaggle-heart/report.json) · [Source WAV archive](../../evidence/matched-heart-and-mandarin/audio-01.zip) · [Output WAV archive](../../evidence/edgein-kaggle-heart/audio-01.zip).

### Turn 3

- **Input transcript:** What happens when plastic waste enters the ocean? Explain one harmful effect and one way to reduce that pollution.
- **Input audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/teacher_03.mp3); original WAV SHA-256 `af1bd25a5ee8dc58fb59bf34a782a8f20f05790f5d6cbc7b395472f06be398fb`; 7.125333333333334s.
- **Model-emitted reply:** Plastic waste enters the ocean and harms marine life by choking fish and birds, which can lead to death. One effective way to reduce this pollution is to use reusable bags and bottles instead of single-use plastics.
- **Independent output ASR:** Plastic waste enters the ocean and harms marine life by choking fish and birds, which can lead to death. One effective way to reduce this pollution is to use reusable bags and bottles instead of single-use plastics.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-kaggle-heart/native-03.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/EdgeIn_Kaggle_Heart_120s.mp3); native WAV SHA-256 `7cce85edb322b91e5390c990bffd4e8c5d252fbf6b55e991e4a2cd37b31f3735`; 13.84s native/recorded output; 13.474504961999969s compute.
- **Status:** native output. Independent ASR transcription of saved native audio; male voice not assured.
- **Evidence:** [Source record](../../evidence/edgein-kaggle-heart/report.json) · [Source WAV archive](../../evidence/matched-heart-and-mandarin/audio-01.zip) · [Output WAV archive](../../evidence/edgein-kaggle-heart/audio-02.zip).

### Turn 4

- **Input transcript:** Why is biodiversity important for a healthy ecosystem? Give me one reason and one example of how we can protect it.
- **Input audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/teacher_04.mp3); original WAV SHA-256 `afd77e0a9da66202804102b4b49debaef077e96c3b9522d8095432fde05a359c`; 7.530666666666667s.
- **Model-emitted reply:** Biodiversity is crucial because it ensures ecosystems have resilience against diseases and environmental changes. We can protect it by creating wildlife corridors to connect fragmented habitats and reducing habitat destruction through sustainable farming practices.
- **Independent output ASR:** Biodiversity is crucial because it ensures ecosystems have resilience against diseases and environmental changes. We can protect it by creating wildlife corridors to connect fragmented habitats and reducing habitat destruction through sustainable farming practices.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-kaggle-heart/native-04.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/EdgeIn_Kaggle_Heart_120s.mp3); native WAV SHA-256 `f14747a93cb7914f55f249c3fece7e00fa465189ad7e4b704e477760aea2f572`; 16.0s native/recorded output; 14.914486705999934s compute.
- **Status:** native output. Independent ASR transcription of saved native audio; male voice not assured.
- **Evidence:** [Source record](../../evidence/edgein-kaggle-heart/report.json) · [Source WAV archive](../../evidence/matched-heart-and-mandarin/audio-01.zip) · [Output WAV archive](../../evidence/edgein-kaggle-heart/audio-02.zip).

### Turn 5

- **Input transcript:** Let's talk about conservation. What are two simple ways to save water and energy at home?
- **Input audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/teacher_05.mp3); original WAV SHA-256 `0fe45f3ccb38a8f97028436f3daff5e3cbec54646dfa6d8f193601ad93b8dc6a`; 5.248s.
- **Model-emitted reply:** Turning off the tap while brushing your teeth saves a significant amount of water. Additionally, unplugging electronics when not in use helps reduce energy consumption.
- **Independent output ASR:** Turning off the tap while brushing your teeth saves a significant amount of water. Additionally, unplugging electronics when not in use helps reduce energy consumption.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-kaggle-heart/native-05.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/EdgeIn_Kaggle_Heart_120s.mp3); native WAV SHA-256 `ff22855f2a02329d2718566e265c3b4acc71df3108ed1351d6c7f2ac4ca70ee0`; 10.08s native/recorded output; 9.81519192799999s compute.
- **Status:** native output. Independent ASR transcription of saved native audio; male voice not assured.
- **Evidence:** [Source record](../../evidence/edgein-kaggle-heart/report.json) · [Source WAV archive](../../evidence/matched-heart-and-mandarin/audio-02.zip) · [Output WAV archive](../../evidence/edgein-kaggle-heart/audio-01.zip).

### Turn 6

- **Input transcript:** Last question. What three practical changes are you going to make in your daily routine to protect the environment?
- **Input audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/teacher_06.mp3); original WAV SHA-256 `01fc14b301d7fbee516df80c2ce393a65a820ff350918376fafe6c8f6a96f206`; 7.018666666666666s.
- **Model-emitted reply:** I will start by reducing single-use plastics by bringing my own bags and bottles. I also aim to turn off lights and unplug devices when I leave a room. Finally, I will try to walk or bike instead of driving when possible to lower my carbon footprint.
- **Independent output ASR:** I will start by reducing single-use plastics by bringing my own bags and bottles. I also aim to turn off lights and unplug devices when I leave a room. Finally, I will try to walk or bike instead of driving when possible to lower my carbon footprint.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-kaggle-heart/native-06.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/EdgeIn_Kaggle_Heart_120s.mp3); native WAV SHA-256 `5f01720a551dcaa99fcd2baaf6ea7c07f87c5ecd1ba45e23b5eec649f8e81852`; 15.2s native/recorded output; 14.933109832000014s compute.
- **Status:** native output. Independent ASR transcription of saved native audio; male voice not assured.
- **Evidence:** [Source record](../../evidence/edgein-kaggle-heart/report.json) · [Source WAV archive](../../evidence/matched-heart-and-mandarin/audio-02.zip) · [Output WAV archive](../../evidence/edgein-kaggle-heart/audio-01.zip).


## EdgeIn-Omni-2B BF16 CPU — edgein-4min

### Turn 1

- **Input transcript:** Good morning. I'm Alex, and I'm ready for our environmental science discussion. Could you start with a question about how our daily choices affect the planet?
- **Recovered source ASR (not original script):** Good morning. I'm Alex and I'm ready for our Environmental Science discussion. Could you start with a question about how our daily choices affect the planet?
- **Input audio:** [Play input](../../audio/turns/edgein-4min/student_01.mp3); original WAV SHA-256 `62c9c50f60224aab98c6e7cd69ef8821fe86b453e0118d70ab2c275b979988f3`.
- **Model-emitted reply:** Good morning, Alex! I'd love to hear your thoughts on that. What's the one thing you think we can do today to make a real difference for our planet?
- **Independent output ASR:** Good morning, Alex. I'd add fire and rough to hear your thoughts on that. What's the one thing you think we can do today to make a real difference for our planet?
- **Actual output:** [Play isolated output](../../audio/turns/edgein-4min/teacher_01.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/EdgeIn-4min-corrected-female-teacher-male-student.mp3); native WAV SHA-256 `0fc070cb9b860fc6e73e24c23f716a0fb19d287cb3f5f40c76c9f07bac6c5c2d`; 8.8s native/recorded output; 28.6610158389999s compute.
- **Status:** native output. Session reset: True. Direct native teacher audio is not pitch-shifted.
- **Evidence:** [Source record](../../evidence/edgein-4min/EdgeIn-4min-transcript.md) · [Source WAV archive](../../evidence/edgein-4min/audio-01.zip) · [Output WAV archive](../../evidence/edgein-4min/audio-04.zip).

### Turn 2

- **Input transcript:** I think we could start with the way we travel. I live pretty close to school, but my dad usually drives me. Walking or cycling would save fuel, reduce pollution, and give me some exercise. If more people made that choice, there would be fewer cars on the road. Is that related to climate change too?
- **Recovered source ASR (not original script):** I think we could start with the way we travel. I live pretty close to school, but my dad usually drives me. Walking or cycling would save fuel, reduce pollution, and give me some exercise. If more people made that choice, there would be fewer cars on the road. Is that related to climate change too?
- **Input audio:** [Play input](../../audio/turns/edgein-4min/student_02.mp3); original WAV SHA-256 `03aa3f6630954e37808c3af23e7cce6ca04d951185f3857bff2cdc40af5c4d26`.
- **Model-emitted reply:** That is a fantastic idea, Alex! Yes, your point about reducing cars is directly linked to fighting climate change. If more of us chose walking or cycling, we would lower carbon emissions and help the planet stay cooler.
- **Independent output ASR:** That is a fantastic idea, Alex. Yes, your point about reducing cars is directly linked to fighting climate change. If more of us chose walking or cycling, we would lower carbon emissions and help the planet stay cooler.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-4min/teacher_02.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/EdgeIn-4min-corrected-female-teacher-male-student.mp3); native WAV SHA-256 `93d5700dd9aa5c5f193fb5bc2f3b504b6e1970fcd1343fc3e69d20c769cc24e5`; 13.04s native/recorded output; 79.16670862699993s compute.
- **Status:** native output. Session reset: False. Direct native teacher audio is not pitch-shifted.
- **Evidence:** [Source record](../../evidence/edgein-4min/EdgeIn-4min-transcript.md) · [Source WAV archive](../../evidence/edgein-4min/audio-01.zip) · [Output WAV archive](../../evidence/edgein-4min/audio-04.zip).

### Turn 3

- **Input transcript:** That makes sense. My sister said the weather got unusually hot last summer. But I know one hot day isn't the same as climate change. Could you ask me a question about what actually causes warming?
- **Recovered source ASR (not original script):** That makes sense. My sister said the weather got unusually hot last summer, but I know one hot day isn't the same as climate change. Could you ask me a question about what actually causes warming?
- **Input audio:** [Play input](../../audio/turns/edgein-4min/student_03.mp3); original WAV SHA-256 `5c5394667d9acadc16d3c133dfc89ecbcf2aec085a2be8369409cab23798ae14`.
- **Model-emitted reply:** That is a great distinction to make, Alex. While a hot day is just a temporary spike in temperature, climate change is about long-term warming caused by human activities like burning fossil fuels and deforestation.
- **Independent output ASR:** That is a great distinction to make, Alex. While a hot day is just a temporary spike in temperature, climate change is about long-term warming caused by human activities like burning fossil fuels and deforestation.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-4min/teacher_03.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/EdgeIn-4min-corrected-female-teacher-male-student.mp3); native WAV SHA-256 `c38938e34ea802613672d1fdfc6295e04ab248d01bd038ddafd91acb32b9f07d`; 11.52s native/recorded output; 36.42713797700003s compute.
- **Status:** native output. Session reset: False. Direct native teacher audio is not pitch-shifted.
- **Evidence:** [Source record](../../evidence/edgein-4min/EdgeIn-4min-transcript.md) · [Source WAV archive](../../evidence/edgein-4min/audio-01.zip) · [Output WAV archive](../../evidence/edgein-4min/audio-04.zip).

### Turn 4

- **Input transcript:** Okay, I understand. Let's move on to the next question. I'm ready to explain something about plastic waste.
- **Recovered source ASR (not original script):** Okay, I understand. Let's move on to the next question. I'm ready to explain something about plastic waste.
- **Input audio:** [Play input](../../audio/turns/edgein-4min/student_04.mp3); original WAV SHA-256 `221e3aca57acc2155e4dc1611dd9b3604ec6fd957144016256983fa4048ff9f2`.
- **Model-emitted reply:** That sounds like a solid plan, Alex. We can dive into how plastic waste breaks down and harms our oceans and land.
- **Independent output ASR:** That sounds like a solid plan, Alex. We can dive into how plastic waste breaks down and harms our oceans in land.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-4min/teacher_04.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/EdgeIn-4min-corrected-female-teacher-male-student.mp3); native WAV SHA-256 `bd62d5c021ad81ebcb48ef739b6f592d75876fdc6c58056484b798bba096e2cb`; 7.12s native/recorded output; 23.985082148000174s compute.
- **Status:** native output. Session reset: False. Direct native teacher audio is not pitch-shifted.
- **Evidence:** [Source record](../../evidence/edgein-4min/EdgeIn-4min-transcript.md) · [Source WAV archive](../../evidence/edgein-4min/audio-02.zip) · [Output WAV archive](../../evidence/edgein-4min/audio-04.zip).

### Turn 5

- **Input transcript:** Yes, let's do that. What would be your quiz question about plastic pollution in the ocean? Ask me one question, and I'll try to answer it.
- **Recovered source ASR (not original script):** Yes, let's do that. What would be your quiz question about plastic pollution in the ocean? Ask me one question and I'll try to answer it.
- **Input audio:** [Play input](../../audio/turns/edgein-4min/student_05.mp3); original WAV SHA-256 `12adc87f4530140030dcb835f149011b76e9511b8a138d64a8b5000c4944f7d5`.
- **Model-emitted reply:** How many years does it take for a single plastic bottle to fully decompose in the ocean?
- **Independent output ASR:** How many years does it take for a single plastic bottle to fully decompose in the ocean?
- **Actual output:** [Play isolated output](../../audio/turns/edgein-4min/teacher_05.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/EdgeIn-4min-corrected-female-teacher-male-student.mp3); native WAV SHA-256 `6f139cf8a0fd39511ce81f7eb70622955e632b4496d81a10e5cbee3ee4715763`; 5.12s native/recorded output; 18.16348131399991s compute.
- **Status:** native output. Session reset: False. Direct native teacher audio is not pitch-shifted.
- **Evidence:** [Source record](../../evidence/edgein-4min/EdgeIn-4min-transcript.md) · [Source WAV archive](../../evidence/edgein-4min/audio-02.zip) · [Output WAV archive](../../evidence/edgein-4min/audio-04.zip).

### Turn 6

- **Input transcript:** I've heard the estimate is around four hundred and fifty years, but it depends on the conditions. Even before that, the bottle can break into tiny plastic particles that fish and birds might swallow. That's why I'd rather carry a reusable bottle than rely on recycling alone. What do you think?
- **Recovered source ASR (not original script):** I've heard the estimate is around 450 years, but it depends on the conditions. Even before that, the bottle can break into tiny plastic particles that fish and birds might swallow. That's why I'd rather carry a reusable bottle than rely on recycling alone. What do you think?
- **Input audio:** [Play input](../../audio/turns/edgein-4min/student_06.mp3); original WAV SHA-256 `1d24395aa91b9036676d8370c1bab81dd0616a79ab513b2f1cfe227d3bfbf0a7`.
- **Model-emitted reply:** That is a very thoughtful perspective, and you are absolutely right that relying solely on recycling isn't enough. While the four hundred and fifty-year timeline is a common estimate, the reality is much faster because plastic breaks down into microplastics that enter the food chain.
- **Independent output ASR:** That is a very thoughtful perspective, and you are absolutely right that relying solely on recycling isn't enough. While the 450-year timeline is a common estimate, the reality is much faster because plastic breaks down into microplastics that enter the food chain.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-4min/teacher_06.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/EdgeIn-4min-corrected-female-teacher-male-student.mp3); native WAV SHA-256 `1d20f4ec5ce81294548e42653e0ca224b1e34d3057d8090a9cf35b21d7cfa7be`; 16.64s native/recorded output; 50.92441320900002s compute.
- **Status:** native output. Session reset: False. Direct native teacher audio is not pitch-shifted.
- **Evidence:** [Source record](../../evidence/edgein-4min/EdgeIn-4min-transcript.md) · [Source WAV archive](../../evidence/edgein-4min/audio-02.zip) · [Output WAV archive](../../evidence/edgein-4min/audio-05.zip).

### Turn 7

- **Input transcript:** That's worrying. Our class has been planting native flowers in the school garden to help insects. Can we do a question about biodiversity next?
- **Recovered source ASR (not original script):** That's worrying. Our class has been planting native flowers in the school garden to help insects. Can we do a question about biodiversity next?
- **Input audio:** [Play input](../../audio/turns/edgein-4min/student_07.mp3); original WAV SHA-256 `84d2ab3190ed92eb13b0f9ac8745b655369efb9a18a79a1a9de4d2b340c6e4cd`.
- **Model-emitted reply:** That sounds like a wonderful idea for our class! We could ask students to share what native flowers they planted and how they think those plants are helping the local insects.
- **Independent output ASR:** That sounds like a wonderful idea for our class. We could ask students to share what native flowers they planted and how they think those plants are helping the local insects.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-4min/teacher_07.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/EdgeIn-4min-corrected-female-teacher-male-student.mp3); native WAV SHA-256 `fd2aac9fb88918f9a3460afddfcc20a6dbb9f950cfa918b66f8827af0ab5d688`; 10.56s native/recorded output; 31.054348435000065s compute.
- **Status:** native output. Session reset: False. Direct native teacher audio is not pitch-shifted.
- **Evidence:** [Source record](../../evidence/edgein-4min/EdgeIn-4min-transcript.md) · [Source WAV archive](../../evidence/edgein-4min/audio-02.zip) · [Output WAV archive](../../evidence/edgein-4min/audio-05.zip).

### Turn 8

- **Input transcript:** We chose flowers native to our area using a local gardening guide. We saw more bees and butterflies after they started blooming. I guess biodiversity matters because different species depend on each other. Pollinators help plants reproduce, and plants provide food and shelter for other animals. Am I on the right track?
- **Recovered source ASR (not original script):** We chose flowers native to our area using a local gardening guide. We saw more bees and butterflies after they started blooming. I guess biodiversity matters because different species depend on each other. Pollinators help plants reproduce and plants provide food and shelter for other animals. am I on the right track?
- **Input audio:** [Play input](../../audio/turns/edgein-4min/student_08.mp3); original WAV SHA-256 `8c4e10941f3e8725b3eea44824abc89f19d7b31678f763c8c3b0883f6b625d28`.
- **Model-emitted reply:** Yes, you are absolutely on the right track! That connection between pollinators and plants is exactly how biodiversity keeps our ecosystems healthy.
- **Independent output ASR:** Yes, you are absolutely on the right track. That connection between pollinators and plants is exactly how biodiversity keeps our ecosystems healthy.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-4min/teacher_08.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/EdgeIn-4min-corrected-female-teacher-male-student.mp3); native WAV SHA-256 `f2f37abc982e22e30d265e0dcd8e25eb6ffe6af19bc70ca93c9d52939d7c3ccd`; 10.4s native/recorded output; 24.80977027100016s compute.
- **Status:** native output. Session reset: False. Direct native teacher audio is not pitch-shifted.
- **Evidence:** [Source record](../../evidence/edgein-4min/EdgeIn-4min-transcript.md) · [Source WAV archive](../../evidence/edgein-4min/audio-03.zip) · [Output WAV archive](../../evidence/edgein-4min/audio-05.zip).

### Turn 9

- **Input transcript:** Thanks. Could you ask me one final question about practical changes we could make at school to protect the environment?
- **Recovered source ASR (not original script):** Thanks. Could you ask me one final question about practical changes? We could make it school to protect the environment.
- **Input audio:** [Play input](../../audio/turns/edgein-4min/student_09.mp3); original WAV SHA-256 `34e763092b3d9aa72884e7f94b899f89e0b35460905695eaee3a73d56b2a5dad`.
- **Model-emitted reply:** Great question! One simple change you could make is to plant more native flowers in your school garden to support local pollinators.
- **Independent output ASR:** Great question. One simple change you could make is to plant more native flowers in your school garden to support local pollinators.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-4min/teacher_09.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/EdgeIn-4min-corrected-female-teacher-male-student.mp3); native WAV SHA-256 `ebde6dced0d7c830007f7e0c604d6545f7adb813f905dc25e2f8d77ddaa14ca4`; 7.12s native/recorded output; 25.977654239999993s compute.
- **Status:** native output. Session reset: False. Direct native teacher audio is not pitch-shifted.
- **Evidence:** [Source record](../../evidence/edgein-4min/EdgeIn-4min-transcript.md) · [Source WAV archive](../../evidence/edgein-4min/audio-03.zip) · [Output WAV archive](../../evidence/edgein-4min/audio-05.zip).

### Turn 10

- **Input transcript:** We already have the flower garden, so I'd also like us to save water, switch off lights in empty classrooms, and waste less food at lunch. We could measure our progress each month instead of just making promises. Thank you for the discussion. How did I do today?
- **Recovered source ASR (not original script):** We already have the flower garden so I'd also like us to save water, switch off lights in empty classrooms and waste less food at lunch. We could measure our progress each month instead of just making promises. Thank you for the discussion. How did I do today?
- **Input audio:** [Play input](../../audio/turns/edgein-4min/student_10.mp3); original WAV SHA-256 `2aba0f7f84d073e8c29c2ccf2c1ee35a0cee6c407b04358f91c65f705d758c0a`.
- **Model-emitted reply:** Alex, you did great! Your ideas about saving water and reducing food waste show real responsibility. Let's keep that momentum going for the rest of the year.
- **Independent output ASR:** Alex, you did great! Your ideas about saving water and reducing food waste show real responsibility. Let's keep that momentum going for the rest of the year.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-4min/teacher_10.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/EdgeIn-4min-corrected-female-teacher-male-student.mp3); native WAV SHA-256 `74799a99fddbfb1d5e60bf9cd2e45c889a6c45cad237afe3948641b4ce2bd458`; 9.92s native/recorded output; 35.242341831999966s compute.
- **Status:** native output. Session reset: False. Direct native teacher audio is not pitch-shifted.
- **Evidence:** [Source record](../../evidence/edgein-4min/EdgeIn-4min-transcript.md) · [Source WAV archive](../../evidence/edgein-4min/audio-03.zip) · [Output WAV archive](../../evidence/edgein-4min/audio-06.zip).


## EdgeIn BF16 — edgein-original-london

### Turn 1

- **Input transcript:** Hello, this is Alex. I am calling to arrange a weekend trip. Could you recommend a relaxed plan for two days in London?
- **Input audio:** [Play input](../../audio/turns/edgein-original-london/caller_01.mp3); original WAV SHA-256 `0babc8cf021cbf8c58152a4601e5a8c66b42e621de86c68865e2d51f76864902`.
- **Model-emitted reply:** Hello Alex, I'd love to help you plan a relaxing two-day trip to London. You could start with a leisurely morning at the Tower of London, then enjoy a quiet afternoon at the British Museum. For your evening, try a gentle stroll along the Thames with a cozy café nearby.
- **Independent output ASR:** Hello Alex, I'd love to help you plan a relaxing two-day trip to London. You could start with a leisurely morning at the Tower of London, then enjoy a quiet afternoon at the British Museum. For your evening, try a gentle stroll along the Tams with a cozy cafe nearby.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/turns/edgein-older/EdgeIn-Omni-2B-English-phone-conversation.mp3).
- **Status:** native output. Exact old caller clip and recorded native text/independent ASR; no isolated original reply WAV in recovered archive. Listen to whole original mixed call.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-Omni-2B-test-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 2

- **Input transcript:** That sounds good. I want to keep the total budget under one hundred and fifty pounds. What would you prioritize?
- **Input audio:** [Play input](../../audio/turns/edgein-original-london/caller_02.mp3); original WAV SHA-256 `77eae00106cf8dabb87666b8b358bd20db6a9e430642993ba46440bb16a489a1`.
- **Model-emitted reply:** I would prioritize a free or low-cost entry to the Tower of London and a free walking tour of the city center to keep costs low. For the second day, I suggest visiting the British Museum on a free day pass and enjoying a quiet walk along the Thames.
- **Independent output ASR:** I would prioritize a free or low-cost entry to the Tower of London and a free walking tour of the city center to keep costs low. For the second day, I suggest visiting the British Museum on a free day pass and enjoying a quiet walk along the Thames.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/turns/edgein-older/EdgeIn-Omni-2B-English-phone-conversation.mp3).
- **Status:** native output. Exact old caller clip and recorded native text/independent ASR; no isolated original reply WAV in recovered archive. Listen to whole original mixed call.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-Omni-2B-test-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 3

- **Input transcript:** I prefer museums and parks, and I do not eat meat. Please suggest a place for lunch and an afternoon activity.
- **Input audio:** [Play input](../../audio/turns/edgein-original-london/caller_03.mp3); original WAV SHA-256 `54bc4bb55a96deddbeef0a66601fa91a338a9560ecac1f6d9917413b499d5f0c`.
- **Model-emitted reply:** I suggest visiting the British Museum for your museum day and then heading to Hyde Park for a relaxing afternoon walk. For lunch, you can enjoy a delicious meal at a local café in the City of London without spending much money.
- **Independent output ASR:** I suggest visiting the British Museum for your museum day and then heading to Hyde Park for a relaxing afternoon walk. For lunch, you can enjoy a delicious meal at a local cafe in the city of London without spending much money.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/turns/edgein-older/EdgeIn-Omni-2B-English-phone-conversation.mp3).
- **Status:** native output. Exact old caller clip and recorded native text/independent ASR; no isolated original reply WAV in recovered archive. Listen to whole original mixed call.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-Omni-2B-test-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 4

- **Input transcript:** Could you adjust the plan if it rains on Saturday? Also remind me of the budget I mentioned earlier.
- **Input audio:** [Play input](../../audio/turns/edgein-original-london/caller_04.mp3); original WAV SHA-256 `f62c477cba3a9d406cb6723911fc6e54b552142aeb46d636e4a9aa157234dd2d`.
- **Model-emitted reply:** I will adjust the plan to include an indoor museum visit on Saturday if it rains, and I will remind you that the total budget remains under one hundred and fifty pounds.
- **Independent output ASR:** I will adjust the plan to include an indoor museum visit on Saturday, if it rains, and I will remind you that the total budget remains under £150.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/turns/edgein-older/EdgeIn-Omni-2B-English-phone-conversation.mp3).
- **Status:** native output. Exact old caller clip and recorded native text/independent ASR; no isolated original reply WAV in recovered archive. Listen to whole original mixed call.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-Omni-2B-test-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 5

- **Input transcript:** Thanks. Please summarize the two-day plan briefly, including the budget and vegetarian lunch. Then say goodbye.
- **Input audio:** [Play input](../../audio/turns/edgein-original-london/caller_05.mp3); original WAV SHA-256 `72f9986fd8310e11fd596ff7f12ebf72a352f519b73935f5084268a0cd5c5725`.
- **Model-emitted reply:** Here is a brief summary: You will visit the British Museum on Monday and Tuesday, eat a vegetarian lunch at a local café, and enjoy a free walk in Hyde Park on Saturday. The total budget stays under one hundred and fifty pounds. Have a wonderful trip, and goodbye!
- **Independent output ASR:** Here is a brief summary. You will visit the British Museum on Monday and Tuesday. Eat a vegetarian lunch at a local cafe and enjoy a free walk in Hyde Park on Saturday. The total budget stays under 150 pounds. Have a wonderful trip and goodbye.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/turns/edgein-older/EdgeIn-Omni-2B-English-phone-conversation.mp3).
- **Status:** native output. Exact old caller clip and recorded native text/independent ASR; no isolated original reply WAV in recovered archive. Listen to whole original mixed call.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-Omni-2B-test-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv).


## EdgeIn BF16 — edgein-english-mandarin-probes

### Turn 01_arithmetic turn 1

- **Input transcript:** What is seventeen plus twenty-five? Please answer with the number and one short sentence.
- **Recovered source ASR (not original script):** What is 17 plus 25? Please answer with a number in one short sentence.
- **Input audio:** [Play input](../../audio/turns/edgein-older/01_arithmetic_input1.mp3); original WAV SHA-256 `89aa9de1cc1c2219971161ec7cc08a21fba360547044da842a3d952c497c72b7`.
- **Model-emitted reply:** The sum of seventeen and twenty-five is forty-two. You can check this by adding the two numbers together.
- **Independent output ASR:** The sum of 17 and 25 is 42. You can check this by adding the two numbers together.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-older/01_arithmetic_reply1.mp3); native WAV SHA-256 `680395b020d4b59a151b05997d6b92287ecdf9aa734a9554ece0d1258f4d5853`; 6.56s native/recorded output; 13.85s compute.
- **Status:** native output. Exact recovered original input and native reply; historical transcript plus independent ASR.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-10-English-tests-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 02_numbers turn 1

- **Input transcript:** My confirmation code is four zero seven two. Please repeat the four digits in the same order.
- **Recovered source ASR (not original script):** My confirmation code is 4072. Please repeat the four digits in the same order.
- **Input audio:** [Play input](../../audio/turns/edgein-older/02_numbers_input1.mp3); original WAV SHA-256 `184440e8d8007497dfe6be764052ea3ad0f6f452d03eaae4b95558b0eb595aac`.
- **Model-emitted reply:** Your confirmation code is four zero seven two. Please type these four digits in the order they are written.
- **Independent output ASR:** Your confirmation code is 4072. Please type these four digits in the order they are written.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-older/02_numbers_reply1.mp3); native WAV SHA-256 `46e39bc2a366681fdbed85cf03b728dbec177741e75ef62a184123b1580aae9d`; 6.24s native/recorded output; 12.36s compute.
- **Status:** native output. Exact recovered original input and native reply; historical transcript plus independent ASR.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-10-English-tests-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 03_instruction turn 1

- **Input transcript:** Explain why the sky looks blue in no more than twelve words.
- **Recovered source ASR (not original script):** Explain why the sky looks blue in no more than 12 words.
- **Input audio:** [Play input](../../audio/turns/edgein-older/03_instruction_input1.mp3); original WAV SHA-256 `bb42b83471e36fefcc7d5718daa82cc9922e7ce97a7d902c9aaee2eff2043aa9`.
- **Model-emitted reply:** Skylark is a bird, not a person, so it cannot speak. It is a small songbird found in North America.
- **Independent output ASR:** SkyLack is a bird, not a person, so it cannot speak. It is a small-son bird found in North America.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-older/03_instruction_reply1.mp3); native WAV SHA-256 `78463ef31cf90ed5232142d9d443c3f0ebdde3c1a7a782577a7d8575a1cd6e4c`; 7.76s native/recorded output; 16.38s compute.
- **Status:** native output. Exact recovered original input and native reply; historical transcript plus independent ASR.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-10-English-tests-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 04_negation turn 1

- **Input transcript:** The meeting is not canceled. It was moved to Friday at nine in the morning. Is it canceled, and when is it now?
- **Recovered source ASR (not original script):** The meeting is not cancelled, it was moved to Friday at 9 in the morning, is it cancelled and when is it now?
- **Input audio:** [Play input](../../audio/turns/edgein-older/04_negation_input1.mp3); original WAV SHA-256 `53a2386032f6ccdc8ea8b9c95b8bd765291e36c88b57b44116ce530b1e4d1f34`.
- **Model-emitted reply:** No, the meeting is not cancelled; it was simply moved to Friday at nine in the morning. The current time is nine o'clock on Friday.
- **Independent output ASR:** No, the meeting is not cancelled, it was simply moved to Friday at 9 in the morning. The current time is Nio Clock on Friday.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-older/04_negation_reply1.mp3); native WAV SHA-256 `0fc6e10c87386e85e785da2c666555358e7b8ef30f1f5d6aaffaf7c156d2a8c3`; 8.80s native/recorded output; 20.27s compute.
- **Status:** native output. Exact recovered original input and native reply; historical transcript plus independent ASR.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-10-English-tests-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 05_empathy turn 1

- **Input transcript:** I am nervous about a job interview tomorrow. Can you give me some encouragement and one practical tip?
- **Recovered source ASR (not original script):** I am nervous about a job interview tomorrow, can you give me some encouragement and one practical tip?
- **Input audio:** [Play input](../../audio/turns/edgein-older/05_empathy_input1.mp3); original WAV SHA-256 `52b806ce166c01a4aea36a9df2f0c5a57bba23c192503844eb5eb7686b5a5e1e`.
- **Model-emitted reply:** You are going to do great, and remember to practice your answers out loud to build confidence.
- **Independent output ASR:** You are going to do great and remember to practice your answers out loud to build confidence.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-older/05_empathy_reply1.mp3); native WAV SHA-256 `a0f10cf51ba4d097a297c55eba1138b16d870de177b0c568b20925bc9afdc309`; 5.60s native/recorded output; 14.85s compute.
- **Status:** native output. Exact recovered original input and native reply; historical transcript plus independent ASR.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-10-English-tests-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 06_clarification turn 1

- **Input transcript:** I want to reserve a table for dinner. What details do you need from me?
- **Recovered source ASR (not original script):** I want to reserve the table for dinner, what details do you need from me.
- **Input audio:** [Play input](../../audio/turns/edgein-older/06_clarification_input1.mp3); original WAV SHA-256 `a6b63b4f1e677e7e6f962ea506b23bb070488aa236cf93b1a02996b28b0bf9bb`.
- **Model-emitted reply:** I need to know your name, the number of people, and the date and time you want to dine. Please tell me those details so I can check availability for you.
- **Independent output ASR:** I need to know your name, the number of people and the date and time you want to to die. Please tell me those details so I can check availability for you.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-older/06_clarification_reply1.mp3); native WAV SHA-256 `a40e67e52d6a46af44d3a9781a88ed032357590f3665bff4e8d716681734c392`; 8.48s native/recorded output; 19.88s compute.
- **Status:** native output. Exact recovered original input and native reply; historical transcript plus independent ASR.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-10-English-tests-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 07_pronunciation turn 1

- **Input transcript:** Please say the words: Worcestershire, Edinburgh, and quinoa. Say them slowly and clearly.
- **Recovered source ASR (not original script):** Please say the words, Worcestershire, Ed and Burrow, and Quinoa, say that slowly and clearly.
- **Input audio:** [Play input](../../audio/turns/edgein-older/07_pronunciation_input1.mp3); original WAV SHA-256 `16b1edefd5571ef9129ffdee9c8c0c82845cce83f2df23cb341f1dda12b33600`.
- **Model-emitted reply:** I will read you the words Worcester, Shire, and Edinburgh slowly and clearly.
- **Independent output ASR:** I will read you the words Wostar, Shire and Edinburgh slowly and clearly.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-older/07_pronunciation_reply1.mp3); native WAV SHA-256 `bb39024a0920464fdd917efb758e6298fa78793c57d1391bb91c47a57f17ad70`; 4.96s native/recorded output; 9.89s compute.
- **Status:** native output. Exact recovered original input and native reply; historical transcript plus independent ASR.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-10-English-tests-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 08_memory turn 1

- **Input transcript:** Please remember that my notebook is purple and my locker number is thirty six.
- **Recovered source ASR (not original script):** Please remember that my notebook is purple in my locker number is 36
- **Input audio:** [Play input](../../audio/turns/edgein-older/08_memory_input1.mp3); original WAV SHA-256 `9f2b63f1cbe6cbe94c2d8156bc7c1d1a6381b0696b2ddef5d19414b37eaab408`.
- **Model-emitted reply:** I have noted that your notebook is Pertola and your locker number is thirty-six. You can use these details to find your items quickly. Would you like me to help you locate anything specific?
- **Independent output ASR:** I have noted that your notebook is Pertola and your locker number is 36. You can use these details to find your items quickly. Would you like me to help you locate anything specific?
- **Actual output:** [Play isolated output](../../audio/turns/edgein-older/08_memory_reply1.mp3); native WAV SHA-256 `c761624f0f6b3fa410d862e34da9c8a6bf4df7e5e514ff9cecc579b4aadd8e5e`; 10.40s native/recorded output; 19.98s compute.
- **Status:** native output. Exact recovered original input and native reply; historical transcript plus independent ASR.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-10-English-tests-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 08_memory turn 2

- **Input transcript:** What color is my notebook, and what is my locker number?
- **Recovered source ASR (not original script):** What color is my notebook and what is my locker number?
- **Input audio:** [Play input](../../audio/turns/edgein-older/08_memory_input2.mp3); original WAV SHA-256 `7227009b23a22089268189f955b620ea7b580ebe7211662e01bf196fc66f958f`.
- **Model-emitted reply:** Your notebook is black and your locker number is thirty-six. I have updated my records with these details. Would you like me to help you find anything specific?
- **Independent output ASR:** Your notebook is black and your locker number is 36. I have updated my records with these details. Would you like me to help you find anything specific?
- **Actual output:** [Play isolated output](../../audio/turns/edgein-older/08_memory_reply2.mp3); native WAV SHA-256 `003a05770380c0fdff1ade2397c526ec2994662f70c801dcaf1fcae750e68ea6`; 10.00s native/recorded output; 18.53s compute.
- **Status:** native output. Exact recovered original input and native reply; historical transcript plus independent ASR.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-10-English-tests-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 09_correction turn 1

- **Input transcript:** My appointment is on Monday at two in the afternoon. Please remember that.
- **Recovered source ASR (not original script):** My appointment is on Monday at 2 in the afternoon. Please remember that.
- **Input audio:** [Play input](../../audio/turns/edgein-older/09_correction_input1.mp3); original WAV SHA-256 `4519c79a8ddc547ec882c8d2f630c6c8588ac9412a770d004673a7410423df09`.
- **Model-emitted reply:** I will remember your Monday appointment at two in the afternoon. You can tell me more about your schedule or ask me anything else.
- **Independent output ASR:** I will remember your Monday appointment at 2 in the afternoon. You can tell me more about your schedule or ask me anything else.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-older/09_correction_reply1.mp3); native WAV SHA-256 `f641f202ce0078945fd46de080d0a1f0cc8f21d5def6b0264124878fcb5de21c`; 8.08s native/recorded output; 21.02s compute.
- **Status:** native output. Exact recovered original input and native reply; historical transcript plus independent ASR.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-10-English-tests-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 09_correction turn 2

- **Input transcript:** Actually, it changed to Tuesday at four. When is my appointment now?
- **Recovered source ASR (not original script):** Actually, it changed to Tuesday at 4. When is my appointment now?
- **Input audio:** [Play input](../../audio/turns/edgein-older/09_correction_input2.mp3); original WAV SHA-256 `11041c9f1ed38c672fe31b58d0f2f7eb291db77c5ed3373ccca91b938e1df7a3`.
- **Model-emitted reply:** Your appointment is now on Tuesday at four in the afternoon. I will keep that updated for you. Would you like me to set a reminder for that time?
- **Independent output ASR:** Your appointment is now on Tuesday at 4 in the afternoon. I will keep that updated for you. Would you like me to set a reminder for that time?
- **Actual output:** [Play isolated output](../../audio/turns/edgein-older/09_correction_reply2.mp3); native WAV SHA-256 `a0fd0a32dfdb614c9180516ed7fba348c4da8678b518f3f20bb2d9f7b8ed7cf5`; 9.44s native/recorded output; 20.66s compute.
- **Status:** native output. Exact recovered original input and native reply; historical transcript plus independent ASR.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-10-English-tests-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 10_explanation turn 1

- **Input transcript:** Why do phone batteries run out faster in cold weather? Explain simply, in about two sentences.
- **Recovered source ASR (not original script):** Why do foam batteries run out faster in cold weather? Explain simply in about two sentences.
- **Input audio:** [Play input](../../audio/turns/edgein-older/10_explanation_input1.mp3); original WAV SHA-256 `3fd4c0bfe2a6879dd5f30bd9738f21b6154eeb1627f300323786536f900a1f42`.
- **Model-emitted reply:** Phone batteries run out faster in cold weather because the chemical reactions inside them slow down when it is chilly. This means your phone will drain its charge more quickly than it would in warmer conditions.
- **Independent output ASR:** Phone batteries run out faster in cold weather because the chemical reactions inside them slow down when it is chilly. This means your phone will drain its charge more quickly than it would in warmer conditions.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-older/10_explanation_reply1.mp3); native WAV SHA-256 `3c51735535de6f86daa2b15ede45a46a5a21130fd6a4047e978e50018d14ff74`; 12.80s native/recorded output; 26.80s compute.
- **Status:** native output. Exact recovered original input and native reply; historical transcript plus independent ASR.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-10-English-tests-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 11_mandarin turn 1

- **Input transcript:** 你好，我叫小林。周末我想在北京度过轻松的一天。你能推荐两个有趣的活动吗？
- **Recovered source ASR (not original script):** 你好,我叫晓林,周末我想在北京度过轻松的一天,你能推荐两个有趣的活动吗?
- **Input audio:** [Play input](../../audio/turns/edgein-older/11_mandarin_input1.mp3); original WAV SHA-256 `22b7c6d058dea3c001946bd9ec867b088a8566b3aac747783e716ba924c1d0e3`.
- **Model-emitted reply:** 你好小林，周末在北京可以去故宫看展，或者去颐和园划船，这两个地方都很适合放松。
- **Independent output ASR:** 你好像林 周末在北京可以去故宮看展或者去遺合原華船這兩個地方都很適合放鬆
- **Actual output:** [Play isolated output](../../audio/turns/edgein-older/11_mandarin_reply1.mp3); native WAV SHA-256 `5f9e9f11bb283dd5915e8c16944ce2e068faed67ae231fdda920e4e3d2e08bcd`; 7.44s native/recorded output; 14.33s compute.
- **Status:** native output. Exact recovered original input and native reply; historical transcript plus independent ASR.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-10-English-tests-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 11_mandarin turn 2

- **Input transcript:** 我想把预算控制在一百元以内，而且我喜欢素食。你有什么建议？
- **Recovered source ASR (not original script):** 我想把预算控制在100元以内而且我喜欢素食你有什么建议
- **Input audio:** [Play input](../../audio/turns/edgein-older/11_mandarin_input2.mp3); original WAV SHA-256 `0db57e20f1b31ed1eec30fb34064730ba97a8338d6f3e6ffa17c19ff1a3b8481`.
- **Model-emitted reply:** 没问题，您可以去北京菜市口吃个素包子，或者去西单大悦城逛逛，那里有很多素食餐厅。
- **Independent output ASR:** 没问题 您可以去北京菜式口吃个素包子或者去西单大约成罐罐那里有很多素食餐厅
- **Actual output:** [Play isolated output](../../audio/turns/edgein-older/11_mandarin_reply2.mp3); native WAV SHA-256 `3da1e561815b96fce656808bfbd9797c62debfc6531094423670787ef4650f48`; 7.12s native/recorded output; 15.15s compute.
- **Status:** native output. Exact recovered original input and native reply; historical transcript plus independent ASR.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-10-English-tests-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 11_mandarin turn 3

- **Input transcript:** 你还记得我刚才说的预算吗？请简单总结一下，然后跟我说再见。
- **Recovered source ASR (not original script):** 你还记得我刚才说的预算吗请简单总结一下然后跟我说再见
- **Input audio:** [Play input](../../audio/turns/edgein-older/11_mandarin_input3.mp3); original WAV SHA-256 `a39e2d0caec9bebabf132455ae52da18d269ed4cd12c936beb0d9115bd041d72`.
- **Model-emitted reply:** 记得您预算在一百元以内，喜欢素食。再见，祝您周末愉快！
- **Independent output ASR:** 记得您预算在一百元以内喜欢素食再见祝您周末愉快
- **Actual output:** [Play isolated output](../../audio/turns/edgein-older/11_mandarin_reply3.mp3); native WAV SHA-256 `c470825ff088e08c22aad9a33562241545099013e85ded8dbe683b5187257750`; 5.76s native/recorded output; 10.72s compute.
- **Status:** native output. Exact recovered original input and native reply; historical transcript plus independent ASR.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-10-English-tests-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 12_native_retry_instruction turn 1

- **Input transcript:** Explain why the sky looks blue in no more than twelve words.
- **Recovered source ASR (not original script):** Explain why the sky looks blue in no more than 12 words.
- **Input audio:** [Play input](../../audio/turns/edgein-older/12_native_retry_instruction_input1.mp3); original WAV SHA-256 `99b239d2ceed67fa9dfd21703a4b593af09ca9f0443e8b242878fd405daa64d6`.
- **Model-emitted reply:** The sky looks blue because sunlight scatters more when it hits air molecules. This scattered blue light reaches your eyes from all directions.
- **Independent output ASR:** The sky looks blue because sunlight scatters more when it hits air molecules. This scattered blue light reaches your eyes from all directions.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-older/12_native_retry_instruction_reply1.mp3); native WAV SHA-256 `404bbaaddab8a1e9c216e38ff55400608daa3d691ce956b18742fc44218c4a42`; 8.72s native/recorded output; 21.13s compute.
- **Status:** native output. Exact recovered original input and native reply; historical transcript plus independent ASR.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-10-English-tests-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 12_native_retry_pronunciation turn 1

- **Input transcript:** Please say the words: Worcestershire, Edinburgh, and quinoa. Say them slowly and clearly.
- **Recovered source ASR (not original script):** Please say the words, worse to share Edinburgh and Keenwa. Say them slowly and clearly.
- **Input audio:** [Play input](../../audio/turns/edgein-older/12_native_retry_pronunciation_input1.mp3); original WAV SHA-256 `5096d70fc8b401df983ef77303a8206147274b3d5c07e49def6d07d1537f0c3c`.
- **Model-emitted reply:** I will read you the words Worcester, Edinburgh, and Quinoa slowly and clearly.
- **Independent output ASR:** I will read you the words, waster, Edinburgh, and King was slowly and clearly.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-older/12_native_retry_pronunciation_reply1.mp3); native WAV SHA-256 `0c1dcd2b7d30787ebd29f78ce430dfd2ca19972bcfc7cbd994bd1476461d58e0`; 5.20s native/recorded output; 12.84s compute.
- **Status:** native output. Exact recovered original input and native reply; historical transcript plus independent ASR.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-10-English-tests-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 12_native_retry_memory turn 1

- **Input transcript:** Please remember that my notebook is purple and my locker number is thirty six.
- **Recovered source ASR (not original script):** Please remember that my notebook is purple and my locker number is 36.
- **Input audio:** [Play input](../../audio/turns/edgein-older/12_native_retry_memory_input1.mp3); original WAV SHA-256 `aa761b4824eaf4495da0835b46b5e73b1e20cf27aa05df36efd298ba482efc55`.
- **Model-emitted reply:** I've noted that your notebook is purple and your locker number is thirty-six. You can use this information to find your items quickly. Would you like me to help you locate anything else?
- **Independent output ASR:** I've noted that your notebook is purple and your locker number is 36. You can use this information to find your items quickly. Would you like me to help you locate anything else?
- **Actual output:** [Play isolated output](../../audio/turns/edgein-older/12_native_retry_memory_reply1.mp3); native WAV SHA-256 `2247b2f494f22865ee00526d89a8299590cfa587ecc9c6e0ee05c3b8908de3a3`; 10.08s native/recorded output; 21.22s compute.
- **Status:** native output. Exact recovered original input and native reply; historical transcript plus independent ASR.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-10-English-tests-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 12_native_retry_memory turn 2

- **Input transcript:** What color is my notebook, and what is my locker number?
- **Recovered source ASR (not original script):** What color is my notebook? And what is my locker number?
- **Input audio:** [Play input](../../audio/turns/edgein-older/12_native_retry_memory_input2.mp3); original WAV SHA-256 `7744b88c6d454cddf92b7ba67361e4ff9facfd4e6c9a7b9d564a117fbd0b2277`.
- **Model-emitted reply:** Your notebook is purple and your locker number is thirty-six. I have remembered these details for you. Would you like me to help you find anything else?
- **Independent output ASR:** Your notebook is purple and your locker number is 36. I have remembered these details for you. Would you like me to help you find anything else?
- **Actual output:** [Play isolated output](../../audio/turns/edgein-older/12_native_retry_memory_reply2.mp3); native WAV SHA-256 `ac33ef6caf0b9a385ea9d1222f8dbec3089fd97bfe734d6386937b41199d9003`; 9.76s native/recorded output; 27.80s compute.
- **Status:** native output. Exact recovered original input and native reply; historical transcript plus independent ASR.
- **Evidence:** [Source record](../../reports/input-output/historical/EdgeIn-10-English-tests-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).


## EdgeIn BF16 CPU — edgein-earlier-environment

### Turn 1

- **Input transcript:** Not retained.
- **Recovered source ASR (not original script):** Good morning, Miss. Could you start my oral science quiz about protecting our environment? Ask me one question at a time, beginning with why the environment is important.
- **Input audio:** [Play input](../../audio/turns/edgein-earlier-environment/student_01.mp3); original WAV SHA-256 `3cf65644dfab39275ec5f7ca9f21b379de099d6b5278e9fabbbbc2a8c8d135a9`.
- **Model-emitted reply:** Good morning! I am ready to begin your quiz on environmental protection. Let's start with the first question: Why is the environment important to us?
- **Independent output ASR:** Good morning. I am ready to begin your quiz on environmental protection. Let's start with the first question. Why is the environment important to us?
- **Actual output:** [Play isolated output](../../audio/turns/edgein-earlier-environment/teacher_01.mp3) · [Full listening mix (may contain input or edits)](../../audio/turns/edgein-earlier-environment/EdgeIn-environment-quiz-all-raw.mp3); native WAV SHA-256 `04e941fd7f2e476ca09034e1a46fbb4e37c37d69afcb52b35049ec3c65e581a0`; 9.52s native/recorded output; 20.9923519890001s compute.
- **Status:** native output. Exact saved waveform; written source script not recovered; input ASR shown.
- **Evidence:** [Source record](../../reports/input-output/historical/edgein-earlier-environment/student_01-asr.json) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 2

- **Input transcript:** Not retained.
- **Recovered source ASR (not original script):** The environment gives us clean air, safe water, food, and shelter. Healthy forests, rivers and oceans also support wildlife and help keep ecosystems balanced, so protecting them protects our health and our future.
- **Input audio:** [Play input](../../audio/turns/edgein-earlier-environment/student_02.mp3); original WAV SHA-256 `75088e400cb8adbbfa12a5a9316acb10da3b6660fe308682e74f8edc4dd41ba0`.
- **Model-emitted reply:** That is a wonderful answer, Miss. You have clearly understood the connection between nature and our well-being. Great job on that first question!
- **Independent output ASR:** That is a wonderful answer, miss. You have clearly understood the connection between nature and our well-being. Great job on that first question.
- **Actual output:** [Play isolated output](../../audio/turns/edgein-earlier-environment/teacher_02.mp3) · [Full listening mix (may contain input or edits)](../../audio/turns/edgein-earlier-environment/EdgeIn-environment-quiz-all-raw.mp3); native WAV SHA-256 `0214bc325e0eee52b0e18136425872de84cf25772f2e5cc65374718b75de77d7`; 8.88s native/recorded output; 19.933801408000136s compute.
- **Status:** native output. Exact saved waveform; actual input independently transcribed; original written script not recovered. Feedback turn excluded from listening mix.
- **Evidence:** [Source record](../../reports/input-output/historical/edgein-earlier-environment/student_02-asr.json) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 3

- **Input transcript:** Not retained.
- **Recovered source ASR (not original script):** Thank you, Miss. I am ready for the next question about climate change. Could you ask it now?
- **Input audio:** [Play input](../../audio/turns/edgein-earlier-environment/student_03.mp3); original WAV SHA-256 `2c8340ee0a3c285da9f990dc04592e4a40ddc5d5bd367a0512cc601088f92498`.
- **Model-emitted reply:** Good morning! I am ready to ask you about climate change. What is the main cause of global warming?
- **Independent output ASR:** Good morning! I am ready to ask you about climate change. What is the main cause of global warming?
- **Actual output:** [Play isolated output](../../audio/turns/edgein-earlier-environment/teacher_03.mp3) · [Full listening mix (may contain input or edits)](../../audio/turns/edgein-earlier-environment/EdgeIn-environment-quiz-all-raw.mp3); native WAV SHA-256 `82aa1da251d45264534df96c910f7e3e1807f0947bf7bcfcf1d95f97ce0874a8`; 6.0s native/recorded output; 14.062215227000024s compute.
- **Status:** native output. Exact saved waveform; written source script not recovered; input ASR shown.
- **Evidence:** [Source record](../../reports/input-output/historical/edgein-earlier-environment/student_03-asr.json) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 4

- **Input transcript:** Not retained.
- **Recovered source ASR (not original script):** The main cause is human activity, especially burning coal, oil, and gas. These release greenhouse gases that trap heat. This contributes to rising temperatures and sea levels. I am ready for the question about plastic pollution.
- **Input audio:** [Play input](../../audio/turns/edgein-earlier-environment/student_04.mp3); original WAV SHA-256 `6a2e342ffddadacb77fd5991f27e900bab2bf073e42c89eb4d775db56f49a9f3`.
- **Model-emitted reply:** That is a very clear and accurate explanation, Miss. You have correctly identified the main causes and the impact of greenhouse gases. Excellent work!
- **Independent output ASR:** That is a very clear and accurate explanation, miss. You have correctly identified the main causes and the impact of greenhouse gases. Excellent work!
- **Actual output:** [Play isolated output](../../audio/turns/edgein-earlier-environment/teacher_04.mp3) · [Full listening mix (may contain input or edits)](../../audio/turns/edgein-earlier-environment/EdgeIn-environment-quiz-all-raw.mp3); native WAV SHA-256 `54f560c4d44e1c8c54500ee43398a01c5ef3ecbee89074e656682a01ad9b27e0`; 9.44s native/recorded output; 19.98012926199999s compute.
- **Status:** native output. Exact saved waveform; actual input independently transcribed; original written script not recovered. Feedback turn excluded from listening mix.
- **Evidence:** [Source record](../../reports/input-output/historical/edgein-earlier-environment/student_04-asr.json) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 5

- **Input transcript:** Not retained.
- **Recovered source ASR (not original script):** Thank you. Please ask me about the effects of plastic pollution on the ocean and what we can do to prevent it.
- **Input audio:** [Play input](../../audio/turns/edgein-earlier-environment/student_05.mp3); original WAV SHA-256 `54f145808b168f00ac8e879c9d5952775be82bef97bbf0beeaa80db39b768c79`.
- **Model-emitted reply:** Good morning! I am ready to ask you about plastic pollution. What is the biggest problem plastic has for the ocean?
- **Independent output ASR:** Good morning. I am ready to ask you about plastic pollution. What is the biggest problem plastic has for the ocean?
- **Actual output:** [Play isolated output](../../audio/turns/edgein-earlier-environment/teacher_05.mp3) · [Full listening mix (may contain input or edits)](../../audio/turns/edgein-earlier-environment/EdgeIn-environment-quiz-all-raw.mp3); native WAV SHA-256 `0d27f87a570b2b84a5408939c352fbeaed9813ab526ecc712ca0b34508faed17`; 8.0s native/recorded output; 21.545324472999937s compute.
- **Status:** native output. Exact saved waveform; written source script not recovered; input ASR shown.
- **Evidence:** [Source record](../../reports/input-output/historical/edgein-earlier-environment/student_05-asr.json) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 6

- **Input transcript:** Not retained.
- **Recovered source ASR (not original script):** Plastic can injure or kill marine animals when they swallow it or get tangled in it. It also breaks into tiny microplastics that are difficult to remove. We can reduce single-use plastics and recycle properly.
- **Input audio:** [Play input](../../audio/turns/edgein-earlier-environment/student_06.mp3); original WAV SHA-256 `c8c457834e383ab5c817cb728e0c693b9fb7d2a74e566e64d8b4aac2b2fdf28d`.
- **Model-emitted reply:** That is a fantastic answer, Miss. You have clearly explained both the harm to marine life and the simple steps we can take to stop it. Great job!
- **Independent output ASR:** That is a fantastic answer, Miss. You have clearly explained both the harm to marine life and the simple steps we can take to stop it. Great job!
- **Actual output:** [Play isolated output](../../audio/turns/edgein-earlier-environment/teacher_06.mp3) · [Full listening mix (may contain input or edits)](../../audio/turns/edgein-earlier-environment/EdgeIn-environment-quiz-all-raw.mp3); native WAV SHA-256 `efc35dc20f74559c676f88c39431bdd82aa2d49577be3d4c549350961b079c99`; 9.2s native/recorded output; 27.754477741999835s compute.
- **Status:** native output. Exact saved waveform; actual input independently transcribed; original written script not recovered. Feedback turn excluded from listening mix.
- **Evidence:** [Source record](../../reports/input-output/historical/edgein-earlier-environment/student_06-asr.json) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 7

- **Input transcript:** Not retained.
- **Recovered source ASR (not original script):** For our last question, please test my understanding of biodiversity and ways we can protect natural habitats.
- **Input audio:** [Play input](../../audio/turns/edgein-earlier-environment/student_07.mp3); original WAV SHA-256 `d4af490447e20509eafc2f84cfabe406f3e72ffe14162e54fb1d73c9d5995cea`.
- **Model-emitted reply:** Good morning! I am ready to ask you about biodiversity. What is the most important thing we can do to protect natural habitats?
- **Independent output ASR:** Good morning. I am ready to ask you about biodiversity. What is the most important thing we can do to protect natural habitats?
- **Actual output:** [Play isolated output](../../audio/turns/edgein-earlier-environment/teacher_07.mp3) · [Full listening mix (may contain input or edits)](../../audio/turns/edgein-earlier-environment/EdgeIn-environment-quiz-all-raw.mp3); native WAV SHA-256 `f1471f9b6ad705d418d12ed7b0c6337ed94bcb9c004cca04ac192c3cbac1f648`; 8.0s native/recorded output; 23.95756781199998s compute.
- **Status:** native output. Exact saved waveform; written source script not recovered; input ASR shown.
- **Evidence:** [Source record](../../reports/input-output/historical/edgein-earlier-environment/student_07-asr.json) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 8

- **Input transcript:** Not retained.
- **Recovered source ASR (not original script):** We should prevent habitat loss by protecting forests, wetlands and oceans and restoring damaged ecosystems. At home, I can save water, turn off unnecessary lights and use reusable bottles. Small daily changes together with bigger conservation efforts help protect wildlife. Thank you for the quiz.
- **Input audio:** [Play input](../../audio/turns/edgein-earlier-environment/student_08.mp3); original WAV SHA-256 `fc189018d2d16c48a88d778759b8fe2d75c20388f0f5c6d1d97153ac8f5e4f17`.
- **Model-emitted reply:** Not retained / not generated.
- **Independent output ASR:** Not available.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/turns/edgein-earlier-environment/EdgeIn-environment-quiz-all-raw.mp3).
- **Status:** closing synthetic student input only. Actual synthetic student closing audio, not sent through model. No native reply.
- **Evidence:** [Source record](../../reports/input-output/historical/edgein-earlier-environment/student_08-asr.json) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv).

