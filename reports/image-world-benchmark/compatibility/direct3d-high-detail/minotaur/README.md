# Minotaur high-detail — in progress

Source: [PixelArtistry video](https://www.youtube.com/watch?v=TndjQQES_qA), [workflows at commit d53bd347](https://github.com/pixelartistry/PixelArtistry-Direct3D-V3-1.1/tree/d53bd347ad3c31133c56c1501567bb80951c5468). Creator compared detailed fantasy, hard-surface, and portrait examples, used an AI-generated coarse mesh before a 512/1024/1536 cascade, and reviewed raw surface detail. Creator's own README states his low VRAM figures were measured on a 16GB RTX 5080 rather than an actual 8GB card. This new test is an independent adaptation using Vaibhav's exact screenshot crop, generated white-clay conditioning, VecShape 4096 latents/50 steps then full 1536 cascade with official exact checkpoints and FP16 backbone/FP32 decoder on two T4s (experimental, not equivalent to BF16). [Exact inputs](INPUTS.md). [Interactive Kaggle notebook](https://www.kaggle.com/code/mojamsardar/minotaur-direct3d-v3-1-1-high-detail/edit). [Source-only reproduction notebook](Minotaur_Direct3D_V3_1_1_High_Detail.ipynb).

At 17:54 IST hardware, gated DINO access and input hashes passed; no actual meshes yet. Do not mistake the input clay picture for a generated 3D model. Raw and practical meshes, timings, and actual shaded Blender renders will be appended when verified.

## Verified genuine VecShape coarse mesh

At 18:06 IST all 50 actual denoising steps completed, then native surface extraction exported **746,620 vertices / 1,493,416 triangles** (339.09s native generation including extraction, 387.28s including model load and segmentation). It is not watertight; source output preserved. File SHA256 `b29a3b3aa7dfdf140e65553cb5f7764fc722a7bebe6655161c56dc628683d868` verified after downloading archive SHA256 `7c2df8cd15c44d5e6b8eadec29548e627386e018c9caeb3e008838d939808804`. [Coarse result](vecshape_result.json), [actual checkpoint weights](vecshape_weights.json), [attention probe](vecshape_adapter.json), [exact RGB foreground](rgb_foreground.png), [exact clay foreground](clay_foreground.png), [GLB parts manifest](coarse_parts/parts_manifest.json). No handcrafted coarse geometry or texture. Refiner setup now running. Revised cascade [source](cascade_revised.py) adds strict efficient SDPA and exact per-stage native array/generator state checkpoints; intended same resolution/steps/seed and weights.

## Real Blender preview of the native coarse GLB

Rendered in Blender 4.3.2 Cycles CPU, 24 samples at 720×720, using neutral clay shading and the actual model mesh. Blender removed 24 degenerate triangles on import (1,493,392 triangles remained). No texture or new geometry was generated in Blender. The ears/horns, axe, muscular anatomy and clothing are visible from multiple angles but the face and ornament are still coarse. This is not the final Direct3D refinement.

![Actual multi-angle render](coarse_contact.jpg)

[Front](coarse_renders/front.png) · [Back](coarse_renders/back.png) · [Three-quarter](coarse_renders/threequarter.png) · [Upper detail](coarse_renders/upper_detail.png) · [Render script](render_clay_cycles.py)
