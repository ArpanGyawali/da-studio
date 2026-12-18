#!/bin/bash
# Join the Ep05-Episode chunks losslessly and check the frame count. With AUDIO=<file under remotion/> the sound is
# muxed as AAC; without it the result is video only (the narration and mix are a separate job). Then deletes the chunks.
#   bash scripts/concat-ep05.sh            (run from remotion/)
set -euo pipefail
FF=/data/gpfs/projects/punim0406/anaconda3/envs/node22/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2
DIR=${DIR:-/data/gpfs/projects/punim0406/da_render/ep05_edit}
OUT=${OUT:-$DIR/Ep05-Episode_1080p.mp4}
LIST=$DIR/chunks/list.txt
ls "$DIR"/chunks/chunk_*.mp4 | sort | while read -r f; do echo "file '$f'"; done > "$LIST"
$FF -hide_banner -y -v error -f concat -safe 0 -i "$LIST" -c copy "$DIR/video_only.mp4"
want=$(python3 -c "import json,glob;print(sum(json.load(open(f))['frames'] for f in glob.glob('$DIR/chunks/chunk_*.json')))")
got=$($FF -v error -i "$DIR/video_only.mp4" -map 0:v -c copy -f framecrc - | command grep -vc "^#")
echo "frames: chunks $want, joined $got"
[ "$want" = "$got" ] || { echo "FRAME COUNT MISMATCH"; exit 1; }
if [ -n "${AUDIO:-}" ]; then
  dur=$(python3 -c "print(f'{$got/30:.3f}')")
  $FF -hide_banner -y -v error -i "$DIR/video_only.mp4" -i "$AUDIO" -map 0:v -map 1:a -c:v copy \
    -c:a aac -b:a 192k -ar 48000 -af apad -t "$dur" -movflags +faststart "$OUT"
else
  $FF -hide_banner -y -v error -i "$DIR/video_only.mp4" -c copy -movflags +faststart "$OUT"
fi
ls -la "$OUT"
rm -f "$DIR"/chunks/chunk_*.mp4 "$DIR"/chunks/chunk_*.json "$LIST" "$DIR/video_only.mp4"
echo "chunks and video_only.mp4 deleted"