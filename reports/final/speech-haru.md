# Speech-to-speech: exact historical test pairs by actual checkpoint

The complete historical set contains 164 recorded rows (including blocked attempts, inferred ASR, short probes, and mixed-call recoveries), grouped into model/test suites. These are copied from the [verified historical pairing CSV](../input-output/speech-pairings.csv), not newly inferred. Empty information is labeled as not retained. The original [full evidence report](../input-output/speech-input-output.md) includes extra notes, timing and source details. Each source input was audio where indicated; synthetic callers are not the tested model. Independent ASR is fallible and distinct from model-emitted text. Historical role mixes and adjusted listening copies are not raw native voices.

## Haru-4B BF16 partial — haru-heart-partial

### Turn 1

- **Input transcript:** Good morning! Let's start our environmental science quiz. Why is the natural environment important to people and other living things?
- **Input audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/teacher_01.mp3); original WAV SHA-256 `3debba502c8a82edc9fc4c4339513798a07862756b02d057b3f1a99b1045a20d`; 7.914666666666666s.
- **Model-emitted reply:** Good morning, teacher.  The natural environment is important because it provides us with resources that we need to survive and thrive.
- **Independent output ASR:** Not available.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/speech/Haru_Kaggle_Heart_120s_partial.mp3); 17.46648556199989s compute.
- **Status:** native_audio_pending_asr. Model window 20.00s incl silence; audible fraction 0.252; per-turn standalone output missing here. Printed text only, not evidence of intelligible speech.
- **Evidence:** [Source record](../../reports/Haru_Kaggle_Heart_metrics.json) · [Source WAV archive](../../evidence/matched-heart-and-mandarin/audio-01.zip).

### Turn 2

- **Input transcript:** Now explain climate change. What human activity is mostly responsible for recent global warming, and what is one effect we can see?
- **Input audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/teacher_02.mp3); original WAV SHA-256 `b093ff9a599d693796f06762a4dddd533719dff03a0d60b2593d64b67372be3e`; 8.64s.
- **Model-emitted reply:** Human activities like burning fossil fuels,  deforestation, and industrialized farming practices.
- **Independent output ASR:** Not available.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/speech/Haru_Kaggle_Heart_120s_partial.mp3); 18.14680429300006s compute.
- **Status:** native_audio_pending_asr. Model window 20.67s incl silence; audible fraction 0.213; per-turn standalone output missing here. Printed text only, not evidence of intelligible speech.
- **Evidence:** [Source record](../../reports/Haru_Kaggle_Heart_metrics.json) · [Source WAV archive](../../evidence/matched-heart-and-mandarin/audio-01.zip).

### Turn 3

- **Input transcript:** What happens when plastic waste enters the ocean? Explain one harmful effect and one way to reduce that pollution.
- **Input audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/teacher_03.mp3); original WAV SHA-256 `af1bd25a5ee8dc58fb59bf34a782a8f20f05790f5d6cbc7b395472f06be398fb`; 7.125333333333334s.
- **Model-emitted reply:** Not retained / not generated.
- **Independent output ASR:** Not available.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/speech/Haru_Kaggle_Heart_120s_partial.mp3); 16.77178465199995s compute.
- **Status:** native_audio_pending_asr. Model window 19.20s incl silence; audible fraction 0.138; per-turn standalone output missing here. Printed text only, not evidence of intelligible speech.
- **Evidence:** [Source record](../../reports/Haru_Kaggle_Heart_metrics.json) · [Source WAV archive](../../evidence/matched-heart-and-mandarin/audio-01.zip).

### Turn 4

- **Input transcript:** Why is biodiversity important for a healthy ecosystem? Give me one reason and one example of how we can protect it.
- **Input audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/teacher_04.mp3); original WAV SHA-256 `afd77e0a9da66202804102b4b49debaef077e96c3b9522d8095432fde05a359c`; 7.530666666666667s.
- **Model-emitted reply:** Not retained / not generated.
- **Independent output ASR:** Not available.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/speech/Haru_Kaggle_Heart_120s_partial.mp3); 16.85385374800012s compute.
- **Status:** silent_or_unusable. Model window 19.60s incl silence; audible fraction 0.003; per-turn standalone output missing here. Printed text only, not evidence of intelligible speech.
- **Evidence:** [Source record](../../reports/Haru_Kaggle_Heart_metrics.json) · [Source WAV archive](../../evidence/matched-heart-and-mandarin/audio-01.zip).

### Turn 5

- **Input transcript:** Let's talk about conservation. What are two simple ways to save water and energy at home?
- **Input audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/teacher_05.mp3); original WAV SHA-256 `0fe45f3ccb38a8f97028436f3daff5e3cbec54646dfa6d8f193601ad93b8dc6a`; 5.248s.
- **Model-emitted reply:** Not retained / not generated.
- **Independent output ASR:** Not available.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/speech/Haru_Kaggle_Heart_120s_partial.mp3); 15.104247172000214s compute.
- **Status:** native_audio_pending_asr. Model window 17.33s incl silence; audible fraction 0.013; per-turn standalone output missing here. Printed text only, not evidence of intelligible speech.
- **Evidence:** [Source record](../../reports/Haru_Kaggle_Heart_metrics.json) · [Source WAV archive](../../evidence/matched-heart-and-mandarin/audio-02.zip).

### Turn 6

- **Input transcript:** Last question. What three practical changes are you going to make in your daily routine to protect the environment?
- **Input audio:** [Play input](../../audio/turns/matched-heart-and-mandarin/teacher_06.mp3); original WAV SHA-256 `01fc14b301d7fbee516df80c2ce393a65a820ff350918376fafe6c8f6a96f206`; 7.018666666666666s.
- **Model-emitted reply:** I'm going to use less energy when making smoothies and oatmeal and try to reduce food waste.
- **Independent output ASR:** Not available.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/speech/Haru_Kaggle_Heart_120s_partial.mp3); 16.631770208000034s compute.
- **Status:** native_audio_pending_asr. Model window 19.07s incl silence; audible fraction 0.259; per-turn standalone output missing here. Printed text only, not evidence of intelligible speech.
- **Evidence:** [Source record](../../reports/Haru_Kaggle_Heart_metrics.json) · [Source WAV archive](../../evidence/matched-heart-and-mandarin/audio-02.zip).


## Haru-4B BF16 repaired — haru-bookshop-25

### Turn 1

- **Input transcript:** Hi, I found your bookshop online. Do you have a minute to help me find a new book?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_01_caller.mp3); original WAV SHA-256 `94558ae67e58b2230e53cbe1ba37d711b5210374403c80e5c1bb8a6b2989a0ac`; 4.413333333333333s.
- **Model-emitted reply:** Sure, let me help you.  What are you looking for today?
- **Independent output ASR:** Sure, let me help you. What are you looking for today?
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_01_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `04adf5e28777c501fb77be5ae4ca95a06a0da7bc02510841768f9b1f62ace676`; 2.933333333333333s native/recorded output; 7.811175601999821s compute.
- **Status:** native output. Original first-20 fixture script text. Independent output ASR WER 0.0000; caller saved float WAV hash differs from runtime input file hash.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-05.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-08.zip).

### Turn 2

- **Input transcript:** I like light mysteries, but nothing too frightening. What kind of story should I look for?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_02_caller.mp3); original WAV SHA-256 `9ea569f6539e584c858a41f784a3dd8bb3f6a2ac606ac9faca8422c2cababcb6`; 4.949333333333334s.
- **Model-emitted reply:** Do you like books about animals, historical stories, or maybe something funny?
- **Independent output ASR:** Do you like books about animals, historical stories, or maybe something funny?
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_02_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `f0b12ed2ca3cae5cfa3d735b949871597bb8c0a89c51baf156f1eaf1683ab15c`; 4.133333333333334s native/recorded output; 9.253568465999706s compute.
- **Status:** native output. Original first-20 fixture script text. Independent output ASR WER 0.0000; caller saved float WAV hash differs from runtime input file hash.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-03.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-02.zip).

### Turn 3

- **Input transcript:** Would a short novel be a good place to start?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_03_caller.mp3); original WAV SHA-256 `14991b43dbcd97db8d3c010e43b0786c65e430f71c5b6d8e1105ffdf66406c02`; 2.368s.
- **Model-emitted reply:** That's a great choice.  Short novels are quick reads, perfect for beginners.
- **Independent output ASR:** That's a great choice. Short thommels are quick reads, perfect for beginners.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_03_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `6d628c4841069caf849f498a68e0fc174f685af7377bffc3d780ab3dff7b1a99`; 4.533333333333333s native/recorded output; 7.4176388300002145s compute.
- **Status:** native output. Original first-20 fixture script text. Independent output ASR WER 0.0769; caller saved float WAV hash differs from runtime input file hash.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-08.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-07.zip).

### Turn 4

- **Input transcript:** I usually read on the train, so I need something easy to carry.
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_04_caller.mp3); original WAV SHA-256 `d69115df3fdc8657dc5d61ec9c2a331bae29552707bbd077a9f1f08a5c85c0fb`; 3.584s.
- **Model-emitted reply:** Then a paperback book is perfect.  You can pick it up anywhere.
- **Independent output ASR:** Then a paper pack book is perfect. You can pick it up anywhere.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_04_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `40d1a0f9e4236c86d6209df264ec27a7a6d384b9e1631601495b0d36d81cd4e0`; 3.466666666666667s native/recorded output; 7.552184424000188s compute.
- **Status:** native output. Original first-20 fixture script text. Independent output ASR WER 0.1667; caller saved float WAV hash differs from runtime input file hash.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-01.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-01.zip).

### Turn 5

- **Input transcript:** Could you tell me how to choose a book from the first page?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_05_caller.mp3); original WAV SHA-256 `54266e4e07d1ef6c294fb5c92adbdbb1a1b7f1eecb4a4d168a45fa1a86b5f748`; 2.8373333333333335s.
- **Model-emitted reply:** Sure, first you should feel drawn to the description and cover.  If it looks interesting,  that's a good sign.
- **Independent output ASR:** Shores, first you should feel drawn to the description and cover. If it looks interesting, that's a good sign.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_05_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `ba0c57cf25c6109a9138c13951f3ca17aaac940e5e18e741c6c454b2b78697ba`; 6.8s native/recorded output; 9.64730408000014s compute.
- **Status:** native output. Original first-20 fixture script text. Independent output ASR WER 0.0500; caller saved float WAV hash differs from runtime input file hash.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-06.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-03.zip).

### Turn 6

- **Input transcript:** How about a book I could share with my sister?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_06_caller.mp3); original WAV SHA-256 `1826fb82c79ea0cd6fbd466c417959a67d3f5dfe10ea168b6630353a9366187f`; 2.176s.
- **Model-emitted reply:** That's a smart suggestion.  Stories with shared characters are always fun.
- **Independent output ASR:** That's a smart suggestion. Stories with shared characters are always fun.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_06_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `1b58d7806280b921b4b9f824667bcc0bce4f2a4a64ff2152e3f43b7f5a491e68`; 4.666666666666667s native/recorded output; 7.442384740999842s compute.
- **Status:** native output. Original first-20 fixture script text. Independent output ASR WER 0.0000; caller saved float WAV hash differs from runtime input file hash.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-08.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-01.zip).

### Turn 7

- **Input transcript:** She likes funny characters and a happy ending.
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_07_caller.mp3); original WAV SHA-256 `dec9f1c31eced5dec87c317af117b5ce168a90aff4c4e2df38ec7b44a063913d`; 2.5813333333333333s.
- **Model-emitted reply:** Perfect, then look for a book with a happy ending.
- **Independent output ASR:** Perfect. Then look for a book with a happy ending.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_07_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `10f48ff3db651261259cc51ce4821edb21f4fc11f1ee0ae6ab269affbf77cbad`; 2.6666666666666665s native/recorded output; 6.004449895999642s compute.
- **Status:** native output. Original first-20 fixture script text. Independent output ASR WER 0.0000; caller saved float WAV hash differs from runtime input file hash.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-01.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-02.zip).

### Turn 8

- **Input transcript:** What should we talk about after reading it?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_08_caller.mp3); original WAV SHA-256 `173b4b402ea93cb9579ca77efe53de9243cc5bde047fa59b13804e5fd227a26a`; 2.048s.
- **Model-emitted reply:** That's great for sharing your thoughts.  It helps you reflect.
- **Independent output ASR:** That's great for sharing your thoughts. It helps you reflect.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_08_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `349c350373e1d5475e028ab83d442760290b5861eed3a988f39d18c0b680d170`; 3.466666666666667s native/recorded output; 6.1685731349998605s compute.
- **Status:** native output. Original first-20 fixture script text. Independent output ASR WER 0.0000; caller saved float WAV hash differs from runtime input file hash.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-06.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-06.zip).

### Turn 9

- **Input transcript:** I want to join a book club but I am a little shy.
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_09_caller.mp3); original WAV SHA-256 `d916bc5b77370c04689983ca5bf809d727005c4f009c7ce5aad6a8a0150530f7`; 2.6453333333333333s.
- **Model-emitted reply:** Don't worry, you can start small and build confidence.  Just  talk about what you liked and what surprised you.
- **Independent output ASR:** Don't worry, you can start small and build confidence. Just talk about what you liked and what surprised you.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_09_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `8b8a7450a73c287ba06c758e757ce2d9f1ce12e034e4cadcec80ced639b67b94`; 6.266666666666667s native/recorded output; 9.120949720999306s compute.
- **Status:** native output. Original first-20 fixture script text. Independent output ASR WER 0.0000; caller saved float WAV hash differs from runtime input file hash.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-01.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-05.zip).

### Turn 10

- **Input transcript:** What happens at a typical book club meeting?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_10_caller.mp3); original WAV SHA-256 `6c6d0077ab44845d82d44346b54e4618dc93610a8d84a4cb5b21aaf4d408c6a5`; 2.3893333333333335s.
- **Model-emitted reply:** Everyone shares favorite parts,  favorite quotes, and funny moments.
- **Independent output ASR:** Everyone shares favorite parts, favorite quotes, and funny moments.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_10_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `8eecd0bd7da431b02acc21c79609df0c401415a51cc69102683d3c7dec61f0d0`; 4.266666666666667s native/recorded output; 7.166376758000297s compute.
- **Status:** native output. Original first-20 fixture script text. Independent output ASR WER 0.0000; caller saved float WAV hash differs from runtime input file hash.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-06.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-02.zip).

### Turn 11

- **Input transcript:** Do you need to finish the book before going?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_11_caller.mp3); original WAV SHA-256 `067fe07cc4591c9320393b027c502f781625509a14ed0f34dd005b2a23ee6149`; 2.0693333333333332s.
- **Model-emitted reply:** Sometimes, but you can always start a new one.
- **Independent output ASR:** Sometimes, but you can always start a new one.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_11_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `47ed656d559493031f6a5277cfe7b67a6b7a249a9c49d283e46050487baac975`; 2.8s native/recorded output; 5.631594008999855s compute.
- **Status:** native output. Original first-20 fixture script text. Independent output ASR WER 0.0000; caller saved float WAV hash differs from runtime input file hash.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-06.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-05.zip).

### Turn 12

- **Input transcript:** I have just fifteen minutes every evening. How would you build a reading habit?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_12_caller.mp3); original WAV SHA-256 `e46baa4f48f645aa1816602db585bce58e3cd319185d0a7f38c63c59476da0cb`; 4.117333333333334s.
- **Model-emitted reply:** Start small.  Read one page every night.  Make it consistent.  That builds a routine over time.
- **Independent output ASR:** Start small. Read one page every night. Make it consistent. That builds a routine over time.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_12_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `6c189c94b8cd634da0a4f62328962e0e38b7471409aa93eef99467fb13421325`; 6.533333333333333s native/recorded output; 10.59171947699997s compute.
- **Status:** native output. Original first-20 fixture script text. Independent output ASR WER 0.0000; caller saved float WAV hash differs from runtime input file hash.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-04.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-08.zip).

### Turn 13

- **Input transcript:** Should I make notes or just enjoy the story?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_13_caller.mp3); original WAV SHA-256 `ce4c17afc914bb3e55bcac32f293673769343d1bb4a4991989c23d75229b6ddf`; 2.56s.
- **Model-emitted reply:** Both are fine.  Notes help you remember details,  but don't stress about making them perfect.
- **Independent output ASR:** Both are fine. Notes help you remember details, but don't stress about making them perfect.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_13_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `975f1f4651375cdfa98131c8b7759256dee0c41210fa3ddf2b6a47c126f8d822`; 5.6s native/recorded output; 8.271132617000148s compute.
- **Status:** native output. Original first-20 fixture script text. Independent output ASR WER 0.0000; caller saved float WAV hash differs from runtime input file hash.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-05.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-06.zip).

### Turn 14

- **Input transcript:** What is a good way to discover new authors?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_14_caller.mp3); original WAV SHA-256 `408ad80faa3f495e26d3e88bf3840e066d96fcd11c6d2517cdd0657d449d1ad2`; 2.1546666666666665s.
- **Model-emitted reply:** Try your library's catalog.  You might find an unexpected favorite there.
- **Independent output ASR:** Try your library's catalog. You might find an unexpected favorite there.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_14_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `ec54ddb281aaca1cef3c05ca605f3f2b92280d96657e906f8f4bcc0b20c3e6d1`; 4.266666666666667s native/recorded output; 7.126870837999377s compute.
- **Status:** native output. Original first-20 fixture script text. Independent output ASR WER 0.0000; caller saved float WAV hash differs from runtime input file hash.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-09.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-05.zip).

### Turn 15

- **Input transcript:** I have a few old books at home. Is donating them a good idea?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_15_caller.mp3); original WAV SHA-256 `1a12aaef8e012aa5d046e1eb648799476971b4ec97b7106121b3e0bc9709d28d`; 3.477333333333333s.
- **Model-emitted reply:** Yes,  donating books helps reduce waste, and it gives new readers a chance to read those you love.
- **Independent output ASR:** Yes, donating books helps reduce waste, and it gives new readers a chance to read those you love.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_15_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `def161ffafa154bdb47aa05b9a562014347c299e466a9b25f2d43c902355e708`; 6.0s native/recorded output; 9.602799612000126s compute.
- **Status:** native output. Original first-20 fixture script text. Independent output ASR WER 0.0000; caller saved float WAV hash differs from runtime input file hash.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-01.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-08.zip).

### Turn 16

- **Input transcript:** How should I look after paperback books?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_16_caller.mp3); original WAV SHA-256 `64c24cdd145e2e9e9f60c4bf604bd77a7c8fad3e18d4bf275d895fad09c98652`; 2.1546666666666665s.
- **Model-emitted reply:** Take care of them gently.  They are soft pages.  Treat them with kindness.
- **Independent output ASR:** take care of them gently. They are soft pages. Treat them with kindness.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_16_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `65a7dd3ad695014946d32bca97c5c03e0e8712d8bdac3237d60cb846390fd7e2`; 4.666666666666667s native/recorded output; 7.49110858899985s compute.
- **Status:** native output. Original first-20 fixture script text. Independent output ASR WER 0.0000; caller saved float WAV hash differs from runtime input file hash.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-03.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-09.zip).

### Turn 17

- **Input transcript:** Could you recommend a small gift for someone who enjoys reading?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_17_caller.mp3); original WAV SHA-256 `e0f971ebf2ced72d03dc70bf1fb2c93b4120a226cc099c8bebd40eddf6f5f78d`; 3.3706666666666667s.
- **Model-emitted reply:** A small book is always appreciated.
- **Independent output ASR:** A small book is always appreciated.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_17_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `202c400486aac679d3912b438d2055a1edd7a95554f7e4312c61acae0d706c00`; 2.4s native/recorded output; 6.487250740000491s compute.
- **Status:** native output. Original first-20 fixture script text. Independent output ASR WER 0.0000; caller saved float WAV hash differs from runtime input file hash.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-05.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-01.zip).

### Turn 18

- **Input transcript:** Would a bookmark or a notebook be useful?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_18_caller.mp3); original WAV SHA-256 `9e0f9413f3c1a7f4506ae8c1dd3f99b999fc9852a5c8f1f18f7d70df6e66ca9a`; 2.2186666666666666s.
- **Model-emitted reply:** Both can be helpful.  A book mark helps you remember the author and the story,  and a notebook helps you keep notes about your favorite parts.
- **Independent output ASR:** Both can be helpful. A bookmark helps you remember the author and the story, and a notebook helps you keep notes about your favorite parts.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_18_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `91d0529f750202f70c6a3e93c631533483413369d1c54460efb29d1660413190`; 7.866666666666666s native/recorded output; 10.178222624999762s compute.
- **Status:** native output. Original first-20 fixture script text. Independent output ASR WER 0.0769; caller saved float WAV hash differs from runtime input file hash.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-04.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-09.zip).

### Turn 19

- **Input transcript:** What would you put in a cozy reading corner?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_19_caller.mp3); original WAV SHA-256 `ea51467c91f91825b4d84db0d24872956dc9cf4e469fd844aeed3644d2bb2385`; 2.2826666666666666s.
- **Model-emitted reply:** I would put a comfortable chair,  something cozy to sit with your favorite tea or coffee,  even a blanket.
- **Independent output ASR:** I would put a comfortable chair, something cozy to sit with your favorite tea or coffee, even a blanket.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_19_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `987bedaec546df4062d45e6cc85e2f367b9c378fb09983abe3389909255a5995`; 5.866666666666666s native/recorded output; 8.572051392000503s compute.
- **Status:** native output. Original first-20 fixture script text. Independent output ASR WER 0.0000; caller saved float WAV hash differs from runtime input file hash.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-05.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-04.zip).

### Turn 20

- **Input transcript:** Thanks, Alex. Can you remind me of the two most useful things we discussed?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_20_caller.mp3); original WAV SHA-256 `aa59c83e7328ee0e02484c2b73b3a1da5ed84ac659108df4cf08c5e7fc39adf0`; 3.6266666666666665s.
- **Model-emitted reply:** Choose a short mystery that feels quick and engaging.  The ending should still leave you curious.
- **Independent output ASR:** Choose a short mystery that feels quick and engaging. The ending should still leave you curious.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_20_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `58aa31c0577537325a28e0c5f4d8a48c05b97b9dc93f495208167cacfd8ee416`; 5.466666666666667s native/recorded output; 9.329378598999938s compute.
- **Status:** native output. Original first-20 fixture script text. Independent output ASR WER 0.0000; caller saved float WAV hash differs from runtime input file hash.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-07.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-02.zip).

### Turn 21

- **Input transcript:** Not retained.
- **Recovered source ASR (not original script):** Would you recommend reading a chapter together with my sister?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_21_caller.mp3); original WAV SHA-256 `4e406de02438d56891d045f99f112cd79a84754b032fbf18b717074472647d05`; 3.2213333333333334s.
- **Model-emitted reply:** Yes, that works well.  You both get to share the story with each other.
- **Independent output ASR:** Yes, that works well. You both get to share the story with each other.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_21_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `682eca34bad150a83087d10a58fea02fd56f79ec4f29007c007b10a2ba84772e`; 4.266666666666667s native/recorded output; 7.867006360000232s compute.
- **Status:** native output. Original written script not recovered; actual saved caller WAV independently transcribed (matched WAV hash), source in historical-recovered-asr.json. Model output and original output ASR shown.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-02.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-07.zip).

### Turn 22

- **Input transcript:** Not retained.
- **Recovered source ASR (not original script):** What kinds of questions make a good book club discussion?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_22_caller.mp3); original WAV SHA-256 `bef93e27f043e7e23e1dcc4638b785aae849e07b05384adea7b7cb0ea2d36b3a`; 3.1573333333333333s.
- **Model-emitted reply:** What were your favorite parts?  What surprised you?
- **Independent output ASR:** What were your favorite parts? What surprised you?
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_22_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `639ae20376a83d6e32be10ab0205289252c615b97669cfa8d001cc9b32cc7082`; 8.8s native/recorded output; 11.930195301999447s compute.
- **Status:** native output. Original written script not recovered; actual saved caller WAV independently transcribed (matched WAV hash), source in historical-recovered-asr.json. Model output and original output ASR shown.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-08.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-04.zip).

### Turn 23

- **Input transcript:** Not retained.
- **Recovered source ASR (not original script):** How can I remember a story without taking too many notes?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_23_caller.mp3); original WAV SHA-256 `776a803b24ecddeea3376080f3f95409c36b0eae172b9da86ff1867b02ea2809`; 3.2213333333333334s.
- **Model-emitted reply:** Don't overthink it.  Your memory is just as important as your notes.
- **Independent output ASR:** Don't overthink it. Your memory is just as important as your notes.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_23_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `47194e5160d125c17a0687c0a9509b9eb275a2a6ae5af248167ab7bd67a81d6e`; 4.533333333333333s native/recorded output; 8.273789752999619s compute.
- **Status:** native output. Original written script not recovered; actual saved caller WAV independently transcribed (matched WAV hash), source in historical-recovered-asr.json. Model output and original output ASR shown.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-04.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-03.zip).

### Turn 24

- **Input transcript:** Not retained.
- **Recovered source ASR (not original script):** Should I try a collection of short stories or a longer novel next?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_24_caller.mp3); original WAV SHA-256 `8990ac3620aaf76eed65c021f0fd205c0665ac35fe7538ce715507abeaa33454`; 3.7546666666666666s.
- **Model-emitted reply:** Try a mix.  A short story can give you a different style and tone.  A longer novel can give you more depth.
- **Independent output ASR:** Try a mix. A short story can give you a different style and tone. A longer novel can give you more depth.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_24_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `25ea01fd79b79348117f83c35d2e2060267c5ff27e20389d29da98c4b076810e`; 6.533333333333333s native/recorded output; 10.470249911999417s compute.
- **Status:** native output. Original written script not recovered; actual saved caller WAV independently transcribed (matched WAV hash), source in historical-recovered-asr.json. Model output and original output ASR shown.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-01.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-07.zip).

### Turn 25

- **Input transcript:** Not retained.
- **Recovered source ASR (not original script):** If I buy a used book, what should I check before choosing it?
- **Input audio:** [Play input](../../audio/turns/haru-bookshop-25/turn_25_caller.mp3); original WAV SHA-256 `10b2a9bd3eb1964a36a23fbf46b7513a504a91688fd39010e0e04810ed124563`; 3.4346666666666668s.
- **Model-emitted reply:** Check the copyright and the publisher.  You want to make sure you are supporting a legal and reliable title.
- **Independent output ASR:** Check the copyright and the publisher. You want to make sure you are supporting a legal and reliable title.
- **Actual output:** [Play isolated output](../../audio/turns/haru-bookshop-25/turn_25_native.mp3) · [Full listening mix (may contain input or edits)](../../audio/speech/Haru-4B-native-120s.mp3); native WAV SHA-256 `595852c19550e23f9f5cd7d81469a3b241b9ebca06c9bc083db78bed184f91a8`; 6.0s native/recorded output; 9.706074059999992s compute.
- **Status:** native output. Original written script not recovered; actual saved caller WAV independently transcribed (matched WAV hash), source in historical-recovered-asr.json. Model output and original output ASR shown.
- **Evidence:** [Source record](../../evidence/haru-bookshop-25/run.json) · [Source WAV archive](../../evidence/haru-bookshop-25/audio-03.zip) · [Output WAV archive](../../evidence/haru-bookshop-25/audio-06.zip).


## Haru Q4_K speech.cpp CPU — haru-q4-four-diagnostics

### Turn 1

- **Input transcript:** All-zero silence input, speak-first configuration
- **Input audio:** [Play input](../../audio/turns/haru-q4-four/t1_silence_8s.mp3); original WAV SHA-256 `dc8dcdd504b9662707e59fa9f2dc568526a1fcb4ecff12609d33dd44c475d28d`.
- **Model-emitted reply:** . 。  。 。 。。  . .  嗯 。 今. 。因
- **Independent output ASR:** Oh, that's a good job. I'll try to figure out what I'm trying to do. I'm trying to figure out what I'm trying to do. I'm trying to figure out what I'm trying to do.
- **Actual output:** [Play isolated output](../../audio/turns/haru-q4-four/out_t1_silence_8s.mp3); native WAV SHA-256 `3ffc60b98b00d780535c7cd75241df19b0fea23bdc9194a7518fa9974433a42b`; 8.13s native/recorded output; 66.8s compute.
- **Status:** failed quality. Audio timeline includes silence and garbled sounds; ASR may hallucinate.
- **Evidence:** [Source record](../../reports/input-output/historical/Haru-4B-four-test-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 2

- **Input transcript:** Synthetic male spoken input, single turn; exact text not preserved in this report
- **Input audio:** [Play input](../../audio/turns/haru-q4-four/t2_single_turn.mp3); original WAV SHA-256 `c57e730b6ea5b5939c5f22db827c018878cf6dfe3ff509e8df0e993f6fafef8d`.
- **Model-emitted reply:** .  .. . 。 . 好 好ん好 。好 . 。 好Hi 好
- **Independent output ASR:** a ah
- **Actual output:** [Play isolated output](../../audio/turns/haru-q4-four/out_t2_single_turn.mp3) · [Full listening mix (may contain input or edits)](../../audio/turns/haru-q4-four/stereo_t2_single_turn.mp3); native WAV SHA-256 `a876a49c76b699003e8188bbcee875a40cb75d30cc301c2165e076331f8a2d71`; 18.27s native/recorded output; 102.99s compute.
- **Status:** failed quality. Audio timeline includes silence and garbled sounds; ASR may hallucinate.
- **Evidence:** [Source record](../../reports/input-output/historical/Haru-4B-four-test-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 3

- **Input transcript:** Synthetic male transport/climate prompts; exact text not preserved in this report
- **Input audio:** [Play input](../../audio/turns/haru-q4-four/t3_multiturn.mp3); original WAV SHA-256 `d2a731b78ccf69453a7b5d7fd45f17d70db4f9f4851c7dd7d4eaf8af0e6ff913`.
- **Model-emitted reply:** .. . . 。 . .  NAS Hi AlexHiHiHiHiHiHi HiHiHiHiHiHiHi hiHiHi Hi HiHiHiHi HiHi HiHi Hi Alex. You're  HiHiHiHiHi. HiHiHiHiHi 嗨HiHiHiHiHi ヒHiHiHiHiHi 。 HiHiHi嗨 HiHiHiHiHi hiHiHiHiHiHi
- **Independent output ASR:** The The the the the The the eating of Shooting a hammy, I say coll- the The Girl The the The the the the the the the the the the the He went for the Wurro um, the Wurro um, the Wurro um, the Wurro um, the Wurro um um um
- **Actual output:** [Play isolated output](../../audio/turns/haru-q4-four/out_t3_multiturn.mp3) · [Full listening mix (may contain input or edits)](../../audio/turns/haru-q4-four/stereo_t3_multiturn.mp3); native WAV SHA-256 `fab65ca5aee4e5b6d53cc03d8e7c1cf6107704b109fc5e642a727ccc61115775`; 45.2s native/recorded output; 264.91s compute.
- **Status:** failed quality. Audio timeline includes silence and garbled sounds; ASR may hallucinate.
- **Evidence:** [Source record](../../reports/input-output/historical/Haru-4B-four-test-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 4

- **Input transcript:** Synthetic male overlapping/barging-in input; second utterance begins at 12.261s
- **Input audio:** [Play input](../../audio/turns/haru-q4-four/t4_bargein.mp3); original WAV SHA-256 `2f762f3bbdc818936f8296d41eab22e21b436cede9499d38b53993921f401a70`.
- **Model-emitted reply:** .  .. . Hello. Hello. Good ..... .。.... 。。... . . .
- **Independent output ASR:** Let's get to the end of the video. I don't know what's going on in the middle of the world. I'm not sure what's going on in the middle of the world.
- **Actual output:** [Play isolated output](../../audio/turns/haru-q4-four/out_t4_bargein.mp3) · [Full listening mix (may contain input or edits)](../../audio/turns/haru-q4-four/stereo_t4_bargein.mp3); native WAV SHA-256 `8edbd12aa7d39e7003279106cac55879c5f3389535937e775b86de134b4aebca`; 26.67s native/recorded output; 174.97s compute.
- **Status:** failed quality. Audio timeline includes silence and garbled sounds; ASR may hallucinate.
- **Evidence:** [Source record](../../reports/input-output/historical/Haru-4B-four-test-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).


## Haru-4B hosted GPU — haru-historical-hosted

### Turn 1

- **Input transcript:** Serena female reference, synthetic caller (original transcript not recovered)
- **Input audio:** Not retained.
- **Model-emitted reply:** Hello, oh really? That sounds great. I had a really tough day too. Let's talk about the good things in life.
- **Independent output ASR:** Hello, yo! Really? Not sounds great! I had a really tough day too. Let's talk about the good things in life.
- **Actual output:** [Play isolated output](../../audio/turns/haru-hosted/Haru-hosted-native-reply.mp3); native WAV SHA-256 `3067cd227a11715f91541bc0c384ff5f29a406465fbb99b2fd9f9c231f586bc8`; 16.4s native/recorded output; 26.25s compute.
- **Status:** short native. Timeline is not continuous intelligible speech duration.
- **Evidence:** [Source record](../../reports/input-output/historical/Haru-4B-test-report.md) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 2

- **Input transcript:** Ryan male reference, synthetic caller (original transcript not recovered)
- **Input audio:** Not retained.
- **Model-emitted reply:** Okay, my name is Haru. I'm a
- **Independent output ASR:** Okay, my name is Haru. I'm a
- **Actual output:** [Play isolated output](../../audio/turns/haru-hosted/Haru-hosted-Ryan-reference-reply.mp3); native WAV SHA-256 `4bff8145e308fb4c9d114e11ffd985ee24d3773989bf073edcc0339907f9f0cb`; 16.4s native/recorded output; 32.27s compute.
- **Status:** short, incomplete. Timeline is not continuous intelligible speech duration.
- **Evidence:** [Source record](../../reports/input-output/historical/Haru-4B-test-report.md) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).


## Haru Q4_K CPU — haru-quantized-long

### Turn 120s attempt

- **Input transcript:** Fixed five Kokoro male fixtures with gaps, exact scripts not preserved in report
- **Input audio:** [Play input](../../audio/turns/haru-q4-partial/student_input_120s.mp3); original WAV SHA-256 `0001be3a69bf9b1c53eed9c1dcd36dc11bbb675d24b30434b8b6da57a546a2f8`.
- **Model-emitted reply:** Repeated greeting fragments, no reliable coherent transcript
- **Independent output ASR:** Not available.
- **Actual output:** [Play isolated output](../../audio/turns/haru-q4-partial/Haru-2min-partial-checkpoint.mp3) · [Full listening mix (may contain input or edits)](../../audio/turns/haru-q4-partial/Haru-Q4_K-partial-32s-stereo.mp3); native WAV SHA-256 `a6e725ee179ee5c438e8de40be631592a000c7e6c966e8471abc0e25530c0908`; 32.533s native/recorded output; 599.353s compute.
- **Status:** failed export, partial checkpoint. 32.533s checkpoint, not 120s full call.
- **Evidence:** [Source record](../../reports/input-output/historical/Haru-Q4_K-2min-attempt-report.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).


## Haru Q6_K CPU — haru-quantized-long

### Turn greeting

- **Input transcript:** Silence input, speak-first
- **Input audio:** Not retained.
- **Model-emitted reply:** Hi Alex, how are you today?
- **Independent output ASR:** Hi Alex, how are you today?
- **Actual output:** [Play isolated output](../../audio/turns/haru-q6/q6_pilot_default.mp3); native WAV SHA-256 `8a388dda66a48b952f17cd19ab3ded71a1a5e5ae819442e66977e5e65edd1fba`; 8.13s native/recorded output; 75.45s compute.
- **Status:** clear greeting only. Timeline includes silence.
- **Evidence:** [Source record](../../reports/input-output/historical/Haru-Q6_K-summary.md) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn reference

- **Input transcript:** Female synthetic reference, male spoken input
- **Input audio:** Not retained.
- **Model-emitted reply:** Not retained / not generated.
- **Independent output ASR:** Not available.
- **Actual output:** [Play isolated output](../../audio/turns/haru-q6/q6_pilot_reference.mp3); native WAV SHA-256 `c57fe3c459ae1905158f32db55f59254c2e0e780b6a06eb1047cb4d48112fda7`; 18.27s native/recorded output; 86.54s compute.
- **Status:** unclear output. ASR/native text disagreement, exact transcript absent.
- **Evidence:** [Source record](../../reports/input-output/historical/Haru-Q6_K-summary.md) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

### Turn 120s

- **Input transcript:** Fixed 120s male Kokoro input timeline
- **Input audio:** [Play input](../../audio/turns/haru-q6/student_input_teacher_first_120s.mp3); original WAV SHA-256 `1c8830a315cf5e223027b6ff6d927df1144132813447b210d051fc6bc25aef2e`.
- **Model-emitted reply:** Hi Alex, how are you today? (clear greeting; later native climate sentence not independently confirmed)
- **Independent output ASR:** Not available.
- **Actual output:** [Play isolated output](../../audio/turns/haru-q6/q6_full.mp3) · [Full listening mix (may contain input or edits)](../../audio/turns/haru-q6/Haru-Q6_K-120s-native-stereo.mp3); native WAV SHA-256 `71caf1aabeca15ff595b64270e0c54f4236fa02f6a7b2bcfc4768f170eeaf576`; 120.133s native/recorded output; 649.13s compute.
- **Status:** failed sustained quality. Only 4.88 seconds above 0.01 RMS activity threshold. No full intelligible native call.
- **Evidence:** [Source record](../../reports/input-output/historical/Haru-Q6_K-summary.md) · [Source WAV archive](../../reports/paired-audit/historical-audio-index.csv) · [Output WAV archive](../../reports/paired-audit/historical-audio-index.csv).

