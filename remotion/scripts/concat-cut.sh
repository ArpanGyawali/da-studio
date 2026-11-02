#!/bin/bash
# Join the rendered chunks of Ep01-Episode losslessly and mux the mix as AAC 320k.
# Run from remotion/ after the chunk array job (see render-cut.slurm):
#   bash scripts/concat-cut.sh
# Env: AUDIO (default: the final mix), OUT (default: renders/01-everest-1996/Ep01-Episode_master.mp4)
set -euo pipefail
FF=/data/gpfs/projects/punim0406/anaconda3/envs/node22/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2
DIR=${DIR:-../renders/01-everest-1996/cut}  # set DIR to a punim0406 path when punim0401 is short of space
AUDIO=${AUDIO:-public/episodes/01/audio/ep01_mix_v9.wav}
OUT=${OUT:-../renders/01-everest-1996/Ep01-Episode_master.mp4}
LIST=$DIR/chunks/list.txt
ls "$DIR"/chunks/chunk_*.mp4 | sort | while read -r f; do case "$f" in /*) echo "file '$f'";; *) echo "file '$(pwd)/$f'";; esac; done > "$LIST"
cat "$LIST"
# 1) lossless join (same codec settings in every chunk; each starts on an IDR frame)
$FF -hide_banner -y -f concat -safe 0 -i "$LIST" -c copy "$DIR/video_only.mp4"
# 2) frame check: the joined file must hold exactly the sum of the chunk frames
want=$(python3 -c "import json,glob;print(sum(json.load(open(f))['frames'] for f in glob.glob('$DIR/chunks/chunk_*.json')))")
got=$($FF -v error -i "$DIR/video_only.mp4" -map 0:v -c copy -f framecrc - | command grep -vc "^#")
echo "frames: chunks $want, joined $got"
[ "$want" = "$got" ] || { echo "FRAME COUNT MISMATCH"; exit 1; }
# 3) mux the mix, padded with silence to the picture's exact length (-t; apad + -shortest can hang)
dur=$(python3 -c "print(f'{$got/30:.3f}')")
$FF -hide_banner -y -i "$DIR/video_only.mp4" -i "$AUDIO" -map 0:v -map 1:a -c:v copy \
  -c:a aac -b:a 320k -ar 48000 -af apad -t "$dur" -movflags +faststart "$OUT"
ls -la "$OUT"
