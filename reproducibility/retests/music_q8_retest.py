#!/usr/bin/env python3
"""Six original-song quality retests in Kaggle interactive T4. No external music,
no API credentials, and no model substitution. CPU-only --validate-only is safe.
Run --family flash then --family yue2, or --family all sequentially."""
import argparse, array, base64, contextlib, gc, hashlib, io, json, math, os
from pathlib import Path
import re, shutil, socket, subprocess, sys, tarfile, threading, time, urllib.request, wave, zipfile

DATA=json.loads(r'''{
  "assets": {
    "audio-v0.9.9-bin-ubuntu-x64-cuda12.8-colab.tar.gz": {
      "url": "https://github.com/0xShug0/audio.cpp/releases/download/v0.9.9/audio-v0.9.9-bin-ubuntu-x64-cuda12.8-colab.tar.gz",
      "bytes": 238870287,
      "sha256": "75d16b23bbfa6deca87ce5c9ca3933cf97831f0bbd7b6ea8738feb8b5e078312"
    },
    "audio-v0.9.9-cudart-ubuntu-x64-cuda12.8.tar.gz": {
      "url": "https://github.com/0xShug0/audio.cpp/releases/download/v0.9.9/audio-v0.9.9-cudart-ubuntu-x64-cuda12.8.tar.gz",
      "bytes": 787024834,
      "sha256": "b46bc4a875e74e773a216946a80b57f81c669a7181ec65975aae1d5671cbef41"
    }
  },
  "manifest": {
    "flash": {
      "repo": "audio-cpp/ACE-Music-V1-Flash-GGUF",
      "revision": "61ee69f3f79198fad2618a53cb94059f6c5697f7",
      "family": "ace_music",
      "precision": "Q8_0",
      "files": [
        {
          "path": "ace-music-v1-flash-q8_0.gguf",
          "bytes": 6772988896,
          "sha256": "3b4269826d5229b4a7dfa0dabc31fed0a88217a99372372e7e0062f343fba2c6",
          "git_blob": "6854c65e2b201e5c0aea4056bde6c7ff3212d64f"
        }
      ]
    },
    "yue2": {
      "repo": "audio-cpp/Yue2-3B-GGUF",
      "revision": "d4cc8d8747278ddc5fc702d54ceb577c6a36e0cb",
      "family": "yue2",
      "precision": "Q8_0 main + F16 VAE",
      "files": [
        {
          "path": "yue2-3b-q8_0.gguf",
          "bytes": 4264195616,
          "sha256": "52be345b5155bf9ef0b2411e7df8d1d2b8e13b6d977a2f70c35612ec69b1f591",
          "git_blob": "5478a97fed2ce17b1b3e95613ab18581c931187e"
        },
        {
          "path": "yue2-vae-f16.gguf",
          "bytes": 265218656,
          "sha256": "d4f4a05d8f291ae820cd1e43609da3fa91b56465810091a2b08c3350b751719d",
          "git_blob": "f249489ddcff7b3885218713ccbe7246a9b66d23"
        },
        {
          "path": "sidecars/yue2-generation-config.json",
          "bytes": 466,
          "sha256": "203830cebde6e3644eb291925362990d198e66c3b6006cd11f1aaa21904bcc61",
          "git_blob": "f8214009f5bb5425319e4519b12e4853ad72acf3"
        },
        {
          "path": "sidecars/yue2-model-config.json",
          "bytes": 959,
          "sha256": "ad3477bbef890bf98ae196c1e4b44779494a6231c4ab66f32708eabadf265329",
          "git_blob": "9584e50ba9d6e487690544e14dd7555edbe27973"
        },
        {
          "path": "sidecars/yue2-qwen.tiktoken",
          "bytes": 2561218,
          "sha256": "b2b1b8dfb5cc5f024bafc373121c6aba3f66f9a5a0269e243470a1de16a33186",
          "git_blob": "9b9b0e0416d84d7c88333eb261c77e5fe2d7f7be"
        },
        {
          "path": "sidecars/yue2-vae-config.json",
          "bytes": 1378,
          "sha256": "f0191bb9694009956de44e0c361a6f1334760be4c8f848e599bde242a54a0970",
          "git_blob": "f68832bef1b99f53dd70460f6b0d336971a664b8"
        }
      ]
    }
  },
  "cases": [
    {
      "family_key": "flash",
      "language": "English",
      "language_code": "en",
      "caption": "English lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.",
      "lyrics": "[Verse]\nRain taps softly on my window\nAmber lights bloom down the lane\nI fold the day into a paper boat\nAnd send my little worries with the rain\n[Chorus]\nTomorrow brings a new blue morning\nI will start with gentle hope",
      "seed": 28301,
      "prior_checkpoint": {
        "repo": "audio-cpp/ACE-Music-V1-Flash-GGUF",
        "revision": "61ee69f3f79198fad2618a53cb94059f6c5697f7",
        "files": [
          {
            "path": "ace-music-v1-flash-q4_0.gguf",
            "bytes": 4889680864,
            "sha256": "f29daa96bcb624b4961ce24b92797cf33638bbb04cc28f921211d90a0b63a942"
          }
        ]
      },
      "prior_model": "ACE Music V1 Flash Q4_0 GGUF",
      "prior_wav_sha256": "8b861f419bff159c32264532530b47000b405a1773568b880cfe88ee4e89a4a6",
      "prior_native_seconds": 30,
      "prior_wall_seconds": 34.09849793600006,
      "prior_mp3": "https://github.com/darksarkar28-boop/new-order/blob/main/audio/music/flash_en.mp3"
    },
    {
      "family_key": "flash",
      "language": "Hindi",
      "language_code": "hi",
      "caption": "Hindi lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.",
      "lyrics": "[Verse]\nखिड़की पर बारिश की बूंदें\nगली में जलते पीले दीप\nकागज़ की नाव बनाकर मैंने\nचिंता भेजी पानी के बीच\n[Chorus]\nकल फिर नई सुबह आएगी\nमन में उम्मीद जगाएगी",
      "seed": 28301,
      "prior_checkpoint": {
        "repo": "audio-cpp/ACE-Music-V1-Flash-GGUF",
        "revision": "61ee69f3f79198fad2618a53cb94059f6c5697f7",
        "files": [
          {
            "path": "ace-music-v1-flash-q4_0.gguf",
            "bytes": 4889680864,
            "sha256": "f29daa96bcb624b4961ce24b92797cf33638bbb04cc28f921211d90a0b63a942"
          }
        ]
      },
      "prior_model": "ACE Music V1 Flash Q4_0 GGUF",
      "prior_wav_sha256": "479f7d8a62d0a6a45ecb730b77c5d42641b569eb3106d8290a7ea9cff09d1a81",
      "prior_native_seconds": 30,
      "prior_wall_seconds": 31.276115332000018,
      "prior_mp3": "https://github.com/darksarkar28-boop/new-order/blob/main/audio/music/flash_hi.mp3"
    },
    {
      "family_key": "flash",
      "language": "Japanese",
      "language_code": "ja",
      "caption": "Japanese lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.",
      "lyrics": "[Verse]\n窓をたたく雨の音\n路地にともる琥珀色\n紙の舟に願いをのせ\n小さな悩みを流して\n[Chorus]\n明日は新しい朝が来る\n心に希望を咲かせよう",
      "seed": 28301,
      "prior_checkpoint": {
        "repo": "audio-cpp/ACE-Music-V1-Flash-GGUF",
        "revision": "61ee69f3f79198fad2618a53cb94059f6c5697f7",
        "files": [
          {
            "path": "ace-music-v1-flash-q4_0.gguf",
            "bytes": 4889680864,
            "sha256": "f29daa96bcb624b4961ce24b92797cf33638bbb04cc28f921211d90a0b63a942"
          }
        ]
      },
      "prior_model": "ACE Music V1 Flash Q4_0 GGUF",
      "prior_wav_sha256": "a597704140eadb22841b509c49b0a7cc17fa3f3a4215dfdf42ce3703d8fb017a",
      "prior_native_seconds": 30,
      "prior_wall_seconds": 31.708656303999987,
      "prior_mp3": "https://github.com/darksarkar28-boop/new-order/blob/main/audio/music/flash_ja.mp3"
    },
    {
      "family_key": "flash",
      "language": "Spanish",
      "language_code": "es",
      "caption": "Spanish lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.",
      "lyrics": "[Verse]\nLa lluvia golpea mi ventana\nLa calle brilla de color miel\nDoblo un barco con papel\nY dejo mis dudas correr\n[Chorus]\nMañana habrá un cielo nuevo\nCon esperanza volveré",
      "seed": 28301,
      "prior_checkpoint": {
        "repo": "audio-cpp/ACE-Music-V1-Flash-GGUF",
        "revision": "61ee69f3f79198fad2618a53cb94059f6c5697f7",
        "files": [
          {
            "path": "ace-music-v1-flash-q4_0.gguf",
            "bytes": 4889680864,
            "sha256": "f29daa96bcb624b4961ce24b92797cf33638bbb04cc28f921211d90a0b63a942"
          }
        ]
      },
      "prior_model": "ACE Music V1 Flash Q4_0 GGUF",
      "prior_wav_sha256": "b6c4a6edee938a232f16cb5c0e6ad630e0d44820bb49693fc5cb8573fa121529",
      "prior_native_seconds": 30,
      "prior_wall_seconds": 32.85749019599996,
      "prior_mp3": "https://github.com/darksarkar28-boop/new-order/blob/main/audio/music/flash_es.mp3"
    },
    {
      "family_key": "yue2",
      "language": "English",
      "language_code": "en",
      "caption": "English lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.",
      "lyrics": "[Verse]\nRain taps softly on my window\nAmber lights bloom down the lane\nI fold the day into a paper boat\nAnd send my little worries with the rain\n[Chorus]\nTomorrow brings a new blue morning\nI will start with gentle hope",
      "seed": 28301,
      "prior_checkpoint": {
        "repo": "audio-cpp/Yue2-3B-GGUF",
        "revision": "d4cc8d8747278ddc5fc702d54ceb577c6a36e0cb",
        "files": [
          {
            "path": "yue2-3b-q4_0.gguf",
            "bytes": 2665641504,
            "sha256": "b80215b59a7fe41a4c76b6163c0ae1031672f892b5951d66fefaa2053a815029"
          },
          {
            "path": "yue2-vae-f16.gguf",
            "bytes": 265218656,
            "sha256": "d4f4a05d8f291ae820cd1e43609da3fa91b56465810091a2b08c3350b751719d"
          },
          {
            "path": "sidecars/yue2-model-config.json",
            "bytes": 959,
            "sha256": null
          },
          {
            "path": "sidecars/yue2-generation-config.json",
            "bytes": 466,
            "sha256": null
          },
          {
            "path": "sidecars/yue2-qwen.tiktoken",
            "bytes": 2561218,
            "sha256": null
          },
          {
            "path": "sidecars/yue2-vae-config.json",
            "bytes": 1378,
            "sha256": null
          }
        ]
      },
      "prior_model": "YuE2-3B Q4_0 main + F16 VAE GGUF",
      "prior_wav_sha256": "20e1e0c60ce316e242e915dd2183e981bc2a8770e574fb441c8662652054fa1a",
      "prior_native_seconds": 118.59866666666667,
      "prior_wall_seconds": 148.893484758,
      "prior_mp3": "https://github.com/darksarkar28-boop/new-order/blob/main/audio/music/yue2_en.mp3"
    },
    {
      "family_key": "yue2",
      "language": "Mandarin Chinese",
      "language_code": "zh",
      "caption": "Mandarin Chinese lyrics, Original gentle acoustic pop, warm adult female lead vocal, fingerpicked guitar, mellow piano, soft brushed percussion, uplifting restrained chorus, clear words, natural expressive human singing, clean stereo mix, no other-language ad-libs.",
      "lyrics": "[Verse]\n雨滴轻轻敲着窗\n小巷灯火泛金黄\n折只纸船放水上\n让烦恼随流水远航\n[Chorus]\n明天又是新的晨光\n把微笑种在心房",
      "seed": 28301,
      "prior_checkpoint": {
        "repo": "audio-cpp/Yue2-3B-GGUF",
        "revision": "d4cc8d8747278ddc5fc702d54ceb577c6a36e0cb",
        "files": [
          {
            "path": "yue2-3b-q4_0.gguf",
            "bytes": 2665641504,
            "sha256": "b80215b59a7fe41a4c76b6163c0ae1031672f892b5951d66fefaa2053a815029"
          },
          {
            "path": "yue2-vae-f16.gguf",
            "bytes": 265218656,
            "sha256": "d4f4a05d8f291ae820cd1e43609da3fa91b56465810091a2b08c3350b751719d"
          },
          {
            "path": "sidecars/yue2-model-config.json",
            "bytes": 959,
            "sha256": null
          },
          {
            "path": "sidecars/yue2-generation-config.json",
            "bytes": 466,
            "sha256": null
          },
          {
            "path": "sidecars/yue2-qwen.tiktoken",
            "bytes": 2561218,
            "sha256": null
          },
          {
            "path": "sidecars/yue2-vae-config.json",
            "bytes": 1378,
            "sha256": null
          }
        ]
      },
      "prior_model": "YuE2-3B Q4_0 main + F16 VAE GGUF",
      "prior_wav_sha256": "b79e1afb037ab6d428d5550ba2c15144721f2210a015bb9d54a42ee470fd1e35",
      "prior_native_seconds": 58.47866666666667,
      "prior_wall_seconds": 65.1810648610001,
      "prior_mp3": "https://github.com/darksarkar28-boop/new-order/blob/main/audio/music/yue2_zh.mp3"
    }
  ]
}''')
RUNTIME_VERSION="audio.cpp v0.9.9"
SOURCE_RECORD="https://github.com/darksarkar28-boop/new-order/blob/4d4324a9c876bf820fbc84b1795a9bd0a3547b94/reports/music-per-sample.json"
RUNTIME_DOCS={
 "flash":"https://github.com/0xShug0/audio.cpp/blob/v0.9.9/docs/models/ace_music.md",
 "yue2":"https://github.com/0xShug0/audio.cpp/blob/v0.9.9/docs/models/yue2.md",
 "api":"https://github.com/0xShug0/audio.cpp/blob/v0.9.9/app/server/api.md#schema-taskrequest",
 "release":"https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.9"}
# Known publisher metadata explicitly validated by HEAD revision/size+SHA before use.
# Fetch uses pinned revision, never model latest; no HF token or external inference.
LOCAL_HTTP=urllib.request.build_opener(urllib.request.ProxyHandler({}))
class ValidationError(RuntimeError): pass

def digest(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda:f.read(8*1024*1024),b""): h.update(block)
    return h.hexdigest()

def bytes_sha(b): return hashlib.sha256(b).hexdigest()
def canonical(o): return json.dumps(o,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode("utf-8")
def atomic_json(path,obj):
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    part=path.with_suffix(path.suffix+".tmp")
    part.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    part.replace(path)

def verify(path,item):
    return (path.is_file() and path.stat().st_size==item["bytes"] and digest(path)==item["sha256"])

def safe_runtime_env(work):
    # Keep only required runtime/CUDA variables; never send tokens or secrets to subprocesses.
    names=("PATH","LD_LIBRARY_PATH","LANG","LC_ALL","SSL_CERT_FILE","SSL_CERT_DIR","CURL_CA_BUNDLE","REQUESTS_CA_BUNDLE","CUDA_HOME","CUDA_PATH","NVIDIA_DRIVER_CAPABILITIES","NVIDIA_VISIBLE_DEVICES","TMPDIR")
    e={k:os.environ[k] for k in names if k in os.environ}
    home=work/"safe-home";home.mkdir(exist_ok=True,parents=True)
    e["HOME"]=str(home)
    e["CUDA_VISIBLE_DEVICES"]="0"
    return e

def download(url,dest,expected,env):
    dest.parent.mkdir(parents=True,exist_ok=True)
    if verify(dest,expected): return dest
    if dest.exists(): dest.unlink()
    part=dest.with_suffix(dest.suffix+".part")
    if part.exists() and part.stat().st_size>expected["bytes"]: part.unlink()
    for attempt in range(1,4):
        if part.exists() and part.stat().st_size==expected["bytes"]:
            if verify(part,expected): part.replace(dest);return dest
            part.unlink()
        if shutil.disk_usage(dest.parent).free < expected["bytes"]-(part.stat().st_size if part.exists() else 0)+500_000_000:
            raise RuntimeError("Insufficient disk space for pinned file "+dest.name)
        print("Download pinned",dest.name,"attempt",attempt,"expected bytes",expected["bytes"],flush=True)
        cmd=["curl","-q","-fL","--retry","2","--retry-delay","4","--connect-timeout","30","--continue-at","-","--output",str(part),url]
        res=subprocess.run(cmd,env=env)
        if res.returncode and part.exists() and part.stat().st_size<expected["bytes"]: time.sleep(5)
        if part.exists() and part.stat().st_size==expected["bytes"]:
            if verify(part,expected): part.replace(dest);return dest
            part.unlink()  # complete but mismatched, never load
    raise ValidationError("Pinned download incomplete or SHA-256 mismatch: "+dest.name)

def extract_runtime(archive,to):
    to.mkdir(parents=True,exist_ok=True)
    with tarfile.open(archive) as t: t.extractall(to,filter="data")
def locate_server(work,env):
    run=work/"runtime";run.mkdir(exist_ok=True,parents=True)
    marker=run/"runtime-verified.json"
    expect=DATA["assets"]
    main_name="audio-v0.9.9-bin-ubuntu-x64-cuda12.8-colab.tar.gz"
    cuda_name="audio-v0.9.9-cudart-ubuntu-x64-cuda12.8.tar.gz"
    # Verify the downloaded release archive each invocation; stale marker/file never certifies a changed executable.
    arc=download(expect[main_name]["url"],work/"assets"/main_name,expect[main_name],env)
    saved=json.loads(marker.read_text()) if marker.is_file() else {}
    server_path=Path(saved["server"]) if "server" in saved else None
    if (saved.get("release_sha256")!=expect[main_name]["sha256"] or server_path is None or
       not server_path.is_file() or digest(server_path)!=saved.get("server_sha256")):
        extract_runtime(arc,run)
    choices=sorted(p for p in run.rglob("audiocpp_server") if p.is_file())
    if not choices: raise RuntimeError("Pinned runtime server executable not found")
    cli=choices[0];cli.chmod(cli.stat().st_mode|0o111)
    def libs():
        return ":".join(sorted({str(p.parent) for p in run.rglob("*.so*") if p.is_file()})) +":"+env.get("LD_LIBRARY_PATH","")
    env["LD_LIBRARY_PATH"]=libs()
    result=subprocess.run(["ldd",str(cli)],env=env,capture_output=True,text=True)
    if "not found" in result.stdout+result.stderr:
        dep=download(expect[cuda_name]["url"],work/"assets"/cuda_name,expect[cuda_name],env)
        extract_runtime(dep,run/"cudart");env["LD_LIBRARY_PATH"]=libs()
        result=subprocess.run(["ldd",str(cli)],env=env,capture_output=True,text=True)
    if result.returncode or "not found" in result.stdout+result.stderr: raise RuntimeError("Pinned runtime library resolution failed")
    h=subprocess.run([str(cli),"--help"],env=env,capture_output=True,text=True)
    if h.returncode not in (0,1) or "--model" not in h.stdout+h.stderr: raise RuntimeError("Pinned runtime interface help check failed")
    atomic_json(marker,{"release_sha256":expect[main_name]["sha256"],"server_sha256":digest(cli),"server":str(cli)})
    return cli

def model_files(work,key,env):
    m=DATA["manifest"][key]; folder=work/"weights"/key; folder.mkdir(exist_ok=True,parents=True)
    for item in m["files"]:
        url="https://huggingface.co/"+m["repo"]+"/resolve/"+m["revision"]+"/"+item["path"]
        download(url,folder/item["path"],item,env)
    return folder

def request_for(case,flash_language="explicit",yue2_cot="full"):
    if case["family_key"]=="flash":
        # The historic run used auto (valid); default explicit documents the chosen target language.
        # Use --flash-language auto for the Q8-only isolation control.
        return {"seed":case["seed"],"text":case["caption"],"lyrics":case["lyrics"],"options":{"duration_sec":30,"num_inference_steps":15,"language":case["language_code"] if flash_language=="explicit" else "auto"}}
    return {"seed":case["seed"],"text":case["lyrics"],"lyrics":case["lyrics"],"options":{"style":case["caption"],"cot":yue2_cot,"num_inference_steps":8}}

def case_id(case,a):
    if case["family_key"]=="flash":return "flash_q8_"+a.flash_language+"_"+case["language_code"]
    return "yue2_q8_cot_"+a.yue2_cot+"_"+case["language_code"]

def gpu_query():
    # Whole-GPU resident memory sampling; not a per-process allocator metric.
    return subprocess.check_output(["nvidia-smi","-i","0","--query-gpu=name,memory.total,memory.used,driver_version,compute_cap","--format=csv,noheader,nounits"],text=True).strip()
def mem_used():
    return int(gpu_query().split(",")[2].strip())

class MemoryWatch:
    def __init__(self): self.peak=None;self.baseline=None;self.count=0;self.stop=threading.Event()
    def run(self):
        while not self.stop.is_set():
            try:
                n=mem_used();self.count+=1
                if self.baseline is None:self.baseline=n
                self.peak=n if self.peak is None else max(self.peak,n)
            except (ValueError,subprocess.SubprocessError,OSError):pass
            self.stop.wait(0.5)
    def __enter__(self):
        self.thread=threading.Thread(target=self.run,daemon=True);self.thread.start();return self
    def __exit__(self,*exc):self.stop.set();self.thread.join(timeout=3)
    def result(self): return {"whole_GPU_used_MiB_baseline_sample":self.baseline,"whole_GPU_used_MiB_peak_sample":self.peak,"memory_samples":self.count,"method":"nvidia-smi GPU0 at approximately 0.5s, includes all other allocations"}

def get_json(url,timeout):
    with LOCAL_HTTP.open(url,timeout=timeout) as response:return json.load(response)
def start_server(cli,env,work,key,folder):
    m=DATA["manifest"][key]
    with socket.socket() as s:s.bind(("127.0.0.1",0));port=s.getsockname()[1]
    base=f"http://127.0.0.1:{port}"
    model=(folder/m["files"][0]["path"]) if key=="flash" else folder
    args=[str(cli),"--host","127.0.0.1","--port",str(port),"--no-ui","--backend","cuda","--threads","4","--task","gen","--mode","offline","--model-id","benchmark","--family",m["family"],"--model",str(model),"--log"]
    if key=="flash":args+=["--session-option","ace_music.mem_saver_level=1"]
    else:args+=["--session-option","yue2.model_gguf=yue2-3b-q8_0.gguf","--session-option","yue2.vae_gguf=yue2-vae-f16.gguf","--session-option","yue2.mem_saver=true","--session-option","yue2.attention=auto"]
    log=work/(key+"_server.log")
    start=time.monotonic()
    with log.open("w") as f:
        proc=subprocess.Popen(args,env=env,cwd=str(cli.parent),stdout=f,stderr=subprocess.STDOUT)
    try:
        for _ in range(360):
            if proc.poll() is not None:
                raise RuntimeError("Pinned server exited before readiness, code "+str(proc.returncode)+". Inspect temporary server log (not archived automatically).")
            try:
                with LOCAL_HTTP.open(base+"/health",timeout=2) as r:
                    if r.status==200:return proc,base,time.monotonic()-start,args
            except (OSError,ValueError):pass
            time.sleep(2)
        raise RuntimeError("Native server readiness timeout")
    except BaseException:
        stop_server(proc);raise

def stop_server(proc):
    if proc is not None and proc.poll() is None:
        proc.terminate()
        try:proc.wait(timeout=20)
        except subprocess.TimeoutExpired:proc.kill();proc.wait()

def decode_b64(s):
    if not isinstance(s,str) or not s:raise ValidationError("Missing base64 waveform/artifact")
    if s.startswith("data:"):s=s.split(",",1)[1]
    return base64.b64decode(s,validate=True)

def wave_metrics(pcm):
    if pcm[:4]!=b"RIFF" or pcm[8:12]!=b"WAVE":raise ValidationError("Response is not a RIFF WAVE")
    with wave.open(io.BytesIO(pcm),"rb") as w:
        sr=w.getframerate();channels=w.getnchannels();fmt=w.getsampwidth();frames=w.getnframes();buf=w.readframes(frames)
    if (sr,channels,fmt)!=(48000,2,2):raise ValidationError("Expected native PCM16 48k stereo, got "+str((sr,channels,fmt)))
    if len(buf)!=frames*channels*fmt:raise ValidationError("Truncated PCM")
    seq=array.array("h");seq.frombytes(buf)
    if sys.byteorder!="little":seq.byteswap()
    if not seq:raise ValidationError("Empty PCM")
    peak=max(abs(min(seq)),abs(max(seq)))/32768
    rms=math.sqrt(math.fsum(v*v for v in seq)/len(seq))/32768
    nclose=sum(abs(v)/32768>=0.9999 for v in seq)
    if frames/sr<5 or not math.isfinite(rms) or rms<=0.0005:raise ValidationError("Silent/too short native waveform")
    return {"native_seconds":frames/sr,"sample_rate":sr,"channels":channels,"frames":frames,"sample_format":"PCM16LE","sample_peak":peak,"rms":rms,"near_fullscale_samples_abs_ge_0_9999":nclose,"original_sha256":bytes_sha(pcm),"raw_wav_bytes":len(pcm)}

def write_artifacts(case_dir,ans):
    rows=[]
    for i,obj in enumerate(ans.get("artifacts",[]) or []):
        if not isinstance(obj,dict):raise ValidationError("Malformed artifact object")
        item={k:obj[k] for k in ("id","kind","meta") if k in obj}
        payload=obj.get("payload")
        if payload:
            b=decode_b64(payload)
            if len(b)>64*1024*1024:raise ValidationError("Unexpected artifact >64MiB; not silently archived")
            raw_id=re.sub(r"[^a-zA-Z0-9_.-]","_",str(obj.get("id","artifact")))[:80]
            ext=".abc" if obj.get("id")=="score" or "abc" in str(obj.get("meta","")).lower() else ".bin"
            f=f"artifact-{i:02d}-{raw_id}{ext}"
            (case_dir/f).write_bytes(b);item.update(file=f,sha256=bytes_sha(b),bytes=len(b))
        rows.append(item)
    return rows

def zip_case(out,case_dir):
    dest=out/(case_dir.name+".zip")
    tmp=dest.with_suffix(".zip.tmp")
    with zipfile.ZipFile(tmp,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=3) as z:
        for f in sorted(case_dir.iterdir()):
            if f.is_file() and f.name in ("input.json","metrics.json","native.wav","response-metadata.json") or (f.is_file() and f.name.startswith("artifact-")):
                z.write(f,case_dir.name+"/"+f.name)
    with zipfile.ZipFile(tmp) as z:
        if z.testzip():raise ValidationError("ZIP CRC failed")
    tmp.replace(dest)
    return dest

def summary(out):
    rows=[]
    for f in sorted((out/"cases").glob("*/metrics.json")):
        data=json.loads(f.read_text()); rows.append(data)
    atomic_json(out/"summary.json",{"records":rows,"verified_cases":sum(x.get("status")=="native_audio_validated" for x in rows),"failed_cases":sum(x.get("status")!="native_audio_validated" for x in rows),"note":"Status records only; failed or not-started items are not successful outputs."})

def resume_verified(d,req):
    if not (d/"input.json").is_file() or not (d/"metrics.json").is_file() or not (d/"native.wav").is_file():return False
    try:
        inp=json.loads((d/"input.json").read_text()); m=json.loads((d/"metrics.json").read_text())
        if inp["actual_request"]!=req or m["status"]!="native_audio_validated" or m["original_sha256"]!=digest(d/"native.wav"):return False
        # Verify declared artifacts (if any) before skipping. Regenerate archive if it was missing.
        for art in m.get("generated_artifacts",[]):
            if art.get("file") and digest(d/art["file"])!=art["sha256"]:return False
        return True
    except (KeyError,OSError,ValueError):return False

def run_case(out,case,req,base,ready_s,a):
    d=out/"cases"/case_id(case,a);d.mkdir(exist_ok=True,parents=True)
    # Never destroy a previously successful run on changed request, or mix stale files.
    if resume_verified(d,req):
        zp=zip_case(out,d); summary(out); print("RESUME_VERIFIED",d.name,zp,flush=True);return True
    if (d/"metrics.json").exists() and json.loads((d/"metrics.json").read_text()).get("status")=="native_audio_validated":
        raise RuntimeError("Existing successful but mismatched artifact; use fresh --out instead of replacing output: "+d.name)
    for f in d.iterdir():
        if f.is_file() and (f.name in ["native.wav","response-metadata.json"] or f.name.startswith("artifact-")):f.unlink()
    key=case["family_key"];manifest=DATA["manifest"][key]
    evidence={"source_record":SOURCE_RECORD,"name":d.name,"family":manifest["family"],"precision":manifest["precision"],"original_input":case,"actual_request":req,"actual_request_sha256":bytes_sha(canonical(req)),"checkpoint_manifest":manifest,"runtime_version":RUNTIME_VERSION,"runtime_assets":DATA["assets"],"runtime_docs":RUNTIME_DOCS}
    atomic_json(d/"input.json",evidence)
    print("START",d.name,flush=True)
    start=time.monotonic()
    try:
        with MemoryWatch() as watch:
            payload=canonical({"model":"benchmark","request":req})
            u=urllib.request.Request(base+"/v1/tasks/run",data=payload,headers={"Content-Type":"application/json"},method="POST")
            with LOCAL_HTTP.open(u,timeout=a.timeout) as response:
                if response.status!=200:raise RuntimeError("Non-200 native server response")
                ans=json.load(response)
            infer_time=time.monotonic()-start
        pcm=decode_b64(ans.get("audio"));m=wave_metrics(pcm)
        arts=write_artifacts(d,ans)
        (d/"native.wav").write_bytes(pcm);assert digest(d/"native.wav")==m["original_sha256"]
        response_meta={k:ans[k] for k in ("sample_rate","channels","timing","language","text") if k in ans}
        response_meta["artifacts"]=arts
        atomic_json(d/"response-metadata.json",response_meta)
        m.update({"case":d.name,"status":"native_audio_validated","family":manifest["family"],"precision":manifest["precision"],"language":case["language"],"language_code":case["language_code"],"actual_request_sha256":evidence["actual_request_sha256"],"seed":case["seed"],"target_duration_sec":30 if key=="flash" else None,"server_ready_seconds":ready_s,"generation_wall_s":infer_time,"wall_per_native_audio_s":infer_time/m["native_seconds"],"server_timing":ans.get("timing"),"native_artifact_score_present":any(x.get("id")=="score" or str(x.get("file","")).endswith(".abc") for x in arts),"generated_artifacts":arts,"prior_native_seconds":case["prior_native_seconds"],"prior_wall_seconds":case["prior_wall_seconds"],"prior_wav_sha256":case["prior_wav_sha256"],"model_checkpoint":manifest,"metrics_limitations":"Waveform/duration/speed only. No singing ASR or listening claim; new settings changed precision and explicit language or COT, not single-variable isolation."})
        m.update(watch.result())
        atomic_json(d/"metrics.json",m);del pcm,ans;gc.collect()
        zp=zip_case(out,d); summary(out); print("VERIFIED",d.name,m["native_seconds"],m["generation_wall_s"],"archive",zp,flush=True)
        return True
    except Exception as e:
        # Do not print response bodies/URLs or credentials. No substitute output.
        atomic_json(d/"metrics.json",{"case":d.name,"status":"failed","error_type":type(e).__name__,"error":str(e)[:400] if isinstance(e,(ValidationError,RuntimeError,ValueError)) else "Native generation request failed; inspect temporary process log.","elapsed_seconds":time.monotonic()-start,"actual_request_sha256":evidence["actual_request_sha256"]})
        zip_case(out,d);summary(out);print("FAILED",d.name,type(e).__name__,flush=True);return False

def main_run(a):
    out=a.out;out.mkdir(exist_ok=True,parents=True);(out/"cases").mkdir(exist_ok=True)
    work=a.work
    try:work.mkdir(exist_ok=True,parents=True);test=work/".write-test";test.write_text("ok");test.unlink()
    except OSError:
        work=Path("/tmp/music_q8_retest");work.mkdir(exist_ok=True,parents=True)
    env=safe_runtime_env(work)
    gpu=gpu_query();print("GPU:",gpu,flush=True)
    if "NVIDIA" not in gpu and "Tesla" not in gpu:raise RuntimeError("Unexpected GPU; no CPU fallback")
    atomic_json(out/"run-provenance.json",{"runtime":RUNTIME_VERSION,"gpu_0":gpu,"manifest":DATA["manifest"],"assets":DATA["assets"],"source_record":SOURCE_RECORD,"run_family":a.family,"flash_language":a.flash_language,"yue2_cot":a.yue2_cot})
    cli=locate_server(work,env)
    keys=("flash","yue2") if a.family=="all" else (a.family,)
    failures=[]
    for key in keys:
        selected=[c for c in DATA["cases"] if c["family_key"]==key and (a.language is None or c["language_code"]==a.language)]
        if not selected:continue
        proc=None;folder=work/"weights"/key
        try:
            pending=[c for c in selected if not resume_verified(out/"cases"/case_id(c,a),request_for(c,a.flash_language,a.yue2_cot))]
            for c in selected:
                if c not in pending:zip_case(out,out/"cases"/case_id(c,a))
            if not pending:summary(out);continue
            folder=model_files(work,key,env)
            proc,base,ready,args=start_server(cli,env,work,key,folder)
            # Actual serving options recorded without environment/credentials.
            atomic_json(out/(key+"-runtime.json"),{"model_family":key,"server_argv":args,"server_readiness_s":ready,"runtime":RUNTIME_VERSION,"server_sha256":digest(cli)})
            for j,c in enumerate(pending):
                # Restart only if server actually exited; never run two models concurrently.
                if proc.poll() is not None:
                    stop_server(proc);proc,base,ready,args=start_server(cli,env,work,key,folder)
                ok=run_case(out,c,request_for(c,a.flash_language,a.yue2_cot),base,ready,a)
                if not ok:failures.append(case_id(c,a))
                # Make completed raw WAV+per-result zip visible immediately.
                print("CHECKPOINT",out/(case_id(c,a)+".zip"),flush=True)
        except Exception as e:
            atomic_json(out/(key+"-setup-error.json"),{"status":"blocked","type":type(e).__name__,"detail":str(e)[:300] if isinstance(e,(ValidationError,RuntimeError)) else "Setup failed; no inferred output."})
            failures.append(key); print("BLOCKED",key,type(e).__name__,flush=True)
        finally:
            stop_server(proc);gc.collect()
            if a.delete_weights_after and folder.exists():shutil.rmtree(folder)
        summary(out)
    print("FINISHED; failures",failures,"reports and per-case archives:",out,flush=True)
    return int(bool(failures))

def validate_only():
    assert len(DATA["cases"])==6
    actual={(c["family_key"],c["language_code"]) for c in DATA["cases"]}
    assert actual=={("flash","en"),("flash","hi"),("flash","ja"),("flash","es"),("yue2","en"),("yue2","zh")}
    for c in DATA["cases"]:
        assert c["seed"]==28301 and c["lyrics"].startswith("[Verse]\n") and "[Chorus]\n" in c["lyrics"]
        assert c["caption"].startswith(c["language"]+" lyrics, ")
        r=request_for(c)
        assert r["lyrics"]==c["lyrics"] and r["seed"]==c["seed"]
        if c["family_key"]=="flash":
            assert r["text"]==c["caption"] and r["options"]=={"duration_sec":30,"num_inference_steps":15,"language":c["language_code"]}
            assert request_for(c,"auto")["options"]["language"]=="auto"
        else:
            assert r["text"]==c["lyrics"] and r["options"]=={"style":c["caption"],"cot":"full","num_inference_steps":8}
            assert request_for(c,yue2_cot="off")["options"]["cot"]=="off"
        assert len(c["prior_wav_sha256"])==64
        assert all(c[k] for k in ("caption","lyrics","prior_mp3"))
    for m in DATA["manifest"].values():
        assert len(m["revision"])==40
        for f in m["files"]: assert len(f["sha256"])==64 and f["bytes"]>0
    # Static test of PCM validation (alternating DC stress fixture, not music).
    # 5.1s PCM16 stereo test waveform; no actual model inference.
    def fixture(nonzero):
        b=io.BytesIO()
        with wave.open(b,"wb") as w:
            w.setnchannels(2);w.setsampwidth(2);w.setframerate(48000)
            samples=array.array("h",[1000,-1000] if nonzero else [0,0])
            w.writeframes(samples.tobytes()*244800)
        return b.getvalue()
    m=wave_metrics(fixture(True));assert abs(m["native_seconds"]-5.1)<1e-9 and m["rms"]>0.001
    try:wave_metrics(fixture(False))
    except ValidationError:pass
    else:raise AssertionError("Silence should be rejected")
    try:wave_metrics(b"not wav")
    except ValidationError:pass
    else:raise AssertionError("Non-WAV should be rejected")
    print("Static validation PASS: six exact original song cases, Q8 manifests, per-family request options and 48k stereo PCM/silence gates. NO GPU INFERENCE PERFORMED.")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--family",choices=["flash","yue2","all"],default="all")
    p.add_argument("--language",choices=["en","hi","ja","es","zh"],default=None)
    p.add_argument("--flash-language",choices=["explicit","auto"],default="explicit")
    p.add_argument("--yue2-cot",choices=["full","off"],default="full")
    p.add_argument("--out",type=Path,default=Path("/kaggle/working/music_q8_retest"))
    p.add_argument("--work",type=Path,default=Path("/kaggle/temp/music_q8_retest"))
    p.add_argument("--timeout",type=float,default=1800)
    p.add_argument("--delete-weights-after",action="store_true",help="Delete only this dedicated runner's weights after each family, preserving all outputs")
    p.add_argument("--validate-only",action="store_true")
    a=p.parse_args()
    validate_only()
    if a.validate_only:return 0
    if not str(a.out).startswith("/kaggle/working/"):raise ValueError("Choose an output folder under /kaggle/working/ for interactive downloads")
    if a.language and a.family!="all" and not any(c["family_key"]==a.family and c["language_code"]==a.language for c in DATA["cases"]):raise ValueError("Requested language not in that family's historical test")
    return main_run(a)

if __name__=="__main__":raise SystemExit(main())
