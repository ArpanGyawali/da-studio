#!/bin/bash
#SBATCH --job-name=da-ep02-capwords
#SBATCH --account=punim0401
#SBATCH --partition=sapphire
#SBATCH --cpus-per-task=8
#SBATCH --mem=8G
#SBATCH --time=01:00:00
#SBATCH --export=NONE
#SBATCH --output=logs/capwords_%j.out
set -euo pipefail
cd "${SLURM_SUBMIT_DIR:-.}"
export OMP_NUM_THREADS=${SLURM_CPUS_PER_TASK:-8} HF_HUB_OFFLINE=1 HOME=/home/$USER
/data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/bin/python master_words.py "$@"
