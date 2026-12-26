# SPDX-License-Identifier: GPL-3.0-or-later
"""E03: petrol or electric car over five years. Two people, the same two cars, two right answers."""
import facts
from props2 import *
F = facts.e03(); LEADS = {1: .3}; TAILS = {1: .6, 4: .7, 6: .5}; MOOD = {1: (.7, .9, .7, .6), 2: (.9, .6, .5, .3), 3: (.9, .45, .5, .3), 5: (.9, .7, .6, .4)}
PET, EVC = '#e8703a', '#1f9d6b'; sis = Friend('sis', PINK, ('bun',))
def pair(t, x=2.35, y=1.2, z=.14, d=0): car('cp', (-x, y, z), PET, 1, d, 'पेट्रोल'); car('ce', (x, y, z), EVC, 1, d, 'EV')

def s1(c, D):
    studio(0, '#d8ecf7', '#c9d6df'); podium('p1', (-2.35, 1.3, 0)); podium('p2', (2.35, 1.3, 0)); r, i_, f_ = c('मैंने हिसाब') - .1, c('उसने लगाया') - .1, c('अब घर में') - .1
    raju.play([(0, 0, X(x=-2.6, y=-.75, rh='present', lh='rest', mouth='grin', brow=.7)), (.1, 1.4, X(x=-.62)), (1.6, .4, X(look=.4, gaze=(.6, 0), rh='open')), (r, .4, X(lh='present', rh='hip', look=-.5, gaze=(-.8, .1), brow=.6)), (i_, .3, X(look=.6, gaze=(1, 0), eye=1.35, brow=1.2, lh='rest', mouth='o')), (f_, .4, X(rh='up', lh='up', look=0, eye=1, gaze=(0, 0), mouth='grin', brow=.8)), (c('पास कौन') - .1, .4, X(look=.6, gaze=(.9, 0), rh=(.30, .34, .06), lh=(.30, .34, .06), brow=.3, mouth='flat', lean=.05))])
    sis.play([(0, 0, X(x=2.6, y=-.75, lh='present', mouth='smile')), (.2, 1.4, X(x=.62)), (1.7, .4, X(look=-.35, gaze=(-.6, 0), lh='hip', rh='hip')), (i_, .35, X(rh='present', look=.5, gaze=(.8, .1), brow=.7, mouth='grin')), (f_, .4, X(rh='hip', look=-.6, gaze=(-1, 0), worry=-.5, brow=-.2, mouth='flat')), (c('पास कौन') - .1, .4, X(rh=(-.38, .36, .02), lean=.08))])
    def f(t):
        i = shots(t, D, (-1, (0, -8.6, 2.2), (0, .4, 1.28), (0, -7.8, 2.1), (0, .4, 1.28)), (r, (-1.45, -5.2, 1.8), (-1.45, 0, 1.30), (-1.40, -4.8, 1.75), (-1.42, 0, 1.32)), (i_, (1.45, -5.2, 1.8), (1.45, 0, 1.30), (1.40, -4.8, 1.75), (1.42, 0, 1.32)), (f_, (0, -4.6, 1.75), (0, 0, 1.36), (0, -3.9, 1.7), (0, 0, 1.42)))
        pair(t); raju.pose(t); sis.pose(t)
        if i in (0, 3): tag('₹10 लाख', *at((-2.35, 1.2, 1.98)), .12, WHT, PET, pop(t, c('वही कीमतें') - .1) if i == 0 else 0); tag('₹13 लाख', *at((2.35, 1.2, 1.98)), .12, WHT, EVC, pop(t, c('वही कीमतें') + .15) if i == 0 else 0)
        if i == 0: tag('वही शोरूम, वही दो कारें', 0, .82, .125, INK, YEL, pop(t, .4))
        b1, b2 = pop(t, r), pop(t, i_)
        if b1 and i != 3: receipt('q1', (-1.75, -.9, 1.10), 1.25, 1.0, [('पेट्रोल', 0, .02, .27, PET, 'c'), ('सस्ता!', 0, -.30, .25, INK, 'c')], b1, top=('राजू का हिसाब', BLU))
        if b2 and i != 3: receipt('q2', (1.75, -.9, 1.10), 1.25, 1.0, [('इलेक्ट्रिक', 0, .02, .27, EVC, 'c'), ('सस्ती!', 0, -.30, .25, INK, 'c')], b2, top=('बहन का हिसाब', PINK))
        if i == 3: key_('k1', raju.L, t, PET, 1.2); key_('k2', raju.R, t + .5, EVC, 1.2); tag('गणित में पास कौन?', 0, .82, .15, WHT, RED, pop(t, c('पास कौन') - .1)); tag('दोनों चाबियाँ राजू के पास!', 0, -.86, .08, INK, YEL, pop(t, f_ + .5, c('पास कौन') + .6))
    return f, [(.1, 'steps'), (c('वही कीमतें'), 'pop'), (r, 'card'), (i_, 'card'), (f_ + .2, 'ding'), (c('पास कौन'), 'boing')]

def s2(c, D):
    studio(0, '#d8ecf7', '#c9d6df'); podium('p1', (-2.35, 1.3, 0)); podium('p2', (2.35, 1.3, 0)); road(200); plaza(400); ev, gp, q, fst, sl, end = c('उसी काम') - .1, c('यानी इलेक्ट्रिक') - .1, c('सवाल है') - .1, c('पहले सिर्फ़') - .1, c('बाकी खर्चों') - .1, c('आखिर में') - .1
    raju.play([(0, 0, X(x=0, y=-.9, lh='present', rh='rest', look=-.5, gaze=(-.8, .1), brow=.5)), (ev, .4, X(lh='rest', rh='present', look=.5, gaze=(.8, .1))), (gp, .4, X(lh='cheek', rh='open', look=0, gaze=(0, 0), eye=1.25, brow=1.1, mouth='o')), (q, .02, X(x=201.9, y=1.75, keep=True, lh='chin', rh='hip', look=-.3, gaze=(-.5, .2), eye=1, brow=.4, mouth='flat')), (c('वापस आएँगे'), .4, X(lh='open', rh='open', shrug=.7, look=0, gaze=(0, 0))),
               (fst, .02, X(x=400.2, y=-.7, keep=True, lh='present', rh='hip', shrug=0, look=-.5, gaze=(-.8, .2), mouth='smile')), (sl, .4, X(lh='hip', rh='present', look=.5, gaze=(.8, .2))), (end, .4, X(rh='point', look=.4, brow=1, mouth='grin'))])
    def f(t):
        i = shots(t, D, (-1, (0, -8.4, 2.1), (0, .4, 1.30), (0, -7.8, 2.0), (0, .4, 1.30)), (gp, (0, -7.0, 2.0), (0, .4, 1.36), (0, -6.4, 1.9), (0, .4, 1.36)), (q, (199.6, -9.0, 4.2), (199.8, 0, .85), (200.2, -8.4, 4.0), (200.2, 0, .85)), (fst, (400.1, -6.0, 1.75), (400.1, 0, 1.42), (400.1, -5.5, 1.7), (400.1, 0, 1.42)))
        raju.pose(t)
        if i < 2:
            pair(t); tag(inr(roll(0, 1000000, t, c('दस लाख') - .5, .8)), *at((-2.35, 1.2, 2.12)), .17, WHT, PET, pop(t, .15)); tag(inr(roll(0, 1300000, t, c('तेरह लाख') - .5, .8)), *at((2.35, 1.2, 2.12)), .17, WHT, EVC, pop(t, ev))
            if i == 1: tag('खरीदते ही ₹3,00,000 ज़्यादा', 0, .80, .15, WHT, RED, pop(t, c('तीन लाख') - .15))
            note('उदाहरण की ऑन रोड कीमतें', t, .2)
        elif i == 2:
            u = t - q; d = 5.2 * u; moving(200, d); car('cp', (198.5 + .9 * math.sin(u * .8), 1.0, .03), PET, .95, d, 'पेट्रोल', shake=.012 * math.sin(t * 30)); car('ce', (200.6 - .9 * math.sin(u * .8), -1.75, .03), EVC, .95, d, 'EV', shake=.008 * math.sin(t * 34))
            tag('5 साल में ₹3 लाख वापस?', 0, .82, .15, INK, YEL, pop(t, q + .2))
        else:
            a, b = pop(t, fst + .1), pop(t, sl); board('b1', (398.65, .3, 1.55), 2.1, 1.7, [('1. कार की कीमत', 0, .18, .20, INK, 'c'), ('2. चलाने की ऊर्जा', 0, -.18, .20, INK, 'c'), ('(पेट्रोल या बिजली)', 0, -.48, .14, GREY, 'c')], a or .001, top=('अभी का हिसाब', BLU))
            if b: receipt('b2', (401.75, .1 - .25 * ss(t, end, end + .4), 1.55), 1.35, 1.35, [('ब्याज?', 0, .18, .17, INK, 'c'), ('बीमा?', 0, -.07, .17, INK, 'c'), ('सर्विस?', 0, -.32, .17, INK, 'c')], b * pulse(t, end + .1), top=('बाकी खर्च', ORG), col='#fff3df')
            if t > end: tag('ये पर्ची याद रखिए!', .85, -.82, .10, INK, YEL, pop(t, end + .2))
    return f, [(c('दस लाख') - .4, 'meterrun'), (c('तेरह लाख') - .4, 'meterrun'), (c('तीन लाख'), 'error'), (q, 'whoosh'), (fst + .1, 'card'), (sl, 'paper'), (end + .2, 'pop')]

def s3(c, D):
    studio(0, '#ffe9c9', '#e6c79c'); studio(200, '#dff0e4', '#c4d8c9'); studio(300, '#dff0e4', '#c4d8c9'); lt, km, rs, ev, un, ls, r8, gap, per, end = c('पेट्रोल सौ') - .1, c('माइलेज') - .1, c('तो सौ') - .1, c('इलेक्ट्रिक कार') - .1, c('मान लीजिए घर') - .1, c('इसमें चार्जिंग') - .1, c('आठ रुपये') - .1, c('सौ किलोमीटर पर अंतर') - .1, c('यानी हर') - .1, c('अब देखिए') - .1
    raju.play([(0, 0, X(x=1.05, y=-1.1, lh='present', rh='hip', look=-.4, gaze=(-.8, .1), brow=.5)), (km, .4, X(lh='point')), (rs, .4, X(lh='rest', rh='present', look=.55, gaze=(.9, .2))), (ev, .02, X(x=201.05, y=-1.1, keep=True, lh='present', rh='hip', look=-.5, gaze=(-.8, 0))), (un, .4, X(lh='point', look=-.4, gaze=(-.5, .5))), (ls, .4, X(lh='open', look=0, gaze=(0, 0))), (r8, .4, X(rh='present', lh='rest', look=.55, gaze=(.9, .2))),
               (gap, .02, X(x=300, y=-1.1, keep=True, lh='present', rh='present', look=0, gaze=(0, 0), brow=.6)), (per, .4, X(lh='up', rh='hip', brow=1, mouth='grin')), (end, .4, X(lh='open', rh='open', lean=.07, shrug=.4))])
    def f(t):
        i = shots(t, D, (-1, (0, -7.6, 2.1), (.0, 0, 1.30), (0, -7.0, 2.0), (.05, 0, 1.30)), (ev, (200, -7.6, 2.1), (200, 0, 1.30), (200, -7.0, 2.0), (200.05, 0, 1.30)), (gap, (300, -6.2, 1.9), (300, 0, 1.38), (300, -5.7, 1.8), (300, 0, 1.38)))
        raju.pose(t); R1 = [('100 किमी ÷ 20', 0, .22, .17, INK, 'c'), ('= 5 लीटर', 0, -.02, .20 * pop(t, c('पाँच लीटर') - .1), PET, 'c'), ('5 × ₹100', 0, -.27, .17 * pop(t, c('पाँच सौ') - .3), INK, 'c'), ('= ₹500', 0, -.55, .27 * pop(t, c('पाँच सौ') - .05), RED, 'c')]
        R2 = [('15 यूनिट', 0, .22, .20 * pop(t, c('पंद्रह') - .1), INK, 'c'), ('(मीटर पर)', 0, -.02, .14 * pop(t, c('पंद्रह')), GREY, 'c'), ('15 × ₹8', 0, -.27, .17 * pop(t, r8), INK, 'c'), ('= ₹120', 0, -.55, .27 * pop(t, c('एक सौ बीस') - .1), GRN, 'c')]
        if i == 0:
            d = 100 * ss(t, 0, rs + .5); rollers('rq', (-1.9, .6, 0), d * .6); car('cp', (-1.9, .6, .19), PET, .95, d * .6, 'पेट्रोल', shake=.010 * math.sin(t * 34) * (d < 100)); odo('od', (-1.9, .9, 2.15), round(d)); s = pop(t, rs)
            if s: receipt('r1', (2.45, -.2, 1.32), 1.55, 1.7, R1, s, top=('पेट्रोल की रसीद', PET))
            for j in range(5):
                g = pop(t, c('पाँच लीटर') - .1 + .1 * j)
                if g: can(f'cn{j}', (-3.3 + .42 * j, -1.05, 0), .95 * g)
            tag('₹100/लीटर', -1.1, -.62, .10, WHT, PET, pop(t, lt + .2, rs)); tag('20 किमी/लीटर', -.35, -.62, .10, WHT, PET, pop(t, km + .1, rs)); note('उदाहरण की कीमत और माइलेज', t, .2)
        elif i == 1:
            d = 100 * ss(t, ev, un - .2); rollers('ro', (198.1, .6, 0), d * .6); car('ce', (198.1, .6, .19), EVC, .95, d * .6, 'EV', shake=.006 * math.sin(t * 34) * (0 < d < 100)); s = pop(t, un)
            if t < un: odo('od', (198.1, .9, 2.15), round(d))
            v = 15 * ss(t, un + .2, c('यूनिट लगीं')); 
            if t >= un:
                meter('me', (199.62, .75, 1.85), str(int(v)), 1.25 * s, name='घर का मीटर'); P = cable('cb', (199.62, .62, 1.45), (199.62 - .02, -.12, .82), sag=.25); cable('cc', (199.60, -.12, .82), (199.35, .35, .85), sag=.02, k=2)
                if v < 15: flow('fl', [V((199.62, .55, 1.40)), V((199.60, -.16, .84)), V((199.0, -.12, .75))], t, YEL, .9, .22, .05)
            tag('चार्जिंग का नुकसान भी शामिल', -.72, .84, .10, INK, YEL, pop(t, ls + .1)); g = pop(t, un + .3)
            if g: receipt('r2', (202.45, -.2, 1.32), 1.55, 1.7, R2, g, top=('EV की रसीद', EVC))
            note('उदाहरण: ₹8/यूनिट', t, ev)
        else:
            receipt('r1', (298.2, -.2, 1.35), 1.55, 1.7, [(a, x, y, s, k, l) for (a, x, y, _, k, l), s in zip(R1, (.17, .20, .17, .27))], 1, top=('पेट्रोल की रसीद', PET)); receipt('r2', (301.8, -.2, 1.35), 1.55, 1.7, [(a, x, y, s, k, l) for (a, x, y, _, k, l), s in zip(R2, (.20, .14, .17, .27))], 1, top=('EV की रसीद', EVC))
            tag('100 किमी पर ₹380 का अंतर', 0, .82, .14, WHT, BLU, pop(t, c('तीन सौ अस्सी') - .1, per)); tag('₹380 ÷ 100 = ₹3.80 हर किमी', 0, .82, .15, WHT, GRN, pop(t, c('तीन रुपये अस्सी') - .1)); note('उदाहरण: पेट्रोल ₹100/लीटर, बिजली ₹8/यूनिट', t, gap)
    return f, [(.1, 'motor'), (rs, 'paper'), (c('पाँच लीटर'), 'pop'), (c('पाँच सौ'), 'cash'), (ev, 'whoosh'), (ev + .2, 'motor'), (un + .3, 'meterrun'), (c('एक सौ बीस'), 'cash'), (gap, 'whoosh'), (c('तीन सौ अस्सी'), 'ding'), (c('तीन रुपये अस्सी'), 'ding')]

def laptop(n, loc, s=1): Kit([B('b', '#c3ccd6', 0, 0, .012, .40, .28, .024), B('s', '#5b6678', 0, .17, .15, .40, .02, .27, (-.25, 0, 0)), B('g', '#9fdcff', 0, .157, .15, .36, .012, .23, (-.25, 0, 0))]).put(n, loc, 0, s)
def s4(c, D):
    plaza(0); m, sv, bt, ch, ct = c('महीने में') - .1, c('हर किलोमीटर') - .1, c('लेकिन दिए') - .1, c('तो पाँच साल') - .1, c('बिल्ली') - .1
    H = V((.55, -.1, 1.02))
    raju.play([(0, 0, X(x=1.62, y=-.72, yaw=-.5, lh=V((.80, -.52, 1.0)), rh=V((1.0, -.72, 1.0)), look=-.2, gaze=(-.4, -.6), nod=.10, brow=.3)), (m, .4, X(yaw=0, look=-.1, nod=0, gaze=(0, 0), lh='open', rh='hip', mouth='grin')), (sv, .4, X(lh='up', brow=.8)), (bt, .4, X(lh='cheek', rh='open', worry=.7, mouth='wavy', brow=.5)), (ch, .4, X(lh='open', rh='open', worry=.2, mouth='flat', shrug=.5)), (ct, .4, X(look=-.5, gaze=(-.8, .4), lh='rest', rh='hip', shrug=0, worry=0, mouth='smile', brow=.6)), (ct + .9, .5, X(lh=V((.62, -.55, 1.55)), lean=.05))])
    def f(t):
        i = shots(t, D, (-1, (.2, -5.8, 1.9), (.15, 0, 1.12), (.2, -5.4, 1.85), (.15, 0, 1.14)), (m, (1.7, -7.0, 2.0), (1.7, 0, 1.40), (1.85, -6.6, 2.0), (1.85, 0, 1.40)), (ct, (-.15, -4.6, 1.95), (.1, 0, 1.38), (-.15, -4.1, 1.9), (.05, 0, 1.42)))
        d = .0; car('cp', (-.55, .35, 0), PET, 1.0, 0, 'पेट्रोल'); w = ss(t, c('उसकी पार्किंग') - .1, c('उसकी पार्किंग') + .3); cat('ct', (-.72, .15, 1.40), t, 1.15, awake=w); laptop('lp', (.92, -.25, .90)) ; raju.pose(t); zz('zz', (-1.0, 0, 1.75), t, 1 - w)
        if i == 0: tag('दफ़्तर: लैपटॉप में', .82, .80, .11, INK, YEL, pop(t, .5)); tag('800 किमी/महीना', -.80, .80, .11, WHT, BLU, pop(t, c('लैपटॉप') + .3))
        elif i == 1:
            u = ss(t, m + .3, c('अड़तालीस')); tag(f'{int(round(60 * u))} महीने × 800 = {inr(48000 * round(60 * u) / 60)[1:]} किमी', .05, .84, .125, WHT, BLU, pop(t, m + .1)); plate_('a', 1.0, .24, 1.36, .96, pop(t, c('एक लाख बयासी') - .45)) if t > c('एक लाख बयासी') - .45 else None
            bars('b', t, .40, .36, 1.2, [('5 साल की बचत', .608, '₹1,82,400', GRN, c('एक लाख बयासी') - .3), ('खरीद में ज़्यादा', 1, '₹3,00,000', RED, c('तीन लाख') - .2)], gap=.42, size=.086)
            tag('पेट्रोल ₹1,17,600 आगे', .30, -.80, .15, WHT, PET, pop(t, c('एक लाख सत्रह') - .15)); 
        else: tag('म्याऊँ!', -.55, .72, .13, INK, YEL, pop(t, c('उसकी पार्किंग')))
        if i < 2: note('सिर्फ़ खरीद + ऊर्जा का हिसाब, उदाहरण', t, .2, y=-.94)
    return f, [(.5, 'pop'), (m + .3, 'ticks'), (c('एक लाख बयासी'), 'rise'), (c('तीन लाख'), 'error'), (c('एक लाख सत्रह'), 'cash'), (ct, 'whoosh'), (c('उसकी पार्किंग'), 'sparkle')]

def s5(c, D):
    road(0); plaza(200); n96, sv, gr, dv, a79, pm = c('पाँच साल में छियानवे') - .1, c('अब बचत') - .1, c('बराबरी') - .1, c('तीन लाख को') - .1, c('लगभग') - .1, c('पाँच साल में हर') - .1; ln = c('तीन लाख निकालने') - .1
    raju.play([(0, 0, X(x=203.05, y=-.75, lh='present', rh='hip', look=-.5, gaze=(-.8, .2), brow=.5)), (dv, .4, X(lh='point')), (a79, .4, X(lh='up', brow=1, mouth='grin')), (pm, .4, X(lh='present', rh='open', brow=.5))]); sis.play([(0, 0, X(x=196.95, y=-.75, rh='present', lh='hip', look=.5, gaze=(.8, .2), mouth='grin')), (a79, .4, X(rh='up'))])
    def f(t):
        i = shots(t, D, (-1, (-.4, -7.2, 2.0), (.2, 0, 1.18), (.4, -6.8, 1.9), (.2, 0, 1.18)), (gr, (200, -7.6, 1.75), (200, 0, 1.44), (200, -7.2, 1.75), (200, 0, 1.44)))
        if i == 0:
            d = 7.0 * t; moving(0, d); car('ce', (-.2 + .25 * math.sin(t * .7), -.9, .03), EVC, 1.05, d, 'EV', driver='bun', shake=.008 * math.sin(t * 30)); tag('1,600 किमी/महीना', -.85, .82, .12, WHT, PINK, pop(t, c('सोलह सौ') - .1)); tag(f'{inr(round(96000 * ss(t, n96 - .2, c("छियानवे") + .5) / 100) * 100)[1:]} किमी', .85, .82, .13, INK, YEL, pop(t, n96)); 
            if t > sv: plate_('a', 0, .40, 2.4, .50, pop(t, sv)); bars('b', t, -1.10, .36, 2.2, [('96,000 किमी × ₹3.80', 1, '₹3,64,800', GRN, sv + .1)], size=.10); (bar('mk', -1.10 + 2.2 * 300 / 364.8 - .008, .27, -1.10 + 2.2 * 300 / 364.8 + .008, .45, RED, 12), tag('₹3 लाख', -1.10 + 2.2 * 300 / 364.8, .19, .075, WHT, RED, pop(t, ln + .1), 14)) if t > ln else None
            tag('EV ₹64,800 आगे', 0, -.80, .15, WHT, EVC, pop(t, c('चौंसठ हज़ार') - .1)); note('उदाहरण: खरीद + ऊर्जा', t, .3, y=-.95)
        else:
            raju.pose(t); sis.pose(t); xe = 96000 * ss(t, gr + .3, a79 + .1) * .8224 + (96000 - 78947) * ss(t, pm, pm + 1.5); P = graph('gr', (200, .35, 1.50), 3.4, 1.65, 100000, 400000, t, [(lambda x: 300000, 100000, RED), (lambda x: 3.8 * x, xe, GRN)], [(78947, 300000, 'करीब 79,000 किमी', BLU, pop(t, a79 + .1))], xlab='चली हुई दूरी (किमी)', ylab='बचत (₹)', s=1.22, ticks=((50000, '50,000'), (100000, '1 लाख')))
            text3('g3', '₹3 लाख', RED, P(14000, 335000), size=.19); tag('₹3,00,000 ÷ ₹3.80', 0, .84, .14, INK, YEL, pop(t, dv + .2, pm)); tag('5 साल तक करीब 1,316 किमी/महीना', 0, .84, .135, WHT, BLU, pop(t, pm + .2)); note('उदाहरण: बाकी खर्च शामिल नहीं', t, gr)
    return f, [(.1, 'motor'), (n96, 'meterrun'), (sv + .2, 'rise'), (c('चौंसठ हज़ार'), 'cash'), (gr, 'card'), (gr + .4, 'rise'), (a79 + .1, 'ding'), (pm + .2, 'pop')]

EX = ('लोन का ब्याज', 'घर का चार्जर', 'बीमा', 'सर्विस', 'बेचने की कीमत')
def s6(c, D):
    plaza(0); studio(200, '#ffe9c9', '#e6c79c'); out, r3, two, y96, fl, sl, tot, ps, qs, nt = c('मान लीजिए') - .1, c('सौ किलोमीटर') - .1, c('बचत घटकर') - .1, c('छियानवे') - .1, c('लो, जवाब') - .1, c('और ये रही') - .1, c('तभी पूरे') - .1, c('तो गणित') - .1, c('असली सवाल') - .1, c('और रात को') - .1; W5 = ['लोन का', 'घर का चार्जर', 'बाद के सालों', 'सर्विस और', 'बेचते समय']
    raju.play([(0, 0, X(x=-.4, y=-.9, look=.5, gaze=(.8, 0), rh='open', lh='hip', brow=.6, mouth='flat')), (out, .4, X(rh='rest', lh='present', look=-.3, gaze=(-.6, .2))), (fl, .3, X(lh='cheek', rh='cheek', look=0, gaze=(0, 0), eye=1.4, brow=1.3, mouth='o')), (sl, .02, X(x=201.7, y=-.6, keep=True, eye=1, lh='present', rh='hip', look=-.5, gaze=(-.8, .3), brow=.5, mouth='smile')), (tot, .4, X(lh='open', rh='open', look=0, gaze=(0, 0))),
               (ps, .02, X(x=-.55, y=-.8, keep=True, lh='hip', rh='up', look=.5, gaze=(.8, .1), mouth='grin', brow=.9)), (qs, .4, X(rh='open', lh='open', look=0, gaze=(0, 0), lean=.08))])
    sis.play([(0, 0, X(x=.75, y=-.9, look=-.5, gaze=(-.8, 0), lh='open', rh='open', shrug=.6, worry=.6, brow=.5)), (out, .4, X(shrug=0, rh='present', lh='rest', look=.5, gaze=(.8, 0), worry=.2)), (fl, .3, X(lh='up', rh='up', look=0, gaze=(0, 0), mouth='grin', worry=0, brow=1)), (ps, .02, X(x=.55, y=-.8, keep=True, lh='up', rh='hip', look=-.5, gaze=(-.8, .1), mouth='grin')), (qs, .4, X(lh='hip', look=0, gaze=(0, 0)))])
    def f(t):
        i = shots(t, D, (-1, (.4, -7.0, 2.0), (.35, 0, 1.30), (.4, -6.6, 1.95), (.4, 0, 1.30)), (r3, (.2, -7.4, 2.0), (.15, 0, 1.36), (.2, -6.8, 1.95), (.15, 0, 1.38)), (sl, (200, -6.4, 1.8), (200.2, 0, 1.40), (200, -5.9, 1.75), (200.2, 0, 1.42)), (ps, (0, -6.0, 1.8), (0, 0, 1.42), (0, -4.7, 1.75), (0, 0, 1.44)))
        if i in (0, 1):
            car('ce', (-2.0, .9, 0), EVC, .9, 0, 'EV'); charger('ch', (2.6, .6, 0), 1.15, '₹20/यूनिट' if t > out else '', col=ORG); raju.pose(t); sis.pose(t)
            if i == 0: tag('सोसाइटी में चार्जर नहीं?', -.1, .82, .13, WHT, RED, pop(t, c('सोसाइटी') - .1, out)); tag('सारी चार्जिंग बाहर: ₹20/यूनिट', -.1, .82, .13, INK, YEL, pop(t, out + .1)); cable('cb', (2.83, .33, 1.18), (2.2, .1, .1), sag=.1, k=5)
            else:
                g = ss(t, r3, r3 + .5); tag('100 किमी: ₹120 नहीं, ₹300', 0, .84, .13, WHT, ORG, pop(t, r3 + .1, two)); tag('बचत: ₹3.80 से घटकर ₹2 हर किमी', 0, .84, .13, INK, YEL, pop(t, two + .1, y96)); 
                if t > c('एक लाख बानवे') - .45: plate_('a', 0, .66, 2.5, .64, pop(t, c('एक लाख बानवे') - .45)); bars('b', t, -1.18, .73, 2.36, [('96,000 किमी × ₹2', .64, '₹1,92,000', GRN, c('एक लाख बानवे') - .3), ('खरीद में ज़्यादा', 1, '₹3,00,000', RED, c('एक लाख बानवे') + .5)], gap=.27, h=.08, size=.082)
                tag('अब पेट्रोल सस्ता!', 0, -.80, .16, WHT, PET, pop(t, fl + .2))
            note('उदाहरण: बाहर की दर हर जगह अलग', t, out, y=-.95)
        elif i == 2:
            raju.pose(t); h = .55 + .30 * sum(ss(t, c(w) - .25, c(w)) for w in W5); top = 2.55; receipt('ex', (199.2, .1, top - h / 2), 2.4, h, [(a, -1.05, h / 2 - .50 - .30 * j, .19 * pop(t, c(w) - .1), INK, 'l') for j, (a, w) in enumerate(zip(EX, W5))] + [('±', 1.0, h / 2 - .50 - .30 * j, .20 * pop(t, c(w)), ORG, 'r') for j, w in enumerate(W5)], top=('बाकी खर्च की पर्ची', ORG), col='#fffaf0'); tag('तभी पूरे खर्च की तुलना', -.35, -.84, .12, WHT, BLU, pop(t, tot))
        else:
            car('cp', (-2.5, 1.2, 0), PET, .95, 0, 'पेट्रोल'); car('ce', (2.5, 1.2, 0), EVC, .95, 0, 'EV'); raju.pose(t); sis.pose(t); confetti('cf', (0, .2, 1.0), t, ps + .1, 40, 3); tag('दोनों पास!', 0, .80, .17, WHT, GRN, pop(t, ps + .2, qs)); tag('महीने में कितने किमी?', 0, .84, .14, INK, YEL, pop(t, c('आपकी कार') - .1)); tag('रात को चार्ज कहाँ?', 0, .58, .13, WHT, BLU, pop(t, nt)); tag('कमेंट में लिखिए', 1.25, -.88, .075, WHT, RED, pop(t, nt + .5), 9)
    return f, [(c('सोसाइटी'), 'error'), (out, 'pop'), (r3 + .1, 'paper'), (two, 'slip'), (c('एक लाख बानवे'), 'rise'), (fl + .1, 'boing'), (sl, 'paper')] + [(c(w), 'pop') for w in W5] + [(tot, 'ding'), (ps + .2, 'tada'), (c('आपकी कार'), 'pop'), (nt, 'pop')]

def thumb(c, D):
    road(0); raju.play([(0, 0, X(x=1.75, y=-2.0, lh='cheek', rh='cheek', look=-.35, gaze=(-.8, 0), eye=1.45, brow=1.4, mouth='o'))])
    def f(t):
        CUTS[:] = [-1]; camera((.0, -6.6, 3.3), (.0, 0, 1.02)); moving(0, 2.2); car('cp', (.05, 1.15, .03), PET, .95, 1, 'पेट्रोल'); car('ce', (-1.15, -1.6, .03), EVC, .95, 1, 'EV'); raju.pose(0); tag('कितने km पर बराबर?', 0, .76, .27, WHT, RED); tag('₹3 लाख का फ़र्क', 1.05, -.80, .14, INK, YEL)
    return f, []
SCENES = [s1, s2, s3, s4, s5, s6]
