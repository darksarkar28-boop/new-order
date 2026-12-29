#!/usr/bin/env bash
# Reuse the verified Kaggle system CUDA stack; no resolver ever sees torch.
set -euo pipefail
BASE="${1:-/kaggle/temp/ai_3min_gpu/haru-env-retry}"
SYSTEM_PYTHON="${HARU_SYSTEM_PYTHON:-$(command -v python)}"
mkdir -p "$BASE"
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
if [ ! -e "$BASE/venv/bin/python" ]; then
  "$SYSTEM_PYTHON" -m venv --system-site-packages "$BASE/venv"
fi
PY="$BASE/venv/bin/python"
"$PY" - <<'PY'
import sys, torch
from importlib.metadata import version
assert sys.version_info[:2] == (3,13), sys.version
assert torch.__version__ == '2.11.0+cu130'
assert not torch.__file__.startswith(sys.prefix+'/'), 'Torch is shadowed locally'
assert version('transformers')=='5.20.2', 'Expected verified Transformers 5.20.2'
# Report inherited versions rather than guessing or reinstalling them.
# The official package's declared requirements are checked after no-deps install.
for name in ('transformers','tokenizers','safetensors','huggingface-hub','numpy','scipy','soundfile'):
    print(name,version(name),flush=True)
PY
"$PY" -m pip --version
if "$PY" -c 'from importlib.metadata import version; assert version("sphn") == "0.2.2"' 2>/dev/null; then
  echo 'sphn 0.2.2 already available'
else
  # Fail if an incompatible sphn already exists. Do not rewrite the verified base.
  if "$PY" -c 'from importlib.metadata import version; print(version("sphn"))' 2>/dev/null; then
    echo 'Incompatible inherited sphn version'; exit 1
  fi
  "$PY" -m pip install --no-deps 'sphn==0.2.2'
fi
# Install the pinned official package, but resolve NONE of its runtime dependencies.
"$PY" -m pip install --no-deps "$BASE/src/haru"
"$PY" - <<'PY'
import sys, torch, transformers, haru, soundfile, safetensors, tokenizers
from importlib.metadata import version, requires
from packaging.requirements import Requirement
from transformers.initialization import no_init_weights
from haru import DuplexConfig, DuplexSession, HaruModel
from haru.audio import prepare_reference
from haru.models.loaders import resolve_checkpoint, weight_files
assert torch.__version__ == '2.11.0+cu130'
assert not torch.__file__.startswith(sys.prefix+'/'), 'Torch shadowed locally'
assert transformers.__version__ == '5.20.2'
assert version('haru-speech') == '0.2.1'
assert version('sphn') == '0.2.2'
for raw in requires('haru-speech') or []:
    req=Requirement(raw)
    if req.marker and not req.marker.evaluate({'extra':''}): continue
    got=version(req.name)
    assert req.specifier.contains(got, prereleases=True), f'{req}: installed {got}'
print('Haru runtime imports and declared dependencies verified:',version('haru-speech'),torch.__version__,torch.__file__,transformers.__version__)
PY
"$PY" -m pip freeze > "$BASE/installed-requirements.txt"
