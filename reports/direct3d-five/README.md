# Direct3D V3 1.1 — five native textured 3D assets

**Four of five complete; fifth partly generated and checkpointed.** These five input photographs are references, not Direct3D 3D outputs. See exact native assets and real Blender renders below.

![Reference inputs](reference_contact.jpg)

Order: tiger, full-body adult male, house, modern office building, beautiful full-body adult female. Each uses original full color reference as the model input (VecShape coarse, native Direct3D 512→1024 cascade, native 1024³ albedo prediction, 4096² UV bake). Each exact input SHA and size is in [inputs/manifest.json](inputs/manifest.json). No external texture substitution. Architecture is a generated exterior surface only, not BIM/certified measurements, interior layout or editable CAD; humans/tiger are not rigged automatically.

[Interactive notebook source](Direct3D_Five_Asset_Benchmark.ipynb). Official model revision, source revision, precision, step settings and checkpoint recovery are documented in the notebook. Hardware: Kaggle T4×2 interactive only. 
## Verified results

| Asset | Status |
|---|---|
| Tiger | [Completed native 1024³ mesh + 4K albedo and packed Blender](tiger/README.md) · [actual views](tiger/texture_contact.jpg) |
| Full-body man | [Completed native 1024³ mesh + 4K albedo and packed Blender](human/README.md) · [actual views](human/texture_contact.jpg) |
| House | [Completed native 18.19M-triangle raw mesh + 4K albedo and packed Blender](house/README.md) · [actual views](house/texture_contact.jpg) |
| Modern building | [Completed native 24.39M-triangle raw mesh + 4K albedo and packed Blender](building/README.md) · [actual views](building/texture_contact.jpg) |
| Full-body woman | [512³ mesh complete, 1024³ 14/15 checkpoint backed up](beautiful-human/README.md) |

The building's native texture and woman's intermediate artifacts were recovered in a CPU-only session after the 45h Kaggle GPU quota was exhausted. The woman needs the last 1024³ step, geometry export and native 4K texture. Both GPU and CPU sessions were stopped; zero active Kaggle events verified. No unverified 1024³ mesh or texture is claimed for the woman.

