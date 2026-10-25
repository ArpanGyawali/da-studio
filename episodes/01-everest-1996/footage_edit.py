#!/usr/bin/env python3
"""Cut, retime and grade the Episode 01 stock footage (Pexels) into the channel look.

One grade for every clip (`grade()`), with per-clip exposure / saturation / temperature
tweaks in CLIPS. Sources in clips/ are read-only: this script only reads them.

    python footage_edit.py                    # render every clip (skips existing; FORCE=1 redoes)
    python footage_edit.py trial_trail ...    # only these clips
    python footage_edit.py --stills [names]   # before/after test stills to $TEST_DIR (no video)
    python footage_edit.py --label            # burn the Remotion label overlays into <name>_labelled.mp4
    python footage_edit.py --previews         # still JPGs into visuals/previews/footage_<name>.jpg

Outputs: renders/01-everest-1996/footage/<name>.mp4 (1920x1080 or 1080x1920, 30 fps,
H.264 CRF 18, yuv420p, no audio). Heavy: run it in a Slurm CPU job (footage_edit.slurm).
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
SRC_DIR = HERE / "clips"
OUT = REPO / "renders" / "01-everest-1996" / "footage"
OVERLAYS = REPO / "renders" / "01-everest-1996"
PREVIEWS = HERE / "visuals" / "previews"
FFMPEG = os.environ.get(
    "FFMPEG",
    "/data/gpfs/projects/punim0406/anaconda3/envs/node22/lib/python3.11/site-packages/"
    "imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2",
)
THREADS = os.environ.get("OMP_NUM_THREADS", "8")


# ---------------------------------------------------------------------------
# The channel grade: dark, cold, muted. Night navy shadows, ice-white highlights.
# ---------------------------------------------------------------------------
def grade(
    ev: float = -0.8,  # exposure in stops (negative = darker)
    sat: float = 0.78,  # 1 = untouched; 0.7-0.85 = 15-30 % desaturated
    temp: int = 8200,  # colortemperature target (6500 neutral, higher = cooler)
    teal: float = 1.0,  # strength of the teal shadow / blue highlight push
    contrast: str = "normal",  # "normal" | "storm" (harder, darker highs)
    vignette: float = 0.42,  # vignette angle (radians); 0 = off
    pre: str = "",  # clip-specific fix before the grade (e.g. lift an underexposed clip)
) -> str:
    curves = {
        # Blacks lifted to ~2.5 % then the toe crushed back, gentle S, highlights capped
        # below pure white so snow reads as ice, not paper.
        "normal": "0/0.025 0.07/0.04 0.3/0.26 0.55/0.53 0.8/0.79 1/0.93",
        "storm": "0/0.02 0.08/0.035 0.3/0.22 0.55/0.47 0.8/0.72 1/0.86",
    }[contrast]
    t = teal
    parts = [
        pre,
        "format=gbrpf32le",
        f"exposure=exposure={ev}:black=0",
        "format=gbrp16le",
        f"colortemperature=temperature={temp}:pl=0.6",
        f"colorbalance=rs={-0.035 * t:.3f}:gs={0.008 * t:.3f}:bs={0.045 * t:.3f}"
        f":rm={-0.012 * t:.3f}:bm={0.015 * t:.3f}"
        f":rh={-0.015 * t:.3f}:bh={0.02 * t:.3f}:pl=1",
        f"curves=master='{curves}'",
        f"eq=saturation={sat}",
        f"vignette=angle={vignette}:mode=forward" if vignette else "",
    ]
    return ",".join(p for p in parts if p)


def retime(speed: float, src_fps: float, interp: str) -> str:
    """Slow by `speed` (1 = real time) and conform to 30 fps without stutter."""
    parts = []
    if speed != 1:
        parts.append(f"setpts={speed}*PTS")
    eff = src_fps / speed
    if abs(eff - 30) < 0.05 or interp == "drop":
        parts.append("fps=30")  # 29.97 -> 30: one repeated frame every ~33 s; or a speed-up
    elif interp == "mci":
        parts.append(
            "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none"
        )
    else:
        parts.append("framerate=fps=30:interp_start=0:interp_end=255")
    return ",".join(parts)


HQ = "flags=lanczos+accurate_rnd+full_chroma_int"
TO_1080 = f"scale=1920:1080:{HQ}"
# 720p compilations: light denoise, lanczos up, mild sharpen.
UP720 = f"hqdn3d=1:1:3:3,{TO_1080},unsharp=5:5:0.5:5:5:0"

# name: source, in point (s), source span (s), slow-down factor, source fps, interpolation,
# geometry (before retime, so motion interpolation runs at 1080p), grade tweaks.
CLIPS: dict[str, dict] = {
    "trial_establish": dict(
        src="mountain trial.mp4", ss=12.5, t=10.0, speed=1, fps=29.97, interp="none",
        geo=TO_1080, g=dict(ev=-0.9, sat=0.74, temp=8200),
    ),
    "trial_trail": dict(
        src="mountain trial.mp4", ss=3.0, t=6.0, speed=1, fps=29.97, interp="none",
        geo=TO_1080, g=dict(ev=-0.85, sat=0.74, temp=8200),
    ),
    "trekkers_queue": dict(
        src="mountain trekkers.mp4", ss=3.6, t=9.4, speed=1, fps=25, interp="mci",
        geo=TO_1080,
        # Underexposed source: lift the mids first (keeps blacks), then grade cold dawn.
        g=dict(ev=-0.1, sat=0.8, temp=9000, teal=1.1,
               pre="curves=master='0/0 0.08/0.13 0.25/0.42 0.5/0.7 0.75/0.88 1/1'"),
    ),
    "trekkers_setout": dict(
        # Alternative: slow 1.25x punch-in on the line moving off (right two thirds).
        src="mountain trekkers.mp4", ss=8.0, t=5.0, speed=1, fps=25, interp="mci",
        geo=f"crop=2048:1152:420:120,{TO_1080}",
        g=dict(ev=-0.1, sat=0.8, temp=9000, teal=1.1,
               pre="curves=master='0/0 0.08/0.13 0.25/0.42 0.5/0.7 0.75/0.88 1/1'"),
    ),
    "amadablam_clouds": dict(
        src="everest timelapse.mp4", ss=0, t=8.0, speed=1.5, fps=25, interp="mci",
        geo="", g=dict(ev=-0.6, sat=0.62, temp=8600, contrast="storm", vignette=0.5),
    ),
    "flags_slowmo": dict(
        # 3834x2160 -> exact 16:9 (3834x2157) -> 1080p; 60 fps at half speed = 30 fps.
        src="prayers flag.mp4", ss=0, t=5.03, speed=2, fps=60, interp="none",
        geo=f"crop=3834:2157:0:1,{TO_1080}", g=dict(ev=-0.8, sat=0.72, temp=8000),
    ),
    "porters_close": dict(
        src="mountain porters.mp4", ss=0, t=4.8, speed=1, fps=25, interp="mci",
        geo=f"{TO_1080},unsharp=5:5:0.45:5:5:0", g=dict(ev=-0.4, sat=0.82, temp=7400, teal=0.5),
    ),
    "plane_approach": dict(
        src="plane.mp4", ss=9.0, t=9.5, speed=1, fps=29.97, interp="none",
        geo="", g=dict(ev=-0.55, sat=0.62, temp=8400, contrast="storm", vignette=0.5),
    ),
    "map_hands": dict(
        src="paper map.mp4", ss=0.5, t=5.0, speed=1, fps=23.976, interp="mci",
        geo="",
        # Bright dappled sun: pull the highlights down hard, keep skin warm-ish.
        g=dict(ev=-0.45, sat=0.8, temp=7300, teal=0.5, vignette=0.55,
               pre="curves=master='0/0 0.4/0.42 0.7/0.66 1/0.84'"),
    ),
    "summit_ridge": dict(
        src="summit.mp4", ss=0.3, t=6.2, speed=1.25, fps=29, interp="mci",
        geo=TO_1080, g=dict(ev=-0.9, sat=0.65, temp=8800, contrast="storm"),
    ),
    "heli_airborne": dict(
        # Only the first ~3 s: the registration becomes legible after that.
        src="helicoptor.mp4", ss=0.0, t=3.0, speed=1.5, fps=30, interp="mci",
        # Top-left 62.5 % crop: drops the tents/camp at bottom-left and the green slope.
        geo=f"crop=2400:1350:0:0,{TO_1080}", g=dict(ev=-0.8, sat=0.7, temp=8400),
    ),
    "blizzard_whiteout": dict(
        # Replacement blizzard.mp4 (heavy snowfall, flat grey sky): 1.2x for driving snow,
        # pushed down to a dusk whiteout (deep blue-grey).
        src="blizzard.mp4", ss=0, t=9.6, speed=round(1 / 1.2, 4), fps=30, interp="drop",
        geo=TO_1080, snow_screen=0.5,  # flake matte screened back over the dark plate
        g=dict(ev=-1.25, sat=0.6, temp=11000, teal=1.8, contrast="storm", vignette=0.6),
    ),
    "blizzard_overlay": dict(
        # Compositing layer: flakes white on pure black, loop point crossfaded (see overlay()).
        src="blizzard.mp4", ss=0, t=9.6, speed=1, fps=30, interp="none",
        geo=TO_1080, overlay=True, xfade=0.8, g={},
    ),
    # ---- Second batch (creator's new Pexels clips, incl. 720p compilations) ----
    "headlamp_night": dict(
        # Night departure: blurred headlamps and gear; 0-4 s skipped (a lit, smiling face).
        src="headlight.mp4", ss=4.5, t=9.0, speed=1, fps=24, interp="mci",
        geo=TO_1080, g=dict(ev=-0.3, sat=0.6, temp=9000),
    ),
    "clouds_peak_storm": dict(
        # Cloud boiling over a snow peak; 61 % window around the summit (conifer forest below cut out).
        src="snow_blowing.mp4", ss=0, t=12.4, speed=1, fps=23.976, interp="mci",
        geo=f"crop=2489:1400:803:280,{TO_1080}",
        g=dict(ev=-0.7, sat=0.6, temp=9000, contrast="storm", vignette=0.5),
    ),
    "storm_clouds_dark": dict(
        # Already near-monochrome and dark; only the first 9 s (it then fades to black).
        src="dark_timelapse.mp4", ss=0, t=9.0, speed=1, fps=24, interp="mci",
        geo=TO_1080, g=dict(ev=0.1, sat=0.9, temp=8600, teal=1.2),
    ),
    "backpack_approach": dict(
        # From behind only; 59.94 fps at half speed = 2x slow motion.
        src="backpack.mp4", ss=0, t=5.0, speed=2, fps=59.94, interp="none",
        geo=TO_1080, g=dict(ev=-0.5, sat=0.72, temp=8400),
    ),
    "tent_frost_wind": dict(
        # 768x432 source: denoise + lanczos 2.5x + sharpen; use short and small in the edit.
        src="tent_wind.mp4", ss=0, t=4.9, speed=1, fps=25.1, interp="mci",
        geo=f"hqdn3d=1.5:1.5:3:3,{TO_1080},unsharp=5:5:0.6:5:5:0",
        g=dict(ev=-0.9, sat=0.7, temp=9000, vignette=0.55),
    ),
    "boudhanath_stupa": dict(
        # Top 62 % crop: stupa and flags only, plaza crowd (identifiable faces) cut out.
        src="bouddhanath stupa.mp4", ss=5.0, t=8.0, speed=1, fps=30, interp="none",
        geo=f"crop=2382:1340:729:0,{TO_1080}", g=dict(ev=-0.6, sat=0.8, temp=7600, teal=0.6),
    ),
    "iceaxe_silhouette": dict(
        src="crampons and frost ice and more.mp4", ss=1.2, t=4.1, speed=1, fps=25, interp="mci",
        geo=UP720, g=dict(ev=-0.5, sat=0.7, temp=8600),
    ),
    "icicles_macro": dict(
        src="crampons and frost ice and more.mp4", ss=5.6, t=2.5, speed=1.5, fps=25, interp="mci",
        geo=UP720, g=dict(ev=-0.8, sat=0.7, temp=9200),
    ),
    "crampons_fixedrope": dict(
        src="globe and crampons and more useful.mp4", ss=4.85, t=1.6, speed=2, fps=25,
        interp="mci", geo=UP720, g=dict(ev=-0.8, sat=0.7, temp=8600),
    ),
    "summit_alpenglow": dict(
        # Golden first light on a summit (Karakoram, not Everest: never name it).
        src="globe and crampons and more useful.mp4", ss=7.65, t=5.6, speed=1.25, fps=25,
        interp="mci", geo=UP720, g=dict(ev=-0.6, sat=0.75, temp=7200, teal=0.6),
    ),
    "milkyway_camp": dict(
        # Milky Way over a peak with a few lit tents; blend-retimed (minterpolate smears stars).
        src="mily_way and more.mp4", ss=0, t=4.3, speed=1, fps=25, interp="blend",
        geo=UP720, g=dict(ev=-0.4, sat=0.7, temp=8800),
    ),
    "lukla_vertical_short": dict(
        src="lukla airport.mp4", ss=22.0, t=13.5, speed=1, fps=29.97, interp="none",
        geo="", vertical=True, g=dict(ev=-0.8, sat=0.74, temp=8200),
    ),
    "lukla_16x9_teaser": dict(
        src="lukla airport.mp4", ss=22.0, t=13.5, speed=1, fps=29.97, interp="none",
        geo="", teaser=True, g=dict(ev=-0.8, sat=0.74, temp=8200),
    ),
}

# Clips that get a Remotion label overlay (renders/01-everest-1996/<overlay>.webm).
LABELS = {
    "amadablam_clouds": "Ep01-FootageLabel-AmaDablam",
    "trekkers_queue": "Ep01-FootageLabel-TrekkersQueue",
    "trekkers_setout": "Ep01-FootageLabel-TrekkersSetout",
    "summit_ridge": "Ep01-FootageLabel-SummitRidge",
    "heli_airborne": "Ep01-FootageLabel-Heli",
    "porters_close": "Ep01-FootageLabel-Porters",
    "headlamp_night": "Ep01-FootageLabel-Headlamp",
    "backpack_approach": "Ep01-FootageLabel-Backpack",
    "crampons_fixedrope": "Ep01-FootageLabel-CramponsRope",
    "iceaxe_silhouette": "Ep01-FootageLabel-IceAxe",
    "boudhanath_stupa": "Ep01-FootageLabel-Boudhanath",
}

# Preview frame (fraction of output duration).
PREVIEW_AT = {"plane_approach": 0.8, "lukla_vertical_short": 0.55, "lukla_16x9_teaser": 0.55}

ENC = ["-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p",
       "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
       "-movflags", "+faststart", "-an"]


def run(cmd: list[str]) -> None:
    print("+", " ".join(f"'{c}'" if " " in c else c for c in cmd), flush=True)
    subprocess.run(cmd, check=True)


def chain(c: dict) -> str:
    """Filter chain for a 16:9 or vertical clip (trim is done with -ss/-t on input)."""
    f = [p for p in (c["geo"], retime(c["speed"], c["fps"], c["interp"]), grade(**c["g"])) if p]
    f.append("format=yuv420p")
    return ",".join(f)


def snow_matte() -> str:
    """Dark flakes on a bright sky -> white flakes on black: local background (heavy blur)
    minus the frame keeps only what is darker than its surroundings, then stretch and clip
    the noise floor to pure black."""
    return (
        "format=gray,split[o][m];[m]gblur=sigma=24[bg];[bg][o]blend=all_mode=subtract,"
        "lut=c0='clip((val-5)*4.5,0,255)',gblur=sigma=0.6"
    )


def render(name: str) -> None:
    c = CLIPS[name]
    out = OUT / f"{name}.mp4"
    if out.exists() and out.stat().st_size and not os.environ.get("FORCE"):
        print("skip", name)
        return
    src = str(SRC_DIR / c["src"])
    inp = ["-ss", str(c["ss"]), "-t", str(c["t"]), "-i", src]
    base = [FFMPEG, "-hide_banner", "-loglevel", "warning", "-y", "-threads", THREADS]
    if c.get("overlay"):
        x, t = c["xfade"], c["t"]
        fc = (
            f"[0:v]{c['geo']},{snow_matte()},split[s1][s2];"
            f"[s1]trim=start={x},setpts=PTS-STARTPTS,fps=30[a];"
            f"[s2]trim=end={x},setpts=PTS-STARTPTS,fps=30[b];"
            f"[a][b]xfade=transition=fade:duration={x}:offset={t - 2 * x},"
            "format=yuv420p[v]"
        )
        run(base + inp + ["-filter_complex", fc, "-map", "[v]"] + ENC + [str(out)])
    elif c.get("snow_screen"):
        rt = retime(c["speed"], c["fps"], c["interp"])
        fc = (
            f"[0:v]{c['geo']},{rt},split[g][m];"
            f"[g]{grade(**c['g'])},format=gbrp[base];"
            f"[m]{snow_matte()},format=gbrp[flakes];"
            f"[base][flakes]blend=all_mode=screen:all_opacity={c['snow_screen']},format=yuv420p[v]"
        )
        run(base + inp + ["-filter_complex", fc, "-map", "[v]"] + ENC + [str(out)])
    elif c.get("teaser"):
        # Vertical clip centred on a blurred, darkened, scaled-up copy of itself.
        g = grade(**c["g"])
        rt = retime(c["speed"], c["fps"], c["interp"])
        fc = (
            f"[0:v]{rt},{g},split[a][b];"
            f"[a]scale=1920:-2:{HQ},crop=1920:1080,gblur=sigma=30,"
            "eq=brightness=-0.03:saturation=0.7,vignette=angle=0.6[bg];"
            f"[b]scale=-2:1080:{HQ}[fg];"
            "[bg][fg]overlay=(W-w)/2:0,format=yuv420p[v]"
        )
        run(base + inp + ["-filter_complex", fc, "-map", "[v]"] + ENC + [str(out)])
    else:
        run(base + inp + ["-vf", chain(c)] + ENC + [str(out)])


def duration(path: Path) -> float:
    r = subprocess.run([FFMPEG, "-hide_banner", "-i", str(path)], capture_output=True, text=True)
    for line in r.stderr.splitlines():
        if "Duration:" in line:
            h, m, s = line.split("Duration:")[1].split(",")[0].strip().split(":")
            return int(h) * 3600 + int(m) * 60 + float(s)
    raise RuntimeError(f"no duration for {path}")


def preview(name: str) -> None:
    src = OUT / f"{name}.mp4"
    at = duration(src) * PREVIEW_AT.get(name, 0.5)
    PREVIEWS.mkdir(parents=True, exist_ok=True)
    run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{at:.2f}", "-i", str(src),
         "-frames:v", "1", "-q:v", "3", str(PREVIEWS / f"footage_{name}.jpg")])


def label(name: str) -> None:
    ov = OVERLAYS / f"{LABELS[name]}.webm"
    out = OUT / f"{name}_labelled.mp4"
    run([FFMPEG, "-hide_banner", "-loglevel", "warning", "-y", "-threads", THREADS,
         "-i", str(OUT / f"{name}.mp4"), "-c:v", "libvpx-vp9", "-i", str(ov),
         "-filter_complex", "[0:v][1:v]overlay=0:0:eof_action=pass,format=yuv420p[v]",
         "-map", "[v]"] + ENC + [str(out)])


def stills(names: list[str]) -> None:
    """Before/after test frames (middle of each cut) without rendering video."""
    d = Path(os.environ.get("TEST_DIR", "/tmp/footage_test"))
    d.mkdir(parents=True, exist_ok=True)
    for n in names:
        c = CLIPS[n]
        at = c["ss"] + c["t"] / 2
        vf = ",".join(p for p in (c["geo"], grade(**c["g"]) if c["g"] else snow_matte()) if p)
        if c.get("vertical") or c.get("teaser"):
            vf = grade(**c["g"])
        fc = f"[0:v]split[a][b];[b]{vf}[g];[a]scale=960:540[a2];[g]scale=960:540[g2];[a2][g2]hstack"
        if c.get("vertical") or c.get("teaser"):
            fc = f"[0:v]split[a][b];[b]{vf}[g];[a]scale=-2:960[a2];[g]scale=-2:960[g2];[a2][g2]hstack"
        if c.get("snow_screen"):
            fc = (f"[0:v]{c['geo']},split[a][x];[x]split[g][m];[g]{grade(**c['g'])},format=gbrp[b0];"
                  f"[m]{snow_matte()},format=gbrp[f];[b0][f]blend=all_mode=screen:all_opacity={c['snow_screen']}[g2];"
                  "[a]scale=960:-2,format=gbrp[a2];[g2]scale=960:-2[g3];[a2][g3]hstack")
        run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y", "-ss", str(at), "-i",
             str(SRC_DIR / c["src"]), "-frames:v", "1", "-filter_complex", fc, str(d / f"{n}.jpg")])


if __name__ == "__main__":
    args = sys.argv[1:]
    mode = "render"
    if args and args[0].startswith("--"):
        mode, args = args[0][2:], args[1:]
    names = args or list(CLIPS)
    if mode == "stills":
        stills(names)
    elif mode == "previews":
        for n in names:
            preview(n)
    elif mode == "label":
        for n in [n for n in names if n in LABELS]:
            label(n)
    else:
        OUT.mkdir(parents=True, exist_ok=True)
        for n in names:
            render(n)
