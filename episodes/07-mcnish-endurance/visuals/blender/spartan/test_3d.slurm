#!/bin/bash
#SBATCH --job-name=ep07_3d_test
#SBATCH --account=punim0401
#SBATCH --partition=gpu-a100-short
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=32G
#SBATCH --time=00:20:00
#SBATCH --array=0-27%8
#SBATCH --output=logs/%x_%A_%a.out
set -eo pipefail
export BLENDER=${BLENDER:-/data/gpfs/projects/punim0406/envs/blender-5.3.0-linux-x64/blender}
OUT=/data/gpfs/projects/punim0406/da_render/ep07_3d; mkdir -p "$OUT/frames" "$OUT/mp4" "$OUT/stills"
cd "$SLURM_SUBMIT_DIR"; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
missing=$(ldd "$BLENDER" | grep "not found" || true); if [ -n "$missing" ]; then echo "BLENDER NEEDS THESE LIBRARIES:"; echo "$missing"; exit 1; fi
read -r SHOT SECS FRAMES < <(sed -n "$((SLURM_ARRAY_TASK_ID + 1))p" shots.txt)
# Step 1: two still pictures of every scene, for Claude to look at. Run it again after a fix: old stills of the same scene are replaced.
A=$(awk "BEGIN{printf \"%.1f\", $SECS*0.35}"); B=$(awk "BEGIN{printf \"%.1f\", $SECS*0.85}")
rm -f "$OUT/stills/${SHOT}"_[0-9]*.png; echo "$SHOT at $A and $B seconds"
STILLS=$A,$B "$BLENDER" -b --factory-startup --python-exit-code 1 -P scenes.py -- "$OUT/stills/$SHOT" --shot "$SHOT" --w 1280 --samples 48 --gpu 2>&1 | tee "$OUT/stills/$SHOT.log" | grep -E "DEVICE|Error|DONE" || true
grep -q "DEVICE GPU" "$OUT/stills/$SHOT.log" || { echo "THE GPU WAS NOT USED"; tail -20 "$OUT/stills/$SHOT.log"; exit 1; }
[ "$(ls "$OUT/stills/${SHOT}"_[0-9]*.png | wc -l)" = 2 ] && echo "TEST OK $SHOT"
