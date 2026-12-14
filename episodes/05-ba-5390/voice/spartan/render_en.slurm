#!/bin/bash
# Ep05 English narration: VoxCPM2 + the synthetic Kokoro bm_daniel reference, 20 steps, cfg 2.0 (ep04 settings).
# Array tasks 0-1 = the two takes of every line (seeds 3007, 3011). Tasks 2-3 = two more takes of the five radio
# lines only (seeds 3019, 3023), so the flattest clean read can be chosen for them.
# Submitted by submit.sh from the bulk folder (it copies run_voxcpm.py, the reference and the lines file there).
# Safe to resubmit: takes already rendered are skipped.
#SBATCH --job-name=ep05_en_vox
#SBATCH --account=punim0401
#SBATCH --partition=gpu-h100
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G
#SBATCH --time=02:00:00
#SBATCH --array=0-3
#SBATCH --output=logs/%x_%A_%a.out

set -eo pipefail
export PYTHONNOUSERSITE=1   # ignore ~/.local packages (an old torch there shadowed the env's)
SEEDS=(3007 3011 3019 3023)
SEED=${SEEDS[$SLURM_ARRAY_TASK_ID]}
RADIO="c05,d02,k16,d04,d15"

ENV=/data/gpfs/projects/punim0406/envs/voxcpm
export HF_HOME=/data/gpfs/projects/punim0406/hf_cache_da
export HF_HUB_OFFLINE=1          # weights were downloaded by scripts/voxcpm/spartan/setup_env.sh

command -v conda >/dev/null || module load Anaconda3/2022.10
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate "$ENV"
cd "$SLURM_SUBMIT_DIR"
nvidia-smi --query-gpu=name,memory.total --format=csv

if [ "$SLURM_ARRAY_TASK_ID" -le 1 ]; then
  python run_voxcpm.py lines "ep05_en_s${SEED}" ref_bm_daniel.wav \
    --seed "$SEED" --steps 20 --cfg 2.0 --lines lines_en_parts.txt
  want=$(grep -c '|' lines_en_parts.txt)
else
  python run_voxcpm.py lines "ep05_en_s${SEED}" ref_bm_daniel.wav \
    --seed "$SEED" --steps 20 --cfg 2.0 --lines lines_en_parts.txt --only "$RADIO"
  want=5
fi
have=$(ls out/vox/ep05_en_s${SEED}/*.wav | wc -l)
echo "seed $SEED done: $have of $want takes"
[ "$have" -eq "$want" ]
