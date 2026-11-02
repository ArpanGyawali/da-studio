#!/bin/bash
# Assemble the Hindi dub against narration v6 / mix v9, mix it, check it, rebuild the CSV/MD and REVIEW.md.
#SBATCH --job-name=da-hi-final
#SBATCH --account=punim0401
#SBATCH --partition=sapphire
#SBATCH --cpus-per-task=16
#SBATCH --mem=48G
#SBATCH --time=02:00:00
#SBATCH --output=/data/gpfs/projects/punim0406/da_dub_hi/logs/final_%j.out
set -euo pipefail
export HF_HUB_OFFLINE=1 PYTHONUNBUFFERED=1 PYTHONWARNINGS=ignore
D=/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/dub_hi
test -f $D/../voice_test/full_v6/READY || { echo "v6 not READY"; exit 2; }
cd $D/full
PY=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python
$PY assemble_full.py
$PY mix_full.py
WORKERS=4 /data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/bin/python asr_lines_full.py
cd $D && python3 build_dub.py && python3 build_md.py
cd $D/full && python3 make_review.py
echo FINAL DONE
