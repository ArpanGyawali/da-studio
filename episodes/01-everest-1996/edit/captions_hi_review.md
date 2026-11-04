# Episode 01: Hindi subtitles, review sheet

File: `captions_hi.srt` (283 cues, same numbering and timestamps as `captions_en.srt`).
Approach: sense-for-sense translation in spoken Hindustani for a documentary voice, not word for word. Cues keep their English timings; a few sentences are redistributed across the cues of the same sentence (noted below).

Validation (scripted): both files parse; 283 = 283 cues; every number and timestamp identical; no empty cues; max 2 lines per cue; longest line 41 visible characters (combining marks not counted; 46 raw code points); UTF-8, no BOM, NFC; nukta written as base letter + U+093C throughout (no precomposed क़–य़ code points).

## Glossary (use these spellings everywhere)

### People
| English | हिन्दी |
|---|---|
| Rob Hall | रॉब हॉल |
| Doug Hansen | डग हैन्सन |
| Andy Harris | एंडी हैरिस |
| Yasuko Namba | यासुको नाम्बा |
| Beck Weathers | बेक वेदर्स |
| Scott Fischer | स्कॉट फ़िशर |
| Jon Krakauer | जॉन क्राकाउर |
| Guy Cotter | गाय कॉटर |
| Neal Beidleman | नील बीडलमैन |
| Anatoli Boukreev | अनातोली बुक्रीव |
| Sandy Hill Pittman | सैंडी हिल पिटमैन |
| Stuart Hutchison | स्टुअर्ट हचिसन |
| John Taske | जॉन टास्के |
| Lou Kasischke | लू कासिश्के |
| Makalu Gau | मकालू गाउ |
| Jan Arnold | जैन आर्नल्ड |
| Lt. Col. Madan K.C. | लेफ़्टिनेंट कर्नल मदन के.सी. |
| Lopsang Jangbu (Sherpa) | लोपसांग जांगबू (शेरपा) |
| Ang Dorje | आंग दोरजे |
| Lhakpa Chhiri | ल्हाक्पा छिरी |
| Kami | कामी |
| Ngawang Norbu / Topche / Dorje / Sya Kya / Tendi | नवांग नोर्बू / तोपचे / दोरजे / स्या क्या / तेंदी |
| Tenzing | तेनज़िंग |
| Arita | अरिता |
| Chuldum | छुल्दुम |
| Tashi Tshering | ताशी छिरिंग |
| Big Pemba | बिग पेम्बा |
| Tsewang Smanla | त्सेवांग स्मानला |
| Dorje Morup | दोरजे मोरुप |
| Tsewang Paljor | त्सेवांग पालजोर |

### Places, organisations, terms
| English | हिन्दी |
|---|---|
| Everest | एवरेस्ट |
| South Col (also "the Col") | साउथ कोल (always written in full) |
| South Summit | साउथ समिट |
| Hillary Step | हिलेरी स्टेप |
| Khumbu Icefall | खुंबू आइसफ़ॉल |
| Lhotse Face | ल्होत्से फ़ेस |
| Kangshung Face | कांगशुंग फ़ेस |
| Pumori | पुमोरी |
| Seattle / New Zealand | सिएटल / न्यूज़ीलैंड |
| Adventure Consultants | एडवेंचर कंसल्टेंट्स |
| Mountain Madness | माउंटेन मैडनेस |
| MIT | एमआईटी |
| Royal Nepalese Army | शाही नेपाली सेना |
| India's border police (ITBP) | भारत-तिब्बत सीमा पुलिस (ITBP) |
| Sherpa / sirdar | शेरपा / सरदार |
| climber | पर्वतारोही |
| client / guide | क्लाइंट / गाइड |
| expedition | अभियान |
| base camp / camp / tents | बेस कैंप / कैंप / टेंट |
| turnaround time | वापसी का वक़्त |
| turn around | वापस मुड़ना / लौटना |
| deadline | डेडलाइन |
| summit | चोटी |
| fix lines / ropes | रस्सियाँ लगाना |
| short-roping | (छोटी) रस्सी से बाँधकर ऊपर ले जाना |
| bottled oxygen | बोतलबंद ऑक्सीजन; oxygen bottles = ऑक्सीजन की बोतलें |
| whiteout | सफ़ेद धुंध |
| avalanche | हिमस्खलन |
| plan continuation | प्लान कंटिन्युएशन (glossed: योजना पर अड़े रहना) |
| triage | ट्राइएज |
| apparent death | "अपैरेंट डेथ" (glossed: मौत जैसी हालत) |
| rescue medicine | रेस्क्यू मेडिसिन |

### Numbers and units
- Western digits only. Dates, years, times, money, measurements and counts of 10+ are in digits (10 मई, 1996; 65,000 डॉलर; 330 फ़ुट; 33 पर्वतारोही). Counts of one to nine in running narration are words (तीन गाइड, चार शेरपा, आठ लोग, दो दिन), as in most Hindi subtitling.
- Clock times as digits with a time-of-day word: दोपहर 2:10, रात 11:35, तड़के 2:46, सुबह 4:43, शाम 6:20, 1 बजे. Natural spoken fractions where the narration rounds: साढ़े 11 बजे, ढाई बजे, सवा 4 बजे, साढ़े 5 बजे.
- Units: फ़ुट, मीटर, मील प्रति घंटा, डिग्री (with "शरीर का तापमान" so it cannot be heard as weather).
- Honorific plural (वे/थे/हैं) for every named adult in narration; quotes keep the speaker's own register (Hall: "डग अब हमारे साथ नहीं है").

## Points for the native check (substantial rephrasings and nuance)
1. **Cue 3, 20, 244 "turnaround time"** rendered as "वापसी का वक़्त" and the rule in cue 3 as "1 बजे, हम वापस मुड़ेंगे" (the slogan rather than the noun phrase). Check this reads as the established rule.
2. **Cue 6 "Seventy minutes past the deadline"** → "डेडलाइन को गुज़रे 70 मिनट।" (deliberately a fragment, to stay punchy).
3. **Cue 13 "the man you wanted on Everest"** → "एवरेस्ट पर हर कोई रॉब हॉल का ही साथ चाहता था।"
4. **Cue 23 "any bloody idiot"** → "कोई भी बेवक़ूफ़". Hall's mild swear is softened; "determination" → "इरादा पक्का हो". Cue 245 reuses the same pair (पक्का इरादा / असली हुनर है ज़िंदा लौट आना) so the callback lands.
5. **Cues 25 "knew exactly what that rule felt like"** → "इस नियम की चुभन अच्छी तरह जानता था" (idiomatic, adds the sense of sting).
6. **Cues 28–29** English splits "three hundred / and thirty"; Hindi keeps 330 whole in cue 29 and moves "had to turn around" into cue 28. "vertical" rendered as "सीधी ऊँचाई में". In cue 85 "330 फ़ुट नीचे" without "vertical", as in the English.
7. **Cue 32 "get this thing done and out of my life"** → "ये काम निपटाकर इससे हमेशा के लिए छुटकारा चाहता हूँ".
8. **Cues 53–54** restructured as "दो मुख्य शेरपाओं को … रस्सियाँ लगानी थीं" (obligation construction).
9. **Cue 58** Ang Dorje's quoted "he" → "वो" (colloquial in a quote); narration line compressed to "आंग दोरजे के मुताबिक़, लोपसांग से यही तय था".
10. **Cue 61 "And he was busy."** → "और वे ख़ुद दूसरे काम में लगे थे।" Cues 62–63 split short-roping into "रस्सी से बाँधकर ऊपर ले जा रहे थे: सैंडी हिल पिटमैन को, एक छोटी रस्सी के सहारे।" Check that this stays neutral (the claim is disputed; no motive is implied).
11. **Cues 70–72 (Hutchison quote)** rebuilt for Hindi word order: the "1 P.M." stays in cue 71 to match its timing, and "dictated by Rob" lands in cue 72 ("जो रॉब ने तय किया था").
12. **Cue 77 "left the summit by his own watch"** → "अपनी घड़ी के हिसाब से चोटी से रवाना हुए" (the 1:17 is his watch's time).
13. **Cue 97** the SRT says "then watched"; the "then" is dropped (it has no antecedent in the final narration). "thunderstorms" → "आँधी-तूफ़ान".
14. **Cue 103 "Close to the goal. Behind the clock."** → "मंज़िल क़रीब। वक़्त से पीछे।"
15. **Cues 106–108 "at a median of"** → "आम तौर पर". Plain-language for median (not "औसतन", which would mean the mean). Check this is acceptable or prefer "मीडियन".
16. **Cue 116 hedge** "at around four-fifteen, the accounts say four-fifteen or four-thirty-one" → "क़रीब सवा 4 बजे, बयानों में 4:15 भी है और 4:31 भी". Both times kept.
17. **Cue 134 "whiteout"** → "सफ़ेद धुंध".
18. **Cue 145 "determined to save him or die"** → "ठानकर कि या तो उन्हें बचाऊँगा, या मरूँगा". Lopsang's letter is written in his own voice; check the register (it is first person and quite literal on purpose).
19. **Cue 149 "Scott, move, move!"** → "स्कॉट, चलो, चलो!" The unnamed Sherpa takes the honorific plural ("घसीट रहे थे").
20. **Cue 167 "the colour of porcelain"** → "चीनी मिट्टी जैसी सफ़ेद"; "caked in frost" → "पाले की परत जमी थी".
21. **Cue 183 "a classic act of triage"** → "ट्राइएज की एक क्लासिक मिसाल". Many Hindi viewers won't know "triage"; the scene around it explains it. Alternative if wanted: "किसे बचाया जाए, ये चुनने का क्लासिक फ़ैसला".
22. **Cue 186 "devastating"** → "उसका दर्द ज़रा भी कम नहीं हुआ" (rephrased as pain, not literal "devastating").
23. **Cue 189 "apparent death"** kept as the English medical term in quotes with a gloss, "यानी मौत जैसी हालत".
24. **Cue 198 "no one is dead until they are warm and dead"** → "गर्म करने के बाद भी जो मरा हो, वही मरा है।" (a maxim-like Hindi rendering, not a literal one). Please check it still sounds like a rule and isn't a treatment instruction (house rule: educational only).
25. **Cue 212** "seven months pregnant with their first child" → "जो पहले बच्चे के साथ सात महीने की गर्भवती थीं" (relative clause so "Jan Arnold, in New Zealand" and the pregnancy fit one cue).
26. **Cue 213–215 (Hall to Jan Arnold)** "my sweetheart" → "मेरी जान"; "tucked up in a nice warm bed" → "गर्म बिस्तर में दुबकी हो"; "I love you" → "प्यार करता हूँ तुमसे". Intimate register chosen on purpose; please confirm it is tender rather than filmy.
27. **Cue 216 "Nobody heard from Rob Hall again."** → "उसके बाद, रॉब हॉल की आवाज़ फिर कभी नहीं आई।"
28. **Cue 218 "India's border police"** made explicit as "भारत-तिब्बत सीमा पुलिस (ITBP)", per the brief. Cue 220 "They had radioed that they'd reached the top" → "उन्होंने रेडियो पर चोटी पर पहुँचने की ख़बर दी" (the report is theirs; the claim is not presented as confirmed).
29. **Cue 223 "India now plans to bring him home"** → "भारत की योजना अब उन्हें घर लाने की है" ("plans", not "is preparing"). Re-check status before publishing (dossier note).
30. **Cue 226 "stripped-down helicopter"** → "सामान उतारकर हल्का किया गया एक हेलिकॉप्टर"; cue 227 "Civilian operators" → "सिविलियन ऑपरेटर"; cue 228 "beyond its recommended limits" → "उसकी तय सीमाओं से आगे" (kept in quotes).
31. **Cue 258 "widow"** → "विधवा पत्नी". Check whether "पत्नी" alone is preferred.
32. **Cue 266 "climbing Sherpas"** → "पर्वतारोही शेरपा".
33. **Cues 267–280 name roll** has no full stops, matching the English SRT. Spellings to confirm with the creator (Nepali usage): नवांग vs ङावाङ, छिरी vs छिरिङ, तेनज़िंग vs तेन्जिङ, छुल्दुम, अरिता.
34. **Cue 281 "Not background characters. Not footnotes."** → "सिर्फ़ पृष्ठभूमि के किरदार नहीं। हाशिये पर लिखे नाम नहीं।" ("names written in the margin"; an idiomatic stand-in for footnotes).

## Cue-by-cue table

| # | Time (mm:ss.ms) | English | हिन्दी (` / ` = line break) |
|---|---|---|---|
| 1 | 00:01.150–00:04.700 | Two-ten in the afternoon. May tenth, 1996. | दोपहर 2:10। तारीख़: 10 मई, 1996। |
| 2 | 00:05.130–00:07.960 | Rob Hall is standing on / the highest point on Earth. | रॉब हॉल दुनिया की / सबसे ऊँची जगह पर खड़े हैं। |
| 3 | 00:08.810–00:13.900 | For a month, he's told his clients one / thing: one o'clock is our turnaround time. | महीने भर से वे क्लाइंट्स से एक ही बात / कहते आए हैं: 1 बजे, हम वापस मुड़ेंगे। |
| 4 | 00:13.940–00:16.850 | However close you are, you go down. | चोटी चाहे कितनी भी पास हो, नीचे उतरना है। |
| 5 | 00:17.700–00:20.020 | It's now 2:10. | अब 2:10 बज चुके हैं। |
| 6 | 00:21.270–00:23.500 | Seventy minutes past the deadline. | डेडलाइन को गुज़रे 70 मिनट। |
| 7 | 00:25.750–00:29.900 | And somewhere below him is a client / Hall talked into coming back, | और कहीं नीचे है एक क्लाइंट, जिसे हॉल / ख़ुद मनाकर दोबारा यहाँ लाए थे, |
| 8 | 00:29.940–00:33.200 | a man who has already failed / on this mountain once. | एक ऐसे इंसान, जो इसी पहाड़ पर / एक बार पहले नाकाम हो चुके हैं। |
| 9 | 00:33.240–00:36.430 | Hall has a choice: turn / him around, or wait. | हॉल के सामने दो रास्ते हैं: / उन्हें वापस भेजें, या इंतज़ार करें। |
| 10 | 00:37.280–00:42.460 | He has spent years building a reputation / as one of Everest's most careful guides. | बरसों की मेहनत से उन्होंने एवरेस्ट के / सबसे सावधान गाइडों में अपनी साख बनाई है। |
| 11 | 00:43.310–00:47.360 | Within the next thirty-six hours, / four people on his team will be dead. | अगले 36 घंटों में उनकी टीम के / चार लोगों की जान जा चुकी होगी। |
| 12 | 00:47.400–00:49.350 | Including Rob Hall himself. | उनमें ख़ुद रॉब हॉल भी होंगे। |
| 13 | 00:50.596–00:54.920 | In the spring of 1996, Rob Hall / was the man you wanted on Everest. | 1996 के वसंत में, एवरेस्ट पर हर कोई / रॉब हॉल का ही साथ चाहता था। |
| 14 | 00:54.960–00:57.040 | He was a thirty-five-year-old / New Zealander, | वे 35 साल के थे, / न्यूज़ीलैंड के रहने वाले, |
| 15 | 00:57.080–01:03.086 | and between 1990 and 1995 he had put / thirty-nine climbers on the summit. | और 1990 से 1995 के बीच वे / 39 पर्वतारोहियों को चोटी तक पहुँचा चुके थे। |
| 16 | 01:03.496–01:05.720 | His company, Adventure Consultants, | उनकी कंपनी, एडवेंचर कंसल्टेंट्स, |
| 17 | 01:05.760–01:08.716 | charged sixty-five / thousand dollars a head. | हर क्लाइंट से / 65,000 डॉलर लेती थी। |
| 18 | 01:09.546–01:13.080 | What clients were really / paying for was his judgement. | पर असल में क्लाइंट्स पैसे / चुका रहे थे उनकी सूझबूझ के लिए। |
| 19 | 01:13.120–01:16.726 | And his judgement came down to one rule. | और उस सूझबूझ का निचोड़ था एक नियम। |
| 20 | 01:17.556–01:20.056 | Pick a turnaround time. Stick to it. | वापसी का वक़्त तय करो। उस पर टिके रहो। |
| 21 | 01:20.426–01:23.120 | Hall told his team it would / probably be one in the afternoon, | हॉल ने टीम से कहा था कि ये वक़्त / शायद दोपहर 1 बजे होगा, |
| 22 | 01:23.160–01:27.446 | and that no matter how close they were / to the top, they would turn around. | और चोटी चाहे कितनी भी क़रीब हो, / उस वक़्त सब वापस मुड़ जाएँगे। |
| 23 | 01:27.936–01:32.860 | "With enough determination," he told them, / "any bloody idiot can get up this hill. | "इरादा पक्का हो," उन्होंने कहा, "तो कोई भी / बेवक़ूफ़ इस पहाड़ पर चढ़ जाएगा। |
| 24 | 01:32.900–01:35.426 | The trick is to get back down alive." | असली हुनर है ज़िंदा नीचे लौट आना।" |
| 25 | 01:36.266–01:39.780 | One of his clients knew exactly / what that rule felt like. | उनका एक क्लाइंट इस नियम की / चुभन अच्छी तरह जानता था। |
| 26 | 01:39.820–01:43.456 | Doug Hansen was a forty-six-year-old / postal worker from Seattle. | डग हैन्सन, सिएटल के / 46 साल के एक डाक कर्मचारी। |
| 27 | 01:43.816–01:47.480 | A year earlier, on Hall's 1995 expedition, | एक साल पहले, हॉल के 1995 के अभियान में, |
| 28 | 01:47.520–01:51.680 | deep snow and the late hour had forced / him to turn around just three hundred | गहरी बर्फ़ और देर हो जाने की वजह से / उन्हें वापस मुड़ना पड़ा था, जब वे |
| 29 | 01:51.720–01:54.906 | and thirty vertical feet below the summit. | चोटी से सीधी ऊँचाई में / बस 330 फ़ुट नीचे थे। |
| 30 | 01:55.746–01:57.500 | Hall had felt sorry for him. | हॉल को उनके लिए बुरा लगा था। |
| 31 | 01:57.540–02:02.086 | He talked Hansen into trying again, / and cut his fee, to make it possible. | उन्होंने हैन्सन को फिर कोशिश के लिए मनाया, / और इसके लिए उनकी फ़ीस भी घटा दी। |
| 32 | 02:02.556–02:06.680 | "I want to get this thing done / and out of my life," he said. | "मैं ये काम निपटाकर इससे हमेशा के लिए / छुटकारा चाहता हूँ," उन्होंने कहा। |
| 33 | 02:06.720–02:08.786 | "I don't want to have to come back here." | "मुझे फिर से यहाँ लौटकर न आना पड़े।" |
| 34 | 02:09.626–02:13.360 | A few minutes' walk down the / glacier was a second team, | ग्लेशियर पर थोड़ा नीचे, पैदल कुछ ही / मिनट की दूरी पर, एक और टीम थी, |
| 35 | 02:13.400–02:17.556 | Mountain Madness, led by / the American Scott Fischer. | माउंटेन मैडनेस, जिसके लीडर थे / अमेरिकी स्कॉट फ़िशर। |
| 36 | 02:17.976–02:25.046 | Its lead Sherpa, the sirdar, was Lopsang / Jangbu. He climbed without bottled oxygen. | उसके मुख्य शेरपा, यानी सरदार: लोपसांग जांगबू। / वे बोतलबंद ऑक्सीजन के बिना चढ़ते थे। |
| 37 | 02:25.396–02:27.400 | By his own account he was twenty-three. | ख़ुद उनके मुताबिक़, वे 23 साल के थे। |
| 38 | 02:27.440–02:31.566 | And for this expedition, he says he / took home about two thousand dollars. | और उनके मुताबिक़, इस अभियान से / उनके हाथ क़रीब 2,000 डॉलर आए। |
| 39 | 02:32.406–02:33.700 | Remember his name. | ये नाम याद रखिए। |
| 40 | 02:33.740–02:36.360 | He'll tell part of this / story in his own words, | इस कहानी का एक हिस्सा / वे ख़ुद अपने शब्दों में सुनाएँगे, |
| 41 | 02:36.400–02:40.436 | because he wrote them down, / a month before he died. | क्योंकि अपनी मौत से एक महीना पहले / उन्होंने वो सब लिख दिया था। |
| 42 | 02:41.266–02:44.980 | Over the next thirty-six hours, / Hall would break his own rule. | अगले 36 घंटों में, / हॉल अपना ही नियम तोड़ने वाले थे। |
| 43 | 02:45.020–02:48.686 | A storm would trap more than / twenty people high on the mountain. | एक तूफ़ान 20 से ज़्यादा लोगों को / पहाड़ पर ऊपर फँसा देने वाला था। |
| 44 | 02:49.156–02:54.536 | And near the top, one man would have to / choose between his rule and his client. | और चोटी के क़रीब, एक इंसान को चुनना था: / अपना नियम, या अपना क्लाइंट। |
| 45 | 02:55.783–02:58.000 | At seven in the evening on May the ninth, | 9 मई की शाम 7 बजे, |
| 46 | 02:58.040–03:00.933 | the wind on the South / Col suddenly dropped. | साउथ कोल पर हवा अचानक थम गई। |
| 47 | 03:01.353–03:05.480 | At eleven-thirty-five, Hall's team clipped / on their oxygen and left the tents, | रात 11:35 पर, हॉल की टीम / ऑक्सीजन लगाकर टेंटों से निकल पड़ी, |
| 48 | 03:05.520–03:09.583 | fifteen of them: three guides, / four Sherpas and eight clients. | कुल 15 लोग: तीन गाइड, / चार शेरपा और आठ क्लाइंट। |
| 49 | 03:09.953–03:12.040 | Fischer's team followed at midnight. | आधी रात को फ़िशर की टीम भी चल पड़ी। |
| 50 | 03:12.080–03:16.263 | That night, thirty-three climbers / set out from the Col for the summit. | उस रात, 33 पर्वतारोही साउथ कोल से / चोटी की ओर निकले। |
| 51 | 03:17.113–03:19.703 | Not all of them would come back down. | उनमें से सब लौटकर नहीं आने वाले थे। |
| 52 | 03:21.953–03:23.940 | The plan depended on ropes. | पूरा प्लान रस्सियों पर टिका था। |
| 53 | 03:23.980–03:28.800 | The two lead Sherpas, Ang Dorje of / Hall's team and Lopsang of Fischer's, | दो मुख्य शेरपाओं को, हॉल की टीम के / आंग दोरजे और फ़िशर की टीम के लोपसांग को, |
| 54 | 03:28.840–03:31.780 | were meant to go ahead and fix / lines on the steep sections, | आगे निकलकर खड़ी चढ़ाई वाले हिस्सों पर / रस्सियाँ लगानी थीं, |
| 55 | 03:31.820–03:34.663 | so the climbers behind / wouldn't have to wait. | ताकि पीछे आ रहे पर्वतारोहियों को / रुकना न पड़े। |
| 56 | 03:35.153–03:36.613 | It didn't happen that way. | लेकिन ऐसा हुआ नहीं। |
| 57 | 03:37.453–03:39.520 | "We're going to fix / line tomorrow morning," | "कल सुबह हम रस्सी लगाएँगे," |
| 58 | 03:39.560–03:44.523 | Ang Dorje remembers agreeing with Lopsang. / "But next morning, he didn't come early." | आंग दोरजे के मुताबिक़, लोपसांग से यही तय था। / "पर अगली सुबह, वो जल्दी नहीं आया।" |
| 59 | 03:44.873–03:46.640 | Lopsang's version is different. | लोपसांग का कहना कुछ और है। |
| 60 | 03:46.680–03:50.933 | He says Hall's team left ahead / of his, so the fixing was theirs. | उनके मुताबिक़ हॉल की टीम पहले निकली थी, / इसलिए रस्सियाँ लगाने का ज़िम्मा उसी का था। |
| 61 | 03:51.773–03:52.800 | And he was busy. | और वे ख़ुद दूसरे काम में लगे थे। |
| 62 | 03:52.840–03:55.300 | He was short-roping one / of Fischer's clients, | वे फ़िशर की एक क्लाइंट को / रस्सी से बाँधकर ऊपर ले जा रहे थे: |
| 63 | 03:55.340–03:58.363 | Sandy Hill Pittman, up / the mountain on a tether. | सैंडी हिल पिटमैन को, / एक छोटी रस्सी के सहारे। |
| 64 | 03:59.213–04:02.020 | Whatever the reason, / the ropes weren't ready. | वजह जो भी रही हो, / रस्सियाँ तैयार नहीं थीं। |
| 65 | 04:02.060–04:06.853 | Climbers stacked up at the steep steps for / nearly an hour while a guide fixed line. | खड़ी चट्टानी चढ़ाई पर क़रीब घंटे भर जाम रहा, / जबकि एक गाइड रस्सी लगा रहे थे। |
| 66 | 04:07.213–04:10.163 | And on the mountain, / an hour is everything. | और पहाड़ पर, / एक घंटा ही सब कुछ होता है। |
| 67 | 04:10.993–04:14.220 | By half past eleven, three of / Hall's clients, Stuart Hutchison, | साढ़े 11 बजे तक, हॉल के तीन क्लाइंट, / स्टुअर्ट हचिसन, |
| 68 | 04:14.260–04:17.643 | John Taske and Lou Kasischke, / were worried about the pace. | जॉन टास्के और लू कासिश्के, / रफ़्तार को लेकर फ़िक्रमंद थे। |
| 69 | 04:18.113–04:19.480 | Hutchison said later: | हचिसन ने बाद में कहा: |
| 70 | 04:19.520–04:20.960 | "It seemed increasingly unlikely | "उम्मीद लगातार कम होती जा रही थी |
| 71 | 04:21.000–04:24.680 | that we would have any chance / of summiting before the 1 P.M. | कि हम दोपहर 1 बजे से पहले चोटी पर / पहुँच पाएँगे, वापसी का वो वक़्त |
| 72 | 04:24.720–04:27.703 | turn-around time dictated by Rob." | जो रॉब ने तय किया था।" |
| 73 | 04:28.533–04:30.460 | Taske did the arithmetic. | टास्के ने हिसाब लगाया। |
| 74 | 04:30.500–04:34.783 | If he kept going, he'd summit at three / or later and come down in the dark. | आगे बढ़े, तो चोटी तक 3 बजे या उसके बाद / पहुँचेंगे, और उतरना पड़ेगा अँधेरे में। |
| 75 | 04:35.133–04:40.073 | They turned around. Remember that. The / rule worked, for the people who obeyed it. | तीनों लौट पड़े। ये बात याद रखिए। / जिन्होंने नियम माना, उनके लिए वो काम आया। |
| 76 | 04:40.903–04:43.740 | At one-seventeen, the / journalist Jon Krakauer, | दोपहर 1:17 पर, पत्रकार जॉन क्राकाउर, |
| 77 | 04:43.780–04:48.043 | climbing as one of Hall's clients, / left the summit by his own watch. | जो हॉल के क्लाइंट बनकर चढ़ रहे थे, / अपनी घड़ी के हिसाब से चोटी से रवाना हुए। |
| 78 | 04:48.493–04:52.603 | The rule said one o'clock. Some / on the mountain had heard two. | नियम था 1 बजे का। पर पहाड़ पर / कुछ लोगों ने 2 बजे सुना था। |
| 79 | 04:52.953–04:54.473 | The accounts don't agree. | बयान आपस में मेल नहीं खाते। |
| 80 | 04:55.313–04:59.193 | Either way, at two-ten, / Rob Hall was still on top. | जो भी हो, 2:10 पर / रॉब हॉल अब भी चोटी पर थे। |
| 81 | 05:00.023–05:05.883 | At two-thirty, Hall radioed base camp. / Doug Hansen, he said, was "just in sight." | ढाई बजे हॉल ने बेस कैंप को रेडियो किया। / उन्होंने कहा, डग हैन्सन "बस नज़र आ रहे हैं।" |
| 82 | 05:06.243–05:09.213 | Hall had a rule. One o'clock. Turn around. | हॉल का नियम था। 1 बजे। वापस मुड़ो। |
| 83 | 05:10.053–05:12.200 | But Hansen had been here before. | लेकिन हैन्सन यहाँ पहले भी आ चुके थे। |
| 84 | 05:12.240–05:15.340 | A year earlier, on Hall's own expedition, | एक साल पहले, हॉल के ही अभियान में, |
| 85 | 05:15.380–05:19.553 | he'd been forced to turn back three / hundred and thirty feet below this summit. | उन्हें इसी चोटी से 330 फ़ुट नीचे / से लौटना पड़ा था। |
| 86 | 05:19.983–05:24.183 | And Hall knew it. He was the one / who'd talked Hansen into coming back. | और हॉल ये जानते थे। हैन्सन को दोबारा / आने के लिए उन्होंने ही मनाया था। |
| 87 | 05:25.023–05:27.083 | So he waited. | तो उन्होंने इंतज़ार किया। |
| 88 | 05:28.333–05:31.460 | After three o'clock, Doug Hansen / finally reached the summit. | 3 बजे के बाद, आख़िरकार / डग हैन्सन चोटी पर पहुँचे। |
| 89 | 05:31.500–05:32.843 | The deadline had passed. | डेडलाइन निकल चुकी थी। |
| 90 | 05:33.393–05:38.203 | The summit had been reached. And Hall / had now waited more than an hour. | चोटी हासिल हो चुकी थी। और हॉल अब तक / एक घंटे से ज़्यादा इंतज़ार कर चुके थे। |
| 91 | 05:39.053–05:44.173 | But while Hall waited, something else / was changing. Something you can't see. | पर जब हॉल इंतज़ार कर रहे थे, कुछ और / बदल रहा था। कुछ ऐसा, जो दिखता नहीं। |
| 92 | 05:44.923–05:48.523 | The air pressure over Everest / had been falling for days. | एवरेस्ट के ऊपर हवा का दबाव / कई दिनों से गिर रहा था। |
| 93 | 05:51.776–05:55.146 | So why would the most careful guide / on the mountain break his own rule? | तो पहाड़ का सबसे सावधान गाइड / अपना ही नियम क्यों तोड़ेगा? |
| 94 | 05:55.996–05:58.696 | The answer isn't only about mountains. | इसका जवाब सिर्फ़ पहाड़ों तक सीमित नहीं। |
| 95 | 05:59.546–06:03.900 | Safety researchers have a name / for it: plan continuation. | सुरक्षा पर शोध करने वाले इसे कहते हैं: / प्लान कंटिन्युएशन, यानी योजना पर अड़े रहना। |
| 96 | 06:03.940–06:09.166 | People keep following a plan after the / conditions that made it safe have changed. | जिन हालात में योजना सुरक्षित थी, वो बदल / जाते हैं, फिर भी लोग उसी पर चलते रहते हैं। |
| 97 | 06:10.016–06:14.720 | Researchers at MIT then watched real / flights approaching a busy airport through | एमआईटी के शोधकर्ताओं ने एक व्यस्त एयरपोर्ट / की ओर बढ़ती असली उड़ानों को देखा, |
| 98 | 06:14.760–06:16.020 | thunderstorms. | आँधी-तूफ़ान के बीच। |
| 99 | 06:16.060–06:17.780 | When a storm was in the way, | जब रास्ते में तूफ़ान होता, |
| 100 | 06:17.820–06:19.920 | planes running more than / fifteen minutes late | तो 15 मिनट से ज़्यादा / लेट चल रहे विमान |
| 101 | 06:19.960–06:22.646 | flew straight into it about half the time. | क़रीब आधी बार सीधे उसी में घुस गए। |
| 102 | 06:23.026–06:26.076 | Planes on schedule? / About one time in seven. | और समय पर चल रहे विमान? / सात में से क़रीब एक बार। |
| 103 | 06:26.926–06:29.486 | Close to the goal. Behind the clock. | मंज़िल क़रीब। वक़्त से पीछे। |
| 104 | 06:29.996–06:32.406 | That's when good people keep going. | यही वो पल है, जब अच्छे-भले लोग भी / बढ़ते चले जाते हैं। |
| 105 | 06:33.656–06:35.880 | Everest has its own version of this data. | एवरेस्ट के पास भी ऐसे ही आँकड़े हैं। |
| 106 | 06:35.920–06:41.600 | A study of every Everest death from / 1921 to 2006 found that climbers | एक अध्ययन ने 1921 से 2006 तक / एवरेस्ट पर हुई हर मौत को खंगाला। जो पर्वतारोही |
| 107 | 06:41.640–06:44.220 | who died after summiting / had reached the top | चोटी छूकर लौटते हुए मारे गए, / वे चोटी पर पहुँचे थे |
| 108 | 06:44.260–06:47.026 | at a median of one to / two in the afternoon. | आम तौर पर / दोपहर 1 से 2 बजे के बीच। |
| 109 | 06:47.396–06:50.076 | Those who survived: nine / to ten in the morning. | और जो बच गए: / सुबह 9 से 10 बजे के बीच। |
| 110 | 06:50.926–06:54.836 | None of this makes Hall careless. / The plan was right when it was made. | इसका मतलब ये नहीं कि हॉल लापरवाह थे। / जब योजना बनी थी, तब वो सही थी। |
| 111 | 06:55.316–06:57.060 | Each extra minute felt small. | हर एक और मिनट मामूली-सा लगता था। |
| 112 | 06:57.100–07:02.186 | And every one of those minutes was / being judged by a brain short of oxygen. | और उनमें से हर मिनट को तौल रहा था / ऑक्सीजन की कमी से जूझता एक दिमाग़। |
| 113 | 07:03.437–07:05.512 | By four o'clock, snow was falling. | 4 बजे तक बर्फ़ गिरने लगी थी। |
| 114 | 07:06.062–07:07.500 | A weather study would later conclude | बाद में मौसम पर हुई एक स्टडी |
| 115 | 07:07.540–07:11.582 | that the falling pressure / "should have provided a warning." | इस नतीजे पर पहुँची कि गिरता दबाव / "चेतावनी का संकेत होना चाहिए था।" |
| 116 | 07:12.332–07:16.760 | At around four-fifteen, the accounts / say four-fifteen or four-thirty-one, | क़रीब सवा 4 बजे, बयानों में / 4:15 भी है और 4:31 भी, |
| 117 | 07:16.800–07:19.487 | Hall came on the radio from / above the Hillary Step. | हिलेरी स्टेप के ऊपर से / हॉल की आवाज़ रेडियो पर आई। |
| 118 | 07:19.897–07:22.347 | He and Hansen needed oxygen. | उन्हें और हैन्सन को ऑक्सीजन चाहिए थी। |
| 119 | 07:23.177–07:26.500 | There were full bottles waiting at / the South Summit, just below them. | ठीक नीचे, साउथ समिट पर / ऑक्सीजन की भरी बोतलें रखी थीं। |
| 120 | 07:26.540–07:29.500 | But according to Krakauer, / Hall's guide Andy Harris, | लेकिन क्राकाउर के मुताबिक़, / हॉल के गाइड एंडी हैरिस ने, |
| 121 | 07:29.540–07:34.147 | himself starved of oxygen, broke in / to say the bottles there were empty. | जो ख़ुद ऑक्सीजन की कमी से जूझ रहे थे, / बीच में टोककर कहा, वहाँ बोतलें ख़ाली हैं। |
| 122 | 07:34.877–07:36.077 | They weren't. | वो ख़ाली नहीं थीं। |
| 123 | 07:38.277–07:40.340 | From his camp on a nearby peak, | पास की एक चोटी पर बने अपने कैंप से, |
| 124 | 07:40.380–07:44.200 | Hall's fellow guide Guy Cotter / radioed again and again: | हॉल के साथी गाइड गाय कॉटर / बार-बार रेडियो पर कहते रहे: |
| 125 | 07:44.240–07:47.957 | leave Hansen, save yourself. Hall stayed. | हैन्सन को छोड़ो, अपनी जान बचाओ। / हॉल वहीं रुके रहे। |
| 126 | 07:49.207–07:51.560 | At five-thirty, Lopsang, coming down, | साढ़े 5 बजे, नीचे उतरते लोपसांग ने |
| 127 | 07:51.600–07:55.347 | saw Andy Harris at the South Summit, / climbing back up toward Hall. | एंडी हैरिस को साउथ समिट पर देखा, / हॉल की ओर वापस ऊपर चढ़ते हुए। |
| 128 | 07:55.727–07:58.700 | Lopsang was the last survivor to see him. | ज़िंदा बचे लोगों में, उन्हें आख़िरी बार / लोपसांग ने ही देखा। |
| 129 | 07:58.740–07:59.940 | The next morning, | अगली सुबह, |
| 130 | 07:59.980–08:03.267 | Hall said on the radio that Harris / had been with him in the night. | हॉल ने रेडियो पर बताया कि / रात में हैरिस उनके साथ थे। |
| 131 | 08:03.767–08:05.807 | Andy Harris was never found. | एंडी हैरिस का कभी पता नहीं चला। |
| 132 | 08:08.057–08:12.647 | Then the storm arrived in full. Winds / of around seventy miles an hour. | फिर तूफ़ान पूरे ज़ोर से आ पहुँचा। / क़रीब 70 मील प्रति घंटे की हवाएँ। |
| 133 | 08:13.497–08:17.160 | Below, a group of climbers led / by Fischer's guide Neal Beidleman | नीचे, फ़िशर के गाइड नील बीडलमैन की / अगुवाई में पर्वतारोहियों का एक दल |
| 134 | 08:17.200–08:21.537 | got lost on the South Col in the / whiteout, unable to find the tents. | साउथ कोल पर सफ़ेद धुंध में भटक गया; / टेंट कहीं नहीं मिल रहे थे। |
| 135 | 08:21.997–08:25.680 | Eleven people huddled together near / the edge of the Kangshung Face, | कांगशुंग फ़ेस के किनारे के पास / 11 लोग एक-दूसरे से सटकर बैठे रहे, |
| 136 | 08:25.720–08:27.920 | waiting for a gap in the storm. | इस इंतज़ार में कि तूफ़ान ज़रा थमे। |
| 137 | 08:27.960–08:31.777 | When the sky cleared around / midnight, some of them staggered in. | आधी रात के आसपास आसमान साफ़ हुआ, तो / उनमें से कुछ लड़खड़ाते हुए कैंप पहुँचे। |
| 138 | 08:32.617–08:35.120 | Fischer's other guide, Anatoli Boukreev, | फ़िशर के दूसरे गाइड, अनातोली बुक्रीव, |
| 139 | 08:35.160–08:37.360 | who had come down early / and without oxygen, | जो पहले ही, बिना ऑक्सीजन के, / नीचे आ चुके थे, |
| 140 | 08:37.400–08:40.757 | went out alone into the storm / and brought back three of them. | अकेले तूफ़ान में निकले, / और उनमें से तीन को वापस ले आए। |
| 141 | 08:41.187–08:46.757 | Two of Hall's clients were left out on / the ice: Beck Weathers and Yasuko Namba. | हॉल के दो क्लाइंट बाहर बर्फ़ पर ही रह गए: / बेक वेदर्स और यासुको नाम्बा। |
| 142 | 08:47.587–08:51.757 | Higher up, Scott Fischer had / collapsed. Lopsang stayed with him. | और ऊपर, स्कॉट फ़िशर बेदम होकर गिर पड़े थे। / लोपसांग उनके साथ रुके। |
| 143 | 08:52.107–08:53.440 | In his own words: | उन्हीं के शब्दों में: |
| 144 | 08:53.480–08:57.220 | "From the South Summit I physically / dragged him down until he could go | "साउथ समिट से मैं उन्हें ख़ुद घसीटकर / नीचे लाया, जब तक वे और आगे |
| 145 | 08:57.260–09:02.717 | no further. There I waited with / Scott, determined to save him or die. | नहीं जा सके। वहाँ मैं स्कॉट के साथ रुका, / ठानकर कि या तो उन्हें बचाऊँगा, या मरूँगा। |
| 146 | 09:03.547–09:05.900 | Finally, he threatened me to save myself, | आख़िर उन्होंने मुझे धमकी दी कि / मैं अपनी जान बचाऊँ, |
| 147 | 09:05.940–09:09.887 | saying that if I did not go down, / he would jump to his death." | कहा कि अगर मैं नीचे नहीं गया, / तो वे कूदकर जान दे देंगे।" |
| 148 | 09:10.717–09:14.000 | The Taiwanese team leader / Makalu Gau, stranded near them, | ताइवानी टीम के लीडर मकालू गाउ, / जो उनके पास ही फँसे थे, |
| 149 | 09:14.040–09:18.267 | later described a Sherpa dragging / Fischer, shouting: "Scott, move, move!" | बाद में बताया कि एक शेरपा फ़िशर को घसीट / रहे थे, चिल्लाते हुए: "स्कॉट, चलो, चलो!" |
| 150 | 09:18.727–09:21.360 | What isn't disputed: Lopsang went down. | इतना तय है: लोपसांग नीचे उतर आए। |
| 151 | 09:21.400–09:23.997 | Fischer and Gau stayed on / the mountain that night. | फ़िशर और गाउ / उस रात पहाड़ पर ही रहे। |
| 152 | 09:24.837–09:28.180 | At two-forty-six in the / morning, Guy Cotter, on Pumori, | तड़के 2:46 पर, / पुमोरी पर मौजूद गाय कॉटर ने |
| 153 | 09:28.220–09:30.300 | heard a broken transmission. | रेडियो पर एक टूटा-फूटा संदेश सुना। |
| 154 | 09:30.340–09:34.537 | It might have been Hall, saying something / like: "Keep moving! Keep going!" | शायद हॉल थे, जो कुछ ऐसा कह रहे थे: / "चलते रहो! बढ़ते रहो!" |
| 155 | 09:35.367–09:39.697 | At four-forty-three, Hall called / again. He had reached the South Summit. | सुबह 4:43 पर हॉल ने फिर रेडियो किया। / वे साउथ समिट तक पहुँच गए थे। |
| 156 | 09:40.047–09:43.760 | It had taken him more than twelve / hours to come down a stretch of ridge | चोटी की धार के जिस हिस्से को उतरने में / उन्हें 12 घंटे से ज़्यादा लगे थे, |
| 157 | 09:43.800–09:47.777 | that descending climbers / usually cover in half an hour. | उसे उतरने वाले पर्वतारोही आम तौर पर / आधे घंटे में तय कर लेते हैं। |
| 158 | 09:48.607–09:51.360 | When base camp asked / about Doug, Hall said: | बेस कैंप ने डग के बारे में पूछा, / तो हॉल ने कहा: |
| 159 | 09:51.400–09:54.197 | "Doug's not with us / anymore; Doug's not here." | "डग अब हमारे साथ नहीं है; / डग यहाँ नहीं है।" |
| 160 | 09:56.447–09:59.200 | And at first light, down on the Col, | और पौ फटते ही, नीचे साउथ कोल पर, |
| 161 | 09:59.240–10:02.677 | someone would have to decide / who could still be saved. | किसी को फ़ैसला करना था / कि अब भी किसे बचाया जा सकता है। |
| 162 | 10:06.925–10:07.860 | Early that morning, | उस सुबह तड़के, |
| 163 | 10:07.900–10:08.500 | Stuart Hutchison | स्टुअर्ट हचिसन |
| 164 | 10:08.540–10:12.300 | and a team of Sherpas went out onto / the Col to look for Beck Weathers | और शेरपाओं का एक दल, साउथ कोल पर / बेक वेदर्स |
| 165 | 10:12.340–10:13.685 | and Yasuko Namba. | और यासुको नाम्बा को ढूँढने निकले। |
| 166 | 10:14.525–10:16.785 | He found them. Twenty feet apart. | उन्होंने दोनों को ढूँढ लिया। / एक-दूसरे से 20 फ़ुट के फ़ासले पर। |
| 167 | 10:17.625–10:22.505 | Namba's skin was the colour of porcelain. / Weathers' face was caked in frost. | नाम्बा की त्वचा चीनी मिट्टी जैसी सफ़ेद थी। / वेदर्स के चेहरे पर पाले की परत जमी थी। |
| 168 | 10:22.925–10:27.645 | "She was very near death," Hutchison / said. "I didn't know what to do." | "वे मौत के बेहद क़रीब थीं," हचिसन ने कहा। / "मुझे समझ नहीं आया कि क्या करूँ।" |
| 169 | 10:28.025–10:29.400 | Weathers, he said, | और वेदर्स, उनके शब्दों में, |
| 170 | 10:29.440–10:33.495 | "was as close to death as a person / can be and still be breathing." | "मौत के इतने क़रीब थे, जितना कोई / साँस लेते हुए हो सकता है।" |
| 171 | 10:34.325–10:37.140 | Hutchison turned to / the Sherpas for advice. | हचिसन ने शेरपाओं से सलाह माँगी। |
| 172 | 10:37.180–10:41.815 | Lhakpa Chhiri, an Everest veteran, / urged him to leave them where they lay. | एवरेस्ट के अनुभवी ल्हाक्पा छिरी ने ज़ोर देकर / कहा कि दोनों को जहाँ हैं, वहीं छोड़ दें। |
| 173 | 10:42.305–10:44.760 | As Krakauer reported his reasoning: | क्राकाउर ने उनका तर्क कुछ यूँ बताया: |
| 174 | 10:44.800–10:47.500 | even if they could be / dragged back to the tents, | अगर उन्हें घसीटकर टेंट तक ले भी आएँ, |
| 175 | 10:47.540–10:50.240 | they would die before they / could be carried down, | तो नीचे ले जाने से पहले ही / उनकी मौत हो जाएगी, |
| 176 | 10:50.280–10:53.585 | and trying would put everyone / else on the Col at risk. | और ऐसी कोशिश साउथ कोल पर मौजूद / बाक़ी सबकी जान ख़तरे में डाल देगी। |
| 177 | 10:53.935–10:55.795 | Hutchison decided he was right. | हचिसन ने माना कि वे सही हैं। |
| 178 | 10:56.625–10:59.780 | But understanding that / someone is dying is one thing. | लेकिन ये समझना कि कोई मर रहा है, / एक बात है। |
| 179 | 10:59.820–11:02.725 | Deciding that nothing more / can be done is another. | और ये तय करना कि अब कुछ नहीं / हो सकता, बिल्कुल दूसरी। |
| 180 | 11:03.205–11:07.780 | Most of the climbers on the Col were going / to struggle just to get themselves down. | साउथ कोल पर ज़्यादातर पर्वतारोहियों के लिए / ख़ुद नीचे उतर पाना ही बड़ी जद्दोजहद थी। |
| 181 | 11:07.820–11:09.825 | No one had strength to spare. | किसी के पास बाँटने को ताक़त नहीं थी। |
| 182 | 11:10.655–11:12.865 | They let Weathers and Namba be. | उन्होंने वेदर्स और नाम्बा को / वहीं रहने दिया। |
| 183 | 11:14.115–11:17.980 | Jon Krakauer would later call / it "a classic act of triage." | जॉन क्राकाउर ने बाद में इसे कहा / "ट्राइएज की एक क्लासिक मिसाल।" |
| 184 | 11:18.400–11:20.720 | And when Hutchison told the others, | और जब हचिसन ने बाक़ी लोगों को बताया, |
| 185 | 11:20.760–11:24.230 | "nobody doubted that it was / the correct thing to do." | "किसी को शक नहीं था / कि यही करना सही था।" |
| 186 | 11:25.070–11:29.820 | Nobody doubted the decision. But that / didn't make it any less devastating. | फ़ैसले पर किसी को शक नहीं था। पर इससे / उसका दर्द ज़रा भी कम नहीं हुआ। |
| 187 | 11:31.072–11:35.740 | Mountain-rescue doctors have a scale / for what severe cold does to the body. | पहाड़ों में रेस्क्यू करने वाले डॉक्टरों के पास / भीषण ठंड का असर नापने का एक पैमाना है। |
| 188 | 11:35.780–11:39.612 | At one stage, a person / is unconscious but alive. | एक चरण में इंसान बेहोश होता है, / पर ज़िंदा। |
| 189 | 11:40.042–11:43.400 | At the next, the medical / term is "apparent death": | उसके अगले चरण का मेडिकल नाम है / "अपैरेंट डेथ", यानी मौत जैसी हालत: |
| 190 | 11:43.440–11:45.852 | no signs of life that anyone can find. | ज़िंदगी का कोई भी लक्षण पकड़ में नहीं आता। |
| 191 | 11:46.702–11:49.880 | As body temperature falls / toward twenty-eight degrees, | जैसे-जैसे शरीर का तापमान / 28 डिग्री की ओर गिरता है, |
| 192 | 11:49.920–11:51.980 | the heart can slow to / half its normal rate, | दिल की धड़कन / आधी रह सकती है, |
| 193 | 11:52.020–11:55.140 | and breathing can become / so faint it's missed. | और साँस इतनी धीमी हो सकती है / कि पकड़ में ही न आए। |
| 194 | 11:55.180–11:58.522 | Rescuers today are taught to / check for up to a full minute. | आज बचावकर्मियों को सिखाया जाता है कि / पूरे एक मिनट तक जाँच करें। |
| 195 | 11:59.372–12:03.600 | And judging how cold someone is just by / looking is hard even for trained medics. | कोई कितना ठंडा पड़ चुका है, ये सिर्फ़ देखकर / आँकना, ट्रेंड मेडिक्स के लिए भी मुश्किल है। |
| 196 | 12:03.640–12:06.360 | In one hundred and / eighty-three published cases, | 183 प्रकाशित मामलों में, |
| 197 | 12:06.400–12:09.852 | the bedside judgement was / right only about half the time. | मौक़े पर लगाया गया अंदाज़ा / क़रीब आधी बार ही सही निकला। |
| 198 | 12:10.702–12:17.192 | That's why rescue medicine has a rule: no / one is dead until they are warm and dead. | इसीलिए रेस्क्यू मेडिसिन का नियम है: / गर्म करने के बाद भी जो मरा हो, वही मरा है। |
| 199 | 12:18.042–12:22.140 | There were doctors on the Col, but / no hospital, no way to warm anyone, | साउथ कोल पर डॉक्टर थे, पर न अस्पताल था, / न किसी को गर्म करने का कोई ज़रिया, |
| 200 | 12:22.180–12:26.152 | and no time. They made the call / almost anyone would have made. | और न वक़्त। उन्होंने वही फ़ैसला किया / जो लगभग कोई भी करता। |
| 201 | 12:27.002–12:30.092 | Late that afternoon, / Beck Weathers stood up. | उस दिन ढलती दोपहर में, / बेक वेदर्स उठ खड़े हुए। |
| 202 | 12:32.342–12:34.182 | He walked into camp on his own. | और ख़ुद चलकर कैंप तक पहुँच गए। |
| 203 | 12:35.032–12:39.162 | And high above him, Rob / Hall was still alive. | और उनसे बहुत ऊपर, / रॉब हॉल अब भी ज़िंदा थे। |
| 204 | 12:41.412–12:42.640 | On the morning of the eleventh, | 11 मई की सुबह, |
| 205 | 12:42.680–12:48.382 | Ang Dorje and Lhakpa Chhiri climbed back / up toward Hall with oxygen and a thermos. | आंग दोरजे और ल्हाक्पा छिरी ऑक्सीजन और / थर्मस लेकर फिर हॉल की ओर चढ़े। |
| 206 | 12:48.802–12:53.120 | The wind stopped them somewhere between a / hundred and two hundred metres below him. | हवा ने उन्हें हॉल से क़रीब 100 से 200 मीटर / नीचे ही रोक दिया। |
| 207 | 12:53.160–12:54.752 | The accounts differ. | बयान अलग-अलग हैं। |
| 208 | 12:55.592–12:58.040 | Hall, on the radio, was / still trying to sound fine: | रेडियो पर हॉल अब भी / ठीक-ठाक सुनाई देने की कोशिश कर रहे थे: |
| 209 | 12:58.080–13:02.320 | "Just send a couple of the boys up / with a big thermos of something hot, | "बस दो लड़कों को एक बड़े थर्मस में / कुछ गरमा-गरम देकर ऊपर भेज दो, |
| 210 | 13:02.360–13:03.652 | then I'll be fine." | फिर मैं ठीक हो जाऊँगा।" |
| 211 | 13:05.482–13:09.460 | At six-twenty that evening, base / camp patched him through to his wife, | उस शाम 6:20 पर, बेस कैंप ने / उनकी बात उनकी पत्नी से करवाई, |
| 212 | 13:09.500–13:13.572 | Jan Arnold, in New Zealand. She was seven / months pregnant with their first child. | न्यूज़ीलैंड में जैन आर्नल्ड से, जो पहले / बच्चे के साथ सात महीने की गर्भवती थीं। |
| 213 | 13:14.412–13:18.702 | "Hi, my sweetheart," he said. "I hope / you're tucked up in a nice warm bed." | "हाय, मेरी जान," उन्होंने कहा। / "उम्मीद है तुम गर्म बिस्तर में दुबकी हो।" |
| 214 | 13:19.532–13:24.052 | His last words to her were: "I love / you. Sleep well, my sweetheart. | उनके आख़िरी शब्द थे: "प्यार करता हूँ तुमसे। / चैन से सोना, मेरी जान। |
| 215 | 13:24.422–13:26.042 | Please don't worry too much." | ज़्यादा फ़िक्र मत करना।" |
| 216 | 13:26.782–13:29.062 | Nobody heard from Rob Hall again. | उसके बाद, रॉब हॉल की आवाज़ / फिर कभी नहीं आई। |
| 217 | 13:31.312–13:32.940 | On the north side of the mountain, | पहाड़ के उत्तरी ओर, |
| 218 | 13:32.980–13:36.780 | the same storm caught three / climbers from India's border police: | उसी तूफ़ान ने भारत-तिब्बत सीमा पुलिस / (ITBP) के तीन पर्वतारोहियों को घेर लिया: |
| 219 | 13:36.820–13:40.392 | Tsewang Smanla, Dorje / Morup and Tsewang Paljor. | त्सेवांग स्मानला, दोरजे मोरुप / और त्सेवांग पालजोर। |
| 220 | 13:40.892–13:44.572 | They had radioed that they'd reached / the top. None of them came down. | उन्होंने रेडियो पर चोटी पर पहुँचने की ख़बर दी। / तीनों में से कोई लौटकर नहीं आया। |
| 221 | 13:45.402–13:49.460 | In two days, eight people died on / Everest: Rob Hall, Andy Harris, | दो दिनों में एवरेस्ट पर आठ लोगों की / जान गई: रॉब हॉल, एंडी हैरिस, |
| 222 | 13:49.500–13:54.222 | Doug Hansen, Yasuko Namba, Scott / Fischer, and the three Indian climbers. | डग हैन्सन, यासुको नाम्बा, स्कॉट फ़िशर, / और तीनों भारतीय पर्वतारोही। |
| 223 | 13:54.572–13:58.802 | Dorje Morup is still on the mountain. / India now plans to bring him home. | दोरजे मोरुप आज भी पहाड़ पर ही हैं। / भारत की योजना अब उन्हें घर लाने की है। |
| 224 | 13:59.632–14:03.500 | On May the thirteenth, a pilot / from the Royal Nepalese Army, | 13 मई को, शाही नेपाली सेना के एक पायलट, |
| 225 | 14:03.540–14:05.040 | Lieutenant Colonel Madan K.C., | लेफ़्टिनेंट कर्नल मदन के.सी., |
| 226 | 14:05.080–14:09.002 | flew a stripped-down helicopter / above the Khumbu Icefall. | सामान उतारकर हल्का किया गया एक हेलिकॉप्टर / खुंबू आइसफ़ॉल के ऊपर उड़ा ले गए। |
| 227 | 14:09.472–14:12.280 | Civilian operators had / turned the job down. | सिविलियन ऑपरेटर / ये काम करने से मना कर चुके थे। |
| 228 | 14:12.320–14:16.482 | He said later he pushed the helicopter / "beyond its recommended limits." | बाद में उन्होंने बताया, हेलिकॉप्टर को वे / "उसकी तय सीमाओं से आगे" ले गए थे। |
| 229 | 14:17.312–14:19.780 | "There was no place for / us to land," he said, | "उतरने के लिए कोई जगह नहीं थी," / उन्होंने कहा, |
| 230 | 14:19.820–14:23.100 | "but somehow, we managed / and picked up the climbers." | "फिर भी किसी तरह हमने कर दिखाया, / और पर्वतारोहियों को उठा लिया।" |
| 231 | 14:23.140–14:26.192 | He flew out Makalu Gau and Beck Weathers. | वे मकालू गाउ और बेक वेदर्स को / वहाँ से निकाल लाए। |
| 232 | 14:26.622–14:28.682 | Weathers lost his right hand. | वेदर्स ने अपना दायाँ हाथ खो दिया। |
| 233 | 14:29.512–14:31.332 | And Lopsang Jangbu? | और लोपसांग जांगबू? |
| 234 | 14:31.682–14:35.182 | That August he published his / own account of that night. | उसी अगस्त में, उन्होंने उस रात का / अपना ब्योरा छपवाया। |
| 235 | 14:36.032–14:38.460 | A month later, on / September the twenty-first, | एक महीने बाद, 21 सितंबर को, |
| 236 | 14:38.500–14:42.720 | an avalanche on the Lhotse Face, / on the same route to the South Col, | ल्होत्से फ़ेस पर, साउथ कोल के / उसी रास्ते पर, एक हिमस्खलन ने |
| 237 | 14:42.760–14:45.062 | killed him and two other climbers. | उनकी और दो दूसरे पर्वतारोहियों की / जान ले ली। |
| 238 | 14:45.522–14:47.237 | His body was not found. | उनका शव नहीं मिला। |
| 239 | 14:48.487–14:50.362 | He left a two-month-old child. | पीछे रह गया उनका दो महीने का बच्चा। |
| 240 | 14:51.612–14:55.700 | Three of Rob Hall's clients turned / around because of the one o'clock rule. | रॉब हॉल के तीन क्लाइंट / 1 बजे वाले नियम की वजह से लौट आए थे। |
| 241 | 14:55.740–14:57.492 | They never reached the summit. | वे कभी चोटी तक नहीं पहुँचे। |
| 242 | 14:57.922–14:59.232 | They all made it home. | पर तीनों सही-सलामत घर पहुँचे। |
| 243 | 15:00.082–15:03.180 | For a month, Hall had / drilled his team on one rule: | एक महीने तक, हॉल ने अपनी टीम को / एक ही नियम रटवाया था: |
| 244 | 15:03.220–15:05.820 | pick a turnaround time and keep it. | वापसी का वक़्त तय करो, और उस पर टिके रहो। |
| 245 | 15:05.860–15:10.212 | Getting up takes determination; the / trick is getting back down alive. | ऊपर चढ़ने के लिए पक्का इरादा चाहिए; / असली हुनर है ज़िंदा लौट आना। |
| 246 | 15:11.062–15:15.040 | But at 2:10 p.m., with / Doug Hansen still climbing, | लेकिन दोपहर 2:10 पर, / जब डग हैन्सन अभी चढ़ ही रहे थे, |
| 247 | 15:15.080–15:17.812 | Hall faced a choice no / rule could make for him. | हॉल के सामने एक ऐसा फ़ैसला था, / जो कोई नियम उनके लिए नहीं कर सकता था। |
| 248 | 15:18.202–15:22.672 | Turn around. Or wait for the client / he had talked into coming back. | लौट जाएँ। या उस क्लाइंट का इंतज़ार करें, / जिसे वे ख़ुद मनाकर वापस लाए थे। |
| 249 | 15:23.522–15:24.987 | He waited. | उन्होंने इंतज़ार किया। |
| 250 | 15:27.237–15:29.432 | And neither man made it home. | और दोनों में से कोई घर नहीं लौटा। |
| 251 | 15:30.282–15:34.342 | So forget what you know about how this / story ends. Put yourself on that summit. | तो भूल जाइए कि ये कहानी कैसे ख़त्म हुई। / ख़ुद को उस चोटी पर रखकर देखिए। |
| 252 | 15:35.192–15:38.340 | It's 2:10 p.m. The / turnaround is long gone. | दोपहर के 2:10 हैं। / वापसी का वक़्त कब का निकल चुका। |
| 253 | 15:38.380–15:40.902 | Clouds are building in the valleys below. | नीचे घाटियों में बादल घिर रहे हैं। |
| 254 | 15:41.412–15:44.592 | And Doug Hansen is still / out there, just below you. | और डग हैन्सन अब भी वहीं हैं, / बस आपसे थोड़ा नीचे। |
| 255 | 15:45.442–15:48.332 | You can go down. Or you can wait. | आप नीचे उतर सकते हैं। / या इंतज़ार कर सकते हैं। |
| 256 | 15:49.082–15:50.522 | What would you have done? | आप क्या करते? |
| 257 | 15:53.272–15:55.340 | There's one last thing worth remembering. | एक आख़िरी बात, जो याद रखने लायक़ है। |
| 258 | 15:55.380–15:57.120 | His widow, Jan Arnold, | उनकी विधवा पत्नी, जैन आर्नल्ड, |
| 259 | 15:57.160–15:58.620 | has said Rob Hall insisted | बताती हैं कि रॉब हॉल का ज़ोर रहता था |
| 260 | 15:58.660–16:02.532 | that everyone on his expedition / knew the name of every Sherpa. | कि अभियान का हर सदस्य / हर शेरपा का नाम जाने। |
| 261 | 16:02.902–16:05.552 | For him, it was a matter of respect. | उनके लिए ये इज़्ज़त की बात थी। |
| 262 | 16:06.402–16:08.660 | Not just the guides / who made the headlines. | सिर्फ़ वो गाइड नहीं, जो सुर्ख़ियों में आए। |
| 263 | 16:08.700–16:11.752 | Not just the climbers whose / stories became famous. | सिर्फ़ वो पर्वतारोही नहीं, / जिनकी कहानियाँ मशहूर हुईं। |
| 264 | 16:12.232–16:14.542 | The people who made the climb possible. | बल्कि वो लोग, / जिनकी बदौलत ये चढ़ाई मुमकिन हुई। |
| 265 | 16:15.392–16:16.660 | So before we leave Everest, | तो एवरेस्ट से विदा लेने से पहले, |
| 266 | 16:16.700–16:21.542 | here are the climbing Sherpas of both / teams, Hall's and Scott Fischer's. | ये हैं दोनों टीमों के पर्वतारोही शेरपा, / हॉल की, और स्कॉट फ़िशर की। |
| 267 | 16:22.792–16:24.292 | Ang Dorje. | आंग दोरजे |
| 268 | 16:25.042–16:26.857 | Lhakpa Chhiri. | ल्हाक्पा छिरी |
| 269 | 16:28.107–16:29.307 | Kami. | कामी |
| 270 | 16:29.847–16:31.597 | Ngawang Norbu. | नवांग नोर्बू |
| 271 | 16:32.847–16:34.047 | Tenzing. | तेनज़िंग |
| 272 | 16:34.297–16:35.497 | Arita. | अरिता |
| 273 | 16:35.852–16:37.052 | Chuldum. | छुल्दुम |
| 274 | 16:38.047–16:39.647 | Lopsang Jangbu. | लोपसांग जांगबू |
| 275 | 16:40.397–16:42.057 | Ngawang Topche. | नवांग तोपचे |
| 276 | 16:43.307–16:44.837 | Tashi Tshering. | ताशी छिरिंग |
| 277 | 16:45.587–16:47.252 | Ngawang Dorje. | नवांग दोरजे |
| 278 | 16:48.502–16:50.117 | Ngawang Sya Kya. | नवांग स्या क्या |
| 279 | 16:50.867–16:52.367 | Ngawang Tendi. | नवांग तेंदी |
| 280 | 16:53.117–16:54.372 | Big Pemba. | बिग पेम्बा |
| 281 | 16:55.622–16:59.862 | Fourteen names. Not background / characters. Not footnotes. | 14 नाम। सिर्फ़ पृष्ठभूमि के किरदार नहीं। / हाशिये पर लिखे नाम नहीं। |
| 282 | 17:00.712–17:03.732 | People who were there. / People who mattered. | वो लोग, जो वहाँ थे। / वो लोग, जो मायने रखते थे। |
| 283 | 17:04.172–17:06.552 | And people who deserve to be remembered. | और वो लोग, जिन्हें याद रखा जाना चाहिए। |

## Added 31 Oct 2026 (narration v4): cues 13–15, the promise line after the cold open
New translations written for this line (not yet reviewed by a native speaker). Please check cues 13–15 in `captions_hi.srt`.

## Added 2 Nov 2026 (narration v5): cues 255–256, the closing "Next on Decision Altitude: Lukla… Subscribe" line
New translations, not yet reviewed by a native speaker.

## Changed 5 Nov 2026 (narration v7): cue 258, the next episode is now Manaslu, 2022 (was Lukla)
English: "Next on Decision Altitude: Manaslu, / 2022, the ski down from the top." New Hindi subtitle (NOT reviewed by a native
speaker): "Decision Altitude पर अगली बार: मनास्लू, 2022, / चोटी से स्की करते हुए नीचे।" (the creator's draft wording). Note the
Hindi DUB says it shorter ("मनास्लू, चोटी से स्की करके नीचे।", no spoken year, to fit the slot; see dub_hi/REVIEW.md); the
subtitle keeps the full draft. Cue 258/259 times moved to 16:02.68–16:08.44 / 16:08.48–16:10.96; the cue 259 text is unchanged.

## Added 2 Nov 2026 (narration v6): cues 116–118, the mid-video subscribe line before Chapter 4
New translations, not yet reviewed by a native speaker.
