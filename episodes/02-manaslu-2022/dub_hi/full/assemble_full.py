"""Pick takes and assemble every line of the episode 02 Hindi dub (voice B), then the full dialogue timeline.

Episode 01's assemble_full.py, with three additions (README, "What changed versus episode 01"):
  1. Prosody steering. Each take has pitch level / range (prosody.py) and a speaking rate (syllables / length).
     NORMAL lines prefer takes near the voice's own median (consistent narrator); LEAN (summit morning) prefers a
     wider pitch range; FALL / WEIGHT / CLOSE prefer slower and lower takes; any take far off the voice's pitch is
     penalised; phrases of one line should sit at the same pitch (spread penalty).
  2. Pauses follow the English pause map, widened by mood (FALL x1.4, WEIGHT and CLOSE x1.2), squeezed only if needed.
  3. Smoother joins: trim keeps 80 ms of natural decay, raised-cosine fades (15 ms in / 70 ms out), one continuous
     -60 dB room-tone bed; CLOSE lines get a gentle proximity shelf (+2 dB below 200 Hz).
Per take QC as episode 01: Whisper (hi) char error, junk tail, extra words, long inner silence, length vs model.
Stretch (atempo, pitch kept) only as a last resort, capped per tag (<= 1.08); never slowed.

Outputs: DATA/lines/<id>.wav (24 kHz), plan_full.json (here), DATA/dub_hi_dialog_24k.wav (programme length).
python assemble_full.py [--report-only]
"""
import itertools, json, re, statistics, subprocess, sys, tempfile, unicodedata
from pathlib import Path
import numpy as np, soundfile as sf
from scipy import signal
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
from common import (DATA, PROGRAMME_S, STRETCH_MAX, CUE_EXACT, b_dur, gap_plan, key, lines_hi, phrases, syllables, tts_text, windows)
from alib import frames_db, level, room_tone
FF = "/data/gpfs/projects/punim0406/anaconda3/envs/node22/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2"
SR = 24000

def norm(s):
    s = unicodedata.normalize("NFC", s)
    s = re.sub(r"[A-Za-z]+", " ", s)
    s = s.replace("़", "").replace("ँ", "ं").replace("ङ", "ं").replace("ञ", "ं")
    return re.sub(r"[^\w]", "", re.sub(r"\d", "", s))

def ed(a, b):
    d = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        p, d[0] = d[0], i
        for j in range(1, len(b) + 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (a[i - 1] != b[j - 1]))
    return d[len(b)]

NUMWORDS = set("""एक दो तीन चार पाँच छह सात आठ नौ दस ग्यारह बारह तेरह चौदह पंद्रह सोलह सत्रह अठारह उन्नीस बीस इक्कीस बाईस तेईस
छब्बीस अट्ठाईस बत्तीस चौंतीस सैंतीस बयालीस पैंतालीस उनचास इकहत्तर छिहत्तर तिरानवे सौ हज़ार साढ़े छह-सात पाँच-छह""".split())
def _nonum(s):
    return " ".join(w for w in s.split() if w.strip(",।?!:;'…") not in NUMWORDS)

def trim(x, sr, top_db=35, pre=0.02, post=0.08):
    """alib.trim with a longer tail (keeps the natural decay of the last syllable)."""
    d = frames_db(x, sr); h = int(sr * 0.01)
    on = np.where(d > d.max() - top_db)[0]
    if len(on) == 0:
        return x
    a = max(0, on[0] * h - int(pre * sr)); b = min(len(x), (on[-1] + 1) * h + int(post * sr))
    return x[a:b]

def fade(x, sr, fin=0.015, fout=0.07):
    x = x.copy(); a, b = int(fin * sr), int(fout * sr)
    if a: x[:a] *= (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, a))).astype(np.float32)
    if b: x[-b:] *= (0.5 + 0.5 * np.cos(np.linspace(0, np.pi, b))).astype(np.float32)
    return x

def low_shelf(x, sr, f0=200.0, gain_db=2.0):
    A = 10 ** (gain_db / 40); w0 = 2 * np.pi * f0 / sr; alpha = np.sin(w0) / 2 * np.sqrt(2)
    cw = np.cos(w0); sa = 2 * np.sqrt(A) * alpha
    b = [A * ((A + 1) - (A - 1) * cw + sa), 2 * A * ((A - 1) - (A + 1) * cw), A * ((A + 1) - (A - 1) * cw - sa)]
    a = [(A + 1) + (A - 1) * cw + sa, -2 * ((A - 1) + (A + 1) * cw), (A + 1) + (A - 1) * cw - sa]
    return signal.lfilter(np.array(b) / a[0], np.array(a) / a[0], x).astype(np.float32)

_TL = None
def trim_len(f):
    global _TL
    p = DATA / "asr/trimlen.json"
    if _TL is None:
        _TL = json.load(open(p)) if p.exists() else {}
    if f not in _TL:
        x, sr = sf.read(DATA / "takes" / f, dtype="float32")
        _TL[f] = round(len(trim(x, sr)) / sr, 4)
    return _TL[f]

def take_qc(f, text, a):
    hyp0 = re.sub(r"(?<=\d)\s*m\b", " मीटर", a["hyp"])          # Whisper writes '8000 m'
    a = dict(a, hyp=hyp0)
    variants = [(text, a["hyp"]), (text.replace("डिसिज़न ऑल्टिट्यूड", ""), a["hyp"]), (_nonum(text), re.sub(r"\d[\d,.:]*", " ", a["hyp"]))]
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
    if tl - a["span"] > 0.5: flags.append("quiet tail %.2f s" % (tl - a["span"]))
    return dict(file=f, cer=round(cer, 3), span=a["span"], tlen=tl, flags=flags, hyp=a["hyp"])

def atempo(x, f):
    if abs(f - 1) < 0.004:
        return x
    with tempfile.TemporaryDirectory() as d:
        p, q = Path(d) / "a.wav", Path(d) / "b.wav"
        sf.write(p, x, SR, subtype="FLOAT")
        subprocess.run([FF, "-v", "error", "-y", "-i", p, "-af", f"atempo={f:.4f}", "-c:a", "pcm_f32le", q], check=True)
        return sf.read(q, dtype="float32")[0]

def prosody_cost(combo, ph, mood, P, R0, F0, G0):
    """lower is better; terms are O(0.1-0.3), the char error stays the main criterion."""
    c, f0s = 0.0, []
    for x, (p, tag, _) in zip(combo, ph):
        pr = P.get(x["file"]) or {}
        fm, fr = pr.get("f0_med"), pr.get("f0_range")
        rate = syllables(p) / max(0.2, x["tlen"])
        dr = (rate - R0) / R0
        if fm is None:
            c += 0.2; continue
        f0s.append(fm)
        df, dg = fm - F0, (fr - G0)
        c += 0.5 * max(0.0, abs(df) - 2.5)                      # off the voice's own pitch: odd take
        if mood == "NORMAL":
            c += 0.06 * abs(df) + 0.25 * abs(dr)
        elif mood == "LEAN":
            c += 0.06 * abs(df) - 0.04 * dg + 0.15 * abs(dr)
        elif mood in ("FALL", "WEIGHT"):
            c += 0.35 * dr + 0.05 * max(0.0, df)               # slower and lower
        elif mood == "CLOSE":
            c += 0.25 * dr + 0.04 * max(0.0, df) + 0.03 * abs(dg)
    if len(f0s) > 1:
        c += 0.08 * float(np.std(f0s))
    return c

def main():
    report_only = "--report-only" in sys.argv
    cache = json.load(open(DATA / "asr/cache.json"))
    P = json.load(open(DATA / "asr/prosody.json")) if (DATA / "asr/prosody.json").exists() else {}
    KWC = json.load(open(DATA / "asr/keyword.json")) if (DATA / "asr/keyword.json").exists() else {}
    idx = {}
    for p in (DATA / "takes").glob("index_*.json"):
        idx.update(json.load(open(p)))
    HI = lines_hi(); W = windows()
    assert [w["id"] for w in W] == [i for i, _, _ in HI]
    # voice-wide reference: median rate / pitch / range over all takes
    rates, f0, gr = [], [], []
    for f, v in idx.items():
        if f in cache and f in P and P[f].get("f0_med") is not None:
            f0.append(P[f]["f0_med"]); gr.append(P[f]["f0_range"])
            rates.append(syllables(v["text"]) / max(0.2, trim_len(f)))
    R0, F0, G0 = statistics.median(rates), statistics.median(f0), statistics.median(gr)
    print(f"voice reference: rate {R0:.2f} syl/s, f0 {F0:+.2f} st re 100 Hz, range {G0:.2f} st ({len(rates)} takes)")
    plan, prev_end = {}, 0.0
    n_total = int(round(PROGRAMME_S * SR))
    tl = None if report_only else room_tone(n_total, SR, -60.0, seed=12)
    trimmed = {}
    (DATA / "lines").mkdir(exist_ok=True)
    for w, (lid, text, note) in zip(W, HI):
        mood = w["mood"]
        ph = phrases(lid, text); nom, mn = gap_plan(lid, ph, mood)
        cands, notes = [], []
        for p, tag, _ in ph:
            t = tts_text(p); k = key(t)
            takes = [take_qc(f, t, cache[f]) for f in sorted(idx) if idx[f]["key"] == k and f in cache]
            good = [x for x in takes if not x["flags"]]
            if "ख़तरनाक" in p:
                # 10 Nov key-word rule (the creator heard c04's ख़तरनाक as 'ऊँची'): takes of the plain-ख and the nukta spelling
                # both count; Whisper must hear the word in the right shape (sim >= 0.83: खतरनाक / खतरनाग / खटरनाक ...), and
                # among those the take whose end (where the word sits) is loudest relative to its start wins.
                alt = key(t.replace("खतरनाक", "ख़तरनाक"))
                takes += [take_qc(f, t, cache[f]) for f in sorted(idx) if idx[f]["key"] == alt and f in cache and alt != k]
                good = [x for x in takes if not x["flags"]]
                def tail_rel(x):
                    y = trim(sf.read(DATA / "takes" / x["file"], dtype="float32")[0], SR); c = int(len(y) * 0.55)
                    from alib import active_rms_db
                    return active_rms_db(y[c:], SR) - active_rms_db(y[:c], SR)
                pool = [x for x in (good or takes) if KWC.get(x["file"], {}).get("sim", 0) >= 0.83]
                if pool:
                    tr = {x["file"]: tail_rel(x) for x in pool}
                    mx = max(tr.values())
                    good = [x for x in pool if tr[x["file"]] >= mx - 1.5]
                    notes.append("key word: " + ", ".join(f"{x['file']} heard '{KWC[x['file']]['heard']}' end {tr[x['file']]:+.1f} dB" for x in good)
                                 + f" (of {len(takes)} takes, {len(pool)} heard right)")
            if not good:
                good = sorted(takes, key=lambda x: (len(x["flags"]), x["cer"]))[:1]
                notes.append(f"'{p}': no clean take ({'; '.join(good[0]['flags']) if good else 'no takes'})")
            cands.append(sorted(good, key=lambda x: x["cer"])[:5])
        if any(not c for c in cands):
            plan[lid] = dict(id=lid, n=w["n"], status="NO TAKES", text=text); print(lid, "NO TAKES"); continue
        cap = min(STRETCH_MAX[tag] for _, tag, _ in ph)
        early = max(0.0, min(0.25, w["start"] - prev_end - 0.15))
        if ph[0][1] in ("HOOK", "Q") or lid in CUE_EXACT or mood in ("FALL", "CLOSE"):
            early = 0.0
        best = None
        for combo in itertools.product(*cands):
            S = sum(c["tlen"] for c in combo)
            pc = prosody_cost(combo, ph, mood, P, R0, F0, G0)
            for avail, shift in ((w["win"] - 0.04, 0.0), (w["win"] + early - 0.04, early)):
                if S + sum(nom) <= avail:
                    f, gs = 1.0, 1.0
                elif S + sum(mn) <= avail:
                    f, gs = 1.0, (avail - S - sum(mn)) / max(1e-6, sum(nom) - sum(mn))
                else:
                    f, gs = S / max(1e-6, avail - sum(mn)), 0.0
                ok = f <= cap + 1e-9
                cost = (sum(c["cer"] for c in combo) / len(combo) * 2 + pc + 3 * (f - 1) + 0.4 * (1 - gs) + 0.5 * shift
                        + (0 if ok else 10 + 10 * (f - cap)))
                if best is None or cost < best[0]:
                    best = (cost, combo, f, gs, shift, ok, pc)
                if ok:
                    break
        cost, combo, f, gs, shift, ok, pc = best
        gaps = [m + (o - m) * gs for o, m in zip(nom, mn)]
        start = w["start"] - shift
        rows, parts, pos = [], [], 0.0
        for i, ((p, tag, _), c, g) in enumerate(zip(ph, combo, gaps)):
            fi = min(f, STRETCH_MAX[tag]) if f > 1 else 1.0
            if not report_only:
                if c["file"] not in trimmed:
                    x, sr = sf.read(DATA / "takes" / c["file"], dtype="float32"); assert sr == SR
                    trimmed[c["file"]] = trim(x, SR)
                y = atempo(trimmed[c["file"]], fi); y, gain = level(y, SR)
                if mood == "CLOSE":
                    y = low_shelf(y, SR)
                y = fade(y, SR)
                parts += [y, np.zeros(int(round(g * SR)), np.float32)]
                dur = len(y) / SR
            else:
                dur = c["tlen"] / fi
            pr = P.get(c["file"], {})
            rows.append(dict(i=i, text=p, tag=tag, take=c["file"], seed=idx[c["file"]]["seed"], cer=c["cer"], hyp=c["hyp"],
                             stretch=round(fi, 3), start=round(start + pos, 3), dur=round(dur, 3), gap_after=round(g, 3),
                             rate=round(syllables(p) / max(0.2, c["tlen"]), 2), f0_med=pr.get("f0_med"), f0_range=pr.get("f0_range")))
            pos += dur + g
        total = pos - gaps[-1]
        if not report_only:
            line = np.concatenate(parts).astype(np.float32)
            sf.write(DATA / "lines" / f"{lid}.wav", line, SR, subtype="PCM_16")
            a = int(round(start * SR)); tl[a:a + len(line)] += line[: len(tl) - a]
        end = start + total
        status = "ok" if end <= w["win_end"] + 0.005 else "OVER"
        f = max(r["stretch"] for r in rows)
        plan[lid] = dict(id=lid, n=w["n"], mood=mood, section=w["section"], text=text, english=w["english"], eng_start=w["start"],
                         eng_end=w["eng_end"], win_end=w["win_end"], why=w["why"], start=round(start, 3), end=round(end, 3),
                         start_offset=round(start - w["start"], 3), stretch=round(f, 3), gap_scale=round(gs, 2),
                         slack=round(w["win_end"] - end, 3), over_english_end=round(end - w["eng_end"], 3), status=status,
                         prosody_cost=round(pc, 3), notes=notes, phrases=rows)
        prev_end = end
        print(f"{lid:5s} {mood:6s} {status:4s} win {w['win']:.2f} used {total:.2f} f {f:.3f} gs {gs:.2f} shift {shift:.2f} "
              f"cer {np.mean([c['cer'] for c in combo]):.2f} pc {pc:+.2f} {'; '.join(notes)}", flush=True)
    if _TL is not None:
        json.dump(_TL, open(DATA / "asr/trimlen.json", "w"))
    json.dump(plan, open(H / "plan_full.json", "w"), ensure_ascii=False, indent=1)
    if not report_only:
        sf.write(DATA / "dub_hi_dialog_24k.wav", tl, SR, subtype="PCM_16")
    st = [p.get("status") for p in plan.values()]
    print({s: st.count(s) for s in set(st)})

if __name__ == "__main__":
    main()
