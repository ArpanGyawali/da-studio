# New Zealand in the same polar view as coast.py (unit = degrees from the pole, 0 degrees of longitude up).
#   python coast_nz.py ne_10m_land.geojson        Natural Earth 1:10m, public domain
import json, math, pathlib, sys
def simp(p, eps):   # Douglas-Peucker, iterative (the same as in coast.py, which runs as a whole when imported)
    keep = [False] * len(p); keep[0] = keep[-1] = True; st = [(0, len(p) - 1)]
    while st:
        a, b = st.pop(); (x1, y1), (x2, y2) = p[a], p[b]; L = math.hypot(x2 - x1, y2 - y1); best, k = 0, 0
        for i in range(a + 1, b):
            x, y = p[i]; d = abs((x2 - x1) * (y1 - y) - (x1 - x) * (y2 - y1)) / L if L > 1e-9 else math.hypot(x - x1, y - y1)
            if d > best: best, k = d, i
        if best > eps: keep[k] = True; st += [(a, k), (k, b)]
    return [q for q, z in zip(p, keep) if z]
out = []
for ft in json.load(open(sys.argv[1], encoding="utf-8"))["features"]:
    g = ft["geometry"]
    for p in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]):
        q = p[0]
        if min(a[0] for a in q) > 165 and max(a[0] for a in q) < 179.9 and max(a[1] for a in q) < -33.5 and min(a[1] for a in q) > -48:
            c = simp([((90 + y) * math.sin(math.radians(x)), -(90 + y) * math.cos(math.radians(x))) for x, y, *_ in q], .03)
            if len(c) > 6: out.append([[round(x, 2), round(y, 2)] for x, y in c])
f = pathlib.Path(__file__).resolve().parents[3] / "remotion/src/Ep07Edit/nz07.json"
f.write_text(json.dumps(out, separators=(",", ":"))); print(len(out), sum(map(len, out)), f.stat().st_size)
