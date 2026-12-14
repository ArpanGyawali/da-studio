# Ep05 English narration on Spartan: what to run

Same method as episode 04: VoxCPM2, the synthetic bm_daniel reference voice, 20 steps, cfg 2.0, two takes of every
line (seeds 3007 and 3011), the better take picked by a word check and then by liveliness, every take trimmed, joined
with the pause plan (`pauses.csv`). The five radio lines get two extra takes and the flattest clean one is used.

Nothing was rendered on the laptop. No GPU work has been done yet.

## Steps

1. **Log in to Spartan and update the repo.**
   ```bash
   cd <your clone of da-studio on Spartan>
   git pull
   ```

2. **One time only: make the small environment for the take-picking step** (login node, needs internet, 5–10 min).
   ```bash
   bash episodes/05-ba-5390/voice/spartan/setup_pick_env.sh
   ```
   It must end with `Setup done.` It creates `/data/gpfs/projects/punim0406/envs/da_pick` and downloads the Whisper
   model used for the word check. It does not touch the voice environment.

3. **Check the voice environment from episode 04 is still there.**
   ```bash
   ls /data/gpfs/projects/punim0406/envs/voxcpm/bin/python
   ```
   If that file is missing, run `bash scripts/voxcpm/spartan/setup_env.sh` once (login node, 15–20 min).

4. **Submit.** One command submits the render and the pick-and-join job that follows it.
   ```bash
   bash episodes/05-ba-5390/voice/spartan/submit.sh
   ```
   It uses the `gpu-h100` partition. If that queue is full: `PARTITION=gpu-a100-short bash episodes/05-ba-5390/voice/spartan/submit.sh`

5. **Wait.** Check with `squeue -u $USER`. On an H100 the render took minutes for episode 04; the pick job then takes
   about 15–30 minutes on CPU. Logs: `/data/gpfs/projects/punim0406/da_render/ep05/voice/logs/`.
   If a render task failed or timed out, run step 4 again: only the missing takes are rendered.

6. **Read the result.** The end of the pick job's log (`logs/ep05_en_pick_<job>.out`) prints the total length and the
   lines where every take has word errors. The same list is in `episodes/05-ba-5390/voice/pick_report_en_v1.txt`.

7. **Send the small files back through git** (timelines and the pick report; no audio).
   ```bash
   git add episodes/05-ba-5390/voice/timeline_en_v1*.csv episodes/05-ba-5390/voice/picks_en_v1.csv \
           episodes/05-ba-5390/voice/takes_en_v1.csv episodes/05-ba-5390/voice/pick_report_en_v1.txt
   git commit -m "ep05: English narration v1 timelines and pick report (Spartan)"
   git push
   ```

8. **Copy the audio to the laptop** (audio is never committed). From the laptop, in PowerShell:
   ```powershell
   scp "<username>@spartan.hpc.unimelb.edu.au:/data/gpfs/projects/punim0406/da_render/ep05/voice/ep05_en_v1*.wav" "E:\Arpan_yt_extra\da-studio\episodes\05-ba-5390\voice\"
   ```
   To re-do single lines later on the laptop you also need the picked takes: copy the folder
   `/data/gpfs/projects/punim0406/da_render/ep05/voice/out/picks/ep05_en_v1/` the same way (`scp -r`).

## What comes out

| File | Where | What |
| --- | --- | --- |
| `ep05_en_v1.wav` | bulk folder | **the track to use**: the v4 lines (k20, k21, k22, k20x, a11), verified against S15 on 15 Dec 2026 |
| `ep05_en_v1_fallback.wav` | bulk folder | spare only: the same with the fallback lines (k20f, k21f, k22f, a11f) |
| `timeline_en_v1.csv` | `voice/` in the repo | `id,start,end,gap_after` for every line (v4 track) |
| `timeline_en_v1_fallback.csv` | `voice/` | the same for the fallback track (identical times up to k19) |
| `timeline_en_v1.parts.csv` | `voice/` | the five lines recorded in two parts, part by part |
| `picks_en_v1.csv`, `takes_en_v1.csv` | `voice/` | which take was chosen; the word check of every take |
| `pick_report_en_v1.txt` | `voice/` | lines where every take has word errors: listen to these first |
| `out/picks/ep05_en_v1/z01.wav` | bulk folder | the closing subscribe line as its own take (it is also the last line of both tracks, 3.6 s after the question) |
| all takes, trimmed takes, picks | bulk folder `out/vox`, `out/clean`, `out/picks` | keep until the episode is published |

Bulk folder: `/data/gpfs/projects/punim0406/da_render/ep05/voice/`.

## After a pause change (no GPU)

Edit the `proposed` cell in `pauses.csv`, pull on Spartan, then:
```bash
cd /data/gpfs/projects/punim0406/da_render/ep05/voice
sbatch --export=ALL,REPO=<your clone>,BULK=$PWD,ASSEMBLE_ONLY=1 <your clone>/episodes/05-ba-5390/voice/spartan/pick_assemble.slurm
```
The same join also runs on the laptop in seconds once the picked takes are there:
`python -I voice\assemble_ep05.py <picks folder> voice\ep05_en_v1.wav --variant v4`.

## What could not be checked from the laptop (not guessed)

1. **Where the repo is cloned on Spartan.** The docs do not say. `submit.sh` finds the repo from its own location, so
   it works from any clone.
2. **Whether `git push` works from Spartan** (credentials). If not, skip step 7 and copy the six small files with `scp`
   as in step 8, then commit them from the laptop.
3. **Whether `/data/gpfs/projects/punim0406/envs/voxcpm` and the VoxCPM2 weights in `hf_cache_da` still exist.**
   Step 3 checks the environment; the render job stops at once with a clear error if the weights are gone
   (then run `scripts/voxcpm/spartan/setup_env.sh`).
4. **The `gpu-h100` partition under account `punim0401` and its time limit.** Taken from `CLAUDE.md` and
   `scripts/voxcpm/README.md`; the job asks for 2 hours. The CPU partition `sapphire` comes from episode 04's
   `episode.yaml`.
5. **The take-picking environment is new.** Episode 04 picked its takes on the laptop; no Spartan environment with
   faster-whisper and librosa is recorded in the repo, so step 2 makes one. It installs the current versions (not
   pinned); the scripts were run on the laptop only with made-up audio, not on Spartan.
6. **Your Spartan user name** for `scp`.

## Not included

The Hindi track, the mix and the edit.
