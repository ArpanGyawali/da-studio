#!/bin/bash
# Edit v3 (7 Nov 2026): join the 1080p chunks once, then cut the 540p full preview and three 1080p previews from the
# same joined video with the mix (no extra Remotion renders). Deletes chunks + the joined video after a verified join.
#SBATCH --job-name=da-ep02-finish
#SBATCH --account=punim0401
#SBATCH --partition=sapphire
#SBATCH --cpus-per-task=16
#SBATCH --mem=32G
#SBATCH --time=02:00:00
#SBATCH --output=/data/gpfs/projects/punim0406/da_render/ep02_edit/logs/finish-%j.log
set -euo pipefail
FF=/data/gpfs/projects/punim0406/anaconda3/envs/node22/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2
D=/data/gpfs/projects/punim0406/da_render/ep02_edit
A=/data/gpfs/projects/punim0406/da_render/ep02_sound/mix/ep02_mix_v3.wav
V=$D/v3_video_only_1080p.mp4
ls $D/chunks/chunk_*.mp4 | sort | sed "s/.*/file '&'/" > $D/chunks/list.txt
$FF -hide_banner -y -v error -f concat -safe 0 -i $D/chunks/list.txt -c copy $V
want=$(python3 -c "import json,glob;print(sum(json.load(open(f))['frames'] for f in glob.glob('$D/chunks/chunk_*.json')))")
got=$($FF -v error -i $V -map 0:v -c copy -f framecrc - | command grep -vc "^#")
echo "frames: chunks $want, joined $got"; [ "$want" = "$got" ] || { echo "FRAME COUNT MISMATCH"; exit 1; }
dur=$(python3 -c "print(f'{$got/30:.3f}')")
$FF -hide_banner -y -v error -i $V -i $A -map 0:v -map 1:a -vf scale=960:-2 -c:v libx264 -crf 24 -preset medium -pix_fmt yuv420p \
  -c:a aac -b:a 192k -ar 48000 -af apad -t $dur -movflags +faststart $D/Ep02-Episode_preview_540p_mix_v3.mp4
cut() { $FF -hide_banner -y -v error -ss $1 -t $2 -i $V -ss $1 -t $2 -i $A -map 0:v -map 1:a -c:v libx264 -crf 18 -preset medium \
  -pix_fmt yuv420p -c:a aac -b:a 256k -ar 48000 -movflags +faststart $D/$3 && echo "ok $3"; }
cut 421.0 213.0 v3_1080p_a_summit-morning_to_fall_0701-1034.mp4
cut 639.5 142.5 v3_1080p_b_same-hour_anup-rai_1039-1302.mp4
cut 915.0 125.1 v3_1080p_c_close_memorial_1515-1740.mp4
ls -la $D/*v3*
rm -f $D/chunks/chunk_*.mp4 $D/chunks/chunk_*.json $D/chunks/list.txt $V
echo "chunks and joined video deleted"
