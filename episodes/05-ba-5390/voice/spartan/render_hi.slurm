#!/bin/bash
# Ep05 Hindi narration: VoxCPM2 + hi_expr_6 (designed synthetic voice), 20 steps, cfg 2.0 (the ep04 Hindi settings).
# Two array tasks = two takes (seeds 3007 and 3011) running side by side on two GPUs.
# Run from the kit folder (it holds run_voxcpm.py, refs_vox/ and ep05/):  sbatch render_hi.slurm
# Safe to resubmit: lines already rendered are skipped.
#SBATCH --job-name=ep05_hi_vox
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

# Same environment lines as render_en.slurm: if you changed them for the English run, make the same change here.
ENV=/data/gpfs/projects/punim0406/envs/voxcpm
export HF_HOME=/data/gpfs/projects/punim0406/hf_cache_da
export HF_HUB_OFFLINE=1          # the VoxCPM2 weights are already in the cache

# use whichever conda this shell has (base env or 'module load Anaconda3')
command -v conda >/dev/null || module load Anaconda3/2022.10
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate "$ENV"
cd "$SLURM_SUBMIT_DIR"
nvidia-smi --query-gpu=name,memory.total --format=csv

python run_voxcpm.py lines "ep05_hi_s${SEED}" refs_vox/hi_expr_6.wav \
  --seed "$SEED" --steps 20 --cfg 2.0 --lines ep05/lines_hi.txt

echo "seed $SEED done: $(ls out/vox/ep05_hi_s${SEED}/*.wav | wc -l) takes"
