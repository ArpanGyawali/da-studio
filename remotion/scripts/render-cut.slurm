#!/bin/bash
# Render the episode cut (or a part) on a CPU node. Submit from remotion/:
#   sbatch scripts/render-cut.slurm range 0 120 ../renders/01-everest-1996/cut/watchcheck_0-120.mp4
#   sbatch --array=0-5 scripts/render-cut.slurm chunk ARRAY 6 ../renders/01-everest-1996/cut/chunks
#   then: bash scripts/concat-cut.sh            (lossless join + AAC 320k from the WAV)
# "ARRAY" is replaced by the Slurm array index. Log: ../renders/01-everest-1996/cut/logs/
#SBATCH --job-name=da-ep01-cut
#SBATCH --account=punim0401
#SBATCH --partition=sapphire
#SBATCH --cpus-per-task=32
#SBATCH --mem=64G
#SBATCH --time=04:00:00
#SBATCH --export=NONE
#SBATCH --output=../renders/01-everest-1996/cut/logs/cut-%A_%a.log
set -euo pipefail
export PATH=/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin:$PATH
export OMP_NUM_THREADS=${SLURM_CPUS_PER_TASK:-32}
export CONCURRENCY=${CONCURRENCY:-$OMP_NUM_THREADS}
cd "${SLURM_SUBMIT_DIR:-.}"
args=("$@")
for i in "${!args[@]}"; do [ "${args[$i]}" = "ARRAY" ] && args[$i]=${SLURM_ARRAY_TASK_ID:-0}; done
echo "node=$(hostname) cpus=$(nproc) concurrency=$CONCURRENCY args=${args[*]}"
df -h /data/gpfs/projects/punim0401 | tail -1
/usr/bin/time -v node scripts/render-cut.mjs "${args[@]}" 2>&1 | grep --line-buffered -v "^\s*at "
