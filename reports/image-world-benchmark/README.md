# Consolidated Kaggle image/world benchmark

**Run started 29 Dec 2026. This is a live status page, not a final output report.** First checkpoint: 6 MOSS community 4-step outputs are SHA-256 verified and published. Generation is ongoing.

- [Single interactive Kaggle notebook](https://www.kaggle.com/code/mojamsardar/consolidated-image-and-world-model-benchmark/edit)
- [Exact reproducible 16-cell notebook](../../reproducibility/image-world-benchmark/Consolidated_101_Kaggle.ipynb)
- All supplied code and six pinned runners compile. MOSS and SeFi dry-run manifests verified 81 exact cases without inference.

| Model | Exact pending input cases | Selected output format | Expected GPU | Verified outputs at checkpoint |
|---|---:|---|---|---:|
| MOSS community merged 4-step Q4_0 | 35 (20 text + 15 image-to-image) | PNG 512×512 | T4 16GB or compatible | 6 |
| MOSS Base UD-Q4_K_XL | 23 (8 text + 15 image-to-image) | PNG 512×512 | T4 16GB or compatible | 0 |
| SeFi-Image 1B Turbo | 11 text-to-image | native BF16 PNG 1024×1024 | L4/A100/H100 gate | 0 |
| SeFi-Image 1B Base | 12 text-to-image | native BF16 PNG 1024×1024 | L4/A100/H100 gate | 0 |
| FlashWorld | 10 (5 text + 5 image) | 24 native camera views, video, Gaussian assets | native BF16 ≥24GB; ≥75GiB free RAM and ≥85GiB disk | 0 |
| Seoul World Model v1 | 10 official sample trajectories | guarded native video | H100 80GB; authorized Cosmos Guardrail1 | 0 |
| Total | 101 | | | 6 |

The available Kaggle accelerator menu shows T4 ×2, TPU v5e-8, and None. T4 ×2 is selected and **interactive Run All has been started**. It is compatible with the MOSS route subject to real RAM/disk and runtime checks. It cannot satisfy the exact SeFi, FlashWorld or Seoul native hardware gates; the other 43 cases are expected to block. No precision substitution, gate bypass, paid GPU, or fictional result is permitted.

Final evidence will list actual prompt/source input, output file, measured wall time, SHA-256 and error per case. Original guarded Seoul outputs require visual review before any publication; raw street samples are not shared.


## Verified first 6 original PNGs

Exact source prompt, native output and wall time including model load, seed 42, 512×512, Euler 4 steps CFG1.0. Full [checkpoint metrics](moss_4step_checkpoint.json).

| Case | Exact input | Actual PNG | Wall seconds | SHA-256 |
|---|---|---|---:|---|
| T01 | lion | [distilled_T01.png](outputs/moss_4step/distilled_T01.png) | 16.996 | `1f11be5b8aeeed10f0ba43fc2d7e97c2f0df01d0deb2ac7b99fa89363efb8c5c` |
| T02 | tiger | [distilled_T02.png](outputs/moss_4step/distilled_T02.png) | 9.249 | `3b744a7a24b586f41d80f9cd9b1ce8aea9cae19de6f97dc6967285626c948661` |
| T03 | lion and tiger | [distilled_T03.png](outputs/moss_4step/distilled_T03.png) | 9.198 | `bb9e4c41eb1e513783a4dea534aeadbc741ca6fbe7c3aaf80a1d8afdf504a43c` |
| T04 | lion fighting tiger | [distilled_T04.png](outputs/moss_4step/distilled_T04.png) | 9.099 | `22c154eb8d289c3068e67e27178e9f3f1f59d994700598658a1aab18a749b67c` |
| T05 | lion at train station | [distilled_T05.png](outputs/moss_4step/distilled_T05.png) | 9.157 | `229e842e4e850787f0be8c2a301351ba966116ecf35514a83cb98bd814f8e4e5` |
| T06 | mountain | [distilled_T06.png](outputs/moss_4step/distilled_T06.png) | 9.199 | `9c7158ee3c929c59130fbd60dcf41c1b4e157cd175a5eef31d64570ed45710b1` |
