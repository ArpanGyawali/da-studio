# VoxCPM2 narration pipeline (from ep04, 4 Dec 2026)

English and Hindi narration for the channel (rules: CLAUDE.md "Narration", "Pauses", "Where this runs").

| Step | Script | Where | GPU? |
| --- | --- | --- | --- |
| 1. Render every line, 2 seeds | `run_voxcpm.py lines NAME REF --seed S --steps 20 --cfg 2.0 --lines LINES.txt [--only id,id]` | Spartan (`spartan/render_hi.slurm`, adapt NAME/REF/LINES) or the laptop for a few lines | yes |
| 2. Trim each take | `clean_lines.py IN_DIR OUT_DIR --max-pause 0.35` | anywhere | no |
| 3. Pick the better take per line | `pick_takes.py LINES.txt OUT DIR1 DIR2` (env `LANG_PICK=hi` for Hindi, `DEVICE=cpu` if the GPU is busy) | anywhere | optional |
| 4. Assemble with the pause plan | `assemble_episode.py LINES.txt PICKS_DIR pauses.csv OUT.wav --column proposed --default 0.6` → OUT.wav + OUT.timeline.csv | anywhere | no |
| 5. Fit the Hindi onto the English timing | `fit_dub.py EN.timeline.csv EN.wav HI_PICKS_DIR HI_OUT.wav` → HI_OUT.fit.csv lists lines to SHORTEN | anywhere | no |

Helpers: `inner_pauses.py LINE_DIR` lists the silences inside each take.

- **References** (`refs/`, synthetic voices only, never a real person): `ref_bm_daniel.wav` (English, Kokoro bm_daniel),
  `hi_expr_6.wav` (Hindi, designed from a text description by VoxCPM2).
- **Lines files**: `id|text`, one line per narration id, `#` comments; respellings already applied (episode.yaml
  `respell`); Hindi numbers as words. ep04: `episodes/04-koepcke-lansa-508/voice/` (lines_en.txt, lines_hi.txt).
- **Output** goes to `out/vox/NAME/` next to `run_voxcpm.py`: run it from a copy in the episode's bulk folder
  (`punim0406/da_render/epNN/`), not inside the repo (`scripts/voxcpm/out/` is gitignored).
- **Spartan** (`spartan/`): `setup_env.sh` once (conda env `punim0406/envs/voxcpm`, torch 2.8 cu126, voxcpm 2.0.3,
  weights to `hf_cache_da`), then `sbatch --partition=gpu-h100 render_hi.slurm`, then `check_and_pack.sh`. ep04
  Hindi: 161 lines x 2 seeds in minutes on an H100 (the laptop needs ~7 h).
- Step 3 uses `scripts/voice_spread.py` (pitch spread) and faster-whisper (medium.en / medium).
