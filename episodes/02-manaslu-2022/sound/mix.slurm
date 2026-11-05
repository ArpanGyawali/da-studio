#!/bin/bash
# Episode 02 mix on a compute node (~8 GB peak):  sbatch mix.slurm [mix.py args]   e.g. sbatch mix.slurm --keep-cues --tag v1
#SBATCH --job-name=da-ep02-mix
#SBATCH --account=punim0401
#SBATCH --partition=sapphire,cascade,bigmem
#SBATCH --cpus-per-task=2
#SBATCH --mem=20G
#SBATCH --time=01:00:00
#SBATCH --output=logs/mix_%j.out
cd /data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/02-manaslu-2022/sound
/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python -u mix.py "$@"
