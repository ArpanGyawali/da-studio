"""Full episode narration, variant A+ ("AP": the creator's pick A, 5 Nov 2026, with real slowdowns and four reveal lines).
chatterbox env. Reuses build.py (take loading, costs, tempo, pause widening, WEF clips, fx) and episode 01's fx.py.

    python full.py choose               # -> full/choices_AP.csv (bans: full/bans_AP.json)
    python full.py join [--alt t02,a19,q03,p01]   # master + sections + MP3 (default = current script wording)
    python full.py seams                # every gap and line edge of the master -> full/seams.csv
    python full.py alternates           # alternates/ (current vs alternate wording, drop-in WAVs + compare MP3)

Outputs: BULK/full/ep02_narration_master.wav (dry and _fx), BULK/full/sections/NN_<section>.wav (fx),
voice/full/ep02_narration_AP.mp3 (-16 LUFS), voice/full/timeline_AP.csv.
"""
import csv
import json
import math
import random
import re
import statistics
import sys
import zlib
from pathlib import Path

import numpy as np

import build as B
import lines as L

V = "AP"
FULL = L.HERE / "full"
BF = L.BULK / "full"
SR = B.SR
B.WIDEN["AP"] = L.AP_WIDEN


# --------------------------------------------------------------------------- takes and choice

def detached(x, words):
    """A short burst separated from the words by a silence (the pilot's t22 glitch: 0.32 s quiet after "down.",
    then a 0.1 s blip at -14 dB that Whisper ignored). -> (trimmed audio, list of what was cut)."""
    fr = int(0.01 * SR)
    n = len(x) // fr
    db = 20 * np.log10(np.sqrt((x[: n * fr].reshape(n, fr) ** 2).mean(1)) + 1e-9)
    loud = db > -45
    segs, i = [], 0
    while i < n:
        if loud[i]:
            j = i
            while j < n and loud[j]:
                j += 1
            segs.append([i, j])
            i = j
        else:
            i += 1
    merged = []                                    # join segments separated by < 0.2 s (normal speech dips)
    for s in segs:
        if merged and s[0] - merged[-1][1] < 20:
            merged[-1][1] = s[1]
        else:
            merged.append(s)
    cut = []
    if not words or len(merged) < 2:
        return x, cut, 0.0
    w0, w1 = words[0][1], words[-1][2]
    a, b = 0, len(x)
    while len(merged) > 1 and (merged[-1][1] - merged[-1][0]) <= 30 and merged[-1][0] * 0.01 > w1 + 0.05:
        cut.append(f"tail blip {merged[-1][0] * 0.01:.2f}-{merged[-1][1] * 0.01:.2f} s ({db[merged[-1][0]:merged[-1][1]].max():.0f} dB)")
        b = (merged[-2][1] + 12) * fr
        merged.pop()
    while len(merged) > 1 and (merged[0][1] - merged[0][0]) <= 30 and merged[0][1] * 0.01 < w0 - 0.05:
        cut.append(f"head blip {merged[0][0] * 0.01:.2f}-{merged[0][1] * 0.01:.2f} s")
        a = max(0, (merged[1][0] - 12) * fr)
        merged.pop(0)
    y = x[a:min(b, len(x))].copy()
    return B.fade(y, 0.01, 0.03), cut, a / SR


NO_WIDEN = {"t05a"}     # the fixers' names as one brisk list: pace target only, no added pauses


def est_widen(text):
    inner = text.rstrip(' ."?!…')
    return sum(L.AP_WIDEN.get(m, 0) for m in re.findall(r"…|\.\.\.|[,:;.]", inner))


def tempo_ap(r, t):
    target = L.ap_target(r)
    p = t["pros"]
    if not target:
        return min(L.A_TEMPO, max(0.84, L.AP_MAX_WPM / p["wpm"]))
    rate = p["words"] / (p["span_s"] + (0 if r["id"] in NO_WIDEN else est_widen(r["text"]))) * 60
    lo = 0.75 if "LOW" in r["cues"] else 0.80
    return min(1.0, max(lo, target / rate))


def cost_ap(r, t, med):
    p = t["pros"]
    tempo = tempo_ap(r, t)
    target = L.ap_target(r) or B.A_TARGET
    rate = p["words"] / (p["span_s"] + (est_widen(r["text"]) if L.ap_target(r) and r["id"] not in NO_WIDEN else 0)) * 60 * tempo
    c, _, flags = B.cost("A", r, t, med)
    c -= 4.0 * abs(math.log(p["wpm"] * L.A_TEMPO / B.A_TARGET))      # replace A's pace term
    c += (10.0 if L.ap_target(r) else 4.0) * abs(math.log(rate / target))   # pace is the point of the slow lines
    if r.get("alt_of", r["id"]) in L.AP_REVEAL:
        c -= 0.15 * (p["f0_range"] or 0) + 0.10 * (p["loud_spread"] or 0)
    if t["blips"]:
        c += 1.5
        flags = flags + t["blips"]
    return c, tempo, flags


def load(r, bans):
    out = []
    for t in B.takes(V, r):
        if t["meta"]["seed"] in bans.get(r["id"], []):
            continue
        x = B.read(t["path"])
        _, t["blips"], _ = detached(x, t["asr"]["words"])
        out.append(t)
    return out


def choose():
    FULL.mkdir(exist_ok=True)
    bans = json.loads((FULL / "bans_AP.json").read_text()) if (FULL / "bans_AP.json").exists() else {}
    rows = []
    for r in L.all_rows():
        if "WEF" in r["cues"]:
            continue
        ts = load(r, bans)
        if not ts:
            rows.append({"id": r["id"], "seed": "", "n_takes": 0, "hard": "NO TAKES"})
            continue
        med = statistics.median(t["pros"]["level_db"] for t in ts)
        sc = sorted(((len(t["hard"]), *cost_ap(r, t, med), t) for t in ts), key=lambda s: (s[0], s[1]))
        nh, c, tempo, flags, t = sc[0]
        rows.append({"id": r["id"], "seed": t["meta"]["seed"], "n_takes": len(ts),
                     "n_clean": sum(1 for s in sc if s[0] == 0), "hard": "; ".join(t["hard"]),
                     "soft": "; ".join(t["soft"]), "heard": t["asr"]["heard"], "cost": round(c, 2),
                     "tempo": round(tempo, 3), "raw_wpm": t["pros"]["wpm"], "f0_range": t["pros"]["f0_range"],
                     "loud_spread": t["pros"]["loud_spread"], "flags": "; ".join(flags),
                     "delivery": t["meta"]["delivery"], "exag": t["meta"]["exaggeration"],
                     "cfg": t["meta"]["cfg_weight"], "temp": t["meta"]["temperature"],
                     "target_wpm": L.ap_target(r) or ""})
    with open(FULL / "choices_AP.csv", "w", newline="") as f:
        w = csv.DictWriter(f, list(dict.fromkeys(k for r in rows for k in r)))
        w.writeheader()
        w.writerows(rows)
    bad = [r for r in rows if r.get("hard")]
    print(f"{len(rows)} lines, {len(bad)} without a clean take")
    for r in bad:
        print(f"  {r['id']}: {r['hard']} | heard: {r.get('heard')}")


def picks():
    return {r["id"]: r for r in csv.DictReader(open(FULL / "choices_AP.csv"))}


def line_audio(r, pk):
    tk = L.BULK / "takes" / V / r["id"] / f"s{pk['seed']}.wav"
    words = json.loads(tk.with_suffix(".asr.json").read_text())["words"]
    x, cut, off = detached(B.read(tk), words)
    words = [[w, s - off, e - off, pr] for w, s, e, pr in words]
    added = 0.0
    if L.ap_target(r) and r["id"] not in NO_WIDEN:
        x, added = B.widen(x, words, "AP")
    return B.atempo(x, float(pk["tempo"])), cut, added


# --------------------------------------------------------------------------- join

def sequence(alts=()):
    """Rows in script order; an alternate replaces its row (same slot, same gap after)."""
    rows, alt = [], {}
    for r in L.alt_rows():
        alt.setdefault(r["alt_of"], []).append(r)
    for r in L.parse():
        if r["id"] in alts:
            reps = alt[r["id"]]
            for k, a in enumerate(reps):
                a = dict(a)
                a["after"] = r["after"] if k == len(reps) - 1 else ""
                rows.append(a)
        else:
            rows.append(r)
    return rows


FROZEN = FULL / "timeline_AP_v54.csv"   # v5.5 (8 Nov; v5.4 used v5.3): every kept line keeps its previous gap exactly


def assemble(rows, pk, tag=""):
    rng = random.Random("full-AP")
    rng_new = random.Random("full-AP-v54")
    frozen = {}
    if FROZEN.exists():
        frozen = {e["id"]: (float(e["gap_after"]), e["after_cue"]) for e in csv.DictReader(open(FROZEN))}
    items = []
    for i, r in enumerate(rows):
        if frozen:
            f = frozen.get(r["id"])
            if f and f[1] == (r["after"] or "-"):
                g = f[0]
            else:
                g = L.gap_after(r, "A", None, rng_new)
        else:
            g = L.gap_after(r, "A", None, rng)
        if i + 1 == len(rows):
            g = 1.5
        if "WEF" in r["cues"]:
            items.append({"r": r, "x": B.wef_clip(r), "wef": True, "g": g, "cut": [], "added": 0.0})
        else:
            x, cut, added = line_audio(r, pk[r["id"]])
            items.append({"r": r, "x": x, "wef": False, "g": g, "cut": cut, "added": added})
    med = statistics.median(B.speech_db(it["x"]) for it in items if not it["wef"])
    for it in items:
        if it["wef"]:
            it["x"] = it["x"] * 10 ** ((med - 1.0 - B.speech_db(it["x"])) / 20)
    t, log = 0.6, []
    for it in items:
        h, tl = B.edges(it["x"])
        start = max(0.0, t - h)
        it["pos"] = int(round(start * SR))
        s0, s1 = start + h, start + len(it["x"]) / SR - tl
        log.append({"id": it["r"]["id"], "section": it["r"]["section"], "start": round(s0, 3), "end": round(s1, 3),
                    "gap_after": round(it["g"], 3), "after_cue": it["r"]["after"] or "-",
                    "seed": pk[it["r"]["id"]]["seed"] if not it["wef"] else "WEF",
                    "tempo": pk[it["r"]["id"]]["tempo"] if not it["wef"] else "",
                    "widened_s": round(it["added"], 2), "trimmed": "; ".join(it["cut"]), "wef": it["wef"],
                    "words": 0 if it["wef"] else len(it["r"]["text"].split()), "text": it["r"]["text"]})
        t = s1 + it["g"]
    total = int(round(t * SR))
    narr, clip = np.zeros(total, np.float32), np.zeros(total, np.float32)
    for it in items:
        (clip if it["wef"] else narr)[it["pos"]: it["pos"] + len(it["x"])] += it["x"]
    bed = room_tone(total)
    return narr, clip, bed, log


_BED = {}


def room_tone(n):
    """-60 dBFS bed, cut from one fixed 25-minute render so a later one-line edit leaves the bed under every
    other line sample-identical (6 Nov, a19 re-render)."""
    if "bed" not in _BED:
        _BED["bed"] = B.room_tone(25 * 60 * SR, SR, -60.0, seed=zlib.crc32(b"ep02-full-AP") % 1000).numpy()
    return _BED["bed"][:n]


def join(alts=()):
    BF.mkdir(parents=True, exist_ok=True)
    (BF / "sections").mkdir(exist_ok=True)
    FULL.mkdir(exist_ok=True)
    pk = picks()
    rows = sequence(alts)
    narr, clip, bed, log = assemble(rows, pk)
    stem = "ep02_narration_master" + ("_alt_" + "_".join(sorted(alts)) if alts else "")
    dry = narr + clip + bed
    fx = B.polish(narr + bed, V) + clip
    pk_ = np.max(np.abs(fx))
    if pk_ > 0.98:
        fx *= 0.98 / pk_
    B.write(BF / f"{stem}.wav", dry)
    B.write(BF / f"{stem}_fx.wav", fx)
    np.save(BF / f"{stem}_narr.npy", narr)          # narration only, for the seam check
    out = FULL / ("ep02_narration_AP.mp3" if not alts else f"{stem}.mp3")
    B.mp3_16(BF / f"{stem}_fx.wav", out)
    with open(FULL / ("timeline_AP.csv" if not alts else f"timeline_{stem}.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, list(log[0]))
        w.writeheader()
        w.writerows(log)
    if not alts:                                     # per-section WAVs (fx), cut in the middle of the gap
        secs, order = {}, []
        for e in log:
            if e["section"] not in secs:
                order.append(e["section"])
                secs[e["section"]] = [e["start"], e["end"]]
            secs[e["section"]][1] = e["end"]
        for k, s in enumerate(order):
            a = 0.0 if k == 0 else (secs[order[k - 1]][1] + secs[s][0]) / 2
            b = len(fx) / SR if k == len(order) - 1 else (secs[s][1] + secs[order[k + 1]][0]) / 2
            slug = re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")[:40]
            B.write(BF / "sections" / f"{k + 1:02d}_{slug}.wav", fx[int(a * SR): int(b * SR)])
    print(f"{stem}: {len(dry) / SR:.1f} s ({len(dry) / SR / 60:.2f} min), {sum(e['words'] for e in log)} words")
    return log


# --------------------------------------------------------------------------- seam check

def seams():
    """Every gap of the master: planned quiet vs measured quiet on the narration-only track (first/last sample
    above -45 dBFS), anything above -45 dBFS inside a gap (a blip), and clicks (a sample step > 0.08 where the
    10 ms level is below -40 dBFS) anywhere in the narration."""
    log = list(csv.DictReader(open(FULL / "timeline_AP.csv")))
    narr = np.load(BF / "ep02_narration_master_narr.npy")
    thr = 10 ** (-45 / 20)
    rows, bad = [], 0
    for a, b in zip(log[:-1], log[1:]):
        e, s = float(a["end"]), float(b["start"])
        seg = narr[int((e + 0.015) * SR): int((s - 0.015) * SR)]     # 15 ms clear of each speech edge
        loud = np.nonzero(np.abs(seg) > thr)[0]
        if loud.size < int(0.005 * SR):                                 # under 5 ms: edge rounding, not a sound
            loud = loud[:0]
        planned = float(a["gap_after"])
        measured = s - e
        issue = []
        if abs(measured - planned) > 0.05 and not (a["wef"] == "True" or b["wef"] == "True"):
            issue.append(f"gap {measured:.2f} s vs planned {planned:.2f}")
        if loud.size:
            issue.append(f"{loud.size / SR * 1000:.0f} ms above -45 dBFS inside the gap at {e + 0.015 + loud[0] / SR:.2f} s")
        rows.append({"after": a["id"], "before": b["id"], "at_s": round(e, 2), "planned_s": planned,
                     "measured_s": round(measured, 3), "cue": a["after_cue"], "issue": "; ".join(issue)})
        bad += bool(issue)
    d = np.abs(np.diff(narr))
    fr = int(0.01 * SR)
    n = len(narr) // fr
    lvl = np.repeat(np.sqrt((narr[: n * fr].reshape(n, fr) ** 2).mean(1)), fr)
    clicks = np.nonzero((d[: len(lvl)] > 0.08) & (lvl < 10 ** (-40 / 20)))[0]
    with open(FULL / "seams.csv", "w", newline="") as f:
        w = csv.DictWriter(f, list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    long_inner = []
    for e in log:
        if e["wef"] == "True":
            continue
        a, b = int(float(e["start"]) * SR), int(float(e["end"]) * SR)
        x = narr[a:b]
        m = len(x) // fr
        q = np.sqrt((x[: m * fr].reshape(m, fr) ** 2).mean(1)) < thr
        run = best = 0
        for v in q:
            run = run + 1 if v else 0
            best = max(best, run)
        allow = 0.55 + float(e["widened_s"]) + (0.4 if re.search(r"[.…:;]\s", e["text"]) else 0)
        if best * 0.01 > allow:
            long_inner.append(f"{e['id']} inner silence {best * 0.01:.2f} s (allow {allow:.2f}): {e['text'][:60]}")
    print(f"{len(rows)} seams, {bad} with an issue; {len(clicks)} click samples; trims: "
          f"{sum(1 for e in log if e['trimmed'])}")
    for r in rows:
        if r["issue"]:
            print(f"  {r['after']}->{r['before']} at {r['at_s']} s: {r['issue']}")
    for s in long_inner:
        print("  " + s)
    for c in clicks[:20]:
        print(f"  click at {c / SR:.3f} s")
    for e in log:
        if e["trimmed"]:
            print(f"  trimmed {e['id']}: {e['trimmed']}")


# --------------------------------------------------------------------------- alternates

def alternates():
    """alternates/<id>_current.wav and <id>_alt.wav: the lines as they sit in the master (same takes, tempo, fx and
    gain as the -16 LUFS MP3), with the planned gap after; plus alternates_compare.mp3 (each pair: current, 1.5 s,
    alternate, 3 s). Swap-in without regenerating: python full.py join --alt t02,a19,q03,p01."""
    import subprocess
    out = L.HERE / "alternates"
    out.mkdir(exist_ok=True)
    pk = picks()
    gain = -16.0 - float(B.lufs(BF / "ep02_narration_master_fx.wav")["input_i"])
    base = {r["id"]: r for r in L.parse()}
    comp = [np.zeros(int(0.5 * SR), np.float32)]
    alt = {}
    for r in L.alt_rows():
        alt.setdefault(r["alt_of"], []).append(r)
    rng = random.Random(1)
    for rid, reps in alt.items():
        for kind, rows in (("current", [base[rid]]), ("alt", reps)):
            parts = []
            for k, r in enumerate(rows):
                x, _, _ = line_audio(r, pk[r["id"]])
                parts.append(x)
                if k < len(rows) - 1:
                    parts.append(np.zeros(int(rng.uniform(*L.A_GAPS[0]) * SR), np.float32))
            x = np.concatenate(parts)
            x = x + room_tone(len(x))
            y = B.polish(x, V) * 10 ** (gain / 20)
            B.write(out / f"{rid}_{kind}.wav", np.clip(y, -0.98, 0.98))
            comp += [y, np.zeros(int((1.5 if kind == "current" else 3.0) * SR), np.float32)]
    c = np.concatenate(comp)
    B.write(BF / "alternates_compare.wav", c)
    B.mp3_16(BF / "alternates_compare.wav", out / "alternates_compare.mp3")
    print("alternates written")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "choose":
        choose()
    elif cmd == "join":
        alts = tuple(sys.argv[3].split(",")) if len(sys.argv) > 3 and sys.argv[2] == "--alt" else ()
        join(alts)
    elif cmd == "seams":
        seams()


def names_v2():
    """voice/names_check_v2.mp3: for each flagged name, every respelling as "Option N. <respelling>.", 1.2 s apart,
    2.5 s between names. Take per option: clean label ("option one/two/...") and fewest artefact flags.
    names_check_v2.csv lists what Whisper heard with and without the names prompt."""
    import difflib
    rows, parts, log = L.names_v2_rows(), [np.zeros(int(0.5 * SR), np.float32)], []
    prev = None
    for r in rows:
        if prev and r["section"] != prev:
            parts.append(np.zeros(int(1.3 * SR), np.float32))
        prev = r["section"]
        best = None
        for t in B.takes("N2", r):
            c, _, flags = B.cost("A", r, t, t["pros"]["level_db"])
            label = r["text"].split(".")[0].lower()
            np_heard = json.loads(t["path"].with_suffix(".np.json").read_text())["heard"] \
                if t["path"].with_suffix(".np.json").exists() else ""
            ok = label in t["asr"]["heard"].lower().replace(",", "")
            sc = c + (0 if ok else 5)
            if best is None or sc < best[0]:
                best = (sc, t, flags, np_heard)
        _, t, flags, np_heard = best
        x, cut, _ = detached(B.read(t["path"]), t["asr"]["words"])
        parts += [B.atempo(x, L.A_TEMPO), np.zeros(int(1.2 * SR), np.float32)]
        log.append({"name": r["section"], "option": r["text"], "seed": t["meta"]["seed"],
                    "heard_with_prompt": t["asr"]["heard"], "heard_no_prompt": np_heard, "flags": "; ".join(flags + cut)})
    x = np.concatenate(parts)
    x = x + room_tone(len(x))
    y = B.polish(x, "A")
    B.write(L.BULK / "build" / "names_check_v2_fx.wav", y)
    B.mp3_16(L.BULK / "build" / "names_check_v2_fx.wav", L.HERE / "names_check_v2.mp3")
    with open(L.HERE / "names_check_v2.csv", "w", newline="") as f:
        w = csv.DictWriter(f, list(log[0]))
        w.writeheader()
        w.writerows(log)
    for e in log:
        print(e["option"], "|", e["heard_no_prompt"], "|", e["flags"])


if __name__ == "__main__" and sys.argv[1] in ("alternates", "names_v2"):
    {"alternates": alternates, "names_v2": names_v2}[sys.argv[1]]()


def measure():
    """full/sections_AP.csv: per section words, effective wpm (first word to last word, scripted silences in, WEF clips
    out), flow wpm (scripted PAUSE/BEAT/HOLD/MIDROLL out), median line wpm; plus the slow and reveal lines."""
    log = list(csv.DictReader(open(FULL / "timeline_AP.csv")))
    pk = picks()
    rows = {r["id"]: r for r in L.parse()}
    out, order = [], []
    by = {}
    for e in log:
        by.setdefault(e["section"], []).append(e)
        if e["section"] not in order:
            order.append(e["section"])
    for s in order:
        es = by[s]
        nar = [e for e in es if e["wef"] != "True"]
        words = sum(int(e["words"]) for e in nar)
        span = float(es[-1]["end"]) - float(es[0]["start"])
        wef = sum(float(e["end"]) - float(e["start"]) + float(e["gap_after"]) for e in es[:-1] if e["wef"] == "True")
        ordinary = sum(float(e["gap_after"]) for e in es[:-1] if e["after_cue"] in ("-", "~", "NAME", "¶") and e["wef"] != "True")
        speech = sum(float(e["end"]) - float(e["start"]) for e in nar)
        lw = [int(e["words"]) / (float(e["end"]) - float(e["start"])) * 60 for e in nar]
        out.append({"section": s, "lines": len(nar), "words": words, "seconds": round(span, 1),
                    "effective_wpm": round(words / (span - wef) * 60, 1) if span - wef > 0 else "",
                    "flow_wpm": round(words / (speech + ordinary) * 60, 1),
                    "line_wpm_median": round(statistics.median(lw), 1)})
    lines_ = []
    for e in log:
        if e["wef"] == "True":
            continue
        r = rows.get(e["id"])
        if r and (L.ap_target(r) or r["id"] in L.AP_REVEAL):
            p = json.loads((L.BULK / "takes" / V / e["id"] / f"s{e['seed']}.pros.json").read_text())
            lines_.append({"id": e["id"], "wpm": round(int(e["words"]) / (float(e["end"]) - float(e["start"])) * 60, 1),
                           "target": L.ap_target(r) or "", "tempo": e["tempo"], "widened_s": e["widened_s"],
                           "f0_range_st": p["f0_range"], "loud_spread_db": p["loud_spread"], "text": e["text"]})
    for name, data in (("sections_AP.csv", out), ("slow_reveal_AP.csv", lines_)):
        with open(FULL / name, "w", newline="") as f:
            w = csv.DictWriter(f, list(data[0]))
            w.writeheader()
            w.writerows(data)
    total_w = sum(int(e["words"]) for e in log)
    dur = float(log[-1]["end"]) + 1.5
    print(f"total {dur:.1f} s ({dur / 60:.2f} min), {total_w} words, {total_w / dur * 60:.1f} wpm over the whole file")
    for o in out:
        print(o)
    for l_ in lines_:
        print(l_)


if __name__ == "__main__" and sys.argv[1] == "measure":
    measure()
