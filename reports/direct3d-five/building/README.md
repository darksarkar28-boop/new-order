# Modern office building — Direct3D V3 1.1

**Completed native 1024³ geometry and native 4K albedo.** Recovered after GPU quota exhaustion through a CPU-only file listing, no rerun or texture substitution.

Input: [exact original RGB reference](../inputs/building.png), 1536×1024, SHA-256 e5978f9d48eadc2ac23ccd2ce949b1038ea7a5c3b5e610175fa824f02756b66c. VecShape 4096 latents, 50 steps CFG5; official Direct3D 512³→1024³ stages 15 steps each CFG4 seed2026. Interactive dual T4, FP16 backbone/original FP32 decoder. Exact foreground SHA-256 db3e4137b4fe50dbfdad532fc0a77ba3f72f87eef9ce7d1d5244dc9740c83829.

| Output | Vertices | Triangles | Bytes |
|---|---:|---:|---:|
| Raw 1024³ GLB | 12,195,336 | 24,393,000 | 439,060,820 |
| Practical simplified GLB | 999,239 | 2,000,000 | 35,991,644 |
| Native 4K textured GLB | 1,338,526 | 2,000,000 | 82,533,344 |

Geometry stage 1024 resumed 11 completed steps; four new steps and decode took 715.947 s. Native albedo 15/15 at 1024³, UV atlas 4096×4096 RGB, CFG2, time shift 2, seed2026; bake 125.153 s. Source revision 9e5dbb7604f8e641735939c6b53a68f8d451c610, model revision f0054d67677fdc33b627d7420092ea44764421fa, official native albedo weight SHA-256 eda525e125fe5af79297b2767462d0e17fc9af3489f24558ea490741614e5493. GLB and standalone atlas verified against exact model result hashes. Embedded atlas and standalone PNG pixel-identical; all 13,015,488 native color samples finite within [0,1].

![Eight actual Blender material / unlit albedo views](texture_contact.jpg)

Packed Blender 4.3.2 project reopened and native atlas matched exact original PNG SHA-256. Blender import retains 1,338,526 vertices and reports 1,999,999 face polygons vs model GLB 2,000,000 triangles; exact original GLB is preserved. Practical mesh not watertight: visible roof opening and back-face artifacts. Exterior surface only, not CAD/BIM, certified measurements, interior or separate editable architectural elements. No roughness/metallic texture or 1536 claim.

## Download exact files

- [Raw and practical geometry manifest](geometry_manifest.json) + [geometry_restore.py](geometry_restore.py). Download both to one directory and execute `python geometry_restore.py`; reconstructs both original GLBs from exact SHA-256 verified parts.
- [Native textured GLB, 4K atlas, native colors and packed Blender manifest](manifest.json) + [restore.py](restore.py). Save both in one folder and execute `python restore.py` to restore original files byte-for-byte.
- [Texture result](result.json) · [15/15 progress](progress.json) · [status](status.json) · [independent pixel verification](verification.json) · [Blender render script](render_building.py) · [reopen log](reopen.log) · [1024 geometry metrics](stage_1024_result.json).
