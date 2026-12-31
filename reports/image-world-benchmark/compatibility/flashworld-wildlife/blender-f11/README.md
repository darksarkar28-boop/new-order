# FlashWorld F11 — native Blender 5.3 import and rendering
Tested on 31 December 2026, using Blender 5.3.0 (build 02f0899d78e3). The existing Blender 4.3.2 did not have the new native SPZ operator. A portable official [Blender 5.3.0 Linux build](https://www.blender.org/releases/5-3/) was downloaded and the official SHA256 list verified (archive SHA256 dacb8264197a3f7fda6001285a5a506fc97ee943881261c2c3bd63c882f22e05). No system package was overwritten. Tested on a CPU-only machine.

## Exact input
Original FlashWorld F11 [case and native output](../README.md), seed 42.
> A cinematic realistic wildlife scene of an adult male lion with a golden mane and a Bengal tiger fiercely confronting and grappling, both fully visible in a rocky dry grass clearing at the edge of a jungle. Dramatic mid-action poses, realistic animal anatomy, bright natural daylight, no blood, no injuries. The camera moves around the scene.

SPZ v3 file: 71,990,169 bytes; SHA256 `a620d3f8c357aab11db1afaecacf1aaa4c2bccef2fd2f03be0c979f6672571cf`. Original byte-for-byte export from FlashWorld, no conversion. Blender's `bpy.ops.wm.spz_import` returned FINISHED in 3.72s and imported **4,055,040** native GAUSSIAN_SPLAT points. Native imported attributes: position, scale, rotation, radiance:base (RGBA), eight vector spherical-harmonic attributes (degree 2). No polygon faces or UV texture atlas. Source camera reconstructed (704x480, 427.5px focal length, 36 mm sensor, 21.86 mm lens, origin, camera looks forward along Blender +Y). Saved project: 132,922,898 bytes, SHA256 `c7bab280c1b94f7bf72fa984148e24e1aa678ebd046af87d552183a248b54d0d`. Reopened and rendered it, then separately verified reproducible rebuilding.

## Actual Blender outputs
| Output | Mode | Measured render time | Result |
|---|---|---:|---|
| [Native first smoke](images/cycles_native.png) | Cycles CPU 4 samples | 27.10s | Full-color scene, grain |
| [Original camera](images/F11_blender_native_color_front.png) | Cycles CPU 24 samples + denoise | 84.73s | Faithful native full-color view |
| [Shifted source trajectory](images/F11_blender_native_color_shifted.png) | Cycles CPU 24 samples + denoise | 107.72s | Closer native perspective |
| [Novel outside-trajectory angle](images/F11_blender_native_color_new_angle.png) | Cycles CPU 24 samples + denoise | 42.04s | True changed camera exposes holes/blur and incomplete coverage |
| [Solid/Workbench](images/workbench_native.png) | Blender Workbench native splats, software OpenGL | 131.85s | Actual full-color solid-engine rendering |
| [Neutral radiance](images/F11_blender_neutral_radiance.png) | Cycles CPU, in-memory replace RGB radiance and set SH to zero; original opacity, scale, rotation | 43.24s | Neutral nearly featureless; not a surface-normal/clay mesh |
| [All point geometry](images/F11_blender_point_geometry.png) | Cycles CPU, pointcloud-as-points at fixed radius | 7.30s | Density obscures geometry because every center drawn uniformly |
| [Opacity-filtered depth points](images/F11_blender_opacity_filtered_depth_points.png) | Cycles CPU, actual 656,320 native centers with opacity >=0.08; depth-based colors | 2.95s | Actual 3D geometry shape/coverage diagnostic (subset, no reconstruction) |
| EEVEE preview | software OpenGL, 352x240, 4 samples | timed out at 180s | No EEVEE image produced |

All successful PNGs are actual Blender-generated 704x480 images, verified in [manifest](images_manifest.json). The neutral and point diagnostics are temporary derivative render variants; the main saved .blend remains unmodified. CPU render durations vary with concurrent resources, not a speed benchmark. The local virtual X display failed to create a listening socket, so these are **headless renderer outputs, not GUI screenshots**. EEVEE local software render repeatedly emitted EGL_BAD_MATCH and exceeded its bounded runtime; the actual Workbench engine succeeded despite those warnings.

![Native color render](images/F11_blender_native_color_front.png)

![Native point-cloud depth diagnostic](images/F11_blender_opacity_filtered_depth_points.png)

![Outside reconstructed camera coverage](images/F11_blender_native_color_new_angle.png)

## Open and edit in Blender
1. Download/clone this repository and [restore the exact SPZ](../restore_spz.py): from the wildlife directory `python restore_spz.py F11`. Verified script checks every part and full-file SHA256.
2. Open Blender 5.3+ and File → Import → SPZ (or drag the SPZ into the 3D viewport). For a camera-matched project:
   ```sh
   blender -b --factory-startup --python-exit-code 1 --python blender-f11/rebuild_f11.py -- outputs/F11/gaussians.spz F11.blend
   ```
   This command was independently tested, all 4,055,040 native splats loaded. Open F11.blend normally. Switch viewport between Wireframe, Solid, Material Preview, Rendered as available in the UI. Wireframe cannot reveal polygon edges because no mesh is present; the actual point centers are the geometry. Workbench/Solid and Cycles Rendered were measured; EEVEE/Material Preview and GUI wireframe not tested successfully here.
3. The splat pointcloud is editable (transform, point selection, geometry nodes, radiance). It is not a rigged character asset or UV-textured mesh; ordinary UV unwrap, topology edit and skeleton animation require separate reconstruction/modeling. Novel view backside gaps are actual observed limits.

## Reproduce rendering diagnostics
Scripts [rebuild](rebuild_f11.py), [initial render](render_native.py), [existing project render](render_existing.py), [camera and point variants](render_variations.py), [depth diagnostic](point_depth.py), [EEVEE probe](eevee_preview.py). The initial scripts expect the standalone archive unpacked with `native_outputs/F11/gaussians.spz` and `native_outputs/F11/result.json`. Existing project scripts use the camera-matched .blend file. Logs include exact measured operations; machine-private paths replaced by relative placeholders. No model rerun, no fabricated screenshots.
