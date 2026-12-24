# Build the self-contained Spartan kit for the ep06 English narration (same shape as ep04's spartan_hindi_ep04).
# Output: E:\Arpan_yt_extra\Decision Altitude\spartan_en_ep06\   Re-run after any wording change (after build_copy.py).
$ErrorActionPreference = "Stop"
$repo = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$ep = Join-Path $repo "episodes\06-air-florida-90"
$kit = "E:\Arpan_yt_extra\Decision Altitude\spartan_en_ep06"
foreach ($d in "", "ep06", "refs", "logs") { New-Item -ItemType Directory -Force (Join-Path $kit $d) | Out-Null }
Copy-Item (Join-Path $repo "scripts\voxcpm\run_voxcpm.py") $kit -Force
Copy-Item (Join-Path $repo "scripts\voxcpm\refs\ref_bm_daniel.wav") (Join-Path $kit "refs") -Force
Copy-Item (Join-Path $ep "voice\lines_en_parts.txt") (Join-Path $kit "ep06") -Force
Copy-Item (Join-Path $ep "voice\spartan\render_en.slurm") $kit -Force
Copy-Item (Join-Path $ep "voice\spartan\check_and_pack.sh") $kit -Force
Copy-Item (Join-Path $ep "SPARTAN_NARRATION.md") (Join-Path $kit "README.md") -Force
# shell files must have Unix line endings on Spartan
foreach ($f in "render_en.slurm", "check_and_pack.sh", "run_voxcpm.py", "ep06\lines_en_parts.txt") {
    $p = Join-Path $kit $f
    $t = [IO.File]::ReadAllText($p, [Text.Encoding]::UTF8) -replace "`r`n", "`n"
    [IO.File]::WriteAllText($p, $t, (New-Object Text.UTF8Encoding($false)))
}
Get-ChildItem $kit -Recurse -File | ForEach-Object { "{0,9}  {1}" -f $_.Length, $_.FullName.Substring($kit.Length + 1) }
"lines: " + (Get-Content (Join-Path $kit "ep06\lines_en_parts.txt") -Encoding UTF8 | Where-Object { $_ -match "\|" }).Count
