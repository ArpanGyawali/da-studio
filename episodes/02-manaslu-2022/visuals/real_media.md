# Real media for episode 02 (free licences only)

Hunt run 6 Nov 2026 under the CLAUDE.md rule "Media licences (updated 6 Nov 2026)". Allowed: PD, CC0, CC BY, CC BY-SA, government media, Pexels/Pixabay/Mixkit/Unsplash, YouTube CC BY **from the original owner's channel**, written owner permission. Not allowed: NC, re-uploads, other creators' footage, film/TV clips.

How each item was checked:
- **Commons:** licence and author were read from the file page itself (wikitext + `extmetadata`, API, 6 Nov 2026). Flickr-sourced files carry a passed FlickreviewR check (bot-verified on Flickr).
- **YouTube:** `status.license = creativeCommon` was read from the YouTube Data API for each video. The uploader is the expedition, climber or organisation shown in it (reasons in the table). Every video was downloaded, and a timestamped contact sheet of frames was viewed. Usable seconds below come from those sheets. **Re-check each cut at full speed before it goes in the edit.**
- **Pexels:** each page showed the creator and "Free" (Pexels licence) via WebFetch, 6 Nov 2026.

Storage: `/data/gpfs/projects/punim0406/da_media/ep02/photos/` (originals + `meta.json`) and `.../video/` (`yt_<id>_*.mkv` + `.info.json`; Pexels in `video/pexels/`). Nothing is in the repo.

Caption rule: the caption says what the item really is (place, year). Stock is never labelled as Manaslu or 2022. No name card over a visible person unless the file page names that person (P01 only). Strip the audio from every YouTube clip (German, Spanish, Italian narration; trailer music).

Shot-row numbers refer to `shots.md` (v4/v5 numbering).

---

## Top 10 (ranked)

1. **V20 – Hilaree O'Neill on the WEF Davos 2018 panel** (CC BY, official WEF channel). New footage of her, seated, name plate "O'NEILL", speaking for about 6.5 min. At about 45:27–46:17 she talks about the Sherpas killed in the Khumbu Icefall and the risk to Nepali climbing workers. That bridges her to the episode's second perspective (auto-captions only: **check by ear**).
2. **P01 – Jim Morrison, Gdynia, March 2026** (CC BY-SA 4.0). The only free-licence photo of Morrison found.
3. **P02 – Manaslu's shadow from about 8,000 m, summit morning, 27 Sep 2025** (CC BY-SA 4.0). What the top of Manaslu looks like on a clear day.
4. **V05/V06 – Marc Grün, Manaslu 2023** (CC BY, his own channel). Clean 4K footage of Camp 2 at sunrise and of base camp.
5. **V01/V02 – 2x14x8000 (Alberto Zerain), Manaslu 2016** (CC BY, official project channel). Fixed ropes, high camps in wind, seracs and base camp.
6. **V11 – A Simrik Air helicopter, Khumbu, 2011** (CC BY). The same operator later flew the 2022 search (S-list: Simrik Air, 30 Sep 2022).
7. **V12 – A helicopter lands at Everest base camp, 2012** (CC BY, John Carney).
8. **V10 – Chhewang Sherpa's own 12 s clip of Manaslu behind prayer flags** (CC BY). A Sherpa's own upload.
9. **V03 – Puja ceremony at Manaslu base camp, 2016** (CC BY, 2x14x8000). The Sherpa crew and climbers at the blessing.
10. **P07/P14 – Samdo village, 27 Sep 2022 (the morning after) and Laprak, Gorkha** (CC BY-SA 4.0). The valley that week, and Yukta Gurung's home village.

---

## A. Videos (usable)

| ID | What it shows | Year | Where in shots.md | Licence + exact credit | URL | Local path (punim0406/da_media/ep02/video/) | Usable seconds | Honest caption | Why original owner |
|---|---|---|---|---|---|---|---|---|---|
| V20 | Hilaree O'Neill on the WEF panel "Climate's Two Degrees of Separation" (with Al Gore, Christiana Figueres, Karuna Rana and others), Davos | 25 Jan 2018 | Row 12 (setup, alongside the portrait); Lens 2 rows 85–86 (Sherpa risk remark); an alternative to WEF talk clips | CC BY 3.0 (YouTube CC BY). "World Economic Forum, CC BY" | https://www.youtube.com/watch?v=k-6f0vhrSDU | `yt_k-6f0vhrSDU_WEF_Climate_Two_Degrees_section_34m50-50m30.mkv` (section only) + full auto-captions `.en.vtt` + `yt_k-6f0vhrSDU_auto_captions_34m50-50m30.txt` | Full-video times: 35:06–35:45 moderator introduces her; **42:50–49:20 she speaks** (Baffin Island 2005, caribou; **45:27–46:17 Khumbu Icefall, Sherpas killed, Nepal's climbing income**; 46:54–48:50 her ski town, "climbing routes are falling apart", Everest). Wide stage shots at 35:54 and 42:18 (section 1:04, 7:28). Subtract 34:50 for the section file | "Hilaree Nelson (then O'Neill), World Economic Forum, 2018" | Official WEF channel; the description lists her as a panellist |
| V05 | Camp 2 on Manaslu (~6,300 m) at sunrise: tents, sea of cloud, a Sherpa outside a tent | Oct 2023 | Row 18 (re-hook, with the 2022 Camp 2 still); row 31 or 98 (a real camp instead of one AI_SNOW_TENTS use) | CC BY. "Marc Grün Extrembergsteiger (YouTube), CC BY" | https://www.youtube.com/watch?v=dCqP88vdcYQ | `yt_dCqP88vdcYQ_Marc_Grun_…Basislager_2….mkv` | 0:15–0:33 wide camp and sunrise, no face; 0:35–0:47 tents and a Sherpa (no name card). Avoid 0:00–0:12 and 0:50 onward (selfie) | "Camp 2, Manaslu, 2023" | His own expedition vlog (day 18 of his 2023 climb, filmed by him) |
| V06 | Manaslu base camp: yellow mess tents, prayer flags, glacier and moraine under cloud; the kitchen crew | Oct 2023 | Row 37 (a real base camp in cloud instead of AI_BC_MIST); row 8 alternative | CC BY. "Marc Grün Extrembergsteiger (YouTube), CC BY" | https://www.youtube.com/watch?v=_rDMnPT9MYc | `yt__rDMnPT9MYc_Marc_Grun_…Basislager….mkv` | 0:12–0:40 tents and flags; 1:12–1:28 glacier and moraine; 1:42–1:54 tent with Nepal flag; 2:18–2:34 cloud over the peaks; 2:42–2:47 kitchen crew waving (faces, no name card) | "Manaslu base camp, 2023" | Same channel, day 13 of his climb |
| V07 | Camp 3 (~6,800 m), crevasse and tents behind him | Oct 2023 | Row 36 (background only) | CC BY, as above | https://www.youtube.com/watch?v=A-fc0BObmLw | `yt_A-fc0BObmLw_…Tag_23….mkv` | Selfie almost throughout; only ~0:57–1:00 without his face. **Weak** | "Camp 3, Manaslu, 2023" | Same channel |
| V08 | Minibus window view on the highway west of Kathmandu: river valley, trucks, villages | Oct 2023 | Row 10 (alternative to Gorkha trail); ep03 Trishuli teaser only if the creator confirms the stretch | CC BY, as above | https://www.youtube.com/watch?v=etkRJMQ5Oj0 | `yt_etkRJMQ5Oj0_…Busfahrt….mkv` | 0:00–1:06 all usable (window frame visible on the left) | "On the road west of Kathmandu, 2023" (never name the river unless verified) | Same channel |
| V01 | Manaslu climb: seracs under blue sky, POV shadow on a fixed rope, a climber on the fixed rope, high camp on a snow ridge in wind, tents and blue barrels, steep ice, base camp under the glacier, prayer flags | Sep–Oct 2016 | Rows 43/72 (real climbers on ropes instead of one AI_LINE_C3C4 use); rows 50/53 (rope); row 31 (camp in wind) | CC BY. "2x14x8000 / Alberto Zerain (YouTube), CC BY" | https://www.youtube.com/watch?v=A1SAKQe_E-U | `yt_A1SAKQe_E-U_2x14x8000_Alberto_Zerain_Expedicion_Manaslu.mkv` | 0:00–0:13 seracs; 1:07–1:20 POV on rope; 2:01–2:14 climber on rope; 2:15–2:27 camp; 2:28–2:41 flags + peaks; 3:09–3:21 and 5:24–5:36 high camp in wind; 3:36–3:48 and 5:51–6:03 jumar POV; 4:03–4:15 tents/barrels; 4:16–4:29 steep ice; 4:43–4:56 base camp. Skip 0:27, 1:48, 2:42, 4:57 (hotel and town). **A burnt-in lower third ("Alberto Zerain, alpinista / www.2x14x8000.com") sits bottom-left on every shot: crop/zoom about 1.25× or cover with our own band** | "Manaslu, 2016" | Official 2x14x8000 project channel (Oiarzabal/Zerain), and Zerain appears in the footage |
| V02 | Short Zerain clip: climber at a high camp, seracs, base camp tents at dusk, prayer flags against the peaks | 2016 | Row 8 or 102 (memorial background: dusk camp) | CC BY, as V01 | https://www.youtube.com/watch?v=jguY5NfODRU | `yt_jguY5NfODRU_…Declaraciones….mkv` | 0:00–0:03, 0:04–0:07 seracs, **0:08–0:11 base camp at dusk**, 0:12–0:15 flags; no lower third seen. Ends 0:22 on a logo | "Manaslu base camp, 2016" | Same channel |
| V03 | Puja (blessing) at Manaslu base camp: a lama reads, the Sherpa crew and climbers sit on the moraine | 1 Oct 2016 (upload) | Lens 2 / row 86 ("hired high-altitude workers"), or DP1 before "She goes back up" (no names over it) | CC BY, as V01 | https://www.youtube.com/watch?v=o5ffk_e39T4 | `yt_o5ffk_e39T4_…Campo_Base_del_Manaslu.mkv` | 0:00–5:10, one static shot (pick any 6–8 s). Ends on a logo at 5:16 | "Puja ceremony, Manaslu base camp, 2016" | Same channel |
| V04 | 360° "summit" video (already in sources.md) | 2016 | Row 23 | CC BY, "2x14x8000, CC BY" | https://www.youtube.com/watch?v=e8oQdj1oAGs | `yt_e8oQdj1oAGs_….mkv` | As in shots.md (fore-summit) | "Where most climbers stopped, 2016" | Same channel |
| V09 | Danilo Callegari's Manaslu trailer: prayer flags on the glacier, base camp tents in snow, a silhouette on a ridge in cloud, view over cloud, climbers at a camp, ladder over a crevasse | 2016 climb, uploaded 2017 | Row 8, 37 or 102 (atmosphere); row 53 (ladder) | CC BY. "Danilo Callegari (YouTube), CC BY" | https://www.youtube.com/watch?v=iUofEP4De1A | `yt_iUofEP4De1A_Danilo_Callegari_….mkv` | 0:00–0:04 flags; 0:04–0:07 base camp in snow; 0:19–0:21 silhouette; 0:38–0:40 cloud sea; 0:40–0:43 climbers; 0:48–0:50 ladder. **Mute (trailer music)** | "Manaslu, 2016" | His own film trailer; credits say "riprese di Danilo Callegari" (filmed by) |
| V10 | Manaslu behind prayer flags, blue sky, from the base camp side | 18 Nov 2020 | Row 8 (moving version of the base camp still); row 19 | CC BY. "Chhewang Sherpa (YouTube), CC BY" | https://www.youtube.com/watch?v=_u4OXm4AgLM | `yt__u4OXm4AgLM_CHHEWANG_sherpa_manaslu_clear_view.mkv` | 0:00–0:11 (whole clip, handheld) | "Manaslu, 2020" | A Sherpa's personal channel of his own phone clips (Manaslu, Dhaulagiri, Everest Camp 2) |
| V11 | Simrik Air Bell 206 (Nepali livery "सिमरिक एयर") on a Khumbu helipad, take-off; in-flight views down the valleys | Nov 2011 | Rows 78 and 90 (a real helicopter instead of one or both AI_HELI_CLOUD uses) | CC BY. "sake00700 (YouTube), CC BY" | https://www.youtube.com/watch?v=yyHFsTxcXZk | `yt_yyHFsTxcXZk_sake00700_….mkv` | 0:00–1:48 in-flight (window frame visible); **3:36–5:10 helicopter on the pad, pilot, take-off at ~5:02** | "A Simrik Air helicopter, Khumbu, 2011" (never "the 2022 search") | Passenger's own ride video (title: "with pilot Simon Moro") |
| V12 | A helicopter (AS350) approaches and lands at Everest base camp; Khumbu wall | 2012 | Rows 78/90 | CC BY. "John Carney (YouTube), CC BY" | https://www.youtube.com/watch?v=GESbVUEHfz4 | `yt_GESbVUEHfz4_John_Carney_e12_on_the_heli_pad.mkv` | 0:12–0:25 mountain wall; **0:55–1:15 approach and landing** | "A helicopter lands at Everest base camp, 2012" | Climber's own Everest 2012 ("e12") clip series |
| V13 | Everest Camp 2: tents, Western Cwm, Lhotse Face | 2012 | Row 47 alternative (crowded camp) | CC BY, as V12 | https://www.youtube.com/watch?v=rz2NqKaVmC8 | `yt_rz2NqKaVmC8_John_Carney_e12_camp_2_helli_rescue.mkv` | 0:00–0:10, 0:24–0:30 camp; 0:16–0:22 face. The title says "heli rescue", but no helicopter is visible in the sheet | "Camp 2, Everest, 2012" | Same series |
| V14 | Two climbers on a narrow corniced summit ridge; sea of cloud | Uploaded 2015, mountain not stated | Row 26 ("a knife-edge without a rope"), illustrative only | CC BY, as V12 | https://www.youtube.com/watch?v=f_BDtpTlpA8 | `yt_f_BDtpTlpA8_John_Carney_39b_Summit_Ridge.mkv` | 0:00–0:05 ridge; 0:06–0:12 clouds | "A summit ridge (illustrative)". Mountain `[VERIFY]`: not Himalaya-proven | Same channel |
| V15 | Climbers on the Lhotse Face fixed lines in wind; Camp 3 tents (low resolution) | June 2008 | Rows 43/72 alternative (line of climbers), small in frame | CC BY. "Alan Arnette (YouTube), CC BY" | https://www.youtube.com/watch?v=bGjoiidfxcU | `yt_bGjoiidfxcU_Alan_Arnette_….mkv` | 0:02–0:10, 0:14–0:32 (title card at 0:11); 0:47–0:52 camp. SD only | "Lhotse Face, Everest, 2008" | Arnette's own climb (he is cited in sources.md) |
| V16 | South Col at 8,000 m (not reviewed frame by frame, SD) | 2008 | Lead only | CC BY, as V15 | https://www.youtube.com/watch?v=t7e6GyU8TTQ | `yt_t7e6GyU8TTQ_….mkv` | `[VERIFY]` | "South Col, Everest, 2008" | Same |
| V17 | FFME women's team, Langtang 2012: porters carrying loads, puja, climbing, high camps | 2012 | Row 86 (porters and loads, alternative to own footage) | CC BY. "FFME (Fédération française de la montagne et de l'escalade), CC BY" | https://www.youtube.com/watch?v=38ZUCf7EOVw | `yt_38ZUCf7EOVw_FFME_….mkv` | Porters 1:42–1:50, 2:22–2:30, 2:43–2:50, 3:24–3:30; puja 4:25–4:35; climbing 6:48–6:55, 9:10–9:18. **"fme" bug top-right throughout: crop** | "Porters in the Langtang region, 2012" | Official federation channel |
| V18 | Everest base camp, spring 2022: moraine, tents, **an avalanche cloud on the Khumbu wall** | Spring 2022 | Row 73 (real avalanche cloud, instead of or beside AI_SLOPE_RELEASE) | CC BY. "Hedayet Ali (YouTube), CC BY" | https://www.youtube.com/watch?v=md1S-dM1Oq8 | `yt_md1S-dM1Oq8_Hedayet_Ali_….mkv` | Mostly burnt-in captions. Clean: ~0:10–0:22 base camp; **~1:02–1:07 avalanche cloud** (caption "Avalanche" before it, so check the frames); ~2:17–2:30 tents after snow | "An avalanche near Everest base camp, 2022" (never "Manaslu") | His own Everest 2022 playlist |
| V19 | Expedition base camp: yellow mess tents on moraine below the icefall | 2017 | Rows 8/37 alternative | CC BY. "Derek-Jan Franse (YouTube), CC BY" | https://www.youtube.com/watch?v=E0xgbYdroEY | `yt_E0xgbYdroEY_….mkv` | 0:00–1:42, clean | "Everest base camp, 2017" | Personal channel, handheld walk-round |

### Stock video (Pexels licence: free, commercial; credit optional, given anyway)

| ID | What it shows | Where | Credit | URL | Local path (video/pexels/) | Caption |
|---|---|---|---|---|---|---|
| X01 | Skiers skinning up an alpine ridge (vertical 9:16) | Shorts; row 13 if cropped | Kassandre Pedro / Pexels | https://www.pexels.com/video/skiers-exploring-alpine-mountain-range-32038972/ | `pexels_32038972.mp4` | "Illustrative footage" |
| X02 | Ski tourer on a snowy trail, Utah (4K) | Rows 13/45 | Alex Moliski / Pexels | https://www.pexels.com/video/winter-backcountry-skiing-adventure-in-utah-35431339/ | `pexels_35431339.mp4` | "Illustrative footage" |
| X03 | Two ski tourers from behind in aspens, Utah (4K) | Row 45 | Alex Moliski / Pexels (same series; page not opened separately) | https://www.pexels.com/video/winter-backcountry-skiing-adventure-in-utah-35431340/ | `pexels_35431340.mp4` | "Illustrative footage" |
| X04 | Himalayan peak in Nepal, cloud band (4K, 8 s) | Pattern-interrupt B-roll | Chandra Man Dongol / Pexels | https://www.pexels.com/video/majestic-himalayan-mountain-peak-in-nepal-29633317/ | `pexels_29633317.mp4` | "Nepal Himalaya" (not Manaslu) |
| X05 | Ama Dablam in cloud | B-roll | Pexels (creator not opened) | https://www.pexels.com/video/dramatic-clouds-over-mount-ama-dablam-29632693/ | `pexels_29632693.mp4` | "Ama Dablam, Nepal" |
| X06 | Drone over Lobuche, Nepal (4K, 40 s) | B-roll (high-mountain movement) | Nepal in Frame / Pexels | https://www.pexels.com/video/lobuche-mountain-in-nepal-drone-19279025/ | `pexels_19279025.mp4` | "Lobuche, Nepal" |
| X07 | Snow peaks in drifting fog | Row 31/37 mood | Pexels (creator not opened) | https://www.pexels.com/video/snow-capped-peaks-in-foggy-himalayan-landscape-31677824/ | `pexels_31677824.mp4` | "Illustrative footage" |
| X08, X09 | Swayambhunath stupa and temples (vertical) | Backup for row 91 and Shorts (own footage first) | Pexels (creators not opened) | https://www.pexels.com/video/exploring-swayambhunath-stupa-in-kathmandu-35847876/ · https://www.pexels.com/video/swayambhunath-stupa-in-kathmandu-nepal-36059788/ | `pexels_35847876.mp4`, `pexels_36059788.mp4` | "Swayambhunath, Kathmandu" |
| X10 | Kathmandu valley, city and hills | Row 91 / close (own footage first) | Pexels (creator not opened) | https://www.pexels.com/video/the-city-of-kathmandu-is-surrounded-by-mountains-17437720/ | `pexels_17437720.mp4` | "Kathmandu" |

Open each "creator not opened" page once and copy the name into credits before use.

---

## B. Photos (usable; all on Wikimedia Commons)

| ID | What it shows | Date | Where in shots.md | Licence + exact credit | URL | Local file (photos/) | Honest caption |
|---|---|---|---|---|---|---|---|
| P01 | **Jim Morrison** holding the Colossus Award (for the 2025 Hornbein Couloir ski), Gdynia, Poland | 21 Mar 2026 | Row 96 (Hornbein "skied 2025"); aftermath/close. Name card allowed: the file page names him | CC BY-SA 4.0, "Marcin Sochacki (Wanted), CC BY-SA 4.0" | https://commons.wikimedia.org/wiki/File:Jim_Morrison_(mountaineer),_Colossus_Award,_Gdynia,_Poland.jpg | `Jim_Morrison_(mountaineer),_Colossus_Award,_Gdynia,_Poland.jpg` | "Jim Morrison, March 2026" |
| P02 | Manaslu's triangular shadow on the sea of cloud, photographed from about 8,000 m during an ascent | 27 Sep 2025, 06:05 | Row 56 ("But higher up…") or row 59 ("8,000 feet of air below"); cold open | CC BY-SA 4.0, "AngeliSherpa, CC BY-SA 4.0" | https://commons.wikimedia.org/wiki/File:Shadow_of_Mt.Manaslu.jpg | `Shadow_of_Mt.Manaslu.jpg` | "From near Manaslu's top, 2025" |
| P03 | A climber in a red down suit with oxygen on the fixed rope near Manaslu's top | 3 Oct 2011 | Rows 54/63 (fixed ropes); row 26 alternative. No name card (shown as an anonymous climber) | CC BY-SA 4.0, "8848hehe, CC BY-SA 4.0" | https://commons.wikimedia.org/wiki/File:Herbert_Hellmuth_Gipfel_Manaslu.jpg | `Herbert_Hellmuth_Gipfel_Manaslu.jpg` | "On the fixed rope near Manaslu's top, 2011" |
| P04 | Two climbers with a flag, tight portrait, "summit of Manaslu" | 26 Sep 2019 | Weak; row 22 alternative ("where almost everyone stopped"; 2019 = fore-summit era `[VERIFY]`) | CC BY-SA 4.0, "Project8000, CC BY-SA 4.0" | https://commons.wikimedia.org/wiki/File:Vladimir_Pavlov_(right)_and_Sebastian_Trudel_(left)_on_the_summit_of_Manaslu_8163m._on_26._September_2019.jpg | `Vladimir_Pavlov_…2019.jpg` | "Manaslu, 2019" |
| P05 | Manaslu, Ngadi Chuli and Himalchuli above cloud, from an aircraft | 25 Oct 2013 | Rows 8/19/56 alternative | CC BY-SA 3.0, "Solundir, CC BY-SA 3.0" | https://commons.wikimedia.org/wiki/File:Manaslu_Himal_air_view.jpg | `Manaslu_Himal_air_view.jpg` | "The Manaslu massif from the air, 2013" |
| P06 | Manaslu at dawn, clear sky (from a base camp trek) | 15 Oct 2006 | Row 102 memorial background | CC BY 2.0, "Ben Tubby, CC BY 2.0" | https://commons.wikimedia.org/wiki/File:Manaslu,_from_base_camp_trip.jpg | `Manaslu,_from_base_camp_trip.jpg` | "Manaslu" |
| P07 | Samdo village and the Budhi Gandaki valley below Manaslu | **27 Sep 2022, 08:15** (the morning after) | Rows 88–90 (search days) | CC BY-SA 4.0, "Shivagautam1, CC BY-SA 4.0" | https://commons.wikimedia.org/wiki/File:Breathtaking_samdo_village,_Manaslu_circuit_trek_Nepal.jpg | `Breathtaking_samdo_village,_Manaslu_circuit_trek_Nepal.jpg` | "Samdo, below Manaslu, 27 September 2022" |
| P08 | The upper Manaslu valley with a trekker | 28 Sep 2022 | Row 88/90 | CC BY-SA 4.0, "Shivagautam1, CC BY-SA 4.0" | https://commons.wikimedia.org/wiki/File:Majestic_view_during_manaslu_circuit_trek_Nepal.jpg | `Majestic_view_during_manaslu_circuit_trek_Nepal.jpg` | "Manaslu valley, 28 September 2022" |
| P09 | A hand with prayer beads at a waterfall (Manaslu circuit) | 24 Sep 2022 | Low relevance; spare | CC BY-SA 4.0, "Shivagautam1, CC BY-SA 4.0" | https://commons.wikimedia.org/wiki/File:Faith_Belief_and_nature_at_one_place_-_Manaslu_circuit_trek_Nepal.jpg | `Faith_Belief_…jpg` | "Manaslu circuit, September 2022" |
| P10 | Birendra Lake under Manaslu's glaciers (13,537 px panorama) | 20 Nov 2022 | Row 19 or 102 (slow pan) | CC BY-SA 4.0, "Sangyam adventurer, CC BY-SA 4.0" | https://commons.wikimedia.org/wiki/File:Birendra_lake_and_Mt._Manaslu.jpg | `Birendra_lake_and_Mt._Manaslu.jpg` | "Birendra Lake below Manaslu, 2022" |
| P11 | Manaslu summit area from Samdo | 17 May 2019 | Row 21/26 reference | CC BY-SA 4.0, "Hendrikz, CC BY-SA 4.0" | https://commons.wikimedia.org/wiki/File:Gipfel_des_Manaslu_von_Samdo_aus.jpg | `Gipfel_des_Manaslu_von_Samdo_aus.jpg` | "Manaslu from Samdo, 2019" |
| P12 | Samagaon village houses below the peaks | 1 Jun 2024 | Row 19 | CC BY-SA 4.0, "Nabin K. Sapkota, CC BY-SA 4.0" | https://commons.wikimedia.org/wiki/File:Samagaun_Village_Manaslu_Circuit_04.jpg | `Samagaun_Village_Manaslu_Circuit_04.jpg` | "Samagaon, 2024" |
| P13 | Gateway chorten into Samagaon (Ro), Manaslu behind | 11 Oct 2012 | Row 19 (strong alternative) | CC BY-SA 4.0, "Sonam Lama, CC BY-SA 4.0" | https://commons.wikimedia.org/wiki/File:Khanyi_(the_gateway_chorten)_to_Ro_(Samagaun),_Gorkha.jpg | `Khanyi_(the_gateway_chorten)_to_Ro_(Samagaun),_Gorkha.jpg` | "The gateway to Samagaon, Gorkha" |
| P14 | **Laprak village**, Gorkha, in cloud | 18 Oct 2021 | Rows 27 and 95 (Yukta Gurung cards, replacing a generic Gorkha still) | CC BY-SA 4.0, "Suzalgurungz, CC BY-SA 4.0" | https://commons.wikimedia.org/wiki/File:Laprak.jpg | `Laprak.jpg` | "Laprak, Gorkha, 2021" |
| P15 | A helicopter lifts off at Everest base camp, Nuptse behind | 13 May 2016 | Rows 78/90 | CC BY-SA 4.0, "Daniel Oberhaus, CC BY-SA 4.0" | https://commons.wikimedia.org/wiki/File:A_Helicopter_Leaves_Everest_Base_Camp.jpg | `A_Helicopter_Leaves_Everest_Base_Camp.jpg` | "A helicopter at Everest base camp, 2016" |
| P16 | A helicopter evacuation near Namche (altitude sickness), people watching | Nov 2013 | Rows 78/90 | CC BY 2.0, "valcker, CC BY 2.0" (Flickr, review passed) | https://commons.wikimedia.org/wiki/File:Helicopter_evac_in_Himalaya_evacuation_of_an_old_man_suffering_altitude_sickness._(12192425724).jpg | `Helicopter_evac_in_Himalaya_…(12192425724).jpg` | "A helicopter evacuation in the Khumbu, 2013" |
| P17 | Seven Summit Treks tents lit at night, Everest base camp, Pumori behind | 2 May 2018 | Row 98 (night camp; with or instead of AI_SNOW_TENTS) | CC BY-SA 4.0, "Iamthanes, CC BY-SA 4.0" | https://commons.wikimedia.org/wiki/File:Lit_Tents_of_Seven_Summit_Treks_seen_at_Everest_Basecamp,_background_Pumori_mountain.jpg | `Lit_Tents_of_Seven_Summit_Treks_…jpg` | "Expedition tents at night, Everest base camp, 2018" |
| P18 | A porter carrying a heavy load, Everest region | 17 Oct 2014 | Row 86 / Lens 2 | CC BY-SA 4.0, "Agnes Kwong, CC BY-SA 4.0" | https://commons.wikimedia.org/wiki/File:A_porter_carrying_a_heavy_load_in_the_Everest_region,_Nepal.jpg | `A_porter_carrying_a_heavy_load_in_the_Everest_region,_Nepal.jpg` | "A porter in the Everest region, 2014" |
| P19 | Two porters with loads near Lobuche | 3 May 2015 | Row 86 / Lens 2 | CC BY-SA 3.0, "Niklassletteland, CC BY-SA 3.0" | https://commons.wikimedia.org/wiki/File:Sherpas_on_the_Trail_Nearing_Lobuche,_Nepal.jpg | `Sherpas_on_the_Trail_Nearing_Lobuche,_Nepal.jpg` | "Porters near Lobuche, 2015" |
| P20 | Porters on a trail below Gandharwa Chuli (Annapurna) | 23 Oct 2022 | Row 86 | CC BY-SA 4.0, "Mithunkunwar9, CC BY-SA 4.0" | https://commons.wikimedia.org/wiki/File:Mountain_and_porter.jpg | `Mountain_and_porter.jpg` | "Porters, Annapurna region, 2022" |
| P21 | A porter carrying a huge sack through a Kathmandu street (black and white) | 1 Dec 2015 | Row 86 (Kathmandu, alternative to own footage) | CC BY 2.0, "Juan Antonio Segal, CC BY 2.0" (Flickr, review passed) | https://commons.wikimedia.org/wiki/File:Kathmandu,_Nepal_(23165472214).jpg | `Kathmandu,_Nepal_(23165472214).jpg` | "Kathmandu, 2015" |
| P22 | Lhotse west face with a climber in front | 10 Oct 2023 | Weak; rows 14/62 (Lhotse pin background) | CC0, "Reenabhattimountaineer (CC0)" | https://commons.wikimedia.org/wiki/File:Lhotse,_8,516_m_(27,940_ft),_Lhotse%27s_Western_Face.jpg | (in photos/) | "Lhotse" |
| P23 | Swayambhunath stupa, close | 2 Jun 2019 | Row 91 backup | CC BY-SA 4.0, "Rishika Rajak, CC BY-SA 4.0" | https://commons.wikimedia.org/wiki/File:Half_face_of_Swayambu.jpg | (in photos/) | "Swayambhunath, Kathmandu" |
| P24 | Sunset rays near Swayambhunath | 7 Oct 2024 | Row 91 backup | CC BY 4.0, "Immanuelle, CC BY 4.0" | https://commons.wikimedia.org/wiki/File:Rays_of_Sunset_near_Swayambhunath-3.jpg | (in photos/) | "Near Swayambhunath, Kathmandu" |
| P25 | Manaslu at sunrise | 12 Apr 2022 | Row 102 | CC BY-SA 4.0, "Nirojsedhai, CC BY-SA 4.0" | https://commons.wikimedia.org/wiki/File:Sunrise_Manaslu.jpg | (in photos/) | "Manaslu at sunrise, 2022" |
| P26 | Manaslu, Thulagi Chuli and Ngadi Chuli at last light from Timang (derivative crop of "Manaslu from Timang", people cropped out; 947 px) | 13 Jul 2010 (upload) | Edit v3: row 70 ("Only Morrison has given a full first-hand account"), drained to grey | CC BY-SA 2.0, "Gregw66; derivative work Rupert Pupkin, CC BY-SA 2.0" | https://commons.wikimedia.org/wiki/File:Manaslu_-_Thulagi_Chuli_-_Ngadi_Chuli.jpg | (in stills/) | (no caption: inside the fall) |


CC BY-SA note: a CC BY-SA still placed inside our video is a "collection" use, so the video does not become BY-SA. Credit author + licence + link in the pinned comment / description.

---

## C. Rejected (do not use)

| Item | Reason |
|---|---|
| WEF Davos 2018 Flickr photos of Hilaree O'Neill (Ciaran McCrickard) | CC BY-NC-SA 2.0: NC. Use frames from V20 / the CC BY talk instead, or ask WEF (permission list) |
| Joe Parks, "TNF / NatGeo Everest Team" (Flickr) | CC BY-NC 2.0: NC |
| Mark Horrell, 2011 Manaslu set (Flickr) | CC BY-NC-SA 2.0: NC. On the permission list |
| "Ilya Chvalaev Manaslu 2025.jpg" (Commons) | Source is a newspaper page (kp.ru); the uploader's CC claim is not proven to come from the rights holder. Unclear |
| "Christine Vogondy au sommet du Manaslu, au Pakistan.png" (Commons) | Promotional text, a wrong country in the title, and the origin is unclear |
| "Conquest of Manaslu.JPG" (1956 stamp) | Not PD in the US (URAA) |
| 2x14x8000 "Alberto Zerain desde el Campo Base" (1QfzKICHy38) | Audio interview over a logo: no footage (downloaded, then deleted) |
| Владимир Стребежев "Вершина Манаслу" (gWdYPKPSjQw) | A song video with composited photos of mixed, unknown origin (deleted) |
| newnepal Laprak, "Manaslu Circuit Trek Through Barpak, Laprak, Singla" (2r-OM1LR05Q) and other uploads on that channel | Slideshow mixing text cards and images of unclear origin, almost no Laprak footage (deleted) |
| flykik99 "Expedition @ 7'200 m, October 2009" (t1juQ7KfKgw) | A Baruntse photo slideshow with text and a commercial music credit; not Manaslu (deleted) |
| Climber's Words / GAPT channel (cjB8ZmpfoVU, XXsfpkusD0g, NeukyzMB5lA) | Re-uploads: "Video: @mountain.trekking", "Video: @pasang_rinzee", plus commercial songs. Ask the original filmers instead |
| Adventure & Kailash Tour, Kailash Tour Package, Mount Kailash Tour 2023 (BIVQLiyM3_A, 09NGXHhavUI, Rr0LqCmhGcU …) | Agency compilations with misleading years in titles; footage origin unknown |
| News18 Punjab Manaslu avalanche videos (H6xxDZL5qBM, jqFDa9AKrAE, 2DY9uvXE1Oc) | TV news built from agency and social footage: not the original owner |
| AlpenAcademy (VMeH-V5U6e0, yn6TxsZQPeQ) | Educational channel mixing third-party footage (as in gap_search.md) |
| himalayanheli "x-treme skiing in the Himalayas" (wdAqe-eob6g) | Credits "vertical zoo films 2003": not the uploader's footage |
| Lelonggalong Project "Everest rescue" (OfCGtOeVPL8, tWuDe2j__1E) | Generic text, origin not shown. Unclear |
| Ujjwal Singh "Simrik Air Helicopter Services" (e-1w_NfONbw) | Looks like a compiled promo; origin unclear |
| SUMMIT TRAGEDY, FROZEN ABYSS, Terror Twin, Everest Mystery (CC-flagged docs) | Other creators' documentaries: never |
| Pexels helicopter clips 29484481, 33072664 | The location is not Nepal or not stated (Pokhara/Tawang/Alps tags). The real Nepal helicopters V11/V12 are better |
| Commons "Beautiful footage of the Himalayas.webm" | Aerial from a plane window, taken from YouTube nyevig2AyN4; not reviewed. Lead only |
| Flickr search via the API | Not done: the automated route was blocked in this session. The creator can search Flickr by hand (see below) |

---

## D. How the creator can help (finding more CC BY clips by hand)

**YouTube filter steps (desktop):** search a term → **Filters** (top right of the results) → under **Features** pick **Creative Commons** → optionally under **Upload date / Type** pick "Video". On a phone the filter is under ⋮ → Search filters → Features → Creative Commons.

**Check every video before you note it:**
1. Licence line: open the description ("…more") and scroll to the bottom. It must say **"Licence: Creative Commons Attribution licence (reuse allowed)"**. If it says "Standard YouTube Licence", stop (permission list instead).
2. Original uploader: the channel must be the person, team or organisation that filmed it (their own expedition, their face or voice in it, a consistent series). Reject compilations, "Top 10" channels, news channels, channels whose description says "Video: @someone" or "credit to", and videos with burnt-in logos of other brands or films.
3. Nothing third-party inside: no film or TV clips, no other channels' footage, and no music we would keep (we always mute).
4. Record it: URL, channel name, upload date, the **exact seconds** you want (e.g. 1:12–1:24), what the shot shows, and a **screenshot of the licence line** together with the channel name. Save screenshots to `punim0406/da_media/ep02/licence_screens/` and add a row to the tables above (I can do the row if you send the URL and seconds).

**Search terms most likely to surface Nepali climbers' and operators' own uploads** (use each with the Creative Commons filter):
- English: "Manaslu expedition", "Manaslu summit day", "Manaslu camp 3", "Manaslu base camp puja", "Samagaon", "Manaslu rope fixing", "Sherpa rope fixing team", "high altitude porter Nepal", "Simrik Air rescue", "Kailash Helicopter rescue", "Laprak Gorkha", "Sankhuwasabha village", "Gorkha earthquake Laprak".
- Nepali: "मनास्लु हिमाल", "मनास्लु आरोहण", "मनास्लु बेस क्याम्प", "सामागाउँ", "शेर्पा आरोही", "हिमाल आरोहण", "हेलिकप्टर उद्धार", "लाप्राक गोरखा", "संखुवासभा", "हिमाली भरिया".
- Names: "Mingma G Manaslu", "Saila Mingma", "Pasang Rinzee", "Chhewang Sherpa", "Nims Purja Manaslu", "Seven Summit Treks Manaslu", "Imagine Nepal Manaslu".

**Flickr by hand:** flickr.com/search → type "Manaslu" → **Any license** menu → "All creative commons" → then open each photo and keep only "Attribution" or "Attribution-ShareAlike" (or "No known copyright restrictions" / "Public Domain"). Anything with "NonCommercial" goes on the permission list.

**Commons:** https://commons.wikimedia.org/wiki/Category:Manaslu and Category:Mountaineering_at_Manaslu are checked. New uploads appear every season; filter by "Files with coordinates" or the 2022 category.

## Permitted by the owner (creator, 7 Nov 2026; permission_kit.md §7) — in the publishable cut since edit v3

| ID | Item | Where in the cut | Credit (pinned comment) | Source / files |
| --- | --- | --- | --- | --- |
| PM1 | Mountaineer Sandip: the 26 Sep 2022 avalanche on Manaslu, vertical phone clip, no people in frame (tiny dark specks low in the first seconds read as rocks or poles; creator to confirm by eye) | 10:51–10:57, after "another slope breaks" through "Here, between Camp 3 and Camp 4…" (replaces V18) | "Video: Mountaineer Sandip" | https://www.youtube.com/watch?v=NGwfFxpbKUY 0:00–0:16 · `da_media/ep02/permitted/sandip_NGwfFxpbKUY.webm` → `media_edit/PM_SANDIP.mp4` (file 2.0–15.0 s, 16:9 band y 170–512 of 608×1080: the burnt-in title "Avalanche in mt.Manaslu 2022" is outside the band) |
| PM2 | Mount Everest 8848.86M: the slope after the release (an empty orange tent, spindrift) and an oxygen cylinder sliding down; every frame checked, no person | 10:57 "More than thirteen people are swept away"; 11:00 "…The climbers nearby start digging" | "Video: Mount Everest 8848.86M" | https://www.youtube.com/watch?v=ylu2MmB7BWc ~0:37–0:40 and ~0:49–0:51 · `permitted/ylu2MmB7BWc_035-053.webm` (downloaded from a keyframe, so file t ≈ source t − 30 s) → `PM_YLU_SLOPE.mp4` (file 7.0–10.2 s), `PM_YLU_CYL.mp4` (file 18.6–21.5 s; climbers are on screen just before 18.25 s: never extend earlier) |
| PM3 | Pasang Rinzee Sherpa: helicopter clips, 26–27 Sep 2022 (IG stories) | 11:50 "Helicopters are close" — placeholder tagged "Pasang Rinzee Sherpa (file to come)" over V12 | "Video: Pasang Rinzee Sherpa" | no file yet |
