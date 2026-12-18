"""Rebuild the trimmed, cropped AI clip masters listed in cuts.json.

Run from anywhere:  python -I make_cuts.py [name-filter]
Needs imageio_ffmpeg (for the ffmpeg binary). Output .mp4 files are git-ignored.
"""
import json, os, subprocess, sys, re

HERE = os.path.dirname(os.path.abspath(__file__))
FLOW = os.path.dirname(HERE)


def ffmpeg():
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def probe(ff, path):
    s = subprocess.run([ff, "-hide_banner", "-i", path], capture_output=True, text=True, errors="replace").stderr
    v = re.search(r"Video:.*?(\d{3,5})x(\d{3,5}).*?([\d.]+) fps", s)
    return int(v.group(1)), int(v.group(2)), v.group(3)


def main():
    ff = ffmpeg()
    flt = sys.argv[1] if len(sys.argv) > 1 else ""
    with open(os.path.join(HERE, "cuts.json"), encoding="utf-8") as f:
        cuts = json.load(f)["cuts"]
    for c in cuts:
        if flt and flt not in c["out"]:
            continue
        src = os.path.join(FLOW, c["source"])
        w, h, fps = probe(ff, src)
        vf = []
        if c.get("crop"):
            x, y, cw, ch = c["crop"]
            vf.append(f"crop={cw}:{ch}:{x}:{y}")
            vf.append(f"scale={w}:{h}:flags=lanczos")
        if c.get("hflip"):
            vf.append("hflip")
        vf.append("setsar=1")
        dur = round(c["out_t"] - c["in"], 3)
        cmd = [ff, "-v", "error", "-y", "-ss", f"{c['in']:.3f}", "-i", src, "-t", f"{dur:.3f}",
               "-vf", ",".join(vf), "-an", "-c:v", "libx264", "-crf", "14", "-preset", "slow",
               "-pix_fmt", "yuv420p", "-r", fps, "-movflags", "+faststart", os.path.join(HERE, c["out"])]
        subprocess.run(cmd, check=True)
        print("cut", c["out"], f"{dur}s", "crop" if c.get("crop") else "", "hflip" if c.get("hflip") else "")


if __name__ == "__main__":
    main()
