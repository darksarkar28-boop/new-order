# Full-body adult woman — Direct3D-V3 1.1 (partial)

**Native 512³ geometry complete; 1024³ checkpoint at step 14/15.** The 45-hour Kaggle GPU quota ended before final 1024³ geometry export or native texture. No completed 1024³ GLB or texture is claimed.

- Exact original image [reference](../inputs/beautiful-human.png) and [recovered input](input.png), 1024×1536, SHA-256 bf9096e298be67517e7a774dcb39442a6e840c0c36edf0407c1fd92fff8c8bc7. [RGB foreground](rgb_foreground.png) SHA-256 a08df690e747eeaae5aa3834b25e88069c977afbe4714a2f4e830d448bcb62bd.
- VecShape official base: 4096 latents, 50 steps CFG5. Native coarse GLB 241,024 vertices / 482,096 triangles, not watertight. Total 366.396 seconds.
- Official Direct3D 512³: all 15/15 steps, CFG4 seed2026, 32.054 s sampling, 3,692 tokens, 30 model forwards, 227,142 vertices / 454,310 triangles, watertight. Raw and practical files were byte-identical (8,178,200 bytes).
- 1024³: exact saved 14/15 step progress, no final mesh. Latest checkpoint 31,353,701 bytes, SHA-256 0b790cfe0cce6fff74f5563af2f80480f004d0fc71c40c6c26c9ed84a9662939. Restored from original Kaggle session, not generated on CPU.
- Same pinned model/source and settings as other four assets. The 1024³ step 15, decoding/export and native 4K albedo remain. No rig.

## Restore exact partial artifacts

Download [manifest.json](manifest.json) and [restore.py](restore.py) to the same folder and run `python restore.py` to reconstruct exact original 512³ raw and practical GLBs, VecShape model, 512 stage state, and both per-step checkpoint files. Files are model-produced, not converted photographs. Preserve the restored directory layout for the existing interactive notebook.

[512 stage metrics](stage_512_result.json) · [1024 progress](stage_1024_progress.json) · [VecShape metrics](vecshape_result.json) · [Kaggle case progress](case_progress.json).

![Actual Blender neutral clay renders of the native 512³ mesh; not a texture output](geometry_contact.jpg)
