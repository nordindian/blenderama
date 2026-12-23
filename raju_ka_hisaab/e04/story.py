# SPDX-License-Identifier: GPL-3.0-or-later
"""E04: fast charging. The cup of tea measures time, a car park explains the last few per cent."""
import facts
from props2 import *
F = facts.e04(); LEADS = {1: .3}; TAILS = {1: .6, 3: .5, 6: .5}; MOOD = {1: (.7, .9, .6, .5), 2: (.9, .5, .5, .3), 3: (.9, .6, .5, .3), 4: (.8, .4, .6, .35), 5: (.9, .7, .6, .4)}
EVC = '#1f9d6b'; COLD, HOT = '#cfe6fb', '#ffe0c2'
def scene_dhaba(t, show, plug=1):
    car('ce', (-2.55, .55, 0), EVC, 1.0, 0, 'EV'); charger('ch', (-.35, 1.1, 0), 1.2, show, on_=True); cable('cb', (-.10, .82, 1.20), (-.85, .20, .72), sag=.35, k=7) if plug else None

def s1(c, D):
    plaza(0); dhaba(0); e, cold, brd, who, old = c('अस्सी पर मैंने') - .1, c('अब चाय') - .1, c('चार्जर पर तो') - .1, c('इसकी स्पीड') - .1, c('और क्या बार') - .1
    raju.play([(0, 0, X(x=.75, y=-.9, lh='present', rh='hip', look=-.4, gaze=(-.8, .1), mouth='grin', brow=.6)), (e, .5, X(rh=(.22, .36, -.20), lh='hip', look=.1, gaze=(.2, -.1), mouth='smile')), (cold, .4, X(rh=(.30, .36, -.12), look=.25, gaze=(.5, -.8), nod=.12, brow=.2, mouth='flat')), (c('गाड़ी अभी') - .1, .4, X(look=-.5, nod=0, gaze=(-.9, .3), worry=.5, lh='open', mouth='wavy')), (brd, .3, X(lh='point', worry=0, brow=1.1, eye=1.25, mouth='o', gaze=(-.9, .1))), (who, .4, X(lh='open', rh=(.24, .36, -.20), shrug=.6, look=0, gaze=(0, 0), eye=1)), (old, .4, X(lh='cheek', shrug=0, worry=.8, look=.5, gaze=(.8, 0), mouth='wavy'))])
    def f(t):
        i = shots(t, D, (-1, (-.2, -7.6, 2.0), (.05, 0, 1.36), (-.1, -7.2, 1.95), (.05, 0, 1.38)), (cold, (.75, -4.2, 1.75), (.62, 0, 1.40), (.75, -3.7, 1.7), (.66, 0, 1.44)), (brd, (-.1, -5.2, 1.75), (.0, 0, 1.45), (-.1, -4.7, 1.7), (.0, 0, 1.47)), (who, (.95, -5.6, 1.8), (1.0, 0, 1.36), (.95, -5.2, 1.75), (1.0, 0, 1.38)))
        u = mix(.20, .80, ss(t, 0, e)) if t < e else .80 + .11 * cl((t - e) / (who - e)); scene_dhaba(t, f'{int(100 * u)}%'); raju.pose(t); hot = 1 - ss(t, e + 1.5, cold + .2)
        if t > e + .25 and i != 2: chai('tea', raju.R + V((.02, -.10, -.04)), t, 1.25, hot)
        if i in (0, 1): chargebar(t, u, pop(t, .1), col=GRN if t < e else ORG); tag('अब धीरे...', 1.05, .55, .10, WHT, ORG, pop(t, e + .3, cold))
        if i == 0: clock('clk', (1.35, -.6, 2.42 - 9 * (t < .1)), 4, 0 + 22 * ss(t, 0, e) + 6 * cl((t - e) / 6), .72)
        if i == 1: zz('zz', (1.35, -1.0, 1.05), t, 0); tag('चाय: ठंडी', 1.02, -.62, .13, WHT, BLU, pop(t, cold + .3)); tag('गाड़ी: 100% नहीं', -.95, -.62, .13, WHT, ORG, pop(t, c('गाड़ी अभी')))
        if i == 2: tag('अधिकतम 100 kW', 0, .80, .17, INK, YEL, pop(t, c('सौ किलोवॉट') - .1)); ''
        if i == 3 and t > old: k = bounce_up(t, old); battery('bt', (2.25, -.75, .05), .7, .95 * k, t, ss(t, old + .8, old + 1.4)); tag('बैटरी जल्दी बूढ़ी?', -.85, .82, .15, WHT, RED, pop(t, old + .2))
        if i == 3 and t < old: tag('स्पीड किसने कम की?', -.85, .82, .15, INK, YEL, pop(t, who))
        note('घड़ी और प्रतिशत सिर्फ़ उदाहरण', t, .3, brd)
    return f, [(.1, 'motor'), (e, 'pop'), (cold, 'slip'), (c('गाड़ी अभी'), 'error'), (brd, 'ding'), (who, 'pop'), (old, 'boing')]

def s2(c, D):
    studio(0, '#dbeafa', '#c5d6e6'); studio(200, '#e4f3e8', '#c9ddd0'); lim, car_, asks, got, sys_, full, hot, vol, dec = c('सौ किलोवॉट') - .1, c('गाड़ी हर') - .1, c('मान लो') - .1, c('तो सौ का') - .1, c('गाड़ी के अंदर') - .1, c('बैटरी कितनी') - .1, c('सेल कितने') - .1, c('किसी सेल') - .1, c('इन्हीं') - .1
    raju.play([(0, 0, X(x=0, y=-.9, lh='present', rh='hip', look=-.5, gaze=(-.8, .3), brow=.5)), (car_, .4, X(rh='present', lh='rest', look=.5, gaze=(.8, .3))), (asks, .4, X(lh='present', rh='present', look=-.4, gaze=(-.8, .3))), (c('सिर्फ़ चालीस'), .4, X(lh='hip', rh='up', look=.5, gaze=(.8, .3), brow=1)), (got, .4, X(rh='open', lh='open', look=0, gaze=(0, 0), brow=.3)), (sys_, .02, X(x=198.4, y=-.9, keep=True, lh='chin', rh='present', look=.5, gaze=(.8, .2), brow=.4, mouth='flat')), (full, .4, X(lh='hip', rh='point')), (dec, .4, X(rh='present', lh='open', mouth='smile'))])
    def f(t):
        i = shots(t, D, (-1, (0, -7.0, 1.9), (0, 0, 1.36), (0, -6.4, 1.85), (0, 0, 1.38)), (got, (.15, -6.6, 1.8), (.15, 0, 1.38), (.15, -6.1, 1.8), (.15, 0, 1.40)), (sys_, (200, -7.0, 1.95), (200, 0, 1.38), (200, -6.4, 1.9), (200, 0, 1.40)), (dec, (200.2, -6.6, 1.9), (200.2, 0, 1.40), (200.2, -6.1, 1.85), (200.2, 0, 1.42)))
        if i < 2:
            v = 100 * ss(t, .1, 1.2); w = 100 - 30 * ss(t, car_, car_ + .5) - 30 * ss(t, asks + .6, c('सिर्फ़ चालीस') + .3) + 0; w = w if t < car_ else w + 14 * math.sin((t - car_) * 3) * (1 - ss(t, asks, asks + 1)); dial('d1', (-1.75, .3, 1.70), v, 120, 'चार्जर की सीमा', .92, BLU, t=t); s = pop(t, car_ - .1); 
            if s: dial('d2', (1.75, .3, 1.70), w, 120, 'गाड़ी की माँग', .92 * s, ORG, t=t)
            raju.pose(t); tag('मिलेगा: 40 kW या उससे कम', 0, .84, .14, INK, YEL, pop(t, c('चालीस या') - .2)); note('उदाहरण', t, asks)
        else:
            raju.pose(t)
            if i == 2:
                battery('bt', (199.95, .2, .35), .66 + .04 * math.sin(t), 1.25, t, big=''); tag('BMS: बैटरी का पहरेदार', 0, .84, .13, INK, YEL, pop(t, sys_ + .3)); R3 = [('कितनी भरी?', full, .72, GRN), ('कितनी गर्म?', hot, .45, ORG), ('वोल्टेज सीमा के पास?', vol, .86, PURP)]
                for j, (la, t0, u, col) in enumerate(R3):
                    s = pop(t, t0)
                    if s: y = .42 - .40 * j; card(f'g{j}', 1.12, y, 1.16, .33, PAPER, s, 5, .06); T(la, 1.12, y + .075, .092, INK, s, layer=9); bar(f'g{j}', .62, y - .10, .62 + 1.0 * u * ss(t, t0 + .1, t0 + .7), y - .04, col, 9)
            else:
                g = lambda x: 92 - 74 * ss(x, 38, 108); u = 100 * ss(t, dec + .2, dec + 2.6); graph('gr', (200.75, .3, 1.58), 2.9, 1.55, 100, 105, t, [(g, u, GRN)], xlab='बैटरी कितनी भरी', ylab='चार्जिंग की रफ़्तार', s=1.08); tag('सिर्फ़ समझाने के लिए: हर गाड़ी की रेखा अलग', 0, -.86, .085, WHT, INK, pop(t, dec + .3))
    return f, [(.1, 'rise'), (car_, 'pop'), (c('सिर्फ़ चालीस'), 'slip'), (c('चालीस या') - .1, 'ding'), (sys_, 'whoosh'), (full, 'pop'), (hot, 'pop'), (vol, 'pop'), (dec, 'card'), (dec + .3, 'rise')]

COLS = ('#e8703a', '#2f7de0', '#e85d9e', '#7a5cc0', '#1f9d6b', '#e0a100')
def fill(t, a, b, k, first=0, last=12):
    """0..1 arrival of the k-th car between a and b."""
    u = (k - first + 1) / (last - first); return a + (b - a) * u
ORDER = [0, 4, 8, 9, 1, 5, 10, 6, 2, 3, 7, 11]
def s3(c, D):
    studio(0, '#e3e9f3', '#cbd3de'); studio(200, '#d9ecff', '#bcd3e8'); mor, eve, slow, st, ions, fullr, last, each = c('सुबह') - .1, c('शाम को') - .1, c('अब गाड़ियाँ') - .1, c('बैटरी के अंदर') - .1, c('कई लिथियम') - .1, c('जैसे-जैसे') - .1, c('इसलिए आखिरी') - .1, c('हर मॉडल') - .1; G = V((.75, .8, .05))
    raju.play([(0, 0, X(x=-2.35, y=-.8, rh='present', lh='hip', look=.5, gaze=(.8, .2), brow=.5)), (c('और सीधे'), .4, X(rh='up', mouth='grin')), (eve, .4, X(rh='open', lh='open', look=.4, brow=.9, mouth='o')), (slow, .4, X(rh='palm', lh='hip', worry=.3, mouth='flat')), (st, .4, X(rh='chin', look=0, gaze=(0, 0), worry=0, brow=.7, mouth='smile')), (ions, .02, X(x=197.65, y=-.9, keep=True, rh='present', look=.5, gaze=(.8, .1))), (fullr, .4, X(rh='palm', brow=.7)), (last, .4, X(rh='open', lh='open', look=0, gaze=(0, 0), shrug=.5)), (each, .4, X(lh='hip', rh='up', shrug=0))])
    LG = V((199.15, .9, .50)); gap = .54; cell = lambda k: LG + V((.45 + .82 * (k % 5), -.35, gap * (k // 5) + gap / 2)); O2 = [0, 6, 12, 18, 1, 7, 13, 5, 10, 16, 2, 8, 11, 17, 15, 3, 9, 14, 19, 4]
    def f(t):
        i = shots(t, D, (-1, (-.1, -8.2, 2.2), (-.1, 0, 1.55), (-.1, -7.6, 2.1), (-.1, 0, 1.58)), (ions, (199.9, -7.4, 2.0), (199.9, 0, 1.50), (199.9, -6.8, 1.95), (199.9, 0, 1.52)), (last, (200.0, -6.9, 1.9), (200.0, 0, 1.46), (200.0, -6.5, 1.85), (200.0, 0, 1.46)))
        raju.pose(t)
        if i == 0:
            garage('ga', G); n = 0
            for k, o in enumerate(ORDER):      # quick in the morning, two places left in the evening, then slowly
                a, d = (mor + .5 + .38 * k, .55) if k < 7 else ((eve - .2 + .15 * (k - 7), .45) if k < 10 else (slow + .3 + 1.2 * (k - 10), 2.6)); u = cl((t - a) / d); u = 1 - (1 - u) ** 2 if k < 10 else u
                if t < a: continue
                p = slot(G, o); q = V((G.x + 3.5, p.y, p.z)); toycar(f'c{k}', q.lerp(p, u), COLS[k % 6], .92, PI); n += u > .95
            sign = 'जगह: ' + str(12 - n); put('sgn', ('card', 1.5, .42, .08), GRN if n < 10 else RED, G + V((.1, -.65, 3.55)), SOUTH, 1); text3('sg', sign, WHT, G + V((.1, -.68, 3.55)), size=.24)
            tag('सुबह', -1.35, .80, .14, INK, YEL, pop(t, mor, eve)); tag('शाम', -1.35, .80, .14, WHT, PURP, pop(t, eve, st)); tag('ये तस्वीर याद रखिए!', -1.05, .80, .11, WHT, BLU, pop(t, c('तस्वीर') - .1)); note('पार्किंग सिर्फ़ उदाहरण है', t, .3)
        else:
            graphite('gr', LG, 4.3, gap=gap); n = 0
            for k, o in enumerate(O2):
                a = ions + .5 + .27 * k if k < 13 else fullr + .8 + .95 * (k - 13); d = .7 if k < 13 else 1.8; u = cl((t - a) / d)
                if t < a: continue
                p = cell(o); q = V((LG.x + 5.3, p.y, p.z)); w = 1 - (1 - u) ** 2; ion(f'i{k}', q.lerp(p, w) + V((0, 0, .012 * math.sin(t * 5 + k)))); n += u > .9
            for k in range(6): u = (t * .5 + k / 6) % 1; a = 1 if t < fullr else .45; ion(f'j{k}', V((LG.x + 5.0 + .9 * (1 - u), .5, .66 + .37 * k)), .9 * a * math.sin(PI * u))
            tag('ग्रेफाइट की परतें', .70, .84, .115, WHT, INK, pop(t, c('ग्रेफाइट') - .1, fullr)); tag('लिथियम आयन', -.35, .84, .115, WHT, BLU, pop(t, ions + .3, fullr)); y = -.80
            if t > fullr:
                s = pop(t, fullr); v = 1 - .72 * ss(t, fullr + 1.0, c('घटाना')); card('cu', .3, .84, 2.35, .24, PAPER, s, 5, .06); T('चार्जिंग करंट', -.42, .84, .11, INK, s, layer=9); card('ci', .82, .84, 1.12, .14, '#d5dde6', s, 7, .03, None); bar('cu', .27, .78, .27 + 1.10 * v, .90, ORG, 9)
            tag('आखिरी कुछ फ़ीसदी: ज़्यादा समय', .3, -.80, .12, INK, YEL, pop(t, last + .2, each)); tag('हर मॉडल की रफ़्तार अलग', .3, -.80, .12, WHT, BLU, pop(t, each)); note('कलात्मक चित्र, असली पैमाना नहीं', t, ions + .3, last, y=-.94)
    return f, [(mor + .5 + .38 * k, 'slip') for k in range(0, 7, 2)] + [(eve, 'pop'), (slow, 'motor'), (ions, 'whoosh'), (ions + .6, 'pop'), (fullr + .8, 'slip'), (last + .2, 'pop'), (each, 'pop')]

def s4(c, D):
    studio(0, COLD, '#b6cde2'); studio(200, HOT, '#e8c39c'); real, cold, put_, name, cap, heat, rep, sysm = c('अब असली') - .1, c('बहुत ठंडे') - .1, c('तो कुछ') - .1, c('इसे लिथियम') - .1, c('इससे बैटरी') - .1, c('दूसरी तरफ़') - .1, c('अगर बार') - .1, c('इसीलिए') - .1
    raju.play([(0, 0, X(x=-1.95, y=-.8, lh='open', rh='open', look=0, gaze=(0, 0), brow=.8)), (cold, .4, X(lh='hug', rh='hug', shake=1, crouch=.12, mouth='wavy', worry=.7, look=.3, gaze=(.8, .1), brow=.2)), (put_, .4, X(rh='present', lh='hug', shake=.6)), (name, .4, X(rh='up', shake=.3, mouth='o', worry=.3, brow=.9)), (cap, .4, X(rh='open', lh='rest', shake=0, crouch=0, mouth='sad', worry=.6)), (heat, .02, X(x=198.0, y=-.8, keep=True, lh='brow', rh='present', look=.4, gaze=(.8, .1), mouth='wavy', worry=.5)), (rep, .4, X(lh='cheek', rh='open')), (sysm, .4, X(lh='hip', rh='up', worry=0, mouth='grin', brow=.8))])
    LG = V((-.35, .9, .55)); gap = .62; edge = LG.x + 3.0
    def f(t):
        i = shots(t, D, (-1, (0, -7.4, 2.0), (0, 0, 1.46), (0, -7.0, 1.95), (0, 0, 1.48)), (name, (.7, -5.8, 1.9), (.75, 0, 1.50), (.7, -5.2, 1.85), (.80, 0, 1.52)), (cap, (0, -7.2, 1.95), (0, 0, 1.46), (0, -6.8, 1.9), (0, 0, 1.46)), (heat, (200, -7.2, 1.95), (200, 0, 1.44), (200, -6.6, 1.9), (200, 0, 1.46)))
        raju.pose(t)
        if i < 3:
            graphite('gr', LG, 3.0, 4); flakes(t) if t > cold else None
            for k in range(12): ion(f'i{k}', LG + V((.40 + .70 * (k % 4) + (.35 if k // 4 % 2 else 0), -.35, gap * (k // 4) + gap / 2 + .012 * math.sin(t * 5 + k))) if k % 4 < 3 or not k // 4 % 2 else LG + V((2.5, -.35, gap * (k // 4) + gap / 2)), .85) if k != 7 else None
            for k in range(8):
                u = (t * (.45 if t < cold else .9) + k * .618) % 1; x1 = edge + .12; ion(f'j{k}', V((mix(x1 + 1.7, x1, u), .5, .68 + .22 * k)), .8 * math.sin(PI * min(1, u * 1.15)) if u < .87 else .01)
            g = ss(t, put_ + .6, name + 1.2)
            for k in range(26):      # the metal grows on the face that looks at the electrolyte
                h = math.sin(k * 12.9898) * 43758.5453 % 1; s = cl(g * 26 - k)
                if s: put(f'm{k}', 'ball', ('#c9d2dc', '#e4e9ee', '#aeb9c5')[k % 3], V((edge + .05 + .10 * h, .45 - .12 * (k % 3), .58 + 1.78 * (k * .618 % 1))), (h, k, 0), (.13 * s, .10 * s, .11 * s))
            if i == 0: tag('असली सवाल', 0, .84, .15, WHT, RED, pop(t, real, cold)); tag('बहुत ठंडा सेल + बहुत तेज़ चार्जिंग', 0, .84, .125, WHT, BLU, pop(t, cold)); 
            if i == 1: tag('लिथियम प्लेटिंग', .1, .82, .16, WHT, INK, pop(t, name + .3)); 
            if g > .3 and i < 2: tag('संभावित जोखिम', *([.98, -.62] if i == 0 else [1.05, -.66]), .12, WHT, RED, pop(t, put_ + 1.4), k='jk')
            if i == 2:
                s = pop(t, cap); v = 1 - .22 * ss(t, cap + .6, cap + 1.8); card('cp', 0, .84, 2.9, .25, PAPER, s, 5, .06); T('काम आने वाली क्षमता', -.75, .84, .11, INK, s, layer=9); card('ci', .70, .84, 1.36, .14, '#d5dde6', s, 7, .03, None); bar('cp', .03, .78, .03 + 1.34 * v, .90, GRN, 9); tag('घट सकती है', .85, .62, .10, WHT, RED, pop(t, c('घट सकती') - .1))
            note('कुछ परिस्थितियों में; कलात्मक चित्र', t, cold, y=-.93)
        else:
            B0 = V((200.85, .4, .55)); hotv = ss(t, heat, heat + 1.5) * (1 - .75 * ss(t, sysm + .3, sysm + 3)); raju.sweat(t, hotv > .5)
            for k in range(6): col = '#e2543a' if hotv > .72 else '#ee8a3c' if hotv > .42 else '#f2b84a' if hotv > .2 else '#6cc07a'; Kit([B('b', INK, 0, 0, .75, .40, .80, 1.5), B('f', col, 0, -.03, .72, .34, .80, 1.36), B('t', '#aab4c0', 0, 0, 1.54, .16, .3, .08)]).put(f'cl{k}', B0 + V((-1.05 + .43 * k, 0, 0)))
            put('tray', 'cube', '#5b6678', B0 + V((.02, 0, -.06)), sc=(2.9, 1.1, .12))
            for k in range(5): u = (t * .6 + k / 5) % 1; veil(f'ht{k}', 'ball', '#ff7a4a', B0 + V((-.95 + .48 * k + .06 * math.sin(t * 4 + k), -.2, 1.65 + .8 * u)), sc=(.07, .05, .16), a=.65 * hotv * math.sin(PI * u)) if hotv > .05 else None
            if t > sysm:
                s = ss(t, sysm, sysm + .5); z = -.22; line('p1', B0 + V((-1.75, -.62, z)), B0 + V((-1.75 + 3.5 * s, -.62, z)), .07, '#2f8bff'); flow('fc', [B0 + V((-1.75, -.72, z)), B0 + V((.0, -.72, z))], t, '#a9dcff', 1.2, .4, .06); flow('fh', [B0 + V((0, -.72, z)), B0 + V((1.75, -.72, z))], t, '#ff8a5a', 1.2, .4, .06)
            tag('तेज़ चार्जिंग = गर्मी भी', 0, .84, .14, WHT, ORG, pop(t, heat + .2, rep)); tag('बार-बार बहुत गर्म = उम्र पर असर', 0, .84, .13, WHT, RED, pop(t, rep + .2, sysm)); tag('तापमान सँभालने वाला सिस्टम', 0, .84, .13, WHT, BLU, pop(t, sysm + .2)); tag('ठंडक अंदर', -.35, -.80, .10, WHT, '#2470e0', pop(t, sysm + .8)); tag('गर्मी बाहर', 1.15, -.80, .10, WHT, '#e2543a', pop(t, sysm + 1.1)); note('कलात्मक चित्र', t, heat, y=-.93)
    return f, [(real, 'ding'), (cold, 'whoosh'), (put_ + .6, 'ticks'), (name + .3, 'error'), (cap, 'card'), (c('घट सकती'), 'slip'), (heat, 'whoosh'), (rep, 'error'), (sysm, 'pour'), (sysm + .8, 'pop')]

def s5(c, D):
    studio(0, '#fdf0d5', '#e9d3a6'); s6, m10, s20, half, end = c('और औसतन') - .1, c('दस मिनट') - .1, c('वही दस') - .1, c('आधा घंटा') - .1, c('इसलिए बोर्ड') - .1
    raju.play([(0, 0, X(x=0, y=-.9, lh='open', rh='open', brow=.6)), (s6, .4, X(lh='present', rh='hip', look=-.5, gaze=(-.8, .2))), (s20, .4, X(rh='present', lh='hip', look=.5, gaze=(.8, .2))), (half, .4, X(rh='up', brow=1.1, mouth='o')), (end, .4, X(rh=(.46, .34, -.16), lh='open', look=0, gaze=(0, 0), mouth='grin', brow=.7))])
    def f(t):
        i = shots(t, D, (-1, (0, -6.8, 1.9), (0, 0, 1.40), (0, -6.2, 1.85), (0, 0, 1.42)), (end, (0, -4.9, 1.75), (0, 0, 1.40), (0, -4.3, 1.7), (0, 0, 1.44)))
        raju.pose(t)
        for j, (x, kw, mn, t0, t1, col) in enumerate(((-1.95, 60, 10, s6, m10, GRN), (1.95, 20, 30, s20, half, ORG))):
            s = pop(t, t0)
            if not s or i: continue
            u = ss(t, t0 + .3, t1 + .5); battery(f'b{j}', (x - .55, .2, .10), .25 + .35 * u, .78 * s, t, col=col, big='+10'); clock(f'k{j}', (x + .52, .3, .78), 12, .01 + mn * u, 1.0 * s); board(f'bd{j}', (x, .3, 2.0), 2.15, .92, [(f'10 यूनिट ÷ {kw} kW', 0, .20, .19, INK, 'c'), (f'= {round(mn * u)} मिनट', 0, -.18, .27 * pop(t, t0 + .5), col, 'c')], s)
        k0 = pop(t, .5, s6 - .05)
        if k0: battery('b9', (1.55, .2, .10), .25 + .35 * ss(t, 1.2, 2.6), 1.05 * k0, t, col=BLU, big='+10')
        tag('बैटरी में 10 यूनिट भरनी हैं', 0, .86, .13, INK, YEL, pop(t, .4, end)); note('मान लिया: बैटरी तक औसत पावर इतनी ही, नुकसान अलग', t, s6, end)
        if i: [chai(f'g{k}', raju.R + V((.10 + .15 * (k - 1), -.12, -.02)), t, 1.0, 1) for k in range(3)]; put('try', 'rod', '#8794a3', raju.R + V((.10, -.12, -.05)), sc=(.32, .20, .03)); tag('अधिकतम 100 kW', -1.02, .40, .14, WHT, GREY, pop(t, end + .1)); strike('sx', at_world(-1.55, .40), at_world(-.50, .40), t, end + 1.2, RED, .012); tag('चाय: औसत पावर देखकर!', 0, .86, .13, INK, YEL, pop(t, c('चाय का') - .1))
    return f, [(.4, 'pop'), (s6 + .1, 'card'), (s6 + .4, 'ticks'), (m10, 'ding'), (s20, 'card'), (s20 + .4, 'ticks'), (half, 'ding'), (end + 1.2, 'slip'), (c('चाय का'), 'boing')]
def at_world(x, y, d=3.0): k = R.K * d; return R.cam_mat @ V((x * k, y * k, -d))

FOUR = (('बैटरी की बनावट', 'बैटरी की बनावट', BLU), ('तापमान', 'तापमान, चार्जिंग', ORG), ('चार्जिंग की आदतें', 'चार्जिंग की आदतें', PURP), ('गाड़ी का नियंत्रण', 'गाड़ी का नियंत्रण', GRN))
def s6(c, D):
    studio(0, '#ffe1dc', '#e6b9b0'); plaza(200); dhaba(200); street(-300); no, fac, trip, home_, pre, rt, go, tea, q = c('ऐसा कोई') - .1, c('बैटरी की बनावट') - .1, c('लंबी यात्रा') - .1, c('जब समय') - .1, c('अगर कंपनी') - .1, c('मैंने रास्ता') - .1, c('अब चलूँ') - .1, c('या एक चाय') - .1, c('आप लंबी') - .1
    raju.play([(0, 0, X(x=-1.3, y=-.9, rh='present', lh='cheek', look=.4, gaze=(.8, .1), worry=.7, mouth='wavy')), (no, .4, X(lh='palm', rh='palm', worry=0, look=0, gaze=(0, 0), mouth='flat', brow=.4)), (fac, .4, X(lh='hip', rh='present', look=.5, gaze=(.8, .2), mouth='smile')), (trip, .02, X(x=200.9, y=-.9, keep=True, lh='present', rh='hip', look=-.4, gaze=(-.8, .1), brow=.6)), (home_, .02, X(x=-300.05, y=-1.9, keep=True, lh='present', rh='hold', look=-.3, gaze=(-.6, 0))), (pre, .4, X(rh='hold', look=.1, gaze=(.2, -.7), nod=.1)),
               (rt, .02, X(x=201.2, y=-.95, keep=True, lh='hip', rh=(.24, .38, -.12), nod=0, look=.1, gaze=(.2, -.4))), (c('अगला पड़ाव'), .4, X(lh='present', look=-.4, gaze=(-.8, .4), mouth='grin', brow=.8)), (go, .4, X(lh='point', rh='rest', look=-.5, gaze=(-.9, 0))), (tea, .4, X(lh='rest', rh='present', look=.5, gaze=(.9, 0))), (q, .4, X(lh='open', rh='open', look=0, gaze=(0, 0), lean=.08, brow=.6))])
    def f(t):
        i = shots(t, D, (-1, (0, -6.6, 1.9), (0, 0, 1.40), (0, -6.0, 1.85), (0, 0, 1.42)), (trip, (199.8, -7.4, 2.0), (199.8, 0, 1.36), (199.8, -7.0, 1.95), (199.8, 0, 1.36)), (home_, (-300.6, -9.4, 2.0), (-300.7, 0, 1.55), (-300.6, -8.9, 1.95), (-300.7, 0, 1.55)), (rt, (200.6, -5.6, 1.8), (200.5, 0, 1.45), (200.6, -5.1, 1.8), (200.5, 0, 1.46)), (go, (200.3, -6.8, 1.9), (200.3, 0, 1.40), (200.3, -5.9, 1.85), (200.4, 0, 1.42)))
        raju.pose(t)
        if i == 0:
            battery('bt', (.25, .1, .12), .7, 1.25, t, 1 - ss(t, no + .2, no + .7), face='smile'); tag('एक बार = खराब?', 0, .84, .15, WHT, RED, pop(t, .2, fac)); tag('ऐसा कोई सीधा नियम नहीं', 0, -.82, .13, INK, YEL, pop(t, no + .1, fac))
            for j, (la, k, col) in enumerate(FOUR): tag(la, 1.12, .62 - .32 * j, .115, WHT, col, pop(t, c(k) - .1 + (0 if j != 2 else .0)))
        elif i == 1: car('ce', (197.45, .55, 0), EVC, 1.0, 0, 'EV'); charger('ch', (199.65, 1.1, 0), 1.2, '100 kW'); cable('cb', (199.90, .82, 1.20), (199.15, .20, .72), sag=.35, k=7); tag('लंबी यात्रा: ज़रूरत हो तो फ़ास्ट चार्ज', 0, .84, .125, WHT, BLU, pop(t, trip + .2))
        elif i == 2:
            car('ce', (-302.6, -1.7, .03), EVC, 1.0, 0, 'EV'); put('wbx', 'cube', '#f4f6f8', (-300.75, -.12, 1.25), sc=(.34, .16, .50)); put('wbl', 'cube', GRN, (-300.75, -.21, 1.36), sc=(.20, .02, .06)); cable('cb', (-300.75, -.25, 1.05), (-300.92, -1.75, .72), sag=.30, k=8); p = raju.R + V((.0, -.10, .06)); put('mnb', 'cube', BLU, p, LEANING, (.36, .46, .04)); text3('mnt', 'गाड़ी की\nकिताब', WHT, p + LEANING @ V((0, .02, .024)), LEANING, .085)
            tag('समय हो: अपनी गाड़ी की रोज़ वाली सलाह', 0, .84, .12, INK, YEL, pop(t, home_ + .2, pre)); tag('चार्जिंग से पहले बैटरी तैयार करने का फ़ीचर?', 0, .84, .11, WHT, ORG, pop(t, pre + .2)); tag('कंपनी के निर्देश देखिए', 0, -.84, .12, WHT, BLU, pop(t, c('निर्देश भी') - .2))
            if t > pre: k = pop(t, pre); battery('bt', (-298.9, -2.2, .05), .7, .80 * k, t, col=GRN if t > pre + 2.2 else BLU); tag('तैयार!' if t > pre + 2.2 else 'तैयारी...', 1.12, .42, .12, WHT, GRN if t > pre + 2.2 else BLU, k)
        elif i == 3:
            car('ce', (197.9, .75, 0), EVC, .95, 0, 'EV'); phone('ph', raju.R + V((.0, -.14, .06)), LEANING, .62, [], 'रास्ता'); s = pop(t, rt + .2); card('mp', -.85, .10, 1.62, 1.20, PAPER, s, 5, .06)
            if s > .9:
                u = ss(t, rt + .5, c('पहुँच')); [bar(f'rt{j}', -1.50 + .165 * j, .215, -1.50 + .165 * j + .11, .245, (GRN if j / 8 < u else '#c7d0dc'), 8) for j in range(8)]; hud('ra', 'ball', EVC, -1.50 + 1.30 * u, .23, .045, layer=12); hud('rb', 'ball', ORG, -.20, .23, .045, layer=11)
                T('ढाबा', -1.45, .36, .08, INK, 1, layer=9); T('अगला चार्जर', -.42, .36, .08, INK, 1, layer=9); T('दूरी 90 किमी', -.85, .55, .115, INK, 1, layer=9); T('रेंज 140 किमी', -.85, .03, .115, BLU, pop(t, c('अगला पड़ाव')), layer=9); T('बचेगा: 50 किमी', -.85, -.26, .125, GRN, pop(t, c('कुछ चार्ज') - .1), layer=9)
            note('उदाहरण की दूरी', t, rt + .2)
        else:
            car('ce', (197.7, .55, 0), EVC, 1.0, 0, 'EV'); tag('अब चलूँ?', -1.0, .74, .16, WHT, GRN, pop(t, go, q)); tag('या एक चाय और?', .95, .74, .16, INK, YEL, pop(t, tea, q)); [chai('tea', raju.R + V((.05, -.12, .02)), t, 1.3, 1)] if t > tea and t < q + .1 else None; tag('आप कब रुकते हैं? कमेंट में लिखिए', 0, .82, .125, WHT, BLU, pop(t, q + .2))
    return f, [(.1, 'error'), (no, 'pop')] + [(c(k), 'pop') for _, k, _ in FOUR] + [(trip, 'whoosh'), (home_, 'whoosh'), (pre, 'pop'), (rt + .2, 'card'), (c('कुछ चार्ज'), 'ding'), (go, 'pop'), (tea, 'pop'), (q + .2, 'ding')]

def thumb(c, D):
    plaza(0); dhaba(0, 4.4, 2.4); raju.play([(0, 0, X(x=1.35, y=-1.6, rh=(.16, .38, -.02), lh='cheek', look=-.25, gaze=(-.3, -.2), eye=1.4, brow=1.3, worry=.5, mouth='o'))])
    def f(t):
        CUTS[:] = [-1]; camera((0, -5.6, 1.7), (0, 0, 1.42)); car('ce', (-2.3, 1.2, 0), EVC, .95, 0, 'EV'); raju.pose(0); chai('tea', raju.R + V((0, -.12, -.03)), .7, 1.6, 1); g = lambda x: 92 - 78 * ss(x, 40, 92); graph('gr', (-1.02, -.9, 1.16), 1.8, .95, 100, 105, 0, [(g, 100, RED)], s=1.0); tag('80% के बाद', -.88, .80, .215, INK, YEL); tag('इतना धीमा?', .56, .80, .215, WHT, RED)
    return f, []
SCENES = [s1, s2, s3, s4, s5, s6]
