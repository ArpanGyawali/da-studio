# Episode 06 handover (Air Florida Flight 90)

Read first: `CLAUDE.md`, `docs/NEXT_EPISODE_START_HERE.md`, `docs/opening_retention.md`, then this folder.

## State (24 Dec 2026)
- Topic locked by the creator, 24 Dec 2026. Phases 2 (research) and 5 (footage rights) started.
- Footage downloads started 24 Dec 2026. No permission requests sent.

## Decisions
- **Launch target: 12 January 2027, 21:45 Nepal time (11:00 in Washington)**, the day before the 45th anniversary.
- **Angle (proposed): the river, not the cockpit.** Big aviation channels explain why it crashed. We open in the ice with
  the rope; Arland Williams' act is the heart; pilot Don Usher is the proposed eyes of the film (creator to confirm). The cockpit warning is the other decision point.
- **Never say he "chose to die" or give a firm number of passes.** Say "more than once"; crew and survivor accounts say he could not get out.
- Working title, not final: *He Had the Rope in His Hands. He Gave It Away.* Defensible: the crew's accounts have him getting the line and passing it on. No participant says "hands".
- Third aviation story in a row: opening, pictures and thumbnail must not look like episodes 04 and 05.

## Working schedule (targets, not promises)
| Date | Done by then |
|---|---|
| 26 Dec | Dossier, sources, lens, footage list; creator's yes on downloads |
| 28 Dec | Script to the creator; fact-check; packaging started |
| 31 Dec | Wording approved; narration kit to Spartan; AI stills and clips prompts out |
| 5 Jan | Voice and clips back; first full edit |
| 9 Jan | Final edit, mix, thumbnails, Hindi, captions |
| 11 Jan | Uploaded and scheduled |
| 12 Jan | Live |

## Open items
- See "Disputed or uncertain facts" in `dossier.md`.

## Footage status (24 Dec 2026)
- Search done: `visuals/FOOTAGE_FOUND.md`. Creator approved the section 9 list on 24 Dec 2026 and said not to ask again about downloads. Files go in `footage/` (git-ignored). National Archives, FAA and Pexels done; the Army Corps site has a bot check, so its photos come from Wikimedia Commons, which limits speed (list and checksums: `footage/commons/_downloaded.csv`).
- No free film of the rescue found. Rescue stills (Charles Pereira): rights unconfirmed, do not use yet.
- Drafts to U.S. Park Police and The Citadel: `visuals/PERMISSION_REQUESTS.md`. Not sent.
- Second research sweep done and merged. Open: watch the pilot's short museum interviews (links in `research/gap_search.md`), and two small recent videos on the same story.

## Script status (24 Dec 2026)
- All approved downloads are in (58 Commons files checked against their checksums).
- `script.md` draft v1: about 1,850 spoken words, 12 to 13 minutes. **Waiting for the creator's read.** Then the formal fact-check, then shots.
- Opening A chosen after the cold-viewer test. Recommended title changed: the old working title answers the opening question.
- **24 Dec, later:** `script.md` is now v2 (outside review applied, full fact-check in `factcheck.md`, line ids renumbered with no gaps). No spoken subscribe line in this episode. Waiting for the creator's wording approval, then shots, voice kit and AI prompts.
- **24 Dec, wording approved by the creator.** Voice kit built (`SPARTAN_NARRATION.md`; 139 pieces). `shots.md` drafted: edit
  `shots_rows.txt`, then run `build_shots.py` (re-run with the real timeline after the voice is back).
- **25 Dec: the creator chose Gemini 3.8 Flash TTS, voice Algenib** (tested against Charon, Gacrux and the current voice). Two takes of
  every line with `voice/gemini_tts.py`, then `pick_ep06.py` and `assemble_ep06.py`. Watch the exact cockpit quotes: it dropped "Ah" once.
  The Spartan kit is a spare. Waiting for `GEMINI_API_KEY` in `da-studio/.env`; the creator checks the plan's terms for monetised use.
- **25 Dec, waiting for the creator's paid Gemini key.** Then: `gemini_passages.py record`, two takes, `cut`, `pick_ep06.py`, `assemble_ep06.py`.
  Check first that the passages sound like one person; listen to the cockpit quotes.
- **25 Dec, picture plan rebuilt.** Blender 3D sets carry the film (`visuals/blender/river.py` is the first), "lights are lives" is the silent
  storyline, AI clips are cut to 18 (`flow/AI_CLIPS_PROMPTS.md`). Laptop renders are tests only; full frames go to Spartan.
- **25 Dec, all 3D scenes built** (creator approved the moving test). 66 shots in `visuals/blender/`: `river`, `rescue`, `cabin`, `gauge`, `runway`,
  `wing`, `jets`, `detail` (shared: `kit.py`, `riverset.py`). In `shots_rows.txt` every 3D row names its shot: `3D_<file>_<shot>`. Most were checked
  as one small still; not looked at since their last change: river hero/reveal/gone/rescue, cabin goout/one, gauge rise/truth, runway roll/stopoff/lift, rescue snap/bank1. Nobody has seen the new ones move. Lengths have spare seconds; `--secs` makes a longer one if the real voice needs it.
  Full frames: `visuals/blender/spartan/README.md` (kit folder `Decision Altitude/spartan_3d_ep06`, made by the files there). **Blender on Spartan is untested: run the test job first.**
- Facts kept in the pictures: who was taken out first is disputed, so no shot shows the other passenger leaving; the exhaust shot says "may have".
- **26 Dec, laptop graphics card:** Blender 5.3 cannot use it, because the NVIDIA driver (546.30) is too old; it falls back to the processor without saying so (over 100 s
  for a 1080p frame, on battery). All tests so far were processor renders. After a driver update, time real frames again before choosing laptop or Spartan.
- **26 Dec, later: driver updated to 621.47, the laptop card works.** Noise clean-up moved to the card too. 1080p at 48 samples: 5 to 11 s a frame, the exhaust shot 20 s or more
  (six shots timed, a few frames each); all 13,380 frames are about 30 h. 32 and 96 samples looked the same side by side. Run `visuals/blender/render_laptop.ps1`: it resumes,
  does the opening first and writes to `Decision Altitude/ep06_3d`. **The creator chose Spartan for the full render** (26 Dec); the laptop script is the spare.
- **27 Dec, full 3D render on Spartan:** 46 of 66 videos are in `Decision Altitude/ep06_3d`, each looked at from 8 frames. Shots 46 to 65 are rendering (the shared disk stopped
  accepting files once). Fixed: snow inside the cockpit (`wing_window`, all frames) and flakes at the lens (`wing_tide`, `rescue_inside`, `rescue_silence`, a few frames):
  tasks 24, 25, 34 and 42 must be rendered again with the new `kit.py`. **Update, 13:30: all 66 videos are in `ep06_3d`** (the last 20 checked from 8 frames each, good). **14:45: the four were rendered again with the new `kit.py`, checked from 16 frames each and replaced. The 3D is complete.** (To redo any shot, delete its `frames/` folder on Spartan first: finished frames are skipped.) Trim in the edit: the last seconds of `runway_lift` and the still start and end of `gauge_all`.

## 27 Dec 2026, footage rule and real clips
- New footage rule from the creator (`CLAUDE.md`, `da-footage`): short real clips, broadcasts included, are allowed by default under our narration.
- 18 real clips placed in the shot list; seconds, owners and replacements in `visuals/FOOTAGE_FOUND.md` section 10. The files are not here yet: `visuals/clips/`.
- AI sheet cut from 18 to 9 clips (creator's choice, rotor kept) and renumbered; 4 spare prompts at the bottom. New graphics to build: RG_OLIAN_LINE, RG_SPEED_GAP. **Update, same day:** all 12 AI clips made and usable, some trimmed (`flow/CLIP_REVIEW.md`); AI_13, AI_17 and AI_24 are back in the shot list. The ring is now white and full size, as in the real film. The 3D ring is still orange.
- Not checked: exact in and out points in playback, and who the man in the CBS hospital bed is.

## 27 Dec 2026, evening: the edit has started
- The opening (o01 to c12, 49 shots, 2:21 on estimated timing) is cut in `remotion/src/Ep06Edit/`; how it works: `edit/README.md`. Check copy: `edit/check/ep06_open_v1.mp4` (not in git, no sound,
  narration text under the picture). Waiting for the creator's view of it before the rest is built.
- Graphics made: title, place stamp, frost and minute dial, two seats, speed gap, nine ticks, transcript with the take-off strip. Each quote and time follows NTSB Appendix F ("Ah, maybe it is" is 16:00:19).
- The 3D ring is recoloured white for seven shots (`visuals/ring_white.py`); no new Spartan render needed.
- The creator's five news and interview videos are in `footage/Youtube/`; the opening's five real clips are cut and in place. Current check copy: `edit/check/ep06_open_v2.mp4`. WTTG (fireboat, s11) is not there yet.
- **Later the same evening: the whole film is cut** (202 shots, 14:48 estimated, picture only). Check copy: `edit/check/ep06_full_v1.mp4` (not in git, no sound). Every new shot was
  looked at as a still and the film as one frame a second; nobody has watched it playing. Left for the edit: the end screen, retiming when the voice arrives, the full-size render.

## 29 Dec 2026, the voice is recorded and the film is fitted to it
- Paid key: Windows user variable `GEMINI_PAID_KEY`. **Credit rule: record once, re-record only what fails a check** (`CLAUDE.md`).
- Narration v1 is done: `voice/NARRATION_EN_V1.md` (length, checks, lines to listen to first). Track 13:21, film 13:26.
- The cut now uses the real time of every word (`voice/words_en_v1.csv`). Two shots that no longer fitted were removed; audit clean.
- Still to build: end screen, sound, title and thumbnails, captions, Hindi, Shorts. Final render on Spartan.

## 29 Dec 2026, later: end screen and sound
- End screen added after the memorial (20 s, no spoken line). Film 13:46.4, 24,791 frames, audit clean.
- Sound v1: `sound/SOUND_PLAN.md`, `make_sfx06.py`, `mix06.py`. Master -14.0 LUFS, true peak under -1 dBTP, voice in sync to 0 ms, silences at digital zero.
- Current check copy: `edit/check/ep06_full_v3_sound.mp4` (960x600, not in git). **Nobody has listened to the voice or the mix, or watched the film playing.**
- Still to do: creator's notes, title and thumbnails, captions, Hindi, Shorts, final render on Spartan.

## 29 Dec 2026, night: check copy v4 (creator's notes: his face, a title card, a different ending, photos of the others)
- **Title card** after o16 (about 1:11.6, 4 s, over the moving river): "Decision Altitude presents / Flight 90 / 13 January 1982". The old "FLIGHT 90" flash at 0:13 is gone.
- **His face:** n16 name, then the older portrait (**not cleared, creator's decision**, see `sources.md`), then his family with the President (6 June 1983); n17 opens on the 1957 yearbook portrait.
- **Others:** Joe Stiley's real interview at n07 (replaces the drawn hospital); the helicopter crews at n12.
- **Ending:** same words, all pictures new, in 3D: `rescue_yourope`, `rescue_names` (six real names, then "You"), `rescue_cold`, `rescue_askring`. Names sit by `visuals/blender/names_at.json`, written by the "names" shot.
- **Voice:** no new recording. Silence added after o16 (+3.8 s) and n16 (+1.4 s); the older track is `voice/ep06_en_v1_before_title.wav` (not in git).
- **Before the final render:** the four ending shots exist only as a small draft on the laptop. Render them on Spartan at full quality (rows 66 to 69 of `spartan/shots.txt`), then run `visuals/ring_white.py` on `rescue_yourope` and `rescue_askring`.

## 29 Dec 2026, late: packaging
- Publish sheet: `publish/PUBLISHING_GUIDE.md`. Subtitles: `edit/captions_en.srt` (made by `edit/build_captions.py`; rebuild if the voice timing moves).
- Thumbnails: `visuals/thumbs/Thumb06-*.jpg` (plates `make_plates.py`, words `remotion/src/Ep06/Thumb06.tsx`, render `remotion/scripts/render-ep06-thumbs.mjs`). Title chosen by the creator: "The Plane Crash Passenger Who Gave Away the Rescue Rope | Flight 90". Main thumbnail H (plate `make_plate_H.py`), test against G and F; A, B, C, E are older options.
- The four ending shots are back from Spartan at full quality (29 Dec), checked and installed in `ep06_3d` and `visuals/ring`; the old drafts are in `ep06_3d/drafts_29dec`.
- **Final film: `edit/final/ep06_airflorida90_final_1080.mp4`** (29 Dec, not in git): 24,947 frames, 13:51.6, −14.1 LUFS, peak −2.0 dBFS, voice in sync, silences at digital zero. Rendered on the laptop in 47 minutes with `node scripts/render-ep06.mjs full <out.mp4>` in six parts (`edit/final/parts`), mix joined on afterwards. Waiting for the creator to watch it all.

## Hindi (29 Dec 2026)
Wording approved, recorded once in Algenib, fitted and mixed. Details: `voice/NARRATION_HI_V1.md`. Files: `edit/final/ep06_airflorida90_hi_audio.m4a` (for YouTube), `edit/final/ep06_airflorida90_HINDI_watch_copy.mp4` (only for watching; do not upload), `edit/captions_hi.srt`.
Title card says "Also available in हिंदी" (1:13 to 1:15, creator's wish): the Hindi sound must be on YouTube before the film goes public. Hindi title and description approved.
Open: the creator listens once. Next: the list of Shorts with a hook for each and a schedule (as many as are strong).
