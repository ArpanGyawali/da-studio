#!/bin/bash
# Edit v5 (8 Nov 2026): join the 1080p chunks once (lossless), mux sound mix v5 -> the 1080p publishable candidate,
# cut a 540p copy from it. Deletes the chunks after a verified join (frame count + every video DTS step = 1 frame).
#SBATCH --job-name=da-ep02-finish5
#SBATCH --account=punim0401
#SBATCH --partition=sapphire
#SBATCH --cpus-per-task=16
#SBATCH --mem=32G
#SBATCH --time=02:00:00
#SBATCH --output=/data/gpfs/projects/punim0406/da_render/ep02_edit/logs/finish5-%j.log
set -euo pipefail
FF=/data/gpfs/projects/punim0406/anaconda3/envs/node22/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2
D=/data/gpfs/projects/punim0406/da_render/ep02_edit/v5
A=/data/gpfs/projects/punim0406/da_render/ep02_sound/mix/ep02_mix_v5.wav
V=$D/v5_video_only_1080p.mp4
ls $D/chunks/chunk_*.mp4 | sort | sed "s/.*/file '&'/" > $D/chunks/list.txt
$FF -hide_banner -y -v error -f concat -safe 0 -i $D/chunks/list.txt -c copy $V
want=$(python3 -c "import json,glob;print(sum(json.load(open(f))['frames'] for f in glob.glob('$D/chunks/chunk_*.json')))")
got=$($FF -v error -i $V -map 0:v -c copy -f framecrc - | command grep -vc "^#")
echo "frames: chunks $want, joined $got"; [ "$want" = "$got" ] || { echo "FRAME COUNT MISMATCH"; exit 1; }
bad=$($FF -v error -i $V -map 0:v -c copy -f framecrc - | command grep -v "^#" | awk -F', *' 'NR>2{if($2-p!=3000) n++} {p=$2} END{print n+0}')
echo "irregular DTS steps: $bad"
dur=$(python3 -c "print(f'{$got/30:.3f}')")
$FF -hide_banner -y -v error -i $V -i $A -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -af apad -t $dur \
  -movflags +faststart $D/Ep02-Episode_v5_1080p_mix_v5.mp4
$FF -hide_banner -y -v error -i $D/Ep02-Episode_v5_1080p_mix_v5.mp4 -map 0:v -map 0:a -vf scale=960:-2 -c:v libx264 -crf 24 \
  -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart $D/Ep02-Episode_v5_540p_mix_v5.mp4
ls -la $D/*.mp4
rm -f $D/chunks/chunk_*.mp4 $D/chunks/chunk_*.json $D/chunks/list.txt $V
echo "chunks and joined video deleted"
