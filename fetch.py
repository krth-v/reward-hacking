import hashlib,json,pathlib,time,urllib.request
import sys
model=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'model.json'))
for name,size,sha in model['shards']:
    dest=pathlib.Path('models')/name
    partial=dest.with_suffix('.part')
    if dest.exists() and dest.stat().st_size==size:
        continue
    url='https://huggingface.co/{repo}/resolve/{revision}/'.format(**model)+name
    for attempt in range(5):
        pos=partial.stat().st_size if partial.exists() else 0
        digest=hashlib.sha256()
        if pos:
            with partial.open('rb') as f:
                for block in iter(lambda:f.read(8388608),b''): digest.update(block)
        if pos==size: break
        print(name,'starting at',pos,'of',size,flush=True)
        try:
            req=urllib.request.Request(url,headers={'Range':f'bytes={pos}-'} if pos else {})
            with urllib.request.urlopen(req,timeout=70) as resp:
                if pos and resp.status!=206:
                    raise RuntimeError('Resume unavailable')
                with partial.open('ab') as f:
                    for block in iter(lambda:resp.read(4194304),b''):
                        f.write(block)
                        digest.update(block)
                        if f.tell() % 2147483648 == 0: print(f.tell(),time.strftime('%T'),flush=True)
            if partial.stat().st_size==size: break
        except (OSError,RuntimeError) as e:
            print(str(e)[:100],flush=True)
            time.sleep(3+attempt*3)
    assert partial.stat().st_size==size and digest.hexdigest()==sha, 'integrity check failed: '+name
    partial.rename(dest)
    print('SHA256 verified',dest,flush=True)
