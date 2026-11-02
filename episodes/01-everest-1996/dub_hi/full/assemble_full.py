"""Pick takes and assemble every line of the Hindi dub (voice B), then the full dialogue timeline.

Per take QC (from DATA/asr/cache.json): Whisper (hi) char error vs the phrase, junk tail (audio running
> 0.7 s past Whisper's last word), extra words (transcript much longer than the text), a long inner
silence (> 0.9 s), length far from the model. Failing takes are rejected (if every take of a phrase
fails, the least bad one is used and the line is flagged).

Per line: every combination of the surviving takes is tried; pauses start at their nominal value (English
pause map), are squeezed toward their minimum if needed, and only then a uniform stretch (ffmpeg atempo,
pitch kept) is applied, capped by the tightest tag in the line (<= 1.08). The line starts on the English
start; if it still does not fit it may start up to 0.25 s early when the previous Hindi line has ended.
Cost = Σ char error + 2·(stretch-1) + 0.3·(pause squeeze) ; lines that cannot fit are reported OVER.

Outputs: DATA/lines/LNNN.wav (24 kHz), plan_full.json (here), DATA/dub_hi_dialog_24k.wav (full length).
python assemble_full.py [--report-only]
"""
import itertools, json, math, re, subprocess, sys, tempfile, unicodedata
from pathlib import Path
import numpy as np, soundfile as sf
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
from common import (DATA, MASTER_S, STRETCH_MAX, STRETCH_MIN, b_dur, gap_plan, key, lines_hi, phrases, syllables, tts_text, windows)
sys.path.insert(0, str(H.parent / "pilot"))
from alib import trim, fade, level, room_tone
FF = "/data/gpfs/projects/punim0406/anaconda3/envs/node22/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2"
SR = 24000
DIG = {"1996": "उन्नीस सौ छियानवे", "96": "छियानवे", "95": "पंचानवे", "90": "नब्बे", "65,000": "पैंसठ हज़ार", "330": "तीन सौ तीस"}

def norm(s):
    s = unicodedata.normalize("NFC", s)
    s = re.sub(r"[A-Za-z]+", " ", s)            # Latin (the channel name, Whisper's English spellings) ignored
    for k, v in DIG.items():
        s = s.replace(k, f" {v} ")
    s = s.replace("़", "").replace("ँ", "ं")
    return re.sub(r"[^\w]", "", re.sub(r"\d", "", s))

def ed(a, b):
    d = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        p, d[0] = d[0], i
        for j in range(1, len(b) + 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (a[i - 1] != b[j - 1]))
    return d[len(b)]

NUMWORDS = set("""एक दो तीन चार पाँच छह सात आठ नौ दस ग्यारह बारह तेरह चौदह पंद्रह सोलह सत्रह अठारह उन्नीस बीस इक्कीस तेईस अट्ठाईस
पैंतीस छत्तीस उनतालीस छियालीस पैंसठ सत्तर नब्बे पंचानवे छियानवे तैंतालीस तैंतीस सौ हज़ार साढ़े सवा ढाई""".split())
def _nonum(s):
    return " ".join(w for w in s.split() if w.strip(",।?!:;'") not in NUMWORDS)

_TL = None
def trim_len(f):
    """real trimmed length (alib.trim at 24 kHz, as used in the assembly), cached"""
    global _TL
    p = DATA / "asr/trimlen.json"
    if _TL is None:
        _TL = json.load(open(p)) if p.exists() else {}
    if f not in _TL:
        x, sr = sf.read(DATA / "takes" / f, dtype="float32")
        _TL[f] = round(len(trim(x, sr)) / sr, 4)
    return _TL[f]

def save_trim_cache():
    if _TL is not None:
        json.dump(_TL, open(DATA / "asr/trimlen.json", "w"))

def take_qc(f, text, a):
    variants = [(text, a["hyp"]), (text.replace("डिसिज़न ऑल्टिट्यूड", ""), a["hyp"]),
                (_nonum(text), re.sub(r"\d[\d,.:]*", " ", a["hyp"]))]      # numbers: Whisper writes digits
    ref, hyp, cer = None, None, float("inf")
    for r, h in variants:
        r, h = norm(r), norm(h)
        c = ed(r, h) / max(1, len(r))
        if c < cer:
            ref, hyp, cer = r, h, c
    exp = b_dur(text)
    flags = []
    if a["n_words"] == 0: flags.append("no speech")
    if a["t1"] - a["last_word_end"] > 0.7: flags.append("junk tail")
    if len(hyp) > 1.35 * len(ref) + 3: flags.append("extra words")
    if a["max_sil"] > 0.9: flags.append("long inner silence")
    if not 0.55 < a["span"] / exp < 1.6: flags.append("length %.2fx model" % (a["span"] / exp))
    if cer > 0.45: flags.append("cer %.2f" % cer)
    tl = trim_len(f)
    if tl - a["span"] > 0.45: flags.append("quiet tail %.2f s" % (tl - a["span"]))
    return dict(file=f, cer=round(cer, 3), span=a["span"], tlen=tl, flags=flags, hyp=a["hyp"])

def atempo(x, f):
    if abs(f - 1) < 0.004:
        return x
    with tempfile.TemporaryDirectory() as d:
        p, q = Path(d) / "a.wav", Path(d) / "b.wav"
        sf.write(p, x, SR, subtype="FLOAT")
        subprocess.run([FF, "-v", "error", "-y", "-i", p, "-af", f"atempo={f:.4f}", "-c:a", "pcm_f32le", q], check=True)
        return sf.read(q, dtype="float32")[0]

def main():
    from common import FINAL
    report_only = "--report-only" in sys.argv
    if not FINAL and not report_only:
        sys.exit("narration v6 is not READY: only --report-only is allowed (never assemble against v5)")
    cache = json.load(open(DATA / "asr/cache.json"))
    idx = {}
    for p in (DATA / "takes").glob("index_*.json"):
        idx.update(json.load(open(p)))
    HI = lines_hi(); W = windows()
    plan, prev_end = {}, 0.0
    from common import EP, MIXV
    total_s = sf.info(EP / f"sound/mix/ep01_mix_{MIXV}.wav").duration if not report_only else MASTER_S
    tl = None if report_only else room_tone(int(round(total_s * SR)), SR, -60.0, seed=11)
    trimmed = {}
    for w, (text, note) in zip(W, HI):
        n = w["n"]; ph = phrases(n, text, note); nom, mn = gap_plan(n, ph)
        cands, notes = [], []
        for p, tag, _ in ph:
            t = tts_text(p); k = key(t)
            takes = [take_qc(f, t, cache[f]) for f in sorted(idx) if idx[f]["key"] == k and f in cache]
            good = [x for x in takes if not x["flags"]]
            if not good:
                good = sorted(takes, key=lambda x: (len(x["flags"]), x["cer"]))[:1]
                notes.append(f"'{p}': no clean take ({'; '.join(good[0]['flags']) if good else 'no takes'})")
            cands.append(sorted(good, key=lambda x: x["cer"])[:5])
        if any(not c for c in cands):
            plan[n] = dict(n=n, status="NO TAKES", text=text); print(n, "NO TAKES"); continue
        cap = min(STRETCH_MAX[tag] for _, tag, _ in ph)
        early = max(0.0, min(0.25, w["start"] - prev_end - 0.15))
        if ph[0][1] in ("HOOK", "Q"):      # beats (black-screen lines, names, the question) land exactly on their cue
            early = 0.0
        best = None
        for combo in itertools.product(*cands):
            spans = [c["tlen"] for c in combo]                  # real trimmed lengths
            S = sum(spans)
            for avail, shift in ((w["win"] - 0.04, 0.0), (w["win"] + early - 0.04, early)):   # 40 ms margin: atempo rounding
                if S + sum(nom) <= avail:
                    f, gs = 1.0, 1.0
                elif S + sum(mn) <= avail:
                    f, gs = 1.0, (avail - S - sum(mn)) / max(1e-6, sum(nom) - sum(mn))
                else:
                    f, gs = S / max(1e-6, avail - sum(mn)), 0.0
                ok = f <= cap + 1e-9
                cost = sum(c["cer"] for c in combo) + 2 * (f - 1) + 0.3 * (1 - gs) + 0.5 * shift + (0 if ok else 10 + 10 * (f - cap))
                if best is None or cost < best[0]:
                    best = (cost, combo, f, gs, shift, ok)
                if ok:
                    break
        cost, combo, f, gs, shift, ok = best
        gaps = [m + (o - m) * gs for o, m in zip(nom, mn)]
        start = w["start"] - shift
        rows, parts, pos = [], [], 0.0
        for i, ((p, tag, _), c, g) in enumerate(zip(ph, combo, gaps)):
            fi = min(f, STRETCH_MAX[tag]) if f > 1 else 1.0
            if not report_only:
                if c["file"] not in trimmed:
                    x, sr = sf.read(DATA / "takes" / c["file"], dtype="float32"); assert sr == SR
                    trimmed[c["file"]] = trim(x, SR)
                y = atempo(trimmed[c["file"]], fi); y, gain = level(y, SR); y = fade(y, SR)
                parts += [y, np.zeros(int(round(g * SR)), np.float32)]
                dur = len(y) / SR
            else:
                dur = c["tlen"] / fi
            rows.append(dict(i=i, text=p, tag=tag, take=c["file"], seed=idx[c["file"]]["seed"], cer=c["cer"], hyp=c["hyp"],
                             stretch=round(fi, 3), start=round(start + pos, 3), dur=round(dur, 3), gap_after=round(g, 3)))
            pos += dur + g
        total = pos
        if not report_only:
            line = np.concatenate(parts).astype(np.float32)
            sf.write(DATA / "lines" / f"L{n:03d}.wav", line, SR, subtype="PCM_16")
            a = int(round(start * SR)); tl[a:a + len(line)] += line[: len(tl) - a]
        end = start + total
        status = "ok" if end <= w["win_end"] + 0.005 else "OVER"     # judged on the real end time
        f = max(r["stretch"] for r in rows)                          # the stretch actually applied
        plan[n] = dict(n=n, section=w["section"], text=text, english=w["english"], eng_start=w["start"], eng_end=w["eng_end"],
                       win_end=w["win_end"], why=w["why"], start=round(start, 3), end=round(end, 3), start_offset=round(start - w["start"], 3),
                       stretch=round(f, 3), gap_scale=round(gs, 2), slack=round(w["win_end"] - end, 3), status=status, notes=notes, phrases=rows)
        prev_end = end
        print(f"L{n:03d} {status:4s} win {w['win']:.2f} used {total:.2f} f {f:.3f} gs {gs:.2f} shift {shift:.2f} cer {np.mean([c['cer'] for c in combo]):.2f} {'; '.join(notes)}", flush=True)
    save_trim_cache()
    json.dump(plan, open(H / "plan_full.json", "w"), ensure_ascii=False, indent=1)
    if not report_only:
        sf.write(DATA / "dub_hi_dialog_24k.wav", tl, SR, subtype="PCM_16")
    st = [p.get("status") for p in plan.values()]
    print({s: st.count(s) for s in set(st)})

if __name__ == "__main__":
    main()
