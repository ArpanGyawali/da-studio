# Fact-check: episode 04, LANSA 508 / Juliane Koepcke (script draft v5)

27 Nov 2026, fact-check skill (calibration of 5 Nov: hard on quotes, numbers, dates, names, invented events and blame;
lenient on framing). Scope: all 166 spoken lines of `script.md`, its on-screen tags, punchlines and cards, and the
captions and labels in `shots.md`.

## Summary
**Not ready to record.** Three `[VERIFY]` remain (w02, b15, z04) and two lines need a wording fix (s04, b17). All five
need the creator, because each fix changes narration.

| Verdict | Spoken lines | On-screen / shots rows | Total |
| --- | --- | --- | --- |
| OK | 161 | 31 | 192 |
| FIX | 2 (s04, b17) | 1 (shots #95–96) | 3 |
| CUT | 0 | 0 | 0 |
| VERIFY | 3 (w02, b15, z04) | 0 | 3 |

**Safe fixes applied in `script.md`** (each marked `<!-- factcheck -->`):
- a14: `[VERIFY]` removed. S2 was re-opened. The first searcher at the scene: "At least 12 people, perhaps 14, survived,
  some of them for ten days." The spoken "Searchers estimated" plus the tag "a searcher's estimate, in her 1973
  account" is fair: S2 has one searcher and S4 has Newsweek's "as many as 14".
- a17b: `[VERIFY]` removed. New source **S37** added to `sources.md`: Birds of the World, Koepcke's Hermit: "The name
  koepckeae honors Maria Koepcke", citing the original description (Weske & Terborgh 1977, *Condor* 79:143–147).
- b15: source ID corrected from (S1, S2) to (S1). S2, re-read in full, gives no reason except "it was somebody else's".
  A new `[VERIFY]` was added because S1 cannot be re-opened today (see blockers).
- z03 comment: S23 re-read 27 Nov 2026: "von ursprünglich 186 auf über 2.400 Hektar (24 km²)" (the page also says
  "ca. 2.400 Hektar"). "More than 2,400 hectares" stands.

**Access limits today (no TLS or fetch bypass used):** nonesuchexpeditions.com (S1, bad certificate),
web.archive.org, bbc.co.uk/bbc.com, telegraph.co.uk, theguardian.com and inkl (Guardian copy) all refused, and gob.pe
returned 403/418 (S18 PDF). Here is how each was handled:
- **S1 quotes** (c05, f04, f05, f07, f11b, b14, w09, w11, a03): marked OK on the word-for-word verification in
  `research/gap_search.md` §2 (full text read from the archive copy, 26 Nov). They were not re-opened today.
- **S6 (Telegraph 2012) quotes** (s15, s17, s23): first-pass reading only. They are attributed as her recollection
  and tagged.
- **S7 facts** (sweets, 14 years, 11th day, five men): the orchestrator-verified items in `review_v2_external.md` are
  treated as authoritative.
- **S5 facts:** cross-checked through the NZ Herald rewrite (S26): angels, water goddess, maggots, father the next
  day, mother survived the crash and died several days later. S26 gives no date for 12 Jan; that date stays on S5/S7.
- **S18:** first-pass reading of pp. 14–17. The one survivor and the maintenance cause are consistent with search
  results.

## Blockers (creator decisions)
| ID | Claim | Source | Verdict | Note / proposal |
| --- | --- | --- | --- | --- |
| w02 | "She said later that they rarely came to that camp." | S6 only | VERIFY | No second source: S1, S2, S10, S30, S32 and S15 were all checked and none has it, and the Telegraph is still blocked. **Proposal (soften, S2-sourced):** "They keep several huts in this forest, for their hunting trips. This is only one of them." (S2: "kept several huts in the jungle for their expeditions"). The luck is kept, now sourced. Or cut w02: b17 and w14b work without it. |
| b15 | "And she was not sure she could handle it on that river." | S1 only | VERIFY | Not in S2, S5/S26, S10 or S30. The S1 lines the gap sweep verified do not include it either. It also carries title 1's honesty argument. **Options:** (a) the creator or orchestrator checks S1 when the archive copy is reachable; (b) **proposal, S2-sourced:** "And the river ahead is wider, swifter, more dangerous." (S2: "became wider, swifter and more dangerous") gives the risk without stating her doubt; (c) cut b15. |
| z04 | "Around Panguana, she has said, small streams like the ones that led her out now dry up in the dry season." | S7, S16 | VERIFY | S16 re-opened. Her own words: "las quebradas se están secando porque ya no hay la posibilidad de que el bosque acumule la humedad". The **season** detail is the reporter's narration, not her words: in the 1980s the streams had water all year, now they "se secan en el verano". S7 is unreachable. **Proposal (her words only):** "Around Panguana, she has said, small streams like the ones that led her out are drying up. The forest can no longer hold the water." (S16). |
| s04 | "When Juliane was fourteen, her parents built a research station…" | S6, S23 | FIX | S23 and S30 date the founding to 1968 (S30: 30 Aug 1968). She was born 10 Oct 1954 (general knowledge; S6 not re-openable), so she was 13 when it was founded. She may have moved there at 14, but a viewer can check the founding year. **Proposal:** "In 1968, her parents built a research station deep in the rainforest. They called it Panguana." |
| b17 | "She has no way of knowing if anyone will ever come back here." | none | FIX | This contradicts her 1973 account. S2: "Clearly, someone would be back. But when?" and "it might be days, even weeks, before the people came for their boat." **Proposal:** "Someone will come back for this boat. She cannot know when." |
| shots #95–96 (a09–a15) | Stock or satellite aerial with a graphic glint, shown as the wreck site | house rule | FIX | Stock must never read as the real place. In the script (a09 note) this beat is "reconstruction label", but in `shots.md` #96 it is "Label: No". **Fix:** label #96 "Reconstruction", or keep it a pure map graphic. Use the stock aerial only with a Landsat/Sentinel scene of the real area whose licence has been checked (M21 is still "n"). |

## Optional (polish, not blockers)
- l03 "Many froze.": R2 says freezing "was a frequently cited response by witnesses". Fine. A tighter version would be
  "Witnesses often saw people freeze."
- l05 "His conclusion: …": R3 "proposes" the SAS buffer; R2's conclusion is "why survival training works". "His
  argument:" is a touch safer. The content matches R3: a survival response "prepared prior to facing a
  life-threatening event".
- a02 "The next day, she sees her father.": S5/S26 say the day after her rescue. S3 says Cobb flew her to "her waiting
  father", which could be the same day. Placed after a01, "the next day" can read as the day after the flight.
  Alternative: "There, she sees her father again."
- a23 "no official report has been made public": what we can show is that none is online (S19 checked the MTC
  collection only). Safer: "we could not find any official report on Flight 508." The card "not public" would change
  with it.
- a14 "Searchers estimated": S2 has one searcher. "The first searcher to reach the wreck estimated…" is more exact.
- w06 "For a moment, they are afraid." and w06b "They do not come closer.": framing. S2 has one man saying "What have we
  here?" and the men treating her at once. Afraid fits the water-spirit belief, but w06b is near the edge of an
  invented action.
- shots.md #53 still keys "l02–l04" (l04 no longer exists).

## Line-by-line table
| Line | Claim | Source | Verdict | Note |
| --- | --- | --- | --- | --- |
| c01 | Christmas Eve 1971; wakes in the air | S1, S20 | OK | S1 "I woke up and I felt myself flying" (gap sweep); S20 24 Dec 1971; tag "her account, 1972" |
| c02 | 17, belted to her row of seats | S1, S5 | OK | |
| c03 | Graduation ball two nights before | S6 | OK | Ball 22 Dec (S6, first pass). Card "Lima · 22 December 1971" OK |
| c05 | "I saw trees below me, and I thought I was dreaming." | S1 | OK | Verbatim per gap sweep (S1 not re-openable today); punchline "January 1972" = 7 Jan 1972 interview |
| c06–c08, p02–p04 | Framing | — | OK | Narrative, consistent |
| p01 | 92 on board; only one comes home | S20 | OK | S20 re-opened: 92 aboard (86 + 6), 91 killed |
| s01–s02 | German zoologists in Peru; Maria the leading bird expert | S1, S6 | OK | S1 (gap sweep): Peru's leading bird expert |
| s04 | Station built when she was 14 | S6, S23 | **FIX** | See blockers (1968 → age 13) |
| s05–s07 | Year and a half in the forest; father's water rule (paraphrase) | S6, S7, S8 | OK | Rule also in S9 (Boston.com re-opened) and S30; no quotation marks |
| s08–s10 | Mother taught birds; hoatzin near larger rivers | S6, S7 | OK | |
| r01–r03 | ~10 days on; boat with motor; she won't take it | S1, S2 | OK | Day tag matches S2 "the tenth day, as I later reconstructed it" + S7 eleventh |
| s11–s13 | Lima, graduation, mother agreed; only LANSA had seats | S6 | OK | First pass only (S6 blocked); the booking is shown as ordinary, never as fault |
| s15 | "Please don't fly with LANSA. Any other airline, but not LANSA." | S6 | OK | Matches the S6 wording recorded in sources.md ("Please don't fly with Lansa. Any other airline but not Lansa."); comma only; tagged as recollection, 2012 |
| s16 | He had a reason | S18 | OK | |
| s17 | "I think it will be OK." | S6 | OK | First pass |
| s18 | Leaves hours late | S5, S13, S14 | OK | S13 re-opened "con siete horas de retraso"; S14 "casi seis horas": "hours late" covers both |
| s19–s22 | Window near the back; ~15 min before landing; presents, lightning, light on the wing | S1, S5, S6, S7 | OK | S26 (S5 rewrite) "very bright light on the left outer engine"; the wing side is disputed, so "on the wing" is safe |
| s23 | "Now it's all over." | S6, S7 | OK | Tag "remembered in several ways" covers S5 "That is the end, it's all over" (S26 confirms) |
| f01–f02 | Breaks apart in the air; falling in her seat row | S4, S20, S1, S5 | OK | Tag "about 3 km up · estimates vary" |
| f04–f05 | "My eyes were streaming. I suppose because of the speed." / "Everything went dark after that." | S1 | OK | Verbatim per gap sweep ("streaming - I suppose"); dash turned into a full stop, no change of meaning |
| f06–f07 | Wakes "upside down beneath the triple seat, still tied in by my seat belt." | S1 | OK | Verbatim per gap sweep |
| f08 | It is still light | S2 | OK | S2 re-opened: "The rain woke me up. It was still light." Tag for the disagreement present |
| f09–f10 | Collarbone, eye, glasses; mother not there | S7, S1, S10 | OK | |
| f11–f11b | Nobody can fully explain; "a bendy part of a tree" | S1, S9 | OK | S1 verbatim per gap sweep; "fallen down through the vines" is a paraphrase of "tumbled down through the lianas" |
| f12 | "I hadn't left the plane. The plane had left me." | S9 | OK | Boston.com re-opened: "I hadn't left the plane; the plane had left me." Same words; punctuation only |
| d01–d02 | Calls for her mother; wreckage over miles | S1, S10, S2 | OK | S10 "I searched for a full day…"; S2 "scattered over ten miles of jungle" |
| d03 | Knows these frogs and birds | S7, S16 | OK | S16: "las ranas, los pájaros, los insectos… Todo era familiar para mí" |
| d04–d05 | ~50 km from the station; nobody lives here | S6, S7 | OK | Tag "~30 miles / ~50 km" |
| d06–d07 | Night beside the seats; morning, rain stops, Christmas Day | S1 | OK | |
| d08–d11, d13 | The choice; canopy as a roof; mother may be here | S1, S5, S6, S7 | OK | Framing consistent; S11/S30 confirm the canopy hid her |
| d12 | "probably would have stayed" | S10 | OK | Vice re-opened: "…then I probably would have stayed and that would have meant death for both of us." Punchline year 2010 OK |
| d14–d15 | A trickle; she is not the only one alive | S1, S7, S2, S4 | OK | |
| l02 | Leach studied shipwrecks and air crashes, first minutes | R2 | OK | R2 abstract (E-utilities, re-read): "shipwreck and aircraft emergencies"; "initial moments". "First minutes" is close enough |
| l03 | Many froze | R2 | OK | "'freezing' behavior was a frequently cited response by witnesses". See optional |
| d16 | Hardest moment later; she walks beside the water | S1 | OK | Makes no freezing claim about her |
| l05 | A survival plan has to be made before the danger | R3 | OK | R3: SAS as "a temporal buffer, enabling a survival response to be prepared prior to facing a life-threatening event"; "appropriate response, if trained". See optional ("conclusion") |
| l07 | Father had given her a plan; it gave her a direction | S6, S7, R3 | OK | Applied inference; does not say the paper studied her. Label "Research: John Leach, survival psychology (2004–2005)" OK |
| t01 | One sandal, taps the ground; no glasses | S5, S6 | OK | S26 says "one shoe"; S5 per first pass, sandal |
| t02 | Bag of sweets; about thirty; four a day | S7 | OK | Orchestrator-verified (review_v2_external); one account only; tag "her account, 2024" |
| t04 | Trickle joins a bigger stream | S1, S8 | OK | |
| t05–t07 | Day 3 planes; she shouts; not seen | S2, S11 | OK | S2 re-opened: "During the afternoon of the third day, I heard the noise of aircraft. I shouted." |
| t08 | A man on a search plane: "We could see nothing." | S2 | OK | S2 re-opened: one of the hunters "had been in a search plane"; "We could see nothing," he said. Punchline label OK |
| t10–t11 | Day 4 king vultures to another part of the wreck; strangers, not her mother | S5, S6 | OK | S2 has vultures heard on day 3; S5 has following them on day 4: not a conflict. Nothing graphic |
| t12–t13 | Planes less often, then silence | S9, S10 | OK | S9 and S10 re-opened |
| t14 | "not fear, but a boundless feeling of abandonment" | S9 | OK | S9 "not fear but a boundless feeling of abandonment". The added comma is spoken only; punchline matches |
| t15 | To the world, already dead | S30 | OK | S30 re-opened: "Comprendió que estaba muerta para el mundo" |
| h01–h08 | Creek; hoatzin call away from the water; leaving felt wrong; leaves the creek | S5, S6, S7, S9 | OK | First pass (S6); framing lines h01b, h06, h06b are consistent |
| h09–h11 | Reaches a river; swims where deep | S6, S7, S1 | OK | |
| h12 | First air search called off around this time | S15 | OK | S15 re-opened: "Al décimo día ese zumbido de esperanza se detuvo"; "Habían abandonado la búsqueda". Card "First air search: called off" OK |
| u01 | Subscribe | — | OK | No fact |
| b01–b06 | Late afternoon; boat; shelter; outboard; fuel | S1, S2, S5 | OK | S2 re-opened: "Late one afternoon…"; "a boat moored on the riverbank"; "a small outboard motor… and a can of gasoline" |
| b07–b08 | Hardly stand; infected arm with maggots; fast river | S1, S5, S2 | OK | Said once, plainly; S2 "wider, swifter and more dangerous" |
| b09–b10 | Boat, motor, fuel; belongs to someone else | S1, S2 | OK | |
| b11 | Treats the wound with fuel, as her father did for the dog | S1, S5 | OK | Told as history, no advice, no amount (house medical rule met) |
| b12–b13 | Sleeps in the shelter; next morning wants to keep going | S2 | OK | S2 "The next morning I wanted to push on." |
| b14 | "I didn't want to take the boat… it was someone else's." | S1 | OK | Verbatim per gap sweep (S1); S2's variant is "somebody else's" |
| b15 | Not sure she could handle it on that river | S1 | **VERIFY** | See blockers; source ID corrected |
| b16 | Rain keeps her in the shelter | S2 | OK | "because the rain was pouring down, I stayed in the hut" |
| b17 | No way of knowing if anyone will ever come back | — | **FIX** | Contradicts S2; see blockers |
| w03–w04 | Voices through the rain; like angels | S2, S5 | OK | S2 "I heard voices, and three men plunged in from the downpour"; S26 "like hearing the voices of angels" |
| w05 | Very pale, very thin, alone | S2, S5, S7, S32 | OK | Framing; S32 "al verla blanca". Tag "three men (1973) · five (2024)" OK |
| w06–w06b | Afraid; water spirit; do not come closer | S5, S7, S32 | OK | S32 re-opened: "la creyeron la diosa del agua". Belief told respectfully. See optional on w06b |
| w01 | Forest workers who hunt and cut wood on the Shebonya | S1, S2, S7 | OK | S2 "it was the Shebonya"; hunters |
| w02 | They rarely came to that camp | S6 | **VERIFY** | See blockers |
| w07 | They know about the crash and the searchers | S2 | OK | S2 "They knew about the crash." |
| w08–w12 | Rest first; "You'd better get a good sleep here."; "everything they had": cassava flour, sugar, salt; clean the wound | S1, S2 | OK | S1 lines verbatim per gap sweep; S2 confirms the wound care; "cassava flour" translates S1's farinha |
| w13 | Two take her downriver by boat; most of the day to a town | S1, S27 | OK | S27 "guided by two Indian woodcutters"; S1 1.5 h + ~6 h |
| w14, w14b | Framing | S16, S6, S2 | OK | |
| w15 | "If it had happened in the snow, the mountains, the desert or the sea… not possible to survive." | S16 | OK | S16 re-opened: "Si hubiera ocurrido en los nevados, sierra, desierto o en el mar, no habría sido posible sobrevivir". Fair translation, marked "(translated)" |
| a01 | Small plane to the mission base near Pucallpa | S2, S3, S27 | OK | S3 Cobb to fly her to Pucallpa. Name card "pilot: Jerrie Cobb" OK |
| a02–a02b | Sees her father next day; he had not known | S5, S3 | OK | See optional (timing) |
| a03 | "There are, clearly, disadvantages to teaching one's children not to steal." | S1 | OK | Verbatim per gap sweep (S1 starts lower-case "there are"; spoken the same). Said to Asheshov, so "Later, he made a small joke" is fair |
| a18–a19 | 1970 LANSA Electra crash near Cusco; one survived; report blamed poor maintenance | S18 | OK | S18 first pass ("mantenimiento inadecuado de la Compañía LANSA"; copilot the only survivor); consistent with search results. Card "LANSA Electra · Cusco · 1970 · 1 survived · official report: poor maintenance" OK |
| a22 | 1972 LANSA lost its licence | S14 | OK | S14 re-opened: "En 1972, LANSA perdió su licencia para operar." |
| a23 | No official report on 508 made public | S19 | OK | No cause given. See optional wording |
| a04 | She told searchers others had lived | S3, S29 | OK | S3: "Juliane's report that several other passengers had survived the crash" |
| a05–a07 | Pilot asked the men to fly with him; "great fear of airplanes"; they went | S3, S27 | OK | S3 re-opened: "In spite of their great fear of airplanes, he persuaded them to fly with him". Punchline label "FAA Aviation News, 1972" OK. Card "Bob Weninger, Wings of Hope" OK |
| a08–a09 | Showed him their camp; backtracked low; planes had found nothing | S3, S27 | OK | S27 "backtracking the girl's trail at low altitude"; "air search failed to locate" |
| a10 | 5 January, flash of metal | S3 | OK | S3 "Suddenly a flash of metal caught Weninger's eye"; flight log January 5; S27 "5 January" |
| a11 | "just five minutes' flying time" | S27 | OK | S27 verbatim ("…from where she first met her rescuers on the Seboya River"). Label "ICAO Bulletin, 1972" OK |
| a13 | "no sign of life" | S3 | OK | Verbatim |
| a14 | At least 12, perhaps 14 survived the impact | S2, S4 | OK | `[VERIFY]` removed (safe fix); tag OK |
| a15 | They died before anyone reached them | S2, S4 | OK | S2 "some of them for ten days". Implies no blame |
| a24, a16 | Called for her mother; Maria survived the crash, died several days later | S1, S10, S5 | OK | S26 (S5 rewrite) confirms; attributed "Juliane has said" |
| a17 | Found 12 January | S5, S7 | OK | First pass (S5, S7); not re-openable today |
| a17b | Hummingbird of Peru carries her name | S37 | OK | `[VERIFY]` removed (safe fix). Caption "Koepcke's hermit, named after Maria Koepcke" OK |
| e01–e06 | Rewind and question | S1, S2, S5 | OK | Framing |
| m01 | 91 did not reach home | S20 | OK | Card "91 people… 24 December 1971" OK |
| z01 | Stayed away from Peru, then came back | S7 | OK | Orchestrator note: S7 "no return to Peru for 14 years" |
| z02 | Runs Panguana as Dr Juliane Diller | S6, S23 | OK | S23 re-opened: director since 2000 |
| z03 | More than 2,400 ha | S23 | OK | Re-read 27 Nov: "über 2.400 Hektar". Graphic "186 ha → 2,400+ ha" OK |
| z04 | Streams dry up in the dry season | S7, S16 | **VERIFY** | See blockers |
| z05 | "I owe my life to that forest… I survived because I knew it." | S31 | OK | S31 re-opened: "Yo le debo la vida a ese bosque, sobreviví porque lo conocía"; "(translated)" |
| n01 | Teaser | — | OK | No fact |

## Sensitive areas
- **Blame:** the crew is unnamed and unblamed. LANSA is described only with S18 (1970) and S14 (licence 1972). a23
  gives no cause for 508, and no line uses the "intentional flight" wording. The mother's booking is ordinary
  (s12–s13). The searchers are not blamed (a09, a15). **OK.**
- **Forest workers:** no names (B1 names unverified; possible confusion with "Moro"). Their two decisions are shown
  with dignity. The water-spirit belief is theirs, told plainly, with no exotic music (shots sound notes). **OK.**
- **Graphic and medical:** maggots said once (b07); fuel on the wound is history with no amount (b11); no seat rows or
  remains on screen (shots rules; t11 HOLD shows empty forest). **OK.**
- **Memoir and recollection framing:** her later words carry a year (2010, 2012, 2018, 2021, 2024). The 1972 and 1973
  accounts are marked. B1 is not quoted. **OK.**
- **Second perspective:** present (w03–w13, a05–a11). **OK.**
- **AI and disclosure:** no AI figure styled as her (foot/sandal and POV only); "Reconstruction" on every AI placement;
  tick "altered or synthetic content" (AI narrator + Veo) per shots.md. **OK**, except shots #96 (see FIX).

## Media and licences (shots.md, visuals/real_media.md)
- No photo of her at 17. The only images of her are M12 (2019, adult, CC BY-SA 2.0, Cancillería del Perú). **OK.**
- No NC licences and no wire agencies placed. The M15 GFDL Electra is excluded. The Electra is generic SDASM (M13 PD,
  M14 no known restrictions) and is captioned "a Lockheed Electra". **OK.**
- The M6 frames used (2004-1, 2004-3, Lupuna-2004-1) are the checked ones. M7, M8, M9, M10, M16, M17, M18 and M19 are
  allowed licences. **OK.** M21 (satellite) is still unverified ("n"): confirm the Landsat/Sentinel scene and
  attribution before #49, #95 or #96 use it.
- Captions are honest: "Río Pachitea, 2014", "Panguana forest, 2004", "a king vulture", "a hoatzin". Stock inserts
  carry no place caption. Exception: #95–96 stock aerial as the wreck site (FIX above).
