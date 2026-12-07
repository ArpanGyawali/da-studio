param([string]$tiles, [string]$out, [int]$W = 3840, [int]$H = 2159, [int]$z = 12,
  [double]$lonW = -75.72, [double]$lonE = -74.53, [double]$latN = -9.11, [double]$latS = -9.77,
  [double]$exag = 3.0, [double]$az = 315, [double]$alt = 40, [double]$gain = 260)
# Shaded relief from AWS Terrain Tiles (terrarium PNG) on the trek_base grid (linear lon/lat).
# Output: grayscale where FLAT = mid-grey (128), lit slopes lighter, shadowed slopes darker,
# for an overlay / soft-light blend over the topo sheets.
Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @'
using System; using System.Drawing; using System.Drawing.Imaging; using System.Runtime.InteropServices;
public static class Relief {
  public static float[] Mosaic(string dir, int z, int x0, int x1, int y0, int y1, out int mw, out int mh) {
    mw = (x1 - x0 + 1) * 256; mh = (y1 - y0 + 1) * 256; var e = new float[mw * mh];
    for (int tx = x0; tx <= x1; tx++) for (int ty = y0; ty <= y1; ty++) {
      using (var b = new Bitmap(System.IO.Path.Combine(dir, z + "_" + tx + "_" + ty + ".png"))) {
        var d = b.LockBits(new Rectangle(0, 0, 256, 256), ImageLockMode.ReadOnly, PixelFormat.Format24bppRgb);
        var buf = new byte[d.Stride * 256]; Marshal.Copy(d.Scan0, buf, 0, buf.Length); b.UnlockBits(d);
        for (int j = 0; j < 256; j++) for (int i = 0; i < 256; i++) {
          int k = j * d.Stride + i * 3; // BGR
          float v = (buf[k + 2] * 256f + buf[k + 1] + buf[k] / 256f) - 32768f;
          e[((ty - y0) * 256 + j) * mw + (tx - x0) * 256 + i] = v;
        }
      }
    }
    return e;
  }
  public static void Shade(string dir, string outPath, int W, int H, int z, double lonW, double lonE, double latN, double latS,
                           double exag, double az, double alt, double gain, out float emin, out float emax) {
    double n = Math.Pow(2, z);
    Func<double, double> TX = lon => (lon + 180) / 360 * n;
    Func<double, double> TY = lat => { double p = lat * Math.PI / 180; return (1 - Math.Log(Math.Tan(p) + 1 / Math.Cos(p)) / Math.PI) / 2 * n; };
    int x0 = (int)Math.Floor(TX(lonW)), x1 = (int)Math.Floor(TX(lonE)), y0 = (int)Math.Floor(TY(latN)), y1 = (int)Math.Floor(TY(latS));
    int mw, mh; var m = Mosaic(dir, z, x0, x1, y0, y1, out mw, out mh);
    // resample to the output grid (bilinear)
    var g = new float[W * H]; emin = float.MaxValue; emax = float.MinValue;
    for (int j = 0; j < H; j++) {
      double lat = latN - (j + 0.5) / H * (latN - latS); double gy = (TY(lat) - y0) * 256 - 0.5;
      for (int i = 0; i < W; i++) {
        double lon = lonW + (i + 0.5) / W * (lonE - lonW); double gx = (TX(lon) - x0) * 256 - 0.5;
        int ix = Math.Max(0, Math.Min(mw - 2, (int)gx)), iy = Math.Max(0, Math.Min(mh - 2, (int)gy));
        double fx = gx - ix, fy = gy - iy;
        double v = m[iy * mw + ix] * (1 - fx) * (1 - fy) + m[iy * mw + ix + 1] * fx * (1 - fy) + m[(iy + 1) * mw + ix] * (1 - fx) * fy + m[(iy + 1) * mw + ix + 1] * fx * fy;
        g[j * W + i] = (float)v; if (v < emin) emin = (float)v; if (v > emax) emax = (float)v;
      }
    }
    double midLat = (latN + latS) / 2 * Math.PI / 180;
    double dx = (lonE - lonW) / W * 111320 * Math.Cos(midLat), dy = (latN - latS) / H * 110600;
    double zen = (90 - alt) * Math.PI / 180, azr = (360 - az + 90) * Math.PI / 180, flat = Math.Cos(zen);
    var bmp = new Bitmap(W, H, PixelFormat.Format24bppRgb);
    var bd = bmp.LockBits(new Rectangle(0, 0, W, H), ImageLockMode.WriteOnly, PixelFormat.Format24bppRgb);
    var ob = new byte[bd.Stride * H];
    for (int j = 0; j < H; j++) for (int i = 0; i < W; i++) {
      Func<int, int, float> E = (a, b) => g[Math.Max(0, Math.Min(H - 1, j + b)) * W + Math.Max(0, Math.Min(W - 1, i + a))];
      // Horn 3x3 over a 2-px step (a little smoothing against canopy noise)
      double dzdx = ((E(2, -2) + 2 * E(2, 0) + E(2, 2)) - (E(-2, -2) + 2 * E(-2, 0) + E(-2, 2))) / (8 * 2 * dx) * exag;
      double dzdy = ((E(-2, 2) + 2 * E(0, 2) + E(2, 2)) - (E(-2, -2) + 2 * E(0, -2) + E(2, -2))) / (8 * 2 * dy) * exag;
      double slope = Math.Atan(Math.Sqrt(dzdx * dzdx + dzdy * dzdy));
      double aspect = Math.Atan2(dzdy, -dzdx);
      double sh = Math.Cos(zen) * Math.Cos(slope) + Math.Sin(zen) * Math.Sin(slope) * Math.Cos(azr - aspect);
      int v = (int)Math.Round(128 + (sh - flat) * gain); v = Math.Max(0, Math.Min(255, v));
      int k = j * bd.Stride + i * 3; ob[k] = ob[k + 1] = ob[k + 2] = (byte)v;
    }
    Marshal.Copy(ob, 0, bd.Scan0, ob.Length); bmp.UnlockBits(bd);
    var enc = Array.Find(ImageCodecInfo.GetImageEncoders(), c => c.MimeType == "image/jpeg");
    var ps = new EncoderParameters(1); ps.Param[0] = new EncoderParameter(System.Drawing.Imaging.Encoder.Quality, 90L);
    bmp.Save(outPath, enc, ps); bmp.Dispose();
  }
}
'@
$emin = 0.0; $emax = 0.0
[Relief]::Shade($tiles, $out, $W, $H, $z, $lonW, $lonE, $latN, $latS, $exag, $az, $alt, $gain, [ref]$emin, [ref]$emax)
"relief -> $out  (elevation $([int]$emin)..$([int]$emax) m, exaggeration x$exag)"
