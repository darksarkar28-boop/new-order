# Minotaur — final native Direct3D-V3 1.1 4K texture (1536 geometry)

**Completed:** 15/15 final geometry steps and 15/15 native albedo steps. Raw 1536³ geometry has 13,055,840 triangles, while textured practical version has 2,000,000 triangles, 1,200,602 UV seam-split vertices. The exact raw and practical meshes are [published separately](../README.md).

![Actual six-view Blender 4.3.2 renders](texture_contact.jpg)

## Exact inputs and model
- Geometry: 1536 practical GLB SHA256 `5e50605976860835eefae167334994c50aa7a38ed61c90cad402034127d79f4c`, 2M triangles.
- Original RGB foreground SHA256 `84923d1cd3b96e807c1e2028ecc0a56c19d8019804a087b6ce526fae62197944`; [exact inputs](../INPUTS.md).
- Official native texture model `texture_transformers_1024` weight SHA256 `eda525e125fe5af79297b2767462d0e17fc9af3489f24558ea490741614e5493`; model revision `f0054d67677fdc33b627d7420092ea44764421fa`, source revision `9e5dbb7604f8e641735939c6b53a68f8d451c610`. Dual T4, FP16 split backbone and original FP32 decoder; strict efficient SDPA.
- Native 1024³ color lattice, 4096×4096 UV atlas, 15 steps, CFG 2.0, time shift 2.0, seed 2026. xatlas 0.0.11 and nvdiffrast 0.4.0. [Pinned runner](../minotaur_native_texture.py), [result](result.json), [progress](progress.json), [status](status.json).

## Verified outputs
| Artifact | Bytes | SHA256 |
|---|---:|---|
| Textured GLB | 74,117,132 | `6029a87c14be116df0c75505ea00864bac9b1cf5c457daeeb995ac1d38f004c8` |
| Exact PNG 4096² RGB | 11,696,269 | `6704e330ec81020316ffee41cb23d5d36c4666fd7b0d4334ebe6efb0ebe34923` |
| Native colors NPZ | 33,475,216 | `779f23af76d85083d3a44e943b64a1b2abc8c4f536e8cfc542fcbf32fb22b098` |
| Packed Blender project | 89,364,539 | `2dab8b48a84737e126772deab474f46afdc43ca5ed41a5ed8d778bb64a30e01a` |

Native sampled colors are 3,196,670 RGB voxels, finite float32 in [0,1], SD 0.133134. The embedded GLB atlas is pixel-identical to the standalone PNG. The measured native UV bake was 223.26 s; observed early albedo steps took about 43s each, but full elapsed inference was not verified due to editor disconnect. All 15 steps and native bake independently verified from durable files. Packed Blender project reopened successfully: 4096², packed PNG SHA256 matches standalone. GPU stopped after verification, 0 Active Events, no batch job.

## Blender review
Four lit material views and two unlit emission views at 720×720, actual rendered geometry/texture, not generated images. Front and 3/4 clearly show horn ridges, hair, tattoos, armor relief and axe engraving. Back geometry is real but color is substantially plainer and underspecified because only a front reference was available. This is albedo only; metallic and roughness values are defaults, not predicted maps; no rig or animation.

[Front](render/front_material.png) · [3/4](render/threequarter_material.png) · [Back](render/back_material.png) · [Detail](render/upper_detail_material.png) · [Unlit front](render/front_albedo.png) · [Unlit back](render/back_albedo.png) · [Render source](render_native_texture_repack.py).

## Download and reconstruct
Download this folder (or clone repository) then run `python restore.py` within it. It verifies each part and exact SHA256, and reconstructs all four files without loss. [Native GLB/PNG/NPZ manifest](manifest.json) · [Packed .blend manifest](blend_manifest.json). Blender can open the reconstructed GLB or the packed Blender file directly. [Intermediate 1024 texture](../native-texture-1024/README.md) remains available for comparison.
