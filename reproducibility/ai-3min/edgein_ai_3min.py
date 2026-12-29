#!/usr/bin/env python3
"""Pinned EdgeIn audio-only AI presentation, Kaggle GPU.

The source PCM emitted by the native EdgeIn talker is never replaced, padded,
pitch-shifted, tempo-adjusted or repeated. The complete original input WAV,
model-native reply WAV, native text, and measurements are checkpointed per turn.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import pathlib
import shutil
import subprocess
import sys
import time
import traceback
import zipfile

SOURCE_REPO = "https://github.com/EdgeInstant/EdgeIn-Omni-2B.git"
SOURCE_COMMIT = "ce60d86f8f25127a1659fc9dfb05f5825c7750f4"
MODEL_REPO = "EdgeInstant/EdgeIn-Omni-2B"
MODEL_REVISION = "be129bcbf3248bd3144fd6fb69126ea74af5510c"
PIPELINE = "official EdgeInstant session.user(audio=...) -> session.respond(stream=False)"
OUTPUT_RATE = 24000
# Prior byte-verified release manifest, pinned by model revision. Included inline so only runner+requirements are required.
EMBEDDED_WEIGHT_MANIFEST_JSON = '{"files":[{"blobId":"3f8ba6ed58a1984994e0415d0cfc9e15fe884f61","rfilename":".gitattributes","size":1852},{"blobId":"b66a1b662a409c5e9efb8b2c1ba715b059064e52","rfilename":"BUILD.json","size":2880},{"blobId":"7cdbe0b482f604a06a0988dad8877ae8d9257f7d","rfilename":"LICENSE","size":20850},{"blobId":"c347eb5ec781d2702623e8e2b5923fa1a766a64d","rfilename":"LICENSE-CODE","size":11343},{"blobId":"023bdba8c46d37db3345219845710a77fcbbed4e","rfilename":"MD5SUMS","size":2414},{"blobId":"638b9b5eae5b2c8d298d2ec7bd76892c59318794","rfilename":"NOTICE","size":1238},{"blobId":"6b1a654e081cb43a144d186d782c1ecb1baac1bd","rfilename":"README.md","size":6096},{"blobId":"3fa28b5b69481ef5feff3b8b58ef37bfb8aa4bf2","rfilename":"README.zh-CN.md","size":5748},{"blobId":"ed0b3a35c9484a3fa201df65c872f7e0060dc65e","rfilename":"assets/architecture-en.png","size":68913},{"blobId":"23a68ddb111b8942adca2d7a8a3677ea4840d3c2","rfilename":"assets/architecture-zh.png","size":67828},{"blobId":"856ba2c59cb9f4f1e347843e447caaf515e0a5d6","lfs":{"pointerSize":131,"sha256":"e68e8478ca549e876df26da358fb0b741c268a8dd3ae5bd1d1670947274db4b8","size":212727},"rfilename":"assets/best-en.png","size":212727},{"blobId":"af6c47b7e3c82291ea9247cd57096306de498c5c","lfs":{"pointerSize":131,"sha256":"5c190287f6bf785bcd8391569bb20633dcca0a3d5b6a3e45f7f16a01b35101fd","size":207271},"rfilename":"assets/best-zh.png","size":207271},{"blobId":"50852341ef33a01e3a48fd6432a0df284d98a8ba","lfs":{"pointerSize":131,"sha256":"0d8cf11eeb99a8912603cd7af21468b7dd9cbaf87406e8e09a9e156c427aa452","size":141179},"rfilename":"assets/boards-en.png","size":141179},{"blobId":"8555e65c8d5063f88ca2a3849f89fe16060cf126","lfs":{"pointerSize":131,"sha256":"f396509b1aaaa19ca08547ef8875398ac7e4c86edb9f6e2897334799fb0c1c18","size":141447},"rfilename":"assets/boards-zh.png","size":141447},{"blobId":"1c23971d590c82a5b51776797ab56094b723e35d","lfs":{"pointerSize":131,"sha256":"6efbfbd4fe52357a2482c976adef853be4420e78478f2fb9ada0c66367f01362","size":159793},"rfilename":"assets/demo-cover.jpg","size":159793},{"blobId":"49e68ea1e29e01b0579f9cb880f2eb57e9b5247f","rfilename":"assets/duplex-en.png","size":61929},{"blobId":"811313a0de60ec6bb440c3a7cde240949522b4e8","rfilename":"assets/duplex-zh.png","size":62542},{"blobId":"e7e053bcf5baadc1f2a0974a9458f52884b5734d","rfilename":"assets/logo.png","size":58384},{"blobId":"0118bd696b8d5b947b3efb3222b0c480fc6d58b0","rfilename":"assets/wins-en.png","size":67993},{"blobId":"0d5f47c922511f24437624f0b04a17f485baea5f","rfilename":"assets/wins-zh.png","size":68788},{"blobId":"f0e4c843bf8e792f63763e415e0530cd981d7d4a","rfilename":"audio_model.py","size":5918},{"blobId":"dff1b04328fd640fd7b6b291b17d4eaa3b00b87a","rfilename":"chat_template.jinja","size":8107},{"blobId":"e88de52ad3a9b8174d1df7b15b5d5d2c7c6919b5","rfilename":"codec_edgeinstant.py","size":7621},{"blobId":"fac1c7385dd20311829d35be6e0d7562a3f0f5fa","rfilename":"codec_stream.py","size":6860},{"blobId":"a69ff16ed91c04466785b464d683661990051dc3","rfilename":"config.json","size":15244},{"blobId":"e3cdf2dbc3da04f6c3e5eb612366f76545a72efc","rfilename":"configuration_edgeinstant.py","size":2466},{"blobId":"daa7652bd1a9b43b2e4fa06740cf87b58dbde6a5","lfs":{"pointerSize":132,"sha256":"29d78f9161d9b743bbc88de7dc35938e30b7b40e88f9697d99dbbe9fe1fc5580","size":2392224},"rfilename":"decision.safetensors","size":2392224},{"blobId":"b2f7ba4d4cd2cb7d5b15c9ccc68cd82609a15dfe","rfilename":"generation_config.json","size":227},{"blobId":"8ed39680d90d989c35a3e308338a24875bafbc42","rfilename":"image_processor/preprocessor_config.json","size":443},{"blobId":"4d1c404976232b5065bb6ab00896979af446ca8f","rfilename":"image_processor/video_preprocessor_config.json","size":332},{"blobId":"ad108582b7be8c6aad065df09cf0a6e6990b5c95","rfilename":"media_inputs.py","size":7690},{"blobId":"9b9531331cd236671433a9caefc9ca1d05570a91","rfilename":"media_tokens.py","size":586},{"blobId":"44a3733d0090856a6aeb9b33541c4ea6e2fd2026","lfs":{"pointerSize":134,"sha256":"558ee0c1281cdec40f2b892812597e19a342ad55a15dfb554cf16a0b5f71dbae","size":870225372},"rfilename":"model-duplex.safetensors","size":870225372},{"blobId":"ad069d75038535492f11b128465d8eeb6302b6f1","lfs":{"pointerSize":135,"sha256":"23c577aaecb9c9631bd241aeb58b2869a9e2e9813572ccbf55b89efae79e4041","size":4426568504},"rfilename":"model-lm-0.safetensors","size":4426568504},{"blobId":"5a67eeae968585cd2b82f89ad166279f1d05d679","lfs":{"pointerSize":135,"sha256":"08cff746747fd92b114cb191dbbf00584c4f4c190ef22545e4868085ec3352b7","size":1538506268},"rfilename":"model-v2m-audio.safetensors","size":1538506268},{"blobId":"148a4e1ddb79f94d53d5830629e20e06536b0f42","rfilename":"model.safetensors.index.json","size":86525},{"blobId":"3d73f7d72d6311105ec4d903def764b900376d08","rfilename":"modeling_edgeinstant.py","size":12412},{"blobId":"f89fd8be0333c07a4a0d20d6c1eb7cb1211a7cbd","rfilename":"modeling_edgeinstant_duplex.py","size":2103},{"blobId":"93e645dcf903239d4823128755cea6d828ea4d82","rfilename":"preprocessor_config.json","size":315},{"blobId":"a52eabe8274e555b6ede5c90c300c6ba215aabbb","rfilename":"processing_edgeinstant.py","size":28650},{"blobId":"df2fea939f0742fa8715fb8538d5a07c4b1f721a","rfilename":"processor_config.json","size":186},{"blobId":"9afcd6a3457fafa3e50a1f0cbdf04d7100438ac1","rfilename":"requirements.txt","size":116},{"blobId":"684e5e945e2a0e3c916a286b3696403f5f27e632","rfilename":"talker_edgeinstant.py","size":7584},{"blobId":"5520bfd2dd834ce386c1312c410fa71af56db5ad","lfs":{"pointerSize":133,"sha256":"06b9509352d2af50381ab2247e083b80d32d5c0aba91c272ca9ff729b6a0e523","size":19989325},"rfilename":"tokenizer.json","size":19989325},{"blobId":"26b4fe2f15ad0a41c149ccddecf8b0880a5d43b7","rfilename":"tokenizer_config.json","size":1227},{"blobId":"c6807f3d8462e62600b331c51ea3a8a0b4599e4f","rfilename":"video_media.py","size":13955}],"repo":"EdgeInstant/EdgeIn-Omni-2B","revision":"be129bcbf3248bd3144fd6fb69126ea74af5510c","total":6859261475}'
P = pathlib.Path


def sha256(path):
    d = hashlib.sha256()
    with P(path).open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            d.update(block)
    return d.hexdigest()


def git_blob_sha1(path):
    p = P(path)
    d = hashlib.sha1(f"blob {p.stat().st_size}\0".encode())
    with p.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            d.update(block)
    return d.hexdigest()


def atomic_json(path, record):
    p = P(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp")
    with tmp.open("w", encoding="utf-8") as f:
        json.dump(record, f, indent=2, ensure_ascii=False, allow_nan=False)
        f.write("\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, p)


def run(args, **kwargs):
    return subprocess.run([str(x) for x in args], check=True, **kwargs)


def strict_zip(path, root, items):
    """Atomic ZIP, only explicitly enumerated benchmark evidence, no weights."""
    path, root = P(path), P(root)
    tmp = path.with_name(path.name + ".tmp")
    with zipfile.ZipFile(tmp, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=3) as z:
        for item in items:
            item = P(item)
            z.write(item, item.relative_to(root).as_posix())
    with zipfile.ZipFile(tmp) as z:
        bad = z.testzip()
        if bad:
            raise RuntimeError(f"Bad checkpoint member: {bad}")
    os.replace(tmp, path)
    return sha256(path)


def safe_unpack_inputs(archive, target, manifest):
    """The supplied fixture ZIP contains only the twelve expected flat WAVs."""
    a = P(archive)
    expected = {p["file"] for p in manifest["prompts"]}
    target = P(target)
    target.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(a) as z:
        present = {i.filename for i in z.infolist() if not i.is_dir()}
        if len(present) != len([i for i in z.infolist() if not i.is_dir()]):
            raise ValueError("Input ZIP contains duplicate file names")
        if present != expected:
            raise ValueError(f"Input ZIP does not match manifest; missing={sorted(expected-present)}, unexpected={sorted(present-expected)}")
        for name in sorted(expected):
            if P(name).name != name or not name.endswith(".wav"):
                raise ValueError(f"Unsafe/unexpected input member: {name}")
            with z.open(name) as src, (target / name).open("wb") as dst:
                shutil.copyfileobj(src, dst)
    return target


def input_manifest(path, inputs):
    import soundfile as sf
    import numpy as np
    d = json.loads(P(path).read_text(encoding="utf-8"))
    if d.get("schema") != "ai-speech-benchmark-inputs/v1" or d.get("language") != "en":
        raise ValueError("Expected exact shared English fixture manifest schema")
    prompts = d.get("prompts", [])
    if [x["id"] for x in prompts] != [f"{i:02d}" for i in range(1, 13)]:
        raise ValueError("Expected twelve ordered named English prompts")
    expected_files = set()
    for x in prompts:
        fname = x["file"]
        if fname != f"prompt_{x['id']}.wav" or fname in expected_files:
            raise ValueError(f"Unexpected or duplicate fixture name: {fname}")
        expected_files.add(fname)
        p = P(inputs) / fname
        if not isinstance(x.get("sha256"), str) or len(x["sha256"]) != 64:
            raise ValueError("Final fixture manifest with actual WAV SHA-256 required")
        if sha256(p) != x["sha256"]:
            raise ValueError(f"Source audio hash differs: {fname}")
        w, rate = sf.read(p, dtype="float32")
        if rate <= 0 or w.ndim != 1 or len(w) < rate * .2 or not np.isfinite(w).all():
            raise ValueError(f"Invalid mono audio: {fname}")
        if np.sqrt(np.mean(np.square(w.astype("float64")))) <= 1e-6:
            raise ValueError(f"Silent input: {fname}")
        declared = x.get("duration_sec")
        if declared is None or abs(float(declared)-len(w)/rate) > .04:
            raise ValueError(f"Source duration mismatch: {fname}")
    return d


def ensure_source(path):
    path = P(path)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        run(["git", "init", path])
        run(["git", "-C", path, "remote", "add", "origin", SOURCE_REPO])
        run(["git", "-C", path, "fetch", "--depth", "1", "origin", SOURCE_COMMIT])
        run(["git", "-C", path, "checkout", "--detach", "FETCH_HEAD"])
    got = subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"], text=True).strip()
    if got != SOURCE_COMMIT:
        raise RuntimeError(f"EdgeIn checkout {got} is not required source commit {SOURCE_COMMIT}")
    dirty = subprocess.check_output(["git", "-C", str(path), "status", "--porcelain", "--untracked-files=all"], text=True).strip()
    if dirty:
        raise RuntimeError("Pinned EdgeIn source checkout has uncommitted changes; use a separate clean checkout")
    return path


def verify_bundle(path, manifest_path, no_download=False):
    """Path+size+cryptographic hash for every official release file; no substitution."""
    from huggingface_hub import snapshot_download
    m = json.loads(EMBEDDED_WEIGHT_MANIFEST_JSON)
    if manifest_path is not None and json.loads(P(manifest_path).read_text(encoding="utf-8")) != m:
        raise ValueError("External model manifest differs from the embedded pinned release")
    if (m.get("repo"), m.get("revision")) != (MODEL_REPO, MODEL_REVISION) or len(m["files"]) != 46:
        raise ValueError("Incorrect pinned checkpoint manifest")
    path = P(path)
    if not no_download:
        snapshot_download(
            repo_id=MODEL_REPO, revision=MODEL_REVISION, local_dir=str(path),
            token=False, allow_patterns=[f["rfilename"] for f in m["files"]],
            max_workers=3,
        )
    seen = set()
    for f in m["files"]:
        name = f["rfilename"]
        p = path / name
        if P(name).is_absolute() or ".." in P(name).parts or name in seen:
            raise ValueError(f"Unsafe manifest member: {name}")
        seen.add(name)
        if not p.is_file() or p.stat().st_size != f["size"]:
            raise RuntimeError(f"Missing or wrong-sized checkpoint file: {name}")
        if f.get("lfs"):
            got, expected = sha256(p), f["lfs"]["sha256"]
        else:
            got, expected = git_blob_sha1(p), f["blobId"]
        if got != expected:
            raise RuntimeError(f"Checkpoint hash mismatch: {name}")
    if sum(f["size"] for f in m["files"]) != m["total"]:
        raise RuntimeError("Checkpoint manifest total mismatch")
    print(f"Verified {len(m['files'])} files / {m['total']} bytes for {MODEL_REVISION}", flush=True)
    return path, m


def as_pcm(events):
    """Collect only model-produced audio chunks; do not mix input or fill gaps."""
    import numpy as np
    chunks = [e for e in events if e.get("type") == "audio"]
    if not chunks:
        return np.empty(0, dtype=np.float32), []
    rates = {e["rate"] for e in chunks}
    if rates != {OUTPUT_RATE}:
        raise ValueError(f"Unexpected native sample rate set: {rates}")
    wave = []
    start = 0
    for e in chunks:
        pcm = np.asarray(e["pcm"])
        if pcm.ndim != 1 or not np.isfinite(pcm).all() or not np.issubdtype(pcm.dtype, np.floating):
            raise ValueError(f"Unexpected/nonfinite native PCM shape/dtype: {pcm.shape}/{pcm.dtype}")
        if pcm.dtype.itemsize > 4:
            raise ValueError(f"Unexpected native PCM dtype: {pcm.dtype}")
        # Storing float16 or float32 values as float32 is lossless; no sample
        # amplitude, timing or shape is changed. Record the source dtype below.
        pcm = pcm.astype(np.float32, copy=False)
        if e.get("sample_start") != start or e.get("sample_end") != start+len(pcm):
            raise ValueError("Noncontiguous native audio event sample ranges")
        start += len(pcm)
        wave.append(pcm)
    return np.concatenate(wave), chunks


def waveform_metrics(wave):
    import numpy as np
    q = wave.astype(np.float64)
    return {
        "native_seconds": len(wave) / OUTPUT_RATE,
        "native_samples": int(len(wave)),
        "sample_rate": OUTPUT_RATE,
        "channels": 1,
        "sample_format": "IEEE_FLOAT32_WAV",
        "peak_linear": float(np.max(np.abs(q))) if len(q) else 0.,
        "rms_linear": float(np.sqrt(np.mean(q*q))) if len(q) else 0.,
        "nonfinite_samples": int(np.sum(~np.isfinite(q))),
        "samples_abs_ge_0_999": int(np.sum(np.abs(q) >= .999)),
        "samples_abs_ge_1": int(np.sum(np.abs(q) >= 1.)),
        "native_pcm_float32_sha256": hashlib.sha256(wave.astype("<f4",copy=False).tobytes()).hexdigest(),
    }


def save_native(path, wave):
    import soundfile as sf
    import numpy as np
    tmp = path.with_name(path.stem+".tmp.wav")
    sf.write(tmp, wave, OUTPUT_RATE, subtype="FLOAT")
    back, rate = sf.read(tmp, dtype="float32")
    if rate != OUTPUT_RATE or not np.array_equal(back, wave):
        raise RuntimeError("WAV write/read did not retain exact native float32 values")
    os.replace(tmp, path)


def lightweight(e):
    """Public metadata only. Do not serialize event PCM, tensors, hidden states."""
    keep = ("type", "turn", "message", "code", "reason", "rate", "sample_start", "sample_end", "played_samples",
            "error_type", "completed_tokens", "operation", "text")
    result = {}
    for k in keep:
        v = e.get(k)
        if isinstance(v, (str,int,bool,float)) and not (isinstance(v,float) and not math.isfinite(v)):
            result[k] = v
    return result


def import_pinned_runtime(source):
    """Check the pinned PEP 420 namespace and both concrete runtime modules."""
    import importlib
    source = P(source).resolve()
    sys.path.insert(0, str(source))
    package = importlib.import_module("edgeinstant")
    expected = source / "edgeinstant"
    if expected.resolve() != expected:
        raise RuntimeError("Pinned EdgeIn package directory resolves outside its expected source path")
    paths = tuple(P(x).resolve() for x in getattr(package, "__path__", ()))
    if getattr(package, "__file__", None) is not None or set(paths) != {expected}:
        raise RuntimeError(f"Unexpected EdgeIn namespace origin: {paths!r}")
    runtime = importlib.import_module("edgeinstant.runtime")
    loader = importlib.import_module("edgeinstant.runtime.loader")
    for module, wanted in ((runtime, expected / "runtime" / "__init__.py"),
                           (loader, expected / "runtime" / "loader.py")):
        origin = getattr(module, "__file__", None)
        if not origin or P(origin).resolve() != wanted or wanted.resolve() != wanted:
            raise RuntimeError(f"Imported {module.__name__} outside its exact pinned source file")
    load = runtime.load
    if load is not loader.load or getattr(load, "__module__", None) != loader.__name__:
        raise RuntimeError("EdgeIn runtime.load does not refer to the pinned loader function")
    return load


def main():
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--input-dir", type=P, help="Directory of exact prompt_01..12.wav files")
    a.add_argument("--input-zip", type=P, help="Alternative: exact flat WAV ZIP")
    a.add_argument("--input-manifest", type=P, required=True, help="Final shared prompts.json with actual SHA and duration")
    a.add_argument("--source-dir", type=P, default=P("/kaggle/temp/edgein-ai-source"))
    a.add_argument("--weights-dir", type=P, default=P("/kaggle/temp/edgein-ai-weights"))
    a.add_argument("--model-manifest", type=P, help="Optional copy of the original manifest; must equal the embedded pinned manifest")
    a.add_argument("--out", type=P, default=P("/kaggle/working/ai_3min/edgein"))
    a.add_argument("--max-new-tokens", type=int, default=112)
    a.add_argument("--no-download", action="store_true", help="Verify already cached weights without network requests")
    a.add_argument("--independent-sections", action="store_true", help="Explicitly use a fresh session per prompt; not stateful, no silent fallback")
    a.add_argument("--check-input-only", action="store_true", help="Validate final input hashes/durations without loading model or GPU")
    args = a.parse_args()
    if bool(args.input_dir) == bool(args.input_zip):
        a.error("Specify exactly one of --input-dir and --input-zip.")
    if not 32 <= args.max_new_tokens <= 160:
        a.error("Bounded per-section max-new-tokens must be in 32..160.")
    out=args.out.resolve()
    if out.exists() and any(out.iterdir()):
        a.error("Output folder already contains files. Preserve old run and choose a fresh --out (stateful resume is not silently attempted).")
    out.mkdir(parents=True,exist_ok=True)
    if args.input_zip:
        prelim=json.loads(args.input_manifest.read_text(encoding="utf-8"))
        inp=safe_unpack_inputs(args.input_zip,out/"fixtures",prelim)
    else:
        inp=args.input_dir.resolve()
    d=input_manifest(args.input_manifest,inp)
    manifest_sha=sha256(args.input_manifest)
    shutil.copyfile(args.input_manifest,out/"prompts.json")
    if args.check_input_only:
        print(json.dumps({"inputs_verified":12,"manifest_sha256":manifest_sha},indent=2))
        return
    import numpy as np
    import soundfile as sf
    import torch
    if not torch.cuda.is_available():
        raise RuntimeError("CUDA is required; no CPU or alternative-model fallback.")
    dev="cuda:0"
    torch.set_grad_enabled(False)
    torch.manual_seed(20261229)
    torch.cuda.manual_seed_all(20261229)
    source=ensure_source(args.source_dir)
    weights, weight_meta=verify_bundle(args.weights_dir,args.model_manifest,args.no_download)
    load=import_pinned_runtime(source)
    import transformers
    if transformers.__version__ != "5.12.1":
        raise RuntimeError(f"Expected official pinned transformers==5.12.1; got {transformers.__version__}")
    info={
      "model":MODEL_REPO,"revision":MODEL_REVISION,"source_commit":SOURCE_COMMIT,
      "pipeline":PIPELINE,"precision":"FP16 official PyTorch runtime", "device":torch.cuda.get_device_name(0),
      "device_memory_bytes":torch.cuda.get_device_properties(0).total_memory,"torch_version":torch.__version__,
      "transformers_version":transformers.__version__,"python":sys.version.split()[0],
      "input_manifest_sha256":manifest_sha,"weight_manifest_sha256":hashlib.sha256(EMBEDDED_WEIGHT_MANIFEST_JSON.encode()).hexdigest(),
      "weights_verified_files":len(weight_meta["files"]),"weights_verified_bytes":weight_meta["total"],
      "native_target_seconds":180,"accepted_range_seconds":[165,205],"session_mode":"independent sections" if args.independent_sections else "one stateful half-duplex session",
      "prompt_mode":"actual audio-only WAVs; no transcript or expected output fed as user text; default official system prompt",
      "max_new_tokens_per_section":args.max_new_tokens,"seed":20261229,
      "status":"loading_model","turns":[],
    }
    atomic_json(out/"run.json",info)
    t=time.perf_counter()
    rt=load(weights,device=dev,dtype=torch.float16,progress=lambda s:print(f"load: {s}",flush=True))
    torch.cuda.synchronize()
    info["model_load_seconds"]=time.perf_counter()-t
    info["context_tokens"]=rt.context_tokens
    info["runtime_default_max_new_tokens"]=rt.settings.max_new_tokens
    info["status"]="in_progress"
    atomic_json(out/"run.json",info)
    seen_pcm=set();seen_text=set();accepted=[];accepted_seconds=0.;state={"start":None,"first_pcm":None}
    def sink(event):
        if event.get("type")=="audio" and state["first_pcm"] is None and state["start"] is not None:
            state["first_pcm"]=time.perf_counter()-state["start"]
    sess=None
    if not args.independent_sections:
        sess=rt.session(max_new_tokens=args.max_new_tokens,event_sink=sink)
    failure=None
    for p in d["prompts"]:
        n=int(p["id"])
        if n>6 and accepted_seconds>=165:
            break
        # All six core topics are attempted even if duration exceeds the range;
        # extension topics are used once each only if native duration is short.
        turn=out/f"turn_{p['id']}";turn.mkdir()
        source_wav=inp/p["file"];input_file=turn/"input.wav";shutil.copyfile(source_wav,input_file)
        if sha256(input_file)!=p["sha256"]:
            raise RuntimeError("Input changed during checkpoint copy")
        row={
          "id":p["id"],"input_file":str(input_file.relative_to(out)),"input_text":p["text"],
          "input_wav_sha256":p["sha256"],"input_seconds":p["duration_sec"],
          "input_is_audio_only":True,"session_mode":info["session_mode"],"status":"started",
        }
        state.update(start=None,first_pcm=None)
        ue=[];ev=[];native_file=None
        try:
            if args.independent_sections:
                sess=rt.session(max_new_tokens=args.max_new_tokens,event_sink=sink)
            torch.cuda.reset_peak_memory_stats()
            torch.cuda.synchronize()
            start=time.perf_counter();state["start"]=start
            # The only content supplied to the native session is the exact audio fixture.
            ue=sess.user(audio=str(input_file))
            if any(e.get("type")=="error" for e in ue):
                raise RuntimeError("Official runtime rejected audio input")
            torch.cuda.synchronize()
            row["input_compute_seconds"]=time.perf_counter()-start
            row["context_tokens_before_reply"]=int(sess.chat.backend.length)
            # Official buffered response API performs immediate playback acknowledgements.
            ev=sess.respond(stream=False)
            torch.cuda.synchronize()
            row["total_compute_seconds"]=time.perf_counter()-start
            row["first_native_audio_seconds_from_input"]=state["first_pcm"]
            row["context_tokens_after_reply"]=int(sess.chat.backend.length)
            row["peak_allocated_cuda_bytes"]=int(torch.cuda.max_memory_allocated())
            row["peak_reserved_cuda_bytes"]=int(torch.cuda.max_memory_reserved())
            row["runtime_events"]=[lightweight(e) for e in ue+ev if e.get("type")!="audio"]
            pcm,chunks=as_pcm(ev)
            if not len(pcm):
                raise RuntimeError("No native audio event")
            native_file=turn/"native.wav"
            save_native(native_file,pcm)
            row.update(waveform_metrics(pcm));row["native_wav"]=str(native_file.relative_to(out));row["native_wav_sha256"]=sha256(native_file)
            row["audio_event_chunks"]=len(chunks)
            row["runtime_pcm_dtypes"]=sorted({str(np.asarray(e["pcm"]).dtype) for e in chunks})
            if row["rms_linear"]<1e-5 or row["native_seconds"]<.2:
                raise RuntimeError("Native output is silent or too short")
            if any(e.get("type") in {"error","stop","stop_requested","playback_pending"} for e in ev):
                raise RuntimeError("Official runtime emitted error/incomplete playback")
            if not ev or ev[-1].get("type")!="end" or ev[-1].get("played_samples")!=len(pcm):
                raise RuntimeError("No matching complete native playback end event")
            model_text=ev[-1].get("text","").strip()
            row["native_text"]=model_text
            if not model_text:
                raise RuntimeError("Native end event has no spoken text")
            clean=" ".join(model_text.casefold().split())
            h=row["native_pcm_float32_sha256"]
            if clean in seen_text or h in seen_pcm:
                raise RuntimeError("Exact duplicate model-generated section; preserved but not appended")
            seen_text.add(clean);seen_pcm.add(h)
            # End event does not expose decoder EOS vs token cap. This count is a
            # diagnostic only (spoken text can exclude hidden/control tokens).
            row["visible_text_token_count"]=len(rt.processor.tokenizer.encode(model_text,add_special_tokens=False))
            row["possible_token_cap_or_sentence_cutoff"]=row["visible_text_token_count"]>=args.max_new_tokens-4 or not model_text.endswith((".","!","?"))
            row["status"]="accepted_native"
            accepted.append(native_file)
            accepted_seconds+=row["native_seconds"]
        except Exception as error:
            row["status"]="failed_not_in_native_mix"
            row["error"]=str(error)
            row["runtime_events"]=[lightweight(e) for e in ue+ev if e.get("type")!="audio"]
            row["traceback"]=traceback.format_exc(limit=8)
            # Preserve partial PCM if the runtime returned any safe contiguous audio;
            # never append partial to the accepted presentation.
            if native_file is None and ev:
                try:
                    pcm,_=as_pcm(ev)
                    if len(pcm):
                        native_file=turn/"partial_native.wav";save_native(native_file,pcm)
                        row["partial_native_wav"]=str(native_file.relative_to(out))
                        row["partial_native_wav_sha256"]=sha256(native_file)
                        row["partial_native_metrics"]=waveform_metrics(pcm)
                except Exception:
                    pass
            failure=error
        atomic_json(turn/"turn.json",row)
        info["turns"].append(row)
        info["accepted_native_seconds"]=accepted_seconds
        info["status"]="partial_error" if failure else "in_progress"
        atomic_json(out/"run.json",info)
        items=[out/"prompts.json",out/"run.json",input_file,turn/"turn.json"]
        if native_file is not None and native_file.exists():items.append(native_file)
        checkpoint=out/f"checkpoint_{p['id']}.zip"
        digest=strict_zip(checkpoint,out,items)
        print(json.dumps({"turn":p["id"],"state":row["status"],"native_seconds":row.get("native_seconds",0),"accepted_seconds":accepted_seconds,"checkpoint_sha256":digest},ensure_ascii=False),flush=True)
        if failure:
            break
        if args.independent_sections:
            sess.close();sess=None
    # Concatenate only accepted original PCM, sample-for-sample, in section order.
    # No silence insertion, padding, repetition, cuts, text synthesis, gain or tempo changes.
    if accepted:
        waves=[]
        for p in accepted:
            w,rate=sf.read(p,dtype="float32")
            if rate!=OUTPUT_RATE or w.ndim!=1:
                raise RuntimeError("Saved native WAV changed rate/channel count")
            waves.append(w)
        final=np.concatenate(waves)
        fname=out/"native_presentation.wav"
        save_native(fname,final)
        info["presentation_native_metrics"]=waveform_metrics(final)
        info["presentation_wav"]=fname.name
        info["presentation_wav_sha256"]=sha256(fname)
        # MP3 is a separate listening copy. No post-processing filters or gain.
        mp3=out/"native_presentation.mp3"
        run(["ffmpeg","-hide_banner","-loglevel","error","-y","-i",fname,"-map","0:a:0","-c:a","libmp3lame","-b:a","96k","-map_metadata","-1",mp3])
        info["presentation_mp3"]=mp3.name
        info["presentation_mp3_sha256"]=sha256(mp3)
        info["presentation_mp3_note"]="Listening encoding only, possible codec padding; native WAV authoritative."
    if failure:
        info["status"]="partial_error"
    elif 165<=accepted_seconds<=205:
        info["status"]="completed_native_length_in_range"
    elif accepted_seconds<165:
        info["status"]="completed_native_short"
    else:
        info["status"]="completed_native_long"
    info["accepted_turn_ids"]=[p.parent.name.removeprefix("turn_") for p in accepted]
    info["not_attempted_prompt_ids"]=[p["id"] for p in d["prompts"] if p["id"] not in {r["id"] for r in info["turns"]}]
    info["duration_satisfied"]=165<=accepted_seconds<=205
    info["quality_limitations"]="Native waveform integrity, model text and timings only; no independent ASR, subjective naturalness or factual-quality pass yet."
    atomic_json(out/"run.json",info)
    files=[out/"prompts.json",out/"run.json"]+[p for sub in sorted(out.glob("turn_*")) for p in sorted(sub.iterdir()) if p.is_file()]+[p for p in (out/"native_presentation.wav",out/"native_presentation.mp3") if p.is_file()]
    final_zip=out/"final_native_presentation.zip"
    digest=strict_zip(final_zip,out,files)
    print(json.dumps({"status":info["status"],"native_seconds":accepted_seconds,"turns":info["accepted_turn_ids"],"archive":str(final_zip),"archive_sha256":digest}),flush=True)
    if failure:
        raise RuntimeError(f"Partial native run stopped: {failure}") from failure


if __name__=="__main__":
    main()
