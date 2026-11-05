#!/bin/bash
# Pilot takes for episode 02 (Chatterbox <- Kokoro am_onyx). Usage: sbatch gen.slurm <A|B|C> ["ids" or -] [round]
#SBATCH --job-name=da-ep02-voice
#SBATCH --account=punim0401
#SBATCH --partition=gpu-a100
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=24G
#SBATCH --time=01:30:00
#SBATCH --output=/data/gpfs/projects/punim0406/da_render/ep02_voice/logs/gen_%j.out
set -euo pipefail
WAP=/data/gpfs/projects/punim0401/Arpan/wap-std
export HF_HOME=$WAP/envs/hf_cache HF_HUB_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1 PYTHONNOUSERSITE=1
export AP_ROUND2=${AP_ROUND2:-0} PYTHONUNBUFFERED=1 TQDM_DISABLE=1 PYTHONWARNINGS=ignore::FutureWarning,ignore::UserWarning
cd /data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/02-manaslu-2022/voice
echo "job ${SLURM_JOB_ID:-local} on $(hostname) at $(date -Is): $*"
nvidia-smi --query-gpu=name --format=csv,noheader || true
$WAP/envs/chatterbox/bin/python gen.py "$@"
