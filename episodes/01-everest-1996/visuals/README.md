# Episode 01 visuals: Everest 1996

Remotion graphics for `script.md`, built in `remotion/` (see `remotion/README.md` for the
component catalogue). Every composition id below is registered in `remotion/src/Root.tsx`
under the folders **Ep01-Everest1996**, **Brand** and **Thumbnails**.

- **Props:** `visuals/<composition-id>.json` (generated from the defaults in `Root.tsx` with
  `node scripts/render-episode.mjs props`; edit `Root.tsx`, then regenerate).
- **Previews:** `visuals/previews/<composition-id>.jpg` (one representative frame each).
- **Renders:** `renders/01-everest-1996/<composition-id>.mp4` (H.264, 1920×1080, 30 fps),
  `.webm` for overlays (VP9 with alpha), `.png` for thumbnails. `renders/` is gitignored.

Look: night navy, ice white and slate, Playfair Display titles, Inter data, amber (#F2A33A)
for the turnaround line, red for "past the line", light grain, vignette and spindrift.
Every data card carries a source line inside the TV-safe area.

## Shot list rows → compositions

| Row | Shot | Composition | Length | Notes |
| --- | --- | --- | --- | --- |
| 1, 4 | Flow clips (summit, watch) | `Ep01-HUD-ColdOpen` (overlay) | 8 s | Corner clock "10 MAY 1996 · 2:10 PM · +1h 10m past 1 pm" over the AI clip |
| 2 | Clock "2:10 PM" + hedge | `Ep01-ClockCard-ColdOpen` | 7 s | Digits roll 1:00 → 2:10; "Turnaround: 1 pm (some recalled 2 pm)"; "Seventy minutes past the deadline." |
| 3 | Timeline, line drops, marker at 2:10 | `Ep01-Timeline-ColdOpen` | 10.1 s | Red band grows from 1 pm to Hall's 2:10 marker, counter runs to "+70 min" |
| 5 | Title card | `Ep01-Title` | 5.5 s | "Decision Altitude / Everest 1996 / The turnaround time" |
| 8 | "39 climbers to the summit, 1990–95" | `Ep01-Stat-39Summits` | 7 s | Counter + 39 summit marks |
| 9 | "$65,000 per client" | `Ep01-Stat-65000` | 6 s | Counter |
| 10 | Hall's rule quote | `Ep01-Quote-Hall` | 13.1 s | Two pages, typewriter; "get back down alive" in amber |
| 11 | Map, "330 ft short, 1995" | `Ep01-RouteMap-Hansen1995` | 10 s | CC0 relief map instead of the SRTM 3D terrain (see below). Camp IV tent; altitude scale (right) with an amber "1995: turned back" tick 330 ft (100.6 m) below the summit, no height printed for it |
| 12 | Hansen quote | `Ep01-Quote-Hansen` | 12.1 s | Two pages, kinetic words |
| 14 | Pay bars | `Ep01-Stat-PayGap` | 9 s | $65,000 vs about $2,000, to scale; notes the two were different teams |
| 15 | Lopsang card | `Ep01-Profile-Lopsang` | 8 s | Sirdar, Fischer's team; 23 (his own account); no bottled oxygen |
| 18 | Flow clip, night headlamps | `Ep01-HUD-Departure` (overlay) | 8 s | Clock runs 11:35 pm, 9 May → midnight, date flips to 10 May |
| 19 | Route animation | `Ep01-RouteMap-Ascent` | 14 s | Ken Burns push-in, route draws Col → Balcony → South Summit → Hillary Step → Summit; tags "Hall's team left 11:35 pm, 9 May" and "Hall: 2:10 pm". Camp IV tent at the South Col; altitude scale on the left (7,906 m → 8,848 m, "942 m of climbing"), marker climbs with the line |
| 20 | "33 climbers set out" | `Ep01-Stat-33Climbers` | 7 s | Counter + 33 headlamps on a ridge line |
| 21 | Rope-fixing plan | `Ep01-Diagram-RopePlan` | 12 s | Stylised side profile; Ang Dorje (Hall's team) and Lopsang (Fischer's team) as anonymous icons ahead, fixed line draws on the two steep sections, headlamps behind. At 6.5 s the line goes red and dashed, both figures fade equally (no blame), headlamps bunch under the first step: "The ropes weren't ready." No times |
| 22 | Ang Dorje vs Lopsang | `Ep01-TwoAccounts-Ropes` | 14 s | Lopsang's side is a paraphrase (marked) |
| 23 | Short-roping / bonus | `Ep01-TwoAccounts-Bonus` | 16 s | Then `Ep01-TwoAccounts-Sick` (12 s) for the letter vs "tired and sick" tape |
| 25 | "nearly an hour" at the steep steps | `Ep01-Stat-NearlyAnHour` | 9 s | Stopwatch ring fills to just short of full; "~1 hour / nearly an hour" and the script line. Tick marks only: no numerals, no time of day (replaces the ticking clock) |
| 26 | Hutchison quote | `Ep01-Quote-Hutchison` | 12.9 s | "1 P.M. turn-around time" in amber |
| 27 | Three clients turn back | `Ep01-Timeline-TurnedBack` | 9.6 s | One ▼ marker at ~11:30 am; "They never reached the summit. They all made it home." |
| 28–31 | Flow/archive under the summit beat | `Ep01-HUD-SummitWait` (overlay) | 10 s | Clock runs 2:10 → stops on "AFTER 3 PM", "more than 2h past 1 pm" |
| 29, 31, 68 | Summit arrivals | `Ep01-Timeline-Full` | 19.8 s | Rows layout, all sourced times; ends on "Hall waited more than an hour" |
| 30 | "just in sight" | `Ep01-Radio-JustInSight` | 7 s | 2:30 pm |
| 32, 50 | Before mid-rolls | `Brand-LowerThird-OpenLoop` (overlay) | 6 s | "Coming up: The man they left for dead". Use once, before one break |
| 33 | "PLAN CONTINUATION" | `Ep01-Lens-PlanContinuation` | 5 s | |
| 34 | NTSB card | `Ep01-Stat-NTSB37` | 11 s | 37 + the report's sentence |
| 36 | 51% vs 15% | `Ep01-Stat-MITStorms` | 11 s | 39/77 vs 79/531; correlation caveat on screen |
| 37 | Survivor vs death summit times | `Ep01-Stat-SummitDial` | 10 s | 24-hour dial: 9–10 am vs 1–2 pm |
| 40 | Oxygen call | `Ep01-Radio-Oxygen` | 8 s | "4:15 or 4:31 pm", reported words, not a quote; pair with `Ep01-HUD-OxygenCall` (8 s) |
| 41 | South Summit cache | `Ep01-Diagram-OxygenCache` | 11 s | Two bottles fill green, "FULL"; radio bubble "The bottles there were empty." (reported words, no quotation marks) attributed "Andy Harris, by radio — according to Krakauer"; at 7.2 s it is struck through and "They weren't." lands |
| 42 | Cotter's calls | `Ep01-Radio-KeepMoving` | 7 s | 2:46 am, "might have been Hall" |
| 44 | Wind card | `Ep01-Stat-Wind` | 9 s | "around 70 mph" + "more than 30 metres a second" |
| 45 | South Col top-down | `Ep01-Map-SouthColNight` | 15 s | Schematic: tents, the Kangshung edge as a red drop line, the dotted wander of Beidleman's group ending in a huddle of 11 at the edge; storm (haze, wind, snow) from 1.6 s; sky clears at 10 s with "When the sky cleared around midnight, some of them staggered in." Boxed "Positions approximate — schematic"; no distances |
| 46 | Lopsang on Fischer | `Ep01-Quote-LopsangFischer` | 25.4 s | Three pages, one per narration line |
| 47 | Gau | `Ep01-Quote-Gau` | 5.6 s | "Scott, move, move!" |
| 48 | 12+ hours vs 30 minutes | `Ep01-Stat-12Hours` | 9 s | 12+ bar fades out (lower bound) ; or `Ep01-RouteMap-Night` (12 s; Camp IV tent, altitude scale on the right) |
| 49 | "Doug's not here" | `Ep01-Radio-DougNotHere` | 8 s | Pair with `Ep01-HUD-Night` (10 s: 2:46 → 4:43 am, 11 May) |
| 53 | Hypothermia stages | `Ep01-Lens-Hypothermia` (5 s) then `Ep01-Hypothermia-Stages` (12 s) | | III and IV highlighted with the review's wording |
| 54 | Heartbeat | `Ep01-Hypothermia-Heart` | 12 s | Beats space out; "~50% lower pulse rate at 28 °C body temperature" |
| 55 | 183 cases | `Ep01-Stat-183Cases` | 9 s | 95 of 183 lit, scattered; 51.9% |
| 56 | "warm and dead" | `Ep01-Quote-WarmAndDead` | 6.9 s | |
| 57 | Weathers stood up | `Ep01-Statement-WeathersStood` | 8.6 s | |
| 58 | Rescue stops 100–200 m short | `Ep01-RouteMap-Rescue` | 11 s | Then `Ep01-Radio-Thermos` (9 s). Camp IV tent; no altitude scale (the 100–200 m range annotation carries the frame) |
| 59 | Hall–Arnold call | `Ep01-Radio-JanArnold` | 14 s | Warm, no static, no waveform noise; `Ep01-HUD-LastCall` (8 s, 6:20 pm) if needed |
| 61 | Eight names | `Ep01-Names-EightDied` | 32 s | 3.5 s per name, white on black |
| 63 | Helicopter | `Ep01-Map-HelicopterRoute` then `Ep01-Quote-MadanKC` (10.3 s) | 12 s | CC0 relief map: "Above the Khumbu Icefall / about 6,000 m (reports vary)" → Base Camp → off the map, "to Kathmandu"; pilot "Lt. Col. Madan K.C., Royal Nepalese Army"; "13 May 1996". The route runs outward (Gau, S7: from the pickup to Base Camp, then on to Kathmandu); where the helicopter took off from is not in the sources, so no inbound "from Kathmandu" leg is drawn. Positions by the original map's labels (Icefall ~0.52/0.66, Base Camp ~0.50/0.79 of the image), "Route approximate" |
| 66 | Lopsang's death | `Ep01-Statement-Lopsang` | 10.5 s | "21 September 1996. An avalanche on the Lhotse Face. His body was not found." |
| 69 | Close question | `Ep01-Statement-WhatWouldYouDo` | 7.1 s | |
| 70 | Sherpa roll + credits | `Ep01-SherpaRoll-Credits` | 65.5 s | 14 names one at a time, "Fourteen names.", then a slow credits roll |
| — | Chapter cards | `Ep01-Chapter-1-TheRule` … `Ep01-Chapter-6-Aftermath` | 4.5 s each | Drop at the beat starts listed below |
| — | End screen | `Brand-EndScreen` | 20 s | Clear slots for two videos and the subscribe button; "Next episode: Manaslu, 2022 — the ski down from the top" (was Lukla until 5 Nov 2026) |
| — | End-screen teaser | `footage/manaslu_16x9_teaser.mp4` since 5 Nov 2026: slow push on the Manaslu base-camp photo (Udhabkc, CC BY-SA 4.0). Until then: `footage/lukla_16x9_teaser.mp4` | 13.5 s | (Lukla version, retired: real Pexels footage of a Twin Otter landing at Lukla and taxiing in (vertical clip centred on a blurred, darkened fill). Place it in the end screen's "Next episode" slot area or just before `Brand-EndScreen` as the teaser for the Lukla episode; it shows Lukla today, not a crash |
| — | Thumbnails | `Thumb-01-1PMRule`, `Thumb-02-TooLate`, `Thumb-03-2Hours` | still | 1280×720 bases for the three concepts in `script.md` |

### Rows not built (and why)
- Rows 21, 25, 41, 45 and 63 were added in a second pass (above). Row 25 no longer uses a
  clock: the sources give only "nearly an hour", so the card shows elapsed time, never a
  time of day.
- **11** asked for SRTM 3D terrain; the CC0 shaded-relief map is used instead (no DEM
  pipeline in the repo yet). Row 63 uses the same map.

## Stock footage (Pexels, graded)
Built by `episodes/01-everest-1996/footage_edit.py` (one shared grade with per-clip exposure;
`sbatch footage_edit.slurm` re-runs the whole set). Outputs in `renders/01-everest-1996/footage/`
(1920×1080, 30 fps, H.264 CRF 18, no audio); previews in `visuals/previews/footage_<name>.jpg`.
Captions are `Ep01-FootageLabel-*` overlays (VP9 WebM alpha, `remotion/src/Extras/Extras.tsx`
`FootageLabel`); `<name>_labelled.mp4` has the caption burned in. Credits: sources.md, "Stock footage (Pexels)".

| Clip | Length | Shot row | Caption overlay |
| --- | --- | --- | --- |
| `trial_establish` | 10 s | 7a | — |
| `trial_trail` | 6 s | 13 | — |
| `map_hands` | 4.9 s | 9a | — |
| `amadablam_clouds` | 11.9 s | 16 | `Ep01-FootageLabel-AmaDablam` "Ama Dablam, Khumbu region" |
| `trekkers_queue` / `trekkers_setout` | 9.3 s / 4.9 s | 24 | `Ep01-FootageLabel-TrekkersQueue` / `-TrekkersSetout` "Illustrative footage" |
| `summit_ridge` | 7.7 s | 28a (optional B-roll; not the cold open) | `Ep01-FootageLabel-SummitRidge` "Illustrative footage" |
| `plane_approach` | 9.5 s | 35 | — (a take-off at an unidentified airport; keep generic) |
| `heli_airborne` | 4.4 s | 64 | `Ep01-FootageLabel-Heli` "Helicopter in the Himalaya, today · illustrative" |
| `flags_slowmo` | 10 s | 67 | — |
| `porters_close` | 4.7 s | 67a | `Ep01-FootageLabel-Porters` "Illustrative footage" |
| `blizzard_whiteout` | 8 s | 38a ("By four o'clock, snow was falling.") | — |
| `blizzard_overlay` | 8.8 s loop | over rows 42, 45, 48 (around Flow row 43) | compositing layer, see below |
| `headlamp_night` | 8.9 s | headlight.mp4 4.5–13.5 s | 11:35 pm departure / night climb (rows 18–19) | `Ep01-FootageLabel-Headlamp` "Illustrative footage" |
| `clouds_peak_storm` | 12.4 s | snow_blowing.mp4 0–12.4 s, crop around the summit | storm build: re-hook row 16 alt, or "By four o'clock, snow was falling." (38a) | — |
| `storm_clouds_dark` | 8.9 s | dark_timelapse.mp4 0–9 s | "something you can't see" / the falling-pressure line (after 38a), lens 1 | — |
| `backpack_approach` | 10 s (2x slow-mo) | backpack.mp4 0–5 s | Setup, the clients arriving (rows 7a–13) | `Ep01-FootageLabel-Backpack` "Illustrative footage" |
| `tent_frost_wind` | 4.8 s | tent_wind.mp4 0–4.9 s (768×432 upscaled, soft) | South Col night/dawn (rows 45, 52); short cut only | — |
| `boudhanath_stupa` | 8 s | bouddhanath stupa.mp4 5–13 s, top crop | Close: Nepali context near "The people who made the climb possible." (67/67a) or Setup row 6 | `Ep01-FootageLabel-Boudhanath` "Boudhanath, Kathmandu" |
| `iceaxe_silhouette` | 4.1 s | crampons and frost ice and more.mp4 1.2–5.3 s (720p) | climb / rope sections (rows 21–24) | `Ep01-FootageLabel-IceAxe` "Illustrative footage" |
| `icicles_macro` | 3.7 s (1.5x slow) | crampons and frost ice and more.mp4 5.6–8.1 s (720p) | hypothermia lens (rows 53–56) | — |
| `crampons_fixedrope` | 3.1 s (2x slow) | globe and crampons and more useful.mp4 4.85–6.45 s (720p) | fixed ropes: row 21 (rope plan) or 24 | `Ep01-FootageLabel-CramponsRope` "Illustrative footage" |
| `summit_alpenglow` | 6.9 s (1.25x slow) | globe and crampons and more useful.mp4 7.65–13.25 s (720p) | first light / aftermath (row 51 area, 5. First light chapter) | — (Karakoram peak, never name it) |
| `milkyway_camp` | 4.3 s | mily_way and more.mp4 0–4.3 s (720p) | the night before / 2:46 am (rows 18, 42) | — |
| `lukla_16x9_teaser` | 13.5 s | end screen | — |
| `lukla_vertical_short` | 13.5 s | Shorts | — native 1080×1920 for a Lukla teaser Short or the next episode's Shorts; add captions in the Shorts edit |

**`blizzard_overlay` (compositing layer):** white snowflakes on pure black, 8.8 s, loops seamlessly
(the last 0.8 s crossfades into the first frame). Put it on a track above a dark card, e.g.
`Ep01-Map-SouthColNight`, `Ep01-RouteMap-Night`, `Ep01-Stat-Wind`, with blend mode **Screen** (or
Add / Linear Dodge) at **40–70 % opacity**; black drops out. Loop it end to end for longer cards; scale
it 110–130 % or flip it horizontally on a second pass for variety. Keep it off text-heavy moments
where flakes would cross the words, or lower it to ~35 % there.

Not used: `gear backpacking.mp4` (768×432, wrong mood).
Second batch, rejected scenes: headlight.mp4 0–4 s (a lit, smiling face); the compilations' black lead-in,
cloud time-lapse at 8.2–11.4 s and 1-s inserts (ice axe planted, white boot), the orange climber lying back
kicking crampons at 12.5–18.8 s (reads as a fall); in "globe…": mitten close-up (1.6 s, sunny), tiny climber
under a snow cloud (2 s, 720p wide), K2 panoramas (1–1.4 s), legs with a CAMP logo, three climbers with faces;
milky-way file's last scene (1.7 s, pink lens flare); backpack.mp4 after 5 s (second person turns toward camera);
Boudhanath plaza level (identifiable faces). The 720p clips are denoised, lanczos-upscaled and sharpened:
keep them short. `blizzard.mp4` is the creator's replacement
clip (snowfall against a grey sky); the earlier ski-station version was dropped.

## Overlays (alpha)
`Ep01-HUD-*`, `Brand-StoryClockHUD` and `Brand-LowerThird-OpenLoop` render as VP9 WebM with
an alpha channel (small files; the project disk is nearly full). If the editor does not read
WebM alpha, re-render one as ProRes 4444: `OVERLAY_FORMAT=prores FORCE=1 node
scripts/render-episode.mjs clips Ep01-HUD-Night` (about 40 MB a second of overlay). Drop them
on a track above the footage. The HUD sits in the
top-left TV-safe corner. Its intermediate minutes while ticking are a transition device, not
story times: only the start and end values are sourced.

## The assembled episode (`Ep01-Episode`)
The finished cut is the Remotion composition `Ep01-Episode` (`remotion/src/Episode/`). It embeds the
compositions above directly with their props: no pre-rendered card MP4s are used. It also uses the graded
footage (via `public/episodes/01/footage`) and the Commons photos in `remotion/public/episodes/01/photos/`,
each shown with its credit line while visible. Edit list, chapters, captions and how to re-render, swap
the mix or drop in Veo clips: `../edit/README.md`. Per-card grain, vignette and edge fades switch off
inside the episode (`EpisodeFinishContext` in `brand/Atmosphere.tsx`). The episode applies one finish pass.
`QuoteCard` (`pageStarts`) and `SherpaRoll` (`nameAt`, `closingAt`, `namesOnly`) gained optional props so
the cut can sync pages and names to the narration. Standalone renders are unchanged.

## Suggested YouTube chapters (approximate)
Superseded by `../edit/chapters.txt` (taken from the real cut). Estimated from the script at 150 words a minute, plus the title card (5.5 s), chapter cards
(4.5 s) and lens cards (5 s). Re-time from the final edit before publishing; YouTube needs
the first chapter at 0:00 and each chapter to be at least 10 s.

```
0:00 2:10 pm on the summit
0:49 The rule
3:06 The climb
5:35 2:10 PM: Hall waits
6:35 Why good people keep going
8:06 The storm
11:09 First light
12:40 When cold looks like death
13:52 Aftermath
16:21 What would you have done?
17:47 Fourteen names
```

Chapter cards go at 0:49, 3:06, 5:35, 8:06, 11:09 and 13:52 (lens cards at 6:35 and 12:40).

## Sources behind the on-screen numbers
| On screen | Source (sources.md) |
| --- | --- |
| Turnaround 1 pm (some recalled 2 pm) | S1, S7, S16 |
| Boukreev 1:07 pm | S3 (his letter: "at the top of Everest from 1:07 p.m.") |
| Krakauer left 1:17 pm | S1 |
| Beidleman 1:25 pm | S1 |
| Hall 2:10 or 2:15 pm | S1 / S11 |
| Fox 2:15 pm, recalled a 2 pm turnaround | S16 |
| Gau ~3 pm | S13 (HDB: "on top 3:00 pm") |
| Hansen after 3 pm | S1 |
| Fischer ~3:15 or 3:30 pm | S12 / S1 |
| Three clients turned back ~11:30 am | S1 |
| 2:30 pm "just in sight" | S6 |
| 4:15 or 4:31 pm oxygen call | S6, S11 / S1 |
| 2:46 am "Keep moving! Keep going!" | S1 |
| 4:43 am South Summit; "Doug's not here" | S1, S7 |
| 12+ hours vs half an hour | S1 |
| 6:20 pm Jan Arnold call, words | S1 |
| 39 climbers 1990–95; $65,000; 33 set out; 11:35 pm departure | S1 |
| about $2,000 | S40 |
| ~70 mph; >30 m/s | S1; S70 |
| 37 crashes, NTSB sentence | R3 |
| 51% (39/77) vs 15% (79/531) | R2 |
| 9–10 am vs 1–2 pm, 1921–2006 | R1 |
| Swiss stages III/IV wording; ~50% at 28 °C; "warm and dead" | R7 |
| Check for up to a full minute | R9 |
| 183 cases, 95, 51.9% | R8 |
| Eight names | S10, S15 |
| Fourteen Sherpa names | S8 (exactly as script.md) |
| "nearly an hour" at the steep steps; ropes not ready; Ang Dorje / Lopsang as lead Sherpas | S1, S7 |
| Two full bottles at the South Summit; Harris's report (according to Krakauer); "They weren't." | S1 |
| 11 people huddled near the Kangshung edge; sky cleared around midnight | S1 (S12) |
| 13 May; Lt. Col. Madan K.C., Royal Nepalese Army; above the Icefall | S1, S7, S23, S99 |
| about 6,000 m (reports vary); Base Camp, then Kathmandu | S7 (Gau); S23 |
| Map | Tom Patterson, shadedrelief.com, CC0 (printed labels removed with `remotion/scripts/clean-map.py`) |
| 7,906 m (South Col), 8,848 m (summit), "942 m of climbing" (8,848 − 7,906) on the route-map altitude scale | Heights as printed on Patterson's map ("South Col 7906", "8848"), credited on screen. Balcony, South Summit and Hillary Step have no sourced heights: ticks with names only, placed by map position |
| Thumbnail photo | Goutam1962, CC BY-SA 4.0 (`Mount_Everest_a_close_view_with_south_summit_and_yellow_band.jpg`) |

## Re-render
```
cd remotion
export PATH=/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin:$PATH
node scripts/render-episode.mjs previews          # all previews (about 1 s each)
CONCURRENCY=4 node scripts/render-episode.mjs clips Ep01-Radio   # one family
sbatch scripts/render-episode.slurm                                 # everything, 16-CPU Slurm job
node scripts/render-episode.mjs props             # refresh the JSON props files
```
