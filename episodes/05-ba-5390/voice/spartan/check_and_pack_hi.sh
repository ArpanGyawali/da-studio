#!/bin/bash
# After both tasks finish: confirm every line exists, then pack the takes for the laptop.
cd "$(dirname "$0")"
want=$(grep -v '^#' ep05/lines_hi.txt | grep -c '|')
ok=1
for s in 3007 3011; do
  have=$(ls out/vox/ep05_hi_s$s/*.wav 2>/dev/null | wc -l)
  echo "seed $s: $have of $want lines"
  [ "$have" -eq "$want" ] || ok=0
done
if [ "$ok" -eq 1 ]; then
  tar -czf ep05_hi_takes.tar.gz -C out/vox ep05_hi_s3007 ep05_hi_s3011
  echo "Packed: $(pwd)/ep05_hi_takes.tar.gz ($(du -h ep05_hi_takes.tar.gz | cut -f1))"
else
  echo "Some lines are missing: run 'sbatch render_hi.slurm' again (it only renders the missing ones)."
fi
