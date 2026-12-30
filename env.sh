ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)" || exit 1
export ROOT
cd "$ROOT" || exit 1
test "$(pwd -P)" = "$ROOT" || exit 1
export HOME="$ROOT" TMPDIR="$ROOT/tmp" XDG_CACHE_HOME="$ROOT/cache" HF_HOME="$ROOT/cache/hf"
export CUDA_CACHE_PATH="$ROOT/cache/cuda" PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1
export MODEL="$ROOT/models/Qwen3.5-9B-Q8_0.gguf"
