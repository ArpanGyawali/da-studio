param([string]$outDir, [int]$z = 12, [double]$lonW = -75.72, [double]$lonE = -74.53, [double]$latN = -9.11, [double]$latS = -9.77)
# AWS Open Data "Terrain Tiles" (terrarium PNG encoding), public, no login.
$n = [Math]::Pow(2, $z)
function TX([double]$lon) { [Math]::Floor(($lon + 180) / 360 * $n) }
function TY([double]$lat) { $p = $lat * [Math]::PI / 180; [Math]::Floor((1 - [Math]::Log([Math]::Tan($p) + 1 / [Math]::Cos($p)) / [Math]::PI) / 2 * $n) }
$x0 = TX $lonW; $x1 = TX $lonE; $y0 = TY $latN; $y1 = TY $latS
New-Item -ItemType Directory -Force $outDir | Out-Null
$count = 0; $bytes = 0
for ($x = $x0; $x -le $x1; $x++) { for ($y = $y0; $y -le $y1; $y++) {
  $f = Join-Path $outDir "$z`_$x`_$y.png"
  if (-not (Test-Path $f)) { Invoke-WebRequest "https://s3.amazonaws.com/elevation-tiles-prod/terrarium/$z/$x/$y.png" -OutFile $f -UseBasicParsing }
  $count++; $bytes += (Get-Item $f).Length
} }
"tiles x ${x0}..${x1}, y ${y0}..${y1}: $count files, {0:N1} MB" -f ($bytes / 1MB)
