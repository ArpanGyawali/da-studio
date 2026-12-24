---
name: da-edit
description: Build a Decision Altitude long episode in Remotion from the final script, shot list, narration timeline, cut AI clips and licensed photos, check it with stills and a small check video, and render the 1080p picture. Use when the creator says to edit, cut, assemble, preview or render an episode, or to add or change a shot, graphic, map or photo in it.
---

# Decision Altitude: edit an episode

Worked example: episode 05 (`episodes/05-ba-5390/`, composition `Ep05-Episode`, 14:26.7). House rules are in
`CLAUDE.md` and `docs/production_playbook.md` (§1 structure, §3 picture, §4 AI clips); Windows tooling and lessons are
in `docs/NEXT_EPISODE_START_HERE.md`. This skill is the routine, not a copy of those.

## What is settled (do not ask again)

- **One composition, driven by the timeline.** No time is typed by hand. Every shot starts at a script line id
  (`T(id)`), at a phrase inside a line (`W(id, "phrase")`) or at the end of a line's gap (`G(id)`). When the narration
  changes, the cut retimes with no code change. Copy the three files of `remotion/src/Ep05Edit/`:
  `plan05.ts` (pure data), `resolve.ts` (places the plan, sets clip speed and cover shots, audits), `Episode05.tsx`.
- **Estimated timeline first, real timeline later.** Start the edit before the narration exists:
  `edit/make_timeline_estimate.py` (2.6 words a second + `pauses.csv`) writes `edit/timeline_estimated.csv` and
  `edit/lines05.json`. Every frame then carries "TIMING ESTIMATED · NO NARRATION". The cut switches by itself when
  `voice/timeline_en_v1.csv` appears.
- **Each AI clip is used once.** A repeat is only a deliberate callback. If one image carries too many lines, ask the
  creator for one or two more clips instead of re-cutting the same one (ep05: the steward holding the legs).
- **Graphics: one idea each, and it must read without the narration.** A box, card or diagram that needs explaining
  is redrawn, not labelled (ep05: the "warning" card).
- **Maps:** flat map for where, 3D map for height. `remotion/src/Ep05/Map3D.tsx` is own SVG perspective maths (no
  three.js). Every 3D shot carries "height not to scale". Draw only recorded fixes; a joined stretch is listed in the
  file's header comment, and what is not recorded (ep05: the orbit) is not drawn.
- **Real photos carry their credit on screen** for the whole shot ("Photo: <author> · <licence>", bottom right; year
  and place bottom left). Licence is confirmed on the file page first and logged in `sources.md`.
- **AI pictures carry the RECONSTRUCTION tag** (the plan marks `recon`), no readable face, no injury, no airline name
  drawn by us. Nothing is ever presented as real footage, a real photo or the real radio tape.
- **Cold open:** the first frame is the strongest picture, a new shot every 2.4 to 3.3 s, no logo or title before
  the promise. The title card comes after the cold open.
- **Clips are judged from 8 or more frames**, never 4. Cut masters come from `flow/cut/make_cuts.py` + `cuts.json`.
- **Stills and the check video are laptop CPU work. The 1080p picture is a long job:** Spartan by default; the
  creator may choose the laptop (ep05 did). Never start it without their yes.

## Inputs

| What | Ep05 path |
| --- | --- |
| Final script, line ids | `script.md` (do not edit) |
| Shot list, clip prompts, build list | `shots.md` (do not edit) |
| Narration timeline and WAV | `voice/timeline_en_v1.csv`, `voice/ep05_en_v1.wav` (WAV not in git) |
| Raw clips from the creator | `flow/*.mp4` → masters `flow/cut/*.mp4` (git-ignored) |
| Creator stills | `flow/stills/` (not in git) |
| Licensed photos | `remotion/public/episodes/05/photos/<key>.jpg` (not in git) |
| Graphics | `remotion/src/Ep05/` (`compositions.tsx`, `items05.ts`, `Maps.tsx`, `Map3D.tsx`, `Cards05.tsx`, …) |

Links (not committed), from `remotion\public\episodes\05`: `mklink /J flow ..\..\..\..\episodes\05-ba-5390\flow`,
the same for `voice` and `edit`. Details: `episodes/05-ba-5390/edit/README.md`.

## Order of work

Tools: `$env:Path="E:\Arpan_yt_extra\tools\node;$env:Path"`, run from `E:\Arpan_yt_extra\da-studio\remotion`.
Python: `E:\Arpan_yt_std\tools\third_party\voice_env\Scripts\python.exe -I`. Type check: `cmd /c "npx tsc --noEmit 2>&1"`.

1. Read the script, `shots.md`, the clip review and the handover. Make the estimated timeline.
2. Build the graphics as single compositions first; preview each: `$env:OUT="..\episodes\05-ba-5390\visuals";
   $env:STILLS_DIR="previews"; node scripts/render-ep05.mjs stills <filter>`.
3. Cut the clips (`python -I flow/cut/make_cuts.py <id>`), view 8+ frames of each, write the clean range into the plan.
4. Write the plan line by line. `node scripts/render-ep05-edit.mjs info` and read the audit (clips slowed, covered or
   too long) until it is clean. `... plan <file.md>` writes the readable shot table for `EDIT_PLAN.md`.
5. One still per shot: `$env:SCALE="0.4"; node scripts/render-ep05-edit.mjs stills ../episodes/05-ba-5390/edit/previews`
   (add `12,40-45` to redo rows). Look at every still. Send the creator a contact sheet, not 150 files.
6. When the real timeline arrives: `info` again (ep05: 26001 frames), stills again for the rows that moved.
7. Check video with narration, 960x540: `node scripts/render-ep05-edit.mjs check ../episodes/05-ba-5390/edit/check/ep05_open_960.mp4 60`
   (a larger number of seconds gives more of the film; ep05 also made a full-length 960 copy).
8. `node scripts/render-ep05-edit.mjs edl` writes `edit/edl.json` (shots, chapters, `programmeEnd`). Sound and
   captions read it.
9. Final picture, video only. Spartan: `sbatch --array=0-7 scripts/render-ep05-edit.slurm chunk ARRAY 8 <chunks dir>`,
   then `bash scripts/concat-ep05.sh` (joins and checks the frame count). Laptop: `chunk 0 1 <dir>` is the whole film
   in one file. The mix is muxed on afterwards (skill `da-sound`), never by re-rendering.

**Copy to Spartan before a render (none of it is in git):** the narration WAV, the cut masters (or run `make_cuts.py`
there), the creator stills the plan names (`S = {...}` in `plan05.ts`), the `photos/` folder, and make the three
links with `ln -s`. Create the logs folder. Outputs go to `/data/gpfs/projects/punim0406/da_render/`, never the repo.

## Checks before handing over

- `tsc` exits 0; `info` shows the real timeline (not ESTIMATED), the expected frame count and an empty audit.
- Every still looked at: no readable face, tag present on AI shots, credit on photos, no type under 30 px, amber
  only where the house style allows it.
- Colour range: `ffmpeg -i <final>` shows the pixel format. `yuvj420p(pc` is full range (ep05's file). Tell the
  creator to compare the unlisted upload with the file; if it looks washed out, re-encode with
  `-vf scale=in_range=pc:out_range=tv -pix_fmt yuv420p -color_range tv` (minutes, not a re-render).
- Duration of the picture equals `programmeEnd` in the edl.
- Say plainly what nobody has watched in motion.

## What went wrong before (check for it)

- One reconstruction image under too many lines; the creator noticed at the first full watch.
- A graphic that was an unexplained empty box at 0:50 and 13:55.
- A map drawn flat where the story was about height; redone in 3D on the creator's request.
- A clip judged from 4 frames hid a bad moment; 8+ is the rule.
- A creator clip with the wrong aircraft (engines under the wings) had to be rejected: check type and tail first.
- `Get-Content -Raw` read-modify-write broke UTF-8: use Edit/Write or `[IO.File]` with `UTF8Encoding($false)`.
- `remotion/package-lock.json` and other sessions' files were nearly committed: stage only your own files.

## Ask the creator when

- The 1080p render is ready to start, and where (Spartan or laptop).
- A line has no picture that fits and needs a new AI clip or still (give the prompt).
- A fact would have to be drawn that the sources do not record.
- A photo's licence is unclear on its file page.

## The first two minutes (creator, 24 Dec 2026)

Most viewers who leave do so between 0:10 and 1:00 (`docs/opening_retention.md`). The edit is the last place to catch
it. Before any check video goes to the creator:
- Frame 0 is the thumbnail's moment, moving, with sound and music already running. Not black, a card or a dim room.
- No shot over 3 s in the first 30 s, none over 4 s before 2:00. The title rides over moving picture, 1.5 s at most.
- No still photo, document or map held alone before the first big event, which lands by 1:15.
- Watch the first two minutes with the sound off, then with the picture off. Each must hold on its own.
- Cut a 2-minute check video first and send that before building the rest.