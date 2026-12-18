# Ep05 English narration v1: result (18 Dec 2026)

Rendered on Spartan (VoxCPM2, bm_daniel reference, 20 steps, cfg 2.0; seeds 3007 and 3011 for every line, 3019 and
3023 as well for the five radio lines). Trimmed, picked and joined on the laptop.

| | |
| --- | --- |
| Track to use | `voice/ep05_en_v1.wav` (not committed): **14:05.9** including the closing subscribe line; the question ends at 13:59.5 |
| Spare track | `voice/ep05_en_v1_fallback.wav`: 13:51.9 |
| Words | 2075 |
| Pace | **147 words per minute overall**; 175 while speaking (712 s of speech, 133 s of planned silence) |
| Takes | 322 rendered, 11 with a word error; **every line has at least one clean take** |
| Picked | 77 from seed 3007, 77 from 3011, 2 from 3023 |

## Lines where both takes are poor
None. The first word check flagged eight lines, all of them spellings the check did not know (tonnes/tons,
One-Eleven/111, "on to"/"onto", km, an apostrophe); the check was corrected and re-run.

## Takes rejected by the word check (the other take is used)
s01, s02, s07 ("If this is allowed"), s08 and k04 and a10c (an added "But"), x15 first half, l03 ("investigative"),
a09 ("It's said"), d11 first half ("free miles") and **d05c seed 3007, which was not the word "Four." at all**.
One-word lines are the weak spot of this voice model: listen to d05, d05b, d05c, n16 and k06 first.

## Radio lines (flat, unhurried, slightly lower)
| Line | Take | Why |
| --- | --- | --- |
| c05 | 3007 | flattest (2.5 st) and lowest (89 Hz) |
| d02 | 3011 | flattest |
| k16 | 3023 | much the flattest (1.4 st) and low (95 Hz) |
| d04 | 3023 (**chosen by hand**) | the rule's pick (3011) was the flattest but fast, 3.5 s; 3023 is nearly as flat and unhurried, 3.9 s |
| d15 | 3007 | tie on flatness; the lower voice |

## To listen to (not errors: pace)
The voice speaks quickly inside a line. Fastest: c08 first half ("They think they are holding a dead man.", 1.8 s),
p02 (4.0 s), n18, k17, a13. If any feels rushed, a few more takes of just those lines can be made on the laptop.

## Pause plan
Nothing in `pauses.csv` stops fitting. Cold open ends at 0:35.9 (target 35 s). The approach calls land
2.6 s, 2.4 s and 2.6 s apart (the shot plan wants about 2.5 s each).
The Rewind gap after e02 is 3.1 s. Chapter starts from the real timeline:

0:00.0 I believe he is dead · 0:56.2 Straps off · 2:04.7 It's a bomb · 3:53.4 They're 8Ds · 7:09.0 What he saw · 8:02.7 How do you read · 10:20.3 All the help I can get · 11:42.2 Not a one-off · 13:31.9 Say it twice

`shots.md` times are estimates and now need re-timing from `voice/timeline_en_v1.csv`.
