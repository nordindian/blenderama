# SPDX-License-Identifier: GPL-3.0-or-later
"""python script.py   - turns the master brief into eNN/script.json (one record per scene) and eNN/script.txt (the Hindi text), for all nine episodes.
Only 'VO' paragraphs are spoken. Each is cut into sentences ("lines"), the unit of recording and of timing."""
import importlib.util, json, os, re, sys
from config import *
BRIEF = f'{SERIES}/Raju-E02-E10-Claude.md'
OUTRO = 'ऐसे और हिसाब के लिए, इन्फ़ो कैप्सूल फ़ॉर यू को, सब्सक्राइब कीजिए!'            # the same words under the end card of every episode
def parse():
    eps, e, s = {}, None, None
    for l in open(BRIEF, encoding='utf-8').read().split('\n'):
        if m := re.match(r'## E(\d\d) \| (.+)', l): e = eps[int(m[1])] = dict(episode=int(m[1]), title=m[2].strip(), scenes=[]); s = None
        elif l.startswith('## '): e = s = None
        elif e is None: continue
        elif m := re.match(r'Cover • (.+?)\s+Visual • (.+)', l): e['cover'], e['cover_visual'] = m[1].strip(), m[2].strip()
        elif m := re.match(r'### (\d\d\.\d) \| (.+)', l): s = dict(id=m[1], title=m[2].strip(), vis='', vo=[]); e['scenes'].append(s)
        elif s and l.startswith('VIS • '): s['vis'] = l[6:].strip()
        elif s and l.startswith('VO • '): s['vo'].append(l[5:].strip())
    assert sorted(eps) == list(range(2, 11)) and all(len(e['scenes']) == 6 and all(s['vo'] for s in e['scenes']) for e in eps.values())
    return eps
def lines(vo):
    out = []
    for p in vo:
        q = []
        for x in re.split(r'(?<=[।?!])\s+', p):      # very short sentences are said together with a neighbour: they sound better
            if q and (len(q[-1]) < 24 or len(x) < 12) and len(q[-1]) + len(x) < 150: q[-1] += ' ' + x
            else: q.append(x)
        out += q
    return out
def extra(ep):                                  # eNN/voice.py: SAY (pronunciation), LIVELY (lines with more life), PAUSE (seconds after a line), CAPTION (words -> figures), SWAP (checked replacements of lines)
    f = f'{SERIES}/e{ep:02d}{SUB}/voice.py'; m = type(sys)('voice_x'); m.SAY = {}; m.LIVELY = (); m.PAUSE = {}; m.CAPTION = {}; m.TAKES = {}; m.SWAP = {}; m.SHORT = []; m.SHORT_VOICE = {}; m.SHORT_TAKES = {}; m.SHORT_CUT = {}; m.SHORT_PAUSE = {}; m.SHORT_OUTRO = ''
    if os.path.exists(f): exec(compile(open(f, encoding='utf-8').read(), f, 'exec'), m.__dict__)
    if LNG == 'te' and m.SHORT: import telugu; telugu.prepare(m)
    return m
def load(ep):
    """[[spoken line, ...] for each scene], the end card being the last one."""
    d = json.load(open(f'{SERIES}/e{ep:02d}/script.json', encoding='utf-8')); x = extra(ep); swap = lambda v: [x.SWAP.get(p[:30], p) for p in v]
    return d, [lines(swap(s['vo'])) for s in d['scenes']] + [[OUTRO]]
if __name__ == '__main__':
    tot = 0
    for n, e in parse().items():
        d = f'{SERIES}/e{n:02d}'; os.makedirs(d, exist_ok=True); json.dump(e, open(f'{d}/script.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        open(f'{d}/script.txt', 'w', encoding='utf-8').write(f"{e['title']}\n\n" + '\n\n'.join(f"{s['id']} {s['title']}\n" + '\n\n'.join(s['vo']) for s in e['scenes']) + '\n'); _, S = load(n); c = sum(len(l) for s in S[:-1] for l in s); tot += c
        print(f"E{n:02d} {c} characters, {sum(map(len, S))} lines, about {c / 13.5 / 60:.1f} min  {e['title']}")
    print('total', tot, 'characters')
