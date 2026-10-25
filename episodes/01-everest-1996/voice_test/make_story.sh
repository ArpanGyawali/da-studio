#!/bin/bash
# STORYTELLER narration test for episode 01 (Everest 1996). Runs wap-studio's tools/tts.py READ-ONLY;
# every output lands in this voice_test folder. Voices: Chatterbox "voice transfer" from synthetic
# Kokoro clips in refs/ only (never the creator's voice, never the Chatterbox default voice).
#   sbatch -p gpu-a100 make_story.sh candidates                    # cold-open clips, every configs/story/cb_*.json -> compare/story/
#   sbatch -p gpu-a100 make_story.sh pick  configs/story/cb_am_onyx_s3.json   # its cold-open clip + all sections
#   sbatch -p gpu-a100 make_story.sh full  configs/story/<pick>.json          # all sections -> full_story/
#   sbatch -p gpu-a100 make_story.sh round configs/story/<pick>.json configs/story_round1.txt [takes/r1]   # rerolls
#   sbatch -p gpu-a100 make_story.sh hooks configs/story/cb_am_onyx_s3.json "7 1007 2007 3007"   # v2 hook clips,
#                    one take per seed: v2_lines/recording_copy.md -> v2_lines/takes/s<seed>/h_*.wav
#   sbatch -p gpu-a100 make_story.sh hooks configs/story/cb_am_onyx_s3.json "7 1007 2007" names_check   # names clip
#   (a reroll run regenerates the whole section; unlisted chunks go back to the base take, so every run is
#    kept as a set of takes under takes/rN/ and splice.py assembles each section from clean chunks)
#SBATCH --job-name=da-story
#SBATCH --account=punim0401
#SBATCH --partition=gpu-a100
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --time=00:50:00
#SBATCH --output=/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/voice_test/logs/story_%j.out
set -euo pipefail
WAP=/data/gpfs/projects/punim0401/Arpan/wap-std
VT=/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/voice_test
export HF_HOME=$WAP/envs/hf_cache HF_HUB_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1 PYTHONNOUSERSITE=1
export PYTHONUNBUFFERED=1 TQDM_DISABLE=1 PYTHONWARNINGS=ignore::FutureWarning,ignore::UserWarning
PY=$WAP/envs/chatterbox/bin/python
TTS=$WAP/wap-studio/tools/tts.py
cd $VT
# tts.py falls back to the creator's own cloned voice when a ref is missing: refuse to run instead.
guard() { local r; r=$($PY -c 'import json,sys; print(json.load(open(sys.argv[1]))["voices"]["host"].get("ref",""))' "$1")
          case "$r" in "$VT"/refs/ref_*.wav) test -f "$r" || { echo "missing ref $r"; exit 2; } ;;
                       "") ;; *) echo "ref outside refs/: $r"; exit 2 ;; esac; }
echo "job ${SLURM_JOB_ID:-local} on $(hostname) at $(date -Is): $*"
nvidia-smi --query-gpu=name --format=csv,noheader || true
start=$(date +%s)
mode=${1:-candidates}; shift || true
case $mode in
  candidates)
    for c in configs/story/cb_*_s[12].json; do
      guard "$c"; n=$(basename "$c" .json)
      $PY $TTS text "$(cat configs/cold_open.txt)" --voice-config "$c" --out compare/story/${n}_cold_open.wav
    done ;;
  pick)    # the chosen config: its cold-open clip (compare/story/) + every section (full_story/)
    guard "$1"; n=$(basename "$1" .json)
    $PY $TTS text "$(cat configs/cold_open.txt)" --voice-config "$1" --out compare/story/${n}_cold_open.wav
    $PY $TTS all $VT --voice-config "$1" --out-dir $VT/full_story ;;
  full)
    guard "$1"; $PY $TTS all $VT --voice-config "$1" --out-dir $VT/full_story ;;
  round)   # $1 = config, $2 = file with lines "<section> <reroll list or -> [reroll round]", $3 = out dir (default full_story)
    guard "$1"; cfg=$1; out=${3:-$VT/full_story}; mkdir -p "$out"
    while read -r sec rr rnd; do
      [ -z "$sec" ] && continue
      extra=(); [ "$rr" != "-" ] && extra=(--reroll "$rr" --reroll-round "${rnd:-1}")
      $PY $TTS section $VT "$sec" --voice-config "$cfg" --out-dir "$out" "${extra[@]}"
    done < "$2" ;;
  hooks)   # $1 = config, $2 = seeds ("7 1007 ..."), $3 = folder with its own recording_copy.md (default v2_lines):
           # every section there once per seed (a new take = a new seed) -> <folder>/takes/s<seed>/
    guard "$1"; dir=$VT/${3:-v2_lines}
    for sd in $2; do
      $PY $TTS all "$dir" --voice-config "$1" --seed "$sd" --out-dir "$dir/takes/s$sd"
    done ;;
esac
echo "wall time: $(( $(date +%s) - start )) s"
