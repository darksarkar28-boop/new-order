# LIVoice-Simul-4B: English-output evaluation

## Configuration
- Original Tencent checkpoint revision `a132ea1882f9787da1471b8dc01e9df801d59fed`; 27 files and 15,077,805,763 bytes integrity-verified.
- Official source revision `3744e42bc8dee275a18905ac76632b5a3c290d4e`. CPU-only, BF16 compute with 631 in-memory INT4 matrices, 545 raw tensors, one tied alias; all 1,176 learned checkpoint tensors consumed, no missing tensors.
- 1920 ms source chunks, default argmax for Mandarin, WRITE threshold 0.2 for Japanese and Korean. All 3 examples completed EOS.
- Same generated speech tokens for each decoder variant, seed 0. Official CosyVoice3 decoding; no replacement translator or externally synthesized output. Neutral = no speaker embedding or acoustic prompt. Female/male reference variants use a synthetic Flite prompt rather than a real benchmark speaker. Those are an experimental decoder comparison, not the default source-speaker pipeline.
- Independent ASR: faster-whisper-tiny, English. Its transcription is a rough intelligibility check, not human listening or a voice quality rating.
- Source: Google FLEURS, CC BY 4.0, revision 70bb2e84b976b7e960aa89f1c648e09c59f894dd; https://huggingface.co/datasets/google/fleurs . Natural audio only; neutral output or synthetic voice prompts prevent reproducing benchmark speaker timbre.

## Translation accuracy

### cmn_natural
Dataset config: cmn_hans_cn; sentence ID: 1805; recording: 10112798408996336578.wav.
- Input: Scotturb 403 路公共汽车定期发车前往辛特拉 (Sintra)，在罗卡角停靠。
- Reference: Scotturb Bus 403 travels regularly to Sintra, stopping at Cabo da Roca.
- Model: For the 403 bus route, buses depart regularly to New Delhi, and stop at the corner of the road.
- Source: 7.62s; generated speech: 7.32s; 183 speech tokens; warm thinker/talker: 195.5s.

### ja_natural
Dataset config: ja_jp; sentence ID: 1731; recording: 10203675650837159328.wav.
- Input: 群島や湖では、必ずしもヨットは必要ありません。
- Reference: In the archipelagos and lakes you do not necessarily need a yacht.
- Model: At the Guntoya Lake, you don’t necessarily need a yacht.
- Source: 6.96s; generated speech: 3.84s; 96 speech tokens; warm thinker/talker: 208.1s.

### ko_natural
Dataset config: ko_kr; sentence ID: 1959; recording: 10162998993480425742.wav.
- Input: 그래도 관계자의 조언을 듣고 모든 표지판을 지키고, 안전 경고에 세심한 주의를 기울여야 합니다.
- Reference: Still, take advice from authorities, obey all signs, and pay close attention to safety warnings.
- Model: Still, after listening to the staff's advice, all the signs were put up, and we need to pay close attention to safety warnings.
- Source: 7.02s; generated speech: 7.84s; 196 speech tokens; warm thinker/talker: 305.1s.

Chinese: serious place-name errors (Sintra became New Delhi, Cabo da Roca became a road corner). Japanese: archipelagos and lakes misinterpreted as a specific lake; yacht negation preserved. Korean: safety message largely retained, but obey signs became all signs were put up. These are translation errors, not just decoder quality issues.

## Audio measurements
| Variant | Duration | Peak | Low amplitude (<0.005) | Clipped | Decoder process | Independent ASR |
|---|---:|---:|---:|---:|---:|---|
| cmn_natural_neutral_10 | 7.32s | 0.970 | 22.3% | 0.00% | 36.1s | For the 403 bus route, buses depart regularly to New Delhi and stop at the corner of the road. |
| cmn_natural_neutral_5 | 7.32s | 0.990 | 24.8% | 0.00% | 34.0s | For the 403 bus route, buses depart regularly to New Delhi and stop at the corner of the road. |
| cmn_natural_synthetic_female_10 | 7.32s | 0.834 | 32.4% | 0.00% | 64.1s | for the 403 bus route, buses depart regularly to New Delhi, and stop at the corner of the road. |
| cmn_natural_synthetic_male_10 | 7.32s | 0.472 | 34.9% | 0.00% | 50.1s | full the 403 bus route, buses depart regularly to New Delhi, and stop at the corner of the road. |
| ja_natural_neutral_10 | 3.84s | 0.896 | 13.1% | 0.00% | 28.2s | At the gun toy lake, you don't necessarily need a yacht. |
| ja_natural_neutral_5 | 3.84s | 0.908 | 13.0% | 0.00% | 28.2s | At the gun toy lake, you don't necessarily need a yacht. |
| ko_natural_neutral_10 | 7.84s | 0.446 | 22.9% | 0.00% | 40.1s | Still, after listening to the staff's advice, all the signs were put up, then we need to pay close attention to safety warnings. |
| ko_natural_neutral_5 | 7.84s | 0.415 | 26.0% | 0.00% | 30.0s | Still, after listening to the staff's advice, all the signs were put up, then we need to pay close attention to safety warnings. |

## Recommendation and limitations
- Neutral 10-step is the first variant to listen to: clear independent ASR and no clipping, with lower low-amplitude fraction than neutral 5-step on Chinese and Korean. The Japanese pair is effectively tied. Synthetic female conditioning retained the same words; synthetic male conditioning showed a small ASR error on the initial word. Do not treat amplitude as an objective naturalness score.
- Five and ten steps decode the same tokens, so translation errors remain. Actual human A/B preference is needed to rank naturalness. INT4 CPU tests may differ from official GPU BF16.
- Warm thinker/talker averaged about 32.8 seconds of compute/wall time per second of source for these three samples, excluding decoder; not realtime. A 120-second dialogue would require roughly an hour or more of CPU inference on this setup, plus additional decoding. No two-minute dialogue was completed in this run.
- Three short sentences are not a representative translation benchmark. No Hindi or English-to-English mode tested, as neither is officially supported.
