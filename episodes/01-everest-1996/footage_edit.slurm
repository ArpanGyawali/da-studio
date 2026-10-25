#!/bin/bash
# Grade the Pexels footage, render the FootageLabel overlays, burn them in, write previews.
# Submit from episodes/01-everest-1996/:  sbatch footage_edit.slurm
# Existing outputs are skipped (FORCE=1 redoes). Log: ../../renders/01-everest-1996/footage/slurm-<jobid>.log
#SBATCH --job-name=da-ep01-footage
#SBATCH --account=punim0401
#SBATCH --partition=sapphire
#SBATCH --cpus-per-task=16
#SBATCH --mem=32G
#SBATCH --time=02:00:00
#SBATCH --export=NONE
#SBATCH --output=../../renders/01-everest-1996/footage/slurm-%j.log
set -euo pipefail
export PATH=/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin:$PATH
export OMP_NUM_THREADS=${SLURM_CPUS_PER_TASK:-16}
cd "${SLURM_SUBMIT_DIR:-.}"
df -h /data/gpfs/projects/punim0401 | tail -1
python3 footage_edit.py ${CLIPS_ONLY:-}
(cd ../../remotion && CONCURRENCY=8 node scripts/render-episode.mjs clips FootageLabel)
python3 footage_edit.py --label ${CLIPS_ONLY:-}
python3 footage_edit.py --previews ${CLIPS_ONLY:-}
du -sh ../../renders/01-everest-1996/footage
