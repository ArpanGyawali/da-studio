#!/bin/bash
#SBATCH --job-name=ep06_3d_test
#SBATCH --account=punim0401
#SBATCH --partition=gpu-a100-short
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=32G
#SBATCH --time=00:20:00
#SBATCH --output=logs/%x_%A_%a.out
set -eo pipefail
# Three full-quality frames of one river shot and a small video. Proves Blender, the GPU and the encoder work here.
export BLENDER=${BLENDER:-/data/gpfs/projects/punim0406/envs/blender-5.3.0-linux-x64/blender}
OUT=/data/gpfs/projects/punim0406/da_render/ep06_3d; mkdir -p "$OUT/frames" "$OUT/mp4"
cd "$SLURM_SUBMIT_DIR"; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
missing=$(ldd "$BLENDER" | grep "not found" || true); if [ -n "$missing" ]; then echo "BLENDER NEEDS THESE LIBRARIES:"; echo "$missing"; exit 1; fi
rm -rf "$OUT/test" "$OUT/test.mp4"; start=$(date +%s)
"$BLENDER" -b --factory-startup -P rescue.py -- "$OUT/test" --shot flicker --w 1920 --samples 48 --first 0 --last 2 --gpu > "$OUT/test.log" 2>&1 &
PID=$!; PEAK=0; while kill -0 $PID 2>/dev/null; do M=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | head -1); [ "$M" -gt "$PEAK" ] && PEAK=$M; sleep 1; done; wait $PID || { echo "BLENDER FAILED:"; tail -30 "$OUT/test.log"; exit 1; }
grep -E "DEVICE|Saved|Error|DONE|too old" "$OUT/test.log" || true
if [ "$PEAK" -lt 500 ]; then echo "GPU NOT REALLY USED (peak $PEAK MB)"; exit 1; else echo "GPU REALLY USED (peak $PEAK MB)"; fi
"$BLENDER" -b --factory-startup -P encode.py -- "$OUT/test" "$OUT/test.mp4" 3 | grep -E "ENCODED|MISSING|Error"
echo "TEST FINISHED in $(( $(date +%s) - start )) seconds"; ls -la "$OUT/test" "$OUT/test.mp4"
