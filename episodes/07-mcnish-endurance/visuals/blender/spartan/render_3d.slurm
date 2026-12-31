#!/bin/bash
#SBATCH --job-name=ep07_3d
#SBATCH --account=punim0401
#SBATCH --partition=gpu-a100-short
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=32G
#SBATCH --time=04:00:00
#SBATCH --array=0-27%8
#SBATCH --output=logs/%x_%A_%a.out
set -eo pipefail
export BLENDER=${BLENDER:-/data/gpfs/projects/punim0406/envs/blender-5.3.0-linux-x64/blender}
OUT=/data/gpfs/projects/punim0406/da_render/ep07_3d; mkdir -p "$OUT/frames" "$OUT/mp4" "$OUT/stills"
cd "$SLURM_SUBMIT_DIR"; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
missing=$(ldd "$BLENDER" | grep "not found" || true); if [ -n "$missing" ]; then echo "BLENDER NEEDS THESE LIBRARIES:"; echo "$missing"; exit 1; fi
read -r SHOT SECS FRAMES < <(sed -n "$((SLURM_ARRAY_TASK_ID + 1))p" shots.txt)
# Step 2: the whole animation, one scene per task. Finished frames are skipped, so it is safe to submit again.
F="$OUT/frames/$SHOT"; echo "$SHOT $FRAMES frames"
"$BLENDER" -b --factory-startup --python-exit-code 1 -P scenes.py -- "$F" --shot "$SHOT" --w 1920 --samples ${SAMPLES:-64} --gpu | grep -E "DEVICE|Error|DONE"
"$BLENDER" -b --factory-startup -P encode.py -- "$F" "$OUT/mp4/$SHOT.mp4" "$FRAMES" | grep -E "ENCODED|MISSING|Error"
[ -s "$OUT/mp4/$SHOT.mp4" ]
