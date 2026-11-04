"""Narration v2: splice the new hook clips, cut the trimmed passages and add the pause map, without
regenerating any approved take (run with the wap-std chatterbox env's python).

    PY=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python
    $PY v2_build.py            # full_story/0*.wav + v2_lines/takes/* -> full_v2/
    $PY v2_build.py v3         # v2 + the three creator-approved cuts of 30 Oct (EDITS_V3) -> full_v3/
    $PY v2_build.py v4         # v3 + hook h after the cold open (EDITS_V4, clip from v4_lines/) -> full_v4/
    $PY v2_build.py v5         # v4 + the closing "Next on Decision Altitude" line (EDITS_V5, v5_lines/) -> full_v5/
    $PY v2_build.py v6         # v5 + the mid-video subscribe line at the end of 04_lens1 (EDITS_V6, v6_lines/) -> full_v6/
    $PY v2_build.py v7         # v6 with the closing line re-cut for the new next episode, Manaslu 2022 (EDITS_V7, v7_lines/) -> full_v7/
    NARR_OUT=/some/dir $PY v2_build.py v2    # rebuild a version elsewhere (reproducibility check)

Inputs: full_story/0*_*.wav and the newest line rows of full_story/tts_lines.csv (the approved v1);
full_v2/inchunk_breaks.json (v2_words.py: silences at sentence breaks inside a chunk); the chosen
hook takes (CLIPS below, word-checked with slicecheck.py).
Every edit happens in a room-tone gap, never inside speech:
  * pause    -- room tone (tts.room_tone: the same -60 dBFS pink bed tts.py lays under every file) is
                inserted at the middle of the gap so the silence after the line reaches the target
                (target = total quiet between the two lines; "extra" seconds are added on top, for the
                "1.0 s before X" items);
  * hook     -- room tone + the new clip (its speech +-0.10 s of its own bed) + room tone, sized so the
                quiet before and after the clip has the requested lengths;
  * cut      -- the audio between two kept lines is removed, leaving the requested gap;
  * replace  -- a cut plus a clip in its place;
  * wcut     -- (v3) a mid-sentence cut: the words between two comma pauses are removed. Cut points come
                from full_v3/word_cuts.json (v2_words.py v3): the left side keeps its comma pause (its
                -48 dBFS quiet run), the right side resumes at the minimum of the dip before the next word;
                room tone fills the pause up to `pause` s, blended 30 ms on the left and with a short
                equal-power fade-in of the resumed word (WCUT_XF) on the right.
Inserted blocks are blended over 30 ms with equal-power fades against the room tone that continues on
the other side, so the original samples on both sides stay bit-identical (checked below for every kept
line) and nothing changes length except by the inserted/removed amount.
Writes full_v2/0*_*.wav, insertions_v2.csv (one row per edit), tts_lines.csv (section times, for
slicecheck.py), and after the join (finish.py join) timings_v2.csv with absolute times.
"""
import csv
import hashlib
import json
import os
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from finish import SECTION_GAP, SR, read, room_tone, write  # noqa: E402

VERSION = sys.argv[1] if len(sys.argv) > 1 else "v2"
SRC = HERE / "full_story"
INP = HERE / f"full_{VERSION}"                   # inchunk_breaks.json (+ word_cuts.json for v3)
OUT = Path(os.environ["NARR_OUT"]) if os.environ.get("NARR_OUT") else INP
XF = int(0.030 * SR)
MARGIN = 0.10          # clip audio kept around its speech
PARA, INPARA = 1.1, 0.8

CLIPS = {   # hook -> take folder (all word-checked clean by slicecheck.py; see README v2)
    "h_a": "s19007", "h_b": "s12007", "h_c": "s13007", "h_d": "s1007",
    "h_e": "s20007", "h_f": "s5007", "h_g": "s12007",
    "h_h": "v4_lines/takes/s7",        # v4 (a path: the take lives in v4_lines/; chosen of 10, README v4)
    "h_i": "v5_lines/takes/s2007",     # v5 (calm delivery; chosen of 16 takes, README v5)
    "h_jw": "v6_lines/takes/s4007",    # v6 (warm, then the turn back to tension; chosen of 24 takes, README v6)
    "h_k": "v7_lines/takes/s2007",     # v7 (calm, as h_i; the Manaslu 2022 closing line; chosen of 24 takes, README v7)
}

SECTIONS = ["01_cold_open", "02_setup", "03_climb", "04_lens1", "05_turn", "06_triage", "07_lens2",
            "08_aftermath", "09_close"]

# The edit list. Lines are matched by text (exact, else a unique ending) inside their section.
EDITS = [
    ("01_cold_open", "prepend", dict(secs=1.0, note="1.0 s before the opening, for the visual")),
    ("01_cold_open", "pause", dict(after="It's now two-ten.", target=1.5)),
    ("01_cold_open", "pause", dict(after="Seventy minutes past the deadline.", target=2.5,
                                   note="was a scripted 2 s pause; extended to 2.5")),
    ("01_cold_open", "pause", dict(after="Including Rob Hall himself.", target=1.5,
                                   note="end of section: quiet runs on through the 1.2 s section gap")),
    ("03_climb", "hook", dict(after="set out from the Coll for the summit.", clip="h_a", before_gap=PARA,
                              after_gap=2.5, pm_after=True, note="hook a + 2.5 s pause after it")),
    ("03_climb", "cut", dict(after="up the mountain on a tether.", until="Whatever the reason,", gap=PARA,
                             note="script trim: bonus / sick dispute (4 chunks)")),
    ("03_climb", "pause", dict(after="So he waited.", target=1.5)),
    ("03_climb", "hook", dict(after="And Hall had now waited more than an hour.", clip="h_b", before_gap=PARA,
                              after_gap=None, note="hook b, then the scripted 2 s MID-ROLL pause (kept)")),
    ("04_lens1", "hook", dict(after="break his own rule?", clip="h_c", before_gap=PARA, after_gap=None,
                              note="hook c")),
    ("04_lens1", "cut", dict(after="that made it safe have changed.", until="Researchers at M-I-T", gap=PARA,
                             note="script trim: NTSB airline-crash line (2 chunks)")),
    ("04_lens1", "pause", dict(after="That's when good people keep going.", target=1.5,
                               note='after "Close to the goal. Behind the clock. That\'s when good people keep going."')),
    ("05_turn", "hook", dict(after="By four o'clock, snow was falling.", clip="h_d", before_gap=INPARA,
                             after_gap=1.0, note="hook d payoff, inside the first paragraph")),
    ("05_turn", "pause", dict(after="They weren't.", target=2.5, note="was a scripted 1 s pause")),
    ("05_turn", "pause", dict(after="Hall stayed.", target=1.5)),
    ("05_turn", "pause", dict(after="Andy Harris was never found.", target=1.5, extra=1.0,
                              note='1.5 s after, plus 1.0 s before "Then the storm arrived in full."')),
    ("05_turn", "cut", dict(after="Winds of around seventy miles an hour.", until="Below, a group of climbers",
                            gap=PARA, note="script trim: metres-per-second wind line (1 chunk)")),
    ("05_turn", "hook", dict(after="Doug's not here.\"", clip="h_e", before_gap=2.5, after_gap=None, pm_before=True,
                             note="2.5 s pause, hook e, then the scripted 2 s MID-ROLL pause (kept)")),
    ("06_triage", "prepend", dict(secs=1.0, note='1.0 s before "Early that morning, Stuart Hutchison"')),
    ("06_triage", "pause", dict(after="They let Weathers and Namba be.", target=1.5)),
    ("07_lens2", "pause", dict(after="Late that afternoon, Beck Weathers stood up.", target=2.5,
                               note="was a scripted 2 s pause")),
    ("07_lens2", "hook", dict(after="He walked into camp on his own.", clip="h_f", before_gap=PARA,
                              after_gap=2.5, pm_after=True, note="hook f + 2.5 s after it (through the section gap)")),
    ("08_aftermath", "pause", dict(after="then I'll be fine.\"", target=0.0, extra=1.0,
                                   note='1.0 s before "At six-twenty that evening"')),
    ("08_aftermath", "pause", dict(after="Nobody heard from Rob Hall again.", target=2.5,
                                   note="was a scripted 2 s pause")),
    ("08_aftermath", "replace", dict(after="And Lopsang Jangbu?", until="A month later, on September",
                                     clip="h_g", before_gap=0.6, after_gap=PARA,
                                     note='script trim: "That August he published his own account. He said Krakauer..." '
                                          '-> new clip "That August he published his own account of that night."')),
    ("08_aftermath", "pause", dict(after="His body was not found.", target=1.5)),
    ("09_close", "pause", dict(after="He waited.", target=2.5)),
    ("09_close", "pause", dict(after="What would you have done?", target=3.0, note="scripted 3 s pause")),
] + [("09_close", "pause", dict(after=t, target=1.0, note="between two names in one roll line"))
     for t in ["Ang Dorje.", "Kami.", "Tenzing.", "Arita.", "Lopsang Jangbu.", "Tashi Tshering.",
               "Ngawang Sya Kya.", "Ngawang Tendi."]] + [
    ("09_close", "pause", dict(after=t, target=1.5, note="after a Sherpa-name roll line"))
    for t in ["Lhakpa Chhiri.", "Ngawang Norbu.", "Chuldum.", "Ngawang Topche.", "Ngawang Dorje.", "Big Pemba."]]

# v3 (30 Oct 2026): the creator approved three CUTS ONLY (no new audio). Everything in EDITS stays as it is.
WCUT_XF = 0.025      # fade-in of the resumed word at a mid-sentence cut (it resumes inside a breathy dip)
EDITS_V3 = [
    ("05_turn", "wcut", dict(unit="At around four-fifteen,", drop="the accounts say four-fifteen or four-thirty-one,",
                             pause=0.30, note='mid-sentence cut -> "At around four-fifteen, Hall came on the radio '
                                              'from above the Hillary Step."')),
    ("07_lens2", "cut", dict(after="Rescuers today are taught to check for up to a full minute.",
                             until="That's why rescue medicine has a rule", gap=PARA,
                             note="script trim: the 183-cases bedside-judgement line (1 chunk)")),
    ("08_aftermath", "cut", dict(after="The wind stopped them somewhere between a hundred and two hundred metres below him.",
                                 until="Hall, on the radio,", gap=PARA,
                                 note='script trim: "The accounts differ." (in-chunk sentence)')),
]
# v4 (30 Oct 2026): one new hook line after the cold open, approved by the creator. A beat of silence
# after "Including Rob Hall himself.", the line, then 1.5 s of quiet before the section gap (after_gap
# counts through the 1.2 s section gap and 02_setup's 0.15 s lead-in: 1.5 + 1.2 + 0.15).
EDITS_V4 = [
    ("01_cold_open", "hook", dict(after="Including Rob Hall himself.", clip="h_h", before_gap=1.3, after_gap=2.85,
                                  pm_after=True, _ver="v4",
                                  note="hook h (v4): 1.3 s beat, the new line, 1.5 s before the section gap / title card")),
]
# v5 (2 Nov 2026): the closing line, approved by the creator, after the scripted 3 s silence that follows
# "What would you have done?" (kept whole) and 1.5 s before "There's one last thing worth remembering."
# A `replace` with nothing spoken removed: the clip goes in the middle of that 3 s room-tone gap and 0.75 s
# of the gap's own room tone is taken out, so the quiet before the line is 3.0 s and after it 1.5 s.
EDITS_V5 = [
    ("09_close", "replace", dict(after="What would you have done?", until="There's one last thing worth remembering.",
                                 clip="h_i", before_gap=3.0, after_gap=1.5, pm_after=True, _ver="v5",
                                 note='closing line (v5): "Next on Decision Altitude: Lukla, ..." after the 3 s pause')),
]
# v6 (2 Nov 2026): the mid-video line, approved by the creator, at the end of 04_lens1: 1.0 s after "...judged
# by a brain short of oxygen.", then the line; after_gap 1.5 = the quiet to "By four o'clock" through the 1.2 s
# section gap and 05_turn's 0.15 s lead-in (the minimum here: the clip's 0.1 s margin + 0.05 s of section tail).
EDITS_V6 = [
    ("04_lens1", "hook", dict(after="judged by a brain short of oxygen.", clip="h_jw", before_gap=1.0, after_gap=1.501,
                              _ver="v6", note="mid-video line (v6): subscribe, then back to the mountain")),
]
# v7 (5 Nov 2026): the next episode is now Manaslu, 2022. The v5 replace is redone with the new clip h_k in the
# same slot, sized so nothing after it moves: 3.0 s quiet before (the scripted silence after the question, whole),
# the 8.03 s line, then after_gap = 12.10 - 3.0 - 8.03 = 1.07 s to "There's one last thing worth remembering."
# (v5/v6: 3.0 + 7.60 + 1.50 = 12.10 s from the end of the question to that line).
EDITS_V7 = [
    ("09_close", "replace", dict(after="What would you have done?", until="There's one last thing worth remembering.",
                                 clip="h_k", before_gap=3.0, after_gap=1.07, pm_after=True, _ver="v7",
                                 note='closing line (v7): "Next on Decision Altitude: Manaslu, 2022, ..." in the v5 slot, timeline unchanged')),
]
for _s, _k, _p in EDITS_V3:
    _p["_ver"] = "v3"
VERSIONS = {"v2": EDITS, "v3": EDITS + EDITS_V3, "v4": EDITS + EDITS_V3 + EDITS_V4,
            "v5": EDITS + EDITS_V3 + EDITS_V4 + EDITS_V5, "v6": EDITS + EDITS_V3 + EDITS_V4 + EDITS_V5 + EDITS_V6,
            "v7": EDITS + EDITS_V3 + EDITS_V4 + EDITS_V7 + EDITS_V6}
PREV = {"v3": "v2", "v4": "v3", "v5": "v4", "v6": "v5", "v7": "v6"}     # untouched_vs_<prev>.csv: every line kept from the previous version
EDITS = VERSIONS[VERSION]

MIDROLL_AFTER = {"03_climb": "h_b", "05_turn": "h_e"}


# ---------------------------------------------------------------- inputs
def latest_rows(path):
    rows = {}
    for r in csv.DictReader(open(path, newline="")):
        rows[(r["section"], int(r["idx"]))] = r
    return rows


def units_for(sec, rows, breaks):
    """Spoken units of a v1 section in order: chunks, split at the in-chunk sentence breaks."""
    out = []
    for (s, i), r in sorted(rows.items(), key=lambda k: k[0][1]):
        if s != sec or r["kind"] != "line":
            continue
        st, en, text = float(r["start"]), float(r["end"]), r["text"]
        bks = sorted([b for b in breaks.values() if b["section"] == sec and b["idx"] == i],
                     key=lambda b: len(b["after"]))
        prev_t, prev_len = st, 0
        for k, b in enumerate(bks):
            out.append(dict(sec=sec, idx=i, part=k, text=text[prev_len:len(b["after"])].strip(),
                            start=prev_t, end=b["quiet_start"]))
            prev_t, prev_len = b["quiet_end"], len(b["after"])
        out.append(dict(sec=sec, idx=i, part=len(bks), text=text[prev_len:].strip(), start=prev_t, end=en))
    return out


def scripted_pauses(sec, rows):
    """{idx of the line before: seconds} for the recording copy's (N-second pause) items."""
    items = sorted((i, r) for (s, i), r in rows.items() if s == sec)
    out = {}
    for k, (i, r) in enumerate(items):
        if r["kind"] == "pause":
            prev = [j for j, q in items[:k] if q["kind"] == "line"]
            if prev:
                out[prev[-1]] = float(re.search(r"[\d.]+", r["text"]).group(0))
    return out


def find(units, text):
    hit = [u for u in units if u["text"] == text]
    if not hit:
        hit = [u for u in units if u["text"].endswith(text) and
               (len(u["text"]) == len(text) or not u["text"][-len(text) - 1].isalpha())]
    if not hit:
        hit = [u for u in units if u["text"].startswith(text)]
    assert len(hit) == 1, f"{text!r}: {len(hit)} matches"
    return units.index(hit[0])


def load_clip(name):
    d = HERE / CLIPS[name] if "/" in CLIPS[name] else HERE / "v2_lines/takes" / CLIPS[name]
    x = read(d / f"{name}.wav")
    rows = [r for r in csv.DictReader(open(d / "tts_lines.csv", newline=""))
            if r["section"] == name and r["kind"] == "line"]
    s, e = float(rows[0]["start"]), float(rows[-1]["end"])
    a, b = int(round((s - MARGIN) * SR)), int(round((e + MARGIN) * SR))
    assert a >= 0 and b <= len(x), name
    allr = [r for r in csv.DictReader(open(d / "tts_lines.csv", newline="")) if r["section"] == name]
    lines = []
    for k, r in enumerate(allr):
        if r["kind"] == "line":
            nx = allr[k + 1] if k + 1 < len(allr) else None
            sc = float(re.search(r"[\d.]+", nx["text"]).group(0)) if nx and nx["kind"] == "pause" else None
            lines.append(dict(text=r["text"], start=float(r["start"]) - s + MARGIN, end=float(r["end"]) - s + MARGIN,
                              scripted=sc))
    return x[a:b].copy(), lines


# ---------------------------------------------------------------- audio helpers
def ramps(n):
    t = np.linspace(0, np.pi / 2, n)
    return np.sin(t), np.cos(t)          # equal power: fade-in, fade-out


_seed = [1000]
# each later version's edits draw their room tone from their own seeds, so every earlier tone stays identical
_seedv = {"v3": [5000], "v4": [6000], "v5": [7000], "v6": [8000], "v7": [9000]}


def tone(n, ver=None):
    sd = _seedv[ver] if ver else _seed
    sd[0] += 1
    return room_tone(max(n, 0), SR, -60.0, seed=sd[0]).numpy().astype(np.float32)


def tone3(n):
    return tone(n, "v3")


def block(parts, ver=None):
    """Concatenate pieces (room tone / clip) with 30 ms equal-power blends at their joins, without
    changing the total length: the incoming piece's head is blended with a fresh room-tone tail."""
    out = []
    for p in parts:
        p = p.copy()
        if out and len(p) > XF:
            fi, fo = ramps(XF)
            p[:XF] = p[:XF] * fi + tone(XF, ver) * fo
        out.append(p)
    return np.concatenate(out) if out else np.zeros(0, np.float32)


def blend_edges(blk, left_cont, right_prev):
    """Blend an inserted block into its surroundings: its head fades in over the room tone that would
    have continued (left_cont), its tail fades out into the room tone just before the right side."""
    blk = blk.copy()
    n = min(XF, len(blk) // 2)
    if n < 2:
        return blk
    fi, fo = ramps(n)
    blk[:n] = blk[:n] * fi + left_cont[:n] * fo
    blk[-n:] = blk[-n:] * fo + right_prev[-n:] * fi
    return blk


# ---------------------------------------------------------------- build one section
def build(sec, rows, breaks, next_first_start, log, wcuts=None):
    x = read(SRC / f"{sec}.wav")
    L = len(x) / SR
    units = units_for(sec, rows, breaks)
    sp = scripted_pauses(sec, rows)
    for u in units:
        u["scripted"] = sp.get(u["idx"]) if u["part"] == max(v["part"] for v in units if v["idx"] == u["idx"]) else None
    virt_end = L + SECTION_GAP + next_first_start        # next speech after the last line (next section)

    def nxt_start(k):
        return units[k + 1]["start"] if k + 1 < len(units) else virt_end

    def in_chunk(k):
        return k + 1 < len(units) and units[k + 1]["idx"] == units[k]["idx"]

    def gap_point(k):
        """Where to cut in the gap after unit k (seconds): middle of the quiet."""
        a, b = units[k]["end"], nxt_start(k)
        if k + 1 >= len(units):
            return min(L, a + 0.5 * (L - a))
        return 0.5 * (a + b)

    ops = []        # (pos_s, del_until_s, block parts, meta)
    for s, kind, p in EDITS:
        if s != sec:
            continue
        meta = dict(section=sec, kind=kind, note=p.get("note", ""), ver=p.get("_ver"))
        if kind == "prepend":
            ops.append((0.0, 0.0, [tone(int(round(p["secs"] * SR)))], dict(meta, after_line="(start of section)",
                        before_line=units[0]["text"], existing_gap_s="", target_gap_s="", inserted_s=p["secs"],
                        removed_s=0.0, new_lines=[], gap_after_unit=None, extra_before=p["secs"])))
            continue
        if kind == "wcut":
            k = find(units, p["unit"])
            u = units[k]
            wc = wcuts[f"{sec}|{u['idx']}|{p['drop']}"]
            assert f" {p['drop']} " in u["text"], (u["text"], p["drop"])
            qs1, qe1 = wc["left_quiet"]
            p0 = min(qe1 - XF / SR, qs1 + p["pause"])      # keep the comma pause; the 30 ms blend stays in quiet
            p1 = wc["resume_at"]
            nr = int(round(WCUT_XF * SR))
            fill = p["pause"] - (p0 - qs1)
            assert fill >= 0.0 and p1 > p0
            tn = tone3(int(round(fill * SR)) + nr)       # the fill + the tone that fades out under the word
            new_text = u["text"].replace(f" {p['drop']} ", " ")
            ops.append((p0, p1, [tn], dict(meta, after_line=u["text"], before_line=new_text, existing_gap_s="",
                        target_gap_s=p["pause"], inserted_s=round(fill, 3), removed_s=round(p1 - p0, 3),
                        removed_text=p["drop"], new_lines=[], gap_after_unit=None, wcut_nr=nr,
                        note=meta["note"] + f"; left quiet {qs1:.3f}-{qe1:.3f}, cut {p0:.3f} -> {p1:.3f}; {wc['how']}")))
            u["wcut"], u["text"] = (p0, p1, nr), new_text
            continue
        k = find(units, p["after"])
        u = units[k]
        a_end = u["end"]
        if kind == "pause":
            g = nxt_start(k) - a_end
            add = max(0.0, p["target"] - g) + p.get("extra", 0.0)
            if add < 0.02:
                log.append(dict(meta, after_line=u["text"], before_line=units[k + 1]["text"] if k + 1 < len(units) else "(next section)",
                                existing_gap_s=round(g, 3), target_gap_s=p["target"], inserted_s=0.0, removed_s=0.0,
                                at_s="", note=(meta["note"] + "; " if meta["note"] else "") + "already long enough, nothing inserted"))
                continue
            pos = gap_point(k)
            ops.append((pos, pos, [tone(int(round(add * SR)))], dict(meta, after_line=u["text"],
                        before_line=units[k + 1]["text"] if k + 1 < len(units) else "(next section)",
                        existing_gap_s=round(g, 3), target_gap_s=p["target"] + p.get("extra", 0.0),
                        inserted_s=round(add, 3), removed_s=0.0, new_lines=[], gap_after_unit=k)))
            continue
        clip, clines = load_clip(p["clip"]) if kind in ("hook", "replace") else (None, [])
        if kind in ("cut", "replace"):
            j = find(units, p["until"])
            assert j > k
            b_start = units[j]["start"]
            removed_units = units[k + 1:j]
        else:
            j, b_start, removed_units = k + 1, nxt_start(k), []
        if kind == "cut":
            gap_after_k = units[k + 1]["start"] - a_end
            gap_before_j = b_start - units[j - 1]["end"]
            la = min(p["gap"] / 2, gap_after_k / 2)
            lb = p["gap"] - la
            assert lb <= gap_before_j - 0.05, (sec, "cut does not fit", lb, gap_before_j)
            pos, until = a_end + la, b_start - lb
            parts, new_gap = [], p["gap"]
        else:
            if kind == "replace" or in_chunk(k):
                pos = gap_point(k)
            else:      # hook between chunks: cut close after the line, in its quiet
                pos = a_end + min(0.25, 0.5 * (nxt_start(k) - a_end), max(0.0, L - a_end - 0.05))
            after_gap = p["after_gap"] if p["after_gap"] is not None else (b_start - a_end if kind == "hook" else None)
            if kind == "replace":
                lb = min(after_gap / 2, (b_start - units[j - 1]["end"]) / 2)
                until = b_start - lb
            else:
                until = pos
            ra = p["before_gap"] - (pos - a_end) - MARGIN
            rb = after_gap - MARGIN - (min(b_start, virt_end) - until)
            assert ra >= 0.03 and rb >= 0.0, (sec, kind, p, ra, rb)
            parts = [tone(int(round(ra * SR)), p.get("_ver")), clip, tone(int(round(rb * SR)), p.get("_ver"))]
            for cl in clines:
                cl["block_off"] = ra + cl["start"], ra + cl["end"]
            if p["after_gap"] is None and kind == "hook":      # the scripted pause now follows the clip
                clines[-1]["scripted"], u["scripted"] = u["scripted"], None
            meta["pm"] = ([(u["text"], round(ra, 3))] if p.get("pm_before") else []) + \
                         ([(clines[-1]["text"], round(rb, 3))] if p.get("pm_after") else [])
            new_gap = None
        ops.append((pos, until, parts, dict(meta, after_line=u["text"],
                    before_line=units[j]["text"] if j < len(units) else "(next section)",
                    existing_gap_s=round(b_start - a_end, 3) if not removed_units else round(units[k + 1]["start"] - a_end, 3),
                    target_gap_s=new_gap if new_gap is not None else f"{p['before_gap']} / {p.get('after_gap') or 'kept'}",
                    inserted_s=round(sum(len(q) for q in parts) / SR, 3), removed_s=round(until - pos, 3),
                    removed_text=" ".join(v["text"] for v in removed_units), clip=p.get("clip", ""),
                    new_lines=clines, gap_after_unit=k)))
        for v in removed_units:
            v["removed"] = True

    # apply ops in order of position
    ops.sort(key=lambda o: o[0])
    pieces, segs, cur, out_len = [], [], 0, 0
    for pos, until, parts, meta in ops:
        p0, p1 = int(round(pos * SR)), int(round(until * SR))
        assert p0 >= cur, (sec, "overlapping edits", meta["after_line"])
        keep = x[cur:p0]
        pieces.append(keep)
        segs.append((cur, p0, out_len))
        out_len += len(keep)
        blk = block(parts, meta.get("ver")) if parts else np.zeros(0, np.float32)
        if meta["kind"] == "wcut":     # left: 30 ms over the quiet that continued; right: short fade-in of the word
            nr = meta["wcut_nr"]
            blk, tail = blk[:-nr].copy(), blk[-nr:]
            fi, fo = ramps(XF)
            blk[:XF] = blk[:XF] * fi + x[p0:p0 + XF] * fo
            fi, fo = ramps(nr)
            x = x.copy()
            x[p1:p1 + nr] = x[p1:p1 + nr] * fi + tail * fo
        elif len(blk):
            left_cont = x[p0:p0 + XF] if p0 + XF <= len(x) else tone(XF)
            right_prev = x[p1 - XF:p1] if p1 - XF >= 0 else tone(XF)
            blk = blend_edges(blk, left_cont, right_prev)
        elif p1 > p0:            # pure cut: blend the right side's head with what followed the left side
            fi, fo = ramps(XF)
            x = x.copy()
            x[p1:p1 + XF] = x[p1:p1 + XF] * fi + x[p0:p0 + XF] * fo
        meta["at_s"] = round(out_len / SR, 3)
        meta["block_out"] = out_len
        pieces.append(blk)
        out_len += len(blk)
        cur = p1
        log.append(meta)
    pieces.append(x[cur:])
    segs.append((cur, len(x), out_len))
    y = np.concatenate(pieces)

    def omap(t):
        n = int(round(t * SR))
        for a, b, o in segs:
            if a <= n <= b:
                return (o + n - a) / SR
        raise ValueError(t)

    # the new timeline of spoken lines
    lines = []
    for u in units:
        if u.get("removed"):
            continue
        lines.append(dict(section=sec, text=u["text"], start=omap(u["start"]), end=omap(u["end"]),
                          src=f"v1 {sec}[{u['idx']}]" + (f".{u['part']}" if any(v["idx"] == u["idx"] and v is not u
                                                                                      for v in units) else "")
                          + (" word-cut" if u.get("wcut") else ""),
                          orig=(u["start"], u["end"]), scripted=u["scripted"], wcut=u.get("wcut")))
    for pos, until, parts, meta in ops:
        for cl in meta["new_lines"]:
            o = meta["block_out"] / SR
            lines.append(dict(section=sec, text=cl["text"], start=o + cl["block_off"][0], end=o + cl["block_off"][1],
                              src=f"new {meta['clip']} ({CLIPS[meta['clip']]})", orig=None, scripted=cl["scripted"]))
    lines.sort(key=lambda r: r["start"])

    # bit-identity of every kept v1 line (+-50 ms)
    xo = read(SRC / f"{sec}.wav")
    for ln in lines:
        if ln["orig"] is None:
            continue
        a, b = int(round((ln["orig"][0] - 0.05) * SR)), int(round((ln["orig"][1] + 0.05) * SR))
        pieces = [(a, b)]
        if ln.get("wcut"):           # a mid-sentence cut: the two kept pieces (minus the fade-in) must be identical
            p0, p1, nr = ln["wcut"]
            pieces = [(a, int(round(p0 * SR))), (int(round(p1 * SR)) + nr, b)]
        same, h = True, hashlib.sha1()
        for n_, (a, b) in enumerate(pieces):
            anc = int(round(ln["orig"][0] * SR)) if n_ == 0 else a     # aligned as in v2: on the line start
            oa = int(round(omap(anc / SR) * SR)) - (anc - a)
            same &= bool(np.array_equal(xo[a:b], y[oa:oa + (b - a)]))
            h.update((np.clip(xo[a:b], -1, 1) * 32767).round().astype("<i2").tobytes())
        ln["identical"] = same
        ln["sha1"] = h.hexdigest()[:12]
        assert same, (sec, ln["text"])
    write(OUT / f"{sec}.wav", y)
    return y, lines


def main():
    OUT.mkdir(exist_ok=True, parents=True)
    rows = latest_rows(SRC / "tts_lines.csv")
    breaks = json.loads((INP / "inchunk_breaks.json").read_text())
    wcuts = json.loads((INP / "word_cuts.json").read_text()) if (INP / "word_cuts.json").exists() else {}
    log, all_lines, secs = [], [], {}
    firsts = {s: min(float(r["start"]) for (q, i), r in rows.items() if q == s and r["kind"] == "line") for s in SECTIONS}
    for n, sec in enumerate(SECTIONS):
        nfs = firsts[SECTIONS[n + 1]] if n + 1 < len(SECTIONS) else 0.0
        y, lines = build(sec, rows, breaks, nfs, log, wcuts)
        secs[sec] = len(y) / SR
        all_lines += lines
        print(f"{sec}: {secs[sec]:.2f} s ({len(lines)} lines)")
    # section-relative line table for slicecheck.py
    with open(OUT / "tts_lines.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["section", "idx", "kind", "role", "delivery", "text", "spoken", "start", "end", "seed"])
        for sec in SECTIONS:
            for i, ln in enumerate([q for q in all_lines if q["section"] == sec]):
                w.writerow([sec, i, "line", "host", "", ln["text"], "", f"{ln['start']:.3f}", f"{ln['end']:.3f}", ""])
    # absolute offsets in the joined file (finish.py join: SECTION_GAP of room tone between sections)
    off, t = {}, 0.0
    for sec in SECTIONS:
        off[sec] = t
        t += secs[sec] + SECTION_GAP
    total = t - SECTION_GAP
    json.dump(dict(offsets=off, total=total), open(OUT / "offsets.json", "w"), indent=1)

    # insertion log
    with open(OUT / f"insertions_{VERSION}.csv", "w", newline="") as f:
        cols = ["section", "kind", "after_line", "before_line", "existing_gap_s", "target_gap_s", "inserted_s",
                "removed_s", "at_s_section", "at_s_full", "clip", "removed_text", "note"]
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for m in log:
            w.writerow({c: m.get(c, "") for c in cols} | {
                "at_s_section": m.get("at_s", ""),
                "at_s_full": round(off[m["section"]] + m["at_s"], 3) if m.get("at_s", "") != "" else ""})

    # timings: every spoken line + a row for every pause (MID-ROLL, scripted, inserted)
    ab = sorted([dict(q, s=q["start"] + off[q["section"]], e=q["end"] + off[q["section"]]) for q in all_lines],
                key=lambda q: q["s"])
    ins_by_after = {}
    for m in log:
        if m.get("inserted_s") and m["kind"] in ("pause", "hook", "prepend"):
            ins_by_after.setdefault((m["section"], m["after_line"]), []).append(m)
    pm = {(m["section"], t): v for m in log for t, v in m.get("pm", [])}
    out_rows = []
    p0 = [m for m in log if m["kind"] == "prepend" and m["section"] == ab[0]["section"]]
    if p0:
        out_rows.append(dict(kind="pause_inserted", section=ab[0]["section"], line="before: " + ab[0]["text"],
                             start_s="0.000", end_s=f"{ab[0]['s']:.3f}", duration_s=f"{ab[0]['s']:.3f}",
                             inserted_s=p0[0]["inserted_s"], source=p0[0]["note"]))
    for i, q in enumerate(ab):
        out_rows.append(dict(kind="line", section=q["section"], line=q["text"], start_s=f"{q['s']:.3f}",
                             end_s=f"{q['e']:.3f}", duration_s=f"{q['e'] - q['s']:.3f}", source=q["src"]))
        nx = ab[i + 1] if i + 1 < len(ab) else None
        if nx is None:
            continue
        gap = nx["s"] - q["e"]
        midroll = (q["src"].startswith(f"new {MIDROLL_AFTER.get(q['section'], '-')} ")
                   and nx["section"] != q["section"])
        ins = [m for m in ins_by_after.get((q["section"], q["text"]), []) if m["kind"] == "pause"]
        pre = [m for m in log if m["kind"] == "prepend" and nx["section"] == m["section"] and nx["text"] == m["before_line"]]
        hk = pm.get((q["section"], q["text"]))
        if hk is not None:
            ins = ins + [dict(inserted_s=hk, note="pause-map item around a hook clip (room tone set so the gap is 2.5 s)",
                              kind="hook")]
        if midroll or q["scripted"] or ins or pre:
            kind = "midroll" if midroll else ("pause_inserted" if ins or pre else "pause_scripted")
            out_rows.append(dict(kind=kind, section=q["section"], line=f"after: {q['text']}",
                                 start_s=f"{q['e']:.3f}", end_s=f"{nx['s']:.3f}", duration_s=f"{gap:.3f}",
                                 scripted_s=q["scripted"] or (2.0 if midroll else ""),
                                 inserted_s=round(sum(m["inserted_s"] for m in ins + pre), 3) or "",
                                 source="MID-ROLL (2 s scripted pause + section gap)" if midroll else
                                 "; ".join(m.get("note") or m["kind"] for m in ins + pre)))
    with open(OUT / f"timings_{VERSION}.csv", "w", newline="") as f:
        cols = ["kind", "section", "line", "start_s", "end_s", "duration_s", "scripted_s", "inserted_s", "source"]
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in out_rows:
            w.writerow({c: r.get(c, "") for c in cols})
    with open(OUT / "untouched_check.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["section", "line", "v1_start_s", "v2_start_s", "identical_samples", "sha1_16bit"])
        for q in all_lines:
            if q["orig"]:
                w.writerow([q["section"], q["text"], f"{q['orig'][0]:.3f}", f"{q['start']:.3f}", q["identical"], q["sha1"]])
    n_id = sum(1 for q in all_lines if q["orig"] and q["identical"])
    print(f"total {total:.2f} s; {n_id} kept v1 lines bit-identical; {sum(1 for q in all_lines if not q['orig'])} new lines")
    if VERSION in PREV:
        vs_prev(all_lines, PREV[VERSION])


def vs_prev(all_lines, prev):
    """Every line of the previous version (v1 audio and hook clips) that this version keeps unchanged must be
    sample-identical to it (+-50 ms; a word-cut line is compared piecewise by the v1 check above).
    Writes untouched_vs_<prev>.csv."""
    V2 = HERE / f"full_{prev}"
    v2 = [r for r in csv.DictReader(open(V2 / "tts_lines.csv", newline=""))]
    mine = {}
    for q in all_lines:
        mine.setdefault((q["section"], q["text"]), []).append(q)
    rows, n_same, cache = [], 0, {}
    for r in v2:
        sec = r["section"]
        if sec not in cache:
            cache[sec] = (read(V2 / f"{sec}.wav"), read(OUT / f"{sec}.wav"))
        x2, x3 = cache[sec]
        hit = mine.get((sec, r["text"]))
        if not hit:
            rows.append([sec, r["text"], r["start"], "", "removed or changed in " + VERSION])
            continue
        q = hit.pop(0)
        a2, b2 = int(round((float(r["start"]) - 0.05) * SR)), int(round((float(r["end"]) + 0.05) * SR))
        a3 = int(round((q["start"] - 0.05) * SR))
        same = np.array_equal(x2[a2:b2], x3[a3:a3 + (b2 - a2)])
        n_same += same
        rows.append([sec, r["text"], r["start"], f"{q['start']:.3f}", same])
        assert same, (f"{VERSION} differs from {prev}", sec, r["text"])
    with open(OUT / f"untouched_vs_{prev}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["section", "line", f"{prev}_start_s", f"{VERSION}_start_s", f"identical_samples_vs_{prev}"])
        w.writerows(rows)
    print(f"vs {prev}: {n_same} of {len(v2)} {prev} lines sample-identical in {VERSION}; "
          f"{sum(1 for r in rows if r[3] == '')} removed/changed: " + "; ".join(r[1][:50] for r in rows if r[3] == ""))


if __name__ == "__main__":
    main()
