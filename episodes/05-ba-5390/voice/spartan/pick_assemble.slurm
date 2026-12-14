#!/bin/bash
# Ep05 English narration, after the render: trim every take, pick the better take of each line (word check, then
# liveliness; radio lines: the flattest clean take), join with the pause plan, write the timelines.
# CPU only. Submitted by submit.sh with REPO and BULK set. Can also be run by hand after a pause-plan change:
#   cd $BULK && sbatch --export=ALL,REPO=<repo>,BULK=$BULK,ASSEMBLE_ONLY=1 <repo>/episodes/05-ba-5390/voice/spartan/pick_assemble.slurm
#SBATCH --job-name=ep05_en_pick
#SBATCH --account=punim0401
#SBATCH --partition=sapphire
#SBATCH --cpus-per-task=8
#SBATCH --mem=16G
#SBATCH --time=02:00:00
#SBATCH --output=logs/%x_%j.out

set -eo pipefail
export PYTHONNOUSERSITE=1
: "${REPO:?REPO not set (use submit.sh)}" "${BULK:?BULK not set (use submit.sh)}"
ENV=/data/gpfs/projects/punim0406/envs/da_pick          # made by setup_pick_env.sh
export HF_HOME=/data/gpfs/projects/punim0406/hf_cache_da
export HF_HUB_OFFLINE=1
export DEVICE=cpu OMP_NUM_THREADS=8

command -v conda >/dev/null || module load Anaconda3/2022.10
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate "$ENV"

EP="$REPO/episodes/05-ba-5390"
VOX="$REPO/scripts/voxcpm"
V=v1
cd "$BULK"

if [ -z "$ASSEMBLE_ONLY" ]; then
  want=$(grep -c '|' lines_en_parts.txt)
  for s in 3007 3011; do
    have=$(ls out/vox/ep05_en_s$s/*.wav 2>/dev/null | wc -l)
    echo "seed $s: $have of $want takes"
    [ "$have" -eq "$want" ] || { echo "Takes are missing: run submit.sh again (it renders only the missing ones)."; exit 1; }
  done
  for s in 3007 3011 3019 3023; do
    python "$VOX/clean_lines.py" "out/vox/ep05_en_s$s" "out/clean/ep05_en_s$s" --max-pause 0.35
  done
  python "$EP/voice/pick_ep05.py" lines_en_parts.txt "out/picks/ep05_en_$V" \
    out/clean/ep05_en_s3007 out/clean/ep05_en_s3011 out/clean/ep05_en_s3019 out/clean/ep05_en_s3023
fi

python "$EP/voice/assemble_ep05.py" "out/picks/ep05_en_$V" "ep05_en_$V.wav" --variant v4
python "$EP/voice/assemble_ep05.py" "out/picks/ep05_en_$V" "ep05_en_${V}_fallback.wav" --variant fallback

# small text results go back into the repo (the wavs stay in the bulk folder: audio is never committed)
cp "ep05_en_$V.timeline.csv"            "$EP/voice/timeline_en_$V.csv"
cp "ep05_en_$V.parts.csv"               "$EP/voice/timeline_en_$V.parts.csv"
cp "ep05_en_${V}_fallback.timeline.csv" "$EP/voice/timeline_en_${V}_fallback.csv"
cp "out/picks/ep05_en_$V/picks.csv"     "$EP/voice/picks_en_$V.csv"
cp "out/picks/ep05_en_$V/takes.csv"     "$EP/voice/takes_en_$V.csv"
cp "out/picks/ep05_en_$V/report.txt"    "$EP/voice/pick_report_en_$V.txt"

echo "---- report ----"
cat "out/picks/ep05_en_$V/report.txt"
echo "Narration: $BULK/ep05_en_$V.wav and ep05_en_${V}_fallback.wav"
echo "Timelines and pick report copied to $EP/voice/ (commit and push them)."
