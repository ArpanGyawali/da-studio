# Publishing guide: Episode 05, British Airways Flight 5390

Long video: §1–7. The four Shorts and their schedule: §8 (texts in `../shorts/shorts.md`).
Follow it top to bottom. Times are **NPT (Kathmandu)** and **ET (US Eastern)**: NPT = ET + 10 h 45 min; UK = ET + 5 h;
India = NPT − 15 min. YouTube moves buttons now and then: where it says "if you see…", skip it if it is not there.

**Launch (proposed, the creator decides): Tuesday 22 December 2026, 21:45 NPT = 11:00 ET** (= 16:00 UK, 21:30 India),
the same slot as episodes 01, 02 and 04. Upload **Unlisted** first, review, then **Visibility → Schedule**. Allow about
6 hours for HD processing. Not a Premiere. If you would rather stay clear of Christmas week, the same slot on
Tuesday 29 December works; nothing in this guide changes except the dates in §8.1.

Every text to paste is in **§6** at the end.

---

## 1. Pre-flight

### 1.1 Files (absolute paths on the laptop)
| # | What | File | Check |
| --- | --- | --- | --- |
| 1 | Long video (master) | `E:\Arpan_yt_extra\da-studio\episodes\05-ba-5390\edit\final\ep05_ba5390_final_1080.mp4` | 14:26.7, 1920×1080 30 fps, 639 MB, audio = English mix v1 at −14.0 LUFS, peak −1.4 dBFS (measured on the file, 21 Dec). Never the 960×540 files in `edit\check\`. |
| 2 | Thumbnails | `E:\Arpan_yt_extra\da-studio\episodes\05-ba-5390\visuals\thumbs\Thumb05-E1-DontLetGo.jpg` (first choice), `Thumb05-D1-HesOutside.jpg` (second) | 1280×720 JPG. **The creator has not confirmed the choice yet.** |
| 3 | Subtitles | `E:\Arpan_yt_extra\da-studio\episodes\05-ba-5390\edit\captions_en.srt` (English, 212 cues) | Made 21 Dec by `edit/build_captions.py` from the narration script and its timeline. Each cue starts with its narration part; inside a long part the split is by character position, so a cue can be a few tenths of a second early or late. Max 2 lines × 44 characters. Upload in §2.2. |
| 4 | Text | this file, §6 | |

**Hindi audio track (24 Dec):** `edit\final\ep05_ba5390_hi_audio.m4a` (AAC 320 kb/s, 48 kHz stereo, 14:26.70, the
same length as the master to the sample; -14.0 LUFS, peak -1.4 dBFS). Add it in Studio → the video → Languages →
Add language → Hindi → Audio → Add. It is the same mix as the English (`sound/mix05.py` with `MIX_LANG=hi`): the same
music, effects and radio treatment on the same lines, every cue on the same time; only the narration is swapped
(`voice/ep05_hi_v2.wav`). Uncompressed copy: `sound\bulk\mix\ep05_mix_hi_v1.wav`. Nobody has listened to the Hindi
mix yet, and line s04 (the co-pilot's age) still needs a human ear (`voice/NARRATION_HI_V1.md`). Hindi title,
description and thumbnail are not made yet.

### 1.2 Rights and disclosure (tick each)
- [ ] **AI disclosure:** AI narrator voice, realistic Google Flow (Veo) reconstructions that show people (no readable
      face), and a thumbnail built on a Flow frame → **"Altered or synthetic content: Yes"** on every upload, every
      platform. Every reconstruction shot carries "Reconstruction" on screen, and the film says so in words at 1:54
      ("What you see outside that window is a reconstruction").
- [ ] **Music credit in the description** (§6.2): "Music by Scott Buckley, released under CC-BY 4.0.
      www.scottbuckley.com.au". Without it his system places an automatic Content ID claim. If a claim still appears:
      do not dispute it in Studio; use his release form at scottbuckley.com.au/library/copyright-claims-release and tell
      Claude.
- [ ] **vidIQ sounds: licence not confirmed.** Three sounds from vidIQ's library are in the mix (a layer of the bang,
      the click, and layers of the cabin and wind). Check your vidIQ plan's terms for use in a video edited outside
      their editor. If the answer is no, tell Claude before uploading: the mix can be rebuilt with our own generated
      versions (about 10 minutes, then a new join; the picture is not re-rendered).
- [ ] **Photo credits** are on screen in the film (three Commons photos, CC BY-SA 2.0) and repeated in the pinned
      comment (§6.4). The AAIB bolt photograph and report pages are Open Government Licence v3.0.
- [ ] **No real radio recording is used.** The radio lines are the narrator reading the official transcript through a
      radio filter, under a card that says "transcript". If a commenter asks, say exactly that.
- [ ] **Category: Entertainment** (playbook §7).

### 1.3 Monetisation
Only if the channel is in the Partner Programme. Let YouTube place mid-rolls automatically, then in Studio →
Monetisation → Ad breaks move any break that lands inside a sentence to the nearest chapter start (§6.2 times). The
best natural breaks are 3:53 (start of the night shift) and 7:57 (back in the air).

---

## 2. YouTube (desktop, Studio)

### 2.1 Upload and Details
1. **Create → Upload videos** → the master (§1.1 #1). Keep the tab open until "Upload complete".
2. **Title:** `A Pilot Was Sucked Halfway Out at 17,000 ft. They Thought He Was Dead` (68 characters; §5 for the test).
3. **Description:** paste §6.2.
4. **Thumbnail:** **Upload file** → `Thumb05-E1-DontLetGo.jpg`.
   Then **Test & compare → Thumbnail only** → E1, then `Thumb05-D1-HesOutside.jpg` → **Done**. YouTube shows them
   evenly for up to 14 days and keeps the one with the most watch time. If the button only appears after publishing,
   set it up at launch (§2.3).
5. **Playlists:** "Decision Altitude".
6. **Audience:** "No, it's not made for kids". Age restriction: no.
7. **Show more:**
   - Paid promotion: unticked.
   - **Altered content: Yes.**
   - Automatic chapters: leave on (the description's chapters start at 0:00 and take priority).
   - **Tags:** paste §6.3.
   - Video language **English**; caption certification "This content has never aired on television in the US".
   - Location (optional): Didcot, England.
   - Licence Standard; Allow embedding on; Notify subscribers on.
   - **Category: Entertainment.**
   - **Comments:** On, "Hold potentially inappropriate comments for review". Sort by Top.
8. **Next → Video elements:**
   - **End screen → Add**, from **14:07** to the end (14:26). The picture already has the two boxes and the round slot:
     a. Left box: **Video → Choose specific video → episode 04** ("At 17, She Fell 3 km Into the Amazon. The Hard Part
        Came Next"), or whichever episode is doing best in Analytics.
     b. Right box: **Video → Best for viewer**.
     c. **Subscribe** in the round slot.
     Preview (the elements must sit on the boxes) → **Save**.
   - **Cards:** none (the story should not be interrupted).
9. **Checks:** wait for "No issues found". If a music claim appears, see §1.2.
10. **Visibility → Unlisted → Save.** Then do §2.2 on the unlisted video.
11. **Review the unlisted video** with its link, on a phone **and** a big screen. Watch at least: the first minute
    (radio line at 0:00, title at 0:44), the bang at 2:12, the storeman's sentence at 5:10, the grip shot at 9:51, the
    kick at 10:41, the landing at 11:30, the question at 13:58, the end screen at 14:07.
    Check: HD is ready, the chapters show on the progress bar, **CC → English** shows our subtitles in time, the picture
    is not washed out or too contrasty next to the file on the laptop (the file is flagged full-range colour; if it
    looks wrong on YouTube, tell Claude: a re-encode takes minutes, not a re-render). Do not share the link yet.
12. **Schedule:** Studio → Content → the video → **Visibility → Schedule → 22 Dec 2026, 11:00, (GMT-05:00) Eastern Time**
    (or **21:45, (GMT+05:45) Kathmandu**; zone and time must agree) → **Schedule**.

### 2.2 Subtitles
Studio → **Subtitles** → the video → **Add language → English** → Subtitles → **Add → Upload file → With timing** →
`captions_en.srt` → **Publish**. (If YouTube already made "English (automatic)", leave it; ours shows first.)
If YouTube offers **auto-dubbing**, leave it **off** (auto-dubs of the AI voice are not checked).

### 2.3 Launch hour: 21:45 NPT / 11:00 ET
1. Open the video: public, HD available.
2. **Pinned comment at once:** paste §6.4 → **⋮ → Pin**. Reload: pinned and complete. If it is held for review: Studio →
   Comments → Held for review → Approve, then pin again.
3. Check: chapters, subtitles, end screen at 14:07. If Test & compare was not offered at upload, set it up now.
4. **Update episode 04's end screen:** Studio → that video → Editor → End screen → the "watch next" box → Video → this
   episode → Save.
5. Then the other platforms (§3). Stay about 2 hours: reply to comments, change nothing else.

### 2.4 Community posts (if the channel has "Create post")
- **Day 2, 21:45 NPT:** poll. Image: the question frame at 13:58 or thumbnail E1. Text:
  `4 a.m. You run the parts store. A man with 33 years of service is holding the wrong bolt. You told him once. He has decided, and the job is his to sign. Do you say it again?`
  Options: `Say it again` / `Leave it`. Link the video.
- **Day 5–6:** image post with the real AAIB bolt photograph (credit in the post: "Photo: AAIB, Open Government
  Licence v3.0"). Text:
  `Two-thirds of a millimetre. That was the difference between these two bolts, and between an ordinary Sunday flight and a captain outside his own aircraft at 17,000 ft.` + link.

---

## 3. Other platforms (long video, launch night)

Nothing in this film waits on anyone's permission, so the only reason to post a **link** rather than the file elsewhere
is that we want the views on YouTube.

| Platform | What | When |
| --- | --- | --- |
| YouTube | the long video | 21:45 NPT |
| Facebook Page | **link post** to the YouTube video (§6.5), image = the thumbnail | right after launch |
| Instagram | **feed post** (thumbnail, 1080×1350 crop; caption §6.6) + **Story** with a **Link sticker** to the YouTube video | right after launch; Story again on day 2 |
| Threads / X | text post + thumbnail + the YouTube link (§6.7). On X put the link in the **first reply** | right after launch |
| WhatsApp / your own network | the YouTube link + the one-line hook (§6.7) | right after launch |

On every platform: AI label **on** where the app offers one. "Meta AI translations": off.

Reddit and forums: optional, and only where the community's rules allow own-channel links (read them first). Aviation
communities check facts hard; the sources in §6.2 are the answer to any challenge. Never post the same link to several
communities on the same day.

---

## 4. First 48 hours and first week

### Do
1. **Replies:** launch night 21:45 and 23:30 NPT, then morning and evening for 3 days. Real questions: answer.
   Factual corrections: check against `../sources.md` and `../factcheck.md`, add "Correction: …" to the pinned comment,
   tell Claude.
2. **Likely comments, and the sourced answers:**
   - "It was 84 passengers / Flight 111": 81 passengers and 6 crew, 87 in all, per the official report. "One-Eleven" is
     the aircraft type, not the flight number.
   - "Was it 18 minutes or 22?": the official report gives 22 minutes from the window leaving to the stop on the
     runway; Nigel Ogden's own later account says 18.
   - "Why didn't they let go? I heard the body would have hit the engine": that reason comes from later tellings and
     from Ogden's 2005 account. The official report gives no reason; it records what they believed and what they did.
   - "Who was the engineer?": the report never names him, and neither do we.
   - "Is that the real radio?": no. It is the official transcript, read by the narrator.
3. **Analytics** (write down in `analytics.md`, don't react before day 7): impressions CTR, average view duration and
   the retention curve (first 30 s; the cut from the sky to the hangar at 3:53 is the biggest risk; the return at
   7:57), traffic sources, Test & compare status.

### Don't touch
- Title and thumbnails while Test & compare runs.
- Don't delete/re-upload, don't flip private/public. No bought views, no sub-for-sub.

---

## 5. Test plan
1. **Now:** title fixed, **thumbnail test E1 / D1** (thumbnail only). E1 is the default.
2. **When it finishes** (up to 14 days): keep the winning thumbnail. Then **Test & compare → Title only:** the current
   title vs `One Wrong Bolt. 87 People. 17,000 Feet.` (the mystery angle; `../script.md` "Titles").
3. Write both results into the playbook (which hook type won, which title shape won), or send them to Claude.

---

## 6. Copy-paste texts

### 6.1 Title
```
A Pilot Was Sucked Halfway Out at 17,000 ft. They Thought He Was Dead
```

### 6.2 Description
```
British Airways Flight 5390 · 10 June 1990

Thirteen minutes after take-off, the windscreen in front of the captain blows out. He goes out through the opening, and the wind bends him back across the roof. Only his legs are still inside. The cabin crew hold on to a man they believe is dead, and a co-pilot is left alone to land 87 people on a runway he does not know.

But this did not begin in the sky. It began the day before, at about four in the morning, with a bolt two-thirds of a millimetre too thin, and one sentence from a storeman that might have stopped it. He said it once. This film is about that sentence. Would you have said it twice?

Chapters
0:00 I believe he is dead
0:56 Straps off
2:04 It's a bomb
3:53 They're 8Ds
7:09 What he saw
7:57 How do you read
10:20 All the help I can get
11:42 Not a one-off
13:31 Say it twice

Nobody died on Flight 5390.

The engineer is never named in the official report, and is not named here. The radio lines are the official transcript, read by the narrator; they are not a recording. Where a line comes from a later interview rather than the report, the film says so on screen.

Main sources
- UK Air Accidents Investigation Branch, Aircraft Accident Report 1/92 (BAC One-Eleven G-BJRT, 10 June 1990): https://commons.wikimedia.org/wiki/File:1-1992_G-BJRT,_BAC-111,_BA_5390,_10_June_1990.pdf
- AAIB Report 1/92, Appendices A–F (radio transcript, bolt photograph, psychologist's comments): https://assets.publishing.service.gov.uk/media/5422faa8ed915d13710007d1/1-1992_G-BJRT_Append.pdf
- Hansard, written answers, "Jet cockpit window incident", 20 June 1990: https://api.parliament.uk/historic-hansard/written-answers/1990/jun/20/jet-cockpit-window-incident
- London Gazette, issue 52767, 30 December 1991: https://www.thegazette.co.uk/London/issue/52767/supplement/27
- Nigel Ogden, "This is your captain screaming", The Sydney Morning Herald, 5 February 2005 (his own account)
- The Telegraph (Chris Leadbeater), 20 November 2020
- ABC News Australia (Lucy Sweeney), 15 January 2023: https://www.abc.net.au/news/2023-01-15/ba5390-pilot-sucked-out-windscreen-the-ultimate-nightmare/101813438
- NZ Herald (Thomas Bywater), 18 November 2020, on the well-known "photo" being a still from a 2005 television reconstruction
- S. Folkard, D. A. Lombardi and P. T. Tucker, "Shiftwork: safety, sleepiness and sleep", Industrial Health 43(1), 2005: https://www.jstage.jst.go.jp/article/indhealth/43/1/43_1_20/_article
- J. Reason and A. Hobbs, Managing Maintenance Error (2003)
Photo and sound credits: see the pinned comment.

Music by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au
Tracks: She Moved Mountains, Decoherence, Intervention, The Weight of Air: Katabasis I, Permafrost, The Long Dark.

About this video
Made in Kathmandu. The narration voice is AI-generated (a synthetic voice, not a copy of any real person). There is no known film or photograph of the captain outside the aircraft: those scenes, and the hangar scenes, are AI reconstructions made with Google Flow, marked "Reconstruction" on screen, with no real person's face. Photographs of the real aircraft and the real bolts are credited on screen.

Decision Altitude: real people, impossible situations, and the decision that decided everything. Subscribe so you are there for the next one.

#BA5390 #AviationHistory #AirCrashInvestigation #TrueStory #Documentary
```

### 6.3 Tags
```
british airways flight 5390, ba 5390, pilot sucked out of plane, pilot sucked out of cockpit window, tim lancaster, alastair atchison, nigel ogden, bac one-eleven, windscreen blowout, explosive decompression, air crash investigation, aviation documentary, aviation history, 1990, southampton airport, wrong bolts, maintenance error, human factors, true story documentary, decision making, decision altitude
```

### 6.4 Pinned comment (post and pin at launch)
```
4 a.m. You run the parts store. The man in front of you has 33 years of service, and he is holding the wrong bolt. You have told him once. He has decided, and the job will carry his signature, not yours. Do you say it again? Tell me below.

Nobody died on Flight 5390.

(Every date, number and quote comes from the sources in the description. The radio lines are the official transcript read by the narrator, not a recording. If you spot an error, tell me and I will correct it here.)

CREDITS. Photos were cropped, graded and animated for this video.

Photos, Wikimedia Commons: Rob Hodgkins (G-BJRT at Birmingham, 1989), CC BY-SA 2.0 · Andrew Thomas (G-BJRT at Gatwick, 1984), CC BY-SA 2.0 · Alan Wilson (a One-Eleven flight deck, museum aircraft), CC BY-SA 2.0
Bolt photograph and report pages: UK Air Accidents Investigation Branch. Contains public sector information licensed under the Open Government Licence v3.0.
Maps and diagrams: drawn for this channel (schematic).

Music by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au (She Moved Mountains, Decoherence, Intervention, The Weight of Air: Katabasis I, Permafrost, The Long Dark)
Sound effects: made for this channel, with three from the vidIQ sound library. No real aircraft warning, radio call or person's voice is used.
AI: reconstructions made with Google Flow (Veo); narration is a synthetic AI voice. Thumbnail: illustration over a Flow frame.
Licences: creativecommons.org/licenses/by-sa/2.0 · creativecommons.org/licenses/by/4.0 · nationalarchives.gov.uk/doc/open-government-licence/version/3
```

### 6.5 Facebook Page (link post)
```
10 June 1990. At 17,000 feet, a jet's windscreen blows out and the captain goes with it. Only his legs are still inside. The crew hold on to a man they believe is dead, and the co-pilot has to land 87 people alone.

It began the day before, with a bolt two-thirds of a millimetre too thin, and one warning that was given once.

New episode of Decision Altitude: [YouTube link]
Reconstruction scenes are AI-made; narration is an AI voice.
#BA5390 #AviationHistory #TrueStory
```

### 6.6 Instagram feed post
```
At 17,000 feet, the windscreen blew out and took the captain with it. The crew held his legs. They thought he was dead. They did not let go.
It began with a bolt two-thirds of a millimetre too thin, and one sentence said once.
Full story: Decision Altitude on YouTube (link in bio).
Reconstruction scenes are AI-made; narration is an AI voice.
#BA5390 #AviationHistory #AirCrashInvestigation #TrueStory #Documentary
```

### 6.7 Threads / X / WhatsApp (short)
```
A captain was sucked halfway out of his jet at 17,000 ft. His crew held on to a man they thought was dead, for 22 minutes. It all began with one bolt, and one warning said once. New Decision Altitude episode: [YouTube link]
```

---

## 7. Notes this guide relies on
- Title and test titles: `../script.md` "Titles" (v4). Thumbnails: `../visuals/thumbs/` (E1 and D1 are Claude's
  picks; the creator has not confirmed).
- Chapters: `../edit/edl.json` `chapters`, rounded down to whole seconds. End screen 846.7–866.7 s.
- Credits: the three Commons photos are the only third-party pictures in the cut (`../sources.md`, licences confirmed
  on the file pages). All maps are drawn in code.
- Music: the six tracks listed are the ones `sound/mix05.py` places; Anabasis I was downloaded but is not used.
- Not done for this episode: Hindi title, description and thumbnail (the Hindi audio track is ready, see the top); a full start-to-finish watch of the 1080p file by anyone but
  the creator.

---

## 8. Shorts (four, English)

The creator's rule for this episode (21 Dec): fewer Shorts, each one strong. Four (second pass, 21 Dec: the first Short was split in two and the others got more context). Each has its own script
and its own sound mix; none is a crop of the long video. Details, scripts and copy-paste texts: `../shorts/shorts.md`.

Files: `E:\Arpan_yt_extra\da-studio\episodes\05-ba-5390\visuals\renders\shorts\Ep05-Short-*.mp4`.

### 8.1 Schedule (one every third day, the strongest first)
Each Short goes up at **21:45 NPT / 11:00 ET**. If the launch moves, move these by the same number of days.

| Day | Date | Short |
| --- | --- | --- |
| 2 | Wed 23 Dec | ① Outside: "His Captain Is Outside the Jet at 17,000 ft. Would You Let Go?" (+ Poll) |
| 5 | Sat 26 Dec | ② Never let go: "They Thought Their Captain Was Dead. Then Something Moved." (stops on the cliffhanger) |
| 8 | Tue 29 Dec | ③ Talk me down: "Captain Outside the Window. He Had to Land It Alone." |
| 11 | Fri 1 Jan | ④ Say it again: "4 a.m. He Is Holding the Wrong Bolt. Do You Say It Again?" (+ Poll) |

Why this order: ① carries the hook people search for while the long video is newest, and ends on a question. ② answers
it three days later. ③ is the most tense. ④ is our own angle and has the second poll; it also works as a second push
for the long video.

### 8.2 Every Short, at upload (YouTube app or Studio)
1. Upload the MP4 (vertical, under 60 s). Paste the title and description from `../shorts/shorts.md`.
2. **Related video → the long episode.** Check on a phone that the link shows under the title.
3. **Altered or synthetic content → Yes.** Not made for kids. Category: Entertainment.
4. The description must keep the line "Music by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au".
   A Short over 60 s with a music claim is blocked worldwide; ours are under 60 s and credited, so both guards hold.
5. **Poll sticker** on the last ~4 s of two Shorts. ①: "Would you have let go?" → "Hold on" / "Let go". ④: "Do you say it again?" → "Say it again" / "Leave it".
6. Don't put a link in the comments (it cannot be tapped). Reply to comments that evening and the next morning.

### 8.3 Measure (48 h and day 7, one row per Short)
| Short | 48 h views | viewed vs swiped % | avg % viewed | subs | long views from it | day 7 views |
| --- | --- | --- | --- | --- | --- | --- |
| ① Outside |  |  |  |  |  |  |
| ② Never let go |  |  |  |  |  |  |
| ③ Talk me down |  |  |  |  |  |  |
| ④ Say it again |  |  |  |  |  |  |

A Short under ~50 % "viewed" means the next one gets a new opening before it goes up.

## Update 25 Dec 2026: true-story packaging (approved by the creator)
- New long-video title: `A Pilot Was Sucked Halfway Out at 17,000 ft | True Story, Flight 5390` (replaces the live title, which has a typo inside "They").
- Stamped thumbnails for the test: `visuals/thumbs/Thumb05-D1-TrueStory.jpg` and `Thumb05-E1-TrueStory.jpg` (copies in the desktop folder `upload_ep05`). Changing them restarts Test & compare.
