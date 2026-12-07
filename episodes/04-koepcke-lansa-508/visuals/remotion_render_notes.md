# Ep04 Remotion graphics: what to render on Spartan (7 Dec 2026)

Code: `remotion/src/Ep04/` (`compositions.tsx`, `Graphics.tsx`, `TrekMap.tsx`, `Trials.tsx`, `style.ts`), registered in
`src/Root.tsx` as Studio folder **Ep04-Koepcke1971** (trials in the subfolder **Ep04-Trials**). Rows: `shots.md`
(graphics table under the RG devices; rows #1, #34, #49, #66b, #76, trials on #8, #71, #102).

**Not yet type-checked or previewed:** the laptop has no Node install, so nothing was built locally. First step on
Spartan is the lint/type-check below; fix anything it reports before rendering.

## 1. Check and preview (Spartan, conda env node22, CPU only)

```
cd remotion
npm i                                    # only if node_modules is missing
npm run lint                             # eslint + tsc: must pass
node scripts/render-ep04.mjs stills      # 9 JPEG stills -> /data/gpfs/projects/punim0406/da_render/ep04_visuals/stills/
npm run dev                              # Studio; from the laptop: ssh -L 3000:localhost:3000 <spartan-node>
```

Look at, in Studio: the G2 plane and view line (timing against d10), the G1 marker speed, the G4 word timing, and the T3
projection (labels sit on their zones, no black corners).

## 2. Final clips (after the narration timing is set)

Set every `...At` / `fadeAt` / `durationSeconds` in `compositions.tsx` from the recorded English narration (word times
from the voice take), then:

```
node scripts/render-ep04.mjs clips Ep04-          # G1–G4 + trials; overlays as VP9 WebM with alpha, full frame as H.264
OVERLAY_FORMAT=prores node scripts/render-ep04.mjs clips OneOf92   # ProRes 4444 if the editor needs it (~40 MB/s: check disk first)
```

| Composition | Row | Type | Default length |
| --- | --- | --- | --- |
| Ep04-OneOf92 (G4) | #1 | overlay | 4.4 s |
| Ep04-AltitudeDrop (G1) | #34 | overlay | 4.0 s (no fade-out: the edit cuts to white) |
| Ep04-CanopySection (G2) | #49 | full frame | 20 s |
| Ep04-MapBeat-Alone (G3a) | #66b | full frame | 4.5 s |
| Ep04-MapBeat-SearchOff (G3b) | #76 | full frame | 7.0 s |
| Ep04-Trial-TwoLessons (T1) | #71 | overlay | 6.2 s |
| Ep04-Trial-JourneyStrip / -3 (T2) | #102 | overlay | 7.0 s |
| Ep04-Trial-TerrainFlyIn (T3) | #8 | full frame | 10 s |

About 65 s of graphics in all: a few minutes on 4 CPUs. Outputs to punim0406 (`OUT=` to change).

## 2b. Rendered locally to the VoxCPM narration (7 Dec 2026)

The clips are timed to `ep04_en_v2.wav` (VoxCPM2, 14:09) and its `timeline.csv`. No new recording is needed.

- Line starts come from timeline.csv.
- Cues inside a line come from the pauses in each picked line clip (±0.2 s). faster-whisper is not installed on the
  laptop; for word-exact cues, run `pick_takes.py`'s whisper on Spartan.
- The Hindi dub `ep04_hi_fit2` keeps the same line starts, so the clips sit at the same places. The text in them is
  English, though, and the in-line cues follow the English word order.

Local render command: `OUT=…/footage/graphics OVERLAY_FORMAT=prores node scripts/render-ep04.mjs clips`.
The output goes to `episodes/04-koepcke-lansa-508/footage/graphics/` (not committed). Overlays are ProRes 4444 with
alpha; full-frame graphics are H.264.

| Clip | Place at (narration time) | Length | Covers |
| --- | --- | --- | --- |
| Ep04-OneOf92.mov (G4) | 0:10.4 | 6.0 s | c02 "Of the ninety-two…" to 0.8 s into c03 |
| Ep04-Trial-TerrainFlyIn.mp4 (T3) | 0:37.8 | 12.3 s | p02–p03 + pause, to s01 |
| Ep04-AltitudeDrop.mov (G1) | 2:55.4 | 4.0 s | f02; cut to white at its end |
| Ep04-CanopySection.mp4 (G2) | 4:26.6 | 20 s | d08–d11, into d12 |
| Ep04-MapBeat-Alone.mp4 (G3a) | 6:50.3 | 4.5 s | end of t15 + HOLD, to h01 |
| Ep04-Trial-TwoLessons.mov (T1) | 7:23.6 | 6.6 s | h06 |
| Ep04-MapBeat-SearchOff.mp4 (G3b) | 8:03.5 | 7.0 s | h12 + HOLD; the zone fades on "called off" |
| Ep04-Trial-JourneyStrip(-3).mov (T2) | 13:26.1 | 10.3 s | e02–e04 |

## 3. The map base (done 7 Dec 2026)

G3a, G3b and T3 now sit on the real US DMA/NIMA J632 1:100,000 sheets, seven of them joined by
`remotion/scripts/ep04-topo-mosaic.ps1` (Windows PowerShell, System.Drawing): Aguaytia 1752, Panao 1751,
Sungaroyacu 1852, Codo del Pozuzo 1851, Puerto Inca 1952, Yuyapichis 1951, Santa Rosa 1953. The numbers are
**sheet numbers, not years** (editions 1994–2001). The script tone-matches the scans and writes
`remotion/public/episodes/04/map/trek_base.jpg` (3840×2159, lon -75.72..-74.53, lat -9.11..-9.77). The grade is done in
code (`TrekMap.tsx`).

- Positions come from lon/lat (`lonLat()` in `compositions.tsx`): crash zone at about 9°40.5′S 75°27′W, Panguana at
  about 9°37′S 74°56′W. The G3b marker sits on the sheet's own drawn Río Shebonya.
- **The crash coordinate comes from de.wikipedia, which gives no source for it.** It needs a real source in sources.md
  before publishing. It is drawn as a wide "approx." zone, about 9 km across.
- **Clearings filled (8 Dec 2026):** on these sheets green tint = forest and white = no forest (clearings, farmland and
  river flats as mapped in the 1990s editions, plus "datos insuficientes" areas). The white blocks read as seams on
  screen and show 1990s land use in a 1971 story, so the script fills near-white ground with the average forest tint and
  keeps all line work. `-keepClearings` turns this off.
- **Shaded relief (T3):** `trek_relief.jpg`, same grid as trek_base, from AWS Open Data Terrain Tiles z12 (~38 m),
  heights ×2 (`scripts/ep04-relief-tiles.ps1`, then `scripts/ep04-relief.ps1 -exag 2 -gain 200`).
- No creek or route line is highlighted: her route is not known. The G3a marker (a little north-east of the zone) is
  illustrative only.
- Large source files: the sheet JPEGs are in `footage/stills` (M03*, M04*). Copy `trek_base.jpg` to Spartan along with
  the repo, or rerun the script on Windows.
- T3 can optionally take a shaded-relief plate (`reliefSrc`). That would be a new download, so ask the creator first.

## 4. Open questions for the creator

- **"not to scale" tag on G2**: the proposal asked for it; the playbook's clean-frame rule bans "schematic" labels.
  Built but off (`scaleNote: ""`). Turn on only if you want it.
- **G4 hold**: the proposal said "holds 1.5 s and fades before c03"; the house rule (hold ≥ build + 2.5 s) gives 4.4 s.
  Default follows the rule; it may overlap c03's first half-second depending on the take.
- **T2 labels**: the 5-stop strip (as proposed) breaks the ≤3-label rule; a 3-stop version (`CRASH → RIVER → FOUND`)
  is built beside it. Pick one in the first cut, or drop both.
- **T1 timing**: synced to h06, the right half arrives ~3 s after the left, so the overlay runs ~6 s rather than the
  proposed ~3 s.
