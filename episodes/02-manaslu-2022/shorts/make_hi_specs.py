#!/usr/bin/env python3
"""Derive the Hindi Shorts (①②④⑤, slugs *_hi) from their English entries in shorts_spec.json (10 Nov 2026).

Same visuals, timing logic and sound; narration = the episode's Hindi dub voice (voice_hi/takes_hi.json: NEW lines
recorded with the dub's model/reference/settings, the rest cut from the dub dialogue stem); her own WEF voice stays in
English with a Hindi caption (wording of the long video's Hindi subtitles); on-screen text in Hindi; her name
"हिलारी नेल्सन"; Anup Rai never "Sherpa". Hindi ③ was built by hand earlier and is left as it is.
    python3 make_hi_specs.py && python3 build_shorts.py
"""
import copy
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = HERE / "shorts_spec.json"
END = "पूरी कहानी हिंदी ऑडियो में भी\nनीचे वीडियो लिंक पर टैप करें ↓"   # creator, 10 Nov: tell viewers the long video has Hindi audio
CTX = "मनास्लु · सितंबर 2022"

# English segment id -> Hindi take id (voice_hi/takes_hi.json); WEF lines keep the English audio + Hindi caption
TAKE = {"n1a": "s1a", "n1b": "s1b", "n1c": "s1c", "d07": "d07", "c06": "c06p", "c08": "c08",
        "n2a": "s2a", "n2b": "s2b", "r07": "r07p", "r09": "r09", "r11": "r11", "r12": "r12",
        "n5a": "s5a", "k09": "k09", "k10": "k10", "k11": "k11", "k12": "k12", "k12a": "k12a", "k15": "k15p",
        "f1": "f1", "f2": "f2", "f3": "f3", "t03": "t03", "s5x": "s5x", "f6": "f6", "f4": "f4", "f5": "f5", "f7": "f7",
        "t04": "t04", "t05a": "t05a", "t10": "t10", "t11": "t11", "t12": "t12", "t13": "t13"}
WEF_CAP = {"c00": "मेरे काम में नाकामी का मतलब अक्सर ज़िंदगी या मौत हो सकता है।",
           "k08": "आप सब कुछ अकेले कर सकते हैं।"}

COMMON = {
    "Hilaree Nelson, 2018": "हिलारी नेल्सन, 2018",
    "Hilaree Nelson": "हिलारी नेल्सन",
    "Fixed ropes on Manaslu, 2016": "मनास्लु पर फ़िक्स्ड रस्सियाँ, 2016",
    "Manaslu summit ridge, 2011": "मनास्लु की चोटी की धार, 2011",
    "Tell us below.": "नीचे बताइए।",
}

PER = {
    "s1_saidno": dict(
        title="उन्होंने कहा \"बहुत ख़तरनाक\"। 4 दिन बाद वो फिर गईं।",
        pinned="4 दिन में क्या बदला?",
        cover={"visual": 0, "title": "उन्होंने कहा\nना।", "accent": "ना।", "pill": "4 दिन में क्या बदला?"},
        text={"SHE SAID\nNO.": "उन्होंने कहा\nना।", "NO.": "ना।",
              "23 SEP 2022": "23 सितंबर 2022 · अनुवाद",
              "Yesterday we ended our summit bid when we decided it was too dangerous to move from C3 to C4.":
                  "कल हमने समिट की कोशिश रोक दी, जब लगा कि C3 से C4 जाना बहुत ख़तरनाक है।",
              "too dangerous": "बहुत ख़तरनाक",
              "22 SEP": "22 सितंबर", "23 SEP": "23 सितंबर", "24 SEP": "24 सितंबर", "25 SEP": "25 सितंबर", "26 SEP": "26 सितंबर",
              "A rope to the top.": "चोटी तक रस्सी।", "Another team on top.": "एक टीम चोटी पर।",
              "The forecast clears.": "मौसम साफ़ होने की ख़बर।",
              "10:42 by Morrison · the operator said 11:30": "10:42, मॉरिसन के अनुसार · ऑपरेटर: 11:30",
              "NO": "ना", "What changed? Tell us below.": "क्या बदला? नीचे बताइए।"},
        anchors={"n1b.w:day": "n1b.w:दिन", "n1b.w2:day": "n1b.w:ऊपर", "n1b.w:reasons": "n1b.w:वजहें",
                 "d07.w:dangerous": "d07.w:ख़तरनाक", "n1c.w:too": "n1c.w:बहुत"}),
    "s2_sixmetres": dict(
        title="इस पहाड़ पर 'चढ़ने' वाले ज़्यादातर लोग चोटी तक पहुँचे ही नहीं",
        pinned="6 मीटर के लिए 404 लोग क्यों आए?",
        cover={"visual": 0, "title": "सिर्फ़\n6 मीटर?", "accent": "6 मीटर?", "pill": "क्या ये जोखिम लायक़ था?"},
        text={"Most people\nwho 'climbed'\nthis mountain\nnever reached\nthe top.": "इस पहाड़ पर\n'चढ़ने' वाले\nज़्यादातर लोग\nचोटी तक\nपहुँचे ही नहीं।",
              "never reached": "चोटी तक", "the top.": "पहुँचे ही नहीं।",
              "2022: ONLY THE\nTRUE SUMMIT COUNTS": "2022: अब सिर्फ़\nअसली चोटी गिनी जाएगी",
              "Manaslu permits": "मनास्लु परमिट", "AUTUMN 2021": "पतझड़ 2021", "AUTUMN 2022": "पतझड़ 2022",
              "Manaslu base camp, 2023": "मनास्लु बेस कैंप, 2023",
              "15 SEP · 8:28 PM": "15 सितंबर · रात 8:28", "The rope fixers reach the top": "रस्सी लगाने वाले चोटी पर पहुँचे",
              "\"waist-deep snow\"": "“कमर तक बर्फ़”",
              "Would you climb 8,000 m\nfor 6 more?": "क्या आप 6 मीटर और के लिए\n8,000 मीटर चढ़ेंगे?"},
        ridge={"fore": "फ़ोर-समिट", "top": "असली चोटी", "most": "ज़्यादातर यहीं रुके", "gap": "6–7 मी", "scale": "पैमाने पर नहीं"},
        anchors={"n2a.w:here": "n2a.w:यहीं", "n2a.w:few": "n2a.w:कुछ", "r07.w:only": "r07.w:सिर्फ़",
                 "n2b.w:record": "n2b.w:रिकॉर्ड", "r11.w:terrible": "r11.w:भयानक"}),
    "s4_twoways": dict(
        title="रस्सियाँ या स्की? 8,163 मीटर पर उन्हें चुनना था",
        pinned="रस्सियाँ… या स्की?",
        cover={"visual": 0, "title": "रस्सियाँ…\nया स्की?", "accent": "या स्की?"},
        text={"TWO WAYS\nDOWN.": "उतरने के\nदो रास्ते।", "DOWN.": "दो रास्ते।",
              "26 SEP · 10:42": "26 सितंबर · 10:42", "The true summit · 8,163 m": "असली चोटी · 8,163 मी",
              "ROPES": "रस्सियाँ", "fresh lines · Sherpa team": "ताज़ा लाइनें · शेरपा टीम",
              "SKIS": "स्की", "from the summit · the drop": "चोटी से · सीधी ढलान",
              "Manaslu summit crest, 2022 · not them": "मनास्लु की चोटी, 2022 · ये वो नहीं",
              "Jim Morrison, her partner, later wrote": "जिम मॉरिसन, उनके पार्टनर, ने बाद में लिखा",
              "What happened next\nis still argued about.": "आगे क्या हुआ,\nइस पर आज भी बहस है।"},
        anchors={"k12.w:two": "k12.w:लोहे"}),
    "s5_fixer": dict(
        title="आप मनास्लु पर रोप फ़िक्सर हैं। रस्सियाँ दबी हैं। क्या आप जाएँगे?",
        pinned="ऊपर जाएँ या रुकें?",
        cover={"visual": 0, "title": "आप हैं\nरोप फ़िक्सर।", "accent": "रोप फ़िक्सर।", "pill": "रस्सियाँ दबी हैं। क्या आप जाएँगे?"},
        text={"YOU ARE A\nROPE FIXER.": "आप हैं\nरोप फ़िक्सर।", "ROPE FIXER.": "रोप फ़िक्सर।",
              "26 SEP · MORNING": "26 सितंबर · सुबह", "A high camp on Manaslu in wind, 2016": "हवा में मनास्लु का ऊँचा कैंप, 2016",
              "\"…had buried the rope and made it dangerous.\"": "“…रस्सी दबाकर, ख़तरनाक बना दी थी।”",
              "Elite Exped, the fixers' company": "एलीट एक्सपेड, फ़िक्सरों की कंपनी",
              "15 DAYS": "15 दिन", "of snow": "बर्फ़", "A high camp on Manaslu, Sept 2022": "मनास्लु का ऊँचा कैंप, सितंबर 2022",
              "That morning, the slope between Camp 3 and Camp 4 released (~11:30)": "उसी सुबह, कैंप 3 और 4 के बीच की ढलान टूटी (~11:30)",
              "Climbers on the fixed ropes, Manaslu, Sept 2022": "फ़िक्स्ड रस्सियों पर पर्वतारोही, मनास्लु, सितंबर 2022",
              "15 SEP · 8:28 PM": "15 सितंबर · रात 8:28", "Go up\nor wait?": "ऊपर जाएँ\nया रुकें?", "Vote ↓": "वोट करें ↓",
              "They went.": "वो गए।", "Pam Dorjee": "पाम दोर्जी", "Karma Gelje": "कर्मा गेल्जे", "Pasang Nima": "पासाङ निमा",
              "Dawa Chettar": "दावा छेतर", "Sherpa": "शेरपा"},
        anchors={"f3.w:buried": "f3.w:दबा"}),
}


def tr(v, table):
    if isinstance(v, str):
        return table.get(v, v)
    if isinstance(v, list):
        return [tr(x, table) for x in v]
    if isinstance(v, dict):
        return {k: (tr(x, table) if k not in ("kind", "from", "to", "at", "pos", "clip", "src", "plate") else x) for k, x in v.items()}
    return v


def main():
    S = json.load(open(SPEC))
    by = {x["slug"]: x for x in S["shorts"]}
    takes = json.load(open(HERE / "voice_hi" / "takes_hi.json"))
    out = [x for x in S["shorts"] if not (x["slug"].endswith("_hi") and x["slug"] != "s3_twonames_hi")]
    for slug, P in PER.items():
        en = by[slug]
        hi = copy.deepcopy(en)
        table = {**COMMON, **P["text"]}
        hi.update({"id": en["id"] + "-HI", "slug": slug + "_hi", "num": en["num"] + " HI", "name": en["name"] + " (Hindi)",
                   "title": P["title"], "context": CTX, "takes": "voice_hi/takes_hi.json", "cover": P["cover"],
                   "pinned_bar": {**en["pinned_bar"], "text": P["pinned"], "endText": END}})
        segs = []
        for g in hi["segments"]:
            if "pause" in g:
                segs.append(g)
                continue
            if g["id"] in WEF_CAP:  # her own English voice, Hindi caption
                g2 = dict(g)
                g2["caption"] = WEF_CAP[g["id"]]
                segs.append(g2)
                continue
            tid = TAKE[g["id"]]
            ng = {"id": g["id"], "new": takes[tid]["text"], "id_take": tid, "gap": g.get("gap", 0.4), "src": g.get("src", [])}
            if g.get("nocap"):
                ng["nocap"] = True
            segs.append(ng)
        hi["segments"] = segs
        hi["cards"] = [tr(c, table) for c in hi["cards"]]
        for v in hi["visuals"]:  # the split-screen labels live in the visual layer
            if v.get("kind") == "stack":
                for k in ("aLabel", "aSub", "bLabel", "bSub"):
                    v[k] = table.get(v[k], v[k])
        for c in hi["cards"]:
            if c["kind"] == "ridge" and P.get("ridge"):
                c["l"] = P["ridge"]
        txt = json.dumps(hi, ensure_ascii=False)
        for a, b in P["anchors"].items():
            txt = txt.replace(f'"{a}', f'"{b}')
        hi = json.loads(txt)
        hi["flags"] = [f"Hindi version of {en['num']} (creator-approved lines, 10 Nov 2026): Hindi dub voice; her WEF voice stays English with a Hindi caption; on-screen text in Hindi; \"हिलारी नेल्सन\"."] + en.get("flags", [])
        hi["post_day"] = en["post_day"]
        i = [x["slug"] for x in out].index(slug)
        out.insert(i + 1, hi)
    S["shorts"] = out
    SPEC.write_text(json.dumps(S, indent=1, ensure_ascii=False) + "\n")
    print([x["slug"] for x in out])


if __name__ == "__main__":
    main()
