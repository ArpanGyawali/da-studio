#!/usr/bin/env python3
"""Build the Episode 02 Shorts from one hand-edited spec (forked from episode 01's build_shorts.py).

    python3 episodes/02-manaslu-2022/shorts/build_shorts.py

Reads  shorts/shorts_spec.json        (wording, order, pictures, cards: the only file to edit)
       voice/full/timeline_AP.csv     (narration v5.5: line id, start/end in the master = programme time)
       edit/words_AP.json (+ words_AP_v54.json)  (Whisper word times, relative to each line's start)
Writes shorts/timelines/<slug>.json       (read by remotion/src/ShortsEp02, one per Short)
       shorts/timelines/<slug>_audio.csv  (narration cut list: REUSE = slice of the v5 voice stems,
                                            NEW = placeholder of its estimated length until recorded)
       shorts/shorts_scripts.md           (second-by-second scripts for the creator)

Segments: {"id", "line": "<timeline id>"} reuses a narration line (optionally "words": [from, to) to keep
part of it, "cut_in"/"cut_out" = hand-set seconds in the master read off the energy envelope);
{"id", "new": "text", "est": s} is a NEW line: silent placeholder with its caption until the creator approves
the wording and the take is recorded (then "id_take" points into voice/takes.json); {"id", "pause": s} is a
picture-only beat (no voice, no caption).

Anchors (never typed seconds): "b" start of segment b, "b.e" end, "b.w:wait" first word starting "wait",
"b.w2:x" the second such word, "end", "start"; "+0.4"/"-0.2" offsets; bare numbers are seconds.
"""
from __future__ import annotations

import csv
import difflib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent
SPEC = HERE / "shorts_spec.json"
OUT = HERE / "timelines"
MASTER = Path("/data/gpfs/projects/punim0406/da_render/ep02_voice/full/ep02_narration_master_fx.wav")

# TTS / script spellings that captions should show differently.
CAPTION_FIX = {"C": "C", "Hilaree": "Hilaree"}


def norm(w: str) -> str:
    # \w keeps Devanagari letters too (the Hindi Short's anchors); punctuation and quotes go
    return re.sub(r"[^\w]", "", w.lower()).replace("_", "")


def fmt(t: float) -> str:
    m, s = divmod(max(0.0, t), 60)
    return f"{int(m)}:{s:04.1f}"


def load_lines(spec):
    lines = {}
    for r in csv.DictReader(open(EP / spec["timings"])):
        lines[r["id"]] = {"start": float(r["start"]), "end": float(r["end"]), "text": r["text"], "wef": r["wef"] == "True"}
    words = {}
    for f in spec["words"]:
        for k, v in json.load(open(EP / f)).items():
            words[k] = v["words"]  # relative to the line start; later files win
    return lines, words


def align(script_tokens, wh):
    """Give every script token a (start, end) from the Whisper words of the same line (relative times).
    Matched tokens take Whisper times; the rest are spread between their neighbours."""
    a = [norm(t) for t in script_tokens]
    b = [norm(w["w"]) for w in wh]
    times: list = [None] * len(a)
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            w = wh[blk.b + k]
            times[blk.a + k] = (w["s"], w["e"])
    n = len(a)
    i = 0
    while i < n:
        if times[i] is not None:
            i += 1
            continue
        j = i
        while j < n and times[j] is None:
            j += 1
        left = times[i - 1][1] if i > 0 else wh[0]["s"]
        right = times[j][0] if j < n else wh[-1]["e"]
        right = max(right, left)
        k = j - i
        for q in range(k):
            times[i + q] = (left + (right - left) * q / k, left + (right - left) * (q + 1) / k)
        i = j
    return times


_WAV: dict = {}


def snap(t, win=0.15):
    """Quietest 10 ms within +-win s of t in the narration master (Whisper word times drift)."""
    import numpy as np
    import soundfile as sf
    if "x" not in _WAV:
        _WAV["x"], _WAV["sr"] = sf.read(str(MASTER))
    x, sr = _WAV["x"], _WAV["sr"]
    fr = int(0.01 * sr)
    a = int((t - win) * sr)
    best, bt = 9.0, t
    for i in range(0, int(2 * win * sr) - fr, fr // 2):
        e = float(np.sqrt(np.mean(x[a + i:a + i + fr] ** 2)))
        if e < best:
            best, bt = e, (a + i + fr / 2) / sr
    return round(bt, 3)


TAKES: dict = json.load(open(HERE / "voice" / "takes.json")) if (HERE / "voice" / "takes.json").exists() else {}


def build_short(spec, sh, lines, words):
    takes = json.load(open(HERE / sh["takes"])) if sh.get("takes") else TAKES  # e.g. voice_hi/takes_hi.json
    t = 0.0
    segs, audio = [], []
    for idx, sg in enumerate(sh["segments"]):
        recorded = True
        t += sg.get("gap", sh.get("lead", 0.1) if idx == 0 else spec.get("gap", 0.4))
        if "pause" in sg:
            segs.append({"id": sg["id"], "kind": "PAUSE", "text": "", "start": round(t, 3), "end": round(t + sg["pause"], 3),
                         "words": [], "src": sg.get("src", []), "note": sg.get("note", ""), "alt": "", "nocap": True, "srcRange": None})
            t += sg["pause"]
            continue
        if "line" in sg:
            L = lines[sg["line"]]
            if sg.get("text") and sg["text"] != L["text"]:
                raise SystemExit(f"{sh['slug']}: {sg['line']} text changed in the timeline: {L['text']!r}")
            toks = L["text"].split()
            wh = words.get(sg["line"])
            rel = align(toks, wh) if wh else [(L["end"] - L["start"]) * k / len(toks) for k in range(len(toks))]
            if not wh:
                d = L["end"] - L["start"]
                rel = [(d * k / len(toks), d * (k + 1) / len(toks)) for k in range(len(toks))]
            wt = [(L["start"] + a, L["start"] + b) for a, b in rel]
            lo, hi = sg.get("words", [0, len(toks)])
            hi = len(toks) if hi is None else hi
            src_in = L["start"] if lo == 0 else snap((wt[lo - 1][1] + wt[lo][0]) / 2)
            src_out = L["end"] if hi == len(toks) else snap(min(wt[hi - 1][1] + 0.18, (wt[hi - 1][1] + wt[hi][0]) / 2))
            src_in = sg.get("cut_in", src_in)
            src_out = sg.get("cut_out", src_out)
            dur = src_out - src_in
            seg_words = []
            for k in range(lo, hi):
                s, e = wt[k]
                seg_words.append({"w": toks[k], "s": round(t + max(0.0, s - src_in), 3), "e": round(t + min(dur, max(0.05, e - src_in)), 3)})
            if lo > 0 and seg_words and seg_words[0]["w"][:1].islower():
                seg_words[0]["w"] = seg_words[0]["w"][:1].upper() + seg_words[0]["w"][1:]
            text = " ".join(toks[lo:hi])
            audio.append({"seg": sg["id"], "kind": "REUSE", "line": sg["line"], "wef": L["wef"], "at": round(t, 3),
                          "srcIn": round(src_in, 3), "srcOut": round(src_out, 3), "text": text,
                          **({"fadeOut": sg["fade_out"]} if "fade_out" in sg else {}),
                          **({"fadeIn": sg["fade_in"]} if "fade_in" in sg else {})})
            kind, src_range = ("WEF" if L["wef"] else "REUSE"), (src_in, src_out)
        else:
            text = sg["new"]
            toks = text.split()
            take = takes.get(sg["id_take"]) if sg.get("id_take") else None
            dur = take["dur"] if take else sg.get("est", round(len(toks) / 2.7 + 0.35, 2))
            weights = [len(x) + 2 for x in toks]
            tot, acc, seg_words = sum(weights), 0.0, []
            for k, x in enumerate(toks):
                s = t + 0.1 + (dur - 0.2) * acc / tot
                acc += weights[k]
                seg_words.append({"w": x, "s": round(s, 3), "e": round(t + 0.1 + (dur - 0.2) * acc / tot, 3)})
            if take and len(take["words"]) == len(toks):
                seg_words = [{"w": x, "s": round(t + w["s"], 3), "e": round(t + w["e"], 3)} for x, w in zip(toks, take["words"])]
            audio.append({"seg": sg["id"], "kind": "NEW", "at": round(t, 3), "dur": dur, "text": text,
                          **({"file": take["file"]} if take else {})})
            kind, src_range = "NEW", None
            recorded = bool(take)
        if sg.get("caption"):
            ct = sg["caption"].split()
            starts = [w["s"] for w in seg_words]
            e0 = seg_words[-1]["e"]
            cw = [{"w": x, "s": starts[min(len(starts) - 1, int(k / len(ct) * len(starts)))]} for k, x in enumerate(ct)]
            for k in range(len(cw)):
                cw[k]["e"] = cw[k + 1]["s"] if k + 1 < len(cw) else e0
            seg_words = cw
        segs.append({"id": sg["id"], "kind": kind, "text": text, "start": round(t, 3), "end": round(t + dur, 3),
                     "words": seg_words, "src": sg.get("src", []), "srcRange": src_range, "line": sg.get("line"),
                     "note": sg.get("note", ""), "alt": sg.get("alt", ""), "nocap": sg.get("nocap", False),
                     "recorded": recorded})
        t += dur
    duration = round(t + sh.get("tail", 2.8), 3)
    seg_by = {s["id"]: s for s in segs}

    def at(a):
        if isinstance(a, (int, float)):
            return float(a)
        m = re.fullmatch(r"\s*([^+\-]+?)\s*([+\-]\s*[\d.]+)?\s*", a)
        if not m:
            raise SystemExit(f"bad anchor {a!r}")
        base, off = m.group(1), float((m.group(2) or "0").replace(" ", ""))
        if base == "end":
            v = duration
        elif base == "start":
            v = 0.0
        elif ".w" in base:
            sid, rest = base.split(".w", 1)
            nth, key = rest.split(":", 1)
            nth = int(nth) if nth else 1
            hits = [w for w in seg_by[sid]["words"] if norm(w["w"]).startswith(norm(key))]
            if len(hits) < nth:
                raise SystemExit(f"{sh['slug']}: anchor {a!r}: word not found")
            v = hits[nth - 1]["s"]
        elif base.endswith(".e"):
            if base[:-2] not in seg_by:
                raise SystemExit(f"{sh['slug']}: unknown anchor {a!r}")
            v = seg_by[base[:-2]]["end"]
        else:
            if base not in seg_by:
                raise SystemExit(f"{sh['slug']}: unknown anchor {a!r}")
            v = seg_by[base]["start"]
        return round(max(0.0, min(duration, v + off)), 3)

    visuals = []
    vs = sh["visuals"]
    for k, v in enumerate(vs):
        s = at(v.get("from", 0))
        e = at(vs[k + 1]["from"]) if k + 1 < len(vs) else duration
        vv = {kk: x for kk, x in v.items() if kk != "from"}
        if "top" in vv and isinstance(vv["top"], dict):
            vv["top"] = dict(vv["top"])
        visuals.append({**vv, "start": s, "end": e})
    cards = []
    TIMEKEYS = ("flipAt", "bAt", "aAt", "hitAt", "typeTo", "markAt", "strikeAt", "swapAt", "dotAt", "stickAt", "gapAt", "secondAt", "hiAt", "drawAt", "typeFrom", "itemsUntil")
    for c in sh.get("cards", []):
        cc = {k: v for k, v in c.items() if k not in ("from", "to")}
        cc["start"] = at(c.get("from", 0))
        cc["end"] = at(c.get("to", "end"))
        for key in TIMEKEYS:
            if key in c:
                cc[key] = round(at(c[key]) - cc["start"], 3)
        for key in ("items", "dates"):  # lists of {"at": anchor, ...}
            if key in c:
                cc[key] = [{**x, "at": round(at(x["at"]) - cc["start"], 3)} for x in c[key]]
        cards.append(cc)
    nocap = [[at(a), at(b)] for a, b in sh.get("nocaps", [])]

    # caption groups: 2-4 words, at most ~24 characters, split at punctuation
    groups = []
    for s in segs:
        if s["nocap"] or not s["words"]:
            continue
        phrases, cur = [], []
        for w in s["words"]:
            cur.append(w)
            if re.search(r"[.,:;?!\"”…]$", w["w"]):
                phrases.append(cur)
                cur = []
        if cur:
            phrases.append(cur)
        merged = []
        for ph in phrases:
            if merged and (len(ph) == 1 or len(merged[-1]) == 1) and len(merged[-1]) + len(ph) <= 4:
                merged[-1] = merged[-1] + ph
            else:
                merged.append(ph)
        for ph in merged:
            n = len(ph)
            k = -(-n // 4)

            def chunks(k):
                base, extra = divmod(n, k)
                out, i = [], 0
                for q in range(k):
                    m = base + (1 if q < extra else 0)
                    out.append(ph[i:i + m])
                    i += m
                return out
            while k < n and max(len(" ".join(x["w"] for x in c)) for c in chunks(k)) > 24:
                k += 1
            groups.extend([("PLACEHOLDER" if s["kind"] == "NEW" and not s["recorded"] else s["kind"], c) for c in chunks(k)])
    caps = []
    for kind, g in groups:
        caps.append({"s": round(g[0]["s"] - 0.05, 3), "e": round(g[-1]["e"] + 0.25, 3), "new": kind == "PLACEHOLDER",
                     "words": [{"w": x["w"], "s": x["s"]} for x in g]})
    for k in range(len(caps) - 1):
        caps[k]["e"] = round(min(caps[k]["e"], caps[k + 1]["s"]), 3)
    caps = [c for c in caps if not any(a <= c["s"] < b for a, b in nocap)]

    bed = []
    for b in sh.get("bed", []):
        bb = dict(b)
        bb["start"] = at(b.get("from", 0))
        bb["end"] = at(b["to"]) if "to" in b else None
        bb.pop("from", None)
        bb.pop("to", None)
        for key in ("keys", "ramp"):
            if key in b:
                bb[key] = [[at(k[0]), *k[1:]] for k in b[key]]
        bed.append(bb)
    silence = [[at(a), at(b)] for a, b in sh.get("silence", [])]
    ff = None
    if sh.get("ff"):
        f = sh["ff"]
        ff = {"at": at(f["at"]), "dur": f.get("dur", 1.0), "glimpse": at(f["glimpse"]), "hold": f.get("hold", 0.38)}
    pinned = dict(sh["pinned_bar"])
    pinned["endAt"] = at(pinned.get("endAt", "end-2.6"))
    tl = {"id": sh["id"], "slug": sh["slug"], "fps": spec["fps"], "duration": duration, "audio": audio, "visuals": visuals,
          "cards": cards, "captions": caps, "bed": bed, "loop": sh.get("loop", True), "title": sh.get("title", ""),
          "silence": silence, "ff": ff, "pinned": pinned, "cover": sh.get("cover"), "context": sh.get("context", spec.get("context"))}
    return tl, segs


def picture_at(tl, t):
    for v in tl["visuals"]:
        if v["start"] <= t < v["end"]:
            if v["kind"] == "flow":
                return f"AI `{v['clip']}`"
            if v["kind"] in ("photo", "media"):
                return f"{v['kind']} `{Path(v['src']).stem}`"
            if v["kind"] == "stack":
                return "split " + " / ".join(Path(x.get("src", x.get("clip", ""))).stem for x in (v["a"], v["b"]))
            return v["kind"]
    return ""


def card_text(c):
    k = c["kind"]
    for key in ("text", "head", "name", "a"):
        if key in c and isinstance(c[key], str):
            return f"{k}: {c[key]}".replace("\n", " / ")
    return k


def write_md(spec, built):
    out = ["# Episode 02 Shorts: scripts (second by second)", "",
           "Generated by `build_shorts.py` from `shorts_spec.json`: edit the spec, not this file. Times are Short seconds.",
           "REUSE = cut from the final narration v5.5 (voice stems of mix v5; m:ss = the line's time in the master = programme",
           "time of the long video). WEF = her own voice (World Economic Forum talk, CC BY). **NEW** = a line written for the",
           "Shorts (approved 9 Nov 2026), recorded with the episode's A+ voice (voice/, takes.json); a NEW line without a take",
           "is a silent placeholder of its estimated length, its caption outlined.",
           ""]
    for sh, (tl, segs) in zip(spec["shorts"], built):
        out += [f"## {sh['num']} {sh['name']} (`{sh['id']}`)", "",
                f"- **Length:** {tl['duration']:.1f} s. **Post:** day {sh['post_day']}. **Pinned question bar:** \"{sh['pinned_bar']['text']}\" → \"{sh['pinned_bar']['endText']}\"",
                f"- **Title:** {sh['title']} ({len(sh['title'])} chars)",
                f"- **Flash-forward:** {tl['ff']['at']:.1f}–{tl['ff']['at'] + tl['ff']['dur']:.1f} s, glimpse of {tl['ff']['glimpse']:.1f} s" if tl["ff"] else "",
                f"- **Loop:** {sh.get('loop_note', '')}", "",
                "| Time | Picture | On screen | Narration | Sources |", "| --- | --- | --- | --- | --- |"]
        for s in segs:
            on = [card_text(c) for c in tl["cards"] if c["start"] <= s["start"] + 0.01 < c["end"] or s["start"] <= c["start"] < s["end"]]
            if s["kind"] in ("REUSE", "WEF"):
                a, b = s["srcRange"]
                nar = f"{s['kind']} {s['line']} ({fmt(a)}–{fmt(b)}): \"{s['text']}\""
            elif s["kind"] == "NEW":
                nar = f"**NEW** ({'recorded' if s['recorded'] else 'placeholder'}): \"{s['text']}\"" + (f" (REUSE alternative: {s['alt']})" if s["alt"] else "")
            else:
                nar = "(no voice)"
            if s["note"]:
                nar += f" — {s['note']}"
            out.append(f"| {s['start']:.1f}–{s['end']:.1f} | {picture_at(tl, s['start'] + 0.05)} | {'; '.join(on)} | {nar} | {', '.join(s['src'])} |")
        last = segs[-1]["end"]
        on = [card_text(c) for c in tl["cards"] if c["start"] >= last - 0.05]
        out += [f"| {last:.1f}–{tl['duration']:.1f} | {picture_at(tl, last + 0.05)} → dissolve into frame 1 | {'; '.join(on)} | (no voice) | |", ""]
        if sh.get("flags"):
            out += ["**Fact flags**", ""] + [f"- {f}" for f in sh["flags"]] + [""]
    (HERE / "shorts_scripts.md").write_text("\n".join(x for x in out if x is not None) + "\n")


def main():
    spec = json.load(open(SPEC))
    lines, words = load_lines(spec)
    OUT.mkdir(exist_ok=True)
    built = []
    for sh in spec["shorts"]:
        tl, segs = build_short(spec, sh, lines, words)
        (OUT / f"{sh['slug']}.json").write_text(json.dumps(tl, indent=1, ensure_ascii=False) + "\n")
        with open(OUT / f"{sh['slug']}_audio.csv", "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["seg", "kind", "line", "at_s", "src_in_s", "src_out_s", "dur_s", "text"])
            for a in tl["audio"]:
                w.writerow([a["seg"], a["kind"], a.get("line", ""), a["at"], a.get("srcIn", ""), a.get("srcOut", ""),
                            round(a.get("dur", a.get("srcOut", 0) - a.get("srcIn", 0)), 3), a["text"]])
        built.append((tl, segs))
        new = [s["id"] for s in segs if s["kind"] == "NEW"]
        print(f"{sh['id']:<28} {tl['duration']:5.1f} s  segments {len(segs)}  NEW {len(new)}  captions {len(tl['captions'])}")
    write_md(spec, built)
    print("wrote", OUT, "and shorts_scripts.md")


if __name__ == "__main__":
    main()
