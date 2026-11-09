#!/bin/bash
# GPU takes for the Shorts' NEW lines, then (CPU, same job) tempo + fx + prosody (post_new.py) and the word check (check_new.py).
#SBATCH --job-name=da-ep02-shortsvoice
#SBATCH --account=punim0401
#SBATCH --partition=gpu-a100,gpu-l40s,gpu-h100
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=32G
#SBATCH --time=01:00:00
#SBATCH --output=/data/gpfs/projects/punim0406/da_shorts/ep02/voice/logs/gen_%j.out
set -euo pipefail
WAP=/data/gpfs/projects/punim0401/Arpan/wap-std
export HF_HOME=$WAP/envs/hf_cache HF_HUB_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1 PYTHONNOUSERSITE=1
export PYTHONUNBUFFERED=1 TQDM_DISABLE=1 PYTHONWARNINGS=ignore NUMBA_CACHE_DIR=/tmp/numba_$$
cd /data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/02-manaslu-2022/shorts/voice
echo "job ${SLURM_JOB_ID:-local} on $(hostname) at $(date -Is)"
$WAP/envs/chatterbox/bin/python gen_new.py "${1:-}"
$WAP/envs/chatterbox/bin/python post_new.py
env -u HF_HOME OMP_NUM_THREADS=8 $WAP/wap-studio/.venv/bin/python check_new.py
