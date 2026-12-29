# Music corrective retest — Flash Q8 and YuE2 Q8, December 29

These six native model-generated original songs were recovered and checked from the completed corrective GPU runs. **No generation, protected song retrieval, or synthetic music substitution occurred in this audit.** The songs use the same original lyrics and descriptive caption as the earlier Q4 cases; the corrective records additionally state the seed used. Exact request SHA-256 and original WAV SHA-256 were recomputed and match the saved records. Earlier Q4 input captions/lyrics and stored WAV identity were checked against the published original inventory. Native outputs are unedited; GitHub offers directly playable 48 kHz stereo MP3 listening copies, encoded from each native WAV without gain/tempo/pitch adjustment. MP3 may introduce codec padding. Original WAV identity is retained in each case JSON.

## Actual settings and scope

- **ACE Music V1 Flash Q8_0:** exact same original language caption and lyrics, 30-second target, 15 inference steps, explicit language code. Four supported languages tested: en, es, hi, ja.
- **YuE2-3B Q8_0 main + F16 VAE:** same original lyrics and caption supplied in native lyrics/style roles, full chain-of-thought score workflow (runtime option `cot: full`), 8 inference steps. No forced duration: English and Mandarin native lengths retained. Original runtime metadata confirms both produced a score artifact; the ABC score contents are not distributed.
- Both were run using pinned audio.cpp v0.9.9 CUDA runtime; checkpoint sizes/revisions, inference config and memory readings are in each case JSON.
- Different precision and changed request options are confounded. Do **not** treat these as a precision-only controlled comparison or a new music-quality winner. A supplemental ordinary-speech ASR diagnostic now covers all six outputs (below). It is not a validated singing recognizer, blind listening, or human pronunciation assessment.

## Verified output summary

| Model case | Language | Earlier duration / wall (s) | Corrective duration / wall (s) | Near-full-scale samples / actual rails | Estimated true peak | Direct listening output | Exact request and verification |
|---|---|---:|---:|---:|---:|---|---|
| flash_q8_explicit_en | English | 30.000 / 34.10 | 30.000 / 38.23 | 211 / 72 | +0.1 dBTP | [New Q8 output](../../audio/music/corrective-q8/flash_q8_explicit_en.mp3) · [Old Q4 output](https://github.com/darksarkar28-boop/new-order/blob/main/audio/music/flash_en.mp3) | [JSON evidence](music-q8-cases/flash_q8_explicit_en.json) |
| flash_q8_explicit_es | Spanish | 30.000 / 32.86 | 30.000 / 34.67 | 3 / 1 | +1.3 dBTP | [New Q8 output](../../audio/music/corrective-q8/flash_q8_explicit_es.mp3) · [Old Q4 output](https://github.com/darksarkar28-boop/new-order/blob/main/audio/music/flash_es.mp3) | [JSON evidence](music-q8-cases/flash_q8_explicit_es.json) |
| flash_q8_explicit_hi | Hindi | 30.000 / 31.28 | 29.880 / 36.19 | 2 / 2 | +2.3 dBTP | [New Q8 output](../../audio/music/corrective-q8/flash_q8_explicit_hi.mp3) · [Old Q4 output](https://github.com/darksarkar28-boop/new-order/blob/main/audio/music/flash_hi.mp3) | [JSON evidence](music-q8-cases/flash_q8_explicit_hi.json) |
| flash_q8_explicit_ja | Japanese | 30.000 / 31.71 | 30.000 / 36.17 | 0 / 0 | -0.5 dBTP | [New Q8 output](../../audio/music/corrective-q8/flash_q8_explicit_ja.mp3) · [Old Q4 output](https://github.com/darksarkar28-boop/new-order/blob/main/audio/music/flash_ja.mp3) | [JSON evidence](music-q8-cases/flash_q8_explicit_ja.json) |
| yue2_q8_cot_full_en | English | 118.599 / 148.89 | 59.879 / 54.17 | 27 / 27 | +0.0 dBTP | [New Q8 output](../../audio/music/corrective-q8/yue2_q8_cot_full_en.mp3) · [Old Q4 output](https://github.com/darksarkar28-boop/new-order/blob/main/audio/music/yue2_en.mp3) | [JSON evidence](music-q8-cases/yue2_q8_cot_full_en.json) |
| yue2_q8_cot_full_zh | Mandarin Chinese | 58.479 / 65.18 | 49.959 / 45.68 | 0 / 0 | -2.1 dBTP | [New Q8 output](../../audio/music/corrective-q8/yue2_q8_cot_full_zh.mp3) · [Old Q4 output](https://github.com/darksarkar28-boop/new-order/blob/main/audio/music/yue2_zh.mp3) | [JSON evidence](music-q8-cases/yue2_q8_cot_full_zh.json) |

All 6/6 recovered output WAVs are non-silent, finite, 48 kHz stereo PCM16, and byte-exact against saved SHA-256. Flash Hindi returned 29.880 s (not exactly 30.000 s); retained as-is. Sample counts are individual left/right PCM samples, not a count of audible distortion events; true peaks are FFmpeg estimates. The YuE2 outputs are native duration, not artificially padded/cut. The old English YuE2 output was substantially longer; do not compare speed without accounting for length.

## Per-case original input and native output

### flash_q8_explicit_en — English

**Input caption/style:** English lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Original lyrics supplied (exact):**

~~~~text
[Verse]
Rain taps softly on my window
Amber lights bloom down the lane
I fold the day into a paper boat
And send my little worries with the rain
[Chorus]
Tomorrow brings a new blue morning
I will start with gentle hope
~~~~

**Actual native request**: seed `28301`; options `{"duration_sec": 30, "num_inference_steps": 15, "language": "en"}`; request SHA-256 `34f7f8945c0e5b279090a860931dacc5e4d5e56d4f18013abbd05d2620c1ecce`. Full exact request and original model provenance: [JSON](music-q8-cases/flash_q8_explicit_en.json).

**Output:** [Listen to actual Q8 native waveform copy](../../audio/music/corrective-q8/flash_q8_explicit_en.mp3) (30.000 seconds), [original Q4 listening output](https://github.com/darksarkar28-boop/new-order/blob/main/audio/music/flash_en.mp3). Original recovered Q8 WAV SHA-256 `930dac42c39ecddf25a1dcab735e65bc01d0331c81ac48f4ca12f1089259341e`. See the supplemental forced-language speech-ASR diagnostic below; it is not verified sung-lyric transcription.

### flash_q8_explicit_es — Spanish

**Input caption/style:** Spanish lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Original lyrics supplied (exact):**

~~~~text
[Verse]
La lluvia golpea mi ventana
La calle brilla de color miel
Doblo un barco con papel
Y dejo mis dudas correr
[Chorus]
Mañana habrá un cielo nuevo
Con esperanza volveré
~~~~

**Actual native request**: seed `28301`; options `{"duration_sec": 30, "num_inference_steps": 15, "language": "es"}`; request SHA-256 `338819a4e53091d9235aaad8ffebffe543fff06e797a6799a33c887d6ee0861f`. Full exact request and original model provenance: [JSON](music-q8-cases/flash_q8_explicit_es.json).

**Output:** [Listen to actual Q8 native waveform copy](../../audio/music/corrective-q8/flash_q8_explicit_es.mp3) (30.000 seconds), [original Q4 listening output](https://github.com/darksarkar28-boop/new-order/blob/main/audio/music/flash_es.mp3). Original recovered Q8 WAV SHA-256 `493fc4d817af457c0527a4f8faaad1cc6dccde460e22f575929a3173d169c5a5`. See the supplemental forced-language speech-ASR diagnostic below; it is not verified sung-lyric transcription.

### flash_q8_explicit_hi — Hindi

**Input caption/style:** Hindi lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Original lyrics supplied (exact):**

~~~~text
[Verse]
खिड़की पर बारिश की बूंदें
गली में जलते पीले दीप
कागज़ की नाव बनाकर मैंने
चिंता भेजी पानी के बीच
[Chorus]
कल फिर नई सुबह आएगी
मन में उम्मीद जगाएगी
~~~~

**Actual native request**: seed `28301`; options `{"duration_sec": 30, "num_inference_steps": 15, "language": "hi"}`; request SHA-256 `26b7c285cd6d554fefeac49f6eabbc3271381994bafb1e367f205f04ff7b3193`. Full exact request and original model provenance: [JSON](music-q8-cases/flash_q8_explicit_hi.json).

**Output:** [Listen to actual Q8 native waveform copy](../../audio/music/corrective-q8/flash_q8_explicit_hi.mp3) (29.880 seconds), [original Q4 listening output](https://github.com/darksarkar28-boop/new-order/blob/main/audio/music/flash_hi.mp3). Original recovered Q8 WAV SHA-256 `8ddb2ae654d75d2e714d37a7fe3595f0fb6e972bf9692ca777a4b970214da8c3`. See the supplemental forced-language speech-ASR diagnostic below; it is not verified sung-lyric transcription.

### flash_q8_explicit_ja — Japanese

**Input caption/style:** Japanese lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Original lyrics supplied (exact):**

~~~~text
[Verse]
窓をたたく雨の音
路地にともる琥珀色
紙の舟に願いをのせ
小さな悩みを流して
[Chorus]
明日は新しい朝が来る
心に希望を咲かせよう
~~~~

**Actual native request**: seed `28301`; options `{"duration_sec": 30, "num_inference_steps": 15, "language": "ja"}`; request SHA-256 `233ee37db0202bf6ec8514fed0c8c7bb1ac392024211134345354b9e0f48479a`. Full exact request and original model provenance: [JSON](music-q8-cases/flash_q8_explicit_ja.json).

**Output:** [Listen to actual Q8 native waveform copy](../../audio/music/corrective-q8/flash_q8_explicit_ja.mp3) (30.000 seconds), [original Q4 listening output](https://github.com/darksarkar28-boop/new-order/blob/main/audio/music/flash_ja.mp3). Original recovered Q8 WAV SHA-256 `87bdbf42bb1a476c818e5636498ad67378c4e21647d77dca12c61b15add6645b`. See the supplemental forced-language speech-ASR diagnostic below; it is not verified sung-lyric transcription.

### yue2_q8_cot_full_en — English

**Input caption/style:** English lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Original lyrics supplied (exact):**

~~~~text
[Verse]
Rain taps softly on my window
Amber lights bloom down the lane
I fold the day into a paper boat
And send my little worries with the rain
[Chorus]
Tomorrow brings a new blue morning
I will start with gentle hope
~~~~

**Actual native request**: seed `28301`; options `{"style": "English lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.", "cot": "full", "num_inference_steps": 8}`; request SHA-256 `c9ce20229dd04c6aeab6f69739a0268c0d61060e7a8fa8797c15660204b47576`. Full exact request and original model provenance: [JSON](music-q8-cases/yue2_q8_cot_full_en.json).

**Output:** [Listen to actual Q8 native waveform copy](../../audio/music/corrective-q8/yue2_q8_cot_full_en.mp3) (59.879 seconds), [original Q4 listening output](https://github.com/darksarkar28-boop/new-order/blob/main/audio/music/yue2_en.mp3). Original recovered Q8 WAV SHA-256 `7545b5408c5313db09ff1011e5020d020915d1bec373dd68077f629dc98b84b8`. See the supplemental forced-language speech-ASR diagnostic below; it is not verified sung-lyric transcription.

### yue2_q8_cot_full_zh — Mandarin Chinese

**Input caption/style:** Mandarin Chinese lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.

**Original lyrics supplied (exact):**

~~~~text
[Verse]
雨滴轻轻敲着窗
小巷灯火泛金黄
折只纸船放水上
让烦恼随流水远航
[Chorus]
明天又是新的晨光
把微笑种在心房
~~~~

**Actual native request**: seed `28301`; options `{"style": "Mandarin Chinese lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.", "cot": "full", "num_inference_steps": 8}`; request SHA-256 `1eb158121473d6e983702e21e82a7c6041f2fecedd829e2f5e4fe2447853b2b3`. Full exact request and original model provenance: [JSON](music-q8-cases/yue2_q8_cot_full_zh.json).

**Output:** [Listen to actual Q8 native waveform copy](../../audio/music/corrective-q8/yue2_q8_cot_full_zh.mp3) (49.959 seconds), [original Q4 listening output](https://github.com/darksarkar28-boop/new-order/blob/main/audio/music/yue2_zh.mp3). Original recovered Q8 WAV SHA-256 `8d9e7d453282658e3179ce99226199a2db122ad64376b40b5a9bd56dadb4ca54`. See the supplemental forced-language speech-ASR diagnostic below; it is not verified sung-lyric transcription.

## Supplemental independent ordinary-speech ASR (diagnostic only)

[Complete raw ASR text, segments, references and input WAV SHA-256](music-q8-diagnostic-asr.json). The exact native lossless WAVs were decoded to mono 16 kHz only for the recognizer, then processed using multilingual faster-whisper tiny, CPU INT8, with explicit language matching the request, beam 5, no prior-text conditioning and no VAD. This did not modify the output recordings. The edit ratio is Unicode-normalized, casefolded full-reference character distance after removing verse tags, punctuation and spaces; it may exceed 100% for repetitions or mismatched scripts, and valid lyric repeats/omissions also change it.

| Case | Ordinary-speech ASR character edit ratio vs entire original lyric | Observed text caveat |
|---|---:|---|
| Flash English | 41.4% | Recognized verse fragments; chorus not confidently transcribed. |
| Flash Spanish | 27.3% | Recognizer approximates several Spanish lyric words and includes garbled fragments. |
| Flash Hindi | 109.3% | Romanized/incorrect recognition; no faithful Hindi singing established. |
| Flash Japanese | 54.5% | Mixed accurate and garbled Japanese fragments. |
| YuE2 English | 13.6% | Recognizer recovered full verse and chorus with several changed words. |
| YuE2 Mandarin | 111.4% | Repeated/interspersed vocal sounds and garbled fragments; no faithful Mandarin singing established. |

These ratios measure the tiny speech recognizer's disagreement, not human pronunciation or musical quality. Do not compare against earlier larger Whisper/stem audits as a controlled improvement. No human listening votes have been collected. YuE2 English merits further listening; Mandarin and Hindi in particular require fluent human evaluation.

## What remains

Use original lossless files with level-matched, blinded quality evaluation plus independent singing-lyric transcription, ideally by fluent listeners in each language. Neural aesthetics/ASR should be labeled predictions and not human scores. This output archive alone establishes native generation and waveform integrity, not subjective superiority.
