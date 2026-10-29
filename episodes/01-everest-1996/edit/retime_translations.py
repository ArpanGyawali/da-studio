"""Re-time the Nepali / Hindi subtitles after the English captions change (e.g. narration v3 cuts).

    python3 retime_translations.py OLD_EN.srt NEW_EN.srt IN.srt OUT.srt [--lang ne|hi]
    # e.g. after build_edl.py has written the v3 captions_en.srt (keep the v2 one as captions_en_v2.srt):
    python3 retime_translations.py captions_en_v2.srt captions_en.srt captions_ne.srt captions_ne_v3.srt --lang ne
    python3 retime_translations.py captions_en_v2.srt captions_en.srt captions_hi.srt captions_hi_v3.srt --lang hi

captions_ne.srt / captions_hi.srt were written cue-for-cue against the OLD English file (same index,
same timings; commit d6e6b9d). This script never translates anything:
  * each translated cue is paired with the old English cue of the same index (timings must match);
  * old and new English are aligned word by word (difflib), so every new English cue knows which old
    cues its words came from;
  * a new cue made of exactly one unchanged old cue gets that cue's translation, with the new timing;
  * an old cue whose English words were all removed is dropped;
  * an old cue that lost only some words keeps its translation minus the clause listed in TRIMS
    (deletions only, checked by a person; an unknown partial cue stops the script);
  * a new cue built from several old cues (the English splitter merged them) joins their (trimmed)
    translations, one old cue per line.
Every cue that is not a plain 1:1 copy is printed (before -> after) for a native-speaker check.
Python 3 standard library only.
"""
import difflib
import re
import sys
from pathlib import Path

# Narration v3 (30 Oct 2026): the clause removed from a partially kept cue, per language, keyed by the
# OLD English cue text. Deleting the string must leave the rest of the translation as it was.
TRIMS = {
    "At around four-fifteen, the accounts say four-fifteen or four-thirty-one,": {
        "ne": " — विवरणअनुसार ४:१५ वा ४:३१ —",
        "hi": " बयानों में 4:15 भी है और 4:31 भी,",
    },
}


def parse(path):
    cues = []
    for block in re.split(r"\n\s*\n", Path(path).read_text(encoding="utf-8").strip()):
        ln = block.strip().splitlines()
        if len(ln) < 2:
            continue
        a, b = [x.strip() for x in ln[1].split("-->")]
        cues.append(dict(idx=int(ln[0]), a=a, b=b, lines=ln[2:], text=" ".join(x.strip() for x in ln[2:])))
    return cues


def words(text):
    return re.findall(r"[a-z0-9']+", text.lower().replace("’", "'").replace("-", " "))


def main(argv):
    lang = argv[argv.index("--lang") + 1] if "--lang" in argv else None
    args = [a for i, a in enumerate(argv) if not a.startswith("--") and not (i and argv[i - 1] == "--lang")]
    lang = lang or ("hi" if "_hi" in args[2] else "ne")
    old_en, new_en, tr_in, tr_out = parse(args[0]), parse(args[1]), parse(args[2]), args[3]
    assert len(old_en) == len(tr_in), f"{len(old_en)} old English cues vs {len(tr_in)} translated cues"
    for e, t in zip(old_en, tr_in):
        assert (e["idx"], e["a"], e["b"]) == (t["idx"], t["a"], t["b"]), f"cue {e['idx']}: timing differs from old English"

    ow, oc = [], []          # old words + the old cue each belongs to
    for k, c in enumerate(old_en):
        w = words(c["text"])
        ow += w
        oc += [k] * len(w)
    nw, nc = [], []
    for k, c in enumerate(new_en):
        w = words(c["text"])
        nw += w
        nc += [k] * len(w)
    kept = [0] * len(old_en)
    contrib = [[] for _ in new_en]           # new cue -> old cues, in order
    for blk in difflib.SequenceMatcher(None, ow, nw, autojunk=False).get_matching_blocks():
        for i in range(blk.size):
            o, n = oc[blk.a + i], nc[blk.b + i]
            kept[o] += 1
            if o not in contrib[n]:
                contrib[n].append(o)
    total = [sum(1 for x in oc if x == k) for k in range(len(old_en))]

    used, out, report, dropped = set(), [], [], []
    for k, c in enumerate(old_en):
        if kept[k] == 0:
            dropped.append(c)
    for n, c in enumerate(new_en):
        parts, notes = [], []
        for o in contrib[n]:
            if o in used:
                notes.append(f"old cue {old_en[o]['idx']} also feeds an earlier new cue (split): its translation stays there")
                continue
            used.add(o)
            t = tr_in[o]
            if kept[o] < total[o]:     # partially kept: delete the listed clause from the translation
                trim = TRIMS.get(old_en[o]["text"], {}).get(lang)
                if trim is None:
                    sys.exit(f"old cue {old_en[o]['idx']} lost words ({old_en[o]['text']!r} -> new cue "
                             f"{c['idx']} {c['text']!r}) but TRIMS has no '{lang}' entry for it")
                joined = "\n".join(t["lines"])
                flat = re.sub(r"\s*\n\s*", " ", joined)
                assert trim in flat, f"TRIMS clause {trim!r} not found in old cue {t['idx']}: {flat!r}"
                parts.append([flat.replace(trim, "").strip()])
                notes.append(f"old cue {t['idx']} trimmed: deleted {trim.strip()!r}")
            else:
                parts.append(t["lines"])
        if not parts:
            lines = [f"[TRANSLATE] {c['text']}"]
            notes.append("no old cue: needs a new translation")
        elif len(parts) == 1:
            lines = parts[0]
        else:                          # merged cues: one old cue per line
            lines = [" ".join(p) for p in parts]
            notes.append("merged from old cues " + ", ".join(str(old_en[o]["idx"]) for o in contrib[n]))
        plain = len(contrib[n]) == 1 and kept[contrib[n][0]] == total[contrib[n][0]] and \
            words(old_en[contrib[n][0]]["text"]) == words(c["text"])
        if not plain:
            report.append((c, [tr_in[o] for o in contrib[n]], lines, notes))
        out.append(f"{c['idx']}\n{c['a']} --> {c['b']}\n" + "\n".join(lines) + "\n")
    Path(tr_out).write_text("\n".join(out), encoding="utf-8")

    print(f"{tr_out}: {len(new_en)} cues ({lang}); old {len(old_en)}; dropped {len(dropped)}; changed {len(report)}")
    for c in dropped:
        t = tr_in[old_en.index(c)]
        print(f"  DROPPED old {c['idx']}: {c['text']}\n      {lang}: {' / '.join(t['lines'])}")
    for c, olds, lines, notes in report:
        print(f"  CHECK new {c['idx']} ({c['a']}): {c['text']}\n      before: " +
              " | ".join(f"[{t['idx']}] {' / '.join(t['lines'])}" for t in olds) +
              f"\n      after:  {' / '.join(lines)}\n      " + "; ".join(notes))


if __name__ == "__main__":
    main(sys.argv[1:])
