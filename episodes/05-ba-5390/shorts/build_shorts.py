"""Ep05 Shorts: shorts_spec.json -> timelines/<slug>.json (picture, captions, overlays) + sound/bulk/mix/shorts/<slug>.wav (its own mix).

Unlike the Ep04 Shorts (windows of the long film), each Ep05 Short is written as a Short: a list of BEATS. A beat is one
narration line plus the pictures that run under it.
  v     "new:<id>"  a line recorded for the Shorts (voice/lines_shorts.txt; takes in the laptop voice kit)
        "ep:<part>" a line of the episode narration (voice/ep05_en_v1.wav, cut by voice/timeline_en_v1.parts.csv)
  radio true = the narrator through sound/radio_filter.py (official transcript lines only; never a recording)
  words part of the line only: "quote" (the quoted words) or [first, last+1] (word numbers in the script text)
  hit true (on the Short) = "own hit" style: no pinned bar, hard-cut loop, tail may be 0
  pics may also be {plate} (an enhanced opener), {photo} (a real photograph) or {split} (two stacked)
  ESTIMATE=1: a line with no take yet becomes silence of the likely length, so pictures can be built first
  pre / gap  silence before / after the line (s). pics: [{clip|still|comp|black, dur?}], none = the last picture goes on.
  over  overlays, timed from the line's first word: {big|count|tag|stamp|question, at, dur}
        says "words" = the caption words this overlay already shows ("*" = the whole line): they leave the captions, and
        the overlay stays up while they are spoken. Never the same words twice on screen.
  fx    effects: {src, at, peak|lufs, dur, fo, rate}; `at` is an anchor.
Anchors: a number (s), or "b<N>s" beat start, "b<N>v" first word, "b<N>e" last word, with an optional +/- offset
("b4e+0.3"). Music, beds and gates use the same anchors.
Mix: voice -16 LUFS, music and beds duck under the words, master -14 LUFS with a -1.5 dBFS ceiling.
Captions: word times from faster-whisper (medium.en, CPU, cached in voice/words/), text from the script, digits restored.

    python -I build_shorts.py [slug ...]
"""
from __future__ import annotations

import csv
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import pyloudnorm as pyln
import soundfile as sf
from scipy import signal
from scipy.ndimage import minimum_filter1d, uniform_filter1d

HERE = Path(__file__).resolve().parent
EP = HERE.parent
sys.path.insert(0, str(EP / "sound"))
import radio_filter  # noqa: E402

SPEC = json.loads((HERE / "shorts_spec.json").read_text(encoding="utf-8"))
SR, FPS = 48000, 30
GEN, MUS, VID = EP / "sound/bulk/sfx_gen", EP / "sound/bulk/music_lib", EP / "sound/bulk/vidiq_lib"
OUT = EP / "sound/bulk/mix/shorts"      # = remotion/public/episodes/05/shorts_audio (junction); wav, not in git
KIT = Path(os.environ.get("VOICE_KIT", r"E:\Arpan_yt_extra\Decision Altitude\voice_tests\out\vox"))
SEEDS = ["ep05_shorts_s3007", "ep05_shorts_s3011"]
PICKS, WORDS = HERE / "voice/picks", HERE / "voice/words"
FFMPEG = os.environ.get("FFMPEG", str(EP.parents[1] / "remotion/node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe"))
VOICE_LUFS, MASTER_LUFS, CEILING_DB = -16.0, -14.0, -1.5
METER = pyln.Meter(SR)

NEW = dict(l.split("|", 1) for l in (HERE / "voice/lines_shorts.txt").read_text(encoding="utf-8").splitlines() if "|" in l and not l.startswith("#"))
EPTEXT = dict(l.split("|", 1) for l in (EP / "voice/lines_en_parts.txt").read_text(encoding="utf-8-sig").splitlines() if "|" in l and not l.startswith("#"))
PARTS = {r["part"]: (float(r["start"]), float(r["end"])) for r in csv.DictReader(open(EP / "voice/timeline_en_v1.parts.csv", encoding="utf-8"))}

# spoken words -> what the caption shows
DIGITS = [
    ("seventeen thousand feet", "17,000 feet"), ("eighty-seven", "87"), ("eighty-four", "84"), ("twenty-two", "22"),
    ("nineteen ninety", "1990"), ("thirty-three", "33"), ("sixteen", "16"), ("five months", "5 months"),
    ("seven miles", "7 miles"), ("three miles", "3 miles"), ("four in the morning", "4 in the morning"),
    ("minus seventeen degrees", "minus 17 degrees"), ("minus seventeen", "minus 17"), ("ninety bolts", "90 bolts"), ("fifteen years", "15 years"),
]


def db(x):
    return 10 ** (x / 20)


def lufs(x):
    if len(x) < SR:
        x = np.concatenate([x, np.zeros((SR - len(x), x.shape[1]), x.dtype)])
    v = METER.integrated_loudness(x.astype(np.float64))
    return v if np.isfinite(v) else -70.0


def load(path: Path, start=0.0, dur=None) -> np.ndarray:
    """Any audio -> float32 stereo at SR (mp3 and other rates through ffmpeg)."""
    path = Path(path)
    info = None if path.suffix == ".mp3" else sf.info(path)
    if info is None or info.samplerate != SR:
        tmp = Path(tempfile.gettempdir()) / f"sh05_{path.stem}_{int(start * 10)}.wav"
        cmd = [FFMPEG, "-y", "-v", "error", "-ss", f"{start}", "-i", str(path)] + (["-t", f"{dur}"] if dur else []) + ["-ar", str(SR), "-ac", "2", str(tmp)]
        subprocess.run(cmd, check=True)
        x, _ = sf.read(tmp, dtype="float32", always_2d=True)
        tmp.unlink()
        return x
    x, _ = sf.read(path, dtype="float32", always_2d=True, start=int(start * SR), frames=int(dur * SR) if dur else -1)
    return x if x.shape[1] == 2 else np.repeat(x, 2, axis=1)


def fades(x, fin, fout):
    x = x.copy()
    a, b = min(int(fin * SR), len(x)), min(int(fout * SR), len(x))
    if a > 0:
        x[:a] *= np.linspace(0, 1, a, dtype=np.float32)[:, None]
    if b > 0:
        x[-b:] *= np.linspace(1, 0, b, dtype=np.float32)[:, None]
    return x


def loop(x, n, xf=1.0):
    k = min(int(xf * SR), len(x) // 3)
    out = x.copy()
    w = np.linspace(0, 1, k, dtype=np.float32)[:, None]
    while len(out) < n:
        out = np.concatenate([out[:-k], out[-k:] * (1 - w) + x[:k] * w, x[k:]])
    return out[:n]


def trim(m: np.ndarray, pad=0.03) -> np.ndarray:
    """Cut the silence at both ends of a mono take."""
    env = uniform_filter1d(np.abs(m), int(0.01 * SR))
    on = np.where(env > 0.012 * max(env.max(), 1e-6) + 1e-4)[0]
    if not len(on):
        return m
    a, b = max(0, on[0] - int(pad * SR)), min(len(m), on[-1] + int((pad + 0.05) * SR))
    y = m[a:b].copy()
    k = int(0.008 * SR)
    y[:k] *= np.linspace(0, 1, k)
    y[-k:] *= np.linspace(1, 0, k)
    return y


def speech_db(m: np.ndarray) -> float:
    hop = int(0.05 * SR)
    fr = np.array([np.sqrt(np.mean(m[i:i + hop] ** 2)) for i in range(0, max(1, len(m) - hop), hop)])
    fr = np.sort(fr)[int(len(fr) * 0.4):]
    return 20 * np.log10(np.sqrt(np.mean(fr ** 2)) + 1e-9)


CANON = [("seventeen thousand", "17000"), ("17 000", "17000"), ("eighty seven", "87"), ("twenty two", "22"), ("co pilot", "copilot"),
         ("store man", "storeman"), ("two thirds", "twothirds"), ("millimeter", "millimetre"), ("five months", "5 months"),
         ("four in", "4 in"), ("five minutes", "5 minutes")]


def canon(s: str) -> list[str]:
    """Words for comparing a take with the script: spelling and digit differences are not errors."""
    t = " ".join(norm(s))
    for a, b in CANON:
        t = t.replace(a, b)
    return t.split()


def norm(s: str) -> list[str]:
    return re.sub(r"[^a-z0-9 ]", " ", s.lower().replace("-", " ").replace("'", "")).split()


_W = None
_DONE: set[str] = set()


def whisper(path: Path):
    global _W
    if _W is None:
        from faster_whisper import WhisperModel
        _W = WhisperModel("medium.en", device="cpu", compute_type="int8")
    segs, _ = _W.transcribe(str(path), language="en", word_timestamps=True, beam_size=5)
    return [{"w": w.word.strip(), "s": float(w.start), "e": float(w.end)} for s in segs for w in s.words]


def edits(r, h):
    d = list(range(len(h) + 1))
    for i, a in enumerate(r, 1):
        p, d[0] = d[0], i
        for j, b in enumerate(h, 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (a != b))
    return d[len(h)]


def voice_line(key: str) -> tuple[np.ndarray, list[dict], str]:
    """(mono audio at SR, heard words with times, the script text) of one line; picks the better take of a new line."""
    kind, lid = key.split(":")
    PICKS.mkdir(parents=True, exist_ok=True)
    WORDS.mkdir(parents=True, exist_ok=True)
    wav, wj = PICKS / f"{kind}_{lid}.wav", WORDS / f"{kind}_{lid}.json"
    text = (NEW if kind == "new" else EPTEXT)[lid].strip()
    repick = kind == "new" and os.environ.get("REPICK") == "1" and lid not in _DONE  # REPICK=1: choose the takes again
    _DONE.add(lid)
    if not repick and wav.exists() and wj.exists() and json.loads(wj.read_text(encoding="utf-8")).get("text") == text:
        m, _ = sf.read(wav, dtype="float64")
        return m, json.loads(wj.read_text(encoding="utf-8"))["words"], text
    if kind == "ep":
        a, b = PARTS[lid]
        m, sr = sf.read(EP / "voice/ep05_en_v1.wav", start=max(0, int((a - 0.04) * SR)), stop=int((b + 0.1) * SR), dtype="float64")
        assert sr == SR
        m = trim(m if m.ndim == 1 else m.mean(axis=1))
        sf.write(wav, m, SR, subtype="PCM_24")
        ws, pick = whisper(wav), "episode"
    else:
        best = None
        for seed in SEEDS:
            f = KIT / seed / f"{lid}.wav"
            if not f.exists():
                continue
            x, sr = sf.read(f, dtype="float64", always_2d=True)
            m = x.mean(axis=1)
            if sr != SR:
                m = signal.resample_poly(m, SR, sr)
            m = trim(signal.sosfiltfilt(signal.butter(2, 60, "hp", fs=SR, output="sos"), m))
            tmp = PICKS / f"_{seed}_{lid}.wav"
            sf.write(tmp, m, SR, subtype="PCM_24")
            ws = whisper(tmp)
            err = edits(canon(text), canon(" ".join(w["w"] for w in ws)))
            tmp.unlink()
            if best is None or err < best[0]:
                best = (err, m, ws, seed)
        if best is None and os.environ.get("ESTIMATE") == "1":
            st = text.split()
            print(f"  ESTIMATED {lid}: no take yet")
            m = np.random.default_rng(1).normal(0, 1e-3, int((len(st) / 2.7 + 0.2) * SR))
            return m, [{"w": w, "s": 0.05 + i / 2.7, "e": 0.05 + (i + 0.9) / 2.7} for i, w in enumerate(st)], text
        if best is None:
            raise SystemExit(f"no take of {lid} in {KIT}: run voice/make_shorts_voice.ps1")
        err, m, ws, pick = best
        if err:
            print(f"  WORD CHECK {lid}: {err} difference(s) in the best take ({pick}); heard: {' '.join(w['w'] for w in ws)}")
        sf.write(wav, m, SR, subtype="PCM_24")
    wj.write_text(json.dumps({"text": text, "pick": pick, "words": ws}, ensure_ascii=False), encoding="utf-8")
    return m, ws, text


def part_of_line(m, heard, text, want):
    """Only some words of a line: "quote" or [a, b). Cuts in the pause before the first and after the last word."""
    st = text.split()
    a, b = (next(i for i, w in enumerate(st) if w.startswith('"')), len(st)) if want == "quote" else want
    if len(heard) != len(st):
        raise SystemExit(f"cannot cut {text!r}: heard {[w['w'] for w in heard]}")
    lo = 0.0 if a == 0 else (heard[a - 1]["e"] + heard[a]["s"]) / 2
    hi = len(m) / SR if b == len(st) else (heard[b - 1]["e"] + heard[b]["s"]) / 2
    # the quietest 10 ms within 0.15 s of each cut, so no word is clipped
    env = uniform_filter1d(np.abs(m), int(0.01 * SR))
    def quiet(x):
        i, r = int(x * SR), int(0.15 * SR)
        return max(0, i - r) + int(np.argmin(env[max(0, i - r): i + r]))
    i0, i1 = (0 if a == 0 else quiet(lo)), (len(m) if b == len(st) else quiet(hi))
    y = trim(m[i0:i1])
    off = i0 / SR + max(0.0, (np.argmax(uniform_filter1d(np.abs(m[i0:i1]), int(0.01 * SR)) > 0.012 * env[i0:i1].max() + 1e-4) / SR) - 0.03)
    return y, [{**w, "s": max(0.0, w["s"] - off), "e": w["e"] - off} for w in heard[a:b]], " ".join(st[a:b])


def caption_words(text: str, heard: list[dict], dur: float) -> list[dict]:
    """The script's own tokens on the heard word times, digits restored, quotes curled and marked."""
    st = text.split()
    if len(heard) == len(st):
        out = [{"w": t, "s": h["s"], "e": h["e"]} for t, h in zip(st, heard)]
    else:  # whisper split or merged a word: spread the script tokens over the spoken span by length
        a0 = heard[0]["s"] if heard else 0.03
        a1 = max(heard[-1]["e"] if heard else 0, dur - 0.12)
        L = [len(re.sub(r"[^A-Za-z0-9]", "", t)) + 1 for t in st]
        acc, out = a0, []
        for t, n in zip(st, L):
            d = (a1 - a0) * n / sum(L)
            out.append({"w": t, "s": acc, "e": acc + d * 0.94})
            acc += d
    for phrase, shown in DIGITS:
        p, k = norm(phrase), 0
        while k < len(out):
            n = next((n for n in range(1, len(p) + 1) if sum((norm(x["w"]) for x in out[k:k + n]), []) == p), 0)
            seg = out[k:k + n]
            if n:
                lead = re.match(r"^[\"\u201c]*", seg[0]["w"]).group()
                tail = re.search(r"[.,;:?!\"\u201d]*$", seg[-1]["w"]).group()
                new = shown.split()
                if seg[0]["w"][len(lead):][:1].isupper() and new[0][:1].isalpha():
                    new[0] = new[0].capitalize()
                step = (seg[-1]["e"] - seg[0]["s"]) / len(new)
                rep = [{"w": w, "s": seg[0]["s"] + i * step, "e": seg[0]["s"] + (i + 1) * step} for i, w in enumerate(new)]
                rep[0]["w"], rep[-1]["w"] = lead + rep[0]["w"], rep[-1]["w"] + tail
                out[k:k + n] = rep
                k += len(new)
            else:
                k += 1
    inq = False
    for w in out:
        t = w["w"]
        opens = t.startswith('"')
        inq = inq or opens
        w["q"] = inq
        if (t.count('"') == 1 and not opens) or t.count('"') == 2:
            inq = False
        w["w"] = ("\u201c" + t[1:].replace('"', "\u201d")) if opens else t.replace('"', "\u201d")
    return out


def group_captions(words: list[dict]) -> list[dict]:
    """1-3 word groups (4 only for very short words): break after punctuation, on a gap, at a beat, past ~16 characters."""
    groups, cur = [], []
    for w in words:
        if cur:
            prev = cur[-1]
            chars = sum(len(x["w"]) + 1 for x in cur) + len(w["w"])
            if re.search(r"[.,:;?!\u201d]$", prev["w"]) or w["s"] - prev["e"] > 0.3 or prev["beat"] != w["beat"] or len(cur) >= 4 or chars > 16:
                groups.append(cur)
                cur = []
        cur.append(w)
    if cur:
        groups.append(cur)
    out = []
    for gi, g in enumerate(groups):
        nxt = groups[gi + 1][0]["s"] if gi + 1 < len(groups) else g[-1]["e"] + 0.6
        out.append({"s": round(max(0, g[0]["s"] - 0.05), 3), "e": round(min(nxt, g[-1]["e"] + 0.45), 3), "radio": bool(g[0].get("radio")),
                    "words": [{"w": x["w"], "s": round(x["s"], 3), "e": round(x["e"], 3), **({"q": True} if x.get("q") else {})} for x in g]})
    return out


def limit(x, ceil_db):
    c = db(ceil_db)
    pk = np.max(np.abs(x), axis=1)
    g = np.minimum(1.0, c / np.maximum(pk, 1e-9)).astype(np.float32)
    w = int(0.006 * SR)
    g = uniform_filter1d(minimum_filter1d(g, 2 * w + 1), w)
    g = np.minimum(g, minimum_filter1d(g, 3))
    return x * g[:, None]


def build(sh: dict) -> None:
    tail = sh.get("tail", SPEC.get("tail", 2.6))
    beats, t = [], 0.0
    lines = []
    for bi, b in enumerate(sh["beats"]):
        pre, gap = b.get("pre", 0.0), b.get("gap", SPEC.get("gap", 0.22))
        if b.get("v"):
            m, heard, text = voice_line(b["v"])
            if b.get("words"):
                m, heard, text = part_of_line(m, heard, text, b["words"])
            if b.get("radio") == "quote":  # only the quoted words go through the radio
                qi = next(i for i, w in enumerate(text.split()) if w.startswith('"'))
                q0 = heard[min(qi, len(heard) - 1)]["s"] - 0.06 if len(heard) == len(text.split()) else 0.0
                m = radio_filter.treat(m, SR, max(0.0, q0), len(m) / SR)
            elif b.get("radio"):
                m = radio_filter.treat(m, SR)
            ld = len(m) / SR
            lines.append((bi, t + pre, m, heard, text, b.get("radio") is True))
        else:
            ld = b.get("hold", 1.0)
        beats.append({"s": t, "v": t + pre, "e": t + pre + ld, "end": t + pre + ld + gap})
        t = beats[-1]["end"]
    total = t + tail
    N = int(round(total * SR))

    def A(x) -> float:
        if isinstance(x, (int, float)):
            return float(x)
        m = re.fullmatch(r"b(\d+)([sve])([+-][\d.]+)?", x) or (x == "end" and None)
        if x == "end":
            return total
        if not m:
            raise SystemExit(f"bad anchor {x!r}")
        return beats[int(m[1])][m[2]] + float(m[3] or 0)

    # ---- voice ----
    ref = np.median([speech_db(m) for _, _, m, *_ in lines])
    voice = np.zeros(N, np.float64)
    mask = np.zeros(N, np.float32)
    words = []
    for bi, at, m, heard, text, radio in lines:
        m = m * db(ref - speech_db(m)) if not radio else m * db(ref - speech_db(m) - 1.0)
        i = int(round(at * SR))
        voice[i:i + len(m)] += m[: N - i]
        mask[max(0, i - int(0.1 * SR)): i + len(m) + int(0.15 * SR)] = 1
        for w in caption_words(text, heard, len(m) / SR):
            words.append({**w, "s": at + w["s"], "e": at + w["e"], "beat": bi, "radio": radio})
    voice *= db(VOICE_LUFS - METER.integrated_loudness(voice))
    mask = uniform_filter1d(mask, int(0.3 * SR))

    music = np.zeros((N, 2), np.float32)
    beds = np.zeros((N, 2), np.float32)
    fx = np.zeros((N, 2), np.float32)

    def put(bus, x, at):
        i = int(round(at * SR))
        if i < 0:
            x, i = x[-i:], 0
        x = x[: max(0, N - i)]
        bus[i:i + len(x)] += x

    for mu in sh.get("music", []):
        a, b = A(mu.get("from", 0)), A(mu.get("to", "end"))
        x = load(MUS / mu["file"], mu.get("offset", 0.0), b - a)
        put(music, fades(x * db(min(mu.get("lufs", -22) - lufs(x), 10.0)), mu.get("fi", 0.4), mu.get("fo", 1.5)), a)
    music *= db(-sh.get("duck", 7) * mask)[:, None]

    for bd in sh.get("beds", []):
        a, b = A(bd.get("from", 0)), A(bd.get("to", "end"))
        x = load((VID if bd.get("lib") == "vidiq" else GEN) / bd["src"])
        x = loop(x, int((b - a) * SR))
        put(beds, fades(x * db(bd.get("lufs", -24) - lufs(x[: 20 * SR])), bd.get("fi", 0.3), bd.get("fo", 0.4)), a)
    beds *= db(-5 * mask)[:, None]

    for f in [f for b in sh["beats"] for f in b.get("fx", [])] + sh.get("fx", []):
        x = load((VID if f.get("lib") == "vidiq" else GEN) / f["src"])
        if f.get("rate", 1.0) != 1.0:
            x = signal.resample_poly(x, 100, int(round(100 * f["rate"])), axis=0).astype(np.float32)
        if f.get("dur"):
            x = x[: int(f["dur"] * SR)]
        g = db(f["peak"]) / (np.max(np.abs(x)) + 1e-9) if "peak" in f else db(f.get("lufs", -20) - lufs(x))
        put(fx, fades(x * g, f.get("fi", 0.0), f.get("fo", 0.05)), A(f["at"]))

    for g in sh.get("gates", []):  # digital zero in everything but the voice
        a, b = int(A(g["from"]) * SR), int(A(g["to"]) * SR)
        keep = g.get("keep_fx", False)
        for bus in (music, beds) + (() if keep else (fx,)):
            k = min(int(0.03 * SR), a)
            bus[a - k:a] *= np.linspace(1, 0, k, dtype=np.float32)[:, None]
            bus[a:b] = 0
            k2 = min(int(g.get("back", 0.4) * SR), N - b)
            bus[b:b + k2] *= np.linspace(0, 1, k2, dtype=np.float32)[:, None]

    mix = music + beds + fx + voice[:, None].astype(np.float32)
    k = int(tail * 0.75 * SR)
    if k and not sh.get("hit"):
        mix[-k:] *= (np.linspace(1, 0, k, dtype=np.float32) ** 1.3)[:, None]
    for _ in range(3):
        mix *= db(MASTER_LUFS - METER.integrated_loudness(mix.astype(np.float64)))
        mix = limit(mix, sh.get("ceiling", CEILING_DB))
    L = METER.integrated_loudness(mix.astype(np.float64))
    tp = 20 * np.log10(np.max(np.abs(signal.resample_poly(mix.astype(np.float64), 4, 1, axis=0))))
    rest = lufs(music + beds + fx)
    OUT.mkdir(parents=True, exist_ok=True)
    sf.write(OUT / f"{sh['slug']}.wav", mix, SR, subtype="PCM_24")

    # ---- picture ----
    pics, overs, recon = [], [], []
    for bi, (b, bt) in enumerate(zip(sh["beats"], beats)):
        last = bi == len(beats) - 1
        span = bt["end"] - bt["s"] + (tail if last else 0)
        ps = b.get("pics") or []
        if not ps:
            pics[-1]["dur"] = round(pics[-1]["dur"] + span, 4)
        fixed = sum(p.get("dur", 0) for p in ps)
        free = [p for p in ps if "dur" not in p]
        pt = bt["s"]
        for p in ps:
            d = p["dur"] if "dur" in p else max(0.4, (span - fixed) / len(free))
            if p is ps[-1]:
                d = bt["s"] + span - pt
            pics.append({**p, "t0": round(pt, 4), "dur": round(d, 4)})
            pt += d
        for o in b.get("over", []):
            a = bt["v"] + o.get("at", 0.0)
            says = o.pop("says", None) if (o := dict(o)) else None
            if says:
                line = [w for w in words if w["beat"] == bi]
                want = sum((norm(w["w"]) for w in line), []) if says == "*" else norm(says)
                n = next(((i, j) for i in range(len(line)) for j in range(i + 1, len(line) + 1)
                          if sum((norm(w["w"]) for w in line[i:j]), []) == want), None)
                if n is None:
                    raise SystemExit(f"{sh['id']} beat {bi}: overlay says {says!r}, not in the line")
                gone = line[n[0]:n[1]]
                end = a + o.get("dur", (bt["end"] - a) + (tail if last else 0))
                a = min(a, gone[0]["s"] - 0.05)
                a = max(a, 0.0)
                o["dur"] = max(end, gone[-1]["e"] + 0.15) - a
                words = [w for w in words if not any(w is g for g in gone)]
            overs.append({**o, "t0": round(a, 3), "dur": round(o.get("dur", (bt["end"] - a) + (tail if last else 0)), 3)})
    for p in pics:
        if p.get("recon", "clip" in p or "plate" in p or p.get("ai")):
            if recon and abs(recon[-1][1] - p["t0"]) < 0.01:
                recon[-1][1] = round(p["t0"] + p["dur"], 3)
            else:
                recon.append([p["t0"], round(p["t0"] + p["dur"], 3)])

    tl = {
        "id": sh["id"], "slug": sh["slug"], "fps": FPS, "duration": round(total, 3),
        "context": sh.get("context", ""), "pinned": {"text": sh.get("pinned", ""), "endText": sh.get("endText", "Full story: tap the video link \u2193"), "endAt": round(total - tail + 0.2, 3)},
        "poll": sh.get("poll"), "pics": pics, "overs": overs, "captions": group_captions(sorted(words, key=lambda w: w["s"])),
        "recon": recon, "audio": f"episodes/05/shorts_audio/{sh['slug']}.wav", "loop": not sh.get("hit", False), "hit": bool(sh.get("hit")),
    }
    (HERE / "timelines").mkdir(exist_ok=True)
    (HERE / "timelines" / f"{sh['slug']}.json").write_text(json.dumps(tl, ensure_ascii=False, indent=1), encoding="utf-8")
    nw = sum(len(norm(x[4])) for x in lines)
    gaps = [round(beats[i]["v"] - beats[i - 1]["e"], 2) for i in range(1, len(beats))]
    print(f"{sh['id']}: {total:.1f} s ({total - tail:.1f} + {tail} tail), {len(beats)} beats, {nw} words, {len(pics)} pictures "
          f"(longest {max(p['dur'] for p in pics):.1f} s), longest gap {max(gaps):.2f} s; {L:.1f} LUFS, true peak {tp:.1f} dBTP, "
          f"voice {VOICE_LUFS:.0f} vs rest {rest:.1f} LUFS before the master")


if __name__ == "__main__":
    only = set(sys.argv[1:])
    for sh in SPEC["shorts"]:
        if not only or sh["slug"] in only or sh["id"] in only:
            build(sh)
