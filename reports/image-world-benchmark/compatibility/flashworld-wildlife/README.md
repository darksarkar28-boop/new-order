# FlashWorld wildlife extension — 2/2 verified (F11 and F12)

Two additional native FlashWorld scenes (no substitution) generated from text on interactive Kaggle T4×2 with the same pinned experimental FP16-compatible route as F01–F10. Source and base weights are unchanged from the [original ten-case benchmark](../flashworld/README.md); the source adds a `[Static] ` prefix. Seed 42, original 24-view camera route, native rendered MP4 and 5 native views per case. Generation is static Gaussian splat reconstruction and camera navigation, not a dynamic animal animation.

![Native actual video frames at 0, 11, 22 seconds](contact_sheet.jpg)

| Case | Exact user-facing input supplied to model | Original model output | Generation + render/export |
|---|---|---|---:|
| F11 | A cinematic realistic wildlife scene of an adult male lion with a golden mane and a Bengal tiger fiercely confronting and grappling, both fully visible in a rocky dry grass clearing at the edge of a jungle. Dramatic mid-action poses, realistic animal anatomy, bright natural daylight, no blood, no injuries. The camera moves around the scene. | [Input JSON](cases/F11.json) · [Native MP4](outputs/F11/video.mp4) · [Native view 1](outputs/F11/view1.png) · [Result](outputs/F11/result.json) | 106.55 s |
| F12 | A realistic expansive rocky dry grass clearing at the edge of a jungle, warm golden daylight, distant boulders and trees, empty open ground suitable for a wildlife confrontation. Photorealistic, no animals and no people, cinematic environment. | [Input JSON](cases/F12.json) · [Native MP4](outputs/F12/video.mp4) · [Native view 1](outputs/F12/view1.png) · [Result](outputs/F12/result.json) | 100.97 s |

Both MP4s independently decoded and ffprobed: 704×480, 346 frames, 15 fps, 23.066667 s, H.264 only, no audio. All 10 native PNGs, both MP4s and both compressed SPZ files matched their original exported SHA-256 manifests; both case JSONs also matched. Both archive CRC tests passed. Each SPZ header is version 3, 4,055,040 Gaussian splats. Each raw PLY (616,366,988 bytes) was generated in Kaggle; its recorded hash appears in result.json but the raw PLY was not downloaded or independently rehashed in this extension.

**F11 qualitative finding:** the lion and tiger face one another nose-to-nose with recognizable body shapes, but the requested grappling/fighting motion is absent. At 0, 11 and 22 seconds they remain in the same poses while the camera changes viewpoint. F12 is an empty sunny rocky clearing suitable for adding independent rigged animals in Blender. The two scenes are separately generated, not identical geometry. The scene is importable as native Gaussian splats in compatible Blender builds, not a textured polygon mesh or rigged character; Blender import itself was not executed here.

## Native compressed 3D scenes (lossless GitHub delivery)

The original .spz files are split into nine **binary** pieces per case to fit the connected upload transport. These are exact contiguous bytes, not a conversion or a regenerated model. Download this folder or clone the repository, then run:

```bash
python restore_spz.py F11
python restore_spz.py F12
```

[Restore script](restore_spz.py) · [Part manifest, size and SHA-256](scene_parts.json) · [F11 parts](outputs/F11/parts) · [F12 parts](outputs/F12/parts). The script verifies every part and the full matching native SPZ before writing `outputs/Fxx/gaussians.spz`. Original checkpoint ZIPs with intact .spz files were also backed up in the owner's Library, with the intact archive links delivered in the private chat. Raw PLY is too large for a normal GitHub blob and is not published here.

## Measured loaded parameters

Actual post-initialization model parameter-element counts from the native run log:

| Component | Parameter elements |
|---|---:|
| Transformer (quantized storage; includes auxiliary scale elements) | 5,026,211,308 |
| Cropped/reused VAE | 55,415,008 |
| 3D reconstruction decoder | 207,832,700 |
| **Total resident components** | **5,289,459,016 (5.289B)** |
| UMT5-XXL text encoder (prior checkpoint-derived count, not remeasured here) | 5,680,910,336 |
| **Combined pipeline estimate** | **10,970,369,352 (~10.97B)** |

The text encoder was not resident in the measured system at this point. F11 peak GPU allocated 12,406,803,968 bytes (~11.55 GiB); F12 12,406,607,360 bytes (~11.55 GiB). Counts are parameter elements, not checkpoint or VRAM bytes.

[Native generation log](native_generation.log) · [Heartbeat](native_generation.heartbeat.tsv) · [Validation](validation.json) · [Environment](preflight.log) · [Run metadata](run_metadata.json) · [Compatibility patch](compatibility.patch).

Original 91/101 benchmark remains unchanged; these are 2 additional completed cases (93 verified outputs cumulatively, 103 requested across both scopes; 10 original Seoul cases remain pending). No audio or artificial animal motion was added. Kaggle GPU was stopped and the editor showed Draft Session off with no active-event counter at 04:26 IST on 31 December 2026.
