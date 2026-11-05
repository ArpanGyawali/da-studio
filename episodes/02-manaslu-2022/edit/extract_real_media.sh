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
