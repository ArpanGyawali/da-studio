#!/bin/bash
# Episode 02 cut on a CPU node. Submit from remotion/ (outputs on punim0406 only):
#   sbatch --export=ALL,CRF=23 --array=0-7 scripts/render-ep02-cut.slurm chunk ARRAY 8 /data/gpfs/projects/punim0406/da_render/ep02_edit/chunks
#   sbatch scripts/render-ep02-cut.slurm range 0 40 /data/gpfs/projects/punim0406/da_render/ep02_edit/hero_coldopen.mp4
#   then: SCALE_OUT=960 AUDIO=<mix> bash scripts/concat-ep02.sh   (join + narration/mix as AAC; deletes the chunks after a verified join)
#SBATCH --job-name=da-ep02-cut
#SBATCH --account=punim0401
#SBATCH --partition=sapphire
#SBATCH --cpus-per-task=32
#SBATCH --mem=64G
#SBATCH --time=04:00:00
#SBATCH --output=/data/gpfs/projects/punim0406/da_render/ep02_edit/logs/cut-%A_%a.log
set -euo pipefail
export PATH=/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin:$PATH
export OMP_NUM_THREADS=${SLURM_CPUS_PER_TASK:-32}
export CONCURRENCY=${CONCURRENCY:-16}
cd "${SLURM_SUBMIT_DIR:-.}"
args=("$@")
for i in "${!args[@]}"; do [ "${args[$i]}" = "ARRAY" ] && args[$i]=${SLURM_ARRAY_TASK_ID:-0}; done
echo "node=$(hostname) cpus=$(nproc) concurrency=$CONCURRENCY scale=${SCALE:-1} crf=${CRF:-17} args=${args[*]}"
/usr/bin/time -v node scripts/render-ep02-cut.mjs "${args[@]}" 2>&1 | command grep --line-buffered -v "^\s*at " || true
