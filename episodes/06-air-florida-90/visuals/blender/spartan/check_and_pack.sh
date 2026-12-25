#!/bin/bash
# bash check_and_pack.sh : counts the finished shots, names the missing ones, and packs the videos.
OUT=/data/gpfs/projects/punim0406/da_render/ep06_3d; ok=0; i=0; miss=""
while read -r f s n; do have=$(ls "$OUT/frames/${f}_${s}" 2>/dev/null | grep -cE '^[0-9]{5}\.png$'); if [ "$have" = "$n" ] && [ -s "$OUT/mp4/${f}_${s}.mp4" ]; then ok=$((ok+1)); else echo "missing: task $i ${f}_${s} ($have of $n frames)"; miss="$miss,$i"; fi; i=$((i+1)); done < shots.txt
echo "$ok of $i shots ready"
if [ -n "$miss" ]; then echo "run again:  sbatch --array=${miss#,}%8 render_3d.slurm"; else tar -cf "$OUT/ep06_3d_mp4.tar" -C "$OUT" mp4 && echo "PACKED $OUT/ep06_3d_mp4.tar"; fi
