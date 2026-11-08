#!/bin/bash
#SBATCH --job-name=da-hi02-gen
#SBATCH --account=punim0401
#SBATCH --partition=gpu-a100
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=24G
#SBATCH --time=03:00:00
#SBATCH --output=/data/gpfs/projects/punim0406/da_dub_hi/ep02/logs/gen_%A_%a.out
set -euo pipefail
export HF_HOME=/data/gpfs/projects/punim0406/hf_cache_da HF_HUB_OFFLINE=1 PYTHONNOUSERSITE=1 PYTHONWARNINGS=ignore PYTHONUNBUFFERED=1 TQDM_DISABLE=1
export SHARD=${SLURM_ARRAY_TASK_ID:-0}/${NSHARD:-1} TAG=${TAG:-main}_${SLURM_ARRAY_TASK_ID:-0}
cd /data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/02-manaslu-2022/dub_hi/full
/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python gen_full.py
