# Corrective translation / TTS retests (Kaggle interactive GPU)

`translation_retest.py` is the actual runnable adapter. It was syntax-checked and the six exact prior Mandarin source WAVs were independently SHA-256 rechecked against their recorded manifest before publication. **No GPU result is represented as newly completed by this source publication.** Launch this in a Kaggle notebook with Internet and a T4 GPU (interactive session, not batch). Use separate virtual environments for the incompatible Transformers versions. Keep exact model and source revisions recorded by the script.

## 0. Restore the original six Mandarin inputs from the verified archive

From the repository root, use Python to read only the original Mandarin speech fixtures from their existing archive volumes. Do not regenerate them:

```bash
export WORK=/kaggle/working/translation-retests
mkdir -p "$WORK/fixtures"
python - <<'PY'
from pathlib import Path
import json,hashlib,zipfile,os
src=Path("evidence/matched-heart-and-mandarin")
dest=Path(os.environ["WORK"])/"fixtures"
manifest=json.loads((src/"translation/mandarin_manifest.json").read_text())
wanted={r["filename"]:r["sha256"] for r in manifest}
assert len(wanted)==6
for zpath in sorted(src.glob("audio-*.zip")):
    with zipfile.ZipFile(zpath) as z:
        for n in z.namelist():
            name=Path(n).name
            if name in wanted:
                b=z.read(n); assert hashlib.sha256(b).hexdigest()==wanted[name],name
                (dest/name).write_bytes(b)
for name,digest in wanted.items():
    assert hashlib.sha256((dest/name).read_bytes()).hexdigest()==digest
(dest/"mandarin_manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
print("Verified all six original WAVs.")
PY
```

## 1. SeamlessM4T-v2 native audio translation

The original FP16 model at exact revision `a9a2b5db56668902d716030f9b6c50ca7ae993b4` on T4 used genuine audio input and native waveform generation with speaker 0. Its previous output missed text endings. The corrective test preserves the input, explicitly compares speaker 0 and 2 (IDs, not inferred gender), collects native translated text tokens and output unit tokens + actual waveform length, and optionally compares prior default text generation against bounded beam4. It checks official publisher hashes for the checkpoint files and stops if any learned component is missing/mismatched.

```bash
python -m pip install -q uv
uv venv --seed --python 3.11 "$WORK/m4t-venv"
P="$WORK/m4t-venv/bin/python"
"$P" -m pip install torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cu124
"$P" -m pip install transformers==4.51.3 accelerate==1.6.0 sentencepiece protobuf scipy soundfile huggingface_hub
"$P" -c 'import torch; assert torch.cuda.is_available(); print(torch.cuda.get_device_name(0))'
"$P" reproducibility/retests/translation_retest.py m4t --fixtures "$WORK/fixtures" --out "$WORK/m4t-results" --cache-dir /kaggle/temp/m4t-hf-cache --quality-pass
```

Default-only runs 12 outputs, `--quality-pass` runs 24. For each sample, preserve source SHA, model text/token IDs, original FLOAT WAV and acoustic timing. Factual quality is not equivalent to output waveform validity. Review faucet OFF, 2 L/min, 20 L/10 min and omitted final sentences. Native output is not forced to exactly 120 s.

## 2. Chatterbox Multilingual V3 (text-to-speech only)

The old first-two-turn voice test was called V3, but its original precise selector and checkpoint manifest were not archived. The publisher's default is legacy V2, so the new code explicitly calls `from_local(..., t3_model="v3")` from pinned model weights and source. It reuses the exact original first English and Hindi text inputs, explicitly selects the matching language ID, keeps the official built-in speaker condition unchanged, compares default CFG 0.5 against 0.3 (English pacing) and 0.0 (Hindi accent mitigation), and keeps exaggeration/seed/other settings fixed. This is TTS; it is not conversational or translation intelligence.

Run after the M4T subprocess has released GPU memory. Use the source Git pin and Perth Git pin as direct URLs so the runner validates installed provenance. Do not create a dummy watermark class or alter the generated waveform.

```bash
uv venv --seed --python 3.11 "$WORK/chatterbox-venv"
P="$WORK/chatterbox-venv/bin/python"
"$P" -m pip install torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cu124
"$P" -m pip install numpy==1.26.4 librosa==0.11.0 s3tokenizer transformers==5.2.0 diffusers==0.29.0 conformer==0.3.2 safetensors==0.5.3 spacy-pkuseg pykakasi==2.3.0 pyloudnorm omegaconf soundfile huggingface_hub
"$P" -m pip install 'git+https://github.com/resemble-ai/Perth.git@ff1c8ac55a976971245cdd53c18d6131ca00d993'
"$P" -m pip install --no-deps 'git+https://github.com/resemble-ai/chatterbox.git@cc812d31d4a9b05452a1b906b086f5417a4cbd4a'
"$P" -c 'import torch; assert torch.cuda.is_available(); print(torch.cuda.get_device_name(0))'
"$P" reproducibility/retests/translation_retest.py chatterbox --out "$WORK/chatterbox-results" --cache-dir /kaggle/temp/chatterbox-hf-cache
```

The official model snapshot revision is `5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18` and the model selector resolves `t3_mtl23ls_v3.safetensors`; the source's original S3Gen and built-in Perth watermarker are retained. Four samples are expected, each independently logged with numeric watermark detection output. An undetected watermark should be reported as a detector miss, not repaired by changing or removing it. Native WAVs are exact saved float waveforms.

## Independent validation and publication

- Read each folder's `results.json`, `configuration.json`, `checkpoint-manifest.json`, and individual sample metadata. Check counts and original SHA, no silence/non-finite samples, durations and clipping diagnostics, no hidden audio conversion. Preserve partial successes if interrupted.
- Run independent multilingual ASR on each WAV (same settings for all, e.g. official multilingual Whisper small/large-v3, fixed English target for M4T and correct EN/HI for Chatterbox). Save ASR as a separate field, not as model-emitted text. A valid WAV or high lexical overlap does not prove naturalness or semantic correctness.
- For M4T, compare speaker IDs on identical tokens/translation quality. For Chatterbox, compare default vs controlled settings on exact source text, check names, numerals and pronunciation. Collect blind human voice preference before claiming a naturalness winner.
- Publish raw native WAV evidence, source labels, settings, ASR and verdict only after actual inference; listening MP3 copies may be made separately. Do not redistribute model weights, credentials or private recordings. Existing model results remain historical.

Official sources: [M4T model](https://huggingface.co/facebook/seamless-m4t-v2-large), [Transformers v4.51.3 source](https://github.com/huggingface/transformers/blob/v4.51.3/src/transformers/models/seamless_m4t_v2/modeling_seamless_m4t_v2.py), [Chatterbox pinned source](https://github.com/resemble-ai/chatterbox/blob/cc812d31d4a9b05452a1b906b086f5417a4cbd4a/src/chatterbox/mtl_tts.py), [Chatterbox pinned snapshot](https://huggingface.co/ResembleAI/chatterbox/tree/5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18), [Perth pinned source](https://github.com/resemble-ai/Perth/tree/ff1c8ac55a976971245cdd53c18d6131ca00d993).
