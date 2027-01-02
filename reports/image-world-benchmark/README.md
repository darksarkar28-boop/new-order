# Consolidated Kaggle image/world benchmark — 91/101 verified

**2 January update:** [All ten exact original native SPZ files and the original F11 Blender project are now backed up on GitHub](compatibility/flashworld/native-originals/README.md). Earlier references to native SPZs being backed up only outside GitHub describe the historical state, superseded by this verified native archive. Seoul remains unfinished and paused. No new inference was performed.

**30 December 2026 update:** 91 of 101 requested cases have independently verified native outputs. The original 58 MOSS images are unchanged; 23 SeFi images and 10 FlashWorld scenes were subsequently recovered from interactive dual-T4 compatibility tests. Only Seoul's 10 cases are blocked: the sixth compatibility run completed a full scheduler step in 527.82 seconds, projecting roughly 10 h 16 min per case on dual T4 before remaining stages, beyond the available quota. [Measured Seoul evidence](../../reproducibility/image-world-benchmark/seoul-t4-candidate/ATTEMPT6_RUNTIME.md). Results below distinguish original compute from experimental compatibility, not model substitutions.

| Model | Requested | Verified | Remaining | Exact input/output evidence |
|---|---:|---:|---:|---|
| MOSS community 4-step Q4_0 | 35 | 35 | 0 | [Original inputs and outputs](#moss-community-merged-4-step--final-3535-native-pngs) |
| MOSS Base UD-Q4_K_XL | 23 | 23 | 0 | Original case table below |
| SeFi-Image 1B Turbo | 11 | 11 | 0 | [Native 1024×1024, experimental FP16/FP32](compatibility/sefi/README.md) |
| SeFi-Image 1B Base | 12 | 12 | 0 | [Native 1024×1024, experimental FP16/FP32](compatibility/sefi/README.md) |
| FlashWorld | 10 | 10 | 0 | [10 native videos, 50 views, scene manifests](compatibility/flashworld/README.md) |
| Seoul World Model v1 | 10 | 0 | 10 | [Measured T4 runtime and final blocker](../../reproducibility/image-world-benchmark/seoul-t4-candidate/ATTEMPT6_RUNTIME.md); [initial feasibility](compatibility/seoul/FEASIBILITY.md) |
| **Total** | **101** | **91** | **10** | **90.1% verified** |

The 10 FlashWorld native compressed SPZ scenes are separately backed up, with SHA-256 in the per-case manifests; GitHub contains the exact rendered views and videos, not the large raw PLY/SPZ binaries. Seoul is not a quality or model failure: the verified available Kaggle interactive accelerators are T4×2 and TPU v5e-8, not the tested native BF16 H100 hardware. No mandatory guardrail bypass was used. No absolute quality winner across different model categories is justified.

## Historical original free-T4 run (29 December)

**29 December 2026: 58/101 actual native PNGs published and independently SHA-256 verified (100% of the 58 T4-compatible cases).** The remaining 43 cases did not generate anything because their original required hardware preflight failed. No precision substitutes or fabricated outputs.

- [Saved Kaggle version #1, output](https://www.kaggle.com/code/mojamsardar/consolidated-image-and-world-model-benchmark/output?scriptVersionId=389993512): completed successfully as a notebook in 2451.8 seconds, with four model-specific preflight failures recorded.
- [Original reproducible notebook](../../reproducibility/image-world-benchmark/Consolidated_101_Kaggle.ipynb)
- [Exact 43 blocked case inputs/IDs](blocked_cases.json) (Seoul exact trajectory specification remains in the notebook; no raw street images shared).
- [Native model stage status](stage_status.json) and [paired speed data](moss_paired_speed.json).

| Model | Requested | Verified | Remaining | Result / required hardware |
|---|---:|---:|---:|---|
| MOSS community merged 4-step Q4_0 | 35 | 35 | 0 | T4 completed earlier; restored SHA-verified |
| MOSS Base UD-Q4_K_XL | 23 | 23 | 0 | T4 completed; T13 preserved and 22 new PNGs |
| SeFi-Image 1B Turbo | 11 | 0 | 11 | 9.31 GiB available normal RAM; needs >=10 GiB plus native BF16 GPU and authorized checkpoint |
| SeFi-Image 1B Base | 12 | 0 | 12 | 9.16 GiB available normal RAM; needs >=10 GiB plus native BF16 GPU and authorized checkpoint |
| FlashWorld | 10 | 0 | 10 | T4 cc7.5 native BF16 false; requires >=24GB native BF16 GPU, >=75GiB RAM and >=85GiB disk |
| Seoul World Model v1 | 10 | 0 | 10 | H100 80GB native BF16 and authorized mandatory Cosmos Guardrail1 required |
| **Total** | **101** | **58** | **43** | **All free-T4-compatible work complete** |

The notebook ran with two Tesla T4s (15,360 MiB per device). The Base runner took 2415.035s including 52.125s setup; it restored T13 and generated every remaining case, without substituting a model or modifying the original generation settings. Downloaded saved-output ZIP passed CRC verification; every Base PNG was decoded as 512×512 RGB and checked against its recorded SHA-256, exact prompt, checkpoint hash, canonical source image hash when present, and original T13 record. T14/T15 differed in hash from earlier unsaved interactive runs despite the pinned configuration; the saved-run files and hashes are authoritative, not the lost files. Deterministic byte-for-byte reproduction across separate sessions is not established.

**Speed winner: MOSS community 4-step** across every one of the 23 matched cases, median community 9.049s vs Base 96.394s (median per-case 10.84×). Timings include model load. No absolute visual quality winner has been established: the checkpoints, quantization, and sampling settings differ; paired human review is the next test.

## MOSS community merged 4-step — final 35/35 native PNGs

Exact model checkpoint SHA-256: `f23faecd6fe0ddb3e6fedb7dd31f760c5c67f917b5078e8fee343d2635be556d`; seed 42, Euler, 4 steps CFG 1.0, 512×512. Img2img strength 0.55. All original PNGs decoded and SHA-256 verified; visual prompt adherence is not separately scored. Each wall time includes model load. [Full metrics](moss_4step_checkpoint.json).

| Case | Exact prompt | Source image | Actual native output | Wall seconds | SHA-256 |
|---|---|---|---|---:|---|
| T01 | lion | Text only | [distilled_T01.png](outputs/moss_4step/distilled_T01.png) | 16.996 | `1f11be5b8aeeed10f0ba43fc2d7e97c2f0df01d0deb2ac7b99fa89363efb8c5c` |
| T02 | tiger | Text only | [distilled_T02.png](outputs/moss_4step/distilled_T02.png) | 9.249 | `3b744a7a24b586f41d80f9cd9b1ce8aea9cae19de6f97dc6967285626c948661` |
| T03 | lion and tiger | Text only | [distilled_T03.png](outputs/moss_4step/distilled_T03.png) | 9.198 | `bb9e4c41eb1e513783a4dea534aeadbc741ca6fbe7c3aaf80a1d8afdf504a43c` |
| T04 | lion fighting tiger | Text only | [distilled_T04.png](outputs/moss_4step/distilled_T04.png) | 9.099 | `22c154eb8d289c3068e67e27178e9f3f1f59d994700598658a1aab18a749b67c` |
| T05 | lion at train station | Text only | [distilled_T05.png](outputs/moss_4step/distilled_T05.png) | 9.157 | `229e842e4e850787f0be8c2a301351ba966116ecf35514a83cb98bd814f8e4e5` |
| T06 | mountain | Text only | [distilled_T06.png](outputs/moss_4step/distilled_T06.png) | 9.199 | `9c7158ee3c929c59130fbd60dcf41c1b4e157cd175a5eef31d64570ed45710b1` |
| T07 | coffee shop | Text only | [distilled_T07.png](outputs/moss_4step/distilled_T07.png) | 9.151 | `27f578cecf5fa50df8a99cc4fbd6ff45be8df2fefa0f9c77367eaf77bc84564b` |
| T08 | city street | Text only | [distilled_T08.png](outputs/moss_4step/distilled_T08.png) | 9.160 | `db4d262cb5645cc59c3f3b9d743453b9cce66e203c85a7c25015b2c7d05204cb` |
| T09 | robot | Text only | [distilled_T09.png](outputs/moss_4step/distilled_T09.png) | 9.203 | `8e201b912e7ab655f7f468415a941c871613332048033b23de4085c8eaff176b` |
| T10 | red sports car | Text only | [distilled_T10.png](outputs/moss_4step/distilled_T10.png) | 9.447 | `28ac8c2ae17e6eb22e919b2f81b6e5d20dee72a4942aceea48965b79a8794313` |
| T11 | two elephants | Text only | [distilled_T11.png](outputs/moss_4step/distilled_T11.png) | 9.362 | `f9ee608d106976a11bea77049ddd97e513539f85388854ba0c381bde6e91dbcd` |
| T12 | dragon | Text only | [distilled_T12.png](outputs/moss_4step/distilled_T12.png) | 9.451 | `58b995c677c0f37c78030b301c2e1662d99045d660742d7632e4dcf7702878d0` |
| T13 | Portrait photograph of a woman with curly hair wearing a green jacket in soft window light | Text only | [distilled_T13.png](outputs/moss_4step/distilled_T13.png) | 9.503 | `7cea765f726013107316434eca72b4810637cd3372bfefa19fad70c4c3700ff7` |
| T14 | A brass compass beside an antique map on a walnut desk | Text only | [distilled_T14.png](outputs/moss_4step/distilled_T14.png) | 9.548 | `cdea0f666cb14930e73ea7fddc7e5411ecbcf7cc843f42a87a3c42510dda7d00` |
| T15 | An empty modern library with sweeping wooden staircases and natural light | Text only | [distilled_T15.png](outputs/moss_4step/distilled_T15.png) | 9.501 | `6ae853b20f7b9fde25e2adce866a3e2d18865496b7da800276f9c03c0bf897a4` |
| T16 | A cinematic shot of two astronauts walking on a rocky moon beneath a pale planet | Text only | [distilled_T16.png](outputs/moss_4step/distilled_T16.png) | 9.506 | `189c69a127a440fdcb9702d572c4ba8000261e830f581728ff247ec38b23a5c5` |
| T17 | A white porcelain teapot and two cups on a blue linen cloth | Text only | [distilled_T17.png](outputs/moss_4step/distilled_T17.png) | 9.407 | `ac640285e3acb00d025c0bdf2026e984a37fd5aa1445f88593bae08ec271c99b` |
| T18 | A watercolor painting of a rainy old city alley with umbrellas | Text only | [distilled_T18.png](outputs/moss_4step/distilled_T18.png) | 9.502 | `d19779f17a0ae243ff2da428ca01f1dd73b856a0e742bc0ae0ff04b168c954b4` |
| T19 | A poster with the exact title "NIGHT GARDEN" and subtitle "OPEN SATURDAY" | Text only | [distilled_T19.png](outputs/moss_4step/distilled_T19.png) | 9.316 | `7f87616590a9fe3e18e6bd244bd61138de73a02db6a06cf4cecc8e15a8c1f72d` |
| T20 | A colorful tropical fruit market with pineapples, mangoes and baskets of oranges | Text only | [distilled_T20.png](outputs/moss_4step/distilled_T20.png) | 9.436 | `1b4b04ecaab995977e45be3c58c723fd1a6b1d70b4bb01323189475b340d9e4a` |
| I01 | A realistic blue ceramic mug on a wooden table, preserve the mug and table positions | [mug.png](inputs/mug.png) | [distilled_I01.png](outputs/moss_4step/distilled_I01.png) | 9.449 | `126ab7c2d636563bb49a64f5f864e3e0a310091143fec4d891079d771e524741` |
| I02 | A red ceramic mug in a watercolor illustration, preserve the original composition | [mug.png](inputs/mug.png) | [distilled_I02.png](outputs/moss_4step/distilled_I02.png) | 9.048 | `79ee3df005a51403a69cdce4440162f1a4b923e09c4a5c21107a93cf0312068b` |
| I03 | A matte white mug beside a small plant, bright morning window light | [mug.png](inputs/mug.png) | [distilled_I03.png](outputs/moss_4step/distilled_I03.png) | 8.908 | `086333b6ee731bb604a371ac851b8b0278511968ed90ac1d8277084f002e5a49` |
| I04 | A sleek bright yellow sports car on a grey road, preserve side profile and road layout | [car.png](inputs/car.png) | [distilled_I04.png](outputs/moss_4step/distilled_I04.png) | 8.854 | `795bd03582269822abeaeec31a96994155b50a408b6b393b4abd871f50ee581a` |
| I05 | A vintage dark green sports car on the same road, preserve composition | [car.png](inputs/car.png) | [distilled_I05.png](outputs/moss_4step/distilled_I05.png) | 8.851 | `d6f50e3ea76ad07ea8c07c7cbbc3c8b1f49712841f8b6fa0a267ac7a7608e8a4` |
| I06 | A detailed pencil sketch of a red sports car on the same road | [car.png](inputs/car.png) | [distilled_I06.png](outputs/moss_4step/distilled_I06.png) | 8.914 | `5abeef02776a75164b96f04e34d2ea317bf58e4cb0ea53795f3aa10ee9c45c28` |
| I07 | A snow-covered mountain landscape at sunset, preserve mountain silhouette and trees | [mountain.png](inputs/mountain.png) | [distilled_I07.png](outputs/moss_4step/distilled_I07.png) | 9.099 | `e77df137bcd202953da61a52f752f0dd9d08410919bcd04888d750649ccc23fe` |
| I08 | A misty green mountain landscape in spring, preserve the scene geometry | [mountain.png](inputs/mountain.png) | [distilled_I08.png](outputs/moss_4step/distilled_I08.png) | 8.869 | `cd866c76c5f486cdcdeb5d289f4109d868aeac8cdc1bb14899c657234fd3f4c7` |
| I09 | A vivid watercolor rendering of the mountain and forest scene | [mountain.png](inputs/mountain.png) | [distilled_I09.png](outputs/moss_4step/distilled_I09.png) | 8.951 | `807024aa56fed7e68fc943d5c70b0cf2ead1628e460db89b36a2cebf5216a761` |
| I10 | A photorealistic white cottage with a red roof, preserve building geometry and path | [house.png](inputs/house.png) | [distilled_I10.png](outputs/moss_4step/distilled_I10.png) | 8.843 | `35109a92e97b410ad833a7fa128a62817b019ce7b3b51ad6e261acf684133c5b` |
| I11 | A cozy cottage at nighttime with warm lit windows and a starry sky | [house.png](inputs/house.png) | [distilled_I11.png](outputs/moss_4step/distilled_I11.png) | 9.049 | `7b7eb35c9de81bffe301a6a6d74148bd939055b25c7a852ff8398dc47530f6f1` |
| I12 | An architectural watercolor cottage, same roof, door, windows and path | [house.png](inputs/house.png) | [distilled_I12.png](outputs/moss_4step/distilled_I12.png) | 8.902 | `84f0dfcc2ce684715b68e2585291d37996f7af378c75ed2dfc52167e33b12a61` |
| I13 | A blue sphere beside a golden cube on a wooden desk, preserve object placement | [shapes.png](inputs/shapes.png) | [distilled_I13.png](outputs/moss_4step/distilled_I13.png) | 9.289 | `c00832a1c1e1dc26f7cd75b868e9b960f0ab16792a8c2e3251001bf43ea9c94c` |
| I14 | A silver metallic sphere and a red cube in studio lighting, same composition | [shapes.png](inputs/shapes.png) | [distilled_I14.png](outputs/moss_4step/distilled_I14.png) | 9.046 | `ad4a30d045edf275c2951a5cc813febc0048fd709a56c9d6da97718895cc1c55` |
| I15 | A claymation sphere and cube on the same table with soft shadows | [shapes.png](inputs/shapes.png) | [distilled_I15.png](outputs/moss_4step/distilled_I15.png) | 8.908 | `86d6b0792f641699878fe4ee878bbc5346a2570e48a7b5fe44ca5f88ee6efd24` |

## MOSS Base — final 23/23 verified

Checkpoint SHA-256 `0274efa9945413c456c9c3ec2ed9989e13c57a3241c513889e1a03f591004354`; 50 Euler steps, CFG 3.0, seed 42, 512×512, img2img strength 0.55. [Full measured metrics](moss_base_checkpoint.json). Each wall time includes model load.

| Case | Exact prompt | Source image | Actual native output | Wall seconds | SHA-256 |
|---|---|---|---|---:|---|
| T13 | Portrait photograph of a woman with curly hair wearing a green jacket in soft window light | Text only | [base_T13.png](outputs/moss_base/base_T13.png) | 124.459 | `4d88e2b47b75473f648063482de6944aca8f226d9085205e30c69e12d177627d` |
| T14 | A brass compass beside an antique map on a walnut desk | Text only | [base_T14.png](outputs/moss_base/base_T14.png) | 125.462 | `ad27e614adbdbf4379d2137f5ef20167e904f1dfde491280e2c5f84f1aeadf30` |
| T15 | An empty modern library with sweeping wooden staircases and natural light | Text only | [base_T15.png](outputs/moss_base/base_T15.png) | 129.042 | `d6fd816144f7a462e1ab9babbe78ce84b7717296e5fcefe24e16e8b77be9a7d2` |
| T16 | A cinematic shot of two astronauts walking on a rocky moon beneath a pale planet | Text only | [base_T16.png](outputs/moss_base/base_T16.png) | 131.478 | `c0c52383fe9fbcd3a21457396fa14b6d078d4da8a7159e5c38629180f6fe81eb` |
| T17 | A white porcelain teapot and two cups on a blue linen cloth | Text only | [base_T17.png](outputs/moss_base/base_T17.png) | 133.119 | `d4146ce5259e2186b5876c3dcc1473a9a97fbfbe6eef94e32fd24645fbed17aa` |
| T18 | A watercolor painting of a rainy old city alley with umbrellas | Text only | [base_T18.png](outputs/moss_base/base_T18.png) | 132.340 | `7cc794bd2fc7ad196068645fb19027ead4f024a1f94e48c838e62030cdb19b14` |
| T19 | A poster with the exact title "NIGHT GARDEN" and subtitle "OPEN SATURDAY" | Text only | [base_T19.png](outputs/moss_base/base_T19.png) | 132.024 | `26e534dd607ea066e80d66d3b0c622796ae8f24ecd90c9b6a19986496672fc30` |
| T20 | A colorful tropical fruit market with pineapples, mangoes and baskets of oranges | Text only | [base_T20.png](outputs/moss_base/base_T20.png) | 132.444 | `f92b9e846f9c8f2e1266dc6af67386298ffa220b3d29fdf2b50ec309115811e5` |
| I01 | A realistic blue ceramic mug on a wooden table, preserve the mug and table positions | [mug.png](inputs/mug.png) | [base_I01.png](outputs/moss_base/base_I01.png) | 98.780 | `0566e9eee23122648bed925a4292b71f5f7d616d894087af764054653ca5bb43` |
| I02 | A red ceramic mug in a watercolor illustration, preserve the original composition | [mug.png](inputs/mug.png) | [base_I02.png](outputs/moss_base/base_I02.png) | 98.225 | `1ca7ed814edc51f3191d2619a9ddaa5e10a0877e76a3db6c49bb32e2a8c34aeb` |
| I03 | A matte white mug beside a small plant, bright morning window light | [mug.png](inputs/mug.png) | [base_I03.png](outputs/moss_base/base_I03.png) | 97.125 | `2103587428c3beb0b237ee7a55907253589a5ae92c07f0c0e82032ccf63bd48a` |
| I04 | A sleek bright yellow sports car on a grey road, preserve side profile and road layout | [car.png](inputs/car.png) | [base_I04.png](outputs/moss_base/base_I04.png) | 96.394 | `eb3a49a932f53a6b0ece52a7e6247b78cea085930b92dccb459c02085d3e21e5` |
| I05 | A vintage dark green sports car on the same road, preserve composition | [car.png](inputs/car.png) | [base_I05.png](outputs/moss_base/base_I05.png) | 95.950 | `74ce6b61f7f9225e6c3fac0e7995a54d2204f043c15827ee313e6ff9441dbf9b` |
| I06 | A detailed pencil sketch of a red sports car on the same road | [car.png](inputs/car.png) | [base_I06.png](outputs/moss_base/base_I06.png) | 95.636 | `eb63160e07e72ab9b768d1825fc69cde9e9675ba58f2ecfff48fae73b2230507` |
| I07 | A snow-covered mountain landscape at sunset, preserve mountain silhouette and trees | [mountain.png](inputs/mountain.png) | [base_I07.png](outputs/moss_base/base_I07.png) | 95.094 | `32b113dc20dfc1205f68a8b695f8bfffcf65fb335fd73891cc6596810cb96732` |
| I08 | A misty green mountain landscape in spring, preserve the scene geometry | [mountain.png](inputs/mountain.png) | [base_I08.png](outputs/moss_base/base_I08.png) | 96.093 | `8472e3fd1eb6560cc58493c3b8f4224a54f278ab695e0726143c5e1bd382dfe5` |
| I09 | A vivid watercolor rendering of the mountain and forest scene | [mountain.png](inputs/mountain.png) | [base_I09.png](outputs/moss_base/base_I09.png) | 95.701 | `6091e83941d56cfc69f4e05c6f6d63f994f02a6e13be66e19ca3277b5b6d92b2` |
| I10 | A photorealistic white cottage with a red roof, preserve building geometry and path | [house.png](inputs/house.png) | [base_I10.png](outputs/moss_base/base_I10.png) | 95.450 | `646d5f49640b275e8f747082e74b0ee71d6dcd6beebdc37a73718f1cbe6c196d` |
| I11 | A cozy cottage at nighttime with warm lit windows and a starry sky | [house.png](inputs/house.png) | [base_I11.png](outputs/moss_base/base_I11.png) | 95.593 | `b56a7e41e28b66fe3b356757267dc9c360ee785411247b360eaec22d9358b660` |
| I12 | An architectural watercolor cottage, same roof, door, windows and path | [house.png](inputs/house.png) | [base_I12.png](outputs/moss_base/base_I12.png) | 95.314 | `298bd238b2aebc98ae852815d78ac1dc4fe1f5349e0c548707df6e986c53e4c9` |
| I13 | A blue sphere beside a golden cube on a wooden desk, preserve object placement | [shapes.png](inputs/shapes.png) | [base_I13.png](outputs/moss_base/base_I13.png) | 96.127 | `a37a9ac1a891abb758eabbe410225dc295d293a3554ffaec7d152e8b9f18ae49` |
| I14 | A silver metallic sphere and a red cube in studio lighting, same composition | [shapes.png](inputs/shapes.png) | [base_I14.png](outputs/moss_base/base_I14.png) | 95.358 | `5daa3d0ef7481b877772ad7f5fa161abd2e0f71fd2c01b19c24de6ee9e44154a` |
| I15 | A claymation sphere and cube on the same table with soft shadows | [shapes.png](inputs/shapes.png) | [base_I15.png](outputs/moss_base/base_I15.png) | 95.270 | `00863a51ec70dc430c5bfb598171c8a1a2efdaf9c6400287d1e7b331ad1870fc` |

## All 23 matched inputs — compare the exact outputs

| Case | Community native PNG | Base native PNG | Speed ratio |
|---|---|---|---:|
| T13 | [distilled_T13.png](outputs/moss_4step/distilled_T13.png) | [base_T13.png](outputs/moss_base/base_T13.png) | 13.10× |
| T14 | [distilled_T14.png](outputs/moss_4step/distilled_T14.png) | [base_T14.png](outputs/moss_base/base_T14.png) | 13.14× |
| T15 | [distilled_T15.png](outputs/moss_4step/distilled_T15.png) | [base_T15.png](outputs/moss_base/base_T15.png) | 13.58× |
| T16 | [distilled_T16.png](outputs/moss_4step/distilled_T16.png) | [base_T16.png](outputs/moss_base/base_T16.png) | 13.83× |
| T17 | [distilled_T17.png](outputs/moss_4step/distilled_T17.png) | [base_T17.png](outputs/moss_base/base_T17.png) | 14.15× |
| T18 | [distilled_T18.png](outputs/moss_4step/distilled_T18.png) | [base_T18.png](outputs/moss_base/base_T18.png) | 13.93× |
| T19 | [distilled_T19.png](outputs/moss_4step/distilled_T19.png) | [base_T19.png](outputs/moss_base/base_T19.png) | 14.17× |
| T20 | [distilled_T20.png](outputs/moss_4step/distilled_T20.png) | [base_T20.png](outputs/moss_base/base_T20.png) | 14.04× |
| I01 | [distilled_I01.png](outputs/moss_4step/distilled_I01.png) | [base_I01.png](outputs/moss_base/base_I01.png) | 10.45× |
| I02 | [distilled_I02.png](outputs/moss_4step/distilled_I02.png) | [base_I02.png](outputs/moss_base/base_I02.png) | 10.86× |
| I03 | [distilled_I03.png](outputs/moss_4step/distilled_I03.png) | [base_I03.png](outputs/moss_base/base_I03.png) | 10.90× |
| I04 | [distilled_I04.png](outputs/moss_4step/distilled_I04.png) | [base_I04.png](outputs/moss_base/base_I04.png) | 10.89× |
| I05 | [distilled_I05.png](outputs/moss_4step/distilled_I05.png) | [base_I05.png](outputs/moss_base/base_I05.png) | 10.84× |
| I06 | [distilled_I06.png](outputs/moss_4step/distilled_I06.png) | [base_I06.png](outputs/moss_base/base_I06.png) | 10.73× |
| I07 | [distilled_I07.png](outputs/moss_4step/distilled_I07.png) | [base_I07.png](outputs/moss_base/base_I07.png) | 10.45× |
| I08 | [distilled_I08.png](outputs/moss_4step/distilled_I08.png) | [base_I08.png](outputs/moss_base/base_I08.png) | 10.84× |
| I09 | [distilled_I09.png](outputs/moss_4step/distilled_I09.png) | [base_I09.png](outputs/moss_base/base_I09.png) | 10.69× |
| I10 | [distilled_I10.png](outputs/moss_4step/distilled_I10.png) | [base_I10.png](outputs/moss_base/base_I10.png) | 10.79× |
| I11 | [distilled_I11.png](outputs/moss_4step/distilled_I11.png) | [base_I11.png](outputs/moss_base/base_I11.png) | 10.56× |
| I12 | [distilled_I12.png](outputs/moss_4step/distilled_I12.png) | [base_I12.png](outputs/moss_base/base_I12.png) | 10.71× |
| I13 | [distilled_I13.png](outputs/moss_4step/distilled_I13.png) | [base_I13.png](outputs/moss_base/base_I13.png) | 10.35× |
| I14 | [distilled_I14.png](outputs/moss_4step/distilled_I14.png) | [base_I14.png](outputs/moss_base/base_I14.png) | 10.54× |
| I15 | [distilled_I15.png](outputs/moss_4step/distilled_I15.png) | [base_I15.png](outputs/moss_base/base_I15.png) | 10.70× |

## Matched verified example: T13

**Exact input (both):** Portrait photograph of a woman with curly hair wearing a green jacket in soft window light. Text only, seed 42, 512×512, Euler. Both native PNG files are independently SHA-256 verified.

| Community 4-step Q4_0 (CFG 1.0) | Base UD-Q4_K_XL (50 steps, CFG 3.0) |
|---|---|
| [![4-step T13](outputs/moss_4step/distilled_T13.png)](outputs/moss_4step/distilled_T13.png) | [![Base T13](outputs/moss_base/base_T13.png)](outputs/moss_base/base_T13.png) |
| 9.503 s wall time | 124.459 s wall time |

The 4-step sample was approximately 13.1× faster on this single matched prompt, including model load. Different checkpoint, quantization, sampling configuration, and session conditions mean this is not an isolated step-count performance test. No quality winner is established; compare the native PNGs directly.
