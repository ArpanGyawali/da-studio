# Episode 06 edit

Built so far: the opening, o01 to c12 (49 shots, 2:21 on estimated timing). The rest of the film is not in the edit yet.

| What | Where |
| --- | --- |
| Plan: which picture, from which word | `remotion/src/Ep06Edit/plan06.ts` |
| The composition (`Ep06-Episode`; `Ep06-Check` adds the narration text under the picture) | `remotion/src/Ep06Edit/Episode06.tsx` |
| Moving graphics | `remotion/src/Ep06/Graphics06.tsx` |
| Commands: `info`, `stills`, `check` | `remotion/scripts/render-ep06.mjs` |

**Times are never typed.** The cut uses `voice/timeline_en_v1.csv` when it exists, else `voice/timeline_estimate.csv`. `info` prints every shot
and an audit (shot over 3 s in the first 30 s, over 4 s before 2:00, clip too short). Run it again when the voice arrives.

**Real film.** A `real` shot plays `visuals/clips/<name>.mp4` when that file is there, and its replacement when it is not. In the check copy the strip
says "stand-in: real film goes here". Names and seconds: `visuals/FOOTAGE_FOUND.md` section 10. All five of the opening are in.
Cut them again with `visuals/cut_real.py` (reads `footage/Youtube/`). Old 4:3 film is shown whole, with the same film dark and out of focus where
its black bars were (`edges` in the plan). The station's own marks stay on the picture.

**The white ring.** The real ring was white, the 3D one is orange. `visuals/ring_white.py` recolours it; results in `visuals/ring/` (not in git), used
where the plan says `ring: true`. Done: river_up, river_reveal, river_hero, river_top, river_fall, rescue_pass2, rescue_away1. Later chapters need the same.

**Links (not in git)**, from `remotion/public/episodes/06`: `flow`, `voice`, `clips` (to `visuals/clips`), `ring` (to `visuals/ring`), `d3` (to
`Decision Altitude/ep06_3d`), made with `mklink /J`. `photos/` holds copies from `footage/commons`.
The White House photo (o05 stand-in) is by Rainer Halama, CC BY-SA 3.0: credit it in the description if it stays.
