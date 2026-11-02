"""Directed delivery for dub lines 1-20 (pilot): phrase splits, delivery tags and pauses.

Each line is a list of (phrase, tag, gap_after). The phrases joined with spaces are the line's text;
assemble.py checks that they equal lines_hi.HI[n] (after the wording changes in lines_hi.py).

STYLE SHEET
  tag    speed (start / max)  use
  HOOK   0.92 / 1.00   short dramatic lines and the punch phrase of a line
  NUM    0.95 / 1.02   numbers, times, dates: deliberate, never rushed
  NARR   1.04 / 1.10   ordinary narration
  QUOTE  0.98 / 1.06   the quoted words (Hall, Hansen)
  ATTR   1.10 / 1.12   attribution inside a quote ("उन्होंने कहा", "वो बोले"): lighter and quicker
  Q      0.94 / 1.00   questions / direct address; the phrase ends with '?', so the pitch rises

  gap    nominal / minimum (s)   where
  b      0.12 / 0.08   a breath inside a clause
  c      0.28 / 0.18   comma or clause break (English commas breathe 0.26-0.38 s in v4)
  s      0.50 / 0.36   sentence end (English: 0.44-0.58 s)
  k      0.50 / 0.35   the pause BEFORE a key word or punch phrase
  q      0.32 / 0.25   before a quotation starts (and after its attribution)
  h      0.70 / 0.50   after a hook sentence, inside a line
The pause AFTER the last phrase of a line is the gap to the next English line start (the window rule
keeps >= 0.8 s after hook/visual pauses and every scripted pause).

fit order (assemble.py): nominal speeds and gaps -> squeeze gaps toward their minimum -> raise every
phrase's speed in 0.02 steps up to its tag's max -> if still long, the line is reported OVER.
"""
STYLE = {"HOOK": (0.92, 1.00), "NUM": (0.95, 1.02), "NARR": (1.04, 1.10), "QUOTE": (0.98, 1.06),
         "ATTR": (1.10, 1.12), "Q": (0.94, 1.00)}
GAPS = {"b": (0.12, 0.08), "c": (0.28, 0.18), "s": (0.50, 0.36), "k": (0.50, 0.35), "q": (0.32, 0.25),
        "h": (0.70, 0.50), None: (0.0, 0.0)}

LINES = {
    1: [("दो बजकर दस।", "NUM", "s"), ("दस मई, सन छियानवे।", "NUM", None)],
    2: [("रॉब हॉल,", "NARR", "c"), ("दुनिया की चोटी पर खड़े हैं।", "NARR", None)],
    3: [("महीने भर से,", "NARR", "b"), ("क्लाइंट्स को एक ही बात:", "NARR", "c"),
        ("टर्नअराउंड टाइम,", "NARR", "b"), ("एक बजे।", "NUM", "s"),
        ("चोटी कितनी भी पास हो,", "NARR", "c"), ("लौटना है।", "HOOK", None)],
    4: [("और अब,", "HOOK", "k"), ("दो बजकर दस।", "HOOK", None)],
    5: [("डेडलाइन को गुज़रे सत्तर मिनट।", "HOOK", None)],
    6: [("नीचे एक क्लाइंट है,", "NARR", "c"), ("जिसे हॉल मनाकर फिर लाए,", "NARR", "c"),
        ("जो यहाँ एक बार नाकाम हो चुके हैं।", "NARR", "s"),
        ("हॉल के सामने दो रास्ते:", "NARR", "k"), ("लौटाएँ,", "HOOK", "c"), ("या इंतज़ार करें।", "HOOK", None)],
    7: [("बरसों में उन्होंने,", "NARR", "b"), ("एवरेस्ट के सबसे सावधान गाइड्स में साख बनाई है।", "NARR", None)],
    8: [("छत्तीस घंटों में,", "NUM", "c"), ("उनकी टीम के चार लोग मर चुके होंगे।", "NARR", "k"),
        ("ख़ुद रॉब हॉल भी।", "HOOK", None)],
    9: [("तूफ़ान आ रहा है।", "HOOK", "h"), ("थमने तक, आठ लोग मर चुके होंगे।", "HOOK", None)],
    10: [("ये कहानी है उस एक फ़ैसले की,", "NARR", "c"), ("जिस पर सब टिका था:", "NARR", "s"),
         ("एक सावधान इंसान ने वो क्यों किया,", "NARR", "c"),
         ("उनकी जगह आप होते, तो क्या करते?", "Q", None)],
    11: [("सन छियानवे के वसंत में,", "NUM", "c"), ("एवरेस्ट पर भरोसे का नाम था,", "NARR", "k"), ("रॉब हॉल।", "NARR", "s"),
         ("पैंतीस साल के न्यूज़ीलैंडर,", "NARR", "c"), ("जो नब्बे से पंचानवे तक,", "NARR", "c"),
         ("उनतालीस लोगों को चोटी पहुँचा चुके थे।", "NARR", None)],
    12: [("उनकी कंपनी, एडवेंचर कंसल्टेंट्स,", "NARR", "c"),
         ("हर क्लाइंट से लेती थी,", "NARR", "b"), ("पैंसठ हज़ार डॉलर।", "NUM", None)],
    13: [("पर असल में क्लाइंट्स पैसा दे रहे थे,", "NARR", "b"), ("उनकी सूझबूझ के लिए।", "NARR", "s"),
         ("और उस सूझबूझ का निचोड़ था,", "NARR", "k"), ("एक नियम।", "HOOK", None)],
    14: [("वापसी का वक़्त तय करो, उस पर टिको।", "NARR", None)],
    15: [("हॉल ने टीम से कहा,", "NARR", "c"), ("ये शायद दोपहर एक बजे होगा,", "NARR", "c"),
         ("और चोटी कितनी भी पास हो,", "NARR", "c"), ("सब लौटेंगे।", "NARR", None)],
    16: [("'इरादा पक्का हो,'", "QUOTE", "b"), ("उन्होंने कहा,", "ATTR", "q"),
         ("'तो कोई भी बेवक़ूफ़ ये पहाड़ चढ़ जाए।", "QUOTE", "s"), ("असली हुनर है,", "QUOTE", "k"),
         ("ज़िंदा लौटना।'", "HOOK", None)],
    17: [("एक क्लाइंट ये चुभन ख़ूब जानता था।", "NARR", "s"),
         ("डग हैन्सन,", "NARR", "c"), ("सिएटल के छियालीस साल के डाक कर्मचारी।", "NARR", None)],
    18: [("एक साल पहले,", "NARR", "c"), ("हॉल के सन पंचानवे के एक्सपीडिशन में,", "NUM", "c"),
         ("गहरी बर्फ़ और देर की वजह से,", "NARR", "c"),
         ("उन्हें चोटी से बस तीन सौ तीस फ़ुट नीचे से,", "NUM", "b"), ("लौटना पड़ा था।", "NARR", None)],
    19: [("हॉल को उनके लिए बुरा लगा।", "NARR", "s"), ("हैन्सन को दोबारा मनाया,", "NARR", "c"),
         ("और फ़ीस भी घटाई।", "NARR", None)],
    20: [("'ये काम निपटाकर,", "QUOTE", "b"), ("इससे छुटकारा चाहता हूँ,'", "QUOTE", "b"), ("वो बोले।", "ATTR", "q"),
         ("'दोबारा यहाँ न आना पड़े।'", "QUOTE", None)],
}
