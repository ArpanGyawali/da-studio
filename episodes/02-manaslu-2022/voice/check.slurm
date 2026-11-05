#!/bin/bash
# Prosody (chatterbox env) + word check (studio .venv) of the pilot takes. Usage: sbatch check.slurm A [B C]
#SBATCH --job-name=da-ep02-check
#SBATCH --account=punim0401
#SBATCH --partition=sapphire
#SBATCH --cpus-per-task=8
#SBATCH --mem=16G
#SBATCH --time=01:30:00
#SBATCH --output=/data/gpfs/projects/punim0406/da_render/ep02_voice/logs/check_%j.out
set -euo pipefail
WAP=/data/gpfs/projects/punim0401/Arpan/wap-std
export HF_HOME=$WAP/envs/hf_cache HF_HUB_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1 PYTHONNOUSERSITE=1
export PYTHONUNBUFFERED=1 PYTHONWARNINGS=ignore OMP_NUM_THREADS=1 NUMBA_CACHE_DIR=/tmp/numba_$$
cd /data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/02-manaslu-2022/voice
echo "job ${SLURM_JOB_ID:-local} on $(hostname) at $(date -Is): $*"
$WAP/envs/chatterbox/bin/python analyze.py "$@"
env -u HF_HOME OMP_NUM_THREADS=8 $WAP/wap-studio/.venv/bin/python check.py "$@"
