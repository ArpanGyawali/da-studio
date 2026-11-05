# Episode 02 style frame: Manaslu 2022

One visual idea: **cold ice, one warm mark.** Everything is ice-blue on night navy. One orange marks only the
true summit and her decisions. On 26 September the frame drains to near-black. The lens breaks step out onto
notebook paper. The "same hour" split map on real terrain is the episode's one big graphic.

This look keeps episode 01's channel system (Playfair Display + Inter, TV-safe margins, CardShell conventions,
"Reconstruction" tag, clean frame). It changes the palette and the texture: lighter snow grain, no 1990s film look.
Code: `remotion/src/Ep02/style.ts` (tokens), `Shell.tsx` (the four grounds).

## Look frames (for approval)

All at `/data/gpfs/projects/punim0406/da_render/ep02_visuals/`. One 2×2 sheet: `ep02_look_frames.jpg`.

| Frame | File (`stills/`) | Shows |
| --- | --- | --- |
| The same hour (signature) | `Ep02-Map-SameHour.jpg` + 10 s motion test `mp4/Ep02-Map-SameHour.mp4` | Real terrain (Copernicus DEM, shaded relief, tilted in 3D, slow drift). Altitude sticks to scale: orange = her, ice = avalanche; the dotted level line and the 1,100+ m gap |
| Ink diagram | `Ep02-Ridge-TrueSummit.jpg` | Night-ice ground, one orange pin, white line work, large numbers |
| Lens notebook | `Ep02-Lens1-Signs.jpg` | Paper ground, ink and rust; "we've stepped out to think" |
| 26 September, mono | `Ep02-Text-SweptOff.jpg` | Near-black, no colour, words only (her fall gets almost nothing on screen) |

## Palette

| Token | Hex | Use |
| --- | --- | --- |
| ink | `#08111C` | base background |
| deep / panel | `#0C1A2A` / `#12243A` | sky gradient, panels |
| glacier | `#3E6A8E` | secondary data (the "before" bar) |
| **ice** | `#8FC3E8` | all data that is not her decision: avalanche, ropes, camps, dots |
| white | `#EEF4F8` | main text |
| mist / slate | `#A9B8C6` / `#6E7F92` | secondary text, attributions, fore-summit |
| **orange** | `#FF8A3D` | the one accent: true summit, her decisions ("too dangerous", "they stop"), Nelson's marker |
| mono bg / text / dim | `#06080B` / `#D5DBE1` / `#7D8894` | 26 September and the fall |
| paper / ink / rule / rust | `#ECE6DA` / `#1D2733` / `#C9C0B0` / `#B9521A` | lens breaks only |

Blue and orange are a colour-blind-safe pair. Red/green never carries meaning. WCAG contrast (computed): white on
ink 17.1:1, ice on ink 10.1:1, orange on ink 8.1:1, mist on ink 9.4:1, ink on paper 12.2:1, rust on paper 3.9:1
(rust is for large type and shapes only; lens body text is ink).

## Type (px at 1080p)

| Role | Font | Size |
| --- | --- | --- |
| Hero number (77, 404) | Playfair Display 700, lining figures | 132 |
| Title / question | Playfair 700 (lens: italic 400) | 96 |
| Punchline quote | Playfair 900 | 112 (92 if two lines) |
| Display number on maps | Playfair 700 | 72 |
| Labels | Inter 600 / Playfair 700 | 44 |
| Body / tags | Inter 400 | 38 |
| Attribution, hedges, research label | Inter 400 | 30 (never below 30: phone) |
| Kicker | Inter 600, tracking 8, caps | 28 |

At most about 7 words on screen at once (exceptions: a required hedge tag, a typed quote).

## Motion rules

- Motion only when it explains something: the ridge draws, the bars rise, the sticks stand up, the band glows.
  Then hold still. Graphics hold ≥ build + 2.5 s (+0.3 s per label) (playbook §3).
- Builds 0.6–1.4 s, one ease (`bezier(0.16, 1, 0.3, 1)`). Fades 0.4 s. No zoom-punches, no glitch, no whip pans.
- Camera moves only on terrain and photos: slow, under 8 % over a whole shot.
- The summit-day altimeter (`Ep02-Altimeter-SummitDay`, top-right) steps between sourced values only
  (Camp 4 7,500 m → 10:42 · 8,163 m). It never ticks through times or heights nobody recorded.
- One focal element per frame; generous negative space; left-aligned fact cards, centred quotes.

## Rhythm

| Part | Ground | Feel |
| --- | --- | --- |
| Setup, true summit, DP1 | ink | calm, slow builds, snow grain |
| Lens 1, Lens 2 | paper | still, hand-drawn rules, rust accent |
| 26 Sep (turn, DP2) | mono + ink | darker, tighter, near-monochrome; orange only on the summit |
| The fall | mono | the speck (≤2 s), then the empty face; typed words on black; no graphics |
| The same hour | ink + terrain | the one big graphic moment; music returns here |
| Aftermath, memorial | ink / mono | quiet; names hold together |

## Archive (WEF talk)

Her talk sits in a thin passe-partout (93 % frame, soft shadow, gentle grade) so archive reads apart from narration,
never cropped. Lower third "Hilaree Nelson, 2018" once (first clip only). Punchlines on a soft lower scrim.

## Real terrain: data and credit

- DEM: **Copernicus DEM GLO-30** (tile N28 E084), AWS open data. Pinned-comment credit:
  "Terrain: Copernicus DEM GLO-30 © DLR e.V. 2010–2014 and © Airbus Defence and Space GmbH 2014–2018, provided under
  COPERNICUS by the European Union and ESA." (The licence allows free use with this notice. Not a CC licence: the
  creator should confirm it is acceptable; it is data, not an image.)
- Built by `scripts/terrain_manaslu.py relief` → `remotion/public/episodes/02/terrain/relief.jpg`, `band_c3c4.png`,
  `relief.json` (15 km square, 5 m/px, north up). The raw tile is in `punim0406/da_media/ep02/terrain/`.
- What is placed on it: the summit (the DEM's highest cell) and the 6,800–7,450 m band (S61 heights) on the
  normal-route (north-east) side, with one ~7,000 m point for the avalanche stick. That position is approximate (no
  source gives coordinates); no camp is placed on the terrain; the fall has a general "south side" arrow only.
- Known artefact: a smoothed strip on the south face (Copernicus infill). Hidden by the tilt and fog in the current
  camera; check it if the camera moves.
- The SRTM z13 Terrain Tiles were tried first and dropped (void-fill plateaus beside the summit).
