#!/usr/bin/env bash
# Keep Kaggle's existing CUDA torch; never install a second CUDA wheel stack.
set -euo pipefail
BASE="${1:-/kaggle/temp/paired_haru}"
SYSTEM_PYTHON="${HARU_SYSTEM_PYTHON:-$(command -v python)}"
mkdir -p "$BASE"
# The earlier strict native Haru Kaggle load used this exact system ABI/runtime.
"$SYSTEM_PYTHON" - <<'PY'
import sys, torch
assert sys.version_info[:2] == (3,13), sys.version
assert torch.__version__ == '2.11.0+cu130', torch.__version__
assert torch.version.cuda == '13.0', torch.version.cuda
assert torch.cuda.is_available(), 'Kaggle GPU required'
print(sys.executable,torch.__version__,torch.__file__,torch.cuda.get_device_name())
PY
if [ ! -d "$BASE/src/.git" ]; then git clone https://github.com/higurashi-ai/Haru.git "$BASE/src"; fi
git -C "$BASE/src" checkout --detach 91b2450779f1afdf1a877d7e3ff08c519ab50995
test "$(git -C "$BASE/src" rev-parse HEAD)" = 91b2450779f1afdf1a877d7e3ff08c519ab50995
command -v uv >/dev/null || { echo 'uv is required (Kaggle system tool)'; exit 1; }
if [ ! -e "$BASE/venv/bin/python" ]; then uv venv --python "$SYSTEM_PYTHON" --system-site-packages "$BASE/venv"; fi
PY="$BASE/venv/bin/python"
"$PY" - <<'PY'
import torch,sys
assert sys.version_info[:2] == (3,13)
assert torch.__version__ == '2.11.0+cu130'
assert not torch.__file__.startswith(sys.prefix+'/'), 'Torch is already shadowed locally'
PY
# Allow Haru dependency resolution without upgrades; explicitly constrain CUDA torch.
cat > "$BASE/constraints.txt" <<'CONSTRAINTS'
torch==2.11.0+cu130
transformers==5.20.2
tokenizers==0.25.3
safetensors==0.8.0
huggingface-hub==1.33.0
numpy==2.1.3
scipy==1.17.1
soundfile==0.14.0
sphn==0.2.2
haru-speech==0.2.1
CONSTRAINTS
# Abort before installing if uv intends to add/remove/replace a system CUDA stack.
uv pip install --python "$PY" --constraint "$BASE/constraints.txt" --dry-run "$BASE/src/haru" 2>&1 | tee "$BASE/install-plan.txt"
if grep -E '^[[:space:]]*[+~-][[:space:]]*(torch([=[:space:]]|vision|audio)|triton([=[:space:]]|$)|nvidia-)' "$BASE/install-plan.txt"; then
  echo 'Refusing to duplicate or alter system CUDA packages'; exit 1
fi
uv pip install --python "$PY" --constraint "$BASE/constraints.txt" "$BASE/src/haru"
"$PY" - <<'PY'
import sys,torch,transformers,haru,soundfile,safetensors,tokenizers
from transformers.initialization import no_init_weights
from haru import DuplexConfig,DuplexSession,HaruModel
from haru.audio import prepare_reference
assert torch.__version__ == '2.11.0+cu130'
assert not torch.__file__.startswith(sys.prefix+'/'), 'Torch shadowed locally'
print('Haru dependencies importable; system CUDA torch:',torch.__version__,torch.__file__,'Transformers:',transformers.__version__)
PY
uv pip freeze --python "$PY" > "$BASE/installed-requirements.txt"
