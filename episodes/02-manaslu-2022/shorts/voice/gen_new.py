"""Takes for the Shorts' NEW lines (chatterbox env, GPU): Chatterbox voice transfer from the synthetic Kokoro am_onyx
reference (the episode's lines.REF; refuses to run without it, so it can never fall back to the creator's clone).
    sbatch gen_new.slurm [ids]
"""
import json
import sys
import time

sys.path.insert(0, "/data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/tools")
sys.path.insert(0, "/data/gpfs/projects/punim0401/Arpan/da-std/decision_altitude/episodes/02-manaslu-2022/voice")
import lines as L  # noqa: E402
import new_lines as N  # noqa: E402


def main():
    only = set(sys.argv[1].split()) if len(sys.argv) > 1 and sys.argv[1] else None
    if not L.REF.is_file() or "ref_am_onyx" not in L.REF.name:
        sys.exit(f"refusing: reference {L.REF} missing or not the Kokoro am_onyx clip")
    from tts import ChatterboxVoice, edge_trim, fade, write_wav  # noqa: E402
    voice = ChatterboxVoice({"engine": "chatterbox", "ref": str(L.REF), "exaggeration": 0.66, "cfg_weight": 0.25,
                             "temperature": 0.75, "tempo": 1.0}, "auto")
    sr, t0 = voice.sr, time.time()
    for lid, text, tts, deliv in N.LINES:
        if only and lid not in only:
            continue
        inp = tts or L.tts_text(text)
        e, c, t = N.PARAMS[deliv]
        d = N.TAKES / lid
        d.mkdir(parents=True, exist_ok=True)
        for seed in N.SEEDS:
            out = d / f"s{seed}.wav"
            if out.exists():
                continue
            wav = voice.generate(inp, seed, params={"exaggeration": e, "cfg_weight": c, "temperature": t})
            wav, _, _ = edge_trim(wav, sr)
            wav = fade(wav, sr)
            write_wav(out, wav, sr)
            out.with_suffix(".json").write_text(json.dumps({"id": lid, "seed": seed, "text": text, "tts_text": inp,
                                                            "delivery": deliv, "exaggeration": e, "cfg_weight": c,
                                                            "temperature": t, "sr": sr, "ref": str(L.REF)}, indent=1))
            print(lid, seed, f"{wav.numel() / sr:.2f}s", inp, flush=True)
    print(f"done in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
