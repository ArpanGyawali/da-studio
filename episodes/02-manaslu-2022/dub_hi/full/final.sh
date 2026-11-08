#!/bin/bash
# Assemble the episode 02 Hindi dub against narration v5.5 / mix v5, mix it, ASR-check it, rebuild the CSV/MD and REVIEW.md.
#SBATCH --job-name=da-hi02-final
#SBATCH --account=punim0401
#SBATCH --partition=sapphire,cascade
#SBATCH --cpus-per-task=32
#SBATCH --mem=48G
#SBATCH --time=02:00:00
#SBATCH --output=/data/gpfs/projects/punim0406/da_dub_hi/ep02/logs/final_%j.out
set -euo pipefail
export HF_HUB_OFFLINE=1 PYTHONUNBUFFERED=1 PYTHONWARNINGS=ignore
D=/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/02-manaslu-2022/dub_hi
cd $D/full
PY=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python
$PY assemble_full.py
$PY mix_full.py
WORKERS=8 THREADS=4 OMP_NUM_THREADS=4 /data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/bin/python asr_lines_full.py
cd $D && python3 build_docs.py && cd $D/full && python3 make_review.py
echo FINAL DONE
