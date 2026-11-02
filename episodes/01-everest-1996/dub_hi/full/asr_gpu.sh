#!/bin/bash
#SBATCH --job-name=da-hi-asrg
#SBATCH --account=punim0401
#SBATCH --partition=gpu-a100-short
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=24G
#SBATCH --time=01:30:00
#SBATCH --output=/data/gpfs/projects/punim0406/da_dub_hi/logs/asrg_%j.out
set -euo pipefail
NV=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/lib/python3.11/site-packages/nvidia
export LD_LIBRARY_PATH=$NV/cublas/lib:$NV/cudnn/lib:$NV/cuda_runtime/lib:${LD_LIBRARY_PATH:-}
export HF_HUB_OFFLINE=1 DEVICE=cuda WORKERS=${WORKERS:-3} THREADS=1 PYTHONUNBUFFERED=1
cd /data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/dub_hi/full
/data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/bin/python ${SCRIPT:-asr_full.py} ${ARGS:-}
