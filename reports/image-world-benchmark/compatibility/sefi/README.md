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
