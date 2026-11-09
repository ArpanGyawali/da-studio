"""Write ../REVIEW.md: the wording the creator must approve (every line), hard fits, names to check by ear, measured stats."""
import json, statistics as st
from collections import Counter
from pathlib import Path
import sys
H = Path(__file__).resolve().parent
DUB = H.parent
sys.path.insert(0, str(H))
from common import lines_hi, timeline
plan = json.load(open(H / "plan_full.json"))
asr = json.load(open(H / "asr_lines_full.json")) if (H / "asr_lines_full.json").exists() else {}
mixm = json.load(open(DUB / "mix_hi_measure.json")) if (DUB / "mix_hi_measure.json").exists() else {}
ENG = {r["id"]: r["text"] for r in timeline()}
NAMES = {"हिलारी": "Hilaree", "नेल्सन": "Nelson", "मनास्लु": "Manaslu", "जिम मॉरिसन": "Jim Morrison", "मॉरिसन": "Morrison",
         "टेलुराइड": "Telluride", "कोलोराडो": "Colorado", "शैमोनी": "Chamonix (French: sha-mo-NEE)", "ल्होत्से": "Lhotse",
         "पापसुरा": "Papsura", "काकाबो राज़ी": "Hkakabo Razi", "माउंट टायरी": "Mount Tyree", "म्यांमार": "Myanmar",
         "पुर बहादुर": "Pur Bahadur", "गुरुङ": "Gurung (Nepali final ङ)", "युक्ता": "Yukta", "लाप्राक": "Laprak", "गोरखा": "Gorkha",
         "क्रिस्टिन हारिला": "Kristin Harila", "पाल्देन नाम्ग्ये": "Palden Namgye", "युल्हा नुर्बु": "Yulha Nurbu", "पेम्बा शर्वा": "Pemba Sharwa",
         "इयन मैकैमन": "Ian McCammon", "एलीट एक्सपेड": "Elite Exped", "पाम दोर्जी": "Pam Dorjee", "कर्मा गेल्जे": "Karma Gelje",
         "पासाङ निमा": "Pasang Nima (Nepali ङ)", "दावा छेतर": "Dawa Chettar", "काठमांडू पोस्ट": "Kathmandu Post (the paper's English name)",
         "अनुप राई": "Anup Rai", "संखुवासभा": "Sankhuwasabha", "योस्ट कोबुश": "Jost Kobusch", "कान्तिपुर": "Kantipur",
         "एवरेस्ट क्रॉनिकल": "Everest Chronicle", "ऐलन आर्नेट": "Alan Arnette", "स्वयम्भूनाथ": "Swayambhunath",
         "काठमाडौं": "Kathmandu, Nepali form", "दावा छिरिङ": "Dawa Chhiring (Nepali ङ)", "ललिता": "Lalita",
         "थॉमसन रॉयटर्स": "Thomson Reuters", "ब्रॉड पीक": "Broad Peak", "निर्मल पुर्जा": "Nirmal Purja", "शेर्पा": "Sherpa (Nepali शेर्पा)",
         "Decision Altitude": "channel name, said as डिसिज़न ऑल्टिट्यूड", "ट्रू समिट": "true summit (English term, said once)",
         "सी थ्री": "C3 / C4 (her note)"}
L = [p for p in plan.values() if "phrases" in p]
ph = [r for p in L for r in p["phrases"]]
bins = Counter("1.00 (natural)" if r["stretch"] <= 1.004 else "1.00-1.03" if r["stretch"] <= 1.03 else "1.03-1.05" if r["stretch"] <= 1.05 else "1.05-1.08" for r in ph)
offs = [p["start_offset"] for p in L]
out = ["# Hindi dub, episode 02 (Manaslu 2022): review sheet\n",
       "Voice B as episode 01 (Chatterbox Multilingual `hi`, voice reference = the synthetic Kokoro hm_psi clip; no real person cloned; "
       "same settings). Her own WEF clips stay in English. **Nobody has listened to this yet**: everything below is measured "
       "(lengths, stretch, Whisper, loudness). Listen to `ep02_mix_hi.m4a` with `dub_script_hi.md` open.\n",
       "## Measured\n",
       f"- Lines dubbed: {len(L)} (+ 4 WEF clips in her own voice). Inside their window: {sum(p['status'] == 'ok' for p in L)}; OVER: {[p['id'] for p in L if p['status'] != 'ok'] or 'none'}.",
       f"- Phrases: {len(ph)}. Stretch (atempo, pitch kept): " + ", ".join(f"{k}: {bins[k]}" for k in ["1.00 (natural)", "1.00-1.03", "1.03-1.05", "1.05-1.08"] if bins[k]) + ". Nothing slowed down.",
       f"- Start vs English: {sum(abs(o) < 1e-6 for o in offs)} lines start exactly on the English start, {sum(o < 0 for o in offs)} start early (max {min(offs):+.2f} s), none late.",
       f"- Room left after the line: median {st.median(p['slack'] for p in L):.2f} s; pauses squeezed toward their minimum in {sum(p['gap_scale'] < 1 for p in L)} lines.",
       ]
if asr:
    v = list(asr.values())
    out.append(f"- Whisper small (hi) on each assembled line: mean word accuracy {st.mean(x['word_acc'] for x in v):.2f} (median {st.median(x['word_acc'] for x in v):.2f}), "
               f"mean char error {st.mean(x['cer'] for x in v):.2f} (median {st.median(x['cer'] for x in v):.2f}). Episode 01: 0.74 / 0.16. "
               "Whisper small is weak on Hindi and on names: a low score flags a line to listen to, it is not proof of an error.")
if mixm:
    out.append(f"- Mix: {mixm['mix_lufs']} LUFS integrated, true peak {mixm['true_peak_dbtp']} dBTP (ffmpeg: {mixm['ffmpeg_ebur128_I']} LUFS, {mixm['ffmpeg_true_peak']} dBFS); "
               f"{mixm['samples']} samples = {mixm['seconds']:.3f} s, same as the English v5 mix: {mixm['equal_length']}. Hindi speech over the M&E: median "
               f"{mixm['speech_over_me_db']['median']} dB (p5 {mixm['speech_over_me_db']['p5']}). The speck silence and the signal drop stay digital silence: {mixm['gates_peak_abs']}.")
out += ["\n## 1. Wording to approve (every line is new Hindi)\n",
        "Compact: id · Hindi · English. Lines marked ★ are judgement calls explained in section 2.\n",
        "| id | Hindi | English |", "|---|---|---|"]
STAR = {"r03", "t13", "n06", "t10", "k02", "x09", "x11", "o01", "o06", "e01", "s01", "r09", "k06", "h03", "n06", "c04", "c06", "p01b", "s03", "s04", "s05", "r04", "d08", "d14", "d15", "d17", "l06", "l07", "l09", "t04", "t20", "k12", "f01", "f02", "f04",
        "h08", "h12", "a04", "a13", "n08", "q03a", "q10", "w03", "w04", "w09", "x04", "x07", "o07"}
for i, t, _ in lines_hi():
    out.append(f"| {i}{' ★' if i in STAR else ''} | {t} | {ENG[i]} |")
out += ["\n## 2. Judgement calls\n",
        "- **c04** (changed 10 Nov: 'बहुत ही ख़तरनाक', see 3b) 'The slope above her' said as ढलान (the cold open's picture is the slope); 'too dangerous' last, under the kinetic card.",
        "- **c06, t16** 'the true summit' = असली चोटी everywhere; **r04** introduces it once as 'असली चोटी, यानी ट्रू समिट' so viewers who know the English term connect them.",
        "- **p01b** 'a life the global headlines barely mentioned' = 'जिसकी ख़बर, दुनिया में मुश्किल से छपी' (whose news was barely printed anywhere).",
        "- **s03** 'first ski descent of Lhotse, the world's fourth-highest mountain' = 'चौथे सबसे ऊँचे पहाड़, ल्होत्से से, पहली बार स्की करके उतरे' ('the world's' is implied; with it the line needed 5 % stretch).",
        "- **s04** 'only half of her story, and the other half is failure' = two short sentences with a held beat before नाकामी.",
        "- **s05** 'all ended without a summit' = 'तीनों बार, चोटी तक नहीं पहुँचीं'.",
        "- **d08** Morrison's 'four words' stays true in Hindi: 'पहाड़ ने ना कहा' is four words.",
        "- **d14** the quote is joined ('हँसते-मुस्कुराते, कमाल लगा!') and the attribution comes first: the English split needed ~16 % stretch.",
        "- **d15** 'The careful veteran' = 'सावधान अनुभवी' (a noun phrase; 'अनुभवी क्लाइंबर' did not fit). Check it does not sound clipped.",
        "- **d17** 'you don't stop looking up' = 'नज़र ऊपर ही रहती है' (the eyes stay on the top).",
        "- **l06, l07** McCammon's 'walked past / walked into ... warning signs' = 'इशारे पार कर गए'; 'than when those things were missing' = 'उन मौक़ों के मुक़ाबले, जब ये बातें नहीं थीं'. Check l07 is clear on first hearing.",
        "- **l09/l10** 'it tells you about people / not about the snow': 'पर' dropped from l09 to fit; the contrast sits in l10's 'बर्फ़ के बारे में, ये कुछ नहीं बताती'.",
        "- **t04** 'So four of them go back up' = 'तो चार, फिर ऊपर जाते हैं' (1.9 s slot).",
        "- **t20** 'a knife-edge corniced ridge with eight thousand feet of air below' = 'छज्जेदार, चाकू जैसी धार, और नीचे आठ हज़ार फ़ुट हवा'.",
        "- **k12** 'two metal edges' = 'लोहे के दो किनारे' (the ski edges are steel; लोहा is how people say it).",
        "- **f01** 'she triggered a small avalanche' = 'हिलारी से एक छोटा एवलांच शुरू हो गया': Hindi's accidental 'से' (as in 'मुझसे गिलास टूट गया') keeps Morrison's fact without adding blame. Please confirm the tone.",
        "- **f02** the English suspension 'down the south side… of the mountain' is kept as a held pause: '…नीचे बहती चली गईं। पहाड़ की… दक्षिणी तरफ़।'",
        "- **f04** 'Hilaree Nelson does not survive the fall.' = 'हिलारी नेल्सन… बच नहीं पातीं।' with a held pause after the name ('the fall' is the previous lines).",
        "- **h08** 'the Kathmandu Post' keeps the paper's English name (काठमांडू पोस्ट); the city in q10 is said the Nepali way, काठमाडौं. Decide whether both should be the same.",
        "- **h12** 'the piled-up snow ultimately gave way' = 'जमा हुआ बोझ, आख़िर ढह गया' (the 'weight' of h10).",
        "- **a04** Kobusch's 'the smiling Buddha' = 'मुस्कुराता बुद्ध'; 'because' carried by the pause ('…कुछ भी उन्हें उदास नहीं कर पाता था').",
        "- **a13** 'dies on the mountain' = 'पहाड़ पर दम तोड़ देते हैं' (plain, common in Hindi news; not graphic).",
        "- **n08** 'the hired high-altitude workers' = 'ऊँचाई पर मज़दूरी करने वाले वर्कर्स'.",
        "- **q03a** 'He' made explicit as मॉरिसन: the lens break and a mid-roll sit between this line and the last mention of him.",
        "- **w03** 'his widow, Lalita Rai' = 'उनकी पत्नी ललिता' (warmer than विधवा, as episode 01 line 146; the second राई dropped to fit).",
        "- **w04** 'I don't have any income… my life is broken.' = 'कोई कमाई नहीं है, मेरी ज़िंदगी टूट गई है।' (one breath; the '…' cost 0.5 s that the slot does not have).",
        "- **x04** 'if you don't go up for the right reasons, the dangers multiply' = 'ग़लत वजह से ऊपर जाओ, तो ख़तरे कई गुना हो जाते हैं' (same meaning, said positively; her general 'you' as तुम-form).",
        "- **x07** 'your instincts' = 'आपके मन ने'.",
        "- **o07** 'the climbers who dug others out of the avalanche' = 'वो क्लाइंबर्स, जिन्होंने दबे लोग खोद निकाले' ('of the avalanche' is in दबे).",
        "- **Numbers and years** are said the way people say them: 'दो हज़ार बाईस', 'उन्नीस सौ छिहत्तर', 'रात आठ बजकर अट्ठाईस', 'साढ़े ग्यारह'. Camp names as climbers say them: कैंप थ्री / कैंप फ़ोर / कैंप वन / कैंप टू.",
        "- **Not dubbed**: her four WEF clips (c00, s08, k08, o09) play in her own English voice with no Hindi over them (episode 01 had no archive voices; this follows the brief). Hindi viewers get their meaning from the Hindi subtitles only. s07 and k07 introduce them.",
        "- **t10, k02, x09** 'new ropes' = 'ताज़ा रस्सियाँ' (fresh): with नई, Whisper heard 'नहीं रस्सियाँ' ('no ropes') in every take. **x11** 'Your skis are strapped to your pack' = 'स्की, आपकी पीठ पर बँधी हैं' ('आपकी स्की' was heard as 'आप किसकी').",
        "- **o01** 'one last thing worth remembering' = 'एक आख़िरी बात याद रखिए' (direct address; the longer form needed 8 % stretch). **o06** 'Alongside them were' = 'उनके साथ'. **e01** 'another decision that decided everything' = 'एक और फ़ैसला, जिसने सब तय किया'; the channel name is said in English (डिसिज़न ऑल्टिट्यूड).",
        "- **Shortened so nothing is rushed** (the first render needed 4-8 % stretch on these): s01 'टेलुराइड, कोलोराडो' order; s05 the second year said as 'चौदह में' after 'दो हज़ार तेरह'; s10 'स्की करना चाहते थे… और पहले, मनास्लु'; r03 'stopped at a lower point on it' = 'थोड़ा नीचे ही रुकते रहे'; r09 'पर' dropped, 'चाकू-सी धार'; l03 'around the victims' = 'आसपास'; t13 'the people who know these ropes best' = 'रस्सियों के उस्ताद ही'; k06 'after skiing Lhotse' = 'ल्होत्से के बाद'; h03 'Here' dropped (the map shows the place); a14 'delayed' = 'लेट हुए'; n06 'The researchers suggest one reason: as climbers learn' = 'रिसर्चर्स का अंदाज़ा है: सीखकर'; q10 'काठमाडौं के स्वयम्भूनाथ में'; w09 'with Nirmal Purja and eight others' = 'निर्मल पुर्जा और आठ और के संग'; w12 'And Manaslu?' as a quick question into the rest.",
        "\n## 3. Hard fits (listen for pace)\n"]
tight = sorted(L, key=lambda p: p["slack"])[:12]
out += [f"- **{p['id']}** ({p['mood']}) {p['slack']:.2f} s spare, stretch {' / '.join('%.2f' % r['stretch'] for r in p['phrases'])}, pauses at {p['gap_scale']:.0%} of nominal: {p['text']}" for p in tight]
s5 = [(p["id"], r["text"], r["stretch"]) for p in L for r in p["phrases"] if r["stretch"] > 1.03]
out.append("\nPhrases stretched more than 3 %: " + ("; ".join(f"{i} '{t}' x{s:.2f}" for i, t, s in s5) if s5 else "none"))
fl = [(p["id"], x) for p in L for x in p.get("notes", []) if not x.startswith("key word")]
kwn = [(p["id"], x) for p in L for x in p.get("notes", []) if x.startswith("key word")]
out.append("\nTakes with a QC flag (no clean take among the renders): " + ("; ".join(f"{i}: {x}" for i, x in fl) if fl else "none"))
out.append("\n## 3b. Fix of 10 Nov 2026: 'ख़तरनाक' (creator heard c04 as 'ढलान बहुत ऊँची थी')\n")
out += ["- The voice blurred the word: with the nukta (ख़) Whisper mostly heard कतरनात / खटरनात. The voice is now given plain ख "
        "(खतरनाक, as most people say it), every line with the word got 8-12 new takes, and the take is picked by a key-word check "
        "(`full/kw_check.py`): Hindi Whisper must hear the word itself (closest spelling to खतरनाक, word by word) and an English "
        "pass of the same take must contain 'danger'. c04 now says 'बहुत **ही** ख़तरनाक' for emphasis (the creator's suggestion). "
        "Lines: c04, d07, d24, l01, t03, x07. Whisper is a proxy: please listen to these six again.",
        *[f"- {i}: {x}; heard: '{next((r['hyp'] for r in plan[i]['phrases'] if 'ख़तरनाक' in r['text']), '')}'" for i, x in kwn]]
out.append("\n## 4. Names and terms to check by ear (Whisper cannot judge these)\n")
for p in L:
    hits = [f"{k} ({v})" for k, v in NAMES.items() if k in p["text"]]
    if hits:
        out.append(f"- {p['id']}: {', '.join(hits)}")
out.append("\nNepali ङ (गुरुङ, पासाङ, छिरिङ) stays in the script, but the voice is given ंग: rendered as ङ it came out as an n "
           "(Whisper heard गुरुन / गुरुण / पासान in every take); with ंग Whisper hears गुरुंग / पासांग / छिरिंग. Check the endings by ear. "
           "Two wordings were changed after the line check: 'नई रस्सियाँ' (new ropes) was heard as 'नहीं रस्सियाँ' (no ropes) in every take, so "
           "t10, k02 and x09 say 'ताज़ा रस्सियाँ'; x11 'आपकी स्की' was heard as 'आप किसकी', so it is 'स्की, आपकी पीठ पर बँधी हैं'.")
if asr:
    out.append("\n## 5. Lowest Whisper scores (listen first)\n")
    worst = sorted(asr.items(), key=lambda kv: kv[1]["cer"], reverse=True)[:20]
    out += ["| id | char err | heard (hi) | heard (en, rough back-translation) |", "|---|---|---|---|"]
    out += [f"| {n} | {x['cer']:.2f} | {x['hi']} | {x['en']} |" for n, x in worst]
out.append("\n## 6. Per line\n")
out += ["| id | mood | EN start | offset | Hindi s | spare | stretch | char err |", "|---|---|---|---|---|---|---|---|"]
for p in L:
    a = asr.get(p["id"], {})
    out.append(f"| {p['id']} | {p['mood']} | {p['eng_start']:.2f} | {p['start_offset']:+.2f} | {p['end'] - p['start']:.2f} | {p['slack']:.2f} | "
               f"{' / '.join('%.2f' % r['stretch'] for r in p['phrases'])} | {a.get('cer', float('nan')):.2f} |")
(DUB / "REVIEW.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("wrote REVIEW.md")
