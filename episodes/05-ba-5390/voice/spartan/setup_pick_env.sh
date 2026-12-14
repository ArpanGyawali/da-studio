#!/bin/bash
# One-time setup on a Spartan LOGIN node (needs internet), about 5-10 min.
# A small separate conda env for the take-picking step (speech-to-text word check + pitch measure + trimming),
# kept apart from the voxcpm env so nothing can change its torch. Also downloads the Whisper model the word check uses.
set -eo pipefail
export PYTHONNOUSERSITE=1

ENV=/data/gpfs/projects/punim0406/envs/da_pick
export HF_HOME=/data/gpfs/projects/punim0406/hf_cache_da
export PIP_CACHE_DIR=/data/gpfs/projects/punim0406/pip_cache

command -v conda >/dev/null || module load Anaconda3/2022.10
source "$(conda info --base)/etc/profile.d/conda.sh"
if [ ! -x "$ENV/bin/python" ]; then
  conda create -y -p "$ENV" python=3.11
fi
conda activate "$ENV"
pip install faster-whisper librosa soundfile numpy

python - <<'EOF'
from faster_whisper import WhisperModel
WhisperModel("medium.en", device="cpu", compute_type="int8")   # downloads Systran/faster-whisper-medium.en into HF_HOME
import librosa, soundfile
print("faster-whisper medium.en, librosa, soundfile OK")
EOF
echo "Setup done. Next: bash episodes/05-ba-5390/voice/spartan/submit.sh"
