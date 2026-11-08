"""Fit model for voice B over all lines: phrases, predicted natural length, room left.
python3 plan.py [--all]  -> prints lines that are tight; writes DATA/plan_model.json"""
import json, sys
from common import lines_hi, windows, phrases, gap_plan, b_dur, syllables, DATA
HI = lines_hi(); W = windows()
assert [w["id"] for w in W] == [i for i, _, _ in HI], [(w["id"], i) for w, (i, _, _) in zip(W, HI) if w["id"] != i][:3]
res = {}
for w, (lid, t, note) in zip(W, HI):
    ph = phrases(lid, t); nom, mn = gap_plan(lid, ph, w["mood"])
    speech = sum(b_dur(p) for p, _, _ in ph)
    fill = (speech + sum(nom)) / w["win"]
    need = speech / (w["win"] - sum(mn)) if w["win"] > sum(mn) else 9
    status = "ok" if fill <= 0.92 else ("snug" if speech + sum(nom) <= w["win"] else ("squeeze" if need <= 1.0 else ("stretch" if need <= 1.05 else "TIGHTEN")))
    res[lid] = dict(id=lid, n=w["n"], win=w["win"], speech=round(speech, 2), gaps_nom=round(sum(nom), 2), fill=round(fill, 2),
                    stretch_needed=round(max(1, need), 3), status=status, phrases=ph, text=t, mood=w["mood"])
    if status in ("TIGHTEN", "stretch", "squeeze") or "--all" in sys.argv:
        print(f"{lid:5s} {status:7s} win {w['win']:5.2f} speech {speech:5.2f} gaps {sum(nom):.2f} fill {fill:.2f} need {need:.3f} syl {syllables(t)} | {t}")
from collections import Counter
print(Counter(r["status"] for r in res.values()), "phrases", sum(len(r["phrases"]) for r in res.values()))
DATA.mkdir(parents=True, exist_ok=True)
json.dump(res, open(DATA / "plan_model.json", "w"), ensure_ascii=False, indent=1)
