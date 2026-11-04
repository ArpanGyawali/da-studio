# Episode 01, Everest 1996: Hindi dub script

Status: full dub rendered with voice B (Chatterbox Multilingual 'hi' + the synthetic hm_psi reference). Not reviewed by a native speaker yet (see `REVIEW.md`). 170 lines, one for each English line in `voice_test/full_v6/timings_v6.csv`; 170 of 170 end inside their window as rendered.

Timing per line: the Hindi line starts on the English line's start (offset in the CSV) and must end before the next English line starts (minus 0.25 s; a scripted pause is never used, >= 0.8 s is kept after a hook/visual pause, nothing extra before a mid-roll). Each entry shows the rendered Hindi length and how much room is left; a stretch is shown only where one was needed (per phrase, never outside 0.92-1.08).

Files: `lines_hi.py` holds the Hindi lines and notes. `build_dub.py` writes `dub_lines_hi.csv` with times, the fit check, source IDs from `script.md` and the shot on screen from `edit/edl_table.md`. `build_md.py` writes this page. If you change a line, edit `lines_hi.py` and run both scripts again.

## Style

The voice is a Hindi documentary narrator on YouTube: everyday Hindustani, short sentences when the tension rises, direct address ("याद रखिए", "ख़ुद को उस चोटी पर रखिए", "आप क्या करते?"), and English words where Indian speakers really use them. It stays calm and serious. There are no jokes, no slang about the dead or the injured, and no blame beyond what the English says. Real people get the respectful plural (हॉल थे, वो बोले). Numbers, dates and times are written as words, the way they are spoken. Every number, name, time and hedge matches the English line. Quotes are translated for meaning and keep their attribution.

### Words left in English (glossary)

| English | In the dub | Note |
| --- | --- | --- |
| turnaround time | टर्नअराउंड टाइम | Hindi वापसी का वक़्त where the slot is short (line 14) |
| deadline | डेडलाइन | |
| summit | चोटी (noun); समिट only in "समिट हो गया" (line 122) and साउथ समिट | |
| guide, client, team | गाइड, क्लाइंट, टीम | plural क्लाइंट्स, गाइड्स |
| oxygen, bottled oxygen | ऑक्सीजन, ऑक्सीजन सिलेंडर | the "bottles" at the South Summit are सिलेंडर |
| radio, call | रेडियो, कॉल | "radioed" = रेडियो किया |
| base camp, tent | बेस कैंप, टेंट | |
| expedition | एक्सपीडिशन | |
| plan, plan continuation | प्लान, प्लान कंटिन्युएशन | |
| study, data, researchers | स्टडी, डेटा, रिसर्चर्स | |
| flights, airport | फ़्लाइट्स, एयरपोर्ट; planes = विमान | |
| rescue, medical, apparent death | रेस्क्यू, मेडिकल, अपैरेंट डेथ | "apparent death" kept because it is the medical term |
| triage | ट्राइएज | inside Krakauer's quote |
| avalanche | एवलांच | |
| helicopter, pilot, civilian operators | हेलिकॉप्टर, सिविलियन ऑपरेटर | |
| storm | तूफ़ान | thunderstorms = तूफ़ान |
| whiteout | सफ़ेद धुंध | |
| footnotes, background characters | फ़ुटनोट, बैकग्राउंड के किरदार | |

Hindustani words used on purpose: फ़ैसला, हालात, ज़िंदगी, वक़्त, सूझबूझ, बहरहाल, बक़ौल, इज़्ज़त, सुर्ख़ियाँ, फ़िक्रमंद.

### Names (Devanagari spellings and how to say them)

Spellings follow `edit/captions_hi.srt` so the dub and the Hindi subtitles match. Two differ from the brief's examples: **डग हैन्सन** (the subtitles' spelling; हैंसन can come out of a TTS as a nasal vowel) and **जॉन क्राकाउर** (the subtitles' spelling; say KRACK-ow-er).

| Name | Devanagari | Say it | TTS risk |
| --- | --- | --- | --- |
| Rob Hall | रॉब हॉल | | |
| Doug Hansen | डग हैन्सन | HAN-sun | |
| Scott Fischer | स्कॉट फ़िशर | | |
| Lopsang Jangbu (Sherpa) | लोपसांग जांगबू | LOP-sang JAANG-boo | may say "लोप-सांगा" |
| Ang Dorje (Sherpa) | आंग दोरजे | UNG DOR-jay | |
| Lhakpa Chhiri (Sherpa) | ल्हाक्पा छिरी | LHAK-pa CHHI-ree | may split "ल-हाक्पा" |
| Ngawang (Sherpa first name) | नवांग | na-WANG (Nepali ङवाङ; Hindi usage नवांग) | |
| Tashi Tshering | ताशी छिरिंग | TAA-shee CHHI-ring | |
| Ngawang Sya Kya | नवांग स्या क्या | SYAA KYAA, two short syllables | may read क्या as the Hindi word "what" |
| Chuldum, Arita, Kami, Tenzing, Topche, Tendi, Norbu | छुल्दुम, अरिता, कामी, तेनज़िंग, तोपचे, तेंदी, नोर्बू | | |
| "Big" Pemba | बिग पेम्बा | "Big" stays in English | |
| Jon Krakauer | जॉन क्राकाउर | KRACK-ow-er | |
| Andy Harris | एंडी हैरिस | | |
| Guy Cotter | गाय कॉटर | GUY | गाय may be read as the Hindi word for cow: say it like "guy" |
| Neal Beidleman | नील बीडलमैन | BIDE-l-man (check) | |
| Anatoli Boukreev | अनातोली बुक्रीव | book-REE-ev | |
| Beck Weathers | बेक वेदर्स | | |
| Yasuko Namba | यासुको नाम्बा | | |
| Stuart Hutchison | स्टुअर्ट हचिसन | | |
| John Taske | जॉन टास्के | TAS-kee (check) | |
| Lou Kasischke | लू कासिश्के | ka-SISH-kee (check) | |
| Sandy Hill Pittman | सैंडी हिल पिटमैन | | |
| Makalu Gau | मकालू गाउ | GOW | |
| Jan Arnold | जैन आर्नल्ड | JAN | |
| Madan K.C. | मदन के सी | "के सी", the letters | |
| Tsewang Smanla, Dorje Morup, Tsewang Paljor | त्सेवांग स्मानला, दोरजे मोरुप, त्सेवांग पालजोर | TSE-wang | त्स cluster |
| Places | साउथ कोल, साउथ समिट, हिलेरी स्टेप, कांगशुंग फ़ेस, पुमोरी, ल्होत्से फ़ेस, खुंबू आइसफ़ॉल, सिएटल, न्यूज़ीलैंड | KANG-shung, poo-MO-ree, LHO-tse, KHUM-boo | |
| Organisations | एडवेंचर कंसल्टेंट्स, माउंटेन मैडनेस, आईटीबीपी, एमआईटी | | |

### Voice-test lines (same text as lines 1-2, 3, 9-10)

(a) दोपहर के दो बजकर दस। दस मई, उन्नीस सौ छियानवे। रॉब हॉल, दुनिया की चोटी पर खड़े हैं।

(b) महीने भर से वो क्लाइंट्स से एक ही बात कहते आए हैं: हमारा टर्नअराउंड टाइम, एक बजे। चोटी कितनी भी पास हो, नीचे लौटना है।

(c) तूफ़ान आ रहा है। उसके थमने तक, इस पहाड़ पर आठ लोग मर चुके होंगे। ये कहानी है उस एक फ़ैसले की, जिस पर सब कुछ टिका था: एक सावधान इंसान ने वो फ़ैसला क्यों लिया, और उनकी जगह आप होते, तो क्या करते।

---


## 1. Cold open

**1** `0:01.1` (Hindi 3.44 s, ends 0.29 s before the limit)  
दो बजकर दस। दस मई, सन छियानवे।  
<small>Two-ten in the afternoon. May tenth, 1996.</small>

**2** `0:05.1` (Hindi 2.98 s, ends 0.46 s before the limit)  
रॉब हॉल, दुनिया की चोटी पर खड़े हैं।  
<small>Rob Hall is standing on the highest point on Earth.</small>

**3** `0:08.8` (Hindi 7.53 s, ends 1.11 s before the limit)  
महीने भर से, क्लाइंट्स को एक ही बात: टर्नअराउंड टाइम, एक बजे। चोटी कितनी भी पास हो, लौटना है।  
<small>For a month, he's told his clients one thing: one o'clock is our turnaround time. However close you are, you go down.</small>

**4** `0:17.7` (Hindi 2.36 s, ends 0.41 s before the limit)  
और अब, दो बजकर दस।  
<small>It's now two-ten.</small>

**5** `0:21.3` (Hindi 1.93 s, ends 0.55 s before the limit)  
डेडलाइन को गुज़रे सत्तर मिनट।  
<small>Seventy minutes past the deadline.</small>

**6** `0:25.8` (Hindi 10.23 s, ends 1.05 s before the limit)  
नीचे एक क्लाइंट है, जिसे हॉल मनाकर फिर लाए, जो यहाँ एक बार नाकाम हो चुके हैं। हॉल के सामने दो रास्ते: लौटाएँ, या इंतज़ार करें।  
<small>And somewhere below him is a client Hall talked into coming back, a man who has already failed on this mountain once. Hall has a choice: turn him around, or wait.</small>

**7** `0:37.3` (Hindi 4.49 s, ends 1.28 s before the limit)  
बरसों में उन्होंने, एवरेस्ट के सबसे सावधान गाइड्स में साख बनाई है।  
<small>He has spent years building a reputation as one of Everest's most careful guides.</small>

**8** `0:43.3` (Hindi 4.89 s, ends 1.95 s before the limit)  
छत्तीस घंटों में, उनकी टीम के चार लोग मर चुके होंगे। ख़ुद रॉब हॉल भी।  
<small>Within the next thirty-six hours, four people on his team will be dead. Including Rob Hall himself.</small>

**9** `0:50.4` (Hindi 4.27 s, ends 0.71 s before the limit)  
तूफ़ान आ रहा है। थमने तक, आठ लोग मर चुके होंगे।  
<small>A storm is coming. Before it's over, eight people will be dead on this mountain.</small>

**10** `0:55.6` (Hindi 9.22 s, ends 0.62 s before the limit)  
ये कहानी है उस एक फ़ैसले की, जिस पर सब टिका था: एक सावधान इंसान ने वो क्यों किया, उनकी जगह आप होते, तो क्या करते?  
<small>This is the story of the one decision everything turned on: why a careful man made it, and what you would have done in his place.</small>


## 2. Setup

**11** `1:06.3` (Hindi 11.98 s, ends 0.68 s before the limit)  
सन छियानवे के वसंत में, एवरेस्ट पर भरोसे का नाम था, रॉब हॉल। पैंतीस साल के न्यूज़ीलैंडर, जो नब्बे से पंचानवे तक, उनतालीस लोगों को चोटी पहुँचा चुके थे।  
<small>In the spring of 1996, Rob Hall was the man you wanted on Everest. He was a thirty-five-year-old New Zealander, and between 1990 and 1995 he had put thirty-nine climbers on the summit.</small>

**12** `1:19.2` (Hindi 4.80 s, ends 0.99 s before the limit)  
उनकी कंपनी, एडवेंचर कंसल्टेंट्स, हर क्लाइंट से लेती थी, पैंसठ हज़ार डॉलर।  
<small>His company, Adventure Consultants, charged sixty-five thousand dollars a head.</small>

**13** `1:25.2` (Hindi 7.36 s, ends 0.40 s before the limit)  
पर असल में क्लाइंट्स पैसा दे रहे थे, उनकी सूझबूझ के लिए। और उस सूझबूझ का निचोड़ था, एक नियम।  
<small>What clients were really paying for was his judgement. And his judgement came down to one rule.</small>

**14** `1:33.2` (Hindi 2.55 s, ends 0.07 s before the limit)  
वापसी का वक़्त तय करो, उस पर टिको।  
<small>Pick a turnaround time. Stick to it.</small>

**15** `1:36.1` (Hindi 6.00 s, ends 1.26 s before the limit)  
हॉल ने टीम से कहा, ये शायद दोपहर एक बजे होगा, और चोटी कितनी भी पास हो, सब लौटेंगे।  
<small>Hall told his team it would probably be one in the afternoon, and that no matter how close they were to the top, they would turn around.</small>

**16** `1:43.6` (Hindi 7.97 s, ends 0.12 s before the limit)  
'इरादा पक्का हो,' उन्होंने कहा, 'तो कोई भी बेवक़ूफ़ ये पहाड़ चढ़ जाए। असली हुनर है, ज़िंदा लौटना।'  
<small>"With enough determination," he told them, "any bloody idiot can get up this hill. The trick is to get back down alive."</small>

**17** `1:51.9` (Hindi 6.72 s, ends 0.58 s before the limit)  
एक क्लाइंट ये चुभन ख़ूब जानता था। डग हैन्सन, सिएटल के छियालीस साल के डाक कर्मचारी।  
<small>One of his clients knew exactly what that rule felt like. Doug Hansen was a forty-six-year-old postal worker from Seattle.</small>

**18** `1:59.5` (Hindi 10.86 s, ends 0.82 s before the limit)  
एक साल पहले, हॉल के सन पंचानवे के एक्सपीडिशन में, गहरी बर्फ़ और देर की वजह से, उन्हें चोटी से बस तीन सौ तीस फ़ुट नीचे से, लौटना पड़ा था।  
<small>A year earlier, on Hall's 1995 expedition, deep snow and the late hour had forced him to turn around just three hundred and thirty vertical feet below the summit.</small>

**19** `2:11.4` (Hindi 5.24 s, ends 1.32 s before the limit)  
हॉल को उनके लिए बुरा लगा। हैन्सन को दोबारा मनाया, और फ़ीस भी घटाई।  
<small>Hall had felt sorry for him. He talked Hansen into trying again, and cut his fee, to make it possible.</small>

**20** `2:18.2` (Hindi 6.20 s, ends 0.62 s before the limit)  
'ये काम निपटाकर, इससे छुटकारा चाहता हूँ,' वो बोले। 'दोबारा यहाँ न आना पड़े।'  
<small>"I want to get this thing done and out of my life," he said. "I don't want to have to come back here."</small>

**21** `2:25.3` (Hindi 7.91 s, ends 0.19 s before the limit)  
ग्लेशियर पर, पैदल कुछ ही मिनट नीचे, एक दूसरी टीम थी: माउंटेन मैडनेस, जिसके लीडर थे अमेरिकी स्कॉट फ़िशर।  
<small>A few minutes' walk down the glacier was a second team, Mountain Madness, led by the American Scott Fischer.</small>

**22** `2:33.7` (Hindi 7.13 s, ends 0.04 s before the limit)  
उसके लीड शेरपा, यानी सरदार, थे लोपसांग जांगबू। वो बिना ऑक्सीजन सिलेंडर के चढ़ते थे।  
<small>Its lead Sherpa, the sirdar, was Lopsang Jangbu. He climbed without bottled oxygen.</small>

**23** `2:41.1` (Hindi 6.73 s, ends 0.03 s before the limit, stretch 1.04 / 1.04)  
ख़ुद उनके मुताबिक़, उम्र तेईस साल। और इस एक्सपीडिशन से, बक़ौल उनके, क़रीब दो हज़ार डॉलर।  
<small>By his own account he was twenty-three. And for this expedition, he says he took home about two thousand dollars.</small>

**24** `2:48.1` (Hindi 8.16 s, ends 0.45 s before the limit)  
ये नाम याद रखिए। कहानी का एक हिस्सा वो अपने शब्दों में सुनाएँगे, जो मौत से महीना भर पहले लिखे थे।  
<small>Remember his name. He'll tell part of this story in his own words, because he wrote them down, a month before he died.</small>

**25** `2:56.9` (Hindi 7.41 s, ends 0.23 s before the limit)  
अगले छत्तीस घंटों में, हॉल अपना ही नियम तोड़ेंगे। एक तूफ़ान, बीस से ज़्यादा लोगों को ऊपर फँसा देगा।  
<small>Over the next thirty-six hours, Hall would break his own rule. A storm would trap more than twenty people high on the mountain.</small>

**26** `3:04.8` (Hindi 5.91 s, ends 0.47 s before the limit)  
और चोटी के क़रीब, एक आदमी को चुनना था: अपना नियम, या अपना क्लाइंट।  
<small>And near the top, one man would have to choose between his rule and his client.</small>


## 3. The climb and decision point 1

**27** `3:11.5` (Hindi 4.89 s, ends 0.43 s before the limit)  
नौ मई, शाम सात बजे। साउथ कोल पर हवा अचानक थम गई।  
<small>At seven in the evening on May the ninth, the wind on the South Coll suddenly dropped.</small>

**28** `3:17.0` (Hindi 8.30 s, ends 0.05 s before the limit, stretch 1.05 / 1.05 / 1.05)  
रात ग्यारह बजकर पैंतीस पर, हॉल की टीम ऑक्सीजन लगाकर टेंट से निकली। कुल पंद्रह लोग: तीन गाइड, चार शेरपा, आठ क्लाइंट।  
<small>At eleven-thirty-five, Hall's team clipped on their oxygen and left the tents, fifteen of them: three guides, four Sherpas and eight clients.</small>

**29** `3:25.6` (Hindi 6.78 s, ends 0.13 s before the limit)  
आधी रात को फ़िशर की टीम भी निकली। उस रात, साउथ कोल से तैंतीस पर्वतारोही चोटी की ओर बढ़े।  
<small>Fischer's team followed at midnight. That night, thirty-three climbers set out from the Coll for the summit.</small>

**30** `3:32.8` (Hindi 2.66 s, ends 1.38 s before the limit)  
इनमें से सब, लौटकर नहीं आने वाले थे।  
<small>Not all of them would come back down.</small>

**31** `3:37.6` (Hindi 12.69 s, ends 0.26 s before the limit)  
पूरा प्लान रस्सियों पर टिका था। दो लीड शेरपाओं, हॉल के आंग दोरजे और फ़िशर के लोपसांग को, आगे जाकर खड़ी चढ़ाई पर रस्सियाँ लगानी थीं, ताकि पीछे वाले रुकें नहीं।  
<small>The plan depended on ropes. The two lead Sherpas, Ang Dorje of Hall's team and Lopsang of Fischer's, were meant to go ahead and fix lines on the steep sections, so the climbers behind wouldn't have to wait.</small>

**32** `3:50.8` (Hindi 1.31 s, ends 0.73 s before the limit)  
पर ऐसा हुआ नहीं।  
<small>It didn't happen that way.</small>

**33** `3:53.1` (Hindi 7.01 s, ends 0.15 s before the limit)  
आंग दोरजे के मुताबिक़, लोपसांग से तय था: 'कल सुबह रस्सी लगाएँगे।' 'पर सुबह, वो जल्दी नहीं आया।'  
<small>"We're going to fix line tomorrow morning," Ang Dorje remembers agreeing with Lopsang. "But next morning, he didn't come early."</small>

**34** `4:00.5` (Hindi 5.95 s, ends 0.70 s before the limit)  
लोपसांग की बात अलग है। उनके मुताबिक़ हॉल की टीम आगे थी, तो रस्सियाँ उसी को लगानी थीं।  
<small>Lopsang's version is different. He says Hall's team left ahead of his, so the fixing was theirs.</small>

**35** `4:07.4` (Hindi 7.15 s, ends 0.04 s before the limit, stretch 1.03 / 1.03)  
और वो व्यस्त थे। फ़िशर की एक क्लाइंट, सैंडी हिल पिटमैन को, छोटी रस्सी से बाँधकर ऊपर ले जा रहे थे।  
<small>And he was busy. He was short-roping one of Fischer's clients, Sandy Hill Pittman, up the mountain on a tether.</small>

**36** `4:14.9` (Hindi 7.70 s, ends 0.05 s before the limit)  
बहरहाल, रस्सियाँ तैयार न थीं। खड़ी चढ़ाई पर क़रीब घंटे भर जाम रहा, जब तक एक गाइड ने रस्सी लगाई।  
<small>Whatever the reason, the ropes weren't ready. Climbers stacked up at the steep steps for nearly an hour while a guide fixed line.</small>

**37** `4:22.9` (Hindi 2.88 s, ends 0.65 s before the limit)  
और पहाड़ पर, एक घंटा मतलब सब कुछ।  
<small>And on the mountain, an hour is everything.</small>

**38** `4:26.7` (Hindi 7.09 s, ends 0.03 s before the limit, stretch 1.04)  
साढ़े ग्यारह तक, हॉल के तीन क्लाइंट, स्टुअर्ट हचिसन, जॉन टास्के और लू कासिश्के, रफ़्तार से फ़िक्रमंद थे।  
<small>By half past eleven, three of Hall's clients, Stuart Hutchison, John Taske and Lou Kasischke, were worried about the pace.</small>

**39** `4:33.8` (Hindi 9.04 s, ends 1.13 s before the limit)  
हचिसन ने बाद में कहा: 'रॉब के तय किए, एक बजे के टर्नअराउंड टाइम से पहले, चोटी तक पहुँचने का चांस, लगातार घटता जा रहा था।'  
<small>Hutchison said later: "It seemed increasingly unlikely that we would have any chance of summiting before the one P.M. turn-around time dictated by Rob."</small>

**40** `4:44.2` (Hindi 6.31 s, ends 0.04 s before the limit)  
टास्के ने हिसाब लगाया: आगे बढ़े, तो चोटी तीन बजे या बाद में। और वापसी, अँधेरे में।  
<small>Taske did the arithmetic. If he kept going, he'd summit at three or later and come down in the dark.</small>

**41** `4:50.8` (Hindi 5.35 s, ends 0.17 s before the limit)  
तीनों लौट गए। याद रखिए। जिन्होंने नियम माना, उनके लिए वो काम आया।  
<small>They turned around. Remember that. The rule worked, for the people who obeyed it.</small>

**42** `4:56.6` (Hindi 7.30 s, ends 0.04 s before the limit, stretch 1.01)  
एक बजकर सत्रह पर, पत्रकार जॉन क्राकाउर, हॉल के एक क्लाइंट, अपनी घड़ी के हिसाब से, चोटी से उतरने लगे।  
<small>At one-seventeen, the journalist Jon Krakauer, climbing as one of Hall's clients, left the summit by his own watch.</small>

**43** `5:04.2` (Hindi 4.17 s, ends 0.04 s before the limit)  
नियम कहता था, एक बजे। पहाड़ पर कुछ ने सुना था, दो।  
<small>The rule said one o'clock. Some on the mountain had heard two.</small>

**44** `5:08.6` (Hindi 1.51 s, ends 0.59 s before the limit)  
बयान मेल नहीं खाते।  
<small>The accounts don't agree.</small>

**45** `5:11.0` (Hindi 4.15 s, ends 0.30 s before the limit)  
जो भी हो, दो बजकर दस पर, रॉब हॉल अब भी चोटी पर थे।  
<small>Either way, at two-ten, Rob Hall was still on top.</small>

**46** `5:15.7` (Hindi 5.69 s, ends 0.28 s before the limit)  
ढाई बजे हॉल ने बेस कैंप को रेडियो किया। बोले, डग हैन्सन 'बस नज़र आ रहे हैं।'  
<small>At two-thirty, Hall radioed base camp. Doug Hansen, he said, was "just in sight."</small>

**47** `5:21.9` (Hindi 3.47 s, ends 0.10 s before the limit)  
हॉल का नियम था। एक बजे। वापस मुड़ो।  
<small>Hall had a rule. One o'clock. Turn around.</small>

**48** `5:25.7` (Hindi 9.44 s, ends 0.24 s before the limit)  
लेकिन हैन्सन यहाँ पहले आ चुके थे। एक साल पहले, हॉल के ही एक्सपीडिशन में, इसी चोटी से तीन सौ तीस फ़ुट नीचे से लौटना पड़ा था।  
<small>But Hansen had been here before. A year earlier, on Hall's own expedition, he'd been forced to turn back three hundred and thirty feet below this summit.</small>

**49** `5:35.7` (Hindi 4.38 s, ends 0.41 s before the limit)  
और हॉल ये जानते थे। हैन्सन को वापस, उन्होंने ही मनाया था।  
<small>And Hall knew it. He was the one who'd talked Hansen into coming back.</small>

**50** `5:40.7` (Hindi 1.57 s, ends 0.94 s before the limit)  
तो उन्होंने इंतज़ार किया।  
<small>So he waited.</small>

**51** `5:44.0` (Hindi 4.76 s, ends 0.04 s before the limit, stretch 1.04 / 1.04)  
तीन बजे के बाद, हैन्सन आख़िर चोटी पर पहुँचे। डेडलाइन जा चुकी थी।  
<small>After three o'clock, Doug Hansen finally reached the summit. The deadline had passed.</small>

**52** `5:49.1` (Hindi 5.23 s, ends 0.18 s before the limit)  
चोटी मिल गई थी। और हॉल, एक घंटे से ज़्यादा इंतज़ार कर चुके थे।  
<small>The summit had been reached. And Hall had now waited more than an hour.</small>

**53** `5:54.7` (Hindi 4.84 s, ends 0.03 s before the limit, stretch 1.00 / 1.00)  
पर इस इंतज़ार में, कुछ और बदल रहा था। कुछ ऐसा, जो दिखता नहीं।  
<small>But while Hall waited, something else was changing. Something you can't see.</small>

**54** `6:00.6` (Hindi 2.85 s, ends 0.51 s before the limit)  
एवरेस्ट पर हवा का दबाव, दिनों से गिर रहा था।  
<small>The air pressure over Everest had been falling for days.</small>


## 4. Lens break 1: plan continuation

**55** `6:07.4` (Hindi 3.62 s, ends 0.34 s before the limit)  
तो पहाड़ का सबसे सावधान गाइड, अपना नियम क्यों तोड़ेगा?  
<small>So why would the most careful guide on the mountain break his own rule?</small>

**56** `6:11.7` (Hindi 2.64 s, ends 0.66 s before the limit)  
इसका जवाब, सिर्फ़ पहाड़ों में नहीं है।  
<small>The answer isn't only about mountains.</small>

**57** `6:15.2` (Hindi 10.18 s, ends 0.04 s before the limit, stretch 1.03 / 1.03 / 1.03)  
सेफ़्टी रिसर्चर इसे एक नाम देते हैं: प्लान कंटिन्युएशन। जिन हालात में प्लान सुरक्षित था, वो बदल जाते हैं, फिर भी लोग उसी पर चलते रहते हैं।  
<small>Safety researchers have a name for it: plan continuation. People keep following a plan after the conditions that made it safe have changed.</small>

**58** `6:25.7` (Hindi 12.73 s, ends 0.03 s before the limit, stretch 1.02 / 1.02)  
एमआईटी के रिसर्चर्स ने, तूफ़ान में एक बिज़ी एयरपोर्ट पर उतरती असली फ़्लाइट्स देखीं। रास्ते में तूफ़ान हो, तो पंद्रह मिनट से ज़्यादा लेट विमान, क़रीब आधी बार, सीधे उसी में घुस गए।  
<small>Researchers at M-I-T then watched real flights approaching a busy airport through thunderstorms. When a storm was in the way, planes running more than fifteen minutes late flew straight into it about half the time.</small>

**59** `6:38.7` (Hindi 3.61 s, ends 0.04 s before the limit)  
टाइम पर चल रहे विमान? सात में क़रीब एक बार।  
<small>Planes on schedule? About one time in seven.</small>

**60** `6:42.6` (Hindi 2.70 s, ends 0.12 s before the limit)  
मंज़िल क़रीब। घड़ी से पीछे।  
<small>Close to the goal. Behind the clock.</small>

**61** `6:45.7` (Hindi 2.22 s, ends 0.64 s before the limit)  
तभी अच्छे-भले लोग भी चलते जाते हैं।  
<small>That's when good people keep going.</small>

**62** `6:49.3` (Hindi 13.44 s, ends 0.05 s before the limit, stretch 1.01 / 1.01 / 1.01)  
एवरेस्ट का अपना डेटा यही कहता है। उन्नीस सौ इक्कीस से दो हज़ार छह तक की हर मौत पर एक स्टडी में मिला, कि चोटी के बाद जान गँवाने वाले, आम तौर पर दोपहर एक से दो के बीच चोटी पहुँचे थे।  
<small>Everest has its own version of this data. A study of every Everest death from 1921 to 2006 found that climbers who died after summiting had reached the top at a median of one to two in the afternoon.</small>

**63** `7:03.1` (Hindi 2.71 s, ends 0.57 s before the limit)  
और जो बच गए: सुबह नौ से दस।  
<small>Those who survived: nine to ten in the morning.</small>

**64** `7:06.6` (Hindi 4.10 s, ends 0.04 s before the limit, stretch 1.03 / 1.03)  
इससे हॉल लापरवाह नहीं ठहरते। बनते वक़्त, प्लान सही था।  
<small>None of this makes Hall careless. The plan was right when it was made.</small>

**65** `7:11.0` (Hindi 7.22 s, ends 0.15 s before the limit)  
हर एक्स्ट्रा मिनट छोटा लगता था। और हर उस मिनट को तौल रहा था, ऑक्सीजन की कमी से जूझता एक दिमाग़।  
<small>Each extra minute felt small. And every one of those minutes was being judged by a brain short of oxygen.</small>

**66** `7:18.6` (Hindi 5.94 s, ends 0.28 s before the limit)  
हर एपिसोड में, ऐसे एक फ़ैसले पर रुकते हैं। सब्सक्राइब कीजिए, अगली बार साथ रहिए।  
<small>Every episode, we stop at one decision like this. Subscribe, and you'll be there for the next one.</small>

**67** `7:25.1` (Hindi 1.80 s, ends 1.40 s before the limit)  
अब, वापस पहाड़ पर।  
<small>Now, back to the mountain.</small>


## 5. The turn

**68** `7:28.5` (Hindi 2.25 s, ends 0.12 s before the limit)  
चार बजे तक, बर्फ़ गिरने लगी थी।  
<small>By four o'clock, snow was falling.</small>

**69** `7:31.1` (Hindi 5.21 s, ends 0.81 s before the limit)  
मौसम की एक स्टडी ने बाद में कहा, गिरते दबाव से 'चेतावनी मिल जानी चाहिए थी।'  
<small>A weather study would later conclude that the falling pressure "should have provided a warning."</small>

**70** `7:37.4` (Hindi 4.08 s, ends 0.54 s before the limit)  
क़रीब सवा चार, हिलेरी स्टेप के ऊपर से हॉल का रेडियो आया।  
<small>At around four-fifteen, Hall came on the radio from above the Hillary Step.</small>

**71** `7:42.3` (Hindi 1.96 s, ends 1.06 s before the limit)  
दोनों को ऑक्सीजन चाहिए थी।  
<small>He and Hansen needed oxygen.</small>

**72** `7:45.6` (Hindi 10.62 s, ends 0.10 s before the limit)  
नीचे साउथ समिट पर भरे सिलेंडर थे। पर क्राकाउर के मुताबिक़, हॉल के गाइड एंडी हैरिस, ख़ुद ऑक्सीजन की कमी में, बीच में बोले: वहाँ सिलेंडर ख़ाली हैं।  
<small>There were full bottles waiting at the South Summit, just below them. But according to Krakauer, Hall's guide Andy Harris, himself starved of oxygen, broke in to say the bottles there were empty.</small>

**73** `7:57.3` (Hindi 1.06 s, ends 1.33 s before the limit)  
वो ख़ाली नहीं थे।  
<small>They weren't.</small>

**74** `8:00.7` (Hindi 10.13 s, ends 0.00 s before the limit, stretch 1.03 / 1.03 / 1.03)  
पास की एक चोटी पर अपने कैंप से, हॉल के साथी गाइड गाय कॉटर बार-बार रेडियो करते रहे: हैन्सन को छोड़ो, अपनी जान बचाओ। हॉल वहीं रहे।  
<small>From his camp on a nearby peak, Hall's fellow guide Guy Cotter radioed again and again: leave Hansen, save yourself. Hall stayed.</small>

**75** `8:11.6` (Hindi 6.24 s, ends 0.03 s before the limit, stretch 1.03)  
साढ़े पाँच बजे, उतरते लोपसांग ने एंडी हैरिस को साउथ समिट पर देखा, हॉल की ओर फिर चढ़ते।  
<small>At five-thirty, Lopsang, coming down, saw Andy Harris at the South Summit, climbing back up toward Hall.</small>

**76** `8:18.1` (Hindi 7.72 s, ends 0.07 s before the limit)  
बचने वालों में, उन्हें आख़िरी बार लोपसांग ने देखा। अगली सुबह हॉल ने रेडियो पर कहा, रात हैरिस साथ थे।  
<small>Lopsang was the last survivor to see him. The next morning, Hall said on the radio that Harris had been with him in the night.</small>

**77** `8:26.2` (Hindi 2.00 s, ends 1.50 s before the limit)  
एंडी हैरिस का कभी पता नहीं चला।  
<small>Andy Harris was never found.</small>

**78** `8:30.4` (Hindi 4.55 s, ends 0.64 s before the limit)  
फिर तूफ़ान पूरे ज़ोर से आया। क़रीब सत्तर मील प्रति घंटे की हवाएँ।  
<small>Then the storm arrived in full. Winds of around seventy miles an hour.</small>

**79** `8:35.9` (Hindi 7.89 s, ends 0.36 s before the limit)  
नीचे, फ़िशर के गाइड नील बीडलमैन के साथ एक ग्रुप, साउथ कोल पर सफ़ेद धुंध में भटक गया। टेंट मिल ही नहीं रहे थे।  
<small>Below, a group of climbers led by Fischer's guide Neal Beidleman got lost on the South Coll in the whiteout, unable to find the tents.</small>

**80** `8:44.4` (Hindi 10.09 s, ends 0.28 s before the limit)  
ग्यारह लोग, कांगशुंग फ़ेस के किनारे, एक-दूसरे से सटे, तूफ़ान थमने की राह देखते रहे। आधी रात के आसपास आसमान खुला, तो कुछ लड़खड़ाते लौटे।  
<small>Eleven people huddled together near the edge of the Kangshung Face, waiting for a gap in the storm. When the sky cleared around midnight, some of them staggered in.</small>

**81** `8:55.0` (Hindi 8.19 s, ends 0.13 s before the limit)  
फ़िशर के दूसरे गाइड अनातोली बुक्रीव, जो जल्दी, बिना ऑक्सीजन उतरे थे, अकेले तूफ़ान में गए, और तीन को ले आए।  
<small>Fischer's other guide, Anatoli Boukreev, who had come down early and without oxygen, went out alone into the storm and brought back three of them.</small>

**82** `9:03.6` (Hindi 6.01 s, ends 0.14 s before the limit)  
हॉल के दो क्लाइंट बाहर बर्फ़ पर ही रह गए: बेक वेदर्स और यासुको नाम्बा।  
<small>Two of Hall's clients were left out on the ice: Beck Weathers and Yasuko Namba.</small>

**83** `9:10.0` (Hindi 4.25 s, ends 0.03 s before the limit, stretch 1.04 / 1.04)  
ऊपर, स्कॉट फ़िशर निढाल हो चुके थे। लोपसांग उनके साथ रुके।  
<small>Higher up, Scott Fischer had collapsed. Lopsang stayed with him.</small>

**84** `9:14.5` (Hindi 10.88 s, ends 0.32 s before the limit)  
लोपसांग ने लिखा: 'साउथ समिट से मैं उन्हें घसीटकर नीचे लाया, जब तक वो और न चल सके। वहाँ मैं स्कॉट के साथ रुका, ठानकर, कि उन्हें बचाऊँगा, या मरूँगा।'  
<small>In his own words: "From the South Summit I physically dragged him down until he could go no further. There I waited with Scott, determined to save him or die.</small>

**85** `9:25.9` (Hindi 6.42 s, ends 0.49 s before the limit)  
'आख़िर उन्होंने धमकाया, कि जान बचाऊँ; कहा, मैं नीचे न गया, तो वो कूदकर जान दे देंगे।'  
<small>Finally, he threatened me to save myself, saying that if I did not go down, he would jump to his death."</small>

**86** `9:33.1` (Hindi 7.74 s, ends 0.02 s before the limit, stretch 1.03 / 1.03)  
ताइवानी लीडर मकालू गाउ ने, जो पास फँसे थे, बताया, एक शेरपा फ़िशर को घसीट रहे थे: 'स्कॉट, चलो, चलो!'  
<small>The Taiwanese team leader Makalu Gau, stranded near them, later described a Sherpa dragging Fischer, shouting: "Scott, move, move!"</small>

**87** `9:41.1` (Hindi 5.72 s, ends 0.14 s before the limit)  
इतना तय है: लोपसांग नीचे उतरे। फ़िशर और गाउ, उस रात पहाड़ पर ही रहे।  
<small>What isn't disputed: Lopsang went down. Fischer and Gau stayed on the mountain that night.</small>

**88** `9:47.2` (Hindi 10.24 s, ends 0.04 s before the limit)  
रात दो बजकर छियालीस पर, पुमोरी पर गाय कॉटर ने एक टूटा-फूटा मैसेज सुना। शायद हॉल थे, कुछ ऐसा कहते: 'चलते रहो! बढ़ते रहो!'  
<small>At two-forty-six in the morning, Guy Cotter, on Pumori, heard a broken transmission. It might have been Hall, saying something like: "Keep moving! Keep going!"</small>

**89** `9:57.8` (Hindi 4.20 s, ends 0.23 s before the limit)  
चार तैंतालीस पर फिर कॉल आई। हॉल साउथ समिट पहुँच चुके थे।  
<small>At four-forty-three, Hall called again. He had reached the South Summit.</small>

**90** `10:02.4` (Hindi 7.81 s, ends 0.49 s before the limit)  
चोटी की धार का जो हिस्सा, लोग आम तौर पर आधे घंटे में उतरते हैं, उसमें उन्हें बारह घंटे से ज़्यादा लगे।  
<small>It had taken him more than twelve hours to come down a stretch of ridge that descending climbers usually cover in half an hour.</small>

**91** `10:11.0` (Hindi 6.74 s, ends 0.30 s before the limit)  
बेस कैंप ने डग के बारे में पूछा, तो हॉल ने कहा: 'डग अब हमारे साथ नहीं है; डग यहाँ नहीं है।'  
<small>When base camp asked about Doug, Hall said: "Doug's not with us anymore; Doug's not here."</small>

**92** `10:18.8` (Hindi 5.79 s, ends 0.18 s before the limit)  
और भोर होते ही, साउथ कोल पर किसी को तय करना था, अब भी किसे बचाया जा सकता है।  
<small>And at first light, down on the Coll, someone would have to decide who could still be saved.</small>


## 6. Decision point 2: the Col

**93** `10:29.3` (Hindi 6.91 s, ends 0.45 s before the limit)  
उस सुबह, स्टुअर्ट हचिसन शेरपाओं की एक टीम के साथ, बेक वेदर्स और यासुको नाम्बा को ढूँढने निकले।  
<small>Early that morning, Stuart Hutchison and a team of Sherpas went out onto the Coll to look for Beck Weathers and Yasuko Namba.</small>

**94** `10:36.9` (Hindi 2.81 s, ends 0.04 s before the limit)  
दोनों मिल गए। बीस फ़ुट के फ़ासले पर।  
<small>He found them. Twenty feet apart.</small>

**95** `10:40.0` (Hindi 4.91 s, ends 0.14 s before the limit)  
नाम्बा की त्वचा चीनी मिट्टी-सी सफ़ेद। वेदर्स का चेहरा पाले से ढका।  
<small>Namba's skin was the colour of porcelain. Weathers' face was caked in frost.</small>

**96** `10:45.3` (Hindi 5.06 s, ends 0.04 s before the limit, stretch 1.02 / 1.02 / 1.02)  
'वो मौत के बहुत पास थीं,' हचिसन बोले। 'समझ न आया, क्या करूँ।'  
<small>"She was very near death," Hutchison said. "I didn't know what to do."</small>

**97** `10:50.4` (Hindi 6.01 s, ends 0.04 s before the limit)  
वेदर्स, उनके शब्दों में, 'मौत के उतने पास थे, जितना कोई साँस लेते हुए हो सकता है।'  
<small>Weathers, he said, "was as close to death as a person can be and still be breathing."</small>

**98** `10:56.7` (Hindi 7.31 s, ends 0.41 s before the limit)  
हचिसन ने शेरपाओं से सलाह ली। एवरेस्ट के अनुभवी ल्हाक्पा छिरी का ज़ोर था: दोनों को वहीं रहने दें।  
<small>Hutchison turned to the Sherpas for advice. Lhakpa Chhiri, an Everest veteran, urged him to leave them where they lay.</small>

**99** `11:04.7` (Hindi 11.05 s, ends 0.34 s before the limit)  
क्राकाउर के मुताबिक़ उनका तर्क था: टेंट तक घसीट भी लाएँ, तो नीचे ले जाने से पहले ही वो नहीं बचेंगे; और कोशिश से, साउथ कोल पर बाक़ी सबकी जान ख़तरे में पड़ेगी।  
<small>As Krakauer reported his reasoning: even if they could be dragged back to the tents, they would die before they could be carried down, and trying would put everyone else on the Coll at risk.</small>

**100** `11:16.3` (Hindi 2.12 s, ends 0.32 s before the limit)  
हचिसन ने माना, वो सही हैं।  
<small>Hutchison decided he was right.</small>

**101** `11:19.0` (Hindi 6.28 s, ends 0.05 s before the limit, stretch 1.04 / 1.04)  
पर ये समझना कि कोई मर रहा है, एक बात है। ये तय करना कि कुछ नहीं हो सकता, दूसरी।  
<small>But understanding that someone is dying is one thing. Deciding that nothing more can be done is another.</small>

**102** `11:25.6` (Hindi 6.60 s, ends 0.60 s before the limit)  
साउथ कोल पर ज़्यादातर लोगों के लिए, ख़ुद उतरना ही जंग थी। किसी के पास फ़ालतू ताक़त नहीं थी।  
<small>Most of the climbers on the Coll were going to struggle just to get themselves down. No one had strength to spare.</small>

**103** `11:33.0` (Hindi 2.65 s, ends 0.01 s before the limit, stretch 1.03)  
वेदर्स और नाम्बा को, वहीं रहने दिया।  
<small>They let Weathers and Namba be.</small>

**104** `11:36.5` (Hindi 4.00 s, ends 0.04 s before the limit)  
जॉन क्राकाउर ने बाद में इसे कहा, 'ट्राइएज की क्लासिक मिसाल।'  
<small>Jon Krakauer would later call it "a classic act of triage."</small>

**105** `11:40.8` (Hindi 5.29 s, ends 1.13 s before the limit)  
और जब हचिसन ने बाक़ियों को बताया, 'किसी को शक नहीं था, कि यही सही था।'  
<small>And when Hutchison told the others, "nobody doubted that it was the correct thing to do."</small>

**106** `11:47.5` (Hindi 5.27 s, ends 0.48 s before the limit)  
फ़ैसले पर किसी को शक नहीं था। पर इससे उसका दर्द, ज़रा भी कम नहीं हुआ।  
<small>Nobody doubted the decision. But that didn't make it any less devastating.</small>


## 7. Lens break 2: cold can look like death

**107** `11:53.5` (Hindi 8.04 s, ends 0.68 s before the limit)  
पहाड़ों के रेस्क्यू डॉक्टरों के पास, भीषण ठंड के असर का एक पैमाना है। एक स्टेज पर इंसान बेहोश होता है, पर ज़िंदा।  
<small>Mountain-rescue doctors have a scale for what severe cold does to the body. At one stage, a person is unconscious but alive.</small>

**108** `12:02.4` (Hindi 6.37 s, ends 0.04 s before the limit)  
अगले स्टेज का मेडिकल नाम है, 'अपैरेंट डेथ': ज़िंदगी का कोई निशान पकड़ में नहीं आता।  
<small>At the next, the medical term is "apparent death": no signs of life that anyone can find.</small>

**109** `12:09.1` (Hindi 12.17 s, ends 0.24 s before the limit)  
शरीर का तापमान अट्ठाईस डिग्री की ओर गिरे, तो धड़कन आधी रह सकती है, और साँस इतनी धीमी, कि पकड़ में न आए। आज रेस्क्यू वालों को सिखाते हैं, पूरे एक मिनट तक जाँचें।  
<small>As body temperature falls toward twenty-eight degrees, the heart can slow to half its normal rate, and breathing can become so faint it's missed. Rescuers today are taught to check for up to a full minute.</small>

**110** `12:21.8` (Hindi 6.67 s, ends 0.42 s before the limit)  
इसीलिए रेस्क्यू मेडिसिन का नियम है: कोई तब तक मरा नहीं, जब तक गर्म होकर भी बेजान न हो।  
<small>That's why rescue medicine has a rule: no one is dead until they are warm and dead.</small>

**111** `12:29.1` (Hindi 8.62 s, ends 0.09 s before the limit)  
साउथ कोल पर डॉक्टर थे, पर न अस्पताल, न गर्म करने का ज़रिया, न वक़्त। उन्होंने वही किया, जो लगभग कोई भी करता।  
<small>There were doctors on the Coll, but no hospital, no way to warm anyone, and no time. They made the call almost anyone would have made.</small>

**112** `12:38.1` (Hindi 2.70 s, ends 0.64 s before the limit)  
ढलती दोपहर, बेक वेदर्स उठ खड़े हुए।  
<small>Late that afternoon, Beck Weathers stood up.</small>

**113** `12:43.4` (Hindi 1.78 s, ends 0.67 s before the limit)  
और ख़ुद चलकर कैंप पहुँचे।  
<small>He walked into camp on his own.</small>

**114** `12:46.1` (Hindi 3.29 s, ends 2.29 s before the limit)  
और उनसे बहुत ऊपर, रॉब हॉल अब भी ज़िंदा थे।  
<small>And high above him, Rob Hall was still alive.</small>


## 8. Aftermath

**115** `12:52.5` (Hindi 6.86 s, ends 0.28 s before the limit)  
ग्यारह तारीख़ की सुबह, आंग दोरजे और ल्हाक्पा छिरी, ऑक्सीजन और थर्मस लेकर, फिर हॉल की ओर चढ़े।  
<small>On the morning of the eleventh, Ang Dorje and Lhakpa Chhiri climbed back up toward Hall with oxygen and a thermos.</small>

**116** `12:59.9` (Hindi 4.22 s, ends 0.68 s before the limit)  
हवा ने उन्हें हॉल से कहीं सौ से दो सौ मीटर नीचे रोक दिया।  
<small>The wind stopped them somewhere between a hundred and two hundred metres below him.</small>

**117** `13:05.0` (Hindi 9.04 s, ends 0.05 s before the limit)  
रेडियो पर हॉल अब भी ठीक लगने की कोशिश में थे: 'बस दो लड़कों को, बड़े थर्मस में कुछ गरम लेकर भेज दो; फिर मैं ठीक हो जाऊँगा।'  
<small>Hall, on the radio, was still trying to sound fine: "Just send a couple of the boys up with a big thermos of something hot, then I'll be fine."</small>

**118** `13:14.9` (Hindi 8.65 s, ends 0.03 s before the limit, stretch 1.01 / 1.01 / 1.01)  
शाम छह बीस पर, बेस कैंप ने न्यूज़ीलैंड में उनकी पत्नी जैन आर्नल्ड से बात करवाई। पहला बच्चा होने वाला था; सातवाँ महीना।  
<small>At six-twenty that evening, base camp patched him through to his wife, Jan Arnold, in New Zealand. She was seven months pregnant with their first child.</small>

**119** `13:23.8` (Hindi 4.84 s, ends 0.03 s before the limit, stretch 1.02 / 1.02 / 1.02)  
'हाय, मेरी जान,' वो बोले। 'उम्मीद है, गर्म बिस्तर में दुबकी हो।'  
<small>"Hi, my sweetheart," he said. "I hope you're tucked up in a nice warm bed."</small>

**120** `13:28.9` (Hindi 4.60 s, ends 0.04 s before the limit, stretch 1.03 / 1.03 / 1.03)  
आख़िरी शब्द: 'तुमसे प्यार करता हूँ। चैन से सोना, मेरी जान।'  
<small>His last words to her were: "I love you. Sleep well, my sweetheart.</small>

**121** `13:33.8` (Hindi 1.48 s, ends 0.04 s before the limit, stretch 1.04)  
'ज़्यादा फ़िक्र मत करना।'  
<small>Please don't worry too much."</small>

**122** `13:36.2` (Hindi 2.19 s, ends 0.34 s before the limit)  
रॉब हॉल की आवाज़, फिर नहीं आई।  
<small>Nobody heard from Rob Hall again.</small>

**123** `13:40.7` (Hindi 9.17 s, ends 0.16 s before the limit)  
पहाड़ की उत्तरी तरफ़, उसी तूफ़ान ने आईटीबीपी के तीन पर्वतारोही घेरे: त्सेवांग स्मानला, दोरजे मोरुप और त्सेवांग पालजोर।  
<small>On the north side of the mountain, the same storm caught three climbers from India's border police: Tsewang Smanla, Dorje Morup and Tsewang Paljor.</small>

**124** `13:50.3` (Hindi 3.62 s, ends 0.64 s before the limit)  
रेडियो पर कहा था, समिट हो गया। लौटा कोई नहीं।  
<small>They had radioed that they'd reached the top. None of them came down.</small>

**125** `13:54.8` (Hindi 8.88 s, ends 0.04 s before the limit)  
दो दिन में, एवरेस्ट पर आठ लोगों की जान गई: रॉब हॉल, एंडी हैरिस, डग हैन्सन, यासुको नाम्बा, स्कॉट फ़िशर, और तीनों भारतीय।  
<small>In two days, eight people died on Everest: Rob Hall, Andy Harris, Doug Hansen, Yasuko Namba, Scott Fischer, and the three Indian climbers.</small>

**126** `14:04.0` (Hindi 4.77 s, ends 0.04 s before the limit)  
दोरजे मोरुप आज भी पहाड़ पर हैं। भारत का प्लान है, उन्हें घर लाना।  
<small>Dorje Morup is still on the mountain. India now plans to bring him home.</small>

**127** `14:09.0` (Hindi 8.34 s, ends 1.25 s before the limit)  
तेरह मई, शाही नेपाली सेना के लेफ़्टिनेंट कर्नल मदन के सी, हल्का किया हेलिकॉप्टर, खुंबू आइसफ़ॉल के ऊपर उड़ा ले गए।  
<small>On May the thirteenth, a pilot from the Royal Nepalese Army, Lieutenant Colonel Madan K. C., flew a stripped-down helicopter above the Khumbu Icefall.</small>

**128** `14:18.9` (Hindi 6.53 s, ends 1.06 s before the limit)  
सिविलियन ऑपरेटर इनकार कर चुके थे। बाद में बोले, हेलिकॉप्टर 'उसकी तय सीमाओं से आगे' ले गए।  
<small>Civilian operators had turned the job down. He said later he pushed the helicopter "beyond its recommended limits."</small>

**129** `14:26.7` (Hindi 8.93 s, ends 0.13 s before the limit)  
'उतरने को जगह न थी,' वो बोले, 'पर किसी तरह कर दिखाया, पर्वतारोही उठा लिए।' वो गाउ और वेदर्स को निकाल लाए।  
<small>"There was no place for us to land," he said, "but somehow, we managed and picked up the climbers." He flew out Makalu Gau and Beck Weathers.</small>

**130** `14:36.0` (Hindi 2.49 s, ends 0.15 s before the limit)  
वेदर्स ने अपना दायाँ हाथ खो दिया।  
<small>Weathers lost his right hand.</small>

**131** `14:38.9` (Hindi 1.36 s, ends 0.56 s before the limit)  
और लोपसांग जांगबू?  
<small>And Lopsang Jangbu?</small>

**132** `14:41.1` (Hindi 3.36 s, ends 0.74 s before the limit)  
उसी अगस्त, उन्होंने उस रात का अपना ब्योरा छपवाया।  
<small>That August he published his own account of that night.</small>

**133** `14:45.4` (Hindi 9.20 s, ends 0.04 s before the limit)  
एक महीने बाद, इक्कीस सितंबर को, ल्होत्से फ़ेस पर, साउथ कोल के उसी रास्ते पर, एवलांच ने उनकी और दो और पर्वतारोहियों की जान ले ली।  
<small>A month later, on September the twenty-first, an avalanche on the Lhotse Face, on the same route to the South Coll, killed him and two other climbers.</small>

**134** `14:54.9` (Hindi 1.12 s, ends 1.04 s before the limit)  
उनका शव नहीं मिला।  
<small>His body was not found.</small>

**135** `14:57.9` (Hindi 1.88 s, ends 0.99 s before the limit)  
दो महीने का बच्चा छोड़ गए।  
<small>He left a two-month-old child.</small>


## 9. Close

**136** `15:01.0` (Hindi 5.31 s, ends 0.75 s before the limit)  
हॉल के तीन क्लाइंट, एक बजे के नियम से लौट आए। वो कभी चोटी तक नहीं पहुँचे।  
<small>Three of Rob Hall's clients turned around because of the one o'clock rule. They never reached the summit.</small>

**137** `15:07.3` (Hindi 1.28 s, ends 0.62 s before the limit)  
पर तीनों घर पहुँचे।  
<small>They all made it home.</small>

**138** `15:09.5` (Hindi 10.60 s, ends 0.13 s before the limit)  
एक महीने तक, हॉल ने टीम को एक नियम रटवाया: टर्नअराउंड टाइम तय करो, उस पर टिको। चढ़ने को इरादा चाहिए; असली हुनर है, ज़िंदा लौटना।  
<small>For a month, Hall had drilled his team on one rule: pick a turnaround time and keep it. Getting up takes determination; the trick is getting back down alive.</small>

**139** `15:20.5` (Hindi 6.84 s, ends 0.05 s before the limit)  
पर दो बजकर दस पर, हैन्सन अभी चढ़ रहे थे; और हॉल का फ़ैसला, कोई नियम नहीं ले सकता था।  
<small>But at two-ten P.M., with Doug Hansen still climbing, Hall faced a choice no rule could make for him.</small>

**140** `15:27.6` (Hindi 4.77 s, ends 0.30 s before the limit)  
लौट जाएँ। या उस क्लाइंट का इंतज़ार करें, जिसे वो मनाकर लाए थे।  
<small>Turn around. Or wait for the client he had talked into coming back.</small>

**141** `15:32.9` (Hindi 1.28 s, ends 1.64 s before the limit)  
उन्होंने इंतज़ार किया।  
<small>He waited.</small>

**142** `15:36.6` (Hindi 1.50 s, ends 1.30 s before the limit)  
और दोनों ही घर नहीं लौटे।  
<small>And neither man made it home.</small>

**143** `15:39.7` (Hindi 3.98 s, ends 0.68 s before the limit)  
तो भूल जाइए कहानी का अंत। ख़ुद को उस चोटी पर रखिए।  
<small>So forget what you know about how this story ends. Put yourself on that summit.</small>

**144** `15:44.6` (Hindi 5.91 s, ends 0.06 s before the limit)  
दो बजकर दस। टर्नअराउंड कब का निकल चुका। नीचे घाटियों में बादल घिर रहे हैं।  
<small>It's two-ten P.M. The turnaround is long gone. Clouds are building in the valleys below.</small>

**145** `15:50.8` (Hindi 3.38 s, ends 0.41 s before the limit)  
और डग हैन्सन अब भी वहीं हैं, बस आपसे थोड़ा नीचे।  
<small>And Doug Hansen is still out there, just below you.</small>

**146** `15:54.9` (Hindi 2.60 s, ends 0.04 s before the limit)  
आप उतर सकते हैं। या रुक सकते हैं।  
<small>You can go down. Or you can wait.</small>

**147** `15:58.5` (Hindi 0.89 s, ends 0.29 s before the limit)  
आप क्या करते?  
<small>What would you have done?</small>

**148** `16:02.7` (Hindi 8.28 s, ends 0.02 s before the limit, stretch 1.00 / 1.04 / 1.00)  
Decision Altitude पर अगली बार: मनास्लू, चोटी से स्की करके नीचे। सब्सक्राइब कीजिए, ताकि अगले फ़ैसले पर आप साथ हों।  
<small>Next on Decision Altitude: Manaslu, 2022, the ski down from the top. Subscribe, so you're there for the next decision.</small>

**149** `16:11.8` (Hindi 9.34 s, ends 0.04 s before the limit, stretch 1.02 / 1.02)  
एक आख़िरी बात, जो याद रखने लायक़ है। उनकी पत्नी जैन आर्नल्ड बताती हैं, रॉब हॉल का ज़ोर था, कि टीम में हर कोई, हर शेरपा का नाम जाने।  
<small>There's one last thing worth remembering. His widow, Jan Arnold, has said Rob Hall insisted that everyone on his expedition knew the name of every Sherpa.</small>

**150** `16:21.4` (Hindi 2.67 s, ends 0.58 s before the limit)  
उनके लिए, ये इज़्ज़त की बात थी।  
<small>For him, it was a matter of respect.</small>

**151** `16:24.9` (Hindi 5.37 s, ends 0.21 s before the limit)  
सिर्फ़ वो गाइड नहीं, जो सुर्ख़ियों में आए। सिर्फ़ वो क्लाइंबर नहीं, जो मशहूर हुए।  
<small>Not just the guides who made the headlines. Not just the climbers whose stories became famous.</small>

**152** `16:30.7` (Hindi 2.31 s, ends 0.59 s before the limit)  
वो लोग, जिनके दम पर चढ़ाई हुई।  
<small>The people who made the climb possible.</small>

**153** `16:33.9` (Hindi 6.12 s, ends 0.03 s before the limit, stretch 1.07 / 1.07)  
एवरेस्ट छोड़ने से पहले, ये हैं दोनों टीमों के क्लाइंबिंग शेरपा: हॉल की, और स्कॉट फ़िशर की।  
<small>So before we leave Everest, here are the climbing Sherpas of both teams, Hall's and Scott Fischer's.</small>

**154** `16:41.3` (Hindi 0.90 s, ends 1.10 s before the limit)  
आंग दोरजे।  
<small>Ang Dorje.</small>

**155** `16:43.5` (Hindi 0.87 s, ends 1.20 s before the limit)  
ल्हाक्पा छिरी।  
<small>Lhakpa Chhiri.</small>

**156** `16:46.6` (Hindi 0.74 s, ends 0.76 s before the limit)  
कामी।  
<small>Kami.</small>

**157** `16:48.4` (Hindi 1.16 s, ends 0.83 s before the limit)  
नवांग नोर्बू।  
<small>Ngawang Norbu.</small>

**158** `16:51.4` (Hindi 0.72 s, ends 0.48 s before the limit)  
तेनज़िंग।  
<small>Tenzing.</small>

**159** `16:52.8` (Hindi 0.91 s, ends 0.40 s before the limit)  
अरिता।  
<small>Arita.</small>

**160** `16:54.4` (Hindi 0.62 s, ends 0.57 s before the limit)  
छुल्दुम।  
<small>Chuldum.</small>

**161** `16:56.6` (Hindi 1.15 s, ends 0.95 s before the limit)  
लोपसांग जांगबू।  
<small>Lopsang Jangbu.</small>

**162** `16:58.9` (Hindi 1.26 s, ends 0.65 s before the limit)  
नवांग तोपचे।  
<small>Ngawang Topche.</small>

**163** `17:01.8` (Hindi 0.80 s, ends 1.23 s before the limit)  
ताशी छिरिंग।  
<small>Tashi Tshering.</small>

**164** `17:04.1` (Hindi 1.13 s, ends 0.78 s before the limit)  
नवांग दोरजे।  
<small>Ngawang Dorje.</small>

**165** `17:07.0` (Hindi 1.06 s, ends 1.06 s before the limit)  
नवांग स्या क्या।  
<small>Ngawang Sya Kya.</small>

**166** `17:09.4` (Hindi 1.06 s, ends 0.94 s before the limit)  
नवांग तेंदी।  
<small>Ngawang Tendi.</small>

**167** `17:11.6` (Hindi 0.78 s, ends 0.23 s before the limit)  
बिग पेम्बा।  
<small>Big Pemba.</small>

**168** `17:14.1` (Hindi 4.38 s, ends 0.46 s before the limit)  
चौदह नाम। बैकग्राउंड के किरदार नहीं। फ़ुटनोट नहीं।  
<small>Fourteen names. Not background characters. Not footnotes.</small>

**169** `17:19.2` (Hindi 3.11 s, ends 0.10 s before the limit)  
वो, जो वहाँ थे। वो, जो मायने रखते थे।  
<small>People who were there. People who mattered.</small>

**170** `17:22.7` (Hindi 2.49 s, ends 0.39 s before the limit)  
और वो लोग, जिन्हें याद रखना चाहिए।  
<small>And people who deserve to be remembered.</small>


---

## Check with a native speaker

These lines are judgement calls on tone or idiom. Each one keeps the English facts. The question is whether the Hindi sounds right.

1. **Line 9 (voice test c): "आठ लोग मर चुके होंगे".** It is plain and direct. The softer "आठ लोगों की जान जा चुकी होगी" adds about 0.9 s and does not fit at 4.5 syllables a second. Line 8 already uses the softer form.
2. **Line 5: "डेडलाइन को गुज़रे, सत्तर मिनट।"** It sits under the kinetic type SEVENTY MINUTES PAST THE DEADLINE. Is it as hard a hit as the English?
3. **Line 11: "एवरेस्ट पर भरोसे का नाम था, रॉब हॉल"** for "the man you wanted on Everest". Is it idiomatic, or too much like an advert?
4. **Line 16: "कोई भी बेवक़ूफ़"** for "any bloody idiot". Is it too mild or too rude for Hall's voice? (ऐरा-ग़ैरा is one option.)
5. **Line 2: "दुनिया की चोटी"** for "the highest point on Earth".
6. **Line 62: "आम तौर पर"** for the statistical "median". It is accurate in spirit but not technical. "मीडियन" would need about 0.5 s more.
7. **Line 81: "निढाल हो चुके थे"** for "had collapsed".
8. **Line 93: "चीनी मिट्टी-सी सफ़ेद"** for "the colour of porcelain", next to "पाले से ढका". Respectful enough?
9. **Line 101: "वेदर्स और नाम्बा को, वहीं रहने दिया।"** The subject is dropped, as Hindi often does. Is "रहने दिया" gentle enough and still clear?
10. **Line 108: "कोई तब तक मरा नहीं, जब तक गर्म होकर भी बेजान न हो।"** Does it carry "warm and dead" clearly, and does it read as a rule rather than advice?
11. **Line 115: "दो लड़कों"** for Hall's "a couple of the boys" (meaning Sherpas). It is faithful to the quote. Does it sound dismissive in Hindi?
12. **Line 117: "गर्म बिस्तर में दुबकी हो"** for "tucked up in a nice warm bed". Tender enough?
13. **Line 122: "रेडियो पर कहा था, समिट हो गया।"** This is climbers' slang. The ITBP summit claim is doubted (S14). The English hedges with "radioed that", and this line keeps it as their report.
14. **Line 137: "और हॉल का फ़ैसला, कोई नियम नहीं ले सकता था"** for "a choice no rule could make for him". Clear on first hearing?
15. **Line 146: "उनकी पत्नी जैन आर्नल्ड"** for "his widow". पत्नी was chosen as warmer and more usual in speech than विधवा.
16. **Lines 23 and 40** have no verb ("उम्र तेईस साल", "चोटी तीन बजे या बाद में"). This is punchy narration style. Check it doesn't sound like notes.
17. **Line 41 and line 135**: "नियम काम आया" / "पर तीनों घर पहुँचे" have to land with the on-screen "They all made it home".
18. **Pronunciations to confirm**: बीडलमैन, टास्के, कासिश्के. For the Sherpa names, confirm नवांग vs ङवाङ and ताशी छिरिंग. A Sherpa or Nepali speaker is the right check for the name roll.

## What was dropped or compressed to fit (no on-screen fact lost)

- Line 17: "One of his clients" became "एक क्लाइंट".
- Line 18: "vertical" is carried by "चोटी से ... नीचे" and the route map.
- Line 33: "next morning" became "सुबह" inside Ang Dorje's words (context makes it the next morning).
- Line 69: "He and Hansen" became "दोनों".
- Line 84: Gau "later described ... shouting" lost "later" and "shouting". The quote "स्कॉट, चलो, चलो!" carries the shout.
- Line 125: "a pilot" is carried by "उड़ा ले गए".
- Line 127: "He flew out" became "निकाल लाए".
