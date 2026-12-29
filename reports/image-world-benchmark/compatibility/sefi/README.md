# SeFi 1B dual-T4 compatibility retest — Both complete

11/11 Turbo native PNGs independently SHA-256 verified; Base 12/12 independently verified after persistence recovery. The original 58 MOSS results are unchanged. Interactive GPU T4 ×2; FP16 text encoder on GPU 0, FP32 DiT on GPU 1, FP32 VAE on GPU 0. Original checkpoint, source revision (explicit compatibility patch), 4 steps, CFG 1, seed 42, 1024×1024. Not native BF16. All 11 outputs visually reviewed as thumbnails; many have disruptive unexpected pseudo-text, grid, overlays, or objects. S04 comparatively clean; S06/S08 poor adherence. Recognizable subjects do not establish quality. [Run metadata](Turbo/run_metadata.json), [results](turbo_results.json), [source patch](Turbo/compatibility.patch).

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


## Prior interactive checkpoint — 30 Dec 2026, 00:24 IST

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


## Recovered Base outputs — 30 Dec, 00:53 IST

Files-only persistence successfully restored six generated cases from the previous interactive recovery after the new session started. All six PNGs were independently downloaded, ZIP CRC checked, decoded 1024×1024 and SHA-256 matched to original model results, exact prompts/seed 42/50 steps/CFG 4 and pinned checkpoint verified. The retry correctly skipped S01–S06 and began S07. Current total **75/101** verified (58 MOSS + 11 Turbo + 6 Base); **26** remain (6 Base, 10 FlashWorld, 10 Seoul). No batch run was launched.

| Case | Exact prompt | Native output | Seconds | SHA-256 |
|---|---|---|---:|---|
| S01 | lion | [PNG](Base/outputs/S01.png) | 397.827 | `3ba7c05907727040ed80a3e8f40ecb74ac00da608ce3dc94c5447bfb58a6fe31` |
| S02 | tiger | [PNG](Base/outputs/S02.png) | 397.457 | `6286f0790d7fd70581aa22804254ca1a35c83214a28d34deca1781a4d15a8b43` |
| S03 | lion and tiger | [PNG](Base/outputs/S03.png) | 397.624 | `94754b1b98a17b937adc551ca2311db9d4d65b0d6d48245f9591d86216bc48bb` |
| S04 | lion fighting tiger | [PNG](Base/outputs/S04.png) | 397.706 | `474e656c5edd6a9d93e1981c95c1b0819279c660a274232bf05fec6ff98fdaa4` |
| S05 | lion at train station | [PNG](Base/outputs/S05.png) | 397.530 | `1b27de1db41272964a07d7e13ed9e9305fc5ace1d87896b7b23bcb9e36f12fdd` |
| S06 | mountain | [PNG](Base/outputs/S06.png) | 396.771 | `c57bbdb7903777ac5fd5930fdb7e41fcda1dccd21cbf2c05b2f5bc0583443bda` |

Thumbnail review: all six Base images show clearly recognizable requested subjects, much fewer distracting pseudo-text/grid artifacts than Turbo. S04 shows lion and tiger confronting each other, S05 lion on a train platform, S06 mountain. This is a subjective partial comparison, not a final quality ranking. Base uses 50 steps with CFG 4; recovered 396.771–397.827 seconds per image versus Turbo ~18–22 seconds for four steps. Different numerical schedules, same experimental device route. All six Base images come from persisted prior results, not from the new telemetry run. [Base results](base_results.json), [Base metadata](Base/run_metadata.json), [exact cases](Base/canonical_cases.json), [monitored recovery notebook](../../../../reproducibility/image-world-benchmark/SeFi_Base_Monitored_Recovery.ipynb).


## Complete Base recovery — 30 Dec 2026, 01:51 IST

The interactive GPU run continued after the editor disconnected. A CPU-only recovery session (no GPU allocation or inference) restored the complete persisted ZIP. All 12 native 1024×1024 PNGs were independently decoded and matched their exact SHA-256, prompt, seed, checkpoint and source revision. The previous six files retain identical checksums. **81/101 original cases verified**, comprising 58 MOSS, 11 Turbo, and 12 Base. Only the 10 FlashWorld and 10 Seoul cases remain unverified.

| Case | Exact prompt | Native output | Seconds | SHA-256 |
|---|---|---|---:|---|
| S07 | coffee shop | [PNG](Base/outputs/S07.png) | 383.712 | `5d5a99cebbf22c34c0264b742f90e343d89a3900b888898be696e4010cd229bd` |
| S08 | city street | [PNG](Base/outputs/S08.png) | 384.763 | `74b3614945af08b0a35f57f3bc4557854609c04c2c5113c20dd1f04c836e6c44` |
| S09 | robot | [PNG](Base/outputs/S09.png) | 384.586 | `b9f26a74e60f3ab2965a9b06d45c3ebe86ce6b2e5a95d289d07b32713fbef72d` |
| S10 | red sports car | [PNG](Base/outputs/S10.png) | 384.550 | `a89902d9cff9255bb07f64379d51abb57f785685e6761f01d5c044d565bf5ce6` |
| S11 | two elephants | [PNG](Base/outputs/S11.png) | 384.776 | `ab477bda6b2b532bca4656ce4fce4bbdc1e424ab0c6edcb69c9e46c6659363b9` |
| S12 | dragon | [PNG](Base/outputs/S12.png) | 385.124 | `62d91756cd97ab1c29720c745185cc87cc935dde377aee800859cf25d774f17b` |

All six new cases show their requested subjects: recognizable coffee bar, city street, robot, red sports car, two elephants, and a dragon. Combined visual review across the twelve Base outputs strongly favors Base over Turbo for these specific prompts (especially freedom from pseudo-text/grid overlays). Not a blind MOS or universal model ranking. On 11 matched cases, Turbo's median inference time was 18.903s and median Base/Turbo per-case ratio was 20.39×. Base's complete time range was 383.712–397.827s. Turbo uses 4 steps CFG 1, Base 50 steps CFG 4; this is a speed-versus-quality comparison, not equal-step performance. Hardware, original model parameters, prompts and seed are retained; explicit compatibility code uses FP16 encoder and FP32 DiT/VAE, not native BF16. [Full Base result ledger](base_results.json), [completion](Base/completion.json), [source patch](Base/compatibility.patch). [FlashWorld experimental notebook](../../../../reproducibility/image-world-benchmark/FlashWorld_DualT4_Monitored_Compatibility.ipynb) is prepared, static validation only until actual kernel and generation tests.
