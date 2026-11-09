#!/bin/bash
# Picture (Remotion, video only) + final mix (mix_shorts.py) -> one upload MP4 per Short (AAC 320k, faststart).
# The picture-only intermediate is deleted after a successful mux (single MP4s only on punim0406).
set -euo pipefail
FF=/data/gpfs/projects/punim0406/anaconda3/envs/node22/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2
D=/data/gpfs/projects/punim0406/da_shorts/ep02
mkdir -p "$D/final"
declare -A SLUG=([Ep02-Short-1-SheSaidNo]=s1_saidno [Ep02-Short-2-SixMetres]=s2_sixmetres [Ep02-Short-3-TwoNames]=s3_twonames
                 [Ep02-Short-4-TwoWays]=s4_twoways [Ep02-Short-5-RopeFixer]=s5_fixer [Ep02-Short-1-SheSaidNo-HI]=s1_saidno_hi [Ep02-Short-2-SixMetres-HI]=s2_sixmetres_hi [Ep02-Short-4-TwoWays-HI]=s4_twoways_hi [Ep02-Short-5-RopeFixer-HI]=s5_fixer_hi [Ep02-Short-3-TwoNames-HI]=s3_twonames_hi)
for id in ${IDS:-"${!SLUG[@]}"}; do
  pic="$D/video/${id}_picture.mp4"
  [ -s "$pic" ] || { echo "missing $pic"; continue; }
  $FF -y -loglevel error -i "$pic" -i "$D/audio/${SLUG[$id]}_mix.wav" \
      -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart "$D/final/${id}.mp4"
  [ -s "$D/final/${id}.mp4" ] && rm -f -- "$pic"
  echo "$id -> $D/final/${id}.mp4"
done
