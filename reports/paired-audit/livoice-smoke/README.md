# LIVoice-Simul-4B CPU smoke kit

Real verified run of the official Tencent checkpoint revision a132ea1882f9787da1471b8dc01e9df801d59fed and source revision 3744e42bc8dee275a18905ac76632b5a3c290d4e. Model weights are not included. The model is gated; obtain access lawfully, respect the license and configure a limited read-only token securely.

The included downloader expects a **disposable temporary file containing only the authorized HF read token**. It removes that file immediately after reading it into memory; it does not revoke the token. Do not pass the path of your normal credentials. The downloader verifies file sizes and available publisher digests and writes the checkpoint and DOWNLOAD_COMPLETE marker. It performs no global cache deletion.

Reproduction:
1. Extract to a private workspace. Clone https://github.com/Tencent/LIVoice-Simul.git into source and check out the code revision above.
2. Create venv using Python 3.12 (tested). Install torch==2.9.1 and torchaudio==2.9.1 using https://download.pytorch.org/whl/cpu; install -r cpu-requirements.txt with -c cpu-constraints.txt plus safetensors, psutil, faster-whisper and socksio if your proxy uses SOCKS. The pinned requirements omit the CUDA-only fla-core and real-time silero-vad packages. Run pip check.
3. Run venv/bin/python download_verified.py /path/to/disposable-secret-file. It installs checkpoints/ and a completion marker. Plan for about 15.08 GB checkpoint storage plus dependencies. No password or token should be embedded in the command or committed.
4. Download the public Systran/faster-whisper-tiny model to asr_tiny using the Hugging Face CLI or snapshot_download. Copy input.wav to test_audio/en_clear.wav.
5. Run venv/bin/python cpu_strict_runner.py --selftest; then venv/bin/python run_cpu_smoke.py. Stages run sequentially, without internet or CUDA. The loader uses verified local checkpoint tensors, strict key/shape checks, only explicit tied aliases, and rotary buffer reinitialization. Group-64 INT4 matrices are quantized in memory; original raw checkpoint files are retained. No global model monkeypatches and no fake zero-filled missing weights.
6. Inspect smoke/thinker_talker/results.jsonl, smoke/translated_zh.wav, smoke/asr.log, and each stage metric/log.

The included results are from one synthetic test sentence. Peak memory observed was about 7.61 GB (kernel max RSS); total stage wall time about 244 seconds. This is demonstrably working CPU inference, not real-time performance or broad quality validation. 
