"""Pick one finished take per NEW line (node22 python) and write takes.json for build_shorts.py.

Rule (as the episode's A+ choice, build.py / full.py): only takes whose words match the line (check_new.py); among
those the lowest cost on pitch (median f0 near the narrator's 103 Hz), pace (near 175 wpm after tempo), pitch
movement (spread near A's 3.2 st) and a rising end on a statement. The chosen take is copied here as <id>.wav
(24 kHz mono, finished: tempo + fx); its Whisper word times become the caption times.
    python pick_new.py [id=seed ...]     (an explicit seed overrides the choice)
"""
import json
import shutil
import sys
from pathlib import Path

import new_lines as N

HERE = Path(__file__).resolve().parent


def cost(p):
    return (abs(p["f0_med"] - N.NARRATOR_F0) / 6 + abs(p["wpm"] - N.A_TARGET) / 20 + max(0.0, p["end_lift_st"]) * 0.6
            + abs(p["f0_spread_st"] - 3.2) * 0.3)


def main():
    force = dict(a.split("=") for a in sys.argv[1:])
    out, report = {}, []
    for lid, text, tts, _ in N.LINES:
        cands = []
        for pj in sorted((N.TAKES / lid).glob("s*_fin.pros.json")):
            aj = pj.with_name(pj.name.replace(".pros.json", ".asr.json"))
            if not aj.exists():
                continue
            p, a = json.loads(pj.read_text()), json.loads(aj.read_text())
            seed = pj.name.split("_")[0][1:]
            cands.append((a["n_diff"], cost(p), seed, p, a))
        if not cands:
            print(lid, "no takes")
            continue
        cands.sort(key=lambda c: (c[0] > 0, c[1]))
        pick = next((c for c in cands if c[2] == force.get(lid)), cands[0])
        nd, c, seed, p, a = pick
        src = N.TAKES / lid / f"s{seed}_fin.wav"
        shutil.copy(src, HERE / f"{lid}.wav")
        out[lid] = {"file": f"{lid}.wav", "take": f"s{seed}", "dur": p["dur"], "heard": a["heard"],
                    "words": [{"s": w["s"], "e": w["e"]} for w in a["words"]], "wpm": p["wpm"], "f0_med": p["f0_med"],
                    "f0_spread_st": p["f0_spread_st"], "end_lift_st": p["end_lift_st"], "tempo": p["tempo"],
                    "exact_takes": sum(1 for x in cands if x[0] == 0), "takes": len(cands)}
        report.append(f"{lid}: s{seed} {'exact' if nd == 0 else 'DIFF ' + '; '.join(a['diff'])}  {p['dur']:.2f} s  {p['wpm']:.0f} wpm  "
                      f"f0 {p['f0_med']:.0f} Hz  spread {p['f0_spread_st']:.1f} st  end {p['end_lift_st']:+.1f}  "
                      f"({out[lid]['exact_takes']}/{len(cands)} exact)  heard: {a['heard']}")
    (HERE / "takes.json").write_text(json.dumps(out, indent=1) + "\n")
    print("\n".join(report))


if __name__ == "__main__":
    main()
