#!/bin/bash
# Episode 05 cut (Ep05-Episode) on CPU nodes, VIDEO ONLY, in chunks. Submit from remotion/ (outputs on punim0406 only):
#   sbatch --array=0-7 scripts/render-ep05-edit.slurm chunk ARRAY 8 /data/gpfs/projects/punim0406/da_render/ep05_edit/chunks
#   then: bash scripts/concat-ep05.sh          (join, check the frame count; AUDIO=<mix> muxes sound when it exists)
# Needs the links in remotion/public/episodes/05 (flow, voice, edit) to the episode folder; see episodes/05-ba-5390/edit/README.md.
#SBATCH --job-name=da-ep05-cut
#SBATCH --account=punim0401
#SBATCH --partition=sapphire
#SBATCH --cpus-per-task=32
#SBATCH --mem=120G
#SBATCH --time=05:00:00
#SBATCH --output=/data/gpfs/projects/punim0406/da_render/ep05_edit/logs/cut-%A_%a.log
set -euo pipefail
export PATH=/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin:$PATH
export OMP_NUM_THREADS=${SLURM_CPUS_PER_TASK:-32}
export CONCURRENCY=${CONCURRENCY:-6}
cd "${SLURM_SUBMIT_DIR:-.}"
args=("$@")
for i in "${!args[@]}"; do [ "${args[$i]}" = "ARRAY" ] && args[$i]=${SLURM_ARRAY_TASK_ID:-0}; done
echo "node=$(hostname) cpus=$(nproc) concurrency=$CONCURRENCY crf=${CRF:-18} args=${args[*]}"
/usr/bin/time -v node scripts/render-ep05-edit.mjs "${args[@]}" 2>&1 | command grep --line-buffered -v "^\s*at " || true