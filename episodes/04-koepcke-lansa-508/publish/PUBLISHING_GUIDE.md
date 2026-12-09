# Publishing guide: Episode 04, LANSA 508 (Juliane Koepcke)

Long video: §1–7. The five Shorts and their posting schedule: §8 (texts in `../shorts/shorts.md`).
Follow it top to bottom. Times are **NPT (Kathmandu)** and **ET (US Eastern)**: NPT = ET + 10 h 45 min; UK = ET + 5 h;
India = NPT − 15 min. YouTube moves buttons now and then: where it says "if you see…", skip it if it is not there.

**Launch (creator, 8 Dec): today, Tuesday 8 December 2026, 21:45 NPT = 11:00 ET** (= 16:00 UK, 21:30 India), the
same slot as episodes 01 and 02. Upload **Unlisted** as soon as the 1080p master is ready (it is rendering now on the
laptop), review, then **Visibility → Schedule**. Allow about 6 hours for HD processing. **If the upload is not finished
by about 16:00 NPT, schedule for Wednesday 9 Dec at the same time instead.** Not a Premiere.

Every text to paste is in **§6** at the end.

---

## 1. Pre-flight

### 1.1 Files (absolute paths on the laptop)
| # | What | File | Check |
| --- | --- | --- | --- |
| 1 | Long video (master) | `E:\Arpan_yt_extra\da-studio\footage\final\Ep04-Episode_v6_1080p.mp4` | 14:47.38, 1920×1080 30 fps, 1.3 GB, audio = English mix v6 (render checked 8 Dec). Never the 540p preview files. |
| 2 | Hindi audio track | `E:\Arpan_yt_extra\da-studio\episodes\04-koepcke-lansa-508\sound\bulk\mix\ep04_mix_hi8.m4a` | 14:47.38, AAC 256k, -14 LUFS. hi8 = hi6 with the background dipped up to 6 dB under the words where it was loud (storm 2:39–2:54, cold open, 6:06–6:15, flies 9:00). The only .m4a in that folder; older mixes are in `mix\old\`. |
| 3 | Thumbnails | `E:\Arpan_yt_extra\da-studio\episodes\04-koepcke-lansa-508\visuals\Thumb04-A-1Alive92.png` (A), `Thumb04-C-Alone11Days.png` (C). Thumbnail B (the map) is dropped: it only makes sense after watching. | 1280×720. If YouTube says a file is over 2 MB, tell Claude (a JPG copy takes a minute). |
| 4 | Text | this file, §6 | The Hindi texts should be glanced at by a Hindi speaker. |

| 5 | Subtitles | `E:\Arpan_yt_extra\da-studio\episodes\04-koepcke-lansa-508\edit\captions_en.srt` (English, 212 cues), `captions_hi.srt` (Hindi, 203 cues) | Made 8 Dec by `edit/build_captions.py`: English = the spoken script in written form (Juliane Koepcke, LANSA, Panguana, Pucallpa, hoatzin, 1971, Flight 508), timed to the narration's words; Hindi = the dub script, timed to the Hindi voice. Every English cue starts within 0.3 s of the voice. Max 2 lines × 42 characters, 1–6 s. Upload in §2.2 step 5; they can also be added any time after launch. |

### 1.2 Rights and disclosure (tick each)
- [ ] **AI disclosure:** AI narrator voice (English and Hindi), realistic Google Flow (Veo) reconstructions, and thumbnail
      A (a Flow frame + drawing) → **"Altered or synthetic content: Yes"** on every upload, every platform.
- [ ] **Permission requests sent** to Panguana and Wings of Hope (`visuals/permission_emails.md`; sources.md says sent,
      replies pending). Six photos in the film come from them (Panguana: the 1969 canoe photo, the c.1955 family photo,
      Juliane and Erich Diller 2023, the station 2019; Wings of Hope: Bob Weninger, the Pucallpa memorial 1972). Under
      the 8 Nov house rule they can go in while the reply is pending; **if either says no, blur at once** (§4).
      If you have not actually sent them yet, send them today before publishing (fill in the channel link and today's date).
- [ ] **Credits** in the pinned comment (§6.4): pin it the moment the video is live.
- [ ] **Music:** original score owned by the channel. Sound effects: made in code, Mixkit (free licence), one CC BY-SA
      bird recording (credited) and CC0 recordings. No library music, so nothing should be claimed or muted.
- [ ] **Category: Entertainment** (playbook; episode 03 was set to Film & Animation by mistake, fix that too if not done).

### 1.3 Monetisation
Only if the channel is in the Partner Programme. The film has no mid-roll black built in (it fades only at the start
and into the end screen). If ads are on: let YouTube place mid-rolls automatically, then in Studio → Monetisation → Ad
breaks move any break that lands inside a sentence to the nearest chapter start (§6.2 times).

---

## 2. YouTube (desktop, Studio)

### 2.1 Upload and Details
1. **Create → Upload videos** → the master (§1.1 #1). Keep the tab open until "Upload complete".
2. **Title:** `At 17, She Fell 3 km Into the Amazon. The Hard Part Came Next` (fixed for now; §5 for the later title test).
3. **Description:** paste §6.2.
4. **Thumbnail:** **Upload file** → `Thumb04-A-1Alive92.png`.
   Then **Test & compare** → **Thumbnail only** (not title, not combinations) → A, then `Thumb04-C-Alone11Days.png`
   → **Done**. YouTube shows the two evenly for up to 14 days and keeps the
   one with the most watch time; if none is clearly better it keeps A. If the button only appears after publishing,
   set it up at launch (§2.3).
   **9 Dec update (CTR 1.8 %, 23 views in 12 h):** both thumbnails were too dark for YouTube's dark feed. Brighter
   versions: `Thumb04-A2-1Alive92-bright.png` (canopy and river lifted, sky unchanged) and
   `Thumb04-C2-Alone11Days-bright.png` (forest lifted, darker patch behind the words). Swap: Studio → the video →
   Details → thumbnail → **Test & compare → Stop test** → upload **A3** as the thumbnail → **Test & compare** → A3, then
   **C3** → **Done**. A3 = `Thumb04-A3-1Alive92-cinema.png`: A2 graded as a film frame, "1 ALIVE" above the horizon,
   "OF 92" below it, warm last light along the horizon, a realistic forked lightning bolt, vignette, grain.
   C3 = `Thumb04-C3-Alone11Days-cinema.png`: C2 with the press-room flag and wood sunk into forest-dark, warm sun in
   the rays, the same film grade. They replace A2 and C2. Stopping loses the first test's data, which is fine: at this traffic it could not have finished.
   Leave the new test alone for 7 days.
5. **Playlists:** "Decision Altitude".
6. **Audience:** "No, it's not made for kids". Age restriction: no.
7. **Show more:**
   - Paid promotion: unticked.
   - **Altered content: Yes.**
   - Automatic chapters: leave on (the description's chapters start at 0:00 and take priority).
   - **Tags:** paste §6.3.
   - Video language **English**; caption certification "This content has never aired on television in the US".
   - Location (optional): Puerto Inca, Peru.
   - Licence Standard; Allow embedding on; Notify subscribers on.
   - **Category: Entertainment.**
   - **Comments:** On, "Hold potentially inappropriate comments for review". Sort by Top.
8. **Next → Video elements:**
   - **End screen → Add**, from **14:27** to the end (14:47). The picture already has the two boxes and the round slot:
     a. Left box: **Video → Choose specific video → episode 02** ("She Said It Was Too Dangerous. Then She Went Back.")
        or episode 03, whichever is doing better in Analytics.
     b. Right box: **Video → Best for viewer**.
     c. **Subscribe** in the round slot, bottom centre.
     Preview (the elements must sit on the boxes) → **Save**.
   - **Cards:** none on this one (the story should not be interrupted).
9. **Checks:** wait for "No issues found". A claim would be unexpected: open it, don't dispute, tell Claude.
10. **Visibility → Unlisted → Save.** Then do §2.2 (Hindi audio) on the unlisted video.
11. **Review the unlisted video** with its link, on a phone **and** a big screen. Watch at least: the first 2 minutes
    (thunder at 0:03), the title card at 0:47, the cabin storm at 2:39, the flies at 8:59, the end screen at 14:27.
    Check: HD is ready, the chapters show on the progress bar, ⚙ → Audio track → Hindi plays in sync (30 s around 1:00
    and around 9:30), **CC → English** shows our subtitles in time (names spelled right), **CC → Hindi** shows Hindi.
    Do not share the link yet.
12. **Schedule:** Studio → Content → the video → **Visibility** → **Schedule** → **8 Dec 2026, 11:00, (GMT-05:00) Eastern
    Time** (or **21:45, (GMT+05:45) Kathmandu**; zone and time must agree) → **Schedule**. It goes public by itself.

### 2.2 Hindi audio track (required: the title card says "Audio also in Hindi (हिंदी)")
Studio → **Languages** → the video → **Add language → Hindi**:
1. **Dub → Add → Select file** → `ep04_mix_hi8.m4a` → wait for processing → **Publish**.
   The video **must not go public without this track.** If there is no Dub column, stop and tell Claude.
2. **Title & description → Add** → paste §6.5 (the text under TITLE and DESCRIPTION) → **Publish**.
3. Preview: ⚙ → **Audio track** lists English (original) and Hindi.
4. If YouTube offers **auto-dubbing** into other languages, leave it **off** (our Hindi is our own; auto-dubs of the
   AI voice into other languages are not checked).
5. **Subtitles:** in the same Languages page, row **English** → Subtitles → **Add** → **Upload file** → **With timing** →
   `captions_en.srt` → **Publish**. Row **Hindi** → Subtitles → **Add** → **Upload file** → **With timing** →
   `captions_hi.srt` → **Publish**. (If YouTube already made "English (automatic)", leave it; ours shows first.)
   Caption certification stays "This content has never aired on television in the US".

### 2.3 Launch hour: Tue 8 Dec, 21:45 NPT / 11:00 ET
1. Open the video: public, HD available.
2. **Pinned comment at once:** paste §6.4 → **⋮ → Pin**. Reload: pinned and complete. If it is held for review: Studio →
   Comments → Held for review → Approve, then pin again.
3. Check: Hindi audio track, chapters, end screen at 14:27. If Test & compare was not offered at upload, set it up now.
4. **Update episode 02's (or 03's) end screen:** Studio → that video → Editor → End screen → "Watch next" box → Video →
   this episode → Save.
5. Then the other platforms (§3). Stay about 2 hours: reply to comments, change nothing else.

### 2.4 Community posts (if the channel has "Create post")
- **Day 2, Wed 9 Dec, 21:45 NPT:** poll. Image: a frame of the boat on the bank (~8:21; Claude can export it). Text:
  `Day 10 in the Amazon, alone, 17 years old. You reach a river. On the bank there is a boat with a motor, and no one around. Do you take it?`
  Options: `Take the boat` / `Wait`. Link the video.
- **Day 5–6:** image post with the Panguana station photo (credit it in the post: "Photo: Andreas Baumgart / Panguana")
  **only once Panguana has replied yes**; otherwise use thumbnail C. Text:
  `She went back. Juliane Koepcke runs Panguana, the research station her parents built, and has protected more than 2,400 hectares of the forest that saved her.` + link.

---

## 3. Other platforms (long video, launch night)

**Permission scope matters.** The Panguana and Wings of Hope requests were made for the YouTube episode. So the long
video goes **natively on YouTube only** for now. Everywhere else, post a **link** to YouTube with a frame or the
thumbnail, not the video file. Once Panguana and Wings of Hope reply yes (and you ask them "may I also post it on
Facebook?"), the full video can go natively on the Facebook Page as well.

| Platform | What | When |
| --- | --- | --- |
| YouTube | the long video + Hindi track | 21:45 NPT |
| Facebook Page | **link post** to the YouTube video (§6.6), image = thumbnail A | right after launch |
| Instagram | **feed post** (thumbnail A, 1080×1350 crop; caption §6.7) + **Story** with a **Link sticker** to the YouTube video | right after launch; Story again on day 2 |
| Threads / X | text post + thumbnail A + the YouTube link (§6.8) | right after launch |
| WhatsApp / your own network | the YouTube link + the one-line hook (§6.8) | right after launch |
| TikTok | nothing for the long video (TikTok is for the Shorts, planned separately) | — |

### 3.1 Facebook Page (Meta Business Suite → Create post)
1. Paste the caption (§6.6) with the YouTube link at the end; let the link preview load, or attach thumbnail A as the image.
2. **If you see** an AI label toggle: **on**. "Meta AI translations": **off**. **Publish.**
3. Do not upload the video file itself yet (permissions, above).

### 3.2 Instagram
1. **Feed post:** **+ → Post** → thumbnail A cropped to 4:5 → caption §6.7 → **Advanced settings → Add AI
   label: on** → **Share**. Put the YouTube link in your **bio** for launch week ("link in bio").
2. **Story:** **+ → Story** → thumbnail A → **Sticker → Link** → the YouTube URL, text "Watch the full story" → share.

### 3.3 Threads / X
Post §6.8 with thumbnail A attached and the link. On X put the link in the **first reply** (links in the main post
are shown less). Mark as AI-assisted if the app asks.

### 3.4 Reddit and forums
Optional, and only where self-promotion is allowed by the community's rules (read them first; many documentary
communities ban own-channel links). Never post the same link to several communities on the same day.

---

## 4. First 48 hours and first week

### Do
1. **Replies:** launch night 21:45 and 23:30 NPT, then morning and evening for 3 days. Real questions: answer.
   Factual corrections: check against `../sources.md`, add "Correction: …" to the pinned comment, tell Claude.
2. **Permissions:** answer Panguana and Wings of Hope the day they reply; log the reply and date in `../sources.md`
   ("Permission requested" table). **If either says no:** Studio → video → **Editor → Blur** (custom blur over their photo
   for its seconds), delete their line from the pinned comment, tell Claude (swap list: `../edit/README.md`). After any
   Editor change, check the Hindi track is still there.
3. **Analytics** (write down, don't react before day 7): impressions CTR (episode 03 was 1.2 %; 2–10 % is normal),
   average view duration and the retention curve (first 30 s; the boat reveal ~8:21), traffic sources, Hindi audio
   share, geography, Test & compare status.

### Don't touch
- Title and thumbnails while Test & compare runs (up to ~22 Dec).
- Don't delete/re-upload, don't flip private/public. No bought views, no sub-for-sub.

### After the thumbnail test (§5)

---

## 5. Test plan (decided 8 Dec, `../script.md`)
1. **Now:** title fixed, **thumbnail test A / C** (thumbnail only; B dropped). A is the default.
2. **When it finishes** (YouTube shows the result, up to 14 days): keep the winning thumbnail. Then **Test & compare →
   Title only:** current title vs `At 17, She Survived a 3 km Fall Into the Amazon`.
3. Write both results into the playbook (which hook type won, which title shape won), or send them to Claude.

---

## 6. Copy-paste texts

### 6.1 Title
```
At 17, She Fell 3 km Into the Amazon. The Hard Part Came Next
```

### 6.2 Description
```
LANSA 508 · Juliane Koepcke
🇮🇳 हिंदी में भी उपलब्ध (Audio also in Hindi): ⚙ Settings → Audio track → Hindi

On Christmas Eve 1971, lightning tore apart LANSA Flight 508 high over the Peruvian Amazon. Juliane Koepcke, 17, fell about 3 kilometres still strapped to her row of seats, and woke up alone on the forest floor. Ninety-one people died. She was the only one who came home.

The fall made her famous. This film is about what came after: eleven days alone, a collarbone broken, a wound full of maggots, and a string of decisions she made with no one to ask. Her father had taught her to follow moving water. Her mother had taught her the birds. And on the tenth day she reached a boat with a motor, and would not take it. Why? And what would you have done?

Chapters
0:00 Christmas Eve, 1971
0:49 Taught by the forest
1:51 The last seats on LANSA
2:52 The fall
4:01 Alone at the wreck
5:09 A plan made before
6:04 The planes stop coming
7:06 The bird call
8:21 The boat
9:32 Voices in the rain
11:24 The search
13:38 Would you take it?

In memory of the 91 people who died on LANSA Flight 508, among them Maria Koepcke, Peru's leading ornithologist.

Where sources disagree (days, times, distances), the video follows Juliane's own accounts and says so. Her words are quoted from her interviews and her own written account.

Main sources
- Juliane Koepcke, interview with Nicholas Asheshov, Peruvian Times, 14 Jan 1972 (her account at the time): http://www.nonesuchexpeditions.com/nonesuch-features/nicholas%20asheshov/juliana%20koepcke.htm
- Juliane Koepcke, "Nightmare in the Jungle", Reader's Digest, Feb 1973 (condensed from Stern), via the Wings of Hope archive: https://archive.wingsofhope.ngo/?p=1757
- "The Twelve Days of Christmas 1971", FAA Aviation News, 1972, via the Wings of Hope archive: https://archive.wingsofhope.ngo/?p=1735
- "Wings of Hope carries the sound of hope", ICAO Bulletin, Oct 1972: https://archive.wingsofhope.ngo/wings-of-hope-carries-the-sound-of-hope/
- BBC News Magazine, "Juliane Koepcke: How I survived a plane crash", 24 Mar 2012: https://www.bbc.co.uk/news/magazine-17476615
- The Telegraph, "Sole survivor: the woman who fell to earth", 22 Mar 2012: https://www.telegraph.co.uk/culture/books/authorinterviews/9143701/Sole-survivor-the-woman-who-fell-to-earth.html
- The Guardian, interview by Philip Oltermann, 6 Aug 2024: https://www.theguardian.com/lifeandstyle/article/2024/aug/06/a-bolt-of-lightning-struck-my-plane-and-i-plunged-3000m-into-a-rainforest
- The New York Times (Franz Lidz), 18 Jun 2021, via The Irish Times: https://www.irishtimes.com/life-and-style/people/she-fell-3km-out-of-the-sky-and-walked-away-1.4600329
- El Comercio (Lima), 24 Dec 2014: https://elcomercio.pe/lima/ocurrio-1971-avion-lansa-cae-selva-peruana-317604-noticia/
- Peru's accident commission, final report on LANSA OB-R-939 (the 1970 crash), MTC: https://www.gob.pe/institucion/mtc/informes-publicaciones/3156164-informe-final-matricula-ob-r-939-fecha-09-08-1970
- Peru's Ministry of Foreign Affairs, decoration of Dr Juliane Koepcke, 3 Apr 2019: https://www.gob.pe/institucion/rree/noticias/27182-condecoran-a-juliane-koepcke-por-su-labor-cientifica-y-academica-en-la-amazonia-peruana
- J. Leach, "Why people 'freeze' in an emergency", Aviation, Space, and Environmental Medicine 75(6), 2004: https://pubmed.ncbi.nlm.nih.gov/15198281/
- Panguana Foundation: https://www.panguana.de/
Full photo, video and sound credits: see the pinned comment.

About this video
Made in Kathmandu. The narration voice is AI-generated (a synthetic voice, not a copy of any real person). Some scenes are AI reconstructions made with Google Flow; they show places, weather and the forest, never Juliane or any other real person. Photos of real people are real photographs, credited in the pinned comment.

Support the forest that saved her: Panguana, the research station her parents founded in 1968: https://www.panguana.de/

Decision Altitude: real people, impossible situations, and the decision that decided everything. Subscribe so you are there for the next one.

#JulianeKoepcke #LANSA508 #Amazon #SurvivalStory #Peru #Documentary
```

### 6.3 Tags
```
juliane koepcke, lansa 508, lansa flight 508, plane crash survivor, sole survivor, amazon survival, survived plane crash, fell from the sky, when i fell from the sky, peru plane crash 1971, amazon rainforest, survival story, true story documentary, aviation disaster, panguana, maria koepcke, hoatzin, wings of hope, decision making, decision altitude
```

### 6.4 Pinned comment (post and pin at launch)
```
🇮🇳 हिंदी में भी उपलब्ध (Audio also in Hindi): ⚙ Settings → Audio track → Hindi

Day 10. You are 17, alone, injured, and you reach a river. On the bank there is a boat with a motor, and no one around. Do you take it? Tell me below.

Remember the 91 people of LANSA Flight 508, among them Maria Koepcke.

(Every date, number and quote comes from the sources in the description. Where sources disagree, the video follows Juliane's own accounts. If you spot an error, tell me and I will correct it here.)

CREDITS. Photos were cropped, graded and animated for this video.

Photos, Wikimedia Commons:
Klaus Schönitzer (Panguana 2004 and 2008, the Río Yuyapichis in flood, the Flight 508 door), CC BY-SA 3.0 · Maria or Hans-Wilhelm Koepcke (Panguana, 1971), CC BY-SA 3.0 · Armino87 (Panguana at night), CC BY-SA 4.0 · Arkanaperu (the Río Pachitea), CC BY-SA 4.0 · Lira y Gil collection, PUCP (the Pachitea, c. 1912), CC BY-SA 4.0 · Cancillería del Perú (Juliane Koepcke, 2019), CC BY-SA 2.0 · Clint Groves (LANSA Electra, 1968), GFDL 1.2 · US Federal Aviation Administration (Lockheed Electra), public domain · Jay Warburton (Koepcke's hermit), CC BY-SA 3.0 · Kate from UK (hoatzin), CC BY-SA 2.0 · Charles J. Sharp (hoatzin), CC BY-SA 4.0 · Kyle Van Houtan (king vulture), CC BY 4.0

Photos, with thanks (permission requested): Diller family archive / Panguana (1955, 1969) · Joachim Herbold / Panguana (2023) · Andreas Baumgart / Panguana (the station, 2019) · Wings of Hope archive (Bob Weninger; the Alas de Esperanza memorial, Pucallpa, 1972)

Maps: US Army Map Service / Defense Mapping Agency 1:100,000 sheets (Puerto Inca, Yuyapichis and neighbours), public domain, via the PCL Map Collection, University of Texas at Austin. Relief: Terrain Tiles on AWS Open Data (Mapzen; SRTM, NASA).

Video, Pexels: Ankittt Bhattacharjee · Brixiv · Cesar A. Ramirez Vallejo · Suarez Media · Ricardo Audiovisuais · K · Tom Fisk · Engin Akyurt · fachreyya balqis · Julián Armando Santos · Saulo Nulo · Florian Delée (illustrative; not the real places unless named)

Sound: hoatzin recording by Niels Krabbe, xeno-canto XC251282, CC BY-SA 4.0 (edited) · field recordings by Joseph Sardin, BigSoundBank (CC0) · Mixkit (free licence) · other sound effects made for this channel.
Music: original score for this channel.
AI: reconstructions made with Google Flow (Veo), showing places and weather only; narration in English and Hindi is a synthetic AI voice. Thumbnails: illustration over a Flow frame; 1952 map (public domain); photo Cancillería del Perú (CC BY-SA 2.0) and Klaus Schönitzer (CC BY-SA 3.0).
Licences: creativecommons.org/licenses/by-sa/4.0 · by-sa/3.0 · by-sa/2.0 · by/4.0 · gnu.org/licenses/old-licenses/fdl-1.2
```
(If Panguana or Wings of Hope says no: blur their photo and delete their name from "with thanks". When they say yes,
change "(permission requested)" to "(used with permission)".)

### 6.5 Hindi title and description (Studio → Languages → Hindi → Title & description)
Written by Claude in spoken Hindi; a Hindi speaker should glance at it first.

TITLE (Hindi):
```
17 साल की उम्र में वह 3 किलोमीटर ऊपर से अमेज़न के जंगल में गिरी। असली मुश्किल उसके बाद शुरू हुई
```

DESCRIPTION (Hindi):
```
LANSA 508 · जूलियाने कोप्के

24 दिसंबर 1971, क्रिसमस की पूर्व संध्या। पेरू के अमेज़न जंगल के ऊपर बिजली गिरने से LANSA की फ़्लाइट 508 हवा में टूट गई। 17 साल की जूलियाने कोप्के अपनी सीटों की कतार से बँधी हुई लगभग 3 किलोमीटर नीचे गिरीं, और जंगल की ज़मीन पर अकेली जागीं। 91 लोगों की जान गई। घर लौटने वाली सिर्फ़ वही थीं।

गिरने की घटना ने उन्हें मशहूर बना दिया। लेकिन ये फ़िल्म उसके बाद की कहानी है: ग्यारह दिन अकेले, टूटी हुई हंसली की हड्डी, कीड़ों से भरा घाव, और ऐसे फ़ैसले जो उन्हें किसी से पूछे बिना लेने पड़े। पिता ने सिखाया था: बहता पानी ढूँढो और उसके साथ चलो। माँ ने पक्षी पहचानना सिखाया था। और दसवें दिन उन्हें मोटर वाली एक नाव मिली, पर उन्होंने उसे नहीं लिया। क्यों? आप क्या करते?

अध्याय
0:00 क्रिसमस की पूर्व संध्या, 1971
0:49 जंगल ने सिखाया
1:51 LANSA की आख़िरी सीटें
2:52 गिरना
4:01 मलबे के पास अकेली
5:09 पहले से बनी योजना
6:04 विमान आना बंद
7:06 पक्षी की आवाज़
8:21 नाव
9:32 बारिश में आवाज़ें
11:24 तलाश
13:38 आप नाव लेते?

LANSA फ़्लाइट 508 में जान गँवाने वाले 91 लोगों की याद में, जिनमें पेरू की सबसे बड़ी पक्षी विशेषज्ञ मारिया कोप्के भी थीं।

स्रोत, फ़ोटो क्रेडिट और पूरी जानकारी: अंग्रेज़ी विवरण और पिन किया गया कमेंट देखें।
इस वीडियो का नैरेशन AI आवाज़ में है। कुछ दृश्य AI से बने पुनर्निर्माण हैं; उनमें सिर्फ़ जगहें, मौसम और जंगल दिखाए गए हैं, कोई असली व्यक्ति नहीं।
```

### 6.6 Facebook Page (link post)
```
Christmas Eve, 1971. Juliane Koepcke, 17, fell about 3 km into the Peruvian Amazon, still strapped to her seats, and survived. The fall made her famous. The 11 days after it are the real story: and on day 10 she found a boat with a motor, and would not take it. Why?

New episode of Decision Altitude (with Hindi audio): [YouTube link]
AI reconstructions show places only; narration is an AI voice.
#JulianeKoepcke #Amazon #SurvivalStory
```

### 6.7 Instagram feed post
```
Christmas Eve, 1971. She was 17. She fell about 3 km into the Amazon and survived. The hard part came next.
On day 10 she found a boat with a motor, and would not take it. Would you?
Full story: Decision Altitude on YouTube (link in bio). Hindi audio too.
AI reconstructions show places only; narration is an AI voice.
#JulianeKoepcke #LANSA508 #Amazon #SurvivalStory #TrueStory #Peru #Documentary
```

### 6.8 Threads / X / WhatsApp (short)
```
At 17, she fell 3 km into the Amazon and survived. The fall is not the story. The 11 days after it are, and the boat she refused on day 10. New Decision Altitude episode: [YouTube link]
```

---

## 7. Notes this guide relies on
- Title, test plan, thumbnails: `../script.md` "Title and thumbnail" (v3, 8 Dec).
- Chapters: `../edit/edl.json` `chapters` (rounded down to whole seconds). End screen 867.38–887.38 s.
- Credits: every media file in the v6 cut (`edl.json` shots and overlays, `ep04_props.json`, `Thumb04.tsx`) checked against
  `../sources.md`. Panguana photos M20–M23 and Wings of Hope M24–M25 are in the cut with permission pending.
- The crash-site marker on the maps is drawn as an "approx." zone from de.wikipedia's unsourced coordinate (creator
  decision 7 Dec); the film never states it as a fact.
- Mix v6 / hi6 (8 Dec): real CC0 flies, brook, stream, frogs and small planes (BigSoundBank). The score in v6 is the
  laptop render; it is what the creator approved for upload.
- Hindi hi8 (8 Dec): `sound/voice_guard.py hi6 hi8 6 6` + `master_parts.py --tag hi8`. Wherever the voice was under 6 dB
  above the background, the M&E dips (max 6 dB, held over the phrase). Worst 3-s stretch went from -2.5 dB to +3.5 dB
  voice-over-background (hi7, 10/12 dB, was too thin for the creator); storm hits between lines are untouched. English v6 has the same tight spots (2:42–2:48 is about
  0 dB) but is left as approved.

---

## 8. Shorts (five, English; why: `SHORTS_RESEARCH.md`)

Files: `E:\Arpan_yt_extra\da-studio\episodes\04-koepcke-lansa-508\visuals\renders\shorts\Ep04-Short-*.mp4`.
Titles, descriptions, pinned comments and FB/IG captions: `../shorts/shorts.md` (copy-paste blocks).

### 8.1 Schedule (one every second day, the strongest first)
The long video goes up on day 1 (Tue 8 Dec). Each Short goes up at **21:45 NPT / 11:00 ET**, the same slot as the long
video. Publish directly or schedule it in Studio (Visibility → Schedule). FB and IG Reels go out the same evening.

| Day | Date | Short | File |
| --- | --- | --- | --- |
| 2 | Wed 9 Dec | ① Fall: "She Fell 3 km Out of the Sky. Then She Woke Up." | `Ep04-Short-1-Fall.mp4` |
| 4 | Fri 11 Dec | ④ Boat: "Day 10 Alone in the Amazon. Would You Take the Boat?" (+ Poll) | `Ep04-Short-4-Boat.mp4` |
| 6 | Sun 13 Dec | ② Water: "Alone in the Amazon at 17: Stay at the Wreck or Walk?" | `Ep04-Short-2-Water.mp4` |
| 8 | Tue 15 Dec | ③ Bird: "Lost in the Amazon at 17: Follow the Water or the Bird?" | `Ep04-Short-3-Bird.mp4` |
| 10 | Thu 17 Dec | ⑤ Voices: "10 Days Alone in the Amazon. Then She Heard Voices." | `Ep04-Short-5-Voices.mp4` |

Why this order: ① carries the most-searched hook (the fall) while the long video is newest. ④ is our own angle (the
decision) and has the poll. ② ③ ⑤ follow the story order. If ① does clearly better than ④ by day 4, keep the order.
If ④ beats ① by day 6, open the next episode's Shorts with its decision Short.

### 8.2 Every Short, at upload (YouTube app or Studio)
1. Upload the MP4 (it is vertical and under 60 s, so YouTube makes it a Short). Paste the title and description.
2. **Thumbnail / cover → that Short's cover frame** (its time is under each Short in `../shorts/shorts.md`). The cover
   shows on the channel's Shorts tab and in search; in the feed people see the video itself, so the first 1–2 s still
   matter most. YouTube's help (support.google.com/youtube/answer/72431, checked 10 Dec 2026) documents only *uploading*
   an image for a Short, on a verified account: Studio → Content → Shorts → the Short → Edit → Edit thumbnail → Upload
   file (Studio app: Edit → Edit thumbnail → Upload). Upload the ready-made frame
   `visuals\renders\shorts\covers\Ep04-Short-N-*_cover.png` (1080×1920, 9:16, the exact frame from the video). If the
   upload screen offers frames from the Short instead, pick the same moment. No separately designed thumbnails.
3. **Related video → the long episode.** Check on a phone that the link shows under the title.
4. **Altered or synthetic content → Yes.** Not made for kids. Category: Entertainment (playbook §7).
5. ④ only: **Poll sticker** "Would you take the boat?" → "Take it" / "Leave it", on the last ~4 s.
6. After it is live, post the pinned comment and pin it. Don't put a link in it.
7. Reply to comments that evening and the next morning (same routine as §4).

### 8.3 Measure (48 h and day 7, one row per Short)
Write these down in the table and don't react before day 7: views, **viewed vs swiped away** (%), average % viewed,
subscribers gained, and **long-video views from Shorts** (long video → Analytics → Traffic source → Shorts feed /
Related video). A Short under ~50 % "viewed" means the next Short gets a new opening.

| Short | 48 h views | viewed % | avg % viewed | subs | long views from it | day 7 views |
| --- | --- | --- | --- | --- | --- | --- |
| ① Fall |  |  |  |  |  |  |
| ④ Boat |  |  |  |  |  |  |
| ② Water |  |  |  |  |  |  |
| ③ Bird |  |  |  |  |  |  |
| ⑤ Voices |  |  |  |  |  |  |
