# Narration A/B pilot (English, K2 lines from episodes/03 recording copy, wording unchanged)

Same voice (Chatterbox from Kokoro am_onyx ref), same seeds (3007/3011/3019/3023), same ep03 params (exaggeration 0.66,
cfg 0.25, temp 0.75, global tempo 0.92), same gaps between lines, same loudness (both joined files at -22.8 LUFS, one shared gain rule).
- A_*.wav / A.wav: flat pipeline (best of 4 seeds by Whisper word accuracy only).
- B_*.wav / B.wav: directed (tags below) + best-of-4 scored on words, clipping, silences, runaway length (scores: da_render/ep04/ab_pilot/B/voice/full/takes_scores.csv).

| line | text | B tags | effect |
| --- | --- | --- | --- |
| c01 | One radio. | `[SLOW]` | tempo x0.88, cfg 0.15 |
| c03 | Four men at eight thousand two hundred metres on K2, in winter. Ten in the morning. | `... winter. [BEAT 0.5] [SLOW] Ten in the morning.` | 0.5 s beat, second phrase slow |
| c04 | Sajid Sadpara's oxygen mask is leaking. | `[PUSH]` | exaggeration 0.86, cfg 0.20 |
| c05 | His father, Ali, tells him to go down. Then he puts the radio in his son's hand. | `... go down. [BEAT 0.6] [LOW] Then ...` | 0.6 s beat, second phrase quieter (-4 dB), exag 0.51, tempo x0.95 |
| c07 | Sajid is the last person to see them alive. | `[SLOW]` | tempo x0.88 |
| c08 | And he is not sure that he did. | `[LOW] [SLOW]` | -4 dB, exag 0.51, tempo x0.84 |
| n06 | If he goes down, he leaves his father on the mountain. | `[LOW]` | -4 dB, exag 0.51, tempo x0.95 |
| n07 | He stays. | `[SLOW] [PUSH]` | exag 0.86, cfg 0.10, tempo x0.88 |

Intermediates: /data/gpfs/projects/punim0406/da_render/ep04/ab_pilot/{A,B}/. Regenerate: scripts/pipeline/ab_pilot.py setup|gen|finish.
