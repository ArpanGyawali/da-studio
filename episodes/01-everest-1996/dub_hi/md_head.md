# Episode 01, Everest 1996: Hindi dub script

Status: full dub rendered with voice B (Chatterbox Multilingual 'hi' + the synthetic hm_psi reference). Not reviewed by a native speaker yet (see `REVIEW.md`). {N} lines, one for each English line in `voice_test/full_v6/timings_v6.csv`; {FITS} of {N} end inside their window as rendered.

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
