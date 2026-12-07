"""Ep04: make edit-ready copies of the real-media stills for Remotion.

Reads every image in episodes/04-koepcke-lansa-508/footage/stills/ and writes a JPEG (quality 90, long side at most
2880 px, EXIF orientation applied, RGB) to remotion/public/episodes/04/stills/<same stem>.jpg. PDFs and SVGs are
skipped: the topo sheets are already covered by the map work's remotion/public/episodes/04/map/trek_base.jpg, and the
route SVG is reference only. Existing outputs that are newer than their source are left alone.

Run with the voice_env Python (has Pillow):
  E:\\Arpan_yt_std\\tools\\third_party\\voice_env\\Scripts\\python.exe -I episodes/04-koepcke-lansa-508/edit/prep_stills.py
"""
from pathlib import Path

from PIL import Image, ImageOps

Image.MAX_IMAGE_PIXELS = 200_000_000  # the zoo vulture is 7714x4904

REPO = Path(__file__).resolve().parents[3]
SRC = REPO / "episodes" / "04-koepcke-lansa-508" / "footage" / "stills"
DST = REPO / "remotion" / "public" / "episodes" / "04" / "stills"
MAX_SIDE = 2880
IMAGE_EXT = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp"}


def main() -> None:
    DST.mkdir(parents=True, exist_ok=True)
    done = skipped = 0
    for src in sorted(SRC.iterdir()):
        if src.suffix.lower() not in IMAGE_EXT:
            print(f"skip (not an image): {src.name}")
            skipped += 1
            continue
        out = DST / (src.stem + ".jpg")
        if out.exists() and out.stat().st_mtime >= src.stat().st_mtime:
            done += 1
            continue
        with Image.open(src) as im:
            im = ImageOps.exif_transpose(im)
            if im.mode != "RGB":
                bg = Image.new("RGB", im.size, (0, 0, 0))
                bg.paste(im.convert("RGBA"), mask=im.convert("RGBA").split()[-1])
                im = bg
            im.thumbnail((MAX_SIDE, MAX_SIDE), Image.LANCZOS)
            im.save(out, "JPEG", quality=90, optimize=True)
            print(f"{out.name}: {im.size[0]}x{im.size[1]}")
        done += 1
    print(f"done: {done} images, {skipped} skipped -> {DST}")


if __name__ == "__main__":
    main()
