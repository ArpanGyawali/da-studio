"""Ep04 Shorts: shorts_spec.json -> timelines/<slug>.json (picture, captions) + the Short's audio.

Picture: the Remotion composition ShortsEp04 replays the episode EDL (edit/edl.json) for each part's programme window,
re-framed to 1080x1920. Audio (sound/bulk/mix/shorts/<slug>.wav, 48 kHz stereo):
  episode part -> the final English mix (ep04_mix_v6.wav) for [from, to]
  NEW-line part -> the M&E bed (stems/ep04_ME_v6.flac, which cancels exactly against the mix) + the new line,
                   loudness-matched to the episode narration
  tail          -> the M&E bed only, fading out (no stray narration)
Parts are joined with 80 ms equal-power crossfades centred on the picture cut.
Captions: episode words from edit/words_en_v3.json (script spelling restored); new lines from faster-whisper word times
(CPU) on the picked take, text from lines_shorts.txt.

python build_shorts.py            # all Shorts; a missing new-line take becomes an estimated-length silence (draft)
"""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
EP = HERE.parent
SPEC = json.loads((HERE / "shorts_spec.json").read_text(encoding="utf-8"))
EDL = json.loads((EP / "edit/edl.json").read_text(encoding="utf-8"))
WORDS = json.loads((EP / "edit/words_en_v3.json").read_text(encoding="utf-8"))
TL = {r["id"]: r for r in csv.DictReader(open(EP / "voice/timeline_en_v3.csv", encoding="utf-8"))}
MIX = EP / "sound/bulk/mix/ep04_mix_v6.wav"
ME = EP / "sound/bulk/stems/ep04_ME_v6.flac"
OUT_AUDIO = EP / "sound/bulk/mix/shorts"          # = remotion/public/episodes/04/sound/shorts (junction)
TAKES = HERE / "voice/picks"                       # <id>.wav, the chosen take of each NEW line
FPS, SR, XF = 30, 48000, 0.08

NEW = {}
for ln in (HERE / "voice/lines_shorts.txt").read_text(encoding="utf-8").splitlines():
    if ln and not ln.startswith("#") and "|" in ln:
        i, t = ln.split("|", 1)
        NEW[i] = t.replace("nineteen seventy-one", "1971")

# TTS respellings -> script spelling, for captions
RESPELL = {"julianne": "Juliane", "kepka": "Koepcke", "mareea": "Maria", "vilhelm": "Wilhelm", "pookalpa": "Pucallpa",
           "pangwahna": "Panguana", "shebohnya": "Shebonya", "lahnsa": "LANSA", "koosko": "Cusco", "wahtseen": "hoatzin",
           "wahtseens": "hoatzins"}
NUMS = {"ninety-two": "92", "ninety-one": "91"}


def fix_word(w: str) -> str:
    core = re.sub(r"[^A-Za-z\-]", "", w).lower()
    if core in RESPELL:
        rep = RESPELL[core]
        if core.startswith("wahtseen") and w[:1].isupper():
            rep = rep.capitalize()
        return re.sub(r"[A-Za-z\-]+", rep, w, count=1)
    return w


SCRIPT = {}
for ln in (EP / "voice/lines_en.txt").read_text(encoding="utf-8").splitlines():
    if "|" in ln and not ln.startswith("#"):
        i, t = ln.split("|", 1)
        SCRIPT[i] = t


def _n(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


def script_tokens(lid: str, ws: list[dict]) -> list[dict]:
    """Whisper words of a line with the script's own tokens (quotes, punctuation) where they align 1:1."""
    import difflib
    st = SCRIPT.get(lid, "").split()
    if not st:
        return ws
    # whisper splits "ninety-two" into "ninety" "-two": glue those back first
    glued: list[dict] = []
    for w in ws:
        if glued and w["w"].startswith("-"):
            glued[-1] = {**glued[-1], "w": glued[-1]["w"] + w["w"], "e": w["e"]}
        else:
            glued.append(dict(w))
    ws = glued
    sm = difflib.SequenceMatcher(None, [_n(w["w"]) for w in ws], [_n(t) for t in st], autojunk=False)
    ops = sm.get_opcodes()
    if len(ws) != len(st) or any(tag != "equal" and (i2 - i1) != (j2 - j1) for tag, i1, i2, j1, j2 in ops):
        # whisper dropped or merged words (e.g. b09 "There is a boat."): spread the script tokens over the line by length
        r = TL[lid]
        a0 = ws[0]["s"] if ws else 0.0
        a1 = ws[-1]["e"] if ws else float(r["end"]) - float(r["start"])
        a1 = max(a1, float(r["end"]) - float(r["start"]) - 0.05)
        L = [len(re.sub(r"[^A-Za-z0-9]", "", t)) + 1 for t in st]
        acc, out = a0, []
        for t, n in zip(st, L):
            d = (a1 - a0) * n / sum(L)
            out.append({"w": t, "s": acc, "e": acc + d * 0.92})
            acc += d
    else:
        out = [dict(w) for w in ws]
        for tag, i1, i2, j1, j2 in ops:
            for k in range(i2 - i1):
                out[i1 + k]["w"] = st[j1 + k]
    # quotes -> curly, and mark the words inside a quote
    inq = False
    for w in out:
        t = w["w"]
        opens = t.startswith('"')
        if opens:
            inq = True
        w["q"] = inq
        if t.count('"') == 1 and not opens or (t.count('"') == 2):
            inq = False
        w["w"] = ("“" + t[1:].replace('"', "”")) if opens else t.replace('"', "”")
    return out


def episode_words(a: float, b: float) -> list[dict]:
    """Episode words whose middle falls in programme [a, b], absolute programme times."""
    out = []
    for lid, r in TL.items():
        s0 = float(r["start"])
        if float(r["end"]) < a or s0 > b:
            continue
        for w in script_tokens(lid, WORDS.get(lid, {}).get("words", [])):
            ws, we = s0 + w["s"], s0 + w["e"]
            if a <= (ws + we) / 2 <= b:
                out.append({"w": fix_word(w["w"]), "s": ws, "e": we, "line": lid, "q": w.get("q", False)})
    out.sort(key=lambda x: x["s"])
    # "nineteen seventy -one." / "nineteen seventy-two" -> "1971." / "1972"
    TENS = {"sixty": "6", "seventy": "7"}
    UNITS = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9"}
    merged: list[dict] = []
    i = 0
    while i < len(out):
        w = out[i]
        if w["w"].lower().strip(",.") == "nineteen" and i + 1 < len(out):
            toks = [out[i + 1]["w"]] + ([out[i + 2]["w"]] if i + 2 < len(out) and out[i + 2]["w"].startswith("-") else [])
            joined = "".join(toks)
            punct = re.sub(r"[A-Za-z\-]", "", joined)
            core = re.sub(r"[^a-z\-]", "", joined.lower())
            ten, _, unit = core.partition("-")
            if ten in TENS:
                merged.append({**w, "w": "19" + TENS[ten] + UNITS.get(unit, "0") + punct, "e": out[i + len(toks)]["e"]})
                i += 1 + len(toks)
                continue
        lw = re.sub(r"[^a-z\-]", "", w["w"].lower())
        if lw in NUMS:
            w = {**w, "w": re.sub(r"[A-Za-z\-]+", NUMS[lw], w["w"], count=1)}
        merged.append(w)
        i += 1
    return merged


_WHISPER = None


def new_line_words(lid: str, wav: Path | None, dur: float) -> list[dict]:
    """Word times of a NEW line (relative to its start). Text = lines_shorts.txt; times = Whisper, else by length."""
    text = NEW[lid].split()
    cache = TAKES / f"{lid}.words.json"   # word times of the picked take (Whisper, cached; no Whisper needed later)
    if cache.exists():
        cw = json.loads(cache.read_text(encoding="utf-8"))
        if [w["w"] for w in cw] == text:
            return cw
    times = None
    if wav and wav.exists():
        global _WHISPER
        try:
            if _WHISPER is None:
                from faster_whisper import WhisperModel
                _WHISPER = WhisperModel("medium.en", device="cpu", compute_type="int8")
            segs, _ = _WHISPER.transcribe(str(wav), language="en", word_timestamps=True, beam_size=5)
            ww = [w for s in segs for w in s.words]
            if ww:
                times = [(w.start, w.end) for w in ww]
        except Exception as ex:  # noqa: BLE001
            print("  whisper failed:", ex)
    if times and len(times) != len(text):
        # map by proportion: whisper may split/merge numbers differently
        t0, t1 = times[0][0], times[-1][1]
        times = None
        span = (t0, t1)
    else:
        span = (0.05, dur - 0.05)
    if not times:
        L = [max(2, len(w)) for w in text]
        tot = sum(L)
        acc, times = span[0], []
        for n in L:
            d = (span[1] - span[0]) * n / tot
            times.append((acc, acc + d))
            acc += d
    return [{"w": w, "s": float(a), "e": float(b)} for w, (a, b) in zip(text, times)]


def group_captions(words: list[dict]) -> list[dict]:
    """2-4 word groups; break after punctuation, on a gap > 0.35 s, at a part boundary, or past ~20 characters."""
    groups, cur = [], []
    for i, w in enumerate(words):
        if cur:
            prev = cur[-1]
            chars = sum(len(x["w"]) + 1 for x in cur) + len(w["w"])
            brk = (re.search(r"[.,:;?!…\"]$", prev["w"]) and len(cur) >= 1) or w["s"] - prev["e"] > 0.35 or \
                prev.get("part") != w.get("part") or len(cur) >= 4 or chars > 20
            if brk:
                groups.append(cur)
                cur = []
        cur.append(w)
    if cur:
        groups.append(cur)
    out = []
    for gi, g in enumerate(groups):
        nxt = groups[gi + 1][0]["s"] if gi + 1 < len(groups) else g[-1]["e"] + 0.6
        e = min(nxt, g[-1]["e"] + 0.5)
        out.append({"s": round(g[0]["s"] - 0.04, 3), "e": round(e, 3),
                    "words": [{"w": x["w"], "s": round(x["s"], 3), "e": round(x["e"], 3), **({"q": True} if x.get("q") else {})} for x in g]})
    return out


def read(f: Path, a: float, b: float) -> np.ndarray:
    a = max(0.0, a)
    x, sr = sf.read(f, start=int(round(a * SR)), stop=int(round(b * SR)), always_2d=True, dtype="float32")
    assert sr == SR
    n = int(round((b - a) * SR))
    if len(x) < n:
        x = np.vstack([x, np.zeros((n - len(x), x.shape[1]), np.float32)])
    return x[:n]


def rms_db(x: np.ndarray) -> float:
    return 20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-9)


def speech_db(x: np.ndarray) -> float:
    """Loudness of speech: RMS over the loudest 60 % of 50 ms frames."""
    m = x.mean(axis=1) if x.ndim > 1 else x
    hop = int(0.05 * SR)
    fr = np.array([np.sqrt(np.mean(m[i:i + hop] ** 2)) for i in range(0, len(m) - hop, hop)])
    fr = np.sort(fr)[int(len(fr) * 0.4):]
    return 20 * np.log10(np.sqrt(np.mean(fr ** 2)) + 1e-9)


# Reference narration loudness: voice stem (mix - M&E) over a long stretch
_v = read(MIX, 426.0, 500.0) - read(ME, 426.0, 500.0)
NARR_DB = speech_db(_v)


SFX = EP / "sound/bulk/sfx_gen"


def heartbeat(beats: int, bpm: float) -> np.ndarray:
    """Synthetic heartbeat (lub-dub). Body 60-140 Hz plus a 2nd/3rd harmonic and a soft click, so it reads on a phone."""
    per = 60.0 / bpm
    n = int((beats * per + 0.6) * SR)
    y = np.zeros(n, np.float32)

    def thump(at: float, f0: float, amp: float, length: float = 0.16):
        tt = np.arange(int(length * SR)) / SR
        f = f0 * (1 + 0.9 * np.exp(-tt / 0.02))           # pitch drops fast, like a chest thump
        ph = 2 * np.pi * np.cumsum(f) / SR
        env = (1 - np.exp(-tt / 0.004)) * np.exp(-tt / 0.045)
        s = (np.sin(ph) + 0.45 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)) * env
        rng = np.random.default_rng(int(at * 1000))
        click = rng.standard_normal(len(tt)) * np.exp(-tt / 0.006) * 0.08
        i = int(at * SR)
        y[i:i + len(s)] += (amp * (s + click))[: n - i].astype(np.float32)

    for b in range(beats):
        thump(b * per, 70.0, 1.0)
        thump(b * per + 0.27, 60.0, 0.7)
    return np.repeat(y[:, None], 2, axis=1)


def mix_fx(out: np.ndarray, fx: dict) -> None:
    """Lay one effect onto the Short's audio. fx: {src: 'heartbeat' | <sfx_gen file>, at (s, Short time), db (speech
    level relative to the narration), offset, dur, fi, fo (fades, s), rise (dB the level climbs over the clip),
    lowpass (Hz), beats, bpm}."""
    if fx["src"] == "heartbeat":
        x = heartbeat(fx.get("beats", 4), fx.get("bpm", 70))
    else:
        x, sr = sf.read(SFX / fx["src"], always_2d=True, dtype="float32")
        if sr != SR:
            import librosa
            x = librosa.resample(x.T, orig_sr=sr, target_sr=SR).T.astype(np.float32)
        if x.shape[1] == 1:
            x = np.repeat(x, 2, axis=1)
        x = x[int(fx.get("offset", 0) * SR):]
    if "dur" in fx:
        x = x[: int(fx["dur"] * SR)]
    if fx.get("lowpass"):
        from scipy.signal import butter, sosfilt
        x = sosfilt(butter(4, fx["lowpass"], "low", fs=SR, output="sos"), x, axis=0).astype(np.float32)
    x = x * 10 ** ((NARR_DB + fx.get("db", -12) - speech_db(x)) / 20)
    n = len(x)
    env = np.ones(n, np.float32)
    if fx.get("rise"):
        env *= 10 ** (np.linspace(-fx["rise"], 0, n) / 20)
    fi, fo = int(fx.get("fi", 0.02) * SR), int(fx.get("fo", 0.05) * SR)
    if fi:
        env[:fi] *= np.linspace(0, 1, fi)
    if fo:
        env[-fo:] *= np.linspace(1, 0, fo)
    x = x * env[:, None]
    i = int(round(fx["at"] * SR))
    m = min(n, len(out) - i)
    if m > 0:
        out[i:i + m] += x[:m]


def recon_intervals(a: float, b: float) -> list[tuple[float, float]]:
    out = []
    extra = set(SPEC.get("reconExtra", []))  # AI shots the EDL forgot to flag (they still get the chip in a Short)
    for s in EDL["shots"]:
        if (s.get("recon") or s["id"] in extra) and s["end"] > a and s["start"] < b:
            out.append((max(a, s["start"]), min(b, s["end"])))
    return out


def build(sh: dict) -> dict:
    segs, words, recon, pieces, info, fxs = [], [], [], [], [], []
    t = 0.0
    tail = SPEC.get("tail", 3.0)
    parts = sh["parts"]
    for pi, p in enumerate(parts):
        if "line" in p:
            lid = p["line"]
            wav = TAKES / f"{lid}.wav"
            if wav.exists():
                v, sr = sf.read(wav, always_2d=True, dtype="float32")
                if sr != SR:
                    import librosa
                    v = librosa.resample(v.T, orig_sr=sr, target_sr=SR).T.astype(np.float32)
                if v.shape[1] == 1:
                    v = np.repeat(v, 2, axis=1)
                v *= 10 ** ((NARR_DB - speech_db(v)) / 20)
                ldur = len(v) / SR
                draft = False
            else:
                ldur = len(NEW[lid].split()) / 2.7
                v = np.zeros((int(ldur * SR), 2), np.float32)
                draft = True
            dur = p["pre"] + ldur + p["post"]
            a, b = p["from"], p["from"] + dur
            bed = read(ME, a - XF / 2, b + XF / 2)
            o = int(round((p["pre"] + XF / 2) * SR))
            bed[o:o + len(v)] += v[: len(bed) - o]
            pieces.append(bed)
            for w in new_line_words(lid, wav if not draft else None, ldur):
                words.append({**w, "s": t + p["pre"] + w["s"], "e": t + p["pre"] + w["e"], "part": pi})
            info.append(f"{lid}{' (DRAFT: no take yet)' if draft else ''} {ldur:.2f}s")
        else:
            a, b = p["from"], p["to"]
            dur = b - a
            pieces.append(read(MIX, a - XF / 2, b + XF / 2))
            for w in episode_words(a, b):
                words.append({**w, "s": w["s"] - a + t, "e": w["e"] - a + t, "part": pi})
        # picture: one window from `picFrom` (default: the sound's own time), or a list `pics` of
        # {from, dur} windows played in turn (the last one fills the rest of the part)
        pics = p.get("pics") or [{"from": p.get("picFrom", a)}]
        pt = 0.0
        for k, pc in enumerate(pics):
            last_pic = k == len(pics) - 1
            pd = dur - pt if last_pic else min(pc["dur"], dur - pt)
            if pd <= 0:
                break
            pa = pc["from"]
            for ra, rb in recon_intervals(pa, pa + pd + (tail if pi == len(parts) - 1 and last_pic else 0)):
                recon.append((round(ra - pa + t + pt, 3), round(rb - pa + t + pt, 3)))
            segs.append({"t0": round(t + pt, 4), "dur": round(pd, 4), "from": round(pa, 4)})
            pt += pd
        for fx in p.get("fx", []):
            fxs.append({**fx, "at": t + fx["at"]})
        a_end = a + dur
        t += dur
    # tail: picture keeps running from the last part; audio = M&E bed after the last part's sound, fading out
    last = segs[-1]
    last["dur"] = round(last["dur"] + tail, 4)
    tb = read(ME, a_end + XF / 2, a_end + tail + XF / 2)
    tb *= np.linspace(1.0, 0.0, len(tb))[:, None] ** 1.5
    pieces.append(tb)
    total = t + tail

    # join with equal-power crossfades (each piece carries XF/2 handles at both ends except the tail)
    xn = int(round(XF * SR))
    fade_in = np.sin(np.linspace(0, np.pi / 2, xn))[:, None].astype(np.float32)
    fade_out = np.cos(np.linspace(0, np.pi / 2, xn))[:, None].astype(np.float32)
    out = pieces[0][xn // 2:].copy()
    for pc in pieces[1:-1]:
        out[-xn:] = out[-xn:] * fade_out + pc[:xn] * fade_in
        out = np.vstack([out, pc[xn:]])
    tl_ = pieces[-1]
    out[-xn:] = out[-xn:] * fade_out + tl_[:xn] * fade_in if len(tl_) >= xn else out[-xn:]
    out = np.vstack([out, tl_[xn:]])
    out = out[: int(round(total * SR))]
    for fx in fxs:
        mix_fx(out, fx)
    out[: int(0.02 * SR)] *= np.linspace(0, 1, int(0.02 * SR))[:, None]
    peak = float(np.max(np.abs(out)))
    if peak > 0.97:
        out *= 0.97 / peak
    OUT_AUDIO.mkdir(parents=True, exist_ok=True)
    sf.write(OUT_AUDIO / f"{sh['slug']}.wav", out, SR, subtype="PCM_24")

    caps = group_captions(words)
    pin_end = round(total - tail + 0.15, 3)
    tl = {
        "id": sh["id"], "slug": sh["slug"], "fps": FPS, "duration": round(total, 3),
        "context": sh["context"], "pinned": {"text": sh["pinned"], "endText": "Full story: tap the video link ↓", "endAt": pin_end},
        "poll": sh.get("poll"), "segments": segs, "frames": sh.get("frames", {}), "keepOverlays": sh.get("keepOverlays", []),
        "captions": caps, "recon": recon, "audio": f"episodes/04/sound/shorts/{sh['slug']}.wav", "loop": True,
    }
    (HERE / "timelines").mkdir(exist_ok=True)
    (HERE / "timelines" / f"{sh['slug']}.json").write_text(json.dumps(tl, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{sh['id']}: {total:.1f} s, {len(segs)} parts, {len(caps)} caption groups, peak {20*np.log10(peak+1e-9):.1f} dBFS; " + "; ".join(info))
    return tl


if __name__ == "__main__":
    only = set(sys.argv[1:])
    print(f"narration reference {NARR_DB:.1f} dB")
    for sh in SPEC["shorts"]:
        if not only or sh["slug"] in only or sh["id"] in only:
            build(sh)
