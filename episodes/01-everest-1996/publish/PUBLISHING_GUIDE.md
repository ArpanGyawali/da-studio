# Publishing guide: Episode 01, Everest 1996

Follow it top to bottom. Times are given as **NPT (Kathmandu)** and **ET (US Eastern, EST since 1 Nov)**: NPT = ET + 10 h 45 min.
Why these dates and times: `posting_schedule_research.md`. YouTube moves buttons now and then; where this guide says
"if you see…", the option may be named slightly differently or may not exist yet for a new channel. Skip it, don't hunt.

**Launch: Thursday 5 November 2026, 21:45 NPT = 11:00 ET** (= 16:00 UK, 21:30 India; scheduled upload, not a Premiere).
Shorts: Fri 6 ①, Sat 7 ③, Sun 8 ②, Mon 9 ④ at **20:45 NPT = 10:00 ET** (Tihar 7–11 Nov: schedule them all in advance on Thu; ④ the Sherpa story stays off Diwali/Laxmi Puja, Sun 8).
At launch, **share the link with your own network** (friends, family, Nepali/Indian groups, socials): for a new channel that first wave of real viewers is the early boost.
Decided 3 Nov 2026 by the creator (replaces the earlier 14 Nov plan in `posting_schedule_research.md`).

---

## 1. Pre-flight (do by Wed 4 Nov)

### 1.1 Files (all paths from the repo root `decision_altitude/`)
| # | What | File | Check |
| --- | --- | --- | --- |
| 1 | Long video | `renders/01-everest-1996/Ep01-Episode_master.mp4` | **Use it only once Claude confirms the clean re-render is in place** (17:46, 1080p30). Never upload a file named "…OLD-do-not-upload". |
| 2 | Hindi dub audio | `episodes/01-everest-1996/dub_hi/ep01_mix_hi.m4a` | same length as the master |
| 3 | Subtitles | `episodes/01-everest-1996/edit/captions_en.srt`, `captions_hi.srt`, `captions_ne.srt` | Claude confirms they match the final master |
| 4 | Thumbnails | `renders/01-everest-1996/thumbs_v3/Thumb3-A-seventy.png` (A), `Thumb3-B-wait.png` (B), `Thumb3-C-toolate.png` (C) (see `publish/thumbnails_v3.md`) | 1280×720, < 2 MB |
| 5 | Shorts | `/data/gpfs/projects/punim0406/da_shorts/final/Ep01-Short-1-Rule.mp4`, `-2-Bottles`, `-3-LeftForDead`, `-4-Lopsang` | 1080×1920, English only |
| 6 | Shorts covers | `renders/01-everest-1996/thumbs_v3/ShortCover3-rule-fusion.png` (①; upload the full vertical image), `ShortCover3-tanks.png` (②), `ShortCover3-leftfordead.png` (③), `ShortCover3-lopsang.png` (④) | 1080×1920, < 2 MB |
| 7 | Text | `episodes/01-everest-1996/publish/description.txt`, `tags.txt`, `pinned_comment.txt`, `hindi_title_description.txt`; Shorts texts in `shorts/shorts_scripts.md` | Hindi title/description checked by a Hindi speaker |

Copy everything to your laptop (Studio uploads from your computer). Copy the text files too, so you can paste them.

### 1.2 Rights and disclosure (tick each)
- [ ] AI disclosure needed: realistic Veo reconstructions + AI narrator voice → "Altered content: Yes" on **every** upload, every platform.
- [ ] Photo credits are in `pinned_comment.txt` (required by the CC licences) → pin it the moment the video is live.
- [ ] Music: original + YouTube Audio Library tracks (no attribution needed; Audio Library tracks may not be licensed for Facebook/TikTok. **If Facebook or TikTok mutes or flags the long video, that is why**. The Shorts use the episode's score/SFX; check each Short after posting.)

### 1.3 Channel set-up (once; Studio → **Customisation**)
1. **Profile:** picture (800×800, the channel mark), banner (2048×1152, keep text inside the central 1235×338 safe area), name "Decision Altitude", handle.
2. **Description** (About): one line of promise ("Real people, impossible situations, and the decision that decided everything."), who narrates (made in Kathmandu; AI narrator voice), how sources work. Add links if you have them.
3. **Home tab:** if you see "Channel trailer for people who haven't subscribed", set it to Ep 01 after it goes public.
4. Studio → **Settings → Channel → Basic info:** Country = Nepal. Keywords: everest, himalaya, survival, documentary, mountaineering.
5. **Settings → Channel → Advanced settings:** "Made for kids" = No. If you see **automatic dubbing**, leave it as is but check after publishing that our own Hindi track is the one listed for Hindi.
6. **Settings → Channel → Feature eligibility:** enable **Advanced features** (phone verification). Needed for custom thumbnails, Test & compare, longer videos.
7. **Settings → Upload defaults:** Category Education · Language English · Caption certification "This content has never aired on television in the US" · Licence Standard · Comments "Hold potentially inappropriate comments for review".

### 1.4 Monetisation reality
- Ads need the YouTube Partner Program: **1,000 subscribers + 4,000 public watch hours in 12 months** (or 10M Shorts views in 90 days). Nepal is eligible. Studio → **Earn** shows your progress and, if offered in Nepal, a lower tier. A new channel will not be monetised at launch.
- So there is **no ad step on launch day.** The breaks are already built in (dips to black at **6:04** and **10:25**, per `edit/edl_table.md`; re-check if the master changes). When accepted into YPP: Studio → video → Monetisation → Ad breaks → place them at 6:04 and 10:25, remove automatic breaks that land inside a scene.

---

## 2. YouTube long video (desktop Studio, studio.youtube.com) — do it Wed 4 or Thu 5 Nov (before 21:45 NPT)

### 2.1 Upload and Details
1. **Create** (top right) → **Upload videos** → select `Ep01-Episode_master.mp4`. Let it upload and process to HD while you fill in the form; don't close the tab until "Upload complete".
2. **Title:** `He Made the Rule. Then He Broke It. | Everest 1996` (50 characters). **Keep this title fixed.** Do not run a title test.
   (Alternatives kept for later, not now: "Everest 1996: The Rule That Should Have Saved Them", "1 PM: The Deadline That Decided Everest 1996".)
3. **Description:** paste all of `description.txt` (3,972 characters; it starts with the Hindi line and contains the chapters).
4. **Thumbnail:** click **Upload file** → `Thumb3-A-seventy.png` (A).
   Then, if you see **"Test & compare"** / **"A/B testing"** next to the thumbnail: open it → choose **Thumbnail only** → add A, B (`Thumb3-B-wait.png`), C (`Thumb3-C-toolate.png`) in that order → **Done**.
   *What it does:* YouTube shows the three thumbnails evenly to viewers for up to 14 days and keeps the one that earns the most **watch time** (not just clicks). If no clear winner, it keeps the first one (A). It needs Advanced features and doesn't work on Premieres. If the button only appears after publishing, set it up right after the video goes public.
5. **Playlists:** **Select → Create playlist** → "Decision Altitude" (Public) → tick it.
6. **Audience:** "No, it's not made for kids". Age restriction: no.
7. Click **Show more** and set:
   - **Paid promotion:** leave unticked.
   - **Altered content:** **Yes** (realistic AI reconstructions + AI narration).
   - **Automatic chapters:** leave on; our chapters in the description take priority (they start at 0:00).
   - **Featured places / Automatic concepts:** leave default.
   - **Tags:** paste `tags.txt`.
   - **Language and caption certification:** Video language **English**; Caption certification "This content has never aired on television in the US".
   - **Recording date / location:** optional; location "Mount Everest" if offered.
   - **Licence:** Standard YouTube Licence. **Allow embedding:** on. **Publish to subscriptions feed and notify subscribers:** on.
   - **Shorts remixing:** your choice (default allow is fine).
   - **Category:** Education.
   - **Comments:** On, "Hold potentially inappropriate comments for review". Sort by: Top. Show like count: on.
8. **Next** → **Video elements**:
   - **Add subtitles** → **Upload file** → **With timing** → `captions_en.srt` (English). Hindi and Nepali go in step 2.2.
   - **End screen → Add**: set the elements to start at **17:26** and run to the end (17:46):
     a. **Video → "Best for viewer"** (until Ep 02 exists), placed in the left "WATCH NEXT" box of the design.
     b. **Subscribe**, bottom-right, **below** the "NEXT EPISODE · Manaslu, 2022" frame; don't cover the teaser.
     Preview, then **Save**.
   - **Cards** (optional): skip for now (no other video yet). Add a card to Ep 02 later.
9. **Next** → **Checks**: wait for "No issues found". If a copyright claim appears on an Audio Library track, open it, it is usually "no impact"; tell Claude.
10. **Next** → **Visibility** → **Schedule** → date **5 Nov 2026**, time **11:00**, time zone: set the drop-down to **(GMT-05:00) Eastern Time** (or Kathmandu **(GMT+05:45) 21:45**; just make sure the zone and time agree). **Schedule**.
    *Why schedule, not Premiere:* a new channel has no audience to fill a live chat; a Premiere delays the video and blocks the thumbnail test.

### 2.2 Before it goes live (Wed/Thu): Hindi dub and subtitles
In Studio, left menu **Languages** (older layout: **Subtitles**) → click the video:
1. **Add language → Hindi**.
   - In the Hindi row, **Dub (audio) → Add** → **Select file** → `ep01_mix_hi.m4a` → wait for processing → **Publish** (it goes live with the video).
     The title card says "Audio also in Hindi (हिंदी)", so **the video must not go public without this track.** If the dub column is missing, stop and tell Claude before launch day.
   - **Title & description → Add** → paste the Hindi title and description from `hindi_title_description.txt` (only the text under "TITLE (Hindi)" and "DESCRIPTION (Hindi)") → **Publish**.
   - **Subtitles → Add** → **Upload file → With timing** → `captions_hi.srt` → **Publish**.
2. **Add language → Nepali** → **Subtitles → Add → Upload file → With timing** → `captions_ne.srt` → **Publish**.
   (Optional: Nepali title/description, only once someone writes a checked one.)
3. Check the English row shows your uploaded subtitles as published (not only "Automatic").
4. Preview the video (it is still private/scheduled): gear icon ⚙ → **Audio track** should list Hindi; switch to it for 30 s to check sync. ⚙ → Subtitles: English, Hindi, Nepali.

### 2.3 Launch hour: Thu 5 Nov, 21:45 NPT / 11:00 ET
1. 21:45 NPT: open the video on youtube.com, check it is public, HD available (4K/1080p may take a while; 1080p is enough).
2. **Pinned comment, at once:** paste `pinned_comment.txt` as a comment → **⋮ → Pin**. Reload to check it's pinned and shows the credits in full. If it ever disappears or is held for review (long comments with many names can be): Studio → Comments → "Held for review" → Approve, then pin again.
3. Check: Hindi audio track present; chapters show on the progress bar; end screen appears at 17:26.
4. If Test & compare was not available at upload, set it up now (Studio → video → Details → thumbnail → Test & compare).
5. Share the link with your network, then stay ~2 h (to ~23:45 NPT): reply to every comment, like good ones. Don't change anything else.

### 2.4 Community post plan (Studio → Create → **Create post**, if your channel has it; new channels may not yet)
- **Day 2, Fri 6 Nov, 21:45 NPT / 11:00 ET:** poll, image = Thumb3-B-wait or a frame at 5:04.
  Text: "2:10 PM on 10 May 1996. Your client is just below the summit, an hour past your own turnaround time. What do you do?" Options: "Turn around" / "Wait for him". Link the video.
- **Day 6–7:** one image post: Lopsang Jangbu Sherpa's name and one sourced line, "Remember his name." + link.
- Before Ep 02: a teaser post ("Next: Manaslu, 2022, the ski down from the top.") — no date unless it's certain.

---

## 3. YouTube Shorts ① ③ ② ④

Schedule all four on **Thu 5 Nov** (desktop), after the long video is scheduled, so the Related video can be selected
(a scheduled video may not be selectable until it's public; **if it isn't in the list, schedule the Shorts anyway and
add the Related video on Thu night after the long video is live**).

| Short | File | Title | Goes live (NPT / ET) |
| --- | --- | --- | --- |
| ① | `Ep01-Short-1-Rule.mp4` | Everest 1996: His Own Rule Said Turn Back at 1 PM | Fri 6 Nov 20:45 / 10:00 |
| ③ | `Ep01-Short-3-LeftForDead.mp4` | Everest 1996: Left for Dead on the South Col | Sat 7 Nov 20:45 / 10:00 |
| ② | `Ep01-Short-2-Bottles.mp4` | Everest 1996: Two Full Oxygen Tanks, Reported Empty | Sun 8 Nov 20:45 / 10:00 |
| ④ | `Ep01-Short-4-Lopsang.mp4` | Everest 1996: The Sherpa Who Wouldn't Leave Him | Mon 9 Nov 20:45 / 10:00 |

### 3.1 Desktop (Studio) — use this for scheduling
1. **Create → Upload videos** → the Short file. (Vertical and under 3 min = it becomes a Short automatically.)
2. **Title:** from the table. **Description** (short; links here are not clickable, the Related video is the link):
   ```
   Full documentary on the channel: "He Made the Rule. Then He Broke It. | Everest 1996".
   AI reconstructions are labelled on screen; the narration is an AI voice.
   #Everest #Everest1996 #Mountaineering
   ```
   (For ③ add "In memory of Yasuko Namba." For ④ use #Sherpa instead of #Mountaineering.)
3. **Thumbnail:** Studio desktop does not set Shorts covers for most channels. **If you see** an upload option for the Short's thumbnail, use the Short's `thumbs_v3/ShortCover3-*.png` (table, item 6); otherwise set the cover in the mobile app (3.2 step 3).
4. **Playlist:** "Decision Altitude". **Audience:** not made for kids.
5. **Show more:** **Altered content: Yes** · Language English · Category Education · Comments on (hold inappropriate) · tags: everest 1996, into thin air, rob hall, sherpa, decision altitude.
6. **Related video** (right side of the Details page, or under Show more): choose the long episode.
7. Video elements: none (no end screens on Shorts). Checks → **Schedule** at the date/time in the table → **Schedule**.

### 3.2 Mobile (YouTube app) — after it goes live, or if you prefer uploading from the phone
1. Uploading on mobile: **+ → Video** → pick the file → **Next** → title, description; **Add details**: Visibility (Schedule), **Related video** → the long episode, Audience → not for kids, **Altered content → Yes**.
2. Already uploaded from desktop: YouTube app → **You → Your videos** → the Short → **✏ Edit**.
3. **Cover:** on the edit/upload screen tap the thumbnail (✏ on the image) → slide to **~1.0 s** (the hook title fully in) → Done. If you see "Add from gallery"/custom image, use the Short's `ShortCover3-*` file.

### 3.3 At each Short's go-live time (20:45 NPT), or the next morning during Tihar
1. Post the pinned comment from `shorts_scripts.md` (the "Pinned comment" block of that Short). Replace `[link]` with the long video's URL (it won't be clickable in Shorts, but the text tells viewers it exists). **⋮ → Pin**.
2. Check the Related-video bar shows above the title in the app.
3. Then post the same Short on Facebook, Instagram and TikTok (section 4).

---

## 4. Facebook Page, Instagram, TikTok

**What goes where**
| | YouTube | Facebook Page | Instagram | TikTok |
| --- | --- | --- | --- | --- |
| Long video (17:46) | Thu 5 Nov | **Thu 12 Nov**, 21:45 NPT / 11:00 ET (after Tihar) | no | no |
| Shorts ①③②④ | Fri 6–Mon 9 | same day, right after YT | same day | same day |
| Hindi | dub track on the long video | own Hindi audio track on the long video **if** the option appears | — | — |

**There are no Hindi Shorts.** Hindi lives only as the dub track on the YouTube long video (and, if Meta offers it, on
the Facebook long video). Don't make a separate Hindi upload on Facebook: one video with two audio tracks keeps all
views and comments together; a duplicate splits them.

**Captions:** use the "Facebook / Instagram caption" block of each Short in `shorts_scripts.md`.
- Facebook: keep "(link in comments)" and post the YouTube link as the **first comment**.
- Instagram and TikTok: links in captions/comments are not clickable → change the line to "Full story: Decision Altitude on YouTube (link in bio)." and put the YouTube video link in your bio for launch week.

### 4.1 Facebook Page (desktop: business.facebook.com → Meta Business Suite)
Reels (each Short):
1. Business Suite → **Create reel** → upload `Ep01-Short-N-*.mp4`.
2. Paste the caption (as above). Cover: choose the ~1 s frame or upload the Short's `ShortCover3-*` file.
3. **If you see** an **AI label** toggle ("Add AI label" / "AI info"), turn it **on**.
4. **If you see** "Meta AI translations" / "Translate your voice", **turn it off** (unreviewed automatic dubbing).
5. **Share now** (or **Schedule** for the 20:45 NPT slot). After it is up, post the YouTube link as the first comment.

Long video (Thu 12 Nov, 21:45 NPT / 11:00 ET):
1. Business Suite → **Create reel** (all new Facebook videos are now reels, any length) → upload the master.
2. Title "He Made the Rule. Then He Broke It. | Everest 1996"; description = the first two paragraphs of `description.txt` + the "In memory of…" line + the "About this video" paragraph + "Sources and photo credits: in the comments." Custom thumbnail: A.
3. **Closed captions and translations:** upload `captions_en.srt` (and `captions_hi.srt`, `captions_ne.srt` if it accepts more languages).
   **If you see "Upload your own translated audio tracks"**: add `ep01_mix_hi.m4a` → language **Hindi**. If not, publish English only.
4. AI label **on**; Meta AI translations **off**.
5. Schedule for Thu 12 Nov 21:45 NPT. When live: first comment = full `pinned_comment.txt` (credits) + YouTube link, and pin it if offered.

### 4.2 Instagram Reels (phone app, or Business Suite on desktop)
1. **+ → Reel** → pick the Short → Next → (skip IG music; the Short has its own sound) → Next.
2. Caption (link-in-bio version). **Edit cover** → pick ~1 s frame or "Add from camera roll" → the Short's ShortCover3-* file.
3. **Advanced settings → "Add AI label"** **on**. If you see "Translate with Meta AI", **off**.
4. **Share** (or schedule via Business Suite). Pin your own comment with the question.

### 4.3 TikTok (phone app; or tiktok.com/tiktokstudio upload on desktop, which can schedule)
1. **+ → Upload** → the Short → **Next** (no TikTok sound; keep original).
2. Caption: the IG version, plus #Everest #Everest1996 #Mountaineering #TrueStory.
3. Cover: **Edit cover** → ~1 s frame.
4. **More options → "AI-generated content"** **on** (only the toggle counts, not caption text).
5. Allow comments: on. **Post** (or **Schedule** on desktop).
6. Clickable bio link needs a Business account or 1,000 followers: Profile → ☰ → Settings → Account → **Switch to Business Account** if you want the link now.

---

## 5. First 48 hours and first week

### Do
1. **Replies:** check comments at 21:45, 23:30 NPT on launch night and morning + evening for the next 3 days (YouTube Studio app → Comments). Reply to real questions; thank corrections. If someone finds a factual error: check it against `sources.md`, correct it in the pinned comment ("Correction: …"), tell Claude.
2. **Pinned comment** stays pinned (re-pin if replaced).
3. **Community poll** on day 2 (section 2.4).
4. **Shorts days 2–5** as scheduled; pinned comment on each at go-live.
5. **Analytics** (Studio → video → Analytics; use "Advanced mode" for detail). Look, write down, don't react before day 7:
   - **Impressions click-through rate:** 2–10 % is a normal range; treat < 2 % after 1,000+ impressions as a packaging signal.
   - **Average view duration / retention graph:** note the first 30 s drop and any cliff (mark the timestamp for Ep 02 lessons).
   - **Traffic sources:** Browse / Suggested / Search / Shorts feed.
   - **Audience → Audio track / subtitle languages:** if you see audio-language data, note the Hindi share.
   - **Geography:** US/UK/CA/AU vs India/Nepal split.
   - **Shorts:** Studio → each Short → **Viewed vs swiped away** (≥ 60–70 % viewed is healthy), and "Related video clicks" if shown.
   - **Test & compare:** Studio → video → Details → thumbnail area shows "Running", then Winner / Performed the same / Inconclusive (up to 14 days, ~Thu 19 Nov).

### Don't touch
- Don't change the title or thumbnails while Test & compare runs (it spoils the test).
- Don't delete and re-upload the video to "restart" it; don't make it private and public again.
- Don't edit the video file (Studio Editor) unless Claude asks; it can drop the dub track and resets processing.
- Don't buy views or use "sub for sub". Don't post the link into unrelated groups.

### May change (after day 7, one thing at a time)
- If CTR is low **and** the test is done: try the alternative title "Everest 1996: The Rule That Should Have Saved Them" for 7 days, compare.
- Add a card to the long video pointing to Short ③ only if Shorts are doing better than the long video in the US (judgement call; ask Claude).
- Set the channel trailer (1.3 #3) to Ep 01.

---

## 6. Launch-week table

NPT = Kathmandu, ET = US Eastern. Everything else is in sections 2–4.

| Day | NPT | ET | Do |
| --- | --- | --- | --- |
| Wed 4 Nov | any | — | Master is confirmed (3 Nov). Upload long video (2.1), Hindi dub + Hindi/Nepali texts and subtitles (2.2), schedule **5 Nov 11:00 ET / 21:45 NPT**. Preview Hindi audio. |
| Thu 5 Nov | day | — | Upload & schedule Shorts ①③②④ (3.1) for Fri–Mon 20:45 NPT. Prepare FB/IG/TikTok captions. Channel link in IG/TikTok bios. |
| **Thu 5 Nov** | **21:45** | **11:00** | **Long video public.** Pin `pinned_comment.txt` at once. **Share the link with your network.** Check dub, chapters, end screen. Test & compare running. Reply until ~23:45. |
| Fri 6 Nov | 20:45 | 10:00 | Short ① live → pinned comment; Related video if missing; post ① on FB, IG, TikTok. |
| Fri 6 Nov | 21:45 | 11:00 | Community poll (if available). Replies. |
| Sat 7 Nov (Tihar) | 20:45 | 10:00 | Short ③ live (pre-scheduled). Pinned comment + FB/IG/TikTok now or next morning. |
| Sun 8 Nov (Laxmi Puja / Diwali) | 20:45 | 10:00 | Short ② live (pre-scheduled). Pinned comment + socials next morning is fine. |
| Mon 9 Nov | 20:45 | 10:00 | Short ④ live → pinned comment → FB, IG, TikTok. |
| Tue 10 Nov | evening | — | Glance at CTR/retention (don't act). |
| Thu 12 Nov | 21:45 | 11:00 | Long video on the Facebook Page (4.1), Hindi track if offered; first comment = credits + YouTube link. Write down: views, CTR, avg view duration, top geographies, Hindi share, Shorts viewed-vs-swiped. Send to Claude. |
| ~Thu 19 Nov | — | — | Test & compare result. Then decide any title change. |
| Thu 3 Dec (target, tentative — research not started) | 21:45 | 11:00 | Episode 02, Manaslu 2022 (changed from Lukla on 4 Nov; Lukla is now planned as Episode 03). Never promise this date to viewers. Skips Thanksgiving week (26–29 Nov). |
