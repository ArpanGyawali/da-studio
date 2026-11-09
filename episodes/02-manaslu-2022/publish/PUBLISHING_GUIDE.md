# Publishing guide: Episode 02, Manaslu 2022

Follow it top to bottom. Times are given as **NPT (Kathmandu)** and **ET (US Eastern, EST)**: NPT = ET + 10 h 45 min;
UK = ET + 5 h; India = NPT − 15 min. YouTube moves buttons now and then; where this guide says "if you see…", the option
may be named differently or not exist yet for a new channel. Skip it, don't hunt.

**Launch (decided): Thursday 12 November 2026, 21:45 NPT = 11:00 ET** (= 16:00 UK, 21:30 India), one week after
episode 01 (5 Nov) and its Shorts. Upload as **Unlisted by Wed 11 Nov night or Thu 12 Nov morning** (allow at least
6 hours of processing before 21:45), review, then **Visibility → Schedule** (not a Premiere). Same slot as episode 01.
**Shorts: 10 uploads** (5 English + their 5 Hindi versions), days 2–6: English at **20:45 NPT = 10:00 ET** (= 15:00 UK,
20:30 India), Hindi at **~19:45 NPT = ~19:30 IST** (09:00 ET) the same day. Fri 13 ③, Sat 14 ①, Sun 15 ②, Mon 16 ④,
Tue 17 ⑤. Each Short: Unlisted → review → Schedule.

**Deadlines:** **send ALL permission requests by Wed 11 Nov** (Jim Morrison, the Anup Rai photo via Satori / his family,
and every other pending owner in `README.md` §6; they only need to be sent, replies can come after; Kathmandu offices
reopen after Bhai Tika, 11 Nov). **Final listen to the Hindi dub fixes by Thu 12 Nov midday.** **English subtitles at
launch;** Hindi and Nepali subtitles are added after launch, once a native speaker has checked each.

Every text to paste is in **§8** at the end.

---

## 1. Pre-flight (by Wed 11 Nov)

### 1.1 Files (paths from the repo root `decision_altitude/` unless absolute)
| # | What | File | Check |
| --- | --- | --- | --- |
| 1 | Long video | `/data/gpfs/projects/punim0406/da_render/ep02_edit/v5/Ep02-Episode_v5_1080p_mix_v5.mp4` | 16:56, 1080p30. **If Claude re-renders v5 with the "Audio also in Hindi (हिंदी)" title-card line, use that newer file.** Never the 540p or v4 files. |
| 2 | Hindi dub | `episodes/02-manaslu-2022/dub_hi/ep02_mix_hi.m4a` | The **newest** file (one-word re-render in progress; the 8 Nov file is the old one). Length 1016.32 s. Creator has listened and approved. |
| 3 | Subtitles | `episodes/02-manaslu-2022/edit/captions_en.srt`, `captions_hi.srt`, `captions_ne.srt` | English at launch; HI/NE added after launch, once a native speaker has checked each. |
| 4 | Thumbnails | `renders/02-manaslu-2022/thumbs/ThumbEp02-A2-fourdays-climber.png` (A2), `ThumbEp02-C2-sixmetres-photo.png` (C2), `ThumbEp02-D-fourdays-portrait.png` (D) | 1280×720, < 2 MB |
| 5 | Shorts (10) | `/data/gpfs/projects/punim0406/da_shorts/ep02/final/Ep02-Short-N-<Name>.mp4` and `…-HI.mp4` for ③ TwoNames, ① SheSaidNo, ② SixMetres, ④ TwoWays, ⑤ (rope fixer; final name to come) | no `_v*` files; Claude confirms all 10 (Hindi ones were still rendering on 10 Nov) |
| 6 | Shorts covers | `/data/gpfs/projects/punim0406/da_shorts/ep02/covers/Ep02-Short-N-<Name>-Cover.jpg` and `…-HI-Cover.jpg` | 1080×1920 |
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
10. **Visibility → Unlisted → Save.** (Unlisted = only people with the link can see it; it does not notify subscribers
    and does not appear on the channel.) Then do §2.2 (Hindi dub, subtitles) on the unlisted video.
11. **Review the unlisted video** on youtube.com with the link: on a phone **and** on a TV or large screen. Watch at least
    the first 2 minutes, the split map (10:25), the end screen (16:36); check the HD version is ready, the chapters show,
    the card appears at 2:03, ⚙ → Audio track → Hindi plays in sync, English subtitles are listed. Send the link to
    Claude if anything looks wrong. Do **not** share the link with anyone else yet.
12. **Schedule:** Studio → Content → the video → **Visibility** (click "Unlisted") → **Schedule** → date **12 Nov 2026**,
    time **11:00**, time zone **(GMT-05:00) Eastern Time** (or **21:45, (GMT+05:45) Kathmandu**; zone and time must agree)
    → **Schedule** → the row now shows "Scheduled". It goes public by itself and notifies subscribers then.
    *Why not Premiere:* a new channel has no audience to fill a live chat, and a Premiere blocks the thumbnail test.

### 2.2 Before launch: Hindi dub (subtitles HI/NE after launch)
Studio → **Languages** → the video. **At launch: the Hindi dub (required, because of the title-card line) and English
subtitles.** The Hindi title/description only if a Hindi speaker has checked it. Hindi and Nepali subtitles: add them
after launch, each once checked (the steps below work the same on a public video).
1. **Add language → Hindi**:
   - **Dub → Add → Select file** → the newest `ep02_mix_hi.m4a` → wait → **Publish**.
     If the master carries "Audio also in Hindi (हिंदी)", the video **must not go public without this track**. If the
     dub column is missing, stop and tell Claude.
   - **Title & description → Add** → paste §8.5 (only the text under TITLE and DESCRIPTION) → **Publish**.
   - (after launch, once checked) **Subtitles → Add → Upload file → With timing** → `captions_hi.srt` → **Publish**.
2. (after launch, once checked) **Add language → Nepali → Subtitles → Add → Upload file → With timing** → `captions_ne.srt` → **Publish**.
3. The English row shows your uploaded subtitles as published.
4. Preview the unlisted video: ⚙ → **Audio track** lists Hindi (play 30 s around 1:00 and 10:25 for sync); ⚙ → Subtitles:
   English (Hindi and Nepali later). Her own WEF voice is not dubbed (it plays in English under the Hindi track, by design).

### 2.3 Launch hour: Thu 12 Nov, 21:45 NPT / 11:00 ET
1. Open the video on youtube.com: public, HD available.
2. **Pinned comment at once:** paste §8.4 → **⋮ → Pin**. Reload: pinned and complete. If it is held for review (long
   comments with many names can be): Studio → Comments → Held for review → Approve, then pin again.
3. Check: Hindi audio track, chapters on the progress bar, end screen at 16:36, card at 2:03.
4. If Test & compare was not offered at upload, set it up now.
5. Share the link with your own network. Stay about 2 hours: reply to comments, change nothing else.
6. In **episode 01**: Studio → Ep 01 → Editor → End screen → left "WATCH NEXT" box → Video → episode 02. Save.

### 2.4 Community posts (if your channel has the Create post option)
- **Day 2, Fri 13 Nov, 21:45 NPT / 11:00 ET:** poll, image = a frame of the AI Camp 3 tents (3:33) or thumbnail C2.
  Text: `Camp 3, Manaslu, 26 September 2022. Four days ago you called the slope above "too dangerous". The ropes are fixed again. Your skis are on your pack. What do you do?` Options: `Walk away` / `Go back up`. Link the video.
- **Day 6–7:** image post with a mountain image (no person): `Anup Rai, 34, from Sankhuwasabha. Four times on top of Everest. Remember his name.` + link.

---

## 3. YouTube Shorts: 10 uploads (English + Hindi), days 2–6

Upload the ten Shorts on Wed 11 Nov night or Thu 12 Nov (whichever files Claude has confirmed; ⑤ and the later Hindi ones may follow by Sat 14 Nov), after the long video is set up: each as **Unlisted** first, review on a
phone, then **Schedule**. Files in `/data/gpfs/projects/punim0406/da_shorts/ep02/final/`; Hindi files follow the
pattern `Ep02-Short-N-<Name>-HI.mp4` (some were still rendering on 10 Nov: Claude confirms all ten exist first). If the
long video cannot be picked as Related video while it is unlisted/scheduled, schedule anyway and add the Related video
on launch night (Thu 12 Nov, after 21:45 NPT).

| Day | Short | File | Title | Live (NPT / ET) |
| --- | --- | --- | --- | --- |
| 2 Fri 13 Nov | ③ One hour, two names (HI) | `Ep02-Short-3-TwoNames-HI.mp4` | दो मौतें। एक घंटा। दुनिया ने सिर्फ़ एक नाम सुना। | 19:45 / 09:00 (19:30 IST) |
| 2 Fri 13 Nov | ③ One hour, two names | `Ep02-Short-3-TwoNames.mp4` | Two Deaths. One Hour. The World Only Heard of One. | 20:45 / 10:00 |
| 3 Sat 14 Nov | ① She said no (HI) | `Ep02-Short-1-SheSaidNo-HI.mp4` | Hindi title from `shorts/shorts.md` | 19:45 / 09:00 |
| 3 Sat 14 Nov | ① She said no | `Ep02-Short-1-SheSaidNo.mp4` | She Said "Too Dangerous." 4 Days Later She Went Back. | 20:45 / 10:00 |
| 4 Sun 15 Nov | ② Six metres (HI) | `Ep02-Short-2-SixMetres-HI.mp4` | Hindi title from `shorts/shorts.md` | 19:45 / 09:00 |
| 4 Sun 15 Nov | ② Six metres | `Ep02-Short-2-SixMetres.mp4` | Most People Who 'Climbed' This Mountain Never Reached the Top | 20:45 / 10:00 |
| 5 Mon 16 Nov | ④ Ropes or skis? (HI) | `Ep02-Short-4-TwoWays-HI.mp4` | Hindi title from `shorts/shorts.md` | 19:45 / 09:00 |
| 5 Mon 16 Nov | ④ Ropes or skis? | `Ep02-Short-4-TwoWays.mp4` | Ropes or Skis? She Had to Choose at 8,163 m | 20:45 / 10:00 |
| 6 Tue 17 Nov | ⑤ Rope fixer (HI) | `Ep02-Short-5-<Name>-HI.mp4` | Hindi title from `shorts/shorts.md` | 19:45 / 09:00 |
| 6 Tue 17 Nov | ⑤ Rope fixer | `Ep02-Short-5-<Name>.mp4` (10 Nov candidate: `Ep02-Short-5-Camp3_v1.mp4`) | You're a Rope Fixer on Manaslu. The Ropes Are Buried. Do You Go? | 20:45 / 10:00 |

On 10 Nov `shorts/shorts.md` has the Hindi title and pinned comment for ③ only (copied in §8.6); the Hindi titles,
descriptions and pinned comments of ①②④⑤ go into `shorts.md` and are checked by a Hindi speaker before each is scheduled (③ HI and ① HI by Wed 11 Nov). ⑤'s title
in `shorts.md` is still the older "You're at Camp 3…" one: use the rope-fixer title above.

### 3.1 Desktop (Studio), for each of the ten
1. **Create → Upload videos** → the Short (vertical, under 3 min = a Short).
2. **Title:** from the table. **Description:** §8.6 (English) or the Hindi text from `shorts.md` (Hindi).
3. **Thumbnail:** **if you see** an upload option, use the Short's cover (`…/covers/Ep02-Short-N-<Name>-Cover.jpg`, or
   `…-HI-Cover.jpg` for Hindi); otherwise set it in the app (3.2).
4. Playlist "Decision Altitude". Audience: not made for kids.
5. **Show more:** **Altered or synthetic content: Yes** · language English (Hindi for the HI versions) · **Category
   Entertainment** · comments on (hold inappropriate) · tags: `manaslu, manaslu 2022, hilaree nelson, anup rai, nepal,
   himalaya, decision altitude` (HI: add `hindi`).
6. **Related video:** the main episode (both language versions). The Short's end text ("Full story: tap the video link ↓" /
   "पूरी कहानी: नीचे वीडियो लिंक पर टैप करें ↓") points at this link, so it must be set.
7. **③ only (English and Hindi): collaborator invite to Mountaineer Sandip** (the Short uses his avalanche clip). If you
   see **Collaborators / Invite collaborator** on the Details page: invite his channel (youtube.com, "Mountaineer
   Sandip", the channel of NGwfFxpbKUY). He must accept before it shows. If the option is not offered to the channel
   yet, skip it and instead tell him the Short is out (WhatsApp, as before).
8. No end screens on Shorts. **Visibility → Unlisted → Save.** Open the Short's link on your phone: sound, captions,
   cover, Related-video bar. Then **Visibility → Schedule** → date and time from the table (zone and time must agree)
   → **Schedule**.
9. **⑤ only (English and Hindi): Poll sticker "Go up" / "Wait".** On the phone, YouTube app → the Short → Edit (or at
   upload) → **Add sticker / Poll** (if you see it) → question as on screen, options `Go up` and `Wait`; place it on the
   question beat near the end, clear of the captions. If stickers can only be added at upload in the app, upload ⑤ and
   ⑤ HI from the phone (3.2) instead.

### 3.2 Mobile (YouTube app)
1. **You → Your videos** → the Short → **✏ Edit**. (Uploading from the phone: **+ → Video**, then the same fields.)
2. **Cover:** tap the thumbnail → if you see "Add from gallery", pick the cover file; otherwise slide to ~1.0 s (hook in).
3. Check Related video and Altered content.

### 3.3 At each go-live (Hindi ~19:45 NPT, English 20:45 NPT)
1. Post the Short's pinned comment (§8.6 / `shorts.md` for Hindi), replace `[link]` with the long video's URL (links in Shorts comments are not clickable; the Related video is the real link) → **⋮ → Pin**.
2. Check the Related-video bar shows above the title in the app.
3. Then Facebook / Instagram / TikTok as in §4 (English ① ② ④ only; **not ③ or ⑤**).

---

## 4. Facebook Page, Instagram, TikTok

**Permission scope matters here.** Sandip (avalanche) and Pasang Rinzee Sherpa (helicopters) agreed to **YouTube only**;
the pending requests were also made for the YouTube episode. So:

| | YouTube | Facebook Page | Instagram | TikTok |
| --- | --- | --- | --- | --- |
| Long video | Day 1 | **not yet**: only after Sandip, Pasang Rinzee and Mount Everest 8848.86M agree to Facebook, and the pending owners reply | no | no |
| Short ③ EN + HI (Sandip + Pasang Rinzee + Anup Rai photo) | Day 2 | **not yet** (same reason) | not yet | not yet |
| Short ⑤ EN + HI (Pasang Rinzee's high-camp clip, pending, as cut on 10 Nov) | Day 6 | **not yet** | not yet | not yet |
| Shorts ① ② ④ English (CC/AI/own material only) | Days 3–5 | same day, after YT | same day | same day |
| Hindi Shorts | Days 2–6 | YouTube only for now (decide after the Hindi data) | — | — |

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
3. Shorts days 2–6 (English + Hindi) as scheduled, pinned comment on each.
4. **Analytics** (write down, don't react before day 7): impressions CTR (2–10 % normal), average view duration and the
   retention curve (note the first-30-s drop, and whether the 5:37 / 12:46 breaks show cliffs later), traffic sources,
   Hindi audio-track share, geography (US/UK/CA/AU vs India/Nepal), each Short's viewed-vs-swiped-away and related-video
   clicks, Test & compare status.

### Don't touch
- Title and thumbnails while Test & compare runs (~until Thu 26 Nov).
- Don't delete/re-upload, don't flip private/public. Studio Editor only for a Blur (it re-processes; check the Hindi track is still there afterwards).
- No bought views, no sub-for-sub, no posting into unrelated groups.

### May change (after day 7, one thing at a time, ask Claude)
- If CTR is low **and** the test is done: try the spare title "Six Metres Higher: The Summit That Drew a Record Crowd" for 7 days.

---

## 6. Launch-week table (launch Thu 12 Nov)

| Day | NPT | ET | Do |
| --- | --- | --- | --- |
| Tue 10 – Wed 11 Nov | any | — | **Deadline Wed 11: send ALL permission requests** (`README.md` §6.2–6.3; Jim Morrison, Anup Rai photo via Satori / family, every other pending owner). Replies can come later. |
| Wed 11 Nov night (or Thu 12 morning) | — | — | Upload the long video **Unlisted** (2.1), Hindi dub (2.2), English subtitles; at least 6 h before 21:45 NPT. Upload the Shorts that Claude has confirmed, Unlisted (3.1); Sandip invite on ③ EN + HI. |
| Thu 12 Nov | by midday | — | **Final listen to the Hindi dub fixes** (newest m4a; replace the dub track if a newer one came). Review the unlisted video on phone and TV, then **Schedule 12 Nov 11:00 ET / 21:45 NPT**. Review and schedule the Shorts. |
| **Thu 12 Nov** | **21:45** | **11:00** | **Long video public.** Pin the comment at once. Share the link. Check dub, chapters, card, end screen; Test & compare running. Set the Shorts' Related video if it was not selectable. Point ep01's end screen to ep02. Replies till ~23:45. |
| Fri 13 Nov | 19:45 | 09:00 | Short ③ **Hindi** live (19:30 IST) → Hindi pinned comment. **YouTube only.** |
| Fri 13 Nov | 20:45 | 10:00 | Short ③ English live → pinned comment → Related video. **YouTube only.** |
| Fri 13 Nov | 21:45 | 11:00 | Community poll (2.4). Replies. |
| Sat 14 Nov | 19:45 / 20:45 | 09:00 / 10:00 | Short ① Hindi, then English → pinned comments → English on FB, IG, TikTok. Last day to upload/schedule ⑤ and any remaining Hindi Shorts. |
| Sun 15 Nov | 19:45 / 20:45 | 09:00 / 10:00 | Short ② Hindi, then English → pinned comments → English on FB, IG, TikTok. |
| Mon 16 Nov | 19:45 / 20:45 | 09:00 / 10:00 | Short ④ Hindi, then English → pinned comments → English on FB, IG, TikTok. |
| Tue 17 Nov | 19:45 / 20:45 | 09:00 / 10:00 | Short ⑤ Hindi, then English (Poll sticker "Go up / Wait" on both) → pinned comments. **YouTube only.** |
| From launch, as checked | — | — | Add Hindi and Nepali subtitles (2.2) once a native speaker has checked each. |
| Thu 19 Nov | — | — | Day 7: write down views, CTR, avg view duration, geographies, Hindi share, Shorts viewed-vs-swiped; send to Claude. |
| ~Thu 26 Nov | — | — | Test & compare result. Then decide any title change. |

---

## 7. Notes on decisions this kit relies on
- Title and description first line: `script.md` "Title (decided)". Category Entertainment: playbook §7. Launch date, Unlisted-then-Schedule, the 10 Shorts plan
  (③ ① ② ④ ⑤, English + Hindi) and the deadlines: the creator's final plan of 10 Nov (launch Thu 12 Nov, weekly after episode 01). Test & Compare set A2, C2, D: `shorts/shorts.md` (Files).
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
Description (all five English Shorts; add the extra line where shown):
```
Full documentary on the channel: "She Said It Was Too Dangerous. Then She Went Back."
AI reconstructions are labelled on screen; the narration is an AI voice.
#Manaslu #Nepal #Himalaya
```
③ add `In memory of Anup Rai.` and use `#AnupRai` as the last hashtag · ① add `#HilareeNelson` · ④ add `#skimountaineering` · ⑤ add `#Sherpa`.
Hindi Shorts: Hindi title, description and pinned comment from `shorts/shorts.md` (③ HI below).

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

**⑤ You're a Rope Fixer on Manaslu. The Ropes Are Buried. Do You Go?** (English and Hindi)
The pinned comment in `shorts/shorts.md` (10 Nov) was written for the earlier "You're at Camp 3" version. Use the
rope-fixer version's comment once it is in `shorts.md`; it must end with the vote prompt (Go up / Wait), credit every
item the final ⑤ shows (as cut on 10 Nov: Camp 3 by AngeliSherpa, 8848hehe, Sunuwargr, CC BY-SA 4.0; World Sherpas
fixed ropes; Pasang Rinzee Sherpa high camp), and the line "AI reconstructions are labelled on screen; narration is an
AI voice."

**③ HI दो मौतें। एक घंटा। दुनिया ने सिर्फ़ एक नाम सुना।** (from `shorts.md`, credits completed)
```
▼ पूरी डॉक्यूमेंट्री: ऊपर वीडियो लिंक पर टैप करें (हिंदी ऑडियो के साथ)। 26 सितंबर 2022 को मनास्लु पर, दो अलग हादसों में, क़रीब एक घंटे के अंदर दो लोगों की जान गई। एक नाम दुनिया भर में छपा। दूसरे थे अनुप राई, 34 साल, संखुवासभा से, चार बार एवरेस्ट के शिखर पर। दुनिया ने सिर्फ़ एक नाम क्यों सुना? उनका नाम याद रखिए।
वीडियो: Sandip (एवलांच, 26 सितंबर 2022); Pasang Rinzee Sherpa (हेलिकॉप्टर)। अनुप राई की फ़ोटो: Abiral Rai, via ExplorersWeb। ख़बर: Kantipur, 26 सितंबर 2022। नक्शा: Copernicus DEM GLO-30 © DLR e.V. / Airbus Defence and Space, COPERNICUS (EU, ESA)। नैरेशन AI आवाज़ में है।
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
