#!/bin/bash
# After all four tasks finish: confirm every take exists, then pack them for the laptop.
cd "$(dirname "$0")"
want=$(grep -v '^#' ep05/lines_en_parts.txt | grep -c '|')
ok=1
for s in 3007 3011; do
  have=$(ls out/vox/ep05_en_s$s/*.wav 2>/dev/null | wc -l)
  echo "seed $s: $have of $want takes"
  [ "$have" -eq "$want" ] || ok=0
done
for s in 3019 3023; do
  have=$(ls out/vox/ep05_en_s$s/*.wav 2>/dev/null | wc -l)
  echo "seed $s (radio lines): $have of 5 takes"
  [ "$have" -eq 5 ] || ok=0
done
if [ "$ok" -eq 1 ]; then
  tar -czf ep05_en_takes.tar.gz -C out/vox ep05_en_s3007 ep05_en_s3011 ep05_en_s3019 ep05_en_s3023
  echo "Packed: $(pwd)/ep05_en_takes.tar.gz ($(du -h ep05_en_takes.tar.gz | cut -f1))"
else
  echo "Some takes are missing: run 'sbatch render_en.slurm' again (it only renders the missing ones)."
fi
