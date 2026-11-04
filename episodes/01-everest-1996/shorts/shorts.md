# Shorts from: Everest 1996: the turnaround time (episode 01)

| # | Hook line (first frame text) | Source timestamp in long video (final cut, v6) | Length | Platforms | Post date |
| --- | --- | --- | --- | --- | --- |
| ① His own rule | THE 1 PM RULE ON EVEREST | 0:02.5 ("May tenth, 1996.", cut from the cold-open line) + 0:05.1 ("Rob Hall is standing…") + 0:17.7–0:46.8 (cold open, ending on "…four people on his team will be dead.") + 5:21.9 ("Hall had a rule…") + 15:58.5 ("What would you have done?") | 36.3 s | YT Shorts, FB/IG Reels, TikTok | Day 2 (Fri 6 Nov, 20:45 NPT / 10:00 ET) |
| ③ Left for dead | LEFT FOR DEAD ON EVEREST | 10:40.0–12:45.0 (DP2: porcelain, Hutchison, triage, Weathers stands) + 3 new lines (opener re-recorded with the date, 3 Nov) | 43.8 s | YT Shorts, FB/IG Reels, TikTok | Day 3 (Sat 7 Nov) |
| ② Two full bottles | 2 FULL OXYGEN TANKS ON EVEREST | 7:37.4–8:10.1 (radio call, "empty", Cotter) + 2 new lines (opener re-recorded with the date, 3 Nov) | 38.7 s | YT Shorts, FB/IG Reels, TikTok | Day 4 (Sun 8 Nov) |
| ④ Save him or die | HE WOULDN'T LEAVE HIS LEADER | 9:14.5–9:32.0 (Lopsang's letter) + 2:48.1 ("Remember his name.") + 4 new lines | 43.1 s | YT Shorts, FB/IG Reels, TikTok | Day 5 (Mon 9 Nov) |

Titles, pinned comments, FB/IG captions and the second-by-second scripts: `shorts_scripts.md` (generated from
`shorts_spec.json` by `build_shorts.py`). Upload files: `/data/gpfs/projects/punim0406/da_shorts/final/Ep01-Short-*.mp4`
(1080×1920, 30 fps, H.264 + AAC 320k, −14 LUFS, ≤ −1 dBTP).

Pipeline (all re-runnable): `build_shorts.py` → `timelines/` · `voice/make_shorts_voice.sh` + `voice/pick_takes.py`
(NEW lines) · `mix_shorts.py` (narration track + bed + master) · `join_check.py` (every piece re-transcribed) ·
`render_shorts.slurm` (Remotion picture + `mux_shorts.sh`).

Titles (all include "Everest 1996"): ① Everest 1996: His Own Rule Said Turn Back at 1 PM · ② Everest 1996: Two Full Oxygen
Tanks, Reported Empty · ③ Everest 1996: Left for Dead on the South Col · ④ Everest 1996: The Sherpa Who Wouldn't Leave Him.
Pinned comments start "▼ Full documentary ↗ [link]", then the binary question, and end with the subscribe line
"Next on Decision Altitude: Episode 2, Manaslu 2022 — the ski down from the top. Subscribe so you don't miss it."
(no schedule promise). Full texts in `shorts_scripts.md`. Previous renders: `da_shorts/v1/`, `v2/`, `v3/` (before the visual system v4 and the script revision of 2 Nov), `v4/`, `v5/` (before the 3 Nov final tweaks).
Final tweaks (3 Nov): every Short opens on the date; coloured text has no plate (heavy dark stroke + shadow; small white text keeps its chip);
each Short has a suspense motif from the episode SFX library that builds and cuts hard into exactly 1.0 s of digital silence before
the closing line and end card (② static + mask breathing, ③ drone + slowing heartbeat, ④ storm wind + deep drone).
Visual system v4: one sans family (Inter, no italic serif), every small text on a solid dark chip, captions in a dark box
(y 1300-1500), always-on top/bottom scrims, end card fully visible 2.8 s. Review stills: `remotion/scripts/review-shorts.mjs`
(normal / Shorts-UI preview / picture-only); contrast: `contrast_check.py` (WCAG 4.5 small, 3.0 large).

Rules: one decision per Short, danger visible in frame one, captions burned in, end on a question the full episode
answers (end card fully visible >= 2.8 s with "▼ FULL DOCUMENTARY BELOW"; no spoken or on-screen subscribe ask), loop back into the opening line. Keep
Facebook Reels over 10 s. Every Short uses AI clips and the AI narrator voice: tick YouTube's "altered or synthetic
content" box and Meta's AI label. Link each Short to the episode (YouTube "Related video").
