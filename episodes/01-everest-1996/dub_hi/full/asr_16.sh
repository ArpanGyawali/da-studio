#!/bin/bash
#SBATCH --job-name=da-hi-asr
#SBATCH --account=punim0401
#SBATCH --partition=sapphire,cascade
#SBATCH --cpus-per-task=16
#SBATCH --mem=24G
#SBATCH --time=03:00:00
#SBATCH --output=/data/gpfs/projects/punim0406/da_dub_hi/logs/asr_%j.out
set -euo pipefail
export HF_HUB_OFFLINE=1 OMP_NUM_THREADS=4 WORKERS=4 THREADS=4 PYTHONUNBUFFERED=1
cd /data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/dub_hi/full
/data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/bin/python asr_full.py
