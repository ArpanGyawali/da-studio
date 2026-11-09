# Publishing guide: Episode 02, Manaslu 2022

Follow it top to bottom. Times are given as **NPT (Kathmandu)** and **ET (US Eastern, EST)**: NPT = ET + 10 h 45 min;
UK = ET + 5 h; India = NPT − 15 min. YouTube moves buttons now and then; where this guide says "if you see…", the option
may be named differently or not exist yet for a new channel. Skip it, don't hunt.

**Launch (recommended, creator decides): Thursday 19 November 2026, 21:45 NPT = 11:00 ET** (= 16:00 UK, 21:30 India;
scheduled upload, not a Premiere). Shorts: Fri 20 ③, Sat 21 ①, Sun 22 ②, Mon 23 ④ at **20:45 NPT = 10:00 ET**
(= 15:00 UK, 20:30 India). Same slots as episode 01 (`../../01-everest-1996/publish/posting_schedule_research.md`).
If the creator picks Thu 12 Nov instead, shift every date by −7 days; the times stay.

Every text to paste is in **§8** at the end.

---

## 1. Pre-flight (by the day before launch)

### 1.1 Files (paths from the repo root `decision_altitude/` unless absolute)
| # | What | File | Check |
| --- | --- | --- | --- |
| 1 | Long video | `/data/gpfs/projects/punim0406/da_render/ep02_edit/v5/Ep02-Episode_v5_1080p_mix_v5.mp4` | 16:56, 1080p30. **If Claude re-renders v5 with the "Audio also in Hindi (हिंदी)" title-card line, use that newer file.** Never the 540p or v4 files. |
| 2 | Hindi dub | `episodes/02-manaslu-2022/dub_hi/ep02_mix_hi.m4a` | The **newest** file (one-word re-render in progress; the 8 Nov file is the old one). Length 1016.32 s. Creator has listened and approved. |
| 3 | Subtitles | `episodes/02-manaslu-2022/edit/captions_en.srt`, `captions_hi.srt`, `captions_ne.srt` | HI/NE checked by native speakers. |
| 4 | Thumbnails | `renders/02-manaslu-2022/thumbs/ThumbEp02-A2-fourdays-climber.png` (A2), `ThumbEp02-C2-sixmetres-photo.png` (C2), `ThumbEp02-D-fourdays-portrait.png` (D) | 1280×720, < 2 MB |
| 5 | Shorts | `/data/gpfs/projects/punim0406/da_shorts/ep02/final/Ep02-Short-3-TwoNames.mp4`, `Ep02-Short-1-SheSaidNo.mp4`, `Ep02-Short-2-SixMetres.mp4`, `Ep02-Short-4-TwoWays.mp4` | no `_v1/_v2/_v3` files |
| 6 | Shorts covers | `/data/gpfs/projects/punim0406/da_shorts/ep02/covers/Ep02-Short-3-TwoNames-Cover.jpg`, `…-1-SheSaidNo-Cover.jpg`, `…-2-SixMetres-Cover.jpg`, `…-4-TwoWays-Cover.jpg` | 1080×1920 |
| 7 | Text | this file, §8 | Hindi checked |

### 1.2 Rights and disclosure (tick each)
- [ ] AI disclosure: AI narrator voice (English and Hindi), realistic Flow/Veo reconstructions, Gemini images in the
      thumbnails and two Shorts covers → **"Altered or synthetic content: Yes" on every upload, every platform.**
- [ ] Pre-publish permission checklist in `README.md` §6 ticked: every pending owner has been **asked before publishing**;
      the Mount Everest 8848.86M screenshot is saved.
- [ ] Credits in the pinned comment (§8.4) → pin it the moment the video is live.
- [ ] Music: the original score (owned by the channel) and procedural/CC0 sound effects. No library tracks, so nothing
      should be claimed or muted on any platform.

### 1.3 Channel settings (once)
- Studio → **Settings → Upload defaults:** **Category Entertainment** (changed from Education on 5 Nov; episode 01 can be
  switched to Entertainment in its Details at any time) · Language English · Caption certification "never aired on TV in
  the US" · Comments "Hold potentially inappropriate comments for review".
- Everything else is already set from episode 01 (profile, About, Advanced features).

### 1.4 Monetisation
Ads need the YouTube Partner Program (1,000 subscribers + 4,000 watch hours). Until then there is **no ad step**. The
breaks are built into the picture: **5:37** (black 5:36.9–5:38.0) and **12:46.5** (black 12:46.5–12:47.0, only half a
second: place the break on the black frame, not at 12:46.0). When accepted: Studio → video → Monetisation → Ad breaks →
add these two, remove automatic breaks inside scenes, keep the pre-roll.

---

## 2. YouTube long video (desktop Studio) — the day before launch

### 2.1 Upload and Details
1. **Create → Upload videos** → the master (§1.1 #1). Keep the tab open until "Upload complete".
2. **Title:** `She Said It Was Too Dangerous. Then She Went Back.` **Keep it fixed. No title test.**
3. **Description:** paste §8.2 (under 5,000 characters).
4. **Thumbnail:** **Upload file** → `ThumbEp02-A2-fourdays-climber.png`.
   Then **Test & compare** (or "A/B testing") → **Thumbnail only** → A2, `ThumbEp02-C2-sixmetres-photo.png`,
   `ThumbEp02-D-fourdays-portrait.png`, in that order → **Done**.
   *What it does:* YouTube shows the three evenly for up to 14 days and keeps the one with the most **watch time**; if
   nothing is clearly better it keeps the first (A2). If the button only appears after publishing, set it up at launch.
5. **Playlists:** "Decision Altitude".
6. **Audience:** "No, it's not made for kids". Age restriction: no.
7. **Show more:**
   - Paid promotion: unticked.
   - **Altered content: Yes.**
   - Automatic chapters: leave on (ours in the description start at 0:00 and take priority).
   - **Tags:** paste §8.3.
   - Video language **English**; caption certification "This content has never aired on television in the US".
   - Location (optional): Manaslu.
   - Licence Standard; Allow embedding on; Notify subscribers on.
   - **Category: Entertainment.**
   - **Comments:** On, "Hold potentially inappropriate comments for review". Sort by Top.
8. **Next → Video elements:**
   - **Add subtitles → Upload file → With timing** → `captions_en.srt`.
   - **End screen → Add**, from **16:36** to the end (16:56). The picture already has the boxes:
     a. Left box "Watch next": **Video → Choose specific video → episode 01** ("He Made the Rule. Then He Broke It. | Everest 1996").
     b. Right box "Recommended for you": **Video → Best for viewer**.
     c. **Subscribe** in the round slot, bottom centre.
     Preview (the elements must sit on the boxes) → **Save**.
   - **Cards → Video**: at **2:03** (on "They wanted to ski down Everest's North Face…") → episode 01. Custom message:
     `Everest 1996: the rule that should have saved them`. One card only.
9. **Checks:** wait for "No issues found". There is no library music, so a claim would be unexpected: open it, don't
   dispute, tell Claude.
10. **Visibility → Schedule** → **19 Nov 2026, 11:00, (GMT-05:00) Eastern Time** (or 21:45 Kathmandu GMT+05:45; zone and
    time must agree) → **Schedule**.

### 2.2 Before launch: Hindi dub and subtitles
Studio → **Languages** → the video:
1. **Add language → Hindi**:
   - **Dub → Add → Select file** → the newest `ep02_mix_hi.m4a` → wait → **Publish**.
     If the master carries "Audio also in Hindi (हिंदी)", the video **must not go public without this track**. If the
     dub column is missing, stop and tell Claude.
   - **Title & description → Add** → paste §8.5 (only the text under TITLE and DESCRIPTION) → **Publish**.
   - **Subtitles → Add → Upload file → With timing** → `captions_hi.srt` → **Publish**.
2. **Add language → Nepali → Subtitles → Add → Upload file → With timing** → `captions_ne.srt` → **Publish**.
3. The English row shows your uploaded subtitles as published.
4. Preview the scheduled video: ⚙ → **Audio track** lists Hindi (play 30 s around 1:00 and 10:25 for sync); ⚙ → Subtitles:
   English, Hindi, Nepali. Her own WEF voice is not dubbed (it plays in English under the Hindi track, by design).

### 2.3 Launch hour: Thu 19 Nov, 21:45 NPT / 11:00 ET
1. Open the video on youtube.com: public, HD available.
2. **Pinned comment at once:** paste §8.4 → **⋮ → Pin**. Reload: pinned and complete. If it is held for review (long
   comments with many names can be): Studio → Comments → Held for review → Approve, then pin again.
3. Check: Hindi audio track, chapters on the progress bar, end screen at 16:36, card at 2:03.
4. If Test & compare was not offered at upload, set it up now.
5. Share the link with your own network. Stay about 2 hours: reply to comments, change nothing else.
6. In **episode 01**: Studio → Ep 01 → Editor → End screen → left "WATCH NEXT" box → Video → episode 02. Save.

### 2.4 Community posts (if your channel has the Create post option)
- **Day 2, Fri 20 Nov, 21:45 NPT / 11:00 ET:** poll, image = a frame of the AI Camp 3 tents (3:33) or thumbnail C2.
  Text: `Camp 3, Manaslu, 26 September 2022. Four days ago you called the slope above "too dangerous". The ropes are fixed again. Your skis are on your pack. What do you do?` Options: `Walk away` / `Go back up`. Link the video.
- **Day 6–7:** image post with a mountain image (no person): `Anup Rai, 34, from Sankhuwasabha. Four times on top of Everest. Remember his name.` + link.

---

## 3. YouTube Shorts ③ ① ② ④

Schedule all four the day before launch, after the long video is scheduled. If the scheduled long video cannot be picked
as Related video yet, schedule anyway and add the Related video on launch night.

| Short | File | Title | Goes live (NPT / ET) |
| --- | --- | --- | --- |
| ③ | `Ep02-Short-3-TwoNames.mp4` | Two Deaths. One Hour. The World Only Heard of One. | Fri 20 Nov 20:45 / 10:00 |
| ① | `Ep02-Short-1-SheSaidNo.mp4` | She Said "Too Dangerous." 4 Days Later She Went Back. | Sat 21 Nov 20:45 / 10:00 |
| ② | `Ep02-Short-2-SixMetres.mp4` | Most People Who 'Climbed' This Mountain Never Reached the Top | Sun 22 Nov 20:45 / 10:00 |
| ④ | `Ep02-Short-4-TwoWays.mp4` | Ropes or Skis? She Had to Choose at 8,163 m | Mon 23 Nov 20:45 / 10:00 |

### 3.1 Desktop (Studio)
1. **Create → Upload videos** → the Short (vertical, under 3 min = a Short).
2. **Title:** from the table. **Description:** §8.6.
3. **Thumbnail:** **if you see** an upload option, use the Short's cover (§1.1 #6); otherwise set it in the app (3.2).
4. Playlist "Decision Altitude". Audience: not made for kids.
5. **Show more:** **Altered content: Yes** · English · **Category Entertainment** · comments on (hold inappropriate) ·
   tags: `manaslu, manaslu 2022, hilaree nelson, anup rai, nepal, himalaya, decision altitude`.
6. **Related video:** the long episode.
7. No end screens on Shorts. **Schedule** at the table's date and time.

### 3.2 Mobile (YouTube app)
1. **You → Your videos** → the Short → **✏ Edit**. (Uploading from the phone: **+ → Video**, then the same fields.)
2. **Cover:** tap the thumbnail → if you see "Add from gallery", pick the cover file; otherwise slide to ~1.0 s (hook in).
3. Check Related video and Altered content.

### 3.3 At each go-live (20:45 NPT)
1. Post the Short's pinned comment (§8.6), replace `[link]` with the long video's URL → **⋮ → Pin**.
2. Check the Related-video bar shows above the title in the app.
3. Then Facebook / Instagram / TikTok as in §4 (**not Short ③**).

---

## 4. Facebook Page, Instagram, TikTok

**Permission scope matters here.** Sandip (avalanche) and Pasang Rinzee Sherpa (helicopters) agreed to **YouTube only**;
the pending requests were also made for the YouTube episode. So:

| | YouTube | Facebook Page | Instagram | TikTok |
| --- | --- | --- | --- | --- |
| Long video | Day 1 | **not yet**: only after Sandip, Pasang Rinzee and Mount Everest 8848.86M agree to Facebook, and the pending owners reply | no | no |
| Short ③ (Sandip + Pasang Rinzee + Anup Rai photo) | Day 2 | **not yet** (same reason) | not yet | not yet |
| Shorts ① ② ④ (CC/AI/own material only) | Days 3–5 | same day, after YT | same day | same day |

If you want ③ on Meta/TikTok, message Sandip and Pasang Rinzee first ("May I also post the same short clip on Facebook
and Instagram, credited the same way?") and log the answer in `visuals/permission_kit.md` §7.

Captions: §8.7. Facebook: keep "(link in comments)" and post the YouTube link as the first comment. Instagram/TikTok:
change it to "Full story: Decision Altitude on YouTube (link in bio)" and put the video link in your bio for launch week.

### 4.1 Facebook Page (Meta Business Suite → Create reel)
1. Upload the Short → caption (§8.7) → cover: ~1 s frame or the Short's cover file.
2. **If you see** an AI label toggle ("Add AI label" / "AI info"): **on**. **If you see** "Meta AI translations" /
   "Translate your voice": **off**.
3. **Share now** or **Schedule** for 20:45 NPT. Then post the YouTube link as the first comment.

### 4.2 Instagram Reels
1. **+ → Reel** → the Short → no IG music → caption (link-in-bio version) → **Edit cover** → cover file.
2. **Advanced settings → Add AI label: on.** "Translate with Meta AI": off. **Share.** Pin your own comment with the question.

### 4.3 TikTok
1. **+ → Upload** → the Short (keep original sound) → caption (IG version) + `#Manaslu #Nepal #Himalaya #TrueStory`.
2. **More options → AI-generated content: on.** Cover ~1 s. **Post** (desktop TikTok Studio can schedule).

---

## 5. First 48 hours and first week

### Do
1. **Replies:** launch night 21:45 and 23:30 NPT, then morning and evening for 3 days. Real questions: answer. Factual
   corrections: check against `../sources.md`, correct in the pinned comment ("Correction: …"), tell Claude.
2. **Permissions:** answer every owner reply the day it comes. **If anyone says no:** Studio → video → **Editor → Blur**
   (custom blur over the item for its seconds; fallback list in `README.md` §6), remove their line from the pinned
   comment, tell Claude (the swap goes into Shorts/any re-upload). Log every reply in `visuals/permission_kit.md` §7
   with a screenshot in `visuals/permissions evidence/`.
3. Shorts days 2–5 as scheduled, pinned comment on each.
4. **Analytics** (write down, don't react before day 7): impressions CTR (2–10 % normal), average view duration and the
   retention curve (note the first-30-s drop, and whether the 5:37 / 12:46 breaks show cliffs later), traffic sources,
   Hindi audio-track share, geography (US/UK/CA/AU vs India/Nepal), each Short's viewed-vs-swiped-away and related-video
   clicks, Test & compare status.

### Don't touch
- Title and thumbnails while Test & compare runs (~until Thu 3 Dec).
- Don't delete/re-upload, don't flip private/public. Studio Editor only for a Blur (it re-processes; check the Hindi track is still there afterwards).
- No bought views, no sub-for-sub, no posting into unrelated groups.

### May change (after day 7, one thing at a time, ask Claude)
- If CTR is low **and** the test is done: try the spare title "Six Metres Higher: The Summit That Drew a Record Crowd" for 7 days.

---

## 6. Launch-week table (launch Thu 19 Nov)

| Day | NPT | ET | Do |
| --- | --- | --- | --- |
| Mon 16 – Tue 17 Nov | any | — | Close `README.md` §6: send any unsent permission requests; Hindi listen + approval; HI/NE native check; newest dub m4a and (if any) re-rendered master confirmed by Claude. |
| Wed 18 Nov | day | — | Upload long video (2.1), Hindi dub + Hindi texts + HI/NE subtitles (2.2), schedule **19 Nov 11:00 ET / 21:45 NPT**. Upload and schedule Shorts ③①②④ (3.1). |
| **Thu 19 Nov** | **21:45** | **11:00** | **Long video public.** Pin the comment at once. Share the link. Check dub, chapters, card, end screen; Test & compare running. Point ep01's end screen to ep02. Replies till ~23:45. |
| Fri 20 Nov | 20:45 | 10:00 | Short ③ live → pinned comment → Related video. **YouTube only.** |
| Fri 20 Nov | 21:45 | 11:00 | Community poll (2.4). Replies. |
| Sat 21 Nov | 20:45 | 10:00 | Short ① live → pinned comment → FB, IG, TikTok. |
| Sun 22 Nov | 20:45 | 10:00 | Short ② live → pinned comment → FB, IG, TikTok. |
| Mon 23 Nov | 20:45 | 10:00 | Short ④ live → pinned comment → FB, IG, TikTok. |
| Thu 26 Nov | — | — | Day 7: write down views, CTR, avg view duration, geographies, Hindi share, Shorts viewed-vs-swiped; send to Claude. (US Thanksgiving: nothing new goes out.) |
| ~Thu 3 Dec | — | — | Test & compare result. Then decide any title change. |

---

## 7. Notes on decisions this kit relies on
- Title and description first line: `script.md` "Title (decided)". Category Entertainment: playbook §7. Shorts order
  ③ ① ② ④: `shorts/shorts.md`. Test & Compare set A2, C2, D: `shorts/shorts.md` (Files).
- Mid-rolls, chapters, end screen: `edit/edl.json` (v5): mid-rolls 336.874 s and 766.472 s, end screen 996.3–1016.3 s.
- The Short ① credit line in `shorts/shorts.md` names Sunuwargr and Marc Grün, but the rendered Short ① uses neither
  (only AngeliSherpa's summit photo, the WEF talk and AI clips; `shorts/timelines/s1_saidno.json`): §8.6 is corrected.
- The pinned-comment credits are rebuilt from every media source in `edit/edl.json` v5, checked against
  `visuals/credits.md`, `real_media.md`, `people_media.md`, `permission_kit.md` §7 and `sound/README.md`. Added versus
  the 8 Nov block in `credits.md`: Ben Tubby (P06, 15:54), the three Pexels authors that were "not opened" (X05 Chandra
  Man Dongol, X07 Susan Pandey, X10 Tao Zhang; Pexels pages opened 10 Nov), the V08 channel (Marc Grün). Removed: Danilo
  Callegari (V09 is not in the v5 cut).

---

## 8. Copy-paste texts

### 8.1 Title
```
She Said It Was Too Dangerous. Then She Went Back.
```

### 8.2 Description (3,854 of 5,000 characters)
```
Two Disasters, One Hour, One Mountain: Manaslu 2022
🇮🇳 हिंदी में भी उपलब्ध (Audio also in Hindi): ⚙ Settings → Audio track → Hindi

On 22 September 2022, high on Manaslu, the ski mountaineer Hilaree Nelson stopped and turned back. The slope above her, she wrote, was "too dangerous". Four days later she climbed that same slope again. At 10:42 in the morning, by her partner Jim Morrison's account, she stood on the true summit, 8,163 metres up. Then she clicked into her skis.

At about the same time, more than a thousand metres below her, a separate avalanche hit the route between Camp 3 and Camp 4. It killed Anup Rai, 34, a Nepali high-altitude worker from Sankhuwasabha who had stood on top of Everest four times. The world heard one name that day. This film tells both stories, and asks what changed in four days.

Chapters
0:00 She said no
0:59 Hilaree Nelson
2:10 The true summit
3:36 Too dangerous
5:46 Why go back?
6:50 26 September
8:07 Two ways down
10:25 The same hour
11:13 Anup Rai
12:46 Why ski that?
13:37 The search
14:03 What changed
14:53 What would you have done?
15:54 Remembering

In memory of Hilaree Nelson and Anup Rai, who died on Manaslu on 26 September 2022, and of Dawa Chhiring Sherpa, who died in another avalanche there on 2 October 2022.

Where sources disagree (times, distances, what happened), the video says so on screen. Hilaree Nelson's own voice comes from her 2018 World Economic Forum talk (CC BY).

Main sources
- The Himalayan Database (deaths and expedition records, autumn 2022): https://www.himalayandatabase.com
- Alan Arnette, Manaslu reports, 26 and 28 Sep 2022: https://www.alanarnette.com/2022/09/28/autumn-2022-himalayan-season-manaslu-avalanche-bodies-found/
- The Kathmandu Post, 27 Sep and 1 Oct 2022: https://kathmandupost.com/national/2022/09/27/hilaree-nelson-the-famed-ski-mountaineer-missing-after-falling-into-a-crevasse-on-manaslu
- Kantipur, 26 Sep 2022 (in Nepali): https://ekantipur.com/news/2022/09/26/1664189221871200.html
- Everest Chronicle, 26 Sep 2022: https://everestchronicle.com/one-died-four-injured-critically-and-nine-wounded-in-manaslu-avalanche
- The Himalayan Times, 26–27 Sep 2022: https://thehimalayantimes.com/nepal/avalanche-victims-body-airlifted-to-kathmandu
- ExplorersWeb, 27 Sep – 3 Oct 2022: https://explorersweb.com/hilaree-nelsons-body-found-on-manaslu/
- Simrik Air, search and recovery statement, 30 Sep 2022: https://simrikair.com/news/simrik-air-helicopter-on-search-and-recovery-mission-of-renowned-ski-mountaineer-hilaree-nelson
- Thomson Reuters Foundation, widows of Sherpa guides, 2023: https://www.tribuneindia.com/news/world/widows-of-nepals-sherpa-guides-fear-rising-climate-fuelled-risks-478129/amp
- ExplorersWeb, Manaslu 2026 season closed, 22 Sep 2026: https://explorersweb.com/game-over-on-manaslu-outfitters-send-everyone-home/
- I. McCammon, heuristic traps in avalanche accidents, Avalanche News 68 (2004)
- Westhoff et al., experience and survival in Himalayan mountaineering, BMJ 2012: https://europepmc.org/article/PMC/PMC3374484
- World Economic Forum, "Hilaree O'Neill: Failure Frees Us from Perfection" (2018, CC BY): https://www.youtube.com/watch?v=wQcZ32bZzvw
Every number, date, name and quote is traced to a source. Full photo, video and music credits: see the pinned comment.

About this video
Made in Kathmandu. The narration voice is AI-generated (a synthetic voice, not a copy of any real person). Some scenes are AI reconstructions and are marked "Reconstruction" on screen; they do not show any real person. Photos of the real people are used briefly, in black and white, and credited in the pinned comment.

Decision Altitude: real people, impossible situations, and the decision that decided everything. Subscribe so you are there for the next one.

#Manaslu #HilareeNelson #Nepal #Himalaya #Mountaineering #Documentary
```

### 8.3 Tags (392 of 500 characters)
```
manaslu, manaslu 2022, hilaree nelson, jim morrison, anup rai, manaslu avalanche, manaslu true summit, hilaree nelson manaslu, ski mountaineering, nepal, himalaya, mountaineering documentary, avalanche documentary, survival story, true story documentary, sherpa, nepali climbers, 8000m, himalayan database, decision making, heuristic traps, dawa chhiring sherpa, kathmandu, decision altitude
```

### 8.4 Pinned comment (post and pin at launch)
```
🇮🇳 हिंदी में भी उपलब्ध (Audio also in Hindi): ⚙ Settings → Audio track → Hindi

Camp 3, the morning of 26 September 2022. Four days ago you called the slope above "too dangerous". The ropes are fixed again, and almost every other team is climbing. Walk away, or go back up? What would you have done? Tell me below.

Remember Anup Rai, 34, from Sankhuwasabha, and Dawa Chhiring Sherpa.

(Every date, time, quote and number comes from the sources in the description. Where sources disagree, the video says so on screen. Quotes from Nepali news are translated. Main news sources: Kantipur, The Kathmandu Post, The Himalayan Times, Everest Chronicle, ExplorersWeb, Alan Arnette, the Himalayan Database. If you spot an error, tell me and I will correct it here.)

CREDITS. Photos and video were cropped, graded and animated for this video.

Photos of the people (used briefly, in black and white):
Hilaree Nelson / Facebook, via The Kathmandu Post · Jim Morrison (3 photos) · Luca Montanari & Andrea Lanfri, via Montagna.tv · Abiral Rai, via ExplorersWeb (Anup Rai) · Dawa Chhiring Sherpa (family), via ExplorersWeb · Elite Exped, via Kantipur (Yukta Gurung)

Photos, Wikimedia Commons (CC BY-SA 4.0 unless noted):
Sunuwargr (Manaslu from Samagaun) · AngeliSherpa (summit from Camp 4, Camp 3, shadow of Manaslu, 2025) · Yuwantikatensi (Camp 2, 19 Sep 2022) · 8848hehe (summit ridge, 2011) · Martin, camptocamp.org (fore-summit area, 2021), CC BY-SA 3.0 · Samdesherpa (Manaslu range) · Hendrikz (Manaslu from Samdo) · Shivagautam1 (Samdo and the Manaslu valley, 24–28 Sep 2022) · Sangyam adventurer (Birendra Lake) · Sonam Lama (gateway to Samagaon) · Nirojsedhai (Manaslu at sunrise) · Solundir (Manaslu from the air), CC BY-SA 3.0 · Ben Tubby (Manaslu at dawn), CC BY 2.0 · Gregw66, derivative by Rupert Pupkin (Manaslu from Timang), CC BY-SA 2.0 · Suzalgurungz (Laprak) · Niklassletteland (porters near Lobuche), CC BY-SA 3.0 · Juan Antonio Segal (Kathmandu), CC BY 2.0 · Immanuelle (near Swayambhunath), CC BY 4.0 · AceNotorious (Lhotse at sunset), CC BY-SA 3.0 · Mark Horrell (Lhotse), CC BY-SA 3.0 · Luca Galuzzi, www.galuzzi.it (Everest North Face), CC BY-SA 2.5
Astronaut photographs ISS010-E-10635 and ISS064-E-12602: Earth Science and Remote Sensing Unit, NASA Johnson Space Center, public domain

Video, Creative Commons (CC BY, YouTube):
World Economic Forum, "Hilaree O'Neill: Failure Frees Us from Perfection" and the Davos panel "Climate's Two Degrees of Separation" (both 2018), CC BY 3.0 · Alberto Zerain / 2x14x8000 (Manaslu, 2016) · Marc Grün Extrembergsteiger (Manaslu and the road west of Kathmandu, 2023)

Video, used with permission:
Sandip (the avalanche of 26 Sep 2022) · Mount Everest 8848.86M · Pasang Rinzee Sherpa (rescue flights and high camp, Sept 2022)
Also with thanks to: Bruno Serraz · Ngima Sherpa · Mingma Dorchi "Saila" Sherpa · Gabriel Tarso (video) · Furtenbach Adventures · Warner Rojas · Purnima Shrestha · World Sherpas · Pasang Rinzee Sherpa (photos)

Video, Pexels: Kassandre Pedro · Alex Moliski · Chandra Man Dongol · Nepal in Frame · Susan Pandey · Tao Zhang (illustrative; not the 2022 expeditions unless named)

Thumbnail photo: World Economic Forum, CC BY 3.0. Map terrain: Copernicus DEM GLO-30 © DLR e.V. 2010–2014 and © Airbus Defence and Space GmbH 2014–2018, provided under COPERNICUS by the European Union and ESA.
AI: reconstructions made with Google Flow (Veo), labelled "Reconstruction" on screen; thumbnail images made with Gemini (AI image); narration in English and Hindi is a synthetic AI voice.
Music: original score for this channel. Sound effects: made for this channel, plus CC0 recordings from Freesound (Nuclearoid, bmacphail, zgsharon, Nox_Sound, Rmutt).
Licences: creativecommons.org/licenses/by-sa/4.0 · by-sa/3.0 · by-sa/2.5 · by-sa/2.0 · by/4.0 · by/3.0 · by/2.0
```
(The "Also with thanks to" names are the permission-pending owners. If one says no: blur their item and delete their name.
When one says yes, nothing changes here. The "Thumbnail photo" line covers thumbnail D; the Gemini line covers A2/C2/D.)

### 8.5 Hindi title and description (Studio → Languages → Hindi → Title & description)
Written by Claude in spoken Hindi; a Hindi speaker should glance at it first.

TITLE (Hindi):
```
Manaslu 2022: उन्होंने कहा था "बहुत ख़तरनाक है", फिर भी वे वापस गईं
```

DESCRIPTION (Hindi):
```
दो हादसे, एक घंटा, एक पहाड़: मनास्लू 2022

22 सितंबर 2022 को, मनास्लू पर काफ़ी ऊँचाई पर, स्की पर्वतारोही हिलारी नेल्सन रुक गईं और वापस लौट आईं। उन्होंने लिखा कि ऊपर की ढलान "बहुत ख़तरनाक" है। चार दिन बाद वे उसी ढलान पर फिर से चढ़ीं। उनके साथी जिम मॉरिसन के मुताबिक़, सुबह 10:42 बजे वे मनास्लू की असली चोटी पर खड़ी थीं, 8,163 मीटर की ऊँचाई पर। फिर उन्होंने अपनी स्की पहन लीं।

लगभग उसी समय, उनसे एक हज़ार मीटर से भी ज़्यादा नीचे, कैंप थ्री और कैंप फ़ोर के बीच एक अलग एवलांच आया। उसमें अनुप राई की जान चली गई। वे 34 साल के थे, संखुवासभा के रहने वाले, और चार बार एवरेस्ट की चोटी तक पहुँच चुके थे। उस दिन दुनिया ने सिर्फ़ एक नाम सुना। ये फ़िल्म दोनों कहानियाँ बताती है, और पूछती है: चार दिनों में ऐसा क्या बदल गया?

अध्याय
0:00 उन्होंने मना किया
0:59 हिलारी नेल्सन
2:10 असली चोटी
3:36 "बहुत ख़तरनाक"
5:46 वापस क्यों गईं?
6:50 26 सितंबर
8:07 नीचे उतरने के दो रास्ते
10:25 उसी घंटे
11:13 अनुप राई
12:46 उस ढलान पर स्की क्यों?
13:37 तलाश
14:03 क्या बदला
14:53 आप क्या करते?
15:54 याद

हिलारी नेल्सन और अनुप राई की याद में, जिनकी 26 सितंबर 2022 को मनास्लू पर मौत हुई, और दावा छिरिंग शेरपा की याद में, जिनकी 2 अक्टूबर 2022 को वहीं एक और एवलांच में मौत हुई।

स्रोत, फ़ोटो क्रेडिट और पूरी जानकारी: अंग्रेज़ी विवरण और पिन किया गया कमेंट देखें।
इस वीडियो का नैरेशन AI आवाज़ में है; कुछ दृश्य AI से बने पुनर्निर्माण (Reconstruction) हैं, जिन्हें स्क्रीन पर चिह्नित किया गया है। उनमें कोई असली व्यक्ति नहीं दिखाया गया है। हिलारी नेल्सन की अपनी आवाज़ उनकी 2018 की World Economic Forum टॉक से है (अंग्रेज़ी में)।
```

### 8.6 Shorts: descriptions and pinned comments
Description (all four; add the extra line where shown):
```
Full documentary on the channel: "She Said It Was Too Dangerous. Then She Went Back."
AI reconstructions are labelled on screen; the narration is an AI voice.
#Manaslu #Nepal #Himalaya
```
③ add `In memory of Anup Rai.` and use `#AnupRai` as the last hashtag · ① add `#HilareeNelson` · ④ add `#skimountaineering`.

Pinned comments (replace `[link]` with the long video's URL; links in Shorts comments are not clickable, the Related
video is the real link):

**③ Two Deaths. One Hour. The World Only Heard of One.**
```
▼ Full documentary ↗ [link]
Two people died on Manaslu on 26 September 2022, in two separate accidents, about an hour apart. One name made headlines around the world. The other was Anup Rai, 34, from Sankhuwasabha, four times on top of Everest, "the smiling Buddha" to the climbers who knew him. Why did the world hear only one name? Remember his.
Video: Sandip (the avalanche, 26 Sep 2022); Pasang Rinzee Sherpa (rescue flight). Photo of Anup Rai: Abiral Rai, via ExplorersWeb. News line: Kantipur, 26 Sep 2022 (translated). Map terrain: Copernicus DEM GLO-30 © DLR e.V. / Airbus Defence and Space, provided under COPERNICUS by the EU and ESA.
The narration is an AI voice.
```

**① She Said "Too Dangerous." 4 Days Later She Went Back.**
```
▼ Full documentary ↗ [link]
On 22 September 2022 Hilaree Nelson turned back below Camp 4: "too dangerous", she wrote. Four days later she climbed that same slope again and reached Manaslu's true summit. What changed in 4 days? Tell us what you would have done.
Her voice and the talk footage: World Economic Forum, 2018 (CC BY 3.0). Photo: AngeliSherpa (CC BY-SA 4.0). Cover photo of Hilaree Nelson: World Economic Forum (CC BY 3.0).
AI reconstructions are labelled on screen; narration is an AI voice.
```

**② Most People Who 'Climbed' This Mountain Never Reached the Top**
```
▼ Full documentary ↗ [link]
For decades almost everyone stopped a few metres below Manaslu's real top. From 2022 only the true summit counted, and Nepal issued a record 404 permits. Would you climb 8,000 m for 6 more? Tell us below.
Photos: 8848hehe (CC BY-SA 4.0); AngeliSherpa (CC BY-SA 4.0). Base camp video: Marc Grün Extrembergsteiger (CC BY). Cover: AI image (Gemini).
AI reconstructions are labelled on screen; narration is an AI voice.
```

**④ Ropes or Skis? She Had to Choose at 8,163 m**
```
▼ Full documentary ↗ [link]
On the true summit of Manaslu there were two ways down: the fresh ropes with her Sherpa team, or skis from the very top. Ropes or skis: what would you have done?
Rope footage: Alberto Zerain / 2x14x8000 (CC BY). Her voice: World Economic Forum (CC BY 3.0). Cover: AI image (Gemini).
AI reconstructions are labelled on screen; narration is an AI voice.
```

### 8.7 Facebook / Instagram captions (from `shorts/shorts.md`)
Facebook as written; Instagram/TikTok: replace "(link in comments)" with "(link in bio)".

**① (Day 3)**
```
"Too dangerous", she wrote on 22 September 2022, and turned back. Four days later she climbed the same slope again. What changed? Full story: Decision Altitude, episode 2 (link in comments). AI reconstructions are labelled on screen; narration is an AI voice. #Manaslu #HilareeNelson #skimountaineering #Himalaya
```

**② (Day 4)**
```
For decades almost everyone who "climbed" Manaslu stopped a few metres below the real top. In 2022 that changed, and a record 404 climbers came. Would you climb 8,000 m for 6 more? Full story: Decision Altitude, episode 2 (link in comments). AI reconstructions are labelled on screen; narration is an AI voice. #Manaslu #8000m #mountaineering #Nepal
```

**④ (Day 5)**
```
The true summit of Manaslu, 8,163 m. Two ways down: the ropes, or skis from the very top. What would you have done? Full story: Decision Altitude, episode 2 (link in comments). AI reconstructions are labelled on screen; narration is an AI voice. #Manaslu #skimountaineering #Himalaya
```

**③ (only once Sandip and Pasang Rinzee Sherpa have agreed to Facebook/Instagram)**
```
Manaslu, 26 September 2022. Two people died on the same mountain, in two separate accidents, about an hour apart. The world heard one name. The other was Anup Rai, 34, four times on top of Everest. Remember his name. Full story: Decision Altitude, episode 2 (link in comments). Narration is an AI voice. #Manaslu #Nepal #Himalaya #mountaineering #AnupRai
```
