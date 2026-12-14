# Ep05 English narration: VoxCPM2, bm_daniel reference, 20 steps, cfg 2.0, 2 seeds per line (same as ep04).
# Radio lines get 2 extra seeds so the flattest clean take can be chosen. Takes land in the laptop kit
# (voice_tests\out\vox\ep05_en_s<seed>), never in the repo. Existing takes are skipped, so this can be re-run.
# Usage: powershell -File render_en.ps1 [-Only "id,id"]   (re-render: delete those wavs first)
param([string]$Only = "")
$ErrorActionPreference = "Continue"   # VoxCPM's progress bar writes to stderr
$lines = Join-Path $PSScriptRoot "lines_en_parts.txt"
Set-Location "E:\Arpan_yt_extra\Decision Altitude\voice_tests"
$env:HF_HOME = "E:\hf_cache"
$vox = ".\envs\voxcpm\Scripts\python.exe"
foreach ($s in 3007, 3011) {
    if ($Only) { & $vox run_voxcpm.py lines "ep05_en_s$s" ..\Refs\ref_bm_daniel.wav --seed $s --steps 20 --cfg 2.0 --lines $lines --only $Only }
    else { & $vox run_voxcpm.py lines "ep05_en_s$s" ..\Refs\ref_bm_daniel.wav --seed $s --steps 20 --cfg 2.0 --lines $lines }
}
if (-not $Only) {
    foreach ($s in 3019, 3023) {
        & $vox run_voxcpm.py lines "ep05_en_s$s" ..\Refs\ref_bm_daniel.wav --seed $s --steps 20 --cfg 2.0 --lines $lines --only "c05,d02,k16,d04,d15"
    }
}
"render done at $(Get-Date -Format HH:mm)"
