#!/bin/bash
set -eu
source "$(dirname "${BASH_SOURCE[0]}")/env.sh"
compat="$ROOT/runtime/compat/usr/lib/x86_64-linux-gnu"
bin="$ROOT/runtime/llama-b13774"
cuda="$ROOT/runtime/cudart-llama-b13774-bin-ubuntu-cuda-12.8-x64"
app=llama-cli
if [[ ${1:-} == --server ]]; then app=llama-server; shift; fi
cd "$bin"
exec "$compat/ld-linux-x86-64.so.2" --library-path "$compat:$bin:$cuda${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}" "$bin/$app" "$@"
