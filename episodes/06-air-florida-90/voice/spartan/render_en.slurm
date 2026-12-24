#!/bin/bash
# Ep06 English narration: VoxCPM2 + the synthetic Kokoro bm_daniel reference, 20 steps, cfg 2.0 (the ep04 settings).
# Array tasks 0-1 = the two takes of every line (seeds 3007, 3011), side by side on two GPUs.
# Tasks 2-3 = two more takes of the nine flat or very short lines only (seeds 3019, 3023), so the flattest clean read can be chosen.
# Run from the kit folder (it holds run_voxcpm.py, refs/ and ep06/):  sbatch render_en.slurm
# Safe to resubmit: takes already rendered are skipped.
#SBATCH --job-name=ep06_en_vox
#SBATCH --account=punim0401
#SBATCH --partition=gpu-a100-short
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G
#SBATCH --time=03:00:00
#SBATCH --array=0-3
#SBATCH --output=logs/%x_%A_%a.out

set -eo pipefail
export PYTHONNOUSERSITE=1   # ignore ~/.local packages (an old torch there shadowed the env's)
SEEDS=(3007 3011 3019 3023)
SEED=${SEEDS[$SLURM_ARRAY_TASK_ID]}
RADIO="c05,c08,c11,t11,f02,f04,f05,w26,r03"

ENV=/data/gpfs/projects/punim0406/envs/voxcpm          # made for ep04 by setup_env.sh
export HF_HOME=/data/gpfs/projects/punim0406/hf_cache_da
export HF_HUB_OFFLINE=1          # the VoxCPM2 weights are already in the cache

# use whichever conda this shell has (base env or 'module load Anaconda3')
command -v conda >/dev/null || module load Anaconda3/2022.10
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate "$ENV"
cd "$SLURM_SUBMIT_DIR"
nvidia-smi --query-gpu=name,memory.total --format=csv

if [ "$SLURM_ARRAY_TASK_ID" -le 1 ]; then
  python run_voxcpm.py lines "ep06_en_s${SEED}" refs/ref_bm_daniel.wav \
    --seed "$SEED" --steps 20 --cfg 2.0 --lines ep06/lines_en_parts.txt
else
  python run_voxcpm.py lines "ep06_en_s${SEED}" refs/ref_bm_daniel.wav \
    --seed "$SEED" --steps 20 --cfg 2.0 --lines ep06/lines_en_parts.txt --only "$RADIO"
fi
echo "seed $SEED done: $(ls out/vox/ep06_en_s${SEED}/*.wav | wc -l) takes"
