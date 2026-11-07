#!/bin/bash
# Cut the chosen real-media items (visuals/real_media.md) into edit-ready clips/stills: H.264 1080p, no audio.
FF=/data/gpfs/projects/punim0406/anaconda3/envs/node22/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2
M=/data/gpfs/projects/punim0406/da_media/ep02; O=$M/media_edit; V=$M/video; P=$M/photos
FIT="scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080"
vid() { # key src start dur [prefilter]
  local pre=${5:+$5,}
  [ -f "$O/$1.mp4" ] && return
  timeout 300 $FF -hide_banner -v error -y -ss $3 -t $4 -i "$2" -an -vf "${pre}${FIT},fps=30" -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p -g 30 -movflags +faststart "$O/$1.mp4" && echo "ok $1"
}
pic() { [ -f "$O/$1.jpg" ] || { timeout 120 $FF -hide_banner -v error -y -i "$2" -vf "scale='min(2880,iw)':-2" -q:v 3 "$O/$1.jpg" && echo "ok $1"; }; }
Z="crop=iw*0.8:ih*0.8:iw*0.2:0"   # V01: crop away the burnt-in lower third (bottom-left)
vid RM_CAMP3       "$V/yt_dCqP88vdcYQ_"*.mkv 15.5 9.5
vid RM_C4_TENTS    "$V/yt_dCqP88vdcYQ_"*.mkv 26.0 4.6
vid RM_SKITOUR     "$V/pexels/pexels_32038972.mp4" 1.0 7.0
vid RM_BC_RAIN     "$V/yt__rDMnPT9MYc_"*.mkv 12.5 9.6
vid RM_BC2022      "$V/yt__rDMnPT9MYc_"*.mkv 72.5 6.0
vid RM_CROWD       "$V/yt__rDMnPT9MYc_"*.mkv 30.0 4.6
vid RM_SKI_LOWER   "$V/pexels/pexels_35431340.mp4" 1.0 7.0
vid RM_LOOKUP      "$V/yt__u4OXm4AgLM_"*.mkv 0.5 3.6
vid RM_BACKCOUNTRY "$V/pexels/pexels_35431339.mp4" 1.0 7.5
vid RM_FIXERS      "$V/yt_A1SAKQe_E-U_"*.mkv 210.0 6.0 "$Z"
vid RM_FIXED_ROPES "$V/yt_A1SAKQe_E-U_"*.mkv 72.0 5.5 "$Z"
vid RM_HELI        "$V/yt_GESbVUEHfz4_"*.mkv 55.0 7.6
vid RM_CLOUD_VALLEY "$V/pexels/pexels_31677824.mp4" 1.0 6.0
vid RM_TRACKS      "$V/pexels/pexels_29633317.mp4" 0.5 4.0
vid RM_HARDER      "$V/pexels/pexels_29632693.mp4" 0.5 10.0
vid RM_RIDGE_CLOUD "$V/pexels/pexels_19279025.mp4" 5.0 8.5
vid RM_HELI_FLIGHT "$V/yt_yyHFsTxcXZk_"*.mkv 20.0 5.2
vid RM_AVALANCHE   "$V/yt_md1S-dM1Oq8_"*.mkv 61.2 4.8
pic RM_360_2016    "$P/Gipfel_des_Manaslu_von_Samdo_aus.jpg"
pic RM_WIND_CREST  "$P/Shadow_of_Mt.Manaslu.jpg"
pic RM_SOUTH_FACE  "$P/Manaslu_Himal_air_view.jpg"
pic F8             "$P/Laprak.jpg"
pic RM_SAMDO_2022  "$P/Breathtaking_samdo_village,_Manaslu_circuit_trek_Nepal.jpg"
pic RM_MORRISON    "$P/Jim_Morrison_(mountaineer),_Colossus_Award,_Gdynia,_Poland.jpg"

# ---- 7 Nov 2026 revision (creator's first review) -------------------------------------
# Real shots that replace hard-to-read stills / near-repeats, and BG_* real images under the
# placeholder cards (temporary: they let the creator judge pacing). Stills/crops: extract_crops.py.
FME="crop=iw*0.86:ih*0.86:0:ih*0.14"   # V17: crop away the "fme" bug (top-right)
V01="$V/yt_A1SAKQe_E-U_"*.mkv
vid RM_FOG_PEAKS   "$V/pexels/pexels_31677824.mp4" 12.0 8.5
vid RM_PUJA        "$V/yt_o5ffk_e39T4_"*.mkv 30.0 8.5
vid RM_CAMP_2016   $V01 135.0 5.0 "$Z"
vid BG_V01_ROPE    $V01 121.0 9.0 "$Z"
vid BG_V14_RIDGE   "$V/yt_f_BDtpTlpA8_"*.mkv 0.0 5.0
vid BG_V01_CAMPWIND $V01 189.0 6.0 "$Z"
vid BG_V15_LINE    "$V/yt_bGjoiidfxcU_"*.mkv 14.0 6.0
vid BG_V01_ICE     $V01 256.0 8.0 "$Z"
vid BG_V17_CLIMB   "$V/yt_38ZUCf7EOVw_"*.mkv 408.0 5.0 "$FME"
vid BG_V09_SIL     "$V/yt_iUofEP4De1A_"*.mkv 19.0 2.3
vid BG_V01_CAMPWIND2 $V01 324.0 5.0 "$Z"
vid BG_V01_JUMAR   $V01 351.0 8.0 "$Z"
vid BG_X06_DRONE   "$V/pexels/pexels_19279025.mp4" 20.0 8.0
vid BG_V14_CLOUD   "$V/yt_f_BDtpTlpA8_"*.mkv 6.0 6.0
vid BG_V05_TENTS   "$V/yt_dCqP88vdcYQ_"*.mkv 35.0 10.0
vid BG_V17_CLIMB2  "$V/yt_38ZUCf7EOVw_"*.mkv 550.0 6.0 "$FME"
vid BG_V01_TENTS   $V01 243.0 8.0 "$Z"
vid BG_V15_FACE    "$V/yt_bGjoiidfxcU_"*.mkv 2.0 6.0
vid BG_X10_KTM     "$V/pexels/pexels_17437720.mp4" 1.0 14.0
vid BG_V08_ROAD    "$V/yt_etkRJMQ5Oj0_"*.mkv 10.0 9.0
vid BG_V01_FLAGS   $V01 148.0 7.0 "$Z"
vid BG_V08_ROAD2   "$V/yt_etkRJMQ5Oj0_"*.mkv 40.0 14.0
vid BG_V13_CAMP    "$V/yt_rz2NqKaVmC8_"*.mkv 0.0 6.0
vid BG_V18_SNOW    "$V/yt_md1S-dM1Oq8_"*.mkv 137.0 6.5
vid BG_V19_BC      "$V/yt_E0xgbYdroEY_"*.mkv 20.0 5.0
vid BG_V18_BC      "$V/yt_md1S-dM1Oq8_"*.mkv 10.0 6.0
vid BG_X02_END     "$V/pexels/pexels_35431339.mp4" 8.4 2.7
# (second pass, same day: spread V01/V18 so no source video returns within 90 s)
vid RM_BC_DUSK     "$V/yt_jguY5NfODRU_"*.mkv 8.0 3.5
vid BG_V07_C3      "$V/yt_A-fc0BObmLw_"*.mkv 57.0 3.5
vid BG_V13_FACE    "$V/yt_rz2NqKaVmC8_"*.mkv 16.0 6.0
vid BG_V09_FLAGS   "$V/yt_iUofEP4De1A_"*.mkv 0.0 4.3
vid BG_V09_CLOUD   "$V/yt_iUofEP4De1A_"*.mkv 38.0 5.0
# (third pass, after a frame check of every underlay: no faces, title cards, burnt-in captions or logos.
#  V01 times re-read from a 6 s contact sheet; real_media.md's V01 section list is approximate.)
vid BG_V01_SERAC1  $V01 66.5 5.0 "$Z"
vid BG_V01_SERAC2  $V01 205.0 5.0 "$Z"
vid BG_V01_CLOUDSEA $V01 199.5 3.5 "$Z"
vid BG_V01_SIL     $V01 132.0 5.0 "$Z"
vid BG_V01_SERAC3  $V01 340.0 5.0 "$Z"
vid BG_V01_FLAGS2  $V01 151.0 5.0 "$Z"
vid BG_X04_PEAK    "$V/pexels/pexels_29633317.mp4" 4.5 3.5
# ---- 7 Nov 2026, edit v3 (narration v5.4 re-time, faster setup/aftermath) -------------------
WEFP="$V/yt_k-6f0vhrSDU_WEF_Climate_Two_Degrees_section_34m50-50m30.mkv"
vid RM_V20         "$WEFP" 638.5 7.0                 # V20: her alone on the Davos panel, silent (B&W in the edit)
vid RM_V01_BCCLOUD $V01 287.0 4.2 "$Z"               # V01: Manaslu base camp under a clouded glacier, no people
