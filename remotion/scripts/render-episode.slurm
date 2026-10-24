#!/bin/bash
# Render the Episode 01 clip set on a CPU node. Submit from remotion/:
#   sbatch scripts/render-episode.slurm
# Already-rendered files are skipped (FORCE=1 to redo). Log: ../renders/01-everest-1996/slurm-<jobid>.log
#SBATCH --job-name=da-ep01-render
#SBATCH --account=punim0401
#SBATCH --partition=sapphire
#SBATCH --cpus-per-task=16
#SBATCH --mem=32G
#SBATCH --time=02:00:00
#SBATCH --export=NONE
#SBATCH --output=../renders/01-everest-1996/slurm-%j.log
set -euo pipefail
export PATH=/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin:$PATH
# nproc (which Remotion uses for its concurrency limit) honours OMP_NUM_THREADS.
export OMP_NUM_THREADS=${SLURM_CPUS_PER_TASK:-16}
cd "${SLURM_SUBMIT_DIR:-.}"
echo "nproc=$(nproc) node=$(node -e 'console.log(require("os").availableParallelism(), require("os").cpus().length)')"
df -h /data/gpfs/projects/punim0401 | tail -1
CONCURRENCY=${CONCURRENCY:-12} node scripts/render-episode.mjs clips ${FILTER:-}
df -h /data/gpfs/projects/punim0401 | tail -1
du -sh ../renders/01-everest-1996
