# Ep04: make edit-ready video copies for Remotion (H.264 CRF 18, 1920x1080, 24 fps, no audio).
# Output: remotion/public/episodes/04/media/ (gitignored). Existing outputs newer than their source are skipped;
# pass -Force to redo everything.
#   powershell -ExecutionPolicy Bypass -File episodes/04-koepcke-lansa-508/edit/prep_media.ps1 [-Force]
# Fixes come from flow/CLIP_REVIEW.md:
#   SANDAL_STEP    1280x720 source: fixed 800x450 punch-in (1.6x) at x180 y230 on the front foot; keeps the second
#                  foot (right edge from ~1 s) out of frame.
#   MEN_UNDER_ROOF used as is from flow/ (creator, 7 Dec 2026: the AI faces are not recognisable people, no blur).
#   THICKET        first 6 s only.   MEN_BOARD  first 3.5 s only.
#   STOCK_*        Pexels picks transcoded to 1080p (s48 starts at 7 s to skip a boat).
param([switch]$Force)
$ErrorActionPreference = 'Stop'
$ff   = 'E:\Arpan_yt_std\tools\third_party\voice_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe'
$repo = (Resolve-Path (Join-Path $PSScriptRoot '..\..\..')).Path
$ep   = Join-Path $repo 'episodes\04-koepcke-lansa-508'
$flow = Join-Path $ep 'flow'
$stk  = Join-Path $ep 'footage\stock'
$out  = Join-Path $repo 'remotion\public\episodes\04\media'
New-Item -ItemType Directory -Force $out | Out-Null

$fit  = 'scale=1920:1080:force_original_aspect_ratio=decrease:flags=lanczos,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1'
$enc  = @('-c:v','libx264','-preset','slow','-crf','18','-pix_fmt','yuv420p','-r','24','-an','-movflags','+faststart')

$jobs = @(
  @{ src = "$flow\AI_CLIP_SANDAL_STEP.mp4";    dst = 'AI_SANDAL_STEP_crop.mp4';   vf = "crop=800:450:180:230,$fit"; t = $null }
  @{ src = "$flow\AI_CLIP_THICKET.mp4";        dst = 'AI_THICKET_0-6s.mp4';        vf = $fit; t = '6' }
  @{ src = "$flow\AI_CLIP_MEN_BOARD.mp4";      dst = 'AI_MEN_BOARD_0-3.5s.mp4';    vf = $fit; t = '3.5' }
)
# start offsets for stock clips whose opening shows something we must not use
$stockStart = @{ 's48' = '7' }   # s48: a moored boat at the riverbank in the first ~6 s
Get-ChildItem $stk -Filter 'ep04_s*.mp4' | ForEach-Object {
  $shot = ($_.Name -split '_')[1]
  $jobs += @{ src = $_.FullName; dst = ($_.BaseName + '_1080.mp4'); vf = $fit; t = $null; ss = $stockStart[$shot] }
}

foreach ($j in $jobs) {
  if (-not (Test-Path $j.src)) { Write-Warning "missing source: $($j.src)"; continue }
  $dst = Join-Path $out $j.dst
  if (-not $Force -and (Test-Path $dst) -and ((Get-Item $dst).LastWriteTime -ge (Get-Item $j.src).LastWriteTime)) {
    Write-Host "up to date: $($j.dst)"; continue
  }
  $a = @('-hide_banner','-loglevel','error','-y')
  if ($j.ss) { $a += @('-ss',$j.ss) }
  $a += @('-i',$j.src)
  if ($j.t) { $a += @('-t',$j.t) }
  $a += @('-vf',$j.vf) + $enc + @($dst)
  & $ff @a
  if ($LASTEXITCODE -ne 0) { throw "ffmpeg failed on $($j.src)" }
  Write-Host "wrote: $($j.dst)"
}
