"""shots_rows.txt + the voice timeline + the word times -> remotion/src/Ep07Edit/cut07.json. No time is typed by hand.
  python edit/build_cut.py [v1|v2|v3]      default: the newest voice version that exists
A row starts at an equal share of its line, or on a spoken phrase (CUE). SPEC says which part of a clip or photo is used.
"""
import collections, csv, json, pathlib, re, sys
E = pathlib.Path(__file__).resolve().parent.parent
R = E.parents[1] / "remotion"; PUB = R / "public/episodes/07"
ver = next((a for a in sys.argv[1:] if a != "-a"), None) or max(p.stem[-2:] for p in (E / "voice").glob("timeline_en_v?.csv"))
rd = lambda p: list(csv.DictReader(open(E / p, encoding="utf-8")))
tl = {r["id"]: r for r in rd(f"voice/timeline_en_{ver}.csv")}
words = collections.defaultdict(list)
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
for w in rd(f"voice/words_en_{ver}.csv"): words[w["id"]].append((norm(w["word"]), float(w["start"])))
text = dict(l.split("|", 1) for l in (E / "voice/lines_en.txt").read_text(encoding="utf-8").splitlines() if "|" in l)
rows = collections.OrderedDict()
for l in (E / "shots_rows.txt").read_text(encoding="utf-8").splitlines():
    if l.strip() and not l.startswith("#"):
        p = [x.strip() for x in l.split(" | ", 4)]; p[-1] = p[-1].rstrip("|").strip(); p += [""] * (5 - len(p)); rows.setdefault(p[0], []).append(p[1:])

# (line, row) -> the words the row starts on
CUE = {("o21", 1): "their ship has", ("o21", 2): "nobody knows", ("o22", 1): "they are dragging", ("o23", 1): "lets go", ("o24", 1): "he says no", ("o24", 2): "he says this", ("o25", 1): "that order", ("o25", 2): "so do you", ("o25", 3): "or do you",
       ("o26", 1): "and the man", ("o27", 1): "that mcnish rebuilds", ("o28", 1): "shackleton must", ("o28", 2): "by the end", ("o29", 1): "he says he", ("o29", 2): "so nobody", ("o30", 1): "shackleton wants", ("o32", 1): "and if a",
       ("m04", 1): "to perform", ("m04", 2): "in the boats",("m12", 1): "he will need", ("c06", 1): "but i knew", ("e11", 1): "they thaw", ("e11", 2): "with pincers", ("v08", 1): "they can hold", ("v08", 2): "minutes"}
# (line, row) -> clip: (from second, last clean second) · photo: [[scale, x, y], [scale, x, y]]
SPEC = {
    ("o21", 0): (0, 3.1), ("o21", 1): [[1.02, .5, .5], [1.22, .5, .45]], ("o22", 1): (2.5, 4.7), ("o23", 0): (5.4, 8.4), ("o23", 1): (2.9, 4.9), ("o24", 0): (0, 3), ("o24", 1): (8.3, 11.9), ("o24", 2): (5.1, 7.8),
    ("o25", 0): [[1.35, .75, .5], [1.5, .45, .55]], ("o25", 3): (0, 5.2), ("o26", 1): [[1, .5, .5], [1.12, .5, .42]], ("o27", 1): (0, 4), ("o28", 1): (0, 5), ("o28", 2): (6.5, 10),
    ("o29", 0): (5, 8), ("o29", 2): [[1, .4, .5], [1.15, .3, .6]], ("o30", 0): [[1.1, .7, .6], [1.25, .4, .65]], ("o32", 1): (6, 9.8),
    ("m02", 1): (0, 3.6), ("m03", 1): (3.6, 6.4), ("m04", 0): (6.4, 10), ("t04", 0): (1, 4.1), ("t05", 0): (6.7, 10.6), ("c05", 0): (1.9, 10.9),
    ("c06", 0): (0, 3.1), ("c06", 1): (8, 10.9), ("p05", 1): (9.6, 11.9), ("f06", 0): (0, 4), ("e11", 1): (0, 3.5), ("e11", 2): (5.8, 7.2), ("v04", 0): (0, 3.1), ("v05", 1): (0, 6), ("v06", 0): (6, 12), ("v08", 0): (0, 1.8), ("v08", 1): (5.6, 7.8),
    ("l12", 0): (0, 4), ("l12", 1): (4, 8), ("d01", 1): (6.4, 11.9), ("z04", 0): (0, 5.5), ("w02", 0): (1.9, 7.2), ("w04", 0): (7.2, 11.9), ("w07", 0): (1.9, 10.9), ("z01", 0): (0.6, 4.4), ("z02", 0): (0, 5.2),
    ("m11", 0): [[2.4, .52, .5], [2.4, .33, .54]],
    ("m03", 0): [[1.05, .47, .48], [1.22, .4, .41]], ("m06", 0): [[1.25, .5, .45], [1, .5, .5]],
    ("m07", 0): [[1.05, .6, .5], [1.2, .38, .5]], ("m12", 0): [[1, .5, .62], [1.1, .5, .6]], ("m10", 0): [[1.35, .3, .4], [1.35, .7, .4]], ("c01", 0): [[1, .5, .5], [1.5, .47, .42]], ("c02", 0): [[1.9, .45, .36], [2.2, .45, .36]],
    ("b06", 1): [[1, .5, .6], [1.12, .5, .6]], ("d09", 1): [[1.12, .5, .6], [1, .5, .6]], ("l13", 0): [[1, .5, .5], [1.25, .6, .42]], ("l15", 0): [[1.3, .25, .38], [1.3, .75, .38]], ("l15", 2): [[1, .5, .5], [1.3, .65, .4]],
    ("w11", 0): [[1.15, .5, .42], [1.4, .5, .42]], ("w11", 1): [[1, .5, .5], [1.12, .52, .5]],
}
# low crop for the clip whose ropes go up into the sky
CROP = {("o22", 1): [[2.0, .53, .5], [2.2, .5, .53]], "AI_03_BOW_GRINDS": [[1.28, .5, .72], [1.34, .5, .74]]}
# 3D scenes: line.row scene (visuals/blender/scenes.py)
D3 = {(k[:3], int(k[4:])): v for k, v in re.findall(r"(\S+) (\S+)", """
o22.0 boats_turn o25.1 hull_gaps o27.0 sea_down o28.0 night_far m12.1 sea_foot t04.1 wall_up t07.0 wall_hold b04.0 sides_up
b05.0 seam_fill b06.0 caird_turn f06.1 seam_open f07.0 hull_gaps e06.0 beach e11.0 canvas_stiff e12.0 spine
e13.0 deck_build e14.0 light_deck e17.1 surf_roll v01.0 sea_high v01.1 sea_down v02.0 inside v03.0 ice_grow
v04.1 ice_deck v05.0 night_far v07.0 wave_lift v08.2 after v09.0 lives v12.0 above l02.0 sides_off
""")}
# 3D clip -> (start second, speed[, crop]): so that its action ends inside the shot, and the end of the big wave stays out of frame
D3CUT = {"wall_up": (0, 1.3), "seam_fill": (0, 1.15), "deck_build": (0, 1.25), "sea_down": (1.2, 1.1), "sea_foot": (1.4, 1), "wave_lift": (0, 1, [[1.18, 0, .5], [1, .5, .5]])}

def at(line, phrase):
    w, p = words[line], [norm(x) for x in phrase.split()]
    for i in range(len(w) - len(p) + 1):
        if [x for x, _ in w[i:i + len(p)]] == p: return w[i][1]
    raise SystemExit(f"phrase not found in {line}: {phrase}")

fr = lambda s: round(s * 30)
END_SCREEN = 20 * 30  # the quiet plate after the last question, as in episode 06
order = list(text); nxt = dict(zip(order, order[1:]))
shots, audit, n = [], [], 0
for line in text:
    st, en = float(tl[line]["start"]), float(tl[nxt[line]]["start"]) if line in nxt else float(tl[line]["end"]) + float(tl[line]["gap_after"]); g = rows[line]
    a = {0: st, len(g): en}
    for k in range(1, len(g)):
        if (line, k) in CUE: a[k] = at(line, CUE[line, k]) - .06
    ks = sorted(a)
    for p, q in zip(ks, ks[1:]):
        for k in range(p + 1, q): a[k] = a[p] + (a[q] - a[p]) * (k - p) / (q - p)
    for k, (typ, asset, pic, say) in enumerate(g):
        n += 1; s, e = fr(a[k]), fr(a[k + 1]); L = (e - s) / 30; sp = SPEC.get((line, k)); say = " · ".join(x for x in say.split(" · ") if x not in ("SECOND USE", "CALLBACK"))
        o = {"n": n, "line": line, "from": s, "to": e, "type": typ, "asset": asset, "k": k, "say": say}
        if typ == "A":
            t0, t1 = sp or (0, 99); rate = min(1, (t1 - t0) / L); o |= {"in": t0, "rate": round(max(rate, .5), 3), "ok": (PUB / f"flow/{asset}.mp4").exists()}
            if rate < .8: audit.append(f"#{n} {line} {asset}: {L:.1f} s asked, {t1 - t0:.1f} s clean")
            if c := CROP.get((line, k), CROP.get(asset)): o["kb"] = c
        elif typ == "R":
            o |= {"kb": sp or [[1, .5, .5], [1.1, .5, .5]], "ok": (PUB / f"photos/{asset}.jpg").exists()}
        elif typ == "M":
            d = D3.get((line, k)); o |= {"clip": d or "", "ok": bool(d and (PUB / f"d3/{d}.mp4").exists())}; c = D3CUT.get(d, (0, 1)); o |= {"in": c[0], "rate": c[1]}; o |= {"kb": c[2]} if len(c) > 2 else {}
        o["w"] = [[w, round(t - s / 30, 2)] for w, t in words[line]]
        lim = 3.2 if s < 900 else 4.35 if s < 3600 else 13
        if L > lim: audit.append(f"#{n} {line} {asset}: {L:.1f} s, limit {lim}")
        if L < .9: audit.append(f"#{n} {line} {asset}: only {L:.1f} s")
        if not o.get("ok", True): audit.append(f"#{n} {line} {asset}: file not there yet")
        shots.append(o)
for a_, b_ in zip(shots, shots[1:]): assert a_["to"] == b_["from"], (a_["n"], b_["n"])
out = R / "src/Ep07Edit/cut07.json"
out.write_text(json.dumps({"voice": ver, "frames": shots[-1]["to"] + END_SCREEN, "film": shots[-1]["to"], "shots": shots, "lines": [[i, fr(float(tl[i]["start"])), fr(float(tl[i]["end"])), text[i]] for i in text]}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8", newline="\n")
print(f"voice {ver}: {len(shots)} shots, {shots[-1]['to'] / 30:.1f} s"); first = [x for x in audit if int(x[1:].split()[0]) <= 46]
print("AUDIT, first 2:20:\n " + "\n ".join(first or ["clean"])); print(f"AUDIT, the rest: {len(audit) - len(first)} notes")
if "-a" in sys.argv: print("\n".join(audit))