"""v7 (5 Nov 2026): replace only line 148 of the Hindi dub (the closing teaser now names Manaslu, not Lukla).

The phrase takes of the v6 dub were cleaned off punim0406 after it was finished, so assemble_full.py cannot rebuild
the whole dub; this script edits the assembled dialogue timeline in place instead:
  * phrases 1 and 3 of line 148 ("Decision Altitude पर अगली बार:" / "सब्सक्राइब कीजिए, ताकि ...") are the v6 audio,
    cut sample-exact out of DATA/lines/L148.wav (positions from plan_full.json);
  * phrase 2 is a new take (Chatterbox Multilingual "hi", the hm_psi reference rebuilt with pilot/make_ref.py from
    Kokoro renders whose phoneme durations match the originals frame for frame), picked from 10 seeds by the same
    take QC as assemble_full.py, then trim -> atempo -> level -> fade as assemble_full.py does;
  * the line starts on the English start (962.68 s); pauses at their minimum (x 0.30 s, s 0.36 s); the stretch is put
    on phrase 2 only so the reused phrases stay identical; it must end <= the window end (970.98 s, 0.8 s before
    "There's one last thing worth remembering");
  * the timeline is room tone (seed 11, as assemble_full.py) + lines: inside the line's region the samples are
    rebuilt as room tone + the new line; every sample outside it is left untouched (checked).
Writes DATA/lines/L148.wav (old one -> DATA/backup/L148_v6.wav), DATA/dub_hi_dialog_24k.wav (old one ->
DATA/backup/dub_hi_dialog_24k_v6.wav) and the line-148 entry of plan_full.json.
    PY=/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python; $PY splice_l148_v7.py <take file>
"""
import json, shutil, sys
from pathlib import Path
import numpy as np, soundfile as sf
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H)); sys.path.insert(0, str(H.parent / "pilot"))
from common import DATA, EP, MIXV, lines_hi, windows, tts_text
from alib import trim, level, fade, room_tone
from assemble_full import atempo, take_qc

SR = 24000
TAKE = sys.argv[1] if len(sys.argv) > 1 else "PICK"
N = 148
plan = json.load(open(H / "plan_full.json"))
old = plan[str(N)]
W = {w["n"]: w for w in windows()}[N]
text, note = lines_hi()[N - 1]
P2 = text.split(": ", 1)[1].split("। ", 1)[0] + "।"
assert text == f"{old['phrases'][0]['text']} {P2} {old['phrases'][2]['text']}", text

L_old, sr = sf.read(DATA / "lines/L148.wav", dtype="float32"); assert sr == SR
def cut(ph):
    a = int(round((ph["start"] - old["start"]) * SR)); return L_old[a:a + int(round(ph["dur"] * SR))]
p1, p3 = cut(old["phrases"][0]), cut(old["phrases"][2])

cache = json.load(open(DATA / "asr/cache.json"))
x, sr = sf.read(DATA / "takes" / TAKE, dtype="float32"); assert sr == SR
qc = take_qc(TAKE, tts_text(P2), cache[TAKE])
assert not qc["flags"], qc
g1, g2 = 0.30, 0.36                       # GAPS minimum for x (colon) and s (sentence end)
start, win_end = W["start"], W["win_end"]
budget = win_end - 0.02 - start - len(p1) / SR - g1 - g2 - len(p3) / SR
t = trim(x, SR)
f = max(1.0, len(t) / SR / budget)
assert f <= 1.08, f"phrase 2 would need x{f:.3f}"
y = atempo(t, f); y, _ = level(y, SR); y = fade(y, SR)
parts = [p1, np.zeros(int(round(g1 * SR)), np.float32), y, np.zeros(int(round(g2 * SR)), np.float32), p3]
line = np.concatenate(parts).astype(np.float32)
end = start + len(line) / SR
assert end <= win_end + 1e-6, end

# --- the timeline: rebuild only [a, b) = the old line's span, extended to the new one
tl_old, sr = sf.read(DATA / "dub_hi_dialog_24k.wav", dtype="float32"); assert sr == SR
n_total = len(tl_old)
rt = room_tone(n_total, SR, -60.0, seed=11)
a = int(round(start * SR)); b = a + max(len(L_old), len(line))
# sanity: the old samples in the region are exactly room tone + the old line (after 16-bit quantisation)
q = lambda v: np.clip(np.round(v * 32767), -32768, 32767) / 32767
ref = rt[a:b].copy(); ref[:len(L_old)] += L_old
recon_err = float(np.max(np.abs(q(ref) - tl_old[a:b])))
new = rt[a:b].copy(); new[:len(line)] += line
tl = tl_old.copy(); tl[a:b] = new
shutil.copy(DATA / "lines/L148.wav", DATA / "backup/L148_v6.wav") if not (DATA / "backup/L148_v6.wav").exists() else None
shutil.copy(DATA / "dub_hi_dialog_24k.wav", DATA / "backup/dub_hi_dialog_24k_v6.wav") if not (DATA / "backup/dub_hi_dialog_24k_v6.wav").exists() else None
sf.write(DATA / "lines/L148.wav", line, SR, subtype="PCM_16")
sf.write(DATA / "dub_hi_dialog_24k.wav", tl, SR, subtype="PCM_16")
chk, _ = sf.read(DATA / "dub_hi_dialog_24k.wav", dtype="int16")
ref16, _ = sf.read(DATA / "backup/dub_hi_dialog_24k_v6.wav", dtype="int16")
d = np.nonzero(chk != ref16)[0]
print(f"line 148: start {start:.3f} end {end:.3f} (window end {win_end:.3f}, {win_end - end:.3f} s spare); phrase 2 x{f:.3f}; "
      f"old-region reconstruction max err {recon_err:.2e}; timeline differs only {d[0] / SR:.3f}-{d[-1] / SR:.3f} s")

rows = []
pos = start
for i, (ph, dur, g) in enumerate([(old["phrases"][0], len(p1) / SR, g1), (None, len(y) / SR, g2), (old["phrases"][2], len(p3) / SR, 0.0)]):
    if ph is None:
        ph = dict(i=1, text=P2, tag="NARR", take=TAKE, seed=int(TAKE.split("_s")[1].split(".")[0]), cer=qc["cer"], hyp=qc["hyp"], stretch=round(f, 3))
    rows.append(dict(ph, i=i, start=round(pos, 3), dur=round(dur, 3), gap_after=round(g, 3)))
    pos += dur + g
plan[str(N)] = dict(old, text=text, english=W["english"], eng_end=W["eng_end"], win_end=W["win_end"], end=round(end, 3),
                    stretch=round(f, 3), gap_scale=0.0, slack=round(win_end - end, 3), status="ok",
                    notes=["v7 (5 Nov 2026): phrase 2 replaced (Manaslu); phrases 1 and 3 are the v6 audio; splice_l148_v7.py"],
                    phrases=rows)
json.dump(plan, open(H / "plan_full.json", "w"), ensure_ascii=False, indent=1)
