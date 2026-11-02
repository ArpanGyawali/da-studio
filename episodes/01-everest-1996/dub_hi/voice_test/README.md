# Hindi narrator voice tests (episode 01, Everest 1996)

**This is an AI voice test, not dub audio.** The aim is to choose a Hindi narrator voice.
Every voice here is synthetic. Candidates use either the Chatterbox Multilingual built-in voice, a stock Kokoro Hindi voice, or a Chatterbox
voice transfer from the **same synthetic Kokoro am_onyx clip** that the English narration uses
(`../../voice_test/refs/ref_am_onyx.wav`). No real person and no creator voice is cloned (CLAUDE.md, 25 Oct 2026).
Publishing either a Chatterbox or a Kokoro voice still means ticking YouTube's "altered or synthetic content" box.

All notes below come from measurements and Whisper transcripts. **Nobody has listened to these clips yet.** Accent, naturalness and
artefacts need a Hindi-speaking ear.

## Listen first (one file per candidate: line a → b → c, take 1, 1 s gaps)

| Candidate | Test lines | Dub-script versions (`../dub_lines_hi.csv` lines 1+2, 3, 9+10) |
| --- | --- | --- |
| Chatterbox ← onyx, English calm settings | `compare/cb_onyx_compare.mp3` | `compare/cb_onyx_compare_dubscript.mp3` |
| Chatterbox ← onyx, cfg 0 (accent-transfer fix) | `compare/cb_onyx_cfg0_compare.mp3` | `compare/cb_onyx_cfg0_compare_dubscript.mp3` |
| Chatterbox ← onyx, exaggeration 0.5 / cfg 0.5 | `compare/cb_onyx_x05c05_compare.mp3` | `compare/cb_onyx_x05c05_compare_dubscript.mp3` |
| Chatterbox default voice | `compare/cb_default_compare.mp3` | `compare/cb_default_compare_dubscript.mp3` |
| Kokoro hm_omega | `compare/kokoro_hm_omega_compare.mp3` | `compare/kokoro_hm_omega_compare_dubscript.mp3` |
| Kokoro hm_psi | `compare/kokoro_hm_psi_compare.mp3` | `compare/kokoro_hm_psi_compare_dubscript.mp3` |

There are also single clips, named `{candidate}_{line}_take{1,2}.mp3` with a `.wav` beside each:
- **Lines:** `a`, `b` and `c` are the brief's test lines. `da`, `db` and `dc` are the dub script's versions of the same lines.
- **Format:** each clip is 44.1 kHz mono, normalised with two-pass loudnorm to the English narration's listening level (−16 LUFS, −1.5 dBTP; results read −16.3 to −18.9).
- **Untouched takes:** these are in `raw/`.

## Settings

| Candidate | Engine | Voice | exaggeration / cfg_weight / temperature | Post |
| --- | --- | --- | --- | --- |
| `cb_onyx` | Chatterbox Multilingual 0.1.7, `language_id="hi"` | ref_am_onyx.wav | 0.66 / 0.25 / 0.75 (English onyx s3 "calm") | atempo 0.92 (as English s3) |
| `cb_onyx_cfg0` | same | same | 0.50 / 0.00 / 0.75 | atempo 0.92 |
| `cb_onyx_x05c05` | same | same | 0.50 / 0.50 / 0.75 (model defaults) | atempo 0.92 |
| `cb_default` | same | built-in `conds.pt` | 0.66 / 0.25 / 0.75 | atempo 0.92 |
| `kokoro_hm_omega` / `_hm_psi` | Kokoro-82M 0.9.4, lang `h` | hm_omega / hm_psi | (Kokoro speed setting) take1 = 0.90, take2 = 1.00 | none |

- **Chatterbox seeds:** take1 uses seed 7 and take2 uses 1007.
- **Kokoro takes:** Kokoro is deterministic, so its two takes differ only in speed.
- **Hindi G2P for Kokoro:** this uses espeak-ng `hi`, which is bundled in the kokoro env (`espeakng_loader` 0.2.4, with `hi_dict` present), so no system espeak was needed.

**Why the extra onyx variants.** Brief item 4 asked for extra onyx variants. Resemble's guidance for a reference voice in a different language is cfg 0, which cuts accent transfer. I could not judge the accent by ear, so I rendered both variants anyway.

## Results (ASR: faster-whisper small multilingual, `language="hi"`, beam 5, no prompt, CPU int8)

Scoring:
- **Word accuracy** is 1 − WER against the input text. Before scoring I normalised the text: nukta and chandrabindu removed, digits mapped to words, punctuation dropped.
- **Char err** is the character error rate on the same normalised text.
- **Means:** each figure is the mean over 12 clips (6 lines × 2 takes).

| Candidate | Word acc | Char err | Pace (wpm) | f0 median | Gen speed (audio s per s) |
| --- | --- | --- | --- | --- | --- |
| kokoro_hm_psi | **0.81** | **0.133** | 154 | 130 Hz | 1.4 (CPU) |
| kokoro_hm_omega | 0.79 | 0.139 | 155 | 127 Hz | 1.3 (CPU) |
| cb_onyx_x05c05 | 0.75 | 0.148 | 168 | 94 Hz | 1.8 (A100) |
| cb_onyx_cfg0 | 0.74 | 0.162 | 144 | 91 Hz | 1.9 (A100) |
| cb_onyx | 0.72 | 0.177 | 158 | 94 Hz | 1.8 (A100) |
| cb_default | 0.60 | 0.347 | 200 | 164 Hz | 1.9 (A100) |

**Whisper small is a weak Hindi recogniser,** so the absolute numbers understate every voice:
- **Errors common to all voices:** every candidate gets ड़ → र/ड, थ → त, "मई" → "मैं", टाइम → "ताईम" and "रॉब हॉल" → "रोब हाल". These are mostly Whisper spelling, so read the *differences* between voices, not the levels.

**Loanwords and names** (counts are clips recognised out of 4):

| | रॉब हॉल | उन्नीस सौ… | क्लाइंट(्स) | टर्नअराउंड | आठ |
| --- | --- | --- | --- | --- | --- |
| Kokoro psi / omega | 4 / 4 | 2 / 2 | **4 / 3** | 0 / 0 | **4 / 4** |
| CB onyx / cfg0 / x05c05 | 3 / 3 / 4 | 1 / 0 / 1 | **0 / 0 / 0** | 1 / 0 / 0 | **1 / 1 / 1** |
| CB default | 4 | 1 | 0 | 0 | 1 |

What the transcripts show:
- **क्लाइंट्स:** in every Chatterbox take Whisper hears "क्लाइन्स / क्लाइंच / प्लाइंच", with the final ट्स missing or changed. Kokoro is heard as "Clients" or "क्लाइंट".
- **टर्नअराउंड:** every voice comes out as "तरनराूं(ड)" or similar, so no voice gets this word through Whisper.
- **आठ:** in Chatterbox Whisper writes "आर्ट / आट", where the "आर्ट" spelling could mean an r-like English coloring. Kokoro gets "आत / आथ".
- **Listen for:** these patterns are worth checking by ear, but none of them proves an accent.

**Artefact flags (listen):**
- **`cb_default_dc_take1`:** Whisper produced mixed-script nonsense ("10th house's pitcher…") for the second half of this clip, which suggests garbled speech. It is the take 1 used in `cb_default_compare_dubscript.mp3`.
- **`cb_onyx_dc_take2`:** Whisper heard "मेरे प्यस ले" for "फ़ैसले".
- **Chatterbox log warnings:** the Chatterbox log shows "forcing EOS" or token-repetition warnings on most takes, but the transcripts show the lines arrive complete (`logs/gen_*.out`).

**Pitch.** Chatterbox ← onyx keeps the English narrator's pitch, an f0 of about 91–94 Hz against 99–101 Hz for the English onyx. Kokoro voices are around 127–130 Hz, and the Chatterbox default is about 164 Hz. Whether onyx still *sounds* like the same narrator in Hindi is a listening question.

## Timing against the dub script (important for the dub agent)

Each duration below is the clip length, which includes 0.3 s of padding.

| Line | Slot | Kokoro psi (t1/t2) | CB onyx | CB onyx cfg0 |
| --- | --- | --- | --- | --- |
| da (lines 1+2) | 3.30 + 2.58 = 5.88 s | 7.4 / 6.9 | 7.4 / 7.3 | 8.3 / 10.0 |
| db (line 3) | 7.79 s | 10.5 / 9.8 | 9.9 / 10.6 | 10.1 / 10.0 |
| dc (lines 9+10) | 4.55 + 7.79 = 12.34 s | 16.7 / 15.6 | 16.5 / 16.0 | 15.7 / 17.1 |

- **Overrun:** at narrator pace, every usable candidate runs **about 20–35 % over** the CSV's slots.
- **The one exception:** only `cb_default` fits, at 200 wpm, and it has the worst ASR score.
- **Cause:** the CSV's `est_s` (syllable estimate) is too optimistic for these voices. The fix is either shorter Hindi lines, or speed 1.0–1.1 plus no tempo slowdown, which needs checking by ear.

## Downloads and disk

All downloads went to **`/data/gpfs/projects/punim0406/hf_cache_da`**, 3.4 GB in total. Nothing was written to wap-std or downloaded into punim0401.
- **Chatterbox multilingual:** `ResembleAI/chatterbox` multilingual files, 3.21 GB: t3_mtl23ls_v2 at 2.14 GB, s3gen.pt at 1.06 GB, plus ve.pt, conds.pt, the tokenizer json and Cangjie5_TC.json.
- **Kokoro Hindi voices:** `hexgrad/Kokoro-82M` voices/hm_omega.pt and hm_psi.pt, about 0.5 MB each. The Kokoro model itself was loaded read-only from wap-std's cache.
- **ASR model:** `Systran/faster-whisper-small` (multilingual), 0.49 GB.

The outputs in this folder take about 129 MB:
- final WAVs: 66 MB
- MP3s: 19 MB
- comparison files: 10 MB
- `raw/` takes: 35 MB

## Rerun

```bash
cd episodes/01-everest-1996/dub_hi/voice_test
sbatch run.sh                         # a/b/c, all candidates (gpu-a100-short, ~4.5 min); ONLY=da,db,dc sbatch --export=ALL run.sh for dub lines
/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python post.py      # trim, tempo, -16 LUFS wav+mp3, compare/
HF_HUB_OFFLINE=1 /data/gpfs/projects/punim0401/Arpan/wap-std/wap-studio/.venv/bin/python asr.py   # raw/asr.json (skips done clips)
/data/gpfs/projects/punim0401/Arpan/wap-std/envs/chatterbox/bin/python summarize.py # tables above, raw/summary.json
```

**Kokoro speed.** The kokoro env's torch is CPU-only (`2.14.1+cpu`), so Kokoro ran on CPU even inside the GPU job, at about 1.3–1.4× real time. That is still fast enough for a full dub.

Jobs, both on an A100 80GB:
- 34062684: a/b/c, 4:30
- 34063829: da/db/dc, 4:38

**Data files.**
- Brief's test lines: `lines_hi.json`.
- Dub-script versions: `lines_dub.json`, taken from `../dub_lines_hi.csv` on 30 Oct.
- Per-take timing: `raw/timing_*.json`.
- Transcripts: `raw/asr.json`.
