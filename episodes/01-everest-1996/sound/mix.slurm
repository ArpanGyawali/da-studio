#!/bin/bash
# Run the sound mix on a compute node (the full-length mix needs ~4 GB RAM; login/interactive
# sessions shared with other tools can run out).   sbatch mix.slurm [mix.py args]   e.g. sbatch mix.slurm --v1 --dev
#SBATCH --job-name=da-mix
#SBATCH --account=punim0401
#SBATCH --partition=sapphire,cascade,bigmem
#SBATCH --cpus-per-task=2
#SBATCH --mem=12G
#SBATCH --time=00:40:00
#SBATCH --output=mix/logs/mix_%j.out
cd /data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/sound
/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python -u mix.py "$@"
