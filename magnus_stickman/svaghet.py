# SPDX-License-Identifier: GPL-3.0-or-later
"""python svaghet.py OUT.blend   - "Var som Magnus", fråga: Vad är din största svaghet? Vertical, Swedish.
Everything is timed from the recorded words in voice_svaghet/words.json. A line that is not recorded gets estimated times and is reported; 05_hundra is meant to be silent: the counter tells it."""
import json, math, os, sys
from build import *
import build as B
R.EDGE = .53; ORG, PUR, PINK, GREY = '#f08a24', '#7a4fc9', '#fe2c55', '#5b6678'
W = json.load(open(f'{HERE}/voice_svaghet/words.json', encoding='utf-8'))
#       line        silence before, who, text
LINES = [('01_fraga', .20, 'b', 'Vad är din största svaghet?'), ('02_hatar', .25, 'n', 'Frågan som ALLA hatar! Men Magnus har knäckt koden.'),
         ('03_perfekt', .35, 'x', 'Jag är perfektionist!'), ('04_inga', .75, 'y', 'Jag har inga svagheter.'), ('05_hundra', .75, 'n', 'Det har hon hört hundra gånger.'),
         ('06_svar', .55, 'm', ''), ('07_steg', .55, 'm', 'Så här gör du! Ett: välj en äkta svaghet, men inget som jobbet hänger på. Två: berätta vad du GÖR åt den. Tre: visa vad det gav för resultat.'),
         ('08_styrka', .45, 'b', ''), ('09_sluta', .35, 'm', ''), ('10_magnus', 2.05, 'n', ''), ('11_folj', .55, 'm', '')]
COL = dict(b=('#ffffff', PUR), n=(INK, '#ffffff'), m=('#ffffff', BLU), x=('#ffffff', ORG), y=('#ffffff', GREY))
T0, SAID, WHO, FILES, now = {}, {}, {}, [], 0
for key, gap, who, est in LINES:
    now += gap
    if key in W: q = W[key]; words, dur = q['words'], q['dur']; FILES.append((now, f'voice_svaghet/{key}.mp3'))
    else:
        print('SILENT:' if key == '05_hundra' else 'NOT RECORDED:', key); u, words = 0, []
        for x in est.split(): d = .13 + .045 * len(x); words.append([x, u, u + d]); u += d + (.35 if x[-1] in '.!?:' else .05)
        dur = u
    k = key[:2]; T0[k], SAID[k], WHO[k] = now, [(x, now + a, now + b) for x, a, b in words], who; now = SAID[k][-1][2]
END = now + 1.3
def at(k, word, end=False):
    """When a word of line k is said."""
    return next(b if end else a for x, a, b in SAID[k] if x.lower().startswith(word.lower()))
def last(k): return SAID[k][-1][2]
def says(t, *ks): return any(a - .02 <= t < b for k in ks for _, a, b in SAID[k])

# captions: pieces of at most two short rows, each shown from its first word on
CAPS = []
for k in SAID:
    if k == '07': continue                              # the three steps stand on the board
    L, sent = [], []
    for w in SAID[k]:                                   # sentence by sentence, a long one in equal pieces
        sent.append(w)
        if w[0][-1] not in '.!?': continue
        full = len(' '.join(x[0] for x in sent)); n = math.ceil(full / 38); cur = []
        for x in sent:
            cur.append(x)
            if n > 1 and len(' '.join(y[0] for y in cur)) >= full / n - 4 and x is not sent[-1]: L.append(cur); cur = []; n -= 1; full -= full / (n + 1)
        L.append(cur); sent = []
    for i, c in enumerate(L):
        q = [x[0] for x in c]; s = ' '.join(q)
        if len(s) > 17 and len(q) > 1: j = min(range(1, len(q)), key=lambda j: abs(len(' '.join(q[:j])) - len(' '.join(q[j:])))); s = ' '.join(q[:j]) + '\n' + ' '.join(q[j:])
        CAPS.append((c[0][1] - .05, L[i + 1][0][1] - .05 if i + 1 < len(L) else c[-1][2] + .3, s, *COL[WHO[k]], k))
CAPS[0] = (-1, *CAPS[0][1:]); CAPS = [c for c in CAPS if 'VAR SOM' not in c[2].upper().replace('\n', ' ')]         # that one is the big sign

A = {k: T0[k] - .12 for k in T0}; koden, wait = at('02', 'Men') - .1, last('09') + .25; hired = A['10']; be = at('10', 'Var') - .15; follow, comment = A['11'], at('11', 'Och') - .1
svar = [T0['06'], at('06', 'Så') - .05, at('06', 'Det') - .05]; steg = [at('07', x) - .05 for x in ('Ett', 'Två', 'Tre')]; tap = at('11', 'TikTok')
SFX = [(0, 'stamp'), (A['02'], 'whoosh'), (koden, 'pop'), (A['03'], 'whoosh'), (last('03') + .1, 'buzz'), (A['04'], 'whoosh'), (last('04') + .1, 'buzz'), (A['05'], 'whoosh'), *[(A['05'] + .2 + (last('05') - A['05'] - .5) * i / 11, 'tap') for i in range(11)], (last('05') - .3, 'thud'), (svar[0], 'pop'), (svar[1], 'pop'), (svar[2], 'pop'), (last('06') + .1, 'ding'),
       (A['07'], 'whoosh'), *[(x, 'pop') for x in steg], (wait, 'crickets'), (hired, 'whoosh'), (hired + .65, 'stamp'), (be + .1, 'ding'), (follow, 'pop'), (tap, 'tap'), (tap + .08, 'ding'), (comment, 'pop')]
SFX = [(max(0, a), b) for a, b in SFX]
kx, ky = Man('kandx', None), Man('kandyy', None); HX = SX - 9

def dress_x():                                          # the perfectionist: neat parting, round glasses, bow tie
    m, q = kx, kx.hq; h = m.head
    put('x.hair', 'dome', '#c98a3a', h + q @ V((0, .03, .07)), q @ Quaternion((1, 0, 0), -.22), (.285, .295, .235)); n = m.sh + m.f * .085 + m.sp * .02; b = Quaternion((0, 0, 1), math.atan2(m.f.x, -m.f.y)); put('x.bk', 'cube', ORG, n, b, (.05, .05, .05))
    for i, sg in enumerate((-1, 1)): put(f'x.b{i}', 'cube', ORG, n + b @ V((sg * .07, 0, 0)), b, (.09, .035, .10)); put(f'x.br{i}', 'cube', '#7a4e18', h + q @ V((sg * .10, -.262, .145)), q @ Quaternion((0, 1, 0), sg * -.25), (.085, .02, .018))
def dress_y():                                          # the one without weaknesses: slick hair, gold chain
    m, q = ky, ky.hq; h = m.head; put('y.hair', 'dome', '#22262e', h + q @ V((0, .05, .06)), q @ Quaternion((1, 0, 0), -.5), (.285, .31, .27)); b = Quaternion((0, 0, 1), math.atan2(m.f.x, -m.f.y))
    for i in range(9): a = math.pi * (i / 8); put(f'y.c{i}', 'ball', YEL, m.sh + b @ V((-.10 * math.cos(a), -.085, .02 - .15 * math.sin(a))), sc=.022)
    for i, sg in enumerate((-1, 1)): put(f'y.br{i}', 'cube', '#22262e', h + q @ V((sg * .10, -.262, .135 + .03 * (sg > 0))), q @ Quaternion((0, 1, 0), sg * .15), (.09, .02, .022))
def boss(t, brow=0, **k): B.boss.pose(t, (BX, 0, 0), -YAW, sit=1, **{**dict(lh=(-.02, .46, -.17), rh=(.16, .44, -.17), look=-.72, talk=says(t, '01', '08')), **k}); B.dress_boss(brow)
def man(t, m=None, **k):
    (m or magnus).pose(t, (MX, 0, 0), YAW, sit=1, **{**dict(lh=(-.05, .40, -.36), rh=(.12, .40, -.36), mouth='flat', look=.72, talk=says(t, '06', '09')), **k})
    if not m: dress_magnus()
def cam(sg, t, a, d0=3.7, d1=3.3, z=1.46): u = ss(t, a, a + 3.5); camera((sg * .25, -mix(d0, d1, u), z), (sg * .98, 0, z + .01))
def left(n, s, x, y, size, col, sc, width, layer=6):
    _, w, h = text(n, s, col); size = min(size, width / w); hudtext(n, s, x + w * size / 2 * sc, y, size, col, sc, layer=layer)
def chip(n, s, t, a, b, y=.355, bg=GRN): label(n, s, 0, y, .084, '#ffffff', bg, pop(t, a, b), layer=7)

def frame(t):
    if t < A['02']:                                     # the question, straight in the face
        u = ss(t, 0, 1.6); camera((.25, -mix(2.75, 2.45, u), 1.47), (.98, 0, 1.45)); boss(t, brow=.8 + .5 * math.sin(t * 4), lean=.10 * ss(t, .1, .6), rh=(.22, .38, .02 + .05 * math.sin(t * 6))); label('q', 'INTERVJUFRÅGAN', 0, .80, .058, INK, YEL, 1, layer=8)
    elif t < koden: B.wide(t, A['02']); B.poster(); man(t, look=mix(.72, .1, ss(t, A['02'] + .4, A['02'] + .7)), mouth='o'); boss(t, mouth='flat')
    elif t < A['03']: cam(-1, t, koden, 3.4, 2.7); k = ss(t, koden, koden + .35); man(t, look=mix(.72, .05, k), tilt=-.12 * k, rh=(mix(.12, .20, k), mix(.40, .30, k), mix(-.36, .30, k)), mouth=None); put('fing', 'rod', INK, magnus.R + V((0, 0, .03)), sc=(.03, .03, .15)) if k > .6 else None
    elif t < A['04']: cam(-1, t, A['03']); man(t, kx, talk=says(t, '03'), mouth=None, lh=(-.30, .30, .18 + .04 * math.sin(t * 14)), rh=(.30, .30, .18 + .04 * math.sin(t * 14)), lean=.08); dress_x(); tick('no', 0, .345, .085, pop(t, last('03') + .08), 9, False)
    elif t < A['05']: cam(-1, t, A['04']); man(t, ky, talk=says(t, '04'), mouth=None, lh=(-.10, .05, -.30), rh=(.10, .16, -.22), lean=-.16, tilt=.12); dress_y(); tick('no', 0, .345, .085, pop(t, last('04') + .08), 9, False)
    elif t < A['06']:                                   # she has heard it all before
        a = A['05']; cam(1, t, a); u = cl((t - a - .2) / max(.5, last('05') - a - .5)); n = [1, 4, 9, 17, 26, 38, 51, 64, 77, 88, 95, 100][min(11, int(u * 12))]; boss(t, look=mix(-.72, .05, ss(t, a + .5, a + .9)), mouth='flat', brow=-1.2, tilt=.16 * ss(t, a + .5, a + .9), rh=(.05, .20, .10), lh=(-.05, .42, -.17)); chip(f'n{n}', f'{n} gånger', t, a - 1, 1e9, bg=RED if n == 100 else GREY)
    elif t < A['07']:                                   # Magnus answers
        if t < svar[2]: cam(-1, t, A['06'], 3.7, 3.2); boss_ = False
        else: B.wide(t, svar[2]); boss_ = True
        man(t, rh=(.24, .36, -.05 + .05 * math.sin(t * 5)) if says(t, '06') else (.12, .40, -.36))
        if boss_: boss(t, mouth=None, tilt=.10 * math.sin(t * 5), brow=1)
        for i, s in enumerate(('1. Äkta svaghet', '2. Vad jag gör åt den', '3. Resultat')): chip(f'ch{i}', s, t, svar[i] + .15, svar[i + 1] - .2 if i < 2 else 1e9)
    elif t < A['08']:                                   # how you do it: three steps on a board
        a = A['07']; camera((HX, -mix(5.9, 5.6, ss(t, a, a + 6)), 1.95), (HX, 0, 1.90)); i = sum(t >= x for x in steg); up = .06 * math.sin(t * 5)
        magnus.pose(t, (HX, 0, 0), .10, talk=says(t, '07'), mouth='flat', rh=(.30, .20, .32 + up) if i else (.32, .26, -.10 + up), lh=(-.30, .10, -.25), look=.10); dress_magnus()
        if i: [put(f'fg{j}', 'rod', INK, magnus.R + V((.045 * (j - (i - 1) / 2), 0, .03)), (0, .22 * (j - (i - 1) / 2), 0), (.022, .022, .15)) for j in range(i)]
        label('how', 'Så här gör du!', 0, .80, .105, INK, YEL, pop(t, a + .02), layer=8); s = pop(t, a + .15); hud('bd', ('card', 1.07, .66, .05), INK, 0, .36, s, layer=2); hud('bw', ('card', 1.045, .635, .042), '#ffffff', 0, .36, s, layer=3)
        for j, (r1, r2) in enumerate((('Välj en äkta svaghet,', 'men inget som jobbet hänger på'), ('Berätta vad du gör', 'åt den'), ('Visa vad det gav', 'för resultat'))):
            y = .36 + (1 - j) * .20; k = pop(t, steg[j]); act = i == j + 1
            if k: hud(f'nb{j}', ('card', 2, 2, 1), (RED, BLU, GRN)[j], -.425, y, .062 * k, layer=5); hudtext(f'nn{j}', str(j + 1), -.425, y, .085, '#ffffff', k, layer=6); left(f'r1{j}', r1, -.335, y + .043, .098, INK, k, .84); left(f'r2{j}', r2, -.335, y - .045, .080 if j == 0 else .098, GREY if j == 0 else INK, k, .84)
    elif t < A['09']: cam(1, t, A['08']); boss(t, brow=1, lean=.12, rh=(.22, .38, .02 + .05 * math.sin(t * 5)))
    elif t < wait: cam(-1, t, A['09'], 3.3, 2.9); man(t)
    elif t < hired: B.wide(t, wait); B.poster(); u = ss(t, wait + .7, wait + .9); man(t, look=mix(.72, .05, u)); boss(t, mouth='o' if t < hired - .55 else None, brow=1.6)
    elif t < be:                                        # hired
        a = hired; camera((0, -mix(6.9, 6.5, ss(t, a, a + 3)), 1.9), (0, -1, 1.45)); sh = .06 * math.sin((t - a) * 13) * (1 - ss(t, be - .7, be - .1)); h = V((0, -1.14, 1.02 + sh))
        magnus.pose(t, (-.56, -1, 0), 1.2, mouth='flat', rh=h + V((-.03, 0, 0))); dress_magnus(); B.boss.pose(t, (.56, -1, 0), -1.2, rh=h + V((.03, 0, 0))); B.dress_boss(); k = cl((t - a - .55) / .16)
        if t > a + .55: label('hired', 'ANSTÄLLD', 0, .33, .12, '#ffffff', GRN, mix(2.2, 1, k), rot=.10, layer=6)
    else:                                               # Var som Magnus, and follow
        a = be; camera((SX - .1, -mix(5.2, 4.7, ss(t, a, a + 5)), 1.62), (SX - .1, 0, 1.60)); fall = bounce(t, a, a + .55); up = ss(t, a + .6, a + .9); pt = ss(t, follow, follow + .3); tk = says(t, '11')
        magnus.pose(t, (SX - .1, 0, 0), 0, mouth='flat' if tk or up < .5 else None, talk=tk, lh=(-.24, .06, -.44), rh=(mix(.24, .30, up), mix(.04, .22, up), mix(-.5, .12, up) + .08 * pt * (.6 + .4 * math.sin(t * 9)))); dress_magnus(mix(2.6, 0, fall))
        if up > .5: put('thumb', 'rod', INK, magnus.R + V((0, 0, .03)), sc=(.032, .032, .15))
        label('big', 'VAR SOM\nMAGNUS.', 0, .56, .15, INK, YEL, pop(t, a + .15, follow - .15), layer=6)
        s = pop(t, follow + .1, 1e9)
        if s: d = t > tap; q = 1 - .10 * ss(t, tap - .08, tap) * (1 - ss(t, tap + .05, tap + .2)); label('fo1' if d else 'fo0', 'Följer' if d else 'Följ', 0, .325, .125, '#ffffff', GREY if d else PINK, s * q * (1 if d else 1 + .03 * math.sin(t * 9)), layer=9)
        if s: u = ss(t, tap - .5, tap - .05); hud('cu', 'arrow', INK, mix(.40, .13, u), mix(-.05, .285, u), .11, layer=13); hud('cw', 'arrow', '#ffffff', mix(.40, .13, u) + .007, mix(-.05, .285, u) - .012, .088, layer=14)
        label('cr', 'Röst: elevenlabs.io', 0, .80, .046, '#ffffff', INK, pop(t, a + .6))
    for i, (a, b, s, fg, bg, k) in enumerate(CAPS):
        if a <= t < b: label(f'cap{i}', s, 0, .6, .112, fg, bg, .82 + .18 * min(1.15, pop(t, a, d=.22)), layer=8)

if __name__ == '__main__': make(sys.argv[1], END, frame, build, {'voice': [a for a, _ in FILES], 'files': [f for _, f in FILES], 'sfx': SFX}); print({k: round(v, 2) for k, v in A.items()}, round(END, 2)); [print(f'{a:.2f}', repr(s)) for a, _, s, *_ in CAPS]
