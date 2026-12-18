# Ep05 Hindi narration on Spartan: exact steps

Same method as episode 04's Hindi: VoxCPM2 with the designed synthetic Hindi voice hi_expr_6, 20 steps, cfg 2.0,
two takes of every line (seeds 3007 and 3011). The laptop then trims, picks the better take of each line and fits the
Hindi onto the English timing. Same environment as the English run; nothing new is installed.

Text: `voice/lines_hi.txt`, 151 lines (the 4 spare fallback lines k20f, k21f, k22f and a11f are among them).
Approved by the creator; the 23 lines touched in the
quality pass of 18 Dec are listed in `voice/HINDI_QUALITY_PASS.md`.

## The kit

On the laptop: `E:\Arpan_yt_extra\Decision Altitude\spartan_hi_ep05\` (rebuild with `voice\spartan\make_kit_hi.ps1`
after any wording change).

| File | What it is |
| --- | --- |
| `run_voxcpm.py` | the render script (same as English) |
| `ep05/lines_hi.txt` | the 151 Hindi lines |
| `refs_vox/hi_expr_6.wav` | the synthetic Hindi narrator reference (designed voice, no real person) |
| `render_hi.slurm` | the GPU job: 2 tasks = seeds 3007 and 3011 |
| `check_and_pack.sh` | checks every line exists and packs the takes into one `.tar.gz` |
| `logs/` | Slurm writes the job logs here |

## Step 1 · Copy the kit to Spartan (PowerShell on the laptop)

```powershell
scp -r "E:\Arpan_yt_extra\Decision Altitude\spartan_hi_ep05" gagan-spartan:/data/projects/punim0406/std/da/da_render/ep05/
```

## Step 2 · Start the render (on Spartan)

```bash
ssh gagan-spartan
cd /data/projects/punim0406/std/da/da_render/ep05/spartan_hi_ep05
sed -i 's/\r$//' *.sh *.slurm
mkdir -p logs
sbatch render_hi.slurm
```

For an H100 instead of an A100: `sbatch --partition=gpu-h100 render_hi.slurm`.

## Step 3 · Watch it

```bash
squeue -u $USER
tail -f logs/ep05_hi_vox_*_0.out
```

If a task stops early, run `sbatch render_hi.slurm` again: lines already rendered are skipped.

## Step 4 · Check and pack (on Spartan, when both tasks are done)

```bash
bash check_and_pack.sh
```

You should see `seed 3007: 151 of 151 lines`, the same for 3011, and `Packed: .../ep05_hi_takes.tar.gz`.

## Step 5 · Bring it back (PowerShell on the laptop)

```powershell
scp gagan-spartan:/data/projects/punim0406/std/da/da_render/ep05/spartan_hi_ep05/ep05_hi_takes.tar.gz "E:\Arpan_yt_extra\Decision Altitude\voice_tests\out\vox"
```

## Step 6 · Tell Claude it is there

On the laptop Claude unpacks it, trims every take, picks the better take per line with the Hindi word check
(`scripts/voxcpm/pick_takes.py`, `LANG_PICK=hi`), and fits the Hindi onto the English timeline
(`scripts/voxcpm/fit_dub.py`: each Hindi line starts with its English line, sped up at most 10 %). Any line still too
long comes back to you as a shorter wording to approve, then only those lines are re-rendered. The fit needs the
finished English track first.

## If something goes wrong

| Symptom | Fix |
| --- | --- |
| the job fails at `conda activate` or cannot find the model | `render_hi.slurm` uses the same `ENV=` and `HF_HOME=` lines as `render_en.slurm`. If you had to change them for the English run, make the same change here |
| `sbatch: error: invalid partition` or account error | try `--partition=gpu-a100` or `--partition=gpu-h100` |
| `ValueError: not enough values to unpack` | a line in `lines_hi.txt` lost its `id|text` form |
| `$'\r': command not found` | rerun the `sed -i 's/\r$//'` line from step 2 |

## Not included

The fit to the English timing, the mix and the edit (laptop, after the takes are back).
