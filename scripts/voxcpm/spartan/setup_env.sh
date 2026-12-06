#!/bin/bash
# One-time setup on a Spartan LOGIN node (needs internet). Takes ~15-20 min.
# Creates a separate conda env for VoxCPM2 (kept apart from node22 so torch 2.8 cannot break the render env)
# and downloads the VoxCPM2 weights into the shared HF cache.
set -eo pipefail
export PYTHONNOUSERSITE=1   # ignore ~/.local packages (an old torch there shadowed the env's)

ENV=/data/gpfs/projects/punim0406/envs/voxcpm
export HF_HOME=/data/gpfs/projects/punim0406/hf_cache_da      # playbook: new model weights go here
export PIP_CACHE_DIR=/data/gpfs/projects/punim0406/pip_cache   # keeps the home quota free

# use whichever conda this shell has (base env or 'module load Anaconda3')
command -v conda >/dev/null || module load Anaconda3/2022.10
source "$(conda info --base)/etc/profile.d/conda.sh"
if [ ! -x "$ENV/bin/python" ]; then
  conda create -y -p "$ENV" python=3.11
fi
conda activate "$ENV"

# Same versions as the laptop env that made the approved voice (voxcpm 2.0.3, torch 2.8.0 + CUDA 12.6)
pip install torch==2.8.0 torchaudio==2.8.0 --index-url https://download.pytorch.org/whl/cu126
pip install voxcpm==2.0.3 soundfile

# Download the weights now, so the GPU job does not wait on the network
python - <<'EOF'
from huggingface_hub import snapshot_download
p = snapshot_download("openbmb/VoxCPM2")
print("weights at", p)
EOF

python -c "import torch, voxcpm; print('torch', torch.__version__, '| voxcpm OK')"
echo "Setup done. Next: sbatch render_hi.slurm"










You: listen to the Hindi track, mainly the opening, the rescue scene around 10:00 and the search around 12:30. Note any spot that feels rushed.
You: send the two permission emails (Panguana and Wings of Hope) once you've filled in your name, channel link and upload date.
You: generate the Veo clips in Google Flow from flow/prompts.md.
