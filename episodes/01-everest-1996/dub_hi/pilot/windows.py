"""Time window for each dub line 1..N: from the English line's start to the next English line's start,
minus a guard: a scripted pause is never used; a pause-map item (hook breath) keeps >= 0.8 s; else 0.25 s.
Mid-roll: nothing used."""
import csv
from pathlib import Path
EP = Path(__file__).resolve().parents[2]
ROWS = list(csv.DictReader(open(EP / "voice_test/full_v4/timings_v4.csv", encoding="utf-8")))
def windows(n=20):
    out = []
    for i, r in enumerate(ROWS):
        if r["kind"] != "line":
            continue
        st, en = float(r["start_s"]), float(r["end_s"])
        nxt, guard, why = None, 0.25, "0.25 s breath before next line"
        for r2 in ROWS[i + 1:]:
            if r2["kind"] == "line":
                nxt = float(r2["start_s"]); break
            if r2["kind"].startswith("midroll"):
                guard, why = 1e9, "mid-roll"
            elif r2["scripted_s"]:
                guard, why = max(guard, float(r2["scripted_s"])), f"scripted {r2['scripted_s']} s pause kept"
            elif "pause-map" in r2["source"] or "hook" in r2["source"] or r2["kind"] == "pause_inserted" and float(r2["duration_s"]) >= 1.5:
                guard, why = max(guard, 0.8), "hook/visual pause: keep >= 0.8 s"
        end = en if guard > 1e8 else nxt - guard
        out.append(dict(n=len(out) + 1, start=st, eng_end=en, next=nxt, win_end=round(max(en, end), 3),
                        win=round(max(en, end) - st, 3), why=why, english=r["line"]))
        if len(out) == n:
            break
    return out
if __name__ == "__main__":
    for w in windows(): print(w["n"], w["start"], w["eng_end"], w["win_end"], w["win"], w["why"])
