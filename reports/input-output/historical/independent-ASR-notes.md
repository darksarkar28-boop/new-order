# Independent audio check
Whisper tiny.en CTranslate2 (Systran revision 0d3d19a32d3338f10357c0889762bd8d64bbdeba; SHA256 verified) transcribed all 12 original, unmodified native replies. No reference prompt supplied to ASR.

- LFM2: 21 word edits / 147 native output-text words (14.3%).
- LFM2.5: 48 / 198 (24.2%). The booking-code reply repeats a full sentence in audio although native interleaved text contains it once. The final packing reply appears partially omitted in the ASR transcript.
- These figures are surface text disagreement vs a tiny independent recognizer, not calibrated human perceptual quality or ground-truth word error rates. Numbers, accent spelling and punctuation normalization can affect results; ASR may also misrecognize words. The larger native audio throughput measured for LFM2.5 therefore includes possible repetition and should not be treated as usable speech throughput without qualification.
