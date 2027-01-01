# Direct3D-V3 1.1 — house exterior

**Completed native geometry and native 4K albedo.** This is a single-image 3D asset, not a designed CAD/BIM building or interior. The native geometry is inferred from the reference, and unseen details may differ.

- Original RGB input: [house reference](../inputs/house.png). Masked source: [RGB foreground](rgb_foreground.png).
- Official VecShape: 4096 latents, 50 steps, CFG 5; official native Direct3D-V3 1.1 512³→1024³ cascade: 15 steps each, CFG 4, seed 2026. Original raw stage geometry preserved, FP16 backbone and original FP32 decoder on interactive Kaggle T4×2.
- Original source revision `9e5dbb7604f8e641735939c6b53a68f8d451c610`; model revision `f0054d67677fdc33b627d7420092ea44764421fa`; native albedo checkpoint SHA256 `eda525e125fe5af79297b2767462d0e17fc9af3489f24558ea490741614e5493`. 15/15 native albedo steps, 1024³ texture resolution, 4096² UV atlas, CFG 2, seed 2026, shift 2.
- Raw 1024 mesh: 9,101,273 vertices, 18,192,662 triangles. Practical mesh: 1,002,631 vertices, 2,000,000 triangles, not watertight. Native textured mesh: 1,349,186 seam-split vertices, 2,000,000 triangles.
- Actual native texture output: 81,880,780-byte GLB; 14,705,318-byte PNG. Embedded atlas and standalone PNG pixel-identical, 4096×4096 RGB; all 9,982,225 native color samples finite within [0,1].
- Geometry 1024 stage resumed from step 4; 11 remaining steps plus decode took 1843.92 seconds. Native texture bake 189.71 seconds; session recovery and compilation time not included.
- [Texture and eight genuine Blender views](texture_contact.jpg). Packed Blender file uses the exact native UV atlas, reopened and verified. Rendered on Blender CPU; not screenshots of the GUI.

## Download exact original files

Download [manifest.json](manifest.json) and [restore.py](restore.py) into the same folder, then run `python restore.py`. It downloads the binary parts, verifies each SHA-256, reconstructs all original outputs and verifies final SHA-256. No approximation or re-encoding.

| Output | Description |
|---|---|
| minotaur_1024_raw.glb | Actual raw 18.19M-triangle model output |
| minotaur_1024_2m.glb | Practical 2M-triangle mesh used by native texture model |
| minotaur_1024_native_4k_albedo.glb | Textured 3D result |
| minotaur_native_albedo_4096.png | Native 4K UV albedo |
| native_colors.npz | Native color sample coordinates and colors |
| House_textured.blend | Packed Blender project |

[Native texture metrics](result.json) · [1024 geometry metrics](stage_1024_result.json) · [Native texture step count](progress.json) · [Blender render script](render_house.py) · [Packed atlas verification](reopen.log).

No rig, interior, UV-based roughness/metalness atlas, architectural semantic objects, or 1536 claim.
