# Ep05 English narration on Spartan: exact steps

Done the same way as episode 04's Spartan render: a small self-contained kit folder is copied to Spartan, one job
renders every line, the takes come back to the laptop as one file, and the laptop trims, picks and joins them.

Voice: VoxCPM2 with the synthetic bm_daniel reference, 20 steps, cfg 2.0, two takes of every line (seeds 3007 and
3011). The five radio lines get two extra takes (seeds 3019 and 3023) so the flattest clean read can be chosen.
It uses the VoxCPM2 environment and weights already on Spartan from episode 04 (`punim0406/envs/voxcpm`,
`punim0406/hf_cache_da`). Nothing new is installed.

## The kit

On the laptop: `E:\Arpan_yt_extra\Decision Altitude\spartan_en_ep05\` (built from this repo; rebuild it with
`voice\spartan\make_kit.ps1` after any wording change).

| File | What it is |
| --- | --- |
| `run_voxcpm.py` | the render script (same as ep04) |
| `ep05/lines_en_parts.txt` | the 156 pieces to record (151 lines; five lines are recorded in two parts) |
| `refs/ref_bm_daniel.wav` | the synthetic narrator reference (no real person) |
| `render_en.slurm` | the GPU job: 4 tasks = seeds 3007 and 3011 for every line, 3019 and 3023 for the radio lines |
| `check_and_pack.sh` | checks every take exists and packs them into one `.tar.gz` |
| `logs/` | Slurm writes the job logs here |

## Step 1 · Copy the kit to Spartan (PowerShell on the laptop)

Replace `USERNAME` with your Spartan username.

```powershell
ssh USERNAME@spartan.hpc.unimelb.edu.au "mkdir -p /data/gpfs/projects/punim0406/da_render/ep05"
```

```powershell
scp -r "E:\Arpan_yt_extra\Decision Altitude\spartan_en_ep05" USERNAME@spartan.hpc.unimelb.edu.au:/data/gpfs/projects/punim0406/da_render/ep05/
```

## Step 2 · Start the render (on Spartan)

```bash
ssh USERNAME@spartan.hpc.unimelb.edu.au
cd /data/gpfs/projects/punim0406/da_render/ep05/spartan_en_ep05
sed -i 's/\r$//' *.sh *.slurm          # in case Windows line endings came along
mkdir -p logs
sbatch render_en.slurm
```

To use an H100 instead of an A100 (same environment): `sbatch --partition=gpu-h100 render_en.slurm`.
Take whichever queue starts sooner (`squeue -p gpu-h100 | wc -l`, `squeue -p gpu-a100-short | wc -l`).

## Step 3 · Watch it

```bash
squeue -u $USER                          # shows ep05_en_vox_0 to _3 while they run
tail -f logs/ep05_en_vox_*_0.out         # one line per rendered piece, e.g. "c05 9s"  (Ctrl+C to stop watching)
```

Episode 04 (161 lines, two takes) took roughly 30–60 min on two A100s, minutes on an H100. If a task stops early
(time limit, node failure), run `sbatch render_en.slurm` again: pieces already rendered are skipped.

## Step 4 · Check and pack (on Spartan)

```bash
bash check_and_pack.sh
```

You should see `seed 3007: 156 of 156 takes`, the same for 3011, `5 of 5` for 3019 and 3023, and
`Packed: .../ep05_en_takes.tar.gz` (about 100–150 MB).

## Step 5 · Bring it back (PowerShell on the laptop)

```powershell
scp USERNAME@spartan.hpc.unimelb.edu.au:/data/gpfs/projects/punim0406/da_render/ep05/spartan_en_ep05/ep05_en_takes.tar.gz "E:\Arpan_yt_extra\Decision Altitude\voice_tests\out\vox\"
```

## Step 6 · Tell Claude it is there

On the laptop Claude then unpacks it, trims every take (`clean_lines.py --max-pause 0.35`), picks the better take of
each line (`voice/pick_ep05.py`: word check, then liveliness; the flattest clean take for the radio lines), joins them
with the pause plan (`voice/assemble_ep05.py` + `pauses.csv`) and reports the measured length and any line where every
take is poor. This is how episode 04 was finished too. It needs no long GPU job.

## What comes out (after step 6)

| File | Where | What |
| --- | --- | --- |
| `ep05_en_v1.wav` | `voice/` on the laptop (not committed) | **the track to use**: the v4 lines, verified against S15 on 15 Dec 2026 |
| `ep05_en_v1_fallback.wav` | `voice/` (not committed) | spare only: the same with the fallback lines (k20f, k21f, k22f, a11f) |
| `timeline_en_v1.csv` | `voice/` in the repo | `id,start,end,gap_after` for every line |
| `timeline_en_v1_fallback.csv`, `timeline_en_v1.parts.csv` | `voice/` | the spare track; the two-part lines part by part |
| `picks_en_v1.csv`, `takes_en_v1.csv`, `pick_report_en_v1.txt` | `voice/` | the chosen takes; the word check of every take; lines to listen to first |

z01 (the subscribe line) is the last line of both tracks and also exists as its own take, so it can be moved or dropped.

## If something goes wrong

| Symptom | Fix |
| --- | --- |
| `sbatch: error: invalid partition` or account error | try `--partition=gpu-a100` or `--partition=gpu-h100` |
| `conda activate` fails or `No module named voxcpm` | the ep04 environment is gone: copy `scripts/voxcpm/spartan/setup_env.sh` from the repo into the kit folder and run `bash setup_env.sh` on a login node (15–20 min), then `sbatch render_en.slurm` |
| `LocalEntryNotFoundError` / tries to download | the VoxCPM2 weights are not in `hf_cache_da`: same fix as above |
| `ValueError: not enough values to unpack` | a line in `lines_en_parts.txt` lost its `id|text` form |
| `$'\r': command not found` | rerun the `sed -i 's/\r$//'` line from step 2 |

## Not known from the laptop

- Your Spartan username (the `USERNAME` in the commands).
- Whether `punim0406/envs/voxcpm` is still in place: you said VoxCPM2 is on Spartan, and the job uses exactly the
  path episode 04 used. If it has moved, change the `ENV=` line in `render_en.slurm`.
- The job file has run on Spartan only in its episode 04 form (Hindi); the ep05 changes are the line file, the
  reference voice, and the two extra radio seeds.

## Not included

The Hindi track, the mix and the edit.
