#!/usr/bin/env bash
set -euo pipefail
BASE="${1:-/kaggle/working/haru-ai-env}"
mkdir -p "$BASE"
if [ ! -d "$BASE/src/.git" ]; then git clone https://github.com/higurashi-ai/Haru.git "$BASE/src"; fi
git -C "$BASE/src" checkout --detach 91b2450779f1afdf1a877d7e3ff08c519ab50995
test "$(git -C "$BASE/src" rev-parse HEAD)" = 91b2450779f1afdf1a877d7e3ff08c519ab50995
command -v uv >/dev/null || python -m pip install uv
uv venv --python 3.11 "$BASE/venv"
uv pip install --python "$BASE/venv/bin/python" 'torch>=2.6' 'transformers>=5.16' "$BASE/src/haru"
uv pip freeze --python "$BASE/venv/bin/python" > "$BASE/installed-requirements.txt"
