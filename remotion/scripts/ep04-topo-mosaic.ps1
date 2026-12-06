# Build the Ep04 trek-map base from the US DMA/NIMA series J632 1:100,000 sheets.
# Sheet numbers (1751, 1951, ...) are grid numbers, not years.
#
#   powershell -File remotion/scripts/ep04-topo-mosaic.ps1 -outDir <dir>
#
# Inputs: the page-1 JPEGs in episodes/04-koepcke-lansa-508/footage/stills (Commons, PCL Map
# Collection). Each sheet's map frame (neatline, px L,T,R,B) was read from its corner labels on
# 7 Dec 2026; if a sheet is re-downloaded at another size, re-measure its frame.
# Output: trek_base.jpg (the crop window, 16:9) and mosaic_overview.jpg (whole mosaic, seam check).
# The crop maps lon/lat linearly to the frame: x = (lon - lonW) / (lonE - lonW), y = (latN - lat) / (latN - latS).
param(
  [string]$outDir = "$PSScriptRoot\..\public\episodes\04\map",
  [double]$lonW = -75.72, [double]$lonE = -74.53, [double]$latN = -9.09, [double]$latS = -9.75,
  [int]$outW = 3840
)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$st = "$PSScriptRoot\..\..\episodes\04-koepcke-lansa-508\footage\stills"
# w/e = west/east lon of the frame, n/s = north/south lat.
$sheets = @(
  @{ f = 'M03d_Aguaytia-1752-100k_3840.jpg';        w = -75.9667; e = -75.5; n = -9.0; s = -9.5;  fr = @(341, 114, 3322, 3328) },
  @{ f = 'M04c_Panao-1751-100k_3840.jpg';           w = -76.0;    e = -75.5; n = -9.5; s = -10.0; fr = @(129, 189, 3320, 3407) },
  @{ f = 'M03c_Santa-Rosa-1953-100k_3840.jpg';      w = -75.0;    e = -74.5; n = -8.5; s = -9.0;  fr = @(152, 152, 3346, 3322) },
  @{ f = 'M03b_Sungaroyacu-1852-100k_1920.jpg';     w = -75.5;    e = -75.0; n = -9.0; s = -9.5;  fr = @(39, 67, 1824, 1864) },
  @{ f = 'M03_Puerto-Inca-1952-100k_3840.jpg';      w = -75.0;    e = -74.5; n = -9.0; s = -9.5;  fr = @(314, 154, 3447, 3299) },
  @{ f = 'M04b_Codo-del-Pozuzo-1851-100k_1920.jpg'; w = -75.5;    e = -75.0; n = -9.5; s = -10.0; fr = @(30, 94, 1834, 1895) },
  @{ f = 'M04_Yuyapichis-1951-100k_1920.jpg';       w = -75.0;    e = -74.5; n = -9.5; s = -10.0; fr = @(64, 67, 1756, 1773) }
)
# Mosaic: lon -76.0..-74.5, lat -8.5..-10.0. px per degree of latitude; lon scaled by cos(lat) so km are square.
$LON0 = -76.0; $LAT0 = -8.5
$ppd = 3400.0
$k = [math]::Cos(9.4 * [math]::PI / 180)
$X = { param($lon) ($lon - $LON0) * $ppd * $k }
$Y = { param($lat) ($LAT0 - $lat) * $ppd }
$mw = [int](& $X -74.5); $mh = [int](& $Y -10.0)
$mos = New-Object System.Drawing.Bitmap $mw, $mh
$g = [System.Drawing.Graphics]::FromImage($mos)
$g.Clear([System.Drawing.Color]::FromArgb(255, 200, 220, 190))
$g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
# Tone match: the scans differ in paper tint. Measure each sheet's mean colour over its tinted
# (green, not white "datos insuficientes") pixels and scale its channels to the average tint.
if (-not ('Tint' -as [type])) {
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @"
using System; using System.Drawing; using System.Drawing.Imaging; using System.Runtime.InteropServices;
public static class Tint {
  public static double[] Mean(string path, int l, int t, int r, int b) {
    using (var bmp = new Bitmap(path)) {
      var d = bmp.LockBits(new Rectangle(l, t, r - l, b - t), ImageLockMode.ReadOnly, PixelFormat.Format24bppRgb);
      int s = d.Stride, w = r - l, h = b - t; var p = new byte[s * h]; Marshal.Copy(d.Scan0, p, 0, p.Length); bmp.UnlockBits(d);
      double sb = 0, sg = 0, sr = 0; long n = 0;
      for (int y = 0; y < h; y += 3) for (int x = 0; x < w; x += 3) {
        int i = y * s + x * 3; int B = p[i], G = p[i + 1], R = p[i + 2];
        if (G > 150 && G > R + 10 && G > B + 4) { sb += B; sg += G; sr += R; n++; }
      }
      return new double[] { sr / n, sg / n, sb / n };
    }
  }
}
"@
}
foreach ($s in $sheets) { $fr = $s.fr; $s.tint = [Tint]::Mean((Join-Path $st $s.f), $fr[0], $fr[1], $fr[2], $fr[3]) }
$avg = 0..2 | ForEach-Object { $c = $_; ($sheets | ForEach-Object { $_.tint[$c] } | Measure-Object -Average).Average }
foreach ($s in $sheets) {
  $fr = $s.fr
  $img = [System.Drawing.Image]::FromFile((Join-Path $st $s.f))
  $dx0 = [int](& $X $s.w); $dx1 = [int](& $X $s.e); $dy0 = [int](& $Y $s.n); $dy1 = [int](& $Y $s.s)
  $dst = New-Object System.Drawing.Rectangle $dx0, $dy0, ($dx1 - $dx0 + 1), ($dy1 - $dy0 + 1)
  $cm = New-Object System.Drawing.Imaging.ColorMatrix
  $cm.Matrix00 = [single]($avg[0] / $s.tint[0]); $cm.Matrix11 = [single]($avg[1] / $s.tint[1]); $cm.Matrix22 = [single]($avg[2] / $s.tint[2])
  $ia = New-Object System.Drawing.Imaging.ImageAttributes
  $ia.SetColorMatrix($cm)
  $g.DrawImage($img, $dst, $fr[0], $fr[1], ($fr[2] - $fr[0] + 1), ($fr[3] - $fr[1] + 1), [System.Drawing.GraphicsUnit]::Pixel, $ia)
  "{0}: tint {1:N0},{2:N0},{3:N0}" -f $s.f, $s.tint[0], $s.tint[1], $s.tint[2]
  $ia.Dispose(); $img.Dispose()
}
$g.Dispose()
$codec = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object { $_.MimeType -eq 'image/jpeg' }
$ep = New-Object System.Drawing.Imaging.EncoderParameters 1
$ep.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter ([System.Drawing.Imaging.Encoder]::Quality), 90L
New-Item -ItemType Directory -Force $outDir | Out-Null
$ov = New-Object System.Drawing.Bitmap 1200, ([int](1200 * $mh / $mw))
$go = [System.Drawing.Graphics]::FromImage($ov); $go.InterpolationMode = 'HighQualityBicubic'
$go.DrawImage($mos, 0, 0, $ov.Width, $ov.Height)
# crop window outline on the overview
$sc = 1200.0 / $mw
$pen = New-Object System.Drawing.Pen ([System.Drawing.Color]::Red), 2
$go.DrawRectangle($pen, [int]((& $X $lonW) * $sc), [int]((& $Y $latN) * $sc), [int]((& $X $lonE) * $sc - (& $X $lonW) * $sc), [int]((& $Y $latS) * $sc - (& $Y $latN) * $sc))
$go.Dispose()
$ov.Save((Join-Path $outDir 'mosaic_overview.jpg'), $codec, $ep); $ov.Dispose()
$cx0 = & $X $lonW; $cx1 = & $X $lonE; $cy0 = & $Y $latN; $cy1 = & $Y $latS
$cw = $cx1 - $cx0; $ch = $cy1 - $cy0
$outH = [int]($outW * $ch / $cw)
$crop = New-Object System.Drawing.Bitmap $outW, $outH
$gc = [System.Drawing.Graphics]::FromImage($crop); $gc.InterpolationMode = 'HighQualityBicubic'
$gc.DrawImage($mos, (New-Object System.Drawing.Rectangle 0, 0, $outW, $outH), [int]$cx0, [int]$cy0, [int]$cw, [int]$ch, [System.Drawing.GraphicsUnit]::Pixel)
$gc.Dispose()
$crop.Save((Join-Path $outDir 'trek_base.jpg'), $codec, $ep); $crop.Dispose(); $mos.Dispose()
"crop lon $lonW..$lonE lat $latN..$latS -> ${outW}x$outH (aspect {0:N3})" -f ($outW / $outH)
