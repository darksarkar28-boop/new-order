"""Restore the original audio archives exactly, without re-encoding."""
import hashlib,json,pathlib,sys,zipfile
root=pathlib.Path(__file__).resolve().parent
manifest=json.loads((root/'parts_manifest.json').read_text())
dest=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else 'restored_audio').resolve()
dest.mkdir(parents=True,exist_ok=True)
for key,entry in manifest.items():
 archive=dest/entry['archive']
 h=hashlib.sha256()
 with archive.open('wb') as out:
  for p in entry['parts']:
   b=(root/p['name']).read_bytes()
   assert len(b)==p['bytes'] and hashlib.sha256(b).hexdigest()==p['sha256'],p['name']
   out.write(b);h.update(b)
 assert archive.stat().st_size==entry['bytes'] and h.hexdigest()==entry['sha256'],key
 with zipfile.ZipFile(archive) as z:
  assert sorted(z.namelist())==sorted(entry['files'])
  for name in z.namelist():
   assert (dest/name).resolve().is_relative_to(dest),name
  assert z.testzip() is None
  z.extractall(dest)
 print(key,len(entry['files']),'verified')
