#!/bin/bash
#SBATCH --job-name=da-hi-fitA
#SBATCH --account=punim0401
#SBATCH --partition=sapphire
#SBATCH --cpus-per-task=8
#SBATCH --mem=12G
#SBATCH --time=00:30:00
#SBATCH --output=/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/dub_hi/pilot/logs/fitA_%j.out
set -euo pipefail
export HF_HOME=/data/gpfs/projects/punim0406/hf_cache_da HF_HUB_OFFLINE=1 PYTHONNOUSERSITE=1 PYTHONWARNINGS=ignore PYTHONUNBUFFERED=1
cd /data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/dub_hi/pilot
/data/gpfs/projects/punim0401/Arpan/wap-std/envs/kokoro/bin/python fit_kokoro.py
