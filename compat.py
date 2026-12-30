import hashlib,os,pathlib,tarfile,subprocess,urllib.request,lzma,re
base='https://deb.debian.org/debian/'
arch='dists/trixie/main/binary-amd64/Packages.xz'
def download(path):
    with urllib.request.urlopen(base+path,timeout=35) as f: return f.read()
index=download(arch)
release=download('dists/trixie/Release').decode()
assert re.search(hashlib.sha256(index).hexdigest()+r'\s+\d+ main/binary-amd64/Packages.xz',release)
target=pathlib.Path('runtime/compat').resolve()
target.mkdir(exist_ok=True)
for para in lzma.decompress(index).decode().split('\n\n'):
    if not para.startswith(('Package: libc6\n','Package: libstdc++6\n','Package: libgcc-s1\n','Package: libgomp1\n')): continue
    d=dict(l.split(': ',1) for l in para.splitlines() if ': ' in l and not l.startswith(' '))
    print(d['Filename'],d['SHA256'],flush=True)
    raw=download(d['Filename'])
    assert hashlib.sha256(raw).hexdigest()==d['SHA256']
    path=pathlib.Path('tmp')/(d['Package']+'.deb')
    path.write_bytes(raw)
    data=subprocess.check_output(['ar','p',str(path),'data.tar.xz'])
    subprocess.run(['tar','--no-same-owner','-xJf','-','-C',str(target),'./usr/lib/x86_64-linux-gnu'],input=data,check=True)
    path.unlink()
