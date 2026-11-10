# Episode 02 edit: the timed cut in Remotion (edit v5, 8 Nov 2026: the publishable candidate; narration v5.5, 16:56 with end screen)

**Edit v5 is built by `build_edl_v5.py`** (forked from `build_edl_v4.py`, kept with v3 for history; all write the same
`edl.json`, so run only v5). Renders: `/data/gpfs/projects/punim0406/da_render/ep02_edit/v5/` —
`Ep02-Episode_v5_1080p_mix_v5.mp4` (candidate) and `Ep02-Episode_v5_540p_mix_v5.mp4`. The v4 MP4s stay in `v4/` until
the creator approves v5.

(v4 note:) **Edit v4 is built by `build_edl_v4.py`**. `build_edl.py` / `edl_review.json` are still the PRIVATE review cut: do not touch.
Renders: `/data/gpfs/projects/punim0406/da_render/ep02_edit/v4/` — `Ep02-Episode_v4_1080p_mix_v4.mp4` (the publishable
candidate, 1920×1080, sound mix v4) and `Ep02-Episode_v4_540p_mix_v4.mp4` (quick viewing). Check stills in `v4/stills/`.

## (v3 header, 7 Nov)

**Edit v3 is built by `build_edl_v3.py`, not `build_edl.py`.** On 7 Nov a PRIVATE review cut was being made in
`build_edl.py` (`--review` flag, `edl_review.json`, pinned to the v2 timeline) at the same time, so v3 was forked:
- `build_edl_v3.py` = `build_edl.py` of 7 Nov 16:40, minus the review block, plus everything in "Edit v3" below. It
  writes `edl.json`, `edl_table.md`, `chapters.txt` (the publishable cut). It reads `words_AP.json` plus
  `words_AP_v54.json` (Whisper words for the new/changed lines only; kept apart so the review cut's words are untouched).
- `build_edl.py` still builds the review cut (`python3 build_edl.py --review`). **Do not run it without `--review`**:
  it would overwrite `edl.json` with the v2 (04:57) cut.
- **Merging, once the review cut is done:** copy `build_edl_v3.py` over `build_edl.py`, then re-port the review
  block (the `if REVIEW:` swaps, `RV`/`LIC`/`rv_shot`/`swap`/`under_card`, and the review-tag pass before
  `OVERLAYS.sort`) from git or `build_edl.py` into it. Several rows the review block addresses changed in v3: `59b`
  is gone (the 8:14 RIDGE_PAIR), `64c` now spans k12a+k13, `71b` (the built map) and `93`/`95b`/`96`
  (77-of-407 dots, Yukta's later card, Morrison's photo) are gone, `87b` (q02) now sits in the fall as `68c`, and the
  review timeline pin must go (the review would then follow v5.4 too). Re-check every `by_row`/`swap` row.

The whole episode is one Remotion composition, **`Ep02-Episode`** (1920×1080, 30 fps), in
`remotion/src/Ep02Edit/`. It reads `edl.json` in this folder, which `build_edl.py` writes from the narration
timeline. Same system as episode 01 (`../../01-everest-1996/edit/README.md`): there is no NLE project; to change the
cut, change `build_edl.py`, rebuild, render. Nothing here is committed.

## Files

| File | What it is |
| --- | --- |
| `build_edl.py` | **The edit.** Every shot, overlay, signal drop, light leak, dip, chapter and mid-roll, each with a note. Times are anchored to narration line ids in `../voice/full/timeline_AP.csv` (`T("k15","e")`) and to words inside them (`W("c06","ten forty-two\|10 .42")`). No programme time is typed in (playbook §1). Prints an audit |
| `edl.json` | Read by `remotion/src/Ep02Edit/Episode02.tsx`: shots (contiguous), overlays, dips, signals, leaks, chapters, mid-rolls |
| `edl_table.md` | The same list as a table (start, length, shots.md row, source, note) + the audit (AI time, use counts, holds) |
| `chapters.txt` | YouTube chapters from the cut (first at 0:00, ≥ 10 s apart) |
| `word_timings.py` / `.slurm` → `words_AP.json` | Whisper (small.en) word times, stored **relative to each line**, so a re-rendered line elsewhere does not break them. Re-run only when a line's own audio changes; `build_edl.py` scales a changed line's words proportionally and reports it |

Code: `remotion/src/Ep02Edit/` (`Episode02.tsx` composition, `shots.tsx` shot views, `fx.tsx` signal drop / light
leaks / archive look / AI look / placeholders / rope line, `registry.ts`, `types.ts`); registered in
`remotion/src/Root.tsx` next to `Ep01-Episode`. Render scripts: `remotion/scripts/render-ep02-cut.mjs`, `.slurm`,
`concat-ep02.sh`.

## Rebuild and render

```
# v5 (8 Nov): build_edl_v5.py; sound: make_sfx_v5.py (page/rewind) -> cues.py -> compose_score.py -> mix.slurm --tag v5; render as below into v5/chunks, then sbatch scripts/finish-ep02-v5.sh
# RW_REWIND.mp4: ffmpeg, 5 inputs (FACE_EMPTY1 1.0+2.4 s, SPECK2 1.0+2.0, RIDGE_PAIR 3.0+2.4, RM_P02_HIGH.jpg zoom-out 0.6 s, FIXERS_NIGHT 1.0+2.4), each reverse + setpts/3.2, /3.33, /4, /2.4, concat, eq, rgbashift=rh=3:bh=-3, drawgrid h=4 black@0.16, noise 7
# v4 (8 Nov): python3 ../episodes/02-manaslu-2022/edit/build_edl_v4.py, then ../sound: cues.py -> compose_score.py -> mix.slurm --keep-cues --tag v4,
# then: sbatch --mem=120G --export=ALL,CRF=18,CONCURRENCY=6 --array=0-7 scripts/render-ep02-cut.slurm chunk ARRAY 8 /data/gpfs/projects/punim0406/da_render/ep02_edit/v4/chunks
#       sbatch --dependency=afterok:<array job> scripts/finish-ep02-v4.sh      (join + mix v4 -> 1080p + 540p, deletes chunks)
cd remotion
export PATH=/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin:$PATH
python3 ../scripts/terrain_manaslu.py persp                 # only if a terrain framing changes (4 plates, ~45 s)
bash ../episodes/02-manaslu-2022/edit/extract_real_media.sh  # new real clip sections / underlays (skips existing)
python3 ../episodes/02-manaslu-2022/edit/extract_crops.py    # new still crops / people photos (skips existing)
python3 ../episodes/02-manaslu-2022/edit/build_edl.py      # after any narration or edit change
npx eslint src/Ep02Edit && npx tsc --noEmit
check_project_usage                                         # stop if punim0406 files > 985k
# stills at programme seconds (login node, ~1.5 s each)
node scripts/render-ep02-cut.mjs stills /data/gpfs/projects/punim0406/da_render/ep02_edit/stills_check 5 628 1058
# a section with sound, 1080p
sbatch scripts/render-ep02-cut.slurm range 617 650 /data/gpfs/projects/punim0406/da_render/ep02_edit/x.mp4
# the whole cut: 8 chunks at 1080p, then join + audio, downsized to 540p (the join deletes the chunks after the frame check)
sbatch --mem=120G --export=ALL,CRF=23,CONCURRENCY=6 --array=0-7 scripts/render-ep02-cut.slurm chunk ARRAY 8 /data/gpfs/projects/punim0406/da_render/ep02_edit/chunks
SCALE_OUT=960 AUDIO=/data/gpfs/projects/punim0406/da_render/ep02_sound/mix/ep02_mix_v1.wav OUT=/data/gpfs/projects/punim0406/da_render/ep02_edit/Ep02-Episode_preview_540p_mix_v1.mp4 bash scripts/concat-ep02.sh
```

**Renders of this pass (6 Nov 2026, narration timeline of 04:57, sound mix v1):**
`/data/gpfs/projects/punim0406/da_render/ep02_edit/` — `Ep02-Episode_preview_540p_mix_v1.mp4` (whole cut, 18:05.6,
960×540, with `ep02_sound/mix/ep02_mix_v1.wav`), `hero1_coldopen_signal_drop_1080p.mp4` (0:00–0:40),
`hero2_summit_morning_to_speck_1080p.mp4` (7:47.5–9:45), `hero3_split_map_1080p.mp4` (10:17–10:52); heroes carry
the same mix. Chunks render at 1080p and `SCALE_OUT=960` downsizes in the join: Remotion's `scale: 0.5` and
concurrency 16 both crashed Chrome on some chunks; use `--mem=120G` and `CONCURRENCY=6` if a chunk logs
"browser crashed".

Renders go only to `/data/gpfs/projects/punim0406/da_render/ep02_edit/` as single MP4s (no frame dumps).
Audio: `audioSrc` defaults to the narration (`public/episodes/02/voice/ep02_narration_AP.mp3`, her WEF voice in its
slots). When the sound team's mix exists, pass `AUDIO=episodes/02/<path to the mix wav>` (render) and
`AUDIO=public/episodes/02/<…>` (concat), or change the default in `Root.tsx`.

**Assets wired into `remotion/public/episodes/02/` (symlinks, nothing large in punim0401):** `voice` → `../voice/full`;
`flow` → `../flow` (AI clips appear when `AI_CLIP_<ID>.mp4` lands); `wef_clips` → punim0406 `da_media/ep02/wef_clips`
(the talk cut into 8 H.264 clips with handles: c00, s08, k08, o09a, o09b + three silent B-roll bits intro/wide/close);
`stills` → punim0406 `da_media/ep02/stills_2880` (the Commons stills resized to ≤ 2880 px). Real media and creator
footage are picked up automatically from `public/episodes/02/media/<key>.(mp4|jpg)` or `footage/<key>.(mp4|jpg)` — the
key is the placeholder's tag (e.g. `RM_HELI`, `F3`); stills get a default slow push, video plays from 0.


## Change log

### Final master, 10 Nov 2026 (same filenames as v5)

- Title card: "Audio also in Hindi (हिंदी)" under the subtitle (episode 01's ChapterCard `note`; new optional `noteAt`, 1.2 s
  here because the card is only 4.1 s long; episode 01 keeps its 2.6 s default).
- 2:48 fix: the caption "Where most climbers stopped, 2016" had been sitting on P11 (Hendrikz's 2019 photo from Samdo).
  The 2016 360° summit video (V04, 2x14x8000, CC BY) is back under it (reel 41–49 s, fore-summit pinnacle and cloud sea,
  cropped clear of the camera operator). P11 is no longer used.
- Only chunks 0 and 1 (0:00–4:14) were re-rendered; joined losslessly with the old master's video from frame 7624 (a chunk
  boundary keyframe), frame count and timestamps verified, mix v5 re-muxed, 540p re-cut. No sound change.
- v4 deleted (renders, `ep02_mix_v4.*`, `stems/ep02_*_v4.flac`): only `remotion/scripts/finish-ep02-v4.sh` and
  `sound/measure_v4.json` still name them (an old script and a measurement record; nothing live).

### Edit v5, 8 Nov 2026: narration v5.5, the Lens notebook, the Rewind, a larger helicopter

Programme **16:56.3** (1016.33 s: narration 16:31.8 + 4.5 s hold + 20 s end screen; the narration master is 993.3 s).
156 shots, 37 overlays. **Audit: 0 problems.** One full render (8 chunks) with sound mix v5.

1. **Re-timed to `timeline_AP.csv` v5.5.** Cut lines and what happened on screen: l08 "Most days…" (the Rojas queue
   moves to l09 "But it tells you about people."); l12/l13 "None of this tells us… / It tells us what pulls…" (the WEF
   close-up is gone; the Kathmandu-dawn stand-in now starts on u01, the subscribe line); n01 "Part of the answer…"
   (Lens 2 opens 0.5 s after the ad black); n09 "Their risk…" (nothing hung on it). New closing line e01 "Next on
   Decision Altitude: another decision that decided everything." over a drone shot of Lobuche (Pexels X06, captioned);
   the subscribe tag uses the channel line; **the end screen is the neutral channel layout** ("Watch next" /
   "Recommended for you", no teaser).
2. **The fixers' names** (one 4.09 s line, t05a): all four build together as the line starts (0.15 s apart) and hold.
3. **THE LENS, a recurring brand device (both lenses):** it opens on the "THE LENS" title card as the paper layer slides
   in from the right over the story (ease-out, a slight tilt settling, a soft edge shadow; page-turn sound PG01/PG03)
   and closes on a paper card (Lens 1: the seven signs, built, on "It does not tell you about the snow."; Lens 2: the
   experience chart, built, on "So the line of too much keeps moving.") that slides away to the left (the page sound
   reversed, PG02/PG04), revealing the story (Camp 1 at 6:31; Samdo at 13:37). Code: `enter: "page"` / `exitPage` on a
   shot (`PageMove` in `Episode02.tsx`).
4. **THE REWIND, the channel's new signature (15:10, 3.5 s, on "So forget how you know this morning ends."):** the key
   shots run backwards at 2.4–4×: the empty face → the speck plate (no dot) → the two skiers on the ridge → near the
   top (P02) → the fixers' night crest; faint scan lines, a 3 px chroma split and grain; a synthesised tape/radio
   wind-back (RW01) with a soft clunk on the landing. Hard cut in and out. It lands on **SNOW_TENTS** (Camp 3, "Put
   yourself at Camp Three on the twenty-sixth"), then **ANCHOR_BOOTS** (boots, crampon, anchor; "Your skis are strapped
   to your pack"), then the **TURNBACK B take** ("You can walk away. Or you can go back up."). The rewind file is
   `media_edit/RW_REWIND.mp4` (ffmpeg command in "Rebuild and render"). Its AI content (3.0 s) is the second use of
   FACE_EMPTY1, SPECK2, RIDGE_PAIR and FIXERS_NIGHT. To stay within ≤ 2 uses, ANCHOR_BOOTS left "They fix new ropes"
   (now real fixers footage, V01) and the Furtenbach deep-snow photo is out.
5. **The helicopter (Pasang Rinzee):** re-cut larger (the picture scaled to 1500 px high inside the 16:9, top/bottom
   cropped to the action, ~25 % more of the frame), lifted a touch (brightness +0.05, contrast 1.08), the blurred fill
   subtler, and played without the edit's darker grade. Same seconds (reel 26–42 s).
6. **Sound (mix v5):** cues, score and mix re-run on v5.5; new cues PG01–PG04 (page in / reversed out) and RW01 (rewind);
   the speck silence G02 kept on the picture; see `../sound/README.md`.

**AI (v5):** 14 files, 18 placements, **108.6 s** + 3.0 s inside the Rewind = **~1:52**. Each clip ≤ 2 uses (counting
the Rewind): ANCHOR_BOOTS 8:52, 15:30 · FACE_EMPTY1 10:10 + Rewind · FIXERS_NIGHT 3:19 + Rewind · GOGGLE_RIDGE 0:24,
8:23 · LINE_C3C4 5:38 · RIDGE_DUSK 16:27 · RIDGE_PAIR 9:06 + Rewind · SKI_BINDING 0:31, 9:14 · SKI_TIP_DROP 8:59 ·
SLOPE_RELEASE 2:19 · SNOW_TENTS 3:33, 15:13 · SPECK2 9:29 + Rewind (plate only) · TURNBACK_FOG2 0:13 · TURNBACK_FOG 15:33.

**Chapters (v5):** 0:00 She said no · 0:59 Hilaree Nelson · 2:10 The true summit · 3:36 Too dangerous · 5:46 Why go
back? · 6:50 26 September · 8:07 Two ways down · 10:25 The same hour · 11:13 Anup Rai · 12:46 Why ski that? · 13:37 The
search · 14:03 What changed · 14:53 What would you have done? · 15:54 Remembering. **Mid-rolls: 5:36.9 (336.87 s),
12:46.5 (766.47 s).** End screen from 16:36.3.

### Pre-publish checklist v5 (permission-pending items; supersedes the v4 table below)

Rule as in v4 (ask before publishing; if refused: Studio → Editor → Blur at once, then swap in the fallback).
Pending video on screen: **25.3 s** (Serraz 3.3, Ngima 6.8, Saila 5.5, Tarso 2.5, Pasang Rinzee camp 7.1).

| # | At (v5) | Item | Owner · route | Status | Fallback if refused |
| --- | --- | --- | --- | --- | --- |
| 1 | 4:33 | J1 photo | Jim Morrison · IG DM @jimwmorrison | [ ] | Pexels X03 skiers |
| 2 | 7:33 | J3 photo | Jim Morrison · as above | [ ] | P03 climber on the fixed rope, 2011 |
| 3 | 1:12; 1:56, 15:58 | B02; B01 | Jim Morrison · as above | [ ] | Lhotse still / P06 |
| 4 | 11:22 | B03 | Montanari & Lanfri; Satori Adventures | [ ] | ep01 Everest still |
| 5 | 11:13, 16:05 | Anup Rai photo (Abiral Rai) | Abiral Rai / family via Satori | [ ] | card on ink; memorial over P12 |
| 6 | 14:07, 16:07 | B04 | family via Seven Summit Treks / Arnold Coster | [ ] | card on ink; memorial over P12 |
| 7 | 14:27 | B05 | Elite Exped, Kathmandu | [ ] | P14 Laprak continues |
| 8 | 0:53 | Furtenbach Camp 3, 20 Sep (photo) | Furtenbach Adventures | [ ] | V05 Camp 2, 2023 |
| 9 | 4:59 | Serraz glacier collapse (video 3.3 s) | Bruno Serraz · YouTube/IG | [ ] | V10 Chhewang |
| 10 | 6:25 | Rojas queue (photo) | Warner Rojas · IG | [ ] | V13 Camp 2, Everest 2012 |
| 11 | 6:54 | Ngima rope (video 6.8 s) | Ngima Sherpa · YouTube/IG | [ ] | AI ROPE_BURIED (unused, 0 uses) |
| 12 | 7:38 | Saila final crest (video 5.5 s) | Saila Mingma Sherpa · YouTube/IG | [ ] | still hellmuth |
| 13 | 10:47 | Tarso dig (video 2.5 s; UOL re-edit: ask for the original) | Gabriel Tarso · IG | [ ] | V06 base camp |
| 14 | 10:49 | Purnima Shrestha base camp, 26 Sep (photo) | Purnima Shrestha · in person/IG | [ ] | V06 base camp 2023 |
| 15 | 11:35, 11:42, 13:51 | Pasang Rinzee helicopter reel (video) | Pasang Rinzee Sherpa · IG @pasang_rinzee | **GRANTED** (`visuals/permissions evidence/T2-5.png`) | — |
| 15a | 4:06 | Pasang Rinzee base camp below the seracs (photo) | as above | [x] asked, pending | still basecamp (Udhabkc) |
| 15b | 4:55 | Pasang Rinzee base camp, Milky Way (photo) | as above | [x] asked, pending | P13 continues |
| 15c | 6:31 | Pasang Rinzee Camp 1 (photo) | as above | [x] asked, pending | still camp2 (19 Sep 2022) |
| 15d | 11:06 | Pasang Rinzee buried high camp, Sept 2022 (video 7.1 s) | as above | [x] asked, pending | ISS010 continues |
| 17 | 15:25 | World Sherpas fixed ropes (photo) | World Sherpas / Furtemba Sherpa | [ ] | V01 fixed ropes, 2016 |

Out in v5: Furtenbach deep snow (#16 in v4; the Rewind and SNOW_TENTS replace it).


### Edit v4, 8 Nov 2026: the creator's 16 AI clips, real 2022 media where it wins, no placeholders (publishable candidate)

Programme **17:20.0** (1040.01 s; same narration v5.4 timeline, so chapters and mid-rolls are unchanged). 155 shots,
37 overlays, 13 hard cuts (all motivated), 138 of 152 joins dissolve. **Audit: 0 problems** (holds, stills ≤ 2 uses and
≥ 90 s apart, clips ≤ 2 uses, no unmotivated shot < 2.5 s, no hard cut between video clips without a reason, no black
> 2 s, no placeholder left, permission-pending video ≤ 25 s). v3 was never rendered (its chunk render stopped at 7 of 8
chunks on 7 Nov; those stale chunks were deleted); v4 is the first full render after v2.

**1. The AI clips (creator, 7 Nov evening; frames checked: anonymous, no faces/bodies/logos).** Every file decodes fully
(1920×1080, 24 fps, 7.85–7.93 s). Takes chosen:
- **SPECK vs SPECK2: neither contains a visible speck.** SPECK has a camera on a tripod in the foreground (rejected).
  **SPECK2 is the plate** (a vast pyramid face, graded "fall"), and the Remotion dot (9 px, near-black, 1.8 s from
  0.6 s, then gone) slides down its lit snow face (checked at full resolution: visible, tiny). Total silence unchanged.
- **TURNBACK_FOG2** (two climbers come up the rope, stop and turn back down) opens the film at 0.75×: the stop lands
  on "She stopped", the turn under "too dangerous". **TURNBACK_FOG** (two climbers hesitating on the rope in fog,
  helmet-cam) is the B take at the close ("You can walk away. Or you can go back up.").
- **SUMMIT_CREST was not generated:** "she stood on the true summit" (0:24) is GOGGLE_RIDGE (the summit reflected in
  frosted goggles); "they reach the true summit" (7:54) is real 2022 footage (Saila Mingma, pending).
- **SNOW_TENTS** has a baked-in film border with garbled numbers ("7.000 37"): zoomed 1.1× in the edit (new `zoom`
  field on AI shots in `remotion/src/Ep02Edit`). **SLOPE_RELEASE** (a serac collapses onto a glacier) sits under
  "Avalanches: nearly half of all deaths on Manaslu" (generic, not the event). **ROPE_BURIED is not used** (Ngima
  Sherpa's real 2022 rope-in-deep-snow footage wins). **FACE_EMPTY1** is the empty face after "does not survive the
  fall" (graded "fall", 0.85×), replacing the P06 photo there.
- Sound-synced actions (`hits` in `edl.json`, read by `../sound/cues.py`): the binding lever at 0:34.8 and 9:35.4,
  the hammer on the picket 7:27.5/7:27.9 and the gate 7:29.3, the crampon 9:08.7, the pair's harness gate 9:28.1,
  the serac break 2:21.1.

**AI usage (guide ~15 clips / ~2:00, each ≤ 2 uses):**

| Clip (file) | Uses | Seconds | At | Beat |
| --- | --- | --- | --- | --- |
| TURNBACK_FOG2 | 1 | 7.8 | 0:13 | cold open, she turns back |
| GOGGLE_RIDGE | 2 | 11.7 | 0:24, 8:38 | "stood on the true summit"; "the whole point" |
| SKI_BINDING | 2 | 12.8 | 0:31, 9:30 | "clicked into her skis"; "from climbing to skiing" |
| SLOPE_RELEASE | 1 | 5.0 | 2:19 | avalanche share card |
| FIXERS_NIGHT | 1 | 8.3 | 3:19 | 15 Sep, 8:28 pm |
| SNOW_TENTS | 1 | 5.1 | 3:33 | "the snow did not stop" |
| LINE_C3C4 | 1 | 4.0 | 5:38 | "Almost everyone." |
| ANCHOR_BOOTS | 2 | 10.6 | 7:27, 9:08 | "They fix new ropes"; "right at her boots" |
| SKI_TIP_DROP | 1 | 7.0 | 9:15 | "a lifeline for two metal edges" |
| RIDGE_PAIR | 1 | 8.1 | 9:22 | "Below her skis, the ridge drops away" |
| SPECK2 (plate + dot) | 1 | 3.5 | 9:44 | the speck, silence |
| FACE_EMPTY1 | 1 | 7.1 | 10:25 | "does not survive the fall" |
| TURNBACK_FOG (B) | 1 | 5.8 | 15:56 | "You can walk away" |
| RIDGE_DUSK | 1 | 9.1 | 16:50 | her last words |
| **Total** | **17** | **105.8 s (1:46)** | 14 files | |

Every AI shot carries "Reconstruction" (unchanged from ep01; SLOPE_RELEASE under the avalanche card is generic: the
creator may prefer no tag there). The fall sequence (9:15–10:32) is SKI_TIP_DROP → RIDGE_PAIR → SKI_BINDING →
"I skied first…" over P02 → the speck → P25 → P10 → near-black → P05 → X07 → V01 → FACE_EMPTY → P26.

**2. Real media that now beats the AI or a weaker real item.**
- Controlled people set (**8 of max 8**, all B&W, logged in `../visuals/people_media.md`): B01 (setup + memorial),
  B02, B03 (no name card), B04 (card + memorial), B05, **J1** (4:34 "Skiing down the lower slopes…", Jim Morrison),
  **J3** (7:50 "Nelson and Morrison keep climbing", Jim Morrison; The North Face logo blurred), **Anup Rai's own
  photo** (Abiral Rai via ExplorersWeb, captioned as him: beside his card at 11:28 and **under his name in the
  memorial**, so all three names now sit over their own photos). The small news copies are upscaled (Lanczos) and
  contained over a blurred copy.
- Permission-requested items (CLAUDE.md, 8 Nov): Furtenbach Camp 3 20 Sep (0:51), Serraz glacier collapse 23 Sep
  (4:59, video 3.3 s), Rojas queue (6:25), Ngima rope (7:05, video 6.8 s), Saila final crest (7:54, video 5.5 s),
  Tarso dig seen wide (11:02, video 2.5 s at 0.8×), Purnima Shrestha base camp 26 Sep (11:05), Furtenbach deep snow
  26 Sep (15:33), World Sherpas fixed ropes (15:48), and Pasang Rinzee Sherpa's pending items: base camp below the
  seracs (4:06, under her "too dangerous" punchlines), base camp under the Milky Way (4:55 "she was alive"), Camp 1
  (6:36 "the signs of people were everywhere"), the buried high camp, Sept 2022 (11:21 "five to six feet of snow",
  video 7.1 s). **Pending video on screen: 25.3 s** (the ~25 s budget; trim Ngima first if it must drop).
- **Pasang Rinzee Sherpa's helicopter reel (PERMITTED, `../visuals/permissions evidence/T2-5.png`):** an Instagram
  screen recording, cropped to the picture only (no status bar, buttons, likes, caption or comment bar), on a
  blurred, darkened fill of itself, native size, light grain and a slight sharpen, "ice" grade. Only reel seconds
  26.0–42.0 are used (0–12 s show rescuers crouched over a bundle by the door: left out even though the creator saw
  no injured person). 11:50 "Helicopters are close… the weather will not clear" (rescuers in red in the rotor wash,
  26–33 s), 11:57 "One helicopter tries to land… It cannot." (it lifts away into the whiteout, 33–37.5 s), 14:15 the
  search flight (above the cloud, 37.5–42 s; captioned "rescue flight", not claimed as that flight). Caption
  "Manaslu, Sept 2022 · rescue flight" (no "victims"). The helicopter sound (FL18) is 5 dB closer under it. The
  Heli Everest photo and V11 are out. Not used: his 7 Feb 2022 winter story (230151).
- Permitted (unchanged): Sandip's 26 Sep release (10:51), Mount Everest 8848.86M slope + cylinder (10:57, 11:00).
- **Stand-ins (no "to come" tag):** the creator-footage slots F1, F2, F3, F5, F6, F7, F9 and the real-media gaps
  RM_SNOW_LAYERS, RM_DEEP_SNOW, RM_SKIS_PACK play their free underlays as captioned real shots (P19 porters, P21
  Kathmandu, P24 Swayambhunath, V01/V09 Manaslu 2016, X10 Kathmandu, V08 road west of Kathmandu, X02). The end-screen
  teaser plays V08 without the F9 tag. Swap in the creator's own footage when filmed (same keys, `footage/<key>.mp4`).
- Dropped in v4: the Udhabkc base-camp still, camp2 use 2, V11 and X07 (helicopter lines), ISS010 at 2:19, P03, V05 Camp 2 at 0:51, V10, X03, V06 at 11:07, V01 fixed-ropes, P06 in the fall,
  V19, ROPE_BURIED, SNOW_TENTS use 2, the Tarso POV (not needed).

**3. Pacing** (pictures per minute; ep01 ~7.5): cold open 10.8, promise 10.7, setup 8.8, true summit 9.7, DP1 8.7, 26 Sep
9.1, same hour 10.1, what changed 9.7, close 9.8; slower on purpose: DP2 7.0, the fall 8.9 (median 8.2 s), Anup Rai
7.0 (median 7.3 s), lens breaks ~6.2. Full table in `edl_table.md`.

**Title card:** "DECISION ALTITUDE / PRESENTS / Manaslu 2022" as on episode 01 (ChapterCard `presents`, amber rule);
"Audio also in Hindi (हिंदी)" stays off until the Hindi track is uploaded. Render: all 8 chunks once with the
Pasang Rinzee media; after the title change only **chunk 0** (0:00–2:10) was re-rendered (the EDL diff showed only the
title shot changed; overlays, hits and timing identical, so the sound was not re-run), then one join.

**4. Chapters and mid-rolls: unchanged** (`chapters.txt`): mid-roll 1 at **5:36.9** (336.87 s), mid-roll 2 at
**13:01.7** (781.74 s). End screen from 17:00.0.

**5. Sound:** mix v4 (`../sound/README.md`): cue sheet re-synced to the picture hits above, score re-rendered, mixed
to −14 LUFS / ≤ −1 dBTP, M&E stems rebuilt.

**Code changes:** `build_edl_v4.py` (takes, `sync`/`hits`, `zoom`/`grade` on AI shots, stand-ins, AI table and
pending-seconds audit); `remotion/src/Ep02Edit/{types.ts,shots.tsx}` (AI shot zoom + grade, end-screen
`teaserStandin`); `remotion/scripts/finish-ep02-v4.sh` (join + mix + 540p, deletes chunks after a verified join);
`../sound/cues.py` (`hit()` reads `edl.json` hits). Lint and `tsc` clean.

### Pre-publish checklist (v4 times; superseded by the v5 checklist above)

Rule (CLAUDE.md, 8 Nov): an item may stay only if its owner has been ASKED before publishing. If an owner says no:
**YouTube Studio → Editor → Blur (custom blur over the whole frame for that time range) at once**, then replace it with
the fallback in the next upload and in any Shorts. Times are programme times in v4.

| # | At | Slot (line) | In the cut now | Owner | Contact route | Request sent? (creator ticks) | Fallback if refused |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 4:34 | "Skiing down the lower slopes…" | J1 photo (B&W) | Jim Morrison | Instagram DM @jimwmorrison (Template C, permission_kit.md) | [ ] | Pexels X03 skiers (RM_SKI_LOWER) |
| 2 | 7:50 | "Nelson and Morrison keep climbing" | J3 photo (B&W, logo blurred) | Jim Morrison | as above | [ ] | P03 climber on the fixed rope, 2011 (RM_P03) |
| 3 | 1:12; 1:56, 16:21 | setup; memorial | B02, B01 | Jim Morrison | as above | [ ] | Lhotse still / P06 |
| 4 | 11:37 | "stood on top of Everest" | B03 | Montanari & Lanfri; Satori Adventures | Facebook / Satori office, Kathmandu | [ ] | ep01 Everest still |
| 5 | 11:28, 16:28 | Anup Rai card; memorial | his photo (Abiral Rai, via ExplorersWeb) | Abiral Rai (family via Satori) | ExplorersWeb credit → Facebook; Satori Adventures | [ ] | card on ink; memorial over P12 Samagaon (v3) |
| 6 | 14:30, 16:31 | Dawa Chhiring card; memorial | B04 | his family | Seven Summit Treks / Arnold Coster | [ ] | card on ink; memorial over P12 |
| 7 | 14:50 | Yukta Gurung, Broad Peak | B05 | Elite Exped | Kathmandu office | [ ] | P14 Laprak continues |
| 8 | 0:51 | "you will stand where she stood at Camp 3" | Furtenbach Camp 3, 20 Sep 2022 (photo) | Furtenbach Adventures | office@furtenbachadventures.com / Instagram | [ ] | V05 Camp 2, 2023 (RM_CAMP3) |
| 9 | 4:59 | "you don't stop looking up" | Serraz glacier collapse, 23 Sep (video 3.3 s) | Bruno Serraz | YouTube GCHuM0TOcD8 comment / Instagram | [ ] | V10 Chhewang (RM_LOOKUP) |
| 10 | 6:25 | "busy slopes can be a little safer" | Rojas queue between seracs (photo) | Warner Rojas | Instagram | [ ] | V13 Camp 2, Everest 2012 (stand-in) |
| 11 | 7:05 | "The rope-fixing team is climbing…" | Ngima Sherpa, rope in deep snow (video 6.8 s) | Ngima Sherpa | YouTube x02E4021rFw / Instagram | [ ] | AI ROPE_BURIED |
| 12 | 7:54 | "they reach the true summit" | Saila Mingma, final crest (video 5.5 s; not them: captioned) | Saila Mingma Sherpa | YouTube v37WHskH1fQ / Instagram | [ ] | still hellmuth (corniced summit ridge) or AI GOGGLE_RIDGE later section |
| 13 | 11:02 | "…start digging" | Gabriel Tarso, dig seen wide (video 2.5 s; UOL re-edit inner picture: ask Gabriel for his original, UOL may hold Content ID) | Gabriel Tarso | Instagram @gabrieltarso | [ ] | V06 base camp (RM_BC2022) |
| 14 | 11:05 | "One of them digs out… At base camp…" | Purnima Shrestha, base camp 26 Sep (photo) | Purnima Shrestha | in person, Kathmandu / Instagram | [ ] | V06 base camp 2023 (RM_BC2022) |
| 15 | 11:50, 11:57, 14:15 | helicopters; the search flight | Pasang Rinzee Sherpa's helicopter reel (video, 16 s) | Pasang Rinzee Sherpa | IG @pasang_rinzee | **GRANTED** (proof `visuals/permissions evidence/T2-5.png`) | — |
| 15a | 4:06 | "safe at base camp" (her punchlines) | Pasang Rinzee: base camp below the seracs (photo) | Pasang Rinzee Sherpa | IG @pasang_rinzee | [x] asked, pending | still basecamp (Udhabkc) |
| 15b | 4:55 | "She had listened to the mountain, and she was alive." | Pasang Rinzee: base camp under the Milky Way (photo) | Pasang Rinzee Sherpa | as above | [x] asked, pending | P13 gateway chorten continues |
| 15c | 6:36 | "the signs of people were everywhere" | Pasang Rinzee: Camp 1 (photo) | Pasang Rinzee Sherpa | as above | [x] asked, pending | still camp2 use 2 (19 Sep 2022) |
| 15d | 11:21 | "five to six feet of snow" | Pasang Rinzee: buried high camp, Sept 2022 (video 7.1 s) | Pasang Rinzee Sherpa | as above | [x] asked, pending | ISS010 continues |
| 16 | 15:33 | "Put yourself at Camp 3 on the 26th" | Furtenbach deep snow, 26 Sep (photo) | Furtenbach Adventures | as #8 | [ ] | AI SNOW_TENTS (use 2) |
| 17 | 15:48 | "Fresh ropes are fixed to the top" | World Sherpas, climbers on fixed ropes (photo) | World Sherpas / Furtemba Sherpa | Instagram / office | [ ] | V01 fixed ropes, 2016 (RM_FIXED_ROPES) |

Not used: Heli Everest / Tashi Sherpa helicopter photo (Pasang Rinzee's permitted reel replaces it); his winter story
of 7 Feb 2022. Also not used, could replace a slot if permission arrives (they would push the people set over 8 or the video budget
over 25 s, or are company video): Maciel selfie with Jim and Hilaree (d14), Kristin Harila on the true summit (d03),
Capt. Paudel's cockpit portrait (q08, under his name card), Mingma Tenzi Sherpa ("They found her"), Alpine Ascents
puja photo, Saila's true-summit flag clip (a legible Marmot logo), Adriana Brownlee's base camp (a legible
"14 Peaks Expedition" banner), Gelbu's Camp 3 helicopter, Tarso's POV, Maarten Storm's base camp video (company).
Saila's other clips, Imagine Nepal and TNF material stay out (company / Content ID owners).


### Edit v3, 7 Nov 2026: re-timed to narration v5.4 (16:57); pacing, transitions, the fall, the memorial

Programme **17:20.0** (1040.01 s; narration ends 16:56.9, end screen 20 s). 152 shots, 37 overlays. Audit: 0
problems. AI on screen 1:53 (13 clips, 18 placements). Renders: see "Renders of edit v3" below. Sound: mix v3
(`../sound/README.md`).

**1. Re-time.** Every anchor follows `timeline_AP.csv` (v5.4). Lines up to k12 did not move. Removed lines and what
replaced them on screen:
| v5.3 line | v3 |
| --- | --- |
| h04 avalanche times | the hero split map shows the tag "~11:30 (also reported 8 am / afternoon)" on "another slope breaks"; the map's second ("built") appearance is gone |
| a15 "That is a newspaper's report…" | the Everest Chronicle card's note: "newspaper report, not an official finding" |
| n04 "Experience helped…" | the Lens 2 chart's left panel builds at the end of n03 |
| q01, q05–q07 | the search starts at q03a (Samdo photo); the three first reports build one at a time (0.8 s apart) on "And the first reports did not agree." |
| w02 (77 of 407) | the dots chart is gone |
| w05–w08 (Morrison project, 2024 leg, quote) | Laprak (P14) on N3 "…kept climbing."; Yukta's photo (B05) holds through "He was thirty-seven."; Morrison's P01 photo and lower third are gone |
| w11 + old w12 | N4: the 2026 card shows "Dhruba Jyoti Guha", "Fursemba Sherpa" (not spoken) on "two climbers died"; "Season closed · 493 permit holders sent home" is a tag over base camp (V06) |

**2. Pacing** (creator: a bit faster than ep01 where it fits; slower for DP1, the fall, Anup Rai, the close).
Pictures per minute (ep01 ran ~7.5/min, median shot 7.1 s): setup 8.8, true summit 9.7, 26 Sep 9.1, same hour 7.6
(the 13 s hero map), what changed 9.7, search 13.9; DP1 8.7, DP2 7.0, the fall 8.9 (median 8.2 s), Anup Rai 7.0
(median 7.3 s), lens breaks ~6.2, close 9.8. Full table in `edl_table.md` ("Pacing"). Long holds kept on purpose:
the failures strip (16.8 s, a build every ~3 s), the 20–22 Sep timeline (20.9 s), Lens 1 signs (24.5 s), Kantipur
(16.7 s, the radio beat), the hero map (13 s). New pictures: her alone on the 2018 Davos panel (V20, B&W) on "the
other half is failure"; seracs (V01) on "But the mountain was not finished"; base camp (V06) on the 2026 closure;
Dawa Chhiring's card now lands on "another avalanche". Removed: the 0.8 s base-camp flash at 0:39.

**3. Transitions.** Dissolves by default (0.6 s between pictures, 0.5 s to/from a graphic, 0.9 s in the fall, 1.0–1.6 s
in the memorial; never more than 35 % of either shot; an AI clip's dissolve is shortened or the clip slowed ≤ 6 % so
it stays inside 8 s). **13 hard cuts, each marked `hard()` with its reason:** signal drop, "So what changed in four
days?", title sting, "And she goes back up.", the two mid-roll blacks and the two restarts, the 26 Sep date card
(music out), the speck (into silence), the split-map sting (with its dip), "Anup Rai dies on the mountain."
(near-black), the question. 137 of 151 joins dissolve.
- Old **8:14 cluster** (a 3 s AI shot between the summit photo and the "But how?" diagram): the RIDGE_PAIR use is gone;
  the ridge diagram now starts on "She has the prize of the season under her boots" (her pin on top) and runs into
  "But how?" (8.0 s); RIDGE_PAIR moved to the fall sequence.
- Old **13:31 hard cut** from the moving face into the 2019 quote card: the card now dissolves in (0.9 s) on
  "allowed me", the quote typing on "harder objectives".
- **New audit lines** (`build_edl_v3.py`): any shot < 2.5 s that is not black or marked `hard()`, and any hard cut
  between two video clips (AI, WEF, real video or a placeholder with a video underlay) without a reason. Both: 0.

**4. The fall (v5.4), 9:15–10:41.** k12 ski tip over the drop → **N1 "Below her skis…" + "Morrison later wrote down…": the
two faceless skiers on the knife-edge (RIDGE_PAIR, one placement, 8.2 s; V14 cloud-sea underlay until the AI clip
exists)** → binding (0.5× on "from climbing to skiing") → "Hilaree followed…" typed over Manaslu's shadow (P02) →
**the speck, hard cut, total silence 3 s** (P11 plate, "Reconstruction", dot ≤ 1.8 s) → P25 drained ("triggered a small
avalanche") → P10 "swept off her feet" typed → 1.2 s near-black → P05 tilting into cloud ("over five thousand feet")
→ **moved q02 "I did everything I could…": peaks in drifting fog (X07)** → **N2 "About fifteen minutes later…": base
camp under a clouded glacier (V01, captioned 2016)** → [LOW] "does not survive the fall": the empty face (P06),
holding through HOLD 2 (**no black**) → 1.2 s dissolve to Manaslu from Timang at last light, drained to grey (new
P26) with "Morrison's account" → dip into the split map. Text in the whole passage: two of Morrison's phrases
and one tag.

**5. Memorial (v5.4).** "Before we leave Manaslu…": P06 in B&W → "Three people lost their lives…": B01 (Hilaree,
mani wall), her name as a large lower third on "Hilaree Nelson." → **Anup Rai over Samagaon below Manaslu (P12, new;
B03 not used: which man he is in it is still [VERIFY] in people_media.md)** → Dawa Chhiring Sherpa over his own photo
(B04, contained) → the three names together over the range (`Ep02-Memorial`, ≥ 3 s) with "The rope fixers. Her Sherpa
team. The pilots." on "Nepali workers" → her face (WEF, B&W) → **1.6 s dissolve on the hidden WEF join to the ridge
at dusk** (RIDGE_DUSK placeholder on P25) under her last line → end screen. No black screen (only the end-screen fade).
B01 and B04 are now used twice each (≥ 90 s apart; people_media.md said one use each: creator to confirm).

**6. Chapters and mid-rolls** (`chapters.txt`): 0:00 She said no · 0:59 Hilaree Nelson · 2:10 The true summit ·
3:36 Too dangerous · 5:46 Why go back? · 7:01 26 September · 8:22 Two ways down · 10:40 The same hour · 11:28 Anup Rai ·
13:03 Why ski that? · 14:00 The search · 14:27 What changed · 15:16 What would you have done? · 16:17 Remembering.
**Mid-roll 1: 5:36.9** (336.87 s, after "who else is on it with her?"; "Almost everyone." answers). **Mid-roll 2:
13:01.7** (781.74 s, after "Why would an expert ski a slope like that at all?"; Lens 2 answers). Neither follows a
death directly (Anup Rai's death is at 12:20, 41 s and two lines of reflection earlier); none between the summit and
the split map.

**New media (v3):** `extract_real_media.sh` (RM_V20: V20 638.5–645.5 s; RM_V01_BCCLOUD: V01 287.0–291.2 s) and
`extract_crops.py` (RM_P12: Samagaon village, P12; RM_TIMANG: "Manaslu - Thulagi Chuli - Ngadi Chuli" from Timang,
Gregw66 / Rupert Pupkin, CC BY-SA 2.0, 947 px: soft at 1080p, hidden by the fall grade; listed as P26 in
`../visuals/real_media.md`). Reused sections: BG_V01_SERAC2, RM_CROWD (V06), RM_FOG_PEAKS (moved to q02).
**Credits to add** (sources.md / pinned comment): P12, P26, V20 (already CC BY WEF), plus the v2 list.

**7. Permitted media (creator, 7 Nov; `../visuals/real_media.md` "Permitted"):** the same hour now uses the real 26 Sep
2022 footage. The hero map holds to "…another slope breaks." (tag "~11:30 (also reported 8 am / afternoon)" builds with
the 1,100+ m gap; holds 2.8 s), then **Mountaineer Sandip's release** (PM1, 6.2 s, "Manaslu, 26 September 2022") under
"Here, between Camp 3 and Camp 4…" with the heights tag, then **ylu2MmB7BWc** (PM2): the empty slope on "More than
thirteen people are swept away" (2.8 s) and the sliding oxygen cylinder into "The climbers nearby start digging"
(2.7 s). V18 (Everest avalanche) and the second LINE_C3C4 use are out (AI now 1:53, 13 clips, 18 placements).
"Helicopters are close" is a placeholder tagged "Pasang Rinzee Sherpa (file to come)" over V12. Credits for the
pinned comment: "Video: Mountaineer Sandip", "Video: Mount Everest 8848.86M" (and "Video: Pasang Rinzee Sherpa" once
the file is in). The 16:9 bands were cut by hand from the vertical clips with ffmpeg (commands in real_media.md).

**Still placeholder:** 13 AI clips (18 placements; SPECK, RIDGE_PAIR, RIDGE_DUSK…), creator footage F1–F9 (7 slots),
real media RM_BUSY_SLOPE, RM_SNOW_LAYERS, RM_DIGGING, RM_DEEP_SNOW, RM_SKIS_PACK. New on-screen wording to approve:
the memorial lower thirds (names only), "Season closed / 493 permit holders sent home", the first-reports build, the
Davos caption "Hilaree Nelson (then O'Neill), Davos, 2018", "Manaslu base camp, 2016" in the fall.


### v2, 7 Nov 2026: after the creator's first review of `Ep02-Episode_preview_540p_mix_v1.mp4`

Same narration timeline (04:57) and the same sound mix v1; programme length unchanged (18:05.6), chapters and
mid-rolls unchanged. 151 shots (was 147). Audit: 0 problems. AI on screen 1:57 (13 clips, 20 placements; FACE_EMPTY
is now a real photo). Renders: `Ep02-Episode_preview_540p_mix_v2.mp4`, `v2_1080p_0000-0020.mp4`,
`v2_1080p_0920-1040.mp4` (all in punim0406 `da_render/ep02_edit/`).

**1. The terrain (creator: "too dark, too low, couldn't figure out what it is", 0:06, 10:22).**
- New renderer `scripts/terrain_manaslu.py persp`: a daylight perspective view of the massif from the Samagaon
  (ENE) side, Copernicus GLO-30, high late-morning sun (SE, 46°), bright snow, the summit pyramid against a pale sky,
  distance and valley haze; a faint bump texture on the light only (GLO-30 is smooth on snow; heights untouched).
  Four framings, none repeated: `persp_preview` (promise, 0:40, with the small label "Manaslu · 8,163 m"),
  `persp_hero` (10:21), `persp_built` (10:37), `persp_return` (12:28). `TerrainSplit` has a `persp` mode: orange
  dot on the summit, ice dot at the ~7,000 m point in the C3–C4 band, dotted level line to the point under the summit
  at 7,000 m, the white 1,100+ m gap, a south arrow; labels on dark boxes; slow push.
- Cold open 0:06 (s003): the Samagaon close-up (the famous pyramid), slow push with depth and haze, caption
  "Manaslu · 8,163 m". To keep that photo at two uses, 4:16 "the mountain said no" moved to the Birendra Lake peaks
  crop (P10).
- "They found her" 14:37: the terrain is replaced by P08, the upper Manaslu valley photographed on 28 Sep 2022.
  Terrain now appears only at the four map moments.

**2. The fall, 9:33–10:21 (creator: grey placeholder, ~8 s black, the punchline alone on black ~11 s).**
| Time | Was | Now |
| --- | --- | --- |
| 9:33 "I skied first…" | typed on flat mono | typed over P02 (Manaslu's shadow from ~8,000 m), dark |
| 9:39.8 speck, HOLD 3 (silence) | grey plate, dotted stripe | P11 (a real snow face below Manaslu's summit, from Samdo), dark, "Reconstruction"; a 7 px dark dot slides 1.8 s from 0.6 s and is gone. The AI SPECK file still replaces it automatically |
| 9:43 "triggered a small avalanche" | 6 s near-black | P25 (Manaslu at first light) drained to near-mono, push-in, falling snow |
| 9:49 "swept off her feet…" | punchline alone on black 11.6 s | P10 (the high snow faces) dark, push, spindrift; the punchline types over it |
| 9:59.6 pause | 4 s near-black | 1.2 s near-black |
| 10:00.8 "fell over five thousand feet" | (black) | P05, the massif above cloud, tilting down into the cloud |
| 10:04.9 "does not survive the fall" | AI FACE_EMPTY placeholder | P06, the empty face (real plate), cloud drifting |
| 10:11.2 HOLD 2 | (on the placeholder) | 1.9 s black, the only full black |
| 10:13 "Only Morrison has given…" | ISS night still (unreadable) | Pexels X07, peaks in drifting fog |

**3. Audit: unreadable in 2 s, or repeated.**
- 7:49 "But higher up": second orbit crop → P03 (a climber on the fixed rope near Manaslu's top, 2011, captioned;
  anonymous, masked). **Creator check:** a real climber right after "Nelson and Morrison keep climbing".
- 4:52 and 11:31: the Samdo star-trail still twice (read as night sky) → 4:52 the Samagaon gateway chorten under
  Manaslu (P13); 11:31 "the smiling Buddha" → a hand with prayer beads, Manaslu circuit, Sep 2022 (P09). No face:
  any unnamed Nepali man there would read as Anup Rai.
- 15:58 "the season had gone on": V06 tents looked the same as 4:25 → V02, Manaslu base camp at dusk, 2016.
- 12:08 "Anup Rai dies on the mountain.": near-black shortened 2.8 → 2.0 s.
- Audit extended: stills counted per source photo (crops included, underlays included); every real clip section
  ≤ 2 uses and never within 90 s; any black > 2 s outside the mid-rolls is a problem.
- Kept on purpose: the orbit views at 2:07 (with the मनास्लु label) and 2:20/11:06 (under a card / punchline); the
  ridge and route diagrams return as builds, not repeats.

**4. Placeholders look intentional.** All 20 AI placements, 7 creator-footage slots, 4 real-media gaps and the
end-screen teaser now play a real underlay with a small tag (see "Placeholders"). Every underlay was frame-checked:
no faces, title cards, burnt-in captions or legible logos (the first picks from V01/V07/V18/V09/V15 failed and
were swapped; `real_media.md`'s V01 section times are approximate, the 6 s sheet was used instead).

**5. People (from `../visuals/people_media.md`, Tier B, creator decision 7 Nov):** five photos, one use each,
B&W, slow push, captions honest; the low-resolution and portrait-shaped ones contained over a blurred copy.
| Time | Line | Photo | On screen |
| --- | --- | --- | --- |
| 1:12 | "she and her partner, Jim Morrison" | B02, their selfie (Morrison's Instagram) | caption "Jim Morrison and Hilaree Nelson" (both in frame); then Lhotse from "first ski descent" |
| 1:56 | "So in 2022 she was trying again" | B01, Hilaree by a mani wall (her Facebook) | caption "Hilaree Nelson, Nepal, 2022"; Everest North Face moves to "They wanted to ski…" |
| 11:26 | "he stood on top of Everest, for the fourth time" | B03, Anup Rai with Montanari and Lanfri | caption "Anup Rai with Luca Montanari and Andrea Lanfri, spring 2022" (which man is Anup is **[VERIFY]**: no name card); replaces the ep01 Everest still |
| 14:45 | "another avalanche killed Dawa Chhiring Sherpa" | B04, his own photo | on the right of his fact card (ground "none"), his name beside him |
| 15:31 | "he died in an avalanche on Broad Peak" | B05, Yukta Gurung on a summit ridge (Elite Exped) | cropped to face (flag logo out), caption with his name; replaces the Broad Peak placeholder |
Not used: A02 Harila (her line sits inside the 20–22 Sep timeline build), B06/B07, ALT-1 (never near the fall).

**Still waiting on the creator:** approve the new on-screen wording ("Manaslu · 8,163 m", the five people captions,
the placeholder tags); the B02/B03/B04/B05 permissions (people_media.md "Ask in person"); B03 identity; the 13 AI
clips (SPECK, the DP2 sequence, RIDGE_DUSK…: underlays are temporary) and whether FACE_EMPTY stays a real photo;
creator footage F1–F9; the P03 choice at 7:49; credits for the new items in sources.md / the pinned comment (P02,
P03, P05, P06, P08, P09, P10, P11, P13, P25, X04, X07, V02 and every underlay that survives into the final).

## How the cut works (editorial)

- **Her WEF talk, black and white.** All four WEF clips are full-frame B&W with subtle film grain, a faint gate weave
  and flicker (`ArchiveLook`). Lip-sync was measured by cross-correlating the narration file with the talk audio
  (scores 0.96–1.00); `WEF_SYNC` in `build_edl.py` holds the offsets relative to each line start, so they survive a
  re-sync. Her silent B&W image is also used three times as archive B-roll under narration about her (setup name card,
  "She left no public words about why", "knew how to walk away"), never under anyone else's words.
- **The radio signal drop (creator idea).** After her first WEF clip the whole picture tears: horizontal displacement
  bands, an RGB split, scan lines, a static burst and torn noise bars, then a black drop-out, then the terrain
  re-acquires (`SignalLayer` in `fx.tsx`, seeded per frame so chunked renders match). It is synced to the sound team's
  cues (`../sound/cue_sheet.csv`): burst RD01 from 4.62 s, picture black exactly on the digital-zero gate G01
  (5.04–5.57 s). The motif returns three times, short and faint (strength 0.25–0.35): the altimeter squelch RS01
  ("But higher up…"), the crackle RC01 into "Anup is unconscious.", and the search transmissions RT02.
- **Summit-day instrument.** `Ep02-Altimeter-SummitDay` top-right from "But higher up" to "One experienced guide…":
  Camp 4, then 10:42 · 8,163 m (Morrison's account) on the spoken "ten forty-two". Steps between sourced values only.
- **The climax (revised 7 Nov, see the change log).** Real, dark-graded photographs of Manaslu with falling snow, slow
  pushes, total silence only in the 3 s HOLD (G02), no black longer than 2 s: "I skied first…" typed over the 8,000 m
  shadow photo → the speck on a real snow face (temporary plate, "Reconstruction") → Manaslu at first light → "swept
  off her feet" typed over the high faces → 1.2 s near-black → the massif above cloud, tilting down → the empty face →
  1.9 s black (HOLD 2) → peaks in drifting fog.
- **The hero: the same hour.** A 0.6 s dip, then `Ep02-Map-SameHour` starts on the sound team's STING2 (621.26 s) with a
  sweeping camera (tilt 64→55°, rotate 64→44°, scale 1.0→1.24), an ice light leak, her stick on "hers", the avalanche
  stick on "At about the same time", the 1,100+ m gap on "more than a thousand metres". The map returns built for
  the time-hedge tag on "eleven thirty", and once more for "probably within about an hour" / "Lost in the press".
  Since 7 Nov the map is a daylight perspective view of the massif (four different framings: promise preview, hero,
  built, return), not the tilted relief; the cold open and "They found her" use real photographs instead.
- **Motion with intent.** Stills move slowly (eased Ken Burns, < 8 % per shot) and, on mountain photos, get a fake
  2.5D parallax (a feathered near layer that slides further than the far layer) and drifting haze/spindrift. The summit
  photo draws the fixed rope to the crown on "Now a rope ran all the way to the top". AI clips get a gentle hand-held
  float. Speed ramps only where they mean something: SKI_BINDING drops to 0.5× on the click (cold open) and through
  "from climbing to skiing" (DP2); SLOPE_RELEASE runs at 0.75×; RIDGE_DUSK at 0.8× under her last words. Light leaks
  only four times (title sting, the true summit, the split map, the last light). Match cut: the ridge diagram's true
  summit pin → the summit crest clip; her face (B&W) → the dusk ridge on the hidden join inside her last WEF line.
- **Restraint rules kept** (audited by `build_edl.py`): every info graphic holds ≥ its last build + 2.5 s (0 problems);
  stills ≤ 2 uses and ≥ 90 s apart (0 problems); one focal point; punchlines are 2–5 verbatim words; no name card over
  a visible person (the Tarso and search-flight lines sit on people-free placeholders: keep it so when real media
  arrives); the four fixers and her Sherpa team are built on plain grounds, never over figures; SPECK once.

## Mid-rolls, chapters, end screen

- **Mid-roll 1: 5:36.9** (336.87 s), black after "And when she looks around, who else is on it with her?"; the restart
  answers in 1.5 s ("Almost everyone."). **Mid-roll 2: 12:54.0** (773.96 s), black after "Why would an expert ski a
  slope like that at all?"; Lens 2 answers at once. The script's ~5:10 and ~12:05 estimates moved with the real
  narration; both sit on the reveals the script marked [MIDROLL]. No ad between the summit and the split map (creator,
  5 Nov), none after her death.
- **Chapters:** `chapters.txt` (14, titles are the edit's suggestion: creator approves the wording).
- **End screen:** 17:45.6 → 18:05.6 (the last shot holds 4.5 s after her last word, then a 1.2 s fade). Next episode =
  "A flood, a school, and one decision", the creator's Trishuli footage (F9) in the right slot — a placeholder until
  `public/episodes/02/footage/f9_trishuli_teaser.mp4` exists. The closing subscribe tag reads "Next: a flood, a
  school, one decision." (new on-screen wording: creator approves).

## Placeholders still in the cut

Since 7 Nov every placeholder plays a real, faceless image underneath (a still or a section of a real clip, the
`BG_*` keys in `build_edl.py`) with a small bottom-right tag ("AI clip to come · ID", "Real media being sourced · key",
"Creator footage to come · F#") and one line saying what goes there, so the pacing can be judged. Underlays are
temporary and never carry a "Reconstruction" tag (except the speck plate). Counts and times are in `edl_table.md`.

- **AI clips:** all 14 placed clips (21 placements, ~2:05 on screen; SLOPE_RELEASE is a spare). Prompts:
  `../flow/prompts.md` (rewritten 6 Nov, incl. the creator's DP2 ski-mountaineer sequence).
- **Creator footage:** F1 porters (promise), F6 Kathmandu dawn (end of Lens 1 + subscribe), F2 loads packed (Lens 2),
  F3 Swayambhunath, F7 eastern hills (Lalita Rai), F8 Gorkha hills (Yukta Gurung), F5 prayer flags (close), F9 Trishuli
  (next episode + end screen). Shot list: `../visuals/own_footage.md`.
- **Real media still missing (6 placeholders):** RM_BUSY_SLOPE and RM_SNOW_LAYERS (Lens 1), RM_DIGGING (avalanche
  debris, no people), RM_DEEP_SNOW, RM_BROADPEAK (Broad Peak, Karakoram), RM_SKIS_PACK (close).

## Real media in the cut (from `../visuals/real_media.md`, 6 Nov)

24 placements use real, free-licence media instead of placeholders/AI. They were cut to edit clips (H.264 1080p,
no audio; V01's burnt-in lower third cropped out) by `extract_real_media.sh` into
`punim0406/da_media/ep02/media_edit/<KEY>.(mp4|jpg)` (symlinked as `public/episodes/02/media`); `REAL` in
`build_edl.py` maps key → item, caption, trim. Every caption says what the item really is.

| Key (where) | Item | Caption |
| --- | --- | --- |
| RM_CAMP3 ("you will stand where she stood at Camp 3"), RM_C4_TENTS ("most other teams had gone up to Camp 4") | V05 Marc Grün, Camp 2 sunrise (two sections) | Camp 2, Manaslu, 2023 |
| RM_BC_RAIN (sure-footed), RM_BC2022 (Kathmandu Post at base camp), RM_CROWD ("the season had gone on") | V06 Marc Grün, base camp (three sections, ≥ 6 min apart) | Manaslu base camp, 2023 |
| RM_LOOKUP ("you don't stop looking up") | V10 Chhewang Sherpa, Manaslu behind prayer flags | Manaslu, 2020 |
| RM_FIXERS (fixers rebuild the ropes), RM_FIXED_ROPES ("Fresh ropes are fixed to the top") | V01 2x14x8000, POV shadow on the fixed rope (two sections) | On the fixed ropes, Manaslu, 2016 |
| RM_AVALANCHE ("More than thirteen people are swept away"; replaces AI SLOPE_RELEASE) | V18 Hedayet Ali, avalanche cloud (burnt-in captions avoided) | An avalanche near Everest base camp, 2022 |
| RM_HELI ("Helicopters are close"), RM_HELI_FLIGHT (28 Sep search flight; window view, no person under the names) | V12 John Carney, V11 sake00700 | A helicopter at Everest base camp, 2012 · A helicopter over the Khumbu, 2011 |
| RM_SKITOUR (Chamonix), RM_SKI_LOWER (raced with their Sherpa team), RM_BACKCOUNTRY (McCammon, US) | Pexels X01 (vertical, centre-cropped: soft), X03, X02 | Illustrative footage |
| RM_CLOUD_VALLEY, RM_TRACKS, RM_HARDER, RM_RIDGE_CLOUD | Pexels X07, X04, X05, X06 | Illustrative footage · Nepal Himalaya · Ama Dablam, Nepal · Lobuche, Nepal |
| RM_360_2016 (HDB rule), RM_WIND_CREST ("tough conditions. Cold. Wind."), RM_SOUTH_FACE ("unable to go down the face") | P11, P02 (Manaslu's shadow from ~8,000 m), P05 | Manaslu from Samdo, 2019 · From near Manaslu's top, 2025 · The Manaslu massif from the air, 2013 |
| q01 "Morrison could not go down the face" | P07 Samdo, 27 Sep 2022 (the morning after; replaces the 2nd ISS008 use) | Samdo, below Manaslu, 27 September 2022 |
| w05 "from Laprak" (was creator F8) | P14 Laprak village | Laprak, Gorkha, 2021 |
| w06 "the North Face line Morrison finally skied in 2025" | P01 Jim Morrison with the award for that ski (name card allowed: it is him) | lower third "Jim Morrison · March 2026, with the award for the 2025 North Face ski" (new wording) |

Before the final cut: watch each real clip at full speed (faces, logos, burnt-in text), open the Pexels pages marked
"creator not opened" in real_media.md for the credit names, and add every item to sources.md and the pinned comment.
Not used yet but worth a creator decision: **V20** (Hilaree on the WEF Davos panel, 45:27–46:17, on the Sherpas killed
in the Khumbu Icefall): it would bridge her to the episode's second perspective in Lens 2, but needs a by-ear check and
a script line.

## Rule conflicts and decisions to confirm

1. **style.md said "no glitch".** The creator's signal-drop idea overrides it for this motif only (one hero drop + three
   faint returns); style.md is unchanged otherwise.
2. **WEF passe-partout dropped.** style.md framed the talk at 93 % in a passe-partout; with the B&W treatment the
   archive already reads apart, so it now plays full frame (never cropped: the talk is 16:9).
3. **"hopelessly homesick" replaced** by her spoken words "I haven't felt as sure-footed" (shots row 37 put an unspoken
   quote on screen while the narrator read a different one).
4. **New on-screen wording to approve:** "And she goes back up." (orange, mono; verbatim narration), "Lhotse · 2018 /
   first ski descent", "Everest North Face / the plan: 2023", "Everest · 13 May 2022 / his 4th summit", "died due to
   lack of timely rescue" (Everest Chronicle, verbatim, S25), the chapter titles, the closing subscribe line.
5. **AI time ~2:05** against the ~2:00 guide (14 clips placed). Trims if wanted: SNOW_TENTS use 2 (7.2 s) or
   FIXERS_NIGHT (8.3 s) to real media.
6. **Real people in WEF B-roll:** her silent image is used as archive under narration about her three times; no other
   person is shown under a name.
7. Episode 01 stills reused here (two different Lhotse photos, Everest North Face, Everest from Kala Patthar): add
   their credits to episode 02's pinned comment.
8. **Camp 2 (2022) still:** the man in front (face) and the Eureka/Mountain Hardwear logos are framed out in both uses.
9. **Real clips under her narration** (the V01 rope POV, the Camp 2/base-camp vlog shots) show other people's
   expeditions, captioned with place and year; they illustrate, never claim to be 2022 or her team.
