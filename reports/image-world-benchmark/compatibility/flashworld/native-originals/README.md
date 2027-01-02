# Exact FlashWorld native scenes and historical notebook archive

**Complete recovery, verified 2 January 2027.** All ten original generated FlashWorld SPZ files (F01–F10), the actual F11 Blender 5.3 project, and eleven earlier original speech/music notebook snapshots are backed up byte-for-byte. Their 133 GitHub parts matched every expected Git blob SHA, verified against `d055a48e191800da0fb4e71432add86090706f2f`. The local restore test reconstructed all 11 native world/Blender outputs and all 11 notebook files, matching original SHA-256 and size. This recovered 800,017,376 bytes of parts. No model was rerun.

- [Native world manifests: per-file and per-part SHA-256](native_world_manifest.json)
- [Exact notebook archive: 11 original snapshots](notebook_manifest.json)
- [Restore script](restore_native_outputs.py)
- [All FlashWorld exact prompts, videos, views and per-case metrics](../README.md)
- [F11 wildlife Blender provenance and actual renders](../../flashworld-wildlife/blender-f11/README.md)

## Restore the original files

Clone the repository (or download every part listed in the manifests, both JSON manifests, and the script). In this directory:

```sh
python restore_native_outputs.py restored_native
```

The script verifies every part SHA-256, reconstructed file size and hash, SPZ version 3 / 4,055,040 gaussian splats, and all original notebook file hashes. It creates `F01.spz` through `F10.spz`, `F11_native_Blender53.blend`, the notebook archive and the original eleven .ipynb files. The SPZs can be imported natively in compatible Blender builds; they are Gaussian splat point clouds, not conventional UV-textured polygon meshes or rigged characters. This is a backup of genuine generated output, not an image-to-mesh substitution. F11 and F12 wildlife SPZs were already separately archived in the wildlife report. Original 616 MB raw PLYs were not recovered off the former Kaggle sessions; the corresponding exact compressed native SPZs are here. Seoul remains paused and has no final video. Keep model weights, credentials and private data out of the repository.
