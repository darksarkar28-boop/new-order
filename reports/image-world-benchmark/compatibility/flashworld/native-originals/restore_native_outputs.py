"""Recover ten generated FlashWorld SPZs, F11 original Blender file and notebook archive."""
import pathlib, json, hashlib, sys, tarfile, gzip, struct
root=pathlib.Path(__file__).resolve().parent
dest=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else 'restored_native').resolve()
dest.mkdir(parents=True,exist_ok=True)
def restore(entry):
 p=dest/entry['filename'];h=hashlib.sha256()
 with p.open('wb') as f:
  for part in entry['parts']:
   b=(root/part['name']).read_bytes()
   assert len(b)==part['bytes'] and hashlib.sha256(b).hexdigest()==part['sha256'],part['name']
   f.write(b);h.update(b)
 assert p.stat().st_size==entry['bytes'] and h.hexdigest()==entry['sha256'],p.name
 return p
for key,entry in json.loads((root/'native_world_manifest.json').read_text()).items():
 p=restore(entry)
 if p.suffix=='.spz':
  with gzip.open(p,'rb') as f:
   _,version,splats=struct.unpack('<III',f.read(12))
  assert version==3 and splats==entry['splats']
 print(key,'verified',p.name)
n=json.loads((root/'notebook_manifest.json').read_text());p=restore(n)
with tarfile.open(p,'r:xz') as z:
 for f in n['files']:
  b=z.extractfile(f['name']).read()
  assert len(b)==f['bytes'] and hashlib.sha256(b).hexdigest()==f['sha256']
  out=dest/f['name'];assert out.resolve().is_relative_to(dest);out.write_bytes(b)
 print(len(n['files']),'original notebooks verified')
