#!/usr/bin/env python3
"""Build the Episode 01 Shorts from one hand-edited spec.

    python3 episodes/01-everest-1996/shorts/build_shorts.py

Reads  shorts/shorts_spec.json   (wording, order, pictures, cards: the only file to edit)
       voice_test/full_v5/timings_v5.csv  (line cut points in the long narration)
       edit/words_v5.json                 (word times, faster-whisper)
Writes shorts/timelines/<slug>.json       (read by remotion/src/Shorts, one per Short)
       shorts/timelines/<slug>_audio.csv  (narration cut list: REUSE = slice of the v5 WAV,
                                            NEW = still to record, with its estimated length)
       shorts/shorts_scripts.md           (second-by-second scripts for the creator)

Times in the spec are anchors, never typed seconds:
  "b"        start of segment b        "b.e"      end of segment b
  "b.w:wait" start of the first word in segment b that starts with "wait"
  "b.w2:x"   second such word          "end"      end of the Short
  any anchor may carry "+0.4" / "-0.2"; a bare number is seconds from the start.
REUSE lines must match timings_v5.csv text exactly (a "words": [from, to) slice keeps part of a
line). NEW lines get an estimated length (est, or ~2.6 words/s) until they are recorded.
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

# Spellings the TTS needed that captions must not show.
CAPTION_FIX = {"Coll": "Col", "Coll,": "Col,", "Coll.": "Col.", "M-I-T": "MIT"}


def norm(w: str) -> str:
    return re.sub(r"[^a-z0-9]", "", w.lower())


def fmt(t: float) -> str:
    m, s = divmod(max(0.0, t), 60)
    return f"{int(m)}:{s:04.1f}"


def load_lines(spec):
    rows = list(csv.DictReader(open(EP / spec["timings"])))
    lines = {}
    for r in rows:
        if r["kind"] == "line":
            lines.setdefault(r["line"], (float(r["start_s"]), float(r["end_s"])))
    words = {e["line"]: e["words"] for e in json.load(open(EP / spec["words"]))}
    return lines, words


def align(script_tokens, wh):
    """Give every script token a (start, end) from the whisper words of the same line.
    Matched tokens take whisper times; the rest are spread between their neighbours."""
    a = [norm(t) for t in script_tokens]
    b = [norm(w["w"]) for w in wh]
    times: list[tuple[float, float] | None] = [None] * len(a)
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            w = wh[blk.b + k]
            times[blk.a + k] = (w["s"], w["e"])
    # fill gaps by interpolation between known neighbours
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
        if right < left:
            right = left
        span = right - left
        k = j - i
        for q in range(k):
            s = left + span * q / k
            e = left + span * (q + 1) / k
            times[i + q] = (s, e)
        i = j
    return times


def tokens_of(text: str):
    return text.split()


LONG: dict = {}
# Chosen takes of the NEW lines (written by pick_takes.py): id -> {file, dur, words[{s,e}]}
TAKES: dict = json.load(open(HERE / "voice" / "takes.json")) if (HERE / "voice" / "takes.json").exists() else {}


_WAV: dict = {}


def snap(spec, t, win=0.15):
    import wave

    import numpy as np
    if "x" not in _WAV:
        path = EP.parent.parent / "remotion" / "public" / spec["narration"]
        with wave.open(str(path)) as w:
            _WAV["sr"] = w.getframerate()
            _WAV["x"] = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    x, sr = _WAV["x"], _WAV["sr"]
    fr = int(0.01 * sr)
    a = int((t - win) * sr)
    best, bt = 9.0, t
    for i in range(0, int(2 * win * sr) - fr, fr // 2):
        e = float(np.sqrt(np.mean(x[a + i:a + i + fr] ** 2)))
        if e < best:
            best, bt = e, (a + i + fr / 2) / sr
    return round(bt, 3)


def build_short(spec, sh, lines, words):
    lead = sh.get("lead", 0.3)
    t = 0.0
    segs = []
    audio = []
    for idx, sg in enumerate(sh["segments"]):
        gap = sg.get("gap", lead if idx == 0 else spec.get("gap", 0.45))
        t += gap
        if "reuse" in sg:
            line = sg["reuse"]
            if line not in lines:
                raise SystemExit(f"{sh['slug']}: REUSE line not in timings: {line!r}")
            ls, le = lines[line]
            toks = tokens_of(line)
            wt = align(toks, words[line]) if line in words else None
            lo, hi = sg.get("words", [0, len(toks)])
            hi = len(toks) if hi is None else hi
            if wt is None:
                raise SystemExit(f"no word times for {line!r}")
            src_in = ls if lo == 0 else (wt[lo - 1][1] + wt[lo][0]) / 2
            src_out = le if hi == len(toks) else min(wt[hi - 1][1] + 0.18, (wt[hi - 1][1] + wt[hi][0]) / 2)
            # whisper can run a little ahead of the cut points; never start before the cut
            src_in = max(src_in, ls) if lo == 0 else src_in
            # snap partial cuts to the quietest 10 ms within +-0.15 s (whisper word times drift)
            if lo > 0:
                src_in = snap(spec, src_in)
            if hi < len(toks):
                src_out = snap(spec, src_out)
            src_in = sg.get("cut_in", src_in)     # hand-set cut points (seconds in the narration WAV),
            src_out = sg.get("cut_out", src_out)  # read off the energy envelope where whisper's times drift
            src_in += sg.get("in_offset", 0.0)   # hand nudge for a partial cut (verified by join_check.py)
            src_out += sg.get("out_offset", 0.0)
            dur = src_out - src_in
            seg_words = []
            for k in range(lo, hi):
                s, e = wt[k]
                seg_words.append({"w": toks[k], "s": round(t + max(0.0, s - src_in), 3),
                                  "e": round(t + min(dur, max(0.05, e - src_in)), 3)})
            if lo > 0 and seg_words and seg_words[0]["w"][:1].islower():
                seg_words[0]["w"] = seg_words[0]["w"][:1].upper() + seg_words[0]["w"][1:]
            text = " ".join(toks[lo:hi])
            audio.append({"seg": sg["id"], "kind": "REUSE", "at": round(t, 3), "src": spec["narration"],
                          "srcIn": round(src_in, 3), "srcOut": round(src_out, 3), "text": text,
                          **({"fadeOut": sg["fade_out"]} if "fade_out" in sg else {}),
                          **({"fadeIn": sg["fade_in"]} if "fade_in" in sg else {})})
            kind = "REUSE"
            src_range = (src_in, src_out)
            long_range = LONG.get(line)
        else:
            text = sg["new"]
            toks = tokens_of(text)
            take = TAKES.get(sg["id_take"]) if sg.get("id_take") else None
            dur = take["dur"] if take else sg.get("est", round(len(toks) / 2.6 + 0.3, 2))
            weights = [len(x) + 2 for x in toks]
            tot = sum(weights)
            acc = 0.0
            seg_words = []
            for k, x in enumerate(toks):
                s = t + 0.1 + (dur - 0.2) * acc / tot
                acc += weights[k]
                e = t + 0.1 + (dur - 0.2) * acc / tot
                seg_words.append({"w": x, "s": round(s, 3), "e": round(e, 3)})
            if take and len(take["words"]) == len(toks):
                seg_words = [{"w": x, "s": round(t + w["s"], 3), "e": round(t + w["e"], 3)} for x, w in zip(toks, take["words"])]
            audio.append({"seg": sg["id"], "kind": "NEW", "at": round(t, 3), "dur": dur, "text": text,
                          **({"file": take["file"]} if take else {})})
            kind = "NEW"
            src_range = None
            long_range = None
        if sg.get("caption"):
            # caption override (e.g. numerals): spread its tokens over the spoken word span
            ct = tokens_of(sg["caption"])
            s0, e0 = seg_words[0]["s"], seg_words[-1]["e"]
            starts = [w["s"] for w in seg_words]
            cw = []
            for k, x in enumerate(ct):
                p = k / len(ct)
                s = starts[min(len(starts) - 1, int(p * len(starts)))]
                cw.append({"w": x, "s": s})
            for k in range(len(cw)):
                cw[k]["e"] = cw[k + 1]["s"] if k + 1 < len(cw) else e0
            seg_words = cw
        for w in seg_words:
            w["w"] = CAPTION_FIX.get(w["w"], w["w"])
        segs.append({"id": sg["id"], "kind": kind, "text": text, "start": round(t, 3),
                     "end": round(t + dur, 3), "words": seg_words, "src": sg.get("src", []),
                     "srcRange": src_range, "long": long_range, "note": sg.get("note", ""), "alt": sg.get("alt", ""),
                     "nocap": sg.get("nocap", False)})
        t += dur
    duration = round(t + sh.get("tail", 1.2), 3)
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
            v = seg_by[base[:-2]]["end"]
        else:
            v = seg_by[base]["start"]
        return round(max(0.0, min(duration, v + off)), 3)

    visuals = []
    vs = sh["visuals"]
    for k, v in enumerate(vs):
        s = at(v.get("from", 0))
        e = at(vs[k + 1]["from"]) if k + 1 < len(vs) else duration
        vv = {kk: vv for kk, vv in v.items() if kk != "from"}
        visuals.append({**vv, "start": s, "end": e})
    cards = []
    for c in sh.get("cards", []):
        cc = {k: v for k, v in c.items() if k not in ("from", "to")}
        cc["start"] = at(c.get("from", 0))
        cc["end"] = at(c.get("to", "end"))
        for key in ("flipAt", "secondAt", "bAt", "aAt", "hitAt"):
            if key in c:
                cc[key] = round(at(c[key]) - cc["start"], 3)
        cards.append(cc)
    nocap = [[at(a), at(b)] for a, b in sh.get("nocaps", [])]

    # caption groups: 2-4 words. Split into phrases at punctuation, fold one-word phrases
    # into a neighbour, then cut long phrases into balanced chunks of at most 4 words.
    groups = []
    for s in segs:
        if s["nocap"]:
            continue
        phrases, cur = [], []
        for w in s["words"]:
            cur.append(w)
            if re.search(r"[.,:;?!\"”]$", w["w"]):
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
            # 2-4 words per chunk and at most ~26 characters (two short lines of 84 px type)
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
            while k < n and max(len(" ".join(x["w"] for x in c)) for c in chunks(k)) > 26:
                k += 1
            groups.extend(chunks(k))
    caps = []
    for g in groups:
        s0 = g[0]["s"]
        caps.append({"s": round(s0 - 0.05, 3), "e": round(g[-1]["e"] + 0.25, 3),
                     "words": [{"w": x["w"], "s": x["s"]} for x in g]})
    for k in range(len(caps) - 1):  # never overlap the next group
        caps[k]["e"] = round(min(caps[k]["e"], caps[k + 1]["s"]), 3)
    caps = [c for c in caps if not any(a <= c["s"] < b for a, b in nocap)]

    sfx = [{"at": at(x["at"]), "what": x["what"]} for x in sh.get("sfx", [])]
    bed = []
    for b in sh.get("bed", []):
        bb = dict(b)
        bb["start"] = at(b.get("from", 0))
        bb["end"] = at(b.get("to", "end")) if "to" in b else None
        bb.pop("from", None)
        bb.pop("to", None)
        if "accelFrom" in b:
            bb["accelFrom"] = at(b["accelFrom"])
        # "@pulse" keys [[anchor, rate/s, gain dB, speed], ...] and gain ramps [[anchor, gain dB], ...]
        for key in ("keys", "ramp"):
            if key in b:
                bb[key] = [[at(k[0]), *k[1:]] for k in b[key]]
        bed.append(bb)
    silence = [[at(a), at(b)] for a, b in sh.get("silence", [])]
    tl = {"id": sh["id"], "slug": sh["slug"], "fps": spec["fps"], "duration": duration,
          "audio": audio, "visuals": visuals, "cards": cards, "captions": caps, "sfx": sfx, "bed": bed,
          "loop": sh.get("loop", True), "pill": sh.get("pill", spec.get("pill")), "title": sh.get("title", ""),
          "pillIn": sh.get("pillIn", 0), "silence": silence}
    return tl, segs


def picture_at(tl, t):
    for v in tl["visuals"]:
        if v["start"] <= t < v["end"]:
            if v["kind"] == "flow":
                return f"AI `{v['clip']}`"
            if v["kind"] == "photo":
                return f"photo `{Path(v['src']).stem}`"
            return v["kind"]
    return ""


def card_text(c):
    k = c["kind"]
    if k == "punch":
        return f"**{c['text']}**"
    if k == "hud":
        if "b" not in c:
            return f"HUD {c['head']}: \"{c['a']}\""
        return f"HUD \"{c['a']}\" → red \"{c['b']}\" ({c.get('note', '')})"
    if k == "split":
        return f"split {c['a']} \\| {c['b']}"
    if k == "radio":
        return f"radio waveform: {c.get('label', '')} {c.get('sub', '')}"
    if k == "map1995":
        return f"1995 map: {c.get('label', '')}"
    if k == "question":
        return f"end card: \"{c['text']}\" {c.get('line2', '')} / \"{c.get('sub', '')}\" / {c.get('pointer', '')}"
    if k == "hook":
        return f"hook title **{c['text'].replace(chr(10), ' / ')}**" + (f" + \"{c['sub']}\"" if c.get("sub") else "")
    if k == "clock":
        return f"story clock {c['text']}"
    if k == "name":
        return f"name: {c['name']}, {c.get('role', '')}"
    if k == "tag":
        return f"tag: {c['text']}"
    if k == "memorial":
        return f"memorial card: {c['name']}, {c.get('role', '')}"
    if k == "date":
        return f"date: {c['text']} {c.get('sub', '')}".strip()
    if k == "quote":
        return f"letter card: {c.get('attr', '')}"
    return k


def write_md(spec, built):
    out = [
        "# Episode 01 Shorts: scripts (second by second)",
        "",
        "Generated by `build_shorts.py` from `shorts_spec.json`. Edit the spec, not this file.",
        "Times are Short seconds. REUSE = cut from the final v6 narration (`voice_test/full_v6`, text exactly as in",
        "`timings_v6.csv`; m:ss = cut point in the v6 WAV = programme time in the final cut). NEW = recorded for the Shorts",
        "(table below).",
        "",
        "All four: 1080×1920, 30 fps, no logo, no spoken subscribe ask. Cold-audience layout (2 Nov): context pill",
        "\"MOUNT EVEREST · MAY 1996 · 8,848 m\" large for ~3 s then small; hook title at 0:00 in the top band; middle kept",
        "clear; captions (84 px, 2-4 words) in the lower band, hidden under punch / end cards; name cards and tags on the",
        "bottom safe line; end card fully visible >= 2.8 s with \"▼ FULL DOCUMENTARY BELOW\", then a dissolve into frame 1.",
        "Formula of ① (3 Nov) on all four: every Short opens on the date, the context pill snaps in at 0.1 s on a sub-bass",
        "hit, amber headline with one red key phrase (no plate: heavy dark stroke + shadow), a sound motif that builds, a",
        "HARD CUT of all sound into exactly 1.0 s of digital silence, then the closing line/question and the end card on a",
        "dark pad swell into the loop.",
        "Every AI clip carries the \"Reconstruction\" tag. The SFX column is the brief; the bed actually mixed is the",
        "spec's `bed` list (mix_shorts.py: episode SFX library + score, ducked under the voice, -14 LUFS, TP <= -1 dBTP).",
        "",
        "## The NEW lines (approved by the creator, 2 Nov 2026; recorded)",
        "",
        "Onyx Chatterbox config `voice_test/configs/story/cb_am_onyx_s3.json`, calm delivery, as the episode hooks",
        "(`voice/make_shorts_voice.sh`, 8 seeds on gpu-a100, job 34211034). Word check: `voice_test/slicecheck.py` on every",
        "take (31 of 32 exact; s6007 n2 said \"while waiting\"). Round 4 (3 Nov, job 34237208, `voice/recording_copy_r4.md`):\n"
        "n2c and n3d, the dated openers of ② and ③ (they replace n2a and n3c, kept below for the record); 15 of 16 exact\n"
        "(s5007 n2c dropped \"are\"). Pick by measurement (`voice/score_takes.py`): pitch near",
        "the narrator's (median f0 98.6 Hz), calm pitch spread, a natural rate; then level-matched to the reused narration.",
        "",
        "| Line | Text | Take | Length | Whisper heard | Sources |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    srcs = {sg.get("id_take"): ", ".join(sg.get("src", [])) for sh in spec["shorts"] for sg in sh["segments"] if sg.get("id_take")}
    texts = {sg.get("id_take"): sg["new"] for sh in spec["shorts"] for sg in sh["segments"] if sg.get("id_take")}
    for k, v in TAKES.items():
        out.append(f"| {k} | {texts.get(k, '')} | {v['take']} (`voice/{v['file']}`) | {v['dur']:.2f} s | {v['heard']} | {srcs.get(k, '')} |")
    out.append("")
    for sh, (tl, segs) in zip(spec["shorts"], built):
        out += [f"## {sh['num']} {sh['name']} (`{sh['id']}`)", ""]
        out += [f"- **Length:** {tl['duration']:.1f} s, one held beat: {sh.get('held', '?')}. **Post:** day {sh['post_day']} after the episode.",
                f"- **Decision:** {sh['decision']}",
                f"- **Title:** {sh['title']} ({len(sh['title'])} chars)",
                f"- **Loop:** {sh['loop_note']}",
                ""]
        out += ["| Time | Picture | On screen | Narration | SFX / music | Sources |",
                "| --- | --- | --- | --- | --- | --- |"]
        rows = []
        for s in segs:
            on = [card_text(c) for c in tl["cards"] if c["start"] <= s["start"] + 0.01 < c["end"] or s["start"] <= c["start"] < s["end"]]
            sfx = [x["what"] for x in tl["sfx"] if s["start"] - 0.6 <= x["at"] < s["end"]]
            if s["kind"] == "REUSE":
                a, b = s["srcRange"]
                nar = f"REUSE ({fmt(a)}–{fmt(b)}): \"{s['text']}\""
            else:
                nar = f"**NEW**: \"{s['text']}\""
                if s["alt"]:
                    nar += f" (alt: {s['alt']})"
            if s["note"]:
                nar += f" — {s['note']}"
            rows.append(f"| {s['start']:.1f}–{s['end']:.1f} | {picture_at(tl, s['start'] + 0.05)} | {'; '.join(on)} | {nar} | {'; '.join(sfx)} | {', '.join(s['src'])} |")
        last = segs[-1]["end"]
        on = [card_text(c) for c in tl["cards"] if c["end"] > last + 0.05 and c["start"] >= last - 0.05]
        rows.append(f"| {last:.1f}–{tl['duration']:.1f} | {picture_at(tl, last + 0.05)} → loop dissolve into frame 1 | {'; '.join(on)} | (silence) | {'; '.join(x['what'] for x in tl['sfx'] if x['at'] >= last)} | |")
        out += rows + [""]
        out += ["**Pinned comment**", "", "> " + sh["pinned"].replace("\n", "\n> "), "",
                "**Facebook / Instagram caption**", "", "> " + sh["fb"].replace("\n", "\n> "), ""]
        if sh.get("flags"):
            out += ["**Fact flags**", ""] + [f"- {f}" for f in sh["flags"]] + [""]
    (HERE / "shorts_scripts.md").write_text("\n".join(out) + "\n")


def main():
    spec = json.load(open(SPEC))
    lines, words = load_lines(spec)
    if spec.get("long_timings"):
        for r in csv.DictReader(open(EP / spec["long_timings"])):
            if r["kind"] == "line":
                LONG.setdefault(r["line"], (float(r["start_s"]), float(r["end_s"])))
    OUT.mkdir(exist_ok=True)
    built = []
    for sh in spec["shorts"]:
        tl, segs = build_short(spec, sh, lines, words)
        (OUT / f"{sh['slug']}.json").write_text(json.dumps(tl, indent=1, ensure_ascii=False) + "\n")
        with open(OUT / f"{sh['slug']}_audio.csv", "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["seg", "kind", "at_s", "src", "src_in_s", "src_out_s", "dur_s", "text"])
            for a in tl["audio"]:
                w.writerow([a["seg"], a["kind"], a["at"], a.get("src", ""), a.get("srcIn", ""), a.get("srcOut", ""),
                            round(a.get("dur", (a.get("srcOut", 0) - a.get("srcIn", 0))), 3), a["text"]])
        built.append((tl, segs))
        new = sum(1 for s in segs if s["kind"] == "NEW")
        lr = [s["long"] for s in segs if s["long"]]
        miss = [s["id"] for s in segs if s["kind"] == "REUSE" and not s["long"]]
        span = f"long video {fmt(min(a for a, _ in lr))}-{fmt(max(b for _, b in lr))}" if lr else ""
        print(f"{sh['id']:<26} {tl['duration']:5.1f} s  segments {len(segs)}  NEW {new}  captions {len(tl['captions'])}  {span}"
              + (f"  (not in long timings: {miss})" if miss else ""))
        print("   ", "; ".join(f"{s['id']} {fmt(s['long'][0])}" for s in segs if s["long"]))
    write_md(spec, built)
    print("wrote", OUT, "and shorts_scripts.md")


if __name__ == "__main__":
    main()
