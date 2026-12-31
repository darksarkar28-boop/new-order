# Direct3D-V3 1.1 geometry refinement — interactive dual T4 benchmark
**Interim measured checkpoint, December 31, 2026:** G03 complete and independently verified. Remaining 9 cases are in the same interactive Kaggle session. This is the native 512³ geometry-only stage, not texturing/albedo or full cascade. 

## Exact input and checkpoint
Original fixture archive SHA256 6c27261958eddfeb0c83b156fb5dcc14da42ce5d7519db9ce51437cbd9c7ae0d. Kaggle auto-extracted it; [all 30 individual fixture hashes and manifest](fixture_extraction_audit.json) matched. No substituted data. [Manifest](fixture_manifest.json) identifies every category and input. Original geometry repo revision f0054d67677fdc33b627d7420092ea44764421fa; upstream source 9e5dbb7604f8e641735939c6b53a68f8d451c610; exact public 512 geometry weights and gated official DINOv3 weights verified in [weights provenance](weights_verified.json). Input image and coarse mesh; source reference full geometry is evaluation reference, not model input.
 
## Runtime and fixes
- Real dual Tesla T4 (14.56 GiB each), 22-block split 12/10, official source-derived attention adapter. Three FP16 attention signatures independently compared on both devices, max error 0.001019. Native voxelization and hole-filling extensions built. Exact source and [GPU parity](attention_probe.json).
- Kaggle's 19.5 GiB persistent output mount failed the original 22 GiB scratch preflight. Only temporary model/checkpoint scratch moved to the larger temporary mount, not outputs. [Storage report](scratch_storage_audit.json).
- First exact FP16 G03 attempt failed after 10/15 steps on nonfinite raw decoder output. Failure backup SHA256 77599b9b217b694bee100aa50061f95053589831d1fc32e80500006587f4e139. Restored **69,241,557** decoder elements directly from verified original checkpoint into FP32, all values checked exactly, and FP32 efficient SDPA test passed (~1.07e-6 worst error). FP16 backbone retained, post-clamp cast preserves the original solver's dtype. No skipped steps, altered seed or changed resolution. [Precision repair](decoder_precision_repair.json), [runtime routing script](dual_geometry_fp32_decoder.py).
- Source-only exact edited [notebook snapshot](Direct3D_Executed_Sources_Only.ipynb) and [fresh-run reordered reproduction](Direct3D_Mixed_Precision_Reproduction.ipynb). The reordered version compiles, but fresh end-to-end reproduction of that new ordering has not been executed. Actual run used the same code in an existing interactive session. Never use Save & Run All / batch; review G03 before ten-case pass.

## G03 — wooden chair
| Input/output | Actual result |
| --- | --- |
| Input image | [exact reference PNG](G03/input_reference.png) |
| Input coarse mesh | [exact OBJ](G03/input_coarse.obj), 72 vertices, 132 faces |
| Full reference (evaluation only) | [exact reference OBJ](G03/input_full_reference_geometry.obj) |
| Native model output | 872,399 vertices; 1,744,580 triangles; watertight; GLB reload matched mesh bytes |
| Runtime | 77.2055 s generation; 15/15 steps; 30 conditional/unconditional forwards; both GPUs exercised |
| Peak CUDA allocated | GPU0 2.242 GiB; GPU1 3.216 GiB |
| Front/back output points | [front](G03/model_front_points.png), [back](G03/model_back_points.png) |
| Exact result, hashes, settings | [result JSON](G03/result.json), [sampling progress](G03/sampling_progress.json) |
| Actual generated GLB | [parts manifest](G03/parts_manifest.json); reconstruct with script below |

![Input](G03/input_reference.png)
![Actual model vertices, front](G03/model_front_points.png)
![Actual model vertices, back](G03/model_back_points.png)

The independent point-raster previews show a recognizable chair with the backrest and legs; they are NOT textures. The full GLB is a conventional triangular mesh. The original generated OBJ is also in the saved complete evidence archive, hashed in the result, not substituted. The exact GLB is gzip-compressed without geometry changes and split into 6 MiB parts to support GitHub transfer. Download this directory or clone the repository, then:
```sh
python restore_glb.py G03
```
This validates all compressed part SHA256s, gzip SHA256, and the recovered original GLB SHA256 before saving. 
