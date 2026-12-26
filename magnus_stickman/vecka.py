# SPDX-License-Identifier: GPL-3.0-or-later
"""python vecka.py DAY OUT.blend   - "Var som Magnus", one interview question a day (1-7). Vertical, Swedish.
The texts are in vecka_manus.py, the word times in voice_vecka/words.json. Lines that are not recorded yet get estimated times and are reported."""
import json, math, os, sys
from build import *
import build as B
from vecka_manus import DAGAR
R.EDGE = .53; ORG, PUR, PINK, GREY, PI = '#f08a24', '#7a4fc9', '#fe2c55', '#5b6678', math.pi
N = int(sys.argv[1]); D = DAGAR[N]; J = json.load(open(f'{HERE}/voice_vecka/words.json', encoding='utf-8'))
#        wall, floor, poster
LOOK = {1: ('#dcebf5', '#d9b88f', 'Vi är som\nen familj!'), 2: ('#ffe9b8', '#c9a27a', 'Bara\ntoppbetyg!'), 3: ('#e3dcf7', '#b9a6c9', 'Högt\ni tak!'), 4: ('#d6f0dd', '#c7b48a', 'Lön är\ninte allt!'),
        5: ('#d3e6ff', '#a9b8cc', 'Framtiden\när nu!'), 6: ('#ffdccf', '#c99b82', 'Här bråkar\nvi aldrig!'), 7: ('#fbe3ee', '#d3a98f', 'Fika\nkl. 15!')}[N]
CHIPS = {1: ('1. Nu', '2. Då', '3. Framåt'), 2: ('1. Vad ni behöver', '2. Riktigt exempel', '3. Resultat'), 3: ('1. Något bra', '2. Kort och sant', '3. Vart jag ska'), 4: ('1. Statistik', '2. En siffra', '3. Fråga tillbaka'),
         5: ('1. Lära mig', '2. Rimligt mål', '3. Hos er'), 6: ('1. Läget', '2. Vad jag gjorde', '3. Hur det slutade'), 7: (None, '1. Jobbet', '2. Det svåra', '3. Nästa steg')}[N]
ROWS = {1: (('Vad du gör', 'just nu'), ('Något du har', 'lyckats med'), ('Varför du vill', 'just hit')), 2: (('Välj ett krav', 'ur annonsen'), ('Ge ett riktigt', 'exempel'), ('Visa vad de', 'får ut av det')),
        3: (('Prata aldrig illa', 'om gamla chefen'), ('Håll det kort', 'och sant'), ('Prata om vart', 'du är på väg')), 4: (('Kolla lönestatistik:', 'facket eller SCB'), ('Motivera med', 'det du kan'), ('Fråga vad de', 'har tänkt sig')),
        5: (('Visa att du', 'vill lära dig'), ('Säg ett', 'rimligt mål'), ('Koppla målet', 'till jobbet')), 6: (('Beskriv läget', 'utan att skylla'), ('Berätta vad', 'DU gjorde'), ('Berätta hur', 'det slutade')),
        7: (('Fråga om', 'själva jobbet'), ('Fråga vad', 'som är svårt'), ('Fråga vad', 'som händer sen'))}[N]
THINK = {1: None, 2: 'Bevis?\nNoll.', 3: 'Och vad säger du\nom MIG sen?', 4: 'Perfekt.\nBillig!', 5: 'MIN stol!', 6: 'Aha.\nDet är DU.', 7: 'Inget\nintresse...'}[N]

# ---------- times ----------
GAG = 2.1; WAIT = 2.1
SEQ = [('q', .20, 'b'), ('h', .30, 'n'), ('x', .35, 'x'), ('s', GAG, 'm'), ('sa', .50, 'm'), ('t', .22, 'm'), ('u', .50, 'b'), ('p', .40, 'm'), ('m', WAIT, 'n'), ('var', .30, 'n'), ('k', .55, 'm'), ('folj', .35, 'm')]
T0, SAID, WHO, FILES, now = {}, {}, {}, [], 0
for k, gap, who in SEQ:
    now += gap; f = k if k in ('sa', 'var', 'folj') else f'{N}{k}'
    if f in J: words = J[f]['words']; FILES.append((now, f'voice_vecka/{f}.mp3'))
    else:
        print('NOT RECORDED:', f); u, words = 0, []
        for x in D[k].split(): d = .12 + .05 * len(x); words.append([x, u, u + d]); u += d + (.30 if x[-1] in '.!?:' else .04)
    T0[k], SAID[k], WHO[k] = now, [(x, now + a, now + b) for x, a, b in words], who; now = SAID[k][-1][2]
END = now + 1.2
def last(k): return SAID[k][-1][2]
def sent(k):
    """Start of every sentence of a line."""
    o, new = [], True
    for w, a, _ in SAID[k]:
        if new: o.append(a - .05)
        new = w[-1] in '.!?'
    return o
def at(k, word): return next((a for x, a, _ in SAID[k] if x.lower().startswith(word.lower())), 0)
def says(t, *ks): return any(a - .02 <= t < b for k in ks for _, a, b in SAID[k])
COL = dict(b=('#ffffff', PUR), n=(INK, '#ffffff'), m=('#ffffff', BLU), x=('#ffffff', ORG)); CAPS = []
for k in SAID:
    if k in ('sa', 't', 'var'): continue                # these stand on the board or on the big sign
    L, s = [], []
    for w in SAID[k]:                                   # sentence by sentence, a long one in equal pieces of at most two rows
        s.append(w)
        if w[0][-1] not in '.!?': continue
        full = len(' '.join(x[0] for x in s)); n = math.ceil(full / 38); cur = []
        for x in s:
            cur.append(x)
            c_ = len(' '.join(y[0] for y in cur))
            if n > 1 and (c_ >= full / n - 4 and not any(y[0][-1] == ',' for y in s[len(s) - 3:-1] if y not in cur) or x[0][-1] == ',' and c_ > .4 * full / n) and x is not s[-1]: L.append(cur); cur = []; n -= 1; full -= full / (n + 1)
        L.append(cur); s = []
    for i, c in enumerate(L):
        q = [x[0] for x in c]; s = ' '.join(q)
        if len(s) > 17 and len(q) > 1: j = min(range(1, len(q)), key=lambda j: abs(len(' '.join(q[:j])) - len(' '.join(q[j:])))); s = ' '.join(q[:j]) + '\n' + ' '.join(q[j:])
        CAPS.append((c[0][1] - .05, L[i + 1][0][1] - .05 if i + 1 < len(L) else c[-1][2] + .3, s.replace('fyrtiofem tusen', '45 000').replace('fyrtiofem\ntusen', '45 000'), *COL[WHO[k]]))
CAPS[0] = (-1, *CAPS[0][1:])
A = {k: T0[k] - .12 for k in T0}; h2 = (sent('h') + [at('h', 'och') - .05])[1]; gag = last('x') + .15; S = sent('s'); wait = last('p') + .3; hired = A['m']; be = A['var']; follow = A['folj']; tap = at('folj', 'TikTok'); steg = [at('t', x) - .05 for x in ('Ett', 'Två', 'Tre')]
TRAP = at('h', 'fälla') + .1 if N == 3 else 0
SFX = [(0, 'stamp'), (A['h'], 'whoosh'), (A['x'], 'whoosh'), (last('x') + .05, 'buzz'), (gag + .35, 'whoosh'), (gag + .75, 'pop'), (A['s'], 'whoosh'), *[(x + .1, 'pop') for x, c in zip(S, CHIPS) if c], (last('s') + .1, 'ding'), (A['sa'], 'whoosh'), *[(x, 'pop') for x in steg], (A['u'], 'whoosh'),
       (wait, 'crickets'), (hired, 'whoosh'), (hired + .65, 'stamp'), (be + .1, 'ding'), (A['k'], 'pop'), (follow, 'pop'), (tap, 'tap'), (tap + .08, 'ding')]
SFX += {1: [(A['h'] + .2, 'pop'), (h2 + .3, 'thud')], 2: [(A['h'] + .3, 'pop'), (h2, 'tap')], 3: [(TRAP, 'thud')], 4: [(at('h', 'och') + .45 * i, 'buzz') for i in range(3)], 5: [(A['h'] + .3, 'ding')], 6: [(A['h'] + .3, 'pop'), (h2 + .25, 'stamp')], 7: [(A['h'] + .2, 'pop'), (h2 + .2, 'pop'), (at('h', 'ALDRIG'), 'stamp')]}[N]
SFX = [(max(0, a), b) for a, b in SFX]

# ---------- people ----------
kand = Man('kandi', None); crew = [Man(f'team{"x" * i}', None) for i in range(6)]; HX, FX = SX - 9, 20.0
HAIR = ('#8a4b2a', '#22262e', '#c98a3a', '#b5482e', '#5e3019', '#e2b23c')
def hair(n, m, col, tilt=-.35, up=.07): put(n, 'dome', col, m.head + m.hq @ V((0, .035, up)), m.hq @ Quaternion((1, 0, 0), tilt), (.285, .30, .25))
def on_face(m, n, kind, col, p, sc, rot=0): put(n, kind, col, m.head + m.hq @ V(p), m.hq @ Quaternion((0, 1, 0), rot), sc)
def brows(m, n, col, tilt=0, z=.135):
    for i, sg in enumerate((-1, 1)): on_face(m, f'{n}{i}', 'cube', col, (sg * .10, -.262, z), (.09, .02, .022), sg * tilt)
def dress_x(t):
    m = kand; h, q = m.head, m.hq; b = Quaternion((0, 0, 1), math.atan2(m.f.x, -m.f.y)); a = A['x']
    if N == 1:                                          # granny's photo
        hair('x.h', m, '#c98a3a', -.2); brows(m, 'x.b', '#7a4e18', -.3); p = m.R + V((0, -.02, .14)); put('x.fr', 'cube', '#c79a3b', p, b, (.30, .03, .36)); put('x.ph', 'cube', '#fff6e0', p + b @ V((0, -.02, 0)), b, (.24, .02, .30))
        c = p + b @ V((0, -.035, 0)); put('x.gb', 'ball', '#b06aa8', c + V((0, 0, -.10)), b, (.085, .012, .05)); put('x.gh', 'ball', '#ffffff', c + b @ V((0, -.004, .0)), b, (.06, .012, .065)); put('x.gg', 'ball', '#aab2bd', c + b @ V((0, .002, .045)), b, (.066, .010, .045)); put('x.gk', 'ball', '#aab2bd', c + V((0, 0, .10)), b, (.028, .010, .028))
        for i, sg in enumerate((-1, 1)): put(f'x.ge{i}', 'ball', INK, c + b @ V((sg * .022, -.016, .0)), b, (.007, .004, .011))
    elif N == 2:                                        # the king of everything
        hair('x.h', m, '#22262e', -.5, .05); brows(m, 'x.b', '#22262e', .15, .15); put('x.cr', 'rod', YEL, h + q @ V((0, 0, .235)), q, (.20, .20, .09))
        for i in range(6): put(f'x.cp{i}', 'cone', YEL, h + q @ V((.16 * math.cos(i * PI / 3), .16 * math.sin(i * PI / 3), .32)), q, (.05, .05, .13))
        line('x.rb', m.sh + b @ V((0, -.08, .0)), m.sh + b @ V((0, -.09, -.22)), .022, RED); put('x.md', 'ball', YEL, m.sh + b @ V((0, -.10, -.27)), b, (.075, .02, .075))
    elif N == 3:                                        # furious
        hair('x.h', m, '#b5482e'); brows(m, 'x.b', '#7a2a18', .55, .13)
        for i, sg in enumerate((-1, 1)): [put(f'x.st{i}{j}', 'ball', '#eef2f6', h + q @ V((sg * (.27 + .30 * k), 0, .04 + .16 * k)), q, .055 * math.sin(PI * k) + .01, False) for j in range(4) for k in [(t * 1.8 + i * .5 + j / 4) % 1]]
    elif N == 4:                                        # sweating
        hair('x.h', m, '#5e3019', -.2); brows(m, 'x.b', '#3a1d0e', -.45, .15)
        for i in range(4): k = (t * 1.1 + i * .27) % 1; sg = (-1, 1)[i % 2]; put(f'x.sw{i}', 'ball', '#7cc4ff', h + q @ V((sg * (.20 + .10 * k), -.17, .20 - .42 * k)), q, (.026, .026, .042), False)
    elif N == 5:                                        # already dressed for her chair
        hair('x.h', m, '#22262e', -.55, .05); brows(m, 'x.b', '#22262e', .25)
        for i, sg in enumerate((-1, 1)): on_face(m, f'x.sg{i}', 'cube', '#111111', (sg * .105, -.27, .05), (.17, .05, .10))
        on_face(m, 'x.sgb', 'cube', '#111111', (0, -.27, .085), (.40, .05, .03)); put('x.t', 'cube', PUR, m.sh + m.f * .08 - m.sp * .15, b, (.10, .03, .30))
    elif N == 6:                                        # Pinocchio
        hair('x.h', m, '#e2b23c', -.2); brows(m, 'x.b', '#a97a1a', .3); L = mix(.05, .62, ss(t, sent('x')[1], last('x'))); put('x.no', 'rod', '#e9b98f', h + q @ V((0, -.25, .0)), q @ Quaternion((1, 0, 0), PI / 2), (.034, .034, L)); put('x.nt', 'ball', '#e9b98f', h + q @ V((0, -.25 - L, .0)), q, .036)
    else:                                               # coat on, on his way out
        put('x.h', 'dome', BLU, h + q @ V((0, .01, .09)), q, (.29, .295, .27)); put('x.hb', 'rod', '#1f5fb0', h + q @ V((0, .01, .075)), q, (.30, .305, .06)); put('x.hp', 'ball', '#ffffff', h + q @ V((0, .01, .38)), q, .07); brows(m, 'x.b', INK, 0, .13)
        for i in range(8): u = i / 8 * 2 * PI; put(f'x.sc{i}', 'ball', RED, m.sh + V((.10 * math.cos(u), .10 * math.sin(u), .04)), sc=.055)
def boss(t, brow=0, **k): B.boss.pose(t, (BX, 0, 0), -YAW, sit=1, **{**dict(lh=(-.02, .46, -.17), rh=(.16, .44, -.17), look=-.72, talk=says(t, 'q', 'u')), **k}); B.dress_boss(brow)
def man(t, m=None, shades=None, **k):
    (m or magnus).pose(t, (MX, 0, 0), YAW, sit=1, **{**dict(lh=(-.05, .40, -.36), rh=(.12, .40, -.36), mouth='flat', look=.72, talk=says(t, 's', 'p')), **k})
    if not m: dress_magnus(shades)
def cam(sg, t, a, d0=3.7, d1=3.3, z=1.46): u = ss(t, a, a + 3.5); camera((sg * .25, -mix(d0, d1, u), z), (sg * .98, 0, z + .01))
def wide(t, a, d0=7.3, d1=6.7): camera((0, -mix(d0, d1, ss(t, a, a + 4)), 1.9), (0, 0, 1.32))
def poster():
    put('po', 'cube', '#ffffff', (0, 1.46, 2.42), sc=(1.75, .05, .82), shadow=False); put('pi', 'cube', YEL, (0, 1.43, 2.42), sc=(1.62, .04, .69), shadow=False); put('pt', text('pt', LOOK[2], INK)[0], INK, (0, 1.40, 2.42), (PI / 2, 0, 0), .24, False)
def left(n, s, x, y, size, col, sc, width, layer=6): _, w, h = text(n, s, col); size = min(size, width / w); hudtext(n, s, x + w * size / 2 * sc, y, size, col, sc, layer=layer)
def chip(n, s, t, a, b, y=.355, bg=GRN): label(n, s, 0, y, .084, '#ffffff', bg, pop(t, a, b), layer=7)
def bubble(n, s, t, a, b=1e9, y=.47):
    k = pop(t, a, b)
    if k:
        hud(f'{n}c', ('card', .92, .34, .15), '#ffffff', 0, y, k, layer=2)
        for i, (x, dy, r) in enumerate(((-.02, -.215, .035), (-.045, -.275, .022))): hud(f'{n}d{i}', ('card', 2, 2, 1), '#ffffff', x, y + dy, r * k, layer=2)
        w = text(f'{n}t', s, INK)[1]; hudtext(f'{n}t', s, 0, y, min(.115, .80 / w), INK, k, layer=3)
def stamp(n, s, t, a, y, size, bg, rot=.10): k = cl((t - a) / .15); label(n, s, 0, y, size, '#ffffff', bg, mix(2.2, 1, k) if t > a else 0, rot=rot, layer=9)

# ---------- the hook: a different picture every day ----------
def hook(t):
    a = A['h']; wide(t, a, 6.9, 5.9); u = ss(t, h2, h2 + .3); mk, bk = dict(look=mix(.72, .05, u)), dict(mouth='flat'); y = .30
    if N == 1:
        d = cl((t - h2 - .02) / .28); label('hl', 'Lätt fråga!', 0, y - .62 * d * d, .12, '#ffffff', GRN, pop(t, a + .2) if d < 1 else 0, rot=-.5 * d, layer=6); stamp('hk', 'KRASCH!', t, h2 + .3, y, .15, RED); mk['mouth'] = 'o' if d == 1 else 'flat'
    elif N == 2:
        k = pop(t, a + .25); hud('mc', ('card', 1.04, .33, .06), '#ffffff', 0, y, k, layer=3)
        for i, (s, c) in enumerate((('BLYG', BLU), ('LAGOM', GRN), ('ODRÄGLIG', RED))): hud(f'ms{i}', ('card', .32, .11, .02), c, (i - 1) * .325 * k, y + .055, k, layer=4); w = text(f'mt{i}', s, '#ffffff')[1]; hudtext(f'mt{i}', s, (i - 1) * .325 * k, y + .055, min(.062, .29 / w), '#ffffff', k, layer=5)
        x = mix(mix(-.42, .40, ss(t, a + .5, h2 - .1)), 0, ss(t, h2, h2 + .45)); hud('mn', 'tri', INK, x * k, y - .065, .12 * k, rot=PI / 2, layer=6)
    elif N == 3:
        z = mix(3.2, 0, cl((t - TRAP + .28) / .28) ** 2); c = V((MX, 0, z)); mk['look'] = mix(.72, .05, ss(t, TRAP + .3, TRAP + .5)); bk['brow'] = 1.6 * (t > TRAP)
        for i in range(12): v = i / 12 * 2 * PI; p = c + V((.66 * math.cos(v), .66 * math.sin(v), 0)); line(f'cg{i}', p, p + V((0, 0, 1.95)), .022, GREY); q = c + V((.66 * math.cos(v + PI / 6), .66 * math.sin(v + PI / 6), 0)); [line(f'cr{i}{j}', p + V((0, 0, h)), q + V((0, 0, h)), .026, INK) for j, h in enumerate((.03, 1.0, 1.95))]
        for i in range(6): v = i / 6 * 2 * PI; line(f'ct{i}', c + V((.66 * math.cos(v), .66 * math.sin(v), 1.95)), c + V((0, 0, 2.2)), .022, GREY)
    elif N == 4:
        b = at('h', 'och'); chip('hl', 'Lön: ?', t, a + .2, b - .15, .30, GREY)
        for i, s in enumerate(('JAN: 2 000 kr för lite', 'FEB: 2 000 kr för lite', 'MARS: 2 000 kr för lite')): label(f'mo{i}', s, 0, .40 - .108 * i, .060, '#ffffff', RED, pop(t, b + .45 * i), layer=6)
        label('ex', '(påhittat exempel)', 0, .105, .036, INK, '#ffffff', pop(t, b + .9), layer=5); mk['mouth'] = 'flat'
    elif N == 5:
        put('cbb', 'rod', '#c79a3b', (0, -.15, .775), sc=(.17, .17, .09)); g = .5 + .5 * math.sin(t * 4); put('cb', 'ball', ('#8d6be0', '#9b7bea')[int(t * 4) % 2], (0, -.15, 1.06), sc=.24); put('cbh', 'ball', '#ffffff', (-.09, -.36, 1.15), sc=(.035, .02, .05), shadow=False)
        put('cq', text('cq', '?', '#ffffff')[0], '#ffffff', (0, -.42, 1.06), (PI / 2, 0, 0), .30 * (1 + .08 * math.sin(t * 6)), False); mk.update(lean=.18, look=.9 if t < h2 + .8 else .05); bk.update(lean=.18, mouth='o', rh=(.12, .40, .12 + .04 * math.sin(t * 6)), lh=(-.10, .40, .12 - .04 * math.sin(t * 6)))
    elif N == 6:
        label('hl', '0 konflikter?', 0, y, .12, INK, '#ffffff', pop(t, a + .25), layer=5); stamp('hk', 'BLUFF!', t, h2 + .25, y - .03, .15, RED); bk['brow'] = -1
    else:
        chip('hl', 'Fråga 7 av 7', t, a + .15, h2 - .1, y, PUR); b = at('h', 'ALDRIG'); label('hn', '"Nej."', 0, y, .17, INK, '#ffffff', pop(t, h2 + .15), layer=5); tick('hx', .26, y + .09, .075, pop(t, b), 9, False)
    if t > a + 1e-3 and N == 1 and h2 + .3 < t < h2 + .55: v = math.sin(t * 90) * .03; camera((v, -6.4, 1.9 + v), (v, 0, 1.32))
    man(t, **mk); boss(t, **bk)

# ---------- the other candidate, and what she thinks ----------
def other(t):
    a = A['x']; cam(-1, t, a); tk = says(t, 'x'); j = .04 * math.sin(t * 13) * tk
    P = {1: dict(rh=(.24, .30, .05), lh=(-.20, .20, -.30), tilt=.10 * math.sin(t * 2.5), mouth=None), 2: dict(rh=(.34, .10, .34 + j), lh=(-.34, .10, .34 - j), lean=-.10, mouth=None), 3: dict(rh=(.26, .32, .10 + 2 * j), lh=(-.26, .32, .10 - 2 * j), lean=.18, mouth='flat'),
         4: dict(rh=(.10, .20, .04), lh=(-.12, .34, -.30), mouth='flat', tilt=.05 * math.sin(t * 17)), 5: dict(rh=(.16, .46, -.02 + j), lh=(-.26, .02, -.30), lean=-.20, tilt=.10, mouth=None), 6: dict(rh=(.30, .24, .10 + j), lh=(-.30, .24, .10 - j), mouth=None), 7: dict(rh=(.06, .34, .0), lh=(-.02, .36, -.06), look=.35, mouth='flat')}[N]
    man(t, kand, talk=tk, **P); dress_x(t); tick('no', 0, .345, .085, pop(t, last('x') + .06), 9, False)
def reaction(t):
    a = gag + .35; u = ss(t, a + .1, a + .4)
    if N == 1:                                          # two hours later
        cam(1, t, a); boss(t, look=-.72, tilt=.32 * ss(t, a + .5, a + 1.3), lean=.10 * ss(t, a + .5, a + 1.3), mouth='o', brow=-1.5, rh=(.10, .16, .06), lh=(-.02, .46, -.17)); label('ti', '2 timmar senare...', 0, .47, .115, INK, YEL, pop(t, a + .25), layer=8)
        for i in range(3): k = ((t - a) * .7 + i * .33) % 1; hudtext(f'z{i}', 'Z', .20 + .16 * k, .06 + .24 * k, .05 + .05 * k, PUR, math.sin(PI * k), layer=6)
        return
    if N == 7:                                          # he simply leaves
        wide(t, a, 7.0, 6.8); boss(t, mouth='o', brow=1.6); k = t - a; kand.pose(t, (MX + .25 - .62 * k, -.75, 0), -PI / 2, walk=t * 7, mouth='flat'); dress_x(t); bubble('th', THINK, t, a + .55); return
    cam(1, t, a, 3.6, 3.2); K = {2: dict(brow=-1, tilt=.12 * u, rh=(.05, .20, .10)), 3: dict(brow=1.6, look=mix(-.72, .05, u), mouth='flat'), 4: dict(brow=.8, look=mix(-.72, .05, u), mouth=None, rh=(.10, .30, -.02 + .03 * math.sin(t * 14)), lh=(-.02, .30, -.02 - .03 * math.sin(t * 14))), 5: dict(brow=-1.5, lh=(-.30, -.12, -.36), rh=(.30, -.12, -.36), mouth='flat', lean=-.12 * u), 6: dict(brow=-1, look=mix(-.72, .05, u), mouth='flat')}[N]
    boss(t, **K); bubble('th', THINK, t, a + .3)

# ---------- what Magnus remembers while he answers ----------
def flash(t, a, b):
    u = ss(t, a, a + 3); camera((FX, -mix(7.1, 6.8, u), 2.05), (FX, 0, 1.95)) if N != 6 else camera((FX, -mix(6.3, 5.9, u), 1.75), (FX, 0, 1.45)); w = math.sin(t * 9)
    def flag(s, col, z=2.55, w_=2.0): put('fl', 'cube', col, (FX, .6, z), sc=(w_, .05, .46), shadow=False); m, ww, _ = text('ft', s, '#ffffff'); put('ft', m, '#ffffff', (FX, .56, z), (PI / 2, 0, 0), min(.24, (w_ - .25) / ww), False)
    def people(n, x0, dx, y, **k):
        for i, m in enumerate(crew[:n]): m.pose(t + i * .37, (FX + x0 + dx * i + (.35 if N == 1 and i > 2 else 0), y, 0), 0, **k(i)); hair(f'crh{i}', m, HAIR[i])
    if N == 1:
        for i, m in enumerate(crew): x = (i - 2.5) * .46; m.pose(t + i * .37, (FX + x, .35, 0), 0, rh=(.26, .05, .34 + .06 * math.sin(t * 9 + i)), lh=(-.26, .05, .34 + .06 * math.sin(t * 9 + i))); hair(f'crh{i}', m, HAIR[i])
        magnus.pose(t, (FX, -.75, 0), 0, mouth='flat', rh=(.30, .10, .22)); dress_magnus(); put('thumb', 'rod', INK, magnus.R + V((0, 0, .03)), sc=(.032, .032, .15)); flag('KLART I TID!', GRN)
    elif N == 2:
        k = ss(t, a + .5, b - .5); put('bb', 'cube', '#ffffff', (FX + .25, .5, 1.95), sc=(1.75, .05, .95), shadow=False); m, ww, _ = text('bt', 'PROJEKT', INK); put('bt', m, INK, (FX + .25, .46, 2.22), (PI / 2, 0, 0), .20, False); put('b0', 'cube', '#cfd6de', (FX + .25, .46, 1.92), sc=(1.5, .03, .22), shadow=False); put('b1' + 'ryg'[(k >= .5) + (k >= .97)], 'cube', RED if k < .5 else YEL if k < .97 else GRN, (FX + .25 - .75 + .75 * mix(.12, 1, k), .43, 1.92), sc=(1.5 * mix(.12, 1, k), .03, .22), shadow=False)
        s = '2 månader efter' if k < .5 else 'På väg...' if k < .97 else 'I tid!'; m, ww, _ = text('bs' + s[:2], s, INK); put('bs' + s[:2], m, INK, (FX + .25, .46, 1.64), (PI / 2, 0, 0), .15, False); magnus.pose(t, (FX - .72, -.2, 0), .6, mouth='flat', rh=(.20, .34, .10 + .10 * w), lh=(-.05, .36, .10 - .10 * w)); dress_magnus()
    elif N == 3:
        for i in range(4): put(f'st{i}', 'cube', ('#b9c4d0', '#8fa6c4', '#5f86bd', BLU)[i], (FX - .9 + .6 * i, .1, .15 * (i + 1)), sc=(.6, .9, .30 * (i + 1)))
        k = ss(t, a + .2, b - .3) * 3; i = int(min(k, 2.999)); f = k - i; x = FX - .9 + .6 * k; z = .30 * (i + 1) + .30 * ss(f, .25, .75) + .10 * math.sin(PI * cl(f)); m = magnus; m.pose(t, (x, 0, z), PI / 2 * .8, walk=k * PI if k < 2.98 else None, mouth='flat'); dress_magnus(); camera((FX, -mix(7.6, 7.3, u), 2.3), (FX, 0, 2.05))
        put('fp', 'rod', '#ffffff', (FX + 1.12, .35, 1.2), sc=(.025, .025, 1.75)); put('fg', 'cube', RED, (FX + .82, .35, 2.75), sc=(.58, .03, .34)); m, ww, _ = text('fa', 'ANSVAR', '#ffffff'); put('fa', m, '#ffffff', (FX + .82, .32, 2.75), (PI / 2, 0, 0), .11, False)
    elif N == 4:
        put('bb', 'cube', '#ffffff', (FX + .2, .5, 1.95), sc=(1.95, .05, 1.30), shadow=False)
        for i, h in enumerate((.28, .42, .60, .80, .55, .30)): k = ss(t, a + .1 * i, a + .1 * i + .35); put(f'br{i}', 'cube', GRN if i == 3 else '#b9c4d0', (FX - .52 + .29 * i, .44, 1.45 + h * k / 2), sc=(.21, .04, max(.01, h * k)), shadow=False)
        m, ww, _ = text('kr', '45 000 kr', GRN); put('kr', m, GRN, (FX + .35, .43, 2.42), (PI / 2, 0, 0), .19 * pop(t, at('s', 'fyrtiofem') - .1), False); magnus.pose(t, (FX - .92, -.3, 0), .5, mouth='flat', talk=says(t, 's'), rh=(.36, .20, .26 + .03 * w), lh=(-.12, .10, -.42)); dress_magnus(); label('ex2', '45 000 kr: påhittat exempel', 0, -.56, .042, INK, '#ffffff', pop(t, a + .4), layer=5)
    elif N == 5:
        for i, m in enumerate(crew[:4]): m.pose(t + i * .37, (FX - 1.15 + .42 * i, .15 + .25 * (i % 2), 0), PI / 2 * .75, walk=t * 8 + i); hair(f'crh{i}', m, HAIR[i])
        magnus.pose(t, (FX + .75, -.15, 0), PI / 2 * .75, walk=t * 8, mouth='flat', rh=(.10, .22, .30)); dress_magnus(); p = magnus.R; put('fp', 'rod', '#ffffff', p + V((0, 0, -.35)), sc=(.022, .022, 1.15)); put('fg', 'cube', BLU, p + V((-.46, 0, .62)), sc=(.90, .03, .36)); m, ww, _ = text('fa', 'STÖRRE\nPROJEKT', '#ffffff'); put('fa', m, '#ffffff', p + V((-.46, -.03, .62)), (PI / 2, 0, 0), .13, False)
        for i in range(5): put(f'gr{i}', 'cube', '#8fa6c4', (FX + 1.6 - ((t - a) * 1.1 + i * .8) % 4.0, -.9, .012), sc=(.30, .06, .02), shadow=False)
    else:
        put('tb', 'rod', '#b98350', (FX, 0, .92), sc=(.52, .52, .06)); put('tl', 'rod', '#8e9aa8', (FX, 0, 0), sc=(.05, .05, .92)); m = crew[0]; tk = t > a + .2; m.pose(t, (FX + .85, .05, 0), -1.1, talk=tk and t < b - .2, rh=(.10, .32, .02 + .06 * w), lh=(-.05, .36, -.12)); hair('crh0', m, HAIR[0])
        magnus.pose(t, (FX - .85, .05, 0), 1.1, mouth='flat', tilt=.07 * math.sin(t * 4), rh=(.05, .36, -.10), lh=(-.16, .10, -.42)); dress_magnus()
        for i, p in enumerate((magnus.R, m.L)): cup(f'c{i}', p + V((0, -.05, -.02)), t)
def cup(n, p, t):
    put(n, 'rod', '#ffffff', p, sc=(.075, .075, .15)); put(n + 'k', 'rod', '#5a3420', p + V((0, 0, .15)), sc=(.062, .062, .004))
    for i in range(2): k = (t * .8 + i * .5) % 1; put(f'{n}s{i}', 'ball', '#ffffff', p + V((.02 * math.sin(6 * k + i), 0, .20 + .22 * k)), sc=.03 * math.sin(PI * k) + .002, shadow=False)

def answer(t):
    i = sum(t >= x for x in S) - 1; i = max(0, i); n = len(S); c = CHIPS[i]; b = S[i + 1] if i + 1 < n else A['sa']; g = (.24, .36, -.05 + .05 * math.sin(t * 5)) if says(t, 's') else (.12, .40, -.36)
    if i == n - 1: wide(t, S[i]); man(t, rh=g); boss(t, mouth=None, tilt=.10 * math.sin(t * 5), brow=1)
    elif i == 1 and N != 7: flash(t, S[1], b)
    elif N == 7 and i == 2: cam(1, t, S[i]); boss(t, mouth='o', brow=1.6, lean=.10)
    else: cam(-1, t, S[i] if i else A['s'], 3.7, 3.2); man(t, rh=g, look=.72)
    if c: chip(f'ch{i}', c, t, S[i] + .12, b - .18 if i < n - 1 else 1e9)

def steps(t):
    a = A['sa']; camera((HX, -mix(5.9, 5.6, ss(t, a, a + 6)), 1.95), (HX, 0, 1.90)); i = sum(t >= x for x in steg); up = .06 * math.sin(t * 5)
    magnus.pose(t, (HX, 0, 0), .10, talk=says(t, 'sa', 't'), mouth='flat', rh=(.30, .20, .32 + up) if i else (.32, .26, -.10 + up), lh=(-.30, .10, -.25), look=.10); dress_magnus()
    if i: [put(f'fg{j}', 'rod', INK, magnus.R + V((.045 * (j - (i - 1) / 2), 0, .03)), (0, .22 * (j - (i - 1) / 2), 0), (.022, .022, .15)) for j in range(i)]
    label('how', 'Så här gör du!', 0, .80, .105, INK, YEL, pop(t, a + .02), layer=8); s = pop(t, a + .15); hud('bd', ('card', 1.07, .66, .05), INK, 0, .36, s, layer=2); hud('bw', ('card', 1.045, .635, .042), '#ffffff', 0, .36, s, layer=3)
    for j, (r1, r2) in enumerate(ROWS):
        y = .36 + (1 - j) * .20; k = pop(t, steg[j])
        if k: hud(f'nb{j}', ('card', 2, 2, 1), (RED, BLU, GRN)[j], -.425, y, .062 * k, layer=5); hudtext(f'nn{j}', str(j + 1), -.425, y, .085, '#ffffff', k, layer=6); left(f'r1{j}', r1, -.335, y + .043, .098, INK, k, .84); left(f'r2{j}', r2, -.335, y - .045, .098, INK, k, .84)

# ---------- the last question, the punchline and the silence after it ----------
def punch(t):
    a = A['p']; cam(-1, t, a, 3.3, 2.9); k = {1: dict(tilt=.22 * ss(t, a, a + .5), lean=-.08), 2: dict(rh=(.02, .30, .02), lh=(-.02, .32, -.06)), 4: dict(rh=(.24, .34, .02)), 6: dict(rh=(.16, .34, .0))}.get(N, {}); man(t, shades=mix(1.2, 0, ss(t, a, a + .35)) if N == 5 else None, **k)
    if N == 6: cup('pc', magnus.R + V((0, -.05, -.02)), t)
def silence(t):
    a = wait; wide(t, a); poster(); u = ss(t, a + .7, a + .9); s = pop(t, a + .5); bk = dict(mouth='o' if t < hired - .7 else None, brow=1.6); mk = dict(look=mix(.72, .05, u))
    if N == 1:
        mk = dict(tilt=.25, lean=-.10, look=.5)
        for i in range(3): k = ((t - a) * .6 + i * .33) % 1; hudtext(f'z{i}', 'Z', -.24 + .14 * k, .06 + .22 * k, .05 + .05 * k, INK, math.sin(PI * k), layer=6)
    elif N == 2:                                        # she already has the contract out
        k = pop(t, a + .4); p = V((.12, -.42, 1.22)); put('ko', 'cube', '#ffffff', p, (0, 0, 0), (.62 * k, .015, .72 * k)); w = 'AVTAL'; put('avt', text('avt', w, INK)[0], INK, p + V((0, -.02, .22 * k)), (PI / 2, 0, 0), .15 * k, False); bk.update(rh=(.10, .50, .02), lean=.15)
        for i in range(3): put(f'al{i}', 'cube', '#b9c4d0' if i < 2 else RED, p + V((0, -.02, (.04 - .12 * i) * k)), sc=(.44 * k, .01, .03 * k), shadow=False)
    elif N == 4:
        for i in range(12): z = mix(2.4, .79 + .045 * (i // 3), cl((t - a - .4 - .06 * i) / .2)); put(f'mn{i}', 'cube', ('#7cc79a', '#9ad6b2')[i // 3 % 2], ((i % 3 - 1) * .27, -.18, z), (0, 0, .05 * math.sin(i * 3)), (.25, .13, .04)) if t > a + .4 + .06 * i else None
    elif N == 5: k = (t - a - .2) / 1.7; x = mix(-1.9, 1.9, k); z = abs(math.sin(k * PI * 3)) * .55 + .98; [put(f'bo{i}', 'ball', c, (x, -.12, z), (0, k * 9, 0), sc) for i, (c, sc) in enumerate((('#ffffff', .19), (RED, (.194, .194, .06)), (BLU, (.06, .194, .194))))]; mk['shades'] = 0
    elif N == 6: cup('w1', V((-.30, -.2, .775)), t); cup('w2', V((mix(-.30, .30, ss(t, a + .5, a + .9)), -.24, .775)), t)
    elif N == 7:
        x = mix(.75, 0, ss(t, a + .4, a + .8)); put('pl', 'rod', '#ffffff', (x, -.2, .775), sc=(.24, .24, .02)); put('bu', 'ball', '#c9853f', (x, -.2, .84), sc=(.17, .17, .085))
        for i in range(12): v = i * .62; put(f'bs{i}', 'ball', '#7d4a1e', (x + .012 * i * math.cos(v), -.2 - .012 * i * math.sin(v), .925 - .0035 * i), sc=.018)
        for i in range(9): put(f'bp{i}', 'ball', '#ffffff', (x + .12 * math.cos(i * 2.4) * (.4 + i % 3 * .25), -.2 + .12 * math.sin(i * 2.4) * (.4 + i % 3 * .25), .925 - .02 * (i % 3)), sc=.011)
        bk.update(mouth=None, rh=(.05, .52, -.12))
    man(t, **mk); boss(t, **bk)

def frame(t):
    if t < A['h']:                                      # the question, straight in the face
        u = ss(t, 0, 1.6); camera((.25, -mix(2.75, 2.45, u), 1.47), (.98, 0, 1.45)); boss(t, brow=.8 + .5 * math.sin(t * 4), lean=.10 * ss(t, .1, .6), rh=(.22, .38, .02 + .05 * math.sin(t * 6))); label('q', f'INTERVJUFRÅGA {N} AV 7', 0, .80, .058, INK, YEL, 1, layer=8)
    elif t < A['x']: hook(t)
    elif t < gag + .35: other(t)
    elif t < A['s']: reaction(t)
    elif t < A['sa']: answer(t)
    elif t < A['u']: steps(t)
    elif t < A['p']: cam(1, t, A['u']); boss(t, brow=-.8 if N in (2, 4) else 1, lean=.12, rh=(.22, .38, .02 + .05 * math.sin(t * 5)))
    elif t < wait: punch(t)
    elif t < hired: silence(t)
    elif t < be:                                        # hired
        a = hired; camera((0, -mix(6.9, 6.5, ss(t, a, a + 3)), 1.9), (0, -1, 1.45)); sh = .06 * math.sin((t - a) * 13) * (1 - ss(t, be - .7, be - .1)); h = V((0, -1.14, 1.02 + sh))
        magnus.pose(t, (-.56, -1, 0), 1.2, mouth='flat', rh=h + V((-.03, 0, 0))); dress_magnus(); B.boss.pose(t, (.56, -1, 0), -1.2, rh=h + V((.03, 0, 0))); B.dress_boss(); stamp('hired', 'ANSTÄLLD', t, a + .55, .33, .12, GRN)
    else:                                               # Var som Magnus, a question to the viewers, and follow
        a = be; q = A['k']; camera((SX - .1, -mix(5.2, 4.7, ss(t, a, a + 6)), 1.62), (SX - .1, 0, 1.60)); fall = bounce(t, a, a + .55); up = ss(t, a + .6, a + .9); pt = ss(t, follow, follow + .3); ask = ss(t, q, q + .25) * (1 - pt); tk = says(t, 'k', 'folj')
        magnus.pose(t, (SX - .1, 0, 0), 0, mouth='flat' if tk or up < .5 else None, talk=tk, lh=(-.24, mix(.06, .30, ask), mix(-.44, -.12, ask)), rh=(mix(.24, .30, up), mix(mix(.04, .22, up), .42, ask), mix(mix(-.5, .12, up), .0, ask) + .08 * pt * (.6 + .4 * math.sin(t * 9)))); dress_magnus(mix(2.6, 0, fall))
        if up > .5 and ask < .3: put('thumb', 'rod', INK, magnus.R + V((0, 0, .03)), sc=(.032, .032, .15))
        label('big', 'VAR SOM\nMAGNUS.', 0, .56, .15, INK, YEL, pop(t, a + .12, q - .15), layer=6)
        s = pop(t, q + .15, follow - .1)                # a comment field
        if s: hud('kc', ('card', .98, .15, .075), '#ffffff', 0, .33, s, layer=5); n = int(cl((t - q - .4) / 1.3) * 3.99); left('kt', 'Skriv en kommentar...', -.43, .33, .066, '#98a2b0', s, .80); hud('kb', ('card', .008, .075, .003), PINK, -.445, .33, s if (t * 3) % 2 < 1.2 else 0, layer=7)
        s = pop(t, follow + .1)
        if s: d = t > tap; v = 1 - .10 * ss(t, tap - .08, tap) * (1 - ss(t, tap + .05, tap + .2)); label('fo1' if d else 'fo0', 'Följer' if d else 'Följ', 0, .325, .125, '#ffffff', GREY if d else PINK, s * v * (1 if d else 1 + .03 * math.sin(t * 9)), layer=9); u = ss(t, tap - .5, tap - .05); hud('cu', 'arrow', INK, mix(.40, .13, u), mix(-.05, .285, u), .11, layer=13); hud('cw', 'arrow', '#ffffff', mix(.40, .13, u) + .007, mix(-.05, .285, u) - .012, .088, layer=14)
        label('cr', 'Röst: elevenlabs.io', 0, .80, .046, '#ffffff', INK, pop(t, a + .6))
    for i, (a, b, s, fg, bg) in enumerate(CAPS):
        if a <= t < b: label(f'cap{i}', s, 0, .6, .112, fg, bg, .82 + .18 * min(1.15, pop(t, a, d=.22)), layer=8)
def setup():
    build(); O = bpy.data.objects
    for n, c in (('wall', LOOK[0]), ('floor', LOOK[1])): O[n].color = R.rgb(c)

if __name__ == '__main__': make(sys.argv[2], END, frame, setup, {'voice': [a for a, _ in FILES], 'files': [f for _, f in FILES], 'sfx': SFX, 'cuts': {**A, 'gag': gag + .35, 'wait': wait, 'S': S, 'h2': h2, 'follow': follow}}); print(N, round(END, 2)); [print(f'{a:.2f}', repr(s)) for a, _, s, *_ in CAPS] if '-v' in sys.argv else None
