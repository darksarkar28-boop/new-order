import sys,zipfile,json,hashlib,struct,gzip,pathlib,numpy as np
from PIL import Image
from io import BytesIO
root=pathlib.Path(__file__).parent
p=pathlib.Path(sys.argv[1]); skip=set(sys.argv[2:])
sha=lambda b:hashlib.sha256(b).hexdigest()
git=lambda b:hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def audit_glb(b,r):
 magic,ver,s=struct.unpack_from('<4sII',b)
 assert (magic,ver,s)==(b'glTF',2,len(b))
 jn,jtyp=struct.unpack_from('<I4s',b,12);assert jtyp==b'JSON'
 d=json.loads(b[20:20+jn]);bn,btyp=struct.unpack_from('<I4s',b,20+jn);assert btyp==b'BIN\x00'
 buf=memoryview(b)[28+jn:28+jn+bn];assert len(buf)==bn
 def accessor(i,n,dtypes):
  a=d['accessors'][i];v=d['bufferViews'][a['bufferView']]
  dtype=np.dtype(dtypes[a['componentType']]);off=v.get('byteOffset',0)+a.get('byteOffset',0)
  stride=v.get('byteStride',dtype.itemsize*n)
  return np.ndarray((a['count'],n),dtype=dtype,buffer=buf,offset=off,strides=(stride,dtype.itemsize))
 vs=fs=0;lo=[];hi=[]
 for mesh in d['meshes']:
  for q in mesh['primitives']:
   assert q.get('mode',4)==4
   v=accessor(q['attributes']['POSITION'],3,{5126:'<f4'})
   ix=accessor(q['indices'],1,{5121:'u1',5123:'<u2',5125:'<u4'})
   assert len(v)>0 and len(ix)>0 and len(ix)%3==0 and np.isfinite(v).all() and np.max(ix)<len(v)
   vs+=len(v);fs+=len(ix)//3;lo.append(v.min(0));hi.append(v.max(0))
 bounds=[np.min(lo,axis=0).tolist(),np.max(hi,axis=0).tolist()]
 assert (vs,fs)==(r['vertices'],r['triangles']) and np.allclose(bounds,r['bounds'],rtol=0,atol=1e-7)
 return dict(valid_glb=True,finite_vertices=True,valid_indices=True,vertices=vs,triangles=fs,bounds=bounds,file_bytes=len(b),sha256=sha(b))
with zipfile.ZipFile(p) as z:
 assert len(z.namelist())==len(set(z.namelist())) and z.testzip() is None
 s=json.loads(z.read('status.json'));raw=z.read('fixture_manifest.json');assert sha(raw)=='6f583cd6dbcf25700be1373f967ead15a954d81b38ae09cbb2cba39067c2afa6'
 m=json.loads(raw);cs={c['id']:c for c in m['cases']}; print('status',s['status'],'completed',s.get('completed'))
 for c in s.get('completed',[]):
  r=json.loads(z.read(c+'/result.json'));assert r['status']=='generated_unreviewed' and r['dual_telemetry']['forward_count']==30 and r['dual_telemetry']['first_forward_complete'] and r['settings']==s['settings'] and r['model_revision']==s['model_revision'] and r['source_revision']==s['source_revision']
  assert r['fixture_manifest_sha256']==sha(raw)
  for n,x in cs[c]['files'].items():
   b=z.read(c+'/'+n);assert sha(b)==x['sha256'] and len(b)==x['bytes']
  for n,h in r['output_sha256'].items():assert sha(z.read(c+'/'+n))==h
  b=z.read(c+'/model_geometry.glb');a=audit_glb(b,r['reloaded_glb'])
  assert (a['vertices'],a['triangles'])==(r['model_geometry']['vertices'],r['model_geometry']['triangles'])
  for name in ('input_reference.png','model_front_points.png','model_back_points.png'):
   im=Image.open(BytesIO(z.read(c+'/'+name)));assert im.size==(512,512);im.verify()
  print(c,r['category'],round(r['seconds'],2),a['vertices'],a['triangles'],r['model_geometry']['watertight'],a['sha256'],flush=True)
  if c in skip:continue
  d=root/c;d.mkdir(exist_ok=True)
  for n in [*cs[c]['files'],*r['output_sha256'],'result.json']:(d/n).write_bytes(z.read(c+'/'+n))
  (d/'independent_glb_audit.json').write_text(json.dumps(a,indent=2)+'\n')
  packed=gzip.compress(b,compresslevel=3,mtime=0);parts=[];pd=d/'parts';pd.mkdir(exist_ok=True)
  for i,off in enumerate(range(0,len(packed),6*2**20)):
   ch=packed[off:off+6*2**20];name=f'model_geometry.glb.gz.part{i:02d}';(pd/name).write_bytes(ch);parts.append(dict(file=name,bytes=len(ch),sha256=sha(ch),git_blob_sha1=git(ch)))
  (d/'parts_manifest.json').write_text(json.dumps(dict(glb_sha256=sha(b),gzip_sha256=sha(packed),parts=parts),indent=2)+'\n')
print('archive SHA256',sha(p.read_bytes()))
