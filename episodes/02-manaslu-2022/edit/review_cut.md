# Episode 02: PRIVATE REVIEW CUT (never published)

**File:** `/data/gpfs/projects/punim0406/da_render/ep02_edit/review/Ep02_REVIEW_ONLY_DO_NOT_UPLOAD_540p.mp4`
(960×540, 18:05.6, sound mix v1). Built 7 Nov 2026 so the creator can see every permission-pending item from
`../visuals/permission_kit.md` in context and decide what to ask for. **Do not upload, share publicly or cut Shorts from it.**

- Every frame carries a red "REVIEW ONLY · NOT FOR UPLOAD" bar (top right, drawn above blacks and dips).
- Every borrowed item carries a top-left tag: yellow = permission pending ("T1-1 · Ask: Jim Morrison"); green =
  already legal ("CC BY-SA · OK", "Pexels · OK"; "(underlay)" = the real image under an AI/creator placeholder).
- This work never wrote the publishable cut: `build_edl.py` without `--review` produced byte-identical `edl.json`,
  `edl_table.md`, `chapters.txt` (md5 checked at 16:56). (A separate v3 edit, `build_edl_v3.py`, rewrote `edl.json`
  at 17:24; that is not this review work.) The review EDL is `edl_review.json` (+ `edl_table_review.md`), made by `python3 build_edl.py --review`.
- Media: `review_prep.py` → `punim0406/da_media/ep02/review_only/edit/` (symlinked as `remotion/public/episodes/02/review`);
  sources in `review_only/news/` (news-page photos at the size served) and `review_only/yt/` (YouTube frames).
  Composition `Ep02-Episode-Review` (`remotion/src/Ep02Edit/Episode02.tsx`); render with `COMP=Ep02-Episode-Review`.
- **YouTube clips are shown as stills, not clips.** yt-dlp is not installed on Spartan and installing it was refused
  in this session, so each YouTube item is YouTube's own frame (maxres thumbnail or the ~25/50/75 % frames); the two
  "3 frames" items cross-fade those frames. The timestamps in the kit are still what to ask for.
- Rules kept: people photos in B&W; a name only where the photo is that person (Paudel under his own card, Tenzi,
  Anup Rai's card beside his captioned photo, Yukta beside B06); captions say what each item is (other teams' summit
  shots say so); stills ≤ 2 uses (J1 twice, 4:21 apart); nothing borrowed near the fall (9:34–10:21 is unchanged).
  From the kit's "Do not request" list only **ylu2MmB7BWc** is in, at the creator's request (7 Nov; the creator reports
  the channel raised no ownership problem, screenshot pending) and in this private cut only: two ~3 s windows whose
  every frame was checked (see below); everything else on that list is out.
- **Creator allowance (7 Nov):** distant, unidentifiable rescue in progress is OK (no injury, blood, body or victim
  discernible). Under it: Tarso's dig seen wide, juliantothewild's and Gelbu's Camp 3 helicopter frames.
  Audit: 0 problems (the hero map's hold is not audited here: the first ylu excerpt cuts into it, as requested).
  AI on screen fell from 1:57 to 1:12.
- **Timeline pin:** the live narration timeline (`voice/full/timeline_AP.csv`) was re-rendered by another process
  at 16:43 on 7 Nov (h04 gone, later lines ~20 s later) and no longer matches sound mix v1. The review build is pinned
  to the v2 timeline (= git HEAD, saved as `review_timeline_AP_v2.csv`) so picture and mix v1 stay in sync.
  The review cut keeps mix v1 (unchanged on disk, 6 Nov 05:33).

## Update, 7 Nov evening: moving clips (not yet rendered)

yt-dlp is now installed. Only the needed sections were downloaded (≤1080p) to `review_only/video/`, re-checked at
1–4 frames/s, and cut by `review_prep.py` (table `YT`); `edl_review.json` now plays them at the same in/out:
Sandip (0:02–0:15), Saila ×4 (true summit, two on top, final crest from 0:08 past the "Death zone" text, Camp 3
helicopter), Maarten ×2 (base camp flags 1:29.5–1:40, helicopter at BC 0:51–0:59), Mingma G puja (1:33–1:44, logo
cropped), Serraz (0:59–1:19), Ngima (1:30.5–1:37.5), Gelbu (0:06–0:12, the distant shot only), ylu2MmB7BWc
0:37–0:40.3 and 0:49–0:52.3 (no people in either).
**Tarso, re-checked frame by frame (creator request):** UOL's re-edit (yzhRIp-yMfM, 1:35) was scanned at 1–4
frames/s. 0:00–0:16 is his own POV during the slide (excluded: being hit); 0:16–0:18.5 a climber in blue lies by the
summit cone; from 0:21 the dig closes in on the buried climber, and 0:22–1:32 show people lying in the debris and the
person being dug out. **Only clean window: UOL 0:19.0–0:21.0** (inner picture only; no UOL frame, credit or text):
one climber stands, the climber in yellow bends to start digging, a third sits alive by the cone. Flag: a small
red patch in the snow at the digger's feet may be the buried climber's clothing, and a blue shape shows behind the
standing climber's legs; neither reads as a person at this size. It is in the cut at 10:51.3–10:53.3 (right after
"start digging"), tagged "T1-3 · Ask: Gabriel Tarso"; the Tarso names line now starts after it, on the people-free
underlay. **Ask Gabriel for the seconds of his original that match UOL 0:19–0:21** (UOL's edit does not give his
timecode). Section kept: `review_only/video/tarso_uol_yzhR_0-35.mp4`.
**Tarso's POV in the slide (0:00–0:16), re-checked at 4 frames/s:** the camera is on a stick held by Gabriel;
he is the person in yellow with orange mittens. Other people are visibly caught at **0:07.25–0:07.75** (small red
figures far off), **0:08.75** (a climber in red sliding/lying at right) and **0:12.75–0:16.0** (a climber in red
lying/sliding, then one in blue, close). 0:01.5–0:08.5 and from 0:12 also carry UOL's burnt-in caption.
**Clean window: UOL 0:09.0–0:11.85** (only Gabriel, running across the slope, snow spraying round him). It is in
the cut at 10:32.9–10:35.8, right after the ylu slope at "another slope breaks", tagged "T1-3 · Ask: Gabriel Tarso
· POV, filmer survived"; the NNMGA slope photo follows for the last 2 s of that line. Ask Gabriel for the matching
seconds of his original, and for 0:01.5–0:02.5 without UOL's caption (the cloud reaching the camera, only him in frame).
**Dropped on the moving footage:** the rest of Tarso's video (above),
juliantothewild (the helicopter shot cuts to a person lying in a bag), 7-yJjefvSQA (age-restricted, not
downloadable). Da Swasti stays a still (moment not found in the downloaded section). The rows below for those three
are superseded. Render waits for the v3 timeline.

## Borrowed items in the cut (permission pending)

Counts: **Tier 1: 17 placements** (T1-1 ×8 incl. B01, B02, ALT-1, ALT-4; T1-2; T1-3; T1-4 ×2; T1-5; T1-6 (B03); T1-7 (B04);
T1-8 ×2 (B05, B06)) · **Tier 2: 16** (T2-2, T2-3 ×5, T2-4, T2-5, T2-6, T2-7 ×2, T2-8, T2-9, T2-10 ×2, T2-12) ·
**Tier 3: 11** (T3-2, T3-3, T3-7, T3-8, T3-9, T3-11, T3-12, T3-13, T3-14 ×2, T3-17) · **New, not in the kit: 3** ·
**"Do not request" item, creator request: 2 excerpts** (ylu2MmB7BWc, permission reported by the creator).
Free items added: V20 (WEF panel, CC BY) and X08 (Pexels Swayambhunath).

| In | Out | Tag | Item | On-screen caption | Replaced |
|---|---|---|---|---|---|
| 0:13.2 | 0:21.0 | T1-1 · Ask: Jim Morrison | NEW-J1, Hilaree skiing from Camp 3 (ExplorersWeb 23 Sep 2022) | Hilaree Nelson skis down from Camp 3, Manaslu, Sept 2022 | AI TURNBACK_FOG placeholder (cold open, "She stopped… turned back") |
| 0:21.0 | 0:24.6 | T1-1 · Ask: Jim Morrison | NEW-J2, Hilaree in fresh snow, skis on pack (ExplorersWeb 27 Sep) | Hilaree Nelson on Manaslu, Sept 2022 | Camp 3 2025 still ("Four days later…") |
| 0:24.6 | 0:31.9 | T1-1 (ALT-1) · Ask: Jim Morrison | ALT-1, Hilaree high in a red suit (SnowBrains) | Hilaree Nelson, high on a mountain (where and when: [VERIFY]) | AI SUMMIT_CREST placeholder ("she stood on the true summit"); 9.5 min from the fall |
| 0:53.2 | 0:59.4 | T3-14 · Ask: Furtenbach Adventures | Camp 3, 20 Sep 2022 (ExplorersWeb) | Camp 3, Manaslu, 20 Sep 2022 | V05 Camp 2, 2023 ("you will stand where she stood at Camp 3") |
| 1:03.5 | 1:06.1 | ALT-4 · Ask: Jim Morrison (her own post) | ALT-4, her Telluride selfie | Hilaree Nelson, Telluride | WEF intro B-roll (under her name card) |
| 1:12.4 | 1:15.5 | T1-1 · Ask: Jim Morrison | B02 (already in v2) | Jim Morrison and Hilaree Nelson | — |
| 1:56.4 | 2:03.0 | T1-1 · Ask: Jim Morrison | B01 (already in v2) | Hilaree Nelson, Nepal, 2022 | — |
| 2:48.3 | 2:52.7 | T2-10 · Ask: Mingma G / Imagine Nepal | 2021 true-summit video frame (ExplorersWeb 22 Sep 2022) | Manaslu's true summit, Sept 2021 · video frame | 2016 360° summit video (fore-summit) |
| 3:07.2 | 3:10.0 | T3-3 · Ask: Jackson Groves | Near the summit, 2021 (journeyera.com; not the drone still) | Near Manaslu's summit, 2021 | Hellmuth ridge still ("a knife-edge without a rope") |
| 3:33.3 | 3:38.4 | T2-5 (other photo) · Ask: Pasang Rinzee Sherpa | His crowds/snow/fog photo (ExplorersWeb wrap-up) | Manaslu, autumn 2022 | AI SNOW_TENTS placeholder ("But the snow did not stop.") |
| 3:50.5 | 3:55.2 | T2-4 · Ask: Kristin Harila | Harila atop Manaslu (ExplorersWeb wrap-up) | Kristin Harila on Manaslu's true summit, 22 Sep 2022 | Inserted into the 20–22 Sep timeline on her line; the timeline returns built |
| 4:06.3 | 4:16.9 | T2-7 · Ask: Adventure Basecamp | Update #6 frame (9eMV-ag-c_Y) | Manaslu base camp, 24 Sep 2022 · YouTube frame | Base camp still, 2/2 ("safe at base camp"; her punchlines stay) |
| 4:34.0 | 4:40.2 | T1-1 · Ask: Jim Morrison | NEW-J1 (use 2/2) | Hilaree Nelson skis down from Camp 3… | Pexels X03 skiers ("they raced with their Sherpa team") |
| 4:45.2 | 4:52.3 | T1-2 · Ask: Fernanda Maciel | B&W selfie with Jim and Hilaree at base camp | Jim Morrison, Fernanda Maciel and Hilaree Nelson, Manaslu base camp, 2022 | Ink card; "Smiling and laughing felt amazing!" now types over the photo |
| 4:55.7 | 4:59.4 | NEW · Ask: Alpine Ascents | Jim and Hilaree at the base camp puja (ExplorersWeb 28 Sep) | Jim Morrison and Hilaree Nelson at the base camp puja, Sept 2022 | Inserted ("She had listened to the mountain, and she was alive.") |
| 4:59.4 | 5:02.6 | T3-9 · Ask: Bruno Serraz | GCHuM0TOcD8, 3 frames | A glacier collapse seen from Manaslu base camp, 23 Sep 2022 | V10 Chhewang clip ("you don't stop looking up") |
| 6:25.4 | 6:30.5 | T3-7 · Ask: Warner Rojas | The queue between seracs (ExplorersWeb 22 Sep) | A queue between seracs below Camp 2, Manaslu, Sept 2022 | RM_BUSY_SLOPE placeholder ("busy slopes…") |
| 6:30.5 | 6:36.4 | T3-2 · Ask: Mark Horrell | "Looking up the third plateau to the summit crown" (markhorrell.com) | Looking up to Manaslu's summit crown, 2011 | RM_SNOW_LAYERS placeholder |
| 6:36.4 | 6:45.1 | T3-8 · Ask: Adriana Brownlee | The huge 2022 base camp (ExplorersWeb wrap-up) | Manaslu base camp, autumn 2022 | Camp 2 2022 still, 2/2 ("the signs of people were everywhere") |
| 7:05.9 | 7:12.6 | T3-11 · Ask: Ngima Sherpa | x02E4021rFw frame: on the rope in deep snow | On the rope in deep snow, Manaslu, 2022 (Elite Exped) | AI ROPE_BURIED placeholder (the fixers climb again) |
| 7:49.0 | 7:54.1 | T2-3 · Ask: Saila Mingma | v37WHskH1fQ frame: final crest | The final crest, Manaslu, 2022 · YouTube frame | P03 climber 2011 ("But higher up…") |
| 7:54.1 | 7:59.6 | T2-3 · Ask: Saila Mingma | zgKONw0jMZ8 frame: flag on the true summit | The true summit, Manaslu, 2022 · YouTube frame | AI SUMMIT_CREST placeholder ("they reach the true summit") |
| 8:14.9 | 8:18.0 | T2-3 · Ask: Saila Mingma | -MYsrAlXPZ8 frame: two climbers on top | Climbers on the true summit, Manaslu, Sept 2022 | AI RIDGE_PAIR placeholder ("the prize of the season…") |
| 10:29.9 | 10:32.9 | Permission: Mount Everest 8848.86M (creator, 7 Nov) · screenshot pending | ylu2MmB7BWc 0:37–0:39, storyboard frames (50×90 px, 1/s): slope and powder cloud, no people | Manaslu, 26 September 2022 | Last 3 s of the hero split map ("another slope breaks"), creator request |
| 10:32.9 | 10:37.8 | T2-9 · Ask: Tshering Pande Bhote / NNMGA | The avalanche slope (red circle is the source's) | The avalanche slope, Manaslu, Sept 2022 | AI LINE_C3C4 placeholder ("Here, between Camp Three and Camp Four") |
| 10:46.0 | 10:48.5 | T1-5 · Ask: Mountaineer Sandip | NGwfFxpbKUY, 3 frames (burnt-in text) | Manaslu, 26 Sep 2022 (uploader's title) · 3 YouTube frames | V18 Everest 2022 avalanche ("More than thirteen people are swept away") |
| 10:48.5 | 10:51.3 | Permission: Mount Everest 8848.86M (creator, 7 Nov) · screenshot pending | ylu2MmB7BWc 0:49–0:51, storyboard frames: the oxygen cylinder sliding down the slope, no people | Manaslu, 26 September 2022 | Second half of the Sandip shot ("…swept away. The climbers nearby start digging"), creator request |
| 10:51.3 | 10:53.7 | T1-3 · Ask: Gabriel Tarso | UOL re-edit (yzhRIp-yMfM) frame, inner picture only: climbers digging, seen wide | Climbers dig after the avalanche, Manaslu, 26 Sep 2022 · YouTube frame | RM_DIGGING placeholder (first 2.4 s; the Tarso names line now starts after it, over the people-free underlay) |
| 10:55.9 | 11:01.6 | T2-2 (ALT-7) · Ask: Purnima Shrestha | Base camp in cloud, 26 Sep | Manaslu base camp, morning of 26 Sep 2022 | V06 base camp 2023 ("At base camp, the Kathmandu Post…") |
| 11:01.6 | 11:06.7 | T2-3 · Ask: Saila Mingma | 7-yJjefvSQA frame: ropes across broken snow | Climbers cross broken snow, Manaslu, 2022 (date, place [VERIFY]) | RM_DEEP_SNOW placeholder ("He talks about weight.") |
| 11:17.5 | 11:26.2 | NEW · Ask: Abiral Rai | "File image of Anup Rai. Photo: Abiral Rai" (ExplorersWeb 28 Sep) | (his card: "Anup Rai") | Ink ground of the Anup Rai card |
| 11:26.2 | 11:31.0 | T1-6 / T2-11 | B03 (already in v2; which man is Anup still [VERIFY]) | Anup Rai with Luca Montanari and Andrea Lanfri, spring 2022 | — |
| 11:31.0 | 11:39.1 | T3-13 (ALT-2) · Ask: Daniel Hug | Laughing portrait | Anup Rai, as captioned by ExplorersWeb ([VERIFY]) | P09 hand with prayer beads ("the smiling Buddha") |
| 11:39.2 | 11:41.1 | T3-17 · Ask: juliantothewild (date [VERIFY]) | H9fwBSIjpQk frame: a Heli Everest helicopter landing at Camp 3, people watching from behind | A helicopter lands at Camp 3, Manaslu, 2022 · YouTube frame | V12 Everest 2012 helicopter ("Helicopters are close") |
| 11:41.1 | 11:43.7 | T2-3 · Ask: Saila Mingma | FakagXpNhME frame: Camp 3, helicopter far off | Camp 3, Manaslu, 2022, a helicopter far off (date [VERIFY]) | ("Three of them, around base camp") |
| 11:43.7 | 11:46.4 | T2-12 · Ask: Gelbu P Sherpa | oSnX3oIehyU frame (~75 %): the helicopter far off in cloud, a climber sitting and filming | A rescue helicopter at Camp 3 (6,888 m), Manaslu, Sept 2022 · YouTube frame | ("But the weather will not clear") |
| 11:46.4 | 11:51.8 | T2-8 (ALT-6) · Ask: Heli Everest / Tashi Sherpa | Heli Everest helicopter on Manaslu | A Heli Everest helicopter on Manaslu, Sept 2022 (date [VERIFY]) | X07 fog clip ("One helicopter tries to land at base camp. It cannot.") |
| 13:38.6 | 13:48.6 | T2-10 · Ask: Mingma G / Imagine Nepal | Pd3RnUUxmk0 frame: the team under prayer flags (logo cropped) | The Imagine Nepal team, Manaslu base camp, 2022 | Creator F2 placeholder ("hired high-altitude workers, many of them Sherpas") |
| 14:02.3 | 14:10.8 | T1-1 · Ask: Jim Morrison | NEW-J3, the two of them in cloud | Jim Morrison and Hilaree Nelson, Manaslu, Sept 2022 | P05 massif 2/2 (over his words "I did everything I could…") |
| 14:31.9 | 14:37.5 | T1-4 · Ask: Capt. Surendra Paudel | Cockpit portrait (ExplorersWeb 27 Sep) | (his own name card) | V11 Khumbu helicopter 2011 (the 28 Sep search flight) |
| 14:37.5 | 14:40.3 | T2-6 (ALT-5) · Ask: Mingma Tenzi Sherpa / Alpine Ascents | Guide-profile photo (in a tent) | Mingma Tenzi Sherpa, search leader | P08 valley 28 Sep 2022 ("They found her.") |
| 14:45.3 | 14:54.6 | T1-7 · Ask: Seven Summit Treks (family) | B04 (already in v2) | (his card) | — |
| 15:23.6 | 15:31.0 | T1-8 (B06) · Ask: Elite Exped / Gurung family | B06 portrait | (his card: Yukta Gurung, 1989–2026) | Ink ground of the Yukta card |
| 15:31.0 | 15:40.5 | T1-8 · Ask: Elite Exped | B05 (already in v2) | Pur Bahadur "Yukta" Gurung | — |
| 15:58.1 | 16:00.0 | T3-12 · Ask: Da Swasti | yH_CM_0QjbY frame: base camp | Manaslu base camp, 2022 · YouTube frame | V02 base camp at dusk 2016 ("the season had gone on") |
| 16:00.0 | 16:02.3 | T2-7 · Ask: Adventure Basecamp | zdDOWFx1ZTo frame: helicopter loading at BC, 28 Sep | A helicopter at Manaslu base camp, 28 Sep 2022 | Second half of the same shot |
| 16:22.7 | 16:26.5 | T3-14 · Ask: Furtenbach Adventures | "Furtenbach team members in deep snow yesterday" (27 Sep post) | Camp 3 in deep snow, Manaslu, 26 Sep 2022 | AI SNOW_TENTS placeholder 2/2 ("Put yourself at Camp Three on the twenty-sixth") |
| 16:34.1 | 16:39.4 | NEW · Ask: World Sherpas / Furtemba Sherpa | Climbers on fixed ropes (ExplorersWeb 27 Sep) | Climbers on the fixed ropes, Manaslu, Sept 2022 | V01 fixed ropes 2016 ("Fresh ropes are fixed to the top") |
| 17:29.4 | 17:34.0 | T1-4 (B07) · Ask: Simrik Air | Official crew portrait | Capt. Surendra Paudel, Simrik Air | Last 4.6 s of the memorial card ("and the pilots who flew in…") |

Also in the cut, free: **V20** WEF Davos panel 2018 at 5:23.7 (CC BY, B&W, replaces the WEF talk "wide" B-roll at
"She left no public words about why"); **X08** Pexels Swayambhunath at 14:40.3 (replaces creator F3 placeholder).

## Key beats at a glance

- **Cold open:** Hilaree herself replaces two AI placeholders and a 2025 still (J1, J2, ALT-1).
- **DP1:** Harila on the true summit; Maarten Storm's base camp; J1 racing down; Maciel's selfie under "Smiling and
  laughing"; Jim and Hilaree at the puja; Serraz's glacier collapse at "you don't stop looking up".
- **26 Sep:** Ngima's Elite Exped rope in deep snow (fixers), Saila's final crest and true-summit frames.
- **The same hour:** ylu2MmB7BWc's slope and cloud at "another slope breaks", the NNMGA slope photo, Sandip's real
  26 Sep release (instead of an Everest 2022 avalanche), the oxygen cylinder sliding, Tarso's dig seen wide, Purnima's
  base camp that morning, Saila's broken-snow frame, Anup Rai's face on his card, the helicopters at Camp 3
  (juliantothewild, Saila, Gelbu, Heli Everest).
- **The search:** J3 over Morrison's words, Capt. Paudel in his cockpit under his name card, Mingma Tenzi at
  "They found her."

## Could not be fetched, or left out on purpose

| Kit item | Why |
|---|---|
| **All YouTube clips as moving video** (T1-5, T2-3, T2-7, T2-10, T3-9, T3-11, T3-12) | yt-dlp is not installed; installing it was refused. Shown as YouTube frames instead |
| T1-3 Gabriel Tarso: his original file, and the other UOL frames | Only UOL's re-edit is public. One frame (digging seen wide) is in, under the creator's 7 Nov allowance; the frame of two climbers bent over an orange bundle is left out (could be the person being dug out) |
| T1-1 originals (B01, B02, J1–J3 full size) | Instagram/Facebook need a login; the news-page copies (475–702 px) are used |
| T1-6 Satori: a photo of Anup at work | None public |
| T1-7 SST: a team photo where Dawa Chhiring can be named | ALT-3 exists, but which man he is is unknown: no honest beat, left out |
| T1-8 Elite Exped: 2022 rope-fixing / 27 Sep re-fix photos | None found on the news pages (Ngima's 2022 Elite Exped vlog frame stands in) |
| T2-1 Shangri-La / her Sherpa team | Nothing public with named captions |
| T2-5 Pasang Rinzee's 26–27 Sep helicopter stories | Instagram stories (expired, embed only). His other 2022 photo is used |
| T2-7 "My Full Story" (ooLFVJxoMaA) | The kit leaves the seconds to the creator; its frames are selfies |
| T2-11 Montanari & Lanfri | Same photo as B03 (in the cut) |
| T2-12 Gelbu P Sherpa: the 25/50 % frames | A yellow bundle beside the helicopter may be a casualty being loaded: left out. Only the distant ~75 % frame is in |
| T3-1 The North Face press portraits | No specific item named; TNF images are on the "never" list for the publishable cut |
| T3-3 Jackson Groves drone still | Only ExplorersWeb's annotated copy (route drawn over it) was found; his own 2021 summit photo is used instead |
| T3-4 Marc Grün "Tag 24" storm (KI_kF8TS3BY) | All available frames are his selfie in the tent |
| T3-5 Chhewang Sherpa (ooDhDkU-oaU, MIRBXeLff_E) | Vertical clips with a burnt-in "Subscribe" banner over a tiny centre band: unusable as frames |
| T3-6 WEF photo desk (McCrickard Flickr) | Photo not located without Flickr access; her WEF moving image is already in the cut |
| T3-10 Tendi Sherpa serac fall | Only re-uploads exist (never the re-uploaders) |
| T3-15 newspaper photo desks | No staff photos from 26–28 Sep on the opened pages |
| T3-16 "Tashi" 1 Oct BC avalanche | Instagram, no login; off-story anyway |
| T3-17 juliantothewild: the rest of the video | Lead only; one frame (helicopter landing, people from behind) is in under the allowance; date unknown |
| ALT-3 (SST team in Kathmandu) | See T1-7 |
| "Do not request" list (Kailash airlift photo, the recovery, cremation, TV news, re-uploads) | Excluded by rule |
| **ylu2MmB7BWc beyond the two windows** | Only YouTube's storyboard exists here (no download): 50×90 px frames, one per second. Checked frame by frame: 0:37–0:39 slope and cloud only; 0:49–0:51 the dark object the creator identifies as an oxygen cylinder sliding down, no people. 0:46–0:48 (climbers from behind) and 0:52 onward (a climber's face close at 0:54/0:59) are not used. The soundtrack (screaming) is not used: the cut carries mix v1 only |

## Rebuild / re-render

```
cd episodes/02-manaslu-2022/edit
python3 review_prep.py                 # media (skips existing)
python3 build_edl.py --review          # -> edl_review.json, edl_table_review.md (edl.json untouched)
cd ../../../remotion
sbatch --mem=120G --export=ALL,CRF=23,CONCURRENCY=6,COMP=Ep02-Episode-Review --array=0-7 \
  scripts/render-ep02-cut.slurm chunk ARRAY 8 /data/gpfs/projects/punim0406/da_render/ep02_edit/review/chunks
DIR=/data/gpfs/projects/punim0406/da_render/ep02_edit/review SCALE_OUT=960 \
  AUDIO=/data/gpfs/projects/punim0406/da_render/ep02_sound/mix/ep02_mix_v1.wav \
  OUT=/data/gpfs/projects/punim0406/da_render/ep02_edit/review/Ep02_REVIEW_ONLY_DO_NOT_UPLOAD_540p.mp4 bash scripts/concat-ep02.sh
```
