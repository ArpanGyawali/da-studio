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
