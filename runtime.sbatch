#!/bin/bash
#SBATCH --job-name=qwen9b-runtime
#SBATCH --partition=all
#SBATCH --time=00:12:00
#SBATCH --cpus-per-task=2
#SBATCH --mem=3G
#SBATCH --output=logs/runtime-%j.log
set -eu
source env.sh
python3 -u - <<'PY'
import hashlib,json,urllib.request,pathlib,subprocess
tag='b13774'
meta=json.load(urllib.request.urlopen('https://api.github.com/repos/ggml-org/llama.cpp/releases/tags/'+tag,timeout=18))
assets={a['name']:a for a in meta['assets']}
for prefix in ['','cudart-']:
    a=assets[prefix+'llama-'+tag+'-bin-ubuntu-cuda-12.8-x64.tar.gz']
    print(a['name'],a['digest'])
    out=pathlib.Path('tmp')/a['name']
    subprocess.run(['curl','--fail','-LsS','--retry','3','--max-time','320','-o',str(out),a['browser_download_url']],check=True)
    sha=hashlib.sha256()
    with out.open('rb') as f:
        for block in iter(lambda:f.read(4194304),b''): sha.update(block)
    assert 'sha256:'+sha.hexdigest()==a['digest']
    print('SHA256 verified',a['name'])
    subprocess.run(['tar','--no-same-owner','-xzf',str(out),'-C','runtime'],check=True)
    out.unlink()
PY
find runtime -name llama-cli -o -name libcublas.so.12 -o -name llama-server
ldd --version | head -1
