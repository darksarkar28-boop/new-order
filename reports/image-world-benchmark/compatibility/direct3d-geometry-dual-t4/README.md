# Direct3D-V3 1.1 geometry refinement — interactive dual T4 benchmark
**Final measured result, December 31, 2026: 10/10 successful native geometry outputs, independently verified.** This is the native 512³ geometry-only stage, not texturing/albedo or full cascade. The interactive Kaggle dual-T4 session completed and was stopped; zero active events were confirmed. 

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

## G01 and G02 — additional verified results

| Case | Exact input | Generated front/back | Native GLB | Time | Vertices | Triangles | Watertight |
| --- | --- | --- | --- | ---: | ---: | ---: | --- |
| G01 Ceramic mug | [image](G01/input_reference.png), [coarse OBJ](G01/input_coarse.obj), [evaluation mesh](G01/input_full_reference_geometry.obj) | [front](G01/model_front_points.png), [back](G01/model_back_points.png) | [parts](G01/parts_manifest.json), [result](G01/result.json) | 177.03s | 1,000,032 | 2,000,000 | No |
| G02 Sneaker | [image](G02/input_reference.png), [coarse OBJ](G02/input_coarse.obj), [evaluation mesh](G02/input_full_reference_geometry.obj) | [front](G02/model_front_points.png), [back](G02/model_back_points.png) | [parts](G02/parts_manifest.json), [result](G02/result.json) | 141.85s | 969,978 | 1,942,514 | Yes |

All five exact output SHA-256 values for each case matched the downloaded checkpoint `1128e098a381c089fb21e5981960a604c052900a3764f64b2ac5389cf7293bd4`. Independent GLB 2.0 header, vertices, triangle indices, and finite-coordinate checks passed for [G01](G01/independent_glb_audit.json), [G02](G02/independent_glb_audit.json), and [G03](G03/independent_glb_audit.json). G01 GLB reloading preserved counts and valid geometry but raw float64 digest differs from pre-export mesh (minimum x coordinate differed by approximately 1.5e-9 after glTF float32 export); not watertight, not claimed repaired. G02 and G03 reload array hashes match exactly. All models have 15/15 and 30 actual forwards. Run `python restore_glb.py G01` or G02 to recreate exact original generated GLB from parts. 

## G04 and G05 — five-case checkpoint
| Case | Exact input | Generated front/back | Native GLB | Time | Vertices | Triangles | Watertight |
| --- | --- | --- | --- | ---: | ---: | ---: | --- |
| G04 Potted plant | [image](G04/input_reference.png), [coarse OBJ](G04/input_coarse.obj), [evaluation mesh](G04/input_full_reference_geometry.obj) | [front](G04/model_front_points.png), [back](G04/model_back_points.png) | [parts](G04/parts_manifest.json), [result](G04/result.json) | 202.22s | 1,001,463 | 1,999,999 | No |
| G05 Toy robot | [image](G05/input_reference.png), [coarse OBJ](G05/input_coarse.obj), [evaluation mesh](G05/input_full_reference_geometry.obj) | [front](G05/model_front_points.png), [back](G05/model_back_points.png) | [parts](G05/parts_manifest.json), [result](G05/result.json) | 86.88s | 570,698 | 1,141,418 | Yes |

Cumulative exact checkpoint SHA256 `6fb1164195babe8d94bf73d3ad25f038480d7ee7d7fc36f9aff831032ceafb02` verified; native output hashes matched and [G04](G04/independent_glb_audit.json) and [G05](G05/independent_glb_audit.json) independently passed GLB finite-coordinate, index, and count checks. Both 15/15 and 30/30 forwards. Restore exact GLBs with `python restore_glb.py G04` or G05.

## G06–G10 — final checkpoint, verified all ten
| Case | Exact input | Generated front/back | Native GLB | Time | Vertices | Triangles | Watertight |
| --- | --- | --- | --- | ---: | ---: | ---: | --- |
| G06 toy vehicle | [image](G06/input_reference.png), [coarse OBJ](G06/input_coarse.obj), [evaluation mesh](G06/input_full_reference_geometry.obj) | [front](G06/model_front_points.png), [back](G06/model_back_points.png) | [parts](G06/parts_manifest.json), [result](G06/result.json), [audit](G06/independent_glb_audit.json) | 146.09s | 1,005,302 | 2,000,000 | No |
| G07 fruit | [image](G07/input_reference.png), [coarse OBJ](G07/input_coarse.obj), [evaluation mesh](G07/input_full_reference_geometry.obj) | [front](G07/model_front_points.png), [back](G07/model_back_points.png) | [parts](G07/parts_manifest.json), [result](G07/result.json), [audit](G07/independent_glb_audit.json) | 239.84s | 1,001,534 | 1,999,999 | No |
| G08 animal figurine | [image](G08/input_reference.png), [coarse OBJ](G08/input_coarse.obj), [evaluation mesh](G08/input_full_reference_geometry.obj) | [front](G08/model_front_points.png), [back](G08/model_back_points.png) | [parts](G08/parts_manifest.json), [result](G08/result.json), [audit](G08/independent_glb_audit.json) | 69.13s | 526,552 | 1,053,260 | Yes |
| G09 travel bag | [image](G09/input_reference.png), [coarse OBJ](G09/input_coarse.obj), [evaluation mesh](G09/input_full_reference_geometry.obj) | [front](G09/model_front_points.png), [back](G09/model_back_points.png) | [parts](G09/parts_manifest.json), [result](G09/result.json), [audit](G09/independent_glb_audit.json) | 169.39s | 999,784 | 2,000,000 | No |
| G10 stone sculpture | [image](G10/input_reference.png), [coarse OBJ](G10/input_coarse.obj), [evaluation mesh](G10/input_full_reference_geometry.obj) | [front](G10/model_front_points.png), [back](G10/model_back_points.png) | [parts](G10/parts_manifest.json), [result](G10/result.json), [audit](G10/independent_glb_audit.json) | 141.65s | 908,241 | 1,816,770 | Yes |

**Full result:** ten of ten completed each 15 denoising steps and 30 conditional/unconditional actual forward calls. Total measured generation 1,451.28 s (24m 11s; excludes setup, transfers, and prior failed smoke); median 143.97 s/case; peak allocated VRAM 3.620 GiB on GPU0 and 4.030 GiB on GPU1. Five of ten outputs reported watertight; the other five are valid triangle meshes but not watertight. No mesh quality winner or reference-distance score claimed. Native shape only: no RGB texture or albedo was generated. The reference and gray point projections show recognizable shapes, including the car, fruit, figurine, travel bag and sculpture ring, but these are visual diagnostics rather than quantitative reconstruction accuracy.

[All ten input/output comparison sheet](all_cases_contact_sheet.png) (exact original reference images alongside generated-vertex front/back previews).

![All ten inputs and model outputs](all_cases_contact_sheet.png)

**Verified original complete archive:** 302,513,174 bytes; SHA256 `6170204d1b1f5455015fcdcfd402c498abedfceb535fe45c09d7f6bf45b17c63`. ZIP CRC, all 30 original fixture bytes, all five output-file hashes for each of ten cases, native GLB header and finite coordinate/index/count checks all passed. [Final reported status](final_status.json), [independent validation log](final_validation.txt), [independent verifier](verify_new.py). The complete raw OBJ and GLB files are retained in the archived evidence; GitHub distributes exact GLB bytes losslessly as verified parts. To restore them after cloning/downloading this directory, enter it and run `python restore_glb.py G06` (or any G01–G10 case). Open the resulting GLB in Blender or a compatible 3D viewer. Original full-reference OBJ is evaluation-only and distinct from the generated mesh.

**Session:** the draft connection stalled after G07 step 9, but server work continued; the final archive was recovered from the original interactive notebook with all 10 results and then the GPU was stopped. Kaggle confirmed zero active events. No batch run, no duplicate GPU job, no changed checkpoint, and no substitute model.

**Next optional experiment:** measure Chamfer/normal distance against the reference mesh after scale/alignment, compare 512 vs 1024 or full cascade on supported hardware, and separately benchmark official albedo output. This test does not establish texture quality or BF16 numerical equivalence.
