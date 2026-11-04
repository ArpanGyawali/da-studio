"""Write ../REVIEW.md: what a Hindi speaker should check, plus measured stats of the rendered dub."""
import json, re, statistics as st
from collections import Counter
from pathlib import Path
H = Path(__file__).resolve().parent
DUB = H.parent
plan = json.load(open(H / "plan_full.json"))
asr = json.load(open(H / "asr_lines_full.json")) if (H / "asr_lines_full.json").exists() else {}
mixm = json.load(open(DUB / "mix_hi_measure.json")) if (DUB / "mix_hi_measure.json").exists() else {}
changes = (DUB / "wording_changes_full.md").read_text(encoding="utf-8") if (DUB / "wording_changes_full.md").exists() else ""
changed = sorted({int(m) for m in re.findall(r"^\| (\d+) \|", changes, re.M)})
NAMES = ["रॉब हॉल", "हैन्सन", "क्राकाउर", "फ़िशर", "लोपसांग", "जांगबू", "आंग दोरजे", "हचिसन", "टास्के", "कासिश्के", "पिटमैन", "हैरिस", "कॉटर",
         "बीडलमैन", "बुक्रीव", "वेदर्स", "नाम्बा", "मकालू", "गाउ", "ल्हाक्पा", "छिरी", "जैन आर्नल्ड", "त्सेवांग", "स्मानला", "मोरुप", "पालजोर",
         "मदन", "के सी", "कामी", "नवांग", "नोर्बू", "तेनज़िंग", "अरिता", "छुल्दुम", "तोपचे", "ताशी", "छिरिंग", "स्या क्या", "तेंदी", "पेम्बा",
         "कांगशुंग", "पुमोरी", "ल्होत्से", "खुंबू", "हिलेरी स्टेप", "सिएटल", "आईटीबीपी", "एमआईटी", "एडवेंचर कंसल्टेंट्स", "माउंटेन मैडनेस", "लुक्ला",
         "Decision Altitude", "टर्नअराउंड", "क्लाइंट"]
L = [p for p in plan.values() if "phrases" in p]
ph = [r for p in L for r in p["phrases"]]
bins = Counter()
for r in ph:
    s = r["stretch"]
    bins["1.00 (natural)" if s <= 1.004 else "1.00-1.03" if s <= 1.03 else "1.03-1.05" if s <= 1.05 else "1.05-1.08" if s <= 1.08 else "> 1.08"] += 1
offs = [p["start_offset"] for p in L]
out = ["# Hindi dub, episode 01: review sheet\n",
       "Voice B (Chatterbox Multilingual `hi`, voice reference = a synthetic Kokoro hm_psi clip; no real person cloned). "
       "Everything below is measured (lengths, stretch, Whisper); nothing here has been judged by ear. "
       "A Hindi speaker should listen to `ep01_mix_hi.wav` with `dub_script_hi.md` open.\n",
       "## Measured\n",
       f"- Lines: {len(L)}; inside their window: {sum(p['status'] == 'ok' for p in L)}; OVER: {[p['n'] for p in L if p['status'] != 'ok']}.",
       f"- Phrases: {len(ph)}. Stretch (ffmpeg atempo, pitch kept; 1.00 = the take's natural pace): "
       + ", ".join(f"{k}: {bins[k]}" for k in ["1.00 (natural)", "1.00-1.03", "1.03-1.05", "1.05-1.08", "> 1.08"]) + ". Nothing is slowed down.",
       f"- Start vs the English line: {sum(o == 0 for o in offs)} lines start exactly on the English start; "
       f"{sum(o < 0 for o in offs)} start early (max {min(offs):+.2f} s), never late. (The take's own onset adds ~0.02 s.)",
       f"- Pauses squeezed toward their minimum in {sum(p['gap_scale'] < 1 for p in L)} lines; room left after the line: median {st.median(p['slack'] for p in L):.2f} s.",
       ]
if asr:
    v = list(asr.values())
    out.append(f"- Whisper small (hi) on each assembled line vs its text: mean word accuracy {st.mean(x['word_acc'] for x in v):.2f} "
               f"(median {st.median(x['word_acc'] for x in v):.2f}), mean char error {st.mean(x['cer'] for x in v):.2f} (median {st.median(x['cer'] for x in v):.2f}). "
               "This recogniser is weak on Hindi; low scores flag lines to listen to, they are not proof of an error.")
if mixm:
    out.append(f"- Mix: {mixm.get('mix_lufs')} LUFS integrated, true peak {mixm.get('true_peak_dbtp')} dBTP (ffmpeg: {mixm.get('ffmpeg_ebur128_I')} LUFS, "
               f"{mixm.get('ffmpeg_true_peak')} dBFS peak); {mixm.get('samples')} samples = {mixm.get('seconds'):.3f} s, same as the English {mixm.get('mix_version', 'v9')} mix: {mixm.get('equal_length')}; mix pinned to the v9 Hindi mix's global levels (only line 148 differs): {mixm.get('pinned', False)}.")
out += ["\n## 1. Please decide\n",
        "- **Line 1**: the pilot wording drops 'दोपहर के' ('afternoon') to fit the cold open: \"" + plan["1"]["text"] + "\". The creator has not confirmed this yet.",
        "- **Line 148 changed on 5 Nov 2026 (v7, next episode = Manaslu, 2022; please listen first):** now 'Decision Altitude पर अगली बार: मनास्लू, चोटी से स्की करके नीचे। सब्सक्राइब कीजिए, ताकि अगले फ़ैसले पर आप साथ हों।' The creator's draft first sentence 'मनास्लू, 2022, चोटी से स्की करते हुए नीचे।' needed about 18 % time-stretch (every take 3.7-4.8 s for a ~2.3 s gap), and 'मनास्लू, दो हज़ार बाईस, चोटी से स्की।' still needed 8.7-10 %, over the 8 % limit. So the dub drops the spoken year (it stays on screen: 'Next episode: Manaslu 2022' and the end screen) and says 'करके' for 'करते हुए'. Fallback that keeps the year but loses the hook: 'मनास्लू, दो हज़ार बाईस।' (fits with no stretch). Phrases 1 and 3 are the v6 audio; only phrase 2 is new (seed 9007, stretched x1.045). Please check that 'मनास्लू' and 'चोटी से स्की करके नीचे' sound natural.",
        "- **New lines** (English v5/v6 additions): lines 66-67 (mid-episode subscribe beat, then 'अब, वापस पहाड़ पर') and line 148 (outro; 'Decision Altitude' said in English as डिसिज़न ऑल्टिट्यूड). Check they sound warm, not salesy, and that the two subscribe asks do not feel repetitive.",
        "\n### Judgement calls in the wording\n",
        "- 1: 'afternoon' not said in the cold open (it is said in line 15).",
        "- 11, 18: years said the way people say them aloud: 'सन छियानवे', 'सन पंचानवे', 'नब्बे से पंचानवे तक' (= 1990 to 1995).",
        "- 66: 'every episode' kept, not 'every week'; 'सब्सक्राइब कीजिए, अगली बार साथ रहिए' — warm, short. 148 uses a different wording ('ताकि अगले फ़ैसले पर आप साथ हों') so the two asks do not repeat word for word.",
        "- 119-121 (Hall's last call): 'उन्होंने कहा' -> 'वो बोले', 'मैं' dropped in 'तुमसे प्यार करता हूँ'; 'मेरी जान' kept in both lines. These are the most sensitive lines in the episode: please listen for tone.",
        "- 148: 'Decision Altitude' is kept in English (channel name) and sent to the voice as 'डिसिज़न ऑल्टिट्यूड'.",
        "- 169: 'वो लोग' -> 'वो' twice; line 170 keeps 'और वो लोग'.",
        "- Quotes are translated for meaning (see the notes column of `dub_lines_hi.csv`), e.g. 16 'bloody idiot' -> 'बेवक़ूफ़'.",
        "\n## 2. Wording changes to check (before/after in `wording_changes_full.md`)\n",
        "Lines: " + (", ".join(map(str, changed)) if changed else "none"),
        "\n## 3. Lines stretched more than 5 % (listen for speed)\n"]
s5 = [(p["n"], r["text"], r["stretch"]) for p in L for r in p["phrases"] if r["stretch"] > 1.05]
out += [f"- {n}: \"{t}\" x{s:.2f}" for n, t, s in s5] or ["- none"]
out.append("\n## 4. Takes with a QC flag (no clean take among the renders)\n")
fl = [(p["n"], x) for p in L for x in p.get("notes", [])]
out += [f"- {n}: {x}" for n, x in fl] or ["- none"]
out.append("\n## 5. Lowest Whisper scores (listen first)\n")
if asr:
    worst = sorted(asr.items(), key=lambda kv: kv[1]["cer"], reverse=True)[:25]
    out += ["| # | char err | heard (hi) | heard (en back-translation) |", "|---|---|---|---|"]
    out += [f"| {n} | {x['cer']:.2f} | {x['hi']} | {x['en']} |" for n, x in worst]
out.append("\n## 6. Names and loanwords (Whisper cannot judge these; listen to each)\n")
for p in L:
    hits = [nm for nm in NAMES if nm in p["text"]]
    if hits:
        out.append(f"- {p['n']}: {', '.join(hits)}")
out.append("\n## 7. Per line\n")
out += ["| # | start (EN) | offset | Hindi s | room left | stretch | char err | text |", "|---|---|---|---|---|---|---|---|"]
for p in L:
    a = asr.get(str(p["n"]), {})
    out.append(f"| {p['n']} | {p['eng_start']:.2f} | {p['start_offset']:+.2f} | {p['end'] - p['start']:.2f} | {p['slack']:.2f} | "
               f"{' / '.join('%.2f' % r['stretch'] for r in p['phrases'])} | {a.get('cer', float('nan')):.2f} | {p['text']} |")
(DUB / "REVIEW.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("wrote REVIEW.md")
