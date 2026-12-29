# Haru-4B Q4_K CPU: four offline tests



**4/4 successfully executed, 0/4 passed speech quality.** Verified checkpoint SHA256, female reference encoded, nine logical CPU threads. Peak process RSS 4.46 GiB; 98.27 seconds of native output timeline (includes silence and noise), 609.68 CPU wall seconds for inference.


| Test | Load (s) | Audio timeline (s) | Compute (s) | RTFx | Peak RSS (GiB) | Quality |
|---|---:|---:|---:|---:|---:|---|
| Speak first | 6.46 | 8.13 | 66.80 | 0.12 | 4.46 | Fail |
| Single turn | 6.78 | 18.27 | 102.99 | 0.18 | 4.44 | Fail |
| Multi-turn | 14.97 | 45.20 | 264.91 | 0.17 | 4.44 | Fail |
| Barge-in | 8.12 | 26.67 | 174.97 | 0.15 | 4.43 | Fail |



## Test notes

### Speak first

Native text drifted to punctuation/non-English fragments; ASR repetitive, 4 near-full-scale samples.

Native printed text: . 。  。 。 。。  . .  嗯 。 今. 。因

Independent ASR (may hallucinate on garbled audio): Oh, that's a good job. I'll try to figure out what I'm trying to do. I'm trying to figure out what I'm trying to do. I'm trying to figure out what I'm trying to do.

Near full-scale samples: 4.

### Single turn

No meaningful reply; native text mixed languages and ASR only short syllables.

Native printed text: .  .. . 。 . 好 好ん好 。好 . 。 好Hi 好

Independent ASR (may hallucinate on garbled audio): a ah

Near full-scale samples: 2.

### Multi-turn

Repeated greetings continuously; no coherent response to transport or climate question.

Native printed text: .. . . 。 . .  NAS Hi AlexHiHiHiHiHiHi HiHiHiHiHiHiHi hiHiHi Hi HiHiHiHi HiHi HiHi Hi Alex. You're  HiHiHiHiHi. HiHiHiHiHi 嗨HiHiHiHiHi ヒHiHiHiHiHi 。 HiHiHi嗨 HiHiHiHiHi hiHiHiHiHiHi

Independent ASR (may hallucinate on garbled audio): The The the the the The the eating of Shooting a hammy, I say coll- the The Girl The the The the the the the the the the the the the He went for the Wurro um, the Wurro um, the Wurro um, the Wurro um, the Wurro um um um

Near full-scale samples: 22.

### Barge-in

Unrelated fragments; no reliable conversational turn-taking or verified interruption response.

Native printed text: .  .. . Hello. Hello. Good ..... .。.... 。。... . . .

Independent ASR (may hallucinate on garbled audio): Let's get to the end of the video. I don't know what's going on in the middle of the world. I'm not sure what's going on in the middle of the world.

Near full-scale samples: 2.



## Stereo and interruption audit

All three stereo files checked sample-by-sample: left equals actual spoken synthetic male input (zero-padded); right equals raw Haru output. No timing shifts. T4 second utterance starts at 12.261 seconds. No intelligible turn handoff established. The silence-only T1 has all-zero input; any ASR on it was hallucination.



Do not use this Q4 CPU output for a production-quality conversation. Q8 or higher precision evaluation may help diagnose the cause; not tested here. No model or recordings manually deleted, no Colab.
