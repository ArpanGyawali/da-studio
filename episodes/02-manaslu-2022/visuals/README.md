# Episode 02 visuals: Manaslu 2022 (phase 1)

Status on 5 Nov 2026. Nothing committed. Narration is not recorded yet, so **nothing is timed**: every composition
takes `durationSeconds` and per-element `at` times (seconds from its own start). Set them from the recorded
narration in the edit (playbook §1). Defaults already hold each graphic ≥ build + 2.5 s.

- Look and rules: `style.md` (palette, type, motion, rhythm, terrain data). Approve the 4 look frames first.
- Code: `remotion/src/Ep02/` (`compositions.tsx` registry, `Terrain.tsx`, `Ridge.tsx`, `Cards.tsx`, `Lens.tsx`,
  `Shell.tsx`, `style.ts`). Folder **Ep02-Manaslu2022** in Remotion Studio. 79 compositions.
- Props (defaults, for the editor): `visuals/ep02_props.json` (regenerate: `node scripts/render-ep02.mjs props`).
- Previews: `/data/gpfs/projects/punim0406/da_render/ep02_visuals/stills/<id>.jpg` (one frame each),
  `mp4/Ep02-Map-SameHour.mp4` (10 s motion test), `mp4/Ep02-Speck-Overlay.mp4` (5 s, on a stand-in plate),
  `ep02_look_frames.jpg` (2×2 look sheet).
  Re-render: `cd remotion && node scripts/render-ep02.mjs stills [filter]` / `mp4 <filter> [secs≤10]`
  (concurrency 1 on a login node; check `check_project_usage` first).
- Terrain: `scripts/terrain_manaslu.py relief` (Copernicus DEM GLO-30; see style.md for the credit line).
- Stills and credits: `credits.md`. AI prompts: `../flow/prompts.md`. Own footage: `own_footage.md`.
- Overlays (`Tags`, `LowerThird`, `Altimeter`, `Speck`, `Place`, `Label`, `SubscribeTag`) are transparent: render them
  as ProRes 4444 / WebM alpha for the edit (as in episode 01), or embed the components directly in an Ep02 episode cut.

Status key: **built** = Remotion composition exists, preview still rendered · **still ✓** = CC/PD file downloaded
(`punim0406/da_media/ep02/stills/`) · **prompt** = Flow/Veo prompt written, creator generates · **film** = creator
films · **WEF** = cut from the CC BY talk (media in punim0406) · **stock** = Pexels clip still to pick · **phase 2** =
not built yet.

## Status per shots.md row

| # | Shot | Status | Composition / file |
| --- | --- | --- | --- |
| 1 | WEF cold open + lower third | built + WEF | `Ep02-WEF-ColdOpen` (passe-partout frame, lower third once), `Ep02-LowerThird-WEF` |
| 2 | AI_TURNBACK_FOG | prompt | flow/prompts.md |
| 3 | "too dangerous" | built | `Ep02-Punch-TooDangerous-ColdOpen` |
| 4 | AI_SUMMIT_CREST | prompt | |
| 5 | 10:42 · 8,163 m tag | built | `Ep02-Tags-ColdOpenSummit` |
| 6 | AI_SKI_BINDING | prompt | |
| 7 | "So what changed in four days?" | built | `Ep02-Text-WhatChanged` (optional: `Ep02-Timeline-FourDays`) |
| 8 | Basecamp photo | still ✓ | Mt_Manaslu_from_Manaslu_basecamp.jpg |
| 9 | Split-map preview | built | `Ep02-Map-SameHour-Preview` |
| 10 | Porters from behind | film | own_footage.md F1 |
| 11 | Title card | built | `Ep02-Title` (subtitle "She said no, then went back" needs creator OK; add the Hindi line only once uploaded) |
| 12 | Nelson name card | built + WEF | `Ep02-LowerThird-Nelson` over a WEF frame (Commons crop is 759 px: too small) |
| 13 | Ski touring stock | stock | caption `Ep02-Label-Illustrative` |
| 14 | Lhotse pin map | phase 2 | same terrain pipeline, Copernicus tile N27 E086 |
| 15 | Failure strip | built | `Ep02-Strip-Failures` |
| 16 | WEF Hkakabo + punchline | built + WEF | `Ep02-WEF-Hkakabo` |
| 17 | Everest North Face / Hornbein map | phase 2 | needs a sourced line for the couloir; else a general "North Face" pin only |
| 18 | Camp 2 photo (use 1) | still ✓ | Camp_2.jpg (no name card) |
| 19 | Samagaon close-up + मनास्लु | still ✓ + built | `Ep02-Place-Manaslu` |
| 20 | Avalanche share card | built + still ✓ | `Ep02-Card-AvalancheShare` over ISS010-E-10635 |
| 21 | True-summit ridge diagram | built | `Ep02-Ridge-TrueSummit` |
| 22 | Climber Summit 2021 | still ✓ | credit as CC BY-SA 3.0 (credits.md flag 1) |
| 23 | 2016 360° video | not downloaded | re-confirm CC BY on the channel before download |
| 24 | 45 empty autumns timeline | built | `Ep02-Timeline-EmptyAutumns` |
| 25 | Permits 171 → 404 (407) | built | `Ep02-Chart-Permits` |
| 26 | Herbert Hellmuth ridge | still ✓ | |
| 27 | Yukta Gurung card | built (ink ground) | `Ep02-Card-Yukta`; Gorkha map pin phase 2; "started as a porter" left off (see rule problems) |
| 28 | AI_FIXERS_NIGHT | prompt | |
| 29 | 15 Sep · 8:28 pm tag | built | `Ep02-Tags-FixersSummit` |
| 30 | Summit of Mt. Mansalu (use 1) + rope line | still ✓ | animated rope line: phase 2 (needs the still placed in a comp) |
| 31 | AI_SNOW_TENTS | prompt | |
| 32 | 20–22 Sep timeline | built | `Ep02-Timeline-20to22Sep` |
| 33 | Route + camps + pause | built | `Ep02-Route-Pause` (camp ladder from S2 heights; terrain version phase 2) |
| 34 | Her post typed + punchline | built | `Ep02-Quote-HerPost`, `Ep02-Punch-TooDangerous` |
| 35 | "the mountain said no" | built | `Ep02-Punch-MountainSaidNo` |
| 36 | Camp 3 2025 photo | still ✓ | |
| 37 | AI_BC_MIST + "hopelessly homesick" | prompt + built | `Ep02-Quote-Homesick` |
| 38 | AI_SKI_RACE | prompt | |
| 39 | Her Sherpa team names + punchline | built | `Ep02-Names-SherpaTeam` (ink ground, NOT over the AI skiers), `Ep02-Punch-SmilingLaughing` |
| 40 | Three signs | built | `Ep02-Signs-Three` |
| 41 | AI_BC_MIST use 2 | prompt | trim candidate (AI time) |
| 42 | Mid-roll 1 card | built | `Ep02-Route-Midroll` (pulsing C3–C4) + `Ep02-Text-WhoElse` |
| 43 | AI_LINE_C3C4 | prompt | |
| 44 | Lens 1 title + label | built | `Ep02-Lens1-Title` |
| 45 | Backcountry stock | stock | `Ep02-Label-Illustrative` |
| 46 | Seven warning signs | built | `Ep02-Lens1-Signs` (signs unlabelled: sources.md does not list the seven) |
| 47 | Camp 2 photo (use 2) | still ✓ | ≥90 s after row 18 ✓ |
| 48 | Subscribe tag | built | `Ep02-SubscribeTag` |
| 49 | "26 September 2022" | built | `Ep02-Date-26Sep`; summit-day instrument `Ep02-Altimeter-SummitDay` for rows 50–58 |
| 50 | AI_ROPE_BURIED | prompt | |
| 51 | "had buried the rope" | built | `Ep02-Punch-BuriedRope` |
| 52 | Four fixers' names | built | `Ep02-Names-Fixers` (mono ground, NOT over AI_FIXERS_CLIMB) |
| 53 | AI_FIXERS_CLIMB | prompt | |
| 54 | UP / DOWN ropes | built | `Ep02-Ridge-TwoRopes` |
| 55 | One guide keeps his team at C3 | built | `Ep02-Route-Watson`, `Ep02-LowerThird-Watson` |
| 56 | ISS064 view | still ✓ | use the uncropped file for 16:9 |
| 57 | AI_SUMMIT_CREST use 2 | prompt | |
| 58 | 10:42 (Morrison) · 11:30 (operator) | built | `Ep02-Tags-SummitTimes` |
| 59 | "8,000 feet of air below" | built | `Ep02-Punch-AirBelow` over Summit of Mt. Mansalu (use 2, ≥90 s ✓) |
| 60 | Hold on ridge, "But how?" | built | `Ep02-Ridge-ButHow` |
| 61 | Two ways down | built | `Ep02-Ridge-TwoWaysDown` |
| 62 | Lhotse pin + quote | built (quote) / phase 2 (map) | `Ep02-Punch-Nervous` |
| 63 | WEF ropes clip + punchline | built + WEF | `Ep02-WEF-Ropes` |
| 64 | AI_FIXERS_CLIMB use 2 | prompt | |
| 65 | AI_SKI_BINDING use 2 + Morrison quote | prompt + built | `Ep02-Quote-Transitioned` |
| 66 | "I skied first…" | built | `Ep02-Quote-SkiedFirst` (mono) |
| 67 | AI_SPECK (climax) | prompt (plate) + built (overlay) | `Ep02-Speck-Overlay` (one 4 px dot, ≤2 s, "Reconstruction"; set `previewPlate:false` and `from`/`to` to the gully in the real plate) |
| 68 | Morrison's words, white on black | built | `Ep02-Text-SweptOff` |
| 69 | AI_FACE_EMPTY | prompt | |
| 70 | "Morrison's account" | built | `Ep02-Tags-MorrisonAccount` |
| 71 | Split map "same hour" | built | `Ep02-Map-SameHour` (+ `Ep02-Tags-C3C4`, `Ep02-Tags-AvalancheTime` if needed separately) |
| 72 | AI_LINE_C3C4 use 2 | prompt | |
| 73 | AI_SLOPE_RELEASE | prompt | |
| 74 | More than 13 swept · 12–14 injured | built | `Ep02-Tags-Swept`; script also has "Gabriel Tarso and his Sherpa, Dawa": `Ep02-LowerThird-Tarso` |
| 75 | "15 days" | built | `Ep02-Punch-15Days` |
| 76 | Anup Rai card | built | `Ep02-Card-AnupRai` |
| 77 | "the smiling Buddha" | built | `Ep02-Punch-SmilingBuddha` |
| 78 | AI_HELI_CLOUD | prompt | |
| 79 | Kantipur news card | built | `Ep02-News-Kantipur` (rebuilt text, no masthead; Nepali reader still to check S61) |
| 80 | $345 a month | built | `Ep02-Stat-345` |
| 81 | Split map returns + "Lost in the press" | built | `Ep02-Map-SameHour-Return`, `Ep02-Punch-LostInPress` |
| 82 | Mid-roll 3 card | built | `Ep02-Text-WhySki` |
| 83 | Lens 2 title + label | built | `Ep02-Lens2-Title` |
| 84 | Experience vs death chart | built | `Ep02-Lens2-Experience` (qualitative, no unspoken numbers) |
| 85 | "deeper into harder objectives" | built | `Ep02-Punch-HarderObjectives` |
| 86 | Loads packed, hands only | film | own_footage.md F2 |
| 87 | AI_FACE_EMPTY use 2 | prompt | |
| 88 | Morrison down / Sherpa team at C4 | built | `Ep02-Route-Search` |
| 89 | First reports did not agree | built | `Ep02-Accounts-FirstReports` |
| 90 | AI_HELI_CLOUD use 2 + pilot names | prompt + built | `Ep02-LowerThird-SearchFlight` (keep off the AI crew figure) |
| 91 | Swayambhunath | film | own_footage.md F3/F4 |
| 92 | Dawa Chhiring Sherpa card | built | `Ep02-Card-DawaChhiring` |
| 93 | 77 of 407 | built | `Ep02-Dots-77of407` |
| 94 | "…my life is broken." | built + film | `Ep02-Punch-LifeBroken` over own_footage.md F7 |
| 95 | Yukta Gurung 1989–2026 | built + film/still | `Ep02-Card-YuktaLater` over F8 or the CC0 Samagaon–Samdo still |
| 96 | Everest North Face "skied 2025" | phase 2 | as row 17 |
| 97 | September 2026 card | built | `Ep02-Card-2026` |
| 98 | AI_SNOW_TENTS use 2 | prompt | |
| 99 | AI_TURNBACK_FOG use 2 | prompt | |
| 100 | "What would you have done?" + comment prompt | built | `Ep02-Text-Question` |
| 101 | Trishuli valley + Subscribe | film | own_footage.md F9 + `Ep02-SubscribeTag` |
| 102 | Memorial names | built | `Ep02-Memorial` over *Manaslu_range.jpg* (see rule problems) |
| 103 | AI_ROPE_BURIED use 2 | prompt | trim candidate (AI time) |
| 104 | WEF last words over AI_RIDGE_DUSK | built + WEF | `Ep02-Punch-FineLine` (keeps the "…" for the removed clause) |
| 105 | AI_RIDGE_DUSK | prompt | |
| 106 | Alternative ending | not built | Blum page still needed in sources.md |

AI clips: all 15 need the creator's Flow/Veo account (no API key or generator in the repo); prompts, reject checklist and
the upload/decode check are in `../flow/prompts.md`.

## Problems found in shots.md (and what was done)

1. **Names over AI figures (playbook §4)**, rows 39, 52, 90: the Sherpa team's names over AI_SKI_RACE, the four fixers
   over darkened AI_FIXERS_CLIMB, the pilot/search leader over AI_HELI_CLOUD (crew figure). Built on plain ink/mono
   grounds instead; in the edit, never lay them over a frame with an AI figure.
2. **Row 27 links two people the script keeps apart:** "started as a porter" comes from S48 (the Yukta Gurung who died in
   2026); the card is the 2022 rope-fixing leader (S3). The script says no source links the two. Left off the card.
3. **Row 102 memorial background:** the Commons crop *Manaslu - Thulagi Chuli - Ngadi Chuli.jpg* is only 947 px, and its
   original (*Manaslu_from_Timang.jpg*) shows two people, which would read as the named dead. Built over the spare
   *Manaslu_range.jpg* (Samdesherpa, CC BY-SA 4.0, no people). Creator to approve; add it to the pinned-comment credits.
4. **Two C4 heights on screen:** row 33 uses 7,500 m (S2, HDB); the script's on-screen tag uses C4 7,450 m (S61). Pick
   one (or show "~7,450–7,500 m"); both are parameters.
5. **shots.md is still on v4 in places:** the v5.2 script has on-screen "Gabriel Tarso and his Sherpa, Dawa" and
   "C3 6,800 m → C4 7,450 m" with no shots row (built: `Ep02-LowerThird-Tarso`, `Ep02-Tags-C3C4`); row 10 quotes
   "the headlines missed" but v5 says "barely mentioned"; row 90 lacks "search leader" (built from the script).
6. **AI time** ~2:25–2:30 against the ~2 min guide; rows 41 and 103 are the trims if wanted.
7. **AI_SPECK vs AI_FACE_EMPTY:** two separate plates (one plate in three placements would break "≤2 uses"). The
   overlay goes on AI_SPECK only; never in thumbnail, Shorts or end screen.
8. **Rows 66 and 68** put long Morrison quotes on screen (typed, on black). The playbook prefers 2–5-word punchlines;
   shots.md makes the climax an exception. Creator to confirm.
9. **Row 95 "CC0 Unsplash":** fine only via the Commons copy (CC0); the Samagaon–Samdo still is a high valley, not
   "Gorkha hills": no place caption, or "Gorkha district".
10. **Climber Summit 2021 (row 22):** credit as CC BY-SA 3.0 (camptocamp source), not CC BY 3.0.
11. **Row 23** (2016 360° video): CC BY to be re-confirmed on the channel before download.
12. **Terrain DEM licence:** Copernicus GLO-30 is free with attribution but not a CC licence (style.md). Creator to OK.
13. Not a rule break, but needs approval: the title-card subtitle and every short on-screen label written here
    ("where most stopped", "Seen from base camp", "Then a two-year break", "the broken slope") are new wording
    (CLAUDE.md: the creator approves wording).

## Phase 2

Lhotse / Everest North Face maps (rows 14, 17, 62, 96) and the Gorkha pin (27) on the same terrain pipeline; the rope
line on the summit photo (30); an Ep02 episode cut that embeds these compositions and reads times from the narration
markers; ProRes/WebM alpha renders of the overlays for the editor; thumbnails.

## Review fixes (5 Nov 2026, main-session review of the look sheet)

- **Quotes = 2–5-word verbatim punchlines (playbook §1), all Ep02 cards audited:** `Ep02-Text-SweptOff` → "swept off
  her feet"; `Ep02-Quote-HerPost` → "we ended our summit bid"; `Ep02-Quote-Homesick` → "hopelessly homesick";
  `Ep02-Quote-Transitioned` → "from climbing to skiing"; `Ep02-Quote-SkiedFirst` → "Hilaree followed…";
  `Ep02-Punch-FineLine` → "a very fine line…"; `Ep02-WEF-Ropes` → "all by yourself"; `Ep02-News-Kantipur` keeps only
  "Anup is unconscious." (the "weather clears" line is narrated). Full lines stay in the narration.
  One exception left for the creator: `Ep02-WEF-Hkakabo` "never wished that we hadn't tried" is 6 words (any shorter
  cut changes her meaning).
- `Ep02-Lens1-Signs`: "3 to 4 more danger signs" (script v5.2).
- Ridge diagrams: small "not to scale" tag bottom-right (all four modes).
- **C4 height:** one value only. "C4 7,450 m" (S61) appears only on the C3→C4 slope tag (`Ep02-Tags-C3C4`); the camp
  ladder and the altimeter show Camp 4 with no number. Problem 4 above is resolved.
- Split-map hedge tag is 34 px (≥30); checked legible at a 640 px phone downscale.
- shots.md synced to v5.2 (rows 10, 33, 34, 37, 63, 65, 66, 68, 74, 79, 90) and "not to scale" added to rows 21, 54, 61.
  Problem 5 resolved.
- **AI time:** rows 41 (AI_BC_MIST use 2), 87 (AI_FACE_EMPTY use 2) and 103 (AI_ROPE_BURIED memorial use) dropped:
  21 placements, ~2:05–2:10 on screen. shots.md and `../flow/prompts.md` updated. Problem 6 resolved.
