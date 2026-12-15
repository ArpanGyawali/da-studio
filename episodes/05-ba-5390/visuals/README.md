# Episode 05 graphics (British Airways 5390)

Code: `remotion/src/Ep05/`. Studio folder: `Ep05-BA5390`. 95 compositions, 1920×1080, 30 fps.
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
| `Ep05-HUD-Climb`, `-Frozen`, `-Dive`, `-u01`, `-FL100`, `-6000`, `-5500`, `-ToFinal`, `-Kick`, `-Approach`, `-Land` | ch. 3, 5, 6 | `Hud05` · `keys[{at,clock,alt,approx}]`, `frozen[{from,to}]`, `showSeconds`, `roundTo`, `place` | ok |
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
320×180 (`_320.jpg`), the size it was checked at.

| File | Still id | Words | What it is |
| --- | --- | --- | --- |
| `Thumb05-A-22Minutes.jpg` | `Thumb05-A-22Minutes` | 22 MINUTES | The creator's AI plate of the aircraft (`flow/stills/CLIP01_plate.jpg`, no livery), graded; a small drawn figure lying back on the cockpit roof at the size of the guide shape: dark uniform, no face, no injury, seen from far and above |
| `Thumb05-B-Bolt.jpg` | `Thumb05-B-Bolt` | 0.66 mm | The real AAIB bolt photograph (Appendix E, OGL v3.0), enlarged: the right bolt on the left, the fitted one ringed in red |
| `Thumb05-C-DontLetGo.jpg` | `Thumb05-C-DontLetGo` | DON'T LET GO | Drawn: the empty seat, the open windscreen frame with its empty bolt holes, a steward's back, arms out through the opening |

- Credit if B is used: "Contains public sector information licensed under the Open Government Licence v3.0." (AAIB).
- A uses an AI image of an object (allowed by rule 1); the figure is an illustration, never a photo of the event.
- Weak points: B is a 1990 print enlarged about three times, so it is soft; the red ring marks the countersink, while
  0.66 mm is the difference in shank diameter. C is a flat illustration; an AI still of the empty flight deck as the
  plate would lift it. In A the figure is small by design and is a dark mark at 168 px.
- No airline name or logo on any of them. None says whether he lived.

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
