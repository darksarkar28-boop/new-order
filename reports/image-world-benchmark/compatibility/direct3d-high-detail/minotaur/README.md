# Minotaur high-detail — completed native geometry and 4K texture

Source: [PixelArtistry video](https://www.youtube.com/watch?v=TndjQQES_qA), [workflows at commit d53bd347](https://github.com/pixelartistry/PixelArtistry-Direct3D-V3-1.1/tree/d53bd347ad3c31133c56c1501567bb80951c5468). Creator compared detailed fantasy, hard-surface, and portrait examples, used an AI-generated coarse mesh before a 512/1024/1536 cascade, and reviewed raw surface detail. Creator's own README states his low VRAM figures were measured on a 16GB RTX 5080 rather than an actual 8GB card. This new test is an independent adaptation using Vaibhav's exact screenshot crop, generated white-clay conditioning, VecShape 4096 latents/50 steps then full 1536 cascade with official exact checkpoints and FP16 backbone/FP32 decoder on two T4s (experimental, not equivalent to BF16). [Exact inputs](INPUTS.md). [Interactive Kaggle notebook](https://www.kaggle.com/code/mojamsardar/minotaur-direct3d-v3-1-1-high-detail/edit). [Source-only reproduction notebook](Minotaur_Direct3D_V3_1_1_High_Detail.ipynb).

At 17:54 IST hardware, gated DINO access and input hashes passed; no actual meshes yet. Do not mistake the input clay picture for a generated 3D model. Raw and practical meshes, timings, and actual shaded Blender renders will be appended when verified.

## Verified genuine VecShape coarse mesh

At 18:06 IST all 50 actual denoising steps completed, then native surface extraction exported **746,620 vertices / 1,493,416 triangles** (339.09s native generation including extraction, 387.28s including model load and segmentation). It is not watertight; source output preserved. File SHA256 `b29a3b3aa7dfdf140e65553cb5f7764fc722a7bebe6655161c56dc628683d868` verified after downloading archive SHA256 `7c2df8cd15c44d5e6b8eadec29548e627386e018c9caeb3e008838d939808804`. [Coarse result](vecshape_result.json), [actual checkpoint weights](vecshape_weights.json), [attention probe](vecshape_adapter.json), [exact RGB foreground](rgb_foreground.png), [exact clay foreground](clay_foreground.png), [GLB parts manifest](coarse_parts/parts_manifest.json). No handcrafted coarse geometry or texture. Refiner setup now running. Revised cascade [source](cascade_revised.py) adds strict efficient SDPA and exact per-stage native array/generator state checkpoints; intended same resolution/steps/seed and weights.

## Real Blender preview of the native coarse GLB

Rendered in Blender 4.3.2 Cycles CPU, 24 samples at 720×720, using neutral clay shading and the actual model mesh. Blender removed 24 degenerate triangles on import (1,493,392 triangles remained). No texture or new geometry was generated in Blender. The ears/horns, axe, muscular anatomy and clothing are visible from multiple angles but the face and ornament are still coarse. This is not the final Direct3D refinement.

![Actual multi-angle render](coarse_contact.jpg)

[Front](coarse_renders/front.png) · [Back](coarse_renders/back.png) · [Three-quarter](coarse_renders/threequarter.png) · [Upper detail](coarse_renders/upper_detail.png) · [Render script](render_clay_cycles.py)

## Direct3D stage 512 — complete

Native 15/15 sampling, 104.45 seconds, 10,317 tokens, 30 actual CFG forward passes on dual T4. Output 747,917 vertices / 1,496,818 triangles, watertight; raw and practical GLB identical byte-for-byte (26,937,596 bytes, SHA256 `9a857ed38f87a075187b0439c61f921deea7d3da3871ed7d858b2bc1d72ad43d`). Raw native arrays and exact generator state also backed up locally (SHA256 `bf29da1c712fb2c849e47f11b17f27628bc982d02d5dea2fe26c6d693b725ec3`). The 1024 stage uses the original native arrays, not a reimported or decimated GLB. Fine fur, engraved armor, and axe texture are visible as geometric relief in the genuine 512 render.

![512 native mesh in Blender](stage512_contact.jpg)

[Front](stage512_renders/front.png) · [Back](stage512_renders/back.png) · [Three-quarter](stage512_renders/threequarter.png) · [Detail](stage512_renders/upper_detail.png) · [Exact output parts](stage512_parts/parts_manifest.json) · [Native timings and mesh stats](stage_512_result.json) · [Weight provenance](stage_512_weights.json) · [Step trace](stage_512_progress.json).

To reconstruct either GLB, clone this repo and run `python restore_glb.py stage512_parts/parts_manifest.json Minotaur_512.glb` from this folder. For the VecShape base use `coarse_parts/parts_manifest.json`. The script validates each part, compressed aggregate, and native GLB SHA256. The 1024 stage is running (first step 90.65 s); 1536 is still pending.

## Direct3D 1024³ — complete, recovered after session interruption

The original interactive session was cancelled **after** writing the completed 1024 outputs, which survived Kaggle Files-only persistence. All 15 denoising steps and 30 native CFG forwards verified. 45,380 tokens; **1,358.38s (22m38s)**. Raw output: 2,935,640 vertices / **5,871,868 triangles**; 105,690,880-byte GLB SHA256 `1b383e91ec26f684a73fa7c5a3c12981b8600d0153bc03845629aaa831ac3013`. Native raw array + CUDA RNG NPZ SHA256 `1fec519a3243bb33302a93b6a2e28ceb2e0a2a61c5f7c33989f9cc4768dc67d4`. Both raw GLB and state verified after download. Practical export 999,630 vertices / 2,000,000 triangles, not watertight after decimation, SHA256 `97a5e1ca5f44dce16d08ca22429cb49462e337d5d28b2d23b59506191a7b4508`. The actual mesh has visibly stronger horn ridges, fur and armor ornamentation. 720×720 Cycles clay renders use practical GLB, no artificial mesh or texture. [Native results](stage_1024_result.json) · [Step trace](stage_1024_progress.json) · [Exact model weights](stage_1024_weights.json) · [Practical GLB parts](stage1024_parts/parts_manifest.json).

![Actual 1024³ Blender renders](stage1024_contact.jpg)

[Front](stage1024_renders/front.png) · [Back](stage1024_renders/back.png) · [Three-quarter](stage1024_renders/threequarter.png) · [Upper detail](stage1024_renders/upper_detail.png).

Restore: `python restore_glb.py stage1024_parts/parts_manifest.json Minotaur_1024.glb`. The cancelled session only completed **one of fifteen 1536 denoising steps**, not a 1536 mesh. Fresh dual-T4 interactive session now verifies prior stage GLB and RNG hashes, rebuilds exact Direct3D setup, skips completed stages, and restarts 1536 with [atomic per-denoising-step checkpointing](cascade_step_resume.py). No alteration to the original equations, weights or settings; a tiny deterministic exact output/RNG smoke test will be required before the native final stage.

### Complete raw output and exact resume files

[Raw 5.87M-triangle GLB parts](stage1024_raw_parts/parts_manifest.json) · [Exact 1024 native arrays and RNG parts](stage1024_resume_parts/parts_manifest.json) · [Exact 512 native arrays and RNG](stage512_resume_parts/parts_manifest.json). Use the same hash-verifying `restore_glb.py` (it reconstructs bytes regardless of extension) with `python restore_glb.py stage1024_raw_parts/parts_manifest.json Minotaur_1024_raw.glb` and `python restore_glb.py stage1024_resume_parts/parts_manifest.json stage_1024_state.npz`. No need to regenerate earlier stages.

## Native texture and material view — requested, queued after final geometry

An additional genuine Direct3D-V3 1.1 albedo pass is prepared: official 1024³ texture model weights `eda525e125fe5af79297b2767462d0e17fc9af3489f24558ea490741614e5493`, original RGB foreground (not white clay), 15 steps, CFG 2.0, time shift 2.0, seed 2026, native 4096×4096 UV base-color baking on the final practical geometry. Uses source-pinned texture voxelization, xatlas 0.0.11, and nvdiffrast v0.4.0. [Native texture runner](minotaur_native_texture.py) · [Blender actual material + unlit texture render script](render_native_texture.py). It will save the albedo PNG, textured GLB, and real Blender views; native texture results are not yet generated. No other model or photo projection is substituted.


## Final Direct3D 1536³ — native geometry complete

All 15 native sampling steps completed using exact per-step checkpoints across interrupted interactive dual-T4 sessions. The last two steps took 1665.18 s, **not** the full 15-step runtime. 106,101 tokens, same seed 2026 and CFG 4.0. Raw output 6,527,318 vertices and **13,055,840 triangles**, 234,998,680 bytes, SHA256 `faa0100578cbed632edcc58c753a6af9297cf8dd548611662b12bba1749c8b17`. Practical output 999,358 vertices, 2,000,000 triangles, SHA256 `5e50605976860835eefae167334994c50aa7a38ed61c90cad402034127d79f4c`; practical decimation is non-watertight. Native raw arrays/RNG, raw GLB and practical GLB separately downloaded and hash-verified; raw GLB and exact state arrays are published below. [Native result](stage_1536_result.json) · [Final two steps](stage_1536_progress.json) · [Completed cascade status](stage1536_status.json).

![Actual final 1536³ Blender clay views](stage1536_contact.jpg)

Front/detail show horn ridges, hair strands and engraved armor; back shows engraving on the axe, smoother body regions and inferred clothing. Actual 720×720 Blender 4.3.2 Cycles CPU render; import removed 273 degenerate faces, leaving 1,999,727 polygons. No replacement geometry. [Front](stage1536_renders/front.png) · [Back](stage1536_renders/back.png) · [Three-quarter](stage1536_renders/threequarter.png) · [Upper detail](stage1536_renders/upper_detail.png). Reconstruct practical GLB: `python restore_glb.py stage1536_parts/parts_manifest.json Minotaur_1536.glb` ([manifest](stage1536_parts/parts_manifest.json)).

The intermediate [native 1024³ 4K texture and packed Blender project](native-texture-1024/README.md) is complete. The final 1536³ practical mesh native 4K texture is also complete; see the final report below.


### Final raw mesh and exact state downloads

[Raw 13.06M-triangle GLB parts manifest](stage1536_raw_parts/parts_manifest.json) · [Exact 1536 native arrays/RNG NPZ parts manifest](stage1536_resume_parts/parts_manifest.json). Run `python restore_glb.py stage1536_raw_parts/parts_manifest.json Minotaur_1536_raw.glb` and `python restore_glb.py stage1536_resume_parts/parts_manifest.json stage_1536_state.npz`. Exact state SHA256 `3752531e44fded2336168aad15fa39de0b38a308beec9dba04612a2c6e591fdb`; verified NPZ CRC and all 30 Git blob part SHA1s. No changes to earlier meshes.


## Final native 4K albedo on 1536³ geometry — complete

![Final textured Minotaur actual Blender views](native-texture-1536/texture_contact.jpg)

[Complete final texture report, exact input/output, native GLB, PNG, packed Blender .blend and downloadable assets](native-texture-1536/README.md). Geometry and native texture both complete at original settings; no substitution. GPU session stopped and zero active events verified.
