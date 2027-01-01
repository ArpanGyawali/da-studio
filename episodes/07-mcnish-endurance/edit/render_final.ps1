# Episode 07 final film on the laptop, in parts of 2 minutes. Run it again to go on after a stop: finished parts are kept.
# Before every part it waits until no Blender runs, the graphics card has been quiet for a minute and 3 GB of memory is free.
# After the last part it joins the picture and the sound, and measures the finished file.
param([double]$MaxWaitHours = 9, [int]$Step = 120)
$ep = Split-Path $PSScriptRoot; $repo = Split-Path (Split-Path $ep); $fin = "$PSScriptRoot\final"; $parts = "$fin\parts"; $log = "$fin\render.log"
$ff = "E:\Arpan_yt_std\tools\third_party\voice_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"
$mix = "$ep\sound\bulk\mix\ep07_mix_v2.wav"; $out = "$fin\ep07_mcnish_final_1080.mp4"
New-Item -ItemType Directory -Force $parts | Out-Null
function Write-Log($t) { $l = "$(Get-Date -Format 'dd HH:mm:ss') $t"; $l; Add-Content $log $l -Encoding utf8 }
$cut = Get-Content "$repo\remotion\src\Ep07Edit\cut07.json" -Raw -Encoding utf8 | ConvertFrom-Json; $len = $cut.frames / 30; $n = [math]::Ceiling($len / $Step)
$env:Path = "E:\Arpan_yt_extra\tools\node;$env:Path"; $env:CONCURRENCY = "2"; Set-Location "$repo\remotion"
$until = (Get-Date).AddHours($MaxWaitHours)
function Wait-Free {
  $quiet = 0; $said = $false
  while ($quiet -lt 12) {
    if ((Get-Date) -gt $until) { Write-Log "STOPPED: the card was still busy"; exit 3 }
    $u = [int]((nvidia-smi --query-gpu=utilization.gpu --format=csv,noheader,nounits) | Select-Object -First 1)
    $ram = (Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1MB
    if ($u -lt 25 -and $ram -gt 3 -and -not (Get-Process blender -ErrorAction Ignore)) { $quiet++ } else { $quiet = 0; if (-not $said) { Write-Log ("waiting: card {0} %, {1:n1} GB free" -f $u, $ram); $said = $true } }
    Start-Sleep -Seconds 5
  }
}
for ($k = 0; $k -lt $n; $k++) {
  $p = "$parts\part_{0:00}.mp4" -f $k; if (Test-Path $p) { continue }
  $a = $k * $Step; $b = [math]::Min($len, $a + $Step); $bs = $b.ToString([Globalization.CultureInfo]::InvariantCulture); $tmp = "$parts\doing_{0:00}.mp4" -f $k; $ok = $false
  foreach ($try in 1, 2) {
    Wait-Free; Write-Log "part $($k + 1) of $n, try $try"
    node scripts/render-ep07.mjs full $tmp $a $bs
    if ($LASTEXITCODE -eq 0) { $ok = $true; break }
    Write-Log "part $($k + 1) failed with code $LASTEXITCODE"
  }
  if (-not $ok) { Write-Log "STOPPED at part $($k + 1)"; exit 1 }
  Move-Item $tmp $p -Force; Write-Log "part $($k + 1) done"
}
$list = "$parts\list.txt"; [IO.File]::WriteAllLines($list, [string[]](0..($n - 1) | ForEach-Object { "file 'part_{0:00}.mp4'" -f $_ }))
& $ff -y -v error -f concat -safe 0 -i $list -i $mix -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart $out
if ($LASTEXITCODE) { Write-Log "STOPPED: joining failed"; exit 1 }
Write-Log "film written: $([int]((Get-Item $out).Length / 1MB)) MB"
cmd /c "`"$ff`" -hide_banner -i `"$out`" -map 0:a -af ebur128=peak=true -f null - 2>&1" | Select-String "Duration|Stream|^\s+(I|Peak):" | Select-Object -Last 8 | ForEach-Object { Write-Log $_.Line.Trim() }
Write-Log "ALL DONE"
