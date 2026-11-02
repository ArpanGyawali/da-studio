#!/bin/bash
# Picture (Remotion, video only) + final mix (mix_shorts.py) -> the upload files. AAC 320k, faststart.
set -euo pipefail
mkdir -p /data/gpfs/projects/punim0406/da_shorts/final
FF=/data/gpfs/projects/punim0406/anaconda3/envs/node22/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2
D=/data/gpfs/projects/punim0406/da_shorts
declare -A SLUG=([Ep01-Short-1-Rule]=short1_rule [Ep01-Short-2-Bottles]=short2_bottles
                 [Ep01-Short-3-LeftForDead]=short3_leftfordead [Ep01-Short-4-Lopsang]=short4_lopsang)
for id in ${IDS:-"${!SLUG[@]}"}; do
  $FF -y -loglevel error -i $D/video/${id}_picture.mp4 -i $D/audio/${SLUG[$id]}_mix.wav \
      -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart \
      $D/final/${id}.mp4
  echo "$id -> $D/final/${id}.mp4"
done
