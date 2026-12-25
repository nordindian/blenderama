# SPDX-License-Identifier: GPL-3.0-or-later
"""EP=2 python captions.py BUILD_DIR   - Hindi subtitles with the real timing of the voice -> eNN/captions_hi.srt. Money and units are written as figures (CAPTION in voice.py)."""
import json, re, sys
from config import *
import script, cue
X = script.extra(EP); ts = lambda s: (lambda m: f'{m // 3600000:02d}:{m // 60000 % 60:02d}:{m // 1000 % 60:02d},{m % 1000:03d}')(int(round(s * 1000)))
W = {}
for v, ws in enumerate('शून्य|एक|दो|तीन|चार|पाँच|छह|सात|आठ|नौ|दस|ग्यारह|बारह|तेरह|चौदह|पंद्रह|सोलह|सत्रह|अठारह|उन्नीस|बीस|इक्कीस|बाईस|तेईस|चौबीस|पच्चीस'.split('|')): W[ws] = v
W.update({'तीस': 30, 'बत्तीस': 32, 'चालीस': 40, 'अड़तालीस': 48, 'पचास': 50, 'तिरपन': 53, 'साठ': 60, 'चौंसठ': 64, 'सत्तर': 70, 'उन्यासी': 79, 'अस्सी': 80, 'बयासी': 82, 'नब्बे': 90, 'बानवे': 92, 'छियानवे': 96, 'सौ': 100, 'हज़ार': 1000, 'लाख': 100000})
UNITS = 'यूनिट रुपये फ़ीसदी किलोवॉट वॉट स्टार प्रतिशत डिग्री'.split()
def group(n): s = str(n); return s if n < 1000 else (lambda h: ','.join([h[max(0, i - 2):i] for i in range(len(h), 0, -2)][::-1]) + ',' + s[-3:])(s[:-3])
def number(ws):
    """The value of a run of number words, as it is written."""
    if 'दशमलव' in ws: k = ws.index('दशमलव'); return number(ws[:k])[0] + '.' + ''.join(str(W[w]) for w in ws[k + 1:]), 0
    if ws == ['साढ़े']: return ws[0]            # the number itself comes with the next word
    if ws[0] in ('ढाई', 'साढ़े', 'डेढ़'): x = {'ढाई': 2.5, 'डेढ़': 1.5}.get(ws[0]) or W[ws[1]] + .5; m = W.get(ws[-1], 1) if ws[-1] in ('सौ', 'हज़ार') else 1; x *= m; return group(int(x)) if x == int(x) else f'{x:g}', x
    t = c = 0
    for w in ws:
        if w == 'सौ': c = (c or 1) * 100
        elif W[w] >= 1000: t += (c or 1) * W[w]; c = 0
        else: c += W[w]
    n = t + c; return (f'{n // 100000} लाख' if n >= 100000 and n % 100000 == 0 else group(n)), n
def figures(t):
    for a, b in {**X.CAPTION, 'इन्फ़ो कैप्सूल फ़ॉर यू': 'InfoCapsule4U'}.items(): t = t.replace(a, b)
    out, run_, q = [], [], t.split(' ') + ['']
    def flush(nxt, tail=''):
        if not run_: return False
        r = number(run_); s, n = r if isinstance(r, tuple) else (r, 0); s = s if isinstance(s, str) else s[0]; u = nxt.strip('।,!?'); big = len(run_) > 1 or n >= 10; use = big or u in UNITS; rs = use and u == 'रुपये' and not tail; pc = use and u == 'फ़ीसदी' and not tail
        out.append((('₹' if rs else '') + s + ('%' + nxt[len(u):] if pc else nxt[len(u):] if rs else '') if use else ' '.join(run_)) + tail); run_.clear(); return rs or pc
    for w in q:
        c = w.rstrip('।,!?'); num = c in W or c in ('दशमलव', 'ढाई', 'साढ़े', 'डेढ़')
        if num and not (run_ and run_ == ['एक'] and c not in ('सौ', 'हज़ार', 'लाख')):
            run_.append(c)
            if c != w: flush('', w[len(c):])
            continue
        if flush(w): continue
        if num: run_.append(c); continue
        out.append(w)
    s = ' '.join(out).strip(); s = re.sub(r'₹(\d+) (\d+) पैसे', r'₹\1.\2', s); return s.replace('₹1.5 ', '₹1.50 ')
SMALL = 'का की के को में से पर तक है हैं था तो भी ही नहीं ने रुपये यूनिट डिग्री लिए घर गुना'.split()
def bad(a, b): return 14 * (a[0] in '₹0123456789') + 14 * (b.strip('।,!?…') in SMALL) - 7 * (a[-1] in ',।!?')
def halves(p):
    q = p.split()
    if len(p) <= 40 or len(q) < 2: return p
    k = min(range(1, len(q)), key=lambda c: abs(len(' '.join(q[:c])) - len(p) / 2) + bad(q[c - 1], q[c])); return ' '.join(q[:k]) + '\n' + ' '.join(q[k:])
if __name__ == '__main__':
    out, s0, k = [], 0., 0
    for i in range(7):
        j = json.load(open(f'{sys.argv[1]}/s{i + 1:02d}.json')); c = cue.Cue(i); off = 0
        for l in c.lines:
            t = l['text']; w = t.split(' '); n = max(1, -(-len(figures(t)) // 74)); parts, cur, aim = [], [], len(t) / n        # at most two lines of about 38 characters
            for x in w:
                if cur and len(' '.join(cur)) + len(x) / 2 > aim and len(parts) < n - 1 and not bad(cur[-1], x) > 0: parts.append(' '.join(cur)); cur = [x]
                else: cur.append(x)
            parts.append(' '.join(cur)); pos = off
            for m, p in enumerate(parts):
                a = c.map[c.text.find(p.split(' ')[0], max(0, pos - 2))] if m else l['start']; q = pos + len(p); b = l['end'] + .12 if m == len(parts) - 1 else c.map[min(q, len(c.map) - 1)]; k += 1; g = figures(p)
                out.append((s0 + j['lead'] + a, s0 + j['lead'] + b, halves(g))); pos = q + 1
            off = c.text.find(t.split(' ')[0], off) + len(t) if False else off + len(re.sub(r'(?<=[,।?!])\s*', ' ', t).rstrip()) + 1
        s0 += j['frames'] / FPS
    for a, b in zip(out, out[1:]): assert a[0] < a[1] <= b[0] + .13, (a, b)
    open(f'{EPDIR}/captions_hi.srt', 'w', encoding='utf-8').write('\n'.join(f'{k + 1}\n{ts(a)} --> {ts(min(b, out[k + 1][0]) if k + 1 < len(out) else b)}\n{t}\n' for k, (a, b, t) in enumerate(out))); print(f'E{EP:02d}: {len(out)} subtitles')
