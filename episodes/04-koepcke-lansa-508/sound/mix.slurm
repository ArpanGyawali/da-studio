#!/bin/bash
# Episode 04 sound on a compute node (~8 GB peak for the mix):
#   sbatch mix.slurm [mix.py args]                     e.g. sbatch mix.slurm --narr v3 --tag v3
#   STEPS="score mix" sbatch mix.slurm --narr v3 --tag v3   (default STEPS="cues score mix"; add "sfx" to rebuild the SFX library)
# Needs on Spartan: the narration wav (BULK/voice/ep04_en_<v>.wav, or pass --wav), the Mixkit/xeno-canto files in
# ../footage/sfx (only for "sfx"), FluidSynth (node22 env) and <repo>/data/raw/soundfonts/MuseScore_General.sf2 (for "score").
# BULK = /data/gpfs/projects/punim0406/da_render/ep04_sound (narr04.py); logs in ./logs/.
#SBATCH --job-name=da-ep04-mix
#SBATCH --account=punim0401
#SBATCH --partition=sapphire,cascade,bigmem
#SBATCH --cpus-per-task=2
#SBATCH --mem=20G
#SBATCH --time=02:00:00
#SBATCH --output=logs/mix_%j.out
set -euo pipefail
cd /data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/04-koepcke-lansa-508/sound
export PATH=/data/gpfs/projects/punim0406/anaconda3/envs/node22/bin:$PATH
PY=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python
STEPS=${STEPS:-"cues score mix"}
for s in $STEPS; do
  case $s in
    sfx)   $PY -u make_sfx.py ;;
    cues)  $PY -u cues.py "$@" ;;
    score) $PY -u music/compose_score.py --synth fluid "$@" ;;
    mix)   $PY -u mix.py --keep-cues "$@" ;;
  esac
done
