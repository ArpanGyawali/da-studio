#!/bin/bash
# Hindi narrator voice tests (episode 01). sbatch run.sh   -> raw/*.wav ; then post.py on the login node.
#SBATCH --job-name=da-hi-voice
#SBATCH --account=punim0401
#SBATCH --partition=gpu-a100-short
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=24G
#SBATCH --time=00:40:00
#SBATCH --output=/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/dub_hi/voice_test/logs/gen_%j.out
set -euo pipefail
WAP=/data/gpfs/projects/punim0401/Arpan/wap-std
D=/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/dub_hi/voice_test
export HF_HOME=/data/gpfs/projects/punim0406/hf_cache_da HF_HUB_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1 PYTHONNOUSERSITE=1
export PYTHONUNBUFFERED=1 TQDM_DISABLE=1 PYTHONWARNINGS=ignore
nvidia-smi --query-gpu=name --format=csv,noheader || true
cd $D
export ONLY=${ONLY:-}
$WAP/envs/kokoro/bin/python gen_kokoro.py
$WAP/envs/chatterbox/bin/python gen_cb.py
