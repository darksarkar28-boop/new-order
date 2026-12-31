import pathlib, json, hashlib, gzip, shutil, tarfile
root=pathlib.Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
for filename,m in json.loads((root/'manifest.json').read_text()).items():
    dest=root/filename
    archive=root/(filename+'.gz')
    with archive.open('wb') as f:
        for p in m['parts']:
            b=(root/'parts'/p['file']).read_bytes()
            assert len(b)==p['bytes'] and sha(b)==p['sha256'],p['file']
            f.write(b)
    assert sha(archive.read_bytes())==m['gzip_sha256']
    with gzip.open(archive,'rb') as f,dest.open('wb') as g:shutil.copyfileobj(f,g)
    assert dest.stat().st_size==m['bytes'] and sha(dest.read_bytes())==m['sha256'],filename
    print('VERIFIED',dest)

if (root/'blend_manifest.json').exists():
    m=json.loads((root/'blend_manifest.json').read_text())
    dest=root/m['file']
    with dest.open('wb') as f:
        for p in m['parts']:
            b=(root/'parts'/p['file']).read_bytes()
            assert len(b)==p['bytes'] and sha(b)==p['sha256'],p['file']
            f.write(b)
    assert dest.stat().st_size==m['bytes'] and sha(dest.read_bytes())==m['sha256']
    print('VERIFIED',dest)
