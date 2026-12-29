# Rush-2B native voice comparison
Tested the actual public M1 adapter release, revision 0249e0d0dfcbecf0e8c1ccd2c0e64bc2c80bb5a7. All 85 release files (356,058,538 bytes) and all ASR, language model, and talker files were size/hash verified. The public release is Apache-2.0, but the current server and model card describe an incompatible v1.9 architecture. 
## Results
Two spoken caller questions, same generated assistant text and hidden states for each native Qwen3-TTS CustomVoice speaker; actual published 5M hidden bridge applied with verified nonzero perturbation in every output. Independent Whisper tiny English transcription (word errors / 42 reference words; not a human listening score):
| Voice | Profile from model card | Errors | Audio seconds | Compute seconds |
|---|---|---:|---:|---:|
| Serena | Warm female, Chinese native | 0/42 | 15.44 | 49.07 |
| Ryan | Dynamic male, English native | 0/42 | 14.16 | 48.84 |
| Aiden | American male, English native | 2/42 | 12.48 | 41.09 |
| Vivian | Bright female, Chinese native | 0/42 | 14.72 | 49.10 |
No clipped samples across the eight model outputs. Each attached sample concatenates two native replies with short silence, no pitch adjustment. Recommend Serena for a warmer female profile and Ryan for an English-native male profile; naturalness remains subjective.
## What blocks official installation
- Public HF config identifies v0.3.0 TIES-Causal M1. The server requires `rush_audio_frontend.py` (not in the HF release or publisher GitHub tree at commit 9d6345c5edad1b6d3750417c2ea3efef03727f2b).
- Server expects GELU projector keys `proj.weight`, `proj2.weight`, `audio_special`. The actual published M1 weights contain only `w_gate.weight`, `w_up.weight`, `w_down.weight`, `norm.weight`. These are not interchangeable.
- Server does not reproduce the official native duplex talker stack. CPU compatibility test preserves actual learned M1 weights and published bridge, but does not validate live simultaneous conversation or full v1.9.
Needed from the publisher: exact v1.9 adapter/projector/auxiliary weights, matching audio frontend, complete speech-output/duplex server, pinned base revisions and reproducible launch command.
The attached CPU installation kit reproduces our staged M1 implementation with public downloads. It needs roughly 12–15 GB free disk, 8–10 GB RAM and Linux/Python 3.12. It contains no model weights or credentials; downloads are verified. Dependency commands and inference stages were actually exercised separately; the combined install shell script was syntax-checked but not rerun from scratch.
