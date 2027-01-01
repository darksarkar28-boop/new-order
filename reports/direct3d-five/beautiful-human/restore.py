"""Restore actual downloaded native outputs; verify every part and final SHA."""
import pathlib,hashlib,json,gzip,shutil,urllib.request
P=pathlib.Path(__file__).resolve().parent
M=json.loads((P/'manifest.json').read_text())
def sha(f):
 with f.open('rb') as x:return hashlib.file_digest(x,'sha256').hexdigest()
for name,s in M.items():
 joined=P/(name+'.joined')
 joined.parent.mkdir(parents=True,exist_ok=True)
 with joined.open('wb') as out:
  for part in s['parts']:
   local=P/'parts'/part['file']
   if not local.exists():
    local.parent.mkdir(exist_ok=True)
    urllib.request.urlretrieve('https://raw.githubusercontent.com/darksarkar28-boop/new-order/main/reports/direct3d-five/beautiful-human/parts/'+part['file'],local)
   assert local.stat().st_size==part['bytes'] and sha(local)==part['sha256']
   with local.open('rb') as b:shutil.copyfileobj(b,out)
 dest=P/name
 dest.parent.mkdir(parents=True,exist_ok=True)
 if s['compression']=='gzip':
  assert sha(joined)==s['gzip_sha256']
  with gzip.open(joined,'rb') as x,dest.open('wb') as y:shutil.copyfileobj(x,y)
 else: joined.replace(dest)
 assert dest.stat().st_size==s['bytes'] and sha(dest)==s['sha256']
 joined.unlink(missing_ok=True)
 print('verified',dest.name,sha(dest))

