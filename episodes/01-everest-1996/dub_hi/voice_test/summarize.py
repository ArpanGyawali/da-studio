"""Per-candidate table from raw/timing_*.json, raw/post_info.json, raw/asr.json -> raw/summary.json + printed markdown."""
import json, re, statistics as st, sys, unicodedata
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
HERE = Path(__file__).resolve().parent
R = HERE / "raw"
timing = {}
for f in R.glob("timing_*.json"): timing.update(json.load(open(f)))
post = json.load(open(R / "post_info.json")); asr = json.load(open(R / "asr.json"))
lines = json.load(open(HERE / "lines_hi.json")); dub = json.load(open(HERE / "lines_dub.json"))
lines.update({k: v for k, v in dub.items() if not k.startswith("_")})
def chars(s):
    s = unicodedata.normalize("NFC", s).replace("़", "").replace("ँ", "ं")
    return re.sub(r"[^\w]", "", s)
def ed(a, b):
    d = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        p, d[0] = d[0], i
        for j in range(1, len(b) + 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (a[i - 1] != b[j - 1]))
    return d[len(b)]
DIG = {"1996": "उन्नीस सौ छियानवे", "2.10": "दो बजकर दस", "2:10": "दो बजकर दस", "10": "दस", "2": "दो", "1": "एक", "8": "आठ"}
def norm(s):
    s = unicodedata.normalize("NFC", s)
    for k, v in DIG.items(): s = re.sub(rf"(?<![\d.:]){re.escape(k)}(?![\d.:])", f" {v} ", s)
    s = s.replace("़", "").replace("ँ", "ं")   # nukta and chandrabindu spelling variants are not pronunciation errors here
    s = re.sub(r"[^\w\s]", " ", s)
    return s.split()
rows = {}
for stem, pi in post.items():
    c, lid, take = re.match(r"(.+)_(d?[abc])_take(\d)$", stem).groups()
    t = timing[stem.replace("_take", "_t") + ".wav"]
    a = asr[stem]
    ref = "".join(norm(lines[lid])); hyp = "".join(norm(a["hyp"]))
    cer = ed(ref, hyp) / len(ref)
    words = len(lines[lid].split())
    rows.setdefault(c, []).append({"line": lid, "take": take, "dur": pi["final_s"], "wpm": 60 * words / pi["final_s"],
                                   "rtf": t["audio_s"] / t["gen_s"], "acc": a["word_acc"], "cer": cer, "f0": pi["f0_median_hz"]})
out = {}
print("| candidate | word acc (mean) | char err (mean) | wpm (incl. 0.3 s pad) | f0 median Hz | gen speed (audio s / s) |")
print("|---|---|---|---|---|---|")
for c, rs in sorted(rows.items()):
    m = lambda k, sub=None: st.mean(r[k] for r in rs if sub is None or r["line"].startswith("d") == sub)
    out[c] = {"acc": m("acc"), "acc_test": m("acc", False), "acc_dub": m("acc", True), "cer": m("cer"), "wpm": m("wpm"), "f0": m("f0"), "rtf": m("rtf"),
              "rows": rs}
    print(f"| {c} | {m('acc'):.2f} (test {m('acc', False):.2f}, dub {m('acc', True):.2f}) | {m('cer'):.3f} | {m('wpm'):.0f} | {m('f0'):.0f} | {m('rtf'):.2f} |")
print()
print("| clip (take 1 / take 2) | duration s | slot s (dub csv) |")
slots = dub["_slots_s"]
for c, rs in sorted(rows.items()):
    for lid in ["da", "db", "dc"]:
        d = [f"{r['dur']:.1f}" for r in sorted(rs, key=lambda r: r["take"]) if r["line"] == lid]
        print(f"| {c}_{lid} | {' / '.join(d)} | {'+'.join(slots[lid])} = {sum(map(float, slots[lid])):.2f} |")
json.dump(out, open(R / "summary.json", "w"), indent=1)
