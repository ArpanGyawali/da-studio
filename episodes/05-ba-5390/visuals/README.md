# Episode 05 graphics (British Airways 5390)

Code: `remotion/src/Ep05/`. Studio folder: `Ep05-BA5390`. 103 compositions, 1920×1080, 30 fps.
One preview still per composition is in `previews/` (overlays are shown on a grey stand-in
backing; the real clips have a transparent background).

## How it is wired
- `items05.ts` is pure data: `id → { component, type, seconds, props }`. Every time in the props is
  in seconds from the clip's own start.
- `registry.ts` maps the component name to the React component; `compositions.tsx` registers all
  items; `Root.tsx` renders `<Ep05Compositions />` (two added lines).
- `ep05_props.json` (this folder) is the same data as JSON, for the edit.
- **Narration timing is not final.** Every clip's length is its `durationSeconds` prop, and each
  build has its own `at` prop. To re-time a clip, pass new props; no code change is needed. The
  defaults obey the hold rule (build + 2.5 s).
- `type: "overlay"` = transparent background, goes over footage. `type: "full"` = opaque.

## Rendering
Stills (light, CPU, fine on the laptop), from `remotion/`:

```powershell
$env:OUT="..\episodes\05-ba-5390\visuals"; $env:STILLS_DIR="previews"; $env:FORCE="1"; node scripts/render-ep05.mjs stills
```

Final clips are a long render: **run on Spartan, not on the laptop** (same scheme as episode 04):

```bash
cd remotion && OUT=/data/gpfs/projects/punim0406/da_render/ep05_visuals node scripts/render-ep05.mjs clips
```

`node scripts/render-ep05.mjs clips Ep05-Ninety` renders only the ids that contain the filter.
`node scripts/render-ep05.mjs props` rewrites `ep05_props.json`.

## The real photograph (M01)
`remotion/public/episodes/05/stills/M01_aaib_bolt_heads.jpg`: the AAIB's comparison photograph of
the three bolt heads (report 1/92, Appendix E), from Wikimedia Commons
`File:BA_5390_Screw_comparison.jpg`. The file page was opened and checked before download: author
AAIB, licence **Open Government Licence v3.0**. Credit line for the video description:
"Contains public sector information licensed under the Open Government Licence v3.0."
In the photo the order is, left to right: right bolt (A211-8D), fitted bolt (A211-8C), old bolt
(A211-7D). `Ep05-BoltPhoto-Whole` shows the plate with the report's own printed captions.

## Graphics
Status: **ok** = built, preview checked. **ok, schematic** = built and checked, but part of the
drawing is a picture, not a measurement (see notes).

### 1. The bolts (`Bolts.tsx`)
| Composition id | Shot | Component · main props | Status |
| --- | --- | --- | --- |
| `Ep05-ThreeBolts-1` / `-2` / `-3` | #50, #51b, #57b | `ThreeBolts` · `heads[{key,label,part,accent,at}]`, `slideSeconds`, `push` | ok |
| `Ep05-BoltPhoto-Whole` / `-Thin` / `-Gap` | bolt build | `BoltPhoto` · `from`/`to` camera `{x,y,scale}`, `moveAt`, `moveSeconds`, `ring{at,text,sub,labelAt}` | ok |
| `Ep05-BoltCompare` | #53 | `BoltCompare` · `left`, `right`, `diffText`, `boltsAt`, `diffAt` | ok |
| `Ep05-BoltNut-1` | #59 | `BoltNut` · `fitAt`, `turnAt`, `turnSeconds`, `clickAt`, `anatomy` | ok |
| `Ep05-BoltNut-2` | #59c | `BoltNut` · `slipAt`, `labels[{key,value,at,tone}]`, `unit` | ok |
| `Ep05-Countersink` | #62 | `Countersink` · `sinkAt`, `seen`, `truth`, `tag`, `research`, `pushAt` | ok |
| `Ep05-Drawer` | #54 | `Drawer` · `boltsAt`, `labels[{text,value,at,accent}]` | ok |
| `Ep05-TorqueTests` | #101 | `TorqueScale` · `max`, `marks[{value,text,at,tone,side}]`, `unit` | ok |

### 2. Ninety bolts and the windscreen (`Windscreen.tsx`)
| Composition id | Shot | Component · main props | Status |
| --- | --- | --- | --- |
| `Ep05-Ninety-C` | #12–13 | `Ninety` · `thin{at,seconds}`, `old{litAt}`, `nose`, `camera` | ok, schematic |
| `Ep05-Ninety-0` | #24 | `Ninety` · `nose`, `glow`, `lines` | ok, schematic |
| `Ep05-Ninety-1a` | #49 | `Ninety` · `chip`, `page` | ok |
| `Ep05-Ninety-1` | #49c | `Ninety` · `base`, `worn`, `counter` | ok |
| `Ep05-Ninety-2` | #58 | `Ninety` · `thin`, `old{litAt}`, `counter`, `lines` | ok |
| `Ep05-Ninety-E` | #40 | `Ninety` · `base` (holes), `remain{count:1}` | ok |
| `Ep05-Ninety-F` | #100 | `Ninety` · `remain{count:11}` | ok |
| `Ep05-Pressure` | #61 | `Pressure` · `variant`, `drawAt`, `arrowsAt`, `labels{cabin,outside,hold}` | ok |
| `Ep05-Pressure-Plug` | #61 trial | same, `variant: "plug"` | ok |

### 3. Radio and words (`Radio.tsx`)
| Composition id | Shot | Component · main props | Status |
| --- | --- | --- | --- |
| `Ep05-Radio-c05` | #1 (cold open) | `Radio05` · `stamp`, `speaker`, `note`, `lines[{text,at,seconds,words,tone,scatterAt}]`, `waveFlatAt` | ok |
| `Ep05-Radio-x15` | Mayday | same; London's reply is grey and blows away | ok |
| `Ep05-Radio-k11`, `-d02`, `-k16`, `-d04` | k11, d02, k15–16, #92 | same (card layout) | ok |
| `Ep05-Radio-Gatwick`, `-Acceptable`, `-d15` | #78, #86, #96 | same, `layout: "chip"` | ok |
| `Ep05-Sentence-Redacted` | #16 | `Sentence` · `slideAt`, `pulseAt` | ok |
| `Ep05-Sentence-Reveal` | #51 | `Sentence` · `revealAt`, `revealSeconds`, `attribution` | ok |
| `Ep05-Title` | #16 | `Title05` · `kicker`, `title`, `subtitle`, `barAt`, `pulseAt` | ok |

Word timing: give each line `at` + `seconds` (words spread evenly), or `words: [t0, t1, …]` with
one time per word once the narration exists.

### 4. HUD and clocks (`Hud.tsx`, `Cards05.tsx`)
| Composition id | Shot | Component · main props | Status |
| --- | --- | --- | --- |
| `Ep05-HUD-Climb`, `-Frozen`, `-Dive`, `-u01`, `-FL110`, `-6000`, `-5500`, `-ToFinal`, `-Kick`, `-Approach`, `-Land` | ch. 3, 5, 6 | `Hud05` · `keys[{at,clock,alt,approx}]`, `frozen[{from,to}]`, `showSeconds`, `roundTo`, `place` | ok |
| `Ep05-TempLabel` | #30b | `TempLabel` · `value`, `note`, `at` | ok |
| `Ep05-Descent` | #71 | `Descent` · `fromFt`, `toFt`, `clockFrom`, `clockTo`, `speed`, `lamp` | ok |
| `Ep05-Stamp-Birmingham`, `-Hangar`, `-Store` | #17, #42, #112 | `Stamp05` · `text`, `at` | ok |
| `Ep05-27H-1` / `-2` / `-3` | #41, #47, #69 | `Clock27` · `clock{from,to,at,seconds,suffix}`, `bands`, `markers`, `bracket` | ok |
| `Ep05-Arc-12`, `-Arc-22` | #81, #96 | `Arc05` · `fromMinute`, `toMinute`, `text` | ok |

HUD values follow the table in `shots.md`. `clock` is seconds after midnight, local time.

### 5. Flight deck (`FlightDeck.tsx`)
| Composition id | Shot | Component · main props | Status |
| --- | --- | --- | --- |
| `Ep05-FlightDeck-1` … `-4` | #22, #35, #73, #75 | `FlightDeck` · `door`, `captain`, `dots[{id,text,from,to,moveAt,…}]`, `links` | ok, schematic |
| `Ep05-SideCut-1` / `-2` / `-3` | #33, #74, #97 | `SideCut` · `figureAt`, `slip`, `back`, `tag` | ok, schematic |
| `Ep05-Decomp` | #30 | `Decomp` · `streamAt`, `watch`, `force` | ok |
| `Ep05-Attitude` | #34 | `Attitude` · `pitch`, `bank`, `lamp` | ok (numbers to confirm) |
| `Ep05-GearFlap` | #90 | `GearFlap` · `lampsAt`, `flap`, `label` | ok |

### 6. Maps (`Maps.tsx`)
| Composition id | Shot | Component · main props | Status |
| --- | --- | --- | --- |
| `Ep05-Sector` | #76 | `Sector` · `callsigns`, `own`, `calls`, `clockFrom`, `clockTo` | ok, schematic |
| `Ep05-Route-1`, `-2`, `-u01`, `-3`, `-4`, `-5` | #18, #28, #70, #78, #85, #100 | `Route05` · `camera`, `places`, `legs`, `track`, `pin`, `chips`, `stamps` | ok, schematic |
| `Ep05-Runways` | #86 | `Runways` · `rows[{text,metres,value,at,tone}]`, `chip`, `roll` | ok |
| `Ep05-Approach-1`, `-2`, `-7-5-4` | #87, #92–93c | `Approach` · `track[{at,e,n}]`, `rings`, `closing`, `runwayLabel` | ok, schematic |
| `Ep05-Airfield-1` / `-2` / `-3` | plan, #50, #55 | `Airfield` (`Airfield.tsx`) · `tilt`, `drawAt`, `drawSeconds`, `labels[{key,text,at,tone}]`, `mover{kind,at,seconds,trail}`, `note` | ok (traced; store and drive approximate) |
| `Ep05-Final3D` | new, for #88–#94 | `Final3D` (`Airfield.tsx`) · `fromNm`, `toNm`, `moveAt`, `moveSeconds`, `lengthM`, `label`, `tag`, `sway` | ok, schematic (tagged on screen) |

### 7. Cards (`Cards05.tsx`)
| Composition id | Shot | Component | Status |
| --- | --- | --- | --- |
| `Ep05-ShiftRisk` | #66 | `ShiftRisk` | ok |
| `Ep05-Causes` (overlay) | #103 | `Lines05` | ok |
| `Ep05-Checks`, `Ep05-Reason` | #104b, #84b | `Lines05` | ok |
| `Ep05-Cues` | #104 | `Cues` | ok |
| `Ep05-87`, `Ep05-Fleet`, `Ep05-TwoNights` | #14, #102, #68 | `Eighty7`, `Fleet`, `TwoNights` | ok |
| `Ep05-EmptyFrame`, `Ep05-Fiche`, `Ep05-TechLog` | #108–109, #49b, #63 | `EmptyFrame`, `Fiche`, `TechLog` | ok |
| `Ep05-Roster-1` / `-2` | #44, #48 | `Roster` | ok |
| `Ep05-Quote-k20`, `-k21` (overlays) | #84 | shared `Quote04` · `text`, `attribution`, `scrim`, `at`, `attributionAt` | ok |
| `Ep05-Quote-a02` (overlay) | #98 | shared `Quote04`, tag `as Ogden later told it` | ok |

## Airfield plan and 3D approach (added 15 Dec 2026)
- **Appendix B is Birmingham, not Southampton.** It was read in the appendices PDF (S2) in the browser: one page,
  "Birmingham International Airport - Layout", with two labels, `International Pier` (west) and `Hangar` (east).
  `Airfield` is traced by hand from that page (runways, taxiways, pier apron, hangar buildings, railway, perimeter
  road, north arrow), in the appendix's own orientation, laid on a tilted ground plane. Not on the appendix, so drawn
  approximately: the manned store "beside" the hangar (`-2`) and the drive to the pier (`-3`, tagged `ROUTE APPROX.`).
  Credit: AAIB report 1/92, Open Government Licence v3.0.
- **No plan of Southampton exists in the report.** `Ep05-Final3D` is a low camera flying a final approach to a short
  runway, tagged `SCHEMATIC` on screen. Real: runway 02, 1,723 m (1.10), a visual final approach, a June morning. A
  picture: the 3 degree path, the fields, the lights, the runway width. Where the aircraft stopped is not shown (the
  report only says it stopped on the runway).
- 3D is done with plain perspective maths in SVG. `@remotion/three` is not installed and nothing was installed.

## Thumbnails (`thumbs/`, 1280×720, code `remotion/src/Ep05/Thumb05.tsx`)
Render (laptop, seconds): `node scripts/render-ep05.mjs thumbs` with `OUT` set as for the stills. Each also renders at
320×180 (`_320.jpg`), the size it was checked at. Version 2 (15 Dec 2026, after the orchestrator's review).

| File | Still id | Words | What it is |
| --- | --- | --- | --- |
| `Thumb05-A1-22Minutes-Wide.jpg` | `Thumb05-A1-22Minutes-Wide` | 22 MINUTES | The creator's approved AI still (`flow/stills/CLIP01_still.jpg`): the aircraft with no livery, a small man in a white shirt out of the front-left windscreen, seen from behind, no face. Wider crop: nose, cockpit and the cabin windows. A thin amber ring and a sun kick on him |
| `Thumb05-A2-22Minutes-Tight.jpg` | `Thumb05-A2-22Minutes-Tight` | 22 MINUTES | Same still, pushed in on the cockpit (the still is enlarged 1.25 times, so slightly softer) |
| `Thumb05-B-Bolt.jpg` | `Thumb05-B-Bolt` | 0.66 mm · THE ONE HE FITTED | The real AAIB bolt photograph (Appendix E, OGL v3.0): both new bolts, enlarged 2.5 times, sharpened with an unsharp mask (nothing invented), graded to steel on deep blue. No ring and no measuring mark; a small amber label names the fitted one |
| `Thumb05-A3-HesOutside.jpg` | `Thumb05-A3-HesOutside` | HE'S OUTSIDE | Same still, enlarged 1.1 times: the man is about a quarter of the frame height. No ring. The still is soft at this size and holds no tighter |
| `Thumb05-C1-DontLetGo-Right.jpg` | `Thumb05-C1-DontLetGo-Right` | DON'T LET GO · 17,000 FT | The creator's hands-on-ankles still, mirrored: hands left, the open windscreen top right. Words "DON'T LET GO" on one line in the bottom-right strip, so the legs run visibly to the window; small amber "17,000 FT" tag |
| `Thumb05-C2-DontLetGo-Bottom.jpg` | `Thumb05-C2-DontLetGo-Bottom` | DON'T LET GO | Same still, not mirrored, tighter (the hands about 60 % of the frame), words bottom left. The windscreen is only a sliver top left, so the cockpit reads less well at 320 px than in C1 |
| `Thumb05-D1-HesOutside.jpg` | `Thumb05-D1-HesOutside` | HE'S OUTSIDE | **Lead.** The creator's plate `flow/stills/THUMB_inside_window.jpg`: from the co-pilot's seat, a man pressed against the outside of the frosted windscreen, palm on the glass, papers streaming out of the next window. Cold/warm split, cockpit foreground darkened, words in the dark lower left, never over the hand or body |
| `Thumb05-D2-17000ft.jpg` | `Thumb05-D2-17000ft` | 17,000 FT | Same plate, one amber line bottom left |
| `Thumb05-D3-NoText.jpg` | `Thumb05-D3-NoText` | (none) | Same plate, no words |
| `Thumb05-E1-DontLetGo.jpg` | `Thumb05-E1-DontLetGo` | DON'T LET GO | The creator's plate `flow/stills/THUMB_outside_close.jpg`: the man bent back over the cockpit roof, forearm across his face, hands gripping him from the window. Cropped so he and the windows fill the left two-thirds; warmer, punchier; words in the sky top right |
| `Thumb05-D1-HI.jpg` | `Thumb05-D1-HI` | कैप्टन / बाहर हैं | Hindi-text version of D1: same plate, grade and layout, only the words. Noto Sans Devanagari Black (the project's Devanagari face, weight 900) with the same stroke and shadow; no tracking, taller line box for the matras |
| `Thumb05-E1-HI.jpg` | `Thumb05-E1-HI` | छोड़ना / मत | Hindi-text version of E1, same treatment |
| `Thumb05-E2-22Minutes.jpg` | `Thumb05-E2-22Minutes` | 22 MINUTES | Same as E1 (08:33 to the landing at about 08:55) |
| (parked) | `Thumb05-C-DontLetGo` | DON'T LET GO | The drawn version. Not shipped. See below |

- **A is an AI image of a reconstruction.** The video is disclosed as altered content. The thumbnail must never be
  captioned, described or credited as a photograph of the event, here or in the description, community posts or
  Shorts covers. It has no airline name or logo and shows no face and no injury.
- **A1 against A2 at 320 px:** the man is found at once in both. A2 makes him larger; A1 keeps the whole nose and
  reads more clearly as an airliner. Props to re-crop: `pw` (plate width), `px`, `py`, `cue` (the ring, in the
  still's own pixels), `wordsAt`, `size`.
- **B:** credit if used: "Contains public sector information licensed under the Open Government Licence v3.0."
  (AAIB). It is as sharp as a 1990 print honestly allows. With the label it has five words, one over the rule; the
  label is the cue that replaced the ring. `lines[2]` empty removes it.
- **C is parked.** The drawn version is flat and breaks the cinematic rule. The composition stays in the Studio. To
  finish it: put the creator's AI still for clip 05 (empty seat) or clip 07 (hands on the ankles) in
  `remotion/public/episodes/05/stills/`, set `plate` to that file name in the `Thumb05-C-DontLetGo` still
  (`compositions.tsx`; `pw`, `px`, `py`, `wordsAt` place it), then `node scripts/render-ep05.mjs thumbs Thumb05-C`.
- None says whether he lived.
## The route map in 3D (`Map3D.tsx`, added 15 Dec 2026 at the creator's request)
The flight as a ribbon standing on the map, seen from the west (north left, south right). Blue = before the bang,
amber = after. One upright line per minute. Plain perspective maths in SVG, nothing installed. **The creator chose
this set on 15 Dec 2026: use it for every route map in the episode.** The flat versions stay only as a fallback.

| Composition id | Shot | Can replace | What it shows |
| --- | --- | --- | --- |
| `Ep05-Map3D-1` | #18 | `Route-1` | Birmingham, a line south, `TO MÁLAGA`, `81 PASSENGERS` |
| `Ep05-Map3D-2` | #28 | `Route-2` | the climb to Didcot, `17,300 FT` |
| `Ep05-Map3D-u01` | #70 | `Route-u01` | pull-out over Didcot with the two stamps. The HUD overlay and the stamps both sit top left, as in the flat version |
| `Ep05-Map3D-Drop` | #71 | `Descent` | 17,300 to 11,000 ft with its own running clock, so no HUD over it. Chips `UP TO 340 KNOTS` and `AUTOPILOT ON`, as in `Descent` |
| `Ep05-Map3D-Choice` | #78 | `Route-3` | Gatwick or Southampton; the Southampton line goes solid at 5.6 s |
| `Ep05-Map3D-On` | #85 | `Route-4` | 08:42 to 08:46, ends at 5,500 ft to match `HUD-5500` |
| `Ep05-Map3D-Cholsey` | #100 | `Route-5` | the end of the blue ribbon over Didcot, then the `CHOLSEY` pin. No fall line: how the windscreen fell is not recorded |
| `Ep05-Map3D-Whole` | spare | - | the whole flight in one 14 s move: trailer, Short or recap |

Props: `camera{from,to,at,seconds}` (each `{lon,lat,ft,az,tilt,dist}`: the point looked at, the bearing looked along,
tilt down, distance in nautical miles), `fly{from,to,at,seconds}` (local clock, seconds after midnight), `posts`,
`legs`, `places`, `chips`, `stamps`, `readout`, `planeSize`, `tag`.

**What is recorded and what is joined up.** Heights and times at 08:33, 08:35:28, 08:40, 08:42, 08:44, 08:46, 08:47,
08:48, and the positions over Didcot, 6 miles west and 7 miles south-west of Southampton, and 9 miles on final, come from
the report and its transcript. The track between them is joined smoothly; positions from 08:35 to 08:42 are dead
reckoning from heading and speed, and the climb before Didcot is a smooth guess. A left-hand orbit was asked for at
08:41; whether it was flown is not recorded, so it is not drawn. Heights are six times life size. Hence the tag
`Schematic · height not to scale` on screen.

**Height from 08:36 to 08:39: 11,000 ft (creator's decision, 15 Dec 2026).** The co-pilot says "maintaining one one zero" at about
08:34 and again at about 08:40, and the note at the top of Appendix A has him slowing to 150 kt at FL 110. The report's summary
(1.1) says he descended to FL100, which is the level he was heading for. `HUD-FL100` is now `HUD-FL110`; `shots.md` (k03-k11)
still says ~10,000.
## Not built
- **RG_REWIND** (#111): needs the finished clips it rewinds through.
- **RG_REASON state 1** (fallback only).
- Chapter cards, subscribe tag, the "exemplary" quote card: use the existing shared components.

## Things to know before the edit
1. **"27 HOURS" against the clock.** `shots.md` writes "SAT 04:00 → SUN 08:33 = 27 HOURS", but
   04:00 to 08:33 next day is 28.5 hours. The report's 27 hours is kept as the label; the job is
   drawn as a band from about 04:00 to 06:00 and the bracket runs from the band to 08:33. The
   run-back clock still lands on `SAT 04:00`.
2. **`0.66 mm`** is how much thinner the fitted bolt's shank is (0.026 in). The ring in the photo
   marks the countersink round the smaller head; it is not a 0.66 mm measurement of that ring. The
   label says `0.66 mm · TOO THIN`.
3. **Bolt positions** are spaced evenly round the frame (not surveyed). The six old bolts are one
   group at the outboard corner, as the report describes.
4. **The nose in `Ninety-C` / `-0`** is a simple front view, not the three-quarter drawing in the plan.
5. **Maps:** the coast is a simplified hand-drawn outline; places are at their real coordinates.
   The radar blips in `Sector` and the track between the 7, 5 and 4 mile calls in `Approach` are
   pictures, not recorded positions. The roll-out stop point in `Runways` is not recorded either.
6. **`6° DOWN` / `25° RIGHT`** are in `research/aaib_report_notes.md` (key facts, item 9, from report 1.11.2), so they stay in the graphic. The notes add one caution: the degree signs are lost in the PDF text ("60" / "250"), read as 6 and 25 degrees.
7. **Radio wording** is from the Appendix A notes with the hesitations ("er") removed. `Radio-k11`
   uses his own words ("requesting radar assistance, please, for the nearest airfield"); `-d04`
   uses the script's line. Stamp times follow `shots.md`.
8. **`TechLog`** shows only "Windscreen replaced." and a scrawl; no name, no second box.
9. The engineer is never named, and A211-9D appears nowhere.
10. **Ogden quote cards** (added 15 Dec 2026, after S15 was verified): `Ep05-Quote-k20` carries the tag `ONE OF THE CREW · AS NIGEL OGDEN RECALLED, 2005`, because those words were said by one of the others; `Ep05-Quote-k21` (his answer) carries `NIGEL OGDEN · 2005 INTERVIEW · HIS LATER RECOLLECTION`. `shots.md` row #84 still gives one tag for both.
11. **Order k19–k23.** `script.md` runs k19, k20, k21, k22, k20x, k23. `shots.md` rows #83, #84, #84b, #84c, #85 are in the same order, so there is no mismatch in the order. What is out of date in `shots.md` is only the `[VERIFY S15]` warning on row #84 and in the build list (the quotes are now verified), and row #98's tag `as later told` (the card uses `as Ogden later told it`). Graphics for this stretch: `Ep05-Quote-k20`, `Ep05-Quote-k21`, `Ep05-Reason` (k22), then `Ep05-HUD-5500` and `Ep05-Route-4` (k23).
