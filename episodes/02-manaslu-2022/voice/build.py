"""Choose the best take of every pilot line, join with the timing-sheet gaps, add the WEF clip, polish, MP3.
(chatterbox env: numpy, torch, librosa). Imports wap-studio tools/tts.py and episode 01's finish.py / fx.py
read-only.

    python build.py choose            # -> pilot/choices.csv (every variant, every line: pick + why + flags)
    python build.py build [A B C]     # -> BULK/build/<passage>_<V>_dry.wav, _fx.wav; pilot/<passage>_<V>.mp3
    python build.py measure           # -> pilot/summary.csv, pilot/lines_measured.csv

Take choice per line (all takes of that line in that variant):
  1. fewest HARD word differences from the whisper check (a difference that only re-spells a name counts as
     soft: Whisper cannot judge names);
  2. then the lowest cost: pace error after the allowed tempo (|ln(rate/target)|), pitch movement against the
     variant's aim, a rising sentence end on a statement, unvoiced noise before/after the words (gasps,
     breaths, trailing garble), long inner silences, clipping, a level far from the other takes, and soft
     (name) differences.
"""
import csv
import difflib
import json
import math
import random
import re
import statistics
import subprocess
import sys
import tempfile
import wave
import zlib
from pathlib import Path

import numpy as np

import lines as L

VT = "/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/01-everest-1996/voice_test"
sys.path.insert(0, "/data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/tools")
sys.path.insert(0, VT)
from finish import lufs  # noqa: E402
from fx import mp3_16  # noqa: E402
import slicecheck as sc  # noqa: E402
from tts import ffmpeg_bin, room_tone  # noqa: E402

sc.SAME.update(L.SAME)
sc.ORD.update({"thirteenth": "thirteen", "fourteenth": "fourteen", "fifteenth": "fifteen", "sixteenth": "sixteen",
               "seventeenth": "seventeen", "eighteenth": "eighteen", "nineteenth": "nineteen"})
sc.SAME.update({"cthree": "c three", "cfour": "c four"})
SR = 24000
PILOT = L.HERE / "pilot"
OUT = L.BULK / "build"
NAMES = {"hilaree", "nelson", "manaslu", "lhotse", "exped", "elite", "pam", "dorjee", "karma", "gelje", "pasang",
         "nima", "dawa", "chettar", "anup", "rai", "sankhuwasabha", "jost", "kobusch", "kantipur", "arnette",
         "alan", "morrison", "morrisons", "sherpa", "corniced", "buddha", "telluride", "chamonix", "papsura",
         "hkakabo", "razi", "tyree", "laprak", "gorkha", "pur", "bahadur", "gurung", "yukta", "harila", "harilas",
         "palden", "namgye", "yulha", "nurbu", "pemba", "sharwa", "mccammon", "swayambhunath", "chhiring", "lalita",
         "nirmal", "purja", "dhruba", "jyoti", "guha", "fursemba", "kristin", "kathmandu", "myanmar"}
A_TARGET = 175          # A picks the take nearest episode 01's articulation rate at tempo 0.92
SPREAD_AIM = {"A": ("near", 3.2), "B": ("high", 4.5), "C": ("near", 2.8)}


def read(p):
    with wave.open(str(p)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768.0


def write(p, x):
    with wave.open(str(p), "wb") as w:
        w.setnchannels(1), w.setsampwidth(2), w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).round().astype("<i2").tobytes())


def ff(*a):
    r = subprocess.run([ffmpeg_bin(), "-hide_banner", "-nostdin", "-y", *map(str, a)], capture_output=True, text=True)
    return r.stderr


# --------------------------------------------------------------------------- choosing

QUOTE_MARK = re.compile(r"(?<![A-Za-z])'|'(?![A-Za-z])")
# Differences heard in every take of every variant and acoustically near-identical (listen, do not reroll)
ACCEPT = {("t16", "reach -> reached"), ("t02", "fixers -> fixes"), ("t16", "ten -> one thousand and"), ("n05", "climbs -> climes"), ("a19", "writer -> rider"), ("k14", "transitioned -> transition")}


def hard_soft(text, heard, rid=None):
    want, got = sc.words(QUOTE_MARK.sub("", text)), sc.words(QUOTE_MARK.sub("", heard))
    hard, soft = [], []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=want, b=got, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        d = f"{' '.join(want[i1:i2]) or '-'} -> {' '.join(got[j1:j2]) or '-'}"
        w = want[i1:i2]
        if (w and all(t in NAMES for t in w) and 0 < (j2 - j1) <= len(w) + 1) or (rid, d) in ACCEPT:
            soft.append(d)
        else:
            hard.append(d)
    return hard, soft


def tempo_for(v, r, wpm):
    if v == "A":
        return L.A_TEMPO
    target = L.params(r, v)["target_wpm"]
    lo, hi = L.TEMPO_RANGE
    if "LOW" in r["cues"]:
        lo = 0.76
    if len(r["text"].split()) <= 3:
        lo, hi = 0.85, 1.0
    return min(hi, max(lo, target / wpm))


def takes(v, r):
    d = L.BULK / "takes" / v / r["id"]
    out = []
    for p in sorted(d.glob("s*.wav")):
        if p.name.count(".") > 1:
            continue
        try:
            meta = json.loads(p.with_suffix(".json").read_text())
            pros = json.loads(p.with_suffix(".pros.json").read_text())
            asr = json.loads(p.with_suffix(".asr.json").read_text())
        except FileNotFoundError:
            continue
        hard, soft = hard_soft(r["text"], asr["heard"], r["id"])
        out.append({"path": p, "meta": meta, "pros": pros, "asr": asr, "hard": hard, "soft": soft})
    return out


def cost(v, r, t, med_level):
    p, cues = t["pros"], r["cues"]
    flags = []
    tempo = tempo_for(v, r, p["wpm"])
    target = A_TARGET if v == "A" else L.params(r, v)["target_wpm"]
    c = 4.0 * abs(math.log(p["wpm"] * tempo / target))
    sp = p["f0_spread"] or 0.0
    kind, aim = SPREAD_AIM[v]
    c += 0.3 * (max(0.0, aim - sp) if kind == "high" else abs(sp - aim))
    el = p["end_lift"] if p["end_lift"] is not None else 0.0
    if "QUESTION" in cues:
        c += 0.4 if el < -1.0 else 0.0
    elif el > 1.5:
        c += 0.5 * (el - 1.5)
        flags.append(f"end rises {el:+.1f} st")
    hn, tn = p["head_noise_s"] or 0.0, p["tail_noise_s"] or 0.0
    if hn > 0.25:
        c += 2 * (hn - 0.25)
        flags.append(f"noise before words {hn:.2f} s")
    if tn > 0.30:
        c += 3 * (tn - 0.30)
        flags.append(f"noise after words {tn:.2f} s")
    allow = 0.9 if any(ch in r["text"] for ch in "…:;") or "." in r["text"].rstrip(".?!\"") else 0.55
    if p["max_inner_sil_s"] > allow:
        c += 2 * (p["max_inner_sil_s"] - allow)
        flags.append(f"inner silence {p['max_inner_sil_s']:.2f} s")
    if p["clipped"]:
        c += 5
        flags.append(f"{p['clipped']} clipped samples")
    elif p["peak"] > 0.97:
        c += 0.5
    if abs(p["level_db"] - med_level) > 4:
        c += 0.5 if abs(p["level_db"] - med_level) <= 6 else 2.0
        flags.append(f"level {p['level_db'] - med_level:+.1f} dB vs takes")
    chars = len(r["text"])
    if not 0.040 <= p["span_s"] / chars <= 0.13 and chars >= 12:
        c += 2
        flags.append("length/chars odd")
    low = sum(1 for w in t["asr"]["words"] if w[3] < 0.35)
    c += 0.3 * low + 0.5 * len(t["soft"])
    return c, tempo, flags


def choose():
    """Bans (pilot/bans.json, {variant: {id: [seed]}}) = takes that failed the word check of the FINISHED audio
    (joincheck.py: after tempo, pause widening and fx); the next-best take is used instead."""
    bans = json.loads((PILOT / "bans.json").read_text()) if (PILOT / "bans.json").exists() else {}
    rows = []
    for v in "ABC":
        for r in L.pilot_rows():
            if "WEF" in r["cues"]:
                continue
            ts = [t for t in takes(v, r) if t["meta"]["seed"] not in bans.get(v, {}).get(r["id"], [])]
            if not ts:
                rows.append({"variant": v, "id": r["id"], "seed": "", "n_takes": 0})
                continue
            med = statistics.median(t["pros"]["level_db"] for t in ts)
            scored = []
            for t in ts:
                c, tempo, flags = cost(v, r, t, med)
                scored.append((len(t["hard"]), c, t, tempo, flags))
            scored.sort(key=lambda s: (s[0], s[1]))
            nh, c, t, tempo, flags = scored[0]
            clean = sum(1 for s in scored if s[0] == 0)
            rows.append({"variant": v, "id": r["id"], "seed": t["meta"]["seed"], "n_takes": len(ts),
                         "n_clean": clean, "hard": "; ".join(t["hard"]), "soft": "; ".join(t["soft"]),
                         "heard": t["asr"]["heard"], "cost": round(c, 2), "tempo": round(tempo, 3),
                         "raw_wpm": t["pros"]["wpm"], "final_wpm": round(t["pros"]["wpm"] * tempo, 1),
                         "f0_spread": t["pros"]["f0_spread"], "end_lift": t["pros"]["end_lift"],
                         "flags": "; ".join(flags), "delivery": t["meta"]["delivery"],
                         "exag": t["meta"]["exaggeration"], "cfg": t["meta"]["cfg_weight"],
                         "temp": t["meta"]["temperature"], "target_wpm": t["meta"]["target_wpm"] or A_TARGET})
    PILOT.mkdir(exist_ok=True)
    cols = list(dict.fromkeys(k for r in rows for k in r))
    with open(PILOT / "choices.csv", "w", newline="") as f:
        w = csv.DictWriter(f, cols)
        w.writeheader()
        w.writerows(rows)
    bad = [r for r in rows if r.get("hard") or not r.get("n_takes")]
    print(f"{len(rows)} lines; {len(bad)} without a clean take:")
    for r in bad:
        print(f"  {r['variant']} {r['id']}: {r.get('hard')}  | heard: {r.get('heard')}")
    return rows


# --------------------------------------------------------------------------- building

def atempo(x, tempo):
    if abs(tempo - 1) < 1e-3:
        return x
    with tempfile.TemporaryDirectory() as d:
        a, b = Path(d) / "a.wav", Path(d) / "b.wav"
        write(a, x)
        ff("-i", a, "-af", f"atempo={tempo:.4f}", "-ac", 1, "-ar", SR, "-c:a", "pcm_s16le", b)
        return read(b)


def edges(x, db=-45.0):
    loud = np.nonzero(np.abs(x) > 10 ** (db / 20))[0]
    return (loud[0] / SR, (len(x) - 1 - loud[-1]) / SR) if loud.size else (0.0, 0.0)


def speech_db(x):
    fr = int(0.01 * SR)
    n = len(x) // fr
    rms = np.sqrt((x[: n * fr].reshape(n, fr) ** 2).mean(1) + 1e-12)
    keep = rms > rms.max() * 10 ** (-30 / 20)
    return 20 * np.log10(np.sqrt((rms[keep] ** 2).mean()))


def fade(x, a=0.03, b=0.04):
    x = x.copy()
    na, nb = int(a * SR), int(b * SR)
    x[:na] *= 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, na))
    x[-nb:] *= 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, nb))
    return x


def wef_clip(r):
    """Her real voice, from the padded decode (0.5 s either side of the first cut). Crossfaded joins if two cuts."""
    src = read(L.BULK / "wef" / f"{r['id']}_pad.wav")
    t0 = r["wef"][0][0] - 0.5
    parts = []
    fr = int(0.01 * SR)

    def quietest(lo, hi):                       # sample index of the quietest 10 ms frame in [lo, hi] s
        seg = src[int(lo * SR): int(hi * SR)]
        k = len(seg) // fr
        e = (seg[: k * fr].reshape(k, fr) ** 2).mean(1)
        return int(lo * SR) + int(np.argmin(e)) * fr
    for a, b in r["wef"]:
        # snap each script cut point to the quietest frame just around it (k08: 09:22.85 sits in the tail of
        # "But"; the quiet before "there" is at 09:22.89-22.99, so the clip starts there)
        i0 = quietest(a - t0 - 0.05, a - t0 + 0.15)
        i1 = quietest(b - t0, b - t0 + 0.20)
        parts.append(fade(src[i0:i1], 0.02, 0.04))
        print(f"  WEF {r['id']}: cut {a:.2f}-{b:.2f} -> {t0 + i0 / SR:.2f}-{t0 + i1 / SR:.2f}")
    return np.concatenate(parts)


WIDEN = {"B": {",": 0.22, ":": 0.30, ";": 0.30, ".": 0.30, "…": 0.40},
         "C": {",": 0.28, ":": 0.38, ";": 0.38, ".": 0.38, "…": 0.50}}


def widen_eligible(r, v):
    return v in WIDEN and (r["cues"] & {"SLOW", "LOW"} or r["mood"] in ("fall", "close", "memorial")
                           or "…" in r["text"])


def widen(x, words, v):
    """B/C, [SLOW]/[LOW]/fall lines and every "…": lengthen the take's own pauses at punctuation inside the line.
    The cut is at the quietest 10 ms frame between the two words (Whisper word times), only where the take
    already pauses (below -40 dBFS), so no word is cut; the added quiet is digital silence under the room bed."""
    fr = int(0.01 * SR)
    cuts = []
    for (w, _, e, _), (_, s2, _, _) in zip(words[:-1], words[1:]):
        mark = next((m for m in ("…", "...", ":", ";", ",", ".") if w.endswith(m)), None)
        if not mark:
            continue
        add = WIDEN[v]["…" if mark == "..." else mark]
        a, b = int((e - 0.05) * SR), int((s2 + 0.05) * SR)
        if b - a < 2 * fr:
            continue
        seg = x[a:b]
        k = len(seg) // fr
        rms = np.sqrt((seg[: k * fr].reshape(k, fr) ** 2).mean(1) + 1e-12)
        i = int(np.argmin(rms))
        if 20 * np.log10(rms[i]) > -40:
            continue
        cuts.append((a + i * fr + fr // 2, add))
    out, last, total = [], 0, 0.0
    f = int(0.005 * SR)
    for c, add in cuts:
        piece = x[last:c].copy()
        piece[-f:] *= np.linspace(1, 0, f)
        out += [piece, np.zeros(int(add * SR), np.float32)]
        nxt = x[c:c + f].copy()
        last = c
        total += add
    rest = x[last:].copy()
    if cuts:
        rest[:f] *= np.linspace(0, 1, f)
    out.append(rest)
    return np.concatenate(out), total


def room(x, rt, wet_db, seed=3):
    rng = np.random.default_rng(seed)
    n = int(rt * SR)
    t = np.arange(n) / SR
    ir = rng.standard_normal(n) * np.exp(-6.91 * t / rt)
    k = int(0.0006 * SR) or 1
    ir = np.convolve(ir, np.ones(k) / k, mode="same")
    ir = np.concatenate([np.zeros(int(0.012 * SR)), ir])
    ir /= np.sqrt(np.sum(ir ** 2))
    m = len(x) + len(ir) - 1
    nfft = 1 << (m - 1).bit_length()
    wet = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)[: len(x)]
    return x + wet * 10 ** (wet_db / 20)


def polish(x, v):
    bass, harsh, wet, rt = L.FX[v]
    with tempfile.TemporaryDirectory() as d:
        a, b = Path(d) / "a.wav", Path(d) / "b.wav"
        write(a, x)
        ff("-i", a, "-af", f"bass=g={bass}:f=150:w=0.7,equalizer=f=3500:t=q:w=1.2:g={harsh}", "-ac", 1, "-ar", SR,
           "-c:a", "pcm_s16le", b)
        y = read(b)
    return room(y, rt, wet)


def build(pname, v, picks):
    rows = L.passage(pname)
    rng = random.Random(f"{pname}-{v}")
    items = []                                  # (row, audio, is_wef, gap_after)
    widened = {}
    for i, r in enumerate(rows):
        nxt = rows[i + 1] if i + 1 < len(rows) else None
        g = L.gap_after(r, v, nxt, rng) if nxt else 0.0
        if "WEF" in r["cues"]:
            items.append([r, wef_clip(r), True, g, 1.0, None])
            continue
        pk = picks[(v, r["id"])]
        tk = L.BULK / "takes" / v / r["id"] / f"s{pk['seed']}.wav"
        x = read(tk)
        tempo = float(pk["tempo"])
        if widen_eligible(r, v):
            x, added = widen(x, json.loads(tk.with_suffix(".asr.json").read_text())["words"], v)
            widened[r["id"]] = round(added, 2)
        items.append([r, atempo(x, tempo), False, g, tempo, pk["seed"]])
    lv = [speech_db(it[1]) for it in items if not it[2]]
    med = statistics.median(lv)
    for it in items:
        lvl = speech_db(it[1])
        if it[2]:
            it[1] = it[1] * 10 ** ((med - 1.0 - lvl) / 20)        # her voice 1 dB under the narration
        elif v != "A":                                             # B/C: pull outliers halfway to the median
            off = sum(L.LEVEL.get(c, 0.0) for c in it[0]["cues"])
            it[1] = it[1] * 10 ** (0.5 * (med + off - lvl) / 20)
    lead = 0.5
    t, placed, log = lead, [], []
    for k, (r, x, wef, g, tempo, seed) in enumerate(items):
        h, tl = edges(x)
        start = t - h if k else lead - h
        start = max(0.0, start)
        placed.append((int(round(start * SR)), x, wef))
        s0, s1 = start + h, start + len(x) / SR - tl
        log.append({"id": r["id"], "start": round(s0, 3), "end": round(s1, 3), "gap_after": round(g, 3),
                    "after_cue": r["after"] or "-", "tempo": round(tempo, 3), "seed": seed or "WEF", "wef": wef,
                    "widened_s": widened.get(r["id"], 0.0)})
        t = s1 + g
    total = int(round((t + 1.5) * SR))
    narr = np.zeros(total, np.float32)
    clip = np.zeros(total, np.float32)
    for p, x, wef in placed:
        (clip if wef else narr)[p: p + len(x)] += x
    bed = room_tone(total, SR, -60.0, seed=zlib.crc32((pname + v).encode()) % 1000).numpy()
    dry = narr + clip + bed
    fxd = polish(narr + bed, v) + clip
    peak = np.max(np.abs(fxd))
    if peak > 0.98:
        fxd *= 0.98 / peak
    OUT.mkdir(parents=True, exist_ok=True)
    stem = f"{pname}_{v}"
    write(OUT / f"{stem}_dry.wav", dry)
    write(OUT / f"{stem}_fx.wav", fxd)
    write(OUT / f"{stem}_narr.wav", narr + bed)
    mp3_16(OUT / f"{stem}_fx.wav", PILOT / f"{stem}.mp3")
    (OUT / f"{stem}_timeline.json").write_text(json.dumps(log, indent=1))
    print(f"{stem}: {total / SR:.1f} s")


def read_picks():
    return {(r["variant"], r["id"]): r for r in csv.DictReader(open(PILOT / "choices.csv"))}


# --------------------------------------------------------------------------- measuring

def measure():
    import librosa
    picks = read_picks()
    summ, per_line = [], []
    for pname in L.PASSAGES:
        rows = {r["id"]: r for r in L.passage(pname)}
        for v in "ABC":
            stem = f"{pname}_{v}"
            log = json.loads((OUT / f"{stem}_timeline.json").read_text())
            nar = [e for e in log if not e["wef"]]
            words = sum(len(rows[e["id"]]["text"].split()) for e in nar)
            first, last = log[0]["start"], log[-1]["end"]
            wef_t = sum(e["end"] - e["start"] + e["gap_after"] for e in log if e["wef"])
            eff = words / (last - first - wef_t) * 60
            ordinary = sum(e["gap_after"] for e in log[:-1] if e["after_cue"] in ("-", "~", "NAME", "¶") and not e["wef"])
            spans = sum(e["end"] - e["start"] for e in nar)
            flow = words / (spans + ordinary) * 60
            art = [len(rows[e["id"]]["text"].split()) / (e["end"] - e["start"]) * 60 for e in nar]
            slow_ids = [e for e in nar if rows[e["id"]]["cues"] & {"SLOW", "LOW", "QUESTION"} or rows[e["id"]]["mood"] == "fall"]
            slow = [len(rows[e["id"]]["text"].split()) / (e["end"] - e["start"]) * 60 for e in slow_ids]
            y, sr = librosa.load(OUT / f"{stem}_narr.wav", sr=16000)
            f0, vf, _ = librosa.pyin(y, fmin=60, fmax=320, sr=sr, frame_length=1024, hop_length=320)
            f = f0[vf & ~np.isnan(f0)]
            st = 12 * np.log2(f / np.median(f))
            m = lufs(OUT / f"{stem}_fx.wav")
            mm = lufs(PILOT / f"{stem}.mp3")
            ch = [picks[(v, e["id"])] for e in nar]
            gaps = [e["gap_after"] for e in log[:-1]]
            summ.append({"passage": pname, "variant": v, "length_s": round(log[-1]["end"] + 1.5, 1), "words": words,
                         "effective_wpm": round(eff, 1), "flow_wpm": round(flow, 1),
                         "line_wpm_median": round(statistics.median(art), 1),
                         "line_wpm_p10": round(float(np.percentile(art, 10)), 1),
                         "line_wpm_p90": round(float(np.percentile(art, 90)), 1),
                         "slow_lines_wpm": round(statistics.median(slow), 1) if slow else "",
                         "f0_median_hz": round(float(np.median(f)), 1), "f0_spread_st": round(float(np.std(st)), 2),
                         "f0_range_st": round(float(np.percentile(st, 95) - np.percentile(st, 5)), 2),
                         "LRA_lu": float(m["input_lra"]), "mp3_lufs": float(mm["input_i"]), "mp3_tp": float(mm["input_tp"]),
                         "quiet_total_s": round(sum(gaps), 1), "gap_median_s": round(statistics.median(gaps), 2),
                         "lines": len(nar), "lines_exact": sum(1 for c in ch if not c["hard"] and not c["soft"]),
                         "lines_name_only": sum(1 for c in ch if not c["hard"] and c["soft"]),
                         "lines_word_diff": sum(1 for c in ch if c["hard"]),
                         "mean_exag": round(statistics.mean(float(c["exag"]) for c in ch), 3),
                         "mean_cfg": round(statistics.mean(float(c["cfg"]) for c in ch), 3),
                         "mean_tempo": round(statistics.mean(float(c["tempo"]) for c in ch), 3)})
            for e, c in zip(nar, ch):
                per_line.append({"passage": pname, "variant": v, "id": e["id"], "seed": e["seed"],
                                 "start": e["start"], "end": e["end"], "gap_after": e["gap_after"],
                                 "after_cue": e["after_cue"], "tempo": e["tempo"], "widened_s": e.get("widened_s", 0),
                                 "wpm": round(len(rows[e["id"]]["text"].split()) / (e["end"] - e["start"]) * 60, 1),
                                 "f0_spread": c["f0_spread"], "end_lift": c["end_lift"], "hard": c["hard"],
                                 "soft": c["soft"], "flags": c["flags"], "text": rows[e["id"]]["text"]})
    for name, data in (("summary.csv", summ), ("lines_measured.csv", per_line)):
        with open(PILOT / name, "w", newline="") as f:
            w = csv.DictWriter(f, list(data[0]))
            w.writeheader()
            w.writerows(data)
    for s in summ:
        print(s)


def names_check():
    """pilot/names_check.mp3: every name once (A's calm delivery), 0.9 s apart. Take = the closest Whisper
    spelling (letters) with no artefact flags; Whisper cannot judge a name, so this only avoids garbled takes."""
    rows, parts, log = L.names_rows(), [], []
    for r in rows:
        best = None
        for t in takes("N", r):
            c, _, flags = cost("A", r, t, t["pros"]["level_db"])
            sim = difflib.SequenceMatcher(a=r["text"].lower(), b=t["asr"]["heard"].lower()).ratio()
            score = c - 3 * sim
            if best is None or score < best[0]:
                best = (score, t, sim, flags)
        _, t, sim, flags = best
        x = atempo(read(t["path"]), L.A_TEMPO)
        parts += [x, np.zeros(int(0.9 * SR), np.float32)]
        log.append({"name": r["text"], "tts_input": t["meta"]["tts_text"], "seed": t["meta"]["seed"],
                    "whisper_heard": t["asr"]["heard"], "letters_match": round(sim, 2), "flags": "; ".join(flags)})
    x = np.concatenate([np.zeros(int(0.5 * SR), np.float32)] + parts)
    x = x + room_tone(len(x), SR, -60.0, seed=77).numpy()
    y = polish(x, "A")
    write(OUT / "names_check_fx.wav", y)
    mp3_16(OUT / "names_check_fx.wav", PILOT / "names_check.mp3")
    with open(PILOT / "names_check.csv", "w", newline="") as f:
        w = csv.DictWriter(f, list(log[0]))
        w.writeheader()
        w.writerows(log)
    for e in log:
        print(e)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "choose":
        choose()
    elif cmd == "build":
        picks = read_picks()
        for v in (sys.argv[2:] or "ABC"):
            for p in L.PASSAGES:
                build(p, v, picks)
    elif cmd == "measure":
        measure()
    elif cmd == "names":
        names_check()
