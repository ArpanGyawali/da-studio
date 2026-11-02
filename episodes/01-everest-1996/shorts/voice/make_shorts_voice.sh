#!/bin/bash
# Shorts NEW lines: same onyx Chatterbox config and calm delivery as the episode hooks (voice_test/make_story.sh
# "hooks" mode), one take per seed. Runs wap-studio tools/tts.py read-only. Takes go to punim0406 (repo disk is full).
#   sbatch make_shorts_voice.sh "7 1007 2007 3007 4007 5007 6007 7007" [recording_copy_r2.md takes_r2]
#SBATCH --job-name=da-shorts-voice
#SBATCH --account=punim0401
#SBATCH --partition=gpu-a100
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --time=00:40:00
#SBATCH --output=/data/gpfs/projects/punim0406/da_shorts/voice/logs/voice_%j.out
set -euo pipefail
WAP=/data/gpfs/projects/punim0401/Arpan/wap-std
EP=/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996
CFG=$EP/voice_test/configs/story/cb_am_onyx_s3.json
SRC=$EP/shorts/voice                # recording_copy.md
COPY=${2:-recording_copy.md}
OUT=/data/gpfs/projects/punim0406/da_shorts/voice/${3:-takes}
export HF_HOME=$WAP/envs/hf_cache HF_HUB_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1 PYTHONNOUSERSITE=1
export PYTHONUNBUFFERED=1 TQDM_DISABLE=1 PYTHONWARNINGS=ignore::FutureWarning,ignore::UserWarning
PY=$WAP/envs/chatterbox/bin/python
# tts.py falls back to the creator's own cloned voice when a ref is missing: refuse to run instead.
ref=$($PY -c 'import json,sys; print(json.load(open(sys.argv[1]))["voices"]["host"]["ref"])' "$CFG")
case "$ref" in "$EP"/voice_test/refs/ref_*.wav) test -f "$ref" ;; *) echo "bad ref $ref"; exit 2 ;; esac
# tts.py writes its working files next to the copy: run it on a scratch copy of the folder.
WORK=/data/gpfs/projects/punim0406/da_shorts/voice/src_${3:-takes}; mkdir -p "$WORK"; cp "$SRC/$COPY" "$WORK/recording_copy.md"
for sd in $1; do
  $PY $WAP/wap-studio/tools/tts.py all "$WORK" --voice-config "$CFG" --seed "$sd" --out-dir "$OUT/s$sd"
done
