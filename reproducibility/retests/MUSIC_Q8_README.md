# Original music Q8 retest runner (no GPU run performed during preparation)

This is a prepared **interactive Kaggle** script. Six matched original songs were selected directly from the published original input metadata. The baseline seed is 28301. Flash targets 30 seconds and the exact original EN, HI, JA, ES captions and lyrics; the default explicit language selector is documented by the audio.cpp API. YuE2 uses Q8 main + the same F16 VAE, its native duration, exact EN/ZH lyrics/captions, and the publisher's full symbolic planning route.

## Run in interactive Kaggle (T4 GPU, Internet enabled)

Upload `music_q8_retest.py` as a private input or place it in a notebook cell. Use a writable copy (for example `/kaggle/working/music_q8_retest.py`) and run these separately in *interactive* cells, not a submitted batch job.

```python
# CPU-only static gate, no download or GPU inference.
!python /kaggle/working/music_q8_retest.py --validate-only
# First family only; archive after each completed case.
!python /kaggle/working/music_q8_retest.py --family flash
# Only after Flash server has stopped:
!python /kaggle/working/music_q8_retest.py --family yue2
```

For a single case, append `--language en` (or a supported language in that family). Existing success is skipped only if request, WAV and recorded generated artifact hashes verify. If a prior successful case has mismatched provenance, the runner refuses overwrite; select a fresh `--out /kaggle/working/music_q8_retest_02`.

- `--flash-language auto` isolates Flash precision change from explicit language selection (separate case folders), preserving prior automatic mode.
- `--yue2-cot off` isolates the precision change in YuE2 (separate case folders). Baseline is Q4 cot off; default test changes both Q8 precision and cot=full. Do not overclaim single-variable causality.
- `--delete-weights-after` is optional and deletes only this runner's newly downloaded dedicated model folder after its server stops, never results. By default retains cache for further testing.
- `--timeout 1800` can be adjusted for slower native full-length YuE2. No CPU or alternate model fallback.

## Output preservation

`/kaggle/working/music_q8_retest/cases/<case-name>/input.json` contains exact supplied prompt, original lyrics, actual request, seed, original model and SHA and new model hashes. `native.wav` is the unmodified PCM16 48k stereo WAV returned by the pinned local model; no normalization, pitch shifts, synthetic replacement or appended audio. `metrics.json` records wall time, server timing, waveform duration/RMS/peak/near-fullscale, SHA-256, sampled GPU memory, prior baseline data, and generated-artifact metadata. Model-native ABC/other returned artifacts are stored if emitted. Each completed or explicitly failed case gets its independent `<case-name>.zip` in the root, tested by CRC, plus updated `summary.json`. Download each case archive immediately before moving on. No weights, intermediate tensors, credential values or server logs included; temporary logs are not public evidence by default. Old benchmark results unchanged.

Waveform validation does not prove song quality; compare raw recordings by listening and independent ASR. This preparation contains no new generated WAV, no model runs, and no predicted final quality claims.

## Checkpoint pinning

- Flash Q8, same repository revision as prior Q4: [pinned HF model metadata](https://huggingface.co/api/models/audio-cpp/ACE-Music-V1-Flash-GGUF/revision/61ee69f3f79198fad2618a53cb94059f6c5697f7?blobs=true), 6,772,988,896 bytes; SHA-256 `3b4269826d5229b4a7dfa0dabc31fed0a88217a99372372e7e0062f343fba2c6`.
- YuE2 Q8, same revision as prior Q4: [pinned HF model metadata](https://huggingface.co/api/models/audio-cpp/Yue2-3B-GGUF/revision/d4cc8d8747278ddc5fc702d54ceb577c6a36e0cb?blobs=true), 4,264,195,616 bytes; SHA-256 `52be345b5155bf9ef0b2411e7df8d1d2b8e13b6d977a2f70c35612ec69b1f591`. F16 VAE and four required sidecars all individually pinned. Sidecar SHA-256 verified against the exact revision bytes and Git blob SHA1.
- Release asset sizes and SHA-256 were verified from the [v0.9.9 GitHub release API](https://api.github.com/repos/0xShug0/audio.cpp/releases/tags/v0.9.9). No latest or unverified weights used. Downloads are checked against expected exact byte count and SHA-256 before load. 
- Implementation documentation: [Flash v0.9.9](https://github.com/0xShug0/audio.cpp/blob/v0.9.9/docs/models/ace_music.md), [YuE2 v0.9.9](https://github.com/0xShug0/audio.cpp/blob/v0.9.9/docs/models/yue2.md), [API contract](https://github.com/0xShug0/audio.cpp/blob/v0.9.9/app/server/api.md#schema-taskrequest), [official YuE2](https://huggingface.co/m-a-p/YuE2-3B).
