#!/bin/bash
#SBATCH --job-name=da-hi-B
#SBATCH --account=punim0401
#SBATCH --partition=gpu-a100-short
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=24G
#SBATCH --time=01:00:00
#SBATCH --output=/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/dub_hi/pilot/logs/genB_%j.out
set -euo pipefail
export HF_HOME=/data/gpfs/projects/punim0406/hf_cache_da HF_HUB_OFFLINE=1 PYTHONNOUSERSITE=1 PYTHONWARNINGS=ignore PYTHONUNBUFFERED=1 TQDM_DISABLE=1
cd /data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/dub_hi/pilot
/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python gen_b.py
