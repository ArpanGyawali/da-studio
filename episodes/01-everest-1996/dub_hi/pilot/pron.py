"""Pronunciation layer for the Hindi dub (engine-neutral spelling fixes + Kokoro phoneme overrides).

TEXT_FIX  spelling substitutions applied to the text for BOTH engines (Chatterbox reads graphemes).
IPA_FIX   Kokoro only: the espeak-ng output for that word is replaced by this phoneme string.
G2P fixes (Kokoro): the danda '।' becomes '.', so a sentence end is a sentence end (espeak dropped it);
          espeak's 'r.' (its spelling of the flap ड़/ढ़) becomes 'ɽ', because '.' is a stop token in Kokoro.
"""
import re
TEXT_FIX = {
    "क्लाइंट्स": "क्लाइन्ट्स",   # espeak: klaːĩʈs (n lost, nasal vowel) -> klaːɪnʈs
    "क्लाइंट": "क्लाइन्ट",
}
IPA_FIX = {
    "टर्नअराउंड": "ʈˈʌɾnəɾˌaːʊnɖ",       # espeak: ʈərnəəɾaːʊɳɖ (extra schwa, stress on ʊ)
    "कंसल्टेंट्स": "kənsˈʌlʈənʈs",       # espeak: kənsəlʈẽːʈs (n lost)
    "एडवेंचर": "ɛːɖʋˈeːnʧəɾ",           # espeak: eːɖʋẽːcəɾ (n lost)
    "न्यूज़ीलैंडर": "njuːzˈiːlɛːnɖəɾ",    # espeak: njuːzilɛ̃ɖəɾ
    "सिएटल": "sɪˈɛːʈəl",                # Seattle: si-AT-l
    "एक्सपीडिशन": "ˌeːkspɪɖˈɪʃən",       # espeak inserts a schwa: eːksəpiːɖɪʃən
    "बजकर": "bˈʌɟkəɾ",                  # espeak keeps a schwa (bʌɟəkəɾ); with it Whisper heard 'दो' as 'तो'
}
def text_fix(t):
    for a, b in TEXT_FIX.items():
        t = t.replace(a, b)
    return t
_g2p = None
def g2p(t, flap=True, ipa=True):
    """Kokoro phonemes for a Hindi phrase, with the fixes above. Returns (phonemes, notes)."""
    global _g2p
    from misaki import espeak
    if _g2p is None:
        _g2p = espeak.EspeakG2P(language="hi")
    t = text_fix(t).replace("।", ".").replace("॥", ".")
    t = re.sub(r"[‘’'\"“”]", "", t)
    ps, _ = _g2p(t)
    notes = []
    if ipa:
        for w, new in IPA_FIX.items():
            if w in t:
                old = _g2p(w)[0].strip()
                if old in ps:
                    ps = ps.replace(old, new); notes.append(f"{w}: {old} -> {new}")
                else:
                    notes.append(f"{w}: override NOT applied (context form differs)")
    if flap:
        ps = ps.replace("r.", "ɽ")
    return ps.strip(), notes
