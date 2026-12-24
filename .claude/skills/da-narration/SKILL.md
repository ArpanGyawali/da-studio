---
name: da-narration
description: Turn a final, fact-checked Decision Altitude script into the English narration track - recording copy, pause plan, Spartan render kit, take picking, assembly and the timeline the edit is cut to. Use when the creator says to record, render, re-render or fix narration lines for an episode, or asks for the Spartan steps.
---

# Decision Altitude: English narration

The routine worked out on episode 05 (`episodes/05-ba-5390/`, Dec 2026). Voice, settings and tone rules are in
`CLAUDE.md` ("Narration", "Where this runs") and `docs/production_playbook.md` ("Pauses"); do not restate or re-decide
them. All paths below are ep05's: copy the scripts into the new episode's `voice/` and adapt the marked parts.

## What is settled (do not ask again)

- **The creator runs the full render on Spartan themselves.** Claude builds a self-contained kit folder and gives
  numbered commands. Never start a full render on the laptop GPU.
- VoxCPM2, reference `scripts/voxcpm/refs/ref_bm_daniel.wav`, 20 steps, cfg 2.0, seeds **3007 and 3011** for every
  line; lines spoken as radio calls get seeds **3019 and 3023** as well, so the flattest clean take can be chosen.
- Spartan: ssh alias `gagan-spartan`; project path `/data/projects/punim0406/std/da/da_render/epNN/`; env and cache
  lines as in `voice/spartan/render_en.slurm` (copy them, do not invent).
- Laptop tools: Python `E:\Arpan_yt_std\tools\third_party\voice_env\Scripts\python.exe -I`; VoxCPM env
  `E:\Arpan_yt_extra\Decision Altitude\voice_tests\envs\voxcpm`; takes live in
  `E:\Arpan_yt_extra\Decision Altitude\voice_tests\out\{vox,clean,picks}`, never in the repo. Audio is never committed.
- Numbers, years, times and flight numbers are written as words in the lines file (a flight number digit by digit);
  the on-screen form is separate.
- The assembled track's **timeline csv is the edit's source of truth**; `shots.md` times are estimates until then.

## Inputs

- `script.md` with no `[VERIFY]` left and `factcheck.md` saying "ready to record" (fact-check skill).
- `shots.md` (read only, to check each pause against the picture).
- The creator's approval of every narration line's wording, including spare variants.

## Order of work

1. **Recording copy.** Copy `voice/build_copy.py`; adapt `RESPELL` (names the voice misreads), `RADIO` (radio-call
   ids) and `FALLBACK` (spare variants of disputed lines). Run it: it writes `lines.csv`, `recording_copy.md`,
   `lines_en.txt` (one row per id) and `lines_en_parts.txt` (the TTS input; a line with a pause inside is split into
   `id.1`, `id.2`). It must print no "DIGITS LEFT".
2. **Pause plan.** `pauses.csv` (`id,where,current,proposed,on_screen,verdict`) and `PAUSE_REVIEW.md`: every
   BEAT/HOLD/PAUSE checked against what `shots.md` shows during it. Gap rules are in the playbook.
3. **Dry run.** `voice/assemble_ep05.py PICKS OUT.wav --variant v4|fallback` on made-up audio, to prove ids, parts
   and pauses line up. Its length is not a real length: say so.
4. **Kit.** `voice/spartan/render_en.slurm`, `check_and_pack.sh`, `make_kit.ps1` →
   `E:\Arpan_yt_extra\Decision Altitude\spartan_en_epNN\` (run_voxcpm.py, lines, reference, slurm, logs/, README).
   Shell files must be LF, UTF-8 without BOM. Steps go in `SPARTAN_NARRATION.md` (ep05's is the template):
   ```
   scp -r "E:\Arpan_yt_extra\Decision Altitude\spartan_en_epNN" gagan-spartan:/data/projects/punim0406/std/da/da_render/epNN/
   ssh gagan-spartan ; cd .../spartan_en_epNN ; sed -i 's/\r$//' *.sh *.slurm ; mkdir -p logs ; sbatch render_en.slurm
   bash check_and_pack.sh          # must print N of N lines for each seed
   scp gagan-spartan:/data/projects/punim0406/std/da/da_render/epNN/spartan_en_epNN/epNN_en_takes.tar.gz "E:\Arpan_yt_extra\Decision Altitude\voice_tests\out\vox"
   ```
   The scp-back destination must not end with a backslash before the closing quote.
5. **When the takes are back:** `tar -xzf` into `out\vox`; `scripts\voxcpm\clean_lines.py IN OUT --max-pause 0.35`
   per seed folder; check `nvidia-smi` (GPU free → `DEVICE=cuda`, else `cpu`); then
   `voice/pick_ep05.py lines_en_parts.txt PICKS_DIR CLEAN_s3007 CLEAN_s3011 [CLEAN_s3019 CLEAN_s3023]`.
   It picks by word errors first, then the livelier take (larger pitch spread); radio lines: flattest, then lower.
6. **Assemble** both variants; move the outputs to `voice/timeline_en_v1.csv`, `timeline_en_v1.parts.csv`,
   `timeline_en_v1_fallback.csv`, and copy `picks_en_v1.csv`, `takes_en_v1.csv`, `pick_report_en_v1.txt`.
7. **Report** in `voice/NARRATION_EN_V1.md`: length, words per minute (overall and while speaking), lines where every
   take is poor, rejected takes, radio picks, pause plan vs the real timeline, chapter start times. Commit the csv
   and md files, push.
8. **Single-line fixes** (a few lines only) run on the laptop: `nvidia-smi` first, then `voice/render_en.ps1 -Only
   "id,id"`. Expect 2 to 8 minutes a line on the 6 GB GPU; run it in the background. Re-pick, re-assemble, and bump
   the version if the timeline moved (the edit and the Hindi fit both depend on it).

## Checks before handing over

- Every part has a take; `pick_report` lists no part where all takes have word errors, or each one is explained.
- Both variants assemble; the last line is the swappable subscribe line.
- Nothing in `pauses.csv` stopped fitting; the cold open still ends inside its target.
- Tell the creator what to **listen to first**: one-word lines, radio lines, the fastest lines (words per minute per
  part), and any hand-picked take. State plainly that nobody has listened yet.

## What went wrong before (check for it)

- The word check flagged 8 good lines for spellings it did not know (tonnes/tons, One-Eleven/111, onto, km, an
  apostrophe). Fix the checker's `SAME` map and `norm()`, re-run; never reject a take for spelling.
- A one-word line came back as a completely different sentence on one seed. One-word lines are the model's weak spot.
- The rule's radio pick was the flattest but rushed; an unhurried take was chosen by hand and logged as `MANUAL`.
- Swapping one take moved every later time by 0.4 s: captions and fits built before the swap were stale.
- Inline `python -c` with quotes breaks in PowerShell; write a script file. Never read-modify-write UTF-8 with
  `Get-Content -Raw`. git prints warnings that look like a failed exit; confirm with `git status -sb`.
- A first design that ran picking on Spartan was thrown away: Spartan only renders; the laptop picks and joins.

## Ask the creator when

- Any narration wording would change, including a respelling that changes how a name sounds.
- Every take of a line is poor after extra seeds (re-word or accept).
- The laptop GPU is busy and a fix cannot wait.
