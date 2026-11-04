# Gap search: episode 02 (Manaslu 2022, Hilaree Nelson)

Second sweep, run 5 Nov 2026. Its only job is to find things that are **not already** in `dossier.md`, `sources.md` or `research/youtube_landscape.md`. Every page cited here was opened (curl of the live page, text read directly, or the WordPress JSON API for Onlinekhabar). Quotes are word-for-word from those pages. New fact sources are added to `sources.md` as S61–S76. New media are added to the visuals table there.

Tools used: YouTube Data API (10 search.list calls with `videoLicense=creativeCommon`, plus videos.list licence checks), Wikimedia Commons API (search, categories, wikitext, EXIF), Flickr web search with licence filters, WebSearch/WebFetch, Onlinekhabar WP API.

Strength: **strong** = primary or named first-hand source, opened, and it changes the script; **medium** = good source but secondary, or useful only as colour; **weak** = lead only, or a licence or identity problem.

Beat key: B1 cold open · B2 setup · B3 DP1 + lens · B4 the turn · B5 DP2 + lens · B6 aftermath · B7 close.

---

## 1. Usable media (licence checked)

The licence rule: the channel is monetised, so **NC (non-commercial) licences are a risk**. Flickr's CC BY-NC and BY-NC-SA are CC licences, but a monetised YouTube video is commercial use. I list them, but I recommend not using them unless the creator gets written permission.

| # | Item | Licence and attribution (exact) | What it adds | Beat | Strength |
|---|---|---|---|---|---|
| 1.1 | **"Summit of Mt. Mansalu.jpg"**: the summit plateau and the final track to the summit crown, seen from about 7,500 m (Camp 4). No people. https://commons.wikimedia.org/wiki/File:Summit_of_Mt._Mansalu.jpg | CC BY-SA 4.0, "AngeliSherpa, CC BY-SA 4.0". Dated 25 Sep 2025 on the file page | Best free image of the true-summit approach found. It shows the bare slope and the summit crown, which is what the cold open and DP2 need. Caption "Manaslu summit, seen from Camp 4 (2025)", never "26 Sep 2022" | B1, B5, ridge diagram reference | strong |
| 1.2 | **"Camp 2.jpg"**: Manaslu Camp 2 with tents and climbers, sea of cloud. https://commons.wikimedia.org/wiki/File:Camp_2.jpg | CC BY-SA 4.0, "Yuwantikatensi, CC BY-SA 4.0". **EXIF DateTimeOriginal 2022:09:19 17:55:21** (Xiaomi phone) | A real photo of **the 2022 season**, three days before Nelson's first turnaround. It shows the crowd on the route. One person faces the camera: no name card, caption "Camp 2, Manaslu, 19 September 2022" | B2/B3 (the crowd, the season) | strong |
| 1.3 | "Marton Price Manaslu.jpg": a climber posing at Camp 3, blue sky. https://commons.wikimedia.org/wiki/File:Marton_Price_Manaslu.jpg | CC BY-SA 4.0, "Price Márton Peter, CC BY-SA 4.0". The file page says "Camp 3 on Manaslu at 6,700m", date 2022-09-26. **No EXIF**, so the date is the uploader's claim | If true, it is Camp 3 on the very morning of the avalanche. But it is a portrait of an unrelated living person, and the date is not proven. Use it only as background at most | B4 | weak |
| 1.4 | "Camp 3 of Mt. Manslu.jpg" (already in the visuals table) | CC BY-SA 4.0, AngeliSherpa. **Resolves the table's `[VERIFY]`**: EXIF/file date **25 Sep 2025**, at ~6,800 m | Caption as 2025, illustrative | B3 | strong (fix) |
| 1.5 | "Climber Summit Manaslu 8163m.jpg" (already in the table) | CC BY 3.0, Martin. File date **25 Sep 2021**, two days *before* the first true-summit ascent in 45 autumns (27 Sep 2021, S17) | So it almost certainly shows the **fore-summit**. That makes it useful: "where almost everyone stopped" | B2 re-hook | medium (fix) |
| 1.6 | "Herbert Hellmuth Summit on mt. Manaslu.jpg": "Gipfelgrat und Gipfel des Manaslu am 03. Oct. 2011" (the summit ridge and summit). https://commons.wikimedia.org/wiki/File:Herbert_Hellmuth_Summit_on_mt._Manaslu.jpg | CC BY-SA 4.0, "8848hehe, CC BY-SA 4.0" | A clean view of the corniced summit ridge for the fore-summit vs true-summit diagram. Which point is shown `[VERIFY]` | B2, B5 | medium |
| 1.7 | "The last toast 1972-02-01.png": the Korean 1972 Manaslu team at its farewell ceremony, two months before 15 died in the Camp 3 avalanche. https://commons.wikimedia.org/wiki/File:The_last_toast_1972-02-01.png | PD-South Korea-photo-1977 + KOGL Type 1; "Photo: Jeon Min-jo, National Museum of Korean Contemporary History (KOGL Type 1)" | An archive face for the "this mountain has done this before" context (see 6.2). The people are dead victims: respectful use only, no name cards over faces | B2 or B6 context | medium |
| 1.8 | "Conquest of Manaslu.JPG": Japanese 1956 postage stamp for the first ascent | PD-Japan-organization, but tagged **Not-PD-US-URAA** | Nice 1956 graphic, but it is not PD in the US (YouTube hosts in the US). Do not use, or recreate the idea as a map card | B2 | weak |
| 1.9 | YouTube **"Vídeo 360 de la cumbre del Manaslu - 2x14x8000"** (e8oQdj1oAGs), 2016, official 2x14x8000 project channel | YouTube `status.license = creativeCommon` (CC BY). Credit "2x14x8000 (Alberto Zerain / Juanito Oiarzabal project), CC BY" | 360° footage from a 2016 "summit". In 2016 almost nobody reached the true top (S53), so this is likely the fore-summit area. `[VERIFY]` by watching. Could be the real moving picture of "where they stopped" | B2 re-hook | medium |
| 1.10 | YouTube AlpenAcademy "MANASLU – Der Berg der Seele" (VMeH-V5U6e0) and "BETRUG AM MANASLU?" (yn6TxsZQPeQ) | Flagged CC BY on YouTube. An educational channel that likely mixes third-party footage | Distrust: check every shot's origin before any clip is used. Lead only | – | weak |
| 1.11 | Flickr: World Economic Forum Davos photos of "Hilaree O'Neill… speaking during the session, Finding Fortune in Failure… January 26, 2018" (about 20 frames, e.g. https://www.flickr.com/photos/worldeconomicforum/28130788669) | **CC BY-NC-SA 2.0**, "World Economic Forum / Ciaran McCrickard" | Good stills of her, but NC. The CC BY WEF *video* (already listed) gives the same face with a commercial-safe licence: take frames from that instead | B2 | weak (licence) |
| 1.12 | Flickr: "TNF / NatGeo Everest Team" by Joe Parks, 24 Oct 2012, https://www.flickr.com/photos/34450190@N08/8274021232 (Richards, Harrington, Hilaree O'Neill, Anker and others on a panel) | **CC BY-NC 2.0** | Same NC problem | – | weak |
| 1.13 | Flickr: Mark Horrell's 2011 Manaslu summit-day set (e.g. "At Camp 4 beneath the East Pinnacle and main summit", "Looking up the third plateau to the summit crown"), https://www.flickr.com/photos/markhorrell/ | **CC BY-NC-SA 2.0**, Mark Horrell | Excellent route photos (C3→C4, summit crown), but NC. He is a blogger already cited (S54), so he is the best person to ask for permission | B3–B5 | medium if permission |

Not found: no CC/PD photo of Nelson at Mountainfilm, Banff, Outdoor Retailer, the Explorers Club or the Nat Geo Adventurers event (Flickr searches returned only the NC items above). No CC YouTube talk by her from any official org channel other than WEF (CC searches for Mountainfilm, Explorers Club and "Lhotse ski" returned nothing relevant). No CC or PD photo of Jim Morrison. No CC footage of the 2022 summit ridge, and no 2022 drone footage under a free licence (Mingma G 2021 and Jill Wheatley 2021 clips are standard YouTube licence). No usable US government or university media featuring her. NASA's 8000-meter-peaks feature only points to ISS astronaut photos (ISS025-E-011510 shows Annapurna and Manaslu), which are PD like the ISS files already listed.

---

## 2. Her own voice (quotable, attributed)

| # | Quote (word-for-word) | Source | What it adds | Beat | Strength |
|---|---|---|---|---|---|
| 2.1 | On the Papsura descent (2017), in a 55-degree couloir: "If you lost an edge, there was no chance of self-arresting, and you'd just be gone… As soon as I thought about that fall, the death, my kids popped into my mind." | Emily Stifler Wolfe, "How Hilaree Nelson Navigates Risk and Parenting", *Outside*, 20 May 2019 (S69) | Her own words on fear, a steep couloir and motherhood. It is a calm, sourced way to answer the "mother of two" comment theme without arguing it | B5 or B2 | strong |
| 2.2 | "If you don't have the skill set to control your fear and your panic, then it's going to inevitably work against you in a seriously dangerous way… It's allowed me to push myself deeper into adventures and deeper into harder objectives." | S69 | **This is Lens 2 in her own words** ("harder objectives" is the same idea as the BMJ authors' "objectives of progressively increasing difficulty", L2). Strong bridge line into the lens | B5 (Lens 2) | strong |
| 2.3 | On the Everest–Lhotse linkup hallucination: "My kids just appeared in my mind so clearly. They were like, 'Wake up. You have to get down.'" | S69 | Colour for the setup; she had been in trouble high up before and got herself down | B2 | medium |
| 2.4 | Lhotse 2018: "We put our skis on right on the summit. I was really nervous, and I think Jim was pretty nervous too, because we had spent ourselves really hard." | Sadie Quarrier, Nat Geo interview, 12 Oct 2018 (S70) | **The same choice as DP2, four years earlier**: skis on at the very top. It shows the summit click-in was their signature, not a one-off. The same piece's photo caption says that on Lhotse's summit slope "the pair started a sluff slide". Do not over-read that; use only the quote | B5 (DP2) | strong |
| 2.5 | "I just feel like time is so fast for me these days and that I really need to make my efforts count." | S70 | Pressure of time, aged 45 then. A soft, fair way into "why go back up this time?" | B3 | medium |
| 2.6 | "On an expedition… you suffer and have to adapt along the path, but the goal is logical and linear, black and white, clear and consistent. Raising kids is like having a thousand false summits on your path: 'Oh, I got this. Oh no, I don't.'" | Quoted in Nick Heil, Nat Geo, 29 Oct 2026 (S71) ("Nelson once said during an interview"; the original interview is not named) | **"A thousand false summits"** in a story about a false summit. Use with care: it is second-hand (Nat Geo does not name the interview) `[VERIFY original]` | B7 close or B2 | medium |
| 2.7 | Before the summit day, Morrison on Instagram: they turned around when "the mountain said no" | ABC News / GMA, 28 Sep 2022 (S66), quoting Morrison's Instagram | A second voice for the 22 Sep turnaround, in the couple's own framing | B3 (DP1) | medium |
| 2.8 | Her 23 Sep post, extra lines not in the dossier: they found joy skiing that day, "including racing with Palden Namgye, Sherpa Yulha Nurbu and Pemba Sharwa and 'generally just finally being present and actually seeing what I have been seeing for weeks but not absorbing.'" | S66 (ABC paraphrase + quote) | Her own naming of her Sherpa team (see 7.3) and a human, warm last line | B3 | strong |
| 2.9 | Last month (Aug 2022) on social media: "[Climbing] has significantly shaped who I am… From terror to triumph, tears to laughter, solitude to partnership, it's been a path of joy, one that I hope to share with others." | S66 | A possible close line in her voice | B7 | medium |

Leads not opened (audio only, no transcript found): Rich Roll #364 (2018, re-released Oct 2022), Stokecast EP28 and #111, Long Underwear Podcast S4E1, Finding Mastery. *The Firn Line* episode with her: not found. A German interview with both, "Es ist wie eine Sucht" (planetoutdoor.de, late 2019), covers risk and death; it was not opened. Only quote a podcast after the creator transcribes it.

---

## 3. Morrison's fuller accounts (living person; facts only)

| # | Find | Source | Adds | Strength |
|---|---|---|---|---|
| 3.1 | Nat Geo long profile (Nick Heil, 29 Oct 2026, S71): "Nelson was caught in an avalanche near the summit and swept 6,000 feet to her death. A couple of days later Morrison, with the help of a high-altitude helicopter and two other climbers, was able to locate and retrieve her body." It also says the couple "operated with equivalent risk tolerance", that Conrad Anker said "Jim has a huge amount of survivor's guilt", and Morrison: "We've worked our entire lives for it and lived very intentionally to put ourselves in the place to be able to do this." | S71 | Aftermath and close: his view of risk in his own words ("But we're all going to die, so the question is: How do you want to live your life?"). **No new specifics on 26 Sep** (no conditions, no times, no discussion before the ski) | medium |
| 3.2 | Same article: the Everest project had "an avalanche around 26,000 feet that left their lead rope fixer and guide with a broken leg and required a daring 24-hour rescue", and a photo caption names "Pur Bahadur 'Yukta' Gurung… tragically killed in an avalanche on Broad Peak in July 2026" | S71 | Nat Geo now ties the Broad Peak victim to Morrison's team in one source (the dossier needed S42 + S47 for this) | medium |
| 3.3 | Arnette, 28 Oct 2025: Morrison's 2025 team included "Pemba Sharwa Sherpa" and "Pur Bahadur 'Yukta' Gurung" | S75 | Nelson's Manaslu teammate "Pemba Sharwa" (2.8) seems to have gone on to Everest with Morrison. A continuity thread for the aftermath `[VERIFY]` same man | medium |
| 3.4 | Oprah (gYDQp7xi46Y, 56 min, 20 Oct 2026) and Rich Roll (XWFNnA8O4WE, 2 h 7 min, 2 Nov 2026) | YouTube, standard licence, no transcript published | These are the most likely places for new 26 Sep specifics. Not opened as text. The creator should watch and log timestamps before any line is used | lead |

**Contradictions with the dossier:** fall distance is "6,000 feet" (Nat Geo S71) vs Morrison's own "over 5000'" (S2). "Two other climbers" at the recovery (S71) vs Simrik's Mingma Tenzi Sherpa "and Sherpa team" (S36) and BBC/others' "three Sherpa guides". Keep Morrison's and Simrik's versions; note the spread.

Not found: no detailed later interview in text (Outside, NYT, 5280) that adds the time they left the summit, what the two of them said before skiing, the snow on the summit slope or the exact line.

---

## 4. Nepali-language press (Sep–Oct 2022)

| # | Original (Nepali) | Translation | Source | Adds | Beat | Strength |
|---|---|---|---|---|---|---|
| 4.1 | ‘घाइतेहरुलाई उद्धारको खाँचो छ । अनुप बेहोस छन् । तीनवटा हेलिकप्टर मनास्लु हिमालको आधार शिविर आसपासमा छन् । मौसम सफा हुनेबित्तिकै घाइतेहरुलाई उद्धार गर्ने तयारी भइरहेको छ’ | "The injured need rescue. Anup is unconscious. Three helicopters are around Manaslu base camp. We are preparing to rescue the injured as soon as the weather clears." (Rishiram Bhandari, MD of Satori Adventure, Anup Rai's employer) | Suraj Kunwar, *Kantipur*, 26 Sep 2022, 16:32 (S61) | **Anup Rai was alive, unconscious, on the afternoon of 26 Sep while helicopters waited for weather.** This is first-hand support from his own company for the "died while waiting for rescue" reports (S24, S25). It is still not an official finding | B4, B6 | strong |
| 4.2 | ‘हिलारी मनाङतर्फ पर्ने भीमथाङतर्फ हराइरहेकी छन्’ | "Hilaree is missing toward Bhimthang, which is on the Manang side." (Jiban Ghimire, Shangri-La Nepal Treks) | S61 | **The origin of the "Bhimthang side" claim**: the operator, on day one. The CDO also said a foreigner was missing "in Bhimthang of Manang" (S63). Morrison and the recovery crews say "south side". Keep Morrison's version; Bhimthang stays an early operator claim | B6 (fog of first reports) | strong |
| 4.3 | ‘चौथो बेसक्याम्पमा खसेको पहिरो तेस्रो बेसक्याम्पसम्म आइपुगेको रहेछ’ | "The slide that fell at the fourth camp came all the way down to the third camp." (Gorkha Chief District Officer Shankar Hari Acharya) | Onlinekhabar, 26 Sep 2022, 17:49 (S63) | The government's first description of the slide's extent. Same article: a Kailash Air helicopter "could not land at base camp because of bad weather" | B4 | medium |
| 4.4 | ‘बिहान ८ बजेतिर गएको हिमपहिरोमा परी केही आरोहण दलका सहयोगी र भरिया फसेको खबर आएको’ | "News came that some climbing-team helpers and porters were trapped in the avalanche that fell at about 8 in the morning." (Gorkha police chief SP Kedar Khanal) | Onlinekhabar, 26 Sep 2022, 17:22 (S62) | **A new time conflict: "about 8 am" (police) vs ~11:30 (S23, S12) vs "afternoon" (SST: Kantipur's ‘दिउँसो गएको हिमपहिरो’, "the avalanche that came in the afternoon"; S61, S11).** Madison's dispatch posted at 08:02 UTC (13:47 NPT) says "This morning we received… news of an avalanche above Camp 3" (S76). Keep "late morning", and add police "8 am" to the disputed list | B4 | strong (dispute) |
| 4.5 | ‘उक्त हिमालको ६ हजार ८ सय मिटर उचाईको तेस्रो शिविरदेखि ७ हजार ४ सय ५० मिटर उचाइमा रहेको चौथो शिविरमा बन्दोबस्तीका सामग्री ओसार्ने क्रममा रहेका शेर्पा तथा आरोहीहरु हिमपहिरोमा परेका हुन्’ | "The Sherpas and climbers caught in the avalanche were carrying supplies from Camp 3 at 6,800 m to Camp 4 at 7,450 m." | S61 | Confirms the load-ferrying, in Nepali press, with camp heights. Heli Everest, Kailash and Simrik B3e helicopters were staged at Sama | B4 | medium |
| 4.6 | ‘सन् १९७२ डिसेम्बर १३ जन्मेकी उनका दुई छोरा छन्’ | "Born on 13 December 1972, she has two sons." | Onlinekhabar, 28 Sep 2022 (S65) | Birth date (not in the dossier). The same article wrongly says she skied Lhotse's summit in 2012: do not use it for career facts | B2 | medium |
| 4.7 | ‘ताप्लेजुङका ३५ वर्षीय दावाछिरिङ शेर्पाको मृत्यु भएको हो’ | "Dawa Chhiring Sherpa, 35, of Taplejung, died." (2 Oct avalanche, "around 4:30" on Sunday) | Onlinekhabar, 3 Oct 2022 (S64) | A third age for him (HDB 33, S38 32, police 35). It also says the 26 Sep slide killed "two" (counting Nelson, which is wrong) | B6 | medium (dispute) |

**Anup Rai's background** (found in HDB data, not in the press): born 1988, residence **Yaphu-8, Makalu-Barun** (Sankhuwasabha). He **summited Everest on 13 May 2022, his 4th Everest ascent, four and a half months before he died**, as a hired high-altitude worker on an Indian expedition (EVER22126). HDB necrology: "(1988-2022) Died 26 Sept 2022 on Manaslu due to avalanche" (S67; data via the climbing-history.org mirror of the HDB, imported Mar 2026; `[VERIFY]` against HDB's own form). Strong for B6: it makes him a person with a career, not a casualty line.

Not found: no Nepali article with Anup Rai's family speaking in 2022 (Kantipur's search is JavaScript-only; Setopati, Nagarik, Annapurna Post and Himal Khabar were not reachable via search tools). Nothing new from Yukta Gurung, the rope fixers or the pilots in Nepali. No 2026 Nepali piece revisiting 2022. **Next step for the creator (Kathmandu edge):** ask Satori Adventure (Rishiram Bhandari) about Anup Rai's family, and Kantipur's Suraj Kunwar for follow-ups.

---

## 5. Other eyewitnesses on 26 Sep 2022

| # | Who | What | Source | Strength |
|---|---|---|---|---|
| 5.1 | Nirmal Purja (Elite Exped), Instagram as quoted by ABC: "Climbers who were in a position to help, helped… They dug out the climbers who were buried and field first aid was given." He said Capt. Paudel rescued two Sherpas "in very tough conditions" | S66 | medium (the rescue told from the mountain) |
| 5.2 | Lukas Furtenbach to ABC: lead guide Dave Watson was "working heroically" alongside Sherpa climbers and climber Patrick Hauser | S66 | medium (adds a name: Patrick Hauser) |
| 5.3 | Madison Mountaineering, Terray Sylvester's audio dispatch (26 Sep): "This morning we received the incredibly sad news of an avalanche above Camp 3"; the whole team was low on the mountain. 28 Sep: they abandoned, "the route conditions on Manaslu are unsafe for us to proceed" | S76 | medium (an operator that never sent clients up) |
| 5.4 | Mingma Dorchi Sherpa (Pioneer Adventure), at base camp to Onlinekhabar English: "Weather around base camp is very bad, too cloudy to send helicopters to the higher camp." | https://english.onlinekhabar.com/avalanche-hits-manaslu-2022.html (26 Sep 2022) | weak (adds little to S19–S25) |
| 5.5 | A video by Tendi Sherpa, "verified by ABC News", shows "a large serac… falling near Manaslu's base camp" over the 24–25 Sep weekend | S66 | medium (warning signs days before) |

Not found: blog accounts by climbers at C3/C4 on the day (a "Priti Bhusal" account and a "31 caught" figure surfaced only on low-quality aggregator sites; not used). No new statement from Seven Summit Treks, Imagine Nepal or 8K beyond the dossier. Forecaster: only Chris Tomer (S9).

---

## 6. Twists and ironies not yet in the dossier

| # | Twist | Source | Beat | Strength |
|---|---|---|---|---|
| 6.1 | **The mountain's name.** Nepal Tourism Board: "Manaslu is derived from the Sanskrit word Manasa and translates as 'Mountain of the Spirit'." | S73 (official) | B1/B2 (one line) | strong |
| 6.2 | **Avalanches are the mountain's history.** 1972: the Korean Camp 3 at 6,500 m was destroyed. 15 died: "4 Koreans, the Japanese photographer, 9 high-altitude Sherpas, and one Sherpa cook". Two Sherpas had warned "there was too much snow". 2012: a serac at about 7,500 m hit Camp 3 at 4:30 am and 11 died. **"Manaslu's climbing history shows avalanches accounting for nearly half of all deaths on the mountain."** | Kris Annapurna, ExplorersWeb, 28 Sep 2026 (S72) | B2 context or B4 | strong |
| 6.3 | **A ski team was in the 2012 avalanche.** "A French-American ski team had pitched Camp 3 at 6,800m. Greg Costa and Glen Plake shared one tent, while Remy Lecluse occupied another… Costa and Lecluse vanished with their tents." Big-mountain skiing on Manaslu had already cost two skiers ten years before | S72 | B2 / B5 (do not imply a pattern of blame) | strong |
| 6.4 | **1972: the Sherpas warned first.** "Two Sherpas warned Kim Yae-Sup… that there was too much snow. They worried about the slopes above." This mirrors Yukta Gurung's 2022 "It had snowed unceasingly for 15 days" (S14) | S72 | B4 / second perspective | strong |
| 6.5 | **The villagers said no first.** In 1954, "Inhabitants of Samu village… denied them access to the mountain believing they would bring them misfortune. The mountain they said was sacred to them." After a May 1953 serac avalanche "destroyed the original stone monastery and killed 18 people", local tradition held that "early foreign climbing expeditions angered the mountain deity" | S73 (NTB); S74 (NTNC/NTB/UNDP Pungyen Gumba leaflet, Aug 2026) | B2 (a respectful Nepali perspective on the mountain; a possible creator on-location beat at Samagaon / Pungyen) | strong |
| 6.6 | **First ascent date resolved:** "On 9th May 1956, Imanishi and Gyaltsen reached the summit of Manaslu." Clears the dossier's `[VERIFY date]` | S73 | B2 | strong |
| 6.7 | **Skis on the summit was their signature** (Lhotse 2018, see 2.4) | S70 | B5 | strong |
| 6.8 | **Same permit, never got high:** HDB data give the Alpine Ascents trio (Jones, Bogardus, Loveless) a personal high point of **6,400 m (Camp 2)**, so they never reached the C3–C4 slope | S68 `[VERIFY]` against the HDB form | B3 (counterpoint, careful) | medium |
| 6.9 | **Her Sherpa teammate Palden Namgye/Namgyal Sherpa was born in 1972, the same year as Nelson**; Ila Nuru Sherpa was born in 1998 (24) | S68 | B4/B6 (humanises the team) | medium |
| 6.10 | Anup Rai had stood on top of Everest that May (see section 4) | S67 | B6 | strong |
| 6.11 | Nat Geo's Telluride detail: Nelson's memorial is at Lone Tree Cemetery, where "someone had recently placed fresh flowers" | S71 | B7 (colour only) | weak |

Not found: any specific detail on her skis or binding choice for Manaslu; any earlier near-miss on Manaslu itself; any 2022 true-summit drone footage under a free licence; a new HDB statement about who enforced the true-summit rule in 2022 (beyond S39 and S26).

---

## 7. Dossier `[VERIFY]` items

| Item | Result | Source |
|---|---|---|
| Date they left C3 on the second push | **Still unfound.** No opened source gives it | – |
| The fall line / "Bhimthang side" | Traced: "Bhimthang (Manang side)" is the operator's first claim on 26 Sep (Ghimire to Kantipur) and the CDO's report of a foreigner missing "in Bhimthang of Manang". Morrison, Simrik and WildSnow/HT say south face. No source gives the exact line. Keep a general south-side arrow | S61, S63 |
| Sherpa team names | **Largely resolved.** Nelson's own 23 Sep post, as quoted by ABC, names "Palden Namgye, Sherpa Yulha Nurbu and Pemba Sharwa". That matches HDB's Palden Namgye/Namgyal, Ila Nuru (= "Yulha Nurbu", spelling) and Pema Sherpa (probably = "Pemba Sharwa"; "Sharwa" is often given as the Sherpa people's own name for themselves, but no opened source says so here). So the creator's NotebookLM "Pemba Sharwa" was right after all. Still check spelling against her Instagram before any name goes on screen | S66, S2, S68 |
| Yukta identity (Kathmandu Post "icefall doctor" = HDB fixing leader) | **Still unresolved** in words. Nat Geo (S71) and Arnette (S75) now firmly place Pur Bahadur "Yukta" Gurung on Morrison's Everest team, but no source says he was the "icefall doctor" quoted on 26 Sep 2022 | S71, S75 |
| 1956 first-ascent date | Resolved: 9 May 1956 | S73 |
| Camp 3 Commons photo date | Resolved: 25 Sep 2025 | Commons EXIF |
| Cremation date | Not resolved (no new source) | – |

---

## Ranked: the eight most valuable finds
1. Kantipur 26 Sep 2022: Anup Rai "unconscious", alive, waiting for weather (4.1), plus the origin of "Bhimthang" (4.2).
2. ExplorersWeb 2026 on 1972 and 2012: avalanches are "nearly half of all deaths", a ski team lost two in 2012, and Sherpas warned of "too much snow" in 1972 (6.2–6.4).
3. Nelson in *Outside* 2019: "deeper into harder objectives", the Lens 2 line in her own voice (2.2), plus the Papsura fear quote (2.1).
4. Her own post naming her Sherpa team ("Palden Namgye… Yulha Nurbu… Pemba Sharwa"), which reconciles HDB and NotebookLM (2.8, 7).
5. Commons "Camp 2.jpg": a real photo from 19 Sep 2022, EXIF-confirmed (1.2), and "Summit of Mt. Mansalu.jpg" for the summit approach (1.1).
6. Nat Geo 2018: "We put our skis on right on the summit" on Lhotse (2.4).
7. HDB data: Anup Rai's 4th Everest summit on 13 May 2022, from Yaphu, Makalu-Barun (section 4).
8. NTB/NTNC: "Mountain of the Spirit", the 1953 monastery avalanche, and Samagaon villagers refusing climbers in 1954 (6.1, 6.5).
