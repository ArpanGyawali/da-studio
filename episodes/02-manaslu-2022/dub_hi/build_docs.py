"""Write dub_lines_hi.csv and dub_script_hi.md from lines_hi.py + the timeline + (if rendered) full/plan_full.json.
python3 build_docs.py      (REVIEW.md is written by full/make_review.py)"""
import csv, json, sys
from pathlib import Path
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H / "full"))
from common import lines_hi, windows, phrases, gap_plan, b_dur, syllables, timeline, tts_text

def mmss(s):
    s = float(s); return "%d:%04.1f" % (s // 60, s % 60)
HI = {i: (t, n) for i, t, n in lines_hi()}
W = {w["id"]: w for w in windows()}
plan = json.load(open(H / "full/plan_full.json")) if (H / "full/plan_full.json").exists() else {}
asr = json.load(open(H / "full/asr_lines_full.json")) if (H / "full/asr_lines_full.json").exists() else {}
GAPNAME = {"c": "comma", "s": "sentence", "k": "before key word", "q": "quote", "h": "after hook", "x": "colon", "e": "held '…'"}
MOODNOTE = {"NORMAL": "", "LEAN": "lean in (summit morning)", "FALL": "the fall: slow, room for silence",
            "WEIGHT": "plain and weighted (Anup Rai)", "CLOSE": "close, quiet (the close)"}
rows = []
for r in timeline():
    lid = r["id"]
    if r["wef"] == "True":
        rows.append(dict(id=lid, section=r["section"], start_s=r["start"], end_s=r["end"], english=r["text"],
                         hindi="[her own voice, English, not dubbed]", mood="", window_s="", phrases="", est_s="",
                         hi_start_s="", hi_end_s="", hi_len_s="", slack_s="", stretch="", asr_cer="", note="WEF clip from the M&E+WEF stem"))
        continue
    t, note = HI[lid]; w = W[lid]
    ph = phrases(lid, t); nom, mn = gap_plan(lid, ph, w["mood"])
    p = plan.get(lid, {})
    rend = p.get("phrases")
    if rend:
        direction = " | ".join(f"{x['text']} [{x['tag']}]" + (f" ~{x['gap_after']:.2f}s~" if x["gap_after"] else "") for x in rend)
    else:
        direction = " | ".join(f"{q} [{tag}]" + (f" ~{g:.2f}s~" if g else "") for (q, tag, _), g in zip(ph, nom))
    rows.append(dict(id=lid, section=r["section"], start_s=r["start"], end_s=r["end"], english=r["text"], hindi=t, mood=w["mood"],
                     window_s="%.2f" % w["win"], phrases=direction, est_s="%.2f" % (sum(b_dur(q) for q, _, _ in ph) + sum(nom)),
                     hi_start_s=p.get("start", ""), hi_end_s=p.get("end", ""),
                     hi_len_s="%.2f" % (p["end"] - p["start"]) if rend else "", slack_s=p.get("slack", ""),
                     stretch=" / ".join("%.2f" % x["stretch"] for x in rend) if rend else "",
                     asr_cer=asr.get(lid, {}).get("cer", ""), note=(note + (" | " + w["why"] if w["why"] else ""))))
with open(H / "dub_lines_hi.csv", "w", encoding="utf-8", newline="") as f:
    wr = csv.DictWriter(f, fieldnames=list(rows[0].keys())); wr.writeheader(); wr.writerows(rows)

out = ["# Episode 02, Manaslu 2022: Hindi dub script\n",
       "Spoken Hindi adaptation of every English narration line of narration v5.5 / edit v5, in order, keyed by the timeline id "
       "(`voice/full/timeline_AP.csv`). Her own WEF clips stay in her English voice (no Hindi over them), as the M&E+WEF stem carries them. "
       "**Every Hindi line is new wording and needs the creator's approval** (`REVIEW.md` has the compact table).\n",
       "How to read an entry: **id** `start` (mood) · Hindi · the phrase direction as rendered (`[TAG]` delivery, `~0.50s~` pause after the "
       "phrase) · the English below in small type. Tags: HOOK beats and names, NUM numbers/times, NARR narration, QUOTE / ATTR quote and "
       "its attribution, Q question. Moods: LEAN summit morning (livelier takes), FALL (slower takes, pauses x1.4), WEIGHT the Anup Rai "
       "scene (slower, pauses x1.2), CLOSE the close (slower, pauses x1.2, a touch of proximity).\n",
       "Style: everyday spoken Hindustani as a Hindi documentary narrator on YouTube would say it; short sentences when the tension rises; "
       "English words where Indian speakers really use them (एवलांच, कैंप थ्री, बेस कैंप, टीम, क्लाइंबर, रिसर्चर्स, स्टडी, परमिट, रेस्क्यू, "
       "समिट विंडो); real people in the respectful plural (वो रुक गईं, उन्होंने); numbers, dates and times as spoken words; every number, "
       "name, time and hedge matches the English; quotes translated for meaning with their attribution. Nepali names in their Nepali form "
       "(गुरुङ, पासाङ, छिरिङ, शेर्पा, काठमाडौं, संखुवासभा).\n"]
sec = None
for r in rows:
    if r["section"] != sec:
        sec = r["section"]; out.append(f"\n## {sec}\n")
    if r["mood"] == "":
        out.append(f"**{r['id']}** `{mmss(r['start_s'])}` *her own voice (English, not dubbed)*  \n<small>{r['english']}</small>\n")
        continue
    m = f" ({r['mood']}: {MOODNOTE[r['mood']]})" if r["mood"] != "NORMAL" else ""
    fit = (f" · Hindi {r['hi_len_s']} s, {float(r['slack_s']):.2f} s spare" + (f", stretch {r['stretch']}" if r["stretch"] and set(r["stretch"].split(" / ")) != {"1.00"} else "")) if r["hi_len_s"] else f" · est. {r['est_s']} s of {r['window_s']} s"
    out.append(f"**{r['id']}** `{mmss(r['start_s'])}`{m}{fit}  \n{r['hindi']}  \n<small>direction: {r['phrases']}</small>  \n<small>EN: {r['english']}</small>\n")
(H / "dub_script_hi.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("wrote dub_lines_hi.csv and dub_script_hi.md:", len(rows), "rows")
