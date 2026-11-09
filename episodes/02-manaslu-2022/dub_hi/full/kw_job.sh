#!/bin/bash
#SBATCH --job-name=da-hi02-kw
#SBATCH --account=punim0401
#SBATCH --partition=sapphire
#SBATCH --cpus-per-task=32
#SBATCH --mem=48G
#SBATCH --time=01:00:00
#SBATCH --output=/data/gpfs/projects/punim0406/da_dub_hi/ep02/logs/kw_%j.out
set -euo pipefail
export HF_HUB_OFFLINE=1 OMP_NUM_THREADS=4 WORKERS=8 THREADS=4 PYTHONUNBUFFERED=1 PYTHONWARNINGS=ignore
cd /data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/02-manaslu-2022/dub_hi/full
/data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/bin/python kw_check.py
