# SPDX-License-Identifier: GPL-3.0-or-later
"""python build_hisaab.py OUT.blend   - long 16:9 Hindi video: how many kW, what it costs, when it pays back (New Delhi).
P[i] is the second at which phrase i of the scene starts (voice_hisaab/timing.json); P[-1] is the end of the speech."""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy
from mathutils import Vector as V
import rig as R
K16 = R.K
import build_india as I
R.K = K16
from build_india import INK, YEL, ORG, GRN, RED, BLU, WOOD, RZ, box, hair, raju, sun, system, windows
from rig import camera, hud, hudtext, label, mix, path, pop, put, screen, ss, static, text, tick
from hisaab_script import S
PI = math.pi; GREY, LG, PAPER = '#5b6678', '#e8edf3', '#ffffff'
LEAD, TAIL, HOLD = .35, .55, 4.5
SC = 0; ids = {}
def nm(*k): return ids.setdefault((SC, *k), f'h{len(ids)}')

# ---------- board helpers (hud coordinates: x -1.78..1.78, y -1..1) ----------
def W(s, size, col=INK, k=''): return text(nm(s, col, k), s, col)[1] * size
def T(s, x, y, size, col=INK, sc=1, al='c', layer=6, k=''):
    """Text; al is l, c or r."""
    if sc <= .001: return
    w = W(s, size, col, k); x += {'l': w / 2, 'c': 0, 'r': -w / 2}[al]; hudtext(nm(s, col, k), s, x, y, size, col, sc, 0, layer)
def L(s, x, y, size, fg, bg, sc=1, layer=8, k=''): label(nm(s, fg, k + 'L'), s, x, y, size, fg, bg, sc, 0, layer)
def bar(k, x0, y0, x1, y1, col, layer=5):
    if x1 - x0 > .001 and y1 - y0 > .001: hud(nm(k), ('card', 1, 1, .001), col, (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0, y1 - y0, 1), 0, layer)
def card(k, x, y, w, h, col=PAPER, sc=1, layer=2, r=.05):
    if sc > .001: hud(nm(k), ('card', w, h, r), col, x, y, sc, 0, layer)
X0, X1, CX = -.52, 1.56, .52
BOARDS = {1, 2, 3, 5, 6, 7, 9, 10, 12, 13}      # scenes set in the studio: the board stays up between two of them
def board(t, src=None):
    s = 1 if SC - 1 in BOARDS else pop(t, -.25); card('bd0', CX, -.075, 2.36, 1.56, INK, s, 1, .07); card('bd', CX, -.075, 2.30, 1.50, PAPER, s, 2, .05)
    if src: T('स्रोत: ' + src, 1.68, -.935, .052, INK, pop(t, .4), 'r')
def arrow(k, x, y, s, col=GREY):
    if s > .02: bar(k + 'l', x - .09 * s, y - .013 * s, x + .04 * s, y + .013 * s, col, 6); hud(nm(k), 'tri', col, x + .065 * s, y, .085 * s, 0, 7)
def rule(k, y, t, t0, x0=X0, x1=X1): bar(k, x0, y - .004, mix(x0, x1, ss(t, t0, t0 + .4)), y + .004, '#b9c3d0')
def money(a, b, y, t, t0, col=INK, size=.095, bold=None):
    """One line of a sum: words on the left, amount on the right."""
    s = pop(t, t0)
    if bold and s: card('m' + a, CX, y, 2.14, size * 1.75, bold, s, 4, .03)
    T(a, X0 + .04, y, size * .86, col, s, 'l'); T(b, X1 - .04, y, size, col, s, 'r', k=a)
def years(s, t, t0, y=-.62, col=GRN):
    q = pop(t, t0) * (1 + .02 * math.sin(max(0, t - t0) * 5)); L(s, CX, y, .135, '#ffffff', col, q, 10); 
def banner(n, s, t, end): R.title(n, s, t, end)

# ---------- set ----------
def build():
    I.build(); box('st.wall', '#ffe9c9', 400, 2.2, 3, 26, .2, 14, shadow=False); box('st.floor', '#c98d52', 400, -3, -.03, 26, 11, .1); box('st.base', '#ffffff', 400, 2.05, .16, 26, .1, .32, shadow=False)
    static('st.pot', 'rod', '#d9603b', (395.75, 1.2, 0), sc=(.26, .26, .45))
    for i, (x, y, z, r) in enumerate(((0, 0, .85, .36), (-.24, 0, .68, .25), (.24, -.05, .7, .26), (.05, 0, 1.2, .24))): static(f'st.lf{i}', 'ball', '#4ea64b', (395.75 + x, 1.2 + y, z), sc=(r, r, r * 1.15))

talking = lambda t, P: any(a <= t < b - .3 for a, b in zip(P, P[1:]))
def studio(t, D, P, pose=None, mood=False):
    k = ss(t, 0, D); camera((400 + mix(-.06, .06, k), -7.0, 1.42), (400, 0, 1.22)); n = sum(t >= p for p in P[:-1]) - 1; q = max(0, t - P[max(n, 0)]); g = math.sin(t * 4) * .04
    poses = (dict(rh=(.46, .10, .20 + g), lh=(-.20, .25, -.18), yaw=.45), dict(rh=(.30, .32, -.02 + g), lh=(-.30, .32, -.02 - g), yaw=.15), dict(rh=(.42, .05, .42 + g), lh=(-.26, .02, -.45), yaw=.4), dict(rh=(.20, .30, .02), lh=(-.34, .1, .30 + g), yaw=.05))
    a = dict(poses[max(n, 0) % 4]); b = poses[max(n - 1, 0) % 4]; e = ss(q, 0, .3) if n > 0 else 1        # ease from one gesture to the next
    for h in ('lh', 'rh'): a[h] = tuple(mix(u, v, e) for u, v in zip(b[h], a[h]))
    a['yaw'] = mix(b['yaw'], a['yaw'], e); a.update(pose or {})
    raju.pose(t, (400 - 2.45, -.2, abs(math.sin(t * 8)) * .10 if mood == 'joy' else 0), talk=talking(t, P), sad=mood == 'sad', tilt=.05 * math.sin(t * 2.1), **a); hair(raju)
def out(t, D, x=2.6, z=0, lights=False, k=.25): u = ss(t, 0, D); camera((x + mix(-k, k, u), -15.2 + z, 5.2), (x, 1, 2.55)); windows(lights)
def house_sun(t, x=-1.5, y=.80): sun(t, x, y, .75)
def pole(a, x=-4.3):
    put('g.p', 'cube', '#8c8478', (x, .4, 2.2 * a), sc=(.15, .15, 4.4 * a)); put('g.a', 'cube', '#8c8478', (x, .4, 4.1 * a), sc=(1.2, .1, .1))
    for i in range(2): put(f'g.i{i}', 'ball', '#ffffff', (x - .5 + i, .4, 4.24 * a), sc=.085)
def panelicon(k, x, y, s, layer=6):
    if s < .02: return
    card(k + 'a', x, y, .20, .15, '#17386b', s, layer, .012)
    for j in range(1, 4): bar(f'{k}v{j}', x + s * (-.10 + .05 * j - .002), y - .072 * s, x + s * (-.10 + .05 * j + .002), y + .072 * s, '#7ea3d8', layer + 1)
    bar(k + 'h', x - .097 * s, y - .002, x + .097 * s, y + .002, '#7ea3d8', layer + 1)
def sunicon(k, x, y, r, t, s=1, moon=False):
    if s < .02: return
    hud(nm(k), ('card', 2, 2, 1), YEL if not moon else '#5a6b9a', x, y, r * s, 0, 7)
    if moon: hud(nm(k + 'm'), ('card', 2, 2, 1), PAPER, x + r * .55 * s, y + r * .3 * s, r * .85 * s, 0, 8)
    else:
        for i in range(8): a = i * PI / 4 + t * .4; hud(nm(k, i), ('card', 1, 1, .1), YEL, x + math.cos(a) * r * 1.5 * s, y + math.sin(a) * r * 1.5 * s, (r * .55 * s, r * .16 * s, 1), a, 7)

# ---------- scenes ----------
def s1(t, D, P):
    out(t, D, 0, .3); house_sun(t, 1.22, .88); hi = P[3] <= t < P[4]
    raju.pose(t, (mix(-6.5, -3.8, ss(t, -.35, 1.2)), -3.6, 0), yaw=PI / 2 if t < 1.15 else .2, walk=t * 9 if t < 1.15 else None, talk=talking(t, P), rh=None if t < 1.15 else (.42, .1, .48 + .12 * math.sin(t * 13)) if hi else (.3, .3, .05 + .05 * math.sin(t * 4)), lh=None if t < 1.15 else (-.25, .25, -.1)); hair(raju)
    for i, (s, c) in enumerate((('कितने kW?', BLU), ('कुल खर्च?', ORG), ('पैसा कब वापस?', GRN))): L(s, (-1.02, .02, 1.05)[i], (.56, .70, .56)[i], .135, '#ffffff', c, pop(t, P[i] + .25, P[3]))
    X, Y = screen(raju.head); L('राजू', X, Y + .17, .085, INK, YEL, pop(t, P[3] + .3, P[4] + .6))
    L('घर के सोलर का पूरा हिसाब', .1, .74, .15, INK, YEL, pop(t, P[4] + .2)); L('नई दिल्ली · दिसंबर 2026 के आँकड़े', .1, .44, .085, '#ffffff', INK, pop(t, P[4] + 1.0))

def s2(t, D, P):
    studio(t, D, P); board(t); out2 = P[2] - .1
    s = pop(t, P[0] + .5, out2)
    if s:
        card('bill', CX, -.07, 1.15, 1.30, LG, s, 3, .03); T('बिजली का बिल', CX, .43 * s - .07 * (1 - s), .11, INK, s)
        for i, w in enumerate((.75, .60, .68)): bar(f'bl{i}', CX - .47 * s, -.07 + (.31 - i * .11) * s, CX + (w - .47) * s, -.07 + (.345 - i * .11) * s, '#b9c3d0')
        q = pop(t, P[1] + .3, out2); card('bu', CX, -.30, 1.0, .30, YEL, q, 5, .03); T('यूनिट (kWh): 500', CX, -.30, .105, INK, q, layer=7)
        T('रकम: ₹3,240', CX, -.07 - .51 * s, .08, GREY, s)
    T('1 यूनिट = 1 kWh', CX, .42, .19, INK, pop(t, P[2] + .2)); q = pop(t, P[3] + .3)
    if q:                                   # heater x clock = one unit
        x, y = -.12, -.12; card('ht', x, y, .50, .42, '#8e9aa8', q, 4, .04)
        for i in range(4): bar(f'hr{i}', x - .19, y + .125 - .083 * i - .012, x + .19 * q, y + .125 - .083 * i + .012, ORG if (t * 6 + i) % 4 > .8 else '#ffb36b', 6)
        T('1,000 वॉट हीटर', x, y - .34, .072, INK, q); T('×', .37, y, .16, INK, pop(t, P[3] + 1.2)); q2 = pop(t, P[3] + 1.4)
        hud(nm('ck'), ('card', 2, 2, 1), INK, .72, y, .21 * q2, 0, 4); hud(nm('ck2'), ('card', 2, 2, 1), PAPER, .72, y, .185 * q2, 0, 5); a = PI / 2 - 2 * PI * ss(t, P[3] + 1.6, P[3] + 3.2)
        if q2 > .3: hud(nm('hd'), ('card', 1, 1, .1), RED, .72 + .075 * math.cos(a), y + .075 * math.sin(a), (.15, .02, 1), a, 7); hud(nm('hd2'), ('card', 1, 1, .1), INK, .72, y + .05, (.10, .026, 1), PI / 2, 6)
        T('1 घंटा', .72, y - .34, .072, INK, q2); T('=', 1.03, y, .16, INK, pop(t, P[3] + 2.6)); L('1 यूनिट', 1.32, y, .10, INK, YEL, pop(t, P[3] + 2.8))

UN = (320, 300, 340, 480, 700, 800, 760, 700, 600, 400, 280, 320); MO = 'ज फ़ मा अ म जू जु अ सि अ न दि'.split()
def s3(t, D, P):
    assert sum(UN) == 6000; studio(t, D, P); board(t); base = -.42
    T('महीने की यूनिट (उदाहरण)', X0, .55, .075, GREY, pop(t, .1), 'l')
    for i, u in enumerate(UN):
        x = X0 + .08 + i * .174; h = .80 * u / 800 * ss(t, .3 + i * .07, .8 + i * .07); hot = 4 <= i <= 8 and P[1] <= t < P[2]
        bar(f'b{i}{hot}', x - .06, base, x + .06, base + h, RED if hot else BLU); T(MO[i], x, base - .07, .066, GREY, pop(t, .3 + i * .05), k=str(i))
        if h > .3 or t > 2: T(str(u), x, base + h + .04, .058, INK, pop(t, .8 + i * .07), k=str(i))
    L('AC का असर', .72, .53, .07, '#ffffff', RED, pop(t, P[1] + .3, P[2]))
    y = base + .80 * 500 / 800; bar('avg', X0, y - .006, mix(X0, X1, ss(t, P[4], P[4] + .6)), y + .006, ORG, 7)
    s = pop(t, P[2] + .8, P[3]); T('12 महीने जोड़िए  ÷  12', CX, -.68, .12, INK, s)
    T('6,000 ÷ 12 = 500 यूनिट/महीना', CX, -.68, .12, GRN, pop(t, P[4] + .4)); T('साल भर: 6,000 यूनिट', CX, -.68, .12, INK, pop(t, P[3] + .3, P[4] + .2))

def s4(t, D, P):
    studio(t, D, P); board(t, 'BSES राजधानी, रूफ़टॉप सोलर FAQ'); s = pop(t, P[1] + .3); q = pop(t, .1, P[1] + .1)
    T('500 यूनिट/महीना', CX, .16, .15, INK, q); T('= कितने kW?', CX, -.16, .21, BLU, q)
    sunicon('su', -.30, .42, .085, t, s); panelicon('pa', .05, .40, s * 1.35); T('1 kW', .05, .22, .09, INK, s); T('= 100–120 यूनिट/महीना', .28, .40, .105, INK, pop(t, P[1] + 2.5), 'l')
    L('हम 100 मानेंगे', 1.15, .22, .07, INK, YEL, pop(t, P[2] + .2)); q = pop(t, P[3] + .5)
    card('fm', CX, -.06, 2.06, .28, INK, q, 4, .04); T('महीने की यूनिट ÷ 100 = kW', CX, -.06, .125, '#ffffff', q, layer=6)
    for i, (u, k, p) in enumerate((('300 यूनिट', 3, P[4]), ('500 यूनिट', 5, P[5]))):
        y = -.36 - i * .27; T(u, X0 + .02, y, .10, INK, pop(t, p + .1), 'l'); arrow(f'ar{i}', .20, y, pop(t, p + .5))
        for j in range(k): panelicon(f'r{i}{j}', .43 + j * .165, y, .72 * pop(t, p + .7 + j * .1))
        T(f'{k} kW', X1, y, .13, GRN, pop(t, p + 1.0), 'r')

def s5(t, D, P):
    k = ss(t, 0, D); camera((mix(-.5, .5, k), -8.6, 10.6), (0, 2.1, RZ - .1)); windows(False)
    raju.pose(t, (-1.55, 3.2, RZ + .04), yaw=.4, talk=talking(t, P), rh=(.42, .2, .1 + .06 * math.sin(t * 4)), lh=(-.25, .2, -.2)); hair(raju)
    for i in range(5):                      # five 1 kW patches
        s = pop(t, P[1] + .4 if i == 0 else P[3] + .3 + .25 * i)
        if s: x, y = ((-1.75, .95), (-.58, .95), (.59, .95), (1.76, .95), (-.58, 2.2))[i]; put(f'pt{i}', 'cube', YEL if i % 2 == 0 else '#ffd968', (x, y, RZ + .06), sc=(1.1 * s, 1.15 * s, .04), shadow=False); T('1 kW', *screen((x, y, RZ + .09)), .085, INK, s, layer=3, k=str(i))
    s = pop(t, P[2])
    if s: put('shd', 'rod', '#8f887c', (1.75, 3.5, RZ + .045), sc=(.62 * s, .85 * s, .01), shadow=False); X, Y = screen((1.75, 3.5, RZ + .05)); L('छाया वाली जगह नहीं', X + .40, Y + .02, .07, '#ffffff', RED, s); tick(nm('no'), X, Y - .02, .06, s, ok=False)
    L('1 kW = 70–80 वर्ग फुट', .0, -.50, .14, '#ffffff', INK, pop(t, P[1] + 1.2, P[3])); L('5 kW ≈ 400 वर्ग फुट', .0, -.50, .17, INK, YEL, pop(t, P[3] + .6)); T('स्रोत: BSES राजधानी, रूफ़टॉप सोलर FAQ', 1.68, -.935, .052, '#ffffff', pop(t, .5), 'r')

def s6(t, D, P):
    studio(t, D, P); board(t, 'दिल्ली सोलर पोर्टल (कुल खर्च); बँटवारा अनुमान है')
    q = pop(t, .1, P[1] + 1.0); T('5 kW का कुल खर्च?', CX, .12, .19, INK, q)
    for i in range(5): panelicon(f'in{i}', CX + (i - 2) * .30, -.24, 1.3 * q * pop(t, .3 + i * .12))
    T('5 kW × ₹60,000', X0 + .04, .53, .115, INK, pop(t, P[1] + 1.2), 'l'); T('= ₹3,00,000', X1 - .04, .53, .135, RED, pop(t, P[2] + .8), 'r'); rule('r', .42, t, P[2] + 1)
    for i, (n, v, c, p) in enumerate((('पैनल', 135, BLU, 3), ('इन्वर्टर', 30, ORG, 4), ('स्ट्रक्चर', 30, '#8794a3', 5), ('वायरिंग, अर्थिंग', 15, '#6a5acd', 6), ('मज़दूरी, मीटर,\nमुनाफ़ा, GST', 90, GRN, 7))):
        y = .29 - i * .19 - (i == 4) * .02; s = pop(t, P[p] + .2); T(n, X0 + .04, y, .078 if i < 4 else .062, INK, s, 'l'); bar(f'br{i}', .22, y - .055, .22 + .0060 * v * ss(t, P[p] + .2, P[p] + .9), y + .055, c); T(f'₹{"1,35,000" if v == 135 else str(v) + ",000"}', X1 - .02, y, .08, INK, s, 'r', k=str(i))
    L('बँटवारा सिर्फ़ अंदाज़ा · 3 कोटेशन लीजिए', CX, -.71, .085, INK, YEL, pop(t, P[8] + .3))

def s7(t, D, P):
    studio(t, D, P); board(t, 'दिल्ली सौर ऊर्जा नीति 2023, दूसरा संशोधन (सितंबर 2026)')
    money('कुल खर्च (5 kW)', '₹3,00,000', .50, t, P[0] + .3); money('− केंद्र: पीएम सूर्य घर', '₹78,000 तक', .28, t, P[1] + .6, GRN); money('− दिल्ली सरकार', '₹78,000 तक', .08, t, P[2] + .6, GRN)
    s = pop(t, P[3] + .3); L('कुल सब्सिडी ₹1,56,000', CX, -.13, .08, '#ffffff', GRN, s); rule('r', -.27, t, P[4]); money('आपकी जेब से', '₹1,44,000', -.41, t, P[4] + 1.6, INK, .125, YEL)
    L('3 kW के बाद सब्सिडी नहीं बढ़ती', CX, -.69, .085, '#ffffff', RED, pop(t, P[5] + .6))

def s8(t, D, P):
    a = P[4] - .15; studio(t, D, P, dict(rh=(.34, 0, .55), lh=(-.34, 0, .55)) if t > P[6] else None, 'joy' if t > P[6] else False); board(t, 'दिल्ली पावर विभाग का बिल उदाहरण (4 kW लोड); बाकी गणना हमारी')
    q = pop(t, .1, P[1] + .1); T('100%', CX, .10, .36, GRN, q); T('बिजली घर में ही खर्च', CX, -.24, .13, INK, q)
    s = pop(t, P[1] + .3, a); q = pop(t, P[3] + 1.0, a)
    T('500 यूनिट का बिल', .0, .50, .08, GREY, s); T('₹3,240', .0, .31, .20, RED, s); T('5 kW के बाद', 1.05, .50, .08, GREY, q); T('₹275', 1.05, .31, .20, GRN, q); arrow('ar', .55, .31, q * 1.3, INK)
    q = pop(t, P[2] + .2, a)
    if q:                                   # day credit cancels night use
        for i, x in enumerate((.0, 1.05)):
            card(f'dn{i}', x, -.30, .92, .62, LG, q, 3, .04); sunicon(f'si{i}', x - .28, -.17, .07, t, q, bool(i))
            T(('दिन', 'रात')[i], x + .06, -.17, .085, INK, q); T(('ग्रिड को +', 'ग्रिड से −')[i], x, -.42, .092, (GRN, RED)[i], pop(t, P[2] + (.9, 1.9)[i], a))
        T('=', .525, -.30, .15, INK, pop(t, P[2] + 2.6, a)); L('नेट मीटर: हिसाब बराबर', CX, -.72, .08, '#ffffff', BLU, pop(t, P[2] + 2.8, a))
    if t > a:
        money('जेब से लगे', '₹1,44,000', .46, t, P[4], INK, .12); money('साल की बचत', '₹35,500', .20, t, P[4] + .5, GRN, .12); rule('r', .04, t, P[5]); T('₹1,44,000 ÷ ₹35,500', CX, -.13, .13, INK, pop(t, P[5] + .4)); years('करीब 4 साल में पैसा वापस', t, P[6] + .1, -.50)

def s9(t, D, P):
    out(t, D, 2.6, 0, True); system(); house_sun(t, .12, .90); pole(1); a, b = V((-2.6, .4, 4.6)), V((-3.8, .4, 4.22)); m = (a + b) / 2 - V((0, 0, .15)); path('gw', [a, m, b], .035, INK)
    if t > P[3]:
        for i in range(5): q = (t * .6 + i / 5) % 1; put(f'gd{i}', 'ball', YEL, (a.lerp(m, q * 2) if q < .5 else m.lerp(b, q * 2 - 1)) - V((0, .08, 0)), sc=.11, shadow=False)
    raju.pose(t, (-.1, -3.3, 0), yaw=.35, talk=talking(t, P), rh=(.42, .1, .22 + .05 * math.sin(t * 4)), lh=(-.25, .22, -.12)); hair(raju)
    card('c0', .98, -.08, 1.40, 1.56, INK, pop(t, 0), 1, .06); card('c', .98, -.08, 1.34, 1.50, PAPER, pop(t, 0), 2, .05); x0, x1 = .37, 1.59
    q = pop(t, .2, P[1] + .1); T('50% घर', .98, .16, .20, GRN, q); T('+', .98, -.06, .14, GREY, q); T('50% ग्रिड', .98, -.28, .20, ORG, pop(t, 1.0, P[1] + .1))
    s = pop(t, P[1] + .3); T('10 kW सिस्टम', .98, .52, .115, INK, s); T('1,000 यूनिट/महीना', .98, .34, .085, BLU, pop(t, P[2] + .3)); q = ss(t, P[3], P[3] + .8)
    bar('h', x0, .10, mix(x0, .98, q), .24, GRN); bar('g', mix(x1, .98, ss(t, P[3] + .8, P[3] + 1.6)), .10, x1, .24, ORG); T('500 घर', .675, .17, .07, '#ffffff', pop(t, P[3] + .4)); T('500 ग्रिड', 1.285, .17, .07, '#ffffff', pop(t, P[3] + 1.2))
    for i, (u, v, p, c) in enumerate((('खर्च', '₹5,50,000', 4, INK), ('− सब्सिडी', '₹1,56,000', 5, GRN))): s = pop(t, P[p] + .3); T(u, x0, -.08 - .19 * i, .085, c, s, 'l'); T(v, x1, -.08 - .19 * i, .095, c, s, 'r')
    s = pop(t, P[6] + .4); card('y', .98, -.55, 1.26, .36, YEL, s, 4, .04); T('आपकी जेब से', .98, -.45, .07, INK, s); T('₹3,94,000', .98, -.60, .14, INK, s); T('स्रोत: दिल्ली सोलर पोर्टल: 6–10 kW, ₹55,000 प्रति kW', 1.68, -.935, .052, '#ffffff', pop(t, P[4]), 'r')
    pl = screen((-4.3, .4, 4.9)); L('ग्रिड', pl[0], pl[1] + .03, .075, '#ffffff', ORG, pop(t, P[3] + 1.0))

def s10(t, D, P):
    w = t > P[5]; studio(t, D, P, mood='sad' if w else False); board(t, 'दिल्ली सौर ऊर्जा नीति 2023, दूसरा संशोधन; गणना हमारी')
    T('ग्रिड को बेची यूनिट: भुगतान साल के अंत में', CX, .56, .075, GREY, pop(t, P[0] + .5)); L('APPC रेट: ₹6.50/यूनिट (नीति का उदाहरण)', CX, .40, .078, '#ffffff', BLU, pop(t, P[1] + .5))
    money('6,000 यूनिट × ₹6.50', '₹39,000', .22, t, P[2] + .5, ORG); money('+ बिल की बचत', '₹35,500', .07, t, P[3] + .3, GRN); rule('r', -.025, t, P[3] + 1); money('साल का फ़ायदा', '₹74,500', -.12, t, P[3] + 1.6, INK, .11)
    T('₹3,94,000 ÷ ₹74,500', CX, -.275, .085, GREY, pop(t, P[4] - .2)); q = pop(t, P[4] + .2); L('करीब सवा 5 साल', CX, -.445, .115, '#ffffff', GRN, q); L('रेट ₹3 हुआ तो 7 साल से ज़्यादा', CX, -.69, .08, '#ffffff', RED, pop(t, P[5] + 1.6))

def s11(t, D, P):
    c = P[7] - .15; studio(t, D, P, dict(rh=(.34, 0, .55), lh=(-.34, 0, .55)) if P[6] < t < c else None, 'joy' if P[6] < t < c else False); board(t, 'दिल्ली सोलर पोर्टल, DERC टैरिफ़; गणना हमारी')
    T('सबसे अच्छा सौदा?', CX, -.05, .20, INK, pop(t, .1, P[1] + .1))
    if t < c + .3:
        T('सिर्फ़ 3 kW?', CX, .53, .15, INK, pop(t, P[1] + .3, c)); g = 1 if t < c else 0
        if g: money('खर्च', '₹1,80,000', .29, t, P[2] + .2); money('− सब्सिडी', '₹1,56,000', .11, t, P[3] + .2, GRN); money('जेब से', '₹24,000', -.10, t, P[4] + .2, INK, .125, YEL); money('साल की बचत', '₹25,700', -.33, t, P[5] + .4, GRN)
        s = pop(t, P[6] + .2, c) * (1 + .02 * math.sin(t * 5)); L('1 साल के अंदर पैसा वापस!', CX, -.61, .135, '#ffffff', GRN, s, 10)
    else:                                   # solar removes the dearest units first
        T('500 यूनिट का बिल: सोलर ऊपर से काटता है', CX, .54, .075, GREY, pop(t, c + .2)); b0, H = -.68, 1.08; cut = ss(t, P[8] + .4, P[8] + 2.2) * 300
        for i, (lo, hi, r, col) in enumerate(((0, 200, '₹3.00', '#8fc7a4'), (200, 400, '₹4.50', '#ffb36b'), (400, 500, '₹6.50', RED))):
            s = pop(t, c + .4 + .3 * i); top = min(hi, 500 - cut)
            if s: bar(f'gh{i}', -.30, b0 + H * lo / 500 + .006, .40, b0 + H * hi / 500 - .006, LG, 4); bar(f'sl{i}', -.30, b0 + H * lo / 500 + .006, .40, b0 + H * top / 500 - .006, col, 5); T(r, .05, b0 + H * (lo + hi) / 1000, .085, INK, s, layer=7); T(('0–200', '201–400', '401–500')[i], .46, b0 + H * (lo + hi) / 1000, .065, GREY, s, 'l')
        s = pop(t, c + .4); L('सब्सिडी 3 kW\nपर पूरी', 1.22, .20, .078, '#ffffff', GRN, s); s = pop(t, P[8] + .5); L('महँगी यूनिट\nपहले कटीं', 1.22, -.16, .085, '#ffffff', RED, s); T('टैक्स, सरचार्ज अलग', 1.22, -.66, .05, GREY, s)

def s12(t, D, P):
    out(t, D, 2.6, .5, True); system(); house_sun(t, .12, .90); hop = abs(math.sin(t * 7)) * .2 if t > P[1] + 2 and t < P[2] else 0
    raju.pose(t, (-.1, -3.3, hop), yaw=.2, talk=talking(t, P), rh=(.36, .05, .5) if hop else (.42, .1, .2), lh=(-.36, .05, .5) if hop else (-.25, .2, -.1)); hair(raju)
    card('c0', .98, -.06, 1.40, 1.36, INK, pop(t, 0), 1, .06); card('c', .98, -.06, 1.34, 1.30, PAPER, pop(t, 0), 2, .05); s = pop(t, P[0] + .4)
    T('औसत खपत', .98, .44, .08, GREY, s); T('400 यूनिट/महीना तक', .98, .28, .11, INK, pop(t, P[0] + 1.2)); T('(वित्त वर्ष 2025-26)', .98, .14, .06, GREY, pop(t, P[0] + 1.2)); q = pop(t, P[1] + 1.4)
    card('y', .98, -.13, 1.26, .34, GRN, q, 4, .04); T('3 kW तक मुफ़्त*', .98, -.13, .145, '#ffffff', q, layer=7); s = pop(t, P[2] + .2); T('*शर्तें लागू: तकनीकी जाँच, पहले सब्सिडी\nन ली हो, पहले आओ पहले पाओ', .98, -.41, .052, INK, s); T('solar.delhi.gov.in', .98, -.60, .08, BLU, s)
    T('स्रोत: दिल्ली सौर ऊर्जा नीति 2023, दूसरा संशोधन (सितंबर 2026)', 1.68, -.935, .052, '#ffffff', pop(t, .5), 'r')

def s13(t, D, P):
    studio(t, D, P, mood='sad'); board(t, 'BSES FAQ; दिल्ली सौर ऊर्जा नीति 2023, दूसरा संशोधन; गणना हमारी'); T('कड़वी सच्चाई', CX, .53, .14, RED, pop(t, .1))
    for i, (a, b) in enumerate((('दिल्ली सब्सिडी न मिली तो', '5 kW: सवा 6 साल'), ('सफ़ाई और मरम्मत', 'खर्च अलग'), ('इन्वर्टर बदलना', '10–12 साल में'), ('पीएम सूर्य घर योजना', '31 मार्च 2027 तक'))):
        y = .29 - i * .245; s = pop(t, P[i + 1] + .2); card(f'k{i}', CX, y, 2.14, .205, LG, s, 3, .03); T(a, X0 + .04, y, .078, INK, s, 'l'); T(b, X1 - .04, y, .088, RED, pop(t, P[i + 1] + .8), 'r')
    # upkeep makes every break-even a little longer
    T('इसलिए असली समय थोड़ा ज़्यादा मानिए', CX, -.71, .07, GREY, pop(t, P[4] + 1.5))

def s14(t, D, P):
    studio(t, D, P); board(t, 'गणना हमारी: 500 यूनिट/महीना, 4 kW लोड, दोनों सब्सिडी सहित'); s = pop(t, P[0] + .2); card('fm', CX, .48, 2.06, .26, INK, s, 4, .04); T('महीने की यूनिट ÷ 100 = kW', CX, .48, .115, '#ffffff', s, layer=6)
    T('पैसा वापस आने का समय', X0 + .02, .24, .07, GREY, pop(t, P[2]), 'l')
    for i, (a, b, y_, c, n) in enumerate((('3 kW', 'सब घर में', .93, GRN, '1 साल से कम'), ('5 kW', 'सब घर में', 4.05, BLU, 'करीब 4 साल'), ('10 kW', 'आधी ग्रिड को', 5.29, ORG, 'करीब सवा 5 साल'))):
        y = .05 - i * .24; p = P[2 + i]; s = pop(t, p + .1); T(a, X0 + .02, y + .04, .125, INK, s, 'l'); T(b, X0 + .02, y - .07, .058, GREY, s, 'l', k=str(i)); bar(f'yb{i}', -.02, y - .06, -.02 + .165 * y_ * ss(t, p + .2, p + 1.1), y + .06, c); T(n, -.02 + .165 * y_ + .05, y, .075, INK, pop(t, p + .9), 'l')
    L('अनुमान है · अपना हिसाब ज़रूर लगाइए', CX, -.70, .08, INK, YEL, pop(t, P[5] + .4))

def s15(t, D, P):
    out(t, D, 0, .3, True); system(); house_sun(t, 1.22, .88); e = P[2]; hop = abs(math.sin(t * 6)) * .18 if P[3] - .5 < t < P[3] + 2 else 0
    raju.pose(t, (-3.8, -3.6, hop), yaw=.25, talk=talking(t, P), rh=(.4, .05, .45 + .08 * math.sin(t * 9)), lh=(-.3, .2, 0)); hair(raju)
    L('आपकी यूनिट कितनी?', .35, .72, .15, INK, YEL, pop(t, P[0] + .3, e)); L('कमेंट में लिखिए', .35, .47, .11, '#ffffff', BLU, pop(t, P[1] + .1, e)); s = pop(t, e + .5)
    if s: card('ch', .45, .70, 1.75, .30, PAPER, s, 4, .07); card('chi', -.24, .70, .26, .18, RED, s, 5, .05); hud(nm('tri'), 'tri', PAPER, -.235, .70, .085 * s, 0, 6); T('InfoCapsule4U', .55, .70, .17, INK, s)
    c = P[3] - 1.2; press = 1 - .1 * ss(t, c + .6, c + .7) * (1 - ss(t, c + .75, c + .9)); s = pop(t, e + 1.5) * press; L('सब्सक्राइब करें', .45, .36, .15, '#ffffff', RED, s); k = ss(t, c - .2, c + .5)
    if c - .3 < t < c + 2: hud('cu0', 'arrow', '#ffffff', mix(1.3, .62, k), mix(-.4, .33, k), .19 * press, layer=14); hud('cu1', 'arrow', INK, mix(1.3, .62, k) - .011, mix(-.4, .33, k) + .018, .222 * press, layer=13)
    T('आवाज़: Sarvam AI', 1.68, -.85, .05, '#ffffff', pop(t, e + .5), 'r')
    tick(nm('ok'), 1.08, .46, .07, pop(t, c + .85), layer=12); T('यह जानकारी है, वित्तीय सलाह नहीं। नियम और रेट बदल सकते हैं।', 1.68, -.93, .05, '#ffffff', pop(t, e + .5), 'r')

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15]
STEPS = {1: 'यूनिट देखिए', 2: 'औसत निकालिए', 3: 'कितने kW?', 4: 'छत नापिए', 5: 'कुल खर्च', 6: 'सब्सिडी', 7: 'केस 1: 100% घर में', 8: 'केस 2: 50% ग्रिड को', 9: 'केस 2: कमाई', 10: 'सबसे अच्छा सौदा?'}
def sfx(P):   # (scene, phrase, delay, sound)
    q = [(0, 0, .25, 'pop'), (0, 1, .25, 'pop'), (0, 2, .25, 'pop'), (0, 4, .2, 'ding'), (1, 1, .3, 'pop'), (1, 2, .2, 'pop'), (1, 3, 2.8, 'ding'), (2, 1, .3, 'pop'), (2, 4, .4, 'ding'), (3, 1, .3, 'pop'), (3, 2, .2, 'pop'), (3, 3, .5, 'whoosh'), (3, 4, 1, 'pop'), (3, 5, 1, 'pop'), (4, 1, .4, 'thud'), (4, 2, 0, 'pop'), (4, 3, .6, 'ding'),
         (5, 2, .8, 'pop'), (5, 8, .3, 'ding'), (6, 1, .6, 'pop'), (6, 2, .6, 'pop'), (6, 4, 1.6, 'ding'), (6, 5, .6, 'thud'), (7, 1, .3, 'pop'), (7, 2, .2, 'whoosh'), (7, 3, 1, 'pop'), (7, 6, .1, 'ding'), (8, 1, .3, 'pop'), (8, 3, .1, 'whoosh'), (8, 6, .4, 'thud'), (9, 1, .5, 'pop'), (9, 2, .5, 'pop'), (9, 4, .2, 'ding'), (9, 5, 1.6, 'thud'),
         (10, 1, .3, 'whoosh'), (10, 4, .2, 'pop'), (10, 6, .2, 'ding'), (10, 8, .4, 'whoosh'), (11, 0, 1.2, 'pop'), (11, 1, 1.4, 'ding'), (12, 1, .2, 'thud'), (12, 2, .2, 'thud'), (12, 3, .2, 'thud'), (12, 4, .2, 'thud'), (13, 2, .2, 'pop'), (13, 3, .2, 'pop'), (13, 4, .2, 'pop'), (13, 5, .4, 'ding'), (14, 0, .3, 'pop'), (14, 2, .5, 'whoosh'), (14, 3, -.6, 'click'), (14, 3, -.35, 'ding')]
    return q + [(5, i, .2, 'pop') for i in (3, 4, 5, 6, 7)]

def timing():
    f = os.path.join(HERE, 'voice_hisaab', 'timing.json')
    if os.path.exists(f): return json.load(open(f))
    out = []                                # no voice yet: guess from the length of the text
    for s in S:
        x = 0; P = []
        for a, _ in s: P.append(round(x, 3)); x += len(a) / 13.5 + .35
        out.append(P + [round(x - .35, 3)])
    return out

if __name__ == '__main__':
    only = [int(x) - 1 for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else None      # preview: a few scenes
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    R.FONT = bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'); R.SHAPED_FONT = os.path.join(HERE, 'fonts', 'Mukta-ExtraBold.ttf')
    cam = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')); sc.collection.objects.link(cam); cam.data.lens = 35; cam.data.sensor_width = 36; cam.data.clip_start = .1; cam.data.clip_end = 300; sc.camera = cam
    build(); TM = timing(); n = 0; starts = []; cues = []; subs = []
    for i, (fn, P) in enumerate(zip(SCENES, TM)):
        SC = i; assert len(P) == len(S[i]) + 1; end = P[-1] + (HOLD if i == len(SCENES) - 1 else TAIL); fr = round((LEAD + end) * R.FPS); st = n / R.FPS + LEAD; starts.append(st); sc.timeline_markers.new(f'scene {i + 1}', frame=n + 1)
        cues += [(st + P[p] + d, k, 1.95) for a, p, d, k in sfx(P) if a == i]
        for j, (a, c) in enumerate(S[i]): subs.append((st + P[j], st + P[j + 1] - (.05 if j < len(S[i]) - 1 else 0), c or a))
        if not only or i in only:
            for k in range(fr):
                R.frame = n + k + 1; t = k / R.FPS - LEAD; fn(t, end, P)
                if i in STEPS: R.title(i, STEPS[i], t, end)
        n += fr
    R.bake(n); sc.frame_start, sc.frame_end = 1, n
    r = sc.render; r.engine = 'BLENDER_WORKBENCH'; r.fps = R.FPS; r.resolution_x, r.resolution_y = 1920, 1080
    E = 1.15; sc.world = bpy.data.worlds.new('sky'); sc.world.color = [c / 2 ** E for c in R.rgb('#aee0ff')[:3]]; sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = E
    s = sc.display.shading; s.light = 'STUDIO'; s.color_type = 'OBJECT'; s.background_type = 'WORLD'; s.show_shadows = True; s.shadow_intensity = .3; s.show_cavity = False; s.show_object_outline = False; s.show_specular_highlight = False
    sc.display.light_direction = (-.45, .45, .77); sc.display.render_aa = '5'
    o = os.path.splitext(os.path.abspath(sys.argv[1]))[0]; bpy.ops.wm.save_as_mainfile(filepath=o + '.blend', compress=True)
    json.dump({'frames': n, 'fps': R.FPS, 'starts': starts, 'phrases': TM, 'voice': 'voice_hisaab', 'sfx': cues}, open(o + '.json', 'w'))
    f = lambda t: '%02d:%02d:%02d,%03d' % (t // 3600, t // 60 % 60, t % 60, int(t % 1 * 1000)); open(o + '.srt', 'w', encoding='utf-8').write('\n'.join(f'{i + 1}\n{f(a)} --> {f(b)}\n{x}\n' for i, (a, b, x) in enumerate(subs)))
    print('frames', n, 'seconds', n / R.FPS, 'objects', len(bpy.data.objects))
