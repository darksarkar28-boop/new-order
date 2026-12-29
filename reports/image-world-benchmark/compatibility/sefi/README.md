# SeFi 1B dual-T4 compatibility retest — Turbo completed

11/11 Turbo native PNGs independently SHA-256 verified; Base 0/12 pending validation. The original 58 MOSS results are unchanged. Interactive GPU T4 ×2; FP16 text encoder on GPU 0, FP32 DiT on GPU 1, FP32 VAE on GPU 0. Original checkpoint, source revision (explicit compatibility patch), 4 steps, CFG 1, seed 42, 1024×1024. Not native BF16. All 11 outputs visually reviewed as thumbnails; many have disruptive unexpected pseudo-text, grid, overlays, or objects. S04 comparatively clean; S06/S08 poor adherence. Recognizable subjects do not establish quality. [Run metadata](Turbo/run_metadata.json), [results](turbo_results.json), [source patch](Turbo/compatibility.patch).

| Case | Exact prompt | Native output | Seconds | SHA-256 |
|---|---|---|---:|---|
| S02 | tiger | [PNG](Turbo/outputs/S02.png) | 21.588 | `46c5a619642e6780aa54aa1dd946720965b85f0b06d52b80d187eaccd7f5f40e` |
| S03 | lion and tiger | [PNG](Turbo/outputs/S03.png) | 18.155 | `e595328d85e6faa3268497b0a37c78581e4d8b4aadea4589e1330e524282d530` |
| S04 | lion fighting tiger | [PNG](Turbo/outputs/S04.png) | 18.369 | `c55c793b1e9b447bfa32a4e4db46208e61a1917b64e635f3b99fb14872edb952` |
| S05 | lion at train station | [PNG](Turbo/outputs/S05.png) | 18.764 | `67ccd4deca17b1fde16a9622f0fcafb8f4646f15997c1c6dd70c9b17099831d3` |
| S06 | mountain | [PNG](Turbo/outputs/S06.png) | 18.967 | `71b42f017b5d6e24fa15b90136a60cfab1a3df8ea8734544454675f4fd015d19` |
| S07 | coffee shop | [PNG](Turbo/outputs/S07.png) | 19.317 | `a6dca425c89fc11995085f65682a2a765aaa1cb3a75042ec2d47964fbfde7f04` |
| S08 | city street | [PNG](Turbo/outputs/S08.png) | 18.903 | `2cd89db32cc7bcd2770bccfa0db13f4c8f56728cfdeee587f7715b956e12f3f0` |
| S09 | robot | [PNG](Turbo/outputs/S09.png) | 18.861 | `cb60035e2dc9640b895155d6af6594c178c3ccf12c826c85c96545c64d92bf79` |
| S10 | red sports car | [PNG](Turbo/outputs/S10.png) | 19.015 | `53ac7b433035c9a0a77a223826d9377e0668bb5aca433a48e39f1b8b3bc1ff11` |
| S11 | two elephants | [PNG](Turbo/outputs/S11.png) | 19.024 | `9922f74bd2c33179aaa7bb47e63c6a125143a8a59dd9c3df59392f6a3246081b` |
| S12 | dragon | [PNG](Turbo/outputs/S12.png) | 18.847 | `d457d657787810db73c4e407ea443e5faec1a0a1949d36b8f23c9d1b540cddae` |


## Final interactive checkpoint — 30 Dec 2026, 00:24 IST

| Track | Independently verified outputs | Remaining | Status |
|---|---:|---:|---|
| Original MOSS community | 35 | 0 | Complete |
| Original MOSS Base | 23 | 0 | Complete |
| SeFi Turbo compatibility | 11 | 0 | Generation complete; visual quality concerns above |
| SeFi Base compatibility | 0 | 12 | Interrupted twice; no retrievable PNG archive |
| FlashWorld | 0 | 10 | Candidate T4 compatibility adapter prepared, inference not executed |
| Seoul | 0 | 10 | Original route incompatible with available GPU; safe compatible route unverified |
| **Total** | **69** | **32** | Partial benchmark |

The original Base session loaded the authorized exact checkpoint and reported S01 (lion) at 371.803 seconds with SHA-256 prefix `3ba7c0590772`. The session disconnected before the image and full checksum could be independently retrieved; this is **not** a verified result. A Base-only recovery with Kaggle **Files only** persistence, T4 ×2, and internet enabled again loaded the authorized checkpoint, but disconnected before a new independently verified output. At the final check the draft session was explicitly off and the working directory offered no retrievable Base archive. No new background/batch job was started. Automated retries were paused to avoid wasting GPU time.

Resume with the [pinned SeFi compatibility notebook](../../../../reproducibility/image-world-benchmark/SeFi_DualT4_Compatibility.ipynb), running only the Base section in a stable authorized interactive GPU session; retain 50 steps, CFG 4, seed 42, and original prompts. Back up each finished case immediately. FlashWorld requires an actual T4 kernel/dependency and strict checkpoint-load smoke test before claiming generation. Seoul needs a genuine compatible runtime preserving the mandatory safety components; no fake kernel support or bypass. Neither world-model candidate is a quality or throughput result yet.

The [original benchmark](../../README.md) remains unchanged. Turbo's verified outputs are linked in the table above; no unverified image is included in the 69 count.
