# Haru Q6_K vs Q4_K local CPU
Model: Haru-4B-Q6_K GGUF conversion, pinned revision fc026182f7bbfaa0400b2d44358a5e9e327b957f; 5,605,707,520 bytes, SHA-256 8db05e86acca046bc183d4e30fbda22ac775ba4767ae5a10bcd0d48f8d7db793. Verified speech.cpp 0.20.1 CPU, 9 threads.

| Test | Native timeline | Wall time | Peak RSS | Outcome |
|---|---:|---:|---:|---|
| Q6 default teacher, silence input | 8.13s | 75.45s | 5.46 GiB | Clear greeting: independent ASR matched native text |
| Q6 female reference, male input | 18.27s | 86.54s | 5.45 GiB | Unclear speech; ASR/native text disagree |
| Q6 default teacher, continuous 120s male input timeline | 120.13s | 649.13s | 5.55 GiB | Successful export; dialogue quality fails |

The first Q6 default greeting "Hi Alex, how are you today?" was independently recognized. In the long test the native transcript additionally contains a relevant climate-change sentence, but independent ASR did not reliably confirm that later sentence. Much of the longer native output was silent or unclear. 4.88 seconds exceeded the 0.01 RMS activity threshold (20 ms windows; not an exact measure of speech). No clipped samples; 0.54 seconds simultaneous activity under that threshold. Q6 is substantially better for the initial greeting but still failed sustained conversational quality. The run produced output at 0.19x real-time. Q4 previously failed its longer export and had repeated garbled speech. The Q6 runtime length issue was fixed with 135-second cap for a 120-second input.

Listening WAV is exactly 120 seconds, with one genuine native Haru speaker and actual prerecorded male Kokoro Michael input; native output is not replaced. Stereo left student/right Haru; original 120.133-second model PCM preserved. The conversation used a fixed input timeline rather than dynamic human replies. Female teacher metadata, default model voice, no pitch shifting. This is a genuine native diagnostic, not a ready-to-use good-quality conversation.
