"""Fit model for voice B over all lines: phrases, predicted natural length, required stretch.
python3 plan.py [--all]  -> prints lines that need tightening; writes DATA/plan_model.json"""
import json, sys
from common import lines_hi, windows, phrases, gap_plan, b_dur, syllables, DATA, STRETCH_MAX
HI = lines_hi(); W = windows(); assert len(HI) == len(W), (len(HI), len(W))
res = {}
for w, (t, note) in zip(W, HI):
    n = w["n"]; ph = phrases(n, t, note); nom, mn = gap_plan(n, ph)
    d = [b_dur(p) for p, _, _ in ph]
    speech = sum(d); need = speech / (w["win"] - sum(mn)) if w["win"] > sum(mn) else 9
    status = "ok" if speech + sum(nom) <= w["win"] else ("squeeze" if speech + sum(mn) <= w["win"] else ("stretch" if need <= 1.05 else "TIGHTEN"))
    res[n] = dict(n=n, win=w["win"], speech=round(speech, 2), gaps_nom=round(sum(nom), 2), gaps_min=round(sum(mn), 2), stretch_needed=round(max(1, need), 3),
                  status=status, phrases=ph, text=t)
    if status == "TIGHTEN" or "--all" in sys.argv:
        print(n, status, w["win"], round(speech, 2), round(sum(mn), 2), round(need, 3), "|", " / ".join(f"{p}[{tg}]" for p, tg, _ in ph))
from collections import Counter
print(Counter(r["status"] for r in res.values()))
json.dump(res, open(DATA / "plan_model.json", "w"), ensure_ascii=False, indent=1)
