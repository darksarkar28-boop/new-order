import bpy,hashlib,sys
from pathlib import Path
p=Path(sys.argv[sys.argv.index('--')+1])
expected=hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
images=[x for x in bpy.data.images if tuple(x.size)==(4096,4096) and x.packed_file is not None]
assert images
actual=[hashlib.sha256(bytes(x.packed_file.data)).hexdigest() for x in images]
assert expected in actual
print('PACKED_ATLAS_EXACT',expected, 'mesh polygons',sum(len(o.data.polygons) for o in bpy.context.scene.objects if o.type=='MESH'))
