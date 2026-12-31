#!/usr/bin/env python3
"""Reconstruct a native GLB from the published gzip parts and verify all hashes."""
import argparse, pathlib, hashlib, json, gzip, shutil, tempfile
p=argparse.ArgumentParser(__doc__)
p.add_argument("manifest",type=pathlib.Path)
p.add_argument("output",type=pathlib.Path)
a=p.parse_args()
data=json.loads(a.manifest.read_text())
def digest(path):
    with path.open("rb") as f: return hashlib.file_digest(f,"sha256").hexdigest()
with tempfile.TemporaryDirectory() as td:
    packed=pathlib.Path(td)/"mesh.glb.gz"
    with packed.open("wb") as w:
        for row in data["parts"]:
            path=a.manifest.parent/row["file"]
            assert path.stat().st_size==row["bytes"] and digest(path)==row["sha256"],row["file"]
            with path.open("rb") as r: shutil.copyfileobj(r,w)
    assert digest(packed)==data["gzip_sha256"]
    out=a.output.with_name(a.output.name+".tmp")
    with gzip.open(packed,"rb") as r, out.open("wb") as w: shutil.copyfileobj(r,w)
    assert digest(out)==data["glb_sha256"]
    out.replace(a.output)
print("Verified:",a.output,a.output.stat().st_size,data["glb_sha256"])
