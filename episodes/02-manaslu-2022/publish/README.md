# Publish kit: Manaslu 2022 (episode 02)

Written 10 Nov 2026 (final plan: launch Thu 12 Nov, 10 Shorts) for cut v5 (narration v5.5, sound mix v5, programme **16:56.3**, 1080p30). Step by step and every
text to paste: `PUBLISHING_GUIDE.md`. Nothing here is committed.

## 1. Files to upload

| # | What | File | Check before upload |
| --- | --- | --- | --- |
| 1 | Long video | `/data/gpfs/projects/punim0406/da_render/ep02_edit/v5/Ep02-Episode_v5_1080p_mix_v5.mp4` (8 Nov, 1.03 GB, 16:56) | The 8 Nov file has **no** "Audio also in Hindi (हिंदी)" line on the title card (1:00). `edit/build_edl_v5.py` was changed on 10 Nov to add it, so a re-render may follow: **if Claude produces a newer v5 master with the Hindi line, upload that one instead** and rename the old one "…OLD-do-not-upload". Never upload the `540p` file (preview only) or anything in `v4/`. |
| 2 | Hindi dub audio | `episodes/02-manaslu-2022/dub_hi/ep02_mix_hi.m4a` | It is **being re-rendered for one word** ("ख़तरनाक" line, `dub_hi/full/kw_tests.txt`). Use the **newest** file only (the current one is dated 8 Nov 20:19; the right one will be dated 10 Nov or later). Claude confirms its length = 1016.32 s (same as the master). The creator must have listened and approved the Hindi wording (`dub_hi/REVIEW.md`); nobody has listened yet. |
| 3 | Subtitles | `episodes/02-manaslu-2022/edit/captions_en.srt`, `captions_hi.srt`, `captions_ne.srt` (265 cues each, same timing) | EN is approved and goes up at launch. **HI and NE are drafts**: upload each after launch, once a native speaker has checked it (`edit/captions_hi_review.md`, `captions_ne_review.md`). |
| 4 | Thumbnails (Test & Compare) | `renders/02-manaslu-2022/thumbs/ThumbEp02-A2-fourdays-climber.png` (A2), `ThumbEp02-C2-sixmetres-photo.png` (C2), `ThumbEp02-D-fourdays-portrait.png` (D) | 1280×720, all under 2 MB (1.56 / 1.46 / 1.58 MB). A2 and C2 are Gemini AI images; D is her real WEF photo (CC BY 3.0) + an AI-enhanced Manaslu (Gemini). |
| 5 | Shorts: 10 files (5 English + 5 Hindi) | `/data/gpfs/projects/punim0406/da_shorts/ep02/final/`: `Ep02-Short-3-TwoNames.mp4` + `-HI.mp4`, `Ep02-Short-1-SheSaidNo.mp4` + `Ep02-Short-1-SheSaidNo-HI.mp4`, `Ep02-Short-2-SixMetres.mp4` + `-HI`, `Ep02-Short-4-TwoWays.mp4` + `-HI`, `Ep02-Short-5-<Name>.mp4` + `-HI` (rope-fixer Short; the 10 Nov candidate is `Ep02-Short-5-Camp3_v1.mp4`, final name to come). Hindi pattern: `Ep02-Short-N-<Name>-HI.mp4` | 1080×1920. On 10 Nov only `Short-3-TwoNames-HI.mp4` exists; the other Hindi Shorts are still rendering: Claude confirms all 10 before scheduling. **Ignore every `_v1/_v2/_v3/_v4` file and `Short-3-SameHour_v1` / `Short-4-SmilingBuddha_v1`** (superseded). |
| 6 | Shorts covers | `/data/gpfs/projects/punim0406/da_shorts/ep02/covers/Ep02-Short-N-<Name>-Cover.jpg` and `…-HI-Cover.jpg` (on 10 Nov: ①②③④ English, ③ Hindi; ⑤ and the other Hindi covers to come) | 1080×1920; again no `_v*` files. |
| 7 | Text | `PUBLISHING_GUIDE.md` §8 (title, description, tags, pinned comment, Hindi title/description, Shorts texts, FB/IG captions) | Hindi texts checked by a Hindi speaker. |

Copy all of it to your laptop (Studio uploads from your computer), including this folder so you can paste the texts.

## 2. Title, description, tags
- **Title:** `She Said It Was Too Dangerous. Then She Went Back.` (51 characters; decided in `script.md`). Keep it fixed while the thumbnail test runs. Spare (not used): "Six Metres Higher: The Summit That Drew a Record Crowd".
- **Description:** guide §8.2 (3,854 of 5,000 characters). First line `Two Disasters, One Hour, One Mountain: Manaslu 2022` (for search, as decided), then the Hindi line, hook, chapters (v5 times), memorial line, main sources with links, the AI note and the channel line.
- **Tags:** guide §8.3.
- **Pinned comment:** guide §8.4: the question + full credits (required by the CC licences). Post and pin it **the moment the video is live**.

## 3. Settings checklist
- [ ] **Altered or synthetic content: YES** (AI narrator voice in English and Hindi; realistic Flow/Veo reconstructions; Gemini images in the thumbnails).
- [ ] Made for kids: **No**. Age restriction: no.
- [ ] **Category: Entertainment** (playbook §7; also set it as the upload default). Video language: **English**. Caption certification: "This content has never aired on television in the US".
- [ ] Comments: on, **"Hold potentially inappropriate comments for review"**. Sort by Top.
- [ ] **Chapters:** in the description (start at 0:00); automatic chapters can stay on, ours take priority.
- [ ] Licence: Standard YouTube. Embedding: on. Notify subscribers: on. Playlist: "Decision Altitude".
- [ ] Location (optional): Manaslu, Nepal.
- [ ] **End screen 16:36 → 16:56** (the master's neutral layout: "Watch next" left, "Recommended for you" right, a round slot bottom centre):
      left box = **Video → Episode 01** ("He Made the Rule. Then He Broke It. | Everest 1996"); right box = **Video → Best for viewer**; **Subscribe** in the round slot bottom centre.
- [ ] **Card:** one card at **2:03** ("They wanted to ski down Everest's North Face…") → Video: Episode 01, teaser text "Everest 1996: the rule that should have saved them". Nothing else.
- [ ] **Mid-roll ad breaks (only once the channel is in the Partner Program):** **5:37** (black 5:36.9–5:38.0, after "who else is on it with her?") and **12:46.5** (black 12:46.5–12:47.0, after "Why would an expert ski a slope like that at all?"). Turn off automatic placement / remove any break YouTube adds inside a scene. Keep the pre-roll. (These are the v5 times from `edit/edl.json`; the older "12:54" in `edit/README.md` is from v3, ignore it.)

## 4. Thumbnails: Test & Compare
Upload A2 as the thumbnail, then **Test & compare → Thumbnail only → A2, C2, D** (in that order; A2 is kept if the test is inconclusive). Do not touch title or thumbnails for the 14 days of the test. D shows Hilaree Nelson's real face (creator-approved 9 Nov; the 5 Nov script note said "no faces", D was chosen after that): its credit "Photo: World Economic Forum, CC BY 3.0" is in the pinned comment. Gemini credit "AI image (Gemini)" also there.

## 5. Hindi and subtitles
- Studio → **Languages** → the video → **Add language → Hindi**:
  - **Dub → Add** → the newest `ep02_mix_hi.m4a` → Publish. Then (if the master has it) the title-card line "Audio also in Hindi (हिंदी)" is true. **If the dub column is missing, do not publish a master with the Hindi line; tell Claude.**
  - **Title & description → Add** → paste guide §8.5.
  - **Subtitles → Add → Upload file → With timing** → `captions_hi.srt`.
- **Add language → Nepali → Subtitles** → `captions_ne.srt`.
- English: **Subtitles → Upload file → With timing** → `captions_en.srt` (during upload, in Video elements).
- Preview: ⚙ → Audio track lists Hindi (listen 30 s for sync); ⚙ → Subtitles lists English, Hindi, Nepali.

## 6. Pre-publish checklist (creator ticks)

**Rule (CLAUDE.md, 8 Nov):** an item may stay in while the owner's reply is pending **only if the request was sent before publishing**. If an owner says no: YouTube Studio → **Editor → Blur** that item at once, drop its credit line from the pinned comment, and swap in the fallback in the next upload/Shorts. Pending video on screen: 25.3 s.

### 6.1 Granted (proof on file)
- [x] Sandip, 26 Sep 2022 avalanche (10:35; Short ③). **YouTube only.** Proof `visuals/permissions evidence/T1-5.png`.
- [x] Pasang Rinzee Sherpa, helicopter reel (11:35, 11:42, 13:51; Short ③). **YouTube only.** Proof `T2-5.png`.
- [ ] Mount Everest 8848.86M, ylu2MmB7BWc (10:42, 10:44). Granted 7 Nov (YouTube episode + Shorts + Hindi dub); **screenshot of the "yes" still missing: save it to `visuals/permissions evidence/` before publishing.**

### 6.2 Controlled set of real people (8 of max 8; B&W, brief, credited; `visuals/people_media.md`)
| ✓ request sent | At (v5) | Item | Owner · route | If refused: blur, then |
| --- | --- | --- | --- | --- |
| [ ] | 4:33 | J1 her skiing from Camp 3 | Jim Morrison · IG @jimwmorrison | Pexels X03 skiers |
| [ ] | 7:33 | J3 Jim and Hilaree on Manaslu | Jim Morrison | P03 climber on the fixed rope, 2011 |
| [ ] | 1:12; 1:56 + 15:58 | B02 selfie; B01 her own Facebook photo | Jim Morrison | Lhotse still / P06 |
| [ ] | 11:22 | B03 Anup Rai with Montanari & Lanfri | Montanari & Lanfri; Satori Adventures | ep01 Everest still |
| [ ] | 11:13, 16:05 (+ Short ③) | Anup Rai photo | Abiral Rai / family via Satori | card on ink; memorial over P12 |
| [ ] | 14:07, 16:07 | B04 Dawa Chhiring Sherpa | family via Seven Summit Treks / Arnold Coster | card on ink; memorial over P12 |
| [ ] | 14:27 | B05 Yukta Gurung | Elite Exped | P14 Laprak continues |

### 6.3 Other permission-pending items (owner asked; reply pending)
| ✓ request sent | At (v5) | Item | Owner · route | If refused: blur, then |
| --- | --- | --- | --- | --- |
| [ ] | 0:53 | Camp 3, 20 Sep 2022 (photo) | Furtenbach Adventures · email | V05 Camp 2, 2023 |
| [ ] | 4:59 | Glacier collapse (video 3.3 s) | Bruno Serraz · YouTube | V10 Chhewang |
| [ ] | 6:25 | Queue in the seracs (photo) | Warner Rojas · IG | V13 Camp 2, Everest 2012 |
| [ ] | 6:54 | On the rope in deep snow (video 6.8 s) | Ngima Sherpa · YouTube | AI ROPE_BURIED |
| [ ] | 7:38 | Final crest (video 5.5 s) | Mingma Dorchi "Saila" Sherpa · YouTube/WhatsApp | still hellmuth |
| [ ] | 10:47 | The dig, wide (video 2.5 s) | Gabriel Tarso · IG | V06 base camp |
| [ ] | 10:49 | Base camp 26 Sep (photo) | Purnima Shrestha · IG/in person | V06 base camp 2023 |
| [x] asked | 4:06 / 4:55 / 6:31 | Base camp ×2, Camp 1 (photos) | Pasang Rinzee Sherpa | Udhabkc still / P13 / camp2 still |
| [x] asked | 11:06 | Buried high camp (video 7.1 s) | Pasang Rinzee Sherpa | ISS010 continues |
| [ ] | 15:25 | Fixed ropes, Sept 2022 (photo) | World Sherpas / Furtemba Sherpa | V01 fixed ropes, 2016 |

**Any box above still empty on launch day = that request was never sent: send it before publishing, or blur/swap first.**

### 6.4 Deadlines and other checks
- [ ] **By Wed 11 Nov: send ALL permission requests** in 6.2–6.3 (Jim Morrison for J1, J3, B01, B02; the Anup Rai photo via Satori Adventures / his family; every other pending owner). They only need to be **sent** before publishing; replies can come after. Kathmandu offices reopen after Bhai Tika (11 Nov), so expect replies from 12 Nov on.
- [ ] **By Thu 12 Nov midday:** final listen to the Hindi dub fixes (the one-word re-render); creator approves; the m4a uploaded is the newest file. (The dub goes on with the video at launch because of the title-card line.)
- [ ] **At launch: English subtitles only.** Hindi and Nepali subtitles are added **after launch**, each once a native speaker has checked it (Studio → Languages; no re-upload needed). The Hindi title/description goes on at launch only if a Hindi speaker has checked it; otherwise add it later too.
- [ ] Chapter titles approved (they are the edit's wording, `edit/chapters.txt`).
- [ ] **Caption at 2:48 says "Where most climbers stopped, 2016"**, but the picture is P11, Hendrikz's photo of the summit area **from Samdo, 2019** (`build_edl_v5.py` l.682; the v5 note itself maps P11 to "Manaslu from Samdo, 2019"). Honest-caption rule: fix the label in a re-render (Claude), or accept knowingly.
- [ ] Facebook/Instagram/TikTok: Sandip and Pasang Rinzee agreed to **YouTube only** → Shorts ③ (EN + HI) and ⑤, and the long video, stay off Meta/TikTok until they say yes to more (guide §4).
- [ ] Short ⑤ (as cut on 10 Nov) uses two pending items (World Sherpas fixed-ropes photo; Pasang Rinzee's high-camp clip; re-check if the rope-fixer version changes its media): their requests are sent by Wed 11 Nov like all others (⑤ goes live Tue 17 Nov).

## 7. When to publish (decided)
**Thursday 12 November 2026, 9:45 pm Nepal (21:45 NPT)** = 11:00 am US Eastern = 4:00 pm UK = 9:30 pm India. One
week after episode 01 (5 Nov) and its Shorts, so the channel keeps a weekly rhythm. Upload **Unlisted by Wed 11 Nov
night or Thu 12 Nov morning** (allow at least 6 hours of processing before 21:45 NPT), review it on phone and TV, then
**Visibility → Schedule** (exact steps: guide §2.1 steps 10–12). Not a Premiere. Episode 01's kit planned its Facebook
long-video post for the same evening (Thu 12 Nov 21:45): move that to another day.

**Shorts: 10 uploads (each English Short has a Hindi version).** English at **20:45 NPT** = 10:00 ET = 15:00 UK =
20:30 India. Hindi at **~19:45 NPT = ~19:30 IST** (09:00 ET), same day, as separate uploads.
| Day | Date | Short | English title (20:45 NPT) | Hindi version (~19:30 IST) |
| --- | --- | --- | --- | --- |
| 1 | Thu 12 Nov, 21:45 NPT | long video | She Said It Was Too Dangerous. Then She Went Back. | Hindi dub track on the same video |
| 2 | Fri 13 Nov | ③ One hour, two names | Two Deaths. One Hour. The World Only Heard of One. | दो मौतें। एक घंटा। दुनिया ने सिर्फ़ एक नाम सुना। |
| 3 | Sat 14 Nov | ① She said no | She Said "Too Dangerous." 4 Days Later She Went Back. | Hindi title from `shorts/shorts.md` |
| 4 | Sun 15 Nov | ② Six metres | Most People Who 'Climbed' This Mountain Never Reached the Top | Hindi title from `shorts/shorts.md` |
| 5 | Mon 16 Nov | ④ Ropes or skis? | Ropes or Skis? She Had to Choose at 8,163 m | Hindi title from `shorts/shorts.md` |
| 6 | Tue 17 Nov | ⑤ Rope fixer | You're a Rope Fixer on Manaslu. The Ropes Are Buried. Do You Go? | Hindi title from `shorts/shorts.md` · **Poll sticker "Go up / Wait" on both** |

Every Short: upload **Unlisted → review → Schedule**; **Related video = the main episode** (the Short's end text
"Full story: tap the video link ↓" points to it); **Altered or synthetic content: YES**; **collaborator invite to
Mountaineer Sandip on ③ (English and Hindi; it uses his clip)**. Hindi titles, descriptions and pinned comments: from
`shorts/shorts.md` (on 10 Nov only ③ HI is written there; the others must be added and checked by a Hindi speaker
before each one is scheduled: ③ HI and ① HI by Wed 11 Nov, the rest before their day). Share the main video's link with your own network at launch.

**Platform scope:** Sandip's and Pasang Rinzee Sherpa's permissions are **YouTube only**. Any Short or video that uses
their footage (③ English and Hindi: both; ⑤: Pasang Rinzee's high-camp clip, which is also still pending) stays off
Facebook, Instagram and TikTok unless they extend it. The long video is not posted on Facebook for the same reason.

## 8. First 48 hours
- Pin the comment at once; reply to early comments; correct any factual point in the pinned comment ("Correction: …").
- Day 2 Community poll (guide §2.4). Shorts days 2–6 (English + Hindi) with their pinned comments.
- After ep02 is live: in **episode 01**, point the end screen's left "WATCH NEXT" box to episode 02 (its teaser already says "Manaslu, 2022").
- Test & Compare result after ~14 days (~Thu 26 Nov). Don't change title/thumbnail before that.
