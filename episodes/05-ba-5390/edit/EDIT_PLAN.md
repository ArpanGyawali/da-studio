# Episode 05 edit plan: British Airways 5390

This plan follows script.md v4 (final), not shots.md where the two differ. Every line id is listed below, in order, with the picture that is actually on screen. The same plan is the data the composition `Ep05-Episode` runs on: `remotion/src/Ep05Edit/plan05.ts`. The shot table at the end is generated from that file, so the two cannot drift apart. Commands and links are in `edit/README.md`.

**Timing is ESTIMATED.** The table uses `edit/timeline_estimated.csv`: 2.6 words a second plus the pauses in `pauses.csv`. When `voice/timeline_en_v1.csv` exists, the cut retimes itself. Regenerate the table with `node scripts/render-ep05-edit.mjs plan`.

## Picture sources

Only these sources are used:

- **AI clips:** the trimmed, cropped masters in `flow/cut/*.mp4`, within the clean ranges in `flow/CLIP_REVIEW.md`, never the raw clips. Each clip plays at or above the minimum speed the review allows (0.6 unless the review says otherwise). If a clip's clean range is shorter than its line, the resolver ends the clip at the end of the range and hands over to a planned cover shot. It never holds a frozen frame.
- **Graphics:** the Ep05 graphics, including the 3D route maps.
- **Creator stills** from `flow/stills/`, with a slow push and a grade. They are used for #p02/#d03, #s03, #k07, #k08, #k20–k21, #a02, #a03/#x16, #e03 and #e05, and as the n29 cover.
- **Real photographs:** M01, the AAIB bolt heads, is on disk. M02, M03, M06 and M09 are not downloaded yet, so each shows a labelled placeholder slot. Each photo replaces its slot when the file is placed in `remotion/public/episodes/05/photos/<key>.jpg`.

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
| #4 / #37 the dive (x13–x14) | The `Map3D-Drop` 3D map with a "THROTTLES CLOSED" chip and the HUD dive, then the clean oxygen mask from `06_THROTTLES_a`, which runs at 0.58x under the HUD. | fair: the mask shot is long and slow |
| #95 landing (d13) | `16_LANDING_a` plays its 2.3 s at the review's 0.5x across d13 under the HUD, then the whole-route 3D map with 22 MIN and "Fantastic approach". If the real d13 runs longer than 4.6 s, the resolver ends the clip and a WHEELS STOP card covers the rest. | fair: the touchdown is short and slow |
| #113 hand closing (e05–e06) | Ends on the creator still of the open palm with the bolt. It holds, then cuts to the question card. | good |
| #60 platform wide (n29) | `13_NOSE_PLATFORM_a` with the head softened (blur and darken), then the creator still cropped to the platform and legs only (no head), then the hands (`13_b`), then the slip graphic. | fair |
| #97 fire crew (a01) | `SideCut-3`, BACK INSIDE. T1 is unusable. | graphic |
| Short clips | #42 `09_HANGAR` covers only "Friday night…", then a service card (10 years RAF, 23 years BA, "exemplary"). #39 `08_SIDE_WINDOW` is followed by the aerial creator still. #51 `10_STORE_COUNTER`: the Sentence-Reveal card takes over on "this windscreen takes". #89 `15_KICK`: the clip runs 1.4 to 9.0, slowed to 0.9x after the kick. #112 `17_STORE_POV` then the palm still. | — |
| Bolt close-ups | The hex-bolt close-ups in clips 10 and 11 are never shown. Clip 10 is used only as the counter mid-shot, and clip 11 only as the drawers. The bolt close-ups the story needs are the real AAIB photograph M01 (c01, c02, n26, e01) or drawn bolt graphics. **To check:** two reviewed masters still show AI bolts close: `12_BOLTS_FINGERS_a` at n24 (two countersunk bolts in the fingers; the review rates it close behind the strongest moments) and `14_NEXT_NIGHT_a` at l05–l06 (a bolt held over the laid-out bolts). If the strict rule applies to these too, swap n24 for ThreeBolts-2 and l05–l06 for TwoNights. | open |

## Tags and captions

- **RECONSTRUCTION** appears for 3.5 s on the first AI shot of every run (clips and creator stills), and on every shot of the captain outside (c06, c08, x08, x16, a03).
- **Real photos** carry a caption with year and place, for example "AAIB photograph · 1990" or "G-BJRT · Birmingham · 1989". Nothing is presented as real footage.
- Every label is 30 px. Until real narration exists, a corner tag "TIMING ESTIMATED · NO NARRATION" is on every frame.

## Callbacks (each master is otherwise used once)

| Master | Uses |
| --- | --- |
| `01_CAPTAIN_ROOF_a` | c06 (0–2.75), c08 (2.8–5.3), x08 (2.0–). The review plans all three. |
| `07_ANKLES_a` | c06, and k19 (#83) |
| `07_ANKLES_b` | c08, and k20x (#84c) |
| `10_STORE_COUNTER_a` | n14–n15, and e04 (0–2.5, #104b) |
| `04_MIST_a` | x02–x03 (0.6–8.0), and c07 (8.0–11.0). This is the unused remainder of the master, not a repeat. |
| Creator stills | 469c (runway ahead) at p02 and d03. CLIP01_still (aerial) at x16 and a03. Uses are at least 90 s apart. |
| Rewind (e02) | Seven masters played backwards for about 0.8 s each: landing, runway, kick, mist, next night, fingers, counter |

`T2_FIELD_a` and `06_THROTTLES_b` are not used. The a05 beat ("found in the countryside") is told by the Cholsey 3D map and the Ninety-F graphic ("11 bolts still in it"), which say more in 6 s. 06_b shows modern screens.

## Shot table

Generated by `node scripts/render-ep05-edit.mjs plan` from remotion/src/Ep05Edit/plan05.ts on episodes/05/edit/timeline_estimated.csv (ESTIMATED timing).
Programme 15:53.3 (narration ends 15:32.5, then the 20 s end screen).

| # | Lines | At | Sec | Picture | What is on screen | Tags |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | c05 | 0:00.0 | 6.8 | 05_SEAT_EMPTY_b 0.0+ @1.00 | Empty seat, wind through the frame, darkened; radio card c05 on top · over: Radio-c05 | RECONSTRUCTION |
| 2 | c04 | 0:06.8 | 6.8 | 02_CAPTAIN_INSIDE_a 0.0+ @0.90 | Lone pilot at the controls (mirrored: right seat) |  |
| 3 | c06 | 0:13.5 | 4.0 | 01_CAPTAIN_ROOF_a 0.0+ @0.68 | The captain out on the roof (01 0.0-2.5) | RECONSTRUCTION |
| 4 | c06 | 0:17.5 | 3.1 | 07_ANKLES_a 0.0+ @0.70 | Hands holding the ankles (no bear hug exists: #6 answer) |  |
| 5 | c08 | 0:20.6 | 3.1 | 01_CAPTAIN_ROOF_a 2.8+ @0.79 | The captain outside (01 2.8-5.3) | RECONSTRUCTION |
| 6 | c08 | 0:23.8 | 4.6 | 07_ANKLES_b 0.0+ @1.00 | Strongest: the hands do not let go (07_b 0.0-4.7) |  |
| 7 | c01 | 0:28.4 | 3.1 | BoltPhoto-Whole | Real photo M01: the three bolt heads | caption "AAIB photograph · the bolts · 1990" |
| 8 | c01-c02 | 0:31.5 | 5.4 | BoltPhoto-Thin | Push in on the thin bolt | caption "AAIB photograph · 1990" |
| 9 | c03 | 0:36.9 | 5.2 | Ninety-C | 84 of 90 bolt holes light up, in front of the captain's seat |  |
| 10 | p01 | 0:42.1 | 2.9 | 87 | 87 figures fill |  |
| 11 | p02 | 0:45.0 | 6.8 | still 469c7885e628 | Creator still: empty left seat, the runway ahead, the co-pilot from behind | RECONSTRUCTION |
| 12 | p03 | 0:51.7 | 9.3 | Title | Title card: British Airways 5390, 10 June 1990 |  |
| 13 | p03 | 1:01.0 | 3.7 | Sentence-Redacted | The warning, redacted: one sentence, given once |  |
| 14 | s01 | 1:04.7 | 4.1 | photo M02 | Real photo M02 + stamp BIRMINGHAM · SUNDAY 10 JUNE 1990 · over: Stamp-Birmingham | caption "The aircraft, G-BJRT · Birmingham · 1989" |
| 15 | s02 | 1:08.7 | 5.2 | Map3D-1 | 3D map: Birmingham to Malaga |  |
| 16 | s03 | 1:13.9 | 6.4 | still b5b62a49ffd3 | Creator still, tight: the captain's four stripes, from behind (the s06 clip is the wide) | RECONSTRUCTION |
| 17 | s04 | 1:20.3 | 4.8 | FlightDeck-1 | Flight-deck plan: CAPTAIN / CO-PILOT seats |  |
| 18 | s05 | 1:25.1 | 6.8 | photo M06 | Real photo M06 | caption "A One-Eleven flight deck · museum aircraft" |
| 19 | s06 | 1:31.9 | 6.8 | 03_HARNESS_a 0.0+ @1.00 | Shoulder straps off (03 0.0-6.8) | RECONSTRUCTION |
| 20 | s07 | 1:38.6 | 4.8 | card Quote04 | Report quote card: "quite in order" |  |
| 21 | s08 | 1:43.5 | 5.6 | FlightDeck-1 | Flight-deck plan: behind the door, Nigel Ogden in the galley |  |
| 22 | s09 | 1:49.1 | 4.8 | photo M03 | Real photo M03: the same aircraft six years earlier | caption "G-BJRT · Gatwick · 1984" |
| 23 | s10 | 1:53.9 | 7.5 | Ninety-0 | The new left windscreen glows |  |
| 24 | s11 | 2:01.4 | 6.4 | card Lines05 | Card: there is no known film |  |
| 25 | s12 | 2:07.8 | 6.8 | card Lines05 | Card: what is reconstruction, what is real |  |
| 26 | x01 | 2:14.5 | 7.5 | Map3D-2 | 3D map: the climb past Didcot; HUD 16,700 > 17,300 ft · over: HUD-Climb |  |
| 27 | x02-x03 | 2:22.1 | 9.3 | 04_MIST_a 0.6+ @0.79 | Strongest: the bang, white mist (04 0.6-8.0); quote "My God, it's a bomb" · over: Quote04 | RECONSTRUCTION |
| 28 | x04-x06 | 2:31.3 | 13.7 | Decomp | Decompression: the stopwatch at x05, the force at x06 |  |
| 29 | c07 | 2:45.1 | 4.7 | 04_MIST_a 8.0+ @0.64 | The air streaming past (04 8.0-11.0, the rest of the master) + −17 °C label · over: TempLabel, HUD-Frozen | RECONSTRUCTION |
| 30 | x07-x08 | 2:49.8 | 4.7 | 05_SEAT_EMPTY_a 0.0+ @0.76 | Strongest: his seat is empty (05_a whole) · over: HUD-Frozen |  |
| 31 | x08 | 2:54.5 | 4.6 | 01_CAPTAIN_ROOF_a 2.0+ @1.00 | Strongest: bent back across the roof (01 2.0-) · over: HUD-Frozen | RECONSTRUCTION |
| 32 | x09 | 2:59.0 | 6.0 | SideCut-1 | Side cut: only his legs inside, caught at the column |  |
| 33 | x10 | 3:05.0 | 9.8 | Attitude | Attitude: nose down, roll right, autopilot off |  |
| 34 | x11 | 3:14.8 | 6.0 | FlightDeck-2 | The door falls across the radio panel |  |
| 35 | x12 | 3:20.8 | 8.7 | FlightDeck-3 | #36 answer (no bear-hug clip): plan view, Ogden goes over the column to the captain; his words as a quote · over: Quote04 |  |
| 36 | x13 | 3:29.5 | 7.1 | Map3D-Drop | #37 answer: the dive on the 3D map + HUD (no clean dive clip) · over: HUD-Dive |  |
| 37 | x14 | 3:36.7 | 8.7 | 06_THROTTLES_a 0.0+ @0.58 | The oxygen mask he leaves (06_a, untouched) · over: HUD-Dive | RECONSTRUCTION |
| 38 | x15 | 3:45.3 | 6.4 | haze | Radio card: Mayday, London answers, he cannot hear · over: Radio-x15 |  |
| 39 | x16 | 3:51.8 | 4.1 | 08_SIDE_WINDOW_a 0.0+ @0.70 | Through the side window (08_a) | RECONSTRUCTION |
| 40 | x16 | 3:55.9 | 3.0 | still CLIP01_still | cover: the aircraft in flight, captain on the roof (wide: no face) | RECONSTRUCTION |
| 41 | x17 | 3:58.9 | 4.1 | Ninety-E | The empty frame: why did it go? |  |
| 42 | x18 | 4:02.9 | 10.9 | 27H-1 | Clock runs back 27 hours |  |
| 43 | n01 | 4:13.8 | 3.2 | 09_HANGAR_NIGHT_a 0.0+ @0.75 | The hangar at night + stamp FRIDAY NIGHT, 8 JUNE 1990 · over: Stamp-Hangar | RECONSTRUCTION |
| 44 | n01-n02 | 4:17.0 | 12.6 | card Lines05 | Card: his service, and the report's word for his record (no name) |  |
| 45 | n03 | 4:29.7 | 4.4 | card Lines05 | Card: first night shift in five weeks |  |
| 46 | n04 | 4:34.1 | 7.5 | Roster-1 | Roster: two away, in early, no meal break |  |
| 47 | n07 | 4:41.6 | 7.5 | photo M02 | Real photo M02, push towards the nose | caption "G-BJRT · Birmingham · 1989" |
| 48 | n08-n09 | 4:49.1 | 14.7 | 27H-2 | Timeline: not needed Saturday, the wash at 07:30 |  |
| 49 | n10 | 5:03.8 | 5.8 | Roster-2 | He walks out of the roster: he will do it himself |  |
| 50 | n11 | 5:09.6 | 6.8 | Ninety-1a | Windscreen outline + stamp SAT 9 JUNE 1990 · ~04:00 |  |
| 51 | n11b | 5:16.4 | 6.0 | Fiche | The parts catalogue he does not open |  |
| 52 | n12 | 5:22.4 | 6.0 | Ninety-1 | 90 bolts, some worn |  |
| 53 | n13 | 5:28.4 | 6.8 | Airfield-2 | Airfield: hangar to the manned store |  |
| 54 | n14-n15 | 5:35.1 | 6.9 | 10_STORE_COUNTER_a 0.0+ @0.98 | Store counter: the storeman (10_a) | RECONSTRUCTION |
| 55 | n15-n16 | 5:42.0 | 7.4 | Sentence-Reveal | The warning, revealed: "They're 8Ds in that windscreen" |  |
| 56 | n17 | 5:49.4 | 6.4 | card Quote04 | Report quote: five words |  |
| 57 | n18 | 5:55.8 | 11.4 | ThreeBolts-1 | THE OLD ONE (A211-7D): his reason to trust it |  |
| 58 | n19 | 6:07.2 | 5.7 | ThreeBolts-2 | THE RIGHT ONE joins |  |
| 59 | n19 | 6:12.8 | 5.3 | BoltCompare | The old one: 0.1 in shorter |  |
| 60 | n20 | 6:18.1 | 7.9 | Drawer | Drawer: minimum 50, holds 4 or 5 |  |
| 61 | n21 | 6:26.1 | 6.0 | Airfield-3 | Airfield: across to the unmanned store |  |
| 62 | n22 | 6:32.0 | 5.2 | 11_PIER_CAROUSEL_a 0.0+ @1.00 | Unmanned store, poor light; focus goes on "No reading glasses" | RECONSTRUCTION |
| 63 | n24 | 6:37.3 | 10.8 | 12_BOLTS_FINGERS_a 0.0+ @0.92 | Close behind strongest: two bolts rolled between the fingers (12_a) |  |
| 64 | n24b | 6:48.1 | 7.9 | ThreeBolts-3 | A third kind: THE ONE HE FITTED (amber) |  |
| 65 | n25 | 6:56.0 | 6.8 | Ninety-2 | 84 thin bolts in, the last six old ones at one corner |  |
| 66 | n27 | 7:02.8 | 4.1 | BoltNut-1 | Fit, turn, seem to tighten |  |
| 67 | n26 | 7:06.8 | 4.4 | BoltPhoto-Gap | Real photo M01 (2nd use): the 0.66 mm gap | caption "AAIB photograph · 1990" |
| 68 | n28 | 7:11.3 | 6.8 | BoltNut-2 | They slip: 15 manual, 20 set, 4.7 average |  |
| 69 | n29 | 7:18.0 | 2.3 | 13_NOSE_PLATFORM_a 0.0+ @0.70 | #60: the wide on the nose platform, head softened | RECONSTRUCTION |
| 70 | n29 | 7:20.3 | 2.7 | still 3430549ecde3 | cover: creator still cropped to the platform and legs (no head) |  |
| 71 | n29 | 7:23.0 | 2.8 | 13_NOSE_PLATFORM_b 0.0+ @0.60 | Hands on the bolt ring (13_b) |  |
| 72 | n29 | 7:25.8 | 2.4 | BoltNut-2 | The slip he cannot see (BoltNut, no labels) |  |
| 73 | n30 | 7:28.2 | 11.6 | Pressure | Bolted from outside: pressure pushes it off, bolts only |  |
| 74 | n31-n32 | 7:39.8 | 12.7 | Countersink | The heads sat deep: he saw it, and took it for the holes |  |
| 75 | n33 | 7:52.6 | 7.1 | TechLog | Tech log: windscreen replaced, signed by himself |  |
| 76 | l01 | 7:59.7 | 4.8 | card Lines05 | Card: he saw it, and explained it |  |
| 77 | l03 | 8:04.5 | 11.0 | card Quote04 | Report quote (psychologist) |  |
| 78 | l04 | 8:15.5 | 11.8 | ShiftRisk | Night shifts: about 30 % higher risk |  |
| 79 | l05-l06 | 8:27.3 | 14.7 | 14_NEXT_NIGHT_a 1.5+ @0.68 | The next night, another aircraft, the correct bolts (14_a 1.5-11.5) | RECONSTRUCTION |
| 80 | l07 | 8:41.9 | 4.1 | TwoNights | Two nights, two aircraft: he decides they differ |  |
| 81 | l08 | 8:46.0 | 8.8 | 27H-3 | Clock forward to take-off |  |
| 82 | u01 | 8:54.8 | 3.7 | Map3D-u01 | 3D map: back over Didcot, Sunday morning |  |
| 83 | k01-k02 | 8:58.4 | 14.7 | Descent | The descent to 11,000 ft, autopilot on |  |
| 84 | k03-k05 | 9:13.1 | 16.1 | FlightDeck-3 | Plan view: Ogden's arms fail, the purser braces, a second steward takes over |  |
| 85 | k05-k06 | 9:29.2 | 8.1 | SideCut-2 | Side cut: he slides further out, a hand's length |  |
| 86 | k07 | 9:37.3 | 6.4 | still byjv6byjv6by | Creator still: the steward strapped into the spare seat, holding the ankles · over: HUD-FL110 | RECONSTRUCTION |
| 87 | k08 | 9:43.6 | 4.5 | still 7s7zyx7s7zyx | Creator still: the hands on the ankles, close · over: HUD-FL110 |  |
| 88 | k09-k10 | 9:48.1 | 16.2 | Sector | Radar sector: HOW DO YOU READ? The controller carries on |  |
| 89 | k11 | 10:04.3 | 6.0 | haze | Radio card: he can hear again, asks for the nearest airfield · over: Radio-k11 |  |
| 90 | k12-k13 | 10:10.3 | 8.1 | Map3D-Choice | 3D map: Gatwick or Southampton; he takes Southampton |  |
| 91 | d02 | 10:18.4 | 4.8 | photo M09 | Real photo M09 under the radio card "I am not familiar with Southampton" · over: Radio-d02 | caption "Southampton Airport control tower" |
| 92 | k15-k16 | 10:23.2 | 14.7 | haze | Radio card: is that the only problem? "I believe he is dead" (the cold open line, now in place) · over: Radio-k16 |  |
| 93 | k17 | 10:38.0 | 8.5 | haze | Arc: 12 minutes since the bang · over: Arc-12 |  |
| 94 | k18 | 10:46.5 | 10.6 | card Quote04 | Report quote: survival "highly improbable" |  |
| 95 | k19 | 10:57.0 | 2.5 | 07_ANKLES_a 0.0+ @0.80 | Callback (planned #83): the hands on the ankles | RECONSTRUCTION |
| 96 | k20-k21 | 10:59.6 | 11.6 | still pkuysapkuysa | Creator still, darkened, under the two Ogden quote cards · over: Quote-k20, Quote-k21 |  |
| 97 | k22 | 11:11.2 | 8.5 | Reason | Official report: what they believed, what they did |  |
| 98 | k20x | 11:19.7 | 3.3 | 07_ANKLES_b 1.0+ @1.00 | Callback (planned #84c): they keep holding (07_b 1.0-) | RECONSTRUCTION |
| 99 | k23 | 11:22.9 | 7.5 | Map3D-On | 3D map: on towards Southampton; HUD 5,500 ft · over: HUD-5500 |  |
| 100 | k14 | 11:30.5 | 13.3 | Runways | Asked for 2,500 m, offered 1,800 m, over landing weight · over: Radio-Acceptable |  |
| 101 | d01 | 11:43.7 | 5.2 | Approach-1 | Radar track: turned a few degrees at a time |  |
| 102 | d06 | 11:48.9 | 6.1 | Approach-2 | Closing: 10 to 7 miles, coming down; HUD to final · over: HUD-ToFinal |  |
| 103 | d07-d08 | 11:55.0 | 8.2 | 15_KICK_a 1.0+ @1.00/0.90 | Strongest: the kick (15_a, 2.7 lands on "something moves") · over: HUD-Kick | RECONSTRUCTION |
| 104 | d09-d10 | 12:03.2 | 6.2 | card Quote04 | Report quote: considerably reassured |  |
| 105 | d03 | 12:09.4 | 5.2 | still 469c7885e628 | Creator still (2nd use, 11 min after the first): runway ahead + gear/flap lamps · over: GearFlap | RECONSTRUCTION |
| 106 | d12 | 12:14.6 | 7.1 | Final3D | Runway 02, 1,723 m: short, heavy, alone |  |
| 107 | d04 | 12:21.8 | 7.5 | haze | Radio card: "Talk me down all the way" · over: Radio-d04 |  |
| 108 | d05-d05c | 12:29.2 | 7.4 | Approach-7-5-4 | Rings: seven, five, four |  |
| 109 | d11 | 12:36.6 | 6.9 | 18_RUNWAY_FRAME_a 0.0+ @0.90 | Close behind strongest: he can see the runway (18_a, push 100 > 112 %) | RECONSTRUCTION |
| 110 | d13 | 12:43.5 | 4.1 | 16_LANDING_a 0.0+ @0.50 | #95: the touchdown (16_a, 2.3 s clean), then the wheels-stop card · over: HUD-Land |  |
| 111 | d14-d15 | 12:47.6 | 7.8 | Map3D-Whole | 3D map: the whole flight, Birmingham to Southampton; 22 MIN; "Fantastic approach" · over: Arc-22, Radio-d15 |  |
| 112 | a01 | 12:55.4 | 4.5 | SideCut-3 | #97: side cut, back inside (T1 clip unusable) |  |
| 113 | a02 | 12:59.9 | 7.9 | still 993147e0a330 | Creator still, darkened: the aircraft at the runway, under "I want to eat" · over: Quote-a02 | RECONSTRUCTION |
| 114 | a03 | 13:07.8 | 7.9 | still CLIP01_still | Callback still (2nd use): on his back against the roof, he could breathe | RECONSTRUCTION |
| 115 | a04 | 13:15.7 | 5.6 | card Lines05 | Card: injuries, flying again |  |
| 116 | a05 | 13:21.3 | 3.4 | Map3D-Cholsey | 3D map: the windscreen found at Cholsey |  |
| 117 | a05 | 13:24.7 | 2.6 | Ninety-F | 11 bolts still in it |  |
| 118 | a06 | 13:27.3 | 7.9 | TorqueTests | Torque tests: slipped again and again |  |
| 119 | a07 | 13:35.2 | 6.4 | Fleet | Fleet check: four more with wrong bolts |  |
| 120 | a08-a09 | 13:41.5 | 15.1 | card Lines05 | Causes, numbered, one by one |  |
| 121 | a10 | 13:56.6 | 6.0 | Cues | Missed cues: an explanation for each |  |
| 122 | a10b-a10c | 14:02.6 | 13.9 | Checks | No second inspection, no pressure test: first test in the air |  |
| 123 | a11 | 14:16.5 | 13.7 | card Lines05 | Card: Ogden afterwards |  |
| 124 | a12 | 14:30.1 | 3.3 | card Lines05 | Card: commended by the Queen (London Gazette page M11 when licensed) |  |
| 125 | a13 | 14:33.5 | 10.2 | card Quote04 | His words: the transcript |  |
| 126 | a14-a16 | 14:43.7 | 13.6 | EmptyFrame | The empty frame: no photograph is known |  |
| 127 | e01 | 14:57.2 | 2.1 | BoltPhoto-Gap | Real photo M01 (3rd use, approved): two-thirds of a millimetre | caption "AAIB photograph · 1990" |
| 128 | e02 | 14:59.4 | 5.8 | rewind | Rewind: the story plays backwards to the store counter | RECONSTRUCTION |
| 129 | e03 | 15:05.1 | 3.7 | still ee6e0c1a7dec | Creator still, tight: your hand on the counter (you are the storeman) |  |
| 130 | e04 | 15:08.8 | 5.9 | card Lines05 | Card: who you are talking to |  |
| 131 | e04 | 15:14.7 | 2.8 | 10_STORE_COUNTER_a 0.0+ @0.89 | Callback (planned #104b): the wrong bolt on the counter (10_a 0-2.5) | RECONSTRUCTION |
| 132 | e05 | 15:17.5 | 2.6 | 17_STORE_POV_a 0.0+ @0.67 | Your point of view across the counter (17_a) |  |
| 133 | e05 | 15:20.1 | 3.8 | still 9c51d1a96fde | #113: end on the open palm (no hand-closing footage), hold |  |
| 134 | e06-z01 | 15:23.9 | 9.4 | card Comment04 | Question card · over: SubscribeTag |  |
| 135 | end | 15:33.3 | 20.0 | card EndScreen | End screen, 20 s |  |

Chapters: 0:00.0 I believe he is dead · 1:04.7 Straps off · 2:14.5 It's a bomb · 4:13.8 They're 8Ds · 7:59.7 What he saw · 8:54.8 How do you read · 11:30.5 All the help I can get · 12:55.4 Not a one-off · 14:57.2 Say it twice

Resolver audit:

- SLOWED: 02_CAPTAIN_INSIDE_a at c04 to 0.9x to fill 6.76 s
- SLOWED: 01_CAPTAIN_ROOF_a at c06 to 0.68x to fill 4.02 s
- SLOWED: 07_ANKLES_a at c06 to 0.7x to fill 3.12 s
- SLOWED: 01_CAPTAIN_ROOF_a at c08 to 0.79x to fill 3.13 s
- SLOWED: 04_MIST_a at x02-x03 to 0.79x to fill 9.27 s
- SLOWED: 04_MIST_a at c07 to 0.64x to fill 4.67 s
- SLOWED: 05_SEAT_EMPTY_a at x07-x08 to 0.76x to fill 4.72 s
- SLOWED: 06_THROTTLES_a at x14 to 0.58x to fill 8.67 s
- COVER: 08_SIDE_WINDOW_a at x16 runs out after 4.14 of 7.14 s; still  covers 3 s
- SLOWED: 10_STORE_COUNTER_a at n14-n15 to 0.98x to fill 6.88 s
- SLOWED: 12_BOLTS_FINGERS_a at n24 to 0.92x to fill 10.83 s
- COVER: 13_NOSE_PLATFORM_a at n29 runs out after 2.29 of 4.99 s; still  covers 2.7 s
- SLOWED: 14_NEXT_NIGHT_a at l05-l06 to 0.68x to fill 14.66 s
- SLOWED: 10_STORE_COUNTER_a at e04 to 0.89x to fill 2.79 s
- REUSE: 01_CAPTAIN_ROOF_a at c06, c08, x08
- REUSE: 07_ANKLES_a at c06, k19
- REUSE: 07_ANKLES_b at c08, k20x
- REUSE: 04_MIST_a at x02-x03, c07
- REUSE: 10_STORE_COUNTER_a at n14-n15, e04
- LONG HOLD: Ep05-Decomp at x04-x06 holds 13.73 s (built for 7 s)
- LONG HOLD: Ep05-ThreeBolts-1 at n18 holds 11.37 s (built for 5 s)
- LONG HOLD: Ep05-FlightDeck-3 at k03-k05 holds 16.08 s (built for 9 s)
- LONG HOLD: Ep05-EmptyFrame at a14-a16 holds 13.56 s (built for 7 s)
