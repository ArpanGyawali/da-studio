#!/bin/bash
# Render the four Shorts (picture only, H.264 CRF 18) on a CPU node, then mux the final mix.
#   cd remotion && sbatch ../episodes/01-everest-1996/shorts/render_shorts.slurm
#SBATCH --job-name=da-shorts
#SBATCH --account=punim0401
#SBATCH --partition=sapphire
#SBATCH --cpus-per-task=32
#SBATCH --mem=64G
#SBATCH --time=02:00:00
#SBATCH --export=NONE,IDS
#SBATCH --output=/data/gpfs/projects/punim0406/da_shorts/logs/render-%j.log
set -euo pipefail
export PATH=/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin:$PATH
export MUTED=1 CONCURRENCY=$(nproc)
echo "node=$(hostname) nproc=$(nproc) node=$(node --version)"
cd /data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/remotion
OUT=/data/gpfs/projects/punim0406/da_shorts/video; mkdir -p $OUT
IDS=${IDS:-"Ep01-Short-1-Rule Ep01-Short-2-Bottles Ep01-Short-3-LeftForDead Ep01-Short-4-Lopsang"}  # sbatch --export=IDS="…" for a subset
for id in $IDS; do
  node scripts/render-shorts.mjs video $id $OUT/${id}_picture.mp4 2>&1 | grep -v "^\s*at "
done
bash ../episodes/01-everest-1996/shorts/mux_shorts.sh
