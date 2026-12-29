# EdgeIn-Omni-2B English speech-to-speech conversation test

**Result: actual conversational speech-to-speech succeeded.** Five prerecorded English audio inputs, one continuous model session, five independently generated spoken responses. The synthetic caller was made using FFmpeg Flite; only official EdgeIn-Omni-2B produced assistant replies. No ASR–LLM–TTS substitute was used. Independent ASR was used after generation for verification.

## Runtime
- Official model: https://huggingface.co/EdgeInstant/EdgeIn-Omni-2B, revision `be129bcbf3248bd3144fd6fb69126ea74af5510c`; verified all 46 files (6,859,261,475 bytes). No HF credential needed.
- Official runtime: https://github.com/EdgeInstant/EdgeIn-Omni-2B, revision `ce60d86f8f25127a1659fc9dfb05f5825c7750f4`. PyTorch 2.9.1+cpu, Transformers 5.12.1; BF16, not quantized, official CPU fallback, 8 Torch threads.
- Weights license CC BY-NC-SA 4.0 (non-commercial); code Apache-2.0.

## Measured results
- Combined call audio: 113.95 seconds (1m 54s), 24 kHz mono. It joins original caller audio and raw model replies with half-second silences.
- Caller speech: 33.67s; assistant speech: 75.28s.
- Model load/warmup: 16.24s. Five turns: 150.97s; overall model runtime 167.22s; peak RSS 7.74 GiB. Model response compute averaged 1.91x output speech duration.
- All five output WAVs were intelligible in the independent faster-whisper-tiny English transcription and had zero measured clipped samples. No human subjective listening rating.

| Turn | Input | Output | Compute |
|---|---:|---:|---:|
| 1 | 7.04s | 17.68s | 33.76s |
| 2 | 6.88s | 15.20s | 37.09s |
| 3 | 6.88s | 12.72s | 26.30s |
| 4 | 6.17s | 10.40s | 20.06s |
| 5 | 6.70s | 19.28s | 33.77s |

## Conversation quality
- Model remembered the caller's name and £150 budget; specifically recalled budget in turn 4 without the number being spoken in that turn.
- Replied in English with coherent sentences, and included a vegetarian lunch in the closing reply.
- Limitations: turn 3 did not specifically address the vegetarian requirement; the last reply incorrectly changed the weekend dates to Monday and Tuesday, and the attraction pricing suggestions were not verified. This is a model demonstration, not reliable travel guidance.
- This is actual **half-duplex** audio-input/audio-output in a single conversation. Real-time microphone operation, overlapping speech and interruption handling were not evaluated. CPU was slower than realtime. No actual telephone call was placed.

## Turn-by-turn transcript

### Turn 1
Caller: Hello, this is Alex. I am calling to arrange a weekend trip. Could you recommend a relaxed plan for two days in London?
Model: Hello Alex, I'd love to help you plan a relaxing two-day trip to London. You could start with a leisurely morning at the Tower of London, then enjoy a quiet afternoon at the British Museum. For your evening, try a gentle stroll along the Thames with a cozy café nearby.
Independent ASR: Hello Alex, I'd love to help you plan a relaxing two-day trip to London. You could start with a leisurely morning at the Tower of London, then enjoy a quiet afternoon at the British Museum. For your evening, try a gentle stroll along the Tams with a cozy cafe nearby.

### Turn 2
Caller: That sounds good. I want to keep the total budget under one hundred and fifty pounds. What would you prioritize?
Model: I would prioritize a free or low-cost entry to the Tower of London and a free walking tour of the city center to keep costs low. For the second day, I suggest visiting the British Museum on a free day pass and enjoying a quiet walk along the Thames.
Independent ASR: I would prioritize a free or low-cost entry to the Tower of London and a free walking tour of the city center to keep costs low. For the second day, I suggest visiting the British Museum on a free day pass and enjoying a quiet walk along the Thames.

### Turn 3
Caller: I prefer museums and parks, and I do not eat meat. Please suggest a place for lunch and an afternoon activity.
Model: I suggest visiting the British Museum for your museum day and then heading to Hyde Park for a relaxing afternoon walk. For lunch, you can enjoy a delicious meal at a local café in the City of London without spending much money.
Independent ASR: I suggest visiting the British Museum for your museum day and then heading to Hyde Park for a relaxing afternoon walk. For lunch, you can enjoy a delicious meal at a local cafe in the city of London without spending much money.

### Turn 4
Caller: Could you adjust the plan if it rains on Saturday? Also remind me of the budget I mentioned earlier.
Model: I will adjust the plan to include an indoor museum visit on Saturday if it rains, and I will remind you that the total budget remains under one hundred and fifty pounds.
Independent ASR: I will adjust the plan to include an indoor museum visit on Saturday, if it rains, and I will remind you that the total budget remains under £150.

### Turn 5
Caller: Thanks. Please summarize the two-day plan briefly, including the budget and vegetarian lunch. Then say goodbye.
Model: Here is a brief summary: You will visit the British Museum on Monday and Tuesday, eat a vegetarian lunch at a local café, and enjoy a free walk in Hyde Park on Saturday. The total budget stays under one hundred and fifty pounds. Have a wonderful trip, and goodbye!
Independent ASR: Here is a brief summary. You will visit the British Museum on Monday and Tuesday. Eat a vegetarian lunch at a local cafe and enjoy a free walk in Hyde Park on Saturday. The total budget stays under 150 pounds. Have a wonderful trip and goodbye.
