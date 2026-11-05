#!/bin/bash
# Join the Ep02-Episode chunks losslessly, check the frame count, mux the audio as AAC, then delete the chunks.
#   bash scripts/concat-ep02.sh            (run from remotion/)
# Env: DIR (chunks' parent, default punim0406/da_render/ep02_edit), AUDIO (default: the narration), OUT.
set -euo pipefail
FF=/data/gpfs/projects/punim0406/anaconda3/envs/node22/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2
DIR=${DIR:-/data/gpfs/projects/punim0406/da_render/ep02_edit}
AUDIO=${AUDIO:-public/episodes/02/voice/ep02_narration_AP.mp3}
OUT=${OUT:-$DIR/Ep02-Episode_preview_540p.mp4}
LIST=$DIR/chunks/list.txt
ls "$DIR"/chunks/chunk_*.mp4 | sort | while read -r f; do echo "file '$f'"; done > "$LIST"
$FF -hide_banner -y -v error -f concat -safe 0 -i "$LIST" -c copy "$DIR/video_only.mp4"
want=$(python3 -c "import json,glob;print(sum(json.load(open(f))['frames'] for f in glob.glob('$DIR/chunks/chunk_*.json')))")
got=$($FF -v error -i "$DIR/video_only.mp4" -map 0:v -c copy -f framecrc - | command grep -vc "^#")
echo "frames: chunks $want, joined $got"
[ "$want" = "$got" ] || { echo "FRAME COUNT MISMATCH"; exit 1; }
dur=$(python3 -c "print(f'{$got/30:.3f}')")
# SCALE_OUT=960 re-encodes to a small preview (chunks rendered at 1080p: Remotion's scale 0.5 crashed Chrome on the
# tilted terrain plate, 6 Nov 2026); without it the video is copied as rendered.
if [ -n "${SCALE_OUT:-}" ]; then VC=(-vf "scale=${SCALE_OUT}:-2" -c:v libx264 -crf 24 -preset medium -pix_fmt yuv420p); else VC=(-c:v copy); fi
$FF -hide_banner -y -v error -i "$DIR/video_only.mp4" -i "$AUDIO" -map 0:v -map 1:a "${VC[@]}" \
  -c:a aac -b:a 192k -ar 48000 -af apad -t "$dur" -movflags +faststart "$OUT"
ls -la "$OUT"
rm -f "$DIR"/chunks/chunk_*.mp4 "$DIR"/chunks/chunk_*.json "$LIST" "$DIR/video_only.mp4"
echo "chunks and video_only.mp4 deleted"
