"""shots_rows.txt + a timeline csv -> shots.md. Re-run after the voice is back:
python build_shots.py [voice/timeline_en_v1.csv]   (default: voice/timeline_estimate.csv, made from word counts)
"""
import collections, csv, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
tl_file = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else H / "voice/timeline_estimate.csv"
tl = {r["id"]: r for r in csv.DictReader(open(tl_file, encoding="utf-8"))}
text = dict(l.split("|", 1) for l in (H / "voice/lines_en.txt").read_text(encoding="utf-8").splitlines() if "|" in l)
rows = collections.OrderedDict()
for l in (H / "shots_rows.txt").read_text(encoding="utf-8").splitlines():
    if l.strip() and not l.startswith("#"):
        p = [x.strip() for x in l.split(" | ", 4)]
        p[-1] = p[-1].rstrip("|").strip()
        p += [""] * (5 - len(p)); rows.setdefault(p[0], []).append(p[1:])
miss = [i for i in text if i not in rows]; extra = [i for i in rows if i not in text]
assert not miss and not extra, (miss, extra)
mmss = lambda s: f"{int(s // 60)}:{s % 60:04.1f}"
NAMES = {"o": "1. The rope", "c": "2. That's not right", "t": "3. Forty-nine minutes", "f": "4. Twenty-four seconds", "s": "5. Six people",
         "w": "6. Eagle One", "r": "6b. The last trip", "g": "7. The gauge", "n": "8. The man nobody could name", "l": "8b. The lens", "a": "9. What stayed", "e": "Close"}
body, n, last, uses, kinds, long = [], 0, None, collections.Counter(), collections.Counter(), []
ids = list(text)
for i in ids:
    st = float(tl[i]["start"]); en = float(tl[i]["end"]) + float(tl[i]["gap_after"]); d = (en - st) / len(rows[i])
    if i[0] != last:
        body += ["", f"## {NAMES[i[0]]}", "", "| # | time | line | s | type | asset | on screen | words on screen |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]; last = i[0]
    for k, (typ, asset, pic, words) in enumerate(rows[i]):
        n += 1; s0 = st + k * d; uses[asset] += 1; kinds[typ] += d
        first = " ".join(text[i].split()[:6]) + "…" if k == 0 else "″"
        body.append(f"| {n} | {mmss(s0)} | **{i}** {first} | {d:.1f} | {typ} | {asset} | {pic} | {words} |")
        lim = 3.2 if s0 < 30 else 4.3 if s0 < 120 else 13
        if d > lim: long.append(f"{i} {d:.1f} s")
tot = sum(kinds.values())
head = (H / "shots_head.md").read_text(encoding="utf-8")
led = ["", "## Ledger", "", "| asset | rows |", "| --- | --- |"] + [f"| {a} | {c} |" for a, c in sorted(uses.items())]
mix = f"**{n} rows, {mmss(tot)}** (from `{tl_file.name}`). Real {100*kinds['R']/tot:.0f} %, 3D model {100*kinds['M']/tot:.0f} %, flat graphics {100*kinds['G']/tot:.0f} %, AI {100*kinds['A']/tot:.0f} %. AI clips: {len([a for a in uses if a.startswith('AI_')])}."
warn = "**Rows to cut inside, because they hold too long:** " + (", ".join(long) or "none") + "."
(H / "shots.md").write_text(head.replace("{{MIX}}", mix).replace("{{LONG}}", warn) + "\n".join(body + led) + "\n", encoding="utf-8", newline="\n")
print(mix); print(warn)
