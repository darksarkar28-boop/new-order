import hashlib,json,gzip,io,pathlib,urllib.request,shutil
root=pathlib.Path(__file__).resolve().parent
m=json.loads((root/'geometry_manifest.json').read_text())
for name in ['raw','practical']:
 x=m[name]; compressed=root/(x['file']+'.gz')
 with compressed.open('wb') as dest:
  for part in x['parts']:
   p=root/part['path']; b=p.read_bytes(); assert len(b)==part['size']; assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\\0'+b).hexdigest()==part['git_blob_sha'];dest.write(b)
 with gzip.open(compressed,'rb') as src,(root/x['file']).open('wb') as dest:shutil.copyfileobj(src,dest)
 p=root/x['file'];h=hashlib.sha256(p.read_bytes()).hexdigest();assert h==x['sha256'] and p.stat().st_size==x['bytes'];print(p.name,h)
 compressed.unlink()
