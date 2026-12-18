# Build the self-contained Spartan kit for the ep05 Hindi narration (same shape as ep04's spartan_hindi_ep04).
# Output: E:\Arpan_yt_extra\Decision Altitude\spartan_hi_ep05\   Re-run after any change to voice\lines_hi.txt.
$ErrorActionPreference = "Stop"
$repo = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$ep = Join-Path $repo "episodes\05-ba-5390"
$kit = "E:\Arpan_yt_extra\Decision Altitude\spartan_hi_ep05"
foreach ($d in "", "ep05", "refs_vox", "logs") { New-Item -ItemType Directory -Force (Join-Path $kit $d) | Out-Null }
Copy-Item (Join-Path $repo "scripts\voxcpm\run_voxcpm.py") $kit -Force
Copy-Item (Join-Path $repo "scripts\voxcpm\refs\hi_expr_6.wav") (Join-Path $kit "refs_vox") -Force
Copy-Item (Join-Path $ep "voice\lines_hi.txt") (Join-Path $kit "ep05") -Force
Copy-Item (Join-Path $ep "voice\spartan\render_hi.slurm") $kit -Force
Copy-Item (Join-Path $ep "voice\spartan\check_and_pack_hi.sh") (Join-Path $kit "check_and_pack.sh") -Force
Copy-Item (Join-Path $ep "SPARTAN_NARRATION_HI.md") (Join-Path $kit "README.md") -Force
# shell and text files must have Unix line endings on Spartan (UTF-8, no BOM; never Get-Content -Raw on Hindi)
foreach ($f in "render_hi.slurm", "check_and_pack.sh", "run_voxcpm.py", "ep05\lines_hi.txt") {
    $p = Join-Path $kit $f
    $t = [IO.File]::ReadAllText($p, (New-Object Text.UTF8Encoding($false))) -replace "`r`n", "`n"
    [IO.File]::WriteAllText($p, $t, (New-Object Text.UTF8Encoding($false)))
}
Get-ChildItem $kit -Recurse -File | ForEach-Object { "{0,9}  {1}" -f $_.Length, $_.FullName.Substring($kit.Length + 1) }
