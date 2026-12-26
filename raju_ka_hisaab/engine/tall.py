# SPDX-License-Identifier: GPL-3.0-or-later
"""Vertical Shorts: how things are placed in a tall picture. Screen: x -.56..56, y -1..1.
y .84 title, .15...70 numbers and signs, below that Raju; the spoken words stand at y -.585; nothing important below -.70 or at the far right, where YouTube puts its buttons."""
from props2 import *
import captions as _c
def go(t, D, *S):
    """Shots of a tall picture: (when, x, z, distance, distance at the end[, x at the end, z at the end])."""
    return shots(t, D, *[(a, (x, -d, z + .15), (x, 0, z), (e[0] if e else x, -d2, (e[1] if e else z) + .15), (e[0] if e else x, 0, e[1] if e else z)) for a, x, z, d, d2, *e in S])
def title(s, t, t0=-9, t1=1e9, fg=INK, bg=YEL, size=.105, y=.86, k=''): tag(s, 0, y, size, fg, bg, pop(t, t0, t1) * (pulse(t, t0 + .3, .06) if t > t0 else 1), 14, k=k)
def memo(s, t, t0=-9, t1=1e9, y=.697): tag(s, 0, y - .04 * (LNG == 'te' and y < .6), .038 if LNG == 'hi' else .044, WHT, INK, pop(t, t0, t1), 6)                       # what is only assumed
def fit(s, size, w, col=INK): return min(size, w / max(1e-6, core.text(nm('t', s, col, ''), s, col)[1]))
def sheet(k, t, t0, rows, y=.42, w=1.02, h=.5, t1=1e9, col=PAPER, top=None, x=0, layer=3):
    """A sheet on the screen; rows = [(text, dx, dy, size, colour, when), ...], every line fits by itself."""
    s = pop(t, t0, t1)
    if not s: return
    card(k, x, y, w, h, col, s, layer, .045)
    if top: card(k + 't', x, y + h / 2 - .065, w - .02, .11, top[1], s, layer + 2, .035, None); T(top[0], x, y + h / 2 - .065, fit(top[0], .07, w - .1, WHT), WHT, s, layer=layer + 5, k=k)
    for i, (tx, dx, dy, sz, c, a) in enumerate(rows): T(tx, x + dx, y + dy, fit(tx, sz, w - .08, c), c, s * pop(t, a), layer=layer + 5, k=f'{k}{i}')
_num = lambda w: w.strip('।,!?') in _c.W or w.strip('।,!?') in ('दशमलव', 'ढाई', 'साढ़े', 'डेढ़')
def pages(text):
    """[(where the page starts in the line, how it is written in at most two short rows), ...]; numbers are never torn apart."""
    if LNG == 'te': import telugu; return telugu.pages(_c.X, text)
    w = text.split(' '); out, cur = [], []; show = lambda q: _c.figures(' '.join(q))
    for i, x in enumerate(w):
        if cur and not (_num(cur[-1]) and (_num(x) or x.strip('।,!?') in _c.UNITS)) and (len(show(cur + [x])) > 34 or cur[-1][-1] in '।!?' or (cur[-1][-1] == ',' and len(show(cur + [x])) > 22)): out.append(cur); cur = []
        cur.append(x)
    out.append(cur)
    k = 1
    while k < len(out):
        if len(show(out[k])) < 10 and len(show(out[k - 1] + out[k])) < 46 and out[k - 1][-1][-1] not in '।!?': out[k - 1] = out[k - 1] + out.pop(k)
        else: k += 1
    def two(s):
        q = s.split(' ')
        if len(s) <= 18 or len(q) < 2: return s
        k = min(range(1, len(q)), key=lambda c: abs(len(' '.join(q[:c])) - len(' '.join(q[c:]))) + _c.bad(q[c - 1], q[c]) / 3); return ' '.join(q[:k]) + '\n' + ' '.join(q[k:])
    R_, o = [], 0
    for q in out: R_.append((o, two(show(q)))); o += len(' '.join(q)) + 1
    return R_
_P = {}
def spoken(c, t, D):
    """The spoken words in large type, each page at the moment it is said; money and shouted words in yellow."""
    if id(c) not in _P:
        L, o = [], 0
        for l in c.lines: L += [(c.map[o + a] if a else l['start'], p) for a, p in pages(l['text'])]; o += len(l['text']) + 1
        assert abs(o - len(c.text)) <= 1, 'the captions have lost the text'; _P[id(c)] = L
    L = _P[id(c)]
    for k, (u, p) in enumerate(L):
        e = L[k + 1][0] if k + 1 < len(L) else D + 1
        if u - .04 <= t < e - .04: hot = '₹' in p or '!' in p; tag(p, 0, -.585, .082, YEL if hot else WHT, INK, .86 + .14 * bounce_up(t + .04, u) if t < u + .5 else 1, 20, k=f'cap{k}')
def burst(t, t0, col=YEL, x=0, y=.1, d=.5):
    """A flash of rays behind something that has to hit."""
    u = (t - t0) / d
    if 0 < u < 1: [hud(f'by{i}', 'tri', col, x + math.cos(i * PI / 6) * (.15 + .75 * u), y + math.sin(i * PI / 6) * (.15 + .75 * u), .10 * (1 - u), i * PI / 6 - PI / 2, 2) for i in range(12)]
def channel(t, t0, tap, y=.45, big=1.):
    """The channel and its button, pressed at `tap`."""
    s = pop(t, t0) * big
    if not s: return
    card('ch', .02, y, .98, .20, PAPER, s, 10, .06); card('ci', -.37, y, .165, .115, RED, s, 12, .035, None); hud(nm('tri'), 'tri', WHT, -.367, y, .058 * s, 0, 14); T('InfoCapsule4U', .085, y, .090, INK, s, layer=13)
    done = t > tap + .06; q = 1 - .12 * ss(t, tap - .05, tap + .04) * (1 - ss(t, tap + .10, tap + .28)); b = 1 if done else 1 + .05 * abs(math.sin(t * 6)); tag('सब्सक्राइब किया' if done else 'सब्सक्राइब', 0, y - .235, .098, WHT, GREY if done else RED, pop(t, t0 + .12) * q * b * big, 12)
    u = ss(t, tap - .5, tap - .05); xx, yy = mix(.50, .24, u), mix(y - .75, y - .30, u)
    if t > tap - .6: hud('cu', 'arrow', WHT, xx, yy, .10 * q, layer=24); hud('cub', 'arrow', INK, xx - .006, yy + .009, .116 * q, layer=23)
def slip(n, x, y, s, head_, col, rows):
    """A phone message or a bill on the screen: it stays bright at night. rows = [(text, dy, size, colour), ...]"""
    if s < .01: return
    card(n, x, y, .50, .62, PAPER, s, 5, .04); card(n + 'h', x, y + .245 * s, .47, .11, col, s, 7, .03, None); T(head_, x, y + .245 * s, fit(head_, .066, .42, WHT), WHT, s, layer=12, k=n)
    for i, (tx, dy, sz, c_) in enumerate(rows): T(tx, x, y + dy * s, fit(tx, sz, .44, c_), c_, s, layer=12, k=f'{n}{i}')
def think(t, t0, y):
    """2, 1: time to answer."""
    if t0 < t < t0 + 2: hud('thk', 'ball', YEL, 0, y, .105 * pop(t, t0) * (1 + .12 * math.sin(PI * ((t - t0) % 1))), 0, 9); T(str(math.ceil(t0 + 2 - t)), 0, y, .135, INK, pop(t, t0), layer=30, k='thk')
def endcard(c, D):
    plaza(0); k = c('सब्सक्राइब'); n = c('अगला हिसाब'); tap = k + .5
    raju.play([(0, 0, X(x=0, y=-1.2, rh='up', lh='up', mouth='grin', brow=1)), (c('इन्फ़ो') - .1, .3, X(rh='point', lh='hip', gaze=(0, .8), nod=-.1)), (tap, .3, X(rh='up', lh='up', eye=1.15, gaze=(0, 0), nod=0)), (n, .35, X(rh='fist', lh='hip', brow=1.2, lean=.08))])
    def f(t):
        go(t, D, (-1, 0, 1.75, 5.9, 5.5)); raju.pose(t); title('मज़ा आया?', t, -.05, n); title('अगला हिसाब और भी तगड़ा!', t, n, k='n'); channel(t, c('इन्फ़ो') - .15, tap); confetti('cf', (0, .2, 1.4), t, tap + .06, 50, 2.0); tag('आवाज़: Sarvam AI  •  उदाहरण के आँकड़े', 0, .697, .038, WHT, INK, pop(t, .2), 6)
    return f, [(.0, 'pop'), (c('इन्फ़ो') - .1, 'whoosh'), (tap, 'click'), (tap + .1, 'tada')]
