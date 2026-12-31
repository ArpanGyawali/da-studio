# Puts the Spartan kit together in "Decision Altitude\spartan_3d_ep07" (run again after every change to a scene).
$b = Split-Path $PSScriptRoot; $k = "E:\Arpan_yt_extra\Decision Altitude\spartan_3d_ep07"; $six = "E:\Arpan_yt_extra\da-studio\episodes\06-air-florida-90\visuals\blender"
New-Item -ItemType Directory -Force "$k\logs" | Out-Null
foreach ($f in "$b\scenes.py", "$b\caird.py", "$six\kit.py", "$six\encode.py", "$PSScriptRoot\shots.txt", "$PSScriptRoot\test_3d.slurm", "$PSScriptRoot\render_3d.slurm", "$PSScriptRoot\pack.sh", "$PSScriptRoot\setup_blender.sh", "$PSScriptRoot\README.md") {
  [IO.File]::WriteAllText("$k\$(Split-Path $f -Leaf)", [IO.File]::ReadAllText($f).Replace("`r`n", "`n"), (New-Object Text.UTF8Encoding $false)) }
Get-ChildItem $k | Select-Object Name, Length