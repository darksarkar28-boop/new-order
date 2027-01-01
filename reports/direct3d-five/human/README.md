# Full adult male human: Direct3D V3 1.1 native textured asset

**Complete, verified Jan 1.** [Original 1024×1536 RGB reference](../inputs/human.png) (SHA-256 791e4be74e4e31d1ea8b41af5870eb84f27cc2c0dbdb5b6151232e907488d404), exact [background-removed input](rgb_foreground.png). The original reference depicts a complete adult man in a navy T-shirt, beige trousers and white shoes standing so the entire body is visible.

[Input and eight actual Blender material and albedo views](texture_contact.jpg).

| Stage | Actual output | Measured sampling |
|---|---|---|
| VecShape native coarse | 491,036 triangles; 245,513 vertices; not watertight | 302.32 s sampler, 365.66 s total |
| Direct3D 512³ | 478,798 triangles; 239,393 vertices; watertight | 15/15, 34.69 s |
| Direct3D 1024³ | 1,901,864 triangles; 950,932 vertices; watertight; raw = practical | 15/15, 240.19 s |
| Native 1024³ albedo | 4096×4096 RGB UV atlas; 1,016,532 seam-split vertices; 1,901,864 triangles | 15/15, 343.74 s bake |

Same exact official settings as the five-case benchmark: VecShape 4096 latents/50 steps CFG5; Direct3D V3 1.1 native 512→1024 geometry 15 steps each CFG4 seed 2026; experimental FP16 backbone with exact FP32 decoder on two T4s; official native albedo 15 steps CFG2, seed 2026, 4096² UV. Native weight SHA eda525e125fe5af79297b2767462d0e17fc9af3489f24558ea490741614e5493. All 1,053,733 native RGB color voxels finite in [0,1]; embedded atlas and PNG exact pixel equality. Packed Blender 4.3.2 project reopened and its PNG SHA verified.

Front and side renders preserve recognizable full-body proportions, clothes and face. Inferred rear hair, clothing and fingers are less detailed; the face highlights and eye texture are slightly soft. No rig, skinning, discrete garments, normal/roughness/metallic maps or measured anatomical accuracy. The mesh is editable but requires retopology and rigging for animation.

## Download native 3D assets

Download [restore.py](restore.py) and [manifest.json](manifest.json) into the same folder and run `python restore.py` to reconstruct exact binary files from parts. Inherited filenames beginning with Minotaur are runner names only; these contain the human mesh.

- Textured GLB: 62,842,368 bytes; SHA-256 73b9a9a66fa064b4bb27909d93b9f2fe0b69d7108ea9eb91b529e4282d69b052.
- Untextured raw/practical GLB (identical): 34,234,328 bytes; SHA-256 743102f04911fc2efa7824a624e52455508b4baa4158b30fde330ace94763f9e.
- Native 4K PNG: 7,489,378 bytes; SHA-256 b063787d875a2a74148eefa2c98d55ff1272384613b3ea8ea6928e7266dcd94d.
- Packed Human_textured.blend SHA-256 db1379d908d3e4d0769b6cfe2112b299da7cfc278d6ce6118ab3842368046b6a.
- [Native albedo result](result.json), [geometry 1024](stage_1024_result.json), [geometry 512](stage_512_result.json), [VecShape result](vecshape_result.json), [15/15 texture progress](progress.json), [Blender render script](render_human.py).
