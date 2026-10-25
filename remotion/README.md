# Remotion: charts, maps and timelines

Runs with Node from the conda env `node22` (`conda activate node22`, or
`export PATH=/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin:$PATH`).

```
npm i                 # once
npm run dev           # Studio on port 3000; from your laptop: ssh -L 3000:localhost:3000 <spartan-node>
npm run lint          # eslint + typecheck
npx remotion render TurnaroundTimeline ../renders/NN-slug-turnaround.mp4 --props=../episodes/NN-slug/turnaround.json
npx remotion still TurnaroundTimeline frame.png --frame=300
```

## Rendering an episode set

`scripts/render-episode.mjs` bundles once and renders every composition whose id starts
with `Ep01-`, `Brand-` or `Thumb-` (an optional second argument filters by substring):

```
node scripts/render-episode.mjs previews [filter]   # JPEG stills -> ../episodes/01-everest-1996/visuals/previews/
node scripts/render-episode.mjs clips [filter]      # MP4 / ProRes / PNG -> ../renders/01-everest-1996/
node scripts/render-episode.mjs props               # default props -> ../episodes/01-everest-1996/visuals/*.json
```

`CONCURRENCY` (default 4) sets parallel frames for clips. Full-frame cards render as H.264
(CRF 18). Overlays (`*HUD*`, `*LowerThird*`, `*FootageLabel*`) render as VP9 WebM with alpha by default (small;
the project disk is nearly full); `OVERLAY_FORMAT=prores` gives ProRes 4444 `.mov` with alpha
(roughly 40 MB a second; check `df -h /data/gpfs/projects/punim0401` first). Existing outputs
are skipped, so a stopped run resumes; `FORCE=1` re-renders. Thumbnails render as PNG.

On Spartan, submit the whole set as a CPU job (16 CPUs, about 15–20 min):
`sbatch scripts/render-episode.slurm` (account punim0401; log in `../renders/01-everest-1996/`).

Single clip by hand:

```
npx remotion render Ep01-Stat-Wind ../renders/01-everest-1996/Ep01-Stat-Wind.mp4
npx remotion render Ep01-HUD-Night ../renders/01-everest-1996/Ep01-HUD-Night.mov \
  --codec=prores --prores-profile=4444 --image-format=png --pixel-format=yuva444p10le
npx remotion still Thumb-02-TooLate ../renders/01-everest-1996/Thumb-02-TooLate.png
```

An interactive job with a single CPU takes close to two hours for the set (about 11 min of
graphics). `/tmp` is node-local: render to GPFS.

## Channel identity (`src/brand/`)

- `theme.ts`: palette (night navy `#060A12`/`#0B1424`, ice `#EAF1F7`, slate `#8A98AA`, amber
  turnaround `#F2A33A`, red "past the line" `#E5534B`, cold blue `#7FB7E6`, warm `#E9C9A1`
  for the Jan Arnold call only), fonts (Playfair Display for titles and quotes, with lining
  figures; Inter for data), TV-safe margins (80 px sides, 100 px top/bottom).
- `Atmosphere.tsx`: `Grain` (pre-baked noise tiles in `public/brand/`), `Vignette`,
  `Spindrift` (deterministic drifting snow), `NightSky`, `RidgeSilhouette` (stylised, not a
  real profile), `SourceLine`, `Kicker`, and `CardShell` (the standard full-frame card with a
  short fade from and to black).

## Components

| Folder | Component(s) | What it does | Duration |
| --- | --- | --- | --- |
| `TurnaroundTimeline/` | `TurnaroundTimeline` | Hour axis, turnaround line, markers in time order. Two layouts: `axis` (labels stacked above/below one axis) and `rows` (one row per climber, grouped). | grows with markers (+`holdSeconds`) |
| `StoryClock/` | `StoryClockHUD`, `ClockCard` | Corner clock on alpha that ticks between two story times (handles midnight, an `endText` like "AFTER 3 PM", and an optional "past the turnaround" line); full-frame clock card for cold opens. | `durationSeconds` / 7 s |
| `ChapterCard/` | `ChapterCard` | `chapter`, `lens` and `title` variants; words rise in, amber rule draws. | `durationSeconds` |
| `RouteMap/` | `RouteMap` | Ken Burns move over a licensed image; route line draws through waypoints placed in image pixels; labels and time tags land as the line reaches them; `callout` and `range` annotations for hedged facts. Optional `arrowHead` (amber arrow on the moving end) and `labels` (up to four free labels in screen pixels, e.g. "to Kathmandu" at the map edge). Optional `camp` (tent icon and label at one waypoint, e.g. Camp IV on the South Col) and `altitudeScale` (see below). Always prints a credit and "Route approximate". | `durationSeconds` |
| `RadioCall/` | `RadioCall` | Radio transmission: stamp, hedge note, words typed like a transcript, animated waveform, flicker and scanlines. `tone: "warm"` drops the static for a private call. | `durationSeconds` |
| `TwoAccounts/` | `TwoAccounts` | Two accounts side by side with the amber line between; each side marked verbatim (quoted, italic) or paraphrase. | `durationSeconds` |
| `Stats/` | `CounterCard`, `CompareBars`, `DayDial`, `DotGrid`, `StopwatchCard` | Counting number with optional illustration (summit marks, headlamps, wind); bars drawn to scale with open-ended bars for lower bounds; 24-hour dial with hour bands; N-dot grid with K lit; stopwatch ring that fills to a sourced duration (`fill` < 1 for "nearly"), tick marks only, never a time of day. | `durationSeconds` |
| `Diagrams/` | `RopePlan`, `OxygenCache`, `SouthColNight` | Schematic explainers, each labelled as such: side profile with two lead-climber icons fixing line on steep steps, then the line left unfixed; an oxygen cache with "full" bottles, a reported radio claim (no quotation marks) struck through by the reveal; a top-down col with tents, a drop edge, a dotted wander ending in a huddle, a storm overlay and the sky clearing. People are anonymous icons. | `durationSeconds` |
| `Hypothermia/` | `HypothermiaStages`, `HeartRate` | Educational only: thermometer with four stages (wording from the cited review, no temperatures per stage, no treatment); ECG-style trace whose beats space out. | `durationSeconds` |
| `QuoteCard/` | `QuoteCard` | Quotes or statements, paginated; `typewriter`, `kinetic` or `statement`; one exact substring can be tinted amber. | from text length |
| `Names/` | `NamesOneByOne`, `SherpaRoll`, `ProfileCard` | Names one at a time on black; a name list that builds one name at a time and then rolls credits; a name card with sourced facts (no portraits). | from props |
| `Extras/` | `EndScreen`, `LowerThird`, `FootageLabel`, `Thumbnail` | 20 s end-screen background with clear slots (`showGuides` draws them in red for alignment); open-loop lower third on alpha; small caption over stock footage on alpha ("Illustrative footage", place names; burned in by `episodes/01-everest-1996/footage_edit.py`); 1280×720 thumbnail bases (`watch`, `headlamp`, `split`). | 20 s / `durationSeconds` / still |

### `TurnaroundTimeline` props

The defaults in the `Templates` folder are placeholder data. Every time must come from the
episode's `sources.md`. All fields after `sourceNote` are optional, so older props files
still render.

| Prop | Meaning |
| --- | --- |
| `title`, `subtitle` | Heading text |
| `dayStart`, `dayEnd`, `turnaroundTime` | 24-hour `HH:MM` |
| `turnaroundLabel` | e.g. "Hall's turnaround" |
| `turnaroundHedge` | printed after the time, e.g. "some recalled 2 pm" |
| `arrivals` | 1–12 markers, see below |
| `clock` | `12h` (default, for US/UK viewers) or `24h` |
| `showGapSummary` | Show "Last arrival +Xh past turnaround" at the end |
| `summaryText` | Sourced wording instead of the computed summary, e.g. "Hall waited more than an hour" |
| `lateCounter` | Red band and big "+70 min" counter from the line to the last marker (cold open) |
| `legend` | Up to four small legend lines |
| `holdSeconds` | Extra hold at the end |
| `brandFx` | Grain, vignette and spindrift (default on) |
| `layout` | `axis` (default) or `rows` (best for six or more markers) |
| `sourceNote` | On-screen source line |

Each marker: `{ name, time, timeLate?, kind?, timeText?, offsetText?, approx?, openEnded?, note?, side?, neutral?, group? }`.
`timeLate` gives the later of two reported times and draws a range ("2:10 or 2:15 pm").
`kind` is `summit` (●), `left` (◆, "left the summit") or `turnedBack` (▼). `timeText`
overrides the printed time ("after 3 pm"). `openEnded` draws a fading arrow for a lower
bound instead of a point, so "after 3 pm" is never plotted as an exact minute. `approx`
draws a dotted marker and a "~". `neutral` uses a non-red colour for people not bound by
this turnaround (another team). `group` sets the row heading in the `rows` layout; `side`
puts a label under the axis in the `axis` layout.

### `RouteMap` extras: `camp` and `altitudeScale`

Both are optional; props files without them render as before.

- `camp: { at, label, dx?, dy? }` draws a small tent (ice outline, amber door) at the waypoint
  named `at`, with `label` beside it. It fades in with that waypoint. Default offset 50, 14 px
  (right of the point, clear of a route climbing up-left and a label placed below-right).
- Waypoints take an optional `altitude` (metres, **sourced**; printed on the scale).
- `altitudeScale: { side?, heading?, caption?, sourceNote?, marks? }` draws a thin vertical
  scale inside the TV-safe area (`side` `right` by default, `left` sits under the title
  block). Its range is the lowest to the highest waypoint with an `altitude`. Waypoints without
  one get a name-only tick, placed by their vertical position on the map between those two
  (on the Patterson relief this matches the real heights within about 2%); no number is ever
  printed for them. Ticks land as the line reaches each waypoint, and an amber marker climbs
  the scale in step with the line (static maps show it at the last waypoint). Close labels are
  spread apart with short leaders. `caption` goes under the scale ("942 m of climbing"),
  `sourceNote` is appended to the credit line, and `marks` (up to two: `{ metres, label,
  color, appearAt }`) add a labelled tick whose position is **not** printed (e.g. "1995:
  turned back", 330 ft below the summit). The credit line now wraps, between " · " segments
  only, instead of running past the right margin.

## Assets (`public/`)

| File | Licence | Credit |
| --- | --- | --- |
| `episodes/01/everest-3d-map-clean.jpg` | CC0 | Tom Patterson, shadedrelief.com (courtesy). Printed labels removed with `scripts/clean-map.py`; the untouched download is in `../data/raw/maps/` (gitignored) |
| `episodes/01/everest-south-summit-goutam1962.jpg` | CC BY-SA 4.0 | Goutam1962 (thumbnails only; no people in frame) |
| `brand/grain-*.png` | own | generated noise |
