# SPDX-License-Identifier: GPL-3.0-or-later
"""E02: AC at 24 instead of 22 degrees. Everything Raju talks about lies on a table or stands by itself, so the private cut without him still makes sense."""
import facts
from props import *
from raju import raju
E = facts.e02(); LEADS = {1: .35}; TAILS = {1: .5, 2: .5, 4: .7, 6: .5}; MOOD = {1: (.7, .9, .7, .6), 2: (.9, .5, .45, .25), 6: (.9, .6, .4, .15)}
Z = .92; PH, CA, BI, RE = V((-.68, -1.25, Z + .355)), V((0, -1.33, Z + .27)), V((.72, -1.22, Z + .31)), V((1.24, -1.28, Z + .25))
def desk(t, show='₹480', msg=(), rem='24', k=11, sweet=True, ox=0, send=1.):
    o = V((ox, 0, 0)); phone('ph', o + PH, s=1, lines=msg, send=send); calc('ca', o + CA, s=.86, show=show); bill('bi', o + BI, LEANING, .82, int(E.bill)); remote('re', o + RE, s=1, show=rem); plate('pl', o + V((-1.22, -1.2, Z)), k, .85)
    if sweet: sweets('sw', o + V((1.22, -.92, Z)), .7)
DRAFT = (('समोसे\nमेरी तरफ़ से!', .08, .066, INK, '#d6f5c4'),)

def s1(c, D):
    room(0); table(); ac_z = V((.25, .95, 2.72)); fr = V((2.75, .62, 0)); b, x, r = c('एसी बाईस') - .15, c('अरे') - .05, c('ये मैंने') - .12
    raju.play([(0, 0, X(y=-.42, lh='up', rh='up', mouth='grin', brow=1, eye=1.1)), (.05, .3, X(crouch=.10)), (.4, .3, X(crouch=0, tilt=.10)), (.9, .3, X(crouch=.10, tilt=-.10)), (1.35, .3, X(crouch=0, tilt=0)), (b, .3, X(lh='hip', rh='open', nod=.15, gaze=(-.2, -.6))), (x, .2, X(lh='cheek', rh='cheek', eye=1.55, brow=1.5, mouth='o', nod=0, gaze=(0, -.1), lean=-.10, shrug=.5)),
               (r, .4, X(look=.45, twist=.15, gaze=(.9, 0), rh='open', lh='chin', eye=1.2, brow=.6, worry=.7, lean=0, shrug=0, mouth='flat')), (c('फ्रिज'), .35, X(look=.75, twist=.25, rh='point', gaze=(1, .1), eye=1.35, brow=1.1)), (c.end('फ्रिज') + .5, .35, X(look=.1, twist=0, gaze=(0, 0), lh='open', rh='open', shrug=.9, mouth='wavy'))])
    def f(t):
        i = shots(t, D, (-1, (.0, -5.3, 1.85), (0, -.5, 1.42), (0, -4.7, 1.8), (0, -.5, 1.44)), (b, (-.02, -3.75, 2.0), (-.02, -1.2, 1.32), (-.25, -3.3, 1.9), (-.25, -1.2, 1.33)), (x, (.0, -3.3, 1.75), (0, -.45, 1.62), (0, -2.9, 1.74), (0, -.45, 1.64), .5), (r, (.75, -6.5, 2.0), (.85, 0, 1.52), (.85, -6.1, 1.95), (.95, 0, 1.52)))
        on_ = math.sin(t * 7) > -.6 or i != 1; desk(t, '₹480' if t > .2 and on_ else '', DRAFT, k=11 if i else 11 * min(1, 1 + t)); raju.pose(t); fridge('fr', fr + V((.012 * math.sin(t * 40) * (i == 3 and t < c.end('फ्रिज')), 0, 0))); ac('ac', ac_z, 1, '24', .5, t)
        if i == 0: tag('₹480 बचा लिए!', -.98, .78, .16, WHT, GRN, pop(t, c('आज') + .5))
        if i in (1, 2):
            g = ss(t, b + .5, x - .1); tip = (PH + LEANING @ V((.145, -.31, .06))) + V((.05, -.05, .30 * (1 - g) + .035)); finger('fi', tip, .85)
            if i == 1: tag('AC: 22° से 24°C', 1.02, .80, .125, WHT, BLU, pop(t, c('बाईस'), c('चार सौ') - .3)); tag('₹480 बचत!', 1.05, .80, .17, WHT, GRN, pop(t, c('चार सौ')) * pulse(t, c('चार सौ') + .3))
            else: tag('रुक!', 1.0, .55, .26, WHT, RED, pop(t, c('रुक') - .1) * (1 + .03 * math.sin(t * 22)))
        if i == 3:
            a = RE + V((0, -.05, .30)); beam('be', a, ac_z + V((0, -.2, -.1)), t); m = a.lerp(fr + V((-.2, -.4, 1.3)), .52); j = c('फ्रिज')
            if t > j: line('no', a, fr + V((-.25, -.42, 1.35)), .012, RED, False); R.tick('nx', *at(m), .10, pop(t, j + .15), 12, False)
            tag('फ्रिज का बिल??', *at(fr + V((-.15, 0, 2.08))), .10, WHT, RED, pop(t, j + .1))
    return f, [(.0, 'tada'), (c('चार सौ'), 'cash'), (x, 'stop'), (x + .1, 'boing'), (r, 'whoosh'), (c('फ्रिज') + .1, 'error')]

THINGS = (('फ्रिज', -2.70), ('पंखे', -1.40), ('बत्ती', -.10), ('AC', 1.20))
def s2(c, D):
    studio(0, '#ffe9c9', '#e6c79c'); studio(200); one, two, mul, ok, guess, g2, rem = c('एक डिग्री') - .1, c('दो डिग्री'), c('चार हज़ार का') - .1, c('गुणा') - .1, c.end('कहाँ हुई?') + .05, c('इस बिल') - .1, c('रिमोट से') - .1
    CL = V((.05, .25, 1.02)); q = Quaternion((1, 0, 0), math.radians(76)); key_ = lambda k: on(CL, q, 2.7)(-.14 + .0933 * (k % 4), .06 - .105 * (k // 4), .10); K = [(mul + .15 + .42 * j, k) for j, k in enumerate((2, 7, 10, 15))]
    raju.play([(0, 0, X(x=1.65, y=-.5, lh='present', rh='hip', look=-.4, gaze=(-.7, .2), brow=.6)), (.12, .14, X(z=.14, eye=1.3)), (.27, .14, X(z=0)), (one, .4, X(look=0, gaze=(0, .1), lh='open', rh='up', eye=1)), (two, .4, X(lh='up', rh='up')), (mul - .75, .6, X(x=1.12, y=-.62, keep=True, look=-.6, twist=-.4, gaze=(-.6, -.3), rh='hip', lh='rest', mouth='grin'))] +
               [k for tt, kk in K for k in ((tt - .16, .15, X(lh=key_(kk) + V((.05, -.05, .05)))), (tt + .04, .12, X(lh=key_(kk) + V((.10, -.18, .12)))))] +
               [(ok, .35, X(lh='open', rh='open', look=0, twist=0, gaze=(0, 0), brow=.8, mouth='smile')), (c('फिर गड़बड़'), .4, X(lh='hip', rh='scratch', tilt=.14, worry=.7, brow=.2, mouth='flat', look=-.2)), (guess, .4, X(rh='chin', tilt=-.08, gaze=(-.5, .5))), (g2, .02, X(x=203.1, y=-.7, keep=True, lh='present', rh='hip', tilt=0, worry=0, look=-.5, gaze=(-.9, .3), brow=.7, mouth='smile')),
                (c('जिसे मैं'), .4, X(lh='cheek', rh='open', look=0, gaze=(0, 0), worry=.8, brow=.9, mouth='flat')), (rem, .35, X(lh=V((202.62, -1.09, 1.35)), rh='hip', look=-.35, worry=0, brow=.5, gaze=(-.5, .5), mouth='grin'))])
    def f(t):
        i = shots(t, D, (-1, (0, -6.7, 1.9), (0, 0, 1.28), (-.1, -6.3, 1.85), (-.05, 0, 1.28)), (one, (.4, -6.3, 1.8), (.35, 0, 1.36), (.45, -6.0, 1.8), (.4, 0, 1.36)), (mul, (.55, -4.6, 2.0), (.40, 0, 1.22), (.5, -4.3, 1.9), (.40, 0, 1.24)), (ok, (0, -6.5, 1.85), (0, 0, 1.28), (.2, -6.0, 1.8), (.1, 0, 1.28)), (g2, (200, -7.9, 1.8), (200.1, 0, 1.50), (200, -7.4, 1.8), (200.1, 0, 1.50)))
        raju.pose(t)
        if i < 4:
            z = drop(t, -.05, 2.5, .3); bill('bb', (-1.95, .45, 1.10 + z), Quaternion((1, 0, 0), math.radians(82)), 2.35, int(E.bill)); puff('bp', (-1.95, -.1, 0), t, .22, .8); pr = next((k for tt, k in K if tt - .03 < t < tt + .1), -1)
            show = '' if t < K[0][0] else '₹4,000' if t < K[1][0] else '× 12%' if t < K[3][0] else '= ₹480'; calc('cc', CL, q, 2.7, show, press=pr)
            if i == 0: note('उदाहरण का बिल', t, .3)
            if i == 1: tag('AC की सेटिंग +1°C', -.80, .82, .125, WHT, BLU, pop(t, one + .1)); tag('करीब 6% बिजली कम', .68, .82, .125, WHT, GRN, pop(t, c('छह फ़ीसदी') - .1)); tag('AC की सेटिंग +2°C', -.80, .56, .125, WHT, BLU, pop(t, two)); tag('करीब 12% बिजली कम', .68, .56, .125, WHT, GRN, pop(t, c('बारह फ़ीसदी') - .1)); source('ऊर्जा मंत्रालय / BEE, 29 जून 2018 (अनुमान)', t, one)
            if i == 2: tag('₹4,000 × 12% = ₹480', .0, .82, .15, INK, YEL, pop(t, K[3][0] + .1))
            if i == 3:
                tag('₹4,000 × 12% = ₹480', .0, .82, .14, INK, YEL); R.tick('ok', .98, .82, .10, pop(t, ok + .4, c('फिर गड़बड़')), 30, True); tag('गड़बड़ कहाँ है? आप बताइए!', .0, .55, .115, WHT, RED, pop(t, c('गड़बड़'))); countdown(t, guess, 2.0, 1.45, .30)
        else:
            T0 = (c('फ्रिज'), c('पंखे'), c('बत्ती'), rem); L = [200 + x for _, x in THINGS]; u = [bounce_up(t, x - .1) for x in T0]
            board('bg', (199.25, .5, 1.52), 2.94, 1.52, [], 1.8, top=('बिजली का बिल: ₹4,000', BLU))
            for j, x in enumerate(L): put(f'cl{j}', 'cube', ('#eef6ff', '#fff6e0')[j % 2] if j < 3 or t < rem else '#d4f7df', (x, .46, 1.29), sc=(1.22, .02, 2.2), shadow=False)
            if u[0]: fridge('g0', (L[0], .1, .55), .72 * u[0])
            if u[1]: fan('g1', (L[1], -.05, 1.55), t, .58 * u[1], 1)
            if u[2]: lamp('g2', (L[2], .05, 1.75), 1 if t < c('बंद करना') or math.sin(t * 9) > 0 or t > rem else 0, 1.25 * u[2])
            if u[3]: ac('g3', (L[3], .1, 1.85), .72 * u[3], '24', .8, t); beam('g3b', (202.45, -1.1, 1.55), (L[3] + .3, -.2, 1.85), t)
            static('ped', 'cube', '#a86f3f', (202.45, -1.1, .5), sc=(.34, .34, 1.0)); remote('gr', (202.45, -1.12, 1.27), s=1.05)
            for j, (n, x) in enumerate(THINGS):
                tag(n, *at((L[j], .3, .42)), .115, WHT, GRN if j == 3 else INK, pop(t, T0[j]))
                if t > rem: R.tick(f'k{j}', *at((L[j] + .38, .2, 2.12)), .12, pop(t, rem + .9 + .15 * j), 25, j == 3)
            tag('₹4,000 में सबका खर्च है', 0, .86, .12, WHT, RED, pop(t, g2 + .2, rem)); tag('रिमोट से बदला सिर्फ़ AC!', 0, .86, .13, WHT, GRN, pop(t, rem + .4))
    return f, [(.2, 'thud'), (one + .1, 'pop'), (c('छह फ़ीसदी'), 'ding'), (c('बारह फ़ीसदी'), 'ding')] + [(tt, 'click') for tt, _ in K] + [(K[3][0] + .1, 'cash'), (c('गड़बड़'), 'error'), (guess, 'tick'), (guess + 1, 'tick'), (g2, 'whoosh')] + [(c(w), 'pop') for w in ('फ्रिज', 'पंखे', 'बत्ती')] + [(rem + .2, 'beep'), (rem + .9, 'pop')]

def model(n, x, t, show, heat, work, label, lab_t):
    o = V((x, .55, 0)); roomlet(n, o, 1.0, 2); ac(n + 'ac', o + V((.45, .80, 1.72)), .72, show, work, t); Kit(ac_out('o', 0, 0, 0)).put(n + 'ou', o + V((1.78, .55, 1.30)), 0, .62)
    if heat: flow(n + 'h1', [o + V((-2.25, -.2, 1.75)), o + V((-1.45, .02, 1.30)), o + V((-.55, -.1, .95))], t, '#ff7a3d', .55 * heat, .30 / heat, .055); flow(n + 'h2', [o + V((-.55, 1.5, 2.75)), o + V((-.55, .9, 1.95)), o + V((-.45, .2, 1.35))], t + .3, '#ff7a3d', .45 * heat, .34 / heat, .05)
    if work: flow(n + 'w1', [o + V((.55, .45, 1.50)), o + V((1.35, .40, 1.45)), o + V((1.80, .15, 1.40)), o + V((2.0, -.55, 1.75))], t, RED, .8 * work, .34 / work, .06)
    if label: tag(label, *at(o + V((.1, 0, 2.42))), .085, WHT, BLU, pop(t, lab_t), k=n)
def s3(c, D):
    plaza(0); studio(200, '#ffe9c9', '#e6c79c'); w, a, s, bee, fa, go = c('दीवारों') - .1, c('एसी कमरे') - .1, c('अब उसी') - .1, c('भारत के') - .1, c('आपके कमरे') - .1, c('चलिए') - .05; tw = c('चौबीस डिग्री')
    raju.play([(0, 0, X(x=0, y=-1.55, rh='brow', lh='hip', worry=.7, mouth='wavy', look=-.2, gaze=(-.5, .8), brow=.4)), (w, .4, X(rh='rest', lh='present', look=-.5, gaze=(-.8, 0), mouth='flat')), (s, .4, X(lh='present', rh='present', look=0, gaze=(0, 0), worry=0, mouth='smile')), (tw, .4, X(look=.55, gaze=(.8, .1), rh='point', lh='hip', brow=.7)), (c('कम काम'), .4, X(rh='open', lh='open', look=0, gaze=(0, 0), mouth='grin')),
               (bee, .02, X(x=201.55, y=-.6, keep=True, lh='present', rh='hip', look=-.45, gaze=(-.8, .3), mouth='smile')), (c('छह फ़ीसदी') - .2, .4, X(lh='up', brow=1)), (fa, .4, X(x=202.35, keep=True, lh='open', look=-.5, gaze=(-.9, 0), brow=.4, mouth='flat')), (go, .35, X(lh='rest', rh='fist', look=0, gaze=(0, 0), brow=.8, mouth='grin', lean=.05))])
    def f(t):
        i = shots(t, D, (-1, (0, -8.6, 3.1), (0, .2, 1.22), (0, -8.0, 2.9), (0, .2, 1.20)), (w, (-2.9, -4.9, 2.7), (-2.25, .6, 1.18), (-2.7, -4.5, 2.6), (-2.2, .6, 1.18)), (a, (-1.3, -4.7, 2.5), (-1.15, .6, 1.30), (-1.2, -4.4, 2.4), (-1.05, .6, 1.32)), (s, (0, -8.0, 2.9), (0, .2, 1.18), (0, -7.6, 2.8), (0, .2, 1.18)), (bee, (200, -6.0, 1.7), (200.1, 0, 1.42), (200, -5.6, 1.7), (200.1, 0, 1.42)), (fa, (200.2, -6.4, 1.8), (200.2, 0, 1.36), (200.2, -6.0, 1.75), (200.2, 0, 1.36)))
        raju.pose(t)
        if i < 4:
            skysun(t, -1.42, .72, .55); cool = 1 if t > a - .1 else .35; hot = 1; r24 = t > tw
            model('ra', -2.05, t, '22' if i >= 1 else None, hot, cool, 'रिमोट: 22°C' if i in (0, 3) else '', s); model('rb', 2.05, t, None if i < 1 else '24' if r24 else '22', .72 if r24 else 1, .70 if r24 else cool, ('रिमोट: 24°C' if r24 else 'रिमोट: 22°C') if i in (0, 3) else '', s if not r24 else tw)
            if i == 0: raju.sweat(t); tag('बाहर बहुत गर्मी!', .25, .84, .13, WHT, '#e8590c', pop(t, .15))
            if i == 1: tag('गर्मी अंदर आ रही है', 0, .84, .12, WHT, '#e8590c', pop(t, c('गर्मी अंदर')))
            if i == 2: tag('AC पंप की तरह गर्मी बाहर करता है', -.1, .84, .125, INK, YEL, pop(t, a + .4))
            if i == 3:
                k = ss(t, tw + .3, tw + 1.3); s_ = pop(t, s + .4)
                for x, v, col in ((-.98, 1, RED), (.98, mix(1, .80, k), GRN if k > .1 else RED)): card(f'mt{x}', x, -.80, .98, .13, PAPER, s_, 5, .03); bar(f'mb{x}', x - .46, -.845, x - .46 + .92 * v * s_, -.755, col, 7)
                tag('AC का काम', 0, -.80, .075, WHT, INK, s_, 9); note('समझाने का चित्र, नाप नहीं', t, s + .4, y=-.94)
        else:
            u = pop(t, bee + .05); board('bd', (199.35, .3, 1.55), 2.75, 1.75, [('AC की सेटिंग +1°C', 0, .30, .22, BLU, 'c'), ('करीब ?% कम बिजली', 0, -.10, .235 * (1 - ss(t, c('छह फ़ीसदी') - .3, c('छह फ़ीसदी') - .15)), GREY, 'c'), ('करीब 6% कम बिजली', 0, -.10, .235 * pop(t, c('छह फ़ीसदी') - .15), GRN, 'c'), ('हर कमरे का पक्का नाप नहीं', 0, -.55, .135 * pop(t, c('अनुमान दिया') - .1), GREY, 'c')], top=('BEE का मोटा अनुमान', BLU)) if t < fa else None
            source('ऊर्जा मंत्रालय / BEE, 29 जून 2018', t, bee, fa)
            if t >= fa:
                for j, (wd, nme) in enumerate((('धूप', 'कितनी धूप?'), ('नमी', 'कितनी नमी?'), ('देर', 'कितने घंटे?'))):
                    x = 198.15 + 1.5 * j; g = bounce_up(t, c(wd) - .15); put(f'pd{j}', 'rod', '#ffffff', (x, .2, 0), sc=(.50, .50, .75)); put(f'pe{j}', 'rod', (YEL, '#5db7f5', ORG)[j], (x, .2, .75), sc=(.54, .54, .06))
                    if g > .01:
                        if j == 0: sunball('is', (x, .1, 1.45), .24 * g, t)
                        elif j == 1:
                            for m, (dx, dz, r_) in enumerate(((-.22, .1, .13), (.2, .0, .16), (0, .42, .11))): zz = 1.35 + dz + .04 * math.sin(t * 2 + m); put(f'dr{m}', 'ball', '#5db7f5', (x + dx, .1, zz), sc=r_ * g); put(f'dc{m}', 'cone', '#5db7f5', (x + dx, .1, zz + r_ * .5 * g), sc=(r_ * .86 * g, r_ * .86 * g, r_ * 1.5 * g))
                        else: clock('ik', (x, .1, 1.42), 10 + (t * .5) % 4, (t * 60) % 60, 1.0 * g)
                    tag(nme, *at((x, -.32, .42)), .092, WHT, INK, pop(t, c(wd)))
                tag('हर घर का जवाब अलग', -.18, .84, .12, INK, YEL, pop(t, c('असर') - .3))
    return f, [(.15, 'pop'), (w, 'whoosh'), (a, 'whoosh'), (c('गर्मी बाहर'), 'motor'), (tw, 'beep'), (tw + .1, 'pop'), (bee, 'card'), (c('छह फ़ीसदी'), 'ding')] + [(c(w_), 'pop') for w_ in ('धूप', 'नमी', 'देर')] + [(go, 'idea')]

def s4(c, D):
    room(0); table(); T1, T2, T3, T4, T5 = c('दो सौ यूनिट') - .1, c('आठ रुपये') - .1, c('सोलह सौ') - .1, c('अब दो सौ') - .05, c('और चौबीस') - .05; r24, r192, bad_ = c('चौबीस।') - .05, c('एक सौ बानवे') - .1, c('अरे भाई') - .1; sweet = c('मिठाई') - .1
    rows = [(.3, '₹4,000 × 12% = ₹480', INK), (T1, 'AC: 200 यूनिट', INK), (T2, '200 × ₹8 = ₹1,600', INK), (T4 + .9, '200 × 12% = 24 यूनिट', BLU), (T5 + .5, '24 × ₹8 = ₹192', GRN)]; late = {2: (T3, '200 × ₹8 = ?'), 3: (r24, '200 × 12% = ?'), 4: (r192, '24 × ₹8 = ?')}
    raju.play([(0, 0, X(x=.72, y=-.45, lh='open', rh='hip', look=-.35, gaze=(-.7, 0), brow=.4)), (T2, .4, X(lh='chin')), (T3, .4, X(lh='point', brow=.8, mouth='smile')), (T4, .4, X(lh='think', rh='think', gaze=(-.4, .7), look=-.1, mouth='flat')), (r24, .3, X(lh='up', rh='hip', brow=1, look=-.2, mouth='smile', gaze=(-.3, 0))), (T5, .3, X(lh='point', look=-.4, gaze=(-.8, .3))),
               (r192 + .55, .25, X(lh='cheek', rh='cheek', eye=1.5, brow=1.4, mouth='o', look=0, gaze=(0, -.5), lean=-.08)), (bad_, .4, X(lh='open', rh='open', eye=1.1, brow=.4, worry=1, mouth='wavy', gaze=(0, 0), lean=0)), (sweet, .4, X(look=.5, gaze=(1, -.3), rh=(.42, .34, -.12), lh='cheek', worry=1))])
    def f(t):
        i = shots(t, D, (-1, (.05, -4.9, 1.85), (.05, -1.0, 1.52), (-.05, -4.55, 1.85), (-.02, -1.0, 1.56)), (T4 - .05, (-.15, -4.4, 1.9), (-.12, -1.0, 1.72), (-.12, -4.3, 1.9), (-.08, -1.0, 1.80)), (bad_, (.18, -5.0, 1.9), (.18, -1.0, 1.70), (.22, -4.8, 1.9), (.24, -1.0, 1.70)))
        raju.pose(t); n = sum(t > a for a, *_ in rows); up = sum(ss(t, a, a + .35) for a, *_ in rows); dz = .195; H = .76 + dz * up; x0 = -.62; W_ = 1.50
        put('tp', 'cube', '#ffffff', (x0, -1.02, Z + H / 2 + .02), sc=(W_, .012, H)); [put(f'tz{k}', 'cube', '#e8edf3', (x0 - W_ / 2 + .05 + k * .1, -1.02, Z + H + .02), (0, PI / 4, 0), (.062, .011, .062), False) for k in range(15)]
        for k in range(n):
            z = Z + .76 + dz * (up - k - .55); tx = rows[k][1] if k not in late or t > late[k][0] else late[k][1]; s = .125 * (pulse(t, late[k][0], .15) if k in late else 1); text3('tr', tx, rows[k][2], (x0, -1.035, z), size=s)
            if k == 0: strike('ts', (x0 - .62, -1.045, z), (x0 + .62, -1.045, z), t, bad_ + .3, w=.014)
        calc('ca', (x0, -1.32, Z + .24), s=.78, show='' if t < .3 else ('₹480', '200', '₹1,600' if t > T3 else '200 × ₹8', '24' if t > r24 else '200 × 12%', '₹192' if t > r192 else '24 × ₹8')[max(0, n - 1)]); remote('re', (-1.62, -1.2, Z + .23), s=.9)
        gone = t > r192 + .5; plate('pl', (.62, -1.25, Z), 4 if gone else 11, .95); puff('pp', (.62, -1.35, Z + .1), t, r192 + .45, .42); u = ss(t, sweet, sweet + .8); sweets('sw', (1.22 + 1.6 * u, -1.1, Z + .5 * math.sin(PI * u) - .9 * u * u), .82); bowl('ch', (1.02, -1.5, Z), s=.9)
        if t < T4 - .05: tag('₹8/यूनिट, 200 यूनिट: उदाहरण', .92, -.90, .06, WHT, INK, pop(t, T1), 6); tag('AC का हिस्सा ₹1,600', .80, .84, .12, WHT, BLU, pop(t, T3 + .2))
        elif i == 1: tag('24 यूनिट', 1.05, .74, .17, WHT, BLU, pop(t, r24, r192 - .3)); tag('₹192', 1.05, .72, .26, WHT, GRN, pop(t, r192) * pulse(t, r192 + .3))
        else: tag('सही अंदाज़ा: ₹192', .98, .80, .15, WHT, GRN, pop(t, bad_ + .5))
    return f, [(.3, 'calc')] + [(a, 'calc') for a, *_ in rows[1:]] + [(T3, 'ding'), (r24, 'ding'), (r192, 'cash'), (r192 + .5, 'boing'), (bad_ + .3, 'pen'), (sweet, 'slip')]

HA, HB = home(None), home(None, '#dcebf7', '#2f6fb5')
def tower(n, x, y, units, saved, t, t0, ts):
    """Ten units per brick; the saved part on top turns green and lifts off."""
    k = units // 10; dz = .085; g = float(saved) / 10; m = min(k, (t - t0) / .035)
    for j in range(int(max(0, m))): put(f'{n}{j}', 'cube', BLU if j % 2 else '#4c8cf0', (x, y, dz * (j + .5)), sc=(.52, .40, dz * .9))
    if t > ts: h = g * dz; put(n + 'g', 'cube', GRN, (x, y - .012, k * dz - h / 2 + .14 * ss(t, ts, ts + .4) + .02), sc=(.56, .44, h))
def s5(c, D):
    plaza(0); studio(200); studio(300, '#ffe9c9', '#e6c79c'); a, l, u, sv, one, sl, fx, two = c('अब बगल'), c('वो लोग') - .1, c('सिर्फ़ सौ') - .1, c('बारह यूनिट') - .1, c('एक ही रिमोट') - .1, c('आपके यहाँ') - .1, c('बिल का') - .1, c('और अगर') - .1; r96 = c('छियानवे') - .1
    ST = [(-.55, .30), (.55, .60), (1.65, .90)]
    for j, (x, h) in enumerate(ST): static(f'sp{j}', 'cube', ('#3fae6a', '#eab308', '#e8675c')[j], (200 + x, .1, h / 2), sc=(1.1, 1.5, h)); text3x(f'st{j}', ('स्लैब 1', 'स्लैब 2', 'स्लैब 3')[j], (200 + x, -.67, h - .14))
    raju.ground = lambda p: 0 if p.x < 150 or p.x > 250 else next((h for x, h in reversed(ST) if p.x > 200 + x - .55), 0)
    raju.play([(0, 0, X(x=0, y=-.75, rh='point', lh='hip', look=.5, gaze=(.8, .2), brow=.5)), (l, .4, X(rh='present', gaze=(.8, 0))), (u, .4, X(look=.35, gaze=(.6, -.3))), (sv, .4, X(rh='open', lh='open', look=0, gaze=(0, 0))), (one, .4, X(lh='present', rh='present', brow=.9, mouth='grin')), (c('और बचत आधी'), .3, X(shrug=.7, lh='open', rh='open', tilt=.10)),
               (sl, .02, X(x=197.9, y=-.0, yaw=.0, keep=True, shrug=0, tilt=0, lh='rest', rh='rest', mouth='smile')), (sl + .15, 3.0, X(x=201.65)), (sl + 3.3, .4, X(rh='point', lh='hip', gaze=(-.2, -.6), look=-.3)), (fx, .02, X(x=301.6, y=-.6, keep=True, yaw=0, lh='present', rh='hip', look=-.45, gaze=(-.8, .2), brow=.4)), (two, .4, X(lh='up', rh='up', eye=1.2, brow=1)), (c('फिर बदल'), .4, X(lh='open', rh='open', shrug=.8, eye=1, mouth='wavy', look=0, gaze=(0, 0), worry=.6))])
    def f(t):
        i = shots(t, D, (-1, (0, -8.4, 2.7), (0, 0, 1.38), (0, -7.6, 2.5), (0, 0, 1.36)), (sl, (200.1, -6.8, 2.2), (200.1, 0, 1.25), (200.3, -6.3, 2.2), (200.4, 0, 1.32)), (fx, (300, -6.2, 1.75), (300.1, 0, 1.38), (300, -5.8, 1.75), (300.1, 0, 1.38)))
        raju.pose(t)
        if i == 0:
            HA.put('ha', (-2.75, .5, 0), 0, .40); HB.put('hb', (2.75, .5, 0), 0, .40); mini('nb', (2.95, -.72, 0), 1.35, '#e85d9e', -.3, False); tower('ta', -1.15, -.7, 200, E.saved_units, t, -9, sv); tower('tb', 1.15, -.7, 100, E.half_saved_units, t, u, sv)
            tag('राजू: 200 यूनिट', *at((-1.95, -.7, 2.35)), .10, WHT, BLU); tag('पड़ोसी: 100 यूनिट', *at((2.05, -.7, 2.35)), .10, WHT, BLU, pop(t, u)); tag('कम घंटे', *at((2.75, .4, 1.95)), .08, INK, YEL, pop(t, l + .2, u))
            tag('24 यूनिट = ₹192', *at((-2.2, -.75, .16)), .115, WHT, GRN, pop(t, r96)); tag('12 यूनिट = ₹96', *at((2.3, -.85, .16)), .115, WHT, GRN, pop(t, r96) * pulse(t, r96 + .3)); tag('इस्तेमाल आधा, बचत भी आधी', 0, .87, .125, INK, YEL, pop(t, c('और बचत') - .1)); note('उदाहरण: दोनों घरों में ₹8/यूनिट', t, u)
        elif i == 1:
            h = c('दर लगती') - .2; x, z = 201.65, .90; tag('कौन सी यूनिटें घटेंगी?', -.45, .84, .125, INK, YEL, pop(t, c('जिन यूनिटों') - .1)); veil('tpg', 'cube', GRN, (x, .1, z + .012), sc=(1.12, 1.52, .03), a=.9 * ss(t, h - .6, h - .2)); tag('ऊपर वाली दर देखिए', *at((199.75, -.7, 1.62)), .125, WHT, GRN, pop(t, h)); note('हर शहर की दरें अलग हैं', t, sl + .5)
        else:
            k = ss(t, two, two + .3); board('fb', (299.2, .3, 1.50), 2.5, 1.9, [('बिजली:  यूनिट × दर', 0, .30, .155, INK, 'c'), ('फ़िक्स्ड चार्ज', 0, -.10, .185, RED, 'c'), ('AC की सेटिंग से नहीं घटता', 0, -.42, .115 * pop(t, fx + .7), GREY, 'c')], top=('बिजली का बिल (नमूना)', BLU)) if t < two else None
            if t >= two:
                h = 2 * ss(t, c('दो घंटे'), c('दो घंटे') + .9); clock('ck', (298.75, .2, 1.72), 10 + h, 60 * (h % 1), 1.9 * pop(t, two)); tag('24°C', *at((298.75, .2, 2.85)), .14, WHT, BLU, pop(t, two)); tag('+2 घंटे', *at((298.75, .2, .62)), .13, WHT, RED, pop(t, c('दो घंटे'))); s = pop(t, two + .3); g = 1 - .82 * ss(t, c('दो घंटे') + .2, c('पूरा हिसाब') + .6)
                put('bb', 'cube', '#ffffff', (300.35, .3, 1.35), sc=(.62 * s, .1, 1.75 * s)); put('bg', 'cube', GRN, (300.35, .22, .52 + .80 * g * s), sc=(.50 * s, .1, 1.60 * g * s)); tag('बचत?', *at((300.35, .2, 2.45)), .13, WHT, GRN if g > .6 else '#d97d12', s)
    return f, [(l + .2, 'pop'), (u, 'rise'), (sv, 'ding'), (r96, 'cash'), (c('और बचत'), 'pop'), (sl + .2, 'steps'), (sl + 1.4, 'steps'), (c('दर लगती') - .2, 'ding'), (fx, 'card'), (c('दो घंटे'), 'ticks'), (c('फिर बदल'), 'boing')]
def text3x(k, s, loc): m, _, _ = text(nm('3', s, WHT), s, WHT); static(k, m, WHT, loc, SOUTH, (.17,) * 3, False)

KWH = ('7.1', '6.2', '6.9', '6.1', '7.0', '6.2')
def s6(c, D):
    room(0); room(60); table(60); ap, nt, hr, av, sl, rest, ms, q = c('अगर एसी') - .1, c('कुछ रातें बाईस') - .1, c('घंटे बराबर') - .1, c('औसत') - .1, c('साथ में') - .1, c('आराम') - .1, c('मेरे यहाँ') - .1, c('आप रात') - .1; sent = c.end('मिठाई अगली बार!') - .1
    raju.play([(0, 0, X(x=2.05, y=-.5, lh='present', rh='hip', look=-.4, gaze=(-.8, .3), brow=.5)), (ap, .4, X(lh=(-.34, .34, .02), look=-.3, gaze=(-.6, -.2))), (nt, .4, X(lh='point', look=-.5, gaze=(-1, .5))), (hr, .4, X(lh='up', look=-.2, gaze=(-.3, 0))), (av, .4, X(lh='chin', look=-.5, gaze=(-.9, .3), mouth='flat')), (sl, .4, X(lh='open', rh='rest', mouth='smile', look=-.2)), (rest, .3, X(lh='up', rh='up', mouth='o', eye=.55, lean=-.12, tilt=.14)),
               (ms, .02, X(x=60, y=-.42, keep=True, lh='hip', rh='open', lean=0, tilt=0, eye=1, look=0, gaze=(-.4, -.5), mouth='smile')), (c('मिठाई अगली') - .1, .35, X(rh='up', mouth='grin', gaze=(0, 0), brow=.9)), (q, .4, X(lh='open', rh='palm', lean=.10, brow=.8, mouth='smile'))])
    def f(t):
        i = shots(t, D, (-1, (.75, -6.2, 1.9), (.75, 0, 1.62), (.70, -5.6, 1.85), (.70, 0, 1.62)), (nt, (-.35, -6.0, 1.95), (-.30, .5, 1.72), (-.30, -5.7, 1.95), (-.25, .5, 1.72)), (sl, (.5, -6.4, 1.9), (.45, 0, 1.6), (.7, -5.6, 1.85), (.8, 0, 1.58)), (ms, (59.6, -3.6, 1.95), (59.58, -1.2, 1.26), (59.5, -3.15, 1.85), (59.42, -1.2, 1.27)), (q, (60, -5.2, 1.85), (60, -.5, 1.45), (60, -4.6, 1.8), (60, -.5, 1.47)))
        raju.pose(t)
        if i < 3:
            night(.30); ac('ac', (2.15, .95, 2.78), 1, '22' if t < c('कुछ चौबीस') else '24', .5, t); lamp('lm', (-3.9, .5, 3.1), 0, 1); put('mo', 'ball', '#fff3c4', (-4.2, 1.0, 2.25), sc=(.17, .05, .17), shadow=False)
            for j in range(6):
                t0 = nt - .05 + .13 * j if t > 0 else 0; warm = j % 2; g = pop(t, nt + .1 + (c('कुछ चौबीस') - nt - .1) * warm + .13 * (j // 2)); x = -2.15 + .66 * j
                if g: leaf(f'n{j}', (x, .98, 2.25), SOUTH, .72 * g, f'रात {j + 1}', f'{24 if warm else 22}°', '#d97d12' if warm else BLU, size=.36)
                h = pop(t, av - 1.2 + .08 * j)
                if h: put(f'kb{j}', 'cube', '#ffffff', (x, 1.0, 1.66), sc=(.56 * h, .03, .30 * h)); text3(f'kb{j}', KWH[j], INK, (x, .97, 1.665), size=.19 * h)
                z = pop(t, sl + .3 + .08 * j)
                if z: put(f'sb{j}', 'cube', '#1d2f5f', (x, 1.0, 1.30), sc=(.56 * z, .03, .24 * z)); text3(f'sb{j}', ('ठीक', 'अच्छी', 'अच्छी', 'अच्छी', 'ठीक', 'ठीक')[j], '#ffe88a', (x, .97, 1.305), size=.14 * z)
            if t > ap and t < nt: s = pop(t, ap + .1); phone('ap', (-.25, -.6, 1.55), SOUTH, 2.35 * s, (('आज रात', .20, .06, GREY, None), ('7.1 यूनिट', .07, .085, INK, None), ('नमूना ऐप', -.32, .045, GREY, None)), 'AC की खपत', 0, '#2470e0'); [put(f'gb{k}', 'cube', '#4c8cf0', (-.25 - .315 + .105 * k, -.68, 1.02 + .08 * v), sc=(.075 * s, .01, .16 * v * s), shadow=False) for k, v in enumerate((1.2, 1.9, 1.6, 1.2, 1.0, 1.1, 1.3))]
            tag('हर रात बराबर घंटे', 0, -.62, .10, INK, YEL, pop(t, hr + .1, av - .35)); tag('22°C: औसत 7.0', -.55, -.62, .10, WHT, BLU, pop(t, av, sl - .3)); tag('24°C: औसत 6.2', .55, -.62, .10, WHT, '#d97d12', pop(t, av + .35, sl - .3)); tag('नींद भी लिखिए', -.45, -.62, .10, WHT, '#1d2f5f', pop(t, sl + .2)); tag('यूनिट', *at((-2.75, 1, 1.66)), .06, WHT, INK, pop(t, av - 1.2) if i == 1 else 0); note('उदाहरण के आँकड़े: आपके घर के अलग होंगे', t, nt)
            tag('घर की जाँच', .0, .87, .12, INK, YEL, pop(t, .1, nt))
        else:
            new = (('समोसे मेरी तरफ़ से,\nमिठाई अगली बार!', .08, .044, INK, '#d6f5c4'),); w = t > c('समोसे मेरी') - .15; desk(t, '₹192', new if w else DRAFT, k=4, sweet=False, ox=60, send=pulse(t, sent, -.25))
            if i == 3: g = ss(t, sent - .8, sent - .05); finger('fi', V((60, 0, 0)) + PH + LEANING @ V((.145, -.31, .06)) + V((.05, -.05, .30 * (1 - g))), .85); tag('भेज दिया!', .85, .72, .13, WHT, GRN, pop(t, sent + .05))
            if i == 4: tag('आपका AC कितने °C पर?', 0, .84, .135, INK, YEL, pop(t, q + .1)); tag('और कितने घंटे?', 0, .57, .115, WHT, BLU, pop(t, c('कितने घंटे') - .1)); tag('कमेंट में लिखिए', 1.25, -.88, .075, WHT, RED, pop(t, c('कितने घंटे') + .4), 9)
    return f, [(ap + .1, 'pop'), (c('कुछ रातें बाईस'), 'card'), (c('कुछ चौबीस'), 'card'), (hr, 'tick'), (av, 'calc'), (av + .35, 'ding'), (sl, 'night'), (ms, 'whoosh'), (sent, 'click'), (sent + .05, 'sparkle'), (q + .1, 'pop')]

def thumb(c, D):
    room(0); raju.play([(0, 0, X(x=1.02, y=-.55, lh='cheek', rh='cheek', look=-.30, gaze=(-.7, -.4), eye=1.45, brow=1.4, mouth='o', worry=.4))])
    def f(t):
        CUTS[:] = [-1]; camera((.0, -4.1, 1.62), (.0, 0, 1.48)); bill('bi', (-1.12, .1, 1.45), Quaternion((1, 0, 0), math.radians(86)) @ Quaternion((0, 0, 1), .06), 1.7, int(E.bill)); q = Quaternion((1, 0, 0), math.radians(80)); C = V((.0, -.9, 1.23)); calc('ca', C, q, 1.42, '₹480'); raju.pose(0)
        finger('fi', on(C, q, 1.42)(.14, -.20, .20), .95); tag('₹480 की बचत?', 0, .80, .235, WHT, RED); tag('AC 22° से 24°', -1.12, -.80, .17, WHT, BLU)
    return f, []
SCENES = [s1, s2, s3, s4, s5, s6]
