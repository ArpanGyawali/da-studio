#!/bin/bash
# bash pack.sh stills | bash pack.sh movies : counts what is ready, names what is missing, and packs it for copying back.
OUT=/data/gpfs/projects/punim0406/da_render/ep07_3d; ok=0; i=0; miss=""; what=${1:-stills}
while read -r s secs n; do
  if [ "$what" = stills ]; then have=$(ls "$OUT/stills/${s}"_[0-9]*.png 2>/dev/null | wc -l); good=$([ "$have" = 2 ] && echo 1 || echo 0); want=2
  else have=$(ls "$OUT/frames/$s" 2>/dev/null | grep -cE '^[0-9]{5}\.png$'); good=$([ "$have" = "$n" ] && [ -s "$OUT/mp4/$s.mp4" ] && echo 1 || echo 0); want=$n; fi
  if [ "$good" = 1 ]; then ok=$((ok+1)); else echo "missing: task $i $s ($have of $want)"; miss="$miss,$i"; fi; i=$((i+1))
done < shots.txt
echo "$ok of $i scenes ready"
[ "$what" = stills ] && job=test_3d.slurm || job=render_3d.slurm
[ -n "$miss" ] && echo "run again:  sbatch --array=${miss#,}%8 $job"
if [ "$what" = stills ]; then tar -cf "$OUT/ep07_3d_stills.tar" -C "$OUT" stills && echo "PACKED $OUT/ep07_3d_stills.tar"; elif [ -z "$miss" ]; then tar -cf "$OUT/ep07_3d_mp4.tar" -C "$OUT" mp4 && echo "PACKED $OUT/ep07_3d_mp4.tar"; fi
