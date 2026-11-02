"""Render dub_script_hi.md from dub_lines_hi.csv (run build_dub.py first)."""
import csv, html, os
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, 'dub_lines_hi.csv'), encoding='utf-8')))
TITLES = {'01_cold_open': '1. Cold open', '02_setup': '2. Setup', '03_climb': '3. The climb and decision point 1',
          '04_lens1': '4. Lens break 1: plan continuation', '05_turn': '5. The turn',
          '06_triage': '6. Decision point 2: the Col', '07_lens2': '7. Lens break 2: cold can look like death',
          '08_aftermath': '8. Aftermath', '09_close': '9. Close'}
def mmss(s):
    s = float(s); return '%d:%04.1f' % (s // 60, s % 60)
fits = sum((r.get('rendered') or ('ok' if r['fits'] == 'yes' else '')) == 'ok' for r in rows)
out = [open(os.path.join(HERE, 'md_head.md'), encoding='utf-8').read().replace('{N}', str(len(rows))).replace('{FITS}', str(fits))]
sec = None
for r in rows:
    if r['section'] != sec:
        sec = r['section']; out.append('\n## %s\n' % TITLES.get(sec, sec))
    if r.get('rendered'):
        flag = '' if r['rendered'] == 'ok' else ' **OVER**'
        st = '' if r['line_stretch'] in ('1.000', '') else ', stretch ' + r['phrase_stretch']
        out.append('**%s** `%s` (Hindi %s s, ends %s s before the limit%s)%s  \n%s  \n<small>%s</small>\n' % (
            r['line_no'], mmss(r['start_s']), r['hi_len_s'], r['slack_s'], st, flag, r['hindi'], html.escape(r["english"], quote=False)))
        continue
    flag = '' if r['fits'] == 'yes' else ' **OVER**'
    out.append('**%s** `%s` (%s s of %s s)%s  \n%s  \n<small>%s</small>\n' % (
        r['line_no'], mmss(r['start_s']), r['est_s'], r['max_s'], flag, r['hindi'], html.escape(r["english"], quote=False)))
out.append('\n' + open(os.path.join(HERE, 'md_tail.md'), encoding='utf-8').read())
open(os.path.join(HERE, 'dub_script_hi.md'), 'w', encoding='utf-8').write('\n'.join(out))
print('wrote dub_script_hi.md')
