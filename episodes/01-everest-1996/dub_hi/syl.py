"""Rough spoken-syllable counter for Devanagari Hindi (schwa deletion aware).

Method: split each word into aksharas (consonant cluster + vowel); drop the
inherent 'a' word-finally and medially by Ohala's rule (VC_CV); count what is
left. Anusvara, chandrabindu, nukta and visarga add nothing. Latin letters and
digits are flagged (the dub text must be all Devanagari). English loanwords:
a short इ/उ written after an aa-matra (टाइम, गाइड, राउंड) is one diphthong
syllable, and a conjunct before an independent vowel (टर्नअराउंड) is a coda.
Ohala's rule over-deletes a few native words (इंतज़ार reads as 2, not 3), so
treat est_s as +/-10%.
"""
import re
CONS = set(range(0x915, 0x93A)) | set(range(0x958, 0x960))
MATRA = set(range(0x93E, 0x94D)) | {0x962, 0x963}
INDEP = set(range(0x904, 0x915)) | {0x960, 0x961}
VIRAMA = 0x94D

def word_syllables(w):
    units = []  # [cluster_len, vowel('a'|'V')]
    join = False
    for ch in w:
        c = ord(ch)
        if c in CONS:
            if join and units:
                units[-1][0] += 1
            else:
                units.append([1, 'a'])
            join = False
        elif c == VIRAMA:
            join = True
        elif c in MATRA:
            if units:
                units[-1][1] = 'aa' if ch == 'ा' else 'V'
            join = False
        elif c in INDEP:
            if ch in 'इउ' and units and units[-1][1] == 'aa':
                pass  # diphthong: aai / aau in loanwords (टाइम, राउंड)
            else:
                units.append([0, 'I'])
            join = False
    if not units:
        return 0
    dead = [False] * len(units)
    for i in range(len(units) - 1):
        if units[i][1] == 'a' and units[i][0] > 1 and units[i + 1][1] == 'I':
            dead[i] = True  # conjunct coda before an independent vowel
    if len(units) > 1 and units[-1][1] == 'a':
        dead[-1] = True
    for i in range(len(units) - 2, 0, -1):
        if (units[i][1] == 'a' and units[i][0] == 1 and not dead[i - 1]
                and not dead[i + 1]):
            dead[i] = True
    return sum(1 for d in dead if not d)

def syllables(text):
    return sum(word_syllables(w) for w in re.split(r'[\s\-–—,;:.!?"\'“”‘’()।…]+', text) if w)

# Measured rate of the chosen dub voice (Kokoro hm_psi), from 35 sentence renders of lines 1-20 at three
# speeds, silence trimmed (pilot/calib, 2 Nov 2026): spoken syllables per second (this counter's syllables).
PSI_RATE = {0.90: 3.81, 1.00: 4.09, 1.10: 4.37}

def psi_rate(speed=1.05):
    ks = sorted(PSI_RATE)
    speed = min(max(speed, ks[0]), ks[-1])
    for a, b in zip(ks, ks[1:]):
        if a <= speed <= b:
            return PSI_RATE[a] + (PSI_RATE[b] - PSI_RATE[a]) * (speed - a) / (b - a)

def pause_allowance(text):
    """Directed pauses inside a line (pilot style sheet): 0.45 s per inner sentence end, 0.22 s per comma,
    colon or semicolon; phrase-level rendering also costs ~0.06 s per phrase."""
    body = text.strip().rstrip('।?!.\'"')
    ends = len(re.findall(r'[।?!]', body))
    commas = len(re.findall(r'[,:;]', body))
    return 0.45 * ends + 0.22 * commas + 0.06 * (ends + commas + 1)

def est_seconds(text, speed=1.05):
    return syllables(text) / psi_rate(speed) + pause_allowance(text)

# Voice B (the dub voice since 2 Nov 2026: Chatterbox Multilingual 'hi' + hm_psi reference). Its natural
# length per rendered phrase, fitted on the pilot takes: 0.35 s + syllables / 5.5 (sd 0.3 s). A line is
# rendered as phrases split at sentence ends, colons/semicolons and quote boundaries (full/common.py).
B_RATE, B_PHRASE_S = 5.5, 0.35

def est_seconds_b(text):
    body = text.strip().rstrip('।?!.\'"')
    nphr = 1 + len(re.findall(r'[।?!:;]', body))
    return syllables(text) / B_RATE + B_PHRASE_S * nphr + 0.45 * (nphr - 1)

def has_latin_or_digits(text):
    return bool(re.search(r'[A-Za-z0-9]', text))

if __name__ == '__main__':
    for t in ['दोपहर', 'करना', 'समझ', 'बजकर', 'मिनट', 'छियानवे', 'टर्नअराउंड', 'ज़्यादा', 'फ़िक्र', 'इंतज़ार']:
        print(t, word_syllables(t))
