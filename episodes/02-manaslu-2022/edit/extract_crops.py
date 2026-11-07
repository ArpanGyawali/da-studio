"""Crops of free-licence stills (visuals/real_media.md) for the 7 Nov 2026 revision.

    python3 extract_crops.py     # -> punim0406/da_media/ep02/media_edit/<KEY>.jpg (skips existing)

A crop of a photo is the same photo: build_edl.py counts uses per source (PHOTO_SRC), not per crop.
BG_* are the real images under placeholder cards (temporary, so the creator can judge pacing).
"""
from pathlib import Path

from PIL import Image, ImageFile

ImageFile.LOAD_TRUNCATED_IMAGES = True
Image.MAX_IMAGE_PIXELS = None
M = Path("/data/gpfs/projects/punim0406/da_media/ep02")
O = M / "media_edit"
P = M / "photos"

# key: (file in photos/, crop box as fractions x0, y0, x1, y1 or None)
CROPS = {
    "RM_P10_A": ("Birendra_lake_and_Mt._Manaslu.jpg", (0.17, 0.06, 0.59, 0.5)),
    "RM_P10_B": ("Birendra_lake_and_Mt._Manaslu.jpg", (0.52, 0.05, 0.93, 0.48)),
    "RM_P25": ("Sunrise_Manaslu.jpg", (0.12, 0.08, 0.88, 0.85)),
    "RM_P06": ("Manaslu,_from_base_camp_trip.jpg", (0.04, 0.16, 1.0, 0.92)),
    "RM_P05_FALL": ("Manaslu_Himal_air_view.jpg", (0.2, 0.14, 0.72, 0.62)),
    "RM_P11_SPECK": ("Gipfel_des_Manaslu_von_Samdo_aus.jpg", (0.18, 0.3, 1.0, 0.92)),
    "RM_P02_HIGH": ("Shadow_of_Mt.Manaslu.jpg", None),
    "RM_P13": ("Khanyi_(the_gateway_chorten)_to_Ro_(Samagaun),_Gorkha.jpg", None),
    "RM_P03": ("Herbert_Hellmuth_Gipfel_Manaslu.jpg", None),
    "RM_P08": ("Majestic_view_during_manaslu_circuit_trek_Nepal.jpg", None),
    "RM_P09": ("Faith_Belief_and_nature_at_one_place_-_Manaslu_circuit_trek_Nepal.jpg", (0.0, 0.2, 1.0, 0.76)),
    "BG_P17": ("Lit_Tents_of_Seven_Summit_Treks_seen_at_Everest_Basecamp,_background_Pumori_mountain.jpg", None),
    "BG_P04": ("Vladimir_Pavlov_(right)_and_Sebastian_Trudel_(left)_on_the_summit_of_Manaslu_8163m._on_26._September_2019.jpg", (0.0, 0.0, 1.0, 0.75)),
    "BG_P19": ("Sherpas_on_the_Trail_Nearing_Lobuche,_Nepal.jpg", None),
    "BG_P21": ("Kathmandu,_Nepal_(23165472214).jpg", None),
    "BG_P24": ("Rays_of_Sunset_near_Swayambhunath-3.jpg", None),
    "BG_P22": ("Lhotse,_8,516_m_(27,940_ft),_Lhotse_s_Western_Face.jpg", (0.0, 0.0, 1.0, 0.56)),
    # People (visuals/people_media.md, Tier B controlled set, creator decision 7 Nov 2026): B&W in the edit.
    "PP_B01": ("../people/B01_hilaree_trek_mani_wall_2022_FB_via_KP.jpg", None),
    "PP_B02": ("../people/B02_jim_hilaree_selfie_cropped.jpg", None),
    "PP_B03": ("../people/B03_anup_rai_with_montanari_lanfri_spring2022.jpg", None),
    "PP_B04": ("../people/B04_dawa_chhiring_sherpa_own_photo_via_explorersweb.jpg", (0.0, 0.0, 1.0, 0.78)),
    "PP_B05": ("../people/B05_yukta_gurung_summit_elite_exped_via_ekantipur.jpg", (0.5, 0.0, 0.98, 0.285)),
    # edit v3 (7 Nov): Manaslu at last light from Timang (Gregw66, CC BY-SA 2.0; derivative crop without people)
    "RM_P12": ("Samagaun_Village_Manaslu_Circuit_04.jpg", (0.0, 0.0, 1.0, 0.86)),
    "RM_TIMANG": ("../stills/Manaslu_-_Thulagi_Chuli_-_Ngadi_Chuli.jpg", None),
}

for key, (f, box) in CROPS.items():
    out = O / f"{key}.jpg"
    if out.exists():
        continue
    im = Image.open(P / f).convert("RGB")
    if box:
        w, h = im.size
        im = im.crop((int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h)))
    if im.width > 2880:
        im = im.resize((2880, round(im.height * 2880 / im.width)), Image.LANCZOS)
    im.save(out, quality=90)
    print("ok", key, im.size)
