# Seoul SWM1 — watchdog retry, 2 January 2027

**Outcome: no verified video; interactive session cancelled after 21 minutes to preserve quota.**

- One Kaggle interactive T4 ×2 session, Internet enabled; no batch or duplicate run.
- Target: 12 experimental denoising steps, 77 frames, 1280×704, 10 fps; silent video, seed 42, CFG 7, route_00.
- Prompt: A natural daytime street-view camera trajectory along a peaceful urban street. Preserve the existing buildings, road markings, trees and spatial structure as the camera follows the supplied trajectory.
- [Pinned retry notebook](https://github.com/darksarkar28-boop/new-order/blob/21726003d0bfb3c4b044d66440371dd6123a6c0b/reproducibility/image-world-benchmark/seoul-one-clip/Seoul_Camera_Serial_OffVM_Watchdog.ipynb); original model/source pins preserved; serial FP32 camera encoder with bounded chunks and pose cache, single resident DiT and separate VAE GPU, strict efficient attention. Detached watchdog and synthetic local codec test were added; this did not validate full native GPU inference.
- Last available watchdog sample: elapsed 120 seconds, `native_cache_validated`, 0/12 verified steps, both GPUs 0% utilization and 0 MiB used (15,360 MiB capacity each), host RAM available 27,825 MiB, child tree RSS 2,701 MiB, no reported model error at that sample.
- GitHub telemetry returned `read_http_403`, and the status branch stayed at `prepared`. Cause is not established.
- Kaggle Active Events showed Running for 20 minutes while editor remained Starting/Loading and the working directory listing stayed empty. The watchdog sample did not advance. No terminal process status, actual camera completion, model OOM or new CUDA error was recoverable. This is an observability failure, not evidence of a particular new model error.
- Stopped only this run after 21 minutes; verified Cancelled and 0 Active Events. No native MP4 or verified latent checkpoint recovered. Monitoring paused; unchanged relaunch would spend quota without observability.

Prior confirmed failure remains [Jan 1 illegal-memory-access diagnosis](seoul-one-clip-2027-01-01.md). Original 70-step score remains 0/10; the reduced-step retry does not count toward it.

Next: establish a responsive interactive session and validate authorized GitHub fine-grained token access for this repository (Contents read/write, no token in notebooks or chat), or another explicitly approved supported progress mechanism. Then validate real camera output and a finite first full denoising step before committing to the rest. Do not infer OOM from an editor disconnect alone.
