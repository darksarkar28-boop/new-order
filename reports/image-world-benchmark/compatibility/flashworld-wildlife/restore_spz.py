"""Reassemble exact native SPZ scene from the nine GitHub files per case.
Run: python restore_spz.py F11 (or F12) after cloning/downloading this directory.
"""
from pathlib import Path
import argparse, hashlib, json, os
ROOT=Path(__file__).resolve().parent
M=json.loads((ROOT/'scene_parts.json').read_text())
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('case', choices=sorted(M))
p.add_argument('--output', type=Path)
a=p.parse_args(); meta=M[a.case]
out=a.output or ROOT/'outputs'/a.case/'gaussians.spz'
temp=out.with_name(out.name+'.tmp')
out.parent.mkdir(parents=True,exist_ok=True)
try:
    digest=hashlib.sha256(); total=0
    with temp.open('wb') as f:
        for part in meta['parts']:
            data=(ROOT/'outputs'/a.case/'parts'/part['file']).read_bytes()
            if len(data)!=part['bytes'] or hashlib.sha256(data).hexdigest()!=part['sha256']:
                raise ValueError('Part differs: '+part['file'])
            digest.update(data); total+=len(data); f.write(data)
    if total!=meta['size_bytes'] or digest.hexdigest()!=meta['sha256']:
        raise ValueError('Reconstructed scene failed verification')
    os.replace(temp,out)
    print(f'{out}: {total} bytes; verified SHA-256 {digest.hexdigest()}')
finally:
    if temp.exists(): temp.unlink()
