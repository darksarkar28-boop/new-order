# Direct3D V3 1.1 — five native textured 3D assets

**In progress.** These five generated input photographs are references, not Direct3D 3D outputs. Actual native meshes and Blender texture renders will be linked when verified.

![Reference inputs](reference_contact.jpg)

Order: tiger, full-body adult male, house, modern office building, beautiful full-body adult female. Each uses original full color reference as the model input (VecShape coarse, native Direct3D 512→1024 cascade, native 1024³ albedo prediction, 4096² UV bake). Each exact input SHA and size is in [inputs/manifest.json](inputs/manifest.json). No external texture substitution. Architecture is a generated exterior surface only, not BIM/certified measurements, interior layout or editable CAD; humans/tiger are not rigged automatically.

[Interactive notebook source](Direct3D_Five_Asset_Benchmark.ipynb). Official model revision, source revision, precision, step settings and checkpoint recovery are documented in the notebook. Hardware: Kaggle T4×2 interactive only. 
## Verified results

| Asset | Status |
|---|---|
| Tiger | [Completed native 1024³ mesh + 4K albedo and packed Blender](tiger/README.md) · [actual views](tiger/texture_contact.jpg) |
| Full-body man | [Completed native 1024³ mesh + 4K albedo and packed Blender](human/README.md) · [actual views](human/texture_contact.jpg) |
| House | [Completed native 18.19M-triangle raw mesh + 4K albedo and packed Blender](house/README.md) · [actual views](house/texture_contact.jpg) |
| Modern building | [Verified native 1024³ geometry (24.39M raw triangles); 4K texture pending](building/README.md) |
| Full-body woman | Pending |

Tiger, full-body man and house were recovered after editor reconnection; verified native outputs were preserved and not regenerated. The modern building geometry is independently verified and backed up; its native texture and the woman remain in progress.
