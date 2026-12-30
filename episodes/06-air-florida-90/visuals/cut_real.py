"""Cut the short real clips from the full videos in footage/Youtube into visuals/clips (30 fps, no sound, picture untouched).
python -I cut_real.py [name ...]     prints the picture's left and right edge (old 4:3 film has black bars)"""
import av, glob, pathlib, sys
import numpy as np
from fractions import Fraction
H = pathlib.Path(__file__).resolve().parent
S, O = H.parent / "footage/Youtube", H / "clips"
CBS, WJLA, WUSA, CORD, STORY = "From the archives", "AIR FLORIDA CRASH", "The moment", "The First Rescue", "Patricia"
C = {  # name: (video, from, to) in seconds
    "clip_cbs_heli_front": (CBS, 208.6, 212.3), "clip_wusa_hover": (WUSA, 135.1, 138.8), "clip_wjla_on_the_line": (WJLA, 4.3, 8.0),
    "clip_wusa_turn": (WUSA, 98.0, 101.8), "clip_cbs_heli_bridge": (CBS, 275.2, 279.0),
    # later chapters
    "clip_cbs_heli_bridge2": (CBS, 279.0, 281.0), "clip_cbs_line_down": (CBS, 156.5, 160.2), "clip_cbs_bank": (CBS, 160.7, 164.5), "clip_cbs_empty_ring": (CBS, 168.0, 171.8),
    "clip_cbs_stiley": (CBS, 352.4, 360.4), "clip_cbs_waters_edge": (CBS, 193.0, 197.6), "clip_cbs_heli_turn": (CBS, 212.3, 216.9), "clip_wjla_carried": (WJLA, 8.0, 11.0),
    "clip_wjla_windsor_skid": (WJLA, 18.0, 23.5), "clip_wjla_skids": (WJLA, 26.0, 29.4), "clip_wjla_skutnik_swims": (WJLA, 56.8, 62.0), "clip_wjla_skutnik_reaches": (WJLA, 62.0, 66.0),
    "clip_usher_cord": (CORD, 11.0, 19.0), "clip_usher_story": (STORY, 6.4, 12.4),
    "clip_usher_feet": (STORY, 54.3, 57.3), "clip_usher_tied": (STORY, 17.2, 22.2),  # Shorts, in step with s2-real1 (54.69) and s2-real2 (17.59)
}
for n in sys.argv[1:] or C:
    key, a, b = C[n]
    src = [f for f in glob.glob(str(S / "*")) if pathlib.Path(f).name.startswith(key)][0]
    ic = av.open(src); v = ic.streams.video[0]; v.thread_type = "AUTO"; ic.seek(int(a * 1e6))
    oc = av.open(str(O / f"{n}.mp4"), "w"); s = oc.add_stream("libx264", rate=30); s.width, s.height, s.pix_fmt = v.width, v.height, "yuv420p"; s.options = {"crf": "14", "preset": "fast"}; s.gop_size = 15
    k, total, col, jumps, prev = 0, round((b - a) * 30), 0, [], None
    for f in ic.decode(v):
        if f.time < a - 1e-3: continue
        g = f.to_ndarray(format="gray"); col = np.maximum(col, g[80:-80].mean(0)); sm = g[::8, ::8].astype(int)
        if prev is not None and abs(sm - prev).mean() > 28: jumps.append(round(k / 30, 2))
        prev = sm; o = f.reformat(format="yuv420p")
        while k < total and a + k / 30 <= f.time + 1e-3:
            o.pts, o.time_base = k, Fraction(1, 30)
            for p in s.encode(o): oc.mux(p)
            k += 1
        if k >= total: break
    for p in s.encode(): oc.mux(p)
    oc.close(); x = np.where(col > 24)[0]
    print(n, round(k / 30, 2), "s  edges %.4f %.4f" % (x[0] / v.width, (x[-1] + 1) / v.width), "cuts inside:", jumps or "none", flush=True)
