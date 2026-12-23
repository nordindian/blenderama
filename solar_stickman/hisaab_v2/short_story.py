# SPDX-License-Identifier: GPL-3.0-or-later
"""The vertical YouTube Short (SHORT=1): both homes stand on what they cost. 1 lakh rupees = .53 m of banknotes, so heights can be compared.
Same actor, sets, sounds and finance.py as the long film. Screen: x -.56..56, y -1..1; nothing important below y = -.70 or behind the buttons at the right."""
import finance as F, story as L
from world import *
from raju import raju
from short_script import S
C3, C5 = F.case(3), F.case(5); C3x = F.case(3, delhi=False); X = dict
LEADS = {1: .30}; TAILS = {1: .45, 2: .45, 3: .5, 4: .7, 5: .5, 6: 1.6}; SKY = {}
LAKH = .53; G = .235; HX = (-1.3, 1.3); HY = .9          # stage: left 3 kW, right 5 kW
H = {0: C3, 1: C5}; lakh = lambda v: v / 1e5 * LAKH; C5x = F.case(5, delhi=False); A3, A5 = lakh(C3['own']), lakh(C5['own']); SUB = lakh(C3['subsidy']); PINK = ('#e9606a', '#f0868d'); LIME = (GRN, '#4cc486')
assert C3['subsidy'] == C5['subsidy'] == 156000 and abs(C3x['own'] - 102000) < 1 and abs(C3x['years'] - 4) < .1

def captions(t, i, P, layer=20):
    """The spoken words in large type, page by page."""
    for j, l in enumerate(S[i]):
        a, b = P[j], P[j + 1] if j + 2 < len(P) else P[-1] + .35; pages = (l[1] or l[0]).split('|'); w = [sum(2.2 if c.isdigit() else 1 for c in p) for p in pages]; at_ = a
        for k, p in enumerate(pages):
            e = at_ + (b - a) * w[k] / sum(w)
            if at_ - .02 <= t < e - .02: tag(p, 0, -.585, .078, WHT, INK, .92 + .08 * ss(t, at_ - .02, at_ + .10), layer, k=f'{j}{k}')
            at_ = e
def title(s, t, t0, t1=1e9, fg=INK, bg=YEL, size=.105, y=.835): tag(s, 0, y, size, fg, bg, pop(t, t0, t1))
FULL = 'अनुमान: 500 यूनिट/महीना, दोनों सब्सिडी पूरी'
def assume(t, t0=-9, t1=1e9, s='अनुमान: दिल्ली, 500 यूनिट/महीना, 4 kW लोड', y=.665): tag(s, 0, y, .042, WHT, INK, pop(t, t0, t1), 6)
def pile(n, x, z0, h, cols, dx=0, s=1):
    """Bundles of banknotes that a house can stand on."""
    if h < .004 or s < .01: return
    m = max(1, round(h / .10))
    for i in range(m): put(f'{n}{i}', 'cube', cols[i % 2], (x + dx, HY + .92, z0 + h * (i + .5) / m), (0, 0, .012 * math.sin(i * 2.1)), (1.78 * s, 1.9 * s, h / m * .93))
def column(i, own, sub=0, green=0, out=0, back=0):
    """Home i on its money: own = height that Raju pays, sub = height of the subsidy, green: it is one, out: it leaves, back = height already earned back."""
    x = HX[i]; b = min(own, back); pile(f'gb{i}', x, 0, b, LIME); pile(f'ow{i}', x, b, own - b, PINK)
    if sub: pile(f'su{i}', x, own, sub, LIME if green else PINK, (-1 if i == 0 else 1) * 3.2 * out ** 2)
    z = own + sub * (1 - ss(out, .45, 1)); (L.H3, L.H5)[i].put(f'h{i}', (x, HY, z), 0, G); return z
def names(t, z, t0=-9, lit=None):
    for i in (0, 1): tag(('3 kW', '5 kW')[i], *at((HX[i], HY + .9, z[i] + 1.18), 0, .055), .078, WHT, BLU, pop(t, t0) * (1 + .10 * abs(math.sin(t * 5)) if lit == i else 1))
def under(i, dy): return at((HX[i], HY - .05, 0), (-.04, .04)[i], dy)                     # a place below the money of home i
def amount(i, s, t, t0, t1=1e9, col=RED, k=''): tag(s, *under(i, -.055), .066, WHT, col, pop(t, t0, t1), 9, k=k or f'{i}')
WIDE = ((0, -7.6, 4.0), (0, 0, .93)); STAND = dict(x=0, y=-2.0)

def s1(P, D):
    street(0); a = P[1]; r = a + 1.50; LOW = (.13, .40, -.34)
    raju.play([(0, 0, X(x=-.55, y=-7.3, lh=(-.13, .40, -.34), rh=LOW, nod=.18, gaze=(0, -.7), mouth='smile')), (-.28, .2, X(brow=.5)), (.02, .3, X(eye=1.5, brow=1.5, mouth='o', lean=-.14, shrug=.9, nod=.05, shake=1, crouch=.12)), (r - .5, .2, X(nod=.1)),
               (r, .5, X(y=-6.6, lean=-.52, keep=True, mouth='wavy', rh='flail', lh=(-.40, .30, -.16), eye=1.6, crouch=.2)), (r + .55, .35, X(lean=.30, side=.12, rh=(.55, .2, .1), crouch=.25)), (r + .95, .35, X(lean=0, side=0, crouch=0, shrug=.3, rh='rest', eye=1.25, brow=1, worry=.9, shake=.5, mouth='sad'))])
    def f(t):
        shots(t, D, (-1, (-.45, -12.4, 1.9), (-.55, -7, 1.22), (-.50, -10.9, 1.7), (-.55, -7, 1.24), 1.3), (a - .22, (1.1, -6.2, 1.95), (-.5, -7.6, 1.15), (.27, -7.07, 1.585), (-.535, -7.695, 1.235), .42), (r - .06, (.1, -11.4, 1.6), (-.42, -7, 1.16), (0, -10.9, 1.5), (-.45, -7, 1.16)))
        raju.pose(t); u = cl((t + .42) / .40); m = raju.L.lerp(raju.R, .5) if t < r else raju.L; near = a - .22 < t < r - .06; q = Quaternion((0, 0, 1), PI - .80 * near) @ Quaternion((1, 0, 0), math.radians(66 if t < r else 80)); home_ = m + V((.03, -.02, .34)) if near else m + V((0, -.02, .13)) if t < r else m + V((-.13, -.05, .10)); w = 1 - ss(u, 0, 1)
        loc = home_ + V((1.0 * w, -.4 * w, 1.2 * w)); q = Quaternion((0, 1, 0), 2.5 * w) @ q; bill('b', loc, q, .74 * (pulse(t, a + .2, .06) if near else 1))
        if not near: b = q @ Quaternion((0, 1, 0), PI); put('bk', 'cube', BLU, loc + b @ V((0, .255, .012)), b, (.46, .11, .01)); text3('bk', 'बिजली बिल', WHT, loc + b @ V((0, .255, .022)), b, .063); text3('bk', '₹₹₹', RED, loc + b @ V((0, -.02, .015)), b, .12)
        title('सोलर: 3 kW या 5 kW?', t, -9, a - .30)
        if t > r - .06: tag('₹3,240 !', 0, .62, .17, WHT, RED, pop(t, r + .02) * (1 + .02 * math.sin(t * 9)))
        captions(t, 0, P, 80 if near else 20)
    return f, [(-.3, 'paper'), (.02, 'boing'), (a - .22, 'whoosh'), (a + .2, 'thud'), (r, 'slip')]

def s2(P, D):
    plaza(0); b = P[1]; T0 = (.05, .35); one, two = b + .62, b + 1.75
    raju.play([(0, 0, X(**STAND, brow=.4, mouth='flat')), (.1, .4, X(lh='open', rh='open', brow=.8, mouth='smile')), (b - .1, .4, X(look=-.6, twist=-.2, gaze=(-.8, .4), lh=(-.50, .24, .16), rh='rest', mouth='flat')), (two - .35, .4, X(look=.6, twist=.2, gaze=(.8, .4), rh='scratch', lh='hip', tilt=.12, worry=.6, side=.06))])
    def f(t):
        shots(t, D, (-1, (0, -6.5, 3.3), (0, 0, .93), *WIDE, 1.6)); raju.pose(t)
        for i, k in enumerate((L.H3, L.H5)):
            u = L.bounce_up(t, T0[i]) if t > T0[i] else 0
            if u: k.put(f'h{i}', (HX[i], HY, -1.45 * (1 - u)), 0, G)
            puff(f'pf{i}', (HX[i], HY - .2, 0), t, T0[i] + .28, .7); tag(('3 kW', '5 kW')[i], *at((HX[i], HY + .9, 1.18), 0, .055), .078, WHT, BLU, pop(t, T0[i] + .5) * pulse(t, (one, two)[i], .25))
        title('3 kW या 5 kW?', t, -9, size=.13, y=.80); T('?', *at(raju.head + V((0, 0, .60))), .17, YEL, pop(t, two + .3) * (1 + .06 * math.sin(t * 8)), k='q'); captions(t, 1, P)
    return f, [(.05, 'rise'), (.35, 'rise'), (one, 'pop'), (two, 'pop'), (two + .3, 'boing')]

def s3(P, D):
    plaza(0); a, b, c, d = P[1:5]; up3, up5 = P[0] + 1.35, a + .55; gr, go = b + .9, b + 2.0
    raju.play([(0, 0, X(**STAND, look=.6, twist=.2, gaze=(.8, .4), rh='scratch', lh='hip', tilt=.12, worry=.6, side=.06, mouth='flat')), (.05, .4, X(look=-.45, twist=-.15, gaze=(-.8, .5), lh='point', rh='rest', tilt=0, side=0, worry=.2)), (a, .4, X(look=.45, twist=.15, gaze=(.8, .8), rh='point', lh='rest')), (a + 1.0, .3, X(lh='cheek', rh='cheek', eye=1.4, brow=1.3, mouth='o', worry=.8, lean=-.08)),
               (b, .4, X(look=0, twist=0, lean=0, gaze=(0, 0), rh='open', lh='open', eye=1.1, brow=.8, worry=0, mouth='smile')), (go - .2, .35, X(rh='up', lh='up', mouth='grin')), (c, .4, X(rh=(.50, .24, .12), lh='hip', look=.45, twist=.15, gaze=(.8, .3), mouth='flat', brow=.3)), (d - .1, .4, X(lh=(-.50, .24, .02), rh='rest', look=-.45, twist=-.15, gaze=(-.8, -.1), mouth='smile', brow=.9)), (d + 1.1, .3, X(look=0, twist=0, gaze=(0, 0), rh='up', lh='up', eye=1.35, brow=1.3, mouth='grin'))])
    def f(t):
        shots(t, D, (-1, *WIDE, (-.50, -7.0, 3.8), (-.40, 0, .95), 1.6), (a - .08, (.45, -7.0, 3.9), (.38, 0, 1.05), (.40, -7.4, 4.1), (.32, 0, 1.10)), (b - .08, *WIDE, (0, -7.9, 4.1), (0, 0, .93)), (d - .1, (-.35, -6.9, 3.5), (-.35, 0, .85), (-.35, -6.4, 3.2), (-.35, 0, .85)))
        raju.pose(t); g3, g5 = (ss(t, x, x + .9) for x in (up3, up5)); out = ss(t, go, go + .75); green = t > gr
        z = [column(i, (A3, A5)[i] * g, SUB * g if out < 1 else 0, green, out) for i, g in enumerate((g3, g5))]; names(t, z)
        title('लगाने का खर्च', t, .1, b - .1, WHT, RED); title('सब्सिडी: बराबर!', t, b + .1, c - .1, WHT, GRN); title('मेरी जेब से', t, c + .05, 1e9, INK, YEL); assume(t, .5, c - .1); assume(t, c + .15, s=FULL)
        amount(0, inr(C3['cost']), t, up3 + .3, c - .1); amount(1, inr(C5['cost']), t, up5 + .3, c - .1)
        for i in (0, 1):
            if gr < t < go + .5: tag('− ₹1,56,000 तक', *at((HX[i] + (-1 if i == 0 else 1) * 3.2 * out ** 2, HY - .1, (A3, A5)[i] + SUB * .5)), .052, INK, WHT, pop(t, gr + .1), k=f'm{i}')
        amount(1, inr(C5['own']), t, c + 1.5, k='o'); amount(0, inr(C3['own']), t, d + 1.05, col=GRN, k='p'); captions(t, 2, P)
        if t > d + 1.0: puff('pz', (HX[0], HY - .3, 0), t, d + 1.05, .8)
    return f, [(up3, 'slide'), (up3 + .3, 'calc'), (up5, 'slide'), (up5 + .5, 'cash'), (a + 1.0, 'boing'), (gr, 'ding'), (go, 'whoosh'), (go + .7, 'thud'), (c + 1.5, 'calc'), (d + 1.05, 'tada')]

def s4(P, D):
    plaza(0); a, b, c, d = P[1:5]; run = c + .7; yr = .62; q0 = d + .75
    raju.play([(0, 0, X(**STAND, rh='up', lh='up', eye=1.35, brow=1.3, mouth='grin')), (.05, .4, X(rh='open', lh='open', eye=1, brow=.6, mouth='smile')), (a, .4, X(look=.45, twist=.15, gaze=(.8, .3), rh='present', lh='hip')), (b, .4, X(look=-.45, twist=-.15, gaze=(-.8, .2), lh='present', rh='hip')), (c, .4, X(look=.45, twist=.15, gaze=(.8, .2), rh='chin', lh='think', mouth='flat', brow=.3)),
               (run + 2.0, .4, X(rh='open', lh='hip')), (d, .35, X(look=-.45, twist=-.15, gaze=(-.8, 0), lh='point', rh='rest', brow=1, mouth='grin')), (q0 + .5, .3, X(look=0, twist=0, gaze=(0, 0), lh='up', rh='up', crouch=.12, eye=1.3)), (q0 + .85, .3, X(crouch=0))])
    def f(t):
        shots(t, D, (-1, *WIDE, (0, -7.3, 3.8), (0, 0, .90)), (c - .08, (.45, -6.7, 3.5), (.40, 0, .85), (.42, -6.4, 3.3), (.38, 0, .82)), (d - .08, (-.42, -6.7, 3.4), (-.40, 0, .82), (-.38, -6.2, 3.1), (-.38, 0, .80)))
        raju.pose(t); n = cl((t - run) / (4.13 * yr)) * C5['years']; m = cl((t - q0) / .55) * C3['years']
        z = [column(0, A3, back=lakh(C3['gain']) * m), column(1, A5, back=lakh(C5['gain']) * n)]; names(t, z, lit=0 if t > q0 + .5 else None); assume(t, s=FULL)
        title('साल की बचत', t, .1, c - .1, WHT, GRN); title('पैसा वापस कब?', t, c + .02)
        amount(0, inr(C3['own']), t, -9); amount(1, inr(C5['own']), t, -9)
        for i, (t0, v) in enumerate(((b + .75, '+ ₹25,700 / साल'), (a + .75, '+ ₹35,000 / साल'))):
            tag(v, *under(i, -.172), .050, WHT, GRN, pop(t, t0, c - .1) * pulse(t, t0 + .2), 9)
            for j in range(4):
                u = (t - t0 - .09 * j) / .55
                if 0 < u < 1: coin(f'c{i}{j}', (HX[i] - .45 + .3 * j, HY - .35, z[i] + 1.0 + .6 * math.sin(PI * u) - .9 * u), (PI / 2, 0, t * 8 + j), .11)
        if t > run - .1: k = min(4, max(1, math.ceil(n - .15))); tag(f'साल {k}' if n < C5['years'] else 'करीब 4 साल', *under(1, -.175), .060, WHT, INK if n < C5['years'] else '#d97d12', pop(t, run - .1) * pulse(t, run + (k - 1) * yr, .10), 9)
        tag('1 साल से कम!', *under(0, -.175), .060, WHT, GRN, pop(t, q0 + .5) * pulse(t, q0 + .85), 9); captions(t, 3, P)
    return f, [(a + .75, 'coin'), (b + .75, 'coin')] + [(run + yr * j, 'coin') for j in range(4)] + [(run + 4 * yr, 'ding'), (q0, 'slide'), (q0 + .5, 'tada')]

def s5(P, D):
    plaza(0); a = P[1]; g0 = a + 1.0; w0 = a + 3.3
    raju.play([(0, 0, X(**STAND, rh='up', lh='up', eye=1.3, mouth='grin')), (.02, .4, X(rh=(.24, .34, .22), lh='hip', eye=1.1, brow=.3, mouth='flat')), (1.1, .4, X(tilt=.10)), (a, .4, X(tilt=0, look=-.45, twist=-.15, gaze=(-.8, .1), lh='point', rh='rest', worry=.5)), (g0 + .3, .35, X(lh='cheek', rh='cheek', eye=1.35, brow=1.2, mouth='o', look=-.3)), (w0, .4, X(lh='open', rh='open', look=0, twist=0, gaze=(0, 0), eye=1, brow=.3, worry=.6, mouth='flat'))])
    def f(t):
        shots(t, D, (-1, (.1, -5.2, 2.0), (0, -2.0, 1.26), (0, -4.8, 1.9), (0, -2.0, 1.30)), (a - .08, (-.30, -7.2, 3.8), (-.28, 0, .90), (-.24, -7.0, 3.7), (-.22, 0, .96)))
        raju.pose(t); k = ss(t, g0, g0 + .9); z = [column(0, mix(A3, lakh(C3x['own']), k)), column(1, mix(A5, lakh(C5x['own']), k))]
        if t < a - .08: title('गारंटी नहीं!', t, .15, 1e9, WHT, RED, .13)
        else:
            names(t, z); title('दिल्ली की सब्सिडी\nन मिली, तो?', t, a, 1e9, WHT, RED, .078, .825); assume(t, a + .3, s='अनुमान: सिर्फ़ केंद्र के ₹78,000 मिले', y=.64); amount(0, inr(C3['own']) if k < .5 else inr(C3x['own']), t, a, k='x'); amount(1, inr(C5['own']) if k < .5 else inr(C5x['own']), t, a, k='y')
            tag('करीब 4 साल', *under(0, -.175), .060, WHT, '#d97d12', pop(t, w0), 9)
        captions(t, 4, P)
    return f, [(.15, 'stamp'), (g0, 'slide'), (g0 + .5, 'boing'), (w0, 'thud')]

def s6(P, D):
    plaza(0); a, b = P[1:3]; big = 1.35; press = b + 1.75; ask = a + 1.75
    raju.play([(0, 0, X(**STAND, lh='open', rh='open', worry=.6, brow=.3, mouth='flat')), (.02, .4, X(lh='hip', rh=(.24, .34, .20), worry=0, brow=.8, mouth='smile')), (big - .30, .25, X(crouch=.18, rh='hip')), (big, .25, X(crouch=0, rh='up', lh='up', mouth='grin', eye=1.2, brow=1.2)), (a, .4, X(rh='palm', lh='hip', eye=1.1, brow=.9)), (ask, .4, X(rh='up', lh='open')), (b, .4, X(lh='rest', rh='up', gaze=(.1, 1))), (press, .3, X(lh='up', gaze=(0, 0), mouth='grin'))])
    def f(t):
        i = shots(t, D, (-1, (-.50, -6.4, 2.7), (-.42, -1, 1.08), (-.40, -5.9, 2.5), (-.36, -1, 1.10)), (a - .08, *WIDE, (0, -7.3, 3.8), (0, 0, .90)))
        raju.pose(t); z = [column(0, A3), column(1, A5)]; names(t, z, lit=0) if i == 0 else names(t, z) if t < b else None
        if i == 0: title('मेरा फ़ैसला: 3 kW', t, big - .1, 1e9, WHT, GRN, .115)
        else:
            title('आप? 3 kW या 5 kW?', t, a + .05, b - .05, size=.105); s = pop(t, ask, b - .05)
            if s: card('cm', 0, .66, .84, .17, PAPER, s, 6); T('कमेंट कीजिए: 3 या 5?', 0, .66, .070, INK, s, layer=9)
            s = pop(t, b + .05)
            if s:
                card('ch', 0, .812, .98, .19, PAPER, s, 6, .06); card('ci', -.37, .812, .15, .105, RED, s, 8, .03, None); hud(nm('tri'), 'tri', WHT, -.368, .812, .05 * s, 0, 10); T('InfoCapsule4U', 0.09, .812, .092, INK, s, layer=9)
            q = 1 - .1 * ss(t, press, press + .08) * (1 - ss(t, press + .14, press + .3)); done = t > press + .1; tag('सब्सक्राइब किया' if done else 'सब्सक्राइब', 0, .655, .082, WHT, GREY if done else RED, pop(t, b + .35) * q); u = ss(t, press - .7, press - .1)
            if press - .8 < t < press + 1.2: hud('cu', 'arrow', WHT, mix(.50, .17, u), mix(.38, .635, u), .10 * q, layer=24); hud('cub', 'arrow', INK, mix(.50, .17, u) - .006, mix(.38, .635, u) + .010, .118 * q, layer=23)
            e = pop(t, b + .2); tag('आवाज़: Sarvam AI', 0, .505, .040, WHT, INK, e, 6); tag('अनुमान है, वित्तीय सलाह नहीं। सफ़ाई और मरम्मत अलग।', 0, .402, .040, WHT, INK, e, 6)
        confetti('cf', (-.6, -1.2, .7), t, big, 40, 2.0); confetti('cg', (0, -1.2, .9), t, press + .1, 40, 2.6); captions(t, 5, P)
    return f, [(big, 'tada'), (a + .05, 'pop'), (ask, 'pop'), (b + .05, 'whoosh'), (b + .35, 'pop'), (press, 'click'), (press + .1, 'tada')]
SCENES = [s1, s2, s3, s4, s5, s6]
