# Episode 04 edit: the timed cut in Remotion (edit v1, 7 Dec 2026)

Same system as episodes 01–02: there is no NLE project. `build_edl.py` writes the cut from the narration timeline;
the composition **`Ep04-Episode`** (`remotion/src/Ep04Edit/Episode04.tsx`, 1920×1080, 30 fps) plays it. To change the
cut, change `build_edl.py`, rebuild, render.

## Files

| File | What it is |
| --- | --- |
| `build_edl.py` | **The edit.** Every shot and overlay, keyed to `shots.md` v3 row numbers, anchored to narration line ids in `../voice/timeline_en_v2.csv` (`T("d14")`) or a phrase inside a line (`W("c02", "Of the ninety-two")`). No programme time is typed in. Prints an audit |
| `edl.json` | Read by `Episode04.tsx`: shots (contiguous), overlays, dips, chapters. Same schema as ep02 (`remotion/src/Ep02Edit/types.ts`), so the shot views are ep02's |
| `edl_table.md` | The cut as a table + the audit (placeholders, AI use, still reuse, slowed clips) |
| `chapters.txt` | YouTube chapters (first at 0:00, ≥ 10 s apart) |
| `media_index.json` | Media key → file, length, credit, caption (written by the media prep: `prep_stills.py`, `prep_media.ps1`) |
| `make_rewind.ps1` | The Rewind (#101): six placements reversed at x3.33 + the boat at x2, scan lines, chroma split, grain -> `public/episodes/04/media/RW_REWIND.mp4` |
| `../visuals/ep04_props.json` | Composition id → component + props (the Remotion cards, maps, quotes, tags: `remotion/src/Ep04/`) |

Anything not built yet (as of 7 Dec only the SANDAL_STOP v3 take) is a labelled placeholder card in the
render and is listed under "Placeholders" in `edl_table.md`. Nothing crashes on a missing file.

## Narration and audio

- English: VoxCPM2 take `ep04_en_v2.wav` (14:05.2 of speech), timeline `../voice/timeline_en_v2.csv` (a copy of
  `voice_tests/listen_passage/ep04_en_v2.timeline.csv` on the laptop). Programme = narration + 4.6 s + 20 s end
  screen = 14:29.8.
- Hindi: `ep04_hi_fit2.wav` is fitted to the same line starts (voice_tests/fit_dub.py), so the same picture serves it;
  upload it as YouTube's second audio track.
- No Whisper word times yet: phrase cues inside a line (`W`) are placed by character position (±0.3 s). For exact
  cues, run word timings on Spartan and save `words_en_v2.json` here (format of ep02's `words_AP.json`).

## Decisions in v1 (Claude, delegated by the creator 7 Dec 2026)

- **Trials:** T3 replaces the planned fly-in (#8); T1 on h06 (#71); T2 in its 3-stop form (#102). Each can be removed
  by deleting its line.
- **G2:** no "not to scale" tag (clean-frame rule). **G4:** holds 4.4 s (build + 2.5 s rule).
- **AI reuse:** only the callbacks in `flow/prompts.md` repeat. #102 uses BOAT_BANK1 (the other take of the same boat), so
  no footage repeats there; the cold open uses CANOPY_FALL whole, and #5 ("I saw trees below me") sits on stock aerial
  canopy instead of re-using it.
- **Lines cut in the final narration:** z01/z03/z04 (rows #106 Panguana 2004 and #108 the hectares map are gone);
  #16 (creator's hands, optional) is not used; the next-episode teaser (#104) is replaced by the neutral end screen.
- **Stills:** #90 uses a Panguana 2004 spare and #76b (u01, now after w14b) keeps Camp-2008-2, so no still repeats
  within 90 s; #74 is a second hoatzin photo rather than the #17 photo again.
- **Quotes on black** only where the script asks for silence (#26, #32, #35, #110); the rest sit on darkened footage.
- Slowed AI clips (0.6–0.75×): #1 cold open, #61 plane, #72 thicket, #80b boat, #87 men under the roof.

## Rebuild and render

```
# laptop (Windows): portable Node at E:\Arpan_yt_extra\tools\node
python build_edl.py                                   # voice_env python is fine
cd ..\..\..\remotion
npm run lint                                          # eslint + tsc
$env:COMP="Ep04-Episode"; node scripts/render-ep02-cut.mjs stills ..\episodes\04-koepcke-lansa-508\edit\stills 5 60 300 600

# Spartan (the full render): conda env node22, same commands; then chunks + join as ep02
COMP=Ep04-Episode sbatch --mem=120G --export=ALL,CRF=18,CONCURRENCY=6 --array=0-7 scripts/render-ep02-cut.slurm chunk ARRAY 8 /data/gpfs/projects/punim0406/da_render/ep04_edit/chunks
```

Media reach Remotion through Windows junctions under `remotion/public/episodes/04/` (flow, stock, sfx, voice → the
episode folders; stills and media are resized copies). All gitignored; copy the media to punim0406 for Spartan.
