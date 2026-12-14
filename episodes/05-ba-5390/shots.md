# Shot list: British Airways Flight 5390, 10 June 1990: the sentence said once

**v4, FINAL for production** (15 Dec 2026), synced to `script.md` **v4 FINAL**. Row numbers are kept from v2 so the
lists stay stable: cut rows are retired (#45, #64), new rows carry a letter (#30b, #49b, #49c, #51b, #57b, #59b, #59c,
#84b, #84c, #93b, #93c, #104b). Not yet re-timed: times are estimates (ch. 4 rows after #49c run ~5 s later than
written; ch. 2, 3 and 5 keep v2 times and may drift ±5 s); re-time every row from the recorded narration (playbook §1). Facts in the picture
come from `research/aaib_report_notes.md` (S1, S2); where the notes are silent, the picture is kept generic.

**Shape:** 125 rows (+3 removable trial extras) over ~14:10 of narration plus the end screen. Cold open 13 shots at
2–4 s; body ~112 shots, one new visual every ~7–8 s on average (2.5–3 s on the radar calls d05–d05c, 5–7 s in the event
run x02–x16, 10–15 s on the slow beats). No shot holds longer than 20 s.
**Mix (rows, by main mode):** G graphics 72 · H real 24 · R reconstruction 26 rows (18 clips; +1 trial row) · S sensory 3.
AI on screen ≈ 3:25 (~24 %); real media and graphics carry the rest, so the episode never reads as an AI film.

**IDs:** M = real media (ledger at the end; copy into `visuals/real_media.md`). AI = `AI_CLIP_<NN>_<NAME>` →
`flow/AI_CLIP_<NN>_<NAME>.mp4` (prompts at the end). RG = Remotion graphic, to build in `remotion/src/Ep05/`, Studio
folder `Ep05-BA5390` (build list at the end). Existing components are named where one exists.

## Visual modes
| Mode | Tag | What it is | Rules |
| --- | --- | --- | --- |
| Real evidence | **H** | The AAIB bolt-head photograph (App E), AAIB report and transcript pages (OGL), the London Gazette page, the 1984 and 1989 photos of G-BJRT, period/location photos (Commons) | Honest caption with place and year, never captioned as the event. Report pages: one phrase highlighted, slow push, nothing else on screen |
| Reconstruction | **R** | Veo clips (AI_CLIP_*) | "Reconstruction" tag on the first AI shot of every run, held ≥3 s, **and on every shot of the captain outside, every time** (they could be mistaken for real). FilmLook grade (subtle 1990s grain and warm fade), never archive tricks (no 4:3, no scratches, no date stamps). No face of anyone who could be taken for a real person; no logos or readable names; no blood, no injury |
| Information graphics | **G** | Remotion: bolt and windscreen diagrams, the flight-deck plan, the airfield, maps, the HUD, radio and quote cards, timelines | One idea each, ≤3 labels, readable in under 3 s. Hold ≥ build + 2.5 s (+0.3 s per map label). Navy/paper palette of the channel; amber = the wrong bolt, red = failure |
| Sensory inserts | **S** | Free stock (Pexels/Pixabay/Mixkit): high cloud and sun, haze, a desk lamp | Illustrative only; never captioned as the place or the event |

**Clean frame:** no source lines or credits on screen (credits → description + pinned comment). Kept: "Reconstruction",
disputed-fact tags, attributions under quotes, one research label at the lens (l01), place/date stamps.
`RadioCall` and `QuoteCard` props: `sourceNote: ""`, `background: "none"` (over darkened picture, never flat black).

## Recurring devices (build once, reuse)
| Device | What | Where |
| --- | --- | --- |
| **Motif: the single bolt and the torque click** | One small countersunk bolt and one dry torque-screwdriver click. **Click map (the only six, identical in the sound list):** (a) once as the wind cuts between c08 and c01 (#8→9); (b) on the 84th dot at c03 (#12); (c) under the redacted warning at p03 (#16); (d) once at n27 "seem to tighten" (#59); (e) doubled and wrong at n28 (#59c); (f) alone under the closing question e06 (#113). The bolt is seen at: the real photo (c01–c02, n26, e01), the three-bolt build (n13, n16, n24b), n14 (in a palm), n24 (between fingers), x17 (one bolt left in the frame), a05 (eleven in the windscreen), e03 (in an open hand). A small bolt-head glyph is the ornament on every ChapterCard | throughout |
| **RG_THREE_BOLTS** (the night-shift build) | The three heads cut from the real AAIB photograph (App E: "Old 10 UNF", "New 10 UNF", "New 8 UNC"), side by side on paper-dark ground, each arriving with a plain big label and a small part number beneath: `THE OLD ONE` / `A211-7D` (n13), `THE RIGHT ONE` / `A211-8D` (n16), `THE ONE HE FITTED` / `A211-8C` (n24b, amber). Cut-outs of M01, not full uses of the photo. No A211-9D anywhere in the film | #50, #51b, #57b |
| **RG_HUD** (chapters 3, 5, 6 only) | Top-left, small mono: local clock `08:33` + altitude `17,300 FT`; from x05 the digits run live. Hidden whenever a full-frame graphic is up (maps, plan, radar) so the HUD never contradicts a graphic's own clock. Rests only on report values; between them it counts smoothly. Built from `Ep04/Hook.tsx` `AltReadout` + `StoryClock/ClockCard` style | values table below |
| **RG_FLIGHTDECK** | Top-down plan of the One-Eleven flight deck: left seat (captain), right seat (co-pilot), two control columns, centre console, the door behind, the jump seat behind the left seat, the galley beyond the door. Crew are small labelled dots. Explains who held where, which the AI clips can only hint at | s08, x11, k03–k08, a01 fallback |
| **RG_SENTENCE** | One redacted line (a black bar on paper: the warning) that pulses with the click at p03. At n15 the bar burns away to "They're 8Ds in that windscreen" | p03, n15 |
| **RG_27H** | Horizontal timeline SAT 04:00 → SUN 08:33, "27 HOURS"; a clock that can spin backwards | x18, n08–n11, l08 |
| **RadioCall cards** | Existing `RadioCall` (tone "static"), the real words appearing in time with the narrator; stamp = local time. The c05 card opens the film over a dim cockpit reconstruction (AI_CLIP_05), with small type "Official radio transcript, 10 June 1990" | c05, x15, k11, k12, k14, k15–k16, d02, d04, d15 |

**HUD values** (local time; altitude in feet as the report and transcript print them; "~" = between report points):
| Lines | Clock | Altitude | Basis |
| --- | --- | --- | --- |
| x01–x06 | 08:33 | 17,300 (climbing, then frozen and flickering) | S1 1.1, 1.11.2 |
| c07 (#30b, after x06) | 08:33 | 17,300 FT; separate label `−17 °C · REPORTED AT 18,000 FT` | S1 1.11.2, 1.7 |
| x07–x12 | 08:33 | 17,300 (frozen, flickering) | S1 1.1, 1.11.2 |
| x13–x16 | 08:33 → 08:35 | counts down at 4,600 ft/min | S1 1.11.2 |
| x17 | 08:35:28 | 11,000 (level after 148 s) | S1 1.11.2 |
| x18 | spins back 27 h to SAT 04:00, altitude blanks | — | S1 3(a)(vii) |
| u01 (snaps on, counts up) → k01–k02 | 08:33 → 08:35:28 | 17,300 → 11,000 | S1 1.11.2 |
| k03–k08 | 08:36–08:38 | ~10,000 (FL100) | S1 1.1 |
| k11 | ~08:38–08:39 | ~10,000 | S2 App A (two-way contact ~0738–0739 UTC) |
| d02 (in ch. 5) | 08:44:30 | ~6,000 | S2 App A (leaving FL64 at 08:44; "not familiar" 0744:30) |
| k15–k17 | 08:45 → 08:45:30 | ~6,000 | S2 App A |
| k23 | 08:46 | 5,500 | S2 App A |
| k14 (opens ch. 6) | 08:46:30 → 08:47 | 5,500 → ~4,500 | S2 App A |
| d01 | 08:47 | 3,850 | S2 App A |
| d06–d09 (the kick) | ~08:47–08:48 | falls 3,850 → ~3,000, then on down | S1 1.15 ("about 3,000 feet"); App A |
| d10–d03 | 08:48 | 1,800 (levelling) | S2 App A ("three greens, flaps 45", 0748) |
| d12 (hidden under the photo) | — | — | — |
| d04 | ~08:50 | 1,500 | S2 App A |
| d05 / d05b / d05c | 08:50:30 → 08:51:30+ | ~1,500 → 1,250 (at 4 miles) | S2 App A |
| d11 + 2 s hold | 08:52:30 → | 950 (3 miles), falling | S2 App A |
| d13 | about 08:55 | 0 | S1 1.1 |
The HUD only ever falls in chapter 6, and passes through ~3,000 ft exactly as the kick happens.

> **Update, 15 Dec 2026:** S15 (Ogden's Sydney Morning Herald account) has been read in the original and confirmed.
> Every `[VERIFY S15]` flag below is cleared: the Ogden quote cards are the version to use, the fallback card is a
> spare. The "I want to eat" card tag reads "AS OGDEN LATER TOLD IT". Cards built: `Ep05-Quote-k20`, `-k21`, `-a02`.

## Script v4 changes carried into this plan (v3 changes kept)
- Cold open: card over a dim cockpit reconstruction (AI_CLIP_05, no new clip); c06 "halfway out" (#5); the 90 bolt
  positions always drawn, six muted old bolts never empty (#12–13, #58).
- p03 "one warning… given" (#16, redacted line kept); c07 "about", label `−17 °C · REPORTED AT 18,000 FT` (#30b).
- Night shift: n11b microfiche catalogue (#49b, new graphic); part numbers under the three-bolt labels; n20 minimum
  stock (#54); n22 labels unread (#56); n25 old bolts put back (#58); torque shown without a dial (#59, #59c);
  no empty second box (#63). AI_CLIP_09, 11 and 13 prompts corrected to what the report supports.
- Lens explanation (l01–l04) and the next-night story beat (l05–l08) labelled separately.
- k20–k22 + k20x: Ogden's recollection cards [VERIFY S15] with fallback (#84), report card (#84b), hands still
  holding (#84c).
- d03 / d12 wording (#90, #91); a02 "I want to eat" card (#98); a04 November 1990 (#99); a08 causes (#103);
  "MISSED CUE" (#104); a10b–a10c checks then the counter (#104b); a11 corrected (#105); "NO KNOWN PHOTOGRAPH"
  (#108–109); e05 and the single question card (#112–113).
- SubscribeTag: end screen only. Click map and wind rules fixed in one place (devices table = sound list).

---

## Shots

`[P→m]` marks a written pause ([BEAT]/[HOLD]/[PAUSE]) and the motion that carries it.

### 1. Cold open (0:00–0:40), 2–4 s per shot
| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0:00 | c05a "The captain is half sucked out of the aeroplane, I understand." | 3.5 | G+AI | **Orchestrator, 15 Dec: not on black.** The card rides over a dim, darkened RECONSTRUCTION of the cockpit from behind the right seat (the co-pilot's shoulder and hand on the controls, the empty left seat, bright sky in the open frame, papers blowing), so the first frame is a picture, not text. Wind roar and radio hiss, no music. RadioCall card over it: speaker `SPEEDBIRD 5390`, stamp `SUNDAY · 08:45`; line 1 appears word by word with the voice; small type under it "Official radio transcript, 10 June 1990" | waveform twitches with the hiss; words in time; the clip behind drifts | RadioCall (verbatim from S2 App A, "er" removed; `background: "none"`) over AI_CLIP_05_SEAT_EMPTY darkened to ~25 % (flash-forward; callback at #31) | **Reconstruction** (small, from frame 1) |
| 2 | 0:03.5 | c05b "I believe he is dead." | 3.5 | G | Same card: line 2 lands alone under line 1; the waveform flattens; 1 s held on the words; the straps keep whipping behind | words in time; slow 3 % push on the card | RadioCall over AI_CLIP_05 (same placement) | Reconstruction |
| 3 | 0:07 | c04a "The man speaking is a co-pilot." | 2.5 | R | Hard cut to bright sky: from above and behind, the nose of a T-tail twin-jet over hazy fields; a small dark shape across the cockpit roof that the eye finds a second late | chase drift, slight shake | AI_CLIP_01_CAPTAIN_ROOF (flash-forward; callback at #32) | **Reconstruction** (held through #3–8) |
| 4 | 0:09.5 | c04b "He is alone at the controls of a passenger jet." | 2.5 | R | Inside, from behind the right seat: one right hand on the two throttle levers, the sky white beyond; the seat to the left is out of focus | handheld | AI_CLIP_06_THROTTLES (first 3 s, calm; flash-forward; callback at #37) | Reconstruction |
| 5 | 0:12 | c06a "His captain is halfway out through the windscreen opening." | 2.5 | R | Back to the above-behind view, punched in: the uniformed figure on his back across the roof, head toward the tail, two shirt-sleeved arms reaching out of the empty window frame toward him | punch-in cut, drift | AI_CLIP_01 (second section) | Reconstruction |
| 6 | 0:14.5 | c06b "The cabin crew are holding on to him." | 2.5 | R | Inside, from behind: forearms locked round a man's waist at an empty frame full of sky; papers stream past the lens | handheld shake | AI_CLIP_02_CAPTAIN_INSIDE (flash-forward; callback at #36) | Reconstruction |
| 7 | 0:17 | c08a "They think they are holding a dead man." [PAUSE] | 3.5 | R | Close: two hands gripping a pair of ankles at the bottom of the empty frame; trouser cloth snapping. `[P→m]` in the pause the knuckles tighten | locked-off, cloth moves | AI_CLIP_07_ANKLES (flash-forward; callback at #83) | Reconstruction |
| 8 | 0:20.5 | c08b "They do not let go." | 2 | R | Same placement: the hands re-grip once. On the last word: hard cut, wind cut dead, 0.5 s of black, one torque click | re-grip; cut | AI_CLIP_07 (same placement) | Reconstruction |
| 9 | 0:22.5 | [DROP TO SILENCE] c01a "But this did not begin in the sky." | 3 | H | Silence. The real AAIB bolt-head photograph, whole frame, graded cool, no borders | slow push 2 % | M01 (use 1 of 3) | No |
| 10 | 0:25.5 | c01b "It began with a bolt." | 2.5 | H | Same photograph, cut tighter to one head: the thin "New 8 UNC" head sitting deep in its countersink | slow push | M01 (same placement) | No |
| 11 | 0:28 | c02 "Two-thirds of a millimetre too thin." | 3 | H | Same crop: a thin amber ring traces the empty countersink round the head; `0.66 mm` in small type beside it | ring draws 0.6 s, hold 2.4 | M01 (same placement) + RG label | No |
| 12 | 0:31 | c03a "Eighty-four of them…" | 2 | G | Front outline of a windscreen in white line on navy with all 90 bolt positions drawn; 84 of them light amber in a fast stagger; one click on the 84th. The other six (one group at the outboard corner) are already there as a muted grey set: present bolts, never empty holes (identified at #58) | dots 1.4 s | RG_NINETY (state C) | No |
| 13 | 0:33 | c03b "…were holding the window in front of the captain." | 3 | G | Pull back: the outline becomes the left windscreen of the One-Eleven nose drawing, the left seat drawn faintly behind it; 84 amber + 6 muted hold; on the cut the music pulse comes in | pull-back 1 s, hold 2 | RG_NINETY (state C → 0) | No |

### Promise (0:36–0:54)
| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 14 | 0:36 | p01 "Eighty-seven people…" | 4.5 | G | Side silhouette of a One-Eleven (rear engines, T-tail) fills with 87 small dots, row by row: `87 ON BOARD` | fill 1.8 s, hold 2.7 | RG_87 | No |
| 15 | 0:40.5 | p02 "…a co-pilot heading for a runway he does not know." | 5.5 | H | Southampton Airport runway, low and long, graded morning; caption "Southampton Airport (later photo)" | slow push down the runway | M08 (1/2) | No |
| 16 | 0:46 | p03 "This is the story of British Airways Flight 5390. And of one warning that might have stopped it. [PAUSE] It was given. Once." [HOLD 2] | 8 | G | Title card `DECISION ALTITUDE · BRITISH AIRWAYS 5390 · 10 JUNE 1990` lands on "This is the story of…"; on "one warning" a single redacted line (black bar on paper: the warning, not yet readable) slides up under it. `[P→m]` the bar pulses once with the click on "It was given"; the HOLD rides a slow push into the bar | title 0.8 s; bar 0.6 s; push | `Ep04/Cards04` `TitleCard04` pattern + RG_SENTENCE | No |

### 2. An ordinary Sunday · "Straps off" (0:58–1:58)
| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 17 | 0:58 | chapter card + s01 "Sunday, the tenth of June, 1990. Birmingham, England." | 6 | H | ChapterCard "Straps off" (2 s) → G-BJRT at Birmingham in British Airways colours; place stamp top-left `BIRMINGHAM · SUNDAY 10 JUNE 1990`; caption "G-BJRT at Birmingham, 1989" | parallax: aircraft layer slides over sky | `ChapterCard` + M02 (1/2) | No |
| 18 | 1:04 | s02 "…going to Málaga, on the Spanish coast. Eighty-one passengers." | 7 | G | RouteMap, dark relief: Birmingham → a long arrow south off the map edge `MÁLAGA`; chip `81 PASSENGERS` | line draws 1.5 s, hold 3 | `RouteMap` (RG_ROUTE state 1) | No |
| 19 | 1:11 | s03–s04 the captain; the co-pilot | 11 | H | A real One-Eleven flight deck (museum aircraft), no people in it. On s03 the left seat lifts out in light: `TIM LANCASTER · captain · 42 · 11,000 hours`; on s04 the right seat: `ALASTAIR ATCHISON · co-pilot · 39`. Caption "a BAC One-Eleven flight deck (museum aircraft)" | slow push; seat glows swap | M06 (1/2) + RG text | No |
| 20 | 1:22 | s05 "At twenty past eight, Atchison flies the take-off…" | 5 | H | Birmingham Airport in 1989 (apron, airliners); small clock `08:20` | slow pan right | M04 (1/1) | No |
| 21 | 1:27 | s06–s07 shoulder straps off; "This is allowed. The investigators would call it 'quite in order'." | 9 | R+G | Bright climb light in a 1990-era cockpit, from behind the left seat: a hand presses the release bar on the harness buckle, the shoulder straps slide back over the seat; the hand eases the lap strap. On s07 a punchline: "quite in order" · AAIB report | slow push | AI_CLIP_03_HARNESS (1/1) + `QuoteCard` | **Reconstruction** · attribution |
| 22 | 1:36 | s08 "Behind the cockpit door… Nigel Ogden… breakfast" | 5 | G | First RG_FLIGHTDECK: the two seats lit, the door, the galley beyond; a dot behind the door `NIGEL OGDEN · steward` | plan draws 1 s, dot 0.5, hold 3 | RG_FLIGHTDECK (state 1) | No |
| 23 | 1:41 | s09 "The aircraft is not new. But one part of it is." | 5 | H | G-BJRT in 1984, British Caledonian colours, at Gatwick; caption "G-BJRT in 1984, before British Airways" (shows it is not new through an earlier livery; no build year on screen) | slow push | M03 (1/1) | No |
| 24 | 1:46 | s10 the left windscreen, fitted two nights ago | 6 | G | Line drawing of the One-Eleven nose, three-quarter; the left windscreen alone fills with light: `REPLACED 27 HOURS EARLIER · FIRST FLIGHT` | trace 1.2 s, glow, hold 3 | RG_NINETY (state 0) | No |
| 25 | 1:52 | s11 "There is no known film of what happens next." | 3 | G | Black; the channel's `RECONSTRUCTION` tag appears in its corner, alone, so viewers learn what it means | tag fades in | `Ep02/Cards` `ReconstructionTag` | No |
| 26 | 1:55 | s12 "…a reconstruction. Every word on the radio is real." | 5 | H | The real ATC transcript, first page (Appendix A), paper-white on dark; "Mayday mayday" highlighted as the narrator says "real" | slow scroll up | M10-A (transcript p1) | No |

### 3. The bang · "It's a bomb" (2:00–3:36) · HUD on
| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 27 | 2:00 | chapter card + x01a "Thirteen minutes after take-off…" | 4 | H | ChapterCard "It's a bomb" (1.5 s) → Didcot Power Station, 1988, haze; caption "Didcot, 1988" | slow push | `ChapterCard` + M05 (1/1) | No |
| 28 | 2:04 | x01b "…climbing through five thousand metres, above the town of Didcot." | 5 | G | RouteMap: Birmingham → aircraft icon climbing south to Didcot; HUD on `08:33 · 17,300 FT` | line 1.5 s, hold 3 | RG_ROUTE (state 2) + RG_HUD | No |
| 29 | 2:09 | [STING] x02–x04 "A bang… white mist… 'My God, it's a bomb.' It is not a bomb. The windscreen has gone." | 10 | R+G | Cabin from the front galley looking back, passengers only as the backs of heads; in one frame thick white mist fills everything, papers fly forward. On x03 a punchline over the darkened mist: "My God, it's a bomb" · Nigel Ogden (small, "later interview") | locked-off then shake; quote fades in/out | AI_CLIP_04_MIST (1/1) + `QuoteCard` | **Reconstruction** · attribution |
| 30 | 2:19 | x05–x06 "The cabin pressure is gone in just over one second." "…a force of more than two tonnes." | 8 | G | Side cut of the cockpit and cabin: air streams out of the windscreen opening; StopwatchCard-style readout stops at `1.1–1.5 s`; then one thick arrow drives into the empty seat outline: `≈ 2.4 TONNES` | stream 1 s; stopwatch 1.5; arrow 1, hold 2.5 | RG_DECOMP (`Stats` `StopwatchCard` pattern) | No |
| 30b | 2:27 | c07 "Outside, the air is about minus seventeen degrees." | 3 | S+G | Sunlit cloud tops from high altitude, hard, bright and cold; a small label for this shot only: `−17 °C · REPORTED AT 18,000 FT` (S1 1.7: the met figure is for 18,000 ft, not the aircraft's height) | slow drift; the reading types on | free stock (illustrative) + RG_HUD | No |
| 31 | 2:27 | [BEAT 1] x07 "His seat is empty." | 4 | R | The left pilot seat, empty; released harness straps whipping; the windscreen in front is a frame of white sky; mist streaming out through it. `[P→m]` straps whip through the beat | handheld shake | AI_CLIP_05_SEAT_EMPTY (1/1) | **Reconstruction** |
| 32 | 2:31 | x08 "…gone out through the opening… bent him back across the roof." | 6 | R | The cold-open shot, now full length: from above and behind, the nose in bright sky over hazy fields; the small figure in a dark uniform pressed on his back across the cockpit roof, arms trailing back, head turned away toward the tail | chase drift | AI_CLIP_01_CAPTAIN_ROOF (callback of #3, #5) | **Reconstruction** |
| 33 | 2:37 | x09 "Only his legs are still inside. It seems they caught against the control column." | 5 | G | Side cutaway of the nose: a plain pictogram figure bent back over the roof; inside, the right leg between the control column and the cockpit coaming, the left leg against the seat cushion (S1 1.1), drawn soft, no hard "pinned" mark; small tag `as found by the second steward` | draw 1.2 s, hold 3 | RG_SIDECUT (state 1) | attribution tag |
| 34 | 2:42 | x10 "that column goes forward, probably pushed by his body"; nose drops; rolls right; autopilot off | 8 | G | Attitude graphic: the column icon tips forward; aircraft icon pitches `6° DOWN`, banks `25° RIGHT`, a lamp `AUTOPILOT OFF` flashes | three builds, 1 s each, hold 2.5 | RG_ATTITUDE | No |
| 35 | 2:50 | x11 "The cockpit door breaks away and falls across the radio panel between the seats." | 5 | G | RG_FLIGHTDECK: the door rectangle tears loose and swings down across the radio panel (the radio and navigation console) between the seats; that panel is labelled `RADIO / NAVIGATION CONSOLE` | swing 0.8 s, hold 3 | RG_FLIGHTDECK (state 2) | No |
| 36 | 2:55 | x12 Ogden jumps over the column, "grabbed him around the waist" | 7 | R+G | The cold-open interior shot, full: forearms locked round the waist at the empty frame; punchline "grabbed him around the waist" · Nigel Ogden | handheld | AI_CLIP_02_CAPTAIN_INSIDE (callback of #6) + `QuoteCard` | **Reconstruction** · attribution |
| 37 | 3:02 | x13–x14 "He closes the throttles and takes the aircraft down, fast."; leaves the mask | 10 | R | From behind the right seat: a right hand pulls both throttle levers fully back; the horizon tilts as the nose goes down; papers fly from the left. The shot ends on the oxygen mask hanging in its holder beside him, swinging, untouched. HUD counts down | handheld; horizon move | AI_CLIP_06_THROTTLES (callback of #4: the full take) | **Reconstruction** |
| 38 | 3:12 | x15 Mayday; London answers; [PAUSE] "He cannot hear a word." | 7 | G | RadioCall: "Mayday mayday… London, this is the Speedbird five three nine zero" appears; London's reply "mayday acknowledged" appears below in grey. `[P→m]` on the pause the reply's letters are torn sideways by the wind sound and blow off the card | words in time; letters scatter 1.2 s | RadioCall (S2 App A) | No |
| 39 | 3:19 | x16 "Through the side window, the stewards can see their captain. They pull." | 6 | R | From inside, the small side window: a blurred shape of shirt cloth and an arm flattened against the outside of the glass, wholly out of focus; two hands inside reach to the frame and pull | slow rack, never sharp | AI_CLIP_08_SIDE_WINDOW (1/1) | **Reconstruction** |
| 40 | 3:25 | x17 "Nobody in that cockpit knows why the window left." | 4 | G | Front view of the empty windscreen frame drawn in white; 90 empty holes; one small bolt still in the frame: `1 BOLT LEFT` (S1 1.3) | holes dot in 1 s, bolt pulses, hold 2.5 | RG_NINETY (state E) | No |
| 41 | 3:29 | x18 "…twenty-seven hours behind them… [PAUSE] It begins with a man trying to help." | 7 | G | The HUD jumps to centre; the clock spins backwards from `SUN 08:35` through the night to `SAT 04:00` on a timeline bar `27 HOURS`; altitude blanks. `[P→m]` the spin fills the pause; on "a man trying to help" the hangar clip fades up behind | spin 2.5 s; fade | RG_27H (state 1) | No |

[MIDROLL]

### 4. The night shift · "They're 8Ds" (3:36–6:40) · no HUD; small clock stamps only
| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 42 | 3:36 | n01–n02 the engineer: RAF and BA; "His record is described as exemplary. The report never names him, and neither will we." | 12 | R+G | Night, a dry neutral apron under sodium lights (no wet ground, no rain: the weather that night is not established; S1 1.17.4.1); push toward a hangar with its doors partly open, the nose of a T-tail jet just inside. Stamp `BIRMINGHAM · FRIDAY NIGHT, 8 JUNE 1990`. On n02 one word, quoted: "exemplary" · AAIB report | slow push across the apron | AI_CLIP_09_HANGAR_NIGHT (1/1) + `QuoteCard` | **Reconstruction** |
| 43 | 3:48 | n03 "This is his first night shift in about five weeks." | 5 | H | The real 35-day shift chart (Appendix C), dark grade; one night bar lights amber | slow push; bar glow | M10-C (App C) | No |
| 44 | 3:53 | n04 "Two of his engineers are away tonight. So he comes in early, and works through his meal break." | 5 | G | Roster: five small figures, two empty outlines greyed; two chips beside the manager: `IN EARLY` · `NO MEAL BREAK` | outlines grey 0.8 s, chips 0.6, hold 2.5 | RG_ROSTER (state 1) | No |
| 45 | — | *(retired in v3: n05–n06 cut)* | — | — | — | — | — | — |
| 46 | 3:58 | n07 "Then there is one job left. A One-Eleven with a small patch of bubbling in its left windscreen." | 6 | H | The 1989 photo of G-BJRT again, cropped to the nose; a soft circle at the bottom corner of the left windscreen; punchline "darkening & bubbling" · the captain's defect report | push into the windscreen | M02 (2/2, ~3:00 after #17) | attribution |
| 47 | 4:04 | n08–n09 not needed tomorrow; the wash team at half past seven; last week's team "was not used" | 11 | G | RG_27H strip, Saturday side: `SAT · NOT NEEDED` on the aircraft row; a marker `07:30 WASH TEAM`; a faint ghost marker behind it `last week: not used` | markers drop in, hold 3 | RG_27H (state 2) | No |
| 48 | 4:15 | n10 "Nobody asks him to. He decides…" [BEAT 1] | 5 | G | Roster again: the manager figure steps out of the "shift manager" box and walks to the aircraft icon; the box stays empty. `[P→m]` the walk carries the beat | walk 1.5 s | RG_ROSTER (state 2) | No |
| 49 | 4:20 | n11 "It is about four o'clock. He looks at the manual, briefly. It seems a simple job." | 4.5 | G | The windscreen outline from the front, empty; clock chip `~04:00`; a plain manual-page icon flicks open and shut beside it in under a second | clock ticks in; page flick; hold 2.5 | RG_NINETY (state 1a) | No |
| 49b | 4:24.5 | n11b "The parts catalogue would give him the right bolt. He does not open it." | 5 | G | A plain drawn microfiche reader (the catalogue was on microfiche: S1 1.17.4.2b), its screen dark and unlit; for one second a ghost of the fiche frame shows `A211-8D` in the reader's window, then fades back to dark. Nothing switches on | ghost 1 s in/out; hold 2.5 on the dark screen | RG_FICHE | No |
| 49c | 4:29.5 | n12 "Ninety bolts hold the old windscreen. Some are worn. He will fit new ones." | 5.5 | G | Back to the windscreen outline: 90 small white dots appear round the frame, a counter runs to `90`; a few dots flicker grey (worn) | dots stagger in 2 s, hold 3 | RG_NINETY (state 1) | No |
| 50 | 4:30 | n13 "So he takes one old bolt to the stores, and finds its match in a drawer." | 7 | G | Airfield plan traced from Appendix B (runway, International Pier west, hangar east) draws in; a bolt icon moves from the aircraft in the hangar bay to the manned store beside it (2.5 s) → the three-bolt build begins on paper-dark ground: the first head, cut from the real photograph, slides in: `THE OLD ONE`, small under it `A211-7D` | plan 1 s, bolt 1 s; head slides 0.8 s, hold 2.5 | RG_AIRFIELD (state 2) → RG_THREE_BOLTS (state 1) | No |
| 51 | 4:37 | [DROP MUSIC] n14–n15 "The storeman has been in the job for about sixteen years." "And he tells the engineer that this windscreen takes a different bolt." | 11 | R+G | Strip-lit parts store at night: a counter, a beige terminal with a green screen, a tall carousel of small drawers behind. Two men seen chest to waist, faces out of frame: one holds out an open palm with one small bolt. On n15 the redacted bar from p03 burns away to: "They're 8Ds in that windscreen" (small: "words to the effect" · investigators' psychologist) | locked-off, then a slow push to the bolt in the palm | AI_CLIP_10_STORE_COUNTER (push section; callback at #104b) + RG_SENTENCE (payoff) | **Reconstruction** · attribution |
| 51b | 4:48 | n16 "He is right." [HOLD 1.5] | 4.5 | G | Back to the three-bolt build: the second head slides in beside the first: `THE RIGHT ONE`, small under it `A211-8D`. `[P→m]` the hold rides the head settling and a slow push on the pair (same head width, as in the photo) | slide 0.8 s; push | RG_THREE_BOLTS (state 2) | No |
| 52 | 4:52 | n17 "The report records what happens next in five words. He 'did not press the point.'" | 6 | H | The real report page (para 1.17.4.2c), one line highlighted: "did not press the point" | push; highlight sweep | M10-R1 (report p. 1.17.4.2) | No |
| 53 | 4:58 | n18–n19 his reason: a windscreen that had flown four years, so he will copy it; "the old bolts were wrong too. A little too short. They had simply been wide enough to hold." | 12 | G | `OLD WINDSCREEN · 4 YEARS` chip; then side profiles in the build's words: `THE RIGHT ONE` (8D) and `THE OLD ONE` (7D), same width, the old one `0.1 in SHORTER` | chip 0.6; profiles 1.2; hold 3 | RG_BOLT_COMPARE (state C) | No |
| 54 | 5:10 | n20 "And the drawer of them is nearly empty. It should hold at least fifty. It holds four or five." | 5 | G | One drawer from above, nearly empty: four bolts rattle into a corner; two labels: `MINIMUM STOCK: 50` · `IN THE DRAWER: 4 or 5` (a minimum stock level, not a capacity: no 50 slots drawn) | bolts 0.8 s, labels 0.5 s each, hold 2.5 | RG_DRAWER | No |
| 55 | 5:15 | n21 he drives across the airfield to a second store with nobody in it | 6 | G | Airfield plan: a headlight dot drives from the hangar side across to the International Pier; a label `UNMANNED STORE` (route drawn "approx.") | drive 2 s, hold 3 | RG_AIRFIELD (state 3) | No |
| 56 | 5:21 | n22 "Faded labels, which he does not read. Poor light. No reading glasses." | 6 | R | An unmanned parts store beneath an airport pier: drawers with faded labels, poor light, his shadow falling across the drawers; a hand opens one drawer without the label being looked at. One picture per phrase: labels (close on the faded paper, passed over), light (the shadow across the drawers), glasses (the focus slips and the labels go soft) | drift in; focus slip on "No reading glasses" | AI_CLIP_11_PIER_CAROUSEL (1/1) | **Reconstruction** |
| 57 | 5:27 | n24 "By his own account, he holds the old bolt and a new one together, and rolls them between his fingers. They seem the same." | 6 | R | Extreme macro, yellow dim light: two small countersunk bolts held side by side between finger and thumb, rolled together; they look identical | macro drift | AI_CLIP_12_BOLTS_FINGERS (1/1) | Reconstruction (kept) |
| 57b | 5:33 | [BEAT 1] n24b "They are not. He meant to copy the old bolt. What he has picked up is a third kind." | 7 | G | The three-bolt build: `[P→m]` through the beat the third head slides in, amber, beside the other two: `THE ONE HE FITTED`, small under it `A211-8C`. Its head is visibly smaller than both: the photograph says it before the narrator does | slide 1 s (in the beat); hold 3 | RG_THREE_BOLTS (state 3) | No |
| 58 | 5:40 | n25 "Eighty-four go into the windscreen. The last six, at one corner, are old bolts put back." | 7 | G | The windscreen with all 90 positions drawn: 84 fill amber one by one, counter `84`, label `84 · THE ONE HE FITTED · TOO THIN`; on "the last six" the muted grey set at the outboard corner-post strip lights in its own colour (the same set seen at #12, never empty holes) with its label `6 · OLD BOLTS PUT BACK · TOO SHORT` (S1 1.17.4.2c, 3(a)(viii)). No other bolt type appears | dots flip 1.5 s; labels 0.5 s each; hold 2.5 | RG_NINETY (state 2) | No |
| 59 | 5:46 | n27 "They fit. They turn. They even seem to tighten." | 5 | G | Cutaway of one thin bolt in its anchor nut behind the frame: it fits (slides in), turns (threads engage), and on "seem to tighten" the torque-limiting screwdriver gives its click (motif, once). No dial, no needle: the screwdriver only clicks | three builds on the three phrases; hold 1.5 | RG_BOLT_NUT (state 1) | No |
| 59b | 5:51 | n26 "But each one is two-thirds of a millimetre too thin." | 4 | H | The real bolt photograph returns, cropped on the thin head, the gap round it marked `0.66 mm`. No click here (silence under the photo) | slow push | M01 (use 2 of 3; the two-use limit waived by the coordinator for this shot) | No |
| 59c | 5:55 | n28 "So they slip. On average, at less than a quarter of the force he has set." | 6 | G | Back in the cutaway: the bolt turns and the thin thread rides over the nut's thread (slips) instead of clamping; the click comes doubled and wrong. Three separate labels build: `MANUAL 15` · `SET 20` · `SLIPPED AT 4.7 (AVERAGE)`, unit `lbf in` once beneath | slip 2 s; labels 0.5 s each; hold 2.5 | RG_BOLT_NUT (state 2) | No |
| 60 | 6:01 | n29 stretched across the nose from a platform in the wrong place; left hand over the tool | 8 | R | Hangar at night, from behind and below: an engineer on a work platform set too far to the side of the nose, stretched across the nose outside the platform rail; right hand on the torque screwdriver, left hand holding the bit in its socket and hiding the bolt head; head turned to the glass, face unseen | slow push; small sway | AI_CLIP_13_NOSE_PLATFORM (1/1) | Reconstruction (kept) |
| 61 | 6:09 | n30 bolted on from the outside; cabin pressure pushes it off; nothing holds it but the bolts | 8 | G | Side section of the windscreen and frame: the screen sits on the outside of the frame; pressure arrows from the cabin push outward; the bolts glow as the only thing in the way: `CABIN` · `OUTSIDE` · `BOLTS ONLY`. *Trial extra (removable):* a 2 s second panel, a plug-type window fitted from inside, arrows pushing it into its frame | arrows pulse 1.5 s, hold 3 | RG_PRESSURE (+ trial `RG_PRESSURE_PLUG`) | No |
| 62 | 6:17 | [BEAT 1] n31 "Afterwards, he told a colleague that he had noticed one thing… the holes looked too big." n32 "He took it for the holes. Not the bolts." l01 "If that is right, he saw it. And he explained it." | 15 | G | Section through the window skin, drawn from the Appendix E photo: the correct head flush in its countersink, the thin head sunk with a ring of empty countersink. `[P→m]` the thin head sinks into place through the beat; tag bottom-right from n31: `as he later told a colleague`. On n31's second sentence a pencil-style label points at the ring: `HOLES TOO BIG`; on n32 the label slides from the hole to the bolt head and a second line appears: `BOLT TOO THIN`. On l01 the camera pushes in on the ring and the research label appears: "Investigators' psychologist, 1992" | sink 1 s; label; push | RG_COUNTERSINK | research label |
| 63 | 6:32 | n33 he signs it off himself; no second person looks; the rules do not ask for one | 7 | G | A technical-log entry recreated in type (wording as printed in the report): "Windscreen replaced." His signature scrawls on the line (no empty second-signature box drawn); a callout points to it: `NO DUPLICATE INSPECTION REQUIRED` (S1 1.17.1.3, 3(a)(xi)) | type-on 1.5 s, signature 1 s, hold 3 | RG_TECHLOG | No |

### The lens: the explanation (l01–l04, about 25 s; l01 rides the end of #62)
| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 64 | — | *(retired in v3: l02 folded into l03; its page moves to #65)* | — | — | — | — | — | — |
| 65 | 6:39 | l03 "The investigators' psychologist wrote down why. Once we are content with our picture of the world, we often need 'overwhelming contradictory evidence' before we will change it." | 11 | H+G | The real Appendix F first page, heading "PSYCHOLOGIST'S COMMENTS" (2.5 s, on "wrote down why") → lens card, two steps: `CONTENT WITH THE PICTURE` → punchline "overwhelming contradictory evidence" | push on the page; step 1, step 2, hold 3 | M10-F (App F p1) + `Ep04/Cards04` `LensSteps04` pattern | No |
| 66 | 6:50 | l04 "And he was working at night. Across several studies, the risk of an incident at work was about thirty per cent higher on night shifts than on morning shifts." | 9 | G | Two bars side by side on navy under a small heading `RISK OF AN INCIDENT AT WORK`: `MORNING SHIFTS` (white, height 100) and `NIGHT SHIFTS` (amber); the night bar grows past the morning one and the difference lights up: `+30 %`. Research label (bottom-left, small): "Folkard, Lombardi & Tucker, 2005". A general finding: no figure, no clock, nothing about this man on screen | morning bar 0.5 s; night bar grows 1.2 s on "thirty per cent"; hold 3 | RG_SHIFT_RISK | research label |

### The next night: story beat (l05–l08, 6:59–7:23)
| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 67 | 6:59 | l05–l06 the very next night; the correct bolts, fatter | 10 | R | Another hangar, another night: a clean cloth on a bench, a neat row of small countersunk bolts and a torque screwdriver; a hand picks one bolt up, turns it, pauses | slow push | AI_CLIP_14_NEXT_NIGHT (1/1) | **Reconstruction** |
| 68 | 7:09 | l07 "…the two aircraft must be different." | 5 | G | Two aircraft silhouettes side by side: `NIGHT 1` · `NIGHT 2`; a small `≠` appears between them (his explanation) | 1 s, hold 3 | RG_TWO_NIGHTS | No |
| 69 | 7:14 | [LOW] l08 "That night, the first aircraft was still on the ground. It would not fly until morning." [HOLD 2] | 7 | G | RG_27H: the stretch from Saturday night to Sunday morning glows on the aircraft's row, label `ON THE GROUND`; the clock runs forward across it. `[P→m]` the running clock carries the hold, stopping at `SUN 08:20 · TAKE-OFF` | glow; clock runs | RG_27H (state 3) | No |

[MIDROLL]

| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 70 | 7:23 | u01 "Sunday morning. Twenty-seven hours later. Five thousand metres." | 7 | G | No subscribe ask, no tag. The route map pulls out to Didcot; one stamp per phrase builds top-left: `SUNDAY MORNING` → `+27 HOURS` → the HUD snaps back on and the altitude counts up to `17,300 FT` with the clock `08:33` | map drift; stamps 0.5 s each; HUD count 1.5 s | RG_ROUTE + RG_HUD | No |

### 5. Holding on · "How do you read" (~7:30–10:00; row times kept from v2, ~5 s late) · HUD on (hidden under the full-frame radar and map)
| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 71 | 7:35 | chapter card + k01 "descending at more than six hundred kilometres an hour"; k02 "two and a half minutes to level out. He slows down. The autopilot is flying again." | 15 | G | ChapterCard "How do you read" (1.5 s) → descent profile: a line from `17,300` to `11,000 FT` with a running clock `08:33:00 → 08:35:28` and a speed chip `340 KT · 630 KM/H`; at the bottom the line flattens and `AUTOPILOT ON` lights | line draws with the clock; hold 3 | RG_DESCENT (`Ep04/Graphics` `AltitudeDrop` pattern) | No |
| 72 | 7:47 | k03 Ogden's arms failing, frozen, bruised against the frame | 6 | H | The museum flight deck again, cropped dark on the left windscreen frame and its metal edge; caption "a One-Eleven windscreen frame (museum aircraft)" | slow push onto the frame edge | M06 (2/2, ~6:30 after #19) | No |
| 73 | 7:56 | k04–k05 the purser hooks an arm through a seat harness; "a second steward takes Ogden's place. And before he can get a firm hold, the captain slides further out." | 9 | G | RG_FLIGHTDECK: the purser dot hooks to the jump-seat harness; the Ogden dot moves out, a new dot `No 2 STEWARD` moves in; the captain's marker at the frame shifts outward | dots move 2 s, hold 3 | RG_FLIGHTDECK (state 3) | No |
| 74 | 8:02 | [BEAT 1] k06 "A hand's length." | 4 | G | Side cutaway: the pictogram slides outward along a ruler; on screen `6 to 8 inches`. `[P→m]` the slide carries the beat | slide 1 s, hold 2.5 | RG_SIDECUT (state 2) | No |
| 75 | 8:09 | k07–k08 straps into the spare seat; takes the ankles; "He will hold them until after the aircraft has landed." | 8 | G | RG_FLIGHTDECK: the No 2 dot drops into the jump seat behind the left seat, a strap line closes; a line from it to the captain's legs; label `HOLDS THE ANKLES` | 1.5 s, hold 3 | RG_FLIGHTDECK (state 4) | No |
| 76 | 8:17 | k09–k10 "How do you read?" for about five minutes, nothing; the controller carries on | 14 | G | Full-frame radar-style sector display (HUD hidden; the graphic has its own clock `08:34 → 08:38`): the 5390 label in amber, and the real callsigns from the transcript moving on: BAW 218, DAN 231, BAL 224A, EIN 522, RYR 506, PAA 34. "HOW DO YOU READ" stacks up in grey, unanswered | labels drift; text stacks | RG_SECTOR (S2 App A) | No |
| 77 | 8:31 | k11 "At about 08:38, Atchison can hear again. He asks for the nearest airfield." | 6 | G | RadioCall, stamp `ABOUT 08:39` (his request is timed 0739 UTC): "requesting radar assistance please for the nearest airfield" | words in time, hold 2.5 | RadioCall | No |
| 78 | 8:37 | k12–k13 London offers Southampton; he knows Gatwick and asks for it; "Then he takes Southampton." | 9 | G | RouteMap: the aircraft south of Didcot; two dashed options, Gatwick (east) and Southampton (south); chip "I am familiar with Gatwick"; on k13 the Southampton line goes solid | dashed lines 1 s; choice; hold 3 | RG_ROUTE (state 3) + RadioCall chip | No |
| 79 | 8:46 | d02 "And he tells its controller: 'I am not familiar with Southampton.'" | 6 | G | RadioCall, stamp `08:44`, over darkened haze; HUD `08:44:30 · ~6,000 FT` | words in time, hold 2.5 | RadioCall + RG_HUD | No |
| 80 | 8:52 | [DROP MUSIC] k15–k16 "Is the pressure the only problem?" "Negative, sir. The captain is half sucked out of the aeroplane, I understand. I believe he is dead." [HOLD 2] | 13 | H+G | The real transcript page with the 0745:30 exchange; the Southampton question highlights first, then the co-pilot's line; RadioCall words over it; HUD `08:45:30`. `[P→m]` slow push and the highlight sweep carry the hold | push; two highlights | M10-A2 (transcript, 0745 page) + RadioCall | No |
| 81 | 9:05 | k17 "It is twelve minutes since the bang. This is the first time he has said it on the radio." | 5 | G | A clock arc from `08:33` to `08:45`: `12 MIN` | arc 1 s, hold 3 | RG_ARC (state 1) | No |

[MIDROLL]

| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 82 | 9:30 | k18 "…each decided, on their own, that his survival was 'highly improbable'." | 7 | H | The real report page, para 1.15: "survival was highly improbable" highlighted as the narrator quotes it | push; highlight | M10-R2 (report p. 1.15) | No |
| 83 | 9:37 | k19 "Their arms are giving out." | 4 | R | The ankles shot, full: hands locked on the ankles at the edge of the empty frame, the holder strapped in (belt webbing in frame), sky beyond; the hands re-grip once | locked-off | AI_CLIP_07_ANKLES (callback of #7–8, section 1) | **Reconstruction** |
| 84 | 9:41 | **[VERIFY S15]** k20 "Fifteen years later, Ogden remembered one of the others saying: 'We're going to have to let him go.'" k21 "And he remembered his answer. 'I'll never do that.'" | 9 | G | Two quote cards in turn over the ankles shot darkened to 30 %: "We're going to have to let him go." then "I'll never do that." Tag under both: `NIGEL OGDEN · 2005 INTERVIEW · HIS LATER RECOLLECTION`. **Do not render until the creator confirms both quotes word for word.** *Fallback if S15 is not confirmed (script fallback lines):* the v3 card, a plan view of the One-Eleven with wing and rear engines outlined faintly, tag `a later TV account · not in the official report` | card 1 in 0.5 s, hold 2.5; card 2 in 0.5 s, hold 2.5 | `Quote04` ×2 + `Tag04` over #83 (fallback: RG_REASON state 1 + `Tag04`) | disputed tag (his recollection) |
| 84b | 9:50 | k22 "None of this is in the official report. The report records what they believed. And what they did." [HOLD 1.5] | 6 | G | The quote cards clear; on navy, under `OFFICIAL REPORT`, two short lines build: `WHAT THEY BELIEVED` · `WHAT THEY DID`. `[P→m]` the hold rides a slow push as the second line settles | lines 1 s each; push | RG_REASON (state 2) | No |
| 84c | 9:56 | k20x "They keep holding." | 3.5 | R | Back on the ankles: the hands still holding, nothing else moving but the cloth in the wind | locked-off | AI_CLIP_07_ANKLES (same callback, section 2) | Reconstruction |
| 85 | 9:59.5 | [BEAT 1.5] k23 "…towards a runway he does not know." | 7 | G | RouteMap: the aircraft icon moves on toward Southampton; HUD `08:46 · 5,500 FT`. `[P→m]` the moving icon carries the beat | icon moves | RG_ROUTE (state 4) + RG_HUD | No |

### 6. Southampton · "All the help I can get" (10:05–11:39) · HUD on, falling all the way
| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 86 | 10:05 | chapter card + k14 "He asks for a runway of two and a half kilometres. Southampton can offer one point eight. And the aircraft is more than a tonne over its landing weight." "That is acceptable." [HOLD 1.5] | 14 | G | ChapterCard "All the help I can get" (1.5 s) → two runways to scale, one above the other: `ASKED FOR 2,500 m` and `SOUTHAMPTON 1,800 m`; a weight chip `+1,265 kg OVER LANDING WEIGHT`. Then the RadioCall chip "That is acceptable." (stamp `08:46:30`). `[P→m]` during the hold a small aircraft icon rolls down the short runway and stops near its end | bars 1.2 s; chip; icon roll | `ChapterCard` + RG_RUNWAYS + RadioCall chip | No |
| 87 | 10:19 | d01 "The Southampton controller turns him gently, a few degrees at a time." | 8 | H+G | Southampton Airport control tower, caption "Southampton Airport tower (later photo)" (3 s) → approach plan of Southampton (runway 02, coast): the aircraft icon makes small heading changes; HUD `08:47 · 3,850 FT` | slow push; icon turns; hold 2.5 | M09 (1/1) + RG_APPROACH (state 1) + RG_HUD | No |
| 88 | 10:27 | [DROP MUSIC] d06 "The aircraft comes down through about nine hundred metres." | 4 | S+G | Haze thinning over green land, warm sun; the HUD altitude falls from `3,850` and slows as it reaches `~3,000 FT` (clock `~08:47`) | slow descent drift; HUD counts down | free stock (illustrative) + RG_HUD | No |
| 89 | 10:31 | [BEAT 2] d07 "And in the steward's hands, something moves." [HOLD 2] d08 "The captain is kicking his legs." d09 "considerably reassured" | 12 | R+G | The ankles again, lower and warmer light (a separate take). `[P→m]` the BEAT: still hands, cloth fluttering, the HUD sitting at `~3,000 FT`; on "something moves" the feet jerk; the HOLD: they kick twice and the hands grip harder, the HUD begins to fall again. On d09 a punchline: "considerably reassured" · AAIB report | locked-off; movement on cue | AI_CLIP_15_KICK (1/1) + `QuoteCard` + RG_HUD | **Reconstruction** |
| 90 | 10:45 | d10 "They still have to land." d03 "Atchison lowers the landing gear. Sets the flaps. Everything comes from memory." | 7 | G | On "lowers the landing gear" three gear lamps go green one by one; on "sets the flaps" a flap readout steps to `45`; label `3 GREENS · FLAPS 45` (his words on the radio, 08:48); HUD `08:48 · 1,800 FT` | lamps 1.5 s, hold 3 | RG_GEARFLAP + RG_HUD | No |
| 91 | 10:52 | d12 "A short runway. A heavy aircraft. And no second pilot beside him to check a single decision." | 6 | H+G | The Southampton runway photo again (second use, ~10 min after #15); three labels drop in with the three phrases: `1,723 m` · `+1,265 kg` · `NO SECOND PILOT` | labels 0.4 s each, hold 2.5 | M08 (2/2) + RG labels | No |
| 92 | 10:58 | [DROP MUSIC] d04 "Talk me down all the way. I need all the help I can get." [HOLD 1.5] | 7.5 | G | Music out, radio crackle. RadioCall, stamp `ABOUT 08:50`, over darkened haze; HUD `1,500 FT`. `[P→m]` on the hold the card slides away to the radar-style approach plan, where the first range ring closes in toward the runway | words in time; ring closing 1.5 s | RadioCall + RG_APPROACH (state 2) + RG_HUD | No |
| 93 | 11:05 | d05 "Seven miles." | 2.5 | G | Approach plan: the `7 NM` ring locks on the aircraft icon; one low music pulse | ring 0.4 s | RG_APPROACH (state 2a) + RG_HUD | No |
| 93b | 11:07.5 | d05b "Five." | 2.5 | G | `5 NM` ring locks; the icon nearer the runway; pulse | ring 0.4 s | RG_APPROACH (state 2b) + RG_HUD | No |
| 93c | 11:10 | d05c "Four." | 3 | G | `4 NM` ring locks; HUD `1,250 FT`; pulse | ring 0.4 s, hold | RG_APPROACH (state 2c) + RG_HUD | No |
| 94 | 11:13 | d11 "Three miles. [BEAT 1] He can see the runway." [HOLD 2: no words] | 9 | R | From low behind the left seat, through the open window frame (no glass): hazy fields and, small and far ahead, the runway; the captain's trousered legs at the lower edge of the frame, held at the ankles. `[P→m]` the beat and the wordless hold are carried by the runway growing in the frame; HUD `08:52:30 · 950 FT` and falling; wind, then the first tyre sound bleeds in | slow approach, slight shake | AI_CLIP_18_RUNWAY_FRAME (1/1) | **Reconstruction** |
| 95 | 11:22 | [ROOM: tyres] d13 "The wheels touch. The aircraft stops on the runway." | 7 | R | Long lens from the side: a T-tail twin-jet touches down, tyre smoke, engines roaring in reverse, it slows to a stop; the cockpit too far away to see detail; HUD `~08:55 · 0 FT`, then the wind bed ends: first quiet | tracking pan | AI_CLIP_16_LANDING (1/1) | **Reconstruction** |
| 96 | 11:29 | d14–d15 "Twenty-two minutes after the window left." "The controller tells him: 'Fantastic approach.'" [HOLD 2.5] | 10 | G | Over the landing clip's tail (aircraft stopped, heat haze): clock arc `08:33 → 08:55 · 22 MIN`, then RadioCall "Fantastic approach." `[P→m]` HUD fades out and the haze shimmers through the hold | arc 1 s; words; slow push | RG_ARC (state 2) + RadioCall over #95 tail | No |

[MIDROLL]

### 7. Afterwards · "Not a one-off" (11:42–13:24)
| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 97 | 11:42 | chapter card + a01 "Firefighters brought Tim Lancaster back in through the window frame." | 6 | R (trial) / G | ChapterCard "Not a one-off" → *trial* AI: wide and distant, fire engines at the nose of a stopped jet, small figures on a platform at the cockpit window, passengers on far airstairs. *Fallback:* RG_SIDECUT with an arrow from the roof back in through the window frame: `BACK IN THROUGH THE WINDOW FRAME` | slow push | AI_CLIP_T1_FIRE_CREW (trial) or RG_SIDECUT (state 3) | Reconstruction (if AI) |
| 98 | 11:48 | a02 "He came round as they lifted him. By one later account, his first words were: 'I want to eat.'" a03 on his back against the roof, he could breathe | 12 | S+G | White light through haze, out of focus, slowly sharpening. On a02's second sentence a small quote card: "I want to eat." · tag `as later told` (S7; not in the AAIB report). On a03 a second card (paraphrase, no quote marks): `on his back against the roof · he could breathe` · his account, in the AAIB report | fade up from white 2 s; card, swap to card | free stock (illustrative) + `Quote04` + `Card04` | attribution · disputed tag |
| 99 | 12:00 | a04 broken bones, frostbite; five months later flying again | 6 | G | Two chips: `FRACTURES · FROSTBITE` (S1 1.1), then `RETURNED TO FLYING · NOVEMBER 1990`; tag `press reports` **[fact-check S7 before render]** | chips 0.6 s each, hold 2.5 | `Card04` + `Tag04` | disputed tag (until fact-checked) |
| 100 | 12:04 | a05 the windscreen found in the countryside; eleven bolts still in it | 7 | G | RouteMap close on Didcot: a pin `CHOLSEY`; the windscreen outline with `11` bolts lit. *Trial extra:* 3 s of a windscreen panel lying in long grass | pin 0.5; bolts 1 s; hold 3 | RG_ROUTE (state 5) + RG_NINETY (state F) (+ AI_CLIP_T2_FIELD) | No (Reconstruction if AI) |
| 101 | 12:11 | a06 "Investigators tried bolts of the same thin size in the same kind of nut. They slipped, again and again." | 7 | G | One simple torque scale in lbf in, no bars from different tests: marks build top to bottom: `MANUAL 15` · `SET 20` · then low on the scale `AVERAGE SLIP 4.7` and `MAXIMUM 12` (both from the combined tests of 8C bolts in the right kind of nut, S1 1.16.1) | marks 0.5 s each; hold 2.5 | RG_TORQUE_TESTS | No |
| 102 | 12:18 | a07 "Then the airlines checked other One-Elevens. Four were flying with wrong bolts in a windscreen." | 7 | G | A row of One-Eleven icons, a check mark passing along them; four flag amber: `2 BRITISH AIRWAYS · 2 ANOTHER AIRLINE` (no "thin" label: those were the short bolts) | flags 1.2 s, hold 3 | RG_FLEET | No |
| 103 | 12:25 | a08 "So the report did not treat this as one engineer's mistake on one bad night." a09 "his shortcuts were probably not new… his managers had never directly watched how a shift manager worked." | 13 | H+G | The real report cover, then three short lines build over it, darkened: `ONE MAN SIGNED OFF HIS OWN WORK` · `HIS PRACTICES WERE NOT A ONE-OFF` · `MANAGEMENT DID NOT DIRECTLY MONITOR HIS WORK` (S1 findings 3(a)(xiv) and the causal factors) | push; lines 1 s each; hold 3 | M10-R0 (cover) + RG_CAUSES | No |
| 104 | 12:38 | a10 an explanation for each mistake | 6 | G | Five cue chips from Appendix F (storeman's word · bolt match · deep heads · next night · no catalogue) each get a small stamp `MISSED CUE` | stamps 0.4 s each, hold 2.5 | RG_CUES | No |
| 104b | 12:44 | a10b "And for this job, the rules asked for no second inspection, and no pressure test on the ground." a10c "The first real test of that windscreen came in the air, with passengers on board." | 10 | G+R | On navy, three plain lines build with the words: `NO SECOND INSPECTION` · `NO PRESSURE TEST` (on a10b) · `FIRST TEST: IN THE AIR` (on a10c, amber). Then, for the last 2.5 s, a cut back to the store counter, the locked-off wide (two men chest to waist, the bolt in the open palm), no text over it: the image the Rewind will return to | lines 0.6 s each, hold 2.5; cut; very slow push | RG_CHECKS + AI_CLIP_10_STORE_COUNTER (callback of #51, locked-off section) | Reconstruction (on the counter) |
| 105 | 12:54 | a11 "Nigel Ogden went back to work. He later spoke of post-traumatic stress, and retired early, in 2001." | 7 | G | Plain lines over dark, nobody pictured: `NIGEL OGDEN` then `RETURNED TO WORK · LATER PTSD · EARLY RETIREMENT 2001`; tag `his later interviews` **[fact-check S6, S11]**. No SubscribeTag anywhere in the aftermath (end screen only) | fade, hold; tag slides in | `Card04` + `Tag04` | disputed tag |
| 106 | 13:00 | a12 Atchison commended by the Queen | 5 | H | The real London Gazette page (issue 52767), his entry highlighted | push; highlight | M11 (1/1) | No |
| 107 | 13:05 | a13 "He chose not to take part in the television programme… What we have of him are his words, in the transcript." | 7 | H | The real transcript's last page ("fantastic approach"), slow push across his lines | slow push | M10-A3 (transcript, last page) | No |
| 108 | 13:12 | a14–a15 "the picture you may have seen… It comes from that programme." | 6 | G | Black; an empty white photo frame, nothing inside it, labelled beneath `NO KNOWN PHOTOGRAPH`; on a15 a small tag: `the familiar image: from a 2005 TV programme` | frame draws 1 s; label; tag | RG_EMPTY_FRAME | No |
| 109 | 13:18 | a16 "No photograph of it is known. It happened anyway." | 6 | H | The empty frame (still labelled `NO KNOWN PHOTOGRAPH`) slides aside for the real report page, para 1.1: "where he had remained throughout the descent and landing" highlighted | push; highlight | M10-R3 (report p. 1.1) | No |

### Close · "Say it twice" (13:24–14:01)
| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 13:24 | [DROP MUSIC] chapter card + e01 "Two-thirds of a millimetre." | 5 | H | ChapterCard "Say it twice" → the AAIB bolt photo exactly as shot #9 | same slow push as #9 | M01 (use 3 of 3, ~7:30 after #59b) | No |
| 111 | 13:29 | e02 "So forget how you know this ends." [REWIND] | 5 | G | REWIND, 3 s, existing placements run backwards (not new uses): #95 landing → #83 ankles → #37 the descent → #29 the mist → #42 the hangar → #51 the counter → lands on the first frame of #112: a bolt in an open hand. Sound: tape rewind built from the wind bed and the click | 0.45 s per shot, chroma streaks | RG_REWIND (from `ShortsEp02/Short.tsx` flash-forward/rewind treatment) | Reconstruction |
| 112 | 13:34 | e03–e05 "You have worked in this store for sixteen years. The man in front of you runs the shift. He has thirty-three years of service. He is holding the wrong bolt. You have told him. He has decided. The job will carry his signature, not yours." | 15 | R | POV from behind the store counter: across it, a man in overalls seen from the chest down holds out his open palm, one small bolt in the middle of it; strip light hum; the carousel blurred behind him. Stamp `SAT 9 JUNE 1990 · ~04:00` | very slow push to the bolt | AI_CLIP_17_STORE_POV (1/1) | **Reconstruction** |
| 113 | 13:49 | [QUESTION] e06 "Do you say it again?" [BEAT 3] | 7 | R+G | Same placement: `[P→m]` during the beat the hand slowly closes around the bolt and lowers; one torque click, alone. Question card: "Do you say it again?" · small: "Tell us in the comments." (no other card) | hand closes; card | AI_CLIP_17 (same placement) + `Comment04` | Reconstruction |
| 114 | 13:56 | z01 next episode + subscribe (spoken) | 5 | G | 3 s preview of the next episode (TBD, free licence); no tag on screen (the subscribe element lives on the end screen) | — | next-episode preview | No |
| 115 | 14:01 | END SCREEN 20 s | 20 | G | Silent Subscribe slot + next-episode slot. No memorial card | — | end screen + `Extras` `SubscribeTag` (the film's only SubscribeTag) | No |

(Rows 116–118 are the three trial extras, judged in the first cut: `RG_PRESSURE_PLUG` (#61), AI_CLIP_T1 (#97), AI_CLIP_T2 (#100).)

**Line coverage check (v4 order):** c05 #1–2, c04 #3–4, c06 #5–6, c08 #7–8, c01–c03 #9–13 · p01–p03 #14–16 ·
s01–s12 #17–26 · x01–x06 #27–30, c07 #30b, x07–x18 #31–41 · n01–n04 #42–44, n07–n10 #46–48, n11 #49, n11b #49b,
n12 #49c, n13 #50, n14–n15 #51, n16 #51b, n17–n22 #52–56, n24 #57, n24b #57b, n25 #58, n27 #59, n26 #59b, n28 #59c, n29–n33 #60–63 · l01 #62, l03 #65,
l04–l08 #66–69 · u01 #70 · k01–k13 #71–78, d02 #79, k15–k17 #80–81, k18 #82, k19 #83, k20–k21 #84 [VERIFY S15], k22 #84b, k20x #84c, k23 #85 · k14 #86, d01 #87, d06–d09 #88–89,
d10 + d03 #90, d12 #91, d04 #92, d05 #93, d05b #93b, d05c #93c, d11 + hold #94, d13 #95, d14–d15 #96 · a01–a10 #97–104,
a10b–a10c #104b, a11–a16 #105–109 · e01–e06 #110–113 · z01 #114. Cut in v3 and no longer pictured: n05, n06, n23, l02.

**New-information check:** longest single placements are #62 (15 s, three builds), #71 (15 s, live line and clock),
#112 (15 s, a deliberate slow beat), #86 (14 s, runways then the rolling icon), #76 (14 s, labels moving). The cold open
runs six AI shots in a row (#3–8, 2–3.5 s each, four different clips and views): accepted there because each cut is a new
fact. Elsewhere never more than two AI shots in a row (#31–32, #36–37, #94–95), and every AI run is broken by a graphic
or a real page.

---

## Pause audit (rule 6)
| Script pause | Row | Carried by | Status |
| --- | --- | --- | --- |
| c08 [PAUSE] | #7 | knuckles tighten, cloth snaps | OK |
| [DROP TO SILENCE] before c01 | #8–9 | 0.5 s black with the click, then the slow push on the photo | OK |
| p03 [PAUSE] + [HOLD 2] | #16 | redacted bar pulses with the click; slow push | Fixed (script cue was a static title card) |
| x07 [BEAT 1] | #31 | harness straps whipping, mist streaming | OK |
| x15 [PAUSE] | #38 | London's reply letters blown off the card | Fixed (a radio card alone would be static) |
| x18 [PAUSE] | #41 | HUD clock spinning back 27 h | OK |
| n10 [BEAT 1] | #48 | manager figure walks out of his box | Fixed (script gives no picture) |
| n16 [HOLD 1.5] | #51b | the second head settles beside the first; slow push on the pair | OK |
| n24 → [BEAT 1] | #57b | the third head slides in during the beat | OK |
| n31 [BEAT 1] | #62 | the thin head sinks into the countersink (tag "as he later told a colleague" fades in) | OK |
| l08 [HOLD 2] | #69 | clock running across the "on the ground" stretch to Sunday 08:20 | Fixed (script gives no picture) |
| k06 [BEAT 1] | #74 | pictogram slides 6–8 in along the ruler | OK |
| k16 [HOLD 2] | #80 | slow push + highlight sweep on the real page; HUD seconds tick | Fixed (radio card alone would be static) |
| k22 [HOLD 1.5] | #84b | slow push as the second line settles | OK |
| k20x → [BEAT 1.5] | #85 | route icon moving on | OK |
| k14 [HOLD 1.5] (now in ch. 6) | #86 | aircraft icon rolls down the short runway | Fixed (script cue was a quote card) |
| d06 → [BEAT 2] | #89 | cloth flutter, still hands, HUD resting at ~3,000 ft (the kick must not start early) | OK, but the take must hold still for 2–3 s: reject takes that move early |
| d07 [HOLD 2] | #89 | the kicks; HUD starts falling again | OK |
| d04 [HOLD 1.5] | #92 | card slides off; the first range ring closes on the radar plan | Fixed (radio card alone would be static) |
| d11 [BEAT 1] + [HOLD 2], no words | #94 | the runway growing in the open frame; cloth in the wind; HUD falling | OK |
| d15 [HOLD 2.5] | #96 | heat haze over the stopped aircraft; HUD fade | OK |
| e06 [BEAT 3] | #113 | the hand closes round the bolt | OK |
No written pause is left over a still or a static card.

---

## AI clips (18 + 2 trial; 27 placements = 18 + 6 cold-open flash-forward placements of clips 05 (dim, behind the card), 01 (×2), 02, 06, 07 + the #84c second section of 07 + the #104b counter callback + the #84 darkened backdrop; plus the Rewind run; ≈3:25 on screen; no new clip added in v4)
Rules (playbook §4, CLAUDE.md, creator 14 Dec 2026): every prompt starts "Full-frame documentary footage, no border, no
on-screen text"; never "35mm" or any archive look (FilmLook adds the 1990 grade in the edit); emptiness described
positively; never "body"; real people only as anonymous figures (backs, hands, silhouettes, out of focus), faces never
visible; no logos, no readable airline names or registrations (aircraft in plain unmarked white-and-grey paint); no
blood, no injury. Each clip used once; the only repeats are the cold-open flash-forwards paid by the real moment
(05, 01, 02, 06, 07), the ankles callback split around the Ogden cards (#83, #84c), the counter callback at #104b (10, the image the close turns on) and the Rewind run (existing
placements reversed). Clip length = longest use + 1–2 s. Check every take frame by frame (faces, extra
figures, text, logos, period: no glass cockpits, no modern liveries, no phones) and log it in `flow/CLIP_REVIEW.md`.
**The captain outside (01, 02, 07, 08, 15, 18):** never the front three-quarter close view of the nose with the man hanging
out (that is the TV film's famous frame, S9); our views are from above-behind, from inside, from below at the ankles,
and through the side window as a blur. Reject any take where his face is visible or where he looks limp in a way that
reads as dead; reject any take with a mark on skin.

| ID | Rows | Length | Final prompt |
| --- | --- | --- | --- |
| AI_CLIP_01_CAPTAIN_ROOF | #3, #5 (flash-forward), #32 | 8 s | Full-frame documentary footage, no border, no on-screen text. Air-to-air view from slightly above and behind the left side of a 1960s-design British twin-jet airliner climbing through bright clear morning sky: two engines mounted on the rear fuselage, a high T-tail, plain white and grey paint with no markings. The left front cockpit windscreen panel is missing, leaving a dark empty rectangle. A small figure in a dark pilot's uniform is pressed on his back across the top of the cockpit roof just behind the empty window by the wind, arms trailing back toward the tail, head turned away from the camera, legs disappearing down through the window frame; two arms in white shirt sleeves reach up out of the empty frame toward him. His clothing ripples hard in the slipstream. The figure is small, about one tenth of the frame height; his face is not visible. Far below, hazy green English fields. Steady chase-plane camera with slight drift, warm sun from the right, crisp natural colour of the early 1990s. |
| AI_CLIP_02_CAPTAIN_INSIDE | #6 (flash-forward), #36 | 9 s | Full-frame documentary footage, no border, no on-screen text. Inside a cramped airliner cockpit of around 1990 with round analogue dials, camera low behind the left pilot seat looking forward. The left windscreen is gone: an empty frame filled with bright white-blue sky, wind roaring in. In the foreground two forearms in white shirt sleeves, seen from behind with the holder's head out of frame, are locked around the waist of a man whose upper half is outside through the window opening; only his dark uniform trousers and belt are inside the cockpit. Charts, papers and small debris stream past toward the camera; the control column shakes. No faces are visible anywhere. Handheld, shaking with the airflow, hard daylight. |
| AI_CLIP_03_HARNESS | #21 | 10 s | Full-frame documentary footage, no border, no on-screen text. Bright morning light in the cockpit of an airliner of around 1990 during a calm climb, seen from behind and slightly beside the left pilot seat. A pilot's hand presses the release bar on a four-point harness buckle at his lap; the two shoulder straps slide back off his shoulders over the top of the seat. Then the hand eases the lap strap a little looser. Only the hand, the white shirt shoulder and the seat back are visible; no face. Through the windscreen, blue sky and thin cloud below. Calm, slow push in, quiet. |
| AI_CLIP_04_MIST | #29 | 11 s | Full-frame documentary footage, no border, no on-screen text. Interior of a single-aisle airliner cabin of around 1990, seen from the front galley curtain looking back down the aisle; the passengers are seen only as the backs of heads above the seat backs; a meal trolley stands in the aisle. Calm for one second, then in an instant the whole cabin fills with thick white mist, napkins and papers fly forward toward the camera, the curtain whips, the trolley rattles. No faces visible, no logos, no readable text. Camera locked off, then shaking. |
| AI_CLIP_05_SEAT_EMPTY | #1–2 (flash-forward, darkened behind the radio card), #31 | 8 s | Full-frame documentary footage, no border, no on-screen text. The left pilot seat of an airliner cockpit of around 1990, seen from just behind and to the right: the seat is empty, its released shoulder harness straps whipping in a violent wind. The windscreen in front of it is an empty frame of white sky; white condensation mist streams out through the opening. A broken cockpit door panel lies across the radio and navigation console between the seats. At the right edge of the frame, the shoulder and one hand of the right-hand pilot on his controls, seen from behind, face not visible. The only other movement is wind, straps, mist and blowing papers. Handheld, shaking. |
| AI_CLIP_06_THROTTLES | #4 (flash-forward, first 3 s), #37 | 14 s | Full-frame documentary footage, no border, no on-screen text. Cockpit of an airliner of around 1990, from behind and to the right of the right-hand pilot seat: for the first three seconds a pilot's right hand rests on two throttle levers on the centre console, bright white sky beyond the windscreen, the seat to his left out of focus; then the hand grips the levers and pulls them fully back. Outside the windscreen the horizon tilts and rises steeply as the nose pushes down into a dive; wind roars in from the left, papers fly across the cockpit. The camera tilts down to an oxygen mask hanging in its holder beside the seat, swinging, untouched. Only the pilot's right arm, shoulder and the back of his headset are visible; his face is never visible. Handheld, hard light. |
| AI_CLIP_07_ANKLES | #7–8 (flash-forward), #83 | 11 s | Full-frame documentary footage, no border, no on-screen text. Close shot low in an airliner cockpit of around 1990: a pair of legs in dark uniform trousers and dark socks runs from beside the control column up and out through an empty windscreen frame into bright sky. Two hands grip the ankles firmly; the holder's forearms in white shirt sleeves come from the lower left, and a lap-belt strap crosses the bottom of the frame where he sits strapped into a fold-down seat. The trouser cloth snaps in the wind; the knuckles tighten and re-grip once. No faces, nothing else in frame. Locked-off camera, hard daylight. |
| AI_CLIP_08_SIDE_WINDOW | #39 | 8 s | Full-frame documentary footage, no border, no on-screen text. From inside an airliner cockpit of around 1990, a small square side window beside the left seat. Pressed against the outside of the glass is a blurred, indistinct shape of white shirt cloth and an arm, flattened by the wind, entirely out of focus, no features visible. Beyond it, bright sky. In the foreground two hands reach to the window frame and pull hard. Shallow focus that stays on the frame edge and never sharpens on the shape. Handheld, shaking with the airflow. |
| AI_CLIP_09_HANGAR_NIGHT | #42 | 14 s | Full-frame documentary footage, no border, no on-screen text. Night, a plain concrete airport apron under orange sodium floodlights, around 1990. Slow push across the apron toward a large aircraft maintenance hangar with its doors partly open; just inside the doors sits the nose of a 1960s-design twin-jet airliner, plain paint, lit by white strip lights inside. Still air. Deserted; no readable signs, no logos. |
| AI_CLIP_10_STORE_COUNTER | #51 (push), #104b (locked-off wide), Rewind | 16 s | Full-frame documentary footage, no border, no on-screen text. A small aircraft parts store at night around 1990, harsh white strip light: a counter; on it a beige computer terminal with green text on its screen (unreadable); behind it a tall rotating carousel cabinet of many small labelled drawers. Two men stand either side of the counter, seen only from chest to waist, their faces out of frame. One, in work overalls, holds out an open palm with a single small countersunk steel bolt in it. The other, behind the counter, rests one hand flat on the counter. Camera locked off for six seconds, then a very slow push in to the bolt in the palm. No readable text, no logos. |
| AI_CLIP_11_PIER_CAROUSEL | #56 | 11 s | Full-frame documentary footage, no border, no on-screen text. An unmanned parts store beneath an airport pier at night around 1990: rows of small drawers with old, faded labels, poor light. A man's shadow falls across the drawers. Close on the faded labels first; then a hand opens one drawer. Slow drift in; then the focus slips so the labels become soft and unreadable. Deserted, no readable text. |
| AI_CLIP_12_BOLTS_FINGERS | #57 | 8 s | Full-frame documentary footage, no border, no on-screen text. Extreme macro in dim yellowish light: two small steel countersunk bolts held side by side between a man's forefinger and thumb, while the forefinger and thumb of his other hand roll them together; they look identical. Shallow depth of field, dust in the light, slow drift. Only fingers and bolts in frame. |
| AI_CLIP_13_NOSE_PLATFORM | #60 | 10 s | Full-frame documentary footage, no border, no on-screen text. Inside an aircraft hangar at night around 1990, white strip lights. From behind and below: an engineer in overalls stands on a wheeled metal work platform set too far to the side of the nose of an old twin-jet airliner. He stretches across the curved nose, outside the platform's safety rail, to reach the row of countersunk bolts around a new cockpit windscreen. His right hand holds the torque screwdriver; his left hand holds the bit in its socket, covering the bolt head so it cannot be seen. His head is turned toward the glass, away from the camera; his face is not visible. Slow push, slight sway. |
| AI_CLIP_14_NEXT_NIGHT | #67 | 12 s | Full-frame documentary footage, no border, no on-screen text. Another aircraft hangar at night around 1990, strip light. On a workbench, a clean cloth with a neat row of small countersunk steel bolts laid out ready, a torque screwdriver beside them. A hand enters, picks up one bolt, turns it in the light, pauses, and puts it back in the row. Only the hand and the bench in frame. Slow push. |
| AI_CLIP_15_KICK | #89 | 14 s | Full-frame documentary footage, no border, no on-screen text. Close shot low in an airliner cockpit of around 1990, warmer, lower morning light than before and haze outside: a pair of legs in dark uniform trousers and dark socks runs from beside the control column up and out through an empty windscreen frame. Two hands in white shirt sleeves grip the ankles; a lap-belt strap crosses the bottom of the frame. For the first three seconds nothing moves except the cloth in the wind. Then the feet jerk and kick twice, strongly, and the hands grip harder. No faces. Locked-off camera. |
| AI_CLIP_16_LANDING | #95, Rewind | 10 s | Full-frame documentary footage, no border, no on-screen text. Morning, light haze, a short runway with grass either side near the south coast of England. Long lens from the side: a 1960s-design twin-jet airliner with rear-mounted engines and a high T-tail, plain white and grey paint with no markings, touches down from the left, a puff of tyre smoke, engines roaring in reverse; it rolls and slows to a stop on the runway. The cockpit is too far away to see any detail. Tracking pan, heat shimmer. |
| AI_CLIP_18_RUNWAY_FRAME | #94 | 11 s | Full-frame documentary footage, no border, no on-screen text. From inside an airliner cockpit of around 1990, camera low behind the left pilot seat, looking forward through an empty windscreen frame with no glass in it: hazy warm morning light, green fields, and far ahead and small, a short runway with white markings that slowly grows larger as the aircraft descends toward it. Along the lower edge of the frame a pair of legs in dark uniform trousers runs up and out through the opening, held at the ankles by two hands in white shirt sleeves; the cloth buffets in the wind. No faces, no readable instruments, no text, no logos. Steady with a slight shake, a slow, level approach. |
| AI_CLIP_17_STORE_POV | #112–113 | 23 s | Full-frame documentary footage, no border, no on-screen text. Point of view from behind the counter of a small aircraft parts store at night around 1990, harsh strip light. Across the counter, a man in work overalls, seen only from the chest down, holds his open palm out toward the camera with one small countersunk steel bolt in the centre of it. Behind him, out of focus, a tall carousel of small drawers. Almost no movement for fifteen seconds, a very slow push toward the bolt; then the hand slowly closes around the bolt and lowers out of frame. No faces, no readable text. |
| AI_CLIP_T1_FIRE_CREW (trial) | #97 | 7 s | Full-frame documentary footage, no border, no on-screen text. Long lens, wide and distant: an old twin-jet airliner stopped on a runway on a hazy morning; red fire engines and a small white ambulance parked by its nose; small firefighters in yellow helmets on a platform at the cockpit; far away, passengers walking down airstairs at the front and rear. Everyone small and indistinct, no faces, nothing graphic. Slow push. |
| AI_CLIP_T2_FIELD (trial) | #100 | 5 s | Full-frame documentary footage, no border, no on-screen text. A curved aircraft cockpit windscreen panel lying flat in long summer grass at the edge of an English field on a bright day, a few bolts still in the metal edge of its frame; insects, wind in the grass. Deserted. Slow push in. |

Trim order if AI runs long: #57 (n24 can sit on the three-bolt build), #104b without the counter cut (graphics only),
the trials.

---

## Remotion graphics build list (`remotion/src/Ep05/`)
Existing components reused: `RadioCall` (RadioCall/), `QuoteCard` (QuoteCard/) or `Ep04/Cards04` `Quote04`,
`ChapterCard` (ChapterCard/), `Ep04/Cards04` `TitleCard04`, `Card04`, `Tag04`, `LensSteps04`, `Comment04`,
`Extras` `SubscribeTag`, `Ep02/Cards` `ReconstructionTag`, `RouteMap` (RouteMap/), `Stats` `StopwatchCard`,
`StoryClock` `ClockCard`, `Ep04/Hook` `AltReadout`, `Ep04/Graphics` `AltitudeDrop` (pattern for the descent),
`TurnaroundTimeline` (pattern for RG_27H), FilmLook (`Episode/shots.tsx`, not exported; exported copy `FilmLookV` in
`Shorts/media.tsx`) and `FLOW_CROP`. **No reusable Rewind component exists:** build RG_REWIND from the
flash-forward/rewind treatment in `ShortsEp02/Short.tsx` (streaks, chroma, ◀◀), driven by a list of placements.

| RG | Shows (one idea) | Data needed (all S1/S2 unless marked) | Rows |
| --- | --- | --- | --- |
| RG_BOLT_COMPARE | Side profiles, one state: `THE RIGHT ONE` (8D) vs `THE OLD ONE` (7D), same width, `0.1 in SHORTER` | 8D dia 0.1865–0.1895 in, shank 0.8 in, 10 UNF; 7D dia as 8D, 0.7 in | #53 |
| RG_THREE_BOLTS | The three heads cut from M01, arriving one at a time: big plain label + small part number: `THE OLD ONE` / `A211-7D`, `THE RIGHT ONE` / `A211-8D`, `THE ONE HE FITTED` / `A211-8C` (amber, visibly smaller). No A211-9D | App E labels ("Old 10 UNF", "New 10 UNF", "New 8 UNC") and relative head sizes (photo ~1.9× life size); 3(a)(viii) | #50, #51b, #57b |
| RG_FICHE | A plain drawn microfiche reader, screen dark; a 1 s ghost of `A211-8D` in its window; nothing switches on | 1.17.4.2b (IPC on a microfiche reader, not used); IPC specifies A211-8D | #49b |
| RG_COUNTERSINK | Section through the window: correct head flush, thin head sunk with a ring of empty countersink; pencil label `HOLES TOO BIG` slides to `BOLT TOO THIN`; tag `as he later told a colleague` | App E (heads ~1.9× life size); 8C head 27 % less area (1.16.3); App F (colleague's account) | #62 |
| RG_BOLT_NUT | No dial, no needle (a torque-limiting screwdriver: it only clicks). State 1: a thin bolt fits, turns, click on "seem to tighten". State 2: the thread slips over the nut; labels `MANUAL 15` · `SET 20` · `SLIPPED AT 4.7 (AVERAGE)`, `lbf in` | manual 15 lbf in, set 20; slip average 4.7 (1.16.1, 1.17.4.2d); Kaylock floating anchor nut, inside of frame | #59, #59c |
| RG_PRESSURE (+ trial PLUG) | Windscreen fitted from outside; cabin pressure pushes it off; only the bolts hold | 1.6.3 (not a plug; 90 bolts from outside); 7.5 psi optional | #61 |
| RG_NINETY | Windscreen front outline; **all 90 positions always drawn**. States: C cold open, 84 amber + 6 muted grey (present bolts, never empty holes), pulls back to the nose; 0 nose drawing, left screen lit, `REPLACED 27 HOURS EARLIER · FIRST FLIGHT`; 1a empty outline + `~04:00`; 1 ninety white dots; 2 84 amber `84 · THE ONE HE FITTED · TOO THIN` + the same 6 muted lit in their own colour `6 · OLD BOLTS PUT BACK · TOO SHORT`; E empty frame, one bolt left; F 11 bolts in the found windscreen. No A211-9D shown or named | 90 / 84 / 6 (1.12.1, 3(a)(viii)); the 6 are the old A211-7D refitted at the outboard corner post fairing strip (1.17.4.2c); 1 left in frame, 11 in screen (1.3, 1.12.1). Positions drawn evenly (not surveyed) except the 6, grouped at the outboard corner | #12–13, #24, #40, #49, #49c, #58, #100 |
| RG_FLIGHTDECK | Top-down flight deck: seats, columns, the console between the seats labelled `RADIO / NAVIGATION CONSOLE`, door, jump seat behind left seat, galley; crew dots | 1.1: door blown across the radio and navigation console; No 3 steward at the waist; purser arm through the jump-seat belts behind the left seat; No 2 steward into the left jump seat, holds the ankles until after landing | #22, #35, #73, #75 |
| RG_SIDECUT | Side cutaway of the nose: pictogram bent back over the roof; right leg between control column and coaming, left leg against the seat cushion, tag `as found by the second steward`; state 2 slides out on a ruler `6 to 8 inches`; state 3 arrow back in through the window frame | 1.1 (legs as found by the No 2 steward), 2.1, 3(a)(iv) | #33, #74, #97 fallback |
| RG_ATTITUDE | Aircraft icon: `6° DOWN`, `25° RIGHT`, `AUTOPILOT OFF` | 1.11.2 (degree signs lost in the PDF: confirm 6° and 25° on the scan) | #34 |
| RG_DECOMP | Air leaving in 1.1–1.5 s; force arrow `≈2.4 TONNES` | 1.13–1.46 s; 5,357 lb (1.17.7) | #30 |
| RG_ROUTE (`RouteMap`) | Dark relief of southern England. States: 1 BHX → Málaga arrow, `81 PASSENGERS`; 2 climb to Didcot; 3 Gatwick vs Southampton options; 4 on toward Southampton; 5 Cholsey pin | heading 195°M after Didcot; Southampton runway 02; Cholsey (1.12) | #18, #28, #70, #78, #85, #100 |
| RG_DESCENT | Profile 17,300 → 11,000 ft with clock 08:33:00 → 08:35:28, speed chip, `AUTOPILOT ON` | 148 s, 4,600 ft/min, 340 kt peak (1.11.2) | #71 |
| RG_SECTOR | Radar-style sector display with real callsigns moving; "HOW DO YOU READ" stacking | App A: BAW 218, DAN 231, BAL 224A, EIN 522, RYR 506, PAA 34; clock 08:34–08:38 | #76 |
| RG_RUNWAYS | Two runways to scale; weight chip | asked ≥2,500 m; told max 1,800 m (App A); runway 02 1,723 m (1.10); landing weight 40,725 vs 39,460 kg max (1.6.2) | #86 |
| RG_APPROACH | Southampton approach plan, radar style: heading changes; a ring closing; range rings 7 / 5 / 4 NM locking one per call, a low pulse on each | App A ranges and headings (180, north, 025); 4 miles at 1,250 ft | #87, #92, #93, #93b, #93c |
| RG_GEARFLAP | Three green gear lamps on "lowers the landing gear"; flaps 45 on "sets the flaps" | App A "three greens er and flaps forty five" (08:48) | #90 |
| RG_HUD | Local clock + altitude (see table); in ch. 6 it only falls, resting at ~3,000 ft through the kick | as table | ch. 3, 5, 6; #70 |
| RG_TEMP_LABEL | `−17 °C · REPORTED AT 18,000 FT`, one shot | 1.7 (met: 18,000 ft, −17 °C) | #30b |
| RG_SHIFT_RISK | Heading `RISK OF AN INCIDENT AT WORK`; two bars: morning shifts vs night shifts, the night bar 30 % taller, `+30 %`; research label "Folkard, Lombardi & Tucker, 2005" | R5 (`research/lens_research.md`): relative risk night vs morning ≈ 1.3 | #66 |
| RG_27H | Timeline SAT 04:00 → SUN 08:33; spin-back; wash-team marker; "on the ground" until Sunday morning | change ~03:00–05:00 local (1.17.4.1); wash 07:30 local; next-night change Sat night; take-off 08:20; 27 h (3(a)(vii)) | #41, #47, #69 |
| RG_SENTENCE | Redacted line (the warning) pulsing at p03 → "They're 8Ds in that windscreen" at n15 (small "words to the effect" · investigators' psychologist) | App F (b); 1.17.4.2c | #16, #51 |
| RG_CHECKS | Three lines: `NO SECOND INSPECTION` · `NO PRESSURE TEST` · `FIRST TEST: IN THE AIR` (amber), then cut to the counter | 1.17.1.3 and 3(a)(xi) (not a Vital Point, no duplicate inspection); 1.17.1.2b and App F (no requirement for a ground pressure test) | #104b |
| RG_AIRFIELD | Birmingham plan traced from Appendix B: runway, International Pier (west), hangar (east); the walk to the manned store; the drive to the unmanned store (drawn "approx.") | App B; 1.17.3.2; 1.17.4.1 | #50, #55 |
| RG_ROSTER | Five figures + two empty outlines; `IN EARLY` · `NO MEAL BREAK`; state 2 the manager leaves his box | 1.17.4.1 (shift of five; two absent; no supplement on Fridays); 2.2.3.2 | #44, #48 |
| RG_DRAWER | A nearly empty drawer, 4 bolts; labels `MINIMUM STOCK: 50` · `IN THE DRAWER: 4 or 5` (no slots: it is a minimum stock level, not a capacity) | min stock 50; 4 or 5; four when checked (1.17.4.2c) | #54 |
| RG_TECHLOG | Recreated log entry, his signature, callout `NO DUPLICATE INSPECTION REQUIRED`; no empty second box | 1.17.4.2f wording; 1.17.1.3; 3(a)(xi) | #63 |
| RG_TWO_NIGHTS | Two aircraft, `NIGHT 1` / `NIGHT 2`, `≠` | 1.17.4.2e | #68 |
| RG_87 | One-Eleven silhouette fills with 87 dots | 81 + 4 + 2 (1.1) | #14 |
| RG_ARC | Clock arcs: `12 MIN` (08:33–08:45), `22 MIN` (08:33–08:55) | App A; 1.1 | #81, #96 |
| RG_REASON | State 2: `OFFICIAL REPORT` · `WHAT THEY BELIEVED` · `WHAT THEY DID`. State 1 (fallback only, if S15 is not confirmed): plan view, wing and engines outlined, tag `a later TV account · not in the official report` | S1 1.15; fallback S16 (lead only, tagged) | #84b (#84 fallback) |
| Ogden quote cards | Two `Quote04` cards, tag `NIGEL OGDEN · 2005 INTERVIEW · HIS LATER RECOLLECTION` **[VERIFY S15]** | S15 (not yet read by us; creator to confirm word for word) | #84 |
| RG_TORQUE_TESTS | One torque scale (lbf in): `MANUAL 15` · `SET 20` · `AVERAGE SLIP 4.7` · `MAXIMUM 12` (combined tests); no bars | 1.16.1 | #101 |
| RG_FLEET | One-Eleven icons, 4 flagged | 1.16.3 (BA 2 aircraft / 41 short bolts; other airline 2 of 4 / 107) | #102 |
| RG_CAUSES | Three lines over the report cover: `ONE MAN SIGNED OFF HIS OWN WORK` · `HIS PRACTICES WERE NOT A ONE-OFF` · `MANAGEMENT DID NOT DIRECTLY MONITOR HIS WORK` | 3(a)(xi), 3(a)(xiv), 2.2.5, causal factors | #103 |
| RG_CUES | Five cue chips stamped `MISSED CUE` | App F (a–e); 1.17.5 | #104 |
| RG_EMPTY_FRAME | Empty photo frame labelled `NO KNOWN PHOTOGRAPH`; tag `the familiar image: from a 2005 TV programme` | S9 | #108–109 |
| RG_CLOCKSTAMP | Mono clock / place-date stamps | — | #17, #42, #70, #112 |
| RG_REWIND | 3 s backwards run of listed placements, lands on #112 frame 1 | placement list in #111 | #111 |

---

## Real media (licence status)
| M | File | Licence | Status | Uses |
| --- | --- | --- | --- | --- |
| M01 | AAIB bolt-head comparison, Appendix E ("BA_5390_Screw_comparison.jpg", Commons) | OGL v3.0 | Listed in sources.md; confirm on the file page | #9–11, #59b, #110 (3 uses; third use approved by the coordinator for v3) + cut-outs in RG_THREE_BOLTS (#50, #51b, #57b) |
| M02 | G-BJRT at Birmingham, 15 Jul 1989, BA livery (Rob Hodgkins) | CC BY-SA 2.0 | Listed; confirm on the file page | #17, #46 (2/2) |
| M03 | G-BJRT at Gatwick, 9 Jul 1984, British Caledonian (Andrew Thomas) | CC BY-SA 2.0 | Listed; confirm | #23 |
| M04 | Birmingham Airport, Aug 1989 (Roy Hughes, geograph) | CC BY-SA 2.0 | [confirm on file page] | #20 |
| M05 | Didcot Power Station, 12 Jun 1988 (Christopher Hilton, geograph) | CC BY-SA 2.0 | [confirm] | #27 |
| M06 | BAC One-Eleven flight deck, museum aircraft (G-AVMO, Alan Wilson, CC BY-SA 2.0; or Museum of Flight, Ad Meskens, CC BY-SA 3.0): pick the one without people or readable logos | CC BY-SA | [confirm] | #19, #72 (2/2) |
| M08 | Runway at Southampton Airport (David Dixon, geograph) | CC BY-SA 2.0 | [confirm] | #15, #91 (2/2) |
| M09 | Southampton Airport control tower (Roy Gray, geograph) | CC BY-SA 2.0 | [confirm] | #87 |
| M10-* | AAIB Report 1/92 pages (Commons scan / gov.uk appendices): R0 cover; R1 para 1.17.4.2c; R2 para 1.15; R3 para 1.1; A transcript p1; A2 transcript 0745 page; A3 transcript last page; C shift chart; F psychologist p1 | OGL v3.0 | Listed; each page crop is a separate still, each used once | #26, #43, #52, #65, #80, #82, #103, #107, #109 |
| M11 | London Gazette issue 52767, supplement p. 27 | OGL v3.0 (Gazette content) | **Not yet in the images table**: confirm the licence on thegazette.co.uk and add it to sources.md | #106 |
| — | Stock: high cloud tops, haze over land, white light | Pexels/Pixabay licence | to find; illustrative only | #30b, #88, #98 |
| — | Not used: Wikimedia Foundation explainer video (not viewed; it's someone else's film); Linate 1987 photo (GFDL); any PA/agency photo; the TV still | — | excluded | — |

Stills ledger (≤2 uses, ≥90 s apart; M01 allowed a third): M01 0:22 / 5:51 / 13:24 · M02 0:58 / 3:58 · M06 1:11 / 7:50 ·
M08 0:40 / 10:52 · all other stills ×1.

---

## Sound effects matched to shots
**No real radio recording is used anywhere.** Every radio line is the synthetic narrator reading the official transcript
on a radio filter, never acted, never presented as the tape.

**The click (motif): exactly six, nowhere else, not in the Rewind.** (a) once as the wind cuts between c08 and c01
(#8→9); (b) on the 84th dot, c03 (#12); (c) under the redacted warning, p03 (#16); (d) once at n27 "seem to tighten"
(#59); (e) doubled and wrong at n28 (#59c); (f) alone under the closing question, e06 (#113). One recorded
torque-limiting-screwdriver click; (e) is the same click doubled and slightly detuned.

**Wind:** a short preview in the cold open (#1–8, cut dead at #8); then the main cockpit wind from the bang (#29) to
touchdown (#95), thinning with height. No wind across the night shift (#42–69) or the aftermath.

| Row(s) | Sound | Notes |
| --- | --- | --- |
| #1–2 | wind preview + radio hiss under the card; no music | |
| #3–8 | wind preview continues, harder on the outside views | cut dead on the last word of #8; click (a) |
| #9–11 | true silence (faint room tone only) | the drop the script asks for |
| #12 | click (b) on the 84th dot | |
| #13 | music pulse in on the cut | into the promise |
| #16 | click (c) under the redacted warning | |
| #1–2, #38, #77, #79, #80, #86, #92, #96 | radio static bed + squelch on each card or chip | narrator on a radio filter (see above) |
| #29–41, #71–94 | **main cockpit wind**, from the bang to touchdown, thinning with height | lowered under the radio cards |
| #30b | thin, high, cold wind (part of the main bed) | |
| #29 | the bang: a short, dry, very loud thump + pressure whoosh; cutlery and trolley rattle | the loudest sound of the film |
| #30 | rushing air, 1.3 s | |
| #34 | a single warning tone as `AUTOPILOT OFF` lights | generic tone, not a real BAC recording |
| #38 | reply text torn away by a wind gust | |
| #55 | a van engine and tyres under the drive | as the script's sound notes |
| #54 | four bolts rattling in a drawer | |
| #56 | carousel turning, a drawer sliding | |
| #57 | faint metal on metal between fingers | |
| #60 | speedbrace ratchet, bit turning | |
| #67 | one bolt set down on cloth | |
| #76 | soft radar sweep tone, controller chatter under (unintelligible) | |
| #88 | wind thinning | |
| #89 | a sharp cloth snap with each kick | |
| #90 | three soft clunks as the gear lamps go green | generic |
| #92 | music out; radio crackle | |
| #94 | wind only through the wordless hold; the first tyre sound bleeds in at the end | |
| #95 | tyres touching, reverse thrust, then the wind bed stops: first quiet | |
| #104b | strip light hum of the store, very low | it carries into the Rewind's landing at #112 |
| #112 | strip light hum, a distant hangar door | |
| #42–69 | strip light, tools on metal, distant hangar ambience (no rain, no wind: the night's weather is not established); no music n14–n17 (#51–52) | |
| #50, #51b, #57b | a soft paper slide as each bolt head arrives in the build | the third one a touch louder |
| #108–109 | silence | |
| #59 | bolt turning in; click (d) on "seem to tighten" | |
| #59b | silence under the photo | no click here |
| #59c | bit turning, the thread riding over; click (e), doubled and wrong | |
| #49b | nothing: the reader stays off | |
| #84 | wind low under the quote cards | |
| #92–93c | one low music pulse per range call (7, 5, 4) | |
| #111 | tape rewind built from the wind bed only (no click) | |
| #113 | click (f), alone | |
---

## Risks (YouTube policy and house rules)
1. **Captain-outside reconstructions.** Allowed by the creator (14 Dec 2026) and within YouTube rules if there is no
   injury, no gore and nothing that reads as a corpse. Every such shot carries "Reconstruction"; tick "altered or
   synthetic content". Reject takes with a visible face, skin marks, or a limp, lifeless look.
2. **Imitating the 2005 TV film.** Its famous frame (front three-quarter close of the nose, man hanging out) must not
   be copied, in the video or the thumbnail. **Thumbnail 1 is the above-and-behind view only** (no nose three-quarter
   view in any thumbnail): an air-to-air view from above and behind the
   left side, the camera looking forward and down along the fuselage: in the foreground the cockpit roof with the small
   uniformed figure pressed back across it, head toward the tail and away from the camera, legs vanishing into the
   empty dark windscreen rectangle; the T-tail and a rear engine cut the near edge of the frame; bright sky and hazy
   English fields fill the rest; "22 MINUTES" in the open sky ahead of the nose. No front view of the nose, no face,
   no arms waving at the camera, no crew visible in the opening. It reads as the same moment from a viewpoint the TV
   frame never used.
3. **AI faces of real people.** Lancaster, Atchison, Ogden, Rogers, Heward and the engineer are all real and may be
   living: no faces at all in any clip; the engineer is never named, never given a face.
4. **Logos.** AI takes with a British Airways livery, Speedbird or readable registration are rejected. The real 1984 and
   1989 photos keep their visible airline names: decided (coordinator, 15 Dec 2026) as acceptable for a real, credited
   photograph of the real aircraft.
5. **Presenting AI as real.** Report pages and the bolt photo are the only "evidence" images; every AI shot is tagged
   on its first appearance in a run, every captain-outside shot every time, and nothing is graded to look like archive.
6. **Mass-produced AI perception.** 18 clips, ≈3:25 of ~14:20 (above ep04's ~2:00). The cold open is eight AI-backed
   shots in a row (#1–8). If the cut feels AI-heavy, trim in the order given and lean on the report pages.
7. **Facts in pictures.** Chapter 5–6 order follows the transcript, so the HUD only falls; check its values against
   App A once more after re-timing. The six short bolts are the old A211-7D put back (1.17.4.2c); the A211-9Ds he
   picked up are never shown or named. Degree values 6°/25° to confirm on the scan; "NOVEMBER 1990" (#99, S7) and
   Ogden's return to work, PTSD and 2001 retirement (#105, S6/S11) carry tags until fact-checked; "I want to eat" is
   tagged `as later told`; the "+30 %" bar must match `research/lens_research.md` exactly (night vs morning).
   #49b: the IPC specified A211-8D, but the report notes the 528-series IPC page illustrated only one bolt; keep the
   ghosted `A211-8D` brief and do not imply the page showed the windscreen bolt clearly.
8. **Licences to confirm on the file pages** before render: M04–M09, M11 (Gazette), and the cockpit photo choice.
9. **Radio words** are read by the synthetic narrator from the official transcript, never presented as the real audio
   and never voiced in an imitation of the co-pilot. This matters most at 0:00, where the card says "Official radio
   transcript" so the first voice heard is not mistaken for the tape.
10. **[VERIFY S15] Ogden's quotes (#84).** Not read by us; the creator confirms both word for word before recording.
    If not confirmed, use the script's fallback lines and the RG_REASON state 1 card already specified in #84.
11. **Opening card.** The card rides over AI_CLIP_05 darkened (the first frame is a picture); it carries a small
    Reconstruction tag from frame 1. The words must land exactly with the voice.
12. **SubscribeTag** appears only on the end screen (#115); none in the aftermath or at z01.
