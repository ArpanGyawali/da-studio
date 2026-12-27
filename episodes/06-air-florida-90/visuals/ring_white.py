"""Recolour the orange float ring to off-white (the real ring was white). Orange pixels only; the round lights are near white already, and yellow (the vest) is left alone.
python -I ring_white.py SRC_DIR OUT_DIR name [name ...]"""
import av, sys, numpy as np, pathlib
S, O = map(pathlib.Path, sys.argv[1:3])
def step(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
for n in sys.argv[3:]:
    ic = av.open(str(S / f"{n}.mp4")); v = ic.streams.video[0]; v.thread_type = "AUTO"
    oc = av.open(str(O / f"{n}.mp4"), "w"); s = oc.add_stream("libx264", rate=30); s.width, s.height, s.pix_fmt = v.width, v.height, "yuv420p"; s.options = {"crf": "15", "preset": "fast"}; s.gop_size = 15
    for f in ic.decode(v):
        a = f.to_ndarray(format="rgb24").astype(np.float32) / 255
        r, g, b = a[..., 0], a[..., 1], a[..., 2]
        mx, mn = r, np.minimum(g, b); sat = (mx - mn) / np.maximum(mx, 1e-3)
        m = step(sat, .16, .34) * step(r, .30, .50) * step(r - g, .04, .10) * (g >= b)
        m *= 1 - step((g - b) / np.maximum(r - b, 1e-3), .60, .74)  # yellow (the life vest) stays yellow
        lum = .55 * r + .35 * g + .1 * b
        tgt = np.stack([lum * .97, lum * .975, lum * .98], -1)
        a = a + (tgt - a) * m[..., None]
        fr = av.VideoFrame.from_ndarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8), format="rgb24")
        for p in s.encode(fr): oc.mux(p)
    for p in s.encode(): oc.mux(p)
    oc.close(); print(n, "done", flush=True)
