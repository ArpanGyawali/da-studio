#!/bin/bash
# Ep05 English narration on Spartan: submit the render (GPU array) and the pick + assemble job that follows it.
# Run from anywhere inside the repo clone on Spartan:   bash episodes/05-ba-5390/voice/spartan/submit.sh
# Options (environment):  PARTITION=gpu-h100 (default) or gpu-a100-short ...   BULK=<folder for takes and wavs>
# Safe to run again: takes that already exist are skipped.
set -eo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="$(cd "$HERE" && git rev-parse --show-toplevel)"
BULK="${BULK:-/data/gpfs/projects/punim0406/da_render/ep05/voice}"
PARTITION="${PARTITION:-gpu-h100}"

mkdir -p "$BULK/logs"
# run_voxcpm.py writes to out/vox/ next to itself, so it runs from a copy in the bulk folder (never inside the repo)
cp "$REPO/scripts/voxcpm/run_voxcpm.py" "$BULK/"
cp "$REPO/scripts/voxcpm/refs/ref_bm_daniel.wav" "$BULK/"
cp "$REPO/episodes/05-ba-5390/voice/lines_en_parts.txt" "$BULK/"

cd "$BULK"
jid=$(sbatch --parsable --partition="$PARTITION" --export=ALL,REPO="$REPO" "$HERE/render_en.slurm")
echo "render job: $jid (4 array tasks: seeds 3007 and 3011 for every line, 3019 and 3023 for the 5 radio lines)"
pid=$(sbatch --parsable --dependency=afterok:"$jid" --export=ALL,REPO="$REPO",BULK="$BULK" "$HERE/pick_assemble.slurm")
echo "pick + assemble job: $pid (starts when the render has finished without errors)"
echo "logs: $BULK/logs/     watch with: squeue -u \$USER"
