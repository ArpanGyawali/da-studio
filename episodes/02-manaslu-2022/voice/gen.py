"""Generate pilot takes, one TTS call per line and seed (chatterbox env, GPU). Imports wap-studio's tools/tts.py
read-only (ChatterboxVoice, edge_trim, fade, write_wav); writes only under BULK/takes/.

    sbatch gen.slurm A            # every pilot line, every seed of its take list (lines.seeds_for)
    sbatch gen.slurm B "a11 t23" 1   # round 1 = six new seeds for just these lines

Voice: Chatterbox voice transfer from the synthetic Kokoro am_onyx reference (lines.REF). The run refuses to
start if the reference is missing, because tts.py would otherwise fall back to the creator's clone.
Takes are raw (no tempo): build.py applies the variant's tempo, so pace can be set per line after measuring.
"""
import json
import sys
import time

sys.path.insert(0, "/data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/tools")
import lines as L  # noqa: E402


def main():
    v = sys.argv[1]
    only = set(sys.argv[2].split()) if len(sys.argv) > 2 and sys.argv[2] not in ("", "-") else None
    rnd = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    if not L.REF.is_file() or L.REF.parent.name != "refs" or "ref_am_onyx" not in L.REF.name:
        sys.exit(f"refusing: reference {L.REF} missing or not the Kokoro am_onyx clip")
    from tts import ChatterboxVoice, edge_trim, fade, write_wav  # noqa: E402
    spec = {"engine": "chatterbox", "ref": str(L.REF), "exaggeration": 0.66, "cfg_weight": 0.25,
            "temperature": 0.75, "tempo": 1.0}
    voice = ChatterboxVoice(spec, "auto")
    sr = voice.sr
    t0, n = time.time(), 0
    rows = {"N": L.names_rows, "N2": L.names_v2_rows}.get(v, L.all_rows if v == "AP" else L.pilot_rows)()
    for r in rows:
        if "WEF" in r["cues"] or (only and r["id"] not in only):
            continue
        p = L.params(r, "A" if v in ("N", "N2") else v)
        d = L.BULK / "takes" / v / r["id"]
        d.mkdir(parents=True, exist_ok=True)
        text = r.get("tts") or L.TTS_OVERRIDE.get(r["id"]) or L.tts_text(r["text"], r.get("raw", False))
        for seed in (L.seeds_for(r, rnd)[:4] if v in ("N", "N2") else L.seeds_for(r, rnd)):
            out = d / f"s{seed}.wav"
            if out.exists():
                continue
            g = {k: p[k] for k in ("exaggeration", "cfg_weight", "temperature")}
            wav = voice.generate(text, seed, params=g)
            raw = wav.numel() / sr
            wav, head, tail = edge_trim(wav, sr)
            wav = fade(wav, sr)
            write_wav(out, wav, sr)
            meta = {"id": r["id"], "variant": v, "seed": seed, "round": rnd, "text": r["text"], "tts_text": text,
                    **g, "target_wpm": p["target_wpm"], "delivery": p["delivery"], "raw_s": round(raw, 3),
                    "sr": sr, "ref": str(L.REF)}
            out.with_suffix(".json").write_text(json.dumps(meta, indent=1))
            n += 1
            print(f"{v} {r['id']} s{seed} {wav.numel() / sr:5.2f}s  {p['delivery']}  {text[:60]}", flush=True)
    print(f"{n} takes in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
