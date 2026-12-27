# Episode 06 edit

The whole film is in the edit: 202 shots, 14:48 on estimated timing, ending with the memorial card. The end screen is not made yet.

| What | Where |
| --- | --- |
| Plan: which picture, from which word | `remotion/src/Ep06Edit/plan06.ts` |
| The composition (`Ep06-Episode`; `Ep06-Check` adds the narration text under the picture) | `remotion/src/Ep06Edit/Episode06.tsx` |
| Moving graphics | `remotion/src/Ep06/Graphics06.tsx` (opening), `Graphics06b.tsx` (the rest) |
| Commands: `info`, `stills`, `check` | `remotion/scripts/render-ep06.mjs` |

**Times are never typed.** The cut uses `voice/timeline_en_v1.csv` when it exists, else `voice/timeline_estimate.csv`. `info` prints every shot
and an audit (shot over 3 s in the first 30 s, over 4 s before 2:00, clip too short). Run it again when the voice arrives.

**Real film.** A `real` shot plays `visuals/clips/<name>.mp4` when that file is there, and its replacement when it is not. In the check copy the strip
says "stand-in: real film goes here". Names and seconds: `visuals/FOOTAGE_FOUND.md` section 10. All are in, except the WTTG fire boat (s11 uses our own drawing).
Cut them again with `visuals/cut_real.py` (reads `footage/Youtube/`). Old 4:3 film is shown whole, with the same film dark and out of focus where
its black bars were (`edges` in the plan). The station's own marks stay on the picture.

**The white ring.** The real ring was white, the 3D one is orange. `visuals/ring_white.py` recolours it; results in `visuals/ring/` (not in git), used
where the plan says `ring: true`. Done: river_up, river_reveal, river_hero, river_top, river_fall, river_gone,
rescue_pass1, pass2, pass3, away1, ropein, pullup, ringrest. Yellow (the life vest) is left alone.

**Links (not in git)**, from `remotion/public/episodes/06`: `flow`, `voice`, `clips` (to `visuals/clips`), `ring` (to `visuals/ring`), `d3` (to
`Decision Altitude/ep06_3d`), made with `mklink /J`. `photos/` holds copies from `footage/commons`.
`visuals/prep_media.py photos film` makes those copies and cuts the stock and State of the Union film. `photos/fbi_page.png` is page 134 of the NTSB
report (App. G); its last word is covered on screen until t11 says it.
Rainer Halama's photos (t02, t05, w01, n15) are CC BY-SA 3.0: credited on screen, and they must be credited in the description too.

**Choices that differ from `shots.md`:** s09 and s11 are drawings; a03 opens with Windsor on the skid (second use) before the older Don Usher; n19
shows the pass, not a quotation (we do not have the citation's exact words for it); no hand in n04 and n05; the Rewind is six half-second shots.
