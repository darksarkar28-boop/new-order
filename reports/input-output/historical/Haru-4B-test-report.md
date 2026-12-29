# Haru-4B speech-to-speech test
Official model: https://huggingface.co/higurashi-ai/Haru-4B
Official source: https://github.com/higurashi-ai/Haru, commit 91b2450779f1afdf1a877d7e3ff08c519ab50995.
## Verified results
- CPU installation: speech.cpp v0.20.1 Linux CPU binary, archive SHA256 109af4a49ecb208b0e9e725ee2e64e1835319d469a4932335efceaa02727a15c; acknowledged by the official Haru repo as a supported external backend. Public Q8_0 GGUF conversion revision fc026182f7bbfaa0400b2d44358a5e9e327b957f, 6,623,102,720 bytes, SHA256 c372a527e63ca4251429a48863535b8bca03ebd6f414bbf31f28a9d175349934, fully verified. Model loaded on CPU in 9.16 seconds, then ran extremely slowly (only ~1.2 seconds of timeline written over several minutes, with concurrent ASR competing for CPU). Stopped the incomplete run; no completed local speech answer claimed.
- GPU: public Hugging Face Space https://huggingface.co/spaces/hugging-apps/haru-4b, inspected code revision ed0afe82b7efc8afc1a6cc3deb409888db4d62f5, actually loads official higurashi-ai/Haru-4B and uses its DuplexSession. Only synthetic test inputs and synthetic voice references were submitted. No user voice or token sent. Offline timeline with 5 seconds of appended silence, not a live duplex latency benchmark.
- Female reference: Rush's synthetic Serena (6.48 s). Model reply timeline 16.4 s, end-to-end hosted time 26.25 s. Model transcript: "Hello, oh really? That sounds great. I had a really tough day too. Let's talk about the good things in life." Independent Whisper: "Hello, yo! Really? Not sounds great! I had a really tough day too. Let's talk about the good things in life." One full-scale sample in raw reply; mixed call attenuated both tracks.
- Male reference: Rush's synthetic Ryan (6.48 s). Model reply timeline 16.4 s, end-to-end hosted time 32.27 s. Transcript: "Okay, my name is Haru. I'm a" (incomplete); independent Whisper matched the fragment. Six full-scale samples in raw reply. This turn did not pass conversational completeness.
- A longer male-reference test was refused: anonymous ZeroGPU quota 37 seconds remaining, 38 seconds requested. Shortened retry was also refused with the same quota. No bypass attempted; no full two-minute Haru call was generated.
## Recommendation
Haru's native continuous duplex architecture (7.5 Hz frames) is exciting, and its official model supports English, Spanish, Portuguese, German, French, Chinese, Japanese, Russian, and Korean. Hindi is not listed. It is a research base model, not a fully instruction-following assistant. Our two short tests are not a representative benchmark; the incomplete male response and female ASR differences mean more testing is warranted. For a full local-quality benchmark, use a GPU with about 12 GB VRAM or a substantially faster appropriately provisioned machine.
## Reproduce local CPU test
The model and binary are publicly downloadable, pinned above. Use the release archive and verify its SHA256. Then:
```bash
speech talk /path/Haru-4B-Q8_0.gguf --device cpu --threads 8 --language en --seed 53 \
  --max-seconds 90 --name Maya --gender female --persona "Maya is a friendly, relaxed conversational partner." \
  --other-name Daniel --relationship Friends --situation "A friendly phone call" \
  --add-voice maya=Serena_reply_01.wav --voice maya -o reply.wav caller.wav
```
Official GPU implementation setup is documented in the Haru repo; no claim of local GPU installation or real-time performance here.
