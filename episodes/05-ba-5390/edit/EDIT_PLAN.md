# Episode 05 edit plan: British Airways 5390

This plan follows script.md v4 (final), not shots.md where the two differ. Every line id is listed below, in order, with the picture that is actually on screen. The same plan is the data the composition `Ep05-Episode` runs on: `remotion/src/Ep05Edit/plan05.ts`. The shot table at the end is generated from that file, so the two cannot drift apart. Commands and links are in `edit/README.md`.

**Timing is real.** The cut now runs on `voice/timeline_en_v1.csv`, the picked English narration v1 (14:06 of narration; 14:26.7 with the end screen). `edit/timeline_estimated.csv` is used only when that file is missing. Regenerate the table with `node scripts/render-ep05-edit.mjs plan`.

## Picture sources

Only these sources are used:

- **AI clips:** the trimmed, cropped masters in `flow/cut/*.mp4`, within the clean ranges in `flow/CLIP_REVIEW.md`, never the raw clips. Each clip plays at or above the minimum speed the review allows (0.6 unless the review says otherwise). If a clip's clean range is shorter than its line, the resolver ends the clip at the end of the range and hands over to a planned cover shot. It never holds a frozen frame.
- **Graphics:** the Ep05 graphics, including the 3D route maps.
- **Creator stills** from `flow/stills/`, with a slow push and a grade. They are used for #p02/#d03, #s03, #k07, #k08, #k20–k21, #a02, #a03/#x16 and #e03, and as the n29 cover.
- **Real photographs:** M01 (the AAIB bolt heads) and M02, M03, M06 (Wikimedia Commons, CC BY-SA 2.0, licences confirmed on the file pages; see `sources.md`) are in. Each CC photo carries "Photo: <author> · CC BY-SA 2.0" bottom right for the whole shot, the year and place caption bottom left, over a soft dark band. M09 is dropped: d02 runs over the darkened Southampton map. The photo files sit in `remotion/public/episodes/05/photos/` and are not in git (as in episode 04).

## The five strongest moments (CLIP_REVIEW.md) anchor the open and the peaks

| Moment | Where it lands |
| --- | --- |
| `07_ANKLES_b` (the whole cut) | Cold open c08 "They do not let go" (0:23). Planned callback on k20x "They keep holding". |
| `01_CAPTAIN_ROOF_a` 2.8–8.0 | Cold open c06 and c08. Peak at x08 "bent him back across the roof". |
| `04_MIST_a` 1.0–3.0 | x02 "A bang." The bang lands on the line. |
| `15_KICK_a` 2.7–4.4 | d07 "something moves". The kick is synced to the phrase. |
| `05_SEAT_EMPTY_a` (whole) | x07 "His seat is empty." The darker `05_b` runs under the c05 radio card that opens the film. |

These come close behind and also carry peaks: 07_ANKLES_a at c06 and the k19 callback, 12_BOLTS_FINGERS_a at n24, 08_SIDE_WINDOW_a at x16, and 18_RUNWAY_FRAME_a at d11 (push from 100 to 112 %).

## Gap answers (CLIP_REVIEW.md), in order of preference: another master, then a creator still, then a graphic

| Gap | Answer | Strength |
| --- | --- | --- |
| #6 bear hug (c06) | `07_ANKLES_a`: the hands on the ankles | good |
| #36 bear hug (x12) | Flight-deck plan graphic: the door has fallen, and OGDEN goes over the column to the captain. Ogden's own words run as a quote card on top. | fair (graphic) |
| #4 / #37 the dive (x13–x14) | The `Map3D-Drop` 3D map with a "THROTTLES CLOSED" chip and the HUD dive, then the clean oxygen mask from `06_THROTTLES_a` at 1.0x (0.58x doubled frames), then the map again, levelled, which darkens under the Mayday card. | fair |
| #95 landing (d13) | `16_LANDING_a` plays its 2.3 s at 0.8x (0.5x showed every frame twice; 8 frames checked, no smear), then a WHEELS STOP card covers the rest of d13, then the whole-route 3D map with 22 MIN and "Fantastic approach". | fair: the touchdown is short |
| #113 hand closing (e05–e06) | `17_STORE_POV`, then on "The job will carry" a callback of the redacted warning card from the title, then the question card. The palm still is no longer used (it repeated the clip). | good |
| #60 platform wide (n29) | `13_NOSE_PLATFORM_a` with the head softened (blur and darken), then the creator still cropped to the platform and legs only (no head), then the hands (`13_b`), then the slip graphic. | fair |
| #97 fire crew (a01) | `SideCut-3`, BACK INSIDE. T1 is unusable. | graphic |
| Short clips | #42 `09_HANGAR` covers only "Friday night…", then a service card (10 years RAF, 23 years BA, "exemplary"). #39 `08_SIDE_WINDOW` is followed by the aerial creator still. #51 `10_STORE_COUNTER`: the Sentence-Reveal card takes over on "this windscreen takes". #89 `15_KICK`: the clip runs 1.4 to 9.0, slowed to 0.9x after the kick. #112 `17_STORE_POV` then the redacted-warning callback. | — |
| Bolt close-ups | The hex-bolt close-ups in clips 10 and 11 are never shown. Clip 10 is used only as the counter mid-shot, and clip 11 only as the drawers. The bolt close-ups the story needs are the real AAIB photograph M01 (c01, c02, n26, e01) or drawn bolt graphics. `12_BOLTS_FINGERS_a` (n24) and `14_NEXT_NIGHT_a` (l05–l06) were checked at 8 frames each: every head reads as a small countersunk cross-head bolt, so both stay as they are. | kept |

## Tags and captions

- **RECONSTRUCTION** appears for 3.5 s on the first AI shot of every run (clips and creator stills), and on every shot of the captain outside (c06, c08, x08, x16, a03).
- **Real photos** carry a caption with year and place, for example "AAIB photograph · 1990" or "G-BJRT · Birmingham · 1989". Nothing is presented as real footage.
- Every label is 30 px. The corner tag "TIMING ESTIMATED · NO NARRATION" appears only when the cut falls back to the estimated timeline.

## Callbacks (each master is otherwise used once)

| Master | Uses |
| --- | --- |
| `01_CAPTAIN_ROOF_a` | c06 (0–2.75), c08 (2.8–5.3), x08 (2.0–). The review plans all three. |
| `05_SEAT_EMPTY_b` | c05 (radio card c05), and k16, where the same words come back in place |
| `02_CAPTAIN_INSIDE_a` | c04, and k17 "the first time he has said it on the radio", darkened |
| `07_ANKLES_a` | c06, and k19 (#83) |
| `07_ANKLES_b` | c08, and k20x (#84c) |
| `10_STORE_COUNTER_a` | n14–n15, and e04 (0–2.5, #104b) |
| `04_MIST_a` | x02–x03 (0.6–8.0), and c07 (8.0–11.0). This is the unused remainder of the master, not a repeat. |
| Creator stills | 469c (runway ahead) at p02 and d03. CLIP01_still (aerial) at x16 and a03. Uses are at least 90 s apart. |
| Rewind (e02) | Seven masters played backwards for about 0.8 s each: landing, runway, kick, mist, next night, fingers, counter |

`T2_FIELD_a` and `06_THROTTLES_b` are not used. The a05 beat ("found in the countryside") is told by the Cholsey 3D map and the Ninety-F graphic ("11 bolts still in it"), which say more in 6 s. 06_b shows modern screens.

## Second pass (checked again on the real timeline)

- **Cold open:** a picture from frame 0 (fade-up 0.4 s), and no shot over 4 s before the title. c05 is a jump cut inside `05_b`. c04 is a punch-in on `02_a`. c08 ends on one beat of black. c01–c02 run Whole, Thin, Gap on the AAIB photo. c03 is Ninety-C, then the seat plan. p02 is the still, then the 3D map toward Southampton.
- **n18** is three beats: the old bolt alone; the real photo pushing in on an old head; then, on "So he will copy it", the right one joins. The "wrong too" reveal (BoltCompare) lands on "A little too short".
- **Radio lines are never on a flat background.** x15 runs over the levelled 3D map. k11 runs over the radar, continued. d02–k15 run over the Southampton choice map, continued. k16 is the cold-open empty seat (`05_b`), under the same words. k17 is the lone pilot (`02_a`) with the 12 MIN arc. d04 is the final approach, still## Shot table

Generated by `node scripts/render-ep05-edit.mjs plan` from remotion/src/Ep05Edit/plan05.ts on episodes/05/voice/timeline_en_v1.csv.
Programme 14:26.7 (narration ends 14:05.9, then the 20 s end screen).

| # | Lines | At | Sec | Picture | What is on screen | Tags |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | c05 | 0:00.0 | 3.3 | 05_SEAT_EMPTY_b 0.0+ @1.00 | Empty seat, wind through the frame, darkened; radio card c05 on top · over: Radio-c05 | RECONSTRUCTION |
| 2 | c05 | 0:03.3 | 2.5 | 05_SEAT_EMPTY_b 4.6+ @1.00 | Jump cut, later in the same take: the seat stays empty · over: Radio-c05 |  |
| 3 | c04 | 0:05.7 | 2.4 | 02_CAPTAIN_INSIDE_a 0.0+ @1.00 | Lone pilot at the controls (mirrored: right seat) |  |
| 4 | c04 | 0:08.2 | 2.7 | 02_CAPTAIN_INSIDE_a 3.2+ @1.00 | Punch-in on the lone pilot (02_a 3.2-; 06_THROTTLES_b is a modern glass cockpit, not used) |  |
| 5 | c06 | 0:10.8 | 3.5 | 01_CAPTAIN_ROOF_a 0.0+ @0.78 | The captain out on the roof (01 0.0-2.5) | RECONSTRUCTION |
| 6 | c06 | 0:14.3 | 3.1 | 07_ANKLES_a 0.0+ @0.70 | Hands holding the ankles (no bear hug exists: #6 answer) |  |
| 7 | c08 | 0:17.4 | 2.6 | 01_CAPTAIN_ROOF_a 2.8+ @0.95 | The captain outside (01 2.8-5.3) | RECONSTRUCTION |
| 8 | c08 | 0:20.1 | 3.1 | 07_ANKLES_b 0.0+ @1.00 | Strongest: the hands do not let go (07_b 0.0-4.7) |  |
| 9 | c08 | 0:23.1 | 0.9 | black | One beat of black before the bolt |  |
| 10 | c01 | 0:24.1 | 2.5 | BoltPhoto-Whole | Real photo M01: the three bolt heads | caption "AAIB photograph · the bolts · 1990" |
| 11 | c01 | 0:26.6 | 2.1 | BoltPhoto-Thin | Push in on the thin bolt | caption "AAIB photograph · 1990" |
| 12 | c02 | 0:28.7 | 3.2 | BoltPhoto-Gap | The gap round the thin head: 0.66 mm (same line again at n26) | caption "AAIB photograph · 1990" |
| 13 | c03 | 0:31.9 | 2.0 | Ninety-C | 84 of 90 bolt holes light up |  |
| 14 | c03 | 0:33.9 | 2.0 | FlightDeck-1 | Flight-deck plan: the captain's seat, behind that window |  |
| 15 | p01 | 0:35.9 | 3.4 | 87 | 87 figures fill |  |
| 16 | p02 | 0:39.2 | 1.9 | still 469c7885e628 | Creator still: empty left seat, the runway ahead, the co-pilot from behind | RECONSTRUCTION |
| 17 | p02 | 0:41.1 | 2.6 | Map3D-On | 3D map: on towards Southampton (foreshadows k23) |  |
| 18 | p03 | 0:43.8 | 8.9 | Title | Title card: British Airways 5390, 10 June 1990 |  |
| 19 | p03 | 0:52.6 | 3.6 | Sentence-Redacted | The warning, redacted: one sentence, given once |  |
| 20 | s01 | 0:56.2 | 5.4 | photo M02 | Real photo M02 + stamp BIRMINGHAM · SUNDAY 10 JUNE 1990 · over: Stamp-Birmingham | caption "The aircraft, G-BJRT · Birmingham · 1989" |
| 21 | s02 | 1:01.6 | 5.2 | Map3D-1 | 3D map: Birmingham to Malaga |  |
| 22 | s03 | 1:06.8 | 5.8 | still b5b62a49ffd3 | Creator still, tight: the captain's four stripes, from behind (the s06 clip is the wide) | RECONSTRUCTION |
| 23 | s04 | 1:12.6 | 6.4 | FlightDeck-1 | Flight-deck plan: CAPTAIN / CO-PILOT seats |  |
| 24 | s05 | 1:19.0 | 6.8 | photo M06 | Real photo M06 | caption "A One-Eleven flight deck · museum aircraft" |
| 25 | s06 | 1:25.8 | 6.2 | 03_HARNESS_a 0.0+ @1.00 | Shoulder straps off (03 0.0-6.8) | RECONSTRUCTION |
| 26 | s07 | 1:32.0 | 4.3 | card Quote04 | Report quote card: "quite in order" |  |
| 27 | s08 | 1:36.3 | 5.7 | FlightDeck-1 | Flight-deck plan: behind the door, Nigel Ogden in the galley |  |
| 28 | s09 | 1:42.0 | 4.6 | photo M03 | Real photo M03: the same aircraft six years earlier | caption "G-BJRT, in front · Gatwick · 1984" |
| 29 | s10 | 1:46.5 | 7.5 | Ninety-0 | The new left windscreen glows |  |
| 30 | s11 | 1:54.0 | 5.2 | card Lines05 | Card: there is no known film |  |
| 31 | s12 | 1:59.2 | 5.4 | card Lines05 | Card: what is reconstruction, what is real |  |
| 32 | x01 | 2:04.7 | 7.3 | Map3D-2 | 3D map: the climb past Didcot; HUD 16,700 > 17,300 ft · over: HUD-Climb |  |
| 33 | x02-x03 | 2:12.0 | 9.4 | 04_MIST_a 0.6+ @0.79 | Strongest: the bang, white mist (04 0.6-8.0); quote "My God, it's a bomb" · over: Quote04 | RECONSTRUCTION |
| 34 | x04-x06 | 2:21.3 | 11.2 | Decomp | Decompression: the stopwatch at x05, the force at x06 |  |
| 35 | c07 | 2:32.6 | 3.0 | 04_MIST_a 8.0+ @1.00 | The air streaming past (04 8.0-11.0, the rest of the master) + −17 °C label · over: TempLabel, HUD-Frozen | RECONSTRUCTION |
| 36 | c07 | 2:35.6 | 2.1 | Map3D-2 | cover: the 3D map, held at 17,300 ft (the −17 °C label stays on top) · over: TempLabel, HUD-Frozen |  |
| 37 | x07-x08 | 2:37.7 | 4.2 | 05_SEAT_EMPTY_a 0.0+ @0.84 | Strongest: his seat is empty (05_a whole) · over: HUD-Frozen | RECONSTRUCTION |
| 38 | x08 | 2:41.9 | 3.8 | 01_CAPTAIN_ROOF_a 2.0+ @1.00 | Strongest: bent back across the roof (01 2.0-) · over: HUD-Frozen | RECONSTRUCTION |
| 39 | x09 | 2:45.7 | 5.2 | SideCut-1 | Side cut: only his legs inside, caught at the column |  |
| 40 | x10 | 2:50.9 | 9.2 | Attitude | Attitude: nose down, roll right, autopilot off |  |
| 41 | x11 | 3:00.1 | 5.8 | FlightDeck-2 | The door falls across the radio panel |  |
| 42 | x12 | 3:05.8 | 7.7 | FlightDeck-3 | #36 answer (no bear-hug clip): plan view, Ogden goes over the column to the captain; his words as a quote · over: Quote04 |  |
| 43 | x13 | 3:13.5 | 7.2 | Map3D-Drop | #37 answer: the dive on the 3D map + HUD (no clean dive clip) · over: HUD-Dive |  |
| 44 | x14 | 3:20.8 | 5.1 | 06_THROTTLES_a 0.0+ @1.00 | The oxygen mask he leaves (06_a, not slowed below 0.8: 0.58 judders) · over: HUD-Dive | RECONSTRUCTION |
| 45 | x14 | 3:25.8 | 1.9 | Map3D-Drop | cover: the 3D map, levelled at 11,000 ft · over: HUD-Dive |  |
| 46 | x15 | 3:27.7 | 6.5 | Map3D-Drop | Under the Mayday card: the same map, darkened, still moving · over: Radio-x15 |  |
| 47 | x16 | 3:34.3 | 4.1 | 08_SIDE_WINDOW_a 0.0+ @0.70 | Through the side window (08_a) | RECONSTRUCTION |
| 48 | x16 | 3:38.4 | 2.2 | still CLIP01_still | cover: the aircraft in flight, captain on the roof (wide: no face) | RECONSTRUCTION |
| 49 | x17 | 3:40.6 | 3.5 | Ninety-E | The empty frame: why did it go? |  |
| 50 | x18 | 3:44.1 | 9.3 | 27H-1 | Clock runs back 27 hours |  |
| 51 | n01 | 3:53.4 | 2.5 | 09_HANGAR_NIGHT_a 0.0+ @0.75 | The hangar at night + stamp FRIDAY NIGHT, 8 JUNE 1990 · over: Stamp-Hangar | RECONSTRUCTION |
| 52 | n01-n02 | 3:55.9 | 12.0 | card Lines05 | Card: his service, and the report's word for his record (no name) |  |
| 53 | n03 | 4:07.9 | 3.9 | card Lines05 | Card: first night shift in five weeks |  |
| 54 | n04 | 4:11.8 | 6.4 | Roster-1 | Roster: two away, in early, no meal break |  |
| 55 | n07 | 4:18.1 | 6.2 | photo M02 | Real photo M02, push towards the nose | caption "G-BJRT · Birmingham · 1989" |
| 56 | n08-n09 | 4:24.3 | 13.3 | 27H-2 | Timeline: not needed Saturday, the wash at 07:30 |  |
| 57 | n10 | 4:37.6 | 5.7 | Roster-2 | He walks out of the roster: he will do it himself |  |
| 58 | n11 | 4:43.3 | 5.6 | Ninety-1a | Windscreen outline + stamp SAT 9 JUNE 1990 · ~04:00 |  |
| 59 | n11b | 4:48.9 | 4.5 | Fiche | The parts catalogue he does not open |  |
| 60 | n12 | 4:53.5 | 5.4 | Ninety-1 | 90 bolts, some worn |  |
| 61 | n13 | 4:58.9 | 5.3 | Airfield-2 | Airfield: hangar to the manned store |  |
| 62 | n14-n15 | 5:04.2 | 6.0 | 10_STORE_COUNTER_a 0.0+ @1.00 | Store counter: the storeman (10_a) | RECONSTRUCTION |
| 63 | n15-n16 | 5:10.2 | 6.8 | Sentence-Reveal | The warning, revealed: "They're 8Ds in that windscreen" |  |
| 64 | n17 | 5:17.0 | 5.8 | card Quote04 | Report quote: five words |  |
| 65 | n18 | 5:22.8 | 2.9 | ThreeBolts-1 | THE OLD ONE (A211-7D): his reason to trust it |  |
| 66 | n18 | 5:25.6 | 3.2 | BoltPhoto-Whole | Real photo M01: slow move on to an old bolt head, four years in the windscreen | caption "AAIB photograph · an old bolt · 1990" |
| 67 | n18-n19 | 5:28.8 | 5.7 | ThreeBolts-2 | He copies it: THE RIGHT ONE joins |  |
| 68 | n19 | 5:34.5 | 4.0 | BoltCompare | The old one: 0.1 in shorter |  |
| 69 | n20 | 5:38.5 | 6.9 | Drawer | Drawer: minimum 50, holds 4 or 5 |  |
| 70 | n21 | 5:45.4 | 4.8 | Airfield-3 | Airfield: across to the unmanned store |  |
| 71 | n22 | 5:50.1 | 5.6 | 11_PIER_CAROUSEL_a 0.0+ @1.00 | Unmanned store, poor light; focus goes on "No reading glasses" | RECONSTRUCTION |
| 72 | n24 | 5:55.7 | 8.8 | 12_BOLTS_FINGERS_a 0.0+ @1.00 | Close behind strongest: two bolts rolled between the fingers (12_a) |  |
| 73 | n24b | 6:04.6 | 6.3 | ThreeBolts-3 | A third kind: THE ONE HE FITTED (amber) |  |
| 74 | n25 | 6:10.9 | 6.8 | Ninety-2 | 84 thin bolts in, the last six old ones at one corner |  |
| 75 | n27 | 6:17.7 | 4.1 | BoltNut-1 | Fit, turn, seem to tighten |  |
| 76 | n26 | 6:21.8 | 4.1 | BoltPhoto-Gap | Real photo M01 (2nd use): the 0.66 mm gap | caption "AAIB photograph · 1990" |
| 77 | n28 | 6:25.8 | 5.3 | BoltNut-2 | They slip: 15 manual, 20 set, 4.7 average |  |
| 78 | n29 | 6:31.1 | 2.3 | 13_NOSE_PLATFORM_a 0.0+ @0.70 | #60: the wide on the nose platform, head softened | RECONSTRUCTION |
| 79 | n29 | 6:33.4 | 1.9 | still 3430549ecde3 | cover: creator still cropped to the platform and legs (no head) |  |
| 80 | n29 | 6:35.3 | 2.4 | 13_NOSE_PLATFORM_b 0.0+ @0.60 | Hands on the bolt ring (13_b) |  |
| 81 | n29 | 6:37.7 | 2.2 | BoltNut-2 | The slip he cannot see (BoltNut, no labels) |  |
| 82 | n30 | 6:39.9 | 10.0 | Pressure | Bolted from outside: pressure pushes it off, bolts only |  |
| 83 | n31-n32 | 6:49.9 | 11.8 | Countersink | The heads sat deep: he saw it, and took it for the holes |  |
| 84 | n33 | 7:01.7 | 7.3 | TechLog | Tech log: windscreen replaced, signed by himself |  |
| 85 | l01 | 7:09.0 | 4.3 | card Lines05 | Card: he saw it, and explained it |  |
| 86 | l03 | 7:13.3 | 10.7 | card Quote04 | Report quote (psychologist) |  |
| 87 | l04 | 7:24.0 | 9.8 | ShiftRisk | Night shifts: about 30 % higher risk |  |
| 88 | l05-l06 | 7:33.8 | 12.3 | 14_NEXT_NIGHT_a 1.5+ @0.81 | The next night, another aircraft, the correct bolts (14_a 1.5-11.5) | RECONSTRUCTION |
| 89 | l07 | 7:46.1 | 3.7 | TwoNights | Two nights, two aircraft: he decides they differ |  |
| 90 | l08 | 7:49.8 | 8.0 | 27H-3 | Clock forward to take-off |  |
| 91 | u01 | 7:57.8 | 4.9 | Map3D-u01 | 3D map: back over Didcot, Sunday morning |  |
| 92 | k01-k02 | 8:02.7 | 13.0 | Descent | The descent to 11,000 ft, autopilot on |  |
| 93 | k03-k05 | 8:15.7 | 13.9 | FlightDeck-3 | Plan view: Ogden's arms fail, the purser braces, a second steward takes over |  |
| 94 | k05-k06 | 8:29.6 | 7.7 | SideCut-2 | Side cut: he slides further out, a hand's length |  |
| 95 | k07 | 8:37.3 | 5.8 | still byjv6byjv6by | Creator still: the steward strapped into the spare seat, holding the ankles · over: HUD-FL110 | RECONSTRUCTION |
| 96 | k08 | 8:43.0 | 4.2 | still 7s7zyx7s7zyx | Creator still: the hands on the ankles, close · over: HUD-FL110 |  |
| 97 | k09-k10 | 8:47.2 | 14.2 | Sector | Radar sector: HOW DO YOU READ? The controller carries on |  |
| 98 | k11 | 9:01.4 | 6.1 | Sector | Under radio card k11: the radar display continues, darkened · over: Radio-k11 |  |
| 99 | k12-k13 | 9:07.5 | 9.5 | Map3D-Choice | 3D map: Gatwick or Southampton; he takes Southampton |  |
| 100 | d02-k15 | 9:17.1 | 9.5 | Map3D-Choice | Under radio cards d02 and k15: the Southampton choice map continues, darkened (M09 photo dropped) · over: Radio-d02, Radio-k16 |  |
| 101 | k16 | 9:26.6 | 8.3 | 05_SEAT_EMPTY_b 0.0+ @0.85 | Callback: the cold-open picture under the same words, "I believe he is dead" · over: Radio-k16 | RECONSTRUCTION |
| 102 | k17 | 9:34.8 | 6.1 | 02_CAPTAIN_INSIDE_a 0.0+ @1.00 | Callback, darkened: the lone pilot on the radio; arc 12 min on top · over: Arc-12 |  |
| 103 | k18 | 9:40.9 | 10.1 | card Quote04 | Report quote: survival "highly improbable" |  |
| 104 | k19 | 9:51.0 | 2.6 | 07_ANKLES_a 0.0+ @0.80 | Callback (planned #83): the hands on the ankles | RECONSTRUCTION |
| 105 | k20-k21 | 9:53.6 | 9.4 | still pkuysapkuysa | Creator still, darkened, under the two Ogden quote cards · over: Quote-k20, Quote-k21 |  |
| 106 | k22 | 10:03.0 | 7.2 | Reason | Official report: what they believed, what they did |  |
| 107 | k20x | 10:10.2 | 3.3 | 07_ANKLES_b 1.0+ @1.00 | Callback (planned #84c): they keep holding (07_b 1.0-) | RECONSTRUCTION |
| 108 | k23 | 10:13.5 | 6.8 | Map3D-On | 3D map: on towards Southampton; HUD 5,500 ft · over: HUD-5500 |  |
| 109 | k14 | 10:20.3 | 10.6 | Runways | Asked for 2,500 m, offered 1,800 m, over landing weight · over: Radio-Acceptable |  |
| 110 | d01 | 10:30.8 | 5.0 | Approach-1 | Radar track: turned a few degrees at a time |  |
| 111 | d06 | 10:35.8 | 5.7 | Approach-2 | Closing: 10 to 7 miles, coming down; HUD to final · over: HUD-ToFinal |  |
| 112 | d07-d08 | 10:41.5 | 8.8 | 15_KICK_a 1.2+ @1.00/0.78 | Strongest: the kick (15_a, 2.7 lands on "something moves") · over: HUD-Kick | RECONSTRUCTION |
| 113 | d09-d10 | 10:50.3 | 6.5 | card Quote04 | Report quote: considerably reassured |  |
| 114 | d03 | 10:56.8 | 5.4 | still 469c7885e628 | Creator still (2nd use, 11 min after the first): runway ahead + gear/flap lamps · over: GearFlap | RECONSTRUCTION |
| 115 | d12 | 11:02.2 | 6.7 | Final3D | Runway 02, 1,723 m: short, heavy, alone (the approach runs on under d04) |  |
| 116 | d04 | 11:08.9 | 6.0 | Final3D | Under radio card d04: the same approach, still closing, darkened · over: Radio-d04 |  |
| 117 | d05-d05c | 11:14.9 | 7.6 | Approach-7-5-4 | Rings: seven, five, four |  |
| 118 | d11 | 11:22.5 | 7.2 | 18_RUNWAY_FRAME_a 0.0+ @0.90 | Close behind strongest: he can see the runway (18_a, push 100 > 112 %) | RECONSTRUCTION |
| 119 | d13 | 11:29.7 | 2.9 | 16_LANDING_a 0.0+ @0.80 | #95: the touchdown (16_a, 2.3 s clean, at 0.8: 0.5 doubled every frame), then the wheels-stop card · over: HUD-Land |  |
| 120 | d13 | 11:32.6 | 1.4 | card Lines05 | cover: wheels-stop card · over: HUD-Land |  |
| 121 | d14-d15 | 11:34.0 | 8.3 | Map3D-Whole | 3D map: the whole flight, Birmingham to Southampton; 22 MIN; "Fantastic approach" · over: Arc-22, Radio-d15 |  |
| 122 | a01 | 11:42.2 | 4.5 | SideCut-3 | #97: side cut, back inside (T1 clip unusable) |  |
| 123 | a02 | 11:46.7 | 7.6 | still 993147e0a330 | Creator still, darkened: the aircraft at the runway, under "I want to eat" · over: Quote-a02 | RECONSTRUCTION |
| 124 | a03 | 11:54.3 | 7.2 | still CLIP01_still | Callback still (2nd use): on his back against the roof, he could breathe | RECONSTRUCTION |
| 125 | a04 | 12:01.5 | 6.7 | card Lines05 | Card: injuries, flying again |  |
| 126 | a05 | 12:08.2 | 2.9 | Map3D-Cholsey | 3D map: the windscreen found at Cholsey |  |
| 127 | a05 | 12:11.2 | 2.3 | Ninety-F | 11 bolts still in it |  |
| 128 | a06 | 12:13.5 | 8.1 | TorqueTests | Torque tests: slipped again and again |  |
| 129 | a07 | 12:21.6 | 6.0 | Fleet | Fleet check: four more with wrong bolts |  |
| 130 | a08-a09 | 12:27.6 | 12.6 | card Lines05 | Causes, numbered, one by one |  |
| 131 | a10 | 12:40.1 | 5.1 | Cues | Missed cues: an explanation for each |  |
| 132 | a10b-a10c | 12:45.3 | 12.0 | Checks | No second inspection, no pressure test: first test in the air |  |
| 133 | a11 | 12:57.3 | 11.8 | card Lines05 | Card: Ogden afterwards |  |
| 134 | a12 | 13:09.1 | 3.6 | card Lines05 | Card: commended by the Queen (London Gazette page M11 when licensed) |  |
| 135 | a13 | 13:12.7 | 7.4 | card Quote04 | His words: the transcript |  |
| 136 | a14-a16 | 13:20.0 | 11.9 | EmptyFrame | The empty frame: no photograph is known |  |
| 137 | e01 | 13:31.9 | 2.4 | BoltPhoto-Gap | Real photo M01 (3rd use, approved): two-thirds of a millimetre | caption "AAIB photograph · 1990" |
| 138 | e02 | 13:34.3 | 5.0 | rewind | Rewind: the story plays backwards to the store counter | RECONSTRUCTION |
| 139 | e03 | 13:39.3 | 3.3 | still ee6e0c1a7dec | Creator still, tight: your hand on the counter (you are the storeman) |  |
| 140 | e04 | 13:42.6 | 5.0 | card Lines05 | Card: who you are talking to |  |
| 141 | e04 | 13:47.6 | 2.5 | 10_STORE_COUNTER_a 0.0+ @1.00 | Callback (planned #104b): the wrong bolt on the counter (10_a 0-2.5) | RECONSTRUCTION |
| 142 | e05 | 13:50.1 | 3.4 | 17_STORE_POV_a 0.0+ @0.67 | Your point of view across the counter (17_a) |  |
| 143 | e05 | 13:53.5 | 4.8 | Sentence-Redacted | #113 callback: the warning, redacted again, as in the title |  |
| 144 | e06-z01 | 13:58.3 | 8.4 | card Comment04 | Question card · over: SubscribeTag |  |
| 145 | end | 14:06.7 | 20.0 | card EndScreen | End screen, 20 s |  |

Chapters: 0:00.0 I believe he is dead · 0:56.2 Straps off · 2:04.7 It's a bomb · 3:53.4 They're 8Ds · 7:09.0 What he saw · 7:57.8 How do you read · 10:20.3 All the help I can get · 11:42.2 Not a one-off · 13:31.9 Say it twice

Resolver audit:

- SLOWED: 01_CAPTAIN_ROOF_a at c06 to 0.78x to fill 3.49 s
- SLOWED: 07_ANKLES_a at c06 to 0.7x to fill 3.12 s
- SLOWED: 01_CAPTAIN_ROOF_a at c08 to 0.95x to fill 2.63 s
- SLOWED: 04_MIST_a at x02-x03 to 0.79x to fill 9.36 s
- COVER: 04_MIST_a at c07 runs out after 3 of 5.12 s; comp Ep05-Map3D-2 covers 2.12 s
- SLOWED: 05_SEAT_EMPTY_a at x07-x08 to 0.84x to fill 4.24 s
- COVER: 06_THROTTLES_a at x14 runs out after 5.1 of 6.99 s; comp Ep05-Map3D-Drop covers 1.89 s
- COVER: 08_SIDE_WINDOW_a at x16 runs out after 4.14 of 6.29 s; still  covers 2.15 s
- COVER: 13_NOSE_PLATFORM_a at n29 runs out after 2.29 of 4.23 s; still  covers 1.94 s
- SLOWED: 14_NEXT_NIGHT_a at l05-l06 to 0.81x to fill 12.32 s
- SLOWED: 05_SEAT_EMPTY_b at k16 to 0.85x to fill 8.27 s
- COVER: 16_LANDING_a at d13 runs out after 2.88 of 4.24 s; card  covers 1.36 s
- REUSE: 05_SEAT_EMPTY_b at c05, c05, k16
- REUSE: 02_CAPTAIN_INSIDE_a at c04, c04, k17
- REUSE: 01_CAPTAIN_ROOF_a at c06, c08, x08
- REUSE: 07_ANKLES_a at c06, k19
- REUSE: 07_ANKLES_b at c08, k20x
- REUSE: 04_MIST_a at x02-x03, c07
- REUSE: 10_STORE_COUNTER_a at n14-n15, e04
- SHORT: shot 9 (c08) is 0.95 s
