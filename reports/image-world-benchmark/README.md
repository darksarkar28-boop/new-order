# Consolidated Kaggle image/world benchmark

**Run started 29 Dec 2026. This is a live status page, not a final output report.** No new generated files are verified at the initial checkpoint.

- [Single interactive Kaggle notebook](https://www.kaggle.com/code/mojamsardar/consolidated-image-and-world-model-benchmark/edit)
- [Exact reproducible 16-cell notebook](../../reproducibility/image-world-benchmark/Consolidated_101_Kaggle.ipynb)
- All supplied code and six pinned runners compile. MOSS and SeFi dry-run manifests verified 81 exact cases without inference.

| Model | Exact pending input cases | Selected output format | Expected GPU | Verified outputs at launch |
|---|---:|---|---|---:|
| MOSS community merged 4-step Q4_0 | 35 (20 text + 15 image-to-image) | PNG 512×512 | T4 16GB or compatible | 0 |
| MOSS Base UD-Q4_K_XL | 23 (8 text + 15 image-to-image) | PNG 512×512 | T4 16GB or compatible | 0 |
| SeFi-Image 1B Turbo | 11 text-to-image | native BF16 PNG 1024×1024 | L4/A100/H100 gate | 0 |
| SeFi-Image 1B Base | 12 text-to-image | native BF16 PNG 1024×1024 | L4/A100/H100 gate | 0 |
| FlashWorld | 10 (5 text + 5 image) | 24 native camera views, video, Gaussian assets | native BF16 ≥24GB; ≥75GiB free RAM and ≥85GiB disk | 0 |
| Seoul World Model v1 | 10 official sample trajectories | guarded native video | H100 80GB; authorized Cosmos Guardrail1 | 0 |
| Total | 101 | | | 0 |

The available Kaggle accelerator menu shows T4 ×2, TPU v5e-8, and None. T4 ×2 is selected and **interactive Run All has been started**. It is compatible with the MOSS route subject to real RAM/disk and runtime checks. It cannot satisfy the exact SeFi, FlashWorld or Seoul native hardware gates; the other 43 cases are expected to block. No precision substitution, gate bypass, paid GPU, or fictional result is permitted.

Final evidence will list actual prompt/source input, output file, measured wall time, SHA-256 and error per case. Original guarded Seoul outputs require visual review before any publication; raw street samples are not shared.
