"""Photos and stock film for the edit. python -I prep_media.py photos | film
photos: footage/** -> remotion/public/episodes/06/photos (2400 px wide). film: stock and public-domain film -> visuals/clips."""
import av, pathlib, sys
from fractions import Fraction
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
H = pathlib.Path(__file__).resolve().parent
F, O, C = H.parent / "footage", H.parents[2] / "remotion/public/episodes/06/photos", H / "clips"
PHOTOS = {"commons/1982_01_Washington_Capitol010_ps.jpg": "capitol010", "commons/1982_01_Washington_Capitol009_ps.jpg": "capitol009", "commons/1982_01_Washington_Capitol023_ps.jpg": "capitol023", "commons/1982_01_Washington_Jefferson_Memoriall015_ps.jpg": "jefferson015", "commons/navy_A_Navy_dive_team_prepares_to_depart_the_platform_1976e6.jpg": "navy1976e6",
          **{f"commons/usace_{n}.jpg": f"usace_{n[:4]}" for n in ("7230_divers_and_raft", "7236_diver_on_boat_stern", "7237_helicopter_search", "7239_tail_section_lift", "7241_bridge_with_boats_in_ice", "7244_tail_lowered_to_barge", "7251_divers_in_raft")}, "nara/skutnik_nancy_reagan_276563399.jpg": "skutnik"}
# name: file, from, to, crop (x, y, w, h as fractions; None = 4:3 picture centred in 16:9)
FILM = {"stock_deicing": ("pexels/deicing_35687869.mp4", 0, 6, (.12, .505, .36, .36)), "stock_ice_aerial": ("pexels/river_ice_aerial_10482548.mp4", 2, 14, (.28, .52, .46, .46)), "stock_ice": ("pexels/river_ice_3881877.mp4", 1, 8, (.2, .3, .62, .62)),
        "sotu_tribute": ("nara_sotu/sotu_1982-01-26_nara26123591.mp4", 2441, 2447, None), "sotu_skutnik": ("nara_sotu/sotu_1982-01-26_nara26123591.mp4", 2456, 2465.2, None), "sotu_wide": ("nara_sotu/sotu_1982-01-26_nara26123591.mp4", 2486, 2496, None)}
if "photos" in sys.argv:
    for a, b in PHOTOS.items():
        i = Image.open(F / a); i.draft("RGB", (4000, 3000)); i = i.convert("RGB"); i.thumbnail((4000, 3400) if b == "skutnik" else (2400, 3400)); i.save(O / f"{b}.jpg", quality=90); print(b, i.size)
if "film" in sys.argv:
    for n, (f, a, b, crop) in FILM.items():
        if len(sys.argv) > 2 and n not in sys.argv: continue
        ic = av.open(str(F / f)); v = ic.streams.video[0]; v.thread_type = "AUTO"; ic.seek(int(a * 1e6))
        oc = av.open(str(C / f"{n}.mp4"), "w"); s = oc.add_stream("libx264", rate=30); s.width, s.height, s.pix_fmt = (1920, 1080, "yuv420p") if crop else (1280, 720, "yuv420p"); s.options = {"crf": "15", "preset": "fast"}; s.gop_size = 15
        k, total = 0, round((b - a) * 30)
        for fr in ic.decode(v):
            if fr.time < a - 1e-3: continue
            if a + k / 30 > fr.time + 1e-3: continue
            i = fr.to_image()
            if crop:
                w, h = i.size; x, y, cw, ch = crop; i = i.crop((round(x * w), round(y * h), round((x + cw) * w), round((y + ch) * h))).resize((1920, 1080), Image.LANCZOS)
            else:
                j = Image.new("RGB", (1280, 720)); j.paste(i.resize((960, 720), Image.LANCZOS), (160, 0)); i = j
            o = av.VideoFrame.from_image(i)
            while k < total and a + k / 30 <= fr.time + 1e-3:
                o.pts, o.time_base = k, Fraction(1, 30); k += 1
                for p in s.encode(o): oc.mux(p)
            if k >= total: break
        for p in s.encode(): oc.mux(p)
        oc.close(); print(n, k / 30, flush=True)
