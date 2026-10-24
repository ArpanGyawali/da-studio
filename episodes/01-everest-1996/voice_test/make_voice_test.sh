#!/bin/bash
# AI narration TEST for episode 01 (Everest 1996). Uses wap-studio's tools/tts.py READ-ONLY;
# every output lands in this voice_test folder. Run from anywhere:
#   sbatch -p gpu-a100 make_voice_test.sh compare    # cold-open clips A (Chatterbox default) + C (bm_george transfer)
#   sbatch -p gpu-a100 make_voice_test.sh full       # every section in voice A -> full/
#   sbatch -p gpu-a100 make_voice_test.sh full --reroll 3,7 <section>   # see README (rerolls)
# Kokoro clips (B) and the voice-C reference ran on the login node CPU (commands in README.md).
#SBATCH --job-name=da-tts
#SBATCH --account=punim0401
#SBATCH --partition=gpu-a100
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --time=00:45:00
#SBATCH --output=/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/voice_test/logs/tts_%j.out
set -euo pipefail
WAP=/data/gpfs/projects/punim0401/Arpan/wap-std
VT=/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/voice_test
export HF_HOME=$WAP/envs/hf_cache HF_HUB_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1 PYTHONNOUSERSITE=1
export PYTHONUNBUFFERED=1 TQDM_DISABLE=1 PYTHONWARNINGS=ignore::FutureWarning,ignore::UserWarning
PY=$WAP/envs/chatterbox/bin/python
TTS=$WAP/wap-studio/tools/tts.py
A=$VT/configs/voice_A_chatterbox_default_doc.json
C=$VT/configs/voice_C_chatterbox_bm_george_ref.json
cd $VT
echo "job ${SLURM_JOB_ID:-local} on $(hostname) at $(date -Is): $*"
nvidia-smi --query-gpu=name --format=csv,noheader || true
start=$(date +%s)
mode=${1:-compare}; shift || true
case $mode in
  compare)
    $PY $TTS text "$(cat configs/cold_open.txt)" --voice-config $A --out compare/A_chatterbox_default_doc_cold_open.wav "$@"
    test -f ref_kokoro_bm_george.wav    # never let tts.py fall back to another reference
    $PY $TTS text "$(cat configs/cold_open.txt)" --voice-config $C --out compare/C_chatterbox_bm_george_transfer_cold_open.wav "$@" ;;
  full)
    $PY $TTS all $VT --voice-config $A --out-dir $VT/full "$@" ;;
  section)
    $PY $TTS section $VT "$@" --voice-config $A --out-dir $VT/full ;;
  round)   # $1 = file with lines "<section> <reroll list or -> [reroll round]"
    while read -r sec rr rnd; do
      [ -z "$sec" ] && continue
      extra=(); [ "$rr" != "-" ] && extra=(--reroll "$rr" --reroll-round "${rnd:-1}")
      $PY $TTS section $VT "$sec" --voice-config $A --out-dir $VT/full "${extra[@]}"
    done < "$1" ;;
esac
echo "wall time: $(( $(date +%s) - start )) s"
