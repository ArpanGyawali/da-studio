# Shot list: British Airways Flight 5390, 10 June 1990: the sentence said once

Draft v2 (15 Dec 2026), reconciled with `script.md` **draft v2** (fact-audited; ids unchanged, k14 and d02 moved,
d03–d11 re-ordered into the transcript's order). Not yet re-timed:
times are estimates built from the script's margin times and word counts; re-time every row from the recorded
narration (playbook §1). Facts in the picture come from `research/aaib_report_notes.md` (S1, S2); where the notes are
silent, the picture is kept generic.

**Shape:** 115 rows (+3 removable trial extras) over ~13:45 of narration plus the end screen. Cold open 13 shots at
2–4 s; body ~100 shots, one new visual every ~8 s on average (5–7 s in the event run x02–x16 and the radio exchanges,
10–15 s on the slow beats). No shot holds longer than 20 s.
**Mix (rows, by main mode):** G graphics 65 · H real 23 · R reconstruction 22 rows (17 clips; +1 trial row) · S sensory 3 ·
black 1.
AI on screen ≈ 3:00 (~20 %); real media and graphics carry the rest, so the episode never reads as an AI film.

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
| **Motif: the single bolt and the torque click** | One small countersunk bolt and one dry torque-screwdriver click. The click is heard only at: c03 (once), c08 (once on black), p03 (under the title), n27 (tighten), n28 (doubled, wrong), e06 (once, alone). The bolt is seen at: the real photo (c01, e01), n14 (in a palm), n24 (between fingers), x17 (one bolt left in the frame), a05 (eleven in the windscreen), e03 (in an open hand). A small bolt-head glyph is the ornament on every ChapterCard | throughout |
| **RG_HUD** (chapters 3, 5, 6 only) | Top-left, small mono: local clock `08:33` + altitude `17,300 FT`; from x05 the digits run live. Hidden whenever a full-frame graphic is up (maps, plan, radar) so the HUD never contradicts a graphic's own clock. Rests only on report values; between them it counts smoothly. Built from `Ep04/Hook.tsx` `AltReadout` + `StoryClock/ClockCard` style | values table below |
| **RG_FLIGHTDECK** | Top-down plan of the One-Eleven flight deck: left seat (captain), right seat (co-pilot), two control columns, centre console, the door behind, the jump seat behind the left seat, the galley beyond the door. Crew are small labelled dots. Explains who held where, which the AI clips can only hint at | s08, x11, k03–k08, a01 fallback |
| **RG_SENTENCE** | One redacted line (a black bar on paper) that pulses with the click. At n15 the bar burns away to "They're 8Ds in that windscreen" | p03, n15 |
| **RG_27H** | Horizontal timeline SAT 04:00 → SUN 08:33, "27 HOURS"; a clock that can spin backwards | x18, n08–n11, l08 |
| **RadioCall cards** | Existing `RadioCall` (tone "static"), the real words appearing in time with the narrator; stamp = local time | c05, x15, k11, k12, k14, k15–k16, d02, d04, d11, d15 |

**HUD values** (local time; altitude in feet as the report and transcript print them; "~" = between report points):
| Lines | Clock | Altitude | Basis |
| --- | --- | --- | --- |
| c07 (cold open, static) | — | 17,300 FT · −17 °C | S1 1.11.2, 1.7 |
| x01–x12 | 08:33 | 17,300 (climbing, then frozen and flickering) | S1 1.1, 1.11.2 |
| x13–x16 | 08:33 → 08:35 | counts down at 4,600 ft/min | S1 1.11.2 |
| x17 | 08:35:28 | 11,000 (level after 148 s) | S1 1.11.2 |
| x18 | spins back 27 h to SAT 04:00, altitude blanks | — | S1 3(a)(vii) |
| u01 → k01–k02 | 08:33 → 08:35:28 | 17,300 → 11,000 | S1 1.11.2 |
| k03–k08 | 08:36–08:38 | ~10,000 (FL100) | S1 1.1 |
| k11 | ~08:38–08:39 | ~10,000 | S2 App A (two-way contact ~0738–0739 UTC) |
| d02 (in ch. 5) | 08:44:30 | ~6,000 | S2 App A (leaving FL64 at 08:44; "not familiar" 0744:30) |
| k15–k17 | 08:45 → 08:45:30 | ~6,000 | S2 App A |
| k23 | 08:46 | 5,500 | S2 App A |
| k14 (opens ch. 6) | 08:46:30 → 08:47 | 5,500 → ~4,500 | S2 App A |
| d01 | 08:47 | 3,850 | S2 App A |
| d06–d09 (the kick) | ~08:47–08:48 | falls 3,850 → ~3,000, then on down | S1 1.15 ("about 3,000 feet"); App A |
| d10–d03 | 08:48 | 1,800 (levelling) | S2 App A ("three greens, flaps 45", 0748) |
| d04 | ~08:50 | 1,500 | S2 App A |
| d05 | 08:50:30 → 08:51:30+ | ~1,500 → 1,250 (at 4 miles) | S2 App A |
| d11 | 08:52:30 | 950 (3 miles) | S2 App A |
| d13 | about 08:55 | 0 | S1 1.1 |
The HUD now only ever falls in chapter 6, and passes through ~3,000 ft exactly as the kick happens.

## Script v1 problems, now resolved in v2
- Kick chronology (d06–d08 now before d03–d05): resolved; the HUD is shown through the whole approach.
- k14 after k15–k17: resolved (k14 opens chapter 6).
- c06 wording ("the cabin crew are holding on to the captain"): resolved; picture unchanged (arms round the waist).

---

## Shots

`[P→m]` marks a written pause ([BEAT]/[HOLD]/[PAUSE]) and the motion that carries it.

### 1. Cold open (0:00–0:40), 2–4 s per shot
| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0:00 | c01 "Look at these two bolts." | 2.5 | H | 0.5 s black, hangar hum → the AAIB bolt-head photograph, cropped tight on two heads (the correct "New 10 UNF" head flush, the "New 8 UNC" head sunk in its countersink). Graded cool, no borders | slow push 2 % | M01 (1/2) | No |
| 2 | 0:02.5 | c02a "One is thinner than the other." | 2.5 | H | Same placement, tighter crop on the sunk head: a thin amber ring traces the unfilled countersink around it | ring draws in 0.6 s | M01 (same placement) | No |
| 3 | 0:05 | c02b "By two-thirds of a millimetre." | 3 | G | Two bolts in side profile on navy, one amber (thin), one white; a caliper closes on the gap: `0.66 mm` | caliper 0.5 s, hold 2.5 | RG_BOLT_COMPARE (state A) | No |
| 4 | 0:08 | c03a "At about four in the morning," | 2.5 | G | Black; small mono clock types `~04:00`; one strip light flickers on, its hum | digits tick in; light flicker | RG_CLOCKSTAMP | No |
| 5 | 0:10.5 | c03b "…an engineer with thirty-three years of service took one for the other." | 3.5 | G | The two bolt silhouettes slide together and overlap, as if swapped; only a hairline of amber shows at the edge. One click | slide 1 s, hold 2.5 | RG_BOLT_COMPARE (state B) | No |
| 6 | 0:14 | [STING] c04a "One day later, a co-pilot is alone at the controls…" | 3 | R | White flash → bright sky; the nose of a T-tail twin-jet seen from above and behind; a small dark shape on the cockpit roof that the eye finds a second late. Wind | chase drift, slight shake | AI_CLIP_01_CAPTAIN_ROOF (flash-forward; callback at #37) | **Reconstruction** |
| 7 | 0:17 | c04b "He is on the radio." | 3 | G | RadioCall card arrives over the same clip darkened: stamp `SUNDAY · 08:45`, speaker `SPEEDBIRD 5390`, waveform only, no words yet | waveform up; clip keeps drifting | RadioCall over #6 | Reconstruction (kept) |
| 8 | 0:20 | c05 "The captain is half sucked out of the aeroplane, I understand. I believe he is dead." | 6.5 | G | Line 1 "The captain is half sucked out of the aeroplane, I understand." then line 2 "I believe he is dead.", each appearing with the voice; radio filter; music out | words in time; hold 2 s | RadioCall (lines verbatim from S2 App A, "er" removed) | No |
| 9 | 0:26 | [BEAT 1.5] | 2 | R | Inside the cockpit, from behind: forearms locked round a man's waist at an empty windscreen frame full of sky; papers stream past the lens. `[P→m]` wind and debris carry the beat | handheld shake | AI_CLIP_02_CAPTAIN_INSIDE (flash-forward; callback at #41) | **Reconstruction** |
| 10 | 0:28 | c06 "Behind him, the cabin crew are holding on to the captain." | 3 | R | Same clip, punch-in to 120 % on the hands and the frame edge | punch-in cut | AI_CLIP_02 (same placement) | Reconstruction |
| 11 | 0:31 | c07 "When the window went, the air outside was minus seventeen degrees." | 3 | S+G | Sunlit cloud tops from high altitude, hard and bright; first HUD readout fades in top-left: `17,300 FT · −17 °C` | slow drift; readout types | free stock (illustrative) + RG_HUD | No |
| 12 | 0:34 | c08a "They think they are holding a dead man." [PAUSE] | 4 | R | Close: two hands gripping a pair of ankles at the bottom of the empty frame; trouser cloth snapping in the wind. `[P→m]` during the pause the knuckles tighten | locked-off, cloth moves | AI_CLIP_07_ANKLES (flash-forward; callback at #84) | **Reconstruction** |
| 13 | 0:38 | c08b "They do not let go." | 2 | — | Hard cut to black, wind cut dead; one torque click | — | — | No |

### Promise (0:40–0:58)
| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 14 | 0:40 | p01 "Eighty-seven people…" | 4.5 | G | Side silhouette of a One-Eleven (rear engines, T-tail) fills with 87 small dots, row by row: `87 ON BOARD` | fill 1.8 s, hold 2.7 | RG_87 | No |
| 15 | 0:44.5 | p02 "…a co-pilot heading for a runway he does not know." | 5.5 | H | Southampton Airport runway, low and long, graded morning; caption "Southampton Airport (later photo)" | slow push down the runway | M08 (1/2) | No |
| 16 | 0:50 | p03 "This is the story of British Airways Flight 5390. And of one sentence… [PAUSE] It was said. Once." [HOLD 2] | 8 | G | Title card `DECISION ALTITUDE · BRITISH AIRWAYS 5390 · 10 JUNE 1990` lands on "This is the story of…"; on "one sentence" a single redacted line (black bar on paper) slides up under it. `[P→m]` the bar pulses once with the click on "It was said"; the HOLD rides a slow push into the bar | title 0.8 s; bar 0.6 s; push | `Ep04/Cards04` `TitleCard04` pattern + RG_SENTENCE | No |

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
| 24 | 1:46 | s10 the left windscreen, fitted two nights ago | 6 | G | Line drawing of the One-Eleven nose, three-quarter; the left windscreen alone fills with light: `NEW · FIRST FLIGHT` | trace 1.2 s, glow, hold 3 | RG_NINETY (state 0) | No |
| 25 | 1:52 | s11 "There is no known film of what happens next." | 3 | G | Black; the channel's `RECONSTRUCTION` tag appears in its corner, alone, so viewers learn what it means | tag fades in | `Ep02/Cards` `ReconstructionTag` | No |
| 26 | 1:55 | s12 "…a reconstruction. Every word on the radio is real." | 5 | H | The real ATC transcript, first page (Appendix A), paper-white on dark; "Mayday mayday" highlighted as the narrator says "real" | slow scroll up | M10-A (transcript p1) | No |

### 3. The bang · "It's a bomb" (2:00–3:36) · HUD on
| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 27 | 2:00 | chapter card + x01a "Thirteen minutes after take-off…" | 4 | H | ChapterCard "It's a bomb" (1.5 s) → Didcot Power Station, 1988, haze; caption "Didcot, 1988" | slow push | `ChapterCard` + M05 (1/1) | No |
| 28 | 2:04 | x01b "…climbing through five thousand metres, above the town of Didcot." | 5 | G | RouteMap: Birmingham → aircraft icon climbing south to Didcot; HUD on `08:33 · 17,300 FT` | line 1.5 s, hold 3 | RG_ROUTE (state 2) + RG_HUD | No |
| 29 | 2:09 | [STING] x02–x04 "A bang… white mist… 'My God, it's a bomb.' It is not a bomb. The windscreen has gone." | 10 | R+G | Cabin from the front galley looking back, passengers only as the backs of heads; in one frame thick white mist fills everything, papers fly forward. On x03 a punchline over the darkened mist: "My God, it's a bomb" · Nigel Ogden (small, "later interview") | locked-off then shake; quote fades in/out | AI_CLIP_04_MIST (1/1) + `QuoteCard` | **Reconstruction** · attribution |
| 30 | 2:19 | x05–x06 "The cabin pressure is gone in just over one second." "…a force of more than two tonnes." | 8 | G | Side cut of the cockpit and cabin: air streams out of the windscreen opening; StopwatchCard-style readout stops at `1.1–1.5 s`; then one thick arrow drives into the empty seat outline: `≈ 2.4 TONNES` | stream 1 s; stopwatch 1.5; arrow 1, hold 2.5 | RG_DECOMP (`Stats` `StopwatchCard` pattern) | No |
| 31 | 2:27 | [BEAT 1] x07 "His seat is empty." | 4 | R | The left pilot seat, empty; released harness straps whipping; the windscreen in front is a frame of white sky; mist streaming out through it. `[P→m]` straps whip through the beat | handheld shake | AI_CLIP_05_SEAT_EMPTY (1/1) | **Reconstruction** |
| 32 | 2:31 | x08 "…gone out through the opening… bent him back across the roof." | 6 | R | The cold-open shot, now full length: from above and behind, the nose in bright sky over hazy fields; the small figure in a dark uniform pressed on his back across the cockpit roof, arms trailing back, head turned away toward the tail | chase drift | AI_CLIP_01_CAPTAIN_ROOF (callback of #6) | **Reconstruction** |
| 33 | 2:37 | x09 "Only his legs are still inside. It seems they caught against the control column." | 5 | G | Side cutaway of the nose: a plain pictogram figure bent back over the roof, the legs inside, resting against the control column (drawn soft, no hard "pinned" mark, matching "it seems") | draw 1.2 s, hold 3 | RG_SIDECUT (state 1) | No |
| 34 | 2:42 | x10 "that column goes forward, probably pushed by his body"; nose drops; rolls right; autopilot off | 8 | G | Attitude graphic: the column icon tips forward; aircraft icon pitches `6° DOWN`, banks `25° RIGHT`, a lamp `AUTOPILOT OFF` flashes | three builds, 1 s each, hold 2.5 | RG_ATTITUDE | No |
| 35 | 2:50 | x11 "The cockpit door breaks away and falls across the radio panel between the seats." | 5 | G | RG_FLIGHTDECK: the door rectangle tears loose and swings down across the radio panel (the radio and navigation console) between the seats; that panel is labelled `RADIO PANEL` | swing 0.8 s, hold 3 | RG_FLIGHTDECK (state 2) | No |
| 36 | 2:55 | x12 Ogden jumps over the column, "grabbed him around the waist" | 7 | R+G | The cold-open interior shot, full: forearms locked round the waist at the empty frame; punchline "grabbed him around the waist" · Nigel Ogden | handheld | AI_CLIP_02_CAPTAIN_INSIDE (callback of #9) + `QuoteCard` | **Reconstruction** · attribution |
| 37 | 3:02 | x13–x14 "He closes the throttles and takes the aircraft down, fast."; leaves the mask | 10 | R | From behind the right seat: a right hand pulls both throttle levers fully back; the horizon tilts as the nose goes down; papers fly from the left. The shot ends on the oxygen mask hanging in its holder beside him, swinging, untouched. HUD counts down | handheld; horizon move | AI_CLIP_06_THROTTLES (1/1) | **Reconstruction** |
| 38 | 3:12 | x15 Mayday; London answers; [PAUSE] "He cannot hear a word." | 7 | G | RadioCall: "Mayday mayday… London, this is the Speedbird five three nine zero" appears; London's reply "mayday acknowledged" appears below in grey. `[P→m]` on the pause the reply's letters are torn sideways by the wind sound and blow off the card | words in time; letters scatter 1.2 s | RadioCall (S2 App A) | No |
| 39 | 3:19 | x16 "Through the side window, the stewards can see their captain. They pull." | 6 | R | From inside, the small side window: a blurred shape of shirt cloth and an arm flattened against the outside of the glass, wholly out of focus; two hands inside reach to the frame and pull | slow rack, never sharp | AI_CLIP_08_SIDE_WINDOW (1/1) | **Reconstruction** |
| 40 | 3:25 | x17 "Nobody in that cockpit knows why the window left." | 4 | G | Front view of the empty windscreen frame drawn in white; 90 empty holes; one small bolt still in the frame: `1 BOLT LEFT` (S1 1.3) | holes dot in 1 s, bolt pulses, hold 2.5 | RG_NINETY (state E) | No |
| 41 | 3:29 | x18 "…twenty-seven hours behind them… [PAUSE] It begins with a man trying to help." | 7 | G | The HUD jumps to centre; the clock spins backwards from `SUN 08:35` through the night to `SAT 04:00` on a timeline bar `27 HOURS`; altitude blanks. `[P→m]` the spin fills the pause; on "a man trying to help" the hangar clip fades up behind | spin 2.5 s; fade | RG_27H (state 1) | No |

[MIDROLL]

### 4. The night shift · "They're 8Ds" (3:36–6:35) · no HUD; small clock stamps only
| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 42 | 3:36 | n01–n02 the engineer: RAF and BA; "His record is described as exemplary. The report never names him, and neither will we." | 12 | R+G | Night, a wet apron under sodium lights (no falling rain: the weather that night is not known); push toward a hangar with its doors part open, the nose of a T-tail jet just inside. Stamp `BIRMINGHAM · FRIDAY NIGHT, 8 JUNE 1990`. On n02 one word, quoted: "exemplary" · AAIB report | slow push across puddles | AI_CLIP_09_HANGAR_NIGHT (1/1) + `QuoteCard` | **Reconstruction** |
| 43 | 3:48 | n03 "This is his first night shift in about five weeks." | 5 | H | The real 35-day shift chart (Appendix C), dark grade; one night bar lights amber | slow push; bar glow | M10-C (App C) | No |
| 44 | 3:53 | n04 "Two of his engineers are away tonight. He comes in forty-five minutes early." | 5 | G | Roster: five small figures, two empty outlines greyed; a clock chip `45 MIN EARLY` beside the manager | outlines grey 0.8 s, hold 3 | RG_ROSTER (state 1) | No |
| 45 | 3:58 | n05–n06 "a Boeing arrives that none of his engineers know. He handles it himself, with one of them beside him to learn."; sandwiches at the desk | 10 | G | Airfield plan traced from Appendix B (runway, International Pier west, hangar east): a 737 icon taxis in at `~01:00`; the manager dot and one engineer dot go to it together; the 737 leaves at `~02:45`; the manager dot returns to the pier office | icons move; clock chips | RG_AIRFIELD (state 1) | No |
| 46 | 4:08 | n07 "…a small patch of bubbling in its left windscreen." | 6 | H | The 1989 photo of G-BJRT again, cropped to the nose; a soft circle at the bottom corner of the left windscreen; punchline "darkening & bubbling" · the captain's defect report | push into the windscreen | M02 (2/2, ~3:10 after #17) | attribution |
| 47 | 4:14 | n08–n09 not needed tomorrow; the wash team at half past seven; last week's team "was not used" | 11 | G | RG_27H strip, Saturday side: `SAT · NOT NEEDED` on the aircraft row; a marker `07:30 WASH TEAM`; a faint ghost marker behind it `last week: not used` | markers drop in, hold 3 | RG_27H (state 2) | No |
| 48 | 4:25 | n10 "Nobody asks him to. He decides…" [BEAT 1] | 5 | G | Roster again: the manager figure steps out of the "shift manager" box and walks to the aircraft icon; the box stays empty. `[P→m]` the walk carries the beat | walk 1.5 s | RG_ROSTER (state 2) | No |
| 49 | 4:30 | n11–n12 about four o'clock; the manual, briefly; ninety bolts | 10 | G | The windscreen outline from the front; clock chip `~04:00`; 90 small dots appear round the frame, a counter runs to `90` | dots stagger in 2 s, hold 3 | RG_NINETY (state 1) | No |
| 50 | 4:40 | n13 one old bolt to the stores | 4 | G | Airfield plan: a bolt icon moves from the aircraft in the hangar bay to the manned store beside it | 1 s, hold 2.5 | RG_AIRFIELD (state 2) | No |
| 51 | 4:44 | [DROP MUSIC] n14–n16 "The storeman has been in the job for about sixteen years."; "this windscreen takes a different bolt"; "He is right." [HOLD 1.5] | 14 | R+G | Strip-lit parts store at night: a counter, a beige terminal with a green screen, a tall carousel of small drawers behind. Two men seen chest to waist, faces out of frame: one holds out an open palm with one small bolt. On n15 the redacted bar from p03 burns away to: "They're 8Ds in that windscreen" (small: "words to the effect" · investigators' psychologist). `[P→m]` the HOLD rides a slow push into the bolt in the palm | locked-off then push | AI_CLIP_10_STORE_COUNTER (1/1) + RG_SENTENCE (payoff) | **Reconstruction** · attribution |
| 52 | 4:58 | n17 "…in five words. He 'did not press the point.'" | 6 | H | The real report page (para 1.17.4.2c), one line highlighted: "did not press the point" | push; highlight sweep | M10-R1 (report p. 1.17.4.2) | No |
| 53 | 5:04 | n18–n19 his reason: four years on the old windscreen; "But those old bolts were wrong as well… too short… wide enough to hold." | 12 | G | `OLD WINDSCREEN · 4 YEARS` chip; then side profiles: correct bolt (8D) and the old bolt (7D), same width, the 7D `0.1 in SHORTER` | chip 0.6; profiles 1.2; hold 3 | RG_BOLT_COMPARE (state C) | No |
| 54 | 5:16 | n20 "It should hold fifty. It holds four or five." | 5 | G | One drawer from above with 50 outlined slots; four bolts rattle into a corner | slots draw 1 s, hold 3 | RG_DRAWER | No |
| 55 | 5:21 | n21 he drives across the airfield to a store with nobody in it | 6 | G | Airfield plan: a headlight dot drives from the hangar side across to the International Pier; a label `UNMANNED STORE` (route drawn "approx.") | drive 2 s, hold 3 | RG_AIRFIELD (state 3) | No |
| 56 | 5:27 | n22–n23 "About four hundred drawers… Poor light, and to reach the drawers he has to stand in his own shadow."; glasses not on | 9 | R | A dim room under a concourse: a carousel of hundreds of small drawers with old paper labels; one weak lamp behind the camera throws a man's head-and-shoulders shadow across the drawers; a hand opens one drawer; on n23 the focus slips and the labels go soft and unreadable | drift in; focus slip | AI_CLIP_11_PIER_CAROUSEL (1/1) | **Reconstruction** |
| 57 | 5:36 | n24 "By his own account, he holds the old bolt and a new one together… They seem the same." | 6 | R | Extreme macro, yellow dim light: two small countersunk bolts held side by side between finger and thumb, rolled together; they look identical | macro drift | AI_CLIP_12_BOLTS_FINGERS (1/1) | Reconstruction (kept) |
| 58 | 5:42 | n25–n26 "He takes them back to the aircraft. Eighty-four go into the windscreen." "Each one is two-thirds of a millimetre too thin." | 9 | G | The 90-dot windscreen: 84 dots fill in amber one by one as they "go in", a counter `84`; cut to the side profiles: the caliper from the cold open closes again `0.66 mm` (callback of #3). *Replaces the script's second showing of the real photo: M01 may be used only twice, and the close (e01) needs it* | dots flip 1.2 s; caliper; hold 2.5 | RG_NINETY (state 2) → RG_BOLT_COMPARE (state A) | No |
| 59 | 5:51 | n27–n28 "the thread has the same pitch… They even seem to tighten." "Then they slip. On average, at less than a quarter of the force he has set." | 12 | G | Cutaway of one bolt in its anchor nut behind the frame: the thin bolt turns in, a dial climbs toward the target `SET 20`, click (motif). Then the threads ride over each other: the needle sticks near `~5`, the bit keeps turning; a second click, doubled and wrong. Label `AVERAGE AT SLIP: 4.7` | turn 3 s; slip 2 s; hold 3 | RG_BOLT_NUT | No |
| 60 | 6:03 | n29 stretched across the nose from a platform in the wrong place; left hand over the tool | 8 | R | Hangar at night, from behind and below: an engineer on a mobile platform beside the nose, his upper body stretched across the curved nose outside the platform rail; his left hand cupped over the bit at a bolt head, right hand on the screwdriver; head turned to the glass, face unseen; the bit keeps turning | slow push; small sway | AI_CLIP_13_NOSE_PLATFORM (1/1) | Reconstruction (kept) |
| 61 | 6:11 | n30 bolted on from the outside; cabin pressure pushes it off; nothing holds it but the bolts | 8 | G | Side section of the windscreen and frame: the screen sits on the outside of the frame; pressure arrows from the cabin push outward; the bolts glow as the only thing in the way: `CABIN` · `OUTSIDE` · `BOLTS ONLY`. *Trial extra (removable):* a 2 s second panel, a plug-type window fitted from inside, arrows pushing it into its frame | arrows pulse 1.5 s, hold 3 | RG_PRESSURE (+ trial `RG_PRESSURE_PLUG`) | No |
| 62 | 6:19 | [BEAT 1] n31 "Afterwards, he told a colleague that he had noticed one thing… the holes looked too big." n32 "He took it for the holes. Not the bolts." l01 "If that is right, he saw it. And he explained it." | 15 | G | Section through the window skin, drawn from the Appendix E photo: the correct head flush in its countersink, the thin head sunk with a ring of empty countersink. `[P→m]` the thin head sinks into place through the beat; tag bottom-right from n31: `as he later told a colleague`. On n31's second sentence a pencil-style label points at the ring: `HOLES TOO BIG`; on n32 the label slides from the hole to the bolt head and a second line appears: `BOLT TOO THIN`. On l01 the camera pushes in on the ring and the research label appears: "Investigators' psychologist, 1992" | sink 1 s; label; push | RG_COUNTERSINK | research label |
| 63 | 6:34 | n33 he signs it off himself; no second person looks | 7 | G | A technical-log entry recreated in type (wording as printed in the report): "Windscreen replaced." A signature scrawls on one line; the box below it stays empty: `SECOND INSPECTION: NOT REQUIRED` | type-on 1.5 s, signature 1 s, hold 3 | RG_TECHLOG | No |

### The lens (6:41–7:28)
| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 64 | 6:41 | l02 the psychologist wrote down why | 5 | H | The real Appendix F first page, heading "PSYCHOLOGIST'S COMMENTS" | slow push | M10-F (App F p1) | No |
| 65 | 6:46 | l03 content with our picture; "overwhelming contradictory evidence" | 9 | G | Lens card, two steps: `CONTENT WITH THE PICTURE` → punchline "overwhelming contradictory evidence" | step 1, step 2, hold 3 | `Ep04/Cards04` `LensSteps04` pattern | No |
| 66 | 6:55 | l04 "And night is when the brain has least to spare. Across studies of shift workers, accidents were thirty per cent more likely on the night shift than in the morning." | 9 | G | Two bars side by side on navy: `MORNING SHIFT` (white, height 100) and `NIGHT SHIFT` (amber); the night bar grows past the morning one and the difference lights up: `+30 %`. Research label (bottom-left, small): "Folkard, Lombardi & Tucker, 2005". Nothing else on screen | morning bar 0.5 s; night bar grows 1.2 s on "thirty per cent"; hold 3 | RG_SHIFT_RISK | research label |
| 67 | 7:04 | l05–l06 the very next night; the correct bolts, fatter | 10 | R | Another hangar, another night: a clean cloth on a bench, a neat row of small countersunk bolts and a torque screwdriver; a hand picks one bolt up, turns it, pauses | slow push | AI_CLIP_14_NEXT_NIGHT (1/1) | **Reconstruction** |
| 68 | 7:14 | l07 "…the two aircraft must be different." | 5 | G | Two aircraft silhouettes side by side: `NIGHT 1` · `NIGHT 2`; a small `≠` appears between them (his explanation) | 1 s, hold 3 | RG_TWO_NIGHTS | No |
| 69 | 7:19 | [LOW] l08 "That night, the first aircraft was still on the ground. It would not fly until morning." [HOLD 2] | 7 | G | RG_27H: the stretch from Saturday night to Sunday morning glows on the aircraft's row, label `ON THE GROUND`; the clock runs forward across it. `[P→m]` the running clock carries the hold, stopping at `SUN 08:20 · TAKE-OFF` | glow; clock runs | RG_27H (state 3) | No |

[MIDROLL]

| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 70 | 7:26 | u01 subscribe; [PAUSE] "Now. Back to five thousand metres." | 9 | G | SubscribeTag over the route map pulling out to Didcot. `[P→m]` on the pause the HUD snaps back on and the altitude counts up to `17,300 FT` | map drift; HUD count | `Extras` `SubscribeTag` + RG_ROUTE + RG_HUD | No |

### 5. Holding on · "How do you read" (7:35–10:02) · HUD on (hidden under the full-frame radar and map)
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
| 83 | 9:37 | k19–k20 "Their arms are giving out." "And they keep holding." | 9 | R | The ankles shot, full: hands locked on the ankles at the edge of the empty frame, the holder strapped in (belt webbing in frame), sky beyond; the hands re-grip once; nothing else moves | locked-off | AI_CLIP_07_ANKLES (callback of #12) | **Reconstruction** |
| 84 | 9:46 | k21–k22 later tellings give a reason; "The official report gives no reason. It records what they believed. And what they did." | 9 | G | Plan view of the One-Eleven: the wing and the rear engines outlined faintly; tag `a later TV account · not in the official report`; on k22 the outlines fade and two short lines build: `WHAT THEY BELIEVED` · `WHAT THEY DID` under `OFFICIAL REPORT` | outline 1 s; tag; swap; hold 2.5 | RG_REASON + `Tag04` | disputed tag |
| 85 | 9:55 | [BEAT 1.5] k23 "…towards a runway he does not know." | 7 | G | RouteMap: the aircraft icon moves on toward Southampton; HUD `08:46 · 5,500 FT`. `[P→m]` the moving icon carries the beat | icon moves | RG_ROUTE (state 4) + RG_HUD | No |

### 6. Southampton · "All the help I can get" (10:02–11:40) · HUD on, falling all the way
| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 86 | 10:02 | chapter card + k14 "He asks for a runway of two and a half kilometres. Southampton can offer one point eight. And the aircraft is more than a tonne over its landing weight." "That is acceptable." [HOLD 1.5] | 14 | G | ChapterCard "All the help I can get" (1.5 s) → two runways to scale, one above the other: `ASKED FOR 2,500 m` and `SOUTHAMPTON 1,800 m`; a weight chip `+1,265 kg OVER LANDING WEIGHT`. Then the RadioCall chip "That is acceptable." (stamp `08:46:30`). `[P→m]` during the hold a small aircraft icon rolls down the short runway and stops near its end | bars 1.2 s; chip; icon roll | `ChapterCard` + RG_RUNWAYS + RadioCall chip | No |
| 87 | 10:16 | d01 "The Southampton controller turns him gently, a few degrees at a time." | 8 | H+G | Southampton Airport control tower, caption "Southampton Airport tower (later photo)" (3 s) → approach plan of Southampton (runway 02, coast): the aircraft icon makes small heading changes; HUD `08:47 · 3,850 FT` | slow push; icon turns; hold 2.5 | M09 (1/1) + RG_APPROACH (state 1) + RG_HUD | No |
| 88 | 10:24 | [DROP MUSIC] d06 "The aircraft comes down through about nine hundred metres." | 4 | S+G | Haze thinning over green land, warm sun; the HUD altitude falls from `3,850` and slows as it reaches `~3,000 FT` (clock `~08:47`) | slow descent drift; HUD counts down | free stock (illustrative) + RG_HUD | No |
| 89 | 10:28 | [BEAT 2] d07 "And in the steward's hands, something moves." [HOLD 2] d08 "The captain is kicking his legs." d09 "considerably reassured" | 12 | R+G | The ankles again, lower and warmer light (a separate take). `[P→m]` the BEAT: still hands, cloth fluttering, the HUD sitting at `~3,000 FT`; on "something moves" the feet jerk; the HOLD: they kick twice and the hands grip harder, the HUD begins to fall again. On d09 a punchline: "considerably reassured" · AAIB report | locked-off; movement on cue | AI_CLIP_15_KICK (1/1) + `QuoteCard` + RG_HUD | **Reconstruction** |
| 90 | 10:40 | d10 "They still have to land." d03 "Atchison sets the wheels down, and the flaps. He has no second pilot to check him. Everything comes from memory." | 10 | G | Three gear lamps go green one by one; a flap readout steps to `45`; label `3 GREENS · FLAPS 45` (his words on the radio, 08:48); HUD `08:48 · 1,800 FT` | lamps 1.5 s, hold 3 | RG_GEARFLAP + RG_HUD | No |
| 91 | 10:50 | d04 "Talk me down all the way. I need all the help I can get." | 6 | G | RadioCall, stamp `ABOUT 08:50`, over darkened haze; HUD `1,500 FT` | words in time, hold 2.5 | RadioCall + RG_HUD | No |
| 92 | 10:56 | d05 "Seven miles. Five. Four. The controller counts him in." | 6 | G | Approach plan: range rings tick in with the voice `7` · `5` · `4 NM`; the HUD falls with them to `1,250 FT` at 4 miles | rings 1 per word, hold 2.5 | RG_APPROACH (state 2) + RG_HUD | No |
| 93 | 11:02 | d11 "At three miles, Atchison has the runway in sight." | 5 | G | Approach plan: `3 NM`; the runway outline brightens; RadioCall chip "I have the runway in sight"; HUD `08:52:30 · 950 FT` | ring; glow; hold 2.5 | RG_APPROACH (state 3) + RG_HUD | No |
| 94 | 11:07 | d12 "A short runway. A heavy aircraft. One pilot." | 6 | H+G | The Southampton runway photo again (second use, ~10 min after #15); three labels drop in with the three phrases: `1,723 m` · `+1,265 kg` · `1 PILOT` | labels 0.4 s each, hold 2.5 | M08 (2/2) + RG labels | No |
| 95 | 11:13 | [ROOM: tyres] d13 "At about five to nine, the wheels touch. The aircraft stops on the runway." | 7 | R | Long lens from the side: a T-tail twin-jet touches down, tyre smoke, engines roaring in reverse, it slows to a stop; the cockpit too far away to see detail; HUD `~08:55 · 0 FT`, then the wind bed ends: first quiet | tracking pan | AI_CLIP_16_LANDING (1/1) | **Reconstruction** |
| 96 | 11:20 | d14–d15 twenty-two minutes; "The controller tells him: 'Fantastic approach.'" [HOLD 2.5] | 10 | G | Over the landing clip's tail (aircraft stopped, heat haze): clock arc `08:33 → 08:55 · 22 MIN`, then RadioCall "Fantastic approach." `[P→m]` HUD fades out and the haze shimmers through the hold | arc 1 s; words; slow push | RG_ARC (state 2) + RadioCall over #95 tail | No |

[MIDROLL]

### 7. Afterwards · "Not a one-off" (11:30–13:14)
| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 97 | 11:30 | chapter card + a01 "Firefighters brought Tim Lancaster back in through the window frame." | 6 | R (trial) / G | ChapterCard "Not a one-off" → *trial* AI: wide and distant, fire engines at the nose of a stopped jet, small figures on a platform at the cockpit window, passengers on far airstairs. *Fallback:* RG_SIDECUT with an arrow from the roof back in through the window frame: `BACK IN THROUGH THE WINDOW FRAME` | slow push | AI_CLIP_T1_FIRE_CREW (trial) or RG_SIDECUT (state 3) | Reconstruction (if AI) |
| 98 | 11:36 | a02 "He came round as they lifted him." a03 on his back against the roof, he could breathe | 10 | S+G | White light through haze, out of focus, slowly sharpening. Card (paraphrase, no quote marks): `on his back against the roof · he could breathe` · his account, in the AAIB report | fade up from white 2 s; card | free stock (illustrative) + `Card04` | attribution |
| 99 | 11:46 | a04 broken bones, frostbite; five months later flying again | 6 | G | Two chips: `FRACTURES · FROSTBITE`, then `FLYING AGAIN · 5 MONTHS`; tag `press reports` | chips 0.6 s each, hold 2.5 | `Card04` + `Tag04` | disputed tag (until fact-checked) |
| 100 | 11:52 | a05 the windscreen found in the countryside; eleven bolts still in it | 7 | G | RouteMap close on Didcot: a pin `CHOLSEY`; the windscreen outline with `11` bolts lit. *Trial extra:* 3 s of a windscreen panel lying in long grass | pin 0.5; bolts 1 s; hold 3 | RG_ROUTE (state 5) + RG_NINETY (state F) (+ AI_CLIP_T2_FIELD) | No (Reconstruction if AI) |
| 101 | 11:59 | a06 "Investigators tried bolts of the same thin size in the same kind of nut. They slipped, again and again." | 7 | G | Bars of the slip tests on thin (8C) bolts in the right kind of nut: 20 bolts, each a short bar stopping between 1 and 7, a dashed line high above `SPEC 15`; label `MAX 12 · AVG 4.7` | bars stagger 1.5 s, hold 3 | RG_TORQUE_TESTS | No |
| 102 | 12:06 | a07 "Then the airlines checked other One-Elevens. Four were flying with wrong bolts in a windscreen." | 7 | G | A row of One-Eleven icons, a check mark passing along them; four flag amber: `2 BRITISH AIRWAYS · 2 ANOTHER AIRLINE` (no "thin" label: those were the short bolts) | flags 1.2 s, hold 3 | RG_FLEET | No |
| 103 | 12:13 | a08 "…did not stop at one tired man on one bad night." a09 "his shortcuts were probably not new… his managers had never directly watched how a shift manager worked." | 13 | H+G | The real report cover, then three short lines build over it, darkened: `ONE MAN, NO SECOND CHECK` · `SHORTCUTS PROBABLY NOT NEW` · `MANAGERS NEVER WATCHED THE WORK DIRECTLY` | push; lines 1 s each; hold 3 | M10-R0 (cover) + RG_CAUSES | No |
| 104 | 12:26 | a10 an explanation for each mistake | 6 | G | Five cue chips from Appendix F (storeman's word · bolt match · deep heads · next night · no catalogue) each get a small stamp `EXPLAINED` | stamps 0.4 s each, hold 2.5 | RG_CUES | No |
| 105 | 12:32 | a11 "Nigel Ogden later spoke of post-traumatic stress. He stopped flying." | 6 | G | Plain line over dark, nobody pictured: `NIGEL OGDEN · stopped flying`; tag `his later interviews` | fade, hold | `Card04` + `Tag04` | disputed tag |
| 106 | 12:38 | a12 Atchison commended by the Queen | 5 | H | The real London Gazette page (issue 52767), his entry highlighted | push; highlight | M11 (1/1) | No |
| 107 | 12:43 | a13 "He chose not to take part in the television programme… What we have of him are his words, in the transcript." | 7 | H | The real transcript's last page ("fantastic approach"), slow push across his lines | slow push | M10-A3 (transcript, last page) | No |
| 108 | 12:50 | a14–a15 "the picture you may have seen… It comes from that programme." | 6 | G | Black; an empty white photo frame, nothing inside it; on a15 a tag inside the empty frame: `from a 2005 TV programme` | frame draws 1 s; tag | RG_EMPTY_FRAME | No |
| 109 | 12:56 | a16 "No photograph of it is known. It happened anyway." | 6 | H | The real report page, para 1.1: "where he had remained throughout the descent and landing" highlighted | push; highlight | M10-R3 (report p. 1.1) | No |

### Close · "Say it twice" (13:02–13:44)
| # | Time | Line | Dur | Mode | What is on screen | Motion / build | Source / ID | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 13:02 | [DROP MUSIC] chapter card + e01 "Two-thirds of a millimetre." | 5 | H | ChapterCard "Say it twice" → the AAIB bolt photo exactly as shot #1 | same slow push as #1 | M01 (2/2, ~13 min after #1) | No |
| 111 | 13:07 | e02 "So forget how you know this ends." [REWIND] | 5 | G | REWIND, 3 s, existing placements run backwards (not new uses): #95 landing → #83 ankles → #37 the descent → #29 the mist → #42 the hangar → #51 the counter → lands on the first frame of #112: a bolt in an open hand. Sound: tape rewind built from the wind bed and the click | 0.45 s per shot, chroma streaks | RG_REWIND (from `ShortsEp02/Short.tsx` flash-forward/rewind treatment) | Reconstruction |
| 112 | 13:12 | e03–e05 "You have worked in this store for sixteen years. The man in front of you runs the shift. He has thirty-three years of service. He is holding the wrong bolt. You have told him. He has decided." | 14 | R | POV from behind the store counter: across it, a man in overalls seen from the chest down holds out his open palm, one small bolt in the middle of it; strip light hum; the carousel blurred behind him. Stamp `SAT 9 JUNE 1990 · ~04:00` | very slow push to the bolt | AI_CLIP_17_STORE_POV (1/1) | **Reconstruction** |
| 113 | 13:26 | [QUESTION] e06 "Do you say it again?" [BEAT 3] | 7 | R+G | Same placement: `[P→m]` during the beat the hand slowly closes around the bolt and lowers; one torque click, alone. Comment card: "Say it twice, or let it go?" · "Tell us in the comments." | hand closes; card | AI_CLIP_17 (same placement) + `Comment04` | Reconstruction |
| 114 | 13:33 | z01 next episode + subscribe | 5 | G | 3 s preview of the next episode (TBD, free licence) + SubscribeTag | — | `SubscribeTag` | No |
| 115 | 13:38 | END SCREEN 20 s | 20 | G | Silent Subscribe slot + next-episode slot. No memorial card | — | end screen | No |

(Rows 116–118 are the three trial extras, judged in the first cut: `RG_PRESSURE_PLUG` (#61), AI_CLIP_T1 (#97), AI_CLIP_T2 (#100).)

**Line coverage check:** c01–c08 #1–13 · p01–p03 #14–16 · s01–s12 #17–26 · x01–x18 #27–41 · n01–n33 #42–63 ·
l01 #62, l02–l08 #64–69 · u01 #70 · chapter 5 in v2 order: k01–k13 #71–78, d02 #79, k15–k17 #80–81, k18–k23 #82–85 ·
chapter 6 in v2 order: k14 #86, d01 #87, d06–d09 #88–89, d10 + d03 #90, d04 #91, d05 #92, d11 #93, d12–d15 #94–96 ·
a01–a16 #97–109 · e01–e06 #110–113 · z01 #114.

**New-information check:** longest single placements are #62 (15 s, three builds), #71 (15 s, live line and clock),
#86 (14 s, runways then the rolling icon),
#51 and #112 (14 s, both deliberate slow beats), #76 (14 s, labels moving). Never more than two AI shots in a row
(#36–37 and #31–32 are the maximum), and every AI run is broken by a graphic or a real page.

---

## Pause audit (rule 6)
| Script pause | Row | Carried by | Status |
| --- | --- | --- | --- |
| c05 → [BEAT 1.5] | #9 | wind, debris, handheld shake | OK |
| c08 [PAUSE] | #12 | knuckles tighten, cloth snaps | OK |
| p03 [PAUSE] + [HOLD 2] | #16 | redacted bar pulses with the click; slow push | Fixed (script cue was a static title card) |
| x07 [BEAT 1] | #31 | harness straps whipping, mist streaming | OK |
| x15 [PAUSE] | #38 | London's reply letters blown off the card | Fixed (a radio card alone would be static) |
| x18 [PAUSE] | #41 | HUD clock spinning back 27 h | OK |
| n10 [BEAT 1] | #48 | manager figure walks out of his box | Fixed (script gives no picture) |
| n16 [HOLD 1.5] | #51 | slow push into the bolt in the palm (the quote card sits over moving footage) | Fixed (script cue was a quote card) |
| n31 [BEAT 1] | #62 | the thin head sinks into the countersink (tag "as he later told a colleague" fades in) | OK |
| l08 [HOLD 2] | #69 | clock running across the "on the ground" stretch to Sunday 08:20 | Fixed (script gives no picture) |
| u01 [PAUSE] | #70 | HUD returns, altitude counts up | OK |
| k06 [BEAT 1] | #74 | pictogram slides 6–8 in along the ruler | OK |
| k16 [HOLD 2] | #80 | slow push + highlight sweep on the real page; HUD seconds tick | Fixed (radio card alone would be static) |
| k22 → [BEAT 1.5] | #85 | route icon moving on | OK |
| k14 [HOLD 1.5] (now in ch. 6) | #86 | aircraft icon rolls down the short runway | Fixed (script cue was a quote card) |
| d06 → [BEAT 2] | #89 | cloth flutter, still hands, HUD resting at ~3,000 ft (the kick must not start early) | OK, but the take must hold still for 2–3 s: reject takes that move early |
| d07 [HOLD 2] | #89 | the kicks; HUD starts falling again | OK |
| d15 [HOLD 2.5] | #96 | heat haze over the stopped aircraft; HUD fade | OK |
| e06 [BEAT 3] | #113 | the hand closes round the bolt | OK |
No written pause is left over a still or a static card.

---

## AI clips (17 + 2 trial; 20 placements = 17 + 3 cold-open callbacks, plus the Rewind run; ≈3:00 on screen)
Rules (playbook §4, CLAUDE.md, creator 14 Dec 2026): every prompt starts "Full-frame documentary footage, no border, no
on-screen text"; never "35mm" or any archive look (FilmLook adds the 1990 grade in the edit); emptiness described
positively; never "body"; real people only as anonymous figures (backs, hands, silhouettes, out of focus), faces never
visible; no logos, no readable airline names or registrations (aircraft in plain unmarked white-and-grey paint); no
blood, no injury. Each clip used once; the only repeats are three cold-open flash-forwards paid by the real moment
(01, 02, 07) and the Rewind run (existing placements reversed). Clip length = longest use + 1–2 s. Check every take frame by frame (faces, extra
figures, text, logos, period: no glass cockpits, no modern liveries, no phones) and log it in `flow/CLIP_REVIEW.md`.
**The captain outside (01, 02, 07, 08, 15):** never the front three-quarter close view of the nose with the man hanging
out (that is the TV film's famous frame, S9); our views are from above-behind, from inside, from below at the ankles,
and through the side window as a blur. Reject any take where his face is visible or where he looks limp in a way that
reads as dead; reject any take with a mark on skin.

| ID | Rows | Length | Final prompt |
| --- | --- | --- | --- |
| AI_CLIP_01_CAPTAIN_ROOF | #6 (flash-forward), #32 | 8 s | Full-frame documentary footage, no border, no on-screen text. Air-to-air view from slightly above and behind the left side of a 1960s-design British twin-jet airliner climbing through bright clear morning sky: two engines mounted on the rear fuselage, a high T-tail, plain white and grey paint with no markings. The left front cockpit windscreen panel is missing, leaving a dark empty rectangle. A small figure in a dark pilot's uniform is pressed on his back across the top of the cockpit roof just behind the empty window by the wind, arms trailing back toward the tail, head turned away from the camera, legs disappearing down through the window frame. His clothing ripples hard in the slipstream. The figure is small, about one tenth of the frame height; his face is not visible. Far below, hazy green English fields. Steady chase-plane camera with slight drift, warm sun from the right, crisp natural colour of the early 1990s. |
| AI_CLIP_02_CAPTAIN_INSIDE | #9–10 (flash-forward), #36 | 9 s | Full-frame documentary footage, no border, no on-screen text. Inside a cramped airliner cockpit of around 1990 with round analogue dials, camera low behind the left pilot seat looking forward. The left windscreen is gone: an empty frame filled with bright white-blue sky, wind roaring in. In the foreground two forearms in white shirt sleeves, seen from behind with the holder's head out of frame, are locked around the waist of a man whose upper half is outside through the window opening; only his dark uniform trousers and belt are inside the cockpit. Charts, papers and small debris stream past toward the camera; the control column shakes. No faces are visible anywhere. Handheld, shaking with the airflow, hard daylight. |
| AI_CLIP_03_HARNESS | #21 | 10 s | Full-frame documentary footage, no border, no on-screen text. Bright morning light in the cockpit of an airliner of around 1990 during a calm climb, seen from behind and slightly beside the left pilot seat. A pilot's hand presses the release bar on a four-point harness buckle at his lap; the two shoulder straps slide back off his shoulders over the top of the seat. Then the hand eases the lap strap a little looser. Only the hand, the white shirt shoulder and the seat back are visible; no face. Through the windscreen, blue sky and thin cloud below. Calm, slow push in, quiet. |
| AI_CLIP_04_MIST | #29 | 11 s | Full-frame documentary footage, no border, no on-screen text. Interior of a single-aisle airliner cabin of around 1990, seen from the front galley curtain looking back down the aisle; the passengers are seen only as the backs of heads above the seat backs; a meal trolley stands in the aisle. Calm for one second, then in an instant the whole cabin fills with thick white mist, napkins and papers fly forward toward the camera, the curtain whips, the trolley rattles. No faces visible, no logos, no readable text. Camera locked off, then shaking. |
| AI_CLIP_05_SEAT_EMPTY | #31 | 6 s | Full-frame documentary footage, no border, no on-screen text. The left pilot seat of an airliner cockpit of around 1990, seen from just behind and to the right: the seat is empty, its released shoulder harness straps whipping in a violent wind. The windscreen in front of it is an empty frame of white sky; white condensation mist streams out through the opening. A broken cockpit door panel lies across the radio panel on the console between the seats. Deserted; the only movement is wind, straps and mist. Handheld, shaking. |
| AI_CLIP_06_THROTTLES | #37 | 12 s | Full-frame documentary footage, no border, no on-screen text. Cockpit of an airliner of around 1990, from behind and to the right of the right-hand pilot seat: a pilot's right hand grips two throttle levers on the centre console and pulls them fully back. Outside the windscreen the horizon tilts and rises steeply as the nose pushes down into a dive; wind roars in from the left, papers fly across the cockpit. The camera tilts down to an oxygen mask hanging in its holder beside the seat, swinging, untouched. Only the pilot's right arm, shoulder and the back of his headset are visible; his face is never visible. Handheld, hard light. |
| AI_CLIP_07_ANKLES | #12 (flash-forward), #83 | 11 s | Full-frame documentary footage, no border, no on-screen text. Close shot low in an airliner cockpit of around 1990: a pair of legs in dark uniform trousers and dark socks runs from beside the control column up and out through an empty windscreen frame into bright sky. Two hands grip the ankles firmly; the holder's forearms in white shirt sleeves come from the lower left, and a lap-belt strap crosses the bottom of the frame where he sits strapped into a fold-down seat. The trouser cloth snaps in the wind; the knuckles tighten and re-grip once. No faces, nothing else in frame. Locked-off camera, hard daylight. |
| AI_CLIP_08_SIDE_WINDOW | #39 | 8 s | Full-frame documentary footage, no border, no on-screen text. From inside an airliner cockpit of around 1990, a small square side window beside the left seat. Pressed against the outside of the glass is a blurred, indistinct shape of white shirt cloth and an arm, flattened by the wind, entirely out of focus, no features visible. Beyond it, bright sky. In the foreground two hands reach to the window frame and pull hard. Shallow focus that stays on the frame edge and never sharpens on the shape. Handheld, shaking with the airflow. |
| AI_CLIP_09_HANGAR_NIGHT | #42 | 14 s | Full-frame documentary footage, no border, no on-screen text. Night, a wet airport apron under orange sodium floodlights, around 1990, no rain falling. Slow push across the puddles toward a large aircraft maintenance hangar with its doors partly open; just inside the doors sits the nose of a 1960s-design twin-jet airliner, plain paint, lit by white strip lights inside. Reflections in the puddles, still air. Deserted; no readable signs, no logos. |
| AI_CLIP_10_STORE_COUNTER | #51 | 16 s | Full-frame documentary footage, no border, no on-screen text. A small aircraft parts store at night around 1990, harsh white strip light: a counter; on it a beige computer terminal with green text on its screen (unreadable); behind it a tall rotating carousel cabinet of many small labelled drawers. Two men stand either side of the counter, seen only from chest to waist, their faces out of frame. One, in work overalls, holds out an open palm with a single small countersunk steel bolt in it. The other, behind the counter, rests one hand flat on the counter. Camera locked off for six seconds, then a very slow push in to the bolt in the palm. No readable text, no logos. |
| AI_CLIP_11_PIER_CAROUSEL | #56 | 11 s | Full-frame documentary footage, no border, no on-screen text. A dim, deserted storeroom beneath an airport concourse at night around 1990: a tall rotating carousel of hundreds of small metal drawers with old, faded paper labels. A single weak lamp is behind the camera, so the shadow of a man's head and shoulders falls across the drawers. A hand pulls one small drawer open. Slow drift in; then the focus slips so the drawer labels become soft and unreadable. Yellowish, poor light. |
| AI_CLIP_12_BOLTS_FINGERS | #57 | 8 s | Full-frame documentary footage, no border, no on-screen text. Extreme macro in dim yellowish light: two small steel countersunk bolts held side by side between a man's forefinger and thumb, while the forefinger and thumb of his other hand roll them together; they look identical. Shallow depth of field, dust in the light, slow drift. Only fingers and bolts in frame. |
| AI_CLIP_13_NOSE_PLATFORM | #60 | 10 s | Full-frame documentary footage, no border, no on-screen text. Inside an aircraft hangar at night around 1990, white strip lights. From behind and below: an engineer in overalls stands on a wheeled metal work platform beside the nose of an old twin-jet airliner. He stretches his upper body across the curved nose, outside the platform's safety rail, to reach the row of countersunk bolts around a new cockpit windscreen. His left hand is cupped over a screwdriver bit on a bolt head; his right hand turns the screwdriver handle. His head is turned toward the glass, away from the camera; his face is not visible. Slow push, slight sway. |
| AI_CLIP_14_NEXT_NIGHT | #67 | 12 s | Full-frame documentary footage, no border, no on-screen text. Another aircraft hangar at night around 1990, strip light. On a workbench, a clean cloth with a neat row of small countersunk steel bolts laid out ready, a torque screwdriver beside them. A hand enters, picks up one bolt, turns it in the light, pauses, and puts it back in the row. Only the hand and the bench in frame. Slow push. |
| AI_CLIP_15_KICK | #89 | 14 s | Full-frame documentary footage, no border, no on-screen text. Close shot low in an airliner cockpit of around 1990, warmer, lower morning light than before and haze outside: a pair of legs in dark uniform trousers and dark socks runs from beside the control column up and out through an empty windscreen frame. Two hands in white shirt sleeves grip the ankles; a lap-belt strap crosses the bottom of the frame. For the first three seconds nothing moves except the cloth in the wind. Then the feet jerk and kick twice, strongly, and the hands grip harder. No faces. Locked-off camera. |
| AI_CLIP_16_LANDING | #95, Rewind | 10 s | Full-frame documentary footage, no border, no on-screen text. Morning, light haze, a short runway with grass either side near the south coast of England. Long lens from the side: a 1960s-design twin-jet airliner with rear-mounted engines and a high T-tail, plain white and grey paint with no markings, touches down from the left, a puff of tyre smoke, engines roaring in reverse; it rolls and slows to a stop on the runway. The cockpit is too far away to see any detail. Tracking pan, heat shimmer. |
| AI_CLIP_17_STORE_POV | #112–113 | 22 s | Full-frame documentary footage, no border, no on-screen text. Point of view from behind the counter of a small aircraft parts store at night around 1990, harsh strip light. Across the counter, a man in work overalls, seen only from the chest down, holds his open palm out toward the camera with one small countersunk steel bolt in the centre of it. Behind him, out of focus, a tall carousel of small drawers. Almost no movement for fourteen seconds, a very slow push toward the bolt; then the hand slowly closes around the bolt and lowers out of frame. No faces, no readable text. |
| AI_CLIP_T1_FIRE_CREW (trial) | #97 | 7 s | Full-frame documentary footage, no border, no on-screen text. Long lens, wide and distant: an old twin-jet airliner stopped on a runway on a hazy morning; red fire engines and a small white ambulance parked by its nose; small firefighters in yellow helmets on a platform at the cockpit; far away, passengers walking down airstairs at the front and rear. Everyone small and indistinct, no faces, nothing graphic. Slow push. |
| AI_CLIP_T2_FIELD (trial) | #100 | 5 s | Full-frame documentary footage, no border, no on-screen text. A curved aircraft cockpit windscreen panel lying flat in long summer grass at the edge of an English field on a bright day, a few bolts still in the metal edge of its frame; insects, wind in the grass. Deserted. Slow push in. |

Trim order if AI runs long: #10 (punch-in), #57, the trials.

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
| RG_BOLT_COMPARE | Side profiles: A) 8D vs 8C with caliper `0.66 mm`; B) the two overlap; C) 8D vs 7D, `0.1 in shorter` | 8D dia 0.1865–0.1895 in, shank 0.8 in, 10 UNF; 8C dia 0.1605–0.1639 in, 0.8 in; 7D dia as 8D, 0.7 in; same thread pitch | #3, #5, #53, #58 |
| RG_COUNTERSINK | Section through the window: correct head flush, thin head sunk with a ring of empty countersink; pencil label `HOLES TOO BIG` slides to `BOLT TOO THIN`; tag `as he later told a colleague` | App E (heads ~1.9× life size); 8C head 27 % less area (1.16.3); App F (colleague's account) | #62 |
| RG_BOLT_NUT | One bolt turning into a floating anchor nut behind the frame; dial climbs toward `SET 20`; threads slip near ~5; bit keeps turning | manual 15 lbf in, set 20; slip avg 4.7, max 12 (1.16.1, 1.17.4.2d); Kaylock floating anchor nut, inside of frame | #59 |
| RG_PRESSURE (+ trial PLUG) | Windscreen fitted from outside; cabin pressure pushes it off; only the bolts hold | 1.6.3 (not a plug; 90 bolts from outside); 7.5 psi optional | #61 |
| RG_NINETY | Windscreen front outline with 90 bolt positions. States: 0 nose drawing, left screen lit; 1 ninety dots + `~04:00`; 2 84 amber + 6 grey (the 6 at the outboard corner-post strip, later amber); E empty frame, one bolt left; F 11 bolts in the found windscreen | 90 / 84 / 6 (1.12.1); 6 at the outboard corner post fairing strip (1.17.4.2c); 1 left in frame, 11 in screen (1.3, 1.12.1). Positions round the frame drawn evenly (not surveyed) | #24, #40, #49, #58, #100 |
| RG_FLIGHTDECK | Top-down flight deck: seats, columns, the console between the seats with its `RADIO PANEL`, door, jump seat behind left seat, galley; crew dots | 1.1: door blown across the radio/nav console; No 3 steward at the waist; purser arm through the jump-seat belts behind the left seat; No 2 steward into the left jump seat, holds the ankles until after landing | #22, #35, #73, #75 |
| RG_SIDECUT | Side cutaway of the nose: pictogram bent back over the roof, legs inside resting against the column (soft, "it seems"); state 2 slides out on a ruler `6 to 8 inches`; state 3 arrow back in through the window frame | 1.1, 2.1, 3(a)(iv) | #33, #74, #97 fallback |
| RG_ATTITUDE | Aircraft icon: `6° DOWN`, `25° RIGHT`, `AUTOPILOT OFF` | 1.11.2 (degree signs lost in the PDF: confirm 6° and 25° on the scan) | #34 |
| RG_DECOMP | Air leaving in 1.1–1.5 s; force arrow `≈2.4 TONNES` | 1.13–1.46 s; 5,357 lb (1.17.7) | #30 |
| RG_ROUTE (`RouteMap`) | Dark relief of southern England. States: 1 BHX → Málaga arrow, `81 PASSENGERS`; 2 climb to Didcot; 3 Gatwick vs Southampton options; 4 on toward Southampton; 5 Cholsey pin | heading 195°M after Didcot; Southampton runway 02; Cholsey (1.12) | #18, #28, #70, #78, #85, #100 |
| RG_DESCENT | Profile 17,300 → 11,000 ft with clock 08:33:00 → 08:35:28, speed chip, `AUTOPILOT ON` | 148 s, 4,600 ft/min, 340 kt peak (1.11.2) | #71 |
| RG_SECTOR | Radar-style sector display with real callsigns moving; "HOW DO YOU READ" stacking | App A: BAW 218, DAN 231, BAL 224A, EIN 522, RYR 506, PAA 34; clock 08:34–08:38 | #76 |
| RG_RUNWAYS | Two runways to scale; weight chip | asked ≥2,500 m; told max 1,800 m (App A); runway 02 1,723 m (1.10); landing weight 40,725 vs 39,460 kg max (1.6.2) | #86 |
| RG_APPROACH | Southampton approach plan: heading changes; range rings 7/5/4/3 NM; runway glow | App A ranges and headings (180, north, 025); 4 miles at 1,250 ft, 3 miles at 950 ft | #87, #92, #93 |
| RG_GEARFLAP | Three green gear lamps; flaps 45 | App A "three greens er and flaps forty five" (08:48) | #90 |
| RG_HUD | Local clock + altitude (see table); in ch. 6 it only falls, resting at ~3,000 ft through the kick | as table | ch. 3, 5, 6 |
| RG_SHIFT_RISK | Two bars: morning shift vs night shift, the night bar 30 % taller, `+30 %`; research label "Folkard, Lombardi & Tucker, 2005" | R5 (`research/lens_research.md`): relative accident risk night vs morning ≈ 1.3 | #66 |
| RG_27H | Timeline SAT 04:00 → SUN 08:33; spin-back; wash-team marker; "on the ground" until Sunday morning | change ~04:00–06:00 local (1.17.4.1); wash 07:30 local; next-night change Sat night; take-off 08:20; 27 h (3(a)(vii)) | #41, #47, #69 |
| RG_SENTENCE | Redacted line → "They're 8Ds in that windscreen" (small "words to the effect" · investigators' psychologist) | App F (b) | #16, #51 |
| RG_AIRFIELD | Birmingham plan traced from Appendix B: runway, International Pier (west), hangar (east); 737 visit; the walk to the manned store; the drive to the unmanned store (drawn "approx.") | App B; 1.17.3.2; 1.17.4.1 (737 ~01:00–02:45 local) | #45, #50, #55 |
| RG_ROSTER | Five figures + two empty outlines; `45 MIN EARLY`; state 2 the manager leaves his box | 1.17.4.1 (shift of five; two absent; no supplement on Fridays); 2.2.3.2 | #44, #48 |
| RG_DRAWER | 50 slots, 4 bolts | min stock 50; 4 or 5; four when checked (1.17.4.2c) | #54 |
| RG_TECHLOG | Recreated log entry, one signature, empty second box | 1.17.4.2f wording; 1.17.1.3 | #63 |
| RG_TWO_NIGHTS | Two aircraft, `NIGHT 1` / `NIGHT 2`, `≠` | 1.17.4.2e | #68 |
| RG_87 | One-Eleven silhouette fills with 87 dots | 81 + 4 + 2 (1.1) | #14 |
| RG_ARC | Clock arcs: `12 MIN` (08:33–08:45), `22 MIN` (08:33–08:55) | App A; 1.1 | #81, #96 |
| RG_REASON | Plan view, wing and engines outlined; disputed tag → `OFFICIAL REPORT` · `WHAT THEY BELIEVED` · `WHAT THEY DID` | S16 (lead only, tagged); S1 silent | #84 |
| RG_TORQUE_TESTS | 20 short bars 1–7, spec line 15, `MAX 12 · AVG 4.7` | 1.16.1 | #101 |
| RG_FLEET | One-Eleven icons, 4 flagged | 1.16.3 (BA 2 aircraft / 41 short bolts; other airline 2 of 4 / 107) | #102 |
| RG_CAUSES | Three lines over the report cover | 3(b), 2.2.5 | #103 |
| RG_CUES | Five cue chips stamped `EXPLAINED` | App F (a–e); 1.17.5 | #104 |
| RG_EMPTY_FRAME | Empty photo frame; tag `from a 2005 TV programme` | S9 | #108 |
| RG_CLOCKSTAMP | Mono clock / place-date stamps | — | #4, #17, #42, #112 |
| RG_REWIND | 3 s backwards run of listed placements, lands on #112 frame 1 | placement list in #111 | #111 |

---

## Real media (licence status)
| M | File | Licence | Status | Uses |
| --- | --- | --- | --- | --- |
| M01 | AAIB bolt-head comparison, Appendix E ("BA_5390_Screw_comparison.jpg", Commons) | OGL v3.0 | Listed in sources.md; confirm on the file page | #1–2, #110 (2/2) |
| M02 | G-BJRT at Birmingham, 15 Jul 1989, BA livery (Rob Hodgkins) | CC BY-SA 2.0 | Listed; confirm on the file page | #17, #46 (2/2) |
| M03 | G-BJRT at Gatwick, 9 Jul 1984, British Caledonian (Andrew Thomas) | CC BY-SA 2.0 | Listed; confirm | #23 |
| M04 | Birmingham Airport, Aug 1989 (Roy Hughes, geograph) | CC BY-SA 2.0 | [confirm on file page] | #20 |
| M05 | Didcot Power Station, 12 Jun 1988 (Christopher Hilton, geograph) | CC BY-SA 2.0 | [confirm] | #27 |
| M06 | BAC One-Eleven flight deck, museum aircraft (G-AVMO, Alan Wilson, CC BY-SA 2.0; or Museum of Flight, Ad Meskens, CC BY-SA 3.0): pick the one without people or readable logos | CC BY-SA | [confirm] | #19, #72 (2/2) |
| M08 | Runway at Southampton Airport (David Dixon, geograph) | CC BY-SA 2.0 | [confirm] | #15, #94 (2/2) |
| M09 | Southampton Airport control tower (Roy Gray, geograph) | CC BY-SA 2.0 | [confirm] | #87 |
| M10-* | AAIB Report 1/92 pages (Commons scan / gov.uk appendices): R0 cover; R1 para 1.17.4.2c; R2 para 1.15; R3 para 1.1; A transcript p1; A2 transcript 0745 page; A3 transcript last page; C shift chart; F psychologist p1 | OGL v3.0 | Listed; each page crop is a separate still, each used once | #26, #43, #52, #64, #80, #82, #103, #107, #109 |
| M11 | London Gazette issue 52767, supplement p. 27 | OGL v3.0 (Gazette content) | **Not yet in the images table**: confirm the licence on thegazette.co.uk and add it to sources.md | #106 |
| — | Stock: high cloud tops, haze over land, white light | Pexels/Pixabay licence | to find; illustrative only | #11, #88, #98 |
| — | Not used: Wikimedia Foundation explainer video (not viewed; it's someone else's film); Linate 1987 photo (GFDL); any PA/agency photo; the TV still | — | excluded | — |

Stills ledger (≤2 uses, ≥90 s apart): M01 0:00 / 13:02 · M02 0:58 / 4:08 · M06 1:11 / 7:50 · M08 0:44 / 11:07 · all
other stills ×1.

---

## Sound effects matched to shots
| Row(s) | Sound | Notes |
| --- | --- | --- |
| #1–3 | quiet hangar hum | room tone, no music |
| #4 | strip-light flicker buzz | (no rain: the night's weather is not known) |
| #5, #13, #16, #59 (×2), #113 | the torque-screwdriver click (motif) | one recorded click; doubled and slightly detuned for the slip (#59); alone at #113 |
| #6 | white-flash sting into high wind | |
| #7–8, #38, #77, #79, #80, #86, #91, #93, #96 | radio static bed + squelch on each card or chip | narrator on a radio filter; never acted |
| #9–12, #29–41, #71–95 | **one continuous cockpit wind bed**, from the bang (#29) to touchdown (#95), thinning with height | the cold-open wind is a preview of it |
| #29 | the bang: a short, dry, very loud thump + pressure whoosh; cutlery and trolley rattle | the loudest sound of the film |
| #30 | rushing air, 1.3 s | |
| #34 | a single warning tone as `AUTOPILOT OFF` lights | generic tone, not a real BAC recording |
| #38 | reply text torn away by a wind gust | |
| #42–63 | strip light, tools on metal, distant hangar ambience; no music n14–n17 (#51–52) | |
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
| #95 | tyres touching, reverse thrust, then the wind bed stops: first quiet | |
| #108–109 | silence | |
| #111 | tape rewind built from the wind bed and the click | |
| #112 | strip light hum, a distant hangar door | |

---

## Risks (YouTube policy and house rules)
1. **Captain-outside reconstructions.** Allowed by the creator (14 Dec 2026) and within YouTube rules if there is no
   injury, no gore and nothing that reads as a corpse. Every such shot carries "Reconstruction"; tick "altered or
   synthetic content". Reject takes with a visible face, skin marks, or a limp, lifeless look.
2. **Imitating the 2005 TV film.** Its famous frame (front three-quarter close of the nose, man hanging out) must not
   be copied, in the video or the thumbnail. Thumbnail idea 1 in `script.md` ("nose in three-quarter view") is close to
   that composition. **Suggested alternative framing for thumbnail 1:** an air-to-air view from above and behind the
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
6. **Mass-produced AI perception.** 17 clips, ≈3:00 of ~14:30 (above ep04's ~2:00). If the cut feels AI-heavy, trim in
   the order given and lean on the report pages.
7. **Facts in pictures.** Chapter 5–6 order now follows the transcript, so the HUD only falls; check its values against
   App A once more after re-timing. Degree values 6°/25° to confirm on the scan; "five months" carries a `press reports`
   tag and Ogden's PTSD a `his later interviews` tag until fact-checked; the k21 reason is tagged as a TV account; the
   "+30 %" bar must match the figure in `research/lens_research.md` exactly (night vs morning, not vs day average).
8. **Licences to confirm on the file pages** before render: M04–M09, M11 (Gazette), and the cockpit photo choice.
9. **Radio words** are read by the synthetic narrator from the official transcript, never presented as the real audio
   and never voiced in an imitation of the co-pilot.
