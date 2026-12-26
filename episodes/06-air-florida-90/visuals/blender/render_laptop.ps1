# Renders the 3D shots on this laptop's graphics card. Finished frames are kept: stop any time, run again to continue.
# powershell -ExecutionPolicy Bypass -File render_laptop.ps1 [-Only river_up,river_fall] [-Samples 48] [-Hours 9] [-Last 99999]
param([string]$Only = "", [int]$Samples = 48, [double]$Hours = 99, [int]$Last = 99999, [string]$Out = "E:\Arpan_yt_extra\Decision Altitude\ep06_3d")
$b = "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"; $here = $PSScriptRoot; $end = (Get-Date).AddHours($Hours)
New-Item -ItemType Directory -Force "$Out\frames", "$Out\logs" | Out-Null
$first = "river_up","river_fall","river_reveal","river_hero","river_top","river_lastlight","cabin_pull","cabin_aisle","jets_parked","gauge_rise","runway_roll","runway_slow","runway_ghost","runway_stop80","runway_stop120","runway_stopoff","runway_lift"
$all = Get-Content "$here\spartan\shots.txt" | Where-Object { $_.Trim() } | ForEach-Object { $p = $_.Trim() -split "\s+"; ($p[0] -replace "\.py$", "") + "_" + $p[1] }
$list = @($first | Where-Object { $all -contains $_ }) + @($all | Where-Object { $first -notcontains $_ })
if ($Only) { $list = $Only -split "," }
foreach ($n in $list) {
    if ((Get-Date) -gt $end) { "Time is up: stopping before $n"; break }
    if (Test-Path "$Out\$n.mp4") { continue }
    $f, $shot = $n -split "_", 2; $t = Get-Date
    $a = "-b --factory-startup -P `"$here\$f.py`" -- `"$Out\frames\$n`" --shot $shot --w 1920 --samples $Samples --last $Last --gpu"
    $p = Start-Process $b -ArgumentList $a -PassThru -WindowStyle Hidden -RedirectStandardOutput "$Out\logs\$n.log" -RedirectStandardError "$Out\logs\$n.err"
    $null = $p.Handle; $p.PriorityClass = "BelowNormal"; $p.WaitForExit()
    if (-not (Select-String "$Out\logs\$n.log" -Pattern "^DEVICE GPU" -Quiet)) { "STOPPED: $n did not use the graphics card, see $Out\logs\$n.log"; break }
    if (-not (Select-String "$Out\logs\$n.log" -Pattern "^DONE" -Quiet)) { "FAILED: $n, see $Out\logs\$n.err"; continue }
    if ($Last -eq 99999) { & $b -b --factory-startup -P "$here\encode.py" -- "$Out\frames\$n" "$Out\$n.mp4" 2>$null | Select-String "ENCODED|MISSING" | ForEach-Object { $_.Line } }
    "{0:HH:mm}  {1}  {2} frames  {3:n0} min" -f (Get-Date), $n, @(Get-ChildItem "$Out\frames\$n" -Filter "?????.png").Count, ((Get-Date) - $t).TotalMinutes
}
"FINISHED: $(@(Get-ChildItem $Out -Filter *.mp4).Count) of $($all.Count) shots are ready in $Out"