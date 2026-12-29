# Tall (720x1280) 3D shots for the Shorts, on the laptop's graphics card (30 W: 1080x1920 took 46 s a frame). Finished frames are kept: run again to continue.
# powershell -ExecutionPolicy Bypass -File render_tall.ps1 [-Only tall_pass1,...] [-Samples 32]
param([string]$Only = "", [int]$Samples = 20, [string]$Out = "E:\Arpan_yt_extra\Decision Altitude\ep06_3d")
$b = "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"; $here = $PSScriptRoot
New-Item -ItemType Directory -Force "$Out\frames", "$Out\logs" | Out-Null
# name, set, shot, first frame, last frame, lens factor
$shots = @(
  @("tall_yourope", "rescue", "yourope", 0, 119, 1), @("tall_pass2", "rescue", "pass2", 88, 156, 1), @("tall_reveal", "river", "reveal", 24, 105, 1),
  @("tall_lowone", "rescue", "lowone", 60, 140, 1.3), @("tall_gone", "river", "gone", 20, 58, 1), @("tall_ringrest", "rescue", "ringrest", 325, 400, 1),
  @("tall_bank5", "rescue", "bank5", 5, 74, 0.68), @("tall_away1", "rescue", "away1", 25, 76, 1), @("tall_ropein", "rescue", "ropein", 100, 155, 1))
foreach ($s in $shots) {
    $n = $s[0]; if (($Only -and ($Only -split ",") -notcontains $n) -or (Test-Path "$Out\$n.mp4")) { continue }
    $t = Get-Date; $a = "-b --factory-startup -P `"$here\$($s[1]).py`" -- `"$Out\frames\$n`" --shot $($s[2]) --first $($s[3]) --last $($s[4]) --zoom $($s[5]) --w 720 --h 1280 --samples $Samples --gpu"
    $p = Start-Process $b -ArgumentList $a -PassThru -WindowStyle Hidden -RedirectStandardOutput "$Out\logs\$n.log" -RedirectStandardError "$Out\logs\$n.err"
    $null = $p.Handle; $p.PriorityClass = "BelowNormal"; $p.WaitForExit()
    if (-not (Select-String "$Out\logs\$n.log" -Pattern "^DEVICE GPU" -Quiet)) { "STOPPED: $n did not use the graphics card"; break }
    if (-not (Select-String "$Out\logs\$n.log" -Pattern "^DONE" -Quiet)) { "FAILED: $n, see $Out\logs\$n.err"; continue }
    # encode.py wants frames counted from 00000
    $e = "$Out\frames\${n}_enc"; New-Item -ItemType Directory -Force $e | Out-Null; $i = 0
    foreach ($q in Get-ChildItem "$Out\frames\$n" -Filter "?????.png" | Sort-Object Name) { Copy-Item $q.FullName ("$e\{0:d5}.png" -f $i); $i++ }
    & $b -b --factory-startup -P "$here\encode.py" -- $e "$Out\$n.mp4" ($s[4] - $s[3] + 1) 2>$null | Select-String "ENCODED|MISSING" | ForEach-Object { $_.Line }
    Remove-Item -Recurse -Force $e; "{0:HH:mm}  {1}  {2} frames  {3:n1} min" -f (Get-Date), $n, $i, ((Get-Date) - $t).TotalMinutes
}
"FINISHED"
