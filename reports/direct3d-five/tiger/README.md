# Tiger: Direct3D V3 1.1 genuine native textured asset
**Complete, verified Jan 1**. Original RGB [input](../inputs/tiger.png) (1536×1024; SHA-256 b0715d7f205965403649da7d2ba62bc187162387c8c6c596cce719e0c3178565), exact background-removed [model input](rgb_foreground.png). Prompt: realistic full-body Bengal tiger shown on a white background, paws and curved tail visible. This is a static 3D model, not a rig or animation.

[Input and seven actual Blender texture/material views](texture_contact.jpg).

| Stage | Output | Measured sampling |
|---|---|---|
| VecShape native coarse | 399,136 triangles; 199,696 vertices | 307.2 s sampler, 364.8 s total |
| Direct3D 512³ | 390,422 triangles; 195,199 vertices; watertight | 15/15, 29.37 s |
| Direct3D 1024³ | 1,542,494 triangles; 771,419 vertices; watertight; raw = practical | 15/15, 181.17 s |
| Direct3D native 1024³ albedo | 4,096×4,096 RGB UV atlas; 829,403 seam-split vertices; 1,542,494 triangles | 15/15, 159.13 s bake |

Exact model settings: original color input, VecShape 4096 latents/50 steps CFG5; Direct3D V3 1.1 512→1024 geometry 15 steps each CFG4, seed 2026, FP16 backbone and exact FP32 decoder, dual T4; official native albedo 15 steps CFG2, seed 2026, 4096² UV. The native albedo checkpoint SHA-256 is eda525e125fe5af79297b2767462d0e17fc9af3489f24558ea490741614e5493. Native colors: 852,661 finite RGB voxels in [0,1]. Embedded GLB atlas pixels match original PNG exactly. Actual Blender 4.3.2 project reopened and packed PNG SHA matched; front, back, both sides, 3/4 and both unlit albedo sides are rendered from native geometry. Left/back infer appearance from single reference; lighter surface, softened stripes and geometry artifacts visible. No rig, normal/roughness/metallic textures or independently measured anatomical accuracy.

## Download actual mesh and Blender project
Files are split only for reliable repository delivery. Download [restore.py](restore.py) and [manifest.json](manifest.json) into a folder, then run `python restore.py`; it fetches all exact parts and validates each and every final SHA. Outputs retain original runner filenames (Minotaur was a generic inherited internal filename; all files here are tiger).
- GLB native textured: 55,988,464 bytes, SHA caa1bd735b99f3acc201584aaa93cf8a0841538c49e0fb61d704cca947fa37dd
- Untextured 1024³ raw GLB (same hash as practical mesh): 27,767,736 bytes, SHA 99bc2fc6724f0f40a2f8c724bcf7f6515fc112d098b27850cf20111c4bf135b7
- Native 4K PNG: 10,936,044 bytes, SHA a9274a7b56c0375b9e2228a1d79533c55816effeabb9a823bdacb728311e513a
- Packed Tiger_textured.blend: SHA 0fe365eda182cd423c209ba4afda1170fd6781473b221f91626eb27a0f04ff1c
- [Native albedo metrics](result.json), [1024 stage](stage_1024_result.json), [512 stage](stage_512_result.json), [VecShape metrics](vecshape_result.json), [15/15 texture progress](progress.json), [reproducible Blender rendering script](render_tiger.py).
