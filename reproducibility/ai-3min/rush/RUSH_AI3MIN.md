# Rush M1: ~3-minute English AI presentation on Kaggle GPU
This is the previously GPU-tested experimental **M1 v0.3.0 compatibility route**, not advertised Rush v1.9 and not demonstrated live duplex. Uses published 12.5 Hz audio path, strictly loaded actual M1 audio and thinker LoRAs/connector, exact 5M hidden-state bridge injecting into documented Qwen3-TTS Ryan native talker. The Ryan float32 talker corrects prior T4 FP16 codec sampling failure. No plain TTS fallback. M1 text and audio are generated from exact spoken prompts, retaining prior section text and audio embeddings across thinker calls. English only; Hindi and Bengali not documented/tested here.

## Run on Kaggle
Enable a compatible NVIDIA GPU and internet for public pinned model revisions. Do not share credentials. Use a new run directory. Kaggle system Python venv ensurepip previously failed, so seed via uv:
```bash
python -m pip install uv
python -m uv venv --seed --system-site-packages /kaggle/working/rush_ai3m_venv
/kaggle/working/rush_ai3m_venv/bin/python -c 'import torch; assert torch.cuda.is_available(); print(torch.__version__,torch.cuda.get_device_name(0))'
# If unavailable, install PyTorch wheel matched to accelerator/driver; previous verified recipe used torch 2.9.1, torchvision 0.24.1, torchaudio 2.9.1 cu128.
```
Use a pinned checkout of the repository commit containing this runner and the shared inputs manifest and archive; do not use a moving main ref for a published benchmark:
```bash
python reproducibility/ai-3min/rush/rush_ai3min.py \
 --manifest reports/ai-3min/inputs/prompts.json \
 --input-zip reports/ai-3min/inputs/prompts.zip \
 --venv-python /kaggle/working/rush_ai3m_venv/bin/python \
 --work-dir /kaggle/working/rush_ai3m_work \
 --run-dir /kaggle/working/rush_ai3m_results
```
Alternatively substitute `--input-dir <directory containing prompt_01.wav ... prompt_12.wav>` for `--input-zip`. Every input must match the SHA256 and duration of the shared manifest. Script uses a dedicated work folder for model weights and verified source. Refuses existing run/work adapter folders, avoiding accidental overwrite. Uses separate GPU subprocesses sequentially to release model memory; encoder precomputes audio embeddings, thinker generates first six sections, talker generates native Ryan speech, then one new topic section at a time only if native output remains under 165 seconds. Core sections retained even if the output is over 205 seconds. The output duration is actually measured; no padding, repeats, hard truncation, tempo change or synthesis replacement. No independent ASR claimed. Earlier Kaggle 2-min Ryan verified; these new longer text/codec token caps and extended context require actual GPU verification.

## Output and backups
- `voice_compare/Ryan_reply_XX.wav`: genuine native waveform, original per-turn metrics and emitted text.
- `rush-m1-ryan-ai-native.wav`: exact PCM concatenation, validation of duration/hash/clipping.
- `rush-m1-ai-report.json`: actual measured native durations, latency, CUDA allocated bytes, bridge evidence, input hashes, number of sections.
- `checkpoint-turn-XX.zip`: full cumulative output archive with source prompt manifest, input WAVs, native output, metrics and actual audio/thinker hidden-state evidence preserved after every completed turn.
- `rush-m1-ai-final-latest.zip`: copy of most recent verified archive (download through Kaggle Output).
- `FAILED_OR_PARTIAL.txt`: error marker if the run failed; preserves prior archives.
Kaggle working files can vanish; export each completed-turn ZIP or save notebook output before ending the runtime. Checkpoint construction is local to Kaggle and does not by itself transfer data to ChatGPT. Do not claim completed 3-minute run unless actual report status is target_met.
