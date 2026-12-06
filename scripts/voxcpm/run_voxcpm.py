"""VoxCPM2 tests.
  design : make 3 synthetic narrator voices from a text description (no reference audio) -> refs_vox/design_N.wav
  lines  : render a lines file with a reference wav -> out/vox/<name>/<line>.wav and out/vox/ALL_vox_<name>.wav
Usage:
  python run_voxcpm.py design
  python run_voxcpm.py lines NAME REF_WAV [--style "(calm, serious documentary narration)"] [--seed 3007]
         [--cfg 2.0] [--steps 10] [--prompt-text "transcript of REF_WAV"] [--lines test_lines.txt] [--only c01,c02]
  --prompt-text switches on "ultimate cloning" (reference audio + its transcript as a continuation prompt).
"""
import argparse, pathlib, random, time
import numpy as np, soundfile as sf, torch
from voxcpm import VoxCPM

HERE = pathlib.Path(__file__).parent
DESC = "(A calm, warm, serious middle-aged male documentary narrator. Low-mid pitch, measured pace, clear diction, quietly expressive, never theatrical)"
REF_TEXT = ("The river had been rising for three days. Nobody in the village could remember a flood like it. "
            "Some families packed what they could carry and walked to the hills. Others stayed, and watched the water, "
            "and waited. By the fourth morning, the choice was no longer theirs to make.")

ap = argparse.ArgumentParser(); ap.add_argument("mode"); ap.add_argument("name", nargs="?"); ap.add_argument("ref", nargs="?")
ap.add_argument("--style", default=""); ap.add_argument("--seed", type=int, default=3007)
ap.add_argument("--cfg", type=float, default=2.0); ap.add_argument("--steps", type=int, default=10)
ap.add_argument("--prompt-text", default=None); ap.add_argument("--lines", default=str(HERE / "test_lines.txt"))
ap.add_argument("--only", default=None)
a = ap.parse_args()
model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
sr = model.tts_model.sample_rate

def seed(s):
    random.seed(s); np.random.seed(s); torch.manual_seed(s)

if a.mode == "design_hi":
    # one synthetic Hindi narrator reference from a description (no reference audio); NAME = output stem
    desc = "(A calm, warm, serious middle-aged Indian male documentary narrator speaking Hindi. Low-mid pitch, measured pace, clear diction, quietly expressive)"
    text_hi = ("नदी तीन दिनों से लगातार बढ़ रही थी। गाँव में किसी को ऐसी बाढ़ याद नहीं थी। कुछ परिवार जो उठा सकते थे, "
               "लेकर पहाड़ियों की ओर चल पड़े। बाकी वहीं रुके, पानी को देखते रहे, और इंतज़ार करते रहे। "
               "चौथी सुबह तक, फ़ैसला उनके हाथ में नहीं रहा।")
    if a.style:                                   # --style overrides the description; --seed sets how many voices (seeds 101..)
        desc = a.style
    d = HERE / "refs_vox"; d.mkdir(exist_ok=True)
    seeds = [11, 22] if not a.style else [100 + k for k in range(1, a.seed + 1)]
    for i, s in enumerate(seeds, 1):
        seed(s)
        wav = model.generate(text=desc + text_hi, cfg_value=2.0, inference_timesteps=10)
        sf.write(d / f"{a.name}_{i}.wav", wav, sr); print("design_hi", i, f"{len(wav)/sr:.1f}s", flush=True)
elif a.mode == "design":
    d = HERE / "refs_vox"; d.mkdir(exist_ok=True)
    for i, s in enumerate([11, 22, 33], 1):
        seed(s)
        wav = model.generate(text=DESC + REF_TEXT, cfg_value=2.0, inference_timesteps=10)
        sf.write(d / f"design_{i}.wav", wav, sr); print("design", i, f"{len(wav)/sr:.1f}s", flush=True)
else:
    lines = [l.split("|", 1) for l in pathlib.Path(a.lines).read_text(encoding="utf-8-sig").splitlines() if l and not l.startswith("#")]
    if a.only:
        keep = set(a.only.split(",")); lines = [l for l in lines if l[0] in keep]
    out = HERE / "out" / "vox" / a.name; out.mkdir(parents=True, exist_ok=True)
    parts = []
    for lid, text in lines:
        f = out / f"{lid}.wav"
        if not f.exists():
            seed(a.seed); t0 = time.time()
            kw = dict(text=a.style + text, reference_wav_path=a.ref, cfg_value=a.cfg, inference_timesteps=a.steps)
            if a.prompt_text:
                kw.update(prompt_wav_path=a.ref, prompt_text=a.prompt_text)
            wav = model.generate(**kw)
            sf.write(f, wav, sr); print(lid, f"{time.time()-t0:.0f}s", flush=True)
        w, _ = sf.read(f); parts += [w, np.zeros(int(0.6 * sr))]
    sf.write(HERE / "out" / "vox" / f"ALL_vox_{a.name}.wav", np.concatenate(parts), sr)
