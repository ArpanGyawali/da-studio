#!/bin/bash
# Render the episode 02 Shorts (picture only, H.264 CRF 18) on a CPU node, then mux the final mix (mux_shorts.sh).
#   cd remotion && sbatch ../episodes/02-manaslu-2022/shorts/render_shorts.slurm      (IDS="Ep02-Short-1-SheSaidNo ..." for a subset)
#SBATCH --job-name=da-shorts02
#SBATCH --account=punim0401
#SBATCH --partition=sapphire
#SBATCH --cpus-per-task=24
#SBATCH --mem=64G
#SBATCH --time=02:00:00
#SBATCH --export=NONE,IDS,CONCURRENCY
#SBATCH --output=/data/gpfs/projects/punim0406/da_shorts/ep02/logs/render-%j.log
set -euo pipefail
export PATH=/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin:$PATH
export MUTED=1 CONCURRENCY=${CONCURRENCY:-1}   # Remotion sees 1 core on these nodes; run one job per Short in parallel
echo "node=$(hostname) nproc=$(nproc)"
cd /data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/remotion
OUT=/data/gpfs/projects/punim0406/da_shorts/ep02/video; mkdir -p $OUT
IDS=${IDS:-"Ep02-Short-1-SheSaidNo Ep02-Short-2-SixMetres Ep02-Short-3-SameHour Ep02-Short-4-SmilingBuddha Ep02-Short-5-TwoWays"}
for id in $IDS; do
  # CLI render: progress goes to the log unbuffered; a frame that stalls fails after 60 s; the whole Short after 50 min
  timeout 50m npx remotion render src/index.ts $id $OUT/${id}_picture.mp4 --muted --concurrency=${CONCURRENCY} \
      --codec=h264 --crf=18 --x264-preset=slow --color-space=bt709 --pixel-format=yuv420p --image-format=jpeg \
      --jpeg-quality=92 --timeout=60000 --log=info 2>&1 | tr '\r' '\n' | grep -E "Rendered [0-9]+0/|Error|error|Encoded" || true
done
IDS="$IDS" bash ../episodes/02-manaslu-2022/shorts/mux_shorts.sh
