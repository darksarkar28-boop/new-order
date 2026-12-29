# Consolidated Kaggle image/world benchmark

**Run started 29 Dec 2026. This is a live status page, not a final output report.** MOSS community 4-step completed **35/35**. All original PNGs and five exact input fixtures are SHA-256 verified and published. One of the 23 requested MOSS Base PNGs is independently verified and published; 22 are still unpublished.

- [Single interactive Kaggle notebook](https://www.kaggle.com/code/mojamsardar/consolidated-image-and-world-model-benchmark/edit)
- [Exact reproducible 16-cell notebook](../../reproducibility/image-world-benchmark/Consolidated_101_Kaggle.ipynb)
- All supplied code and six pinned runners compile. MOSS and SeFi dry-run manifests verified 81 exact cases without inference.

| Model | Exact pending input cases | Selected output format | Expected GPU | Verified outputs at checkpoint |
|---|---:|---|---|---:|
| MOSS community merged 4-step Q4_0 | 35 (20 text + 15 image-to-image) | PNG 512×512 | T4 16GB or compatible | 35 |
| MOSS Base UD-Q4_K_XL | 23 (8 text + 15 image-to-image) | PNG 512×512 | T4 16GB or compatible | 1 |
| SeFi-Image 1B Turbo | 11 text-to-image | native BF16 PNG 1024×1024 | L4/A100/H100 gate | 0 |
| SeFi-Image 1B Base | 12 text-to-image | native BF16 PNG 1024×1024 | L4/A100/H100 gate | 0 |
| FlashWorld | 10 (5 text + 5 image) | 24 native camera views, video, Gaussian assets | native BF16 ≥24GB; ≥75GiB free RAM and ≥85GiB disk | 0 |
| Seoul World Model v1 | 10 official sample trajectories | guarded native video | H100 80GB; authorized Cosmos Guardrail1 | 0 |
| Total | 101 | | | 36 |

The available Kaggle accelerator menu shows T4 ×2, TPU v5e-8, and None. T4 ×2 was used for both MOSS runs. It is compatible with the MOSS route subject to real RAM/disk and runtime checks. It cannot satisfy the exact SeFi, FlashWorld or Seoul native hardware gates; the other 43 cases are expected to block. No precision substitution, gate bypass, paid GPU, or fictional result is permitted.

**Latest checkpoint (29 Dec, 16:49 IST):** the replacement interactive GPU session restored all 36 verified images and logged another Base T14 completion with the same SHA-256 as the prior attempt. T14/T15 have appeared in notebook logs but their PNG files have not been independently recovered. The working directory remains inaccessible during reconnects. The verified count stays at 36/101 (36/58 T4-compatible cases). No additional completed image is claimed.

**17:18 IST:** Kaggle shows the replacement interactive runtime is off, with no recoverable files shown in the working directory. The 36 verified GitHub PNGs remain intact. At that checkpoint, the 22 remaining Base cases were paused.

**18:19 IST:** after the user requested resumption, the same notebook was submitted as Kaggle version #1 (`Resume MOSS Base 22 - exact checkpoints`) using free T4 ×2 in Save & Run All mode. The status is Queued, not yet confirmed running. The recovery cell restores the 36 published PNGs by SHA-256, skips all previously completed community cases, uses the exact Base runner with disposable model cache under `/kaggle/temp`, and retains all original hardware checks. Existing evidence is preserved; no new PNG is claimed until downloaded and verified.

Final evidence will list actual prompt/source input, output file, measured wall time, SHA-256 and error per case. Original guarded Seoul outputs require visual review before any publication; raw street samples are not shared.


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

## MOSS Base — 1/23 verified

Checkpoint SHA-256 `0274efa9945413c456c9c3ec2ed9989e13c57a3241c513889e1a03f591004354`; 50 Euler steps, CFG 3.0, seed 42, 512×512. [Full metrics](moss_base_checkpoint.json).

| Case | Exact input | Actual native PNG | Wall seconds | SHA-256 |
|---|---|---|---:|---|
| T13 | Portrait photograph of a woman with curly hair wearing a green jacket in soft window light | [base_T13.png](outputs/moss_base/base_T13.png) | 124.459 | `4d88e2b47b75473f648063482de6944aca8f226d9085205e30c69e12d177627d` |

## Matched verified example: T13

**Exact input (both):** Portrait photograph of a woman with curly hair wearing a green jacket in soft window light. Text only, seed 42, 512×512, Euler. Both native PNG files are independently SHA-256 verified.

| Community 4-step Q4_0 (CFG 1.0) | Base UD-Q4_K_XL (50 steps, CFG 3.0) |
|---|---|
| [![4-step T13](outputs/moss_4step/distilled_T13.png)](outputs/moss_4step/distilled_T13.png) | [![Base T13](outputs/moss_base/base_T13.png)](outputs/moss_base/base_T13.png) |
| 9.503 s wall time | 124.459 s wall time |

The 4-step sample was approximately 13.1× faster on this single matched prompt, including model load. Different checkpoint, quantization, sampling configuration, and session conditions mean this is not an isolated step-count performance test. No quality winner is established; compare the native PNGs directly.
