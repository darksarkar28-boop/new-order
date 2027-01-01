# Modern office building — Direct3D V3 1.1

**Verified geometry, native texture still pending.** This is a partial checkpoint, not a finished textured asset.

Input: [exact original RGB reference](../inputs/building.png), 1536×1024, SHA-256 e5978f9d48eadc2ac23ccd2ce949b1038ea7a5c3b5e610175fa824f02756b66c. VecShape 4096 latents, 50 steps, followed by official Direct3D 512³→1024³ 15-step stages, CFG4 seed2026. Dual T4 interactive, FP16 backbone with original FP32 decoder. Stage 1024 completed and restored after a session interruption.

| Output | Vertices | Triangles | Bytes |
|---|---:|---:|---:|
| Raw native 1024³ GLB | 12,195,336 | 24,393,000 | 439,060,820 |
| Practical simplified GLB | 999,239 | 2,000,000 | 35,991,644 |

Both exact GLBs are published in 29 losslessly compressed binary parts. The practical mesh is not watertight. Download/clone the directory and run `python geometry_restore.py` to rebuild both original GLBs and verify their exact SHA-256 values. [Manifest](geometry_manifest.json) · [Native geometry metrics](stage_1024_result.json). [Geometry parts](geometry-parts/).

Native albedo generation had a durable checkpoint at 7/15 steps; no final 4K texture verified at this checkpoint. The office is a generated exterior surface, not editable CAD/BIM or a modeled interior.
