# Episode 02 edit: the timed cut in Remotion (first pass, 6 Nov 2026)

**Re-sync pending:** the two re-rendered name lines (Pasang t07, Lalita w03) had not landed in
`../voice/full/timeline_AP.csv` by the end of this pass (file still 04:57). When they do: `python3 build_edl.py`
(everything is anchored to line ids, so it re-times itself; if t07/w03 changed length their word anchors are scaled
and reported), ask the sound team to re-run `mix.py`, then re-render.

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
cd remotion
export PATH=/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin:$PATH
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
- **The climax.** "I skied first…" typed on mono → the SPECK plate on the first frame of the sound team's total
  silence (G02, 579.78 s); the dot shows 1.8 s from 0.6 s in → near-black with slow snow under Morrison's words →
  "swept off her feet" typed → near-black → the empty face for "does not survive the fall" + the hold. Nothing else.
- **The hero: the same hour.** A 0.6 s dip, then `Ep02-Map-SameHour` starts on the sound team's STING2 (621.26 s) with a
  sweeping camera (tilt 64→55°, rotate 64→44°, scale 1.0→1.24), an ice light leak, her stick on "hers", the avalanche
  stick on "At about the same time", the 1,100+ m gap on "more than a thousand metres". The map returns built (camera
  continuing) for the time-hedge tag on "eleven thirty", and once more for "probably within about an hour" / "Lost in
  the press". The cold open and the search use the same real terrain with no markers (a slow sweep; "They found her"
  shows only the mountain from above).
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

Every placeholder is a labelled dark card ("AI clip · ID", "Real media · being sourced · key", "Creator footage · to
film · F#") with one line saying what goes there. Counts and times are in `edl_table.md`.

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
