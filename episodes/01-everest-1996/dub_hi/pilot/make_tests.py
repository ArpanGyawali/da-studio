"""Build calib/job_calib.json (lines 1-20 sentences at 3 speeds) and calib/job_pron.json (pronunciation variants)."""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H.parent))
from lines_hi import HI
items = []
for i, (t, _) in enumerate(HI[:20], 1):
    for k, s in enumerate([x.strip() for x in re.split(r"(?<=[।:])\s+", t) if x.strip()]):
        for sp in (0.9, 1.0, 1.1):
            items.append({"id": f"L{i:02d}s{k}_sp{int(sp*100)}", "text": s, "speed": sp})
json.dump({"out_dir": str(H / "calib/calib"), "items": items}, open(H / "calib/job_calib.json", "w"), ensure_ascii=False, indent=0)
P = []
def add(name, **kw): P.append({"id": name, "speed": 1.0, **kw})
add("turn_espeak", text="हमारा टर्नअराउंड टाइम, एक बजे।", ipa=False)
add("turn_hyphen", text="हमारा टर्न-अराउंड टाइम, एक बजे।", ipa=False)
add("turn_space", text="हमारा टर्न अराउंड टाइम, एक बजे।", ipa=False)
add("turn_ipaA", text="हमारा टर्नअराउंड टाइम, एक बजे।")
add("turn_ipaB", ps="həmˌaːɾaː ʈˈəɾnəɾaʊnɖ ʈˈaːɪm, ˈeːk bˈʌɟeː.")
add("clients_orig", text="वो क्लाइंट्स से एक ही बात कहते आए हैं।", ipa=False)
add("clients_fix", text="वो क्लाइन्ट्स से एक ही बात कहते आए हैं।")
add("flap_rdot", text="रॉब हॉल, दुनिया की चोटी पर खड़े हैं।", flap=False)
add("flap_fix", text="रॉब हॉल, दुनिया की चोटी पर खड़े हैं।")
add("adv_orig", text="उनकी कंपनी, एडवेंचर कंसल्टेंट्स, हर क्लाइन्ट से लेती थी पैंसठ हज़ार डॉलर।", ipa=False)
add("adv_fix", text="उनकी कंपनी, एडवेंचर कंसल्टेंट्स, हर क्लाइन्ट से लेती थी पैंसठ हज़ार डॉलर।")
add("hansen_orig", text="डग हैन्सन, सिएटल के छियालीस साल के डाक कर्मचारी।", ipa=False)
add("hansen_fix", text="डग हैन्सन, सिएटल के छियालीस साल के डाक कर्मचारी।")
add("nz_orig", text="पैंतीस साल के न्यूज़ीलैंडर।", ipa=False)
add("nz_fix", text="पैंतीस साल के न्यूज़ीलैंडर।")
add("exp_orig", text="हॉल के उन्नीस सौ पंचानवे के एक्सपीडिशन में।", ipa=False)
add("exp_fix", text="हॉल के उन्नीस सौ पंचानवे के एक्सपीडिशन में।")
add("krak_orig", text="पत्रकार जॉन क्राकाउर, हॉल के एक क्लाइन्ट।", ipa=False)
add("krak_ipa", ps="pətɾəkˈaːɾ ɟˈɔn kɾˈɛːkaːʊəɾ, hˈɔl keː ˈeːk klaːˈɪnʈ.")
add("q_rise", text="और उनकी जगह आप होते, तो क्या करते?")
add("q_flat", text="और उनकी जगह आप होते, तो क्या करते।")
json.dump({"out_dir": str(H / "calib/pron"), "items": P}, open(H / "calib/job_pron.json", "w"), ensure_ascii=False, indent=0)
print(len(items), len(P))
