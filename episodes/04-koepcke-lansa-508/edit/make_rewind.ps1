# Ep04 "the Rewind" (#101, e01 "Now forget that she lived."): the key placements backwards in 4.6 s, landing on the boat.
# Same recipe as ep02's RW_REWIND (edit README v5): each piece reversed and sped up, then faint scan lines, a 3 px
# chroma split and grain. Pieces = second uses of existing placements (the Rewind's point), not new footage:
#   #87 MEN_UNDER_ROOF -> #79 SHELTER_A -> #73 RIVER_OPEN -> #61 PLANE_CANOPY -> #51 TRICKLE -> #37 SEAT_ROW_FOREST
#   (each 2 s of source, reversed, x3.33 = 0.6 s), then #77b BOAT_BANK2 (2 s reversed at x2 = 1.0 s) = 4.6 s.
# Output: remotion/public/episodes/04/media/RW_REWIND.mp4 (gitignored). Rerun after any clip change.
$ErrorActionPreference = "Stop"
$ff = "E:\Arpan_yt_std\tools\third_party\voice_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"
$ep = Split-Path $PSScriptRoot -Parent
$flow = Join-Path $ep "flow"
$out = Join-Path (Split-Path (Split-Path $ep -Parent) -Parent) "remotion\public\episodes\04\media\RW_REWIND.mp4"
$pieces = @(
  @("AI_CLIP_MEN_UNDER_ROOF.mp4", 2.0, 3.33),
  @("AI_CLIP_SHELTER_A.mp4", 4.0, 3.33),
  @("AI_CLIP_RIVER_OPEN.mp4", 2.0, 3.33),
  @("AI_CLIP_PLANE_CANOPY.mp4", 1.0, 3.33),
  @("AI_CLIP_TRICKLE.mp4", 2.0, 3.33),
  @("AI_CLIP_SEAT_ROW_FOREST.mp4", 2.0, 3.33),
  @("AI_CLIP_BOAT_BANK2.mp4", 1.5, 2.0)
)
$args = @("-y", "-loglevel", "error")
$fc = @()
for ($i = 0; $i -lt $pieces.Count; $i++) {
  $p = $pieces[$i]
  $args += @("-ss", "$($p[1])", "-t", "2", "-i", (Join-Path $flow $p[0]))
  $fc += "[$($i):v]scale=1920:1080,setsar=1,fps=30,reverse,setpts=PTS/$($p[2])[p$i]"
}
$cat = (0..($pieces.Count - 1) | ForEach-Object { "[p$_]" }) -join ""
$fc += "$($cat)concat=n=$($pieces.Count):v=1:a=0,eq=contrast=1.08:saturation=0.8,rgbashift=rh=3:bh=-3,drawgrid=w=iw:h=4:t=1:c=black@0.16,noise=alls=7:allf=t[v]"
$args += @("-filter_complex", ($fc -join ";"), "-map", "[v]", "-an", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30", $out)
& $ff @args
Write-Output "Rewind -> $out"
