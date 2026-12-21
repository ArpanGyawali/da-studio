# Ep05 Shorts: the new lines in the episode's voice (VoxCPM2, bm_daniel reference, 20 steps, cfg 2.0, 2 seeds).
# Takes land in the laptop kit (voice_tests\out\vox\ep05_shorts_s<seed>), never in the repo. Existing takes are skipped.
# Check nvidia-smi first. Usage: powershell -File make_shorts_voice.ps1 [-Only "id,id"]
param([string]$Only = "")
$ErrorActionPreference = "Continue"
$lines = Join-Path $PSScriptRoot "lines_shorts.txt"
Set-Location "E:\Arpan_yt_extra\Decision Altitude\voice_tests"
$env:HF_HOME = "E:\hf_cache"
$env:HF_HUB_OFFLINE = "1"
$vox = ".\envs\voxcpm\Scripts\python.exe"
foreach ($s in 3007, 3011) {
    if ($Only) { & $vox run_voxcpm.py lines "ep05_shorts_s$s" ..\Refs\ref_bm_daniel.wav --seed $s --steps 20 --cfg 2.0 --lines $lines --only $Only }
    else { & $vox run_voxcpm.py lines "ep05_shorts_s$s" ..\Refs\ref_bm_daniel.wav --seed $s --steps 20 --cfg 2.0 --lines $lines }
}
"render done at $(Get-Date -Format HH:mm)"
