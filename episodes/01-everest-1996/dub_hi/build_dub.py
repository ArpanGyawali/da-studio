"""Build dub_lines_hi.csv from the English timing master and lines_hi.py.

Allowed time per line (max_s) = from the English line's start to the next English line's start, minus
0.25 s; a scripted pause is never used; >= 0.8 s is kept after a hook/visual pause; nothing after a
MID-ROLL (the Hindi pilot rule, 2 Nov 2026; pilot/windows.py). est_s = syllables / measured hm_psi
rate ... superseded: est_s is now voice B's natural length (syl.est_seconds_b); the rendered columns
(hi_start_s ... rendered) come from full/plan_full.json and are the real values.

Run from anywhere:  python3 build_dub.py [--check]
"""
import csv, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from syl import syllables, has_latin_or_digits, est_seconds_b
from lines_hi import HI

END_OF_NARRATION = 1045.81  # end screen starts (edl s134, v6)

rows = list(csv.DictReader(open(os.path.join(EP, 'voice_test/full_v7/timings_v7.csv'), encoding='utf-8')))

# source IDs from script.md: match each English line to script quote lines
script_lines = [l[2:] for l in open(os.path.join(EP, 'script.md'), encoding='utf-8') if l.startswith('> ')]
def words(s):
    return set(re.findall(r"[a-z0-9']+", s.lower().replace('-', ' ')))
def sources_for(eng):
    ew = words(eng)
    ids = []
    scored = sorted(script_lines, key=lambda s: -len(ew & words(s)) / (len(ew) or 1))
    for s in scored[:3]:
        if len(ew & words(s)) / (len(ew) or 1) < 0.5:
            break
        for m in re.findall(r'\(([SR]\d+(?:,\s*[SR]\d+)*)\)', s):
            for i in re.split(r',\s*', m):
                if i not in ids:
                    ids.append(i)
        if ids:
            break
    return ids

# on-screen shots from the EDL table
edl = []
for l in open(os.path.join(EP, 'edit/edl_table.md'), encoding='utf-8'):
    m = re.match(r'\| (s\d+) \| [^|]*\(([\d.]+)\) \| ([\d.]+) \|[^|]*\|[^|]*\| ([^|]*) \| (.*) \|$', l.strip())
    if m:
        edl.append((m.group(1), float(m.group(2)), float(m.group(3)), m.group(4).strip(), m.group(5).strip()))
def shots(st, en):
    return [e for e in edl if e[1] < en and e[2] > st]

out = []
li = 0
for i, r in enumerate(rows):
    if r['kind'] != 'line':
        continue
    st, en = float(r['start_s']), float(r['end_s'])
    nxt, guard, rule = None, 0.25, ''
    for r2 in rows[i + 1:]:
        if r2['kind'] == 'line':
            nxt = float(r2['start_s']); break
        if r2['kind'].startswith('midroll'):
            guard, rule = 1e9, 'MID-ROLL follows: no extension'
        elif r2['scripted_s']:
            guard, rule = max(guard, float(r2['scripted_s'])), 'scripted %.1f s pause follows: kept' % float(r2['scripted_s'])
        elif 'pause-map' in r2['source'] or 'hook' in r2['source'] or (r2['kind'] == 'pause_inserted' and float(r2['duration_s']) >= 1.5):
            guard, rule = max(guard, 0.8), 'hook/visual pause follows: keep >= 0.8 s'
    gap = (nxt if nxt is not None else END_OF_NARRATION) - en
    extra = max(0.0, gap - guard) if guard < 1e8 else 0.0
    hi, note = HI[li]
    li += 1
    syl = syllables(hi)
    est = est_seconds_b(hi)
    slot = en - st
    mx = slot + extra
    sh = shots(st, en)
    screen = '; '.join('%s %s: %s' % (e[0], e[3], e[4]) for e in sh)
    src = sources_for(r['line'])
    notes = []
    if src: notes.append('Sources: ' + ', '.join(src))
    if note: notes.append(note)
    if rule: notes.append(rule)
    notes.append('On screen: ' + screen)
    if has_latin_or_digits(hi): notes.append('WARNING: Latin letters or digits in Hindi text')
    out.append(dict(line_no=li, section=r['section'], start_s='%.3f' % st, end_s='%.3f' % en,
                    slot_s='%.2f' % slot, max_s='%.2f' % mx, english=r['line'], hindi=hi,
                    est_syllables=syl, est_s='%.2f' % est, fits='yes' if est <= mx + 1e-9 else ('tight' if est <= mx * 1.08 else 'no'),
                    notes=' | '.join(notes)))
assert li == len(HI), (li, len(HI))

# rendered voice-B plan (full/assemble_full.py): real start/end, stretch per phrase, status
PLAN = os.path.join(HERE, 'full', 'plan_full.json')
if os.path.exists(PLAN):
    import json
    plan = json.load(open(PLAN, encoding='utf-8'))
    for o in out:
        p = plan.get(str(o['line_no']))
        if not p or 'phrases' not in p:
            continue
        o.update(hi_start_s='%.3f' % p['start'], hi_end_s='%.3f' % p['end'], start_offset_s='%+.2f' % p['start_offset'],
                 hi_len_s='%.2f' % (p['end'] - p['start']), slack_s='%.2f' % p['slack'], line_stretch='%.3f' % p['stretch'],
                 phrase_stretch=' / '.join('%.2f' % r['stretch'] for r in p['phrases']),
                 phrases=' | '.join('%s [%s]' % (r['text'], r['tag']) for r in p['phrases']),
                 rendered=p['status'])
        if p.get('notes'):
            o['notes'] += ' | TAKES: ' + '; '.join(p['notes'])
    keys = list(out[0].keys())
    for o in out:
        for k in ('hi_start_s', 'hi_end_s', 'start_offset_s', 'hi_len_s', 'slack_s', 'line_stretch', 'phrase_stretch', 'phrases', 'rendered'):
            o.setdefault(k, '')

if '--check' in sys.argv:
    for o in out:
        if o['fits'] != 'yes' or '--all' in sys.argv:
            print(o['line_no'], o['fits'], o['est_s'], '/', o['max_s'], o['est_syllables'], '|', o['hindi'])
    print('fits %d, tight (within the estimate error, ~8%%) %d, no %d / %d' % tuple([sum(o['fits'] == k for o in out) for k in ('yes', 'tight', 'no')] + [len(out)]))
    sys.exit()

with open(os.path.join(HERE, 'dub_lines_hi.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
    w.writeheader(); w.writerows(out)
print('wrote %d lines; fits %d' % (len(out), sum(o['fits'] == 'yes' for o in out)))
