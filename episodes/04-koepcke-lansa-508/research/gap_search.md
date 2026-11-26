# Gap sweep: LANSA 508 / Juliane Koepcke (episode 04)

Second, fresh pass, 26 Nov 2026, following the story-dossier "Story first" checklist and the 13 open leads in
`dossier.md`. New source IDs are **S27–S36** in `sources.md`. Every page cited here was opened, except where it says
"search snippet only" or "not opened".

**How S1 was read.** nonesuchexpeditions.com has a broken TLS certificate. The full text was read from the Internet
Archive's copy of the same page (snapshot 14 Jul 2025, same content hash as the 2021–2024 captures):
`http://web.archive.org/web/20250714045749/http://nonesuchexpeditions.com/nonesuch-features/nicholas%20asheshov/juliana%20koepcke.htm`.
This is an alternate copy, not a TLS bypass. Later attempts to read BBC and Telegraph pages through Wayback with a
shell client were refused by the session's permission check, so those two were **not** re-read (see §2).

---

## 1. Official investigation of OB-R-941: still not found

**Result: no official report or contemporary account of its findings could be opened.** What I tried:

| Where | Result |
| --- | --- |
| MTC/CIAA gob.pe collection (S19) | Already checked by the first pass: not there |
| Aviation Safety Network (aviation-safety.net and asn.flightsafety.org wikibase 330639, record 19711224-0) | HTTP 403 to our fetch tool. Search snippet only: aircraft built **1959**, "midair break-up in thunderstorm" |
| Bureau of Aircraft Accidents Archives (baaa-acro.com node 471320, city/lima) | HTTP 403. Search snippet only: "structural failure of the left wing and fire of the right wing due to thunderstorm and severe turbulences" |
| ICAO Aircraft Accident Digest | No digest entry found for 508 (LANSA 501 of 1966 is in Digest No. 18; nothing for 1971) |
| *Andean Air Mail & Peruvian Times* 31 Dec 1971 p. 2, "Lansa's Three Big Crashes in Five Years" | Not online anywhere found. Cited by DE-Wikipedia for: Faucett BAC 1-11 overflew the storm minutes earlier; Cusco flights cancelled for weather, so the aircraft was switched to 508; take-off 11:38; many pilots assumed it had crashed in the Andes storm. All still leads |
| Flight International 18 May 1972 p. S31 (flightglobal pdfarchive) | Archive is offline; not opened |
| NYT 6–7 Jan 1972, LA Times, Times, FAZ, Newsweek, Life | No free copy reachable (Google Books and Trove blocked/JS-only; Snopes paywalled 402) |
| El Comercio archive | El Comercio 2018 (S30) shows its own 5 Jan 1972 front page (Archivo Histórico de El Comercio) but quotes nothing from it |

**The one new contemporary line on the investigation:** S1, 14 Jan 1972: "It seems probable - though this hasn't been
confirmed by the accident investigators - that the Electra exploded or cracked up in mid-air." So three weeks after
the crash there were no published findings.

**What this means for the script:** keep the first pass's rule. "No official report is publicly available"; attribute
"intentional flight into hazardous weather" to accident databases (S21), never to "investigators". There is **still no
sourced account of the crew's decision to continue** into the storm. The only claims are family hearsay (S4), a
Peruvian TV retrospective (S14) and aeroTELEGRAPH (S22). Present the decision as a question ("why did they fly on?"),
not as a finding.

## 2. Quotes checked against a readable copy

| Quote | Status | Where checked |
| --- | --- | --- |
| Father: "there are, clearly, disadvantages to teaching one's children not to steal." | **VERIFIED word for word** (S1) | Full S1 text. Context: Dr Koepcke "afterwards commented to me". So it is his remark to Asheshov, not something said to Juliane |
| Her: "I didn't want to take the boat… it was someone else's" | **VERIFIED** (S1). S2 has a different wording: "it was somebody else's" | S1 |
| "seven hours late" | **Not in S1.** Confirmed by El Comercio 2014 (S13, opened again): "había despegado con siete horas de retraso". The BBC wording (S5) was confirmed only by a search snippet; bbc.co.uk and bbc.com are blocked for our fetch tool | S13 + S5 snippet |
| Men "only visited their logging camp very rarely" | **Not in S1.** It is S6 (Telegraph 2012, read by the first pass). It could not be re-opened (telegraph.co.uk blocked; the Macmillan textbook reprint host is dead). Keep it attributed to her 2012 interview, as her recollection. S7 (Guardian) is the closest second source: men sheltering from rain | — |
| S1 extras now verified | "I woke up sometime in the afternoon … around four o'clock"; "two bodies close beside me"; 35 maggots + 10 more; gasoline "as my father [treated] our dog"; "They gave me everything they had"; "'You'd better get a good sleep here'"; 1.5 h to the Pachitea, ~6 h to Tournavista; panettone thrown away; last row, window seat, mother beside her | S1 |

**New in S1 (missed by the first pass because it could not read the full text):**
- She was **conscious for a moment during the fall**: "I woke up and I felt myself flying; I couldn't believe it. I saw
  trees below me and I thought I was dreaming … my eyes were streaming - I suppose because of the speed. Everything went
  dark after that."
- "I think my seat must have hit a bendy part of a tree and I must have tumbled down through the lianas. When I woke up
  again I was upside down beneath the triple seat, still tied in by my seat belt."
- The setting of the only 1972 interview: in bed at a missionary house at Yarinacocha, in German, father beside her,
  *Stern* journalists present, "I was encouraged not to ask any questions"; she laughed "for the first and only time"
  about her shrunken stomach. Asheshov: "a 200-mile-an-hour fall of several thousand feet" (his estimate, not a measurement).
- Asheshov had met Maria Koepcke in Lima "not long before she finally left for Pucallpa on December 24".

## 3. The forest workers (second perspective)

**Names: still unverified.** "Beltrán Paredes, Carlos Vásquez, Néstor Amasifuén" appear only in secondary retellings
and search snippets that copy each other; no primary source, memoir page or interview was reached. The memoir (B1) is
on the Internet Archive as an access-restricted lending copy (`whenifellfromsky0000koep`, and German
`alsichvomhimmelf0000juli`); its search-inside endpoint returned 403.

**Caution: a possible name mix-up.** The Panguana station's long-time administrator is **Carlos Vásquez Módena, "Moro"**,
a local man (S31, S32; PNUD Perú video 2021, S35). No source opened says he was one of the 1972 rescuers. The "Carlos
Vásquez" in the rescuer list may be a confusion with him, or a relative, or a coincidence. **Do not put any rescuer's
name on screen** until the memoir page is checked. Asking the Panguana foundation is the fastest route (it also answers
whether any rescuer is alive).

**New, sourced and strong: the rescuers flew in the search plane.**
- FAA Aviation News 1972 (S3, re-read): Wings of Hope pilot Bob Weninger "persuaded the Peruvians who had found the
  survivor to fly with him. In spite of their great fear of airplanes, he persuaded them to fly with him in his search."
  They pointed out their camp. Then "a flash of metal caught Weninger's eye". A Hercules pilot radioed: "How the hell
  did you ever find it? We can't see anything."
- *ICAO* magazine (Bulletin), Oct 1972 (S27, new, contemporary): she reached Tournavista on 4 January "guided by two Indian
  woodcutters"; Weninger, "taking her guides in his Cessna 205", backtracked "the girl's trail at low altitude" and
  sighted the wreck near Puerto Inca on 5 January, "just five minutes' flying time from where she first met her rescuers
  on the Seboya River" (= Shebonya).
- La República 2012 (S32): at the hunters' shelter, "al verla blanca, la creyeron la diosa del agua" ("seeing her so
  pale, they thought she was the water goddess").
- Later interviews with the rescuers themselves: **none found** (searched El Comercio, Peru21 (403), La República,
  RPP, Andina, El Peruano, Inforegión, YouTube). Herzog's *Wings of Hope* (1998) reportedly shows one of them; a full
  re-upload exists on YouTube (not watched, not usable).

So the second perspective is now better sourced as **actions** (stayed, waited, cared for her, overcame their fear of
flying to lead the search to the wreck) than as **words**.

## 4. The 12–14 who survived the impact, and the search delay

- **How it is known:** S2 (her 1973 account: a first searcher at the scene said "at least 12, perhaps 14"); S4
  (Newsweek summary "as many as 14"); DE-wiki cites David Gero, *Luftfahrtkatastrophen* (1994) p. 102 and Newsweek
  17 Jan 1972 (leads, not opened). No contemporary report with the count was opened. Keep "up to 14, by the
  searchers' first estimate" and attribute.
- **Juliane's own report drove the search:** S3: the search was "spurred on by Juliane's report that several other
  passengers had survived"; Wings of Hope timeline (S29): her account "indicated there were more survivors and as a
  result the search effort intensified."
- **Why the wreck was not found for 12 days (sourced pieces):**
  1. Weather: "weather the day before had made flying impossible even for a veteran bush pilot" (S3).
  2. Where they looked: searchers circled the jungle around Pucallpa and the "eastern slope of the rugged Andes" (S3).
     Many pilots assumed it had come down in the Andes storm (Peruvian Times 31 Dec 1971 via DE-wiki: lead).
  3. Canopy: "The subsequent air search failed to locate the accident scene" (S27); "We can't see anything" (S3);
     she heard planes and could not be seen (S5, S8, S30).
  4. First news of survival came 4 Jan; wreck sighted 5 Jan (S3, S27); bodies recovered by ~13 Jan (S4).
- No source blames the searchers. Do not imply anyone could have saved the others.

## 5. Her own voice

No **Creative Commons** recording of her exists on an official channel. A YouTube API census (10 queries, all
licences) found ~60 CC-tagged videos about her: all fan re-tellings or re-uploads, none usable (other creators'
footage). Official-channel, standard-licence interviews (**leads to listen to and quote briefly with attribution, not
to use as footage**) are in S35: RPP Peru 2014 (Spanish, 8 min); El Comercio 2014 ("La selva no es un infierno
verde"); CNN 2014; Stifterverband *Durchfechter* 2023 (German, 23 min); Maxim Mankevich 2023 two-part German interview
(~1 h, 0.7 M views); a 2023 L&D-day talk (1 h); BBC *Outlook* 21 Mar 2012 (Matthew Bannister), the source of S5.
New printed quotes from her in Peruvian press: "Yo le debo la vida a ese bosque, sobreviví porque lo conocía" ("I
owe my life to that forest; I survived because I knew it", S31); "La selva me ha salvado la vida, nunca ha sido algo
que me amenazara" ("The forest saved my life; it was never a threat to me", S32).

## 6. Usable media

Full log: `visuals/real_media.md`. Best finds:
- **The door of Flight 508, reused in a local building**, photographed 2004 on the Carretera Marginal ~km 60 (Commons,
  CC BY-SA 3.0, S33). A real object from the aircraft, no remains. The strongest real image of the crash we can use.
- **1951–52 US Army/DMA 1:100,000 topographic sheets "Puerto Inca" and "Yuyapichis"** (public domain, S36): the exact
  rivers she walked down, as mapped twenty years before. Ideal base for the route map.
- **Panguana-1971.jpg** now has a confirmed Wikimedia VRT permission ticket (2012080910005558), CC BY-SA 3.0 (S34).
- Panguana 2004–2012 photos (Klaus Schönitzer, CC BY-SA 3.0), Río Pachitea 2014 (CC BY-SA 4.0), Pachitea c. 1912
  (PUCP collection, CC BY-SA 4.0), adult portraits from the 2019 decoration (5 frames, Cancillería del Perú, CC BY-SA
  2.0, FlickreviewR passed).
- Electra: **no free photo of a LANSA Electra.** The Oakland 1968 one is GFDL 1.2 only (Clinton Groves ticket),
  not on our licence list. Use SDASM archive Electra photos (public domain / no known restrictions) captioned only as
  "a Lockheed Electra", never as OB-R-941.

## 7. Other gripping, sourced material

- **Herzog:** no primary source opened. Wings of Hope charity timeline (S29) says his "reservation was cancelled at
  the last minute"; DE-wiki cites the memoir p. 83 (he was at Lima airport that day) and Spektrum quotes him saying
  LANSA "was the cheapest" (403, not opened). *Herzog on Herzog* is a restricted lending copy. Still [VERIFY].
- **Jerrie Cobb:** still one opened primary (S3: flew an Islander in the search; went to Tournavista to fly the girl
  to Pucallpa). Second sources are leads only: FAZ 6 Jan 1972 p. 7 (via DE-wiki) and a memoir chapter summary. Keep
  [VERIFY] on any detail beyond S3.
- **The memorial "Alas de Esperanza" in Pucallpa**, named after Weninger's Wings of Hope aircraft (S29, charity's own
  claim, [VERIFY]). Do not link it to Herzog's film title without a source. A Pucallpa memorial is also in S26.
- **Her father after the rescue:** returned to Germany in 1974; died in Germany in 2000; "Cuando mi papá murió, asumí
  esa responsabilidad" ("When my dad died, I took on that responsibility", S30).
- **The water-spirit belief:** no ethnographic source could be opened (PUCP *Anthropía* behind bot protection, DOAJ
  403). Leads: Candace Slater, *Dance of the Dolphin* (Univ. of Chicago Press, 1994), the standard ethnography of
  Amazonian dolphin "encantados"; Stefano Pau, *Letras* (Dec 2021) on the bufeo colorado in Peruvian Amazon fiction.
  Until one is opened, say only "they thought she might be a water spirit from their stories".

## Still [VERIFY] after this sweep
Official findings; any crew-decision claim; rescuer names (and the "Carlos Vásquez" question); the Faucett overflight;
the Cusco-rotation switch and the 11:38 take-off; Herzog's near-miss; Cobb beyond S3; the 12–14 survivor count (only
via S2/S4); the "Alas de Esperanza" naming; "very rarely" (S6 only); all memoir page numbers; the water-spirit legend.

## Suggested next actions (creator)
1. Email the Panguana foundation (panguana.de): rescuers' names and whether any is alive; photo permission
   (adult-era, station); confirm the memoir pages on the forest workers.
2. Borrow the memoir (English, Internet Archive lending or library) for 30 minutes: rescuer names, p. 83 (Herzog),
   p. 159 (survivors), the hoatzin line.
3. Listen to RPP 2014 and the BBC *Outlook* 2012 audio for quotes in her own voice.
