"""Recreate byte-identical generated GLB from repository parts. Usage: python restore_glb.py G03"""
from pathlib import Path
import sys,json,hashlib,gzip,os
case=Path(__file__).resolve().parent/sys.argv[1]
m=json.loads((case/'parts_manifest.json').read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
parts=[]
for x in m['parts']:
 b=(case/'parts'/x['file']).read_bytes()
 assert len(b)==x['bytes'] and sha(b)==x['sha256'],x['file']
 parts.append(b)
packed=b''.join(parts);assert sha(packed)==m['gzip_sha256']
raw=gzip.decompress(packed);assert sha(raw)==m['glb_sha256']
out=case/'model_geometry.glb';tmp=out.with_suffix('.tmp');tmp.write_bytes(raw);os.replace(tmp,out)
print(out, len(raw), sha(raw))
