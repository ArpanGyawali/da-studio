#!/bin/bash
# After both jobs finish: confirm every line exists, then pack the takes for the laptop.
cd "$(dirname "$0")"
want=$(grep -v '^#' ep04/lines_hi.txt | grep -c '|')
ok=1
for s in 3007 3011; do
  have=$(ls out/vox/ep04_hi_s$s/*.wav 2>/dev/null | wc -l)
  echo "seed $s: $have of $want lines"
  [ "$have" -eq "$want" ] || ok=0
done
if [ "$ok" -eq 1 ]; then
  tar -czf ep04_hi_takes.tar.gz -C out/vox ep04_hi_s3007 ep04_hi_s3011
  echo "Packed: $(pwd)/ep04_hi_takes.tar.gz ($(du -h ep04_hi_takes.tar.gz | cut -f1))"
else
  echo "Some lines are missing: resubmit with 'sbatch render_hi.slurm' (it only renders the missing ones)."
fi
