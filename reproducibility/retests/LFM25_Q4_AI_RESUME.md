# LFM2.5 Q4_0 AI continuation runner

The original 109.18 seconds (sections 01–03) remain unchanged in [verified partial commit](https://github.com/darksarkar28-boop/new-order/commit/34eca47f38cf4380fa533a2e822f35f4d8fe2dee). The original publisher audio tokenizer exhausted a memory slot in turn 03. The new runner starts at **04**, never re-infers 01–03, uses the same four Q4_0 files and publisher runner revision by exact file hashes, and resumes the remaining actual audio-only source prompts. Context increases from 8192 to 16384; CPU limited to 3 generation/batch threads, fixed 1731 seed and no GPU subscription/weight substitution. New session state begins at 04 due the prior runtime failure. It resets only after a native terminal failure or interrupted process. Optional prompts 07–12 are only used when all six core prompts were attempted and verified native total is still below 165 seconds.

On writable Linux x64 or Kaggle CPU (Internet enabled):

```bash
python /kaggle/temp/lfm25_q4_ai_resume.py --out /kaggle/working/lfm25_q4_ai_cont --cache /kaggle/temp/lfm25_q4_ai_cache --threads 3 --context 16384
```

The script requires only Python standard library. It fetches and verifies the exact shared prompt manifest, actual source WAV hashes, original three archived native WAV Git hashes/sample counts, Q4_0 main, projector, tokenizer, vocoder and the publisher's official x86_64 server. It will fail if no proper assets or GPU/CPU resources are available. It uses loopback server interleaved native SSE; the emitted text is saved independently from actual audio. No TTS, no speaker synthesis, no padding/time stretch. New per-prompt WAVs, model text, durations, timing, raw PCM checksums, status, logs and optional direct MP3 are in `OUT/new/`. Combined native WAV and optional MP3 in `OUT/` preserve every actual raw native PCM sample in prompt order. Checkpoint ZIP next to OUT is replaced after each completed/partial turn; final ZIP also generated. Original prior files remain in the pinned GitHub archive and are not duplicated into ZIP. If ffmpeg is unavailable raw WAVs are still generated.

Resume using the same output/cache paths to reuse existing verified outputs and weights; completed previous native turns are skipped, and durable interrupted native acoustic chunks are salvaged rather than generated twice. A fresh environment can start again at 04 from the GitHub archive, never from 01. Upload each checkpoint immediately before workspace reset. No artifacts/models are uploaded automatically by the runner. Inspect actual terminal reasons and independent ASR; a prior partial turn is not retroactively marked complete.

**Validation:** AST parse and Python compile passed in a read-only replacement environment. New GPU/CPU inference has not been run with this continuation script. The actual underlying Q4_0 native command and protocol already produced the three original verified WAV outputs.
