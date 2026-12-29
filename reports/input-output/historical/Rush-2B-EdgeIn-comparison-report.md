# Rush-2B vs EdgeIn-Omni-2B: same six-turn English phone scenario

## What was genuinely tested
- Requested repo: https://huggingface.co/swmt/Rush-2B, pinned revision 0249e0d0dfcbecf0e8c1ccd2c0e64bc2c80bb5a7. Its model card advertises v1.9; the actual published config and tensor hashes identify v0.3.0 TIES-Causal M1, not the larger v1.9 projector. No claim to having tested v1.9's advertised later checkpoint.
- Official code: https://github.com/Shiyao-Huang/rush, revision 9d6345c5edad1b6d3750417c2ea3efef03727f2b. Public server expects proj/proj2/audio_special tensors absent from the linked M1 adapter and documents its missing rush_audio_frontend helper. The supplied runtime returns text, not a ready-made PCM pipeline.
- Used an experimental CPU compatibility port of the exact released M1 weights and documented 12.5Hz frontend: Qwen3-ASR-0.6B encoder strict state load 301 tensors, all 144 Rush audio LoRA tensors, all 4 actual M1 SwiGLU/RMSNorm projector tensors, Qwen3.5-2B base loaded with no missing/unexpected/mismatched tensors, all 156 Rush LLM LoRA tensors applied, 78/78 modules invoked.
- Native speech output: the released 5,249,025-parameter hidden bridge, exact verified weights, injected actual Rush thinker hidden states into the explicitly documented frozen Qwen3-TTS-12Hz-0.6B-CustomVoice text embeddings before projection. All six replies had nonzero measured injection (L2 max <0.10); no plain TTS fallback used. Vivian speaker. No independent ASR transcript was fed to Rush. The caller fixture is the same Kokoro Michael audio from the EdgeIn test.
- The result is a staged offline speech-to-speech evaluation of M1 and its official bridge components, **not** a verification of official v1.9 claims, full-duplex interruption handling, or live streaming.

## Exact weight sources
| Component | Revision |
|---|---|
| Rush M1 adapter/bridge | 0249e0d0dfcbecf0e8c1ccd2c0e64bc2c80bb5a7 |
| Qwen3.5-2B | 15852e8c16360a2fea060d615a32b45270f8a8fc |
| Qwen3-ASR-0.6B | 5eb144179a02acc5e5ba31e748d22b0cf3e303b0 |
| Qwen3-TTS-12Hz-0.6B-CustomVoice | 85e237c12c027371202489a0ec509ded67b5e4b5 |

## Measured comparison (same caller recordings, six turns)
| | EdgeIn BF16 | Rush M1 + bridge |
|---|---:|---:|
| Total processing, excluding model load | 159.89s | 290.43s |
| Assistant speech length, before tempo adjustment | 72.24s | 51.84s |
| Peak memory in reported model stages | 7.70 GiB | thinker 4.40 GiB; talker 3.15 GiB |
| Output sample rate | 24 kHz | 24 kHz |
| Measured clipping | 0% | 0% |
| Combined phone call, edited for duration | 119.981s | 119.974s |

Rush encoder processing 6.54s, thinker 59.15s, talker 224.74s; sequential processes (memory measurements are not simultaneous). The longer first/default Rush test was too list-like and often hit the 90-token cap. Second run used the same speaker audio plus a short phone-style system instruction, not a manually written response. All six concise replies were synthesized using the bridge.

## Listening and reasoning
- Both models correctly recalled Daniel's 6:30 AM wake time and some earlier context. EdgeIn suggested a usable egg/spinach omelet without cheese; Rush suggested adding cheese despite the explicit no-cheese constraint and gave less coherent advice ('without feeling like you've eaten something heavy' when asked about scrolling). On these six prompts I prefer EdgeIn for situational reasoning and CPU speed. This is one synthetic call, not a representative benchmark.
- The Rush mix uses exactly the same male caller; Vivian's median pitch was 235.3–275.9 Hz. Native assistant-only audio is unretimed. Independent Whisper ASR confirmed intelligible English words; naturalness and voice appeal are subjective and should be judged from the provided recordings.
- Combined Rush mix was 106.680s before tempo adjustment; global pitch-preserving tempo ×0.8890. No words were removed; loudness balanced. Same method yielded approximately 120 seconds for EdgeIn.

## Six-turn transcript

### Turn 1
Caller: Hey, it's Daniel. I just got home from a long day at work. I'm trying to build a better evening routine, but I'm honestly pretty tired. Can we talk for a minute?
Rush: Hello Daniel, I'm glad you could chat. How can I help you create a better evening routine?
Independent ASR: Hello, Daniel. I'm glad you could chat. How can I help you create a better evening routine?
Bridge max L2 perturbation ratio: 0.099999; speech duration: 6.16s.

### Turn 2
Caller: I usually get home around seven, and I hardly have the energy to cook. Can you suggest something simple for dinner that takes about fifteen minutes?
Rush: That's a great idea! Try making your favorite smoothie or oatmeal for quick energy. Let me know if you need any recipe tips.
Independent ASR: That's a great idea. Try making your favorite smoothie or oatmeal for quick energy. Let me know if you need any recipe tips.
Bridge max L2 perturbation ratio: 0.099996; speech duration: 8.56s.

### Turn 3
Caller: That sounds good. I have eggs, spinach, and bread in the fridge, but no cheese. What could I make with just those ingredients?
Rush: You can make a delicious and filling breakfast with your eggs, spinach, and bread. Just add some cheese if you want to enjoy it!
Independent ASR: You can make delicious and filling breakfast with your eggs, spinach and bread. Just add some cheese if you want to enjoy it.
Bridge max L2 perturbation ratio: 0.099987; speech duration: 7.92s.

### Turn 4
Caller: Okay, after dinner I'd really like to stop scrolling on my phone. What's one realistic thing I can do tonight without making it feel like another chore?
Rush: Try reading a book or listening to calming music. It's a great way to unwind without feeling like you've eaten something heavy!
Independent ASR: Try reading a book or listening to calming music. It's a great way to unwind without feeling like you've eaten something heavy.
Bridge max L2 perturbation ratio: 0.099999; speech duration: 8.88s.

### Turn 5
Caller: Tomorrow I've got to be up at six thirty. Can you help me keep tonight's plan simple, and remind me what time I said I need to wake up?
Rush: I'll help you plan a simple morning routine. Just remember to wake up at 6:30 AM tomorrow!
Independent ASR: I'll help you plan a simple morning routine. Just remember to wake up at 6.30 a.m. tomorrow.
Bridge max L2 perturbation ratio: 0.099993; speech duration: 7.20s.

### Turn 6
Caller: Thanks, that's helpful. Could you summarize the plan in a couple of sentences? I'll get started now. Have a good night.
Rush: You're very welcome, Daniel! Here's a quick summary: wake up at 6:30 AM, eat your eggs and spinach for dinner, and relax with music or reading before bed. Have a wonderful night! Goodnight!
Independent ASR: You are very welcome Daniel, here's a quick summary, wake up at 6.30am, eat your eggs and spinach for dinner and relax with music or reading before bed. Have a wonderful night, good night!
Bridge max L2 perturbation ratio: 0.099998; speech duration: 13.12s.
