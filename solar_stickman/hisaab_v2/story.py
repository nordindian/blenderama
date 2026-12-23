# SPDX-License-Identifier: GPL-3.0-or-later
"""The 16 scenes. sN(P, D) prepares a scene and returns (function drawing it at second t, sound cues).
P[i] is the second at which line i of the narration starts, P[-1] the end of the speech, D the end of the scene.
All amounts come from finance.py, so words, labels and model cannot drift apart unnoticed (build.py runs its checks)."""
import finance as F
from world import *
from raju import raju
F.check(); C3, C5, C10 = F.case(3), F.case(5), F.case(10); X = dict
LEADS = {1: .65}; TAILS = {1: .8, 3: .35, 4: .9, 5: .6, 6: .5, 7: .5, 9: .8, 11: .6, 12: .6, 13: .9, 14: .5, 15: .9, 16: HOLD}; SKY = {8: '#cfe4f3', 7: '#cfe4f3'}
H3 = home(3); H5 = home(5, '#dcebf7', '#2f6fb5'); H10 = home(10, '#eadff5', '#7a5cc0'); PLAIN = home(None)
def note(s, t, t0=0, t1=1e9, y=-.915): tag(s, 0, y, .058, WHT, INK, pop(t, t0, t1), 6)
def sit(t, D, *k): return [(0 if a is None else a, d, c) for a, d, c in k]

def s1(P, D):
    street(0); a = P[1]; r = a + 1.62
    LOW = (.13, .40, -.34); raju.play([(0, 0, X(x=-.55, y=-7.3, lh=(-.13, .40, -.34), rh=LOW, nod=.18, gaze=(0, -.7), mouth='smile')), (-.5, .2, X(brow=.5)), (.02, .3, X(eye=1.5, brow=1.5, mouth='o', lean=-.14, shrug=.9, nod=.05, shake=1, crouch=.12)), (r - .5, .2, X(nod=.1)),
               (r, .5, X(y=-6.6, lean=-.52, keep=True, mouth='wavy', rh='flail', lh=(-.40, .30, -.16), eye=1.6, crouch=.2)), (r + .55, .35, X(lean=.30, side=.12, rh=(.55, .2, .1), crouch=.25)), (r + .95, .45, X(lean=0, side=0, crouch=0, shrug=.3, rh='rest', eye=1.25, brow=1, worry=.9, shake=.5, mouth='sad'))])
    def f(t):
        shots(t, D, (-1, (1.6, -19.5, 3.6), (0, -4, 2.5), (.35, -11.7, 1.7), (-.40, -7, 1.22), 1.15), (a - .22, (1.1, -6.2, 1.95), (-.5, -7.6, 1.15), (.10, -7.22, 1.52), (-.50, -7.74, 1.285), .42), (r - .06, (.4, -11.9, 1.6), (-.4, -7, 1.2), (.1, -11.2, 1.5), (-.4, -7, 1.18)))
        raju.pose(t); u = cl((t + .65) / .55); m = raju.L.lerp(raju.R, .5) if t < r else raju.L; near = a - .22 < t < r - .06; q = Quaternion((0, 0, 1), PI - .80 * near) @ Quaternion((1, 0, 0), math.radians(66 if t < r else 80)); home_ = m + V((.03, -.02, .34)) if near else m + V((0, -.02, .13)) if t < r else m + V((-.13, -.05, .10)); w = 1 - ss(u, 0, 1)
        loc = home_ + V((1.9 * w, -.4 * w, 1.5 * w + .15 * math.sin(u * 9) * w)); q = Quaternion((0, 1, 0), 3.5 * w) @ q; bill('b', loc, q, .74 * (pulse(t, a + .2, .10) if near else 1))
        if not near: b = q @ Quaternion((0, 1, 0), PI); put('bk', 'cube', BLU, loc + b @ V((0, .255, .012)), b, (.46, .11, .01)); text3('bk', 'बिजली बिल', WHT, loc + b @ V((0, .255, .022)), b, .063); text3('bk', '₹₹₹', RED, loc + b @ V((0, -.02, .015)), b, .12)
        if not near: skysun(t, 1.50, .80, .35)
        if t > r: tag('₹3,240', .95, .52, .20, WHT, RED, pop(t, r + .05) * (1 + .02 * math.sin(t * 9)))
    return f, [(-.6, 'paper'), (.02, 'boing'), (a - .22, 'whoosh'), (a + .2, 'thud'), (r, 'slip'), (r + .95, 'pop')]

def pair(t, up=lambda i: 1.0):
    for i, (k, x) in enumerate(((H3, -2.15), (H5, 2.15))):
        u = up(i)
        if u > .01: k.put(f'h{i}', (x, .5, -2.3 * (1 - u)), 0, .37)
def s2(P, D):
    plaza(0); b = P[1]; T0 = (.05, .32)
    raju.play([(0, 0, X(y=-1.0, lh='rest', rh='rest', brow=.4, mouth='flat')), (.15, .4, X(lh='open', rh='open', look=.0, brow=.8, mouth='smile')), (b - .1, .4, X(look=-.75, twist=-.2, gaze=(-.8, .1), lh=(-.50, .24, .12), rh='rest', mouth='flat')), (b + 1.3, .4, X(look=.75, twist=.2, gaze=(.8, .1), rh='scratch', lh='hip', tilt=.12, worry=.6, side=.06))])
    def f(t):
        shots(t, D, (-1, (0, -9.6, 2.9), (0, 0, 1.1), (0, -7.9, 2.35), (0, 0, 1.12))); pair(t, lambda i: bounce_up(t, T0[i])); raju.pose(t)
        for i, x in enumerate((-2.15, 2.15)):
            puff(f'pf{i}', (x, -.1, 0), t, T0[i] + .28); X_, Y = at((x, 0, 2.05)); s = pop(t, (b + .25, b + 1.35)[i]); tag(('3 kW', '5 kW')[i], X_, .60, .16, WHT, BLU, s * pulse(t, (b + .25, b + 1.35)[i] + .3))
        T('?', *at(raju.head + V((0, 0, .62))), .30, YEL, pop(t, b + 1.7) * (1 + .06 * math.sin(t * 8)), k='q')
    return f, [(.05, 'rise'), (.32, 'rise'), (b + .25, 'pop'), (b + 1.35, 'pop'), (b + 1.75, 'boing')]
def bounce_up(t, t0): u = cl((t - t0) / .55); return 1 - (1 - u) ** 3 + .10 * math.sin(PI * cl((u - .45) / .55)) if u < 1 else 1.

def s3(P, D):
    plaza(0); a, b, c = P[1], P[2], P[3]; big = a + .75
    raju.play([(0, 0, X(y=-1.0, look=.75, twist=.2, gaze=(.8, .1), rh='scratch', lh='hip', tilt=.12, worry=.6, side=.06, mouth='flat')), (.05, .35, X(look=0, twist=0, tilt=0, side=0, gaze=(0, .6), rh='think', lh='think', worry=.3)),
               (big, .25, X(eye=1.4, brow=1.3, mouth='o', gaze=(0, -.6), lh='hip', rh='rest', lean=-.08)), (big + .45, .4, X(lh=(.02, .24, -.18), rh=(.02, .28, -.10), crouch=.14, shrug=.8, lean=.10, worry=1, eye=1.15, brow=.5, mouth='wavy', gaze=(.5, 0), look=.25)), (b + .1, .4, X(look=-.25, gaze=(-.6, 0))), (b + .9, .4, X(look=0, gaze=(0, 0), tilt=-.14)),
               (c - .05, .35, X(crouch=0, shrug=0, lean=.04, worry=0, brow=.8, tilt=0, mouth='grin', rh='fist', lh=(-.02, .24, -.20), eye=1.1)), (c + .55, .3, X(rh='up'))])
    def f(t):
        i = shots(t, D, (-1, (0, -7.9, 2.35), (0, 0, 1.12), (0, -7.6, 2.3), (0, 0, 1.12)), (b - .08, (.35, -4.6, 1.62), (.02, -.9, 1.37), (.15, -4.1, 1.55), (0, -.9, 1.37)), (c - .06, (0, -5.4, 1.5), (0, -.9, 1.32), (0, -5.9, 1.55), (0, -.9, 1.32)))
        pair(t); raju.pose(t)
        if t > big + .3: k = ss(t, big + .3, big + .7); wallet('w', raju.L.lerp(raju.R, .5) + V((0, -.03, .02 + .25 * (1 - k))) if t < c else raju.L + V((0, -.05, .04)), (0, .08 * math.sin(t * 20) * (t < c), 0), .95 * cl(k * 2))
        if i == 0:
            for j, (x, n, v) in enumerate(((-2.15, '3 kW', C3), (2.15, '5 kW', C5))): Xx = at((x, 0, 0))[0]; tag(n, Xx, .53, .15, WHT, BLU); tag(inr(v['cost']), Xx, -.50, .15, WHT, RED, pop(t, .1 + .3 * j))
            tag(f"{inr(C5['cost'])} − {inr(C3['cost'])}", -.62, .84, .10, INK, WHT, pop(t, P[0] + 1.0)); T('=', .11, .84, .15, INK, pop(t, big)); tag('₹1,20,000 ज़्यादा', .80, .84, .135, WHT, RED, pop(t, big) * pulse(t, big + .3)); note('दिल्ली में लगाने का अनुमानित खर्च, सब्सिडी से पहले', t, .3)
        elif i == 1: tag('₹1,20,000 ज़्यादा?', 0, .76, .15, WHT, RED)
        else: tag('चलिए, हिसाब लगाते हैं!', 0, .76, .14, INK, YEL, pop(t, c + .05))
        wipe(t, D, False)
    return f, [(.1, 'pop'), (.4, 'pop'), (P[0] + 1.0, 'calc'), (big, 'cash'), (big + .5, 'boing'), (b - .08, 'whoosh'), (c + .05, 'ding'), (D - .25, 'whoosh')]

def heater(t, on):
    x, y = -.75, .35; Kit([B('b', '#e9edf2', 0, 0, .42, 1.05, .22, .72), B('i', '#7b8797', 0, -.10, .42, .93, .06, .60), ('f1', 'ball', INK, (-.4, 0, .05), (0, 0, 0), (.06, .14, .05)), ('f2', 'ball', INK, (.4, 0, .05), (0, 0, 0), (.06, .14, .05))]).put('ht', (x, y, 0))
    for i in range(4):
        z = .22 + .135 * i; put(f'ho{i}', 'cube', '#b0b7c0', (x, y - .14, z), sc=(.84, .03, .035))
        if on > .02: veil(f'hc{i}', 'cube', '#ff5a1f', (x, y - .16, z), sc=(.86, .035, .05), a=on * (.88 + .1 * math.sin(t * 6 + i)))
    if on > .3:
        for i in range(5): u = (t * .5 + i * .2) % 1; veil(f'hw{i}', 'ball', '#ff9a4a', (x - .4 + .2 * i + .05 * math.sin(t * 4 + i), y - .3, .8 + u * .8), sc=(.018, .012, .10), a=.55 * math.sin(PI * u) * on)
def s4(P, D):
    room(0); a = P[1]; h0, h1 = a + 1.45, a + 2.85; m = a + 2.9; SW = V((-1.72, .93, 1.28))
    raju.play([(0, 0, X(x=-2.35, y=-.5, yaw=.25, rh='open', lh='rest', brow=.5)), (.1, .4, X(rh='up', twist=.15, look=.35, gaze=(.6, .5))), (1.5, .4, X(rh='open', lh='open', look=.1, gaze=(0, 0), twist=0)), (2.5, .4, X(rh='point', look=.55, gaze=(.9, .3), brow=.9, mouth='grin')),
               (a - .55, .5, X(y=.36, yaw=1.0, keep=True, rh=SW + V((-.02, -.16, .10)), lh='rest', gaze=(.5, .2), look=0, mouth='smile')), (a + .10, .12, X(rh=SW + V((0, -.09, .02)))), (a + .32, .4, X(rh='open', yaw=.5, look=.3)), (h0, .4, X(gaze=(.9, .8), rh='rest', brow=.8)), (m, .4, X(yaw=.3, rh='up', mouth='grin', brow=1.1))])
    def f(t):
        i = shots(t, D, (-1, (0, -6.9, 1.75), (0, 0, 1.38), (.1, -6.4, 1.7), (.1, 0, 1.42)), (a - .3, (-1.0, -4.1, 1.35), (-1.25, .5, 1.02), (-1.0, -3.6, 1.3), (-1.2, .5, 1.0)), (h0 - .1, (1.25, -2.75, 1.95), (1.28, .9, 1.80), (1.25, -2.45, 1.95), (1.28, .9, 1.80)), (m + .85, (0, -6.5, 1.72), (0, 0, 1.36)))
        on = ss(t, a + .2, a + .6); heater(t, on); raju.pose(t); k = ss(t, h0, h1); clock('ck', (.55, 1.05, 2.12), 5, 60 * k, .92); meter('mt', (2.05, 1.0, 1.85), f'{1240 + k:.1f}', 1.25 * (1 if t < m else pulse(t, m, .06)))
        put('sb', 'cube', '#ffffff', SW, sc=(.24, .05, .32)); put('sk', 'cube', '#cfd7e0', SW + V((0, -.03, .03)), (.28 if t > a + .18 else -.28, 0, 0), (.09, .04, .13)); put('sl', 'ball', RED if t > a + .18 else '#8a95a3', SW + V((0, -.03, -.1)), sc=.018); line('cbl', SW + V((0, 0, -.16)), (-1.72, .93, .3), .018, INK); line('cbm', (-1.72, .93, .3), (-1.2, .4, .3), .018, INK)
        if i == 0: tag('यूनिट', *at((2.05, 1, 2.65)), .15, WHT, BLU, pop(t, P[0] + 2.75))
        if i == 1: tag('1,000 वॉट', *at((-.75, .2, 1.22)), .13, WHT, RED, pop(t, a + .42))
        if i == 2: tag('1 घंटा', *at((.55, 1, 1.42)), .15, INK, YEL, pop(t, h0 + .2)); tag('+1 यूनिट', *at((2.05, 1, 1.02)), .15, WHT, BLU, pop(t, m))
        if i == 3: tag('1,000 वॉट  ×  1 घंटा  =  1 यूनिट', 0, .80, .125, WHT, BLU, pop(t, m + .9))
        wipe(t, D, True, False)
    return f, [(P[0] + 2.75, 'pop'), (a + .16, 'switch'), (a + .42, 'pop'), (h0, 'ticks'), (m, 'meter'), (m + .9, 'ding')]

MON = ('जन', 'फ़र', 'मार्च', 'अप्रैल', 'मई', 'जून', 'जुलाई', 'अगस्त', 'सित', 'अक्टू', 'नव', 'दिस'); USE = (330, 290, 330, 480, 680, 800, 780, 720, 620, 390, 270, 310); assert sum(USE) == 6000
SEAS = [BLU if m in (0, 1, 10, 11) else '#17a2a2' if m in (6, 7, 8) else '#f0812b' for m in range(12)]
def s5(P, D):
    room(0); studio(100, '#ffe9c9', '#d8a877'); a, b, c, d = P[1:5]; cold = a + 1.12; O = 100; Z = 1.0
    static('tb', 'cube', '#a86f3f', (O + .62, .1, Z - .05), sc=(5.5, 1.5, .1)); [static(f'tl{i}', 'cube', '#8a5a32', (O + .62 + x, y, Z / 2 - .05), sc=(.12, .12, Z)) for i, (x, y) in enumerate(((-2.6, -.5), (2.6, -.5), (-2.6, .7), (2.6, .7)))]
    raju.play([(0, 0, X(x=-1.2, y=-.7, rh=(.44, .30, -.10), lh='rest', brow=.2, mouth='flat')), (.1, .3, X(look=-.3, gaze=(-.3, 0), lh=(-.30, .30, .16))), (.5, .25, X(look=.3)), (.85, .25, X(look=-.25)), (1.2, .25, X(look=0, mouth='flat')),
               (a, .35, X(rh=(.12, .26, .46), lh='rest', shrug=-.2, gaze=(.8, .9), look=.4, mouth='wavy', worry=.8)), (cold, .3, X(rh=(-.10, .18, -.10), lh=(.10, .22, -.18), shrug=1, crouch=.14, shake=.9, mouth='wavy', look=.1, gaze=(.4, .6))), (b - .02, .02, X(x=97.22, y=-.1, yaw=.35, crouch=0, shake=0, shrug=0, worry=0, look=.2, lh='rest', rh=(.42, .36, -.06), gaze=(.8, -.6), nod=.12, mouth='smile', keep=True)),
               (b + .5, .4, X(rh=(.50, .32, .14))), (b + 1.3, .5, X(lh='open', gaze=(1, -.4), look=.35)), (c, .3, X(lh='cheek', rh='cheek', look=.2, gaze=(.7, 0), eye=1.35, brow=1.2, mouth='o', nod=.05)), (d, .4, X(lh='rest', rh='chin', eye=1, brow=.4, gaze=(.5, .5), mouth='flat')), (d + 2.4, .4, X(rh='up', mouth='grin', brow=.9, look=0, gaze=(.2, .1)))])
    def f(t):
        i = shots(t, D, (-1, (-.6, -5.6, 1.6), (-.7, 0, 1.36), (-.5, -5.2, 1.6), (-.7, 0, 1.36)), (a - .05, (-.9, -7.0, 1.75), (-1.0, 0, 1.6), (-.9, -6.6, 1.75), (-1.0, 0, 1.6)), (b - .02, (O + .05, -5.7, 5.7), (O + .05, .1, .92), (O + .05, -6.0, 5.4), (O + .05, .1, .98)), (c - .1, (O, -6.6, 2.9), (O, .1, 1.32), (O, -6.3, 2.7), (O, .1, 1.36)))
        raju.pose(t)
        if i < 2:
            hot = t < cold; Kit([B('b', '#f7f9fb', 0, 0, 0, 1.5, .28, .46), B('v', '#aab4c0', 0, -.13, -.17, 1.3, .05, .05), B('l', GRN if hot and t > a else '#c3ccd6', .6, -.145, .06, .08, .01, .03)]).put('ac', (1.55, .95, 2.35))
            if t < a: bill('b', raju.R + V((.06, -.08, .16)), SOUTH, .62)
            elif hot:
                for j in range(8): u = (t * 1.5 + j * .125) % 1; veil(f'wd{j}', 'cube', '#d5eeff', (1.0 + j % 4 * .36, .7 - .9 * u, 2.1 - 1.1 * u), (.8, 0, 0), (.05, .02, .30), .75 * math.sin(PI * u))
                sunball('hs', (-3.9, .93, 2.0), .30, t); raju.sweat(t)
            else:
                for j in range(9): u = (t * .5 + j * .31) % 1; put(f'sn{j}', 'ball', '#ffffff', (-4.5 + j * .15, .97, 2.55 - 1.2 * u), sc=.028, shadow=False)
            if t > a: tag('गर्मी: AC चालू', 0, .80, .125, WHT, '#f0812b', pop(t, a + .05, cold - .12)); tag('सर्दी: AC बंद', 0, .80, .125, WHT, BLU, pop(t, cold))
        else:
            for m in range(12):
                x = O - 1.83 + .445 * m; t0 = b + .12 + .15 * m; u = ss(t, t0, t0 + .32)
                if u <= 0: continue
                p = V((O + .2, -2.4, 2.6)).lerp(V((x, -.18, Z + .012)), u); q = Quaternion((0, 0, 1), (1 - u) * 2.5); put(f'm{m}', 'cube', '#ffffff', p, q, (.41, .72, .012)); put(f'mh{m}', 'cube', SEAS[m], p + q @ V((0, .27, .01)), q, (.41, .17, .012), False); text3(f'm{m}', MON[m], WHT, p + q @ V((0, .27, .022)), q, .112); text3(f'u{m}', str(USE[m]), INK, p + q @ V((0, .02, .014)), q, .15)
                h = USE[m] * .00115 * bounce_up(t, c + .05 + .04 * m) if t > c + .05 + .04 * m else 0
                if h > .005: put(f'mb{m}', 'cube', SEAS[m], (x, .46, Z + h / 2), sc=(.33, .30, h))
            if t > d + .4: h = 500 * .00115; k = ss(t, d + .4, d + 1.5); veil('av', 'cube', YEL, (O - 2.1 + 2.72 * k, .28, Z + h), sc=(5.44 * k, .04, .035), a=1); veil('avp', 'cube', YEL, (O - 2.1 + 2.72 * k, .46, Z + h), sc=(5.44 * k, .42, .012), a=.45)
            s = pop(t, b + .3, c - .1)
            for j, (n, co) in enumerate((('सर्दी', BLU), ('गर्मी', '#f0812b'), ('बारिश', '#17a2a2'))): tag(n, -.42 + .42 * j, .84, .085, WHT, co, s)
            tag('साल में कुल 6,000 यूनिट', 0, .80, .14, WHT, BLU, pop(t, c + .1, d - .05)); tag('6,000  ÷  12', 0, .80, .125, INK, WHT, pop(t, d + .1, d + 2.05)); tag('औसत 500 यूनिट / महीना', 0, .80, .14, INK, YEL, pop(t, d + 2.25) * pulse(t, d + 2.6, .08)); note('राजू के घर का उदाहरण', t, b + .4)
    return f, [(a + .05, 'ac'), (cold, 'click')] + [(b + .15 + .15 * m, 'card') for m in range(12)] + [(c + .05, 'rise'), (d + .15, 'calc'), (d + .5, 'calc'), (d + 2.25, 'ding')]

def roof(ox, k=None):
    """The flat roof seen from up close: deck at z=0, x -5..5, y 0..8; stairs arrive at the back left."""
    s = lambda n, c, x, y, z, a, b, h, **q: static(f'rf{ox}.{n}', 'cube', c, (ox + x, y, z), sc=(a, b, h), **q); s('gr', '#a9cf7a', 0, 40, -7, 200, 160, 1, shadow=False); s('dk', '#ddd3c2', 0, 4, -.1, 10, 8, .2); s('bw', CREAM, 0, 4, -3.4, 10, 8, 6.4); s('sl', '#d8d1c5', 0, 4, -.26, 10.4, 8.4, .16)
    for n, x, y, a, b in (('f', 0, -.05, 10.3, .18), ('b', .75, 8.05, 8.8, .18), ('b2', -4.95, 8.05, .4, .18), ('l', -5.05, 4, .18, 8.2), ('r', 5.05, 4, .18, 8.2)): s('p' + n, CREAM, x, y, .3, a, b, .62); s('c' + n, TERRA, x, y, .64, a + .08, b + .08, .08)
    for i in range(9): s(f'st{i}', '#c9bfae', -4.25, 8.1 + .28 * i, -.18 * i - .19, 1.2, .3, .2)
    for i in range(4): s(f'rl{i}', '#5b6678', -3.6, 8.1 + .7 * i, .35 - .45 * i, .05, .05, .9)
    line(f'rf{ox}.hr', (ox - 3.6, 8.0, .84), (ox - 3.6, 10.3, -.62), .03, '#5b6678', True, True); Kit(tank('t', 4.35, 7.2, .35) + [B('a', '#b9b1a4', 4.35, 7.2, .17, 1.0, 1.0, .34)]).fix(f'rf{ox}.tk', (ox, 0, 0))
    for i, (x, y, h, w, c) in enumerate(((-15, 17, 5, 7, 0), (-6, 21, 6.4, 7, 1), (3, 19, 5.2, 7, 2), (12, 22, 7.5, 7, 3), (21, 18, 5.6, 7, 4), (-24, 24, 7, 8, 5), (-1, 33, 9, 8, 3))): Kit([B('b', NB[c], x, y, h / 2 - 6.5, w, 5, h + 0), B('p', '#ffffff', x, y, h - 6.4, w + .2, 5.2, .25), *tank('t', x + 1.4, y - .5, h - 6.3)]).fix(f'rf{ox}.n{i}', (ox, 0, 0), shadow=False)
    Kit([B('b', NB[2], 9.1, 3.6, 0, 6, 8.6, 6), B('p', '#ffffff', 9.1, 3.6, 3.05, 6.2, 8.8, .25)] + [B(f'w{j}', '#7fa7c0', 7.4 + 1.7 * j, -.74, 1.5, .9, .06, 1.1) for j in range(3)]).fix(f'rf{ox}.nx', (ox, 0, 0)); Kit(tree('t', -6.6, 1.5, 1)).fix(f'rf{ox}.tr', (ox - 6.6 + 6.6, 0, 0), 0, 1)
    Kit([('tt', 'rod', '#8a6242', (0, 0, -6.5), (0, 0, 0), (.22, .22, 7.4)), *[(f'l{i}', 'ball', '#5aa84f' if i % 2 else '#6bbb5e', q, (0, 0, 0), r) for i, (q, r) in enumerate((((0, 0, 1.5), 1.25), ((-.9, .3, .7), 1.0), ((.65, -.3, .7), .95), ((.1, -.5, 2.4), .8)))]]).fix(f'rf{ox}.bt', (ox - 6.9, 2.6, 0))
def s6(P, D):
    plaza(0); roof(400); a, b, c, d = P[1:5]; O = 400
    raju.play([(0, 0, X(x=-2.5, y=-1.2, yaw=.3, rh='open', lh='rest')), (.1, .4, X(rh='present', gaze=(.8, .3), look=.4, brow=.6)), (1.7, .4, X(gaze=(.8, .7), rh='open')), (a, .4, X(rh='think', lh='think', gaze=(.4, .8), mouth='flat', look=.2)), (a + 1.6, .4, X(rh='up', lh='rest', mouth='grin', brow=1)),
               (b - .03, .02, X(x=395.72, y=10.9, z=0, yaw=0, rh=(.42, .16, -.1), lh='rest', keep=True, look=0, gaze=(0, .1), mouth='smile')), (b, 2.05, X(y=6.3)), (c - .02, .02, X(x=396.5, y=1.05, yaw=.9, keep=True, crouch=.45, lean=.35, rh=V((O - 3.05, .72, .16)), lh=(-.2, .3, -.3), gaze=(.6, -.5))),
               (c + 2.0, .4, X(gaze=(.8, .5), look=.3, worry=.4, brow=.6)), (d - .1, .5, X(crouch=0, lean=0, yaw=.15, rh='rest', lh='rest', look=0, gaze=(0, 0), worry=0)), (d + .9, .4, X(lh='up', rh='up', mouth='grin', eye=1.15, brow=1.1, crouch=.05)), (d + 1.9, .4, X(lh='hip', rh='hip'))])
    raju.ground = lambda p: -.64 * max(0, p.y - 8.0) if p.x > 50 else 0
    def f(t):
        i = shots(t, D, (-1, (.2, -7.6, 2.2), (0, 0, 1.12), (0, -7.2, 2.2), (0, 0, 1.12)), (b - .03, (398.4, 2.6, 1.75), (395.9, 8, .85), (398.7, 1.4, 2.0), (396.2, 6.2, .85)), (c - .02, (O + .5, -5.5, 11.8), (O, 3.55, -.1), (O + .2, -4.7, 12.2), (O, 3.6, -.1), 3.4))
        raju.pose(t)
        if i == 0:
            skysun(t, 1.25, .76, .42); n = 1 + sum(t > a + 1.0 + .14 * j for j in range(4)); w = [bounce_up(t, a + 1.0 + .14 * (j - 1)) if j else pop(t, .05) for j in range(5)]
            sh = mix(.35, 0, ss(t, a + .8, a + 1.2))
            for j in range(5):
                if w[j] > .02 and (j == 0 or t > a + 1.0 + .14 * (j - 1)): x = -.75 + .84 * j + sh * 2; Kit(panel('a', 0, 0, .55, .45, .74, 1.2) + panel('b', 0, 1.2 * math.cos(.45), .55 + 1.2 * math.sin(.45), .45, .74, 1.2) + [B('l', '#8794a3', 0, .1, .28, .06, .06, .56), B('m', '#8794a3', 0, 1.9, .75, .06, .06, 1.5)]).put(f'k{j}', (x, 0, 0), 0, w[j])
            for j in range(10): u = (t * .8 + j / 10) % 1; q = R.cam_mat @ V((1.0 * R.K * 9, .66 * R.K * 9, -9)); put(f'ph{j}', 'ball', YEL, q.lerp(V((-.2 + sh * 2 + (j % 3) * .25, .8, 1.0)), u), sc=.045 * min(1, 4 * u), shadow=False)
            tag('1 kW सोलर', .0, .82, .11, WHT, INK, pop(t, .4, a - .1)); tag('करीब 100 यूनिट / महीना', .0, .56, .115, WHT, BLU, pop(t, P[0] + 1.75, a - .1)); tag('500 यूनिट  ÷  100', -.55, .82, .115, INK, WHT, pop(t, a + .1)); tag('= 5 kW', .42, .82, .15, WHT, BLU, pop(t, a + 1.75) * pulse(t, a + 2.1, .08))
        if i == 2:
            e = ss(t, c, c + 1.0); w1, w2 = c + .15, c + 1.75; g = d + .05
            for j, (t0, k, loc, sc_) in enumerate(((w1, 'disc', (O - 4.15, 2.9 + .5 * (1 - ss(t, w1 - .3, d)), .014), (.85, 2.3, 1)), (w2, 'cube', (O + 4.28, 4.0, .012), (1.4 * mix(1.25, 1, ss(t, w2 - .3, d)), 7.8, .01)))):
                veil(f'sh{j}', k, '#2b2f3a', loc, (0, 0, .15 if j == 0 else 0), sc_, .42 * (1 - ss(t, t0 + .4, t0 + .7))); veil(f'sr{j}', k, RED, loc, (0, 0, .15 if j == 0 else 0), sc_, .55 * ss(t, t0 + .4, t0 + .7))
                Xx, Y = at(loc); tag(('पेड़ की छाया', 'दीवार की छाया')[j], (Xx + .12, Xx - .16)[j], Y + (.42, -.28)[j], .068, WHT, RED, pop(t, t0 + .35)); R.tick(f'x{j}', Xx, Y, .055, pop(t, t0 + .5), 8, False)
            if t < g + .6: line('tp', (O - 3.05, .62, .05), (O - 3.05 + 6.6 * e, .62, .05), .035, YEL); put('tpb', 'cube', '#e0a100', (O - 3.05 + 6.6 * e, .62, .10), sc=(.22, .16, .2))
            if t > g: k = ss(t, g, g + .6); veil('ok', 'cube', '#22b866', (O + .25, 4.0, .02), sc=(6.6 * k, 7.0 * k, .012), a=.62)
            tag('500 वर्ग फुट', *at((O + .25, .9, .1)), .12, WHT, GRN, pop(t, g + .3)); s = pop(t, d + 1.5)
            if s: Kit(rack('r', 5, -2.65, 0, 0) + modules('m', 5, -2.65, 0, 0)).put('sys', (O + .3, 2.5, .02 + 1.6 * (1 - ss(t, d + 1.5, d + 1.95))), 0, 1)
            tag('5 kW आ जाएगा', .1, .82, .14, WHT, GRN, pop(t, d + 1.95)); note('1 kW के लिए 70 से 100 वर्ग फुट, बिना छाया वाली जगह', t, c + .3, D)
    return f, [(.4, 'pop'), (P[0] + 1.75, 'meter'), (a + .1, 'calc')] + [(a + 1.0 + .14 * j, 'pop') for j in range(4)] + [(a + 1.8, 'ding'), (b + .1, 'steps'), (c, 'tape'), (c + .5, 'pop'), (c + 2.1, 'pop'), (d + .1, 'sparkle'), (d + 1.9, 'thud'), (d + 2.0, 'ding')]

# ---------- cost ----------
ITEMS = (('सोलर पैनल', 135000), ('इन्वर्टर', 30000), ('स्ट्रक्चर', 30000), ('वायरिंग, अर्थिंग', 15000), ('मज़दूरी, मीटर, GST', 90000)); assert sum(v for _, v in ITEMS) == C5['cost']
def inverter(n, loc, s=1): Kit([B('b', '#f4f6f8', 0, 0, 0, .62, .2, .78), B('s', '#16302a', 0, -.105, .18, .34, .02, .16), ('l', 'ball', '#37d67a', (.2, -.105, -.02), (0, 0, 0), .028), B('f', BLU, 0, -.102, -.24, .62, .02, .07), B('g', '#aab4c0', 0, -.103, -.12, .4, .01, .02)]).put(n, loc, 0, s)
def s7(P, D):
    studio(0); T_ = [P[1], P[2], P[3], P[4], P[5]]; tot, q3 = P[6], P[7]; g = .41; hx, hy = -.72, .2; join = tot + .05
    static('pl', 'rod', '#dfe6ee', (hx + .3, hy + 1.7, -.02), sc=(3.3, 3.0, .08)); PLAIN.fix('hm', (hx, hy, .05), 0, g, ('mbx', 'mbs')); zr = .05 + PLAIN.roof * g; x0 = -3.25 * g
    raju.play([(0, 0, X(x=-2.85, y=-1.0, yaw=.35, rh='open', brow=.5)), (.1, .4, X(lh='open')), (T_[0], .4, X(rh='up', lh='rest', gaze=(.7, .9), look=.3, brow=.9)), (T_[1], .4, X(rh='open', brow=.4, mouth='flat', gaze=(.8, 0))), (T_[2], .4, X(rh='think', lh='think', worry=.4)), (T_[3], .4, X(rh='chin', lh='think', worry=.7, crouch=.05, gaze=(.9, .4))),
               (T_[4], .5, X(rh=(.02, .28, -.10), lh=(.02, .24, -.18), worry=1, mouth='wavy', shrug=.5, crouch=.12)), (T_[4] + 3.4, .5, X(gaze=(1, .6), brow=.6, eye=1.2)), (tot + .3, .35, X(lh='cheek', rh='cheek', eye=1.55, brow=1.5, mouth='o', crouch=0, lean=-.14, shrug=.8, shake=.8)), (tot + 1.5, .4, X(lean=0, shake=0, eye=1, shrug=0, lh='hip', rh='rest', brow=0, worry=.5, mouth='flat', look=.1, gaze=(.6, .2))), (q3 + .6, .4, X(rh='point', worry=0, brow=.6, look=.3)), (q3 + 2.4, .4, X(rh=(.24, .34, .16), mouth='smile', look=0, gaze=(0, 0)))])
    def f(t):
        i = shots(t, D, (-1, (-2.6, -8.6, 3.4), (.35, .6, 1.42), (-2.2, -8.2, 3.3), (.35, .6, 1.45)), (T_[1] - .05, (-1.0, -8.2, 2.9), (.24, .6, 1.42), (-.4, -8.0, 2.8), (.26, .6, 1.42), T_[4] - T_[1]), (tot + .32, (-1.95, -4.9, 1.7), (-2.1, -1.0, 1.42), (-2.05, -4.4, 1.65), (-2.15, -1.0, 1.42)), (tot + 1.45, (-.9, -8.3, 3.0), (.24, .6, 1.42), (-.6, -8.1, 2.95), (.24, .6, 1.42)))
        raju.pose(t); j_ = ss(t, join, join + .3); lift = lambda k: k * (1 - j_)
        def drop(t0): return 1 - ss(t, t0, t0 + .45)
        if t > T_[2]: z = zr + lift(.42); sl = drop(T_[2]); Kit(rack('r', 5, -3.25, .5, 0)).put('rk', (hx - 3.5 * sl, hy, z), 0, g)
        for k in range(10):
            t0 = T_[0] + .10 * k
            if t > t0: z = zr + lift(1.02) + 2.2 * drop(t0); Kit(modules('m', 5, -3.25, .5, 0, only=(k,))).put('pv', (hx, hy, z), 0, g)
        if t > T_[1]: e = drop(T_[1]); inverter('iv', (hx + .565 + 3 * e, hy - .10 - lift(.75), .66 + lift(.10)), .50 + lift(.22))
        w = ss(t, T_[3], T_[3] + 1.0)
        if w: top = V((hx + .72, hy + .35, zr + lift(1.02) + .2)); cables('wr', [top, V((hx + 1.62, hy + .1, zr + .1)), V((hx + 1.62, hy - .12 - lift(.5), .95)), V((hx + .72, hy - .12 - lift(.65), .72))], .022, RED if w > 0 else INK); cables('we', [V((hx + .56, hy - .14 - lift(.65), .45)), V((hx + .9, hy - .5, .25)), V((hx + 1.35, hy - .8, .06))], .022, '#1fa35c'); put('rod', 'rod', '#c97b3a', (hx + 1.35, hy - .8, .0), sc=(.035, .035, .55 * w)) if w > .6 else None
        if t > T_[4]: e = drop(T_[4] + .3); meter('nm', (hx - .47 - 3 * e, hy - .10 - lift(.5), .72), '0000', .46 + lift(.12), False, 'नेट मीटर')
        for j in range(3):                          # tools and paper for "everything else"
            s = pop(t, T_[4] + 1.0 + .8 * j, join)
            if s: Kit([[B('a', '#e0612d', 0, 0, .18, .62, .3, .3), B('h', INK, 0, 0, .40, .3, .05, .05), B('i', INK, -.13, 0, .36, .05, .05, .1), B('j', INK, .13, 0, .36, .05, .05, .1)], [('d', 'dome', YEL, (0, 0, .1), (0, 0, 0), (.26, .28, .24)), ('b', 'rod', YEL, (0, -.05, .1), (0, 0, 0), (.30, .34, .03))], [B('p', '#ffffff', 0, 0, .38, .50, .02, .66), B('q', RED, 0, -.012, .62, .50, .01, .12), B('r', '#c7d0dc', 0, -.012, .3, .36, .01, .04), B('s', '#c7d0dc', 0, -.012, .2, .36, .01, .04)]][j]).put(f'ex{j}', (-1.62 + .72 * j, -1.55, .0), .1, s)
            if s and j == 2: text3('gst', 'GST', WHT, (-1.62 + 1.44 + .06, -1.58, .62 * s), SOUTH, .10 * s)
        if i != 2:                                  # the running total
            card('led', 1.17, .02, 1.14, 1.56, PAPER, pop(t, .15)); T('5 kW का खर्च', 1.17, .67, .10, INK, pop(t, .3)); n = sum(t >= x for x in T_)
            for j, (name, v) in enumerate(ITEMS):
                y = .47 - j * .185; s = pop(t, T_[j] + .1)
                if j == n - 1 and t < tot: card('hl', 1.17, y, 1.08, .165, YEL, s, 4, .03, None)
                T(name, .65, y, .066, INK, s, 'l'); T(inr(v), 1.69, y, .080, RED, s, 'r', k=f'i{j}')
            bar('ln', .65, -.445, 1.69, -.437, INK, 5); run = sum(v for (_, v), x in zip(ITEMS, T_) if t >= x); last = max([x for x in T_ if t >= x] or [0]); prev = run - (ITEMS[n - 1][1] if n else 0); T('कुल', .65, -.60, .10, INK, pop(t, T_[0] + .1), 'l')
            if n: big = t > tot; card('tt', 1.32, -.60, .78, .22, RED if big else '#fdecec', pop(t, T_[0] + .1) * pulse(t, tot + .02, .12), 4, .04, None); v = roll(prev, run, t, last + .15, .6); T(inr(v), 1.32, -.60, .125, WHT if big else RED, 1, k='tot')
        else: tag('₹3,00,000', 0, .74, .22, WHT, RED, pop(t, tot + .35))
        for j in range(3):
            s = pop(t, q3 + 1.9 + .3 * j)
            if s: put(f'qt{j}', 'cube', '#ffffff', (-1.35 + .62 * j, -1.6, .55), (-.12, 0, .06 * (j - 1)), (.54 * s, .02, .74 * s)); text3(f'qt{j}', f'कोटेशन {j + 1}', INK, (-1.35 + .62 * j, -1.66, .78), Quaternion((1, 0, 0), PI / 2 - .12), .085 * s); text3(f'qq{j}', '₹ ?', RED, (-1.35 + .62 * j, -1.645, .50), Quaternion((1, 0, 0), PI / 2 - .12), .19 * s)
        if i != 2: tag('हर चीज़ का अलग खर्च: हमारा अंदाज़ा', -1.22, .90, .055, WHT, INK, pop(t, T_[0] + .5), 6)
        wipe(t, D, True, False)
    return f, [(x, 'whoosh') for x in T_[1:3]] + [(T_[0] + .10 * k, 'card') for k in range(10)] + [(x + .5, 'calc') for x in T_] + [(T_[3], 'tape'), (T_[4] + .4, 'thud'), (T_[4] + 1.0, 'pop'), (T_[4] + 1.8, 'pop'), (T_[4] + 2.6, 'paper'), (join + .25, 'thud'), (tot + .35, 'cash'), (tot + .5, 'boing')] + [(q3 + 1.9 + .3 * j, 'paper') for j in range(3)]

# ---------- subsidy ----------
def stack(n, x, y, z0, amount, col, edge, s=1, w=1.15, dx=0, upto=1):
    """A pile of banknotes, 1 cm for every Rs 1,000."""
    h = amount / 1000 * .01 * upto; m = max(1, round(h / .12))
    for i in range(m): put(f'{n}{i}', 'cube', col if i % 2 else edge, (x + dx, y, z0 + h * (i + .5) / m), (0, 0, .02 * math.sin(i * 2.1)), (w * s, .62 * s, h / m * .94))
    return z0 + h
def s8(P, D):
    studio(0); O = 100; studio(O, '#dff0e4', '#edf4ef'); a, b, c, d, e, z = P[1:7]; tx = .25; k1 = b + 1.9; k2 = c + 1.0; own = C5['own'] / 1000 * .01; sub = .78
    SC_ = (1, 2, 3, 5, 10); SUB = [F.central(k) + F.state(k) for k in SC_]
    raju.play([(0, 0, X(x=-1.75, y=-.6, yaw=.3, lh='cheek', rh='cheek', gaze=(.8, 1), look=.4, worry=1, mouth='wavy', shrug=.6, crouch=.18, shake=.3)), (.9, .5, X(lh='rest', rh='rest', shrug=-.6, crouch=.10, nod=.22, look=0, gaze=(0, -.8), mouth='sad', shake=0)), (a - .05, .3, X(rh=(.26, .30, .34), nod=0, crouch=0, shrug=.2, gaze=(0, 0), brow=1.2, eye=1.25, worry=0, mouth='o')), (a + .7, .4, X(lh='open', mouth='grin', eye=1.05)),
               (b, .5, X(rh='open', lh='rest', look=.4, gaze=(.8, .9), mouth='smile', brow=.6)), (k1, .35, X(rh='up', brow=1)), (c, .5, X(rh='think', lh='rest', gaze=(.9, .6))), (k2, .35, X(lh='up', rh='up', mouth='grin')), (d, .5, X(lh='hip', rh='open', gaze=(.8, 0), shrug=-.2, brow=.4)), (d + 2.6, .5, X(rh='hip', tilt=.08, look=.1, gaze=(0, 0))), (e, .4, X(rh=(.24, .34, .20), tilt=0, brow=.2, mouth='flat', look=0)), (e + 1.6, .4, X(lh=(-.34, .30, .02), rh=(.34, .30, .02))),
               (z - .02, .02, X(x=O - 2.75, y=-.6, yaw=.3, rh='point', lh='rest', look=.3, gaze=(.9, .3), mouth='smile', keep=True)), (z + 1.2, .4, X(lh='cheek', rh='cheek', eye=1.4, brow=1.3, mouth='o'))])
    def f(t):
        i = shots(t, D, (-1, (-.6, -5.0, 1.3), (-.6, 0, 1.55), (-.5, -6.6, 1.9), (-.3, 0, 1.62)), (a - .05, (-1.3, -4.0, 1.6), (-1.55, -.5, 1.4), (-1.35, -3.7, 1.6), (-1.6, -.5, 1.4)), (b - .05, (.1, -7.6, 2.6), (.1, 0, 1.55), (.2, -7.2, 2.5), (.15, 0, 1.55)), (e - .05, (-.2, -6.2, 2.0), (-.3, 0, 1.34), (-.1, -5.7, 1.9), (-.25, 0, 1.34)), (z - .04, (O - .3, -7.4, 2.3), (O, 0, 1.42), (O, -7.0, 2.2), (O, 0, 1.42)))
        raju.pose(t)
        if i < 4:
            wob = .05 * math.sin(t * 5) * (1 - ss(t, .5, 1.6)); q1, q2 = ss(t, k1, k1 + .7), ss(t, k2, k2 + .7); top = stack('own', tx + wob * .2, .3, 0, C5['own'], '#e9606a', '#f0868d'); stack('sd', tx + wob * .4 + 1.62 * q2, .3, top - top * q2, F.state(5), GRN if t > c + .3 else '#e9606a', '#4cc486' if t > c + .3 else '#f0868d'); stack('sc', tx + wob * .8 + 3.05 * q1, .3, top + sub - (top + sub) * q1, F.central(5), GRN if t > b + .4 else '#e9606a', '#4cc486' if t > b + .4 else '#f0868d')
            if t < a: raju.sweat(t)
            if i == 0: tag('₹3,00,000', 0 + .45, .80, .17, WHT, RED, pop(t, .05))
            if i == 1: tag('सब्सिडी!', .75, .55, .20, WHT, GRN, pop(t, a + .6))
            if i == 2:
                X1 = at((tx + 2.95, .3, .8)); X2 = at((tx + 1.75, .3, .8)); s1 = pop(t, b + .5); s2_ = pop(t, c + .3)
                tag('केंद्र सरकार\nपीएम सूर्य घर', 1.40, .42, .074, WHT, INK, s1); tag('₹78,000 तक', 1.40, .15, .080, WHT, GRN, pop(t, k1 + .4)); tag('दिल्ली सरकार', .70, .36, .074, WHT, INK, s2_); tag('₹78,000 तक', .70, .15, .080, WHT, GRN, pop(t, k2 + .4), k='d')
                T_ = '₹3,00,000'; tag(T_, -1.05, .82, .10, WHT, RED, pop(t, b)); T('−', -.62, .82, .13, INK, pop(t, k1)); tag('₹78,000', -.27, .82, .10, WHT, GRN, pop(t, k1)); T('−', .08, .82, .13, INK, pop(t, k2), k='2'); tag('₹78,000', .43, .82, .10, WHT, GRN, pop(t, k2), k='e'); T('=', .78, .82, .13, INK, pop(t, d + .2)); tag('₹1,44,000', 1.25, .82, .12, WHT, RED, pop(t, d + 2.0) * pulse(t, d + 2.4)); tag('मेरी जेब से', *at((tx, -.1, .7)), .085, WHT, RED, pop(t, d + 1.0))
            if i == 3: tag('ज़्यादा से ज़्यादा, गारंटी नहीं', 0, .80, .13, INK, YEL, pop(t, e + .7) * pulse(t, e + 1.2, .06)); tag('पात्रता, मंज़ूरी, बोली का रेट और तारीख पर निर्भर', 0, -.80, .075, INK, WHT, pop(t, e + 1.7))
        else:
            for j, (k, v) in enumerate(zip(SC_, SUB)):
                x = O - 1.35 + 1.0 * j; u = bounce_up(t, z + .15 + .13 * j) if t > z + .15 + .13 * j else 0; full = k >= 3
                if u: put(f'cb{j}', 'cube', GRN if full else '#8fd3ae', (x, .4, v / 1000 * .0105 * u / 2), sc=(.72, .6, v / 1000 * .0105 * u)); tag(f'{k} kW', *at((x, .1, -.12)), .085, WHT, INK, pop(t, z + .15 + .13 * j)); tag(inr(v), *at((x, .1, v / 1000 * .0105 - .16)), .061, WHT, '#14693c' if full else GRN, pop(t, z + .5 + .13 * j), k=f's{j}')
            if t > z + 1.3: k = ss(t, z + 1.3, z + 1.8); put('cap', 'cube', YEL, (O + .3 + 1.7 * k, .05, 1.68), sc=(3.5 * k, .06, .045))
            tag('3 kW के बाद सब्सिडी वही की वही', .22, .82, .125, INK, YEL, pop(t, z + 1.2)); note('केंद्र + दिल्ली की अधिकतम सब्सिडी', t, z + .3)
    return f, [(0, 'sad'), (a, 'ding'), (a + .6, 'pop'), (b + .5, 'pop'), (k1, 'whoosh'), (k1 + .6, 'coin'), (c + .3, 'pop'), (k2, 'whoosh'), (k2 + .6, 'coin'), (d + 2.0, 'cash'), (e + .7, 'stamp')] + [(z + .15 + .13 * j, 'pop') for j in range(5)] + [(z + 1.3, 'boing')]

# ---------- net meter ----------
def s9(P, D):
    skyline(0, 24, 4, ground='#b5dc8a'); a, b, c, d = P[1:5]; g = .40; hx = -1.7; static('rd', 'cube', '#8d929b', (0, -2.1, .0), sc=(60, 1.1, .03)); [static(f'ds{i}', 'cube', '#ffffff', (-9 + 1.2 * i, -2.1, .02), sc=(.5, .05, .01)) for i in range(16)]
    H3.fix('me', (hx, .2, 0), 0, g); home(None, '#f7c9b6', '#b4533a').fix('n1', (2.55, .5, 0), 0, g); home(None, '#cfe3c0', '#4c8a55', 2).fix('n2', (6.0, 1.0, 0), 0, g); home(None, '#e0d3f0', '#7a5cc0', 2).fix('n3', (-5.6, 1.2, 0), 0, g)
    static('lw', 'cube', '#c3a57a', (-.2, -.95, .015), sc=(6.6, .0 + 1.2, .03)); pl = (.62, -.35); Kit(pole('p', *pl, 3.0)).fix('p1'); Kit(pole('p', 4.6, -.35, 3.0)).fix('p2'); Kit(pole('p', -4.0, -.35, 3.0)).fix('p0')
    for i in range(3): line(f'w{i}', (pl[0] - .5 + .5 * i, -.35, 2.72), (4.1 + .5 * i, -.35, 2.72), .012, INK, False, True); line(f'v{i}', (pl[0] - .5 + .5 * i, -.35, 2.72), (-4.5 + .5 * i, -.35, 2.72), .012, INK, False, True)
    mt = V((hx - 1.35 * g, .13, 1.6 * g)); gate = V((pl[0], -.35, 2.6)); PV = V((hx - .75, .75, 1.75)); JB = V((hx + 1.2, -.02, .95))
    raju.play([(0, 0, X(x=-3.2, y=-1.55, yaw=.35, rh='open', brow=.7)), (.2, .4, X(rh='present', look=.3, gaze=(.7, .2))), (a, .4, X(rh='up', gaze=(.6, .8))), (a + 1.2, .4, X(rh='open', gaze=(.8, 0))), (b, .4, X(rh='point', gaze=(1, .4), look=.45)), (b + 1.9, .5, X(rh='think', lh='think', gaze=(.8, .1))), (c, .6, X(rh='rest', lh='rest', gaze=(.6, .9), brow=.3, look=.2)), (c + 1.4, .4, X(rh='chin', gaze=(.8, .3))), (d, .4, X(rh='open', lh='open', look=.05, gaze=(0, 0), brow=.6)), (d + 1.7, .4, X(rh='up', mouth='grin', lh='rest', brow=1.1))])
    def f(t):
        shots(t, D, (-1, (-.8, -9.8, 5.0), (.0, .3, .92), (-.7, -9.0, 4.5), (.0, .3, .95)), (a - .05, (-1.5, -7.0, 3.2), (-1.5, .1, 1.0), (-1.4, -6.7, 3.1), (-1.45, .1, 1.0)), (b - .05, (-.2, -8.9, 4.1), (-.05, .3, .98), (-.1, -8.7, 4.0), (0, .3, .98), D - b)); n = ss(t, c - .15, c + .7)
        raju.pose(t); hudveil('night', '#0b1540', .56 * n, layer=-2)
        u = cl((t + .2) / c); skysun(t, mix(-.6, 1.2, u), .80 + .12 * math.sin(PI * u) - 2.2 * n if t < a or t >= b else 2, .34)
        if n > .05: hud('moon', ('card', 2, 2, 1), '#fff6d0', 1.0, .80 + .5 * (1 - n), .085, 0, 1); [hud(f'str{i}', ('card', 2, 2, 1), '#ffffff', -1.5 + (i * .377 % 1) * 3.0, .62 + (i * .61 % 1) * .34, .006 * n * (1 + .4 * math.sin(t * 3 + i)), 0, 1) for i in range(16)]
        lit = n > .5
        if lit:
            for i, x in enumerate((.3, 2.5)): put(f'li{i}', 'cube', '#ffe066', (hx + x * g, .2 - .09 * g, 1.75 * g), sc=(1.2 * g, .06 * g, 1.1 * g), shadow=False); put(f'lj{i}', 'cube', '#ffe066', (2.55 + x * g, .5 - .09 * g, 1.75 * g), sc=(1.2 * g, .06 * g, 1.1 * g), shadow=False)
        Kit([B('fr', '#dfe7ef', -.0, 0, .34, .34, .3, .68), B('fh', INK, .12, -.16, .40, .02, .02, .2), B('fl', '#aab4c0', 0, -.155, .48, .34, .01, .015)]).put('fr', (-.05, -.85, .03)); Kit([B('t', INK, 0, 0, .42, .62, .05, .38), B('s', '#5db7f5', 0, -.03, .42, .56, .01, .32), B('u', '#8a6242', 0, .03, .12, .7, .2, .2)]).put('tv', (-.75, -.85, .03)); put('fan', 'rod', '#8794a3', (-1.45, -.85, .03), sc=(.03, .03, .55)); put('fah', 'rod', '#8794a3', (-1.45, -.85, .04), sc=(.14, .14, .03))
        for i in range(3): q = Quaternion((0, 1, 0), t * 14 + i * 2 * PI / 3); put(f'fab{i}', 'ball', BLU, V((-1.45, -.92, .66)) + q @ V((.12, 0, 0)), q, (.12, .015, .05))
        day = t < c
        if day and t > a - .3: flow('f1', [PV, (hx + 1.62, .75, 1.75), (hx + 1.62, .05, .9), (hx + 1.62, -.82, .75), (-1.45, -.82, .75)], t, YEL, 1.5, .34, .055)
        if b < t < c: flow('f2', [(hx + 1.62, .05, 1.1), (pl[0], -.35, 2.55), (4.6, -.35, 2.68), (3.2, .2, 1.7)], t, '#37d67a', 1.7, .36, .065)
        if t > c + .6: flow('f3', [(4.6, -.35, 2.68), (pl[0], -.35, 2.60), (hx + 1.62, .05, 1.1), (hx + 1.62, -.82, .75), (-1.45, -.82, .75)], t, '#ffb0a8', 1.7, .36, .065)
        tag('दिन', -1.45, .82, .12, INK, YEL, pop(t, .1, c - .2)); tag('रात', -1.45, .82, .12, WHT, '#34408a', pop(t, c + .5)); tag('पहले घर: पंखा, टीवी, फ़्रिज', .15, .82, .10, INK, YEL, pop(t, a + .4, b - .15))
        if t > b:                                   # the import-export meter
            card('nm', 1.27, -.36, .92, .92, '#eef2f6', pop(t, b), 12); hud('nmh', ('card', .92, .17, .04), INK, 1.27, .02, pop(t, b), 0, 14); T('नेट मीटर', 1.27, .02, .085, WHT, pop(t, b), layer=15); ex = 6 * ss(t, b + .5, c - .5); im = 12 * ss(t, c + .8, d - .3)
            for j, (w, v, co, t0) in enumerate((('ग्रिड को दी', ex, GRN, b + .3), ('ग्रिड से ली', im, RED, c + .3))): y = -.17 - .20 * j; T(w, .86, y, .070, INK, pop(t, t0), 'l', 15); T(f'{v:.0f}', 1.66, y, .125, co, pop(t, t0), 'r', 15, k=f'n{j}')
            s = pop(t, d + 1.3); card('df', 1.27, -.65, .86, .24, YEL, s * pulse(t, d + 1.7, .06), 14, .04, None); T('फ़र्क = 6 यूनिट', 1.27, -.65, .098, INK, s, layer=17)
        tag('पैसा सिर्फ़ फ़र्क का', -.05, .82, .13, INK, YEL, pop(t, d + .9)); note('एक दिन का उदाहरण। फ़िक्स्ड चार्ज अलग से लगता है।', t, b + .3); wipe(t, D, True, False)
    return f, [(a + .4, 'pop'), (b, 'pop'), (b + .5, 'meterrun'), (c, 'night'), (c + .8, 'meterrun'), (d + .9, 'pop'), (d + 1.3, 'ding')]

# ---------- 5 kW: the result ----------
def s10(P, D):
    plaza(0); O = 100; studio(O, '#b9dfc6', '#c9dfd0'); a, b, c = P[1:4]; H5.fix('h5', (1.95, 1.0, 0), 0, .40); less = P[0] + 2.55; q = C5['own'] / 1000 * .0165; yr = C5['gain'] / 1000 * .0165
    raju.play([(0, 0, X(x=-2.35, y=-1.1, yaw=.35, rh='present', look=.2, gaze=(.7, .3))), (less - .2, .35, X(rh='up', lh='up', mouth='grin', eye=1.3, brow=1.3, gaze=(.6, .3))), (a - .02, .02, X(x=O - 2.7, y=-.8, yaw=.35, rh='open', lh='rest', eye=1, brow=.6, mouth='smile', keep=True)), (a + 1.0, .4, X(rh=(.20, .36, -.02), lh=(-.10, .36, -.10), gaze=(.4, -.6), nod=.1)), (b, .4, X(rh='point', lh='rest', gaze=(.9, .2), nod=0)), (b + 2.3, .4, X(rh='open')),
               (c, .4, X(lh='hip', rh='open', look=0, yaw=.2, gaze=(0, 0), tilt=.10, mouth='smile')), (c + 1.0, .4, X(rh='chin', lh='think', tilt=-.12, gaze=(.6, .9), worry=.4, mouth='flat', brow=.7))])
    def f(t):
        i = shots(t, D, (-1, (-.3, -7.4, 2.2), (0, 0, 1.25), (-.1, -6.9, 2.1), (.05, 0, 1.25)), (a - .05, (O, -7.2, 2.4), (O, 0, 1.30), (O, -7.0, 2.3), (O, 0, 1.30)), (c - .05, (O - 2.2, -4.4, 1.7), (O - 2.05, -.8, 1.38), (O - 2.3, -3.9, 1.65), (O - 2.15, -.8, 1.40)))
        raju.pose(t)
        if i == 0:
            k = ss(t, less - .1, less + .35); s = pop(t, P[0] + .5); fl = PI * ss(t, less - .25, less + .15); q_ = Quaternion((0, 0, 1), fl) @ SOUTH if fl < PI / 2 else Quaternion((0, 0, 1), fl + PI) @ SOUTH; new = fl >= PI / 2; bill('b', (-.35, -1.4, 1.42), q_, s * 1.75 * mix(1, .82, k), C5['after'] // 10 * 10 if new else 3240, GRN if new else RED)
            tag('5 kW', *at((1.8, .8, 2.02)), .13, WHT, BLU, pop(t, .2)); tag('हर महीने का औसत बिल', -.1, .84, .10, INK, WHT, pop(t, .4)); note('4 kW से 5 kW लोड का फ़िक्स्ड चार्ज शामिल', t, less + .4)
        else:
            for y in range(4):                          # one pile of notes for each year
                t0 = (a + .08 if y == 0 else b + .55 + .45 * y); u = ss(t, t0, t0 + .4); x = O - 1.05 + .98 * y
                if u > .02: stack(f'y{y}', x, .4, 0, C5['gain'] * 1.65, GRN, '#4cc486', 1, .72, 0, u); tag(f'साल {y + 1}', *at((x, 0, -.14)), .080, WHT, INK, pop(t, t0))
                if t > t0 and t < t0 + .5: coin(f'co{y}', (x, .2, .75 + 1.4 * (1 - ss(t, t0, t0 + .4))), (PI / 2, 0, t * 9), .13)
            if i == 1: tag('साल की बचत करीब ₹35,000', .22, .80, .13, WHT, GRN, pop(t, a + .25, b + .1)); tag('₹1,44,000  ÷  ₹35,000', .22, .82, .105, INK, WHT, pop(t, b + .3)); tag('करीब 4 साल', .22, .56, .15, WHT, GRN, pop(t, b + 2.45) * pulse(t, b + 2.8, .08))
            else: tag('इससे बेहतर?', .75, .62, .16, INK, YEL, pop(t, c + 1.3))
    return f, [(P[0] + .5, 'paper'), (less - .1, 'whoosh'), (less + .2, 'ding'), (a + .25, 'coin')] + [(b + .55 + .45 * y, 'coin') for y in (1, 2, 3)] + [(b + 2.45, 'ding'), (c + 1.3, 'pop')]

# ---------- 10 kW ----------
def slider(x, y, s, v, lay=9):
    if s < .02: return
    card('sl', x, y, 1.30, .40, PAPER, s, lay); T('बची यूनिट का रेट', x - .58 * s, y + .10, .070, INK, s, 'l', lay + 2); bar('sr', x - .55 * s, y - .115, x + .55 * s, y - .095, '#b9c3d0', lay + 1); u = (v - 2) / 6; hud(nm('sk'), ('card', 2, 2, 1), BLU, x + (-.55 + 1.1 * u) * s, y - .105, .05 * s, 0, lay + 3); T(f'₹{v:.2f}', x + .58 * s, y + .10, .10, BLU, s, 'r', lay + 2, k='v')
def s11(P, D):
    plaza(0, '#e9dcc0', 3); a, b, c, d, e, z = P[1:7]; g = .46; hx = .15; H10.fix('h', (hx, .6, 0), 0, g); Kit(pole('p', 3.25, -.2, 3.2)).fix('pl'); w10, w3 = C10['years'], F.case(10, F.APPC_LOW)['years']
    raju.play([(0, 0, X(x=-2.75, y=-1.2, yaw=.4, lh=(-.02, .34, -.10), rh=(.02, .34, -.06), mouth='grin', eye=1.15, brow=.9, gaze=(.8, .5), look=.2)), (.9, .3, X(lh=(.02, .34, -.05), rh=(-.02, .34, -.11))), (1.3, .3, X(lh=(-.02, .34, -.10), rh=(.02, .34, -.06))), (2.2, .4, X(rh='up', lh='up', eye=1.25)), (a, .4, X(lh='rest', rh='present', eye=1)), (b, .4, X(rh='open', gaze=(.9, .2))),
               (c, .4, X(gaze=(.7, .7), rh='think', lh='think', mouth='flat')), (c + 1.3, .3, X(lh='cheek', rh='cheek', eye=1.45, brow=1.4, mouth='o', lean=-.12)), (d, .4, X(lean=0, eye=1.1, lh='hip', rh='point', worry=.7, brow=.4, mouth='wavy')), (e, .5, X(rh='chin', lh='think', eye=1, worry=.3, mouth='flat', gaze=(.8, .3))), (z, .3, X(rh='flail', lh='flail', eye=1.5, brow=1.4, worry=1, mouth='wavy', lean=-.18, shake=.4)), (z + 1.3, .5, X(lean=.10, lh='rest', rh='rest', shrug=-.6, shake=0, eye=1, mouth='sad', nod=.16, gaze=(0, -.6)))])
    def f(t):
        i = shots(t, D, (-1, (-1.6, -9.0, 3.4), (-.25, 0, 1.25), (-1.2, -8.4, 3.2), (-.2, 0, 1.28)), (a - .05, (.9, -8.2, 4.4), (.35, .6, 1.15), (.6, -8.4, 4.2), (.25, .6, 1.18)), (c - .05, (-1.3, -7.6, 2.3), (-.35, 0, 1.18), (-1.1, -7.3, 2.25), (-.30, 0, 1.2)), (d - .05, (1.0, -4.2, 1.35), (-.35, .3, 1.02), (.8, -3.9, 1.3), (-.40, .3, 1.02)), (e - .05, (-.6, -8.2, 2.6), (-.3, 0, 1.18), (-.5, -7.9, 2.5), (-.3, 0, 1.18)))
        raju.pose(t); load = 4 + 6 * ss(t, d + .7, d + 1.7); meter('mt', (-.56, .42, .88), f'{load:.0f} kW', .70 if i == 3 else .42, False, 'स्वीकृत लोड', '')
        if a <= t < c: skysun(t, 1.4, .80, .35); flow('fa', [(hx - .6, 1.2, 2.1), (hx - 2.0, 1.0, 2.0), (hx - 2.0, .3, 1.0), (hx - 1.1, .25, .8)], t, YEL, 1.4, .34, .06) if t > a + .8 else 0; flow('fb', [(hx + .4, 1.2, 2.1), (hx + 1.9, .8, 2.0), (3.25, -.2, 2.8), (6.6, -.2, 3.0)], t, '#37d67a', 1.6, .34, .07) if t > a + .8 else 0
        if i == 0: tag('10 kW?', .15, .80, .17, WHT, BLU, pop(t, P[0] + 2.0))
        if i == 1: tag('10 kW: 1,000 यूनिट / महीना', .1, .84, .12, WHT, BLU, pop(t, a + .3)); tag('500 घर की', -.95, .52, .11, INK, YEL, pop(t, b + .1)); tag('500 ग्रिड की', 1.15, .52, .11, WHT, GRN, pop(t, b + 1.0))
        if i == 2: card('eq', .14, .82, 3.0, .32, PAPER, pop(t, c), 3); tag('₹5,50,000', -.95, .82, .105, WHT, RED, pop(t, c + .1)); T('−', -.49, .82, .13, INK, pop(t, c + .45)); tag('₹1,56,000', -.04, .82, .105, WHT, GRN, pop(t, c + .45)); T('=', .42, .82, .13, INK, pop(t, c + .9)); tag('₹3,94,000', 1.02, .82, .15, WHT, RED, pop(t, c + 1.0) * pulse(t, c + 1.4)); tag('जेब से', 1.02, .56, .09, WHT, INK, pop(t, c + 1.2))
        if i == 3: tag('फ़िक्स्ड चार्ज: ₹200 से ₹1,000 / महीना', .1, .82, .115, WHT, RED, pop(t, d + 1.5)); note('4 kW लोड बढ़कर 10 kW हो, तो। टैक्स अलग।', t, d + 1.6)
        if i == 4:
            v = mix(F.APPC, F.APPC_LOW, ss(t, z + .3, z + 1.1)); slider(1.02, .72, pop(t, e + .2), v, 9); y0 = -.55; card('yr', .42, y0 - .02, 2.10, .52, PAPER, pop(t, e + 1.25), 9); yrs = mix(w10, w3, ss(t, z + .3, z + 1.1)) * ss(t, e + 1.4, e + 2.8)
            if t > e + 1.4:
                X0 = -.52; W_ = 1.88; bar('yb', X0, y0 - .06, X0 + W_ * yrs / 10, y0 + .06, RED if t > z + .5 else '#f0812b', 12); T('पैसा वापस आने में', X0, y0 + .15, .070, INK, 1, 'l', 13)
                for j in range(0, 11, 2): T(str(j), X0 + W_ * j / 10, y0 - .16, .060, '#5b6678', 1, layer=13)
            tag('करीब सवा 6 साल', 1.02, .30, .125, WHT, '#f0812b', pop(t, e + 3.1, z + .1)); tag('साढ़े 9 साल!', 1.02, .30, .16, WHT, RED, pop(t, z + 1.05) * pulse(t, z + 1.4)); note('₹6.50 दिल्ली नीति का उदाहरण है। असली रेट DERC तय करता है।', t, e + .4)
        wipe(t, D, True, False)
    return f, [(P[0] + 2.0, 'pop'), (a + .3, 'meter'), (b + .1, 'pop'), (b + 1.0, 'pop'), (c + .1, 'calc'), (c + .45, 'calc'), (c + 1.0, 'cash'), (d + .7, 'meterrun'), (d + 1.5, 'thud'), (e + .2, 'slide'), (e + 3.1, 'ding'), (z + .3, 'slide'), (z + 1.05, 'sad')]

# ---------- the idea: 3 kW ----------
def s12(P, D):
    plaza(0, '#e6efd9', 1); O = 100; studio(O, '#b5d2ef', '#c6d5e5'); a, b, c, d, e, y, w, z = P[1:9]; H3.fix('h', (1.55, .9, 0), 0, .46)
    raju.play([(0, 0, X(x=-1.0, y=-2.0, lh='chin', rh='think', gaze=(.7, .8), tilt=.12, mouth='flat', worry=.3)), (.0, .22, X(lh='rest', rh='palm', tilt=0, gaze=(0, 0), eye=1.35, brow=1.3, worry=0, mouth='o')), (a - .15, .3, X(rh='up', gaze=(0, .9), eye=1.3, mouth='grin')), (a + .9, .4, X(rh=(.24, .34, .20), gaze=(0, 0), eye=1.1)), (a + 1.6, .4, X(rh='open', lh='open')),
               (b, .7, X(x=-2.3, y=-1.2, yaw=.4, rh='rest', lh='rest', gaze=(.8, .4))), (b + .75, .35, X(rh='present')), (c, .4, X(rh='up')), (d, .3, X(lh='cheek', rh='cheek', eye=1.4, brow=1.3, mouth='o')), (d + 1.0, .4, X(rh='open', lh='rest', eye=1, brow=.6, mouth='smile')), (e + .6, .5, X(rh=(.20, .36, -.02), lh=(-.10, .36, -.10), gaze=(.3, -.6), nod=.1)), (y, .4, X(nod=0, gaze=(.4, .2), rh='fist', lh='fist', mouth='grin', brow=1)), (y + 1.2, .25, X(rh='up', lh='up', crouch=.12)), (y + 1.5, .3, X(crouch=0)),
               (w - .02, .02, X(x=O - 2.6, y=-.7, yaw=.35, rh='open', lh='rest', gaze=(.8, .3), mouth='smile', brow=.5, keep=True)), (w + 1.5, .4, X(rh='point')), (z, .4, X(rh='up', gaze=(.8, .8), look=.2)), (z + 1.6, .4, X(rh='hip', lh='hip', mouth='grin', gaze=(.6, .3)))])
    def f(t):
        i = shots(t, D, (-1, (-.75, -6.2, 1.6), (-.75, -2, 1.62), (-.72, -5.7, 1.6), (-.72, -2, 1.68), .8), (a + 1.5, (-.7, -5.7, 1.65), (-.7, -2, 1.66), (-.3, -7.8, 2.2), (.0, 0, 1.22), 1.4), (w - .05, (O - .1, -7.4, 2.3), (O, 0, 1.32), (O, -7.1, 2.2), (O, 0, 1.32)))
        raju.pose(t); hudveil('dk', '#0b1540', .55 * ss(t, -.1, .15) * (1 - ss(t, a - .15, a + .1)), layer=-2)
        if t < b + .5: s = pop(t, a - .15, b + .1); bulb('bl', raju.head + V((0, 0, .66)), 1.15 * s)
        if i < 2 and t < b: tag('रुकिए...', .85, .50, .19, INK, YEL, pop(t, .05, a - .25)); tag('सिर्फ़ 3 kW?', .95, .52, .17, WHT, BLU, pop(t, a + .5, b - .05))
        if b <= t < w:
            card('cl', .98, .20, 1.44, 1.36, PAPER, pop(t, b + .2)); L_ = .34; R_ = 1.63
            for j, (n, v, co, t0) in enumerate((('खर्च', '₹1,80,000', RED, b + .4), ('सब्सिडी', '− ₹1,56,000', GRN, c + .2), ('जेब से', '₹24,000', RED, d + .5))):
                Y = .71 - .22 * j; s = pop(t, t0); hot = t0 <= t < (c, d, e)[j]
                if hot or j == 2: card(f'cb{j}', .98, Y, 1.36, .20, '#fff0b8' if j < 2 else ('#fde3e3' if not hot else YEL), s, 4, .03, None)
                T(n, L_, Y, .082, INK, s, 'l'); T(v, R_, Y, .105 if j < 2 else .125, co, s, 'r')
            bar('c1', L_, .375, mix(L_, R_, ss(t, d, d + .4)), .383, INK, 6)
            s = pop(t, e + .3); T('साल की बचत', L_, .02, .082, INK, s, 'l'); T('₹25,700', R_, .02, .12, GRN, s, 'r'); s = pop(t, y + .3); card('cr', .98, -.28, 1.36, .28, GRN, s * pulse(t, y + .7, .05), 4, .04, None); T('1 साल से कम में वापस!', .98, -.28, .108, WHT, s)
            if e + .5 < t < y: [coin(f'co{j}', raju.R.lerp(raju.L, .5) + V((.22 + .1 * math.sin(j * 2.2), -.15, .08 + .22 * math.sin(PI * ((t * 1.3 + j * .25) % 1)))), (PI / 2, 0, t * 6 + j), .075) for j in range(4)]
            note('दोनों सब्सिडी पूरी मिलने पर', t, c + .5)
        if t >= w:
            if t < z:                               # the subsidy covers most of 3 kW, about half of 5 kW
                for j, C in enumerate((C3, C5)):
                    x = O - .55 + 1.75 * j; t0 = w + .15 + .35 * j; u = ss(t, t0, t0 + .5)
                    if u > .02: h = stack(f'o{j}', x, .4, 0, C['own'] * .66, '#e9606a', '#f0868d', 1, 1.0, 0, u); stack(f's{j}', x, .4, h, C['subsidy'] * .66, GRN, '#4cc486', 1, 1.0, 0, u); tag(f"{C['kw']} kW", *at((x, 0, -.24)), .095, WHT, INK, pop(t, t0)); tag('सब्सिडी ₹1,56,000', *at((x, 0, h + C['subsidy'] * .33 / 1e5)), .058, WHT, '#14693c', pop(t, t0 + .5), k=f'{j}'); tag('जेब से ' + inr(C['own']), *at((x, 0, max(.10, h / 2))), .058, WHT, RED, pop(t, t0 + .7))
                tag('सब्सिडी 3 kW पर ही पूरी', .35, .84, .125, WHT, GRN, pop(t, w + 1.2)); note('अधिकतम सब्सिडी मानकर', t, w + .6)
            else:                                   # 500 units by price; solar takes them from the top
                cut = ss(t, z + 1.0, z + 1.9)
                for j, (lo, hi, rate, co) in enumerate(((0, 200, '₹3', '#8fd3ae'), (200, 400, '₹4.50', '#ffb648'), (400, 500, '₹6.50', '#e9606a'))):
                    u = ss(t, z + .1 + .12 * j, z + .4 + .12 * j); k = .0042; cutlo = mix(500, 200, cut); top = min(hi, cutlo) if cut else hi
                    if top > lo + 1 and u > .02: put(f'q{j}', 'cube', co, (O - .35, .4, (lo + top) / 2 * k), sc=(1.25, .7, (top - lo) * k * u))
                    if u > .5 and top > lo + 1: X_, Y = at((O - .35, 0, (lo + hi) / 2 * k)); tag(f'{lo + 1}–{hi} यूनिट', X_, Y, .062, INK, WHT, u, k=f'{j}') if top > (lo + hi) / 2 else 0; tag(rate + ' / यूनिट', X_ + .62, Y, .080, WHT, (GRN, '#d97d12', RED)[j], u)
                if cut: put('sb', 'cube', BLU, (O + 1.75, .4, 200 * .0042 + 300 * .0042 * cut / 2), sc=(.9, .6, 300 * .0042 * cut)); tag('3 kW सोलर\n300 यूनिट', *at((O + 1.75, 0, 200 * .0042 + .63)), .085, WHT, INK, pop(t, z + 1.8))
                tag('सबसे महँगी यूनिट पहले कटती है', .2, .86, .115, INK, YEL, pop(t, z + 1.2)); note('DERC का घरेलू रेट, सरचार्ज और टैक्स से पहले', t, z + .5)
    return f, [(0, 'stop'), (a - .1, 'idea'), (a + .5, 'pop'), (b + .1, 'steps'), (b + .4, 'calc'), (c + .2, 'calc'), (d + .5, 'cash'), (e + .3, 'coin'), (y + .3, 'tada'), (w + .2, 'whoosh'), (w + 1.2, 'ding'), (z + .1, 'pop'), (z + 1.0, 'slide'), (z + 1.8, 'ding')]

# ---------- side by side ----------
HOMES = ((H3, C3, '3 kW'), (H5, C5, '5 kW'), (H10, C10, '10 kW'))
def s13(P, D):
    plaza(0, seed=5); O = 100; studio(O, '#f4e3c6', '#e3d2b4'); p = P; xs = (-1.05, 1.12, 3.29); z = p[6]; g = .27; HX = (-.42, .43, 1.28)
    raju.play([(0, 0, X(x=-3.1, y=.2, yaw=.35, rh='present', gaze=(.7, .3))), (p[1], .4, X(rh='open')), (p[2], .4, X(rh='think', lh='think', gaze=(.6, 0))), (p[3], .4, X(rh='point', lh='rest', mouth='grin')), (p[4], .4, X(gaze=(1, .3), look=.4, rh='chin')), (p[5], .4, X(rh='up', lh='up', look=.1, mouth='grin', brow=1)), (p[5] + 1.7, .4, X(lh='hip', rh='hip')),
               (z - .02, .02, X(x=O - 2.55, y=-.8, yaw=.3, rh='scratch', lh='hip', gaze=(.5, .4), tilt=.1, mouth='flat', brow=.5, look=.1, keep=True)), (p[7], .4, X(rh='open', tilt=0, gaze=(.8, .1))), (p[7] + 3.2, .3, X(lh='cheek', rh='cheek', eye=1.45, brow=1.4, mouth='o')), (p[7] + 4.6, .5, X(lh='think', rh=(.24, .30, .20), eye=1, brow=.3, look=-.15, mouth='flat'))])
    rows = (('लगाने का खर्च', [inr(c['cost']) for _, c, _ in HOMES], RED, p[1]), ('सब्सिडी (तक)', [inr(c['subsidy']) for _, c, _ in HOMES], GRN, p[2]), ('जेब से', [inr(c['own']) for _, c, _ in HOMES], RED, p[3]), ('साल का फ़ायदा', ['₹25,700', '₹34,900', '₹62,000'], GRN, p[4]), ('पैसा वापस', ['1 साल से कम', '4 साल', 'सवा 6 साल'], INK, p[5])); best = {2: 0, 3: 2, 4: 0}
    def f(t):
        i = shots(t, D, (-1, (.05, -7.6, 1.7), (.05, .6, .36), (.05, -7.4, 1.7), (.05, .6, .36), 5), (z - .05, (O - .1, -7.0, 2.1), (O, 0, 1.25), (O, -6.7, 2.05), (O, 0, 1.25)))
        raju.pose(t)
        if i == 0:
            for j, (h, C, n) in enumerate(HOMES):
                u = bounce_up(t, .05 + .15 * j) if t > .05 + .15 * j else 0
                if u: h.put(f'h{j}', (xs[j], .9, -1.6 * (1 - u)), 0, g)
                tag(n, HX[j], .86, .12, WHT, BLU, pop(t, .5 + .3 * j)); puff(f'pf{j}', (xs[j], .4, 0), t, .3 + .15 * j, .7)
            card('tb', .0, -.47, 3.46, .98, PAPER, pop(t, p[1] - .35), 3)
            for k, (n, vals, co, t0) in enumerate(rows):
                y = -.085 - .192 * k; hot = t0 - .05 <= t < (rows[k + 1][3] if k < 4 else D)
                if hot: card(f'r{k}', 0, y, 3.38, .182, '#fff0b8', 1, 5, .02, None)
                T(n, -1.68, y, .072, INK, pop(t, t0), 'l', 9)
                for j, v in enumerate(vals):
                    s = pop(t, t0 + .15 + .22 * j); win = best.get(k) == j
                    if win and t > t0 + 1.2: card(f'w{k}', HX[j], y, .80, .168, GRN, pop(t, t0 + 1.2), 7, .04, None); T(v, HX[j], y, .088, WHT, 1, layer=11, k=f'w{k}')
                    else: T(v, HX[j], y, .088, co, s, layer=10, k=f'{k}{j}')
        else:
            a7 = p[7]; u1 = ss(t, z + .2, z + .8); u2 = ss(t, a7 + .5, a7 + 1.1)
            stack('big', O - .35, .4, 0, 120000 * 1.4, '#e9606a', '#f0868d', 1, 1.2, 0, u1) if u1 > .02 else 0; stack('sm', O + 1.75, .4, 0, 9000 * 1.4, GRN, '#4cc486', 1, 1.2, 0, u2) if u2 > .02 else 0
            tag('5 kW के लिए\n₹1,20,000 ज़्यादा', *at((O - .35, 0, 1.95)), .092, WHT, RED, pop(t, z + .7)); tag('साल में सिर्फ़\n₹9,000 ज़्यादा बचत', *at((O + 1.75, 0, .66)), .092, WHT, GRN, pop(t, a7 + 1.0)); tag('वापसी में करीब 13 साल!', .30, .84, .145, INK, YEL, pop(t, a7 + 3.3) * pulse(t, a7 + 3.7, .08))
        note('अनुमान: 500 यूनिट/महीना, 4 kW लोड, दोनों सब्सिडी पूरी, ग्रिड रेट ₹6.50', t, p[1] if i == 0 else z + .4, y=-.90 if i else -1.2)
        if i == 0: tag('अनुमान: 500 यूनिट/महीना, पूरी सब्सिडी, ग्रिड रेट ₹6.50', .43, .675, .052, WHT, INK, pop(t, p[1]), 6)
        wipe(t, D, True, False)
    return f, [(.05 + .15 * j, 'rise') for j in range(3)] + [(r[3] + .15 + .22 * j, 'card') for r in rows for j in range(3)] + [(p[3] + 1.2, 'ding'), (p[4] + 1.2, 'ding'), (p[5] + 1.2, 'tada'), (z + .2, 'thud'), (p[7] + .5, 'coin'), (p[7] + 3.3, 'boing')]

# ---------- what can change ----------
GRIP = V((-.10, -1.0, .42))
def s14(P, D):
    roof(400); room(0); O = 400; a, b, c, d = P[1:5]; sysk = Kit(rack('r', 3, -1.6, 0, 0) + modules('m', 3, -1.6, 0, 0)); sysk.fix('sys', (O + 1.2, 3.2, .02)); ct, st_ = math.cos(TILT), math.sin(TILT)
    wipe_x = lambda t: O + .95 + .33 * math.sin((t - b) * 4.2); wipe_v = lambda t: 1.0 + .25 * math.sin((t - b) * 2.1)
    mop = lambda t: V((wipe_x(t), 3.2 + wipe_v(t) * ct - .06, .37 + wipe_v(t) * st_ + .10))
    raju.play([(0, 0, X(x=O - 1.9, y=1.6, yaw=.15, rh='palm', lh='rest', mouth='flat', brow=.4)), (.9, .4, X(rh='open')), (a, .4, X(rh=(.24, .34, .20), worry=.5)), (a + 2.4, .4, X(rh='open', lh='open', worry=.7, shrug=.5)),
               (b - .02, .02, X(x=O + .75, y=2.45, yaw=2.6, look=-.5, rh=lambda t: mop(t) + GRIP * 1.12, lh=lambda t: mop(t) + GRIP * 1.40, worry=0, shrug=0, mouth='smile', lean=.10, keep=True)), (c - .02, .02, X(x=-1.75, y=-.5, yaw=.5, look=0, lean=0, rh='point', lh='rest', gaze=(.8, .3), keep=True)), (c + 1.6, .4, X(rh='chin', lh='think')), (d - .02, .02, X(x=-1.75, y=-.6, yaw=.3, rh='present', lh='rest', gaze=(.8, .2), brow=.6)), (d + 1.6, .4, X(rh='up', brow=1)), (d + 3.0, .4, X(rh=(.24, .34, .20)))])
    raju.ground = None
    def f(t):
        i = shots(t, D, (-1, (O - .4, -4.9, 2.5), (O - .4, 2.4, 1.38), (O - .4, -4.4, 2.4), (O - .45, 2.4, 1.40)), (b - .04, (O + 4.1, -1.0, 2.8), (O + 1.0, 3.4, 1.12), (O + 3.8, -.8, 2.7), (O + 1.0, 3.4, 1.14)), (c - .04, (-.1, -5.0, 1.7), (-.1, 0, 1.42), (-.1, -4.7, 1.7), (-.1, 0, 1.42)), (d - .04, (-.3, -5.4, 1.75), (-.2, 0, 1.42), (-.25, -4.9, 1.7), (-.15, 0, 1.44)))
        raju.pose(t)
        if i == 0:
            tag('ध्यान दीजिए', 0, .82, .13, INK, YEL, pop(t, .15, a)); s = pop(t, a + .1); tag('दिल्ली की सब्सिडी न मिली, तो 3 kW:', .1, .84, .095, WHT, INK, s); tag('जेब से ₹1,02,000', -.42, .58, .115, WHT, RED, pop(t, a + 1.0)); tag('करीब 4 साल', .72, .58, .125, WHT, '#f0812b', pop(t, a + 3.1) * pulse(t, a + 3.5))
        if i == 1:
            m = mop(t); q = Quaternion((1, 0, 0), TILT); put('mp', 'cube', '#5db7f5', m, q, (.46, .16, .09)); line('mh', m, m + GRIP * 1.62, .022, '#c98d52')
            for j in range(7): u = (t * 1.4 + j / 7) % 1; put(f'dr{j}', 'ball', '#8fd0ff', m + V((.22 * math.sin(j * 2.4), .05 + .2 * u, .10 + .22 * u - .45 * u * u)), sc=.026 * math.sin(PI * u) + .001, shadow=False)
            tag('सफ़ाई और मरम्मत का खर्च अलग', 0, .82, .12, INK, YEL, pop(t, b + .1)); note('सरकारी योजना में पहले 5 साल का रखरखाव वेंडर की ज़िम्मेदारी', t, b + .2)
        if i == 2:
            k = ss(t, c + .9, c + 1.3); k2 = ss(t, c + 1.35, c + 1.8); static('ivp', 'cube', '#d9c39d', (.35, 1.07, 1.55), sc=(.95, .04, 1.15)); 
            if k < 1: inverter('old', (.35, .90 - .6 * k, 1.55 - 1.5 * k * k), 1.15)
            if k2 > .01: inverter('new', (.35 + 2.4 * (1 - k2), .90, 1.55), 1.15); R.tick('ok', *at((.88, .8, 2.02)), .07, pop(t, c + 1.95), 9)
            tag('इन्वर्टर: 10 से 12 साल', 0, .82, .13, INK, YEL, pop(t, c + .1))
        if i == 3:
            s = pop(t, d + .1); x, z = .55, 1.62
            if s: put('cal', 'cube', '#ffffff', (x, .98, z), sc=(1.5 * s, .05, 1.35 * s)); put('cah', 'cube', RED, (x, .95, z + .52 * s), sc=(1.5 * s, .05, .33 * s)); text3('cm', 'फ़रवरी 2027', WHT, (x, .915, z + .52 * s), size=.19 * s); text3('cd', '28', INK, (x, .945, z - .12 * s), size=.66 * s); [put(f'rg{j}', 'rod', INK, (x - .4 + .8 * j, .93, z + .62), sc=(.03, .03, .16)) for j in range(2)]
            u = ss(t, d + 2.3, d + 2.8)
            if u > .01: path('ci', [(x + .52 * math.cos(q_), .90, z - .12 + .40 * math.sin(q_)) for q_ in np.linspace(.3, .3 + 2 * PI, 26)], .022, RED, u)
            tag('दिल्ली पोर्टल पर आखिरी तारीख', 0, .84, .12, INK, YEL, pop(t, d + .1)); note('solar.delhi.gov.in पर दिसंबर 2026 में देखा। सीमित संख्या, पहले आओ पहले पाओ।', t, d + .5)
        wipe(t, D, True, False)
    return f, [(.15, 'pop'), (a + 1.0, 'calc'), (a + 3.1, 'thud'), (b, 'wash'), (c + 1.0, 'slip'), (c + 1.75, 'thud'), (c + 1.95, 'ding'), (d + .1, 'paper'), (d + 2.3, 'pen')]

# ---------- the answer ----------
def s15(P, D):
    plaza(0, seed=2); a, b, c = P[1:4]; xs = (-2.3, .35, 3.0); g = .33; go = c - 1.5; big = c + 1.35
    raju.play([(0, 0, X(x=-.98, y=-1.7, rh='open', lh='open', brow=.5)), (.9, .4, X(rh='chin', lh='think', gaze=(.6, .6))), (1.9, .4, X(rh='open', lh='rest', gaze=(0, 0), tilt=.06)), (a, .5, X(tilt=0, lh=(-.50, .20, .10), rh='rest', look=-.5, gaze=(-.8, .3), mouth='grin')), (b, .5, X(rh='present', lh='rest', look=.5, gaze=(.8, .3), mouth='smile')), (go + .45, .7, X(rh='rest', look=0, gaze=(0, 0))),
               (c, .4, X(rh=(.24, .34, .20), brow=.8)), (big - .35, .3, X(crouch=.18, rh='hip', lh='hip')), (big, .25, X(crouch=0, rh='up', lh='up', mouth='grin', eye=1.2, brow=1.2)), (big + .9, .4, X(lh=(-.46, .16, -.02), rh='hip', eye=1.05, side=-.06))])
    def f(t):
        i = shots(t, D, (-1, (.2, -9.6, 2.7), (.3, 0, 1.12), (.2, -8.9, 2.5), (.3, 0, 1.12)), (a - .05, (-1.1, -6.6, 2.0), (-1.5, 0, 1.15), (-1.2, -6.2, 1.9), (-1.6, 0, 1.15)), (b - .05, (.4, -7.4, 2.2), (.25, 0, 1.15), (.4, -7.0, 2.1), (.25, 0, 1.15)), (c - .08, (-.7, -5.8, 1.7), (-1.35, -.6, 1.44), (-.9, -5.5, 1.65), (-1.45, -.6, 1.46)))
        raju.pose(t)
        for j, (h, C, n) in enumerate(HOMES): h.fix(f'h{j}', (xs[j], .6, 0), 0, g) if R.frame == 1 else 0; X_, Y = at((xs[j], .3, 1.98)); tag(n, X_, Y, .11, WHT, BLU, 1 if i in (0, 2) or (i == 1 and j == 0) else 0)
        if i == 0: tag('बड़ा = सबसे जल्दी वापस?', .1, .81, .12, INK, YEL, pop(t, .9)); R.tick('no', .1 + .82, .81, .07, pop(t, 3.0), 12, False)
        if i == 1: tag('सबसे जल्दी वापस: 3 kW', 0, .82, .13, WHT, GRN, pop(t, a + .8))
        if i == 2: tag('बिल ज़्यादा कम: 5 kW', 0, .84, .13, WHT, GRN, pop(t, b + .9)); tag('₹330 / महीना', *at((xs[1], -.2, .2)), .085, WHT, GRN, pop(t, b + 1.4)); tag('₹1,090 / महीना', *at((xs[0] - .25, -.2, .2)), .080, WHT, INK, pop(t, b + 1.4))
        if i == 3:
            tag('राजू का फ़ैसला: 3 kW', .0, .80, .155, WHT, GRN, pop(t, big) * pulse(t, big + .35, .08)); confetti('cf', (-1.5, -1.4, .7), t, big)
        note('राजू के हिसाब का नतीजा। आपका हिसाब अलग हो सकता है।', t, a)
    return f, [(.9, 'pop'), (3.0, 'stamp'), (a + .8, 'ding'), (b + .9, 'ding'), (go + .5, 'steps'), (big, 'tada')]

# ---------- over to you ----------
def s16(P, D):
    street(0); a, b, c = P[1:4]; k = Kit(solar(3, 0)); k.fix('sys', (0, 0, 6.55)); sub = c + 1.6; press = c + 3.2
    raju.play([(0, 0, X(x=-1.75, y=-7.1, yaw=.1, rh='palm', mouth='grin', brow=.9, eye=1.1)), (.9, .4, X(rh='present', gaze=(.8, .4), look=.25, eye=1)), (a + 1.2, .4, X(rh='point')), (b, .4, X(rh='open', lh='open', gaze=(0, 0), look=0)), (b + 1.3, .4, X(rh='up', lh='hip')), (c, .4, X(rh='present', lh='rest', gaze=(.8, .5), look=.25)), (press - .2, .35, X(rh='up', lh='up', look=0, gaze=(0, 0))), (press + 1.0, .5, X(rh=(.42, .10, .42), lh='hip')), (press + 1.6, .3, X(rh=(.30, .10, .46))), (press + 1.9, .3, X(rh=(.46, .10, .40))), (press + 2.2, .3, X(rh=(.30, .10, .46))), (press + 2.5, .4, X(rh='hip'))])
    typed = 'लखनऊ, 350 यूनिट'
    def f(t):
        shots(t, D, (-1, (.4, -14.2, 1.9), (-.1, -5, 1.72), (.2, -13.0, 1.8), (-.15, -5, 1.70)), (c - .05, (.2, -17.0, 3.0), (.35, -3, 2.62), (.1, -16.2, 2.9), (.35, -3, 2.62)))
        raju.pose(t); s = pop(t, a + .1, c - .15)
        if s:
            card('cm', .72, .34, 1.72, .62, PAPER, s, 6); T('कमेंट कीजिए', -.06, .53, .085, GREY, s, 'l', 9); card('cf', .72, .23, 1.58, .26, '#eef2f6', s, 7, .05, None); n = ('शहर?', 'शहर, यूनिट?', typed)[(t > a + .9) + (t > a + 1.9)]; T(n, .0, .23, .120, INK if n == typed else '#8a95a3', s, 'l', 10)
        tag('अगला हिसाब आपके शहर का?', .72, -.12, .10, INK, YEL, pop(t, b + .2, c - .15)); s = pop(t, c + .5)
        if s:
            card('ch', .66, .56, 1.86, .36, PAPER, s, 6, .08); card('ci', -.06, .56, .28, .20, RED, s, 8, .06, None); hud(nm('tri'), 'tri', WHT, -.055, .56, .095 * s, 0, 10); T('InfoCapsule4U', .82, .56, .165, INK, s)
        q = 1 - .1 * ss(t, press, press + .08) * (1 - ss(t, press + .14, press + .3)); done = t > press + .1; tag('सब्सक्राइब किया' if done else 'सब्सक्राइब', .66, .16, .15, WHT, GREY if done else RED, pop(t, sub) * q)
        u = ss(t, press - .8, press - .1)
        if press - .9 < t < press + 1.6: hud('cu', 'arrow', WHT, mix(1.6, .95, u), mix(-.5, .13, u), .19 * q, layer=14); hud('cub', 'arrow', INK, mix(1.6, .95, u) - .011, mix(-.5, .13, u) + .018, .222 * q, layer=13)
        confetti('cf', (.4, -8.2, 1.4), t, press + .1, 40, 3.4); e = pop(t, P[-1] + .2)
        tag('आवाज़: Sarvam AI', 0, -.80, .058, WHT, INK, e, 6); tag('यह जानकारी है, वित्तीय सलाह नहीं। नियम और रेट बदल सकते हैं।', 0, -.915, .058, WHT, INK, e, 6)
    return f, [(0, 'ding'), (a + .1, 'pop'), (a + .9, 'card'), (a + 1.9, 'card'), (b + .2, 'pop'), (c + .5, 'whoosh'), (sub, 'pop'), (press, 'click'), (press + .1, 'tada')]
# ---------- thumbnail (one frame) ----------
def thumb(P, D):
    plaza(0, seed=4); H3.fix('a', (.15, 1.6, 0), 0, .42); H10.fix('b', (3.85, 1.6, 0), 0, .42)
    raju.play([(0, 0, X(x=-1.95, y=-3.6, yaw=.12, lh='cheek', rh=(.52, .22, -.10), eye=1.55, brow=1.4, mouth='o', gaze=(.8, .2), tilt=-.08))])
    def f(t):
        shots(0, D, (-1, (0, -8.8, 1.9), (0, 0, 1.75))); raju.pose(0); bill('b', raju.R + V((.16, -.10, -.12)), Quaternion((0, 0, 1), .15) @ Quaternion((0, 1, 0), .08) @ SOUTH, .74, 3240, RED)
        tag('पैसा पहले कहाँ वापस?', .05, .76, .235, INK, YEL, 1); tag('3 kW', *at((.15, 1.0, 2.35)), .18, WHT, BLU, 1); tag('10 kW', *at((3.85, 1.0, 2.35)), .18, WHT, BLU, 1); tag('₹24,000', *at((.0, .3, .0)), .165, WHT, GRN, 1); tag('₹3,94,000', *at((3.55, .3, .0)), .165, WHT, RED, 1)
    return f, []
SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16]
