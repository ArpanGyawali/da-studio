#!/bin/bash
# Ep04 Hindi narration: VoxCPM2 + hi_expr_6, 20 steps, cfg 2.0 (the creator's 4 Dec settings).
# Two array tasks = two takes (seeds 3007 and 3011) running side by side on two A100s.
# Safe to resubmit: lines already rendered are skipped.
#SBATCH --job-name=ep04_hi_vox
#SBATCH --account=punim0401
#SBATCH --partition=gpu-a100-short
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G
#SBATCH --time=03:00:00
#SBATCH --array=0-1
#SBATCH --output=logs/%x_%A_%a.out

set -eo pipefail
export PYTHONNOUSERSITE=1   # ignore ~/.local packages (an old torch there shadowed the env's)
SEEDS=(3007 3011)
SEED=${SEEDS[$SLURM_ARRAY_TASK_ID]}

ENV=/data/gpfs/projects/punim0406/envs/voxcpm
export HF_HOME=/data/gpfs/projects/punim0406/hf_cache_da
export HF_HUB_OFFLINE=1          # weights were downloaded by setup_env.sh

# use whichever conda this shell has (base env or 'module load Anaconda3')
command -v conda >/dev/null || module load Anaconda3/2022.10
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate "$ENV"
cd "$SLURM_SUBMIT_DIR"
nvidia-smi --query-gpu=name,memory.total --format=csv

python run_voxcpm.py lines "ep04_hi_s${SEED}" refs_vox/hi_expr_6.wav \
  --seed "$SEED" --steps 20 --cfg 2.0 --lines ep04/lines_hi.txt

echo "seed $SEED done: $(ls out/vox/ep04_hi_s${SEED}/*.wav | wc -l) of 161 lines"
