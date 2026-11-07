# People media for episode 02: real photos of the real people

Hunt run 7 Nov 2026, after the creator decided (7 Nov) to use a small, controlled set of real photos of the people in this story, even when they are not free-licensed. Companion to `real_media.md` (places, footage, free licences) and `permission_requests.md` (who to ask).

## Policy (as decided 7 Nov 2026)
- **Tier A (use freely):** PD, CC0, CC BY, CC BY-SA, government, the owner's own YouTube CC BY, written owner permission.
- **Tier B (controlled fair-use set, max 8 images in the episode):** photos the people or their teams posted publicly themselves (Instagram/Facebook posts, operators' posts, Sherpa guides' own posts), and news photos from Nepali/regional outlets. Each is used briefly, with narration over it, in **black and white**, and credited in the pinned comment ("Photo: [owner], via [outlet]"). No name card unless the caption below says who it is.
- **Never:** Getty, AP, Reuters, AFP or other wire photos; watermarked images; frames from *Everest: The Other Side*, The North Face or National Geographic videos; TV news footage; injury, bodies or the recovery; her children.

How each item was checked: the outlet page was opened and the caption and credit were read from the page HTML on 7 Nov 2026. The owner is the person or team named in that credit, not the outlet. The person was confirmed by the caption plus the context. Files were saved at the largest size the page served. Where only a screenshot exists (B02), the screenshot is kept beside the crop as proof of where it came from.

Storage: `/data/gpfs/projects/punim0406/da_media/ep02/people/` (19 files; prefixes `A..`, `B..`, `ALT_..`, `IDCHECK_..`). Nothing is in the repo. punim0406 file count after this run: about 962,900 of 1,000,000 (below the 985k limit).

Script lines are `script.md` line numbers (7 Nov version).

---

## Tier A (free licence)

| ID | Person | What it shows | Date | Owner | Source URL | Exact credit line | Local path (people/) | Suggested beat | Risk note |
|---|---|---|---|---|---|---|---|---|---|
| A01 | Hilaree Nelson | Head-and-shoulders still at the WEF talk "Failure Frees Us from Perfection" (frame from the official WEF video) | 1 Mar 2018 (upload) | World Economic Forum | https://commons.wikimedia.org/wiki/File:Hilaree_Nelson_(cropped).jpg (from https://www.youtube.com/watch?v=wQcZ32bZzvw) | "World Economic Forum, CC BY 3.0" | `A01_Hilaree_Nelson_cropped_WEF2018_CCBY.jpg` (759×966) | Setup, l.84 (her name card); a better choice is a moving frame from the same CC BY video (already in `wef_clips/`) | None. Portrait only, not "as she lived". The slide behind her shows other people's expedition photos, so crop tight |
| A02 | Kristin Harila | Smiling close-up in a down suit, snow and rock behind, on Broad Peak during her 2023 record run | 15 Jul 2023 | Iamthanes (Commons user; also uploaded the Seven Summit Treks tents photo P17 and a Purja photo) | https://commons.wikimedia.org/wiki/File:Kristin_in_2023.jpg | "Iamthanes, CC BY-SA 4.0" | `A02_Kristin_Harila_BroadPeak_2023_CCBYSA.jpg` (2657×2899) | DP1, l.125 ("Kristin Harila's team pushed through…"), 3–4 s with the name card | Caption must say "Kristin Harila, 2023", **not Manaslu 2022**. "Own work", no VRT ticket. Low risk |
| A03 | Nirmal "Nims" Purja | Purja at Everest base camp | 11 Apr 2021 | Iamthanes | https://commons.wikimedia.org/wiki/File:NIRMAL_PURJA_%22NIMS%22.jpg | "Iamthanes, CC BY-SA 4.0" | `A03_Nirmal_Purja_EverestBC_2021_CCBYSA.jpg` (6146×7682) | Optional: l.315 ("…with Nirmal Purja and eight others"); or the search, if a Purja line is added (Morrison credits him with organising the team) | Low. He is not a tracked character, so use it only if the script names him on screen |
| A04 | Nirmal Purja | Purja on his return to Kathmandu after the 14-peak project | 30 Oct 2019 | Gwrthanesh (Thaneswar, phone photo) | https://commons.wikimedia.org/wiki/File:Nirmal_Purja.jpg | "Gwrthanesh, CC BY-SA 4.0" | `A04_Nirmal_Purja_Kathmandu_2019_CCBYSA.jpg` (2717×3031) | Spare for A03 | Low |
| (P01) | Jim Morrison | Holding the Colossus Award, Gdynia (already in `real_media.md`) | 21 Mar 2026 | Marcin Sochacki (Wanted) | see real_media.md P01 | "Marcin Sochacki (Wanted), CC BY-SA 4.0" | `../photos/Jim_Morrison_(mountaineer),_Colossus_Award,_Gdynia,_Poland.jpg` | l.314 / aftermath | Already cleared |
| (V20, WEF) | Hilaree Nelson | Moving footage of her speaking (Davos 2018, two WEF videos) | 2018 | World Economic Forum | see real_media.md V20 and the WEF clips already in the script | "World Economic Forum, CC BY" | `../wef_clips/`, `../video/` | Already used | The only free moving image of her. No other CC clips of any of these people exist (YouTube API search, `videoLicense=creativeCommon`, 13 queries: names, "Manaslu 2022 sherpa", "Simrik Air rescue", etc.) |

Nothing free exists for Morrison on a mountain, the 2022 Sherpa team, Anup Rai, Yukta Gurung, Dawa Chhiring Sherpa, Mingma Tenzi Sherpa or Capt. Paudel: Commons categories, Commons search and the YouTube CC filter were all checked.

---

## Tier B (controlled set, max 8): recommended eight

All B&W, 3–5 s each, narration over the image, no zoom onto the face, credit in the pinned comment.

| ID | Person | What it shows | Date / context | Owner (original) | Source URL (where found) | Exact credit line | Local path (people/) | Suggested beat | Risk note |
|---|---|---|---|---|---|---|---|---|---|
| **B01** | Hilaree Nelson | Hilaree on the walk in, backpack on, by a carved **mani wall** in a green monsoon valley under cloud. As she lived, in Nepal, that season | Posted by her on Facebook before 27 Sep 2022; the trek in to Manaslu, early Sept 2022 (the place is not captioned: say "Nepal, 2022") | Hilaree Nelson (her own Facebook page) | https://kathmandupost.com/national/2022/09/27/hilaree-nelson-the-famed-ski-mountaineer-missing-after-falling-into-a-crevasse-on-manaslu (caption: "Post courtesy: Hilaree Nelson's Facebook page"). File: https://assets-cdn.kathmandupost.com/uploads/source/news/2022/third-party/1-1664243425.jpg | "Photo: Hilaree Nelson / Facebook, via The Kathmandu Post" | `B01_hilaree_trek_mani_wall_2022_FB_via_KP.jpg` (1500×1000) | **l.98–99** ("So in 2022 she was trying again… Manaslu came first") or l.133 (DP1, her post) | **Best Tier B image.** Her own post, Nepali outlet, no watermark. Low–medium. Estate = Jim Morrison: ask him (Template C) and this becomes Tier A |
| **B02** | Jim Morrison + Hilaree Nelson | Selfie of the two, smiling, in front of a monastery wall with yellow door hangings | First slide of Morrison's Instagram post of 28 Sep 2022 (the post that tells what happened); photo taken in Nepal, likely on the 2022 trip | Jim Morrison (@jimwmorrison) | Screenshot of the post published by *Backcountry Magazine*: https://backcountrymagazine.com/wp-content/uploads/2022/09/Screen-Shot-2022-09-28-at-8.21.39-AM.png (article https://backcountrymagazine.com/?p=170951). Original post: Instagram @jimwmorrison, 28 Sep 2022 (URL not opened: Instagram needs a login) | "Photo: Jim Morrison / Instagram" | `B02_jim_hilaree_selfie_cropped.jpg` (628×810, carousel dots cropped out); proof: `B02_SCREENSHOT_…png` | **l.86** ("she and her partner, Jim Morrison") or the search, l.298–299 (over his words) | The image is low resolution (from a screenshot): use small, B&W, or as half the frame. Medium: from his grief post, so keep it to a warm "together" moment, never next to the fall. Best fixed by asking Morrison for the original |
| **B03** | Anup Rai | Anup Rai with the Italian climbers Luca Montanari and Andrea Lanfri on a snow summit, clear sky, peaks behind | Spring 2022 (the season he summited Everest with them; S67) | Luca Montanari and Andrea Lanfri (credited "Foto Montanari-Lanfri"; the file name is a Facebook upload) | https://www.montagna.tv/207609/valanga-al-manaslu-diversi-alpinisti-coinvolti/ (caption: "Anup Rai con Luca Montanari e Andrea Lanfri sull'Everest. Foto Montanari-Lanfri"). File: https://www.montagna.tv/wp-content/uploads/2022/09/307127961_10225713931908732_2750309601369629241_n.jpg | "Photo: Luca Montanari & Andrea Lanfri, via Montagna.tv" | `B03_anup_rai_with_montanari_lanfri_spring2022.jpg` (1080×608) | **l.256** ("One of the people under the snow is Anup Rai"); memorial l.348 | **[VERIFY] which man is Anup.** The caption names three men. The centre man is very likely him (the other two are the Italians), but confirm with Montanari/Lanfri before any name card. **[VERIFY] place:** the caption says "on Everest", but the summit looks like a lower acclimatisation peak, so the on-screen caption says only "Anup Rai, spring 2022". The Italians' faces are visible: crop to the centre figure or keep the group (both are fine). Medium |
| **B04** | Dawa Chhiring Sherpa | Smiling portrait, patterned shirt and backpack, in a car park (Kathmandu airport area). As he lived | Before 2 Oct 2022 | Dawa Chhiring Sherpa (credited "Photo: Dawa Chhiring Sherpa": his own photo/profile) | https://explorersweb.com/manaslu-avalanche-update-plus-hilaree-nelson-cremated-today/ (caption: "Dawa Chhiring Sherpa, missing and presumed dead after an avalanche on Manaslu. Photo: Dawa Chhiring Sherpa"). File: https://s3.amazonaws.com/www.explorersweb.com/wp-content/uploads/2022/10/02211830/IMG_8694.jpg | "Photo: Dawa Chhiring Sherpa (family), via ExplorersWeb" | `B04_dawa_chhiring_sherpa_own_photo_via_explorersweb.jpg` (828×1258) | **l.310** ("another avalanche killed Dawa Chhiring Sherpa") and/or memorial l.348 | Low–medium. Identity is confirmed by the caption. His family owns it now: ask through Seven Summit Treks / Arnold Coster |
| **B05** | Pur Bahadur "Yukta" Gurung | Yukta on a summit ridge clipped to a fixed rope, holding an **Elite Exped** flag (already B&W in the source). As he worked | Undated (before 2026); peak not stated | Elite Exped (operator post; the flag is their branding) | https://ekantipur.com/news/2026/08/01/en/gurung-who-has-climbed-mount-everest-10-times-sets-foot-on-broad-peak.html (file "yukta-gurung-pic-2"; Kantipur also serves a **watermarked** copy: we saved the clean `-1000x0` version). File: https://assets-cdn.ekantipur.com/uploads/source/news/kantipur/2026/third-party/yukta-gurung-pic-2-0182026105631-1000x0.jpg | "Photo: Elite Exped, via Kantipur" | `B05_yukta_gurung_summit_elite_exped_via_ekantipur.jpg` (1000×994) | **l.314–316** (the later guide, the 2024 avalanche, Broad Peak) | **Do not place it at l.113** (the fixers' leader): the script deliberately does not equate the two (see the l.314 note). Elite Exped's logo is large in frame: it is the owner's own branding, not a watermark, but it reads as product placement, so frame the face and rope. Identity: the article and file are about him; the face matches B06 and the KP group photo. Medium. Elite Exped is in Kathmandu: ask |
| **B06** | Yukta Gurung | Warm, laughing close-up in a red hood and cap, golden light | Undated | Probably Yukta Gurung's own Facebook (the file name is a Facebook upload); **owner not stated** | https://everestchronicle.com/the-last-ascent-of-yukta-gurung (lead image, no caption). File: https://everestchronicle.com/image/453778666-3772649713003584-7107037931277643970-n.jpg | "Photo: courtesy of the Gurung family, via Everest Chronicle" (only after confirming) | `B06_yukta_gurung_portrait_via_everestchronicle.jpg` (1125×1125) | l.316 (Broad Peak, "He was thirty-seven"); alternative to B05 | Identity confirmed: the same image is the centre of the Kathmandu Post's captioned five-climber composite ("From left: … Pur Bahadur Gurung (Yukta) …", 2 Aug 2026; `IDCHECK_…jpg`). **Owner unclear → use B05 first; use B06 only if the family or Elite Exped confirm.** Medium–high |
| **B07** | Capt. Surendra Paudel | Official crew portrait in a Simrik uniform (round crop, white background) | Current (2025–26 site) | Simrik Air | https://simrikair.com/teams/captains/captain-surendra-paudel. File: https://simrikair.com/storage/photos/1/04_Capt.%20Surendra%20Paudel%20-%20Operation%20Director.png | "Photo: Simrik Air" | `B07_capt_surendra_paudel_simrik_official.png` (500×500) | l.302 (name card "Capt. Surendra Paudel, Simrik Air") | Low (the company's own publicity photo of its pilot). Weak picture: a passport-style portrait. Better: ask Simrik for a photo of him in the cockpit (see below). Optional slot |
| **B08** | (reserve slot) | Keep free for: Mingma Tenzi Sherpa (see ALT-5), a Morrison original if he replies, or ALT-1 | | | | | | | |

Tier B count if all used: **7 (+1 reserve) = 8 max.** Minimum strong set: B01, B02, B03, B04, B05 (5 images).

### Alternates (not in the eight; swap only one-for-one)

| ID | Person | What it shows | Owner | Source URL | Local path | Note |
|---|---|---|---|---|---|---|
| ALT-1 | Hilaree Nelson | High on a snow ridge in a red down suit with an oxygen mask, skis on her pack, waving; sea of cloud | Jim Morrison (SnowBrains: "captured and shared by her partner Jim") | https://snowbrains.com/hilaree-nelson-confirmed-dead-as-partner-james-morrison-shares-detailed-account-of-what-really-happened-that-day (28 Sep 2022); file https://i0.wp.com/snowbrains.com/wp-content/uploads/2022/09/nels.png | `ALT_hilaree_high_on_mountain_shared_by_jim_via_snowbrains.png` (702×732) | **[VERIFY] mountain and date** (possibly Manaslu, 26 Sep 2022, or Lhotse 2018). If it is summit day 2022, it is the most powerful and most sensitive image here: the creator decides, and it never sits next to the fall |
| ALT-2 | Anup Rai | Laughing indoor portrait, dark background, Raeko down jacket | Daniel Hug (a photographer; not Anup's own post) | https://explorersweb.com/manaslu-avalanche-update-plus-hilaree-nelson-cremated-today/ ("Anup Rai. Photo: Daniel Hug"); file …/2022/10/02212455/IMG_8723.jpg | `ALT_anup_rai_portrait_daniel_hug_via_explorersweb.jpg` (828×806) | A beautiful portrait, but it is a professional photographer's work (higher risk), and **[VERIFY] identity**: the man looks older than 34. Ask Daniel Hug |
| ALT-3 | Dawa Chhiring Sherpa (in group) | Seven Summit Treks / Arnold Coster Manaslu team in Kathmandu with khatas, holding a banner | Dawa Chhiring Sherpa (ExplorersWeb credit) | same ExplorersWeb page; file …/02212017/IMG_8721.jpg | `ALT_sst_arnold_coster_team_kathmandu_2022_dawa_chhiring_photo.jpg` | Shows clients' faces and the operator banner; we do not know which man is Dawa. Context only |
| ALT-4 | Hilaree Nelson | Selfie at the Bear Creek Preserve trailhead, Telluride | Hilaree Nelson (Onlinekhabar: "Photo: Instagram/hilareenelson") | https://english.onlinekhabar.com/?p=506745; file https://english.onlinekhabar.com/wp-content/uploads/2022/09/hilaree-nelson.jpg | `ALT_hilaree_selfie_bear_creek_telluride_IG.jpg` (1440×1079) | Her home ground ("she lived in Telluride", l.84). Low risk, less striking than B01 |
| ALT-5 | Mingma Tenzi Sherpa | Guide-profile photo | Alpine Ascents | https://www.alpineascents.com/guides/mingma-tenzi-sherpa/ (image https://www.alpineascents.com/wp-content/uploads/2025/05/Landscape-photo.jpg) | **not downloaded** (the site blocked the scripted download; open it in a browser) | Profile: from **Yaphu, Sankhuwasabha** (Anup Rai's village too, per S67), led the rope fixing on the K2 winter ascent; Morrison tagged him (@mt.sherpa) as the man who found her. Low risk if used as a name card at l.302 |
| ALT-6 | (context, no person) | A Heli Everest helicopter against Manaslu's face in cloud, Sept 2022 | Tashi Sherpa (Heli Everest) | montagna.tv 207609 (caption "Elicotteri della Heli Everest in azione sul Manaslu. Foto Tashi Sherpa") | `ALT_ctx_heli_everest_helicopter_manaslu_sep2022_tashi_sherpa.jpg` (1440×1440) | A real 2022 rescue-flight image (not the recovery): could replace AI_HELI_CLOUD at l.302 or the evacuation lines. Counts toward the 8 if used |
| ALT-7 | (context) | Manaslu base camp in cloud and fresh snow, morning of 26 Sep 2022 | Purnima Shrestha (Nepali photojournalist and climber; her own post) | montagna.tv 207609 ("Foto dal campo base del Manaslu. Foto Purnima Shresth"); file …/2022/09/FdkNOp5VsAIXTLh.jpeg | `ALT_ctx_manaslu_bc_26sep2022_purnima_shrestha.jpeg` (1504×2016) | The real base camp that day. Counts toward the 8 if used. Ask her (she is in Kathmandu) and it becomes Tier A |

---

## Rejected (do not use)

| Item | Where seen | Reason |
|---|---|---|
| Nelson and Morrison arriving in Kathmandu, fists raised, 4 Oct 2018 | GMA/ABC, CBS (credit "Niranjan Shrestha/AP") | **Wire agency (AP)** |
| Helicopter carrying her body lands at a Kathmandu hospital, 28 Sep 2022 | GMA/ABC (AP) | Wire agency, **and recovery/body** |
| "Sunrise on the peaks of Manaslu" | GMA (Jon G. Fuller/VWPics via AP) | Wire agency |
| Lalita Rai photos | Thomson Reuters Foundation feature (S38) | Wire agency (Reuters); the creator also prefers not to show her |
| Hilaree Nelson portrait "© The North Face" / "Courtesy The North Face" | BASE Magazine, Backcountry Magazine | The North Face corporate image (policy: no TNF). Ask TNF press instead (permission list #2) |
| Cody Townsend's Instagram tribute photo of Hilaree climbing a couloir | Backcountry Magazine screenshot | Unclear owner (the photographer is not stated; it is not Hilaree's own post). Deleted |
| Pemba Sharwa Sherpa portrait and ice-climbing photos | abenteuer-berg.de (2021 interview) | **Burnt-in credit stamp "© Pemba Sharwa Sherpa/facebook.com"** (watermark rule). Also **[VERIFY]** that this Phortse Pemba Sharwa is the same man as HDB's "Pema Sherpa (Thamiteng), b.1985" on Nelson's team (Nelson and Morrison's 2025 team both spell "Pemba Sharwa"). Deleted: ask him directly instead |
| Seven Summit Treks photo of Manaslu at sunset with a red "Point of avalanche" circle | montagna.tv 207609 | Annotated graphic (drawn markings over the photo). Deleted |
| WhatsApp images of base camp and the waiting rescue team, 26 Sep 2022 | montagna.tv 207609 | Unknown owner |
| Pur Bahadur Gurung: flag over his coffin, airport repatriation, funeral photos | Vision Nepal HD (YouTube, CC-flagged), Setopati, Himalayan Times (Skanda Gautam/THT), imago-images | **Body/funeral** + TV news (Vision Nepal) + a picture agency (imago) |
| Kantipur's watermarked copy of the Yukta summit photo | ekantipur `…-watermarked.jpg` | Watermark (the clean copy B05 was saved instead) |
| Kathmandu Post five-climber composite (Gyalu, Kilu, Yukta, Nima, Nawang Thendu) | kathmandupost.com, 2 Aug 2026 | A Broad Peak memorial composite with other victims: kept only as `IDCHECK_…` for identity, **not for use** |
| Simrik Air AS350 photos on Commons (Aldo Bidini, 9N-AJZ) | Commons | GFDL 1.2 only (needs the full licence text with the work; impractical in a video); shot in Singapore 2012, not the 2022 aircraft (9N-ALP). V11 in real_media.md is better |
| Any frame from *Everest: The Other Side*, TNF or Nat Geo videos | — | Never, by policy |
| FSGU Akademie "Kristin Harila" / "Sherpa" quiz clips; News18, SUMMIT TRAGEDY, FROZEN ABYSS (CC-flagged) | YouTube | Quiz slides, TV news, or other creators' documentaries |
| Hilaree's children, injury or recovery imagery | — | Never (none downloaded) |

Not searched further: Yulha Nurbu (Ila Nuru) Sherpa and Palden Namgye Sherpa. Web searches found no public photo with a named caption, so asking is the only route (see below).

---

## Ask in person in Kathmandu (turns Tier B into Tier A, fills the gaps)

| Who | Where | Ask for | Unlocks |
|---|---|---|---|
| **Shangri-La Nepal Treks** (Nelson and Morrison's permit operator; Ghimire quoted in S24) | Office in Kapan, Kathmandu | Base camp and team photos from Sept 2022 with **Palden Namgye, Yulha Nurbu (Ila Nuru) and Pemba Sharwa**, and these three men's own consent and phone numbers | The 2022 Sherpa team (l.135): the biggest gap |
| **The three Sherpas themselves** (Phortse; Pemba Sharwa runs Sherpath Treks and teaches at the Khumbu Climbing Center) | Via SNT, or Pemba's Facebook | Their own photos skiing and racing down with Hilaree on 23 Sep (her post), and permission for Pemba's own portrait | l.135 "they raced with their Sherpa team" |
| **Elite Exped** (Nirmal Purja's company; rope fixing 2022; Yukta was their guide; equipment for the search) | Kathmandu office | Written OK for B05; the 2022 rope-fixing photos (permission list #6); a photo of Mingma Tenzi Sherpa; a contact for Yukta's family (B06) | B05, B06 → Tier A; fixers' scene (l.113) |
| **Simrik Air** | Office at Tribhuvan airport | Photos of 9N-ALP (H-125) and Capt. Surendra Paudel at work (cockpit, mountain landing, **never the recovery**); permission to film a Simrik helicopter | Replaces B07 and an AI helicopter shot (permission list #11) |
| **Seven Summit Treks / Arnold Coster** | SST, Kathmandu | Consent from Dawa Chhiring Sherpa's family for B04; a 2022 team photo where he can be named | B04 → Tier A |
| **Satori Adventures** (Anup Rai's 2022 employer; MD Rishiram Bhandari, S61) | Kathmandu | A photo of Anup Rai at work, with his family's consent (through the company, not by contacting the widow directly) | Confirms or replaces B03/ALT-2 |
| **Purnima Shrestha** (photojournalist) | Kathmandu | ALT-7, and any Manaslu 2022 base camp people photos | Real 26 Sep base camp, Tier A |
| **Jim Morrison** (remote: Template C) | Instagram DM | Originals of B01, B02, ALT-1 at full size | Hilaree "as she lived", at full resolution |

---

## In the publishable cut (edit v4, 8 Nov 2026): the controlled set, 8 of max 8

(Edit v5 times: B02 1:12, B01 1:56 + 15:58, J1 4:33, J3 7:33, Anup Rai 11:13 + 16:05, B03 11:22, B04 14:07 + 16:07, B05 14:27; same set, same uses.)

Creator decisions 8 Nov: J1 and J3 (Jim Morrison's Manaslu 2022 photos) join the set even before his reply ("swap if
Jim objects"); permission-requested items may stay while replies are pending (CLAUDE.md). All B&W, narration over,
credited in the pinned comment, never next to the fall or the speck. Files: `punim0406/da_media/ep02/media_edit/`.
Swap fallbacks: `../edit/README.md` "Pre-publish checklist".

| # | ID | In the cut | Uses | On screen | Credit (pinned comment) | Note |
|---|---|---|---|---|---|---|
| 1 | B01 | 1:56 "So in 2022 she was trying again"; 16:21 memorial, her name | 2 (≥ 90 s apart) | caption "Hilaree Nelson, Nepal, 2022" / her name | Photo: Hilaree Nelson / Facebook, via The Kathmandu Post | |
| 2 | B02 | 1:12 "she and her partner, Jim Morrison" | 1 | "Jim Morrison and Hilaree Nelson" | Photo: Jim Morrison / Instagram | low resolution, contained |
| 3 | B03 | 11:37 "he stood on top of Everest, for the fourth time" | 1 | the source's caption, no name card | Photo: Luca Montanari & Andrea Lanfri, via Montagna.tv | which man is Anup: still [VERIFY] |
| 4 | B04 | 14:30 Dawa Chhiring card; 16:31 memorial | 2 | his name beside / under his photo | Photo: Dawa Chhiring Sherpa (family), via ExplorersWeb | |
| 5 | B05 | 14:50 Broad Peak line | 1 | "Pur Bahadur "Yukta" Gurung" | Photo: Elite Exped, via Kantipur | flag logo framed out as far as the crop allows |
| 6 | **J1** | 4:34 "But the same post had joy in it. Skiing down the lower slopes…" | 1 | "Hilaree Nelson skiing down from Camp 3, Manaslu, Sept 2022" | **Photo: Jim Morrison** (via ExplorersWeb, 23 Sep 2022) | 475 px source, upscaled, contained. Swap if Jim objects |
| 7 | **J3** | 7:49 "But higher up, Nelson and Morrison keep climbing" | 1 | "Jim Morrison and Hilaree Nelson, Manaslu, Sept 2022" | **Photo: Jim Morrison** (via ExplorersWeb, 27 Sep 2022) | The North Face logo on his jacket blurred in our copy. Swap if Jim objects |
| 8 | **Anup Rai** (NEW, ExplorersWeb 28 Sep 2022: "File image of Anup Rai. Photo: Abiral Rai") | 11:28 beside his card; 16:28 memorial, his name | 2 | his name (card / memorial) | **Photo: Abiral Rai, via ExplorersWeb** | identity from the outlet's caption; others in the frame are at the edge, unnamed. Permission: ask Abiral Rai / the family via Satori Adventures |

Not used (would exceed 8): A02 is Tier A but unused; Kristin Harila's true-summit photo, Maciel's base-camp selfie,
Capt. Paudel's cockpit portrait, Mingma Tenzi Sherpa, Alpine Ascents puja photo, B06, B07, ALT-1/2/4.
