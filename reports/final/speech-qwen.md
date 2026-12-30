# Speech-to-speech: exact historical test pairs by actual checkpoint

The complete historical set contains 164 recorded rows (including blocked attempts, inferred ASR, short probes, and mixed-call recoveries), grouped into model/test suites. These are copied from the [verified historical pairing CSV](../input-output/speech-pairings.csv), not newly inferred. Empty information is labeled as not retained. The original [full evidence report](../input-output/speech-input-output.md) includes extra notes, timing and source details. Each source input was audio where indicated; synthetic callers are not the tested model. Independent ASR is fallible and distinct from model-emitted text. Historical role mixes and adjusted listening copies are not raw native voices.

## Qwen2.5-Omni-3B NF4 Chelsie — qwen-colab

### Turn 1

- **Input transcript:** Not retained.
- **Recovered source ASR (not original script):** Hey, it's Daniel. I just got home from a long day at work. I'm trying to build a better evening routine, but I'm honestly pretty tired. Can we talk for a minute?
- **Input audio:** Not retained.
- **Model-emitted reply:** Not retained / not generated.
- **Independent output ASR:** Sure, Daniel. I'm all ears. What kind of evening routine are you thinking about? Maybe we can come up with some ideas together.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/speech/Qwen-Chelsie-phone-120s.mp3).
- **Status:** ASR of mixed call, inferred speaker boundaries. Mixed MP3 timestamps: caller 0.00–13.00s; model 13.00–23.00s. Listen to same full recording; not original individual model WAV.
- **Evidence:** [Source record](../../reports/input-output/historical/historical-recovered-asr.json).

### Turn 2

- **Input transcript:** Not retained.
- **Recovered source ASR (not original script):** I usually get home around seven, and I hardly have the energy to cook. Can you suggest something simple for dinner that takes about 15 minutes?
- **Input audio:** Not retained.
- **Model-emitted reply:** Not retained / not generated.
- **Independent output ASR:** Well, you could make a simple pasta salad. Just cook some pasta, drain it, and mix it with some chopped veggies like tomatoes, cucumbers, and bell peppers.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/speech/Qwen-Chelsie-phone-120s.mp3).
- **Status:** ASR of mixed call, inferred speaker boundaries. Mixed MP3 timestamps: caller 23.00–34.30s; model 34.30–45.40s. Listen to same full recording; not original individual model WAV.
- **Evidence:** [Source record](../../reports/input-output/historical/historical-recovered-asr.json).

### Turn 3

- **Input transcript:** Not retained.
- **Recovered source ASR (not original script):** I have eggs, spinach, and bread, but no cheese. What would you make with those?
- **Input audio:** Not retained.
- **Model-emitted reply:** Not retained / not generated.
- **Independent output ASR:** You could make an omelette. Just beat the eggs, add some spinach, and cook it in a pan. You can also add some bread and a little bit of butter on the side. It's a simple and tasty option.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/speech/Qwen-Chelsie-phone-120s.mp3).
- **Status:** ASR of mixed call, inferred speaker boundaries. Mixed MP3 timestamps: caller 45.40–51.90s; model 51.90–63.78s. Listen to same full recording; not original individual model WAV.
- **Evidence:** [Source record](../../reports/input-output/historical/historical-recovered-asr.json).

### Turn 4

- **Input transcript:** Not retained.
- **Recovered source ASR (not original script):** After dinner, I want to relax without feeling like another chore. What would you suggest?
- **Input audio:** Not retained.
- **Model-emitted reply:** Not retained / not generated.
- **Independent output ASR:** After dinner, you could take a warm bath. It's relaxing and can help you unwind. Or you could just sit in a comfortable chair and read a book. If you like.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/speech/Qwen-Chelsie-phone-120s.mp3).
- **Status:** ASR of mixed call, inferred speaker boundaries. Mixed MP3 timestamps: caller 63.78–69.46s; model 70.26–81.46s. Listen to same full recording; not original individual model WAV.
- **Evidence:** [Source record](../../reports/input-output/historical/historical-recovered-asr.json).

### Turn 5

- **Input transcript:** Not retained.
- **Recovered source ASR (not original script):** I want to stop scrolling at night and I need to wake up at 6 30 tomorrow. What is a realistic plan?
- **Input audio:** Not retained.
- **Model-emitted reply:** Not retained / not generated.
- **Independent output ASR:** Well, first, you could try to limit your screen time before bed. Maybe set a specific time when you stop using your phone or computer. For example, a-
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/speech/Qwen-Chelsie-phone-120s.mp3).
- **Status:** ASR of mixed call, inferred speaker boundaries. Mixed MP3 timestamps: caller 82.10–90.20s; model 90.20–102.20s. Listen to same full recording; not original individual model WAV.
- **Evidence:** [Source record](../../reports/input-output/historical/historical-recovered-asr.json).

### Turn 6

- **Input transcript:** Not retained.
- **Recovered source ASR (not original script):** Can you summarize your suggestions for me in a few sentences before we hang up?
- **Input audio:** Not retained.
- **Model-emitted reply:** Not retained / not generated.
- **Independent output ASR:** Sure. For dinner, you could make a pasta salad or a quick stir-fry. After dinner, you could take a warm bath, read a book, play some software.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/speech/Qwen-Chelsie-phone-120s.mp3).
- **Status:** ASR of mixed call, inferred speaker boundaries. Mixed MP3 timestamps: caller 102.20–108.20s; model 108.20–120.20s. Listen to same full recording; not original individual model WAV.
- **Evidence:** [Source record](../../reports/input-output/historical/historical-recovered-asr.json).


## Qwen2.5-Omni-3B NF4 Ethan — qwen-colab

### Turn short voice sample

- **Input transcript:** Not retained.
- **Input audio:** Not retained.
- **Model-emitted reply:** Not retained / not generated.
- **Independent output ASR:** Sure, Daniel, I'm all ears. What kind of evening routine are you thinking about? Maybe we can come up with some ideas together.
- **Actual output:** Not retained · [Full listening mix (may contain input or edits)](../../audio/speech/Qwen-Ethan-native.mp3); 7.5s native/recorded output.
- **Status:** short native sample, saved MP3 ASR. Exact original caller transcript absent.
- **Evidence:** [Source record](../../reports/input-output/historical/historical-recovered-asr.json).

