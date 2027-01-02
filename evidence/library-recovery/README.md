# Lossless recovered benchmark WAVs and source code

**112 exact saved WAV artifacts**, including 22 songs (16 original short songs + 6 three-minute songs), 90 speech, translation, reference, mix, and partial recordings. Every WAV was restored from the packed archives and its original SHA-256 compared, 112/112 passed. These are original saved bytes, not new generations. Original filename and label are retained; per-model [final report](../../reports/final/HANDOFF_2027-01-02.md) describes actual neural output versus mixtures, inputs, retiming and known failures. The six Q8 song retest MP3s remain linked in the existing per-song report; they are not claimed as new exact WAV recoveries.

## Restore the original files

Clone this repository, visit [original-archives](original-archives/), then run `python restore_originals.py restored_audio` from that directory. The script joins 99 6-MiB-or-smaller parts, validates each part and archive SHA-256 and extracts all 112 WAVs. [Newer file SHA-256 and durations](manifest.csv) and [earlier file SHA-256 and durations](earlier/manifest.csv) list archival paths; audio files themselves are inside the three ZIPs, not duplicate loose files. [Part manifest](original-archives/parts_manifest.json). The original MP3 listening files and per-model exact I/O remain available in [audio](../../audio/) and [final report](../../reports/final/README.md). 

In addition, [recovered sources and notebooks](../../reproducibility/library-recovery/) and the adjacent metrics are individually published. No passwords, access tokens, private channel data, third-party music or model weights are included.
