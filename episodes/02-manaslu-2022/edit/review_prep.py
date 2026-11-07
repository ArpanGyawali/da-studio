"""PRIVATE REVIEW CUT ONLY (never published): prepare the permission-pending media for edl_review.json.

    python3 review_prep.py      # -> punim0406/da_media/ep02/review_only/edit/<KEY>.(jpg|mp4) (skips existing)

Sources (downloaded 7 Nov 2026 into punim0406/da_media/ep02/review_only/, nothing in the repo):
  news/  photos at the size the news page served (ExplorersWeb, Alpine Ascents, Journey Era, markhorrell.com)
  yt/    YouTube's own frames (maxresdefault + hq1/hq2/hq3 at ~25/50/75 %): yt-dlp is not installed here, so the
         clips themselves were NOT downloaded. Two short "flipbooks" cross-fade the three frames of a clip.
  ../people/  the Tier-B and ALT photos from people_media.md
Every still is composed to 1920x1080: "fill" crops to 16:9; "contain" puts a low-resolution or portrait-shaped
image whole over a blurred, darkened copy of itself (so nothing is upscaled into mush or cropped off a face).
"""
from __future__ import annotations

import subprocess
from pathlib import Path

from PIL import Image, ImageFilter, ImageEnhance, ImageFile

ImageFile.LOAD_TRUNCATED_IMAGES = True
R = Path("/data/gpfs/projects/punim0406/da_media/ep02/review_only")
N, Y, PEOPLE, O = R / "news", R / "yt", R.parent / "people", R / "edit"
VID = R.parent / "video"
FF = "/data/gpfs/projects/punim0406/anaconda3/envs/node22/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2"
W, H = 1920, 1080


def trim_bars(im: Image.Image) -> Image.Image:
    """Remove YouTube's black letterbox / pillarbox and blurred side panels' black edges."""
    g = im.convert("L")
    w, h = g.size
    px = g.load()

    def dark_row(y):
        return sum(px[x, y] for x in range(0, w, 4)) / (w / 4) < 14

    def dark_col(x):
        return sum(px[x, y] for y in range(0, h, 4)) / (h / 4) < 14

    t, b, l, r = 0, h - 1, 0, w - 1
    while t < h // 3 and dark_row(t):
        t += 1
    while b > 2 * h // 3 and dark_row(b):
        b -= 1
    while l < w // 3 and dark_col(l):
        l += 1
    while r > 2 * w // 3 and dark_col(r):
        r -= 1
    return im.crop((l, t, r + 1, b + 1))


def fill(im, focus=(0.5, 0.5)):
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = int((im.width - W) * focus[0])
    y = int((im.height - H) * focus[1])
    return im.crop((x, y, x + W, y + H))


def contain(im, box=(1480, 960)):
    bg = fill(im).filter(ImageFilter.GaussianBlur(40))
    bg = ImageEnhance.Brightness(bg).enhance(0.32)
    s = min(box[0] / im.width, box[1] / im.height)
    fg = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    bg.paste(fg, ((W - fg.width) // 2, (H - fg.height) // 2 - 20))
    return bg


def load(p: Path, crop=None, bars=False):
    im = Image.open(p).convert("RGB")
    if bars:
        im = trim_bars(im)
    if bars == "v":  # a vertical clip shown by YouTube inside blurred side panels: keep the sharp 9:16 centre
        cw = round(im.height * 9 / 16)
        x0 = (im.width - cw) // 2
        im = im.crop((x0, 0, x0 + cw, im.height))
    if crop:
        w, h = im.size
        im = im.crop((int(crop[0] * w), int(crop[1] * h), int(crop[2] * w), int(crop[3] * h)))
    return im


# key: (source, mode, crop box as fractions or None, trim YouTube bars, focus for fill)
STILLS = {
    "RV_J1": (N / "T1-1_J1_hilaree_skis_from_C3_jim.jpg", "fill", None, False, (0.5, 0.5)),
    "RV_J2": (N / "T1-1_J2_hilaree_fresh_snow_skis_on_pack_jim.jpg", "fill", None, False, (0.5, 0.4)),
    "RV_J3": (N / "T1-1_J3_jim_hilaree_manaslu_cloud_jim.jpg", "contain", None, False, None),
    "RV_ALT1": (PEOPLE / "ALT_hilaree_high_on_mountain_shared_by_jim_via_snowbrains.png", "contain", None, False, None),
    "RV_ALT4": (PEOPLE / "ALT_hilaree_selfie_bear_creek_telluride_IG.jpg", "contain", None, False, None),
    "RV_MACIEL": (N / "T1-2_maciel_morrison_nelson_bc.jpg", "contain", None, False, None),
    "RV_PAUDEL": (N / "T1-4_capt_paudel_cockpit.jpg", "contain", None, False, None),
    "RV_B07": (PEOPLE / "B07_capt_surendra_paudel_simrik_official.png", "contain", None, False, None),
    "RV_B06": (PEOPLE / "B06_yukta_gurung_portrait_via_everestchronicle.jpg", "raw", None, False, None),
    "RV_ABIRAL": (N / "NEW_abiral_rai_anup_rai_file.jpg", "raw", None, False, None),
    "RV_ZGKON": (Y / "zgKONw0jMZ8_maxresdefault.jpg", "fill", None, False, (0.5, 0.5)),
    "RV_MYS": (Y / "-MYsrAlXPZ8_hq2.jpg", "contain", None, True, None),
    # Creator allowance (7 Nov): distant, unidentifiable rescue in progress (no injury, body or victim discernible).
    "RV_TARSO": (Y / "yzhRIp-yMfM_hq2.jpg", "contain", (0.342, 0.27, 0.975, 0.74), False, None),
    "RV_JULIAN": (Y / "H9fwBSIjpQk_maxresdefault.jpg", "fill", None, False, (0.5, 0.5)),
    "RV_GELBU": (Y / "oSnX3oIehyU_hq3.jpg", "contain", (0.29, 0.34, 0.71, 0.66), False, None),
    "RV_V37": (Y / "v37WHskH1fQ_hq2.jpg", "contain", None, "v", None),
    "RV_FAKAG": (Y / "FakagXpNhME_hq1.jpg", "contain", None, "v", None),
    "RV_7YJ": (Y / "7-yJjefvSQA_hq2.jpg", "contain", None, "v", None),
    "RV_HARILA": (N / "T2-4_harila_atop_manaslu.jpg", "contain", (0.06, 0.0, 0.94, 1.0), False, None),
    "RV_PRINZEE": (N / "T2-5_pasang_rinzee_crowds_snow_fog.jpg", "fill", None, False, (0.5, 0.5)),
    "RV_TENZI": (N / "T2-6_mingma_tenzi_alpineascents_landscape.jpg", "fill", None, False, (0.5, 0.3)),
    "RV_MAARTEN": (Y / "9eMV-ag-c_Y_maxresdefault.jpg", "fill", None, False, (0.5, 0.5)),
    "RV_ZDDOW": (Y / "zdDOWFx1ZTo_maxresdefault.jpg", "fill", None, False, (0.5, 0.5)),
    "RV_ALT6": (PEOPLE / "ALT_ctx_heli_everest_helicopter_manaslu_sep2022_tashi_sherpa.jpg", "fill", None, False, (0.5, 0.45)),
    "RV_ALT7": (PEOPLE / "ALT_ctx_manaslu_bc_26sep2022_purnima_shrestha.jpeg", "fill", None, False, (0.5, 0.55)),
    "RV_TSHERING": (N / "T2-9_tshering_pande_bhote_slope_redcircle.jpg", "fill", None, False, (0.5, 0.4)),
    "RV_MINGMAG": (N / "T2-10_mingmaG_true_summit_frame.jpg", "fill", (0.0, 0.07, 1.0, 0.88), False, (0.5, 0.5)),
    "RV_PUJA": (Y / "Pd3RnUUxmk0_maxresdefault.jpg", "fill", (0.1, 0.0, 1.0, 1.0), False, (0.5, 0.5)),
    "RV_HORRELL": (N / "T3-2_horrell_third_plateau_summit_crown_2011.jpg", "fill", None, False, (0.5, 0.5)),
    "RV_GROVES": (N / "T3-3_jackson_groves_summit_view_2021.jpg", "contain", None, False, None),
    "RV_ROJAS": (N / "T3-7_warner_rojas_queue_seracs.jpg", "contain", None, False, None),
    "RV_ADRIANA": (N / "T3-8_adriana_brownlee_huge_bc.jpg", "fill", None, False, (0.5, 0.6)),
    "RV_NGIMA": (Y / "x02E4021rFw_maxresdefault.jpg", "fill", None, False, (0.5, 0.5)),
    "RV_DASWASTI": (Y / "yH_CM_0QjbY_hq2.jpg", "fill", None, True, (0.5, 0.5)),
    "RV_ALT2": (PEOPLE / "ALT_anup_rai_portrait_daniel_hug_via_explorersweb.jpg", "contain", None, False, None),
    "RV_FURT_C3": (N / "T3-14_furtenbach_camp3_20sep.jpg", "fill", None, False, (0.5, 0.6)),
    "RV_FURT_SNOW": (N / "T3-14_furtenbach_deep_snow_26sep.jpg", "fill", None, False, (0.5, 0.55)),
    "RV_WSHERPAS": (N / "NEW_world_sherpas_fixed_ropes.jpg", "fill", None, False, (0.5, 0.45)),
    "RV_AAI_PUJA": (N / "NEW_alpine_ascents_hilaree_jim_puja_bc.jpg", "fill", None, False, (0.5, 0.5)),
}
# Flipbooks: the three YouTube frames of a clip, cross-faded (the clip itself is not downloaded).
FLIP = {
    "RV_SANDIP": ([Y / f"NGwfFxpbKUY_{t}.jpg" for t in ("hq1", "hq2", "hq3")], "contain"),
    "RV_SERRAZ": ([Y / f"GCHuM0TOcD8_{t}.jpg" for t in ("hq1", "hq2", "hq3")], "fill"),
}
# Free-licence clips already found (real_media.md) that the review cut adds: key -> (source, start, seconds, crop filter)
CLIPS = {
    "RV_V20": (next(VID.glob("yt_k-6f0vhrSDU_*section*.mkv")), 640.0, 6.0, None),
    "RV_X08": (VID / "pexels/pexels_35847876.mp4", 1.0, 6.0, None),
}

O.mkdir(parents=True, exist_ok=True)


def compose(src, mode, crop=None, bars=False, focus=(0.5, 0.5)):
    im = load(src, crop, bars)
    if mode == "raw":  # shown contained beside a card: enlarge small files so they fill the card's photo box
        if im.height < 900:
            im = im.resize((round(im.width * 900 / im.height), 900), Image.LANCZOS)
        return im
    return fill(im, focus or (0.5, 0.5)) if mode == "fill" else contain(im)


for k, (src, mode, crop, bars, focus) in STILLS.items():
    out = O / f"{k}.jpg"
    if out.exists():
        continue
    compose(src, mode, crop, bars, focus).save(out, quality=92)
    print("ok", k)

for k, (srcs, mode) in FLIP.items():
    out = O / f"{k}.mp4"
    if out.exists():
        continue
    tmp = []
    for i, s in enumerate(srcs):
        p = O / f"_{k}_{i}.jpg"
        compose(s, mode, None, True).save(p, quality=92)
        tmp.append(p)
    seg, fade = 2.4, 0.8
    args = [FF, "-hide_banner", "-v", "error", "-y"]
    for p in tmp:
        args += ["-loop", "1", "-t", str(seg), "-framerate", "30", "-i", str(p)]
    fc = f"[0][1]xfade=transition=fade:duration={fade}:offset={seg - fade}[a];" \
         f"[a][2]xfade=transition=fade:duration={fade}:offset={2 * (seg - fade)},format=yuv420p[v]"
    args += ["-filter_complex", fc, "-map", "[v]", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-r", "30",
             "-movflags", "+faststart", str(out)]
    subprocess.run(args, check=True, timeout=300)
    for p in tmp:
        p.unlink()
    print("ok", k)

# ylu2MmB7BWc ("Live accident at Manaslu 2022"): on the kit's "Do not request" list, added to THIS PRIVATE CUT ONLY at
# the creator's request (7 Nov 2026), two clean windows only. The clip cannot be downloaded here, so each excerpt is
# YouTube's own storyboard frames (50x90 px, one per second), checked one by one: 0:37-0:39 slope and cloud, no
# people; 0:49-0:51 the oxygen cylinder sliding down the slope (creator, 7 Nov: the object at 0:50 is a cylinder),
# no people. Nothing else of this video is used.
SB = {"RV_YLU_SLOPE": ((37, 38, 39)), "RV_YLU_CYL": ((49, 50, 51))}
for k, secs in SB.items():
    out = O / f"{k}.mp4"
    if out.exists():
        continue
    tmp = []
    for i, sec in enumerate(secs):
        sheet = sec // 25
        im = Image.open(Y / f"ylu2MmB7BWc_sb_L2_M{sheet}.jpg").convert("RGB")
        j = sec - 25 * sheet
        x, y = (j % 5) * 50, (j // 5) * 90
        fr = im.crop((x, y, x + 50, y + 90))
        p = O / f"_{k}_{i}.jpg"
        contain(fr, box=(560, 960)).save(p, quality=92)
        tmp.append(p)
    seg, fade = 1.3, 0.3
    args = [FF, "-hide_banner", "-v", "error", "-y"]
    for p in tmp:
        args += ["-loop", "1", "-t", str(seg), "-framerate", "30", "-i", str(p)]
    fc = f"[0][1]xfade=transition=fade:duration={fade}:offset={seg - fade}[a];" \
         f"[a][2]xfade=transition=fade:duration={fade}:offset={2 * (seg - fade)},format=yuv420p[v]"
    args += ["-filter_complex", fc, "-map", "[v]", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-r", "30",
             "-movflags", "+faststart", str(out)]
    subprocess.run(args, check=True, timeout=300)
    for p in tmp:
        p.unlink()
    print("ok", k)

FIT = "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080"
for k, (src, ss, dur, pre) in CLIPS.items():
    out = O / f"{k}.mp4"
    if out.exists():
        continue
    vf = (pre + "," if pre else "") + FIT + ",fps=30"
    subprocess.run([FF, "-hide_banner", "-v", "error", "-y", "-ss", str(ss), "-t", str(dur), "-i", str(src), "-an", "-vf", vf,
                    "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-g", "30",
                    "-movflags", "+faststart", str(out)], check=True, timeout=300)
    print("ok", k)

# ---------------------------------------------------------------------------------------------------------------
# 7 Nov 2026, later: yt-dlp is now installed. The YouTube items are downloaded as SECTIONS only (review_only/video/,
# best <= 1080p) and replace the frames/flipbooks above. Each clip was re-checked at 1-4 frames a second for the
# sensitivity rule (no one hit, no injured person, no body, nothing of the recovery).
#   DROPPED on the moving footage: RV_TARSO (beside the dig, figures lie in the debris by the cone and a person is
#   being dug out), RV_JULIAN (the helicopter shot cuts straight to a person lying in a bag), RV_7YJ (age-restricted
#   on YouTube: no download without cookies, and the restriction itself is a warning). RV_DASWASTI stays a frame:
#   the base-camp moment was not found in the 12:10-12:40 section.
# key: (section file, offset into it, seconds, "fill" | "contain" | "band" (a landscape strip inside a vertical clip))
VID_R = R / "video"
YT = {
    "RV_SANDIP": ("sandip_NGwf_0-15.mp4", 2.0, 13.0, "contain"),      # the cloud is moving from 0:02
    "RV_ZGKON": ("saila_zgKON_20-50.mp4", 3.0, 12.0, "fill"),
    "RV_MYS": ("saila_MYs_5-30.mp4", 0.0, 10.0, "contain"),
    "RV_V37": ("saila_v37_0-20.mp4", 8.0, 12.0, "contain"),          # 0-8 s carry a burnt-in "Death zone"
    "RV_FAKAG": ("saila_Fakag_5-25.mp4", 0.0, 4.5, "contain"),        # the helicopter is in frame 0-4.5 s
    "RV_MAARTEN": ("maarten_9eMV_0-100.mp4", 89.5, 10.5, "fill"),     # flags and peak, no face
    "RV_ZDDOW": ("maarten_zdDOW_50-70.mp4", 1.0, 8.0, "fill"),
    "RV_PUJA": ("mingmaG_Pd3_92-104.mp4", 1.0, 11.0, "fill"),
    "RV_SERRAZ": ("serraz_GCHu_15-80.mp4", 44.0, 20.0, "fill"),       # the collapse, 0:59-1:19
    "RV_NGIMA": ("ngima_x02_70-95.mp4", 20.5, 7.0, "fill"),           # the climber on the rope in deep snow, then a line far off
    "RV_GELBU": ("gelbu_oSnX_0-12.mp4", 6.0, 6.0, "band"),            # the distant shot only (0-5.5 s left out)
    # Tarso (creator re-check, 7 Nov): the only clean window in UOL's re-edit is 0:19.0-0:21.0 (the wide shot after
    # the slide: one climber stands, the climber in yellow bends to start digging; a climber sits alive by the cone).
    # A small red patch in the snow at the digger's feet may be the buried climber's clothing: flagged for the creator.
    "RV_TARSO": ("tarso_uol_yzhR_0-35.mp4", 19.0, 2.0, "uolfill"),
    # His own POV in the slide (creator re-check): UOL 0:09.0-0:11.85, only Gabriel in frame (he survived), snow
    # spraying round him. 0:08.75 shows another climber in red sliding/lying at right; 0:12 the caption returns;
    # 0:12.75-0:16 show other climbers caught (red, blue): all left out.
    "RV_TARSO_POV": ("tarso_uol_yzhR_0-35.mp4", 9.0, 2.85, "uolfill"),
    "RV_YLU_SLOPE": ("ylu_35-42.mp4", 2.0, 3.3, "contain"),           # 0:37-0:40.3, slope and cloud, no people
    "RV_YLU_CYL": ("ylu_47-53.mp4", 2.0, 3.3, "contain"),             # 0:49-0:52.3, the cylinder; no people
}
BG = "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=40:2,eq=brightness=-0.22"
for k, (f, off, dur, mode) in YT.items():
    out = O / f"{k}.mp4"
    stamp = O / f".{k}.from_section"
    if out.exists() and stamp.exists():
        continue
    if mode == "uolfill":  # UOL's re-edit: keep only the inner picture (no UOL frame, credit or captions)
        mode, pre0 = "fill", "crop=iw*0.633:ih*0.63:iw*0.342:ih*0.19,"
    else:
        pre0 = ""
    if mode == "fill":
        pre = "crop=iw*0.88:ih*0.88:iw*0.12:ih*0.12," if k == "RV_PUJA" else pre0  # Imagine Nepal logo, top-left
        fc = f"[0:v]{pre}{FIT},fps=30,format=yuv420p[v]"
    else:
        pre = "crop=iw:iw*9/16," if mode == "band" else ""
        fg = "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080" if mode == "band" else "scale=-2:960"
        fc = (f"[0:v]{pre}split[a][b];[a]{BG}[bg];[b]{fg}[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2-20,fps=30,format=yuv420p[v]"
              if mode != "band" else f"[0:v]{pre}{fg},fps=30,format=yuv420p[v]")
    subprocess.run([FF, "-hide_banner", "-v", "error", "-y", "-ss", str(off), "-t", str(dur), "-i", str(VID_R / f), "-an",
                    "-filter_complex", fc, "-map", "[v]", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-g", "30",
                    "-movflags", "+faststart", str(out)], check=True, timeout=600)
    stamp.write_text(f"{f} +{off}s {dur}s {mode}\n")
    print("ok (clip)", k)
