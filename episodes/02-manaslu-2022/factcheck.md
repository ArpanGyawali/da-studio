# Fact-check: Manaslu 2022: she said no, then went back

Checked: `script.md` draft v5 as committed in d182eb1. That covers cold open Option A in full, the promise line, beats 2–7, both lens breaks, the subscribe and next-episode lines, the memorial, and every on-screen tag, punchline and name card. Options B and C were checked briefly. `shots.md` was checked for captions, licences and AI disclosure.

Method: every claim was checked against a freshly opened copy of its source on 5 Nov 2026. The dossier was not used as evidence.
- **HDB:** live Himalayan Database POST queries.
  - `seasdead.php`: Autumn 2022 season deaths (S1).
  - `getexprecrd.php`: MANA-223-17 (S2), MANA-223-01 (S3), MANA-223-33 (S4) and EVER-221-26.
  - `getmbrrecrd.php`: Anup Rai's member record on EVER-221-26. This is the HDB form itself, not the S67 mirror.
- **Web pages:** 50 pages fetched with curl and read as text: S8–S14, S16–S18, S20, S21, S23–S25, S27, S28, S30–S42, S47–S53, S59–S63, S66–S73 and the Context.news original of S38.
- **L1:** the archived McCammon 2004 PDF, read with pdftotext.
- **L2:** Westhoff 2012, full text and metadata from PubMed (PMC3374484, doi:10.1136/bmj.e3782).
- **WEF clips:** faster-whisper small.en was re-run with word timestamps on the ranges 0:20–0:33, 3:08–3:23, 9:15–9:35, 12:53–13:10 and 14:13–14:45 of `punim0406/da_media/ep02/wef_hilaree_failure.webm`.

Calibration, per the creator: narrative framing, scene-setting and paraphrase that fit the record are marked ✅ and not flagged. ❌ is reserved for quoted words that differ from the source, wrong numbers, dates, times or names, claims that contradict a source, and invented events.

## Summary

| Mark | Count |
| --- | --- |
| ✅ supported (incl. narrative consistent with the record) | 160 (appendix entries; some bundle closely related facts) |
| ⚠️ disputed / needs action | 9 (8 already hedged correctly, no change; 1 needs action: WEF clip in/out points) |
| ❌ unsupported / wrong | 3 |
| 🩺 medical wording that reads like advice | 0 (no medical content in this episode) |

`[VERIFY]` markers are still in `script.md`: every WEF clip "by ear", the Sherpa-team spellings, L145 (the second-push date) and the alternative ending. Four of the script's VERIFY items are now closed by this check (see the last section).

**Verdict: NOT ready to record.** Three ❌ items need a one-line fix each, and the WEF clips still need the creator's ear check. None of the ❌ items is a blame or sensitivity problem. The script is in good shape: every number, date and name traced to its source, and every quote except one (#1) matched word for word.

## The items that matter

| # | Script line (short quote) | Mark | Problem | Evidence (source ID + verbatim) | Suggested fix (exact wording) |
| --- | --- | --- | --- | --- | --- |
| 1 | L132 "I haven't felt as sure-footed on Manaslu as I have on past **adventures**." | ❌ quote | The word inside the quotation marks is wrong. All four outlets that quote her post have the singular "adventure", followed by "into the thin atmosphere of the high Himalaya". The script's version ends where the sentence does not. This closes the script's own `[VERIFY "adventure" / "adventures"]`. | S12: "I haven't felt as sure-footed on Manaslu as I have on past adventure into the thin atmosphere of the high Himalaya." S31 has the same words. S33: "…as I have on past adventure into the thin atmosphere of the high Himalaya." S59: "…past adventure into the thin atmosphere of the high Himalay[a]" | She wrote: "I haven't felt as sure-footed on Manaslu as I have on past adventure into the thin atmosphere of the high Himalaya." (Keep "adventure" exactly as she wrote it. If the creator wants it shorter: She wrote that she hadn't felt "as sure-footed on Manaslu" as on past trips.) |
| 2 | L232 "Morrison is the only one who saw it." (also shots row 70 overlay "Morrison: the only witness") | ❌ contradicts sources | S32, the cited source, does not say this. It says eyewitnesses were lacking. The first report (S18) cites "eyewitnesses", and the operator based his account on "the description of her guides" (S24). A viewer can easily show that others claimed to have seen it. | S32: "Learning what happened to Nelson has been made more challenging by the lack of eyewitnesses". S18: "Nelson fell down around 25 metres into vertical crevasse and had gone missing, eyewitnesses said." S24: "Based on the description of her guides, she fell off towards the other side of the peak." | "Only Morrison has given a full first-hand account. (S2, S32)" Keep "And the first reports will not agree with him." Change shots row 70 overlay to "Morrison's account". |
| 3 | L138–139 "Over the next three days, the forecast changes. A weather forecaster says the upper mountain is 'finally drying out.'" | ❌ date | The quote is placed after her 22 Sep turnaround, as a reason for going back up, but S9 is dated **21 Sep**. Tomer said it the day *before* she turned back. No opened source describes a forecast change between 22 and 26 Sep. The nearest support is S11 (26 Sep): teams were moving up "to be in position for summit bids around September 27 and 28". This line carries a FIX comment, and the fix is not supported as written. | S9 (21 Sep 2022): "He told me this morning that, Manaslu is finally drying out after two weeks of heavy snow and rain." S11: "while several teams were climbing higher to be in position for summit bids around September 27 and 28." | "A weather forecaster had already said the upper mountain was 'finally drying out.' (S9) Now the teams around her were getting ready for a summit window. (S11)" |
| W1 | WEF clip in/out points (L43, L91, L213, L350, L353) | ⚠️ needs action (edit) | All words match the transcript. The script's whole-second timecodes do not match the words, though. One clip cuts its own last line. Word-level re-run times (s → mm:ss): **Alternative ending 14:34–14:42**: "then the wind blows your footprints away" runs 14:41.9–14:44.9, so the stated clip **loses the final line**. **09:21–09:31**: starts with "which seems crazy, but" (9:21.7–9:22.9), before the script's "…there are ropes". **12:59–13:07**: "tried." ends at 13:07.2, so a hard 13:07 out clips it. **00:24–00:29**: "death," ends at 0:28.9 and "but" starts at 0:29.1, which is very tight. **14:18–14:28**: OK. | Re-run (small.en, word_timestamps): "[875.98] You never conquer a mountain. [878.30] You just stand on the top a few moments. [881.92] Then the wind blows your footprints away. [884.94]"; "[561.74] which seems crazy, but [562.90] there are ropes the entire way… You can do it all by yourself. [569.64]"; "[779.72] It was pretty much the closest I'd ever come to quitting climbing, yet somehow I never wished that we hadn't tried. [787.22]"; "[857.88] There's a very, very, very fine line, [860.24] like a paper screen or even a cell membrane, [863.80] between life and death, success and failure, risk and complacency. [867.94]"; "Failure … life or death, [28.92] [29.14] but" | Suggested cut points (check by ear): cold open **00:24.8–00:29.05**. Setup **12:59.6–13:07.6**. DP2 **09:22.85–09:29.9**. Close **14:17.8–14:20.2 + 14:23.7–14:28.2** (the crossfade replaces 14:20.2–14:23.7). Alternative ending **14:35.9–14:45.2**. The words themselves match: no wording change. |

## Already hedged correctly (⚠️, no change)

- **Summit time** 10:42 (Morrison, S2; the HDB field gives 10:42) vs 11:30 (operator, S24, S25, S31). On screen at L193.
- **Avalanche time** about 11:30 (S12, S23) vs police "about 8 in the morning" (S62: "बिहान ८ बजेतिर") vs SST "this afternoon" (S11) and "दिउँसो" (S61). Hedged at L245–246.
- **True-summit height** 6–7 m (S14, S16, S17) vs 3–6 m (S53: "only three to six meters higher") vs 2–6 m (S39). Tag at L104.
- **Permits** 404 (S8, S16, S23, S31) vs 407 at season end (S37). Tag at L108.
- **Anup Rai's age** 34 (S1, S12, S20, S30) vs 33 (S38; also the HDB EVER-221-26 member record at May 2022). Tag at L256.
- **Cause of the fall**: crevasse (S14, S18) / ski "skidded off" (S24) / small avalanche (S2). Told as "the first reports did not agree" at L299.
- **Fall distance** "over 5000′" (S12 and S33 quote Morrison with the foot mark). It is attributed: "He wrote that…". S71's "6,000 feet" and the operator's "3,000-meter free fall" (S24) are not used.
- **"Probably within about an hour"** (L272). This rests on the most common times. The tags carry the spread.

## Optional polish (not errors; creator's call)

1. **L310 Lalita Rai.** Keep the source's ellipsis: "I don't have any income… my life is broken." S38 and the Context.news original read: "I don't have any income … my life is broken, I am not able to think any more". The meaning is unchanged, so this is punctuation only. This closes the `[VERIFY]`.
2. **L192 "Their operator later gave the time as 11:30."** Strictly, the operator spoke first (S24, 26 Sep, 21:34) and Morrison's 10:42 came on 28 Sep. Drop "later": "Their operator gave the time as 11:30."
3. **L211 "Four years earlier, on Lhotse, she said:"** She said it in an interview after the descent (S70, 12 Oct 2018). Suggested: "Four years earlier, after skiing Lhotse, she said:"
4. **L212 / WEF 09:22 clip.** In the talk she is speaking about **Everest** ("it's such a well trodden path at Mount Everest, which seems crazy, but there are ropes the entire way"). For honesty: "That same year, she spoke about what the fixed ropes on Everest take away from a climber."
5. **L330–332 close: "Put yourself at Camp 3 on the twenty-sixth… Fresh ropes are fixed to the top."** No source says where she slept on 25 Sep. Her Sherpa team was at Camp 4 afterwards (S18, S24). The fresh ropes were laid on the morning of the 26th (S3), after anyone leaving Camp 3 would have set off. It works as a hypothetical. To make it airtight: "Put yourself at Camp 3, four days after you turned back… A rope runs to the top."
6. **L298 "their Sherpa team radioed the news from Camp 4".** S34 says three Sherpa guides radioed the operator, and S24 says they were later "stuck at Camp IV". The radio call itself came about 15 minutes after the summit (S24), probably not from Camp 4. Suggested: "while their Sherpa team radioed the news, then waited at Camp 4, stuck above the broken slope."
7. **L187 "keeps his whole team in their tents".** S31 says the team "decided to stay in Camp III" and then "worked all day with rescues". Suggested: "keeps his team at Camp 3".
8. **L289 "The researchers' best guess is that…"** L2 offers it as one example ("such as the choice of objectives of progressively increasing difficulty"), not as a best guess. Suggested: "The researchers suggest one reason: as climbers learn, they may choose harder goals."
9. **L160–163 Lens 1.** McCammon tested six traps, and familiarity and social facilitation were the two that trained victims relied on most. Victims "exposed their group to" more signs; the paper does not say they "ignored" them. Close enough as written. A tighter version: "On average, they walked into three to four more obvious danger signs than when those things were missing."
10. **L74 promise "within that same hour"** states the timing flatly, though the avalanche time is disputed (see above). Suggested: "at about the same time". The later tag carries the hedge anyway.
11. **L272 "in two separate slides"** uses Morrison's version as fact. Suggested: "in two separate accidents".
12. **L312 Yukta line.** Add S42 as a source ID: the 2024 broken leg is dated only in S42 ("In 2024… Yukta Gurung was hit by a small avalanche… broke his femur"). S47 gives the quote but not the year.
13. **Option C L67 "Most people think one avalanche killed them both."** The only support is a YouTube-comment lead. Suggested: "Many people online think…"
14. **Idioms a non-native viewer may miss** (CLAUDE.md: simple on-screen English applies to narration too). Suggested plain versions:
    - "made the hard call" (L46, L136) → "made a hard choice"
    - "with something to prove" (L99) → "with a goal to reach"
    - "you don't stop looking up" (L137) → "she kept watching the mountain"
    - "the prize of the season under her boots" (L199) → "she is standing on the top everyone came for"
    - "two metal edges" (L216) → "her skis"
    - "pulls on all of us" (L167) → "pushes all of us"
    - "the line of 'too much' keeps moving" (L293) → "people keep moving their idea of 'too much'"
    - "clicked into her skis" (L52, L209) → "put on her skis"
15. **Kantipur translation (L265).** The original is impersonal: "मौसम सफा हुनेबित्तिकै घाइतेहरुलाई उद्धार गर्ने तयारी भइरहेको छ" = "Preparations are under way to rescue the injured as soon as the weather clears." The script's "We are preparing…" is a fair translation. Use the passive if the creator wants to be literal. The other lines are exact: "घाइतेहरुलाई उद्धारको खाँचो छ । अनुप बेहोस छन् । तीनवटा हेलिकप्टर मनास्लु हिमालको आधार शिविर आसपासमा छन् ।" = "The injured need rescue. Anup is unconscious. Three helicopters are around Manaslu base camp."
16. **shots.md is still on v4 wording.** These rows should be synced to v5:
    - row 64: "Today, the ropes are right here. Brand new."
    - row 99: "You can go back up. Or you can go home."
    - row 100: comment card "Go back up, or go home?"
    - v5 script L339 reads "Walk away, or go back up?"

## Sensitivity and rules

- **Blame.** No blame is stated as fact. Lens 2 is framed as the viewers' question and answered with data. The rescue-delay claim is attributed to the *Everest Chronicle* and labelled "a newspaper's report, not an official finding" (L268–269; S25). Furtenbach's criticism is not used. Morrison is quoted only from his own statement.
- **Downclimbing.** No line says that the ropes would have saved her. DP2 presents two options. "Trading a lifeline for two metal edges" (L216) comes closest, but it describes the choice, not the outcome. It is acceptable as written; see the idiom note above.
- **Yukta identity.** It is not asserted. L250–253 call him "an icefall doctor named Yukta Gurung" (S14 verbatim: "Icefall doctor Yukta Gurung, who is at the base camp"), and the on-screen note forbids linking him to the fixing leader. L312 states the Morrison/Broad Peak facts on their own. S3 (roster "Pur Bahadur (Yukta) Gurung (S), Laprak-3, Gorkha") and S47 ("Pur Bahadur Gurung, known as Yukta… Born in Laprak") match on name, nickname and village, so L111 and L312 are clearly the same man. Only the S14 link stays unproven.
- **Names.** These are spelled consistently and match their sources: Hilaree Nelson, Jim Morrison, Pur Bahadur "Yukta" Gurung, Pam Dorjee / Karma Gelje / Pasang Nima / Dawa Chettar (Elite's spellings in S3; the HDB roster spells "Pam Dorje", "Karma Gyaljen", "Dachhetar"), Kristin Harila, Dave Watson, Gabriel Tarso, Anup Rai, Lalita Rai, Jost Kobusch, Surendra Paudel (Simrik's spelling; S15 has "Poudel"), Mingma Tenzi Sherpa, Dawa Chhiring Sherpa, Dhruba Jyoti Guha, Fursemba Sherpa (S50; S51 spells "Phursemba") and Nirmal Purja.
  - S27 spells the leader "Phur Bahadur". The script's "Pur Bahadur" follows the HDB roster and S47.
  - Sherpa-team spellings follow her post as quoted in S66. HDB S2 has "Ila Nuru", "Palden Namgye/Namgyal" and "Pema". This stays creator-by-hand.
- **Recovery.** It is not described: "They found her." (L301) only. No injury detail. 2026 victims are named without detail of how they were found.
- **AI disclosure (shots.md).** The disclosure note is at the top. Every `AI_*` row is marked "Yes", AI_SPECK is marked "Reconstruction" and used once, and a composite is recommended. The 15 clips / 24 placements / about 2:30 are within the CLAUDE.md guide (about 15 clips, each at most twice, about 2 min as a guide, not a cap). AI_SUMMIT_CREST (two figures on the top under "she stood on the true summit") and AI_SKI_RACE will be read as the real people: keep them tiny, faceless and in plain suits, as the prompts already say.
- **Memoir/film rule.** Respected. No film detail is used, and no memoir quotes appear.
- **Second perspective.** It is genuinely present:
  - the fixers' scene (four names spoken, L182);
  - Yukta Gurung's "15 days" explanation (L252);
  - the Anup Rai scene, with Kobusch, Kantipur, his pay and "Lost in the press";
  - Lalita Rai in her own words;
  - her Sherpa team named in narration (L133);
  - the memorial line for Nepali workers;
  - Lens 2's note that the porters are missing from the data.
- **Medical (🩺 0).** None.
- **Licences (shots.md vs sources.md).** Every still in the shot list has a licence row in sources.md. The corrected captions match the fixes:
  - row 36 "Camp 3, Manaslu (2025)" (EXIF 25 Sep 2025)
  - row 22 "Manaslu, fore-summit area, 2021" (dated 25 Sep 2021, two days before the first autumn true summit since 1976 on 27 Sep 2021; S17)
  - rows 18/47 "Camp 2, Manaslu, 19 September 2022"
  - rows 30/59 "(2025)"

  Gaps:
  - (a) Pexels clips (rows 13, 45) have no licence row in sources.md. Add the clip IDs and "Pexels licence" once they are chosen.
  - (b) Row 95's "CC0 Unsplash" Gorkha still needs its own row if it is not the listed Samagaon–Samdo image.
  - (c) Row 19's Devanagari overlay "Manasa · मनस" is still `[VERIFY Devanagari]`.
  - (d) Row 76 can drop `[VERIFY on HDB]` (closed, see below).

## Appendix: ✅ claims (claim → source, verbatim where useful)

**Cold open A and promise**
- WEF clip "Failure in my line of work can often mean life or death." → WEF (re-run identical; timing W1)
- "Hilaree Nelson, 2018" lower third → WEF talk, published 1 Mar 2018
- 22 Sep, high on Manaslu, she turned back → S31 ("failed summit attempt on Thursday… between Camp III and Camp IV"), S34
- "too dangerous" in her words → S12 ("too dangerous to move from C3 to C4")
- Four days later, the same slope → S2 (summit 26 Sep via the C3–C4 route)
- 10:42, by her partner's account, true summit → S2 (Morrison: "On September 26th at 10:42 am we reached the true summit"; the HDB fields give 2022-09-26, 10:42, 8163)
- "more than eight thousand metres up" (FIX) → S2 (8,163 m)
- Clicked into her skis → S2 ("We quickly transitioned from climbing to skiing")
- "What changed in four days?" → narrative
- Second slope broke more than a thousand metres below → S1 (Fall 8150 m; Avalanche 7000 m)
- "a life the global headlines barely mentioned" → S12 ("Lost in the press")
- "you will stand where she stood at Camp 3" → narrative, consistent with S31

**Setup**
- Forty-nine → S1 (age 49)
- Telluride, Colorado → S31 ("Nelson lives in Telluride, Colorado")
- Biology, Chamonix, one season, six years → WEF re-run: "I tucked away my biology degree and I moved to Chamonix, France. I was supposed to be there for a season and I ended up living there for six years."
- 2018 first ski descent of Lhotse with Morrison → S70 ("No one had ever skied down Lhotse from its summit… September 30, 2018")
- Lhotse the fourth-highest → S70 ("the 4th highest mountain in the world")
- Summits half, failure the other half → narrative, consistent with S40, S41
- Papsura 2013 → S40 ("She had failed to make the summit in 2013")
- Hkakabo Razi 2014 → S40 ("The team failed to reach the summit")
- Mount Tyree 2020 → S40 ("was thwarted in its attempt to summit Tyree")
- Two-year break after a run of failures → S41 ("série noire… Elle déchausse pendant deux ans")
- Hkakabo Razi, a remote peak in Myanmar → S40 ("an isolated peak in Myanmar")
- WEF clip "closest I'd ever come to quitting climbing… never wished that we hadn't tried" → WEF (re-run identical; context is the Myanmar trip)
- Biggest plan: Everest North Face in 2023 → S42 ("preparing for a 2023 attempt on Everest via the Hornbein Couloir")
- Manaslu came first → S24, S42

**Re-hook and the true summit**
- Others came with something to prove → S16 ("the new thrill of making a 'true summit'")
- "Mountain of the Spirit" → S73 ("translates as 'Mountain of the Spirit'")
- Avalanches cause nearly half of all deaths (spoken and card) → S72 ("avalanches accounting for nearly half of all deaths on the mountain")
- Thin ridge; most stopped lower → S17 ("sharp knife ridge… climbers normally go up to the fore-summit"), S32, S53
- 6–7 m higher → S14, S16 ("6-7 metres higher than the fore-summit")
- Room for about two → S21 ("can accommodate only two persons at a time")
- Autumn: nobody after 1976 until September 2021, 45 years → S16 (last autumn true summit 12 Oct 1976; "September 27 last year… for the first time in 45 years"), S17
- October 2021 HDB rule, from 2022 only the true summit → S39 (15 Oct 2021: "Only from next year…")
- HDB the main record → S39; L2 ("the definitive record of mountaineering in the Nepalese Himalayas")
- Record 404 permits vs 171 the year before → S16 ("a record 404"; "Last autumn… 171 climbers")
- Eight rope fixers → S3 ("A team of 8 Sherpas from Elite Expeditions"). S27 says "seven-member team" reached the top; the script does not say all eight summited.
- Led by Pur Bahadur Gurung, known as Yukta, from Laprak in Gorkha → S3 ("Phur Bahadur Gurung (Fixing Team Leader)"; roster "Pur Bahadur (Yukta) Gurung (S), Laprak-3, Gorkha")
- 15 Sep, 8:28 pm, true summit → S3 (HDB fields: 2022-09-15, 20:28; "TrueSmt(15,26/09)"), S27
- "terrible weather and waist-deep snow" → S27 (Purja, verbatim)
- A rope all the way to the top → S3 ("fixing ropes to the top")

**DP1 and Lens 1**
- Up to three feet of new snow by 20 Sep → S8 (20 Sep: "Up to three feet of fresh snow recently fell on the upper mountain")
- About 120 turned back on 21 Sep → S9 ("120 people turned back due to avalanche conditions today, September 21")
- Harila's team, true summit, 22 Sep, after 19 hours → S10 (22 Sep summit, "a few pushed on… to reach the true summit"), S11 (Harila: "After 19 hours, we finally reached the summit")
- Same day, Nelson and Morrison between C3 and C4; they stopped → S31
- Post the next day, from base camp; quote "Yesterday we ended our summit bid…" → S12 (verbatim), S31 (posted Friday), S33 ("We got back to BC")
- Morrison: "the mountain said no" (four words) → S66 (verbatim)
- Raced with their Sherpa team, as named in her post → S66 ("racing with Palden Namgye, Sherpa Yulha Nurbu and Pemba Sharwa"); FIX supported
- Soaking wet; "Smiling and laughing felt amazing!" → S33 (verbatim)
- Careful veteran, the hard call, alive → narrative
- A fixed rope already to the top → S3
- Another team on top → S10
- She goes back up (FIX) → S2
- No public words about why → S33 ("last Instagram post"), S59, S31
- Restart: by the 26th, most teams had gone to C4 or were there → S31 (Furtenbach: "most other teams left for Camp IV or have already been in Camp IV")
- McCammon, US avalanche researcher, 715 accidents in the US → L1 ("I reviewed 715 recreational accidents that took place in the United States between 1972 and 2003")
- A known slope and other people (familiarity, social facilitation) → L1 p.7
- Best-trained victims, three to four more signs → L1 p.7 ("Victims with advanced avalanche training… exposed their group to, on average, three to four more obvious indicators than when these cues were absent")
- Shortcut works most days; busy slopes can be a little safer → L1 ("most of the time don't result in accidents"; "may in fact be safer than areas where people rarely travel")
- Signs of people everywhere (rope, team on top, crowd) → S3, S10, S31
- "None of this tells us what was in her mind" → narrative, no blame
- Research label "McCammon, 2004 · 715 avalanche accidents" → L1

**The turn (26 Sep)**
- Fixers climb again; four go back up → S3 (Elite FB: "This morning our fixing team… has re-summited Manaslu")
- Quote: the snow "had buried the rope and made it dangerous" → S3 (verbatim: "it had buried the rope and made it dangerous")
- Four names, each "Sherpa" → S3 ("Pam Dorjee Sherpa, Karma Gelje Sherpa, Pasang Nima Sherpa and Dawa Chettar Sherpa")
- One line up, one line down → S3 ("two way rope: one to go up and one to go down")
- People who know the ropes best rebuilding them → narrative
- One guide keeps his team at Camp 3; Dave Watson, Furtenbach → S31 (see optional #7)
- Nelson and Morrison keep climbing with their Sherpa team → S2, S24 ("with support of three Sherpa guides")
- 10:42 by Morrison / 11:30 operator → S2, S24 (see optional #2 on "later")
- "tough conditions", cold, wind → S2 ("in tough conditions… in cold and wind")
- Ballinger: "a knife-edge corniced ridge with 8,000 feet of air below" → S32 (verbatim; "experienced guide" fits: first ski descent of Manaslu, 2011)
- Prize of the season → narrative

**DP2 and the fall**
- Two ways down (ropes vs skis from the top) → narrative, consistent with S3 (fresh two-way rope) and S2
- Skiing from the top was the point → S14 ("planned to ski down the sharp knife ridge"), S31
- Lhotse: "We put our skis on right on the summit. I was really nervous" → S70 (verbatim, truncated at a full stop)
- WEF clip on ropes → WEF (words identical; context Everest, optional #4; timing W1)
- Ropes freshly laid that morning → S3
- "Unclipping… two metal edges" (FIX dropping 8,000 ft) → narrative; FIX fine
- Morrison quote "We quickly transitioned…" → S2 (verbatim)
- "I skied first and after a few turns Hilaree followed…" → S2 (verbatim)
- She triggered a small avalanche as she followed → S2 ("Hilaree followed and started a small avalanche"), S60 ("a small avalanche that was triggered as she followed him down")
- "She was swept off her feet and carried down a narrow snow slope down the south side… of the mountain." → S2 (verbatim; the ellipsis replaces "(opposite from climbing route)")
- Over five thousand feet, as he wrote → S12, S33 ("over 5000′")
- She does not survive → S1
- First reports will not agree → S14, S18, S24 vs S2

**The same hour**
- About the same time, more than 1,000 m below → S1 (7000 m vs 8150 m), S23
- C3–C4, Sherpas and climbers carrying loads; card C3 6,800 m → C4 7,450 m → S61 ("६ हजार ८ सय मिटर… तेस्रो शिविरदेखि ७ हजार ४ सय ५० मिटर… चौथो शिविरमा बन्दोबस्तीका सामग्री ओसार्ने क्रममा"), S12
- Time hedge (11:30 / police 8 am / afternoon) → S23, S62, S11
- More than thirteen swept → S11 (SST: "More than 13 climbers (including Sherpas) were swept")
- Climbers dig; Tarso digs out his Sherpa, Dawa → S28 ("unburied his Sherpa guide Dawa"), S66 (Purja: "They dug out the climbers who were buried")
- KP at base camp: icefall doctor Yukta Gurung → S14
- Quote "It had snowed unceasingly for 15 days… the piled-up snow ultimately gave way" → S14 (verbatim; truncated before "triggering the avalanche")
- Punchline "15 days", attribution "Kathmandu Post, 27 Sep 2022" → S14
- Anup Rai, 34, Sankhuwasabha, eastern Nepal → S1, S20 ("34-year-old Anup Rai of Sankhuwasabha"), S12
- That May, Everest for the fourth time → **HDB form**, EVER-221-26 member record: "Anup Rai… H-A Worker… 2022-05-13… Member Notes: 4th ascent of Everest… Necrology: (1988-2022) Died 26 Sept 2022 on Manaslu due to avalanche"; residence "Yaphu-8, Maklu-Barun" (Makalu-Barun is in Sankhuwasabha)
- Kobusch: "We called him 'the smiling Buddha'… because nothing could make him sad." → S30 (verbatim; the ellipsis replaces "wrote Kobusch")
- Three helicopters around base camp → S61 ("तीनवटा हेलिकप्टर मनास्लु हिमालको आधार शिविर आसपासमा छन्")
- Weather will not clear → S61 (Aryal: "हिउँ परिरहेको छ")
- One helicopter tries to land at base camp, cannot → S63 ("कैलाश एयरको हेलिकप्टर… बेसक्याम्पमा ल्याण्ड गर्न सकिरहेको छैन")
- Kantipur 4:32 pm → S61 (page metadata: "2022-09-26 16:32:01")
- "the man who runs his company" → S61 (Rishiram Bhandari, "प्रबन्ध निर्देशक", Satori)
- "Anup is unconscious." → S61 ("अनुप बेहोस छन्"), translation checked
- "…as soon as the weather clears." → S61 (see optional #15)
- Anup Rai dies on the mountain → S1, S19, S20
- Everest Chronicle: flight permit delay; "died due to lack of timely rescue" → S25 (verbatim), attributed and labelled as not an official finding
- About $345 a month → S38 ("about 45,800 rupees ($345) a month on average")
- Two died that day → S1
- Arnette: "Lost in the press is the death of 34-year-old Anup Rai." → S12 (verbatim)

**Lens 2**
- She was one of the best → narrative
- Researchers in the United States → L2 (Westhoff, Madigan Healthcare System, Tacoma WA, per PubMed metadata)
- Almost 24,000 climbers, 40 years, the Himalayan Database → L2 ("23 995 unique climbers"; 1970 to spring 2010)
- Experience helped reach the top → L2 Table 4 (26.7% first climb → 50.2% tenth onward)
- "no more and no less likely to die" → L2 Discussion (verbatim: "A veteran of many climbs was, on average, no more or no less likely to die on a climb than a mountaineer on a first expedition")
- Harder goals → L2 (see optional #8)
- Nelson 2019: "allowed me to push myself deeper into adventures and deeper into harder objectives" → S69 (verbatim; "it" = the skill to control fear)
- Hired high-altitude workers left out → L2 ("Another 7052 climbs by high altitude porters were excluded"; "These findings do not apply to high altitude porters")
- Label "Westhoff et al., BMJ 2012 · Himalayan Database" → L2

**The search**
- Morrison could not go down the face; quote → S2 (verbatim, with an added comma, truncated before "and live my life with her")
- He skied to base camp → S24 ("He made it to the base camp at 4 pm"), S34
- Sherpa team stuck at C4 above the broken slope → S24 ("stuck at Camp IV after a deadly avalanche occurred right below them"), S18 (see optional #6)
- Crevasse / "skidded off" / small avalanche → S14, S18 / S24 (verbatim "her ski blade skidded off") / S2
- 28 Sep: pilot, Morrison, Sherpa search team; they found her → S2 ("Today with the help of @capt_surendra… we were able to land at 22,000 feet… I found her body"), S36 ("Capt. Surendra Paudel flew… on 28th September 2022 with ground search leader Mingma Tenzi Sherpa and Sherpa Team")
- Cremated at Swayambhunath, Kathmandu → S30 ("cremated today in a Buddhist ceremony at Swayambhunath temple")

**What changed**
- 2 Oct, Dawa Chhiring Sherpa, between C1 and C2 → S1 (Oct 02, Avalanche 6000 m), S30 ("between Camp 1 and Camp 2"), S13 ("descending from Camp 2 to Camp 1")
- 407 foreign permit holders, 77 reached the top → S37 ("407 foreigners acquired permission… but only 77 made it")
- Lalita Rai to the Thomson Reuters Foundation, months later → S38 (Feb 2023; photo dated 16 Dec 2022) (see optional #1)
- Yukta joined Morrison's Everest project → S47 ("briefly left Elite Exped to join… Morrison's ambitious attempt to ski Everest's… Hornbein Couloir"), S71, S75
- Morrison skied the North Face line in 2025 → S42 (15 Oct 2025)
- 2024 avalanche broke his leg → S42 ("In 2024… broke his femur"), S47 ("a broken leg")
- "I thought I was dead. I survived luckily." → S47 (verbatim; continues "It was some miracle.")
- July 2026, Broad Peak, with Purja and eight others, aged 37 → S47 ("July 30… alongside Nirmal Purja and eight other climbers… He was 37"), S49
- Sep 2026: Guha and Fursemba Sherpa died in an avalanche at Camp 3 → S50 ("found dead inside a tent at Camp III… buried"), S52 ("died in a slab avalanche in their tent at Camp 3")
- Outfitters closed the season; 493 went home → S52 ("outfitters to abruptly cancel the season… the record 493 foreign climbers"), S50 ("493 permits")
- 2022 season went on → S28 ("The summit push, it seems, is far from over"), S13 (summits reported after 2 Oct)

**Close, next episode, memorial**
- She knew how to walk away; had done it for years (FIX) → S40, S41
- Did it on 22 Sep → S12, S31
- Paraphrase "if you don't go up for the right reasons, the dangers multiply" → S41 ("Si on ne se lance pas pour les bonnes raisons, les dangers sont multipliés.")
- Four days ago, too dangerous → S12
- Forecast better (FIX), fresh ropes, almost every team climbing → S9, S11, S3, S31 (see optional #5; note S23: "There hasn't been a clear weather window yet. Climbers were attempting to summit nonetheless.")
- Three people lost their lives in autumn 2022; names → S1 (three MANA deaths)
- Nepali workers fixed the lines twice in deep snow → S3, S27 (15 Sep "waist-deep snow"; 26 Sep "heavy snow… buried the rope"). S28 says they also re-installed ropes after the avalanche, so "twice" is a minimum.
- Climbers dug others out (FIX) → S28, S66; FIX supported
- Pilots flew in to bring people home → S25, S28, S36
- WEF last words "very fine line… risk and complacency" with the middle clause removed → WEF (re-run identical; the "…" keeps the edit honest)

**On-screen tags and cards (script.md)**
- "Hilaree Nelson, 2018"; punchlines "TOO DANGEROUS", "never wished that we hadn't tried", "You can do it all by yourself.", "8,000 feet of air below", "15 days", "Lost in the press" → as above
- Tags 6–7 m (3–6 m); 404 (407); 10:42 (Morrison) · 11:30 (operator); ~11:30 (8 am / afternoon); 34 (33) → as above
- Name cards Dave Watson / Furtenbach; Gabriel Tarso and Dawa; Capt. Surendra Paudel, Simrik Air · Mingma Tenzi Sherpa → S31, S28, S36

**Title and options**
- Title "She Said It Was Too Dangerous. Then She Went Back." → S12, S2
- Description "Two Disasters, One Hour, One Mountain" → S1, S23 (hedged in the video)
- Option B: six metres, 45 autumns, new rule, record 404, "the mountain broke twice" → S16, S17, S39, S2, S1
- Option C: two died 26 Sep; more than 1,000 m apart; famous American skier; Nepali worker on about $345 a month → S1, S38 (see optional #13 on "Most people think")

**shots.md captions**
- Row 3 attribution "Hilaree Nelson, 23 Sep 2022" → S59 ("posted Friday"), S31
- Row 12 "captain, The North Face athlete team" → S14 ("In 2018, she was named captain of The North Face Athlete Team")
- Row 27 card "started as a porter" → S48, S47 ("found work as helper and porter")
- Row 37 card "hopelessly homesick… constantly shrouded in mist" → S31, S59 (verbatim)
- Row 74 "12–14 injured (reports vary)" → S19 (12), S23 (13), S34 (14)
- Row 79 Kantipur 4:32 pm, Nepali + English → S61
- Row 95 "1989–2026" → S48 (born 1989), S47
- Rows 18, 22, 30, 36, 47, 59 captions match the corrected dates (see Sensitivity, Licences)

## Remaining [VERIFY] list

**Closed by this check (remove the marker once the fix is applied):**
- "adventure" / "adventures" (L132): **"adventure"**, in all four outlets (S12, S31, S33, S59). Apply fix #1.
- The four fixers' "Sherpa" surnames (L181, shots row 52): all four carry "Sherpa" in Elite's text quoted in HDB S3.
- Anup Rai's fourth Everest summit (L257, shots row 76): confirmed on the HDB form itself (EVER-221-26 member record).
- Lalita Rai's exact words and the "…" (L310): S38 and the Context.news original read "I don't have any income … my life is broken, I am not able to think any more". Apply optional #1.
- Kantipur translation (S61): checked by the agent against the Nepali original (optional #15). A Nepali reader's sign-off is still welcome but no longer blocking.

**Agent could not close:**
- The date they left for the second push (L145). No opened source gives it. The narration does not state it, so L145 can move from the script body to production notes. As long as it sits in the script it counts as a `[VERIFY]` left in.
- Yukta Gurung identity (S14 "icefall doctor" vs S3 fixing leader). It is still unproven, but it is not asserted, so this is acceptable as scripted.
- The original text of Nelson's 23 Sep Instagram post (only outlet quotes were opened, and they agree with each other).
- Pexels clip licences (rows 13, 45) and any extra Unsplash still (row 95): not chosen yet, so there is nothing to check.

**Creator must do by hand:**
- Listen to every WEF clip by ear (00:24, 12:59, 09:22, 14:18 + alternative 14:35) and the Chamonix paraphrase (03:12–03:21), using the cut points in W1. The words match the machine transcript, but only the ear check closes the marker.
- Check the Sherpa-team spellings (Palden Namgye, Yulha Nurbu, Pemba Sharwa) against her Instagram post (S66 vs HDB S2).
- Find the Arlene Blum, *Annapurna: A Woman's Place*, page number if the alternative ending is used. Add the book to sources.md.
- Watch the 2x14x8000 360° video (shots row 23) to see which point it shows, and caption it.
- Check the Devanagari overlay "Manasa · मनस" (shots row 19).

## Creator checks closed (5 Nov 2026)
- WEF clips by ear at the W1 cut points: OK.
- Sherpa-team spellings (Palden Namgye, Yulha Nurbu, Pemba Sharwa): correct.
- shots row 19: overlay "मनास्लु · Manaslu".
- shots row 23: the 2016 360° video shows the fore-summit; caption "Where most climbers stopped, 2016".
- Optional items 2–4, 6–13, 16 applied (script v5.2). Idioms kept as the creator wrote them.
- Remaining, not blocking: date of the second push (never stated in narration); Arlene Blum page number (only if the alternative ending is used).

**Verdict: ready to record.**
