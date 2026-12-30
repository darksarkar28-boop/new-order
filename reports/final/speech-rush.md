# Speech-to-speech: exact historical test pairs by actual checkpoint

The complete historical set contains 164 recorded rows (including blocked attempts, inferred ASR, short probes, and mixed-call recoveries), grouped into model/test suites. These are copied from the [verified historical pairing CSV](../input-output/speech-pairings.csv), not newly inferred. Empty information is labeled as not retained. The original [full evidence report](../input-output/speech-input-output.md) includes extra notes, timing and source details. Each source input was audio where indicated; synthetic callers are not the tested model. Independent ASR is fallible and distinct from model-emitted text. Historical role mixes and adjusted listening copies are not raw native voices.

## Rush M1 Ryan CPU — rush-local-environment

### Turn 1

- **Input transcript:** Good morning! Let's start our environmental science quiz. Why is the natural environment important to people and other living things?
- **Recovered source ASR (not original script):** Good morning, let's start our environmental science quiz. Why is the natural environment important to people and other living things?
- **Input audio:** [Play input](../../audio/turns/rush-local-environment/teacher_01.mp3); original WAV SHA-256 `3debba502c8a82edc9fc4c4339513798a07862756b02d057b3f1a99b1045a20d`; 7.914666666666666s.
- **Model-emitted reply:** The natural environment provides essential resources like clean air, water, and food for all living things. Without it, human survival and the health of ecosystems would be severely compromised.
- **Independent output ASR:** The natural environment provides essential resources like clean air, water, and food for all living things without it. Human survival and the health of ecosystems would be severely compromised.
- **Actual output:** [Play isolated output](../../audio/turns/rush-local-environment/Ryan_reply_01.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Rush-M1-environment-quiz-120s.mp3); native WAV SHA-256 `ad2bccb8b468d199744a269e91ba978a47e7f0d8317532dc145dac55b30df6ee`; 14.24s native/recorded output; 56.17270018099998s compute.
- **Status:** native output. Talker-only compute; injected hidden bridge, prior separate encoder/thinker compute not included.
- **Evidence:** [Source record](../../evidence/rush-local-environment/voice_compare/Rush-quiz-report.json) · [Source WAV archive](../../evidence/rush-local-environment/audio-01.zip) · [Output WAV archive](../../evidence/rush-local-environment/audio-03.zip).

### Turn 2

- **Input transcript:** Now explain climate change. What human activity is mostly responsible for recent global warming, and what is one effect we can see?
- **Recovered source ASR (not original script):** Now explain climate change. What human activity is mostly responsible for recent global warming and what is one effect we can see?
- **Input audio:** [Play input](../../audio/turns/rush-local-environment/teacher_02.mp3); original WAV SHA-256 `b093ff9a599d693796f06762a4dddd533719dff03a0d60b2593d64b67372be3e`; 8.64s.
- **Model-emitted reply:** Human activities like burning fossil fuels and deforestation are the main drivers of global warming. One visible effect is rising sea levels that threaten coastal communities worldwide.
- **Independent output ASR:** Human activities like burning fossil fuels and deforestation are the main drivers of global warming. One visible effect is rising sea levels that threaten coastal communities worldwide.
- **Actual output:** [Play isolated output](../../audio/turns/rush-local-environment/Ryan_reply_02.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Rush-M1-environment-quiz-120s.mp3); native WAV SHA-256 `c2a073683cc2184dec1be63482c31d7eca924c7b38179a4b7cb5188a8beb4d3d`; 13.68s native/recorded output; 56.07674159599992s compute.
- **Status:** native output. Talker-only compute; injected hidden bridge, prior separate encoder/thinker compute not included.
- **Evidence:** [Source record](../../evidence/rush-local-environment/voice_compare/Rush-quiz-report.json) · [Source WAV archive](../../evidence/rush-local-environment/audio-01.zip) · [Output WAV archive](../../evidence/rush-local-environment/audio-02.zip).

### Turn 3

- **Input transcript:** What happens when plastic waste enters the ocean? Explain one harmful effect and one way to reduce that pollution.
- **Recovered source ASR (not original script):** What happens when plastic waste enters the ocean? Explain one harmful effect and one way to reduce that pollution.
- **Input audio:** [Play input](../../audio/turns/rush-local-environment/teacher_03.mp3); original WAV SHA-256 `af1bd25a5ee8dc58fb59bf34a782a8f20f05790f5d6cbc7b395472f06be398fb`; 7.125333333333334s.
- **Model-emitted reply:** Plastic waste breaks down into microplastics that harm marine life by clogging their digestive systems. We can reduce this pollution by using reusable bags and recycling plastic containers regularly.
- **Independent output ASR:** Plastic waste breaks down into microplastics that harm marine life by clogging their digestive systems. We can reduce this pollution by using reusable bags and recycling plastic containers regularly.
- **Actual output:** [Play isolated output](../../audio/turns/rush-local-environment/Ryan_reply_03.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Rush-M1-environment-quiz-120s.mp3); native WAV SHA-256 `0d6bf999e3d635e8a69ae9f14d7116eeb149b7cc62e02518daa2a57ab9985de2`; 14.56s native/recorded output; 62.764578841s compute.
- **Status:** native output. Talker-only compute; injected hidden bridge, prior separate encoder/thinker compute not included.
- **Evidence:** [Source record](../../evidence/rush-local-environment/voice_compare/Rush-quiz-report.json) · [Source WAV archive](../../evidence/rush-local-environment/audio-01.zip) · [Output WAV archive](../../evidence/rush-local-environment/audio-03.zip).

### Turn 4

- **Input transcript:** Why is biodiversity important for a healthy ecosystem? Give me one reason and one example of how we can protect it.
- **Recovered source ASR (not original script):** Why is biodiversity important for a healthy ecosystem? Give me one reason and one example of how we can protect it.
- **Input audio:** [Play input](../../audio/turns/rush-local-environment/teacher_04.mp3); original WAV SHA-256 `afd77e0a9da66202804102b4b49debaef077e96c3b9522d8095432fde05a359c`; 7.530666666666667s.
- **Model-emitted reply:** Biodiversity ensures ecosystem stability by providing essential services like pollination and water purification. We can protect it by creating protected areas and reducing habitat destruction through sustainable farming practices.
- **Independent output ASR:** Biodiversity ensures ecosystem stability by providing essential services like pollination and water purification. We can protect it by creating protected areas and reducing habitat destruction through sustainable farming practices.
- **Actual output:** [Play isolated output](../../audio/turns/rush-local-environment/Ryan_reply_04.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Rush-M1-environment-quiz-120s.mp3); native WAV SHA-256 `126334cf31d4f2875f53675d19a4efa10a1f8fa1a2b98b55825866a45eed745f`; 16.0s native/recorded output; 74.42013301399993s compute.
- **Status:** native output. Talker-only compute; injected hidden bridge, prior separate encoder/thinker compute not included.
- **Evidence:** [Source record](../../evidence/rush-local-environment/voice_compare/Rush-quiz-report.json) · [Source WAV archive](../../evidence/rush-local-environment/audio-01.zip) · [Output WAV archive](../../evidence/rush-local-environment/audio-02.zip).

### Turn 5

- **Input transcript:** Let's talk about conservation. What are two simple ways to save water and energy at home?
- **Recovered source ASR (not original script):** Let's talk about conservation. What are two simple ways to save water and energy at home?
- **Input audio:** [Play input](../../audio/turns/rush-local-environment/teacher_05.mp3); original WAV SHA-256 `0fe45f3ccb38a8f97028436f3daff5e3cbec54646dfa6d8f193601ad93b8dc6a`; 5.248s.
- **Model-emitted reply:** Turning off lights and unplugging electronics when not in use saves significant energy. Using a showerhead cover reduces water waste during daily household chores.
- **Independent output ASR:** Turning off lights and unplugging electronics when not in use, save significant energy. Using a shower head cover reduces water waste during daily household chores.
- **Actual output:** [Play isolated output](../../audio/turns/rush-local-environment/Ryan_reply_05.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Rush-M1-environment-quiz-120s.mp3); native WAV SHA-256 `64255b26d0b7c1612bb71f04a2e54005cd6768e6bbfca362594ca815bc199667`; 13.12s native/recorded output; 54.55701392799983s compute.
- **Status:** native output. Talker-only compute; injected hidden bridge, prior separate encoder/thinker compute not included.
- **Evidence:** [Source record](../../evidence/rush-local-environment/voice_compare/Rush-quiz-report.json) · [Source WAV archive](../../evidence/rush-local-environment/audio-01.zip) · [Output WAV archive](../../evidence/rush-local-environment/audio-03.zip).

### Turn 6

- **Input transcript:** Last question. What three practical changes are you going to make in your daily routine to protect the environment?
- **Recovered source ASR (not original script):** Last question, what three practical changes are you going to make in your daily routine to protect the environment?
- **Input audio:** [Play input](../../audio/turns/rush-local-environment/teacher_06.mp3); original WAV SHA-256 `01fc14b301d7fbee516df80c2ce393a65a820ff350918376fafe6c8f6a96f206`; 7.018666666666666s.
- **Model-emitted reply:** I will start by reducing plastic use by bringing my own reusable containers. Next, I will turn off unnecessary lights and air conditioning to lower energy consumption. Finally, I will recycle all paper and cardboard waste immediately after using it.
- **Independent output ASR:** I will start by reducing plastic use by bringing my own reusable containers. Next, I will turn off unnecessary lights and air conditioning to lower energy consumption. Finally, I will recycle all paper and cardboard waste immediately after using it.
- **Actual output:** [Play isolated output](../../audio/turns/rush-local-environment/Ryan_reply_06.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Rush-M1-environment-quiz-120s.mp3); native WAV SHA-256 `68a1fa95c725e8c61dbe5408a5c12f81f6d3b4083495417729c40245cd596e03`; 19.04s native/recorded output; 83.29972793200022s compute.
- **Status:** native output. Talker-only compute; injected hidden bridge, prior separate encoder/thinker compute not included.
- **Evidence:** [Source record](../../evidence/rush-local-environment/voice_compare/Rush-quiz-report.json) · [Source WAV archive](../../evidence/rush-local-environment/audio-01.zip) · [Output WAV archive](../../evidence/rush-local-environment/audio-02.zip).


## Rush M1 Ryan GPU — rush-kaggle-heart

### Turn 1

- **Input transcript:** Good morning! Let's start our environmental science quiz. Why is the natural environment important to people and other living things?
- **Input audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/teacher_01.mp3); original WAV SHA-256 `3debba502c8a82edc9fc4c4339513798a07862756b02d057b3f1a99b1045a20d`; 7.914666666666666s.
- **Model-emitted reply:** The natural environment provides essential resources like clean air, water, and food for all living things. Without it, human survival and ecosystem balance would be impossible to maintain.
- **Independent output ASR:** The natural environment provides essential resources like clean air, water, and food for all living things. Without it, human survival and ecosystem balance would be impossible to maintain.
- **Actual output:** [Play isolated output](../../audio/turns/rush-kaggle-heart/Ryan_reply_01.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Rush_Kaggle_Ryan_Heart_120s.mp3); native WAV SHA-256 `1e2c2cac5610a90841ab9be80e9fbe81bdb3376ec98022e21441c70e8ce33911`; 15.44s native/recorded output; 31.685674795999148s compute.
- **Status:** native output. Talker-only compute; native hidden bridge injected, not official v1.9.
- **Evidence:** [Source record](../../evidence/rush-kaggle-heart/comparison.json) · [Source WAV archive](../../evidence/matched-heart-and-mandarin/audio-01.zip) · [Output WAV archive](../../evidence/rush-kaggle-heart/audio-02.zip).

### Turn 2

- **Input transcript:** Now explain climate change. What human activity is mostly responsible for recent global warming, and what is one effect we can see?
- **Input audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/teacher_02.mp3); original WAV SHA-256 `b093ff9a599d693796f06762a4dddd533719dff03a0d60b2593d64b67372be3e`; 8.64s.
- **Model-emitted reply:** Human activities like burning fossil fuels release greenhouse gases that trap heat in our atmosphere. One visible effect is the rising global average temperature, which melts ice caps and raises sea levels.
- **Independent output ASR:** Human activities like burning fossil fuels release greenhouse gases that trap heat in our atmosphere. One visible effect is the rising global average temperature, which melts ice caps and raises sea levels.
- **Actual output:** [Play isolated output](../../audio/turns/rush-kaggle-heart/Ryan_reply_02.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Rush_Kaggle_Ryan_Heart_120s.mp3); native WAV SHA-256 `d2cd8383bead4b73a72b0039b902f86b34d9c4b92529d970f289d5e59d8a9789`; 15.44s native/recorded output; 30.472339259000364s compute.
- **Status:** native output. Talker-only compute; native hidden bridge injected, not official v1.9.
- **Evidence:** [Source record](../../evidence/rush-kaggle-heart/comparison.json) · [Source WAV archive](../../evidence/matched-heart-and-mandarin/audio-01.zip) · [Output WAV archive](../../evidence/rush-kaggle-heart/audio-03.zip).

### Turn 3

- **Input transcript:** What happens when plastic waste enters the ocean? Explain one harmful effect and one way to reduce that pollution.
- **Input audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/teacher_03.mp3); original WAV SHA-256 `af1bd25a5ee8dc58fb59bf34a782a8f20f05790f5d6cbc7b395472f06be398fb`; 7.125333333333334s.
- **Model-emitted reply:** Plastic waste breaks down into microplastics that harm marine life by clogging their digestive systems. We can reduce this pollution by using reusable bags and recycling containers to minimize new plastic production.
- **Independent output ASR:** Plastic waste breaks down into microplastics that harm marine life by clogging their digestive systems. We can reduce this pollution by using reusable bags and recycling containers to minimize new plastic production.
- **Actual output:** [Play isolated output](../../audio/turns/rush-kaggle-heart/Ryan_reply_03.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Rush_Kaggle_Ryan_Heart_120s.mp3); native WAV SHA-256 `990e1c5dfbdb8e9ce6c2a3a4fd237068fb1d91a8492a9cc3d4ef34f8b6b93215`; 15.36s native/recorded output; 30.762726594000014s compute.
- **Status:** native output. Talker-only compute; native hidden bridge injected, not official v1.9.
- **Evidence:** [Source record](../../evidence/rush-kaggle-heart/comparison.json) · [Source WAV archive](../../evidence/matched-heart-and-mandarin/audio-01.zip) · [Output WAV archive](../../evidence/rush-kaggle-heart/audio-01.zip).

### Turn 4

- **Input transcript:** Why is biodiversity important for a healthy ecosystem? Give me one reason and one example of how we can protect it.
- **Input audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/teacher_04.mp3); original WAV SHA-256 `afd77e0a9da66202804102b4b49debaef077e96c3b9522d8095432fde05a359c`; 7.530666666666667s.
- **Model-emitted reply:** Biodiversity ensures ecosystem stability by providing essential services like pollination and water purification. We can protect it by creating protected areas and reducing habitat destruction through sustainable land use practices.
- **Independent output ASR:** Biodiversity ensures ecosystem stability by providing essential services like pollination and water purification. We can protect it by creating protected areas and reducing habitat destruction through sustainable land use practices.
- **Actual output:** [Play isolated output](../../audio/turns/rush-kaggle-heart/Ryan_reply_04.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Rush_Kaggle_Ryan_Heart_120s.mp3); native WAV SHA-256 `c9b223dfbe7422a73285dd7909e91517f6126ec55a1d81b9bb8ec9f33a0923a3`; 16.88s native/recorded output; 33.64651505599977s compute.
- **Status:** native output. Talker-only compute; native hidden bridge injected, not official v1.9.
- **Evidence:** [Source record](../../evidence/rush-kaggle-heart/comparison.json) · [Source WAV archive](../../evidence/matched-heart-and-mandarin/audio-01.zip) · [Output WAV archive](../../evidence/rush-kaggle-heart/audio-01.zip).

### Turn 5

- **Input transcript:** Let's talk about conservation. What are two simple ways to save water and energy at home?
- **Input audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/teacher_05.mp3); original WAV SHA-256 `0fe45f3ccb38a8f97028436f3daff5e3cbec54646dfa6d8f193601ad93b8dc6a`; 5.248s.
- **Model-emitted reply:** Turning off lights and unplugging electronics when not in use saves significant energy. Using a showerhead cover reduces water waste during daily household chores.
- **Independent output ASR:** Synodnoff lights and unplugging electronics when not in use save significant energy. Using a shower head cover reduces water waste during daily household chores.
- **Actual output:** [Play isolated output](../../audio/turns/rush-kaggle-heart/Ryan_reply_05.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Rush_Kaggle_Ryan_Heart_120s.mp3); native WAV SHA-256 `0956ec1a2aaaadb4782ed3e188af634ad22a8c0f4f5a9aba9fe06ff36e558544`; 12.64s native/recorded output; 24.92467423599919s compute.
- **Status:** native output. Talker-only compute; native hidden bridge injected, not official v1.9.
- **Evidence:** [Source record](../../evidence/rush-kaggle-heart/comparison.json) · [Source WAV archive](../../evidence/matched-heart-and-mandarin/audio-02.zip) · [Output WAV archive](../../evidence/rush-kaggle-heart/audio-01.zip).

### Turn 6

- **Input transcript:** Last question. What three practical changes are you going to make in your daily routine to protect the environment?
- **Input audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/teacher_06.mp3); original WAV SHA-256 `01fc14b301d7fbee516df80c2ce393a65a820ff350918376fafe6c8f6a96f206`; 7.018666666666666s.
- **Model-emitted reply:** I will start by reducing plastic use by bringing my own reusable containers. Next, I will turn off unnecessary lights and air conditioning to lower energy consumption. Finally, I will recycle all paper and cardboard waste immediately after using it.
- **Independent output ASR:** I will start by reducing plastic use by bringing my own reusable containers. Next, I will turn off unnecessary lights and air conditioning to lower energy consumption. Finally, I will recycle all paper and cardboard waste immediately after using it.
- **Actual output:** [Play isolated output](../../audio/turns/rush-kaggle-heart/Ryan_reply_06.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Rush_Kaggle_Ryan_Heart_120s.mp3); native WAV SHA-256 `2b78b544cfbd4704d55dc566902874f8e25430524d4cb0085acc48973c79c0be`; 19.76s native/recorded output; 39.45046434800042s compute.
- **Status:** native output. Talker-only compute; native hidden bridge injected, not official v1.9.
- **Evidence:** [Source record](../../evidence/rush-kaggle-heart/comparison.json) · [Source WAV archive](../../evidence/matched-heart-and-mandarin/audio-02.zip) · [Output WAV archive](../../evidence/rush-kaggle-heart/audio-02.zip).


## Rush M1 Vivian CPU — rush-original-phone

### Turn 1

- **Input transcript:** Hey, it's Daniel. I just got home from a long day at work. I'm trying to build a better evening routine, but I'm honestly pretty tired. Can we talk for a minute?
- **Input audio:** [Play input](../../audio/turns/rush-original-phone/caller_01.mp3); original WAV SHA-256 `e74c4441a5f967a5298445f9e9766a0947a8f3228b36aca1df03edf3d1b1b1b8`.
- **Model-emitted reply:** Hello Daniel, I'm glad you could chat. How can I help you create a better evening routine?
- **Independent output ASR:** Hello, Daniel. I'm glad you could chat. How can I help you create a better evening routine?
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/turns/rush-older/Rush-M1-English-phone-conversation.mp3); 6.16s native/recorded output.
- **Status:** native output. Exact old caller clip and recorded native text/independent ASR; no isolated original reply WAV in recovered archive. Listen to whole original mixed call.
- **Evidence:** [Source record](../../reports/input-output/historical/Rush-2B-EdgeIn-comparison-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 2

- **Input transcript:** I usually get home around seven, and I hardly have the energy to cook. Can you suggest something simple for dinner that takes about fifteen minutes?
- **Input audio:** [Play input](../../audio/turns/rush-original-phone/caller_02.mp3); original WAV SHA-256 `8c7c9238c1f59f23f260a4855774106c627943104081d6aad1170e38d281ec58`.
- **Model-emitted reply:** That's a great idea! Try making your favorite smoothie or oatmeal for quick energy. Let me know if you need any recipe tips.
- **Independent output ASR:** That's a great idea. Try making your favorite smoothie or oatmeal for quick energy. Let me know if you need any recipe tips.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/turns/rush-older/Rush-M1-English-phone-conversation.mp3); 8.56s native/recorded output.
- **Status:** native output. Exact old caller clip and recorded native text/independent ASR; no isolated original reply WAV in recovered archive. Listen to whole original mixed call.
- **Evidence:** [Source record](../../reports/input-output/historical/Rush-2B-EdgeIn-comparison-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 3

- **Input transcript:** That sounds good. I have eggs, spinach, and bread in the fridge, but no cheese. What could I make with just those ingredients?
- **Input audio:** [Play input](../../audio/turns/rush-original-phone/caller_03.mp3); original WAV SHA-256 `ba7b48d5640ce2f1a9f18d07c46cf5d84e1dd134004cf10e4a52ab9fb1a580e5`.
- **Model-emitted reply:** You can make a delicious and filling breakfast with your eggs, spinach, and bread. Just add some cheese if you want to enjoy it!
- **Independent output ASR:** You can make delicious and filling breakfast with your eggs, spinach and bread. Just add some cheese if you want to enjoy it.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/turns/rush-older/Rush-M1-English-phone-conversation.mp3); 7.92s native/recorded output.
- **Status:** native output. Exact old caller clip and recorded native text/independent ASR; no isolated original reply WAV in recovered archive. Listen to whole original mixed call.
- **Evidence:** [Source record](../../reports/input-output/historical/Rush-2B-EdgeIn-comparison-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 4

- **Input transcript:** Okay, after dinner I'd really like to stop scrolling on my phone. What's one realistic thing I can do tonight without making it feel like another chore?
- **Input audio:** [Play input](../../audio/turns/rush-original-phone/caller_04.mp3); original WAV SHA-256 `c6e4ecb3c1715e38cd4dcc4b2ddef2826ef15de5d600b403934463b00613cf3a`.
- **Model-emitted reply:** Try reading a book or listening to calming music. It's a great way to unwind without feeling like you've eaten something heavy!
- **Independent output ASR:** Try reading a book or listening to calming music. It's a great way to unwind without feeling like you've eaten something heavy.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/turns/rush-older/Rush-M1-English-phone-conversation.mp3); 8.88s native/recorded output.
- **Status:** native output. Exact old caller clip and recorded native text/independent ASR; no isolated original reply WAV in recovered archive. Listen to whole original mixed call.
- **Evidence:** [Source record](../../reports/input-output/historical/Rush-2B-EdgeIn-comparison-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 5

- **Input transcript:** Tomorrow I've got to be up at six thirty. Can you help me keep tonight's plan simple, and remind me what time I said I need to wake up?
- **Input audio:** [Play input](../../audio/turns/rush-original-phone/caller_05.mp3); original WAV SHA-256 `b376980ddd806ae2ace017307829f9e87cf5aa57ae3d0fb7c0075882161c6a3b`.
- **Model-emitted reply:** I'll help you plan a simple morning routine. Just remember to wake up at 6:30 AM tomorrow!
- **Independent output ASR:** I'll help you plan a simple morning routine. Just remember to wake up at 6.30 a.m. tomorrow.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/turns/rush-older/Rush-M1-English-phone-conversation.mp3); 7.20s native/recorded output.
- **Status:** native output. Exact old caller clip and recorded native text/independent ASR; no isolated original reply WAV in recovered archive. Listen to whole original mixed call.
- **Evidence:** [Source record](../../reports/input-output/historical/Rush-2B-EdgeIn-comparison-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 6

- **Input transcript:** Thanks, that's helpful. Could you summarize the plan in a couple of sentences? I'll get started now. Have a good night.
- **Input audio:** [Play input](../../audio/turns/rush-original-phone/caller_06.mp3); original WAV SHA-256 `67f0a797154e0b93832677d56b1beac798096000d055524939e01bdd3b668e0a`.
- **Model-emitted reply:** You're very welcome, Daniel! Here's a quick summary: wake up at 6:30 AM, eat your eggs and spinach for dinner, and relax with music or reading before bed. Have a wonderful night! Goodnight!
- **Independent output ASR:** You are very welcome Daniel, here's a quick summary, wake up at 6.30am, eat your eggs and spinach for dinner and relax with music or reading before bed. Have a wonderful night, good night!
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/turns/rush-older/Rush-M1-English-phone-conversation.mp3); 13.12s native/recorded output.
- **Status:** native output. Exact old caller clip and recorded native text/independent ASR; no isolated original reply WAV in recovered archive. Listen to whole original mixed call.
- **Evidence:** [Source record](../../reports/input-output/historical/Rush-2B-EdgeIn-comparison-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv).


## Rush M1 Vivian — rush-voice-comparison

### Turn 1

- **Input transcript:** Hey, it's Daniel. I just got home from a long day at work. I'm trying to build a better evening routine, but I'm honestly pretty tired. Can we talk for a minute?
- **Input audio:** [Play input](../../audio/turns/rush-voice-comparison/caller_01.mp3); original WAV SHA-256 `e74c4441a5f967a5298445f9e9766a0947a8f3228b36aca1df03edf3d1b1b1b8`; 11.384666666666666s.
- **Model-emitted reply:** Hello Daniel, I'm glad you could chat. How can I help you create a better evening routine?
- **Independent output ASR:** Hello, Daniel. I'm glad you could chat. How can I help you create a better evening routine?
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/turns/rush-older/Rush-Vivian-native-voice.mp3); 6.16s native/recorded output; 21.06235487699996s compute.
- **Status:** native bridge reply, combined output clip. Independent ASR 0/18 words. No human naturalness score. Combined speaker clip includes both turns.
- **Evidence:** [Source record](../../reports/input-output/historical/rush-voice-comparison/rush_work__verification.json) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 2

- **Input transcript:** I usually get home around seven, and I hardly have the energy to cook. Can you suggest something simple for dinner that takes about fifteen minutes?
- **Input audio:** [Play input](../../audio/turns/rush-voice-comparison/caller_02.mp3); original WAV SHA-256 `8c7c9238c1f59f23f260a4855774106c627943104081d6aad1170e38d281ec58`; 9.967333333333332s.
- **Model-emitted reply:** That's a great idea! Try making your favorite smoothie or oatmeal for quick energy. Let me know if you need any recipe tips.
- **Independent output ASR:** That's a great idea. Try making your favorite smoothie or oatmeal for quick energy. Let me know if you need any recipe tips.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/turns/rush-older/Rush-Vivian-native-voice.mp3); 8.56s native/recorded output; 28.03398157599986s compute.
- **Status:** native bridge reply, combined output clip. Independent ASR 0/24 words. No human naturalness score. Combined speaker clip includes both turns.
- **Evidence:** [Source record](../../reports/input-output/historical/rush-voice-comparison/rush_work__verification.json) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv).


## Rush M1 Serena — rush-voice-comparison

### Turn 1

- **Input transcript:** Hey, it's Daniel. I just got home from a long day at work. I'm trying to build a better evening routine, but I'm honestly pretty tired. Can we talk for a minute?
- **Input audio:** [Play input](../../audio/turns/rush-voice-comparison/caller_01.mp3); original WAV SHA-256 `e74c4441a5f967a5298445f9e9766a0947a8f3228b36aca1df03edf3d1b1b1b8`; 11.384666666666666s.
- **Model-emitted reply:** Hello Daniel, I'm glad you could chat. How can I help you create a better evening routine?
- **Independent output ASR:** Hello, Daniel. I'm glad you could chat. How can I help you create a better evening routine?
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/turns/rush-older/Rush-Serena-native-voice.mp3); 6.48s native/recorded output; 20.41179502399973s compute.
- **Status:** native bridge reply, combined output clip. Independent ASR 0/18 words. No human naturalness score. Combined speaker clip includes both turns.
- **Evidence:** [Source record](../../reports/input-output/historical/rush-voice-comparison/rush_work__verification.json) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 2

- **Input transcript:** I usually get home around seven, and I hardly have the energy to cook. Can you suggest something simple for dinner that takes about fifteen minutes?
- **Input audio:** [Play input](../../audio/turns/rush-voice-comparison/caller_02.mp3); original WAV SHA-256 `8c7c9238c1f59f23f260a4855774106c627943104081d6aad1170e38d281ec58`; 9.967333333333332s.
- **Model-emitted reply:** That's a great idea! Try making your favorite smoothie or oatmeal for quick energy. Let me know if you need any recipe tips.
- **Independent output ASR:** That's a great idea. Try making your favorite smoothie or oatmeal for quick energy. Let me know if you need any recipe tips.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/turns/rush-older/Rush-Serena-native-voice.mp3); 8.96s native/recorded output; 28.661776929000098s compute.
- **Status:** native bridge reply, combined output clip. Independent ASR 0/24 words. No human naturalness score. Combined speaker clip includes both turns.
- **Evidence:** [Source record](../../reports/input-output/historical/rush-voice-comparison/rush_work__verification.json) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv).


## Rush M1 Aiden — rush-voice-comparison

### Turn 1

- **Input transcript:** Hey, it's Daniel. I just got home from a long day at work. I'm trying to build a better evening routine, but I'm honestly pretty tired. Can we talk for a minute?
- **Input audio:** [Play input](../../audio/turns/rush-voice-comparison/caller_01.mp3); original WAV SHA-256 `e74c4441a5f967a5298445f9e9766a0947a8f3228b36aca1df03edf3d1b1b1b8`; 11.384666666666666s.
- **Model-emitted reply:** Hello Daniel, I'm glad you could chat. How can I help you create a better evening routine?
- **Independent output ASR:** Hello, Daniel. I'm glad you could chat. How can I help you create a better evening or team?
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/turns/rush-older/Rush-Aiden-native-voice.mp3); 5.04s native/recorded output; 16.821652316999916s compute.
- **Status:** native bridge reply, combined output clip. Independent ASR 2/18 words. No human naturalness score. Combined speaker clip includes both turns.
- **Evidence:** [Source record](../../reports/input-output/historical/rush-voice-comparison/rush_work__verification.json) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 2

- **Input transcript:** I usually get home around seven, and I hardly have the energy to cook. Can you suggest something simple for dinner that takes about fifteen minutes?
- **Input audio:** [Play input](../../audio/turns/rush-voice-comparison/caller_02.mp3); original WAV SHA-256 `8c7c9238c1f59f23f260a4855774106c627943104081d6aad1170e38d281ec58`; 9.967333333333332s.
- **Model-emitted reply:** That's a great idea! Try making your favorite smoothie or oatmeal for quick energy. Let me know if you need any recipe tips.
- **Independent output ASR:** That's a great idea. Try making your favorite smoothie or oatmeal for quick energy. Let me know if you need any recipe tips.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/turns/rush-older/Rush-Aiden-native-voice.mp3); 7.44s native/recorded output; 24.26354493200006s compute.
- **Status:** native bridge reply, combined output clip. Independent ASR 0/24 words. No human naturalness score. Combined speaker clip includes both turns.
- **Evidence:** [Source record](../../reports/input-output/historical/rush-voice-comparison/rush_work__verification.json) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv).


## Rush M1 Ryan — rush-voice-comparison

### Turn 1

- **Input transcript:** Hey, it's Daniel. I just got home from a long day at work. I'm trying to build a better evening routine, but I'm honestly pretty tired. Can we talk for a minute?
- **Input audio:** [Play input](../../audio/turns/rush-voice-comparison/caller_01.mp3); original WAV SHA-256 `e74c4441a5f967a5298445f9e9766a0947a8f3228b36aca1df03edf3d1b1b1b8`; 11.384666666666666s.
- **Model-emitted reply:** Hello Daniel, I'm glad you could chat. How can I help you create a better evening routine?
- **Independent output ASR:** Hello, Daniel. I'm glad you could chat. How can I help you create a better evening routine?
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/turns/rush-older/Rush-Ryan-native-voice.mp3); 6.48s native/recorded output; 20.744246378000298s compute.
- **Status:** native bridge reply, combined output clip. Independent ASR 0/18 words. No human naturalness score. Combined speaker clip includes both turns.
- **Evidence:** [Source record](../../reports/input-output/historical/rush-voice-comparison/rush_work__verification.json) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 2

- **Input transcript:** I usually get home around seven, and I hardly have the energy to cook. Can you suggest something simple for dinner that takes about fifteen minutes?
- **Input audio:** [Play input](../../audio/turns/rush-voice-comparison/caller_02.mp3); original WAV SHA-256 `8c7c9238c1f59f23f260a4855774106c627943104081d6aad1170e38d281ec58`; 9.967333333333332s.
- **Model-emitted reply:** That's a great idea! Try making your favorite smoothie or oatmeal for quick energy. Let me know if you need any recipe tips.
- **Independent output ASR:** That's a great idea, try making your favorite smoothie or oatmeal for quick energy. Let me know if you need any recipe tips.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/turns/rush-older/Rush-Ryan-native-voice.mp3); 7.68s native/recorded output; 28.09677601500016s compute.
- **Status:** native bridge reply, combined output clip. Independent ASR 0/24 words. No human naturalness score. Combined speaker clip includes both turns.
- **Evidence:** [Source record](../../reports/input-output/historical/rush-voice-comparison/rush_work__verification.json) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv).

