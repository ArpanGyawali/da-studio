# Episode 05 edit (composition `Ep05-Episode`)

The whole cut is one Remotion composition, 1920x1080, 30 fps. It has no edit decision list file. It is built from:

- `remotion/src/Ep05Edit/plan05.ts`: the plan, keyed to script line ids. Every shot starts at a line (`T`), at a phrase inside a line (`W`, by character position), or at the end of a line's gap (`G`). No time in the plan is typed by hand.
- `remotion/src/Ep05Edit/resolve.ts`: places the plan on the narration timeline. It sets each clip's speed and clean range, and the cover shot where a clip runs out. It also audits the result.
- `remotion/src/Ep05Edit/Episode05.tsx`: draws the shots and the overlays. It adds the RECONSTRUCTION tags, the photo captions, the fades and the end screen.

`EDIT_PLAN.md` is the readable version: every line id with its picture, the gap answers and the audit.

## Timeline and narration

| File | What it is |
| --- | --- |
| `voice/timeline_en_v1.csv` | The real narration timeline (`id,start,end,gap_after`), English v1 (commit 31b5e7e). The cut runs on it: 14:26.7 with the end screen. |
| `voice/ep05_en_v1.wav` | The narration (14:05.9, not in git). `Ep05-Episode` plays it (`audioSrc` in `Root.tsx`) when the real timeline is used and the file is there; otherwise the picture runs silent. |
| `edit/timeline_estimated.csv` | **ESTIMATED** timeline, used only if the real one is missing. `make_timeline_estimate.py` writes it at 2.6 words a second, with the pauses from `pauses.csv` (column `proposed`, same rules as `voice/assemble_ep05.py`). Every frame then carries the corner tag "TIMING ESTIMATED · NO NARRATION". |
| `edit/lines05.json` | Line text, used to place `W()` cues inside a line. Written by the same script. |

Split lines in the real file (`c08.1`, `c08.2`) are joined back into one id. When the real file arrives, the cut retimes with no code change. Run `node scripts/render-ep05-edit.mjs info` and read the audit (clips slowed, covered or too long) before rendering.

## Links (not committed)

The composition reads its media through three links under `remotion/public/episodes/05/`. All three are in `.gitignore`.

| Link | Points to | Holds |
| --- | --- | --- |
| `flow` | `episodes/05-ba-5390/flow` | The cut masters `flow/cut/*.mp4` (git-ignored; rebuild them with `flow/cut/make_cuts.py`) and the creator stills in `flow/stills/` |
| `voice` | `episodes/05-ba-5390/voice` | The real timeline and the narration WAV |
| `edit` | `episodes/05-ba-5390/edit` | The estimated timeline |

To make the links:

- Windows (from `remotion/public/episodes/05`): `mklink /J flow ..\..\..\..\episodes\05-ba-5390\flow` (the same for `voice` and `edit`)
- Spartan (from `remotion/public/episodes/05`): `ln -s ../../../../episodes/05-ba-5390/{flow,voice,edit} .`

Licensed photos go in `remotion/public/episodes/05/photos/<key>.jpg` (M02, M03, M06; sources and credits in `sources.md`). They are not in git, like episode 04's `media/`: copy the folder to Spartan before a render. A missing photo shows a labelled placeholder.

## Commands (from `remotion/`)

- Summary and audit: `node scripts/render-ep05-edit.mjs info`
- Shot table for EDIT_PLAN.md: `node scripts/render-ep05-edit.mjs plan ../episodes/05-ba-5390/edit/EDIT_PLAN_table.md`
- One still per shot (laptop): `$env:SCALE="0.4"; node scripts/render-ep05-edit.mjs stills ../episodes/05-ba-5390/edit/previews`
  - Add rows to redo only some shots, for example `12,40-45`.
- Opening check on the laptop (first 60 s, 960x540, with narration, a few minutes on the CPU): `node scripts/render-ep05-edit.mjs check ../episodes/05-ba-5390/edit/check/ep05_open_960.mp4 60`
- Full render, Spartan only. Picture in 8 chunks, then joined with the narration:

  ```
  cd remotion && sbatch --array=0-7 scripts/render-ep05-edit.slurm chunk ARRAY 8 /data/gpfs/projects/punim0406/da_render/ep05_edit/chunks
  AUDIO=public/episodes/05/voice/ep05_en_v1.wav bash scripts/concat-ep05.sh   # after all 8 finish: picture + narration
  ```

  Before you submit:

  - Create `/data/gpfs/projects/punim0406/da_render/ep05_edit/logs`.
  - Copy `voice/ep05_en_v1.wav` to `episodes/05-ba-5390/voice/` on Spartan (not in git). The chunks are silent; the WAV is muxed by `concat-ep05.sh`.
  - Run `node scripts/render-ep05-edit.mjs info` there and check it says `timeline episodes/05/voice/timeline_en_v1.csv` and 26001 frames.
  - Run `make_cuts.py` on Spartan if the masters are not there.
  - Copy the creator stills the plan uses to `flow/stills/` on Spartan. They are not in git. The plan uses the nine `Gemini_Generated_Image_*.jpeg` named in `plan05.ts` (`S = {...}`) and `CLIP01_still.jpg`.

Previews (`edit/previews/*.jpg`) are named `<shot row>_<lines>_<picture>.jpg`. They are taken at 45 % of each shot.
