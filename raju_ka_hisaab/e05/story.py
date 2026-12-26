# SPDX-License-Identifier: GPL-3.0-or-later
"""E05: is the five-star fridge worth ₹5,000 more? The steel idli pot decides first, then the yearly units."""
import facts
from props2 import *
F = facts.e05(); LEADS = {1: .3}; TAILS = {1: .5, 4: .6, 6: 1.0}; MOOD = {1: (.8, .9, .6, .5), 2: (.9, .6, .5, .3), 3: (.9, .5, .5, .3), 4: (.9, .5, .6, .4), 5: (.9, .8, .6, .4)}
CA, CB = '#8fc3de', '#9fd3b4'; ma = Friend('ma', PURP, ('long', 'bun', 'glasses')); sales = Friend('sale', '#e23d3d', ('moustache',))
def shop(ox): studio(ox, '#fff0d6', '#e3d3b8'); static(f'sp{ox}.a', 'cube', '#f6d9a6', (ox, 6.85, .9), sc=(60, .1, 1.8), shadow=False); static(f'sp{ox}.b', 'cube', '#e8a04a', (ox, 6.82, 1.85), sc=(60, .1, .10), shadow=False)
def two(t, xa=-1.75, xb=1.75, oa=0, ob=0, y=.7, ox=0): icebox('fa', (ox + xa, y, 0), oa, CA, 1.12); icebox('fb', (ox + xb, y, 0), ob, CB, 1.12)

def s1(c, D):
    room(0); shop(200); m, fit, mine, back = c('मम्मी ने') - .1, c('डिब्बा दोनों') - .1, c('अब मेरी') - .1, c('तो वो पैसे') - .1
    raju.play([(0, 0, X(x=-1.0, y=-.9, rh='hip', lh='up', mouth='grin', brow=.7)), (m, .4, X(look=.6, gaze=(1, 0), lh='rest', rh='rest', brow=1, mouth='o')), (c('अंदर आना') - .1, .5, X(lh=(.10, .42, -.16), rh=(-.02, .42, -.16), eye=1.3, crouch=.2, worry=.5, mouth='wavy')), (fit, .02, X(x=200, y=-.6, keep=True, crouch=0, worry=0, eye=1, lh='present', rh='present', look=0, gaze=(0, 0), mouth='grin', brow=.8)), (mine, .4, X(lh='hip', rh='up', brow=.6)), (c('पाँच हज़ार') - .1, .4, X(rh='present', look=.5, gaze=(.9, .2), brow=1)), (back, .4, X(rh='chin', lh='hip', look=0, gaze=(0, .6), brow=.4, mouth='flat'))])
    ma.play([(0, 0, X(x=1.1, y=-.9, lh='hip', rh='hip')), (m, .4, X(lh='point', look=-.6, gaze=(-1, 0), worry=-.4)), (c('अंदर आना') - .1, .4, X(lh='present', worry=0))])
    def f(t):
        i = shots(t, D, (-1, (0, -6.6, 1.9), (.05, 0, 1.30), (0, -6.0, 1.85), (.05, 0, 1.32)), (fit, (200, -7.4, 2.0), (200, 0, 1.24), (200, -6.8, 1.95), (200, 0, 1.26)), (back, (200, -5.6, 1.8), (200, 0, 1.38), (200, -5.0, 1.75), (200, 0, 1.42)))
        raju.pose(t)
        if i == 0:
            ma.pose(t); u = ss(t, m + .5, c('अंदर आना') + .3); a = V((.55, -1.25, .92)); b = (raju.L + raju.R) / 2 + V((0, -.02, -.16)); p = a.lerp(b, u) + V((0, 0, .5 * math.sin(PI * u))); s = pop(t, m + .2); pot('pt', p, 1.15 * s, .05 * abs(math.sin(t * 14)) * (0 < u < 1)) if s else None
            tag('फ्रिज लेने चला!', -.85, .80, .13, INK, YEL, pop(t, .3, m)); tag('शर्त: ये डिब्बा अंदर आए!', 0, .82, .14, WHT, PURP, pop(t, c('इडली का') - .1))
        else:
            o = ss(t, fit + .1, fit + .5) * (1 - ss(t, mine - .1, mine + .3)); two(t, oa=o, ob=o, ox=200)
            for n, x, t0 in (('pa', 198.25, fit + .3), ('pb', 201.75, fit + .65)): u = ss(t, t0, t0 + .5); pot(n, (x, mix(-.6, .72, u), .63 + .35 * math.sin(PI * u)), 1.0) if t > t0 and t < mine + .35 else None
            tag('आ गया!', -1.15, .55, .13, WHT, GRN, pop(t, fit + .8, mine)); tag('आ गया!', 1.15, .55, .13, WHT, GRN, pop(t, fit + 1.15, mine), k='k2'); s = pop(t, c('पाँच स्टार') - .1)
            if s and i == 1: [star(f'st{k}', (201.75 - .42 + .21 * k, .20, 2.22), .105 * s) for k in range(5)]
            tag('₹5,000 ज़्यादा', 1.05, .82, .15, WHT, RED, pop(t, c('पाँच हज़ार') - .1, back)); tag('₹5,000 वापस कब?', 0, .82, .17, INK, YEL, pop(t, back + .1))
    return f, [(.3, 'pop'), (m + .2, 'pop'), (c('अंदर आना'), 'boing'), (fit + .3, 'slip'), (fit + .8, 'ding'), (fit + 1.15, 'ding'), (c('पाँच हज़ार'), 'cash'), (back + .1, 'pop')]

def s2(c, D):
    shop(0); studio(200, '#e3f3ea', '#c8dccf'); shop(400); see_, lid, same, typ, per, lab, yr, unit = c('फिर देखा') - .1, c('उसमें तो') - .1, c('इसलिए पहले') - .1, c('दोनों एक') - .1, c('और स्टार') - .1, c('अब सितारों') - .1, c('साल में कितनी') - .1, c('बिजली वाले') - .1
    raju.play([(0, 0, X(x=-1.0, y=-.8, rh='present', lh='hip', look=.4, gaze=(.8, -.2), mouth='grin', brow=.7)), (see_, .5, X(lh=(.14, .42, -.10), rh=(-.06, .42, -.10), look=.5, gaze=(.9, -.4), brow=.4, mouth='flat')), (lid, .4, X(lh='cheek', rh='open', eye=1.35, brow=1.2, mouth='o')), (same, .02, X(x=400, y=-.7, keep=True, eye=1, lh='present', rh='present', look=0, gaze=(0, 0), brow=.5, mouth='smile')), (lab, .02, X(x=198.95, y=-.9, keep=True, rh=V((199.60, -1.0, 1.95)), lh='hip', look=.4, gaze=(.8, .3))), (yr, .4, X(rh='point', gaze=(.8, 0))), (unit, .4, X(rh='up', look=0, gaze=(0, 0), mouth='grin'))])
    def f(t):
        i = shots(t, D, (-1, (0, -6.2, 1.8), (.05, 0, 1.15), (0, -5.6, 1.75), (.05, 0, 1.15)), (same, (400, -7.6, 2.0), (400, 0, 1.36), (400, -7.1, 1.95), (400, 0, 1.36)), (lab, (200, -6.4, 1.9), (200, 0, 1.46), (200, -5.7, 1.85), (200.05, 0, 1.48)), (yr, (200.2, -5.4, 1.8), (200.1, 0, 1.46), (200.2, -5.0, 1.75), (200.12, 0, 1.44)))
        raju.pose(t)
        if i == 0:
            o = ss(t, see_, see_ + .4); icebox('fs', (.75, .5, 0), o, '#e8b4c8', 1.0, .62, .84, .60); u = ss(t, see_ + .3, see_ + .8); L = (raju.L + raju.R) / 2; bump = .06 * abs(math.sin(t * 9)) * (see_ + .8 < t < lid)
            if t > see_: p = V((L.x + .25, -1.05, .78)).lerp(V((.62, -.55 - bump, .30)), u); pot('pt', p, 1.0, lid=.0); 
            tag('सबसे कम बिजली!', .95, .82, .13, WHT, GRN, pop(t, .4, see_)); tag('सिर्फ़ ढक्कन आएगा!', 0, .82, .16, WHT, RED, pop(t, lid + .1))
        elif i == 1:
            two(t, -2.0, 2.0, ox=400)
            for j, (tx, t0, col) in enumerate((('क्षमता: एक जैसी', same + .3, GRN), ('प्रकार: एक ही', typ, BLU), ('लेबल की अवधि: एक ही', per, PURP))): tag(tx, (-1.22, -.28, .95)[j], .84, .105, WHT, col, pop(t, t0))
        else:
            elabel('el', (200.95, .1, 1.40), 1.12, '?', ss(t, yr, yr + .4)); 
            if i == 2: tag('सितारों के नीचे देखिए', -.75, .82, .12, INK, YEL, pop(t, lab + .2))
            else: tag('1 यूनिट = 1 किलोवॉट घंटा (kWh)', 0, .84, .13, WHT, BLU, pop(t, unit))
    return f, [(.4, 'ding'), (see_ + .3, 'slip'), (lid + .1, 'boing'), (same + .3, 'pop'), (typ, 'pop'), (per, 'pop'), (lab, 'whoosh'), (yr, 'ding'), (unit, 'pop')]

def s3(c, D):
    shop(0); studio(200, '#e8ecfb', '#cdd5ea'); a2, b1, b2, gap, yr, mon, r8, rb, sv, m53, hid = c('सालाना खपत ढाई') - .1, c('दूसरा तीस') - .1, c('सालाना खपत एक') - .1, c('दोनों के बीच') - .1, c('ध्यान दीजिए') - .1, c('हर महीने') - .1, c('आठ रुपये') - .1, c('दूसरे की') - .1, c('बचत छह') - .1, c('यानी महीने') - .1, c('ये हुई') - .1
    raju.play([(0, 0, X(x=0, y=-.8, lh='present', rh='hip', look=-.5, gaze=(-.8, .1), brow=.5)), (b1, .4, X(rh='present', lh='hip', look=.5, gaze=(.8, .1))), (gap, .4, X(lh='present', rh='present', look=0, gaze=(0, 0), brow=.8)), (yr, .4, X(lh='hip', rh='up')), (mon, .4, X(lh='palm', rh='palm', worry=-.2)), (r8, .02, X(x=200, y=-.9, keep=True, worry=0, lh='present', rh='hip', look=-.5, gaze=(-.8, .1), brow=.5)), (rb, .4, X(rh='present', lh='hip', look=.5, gaze=(.8, .1))), (sv, .4, X(rh='up', lh='up', look=0, gaze=(0, 0), brow=1, mouth='grin')), (m53, .4, X(rh='chin', lh='hip', mouth='flat', gaze=(0, .6), brow=.3)), (hid, .4, X(rh='open', lh='open', gaze=(0, 0), mouth='smile'))])
    def f(t):
        i = shots(t, D, (-1, (0, -7.2, 2.0), (0, 0, 1.42), (0, -6.8, 1.95), (0, 0, 1.44)), (yr, (0, -5.6, 1.8), (0, 0, 1.46), (0, -5.0, 1.75), (0, 0, 1.50)), (r8, (200, -7.0, 1.95), (200, 0, 1.42), (200, -6.6, 1.9), (200, 0, 1.44)), (m53, (200, -5.4, 1.8), (200, 0, 1.44), (200, -4.9, 1.75), (200, 0, 1.46)))
        if i < 2:
            two(t, -2.05, 2.05); s1_, s2_, s3_, s4_ = pop(t, .2), pop(t, a2), pop(t, b1), pop(t, b2)
            if i == 0:
                if s1_: price('p1', (-2.05, .15, 2.45), '₹25,000', INK, 1.25 * s1_)
                if s3_: price('p3', (2.05, .15, 2.45), '₹30,000', INK, 1.25 * s3_)
                if s2_: price('p2', (-2.05, -.12, 1.62), '250 यूनिट/साल', WHT, 1.05 * s2_, BLU)
                if s4_: price('p4', (2.05, -.12, 1.62), '170 यूनिट/साल', WHT, 1.05 * s4_, BLU)
                tag('250 − 170 = 80 यूनिट', 0, .84, .14, INK, YEL, pop(t, c('अस्सी यूनिट') - .1))
            raju.pose(t)
            if i == 1:
                tag('80 यूनिट = पूरे साल का अंतर', 0, .84, .145, INK, YEL, pop(t, yr + .1)); s = bounce_up(t, yr + .2); leaf('lf', (1.55, -.7, 1.5), (PI / 2, 0, .08 * math.sin(t * 2)), 1.1 * max(.01, s), '1 साल', '80', BLU); u = pop(t, mon)
                if u: leaf('lm', (-1.55, -.7, 1.5), (PI / 2, 0, 0), 1.1 * u, '1 महीना', '80', GREY, big_col=GREY); strike('sa', (-1.95, -.85, 1.05), (-1.15, -.85, 1.95), t, mon + .3, RED, .035); strike('sb', (-1.95, -.85, 1.95), (-1.15, -.85, 1.05), t, mon + .45, RED, .035)
            note('उदाहरण के फ्रिज और कीमतें', t, .3, gap)
        else:
            raju.pose(t); sA, sB = pop(t, r8), pop(t, rb)
            if i == 2:
                if sA: board('ba', (198.1, .2, 1.75), 1.75, 1.35, [('250 × ₹8', 0, .12, .22, INK, 'c'), ('₹2,000', 0, -.30, .33 * pop(t, c('दो हज़ार') - .1), RED, 'c')], sA, top=('पहला फ्रिज / साल', CA_ := '#3f86ab'))
                if sB: board('bb', (201.9, .2, 1.75), 1.75, 1.35, [('170 × ₹8', 0, .12, .22, INK, 'c'), ('₹1,360', 0, -.30, .33 * pop(t, c('एक हज़ार') - .1), GRN, 'c')], sB, top=('दूसरा फ्रिज / साल', '#3a9a68'))
                tag('बचत ₹640 हर साल', 0, .84, .16, WHT, GRN, pop(t, sv + .1)); note('मान लिया: ₹8/यूनिट', t, r8)
            else:
                tag('₹640 ÷ 12 = करीब ₹53/महीना', 0, .84, .145, INK, YEL, pop(t, m53 + .1)); s = pop(t, hid)
                if s: q = Quaternion((0, 1, 0), .10 * math.sin(t * 3)); p = V((201.35, -.5, 1.62)); put('tg', ('card', 1.35, .80, .10), YEL, p, q @ SOUTH, s); put('tgh', 'rod', WHT, p + q @ V((-.56, -.03, .27)) * s, q @ SOUTH, .05 * s); text3('tg1', 'छुपी हुई कीमत', INK, p + q @ V((.04, -.03, .20)) * s, q @ SOUTH, .16 * s); text3('tg2', '₹640/साल', RED, p + q @ V((0, -.03, -.13)) * s, q @ SOUTH, .215 * s)
                [coin(f'cn{k}', (198.35 + .42 * k, -.6, 1.15 + .12 * abs(math.sin(t * 3 + k))), s=.17) for k in range(3)] if t > m53 + .3 else None
    return f, [(.2, 'pop'), (a2, 'pop'), (b1, 'pop'), (b2, 'pop'), (c('अस्सी यूनिट'), 'ding'), (yr + .2, 'paper'), (mon + .3, 'error'), (r8, 'card'), (c('दो हज़ार'), 'cash'), (rb, 'card'), (c('एक हज़ार'), 'cash'), (sv + .1, 'ding'), (m53 + .1, 'pop'), (hid, 'boing')]

def s4(c, D):
    studio(0, '#fde8d8', '#e8c9b0'); room(200); y7, mv, s32, rem, e8, adv, just, fam = c('तो करीब') - .1, c('अब मान लो') - .1, c('तब तक') - .1, c('खरीद में') - .1, c('आठ साल तक') - .1, c('यानी आठ') - .1, c('सिर्फ़ एक सौ') - .1, c('इडली तो') - .1
    raju.play([(0, 0, X(x=-1.75, y=-.8, rh='present', lh='hip', look=.5, gaze=(.8, .2), brow=.5)), (y7, .4, X(rh='up', brow=1, mouth='o')), (mv, .4, X(rh='open', lh='open', look=0, gaze=(0, 0), shrug=.5, mouth='smile')), (s32, .4, X(rh='present', lh='hip', shrug=0, look=.5, gaze=(.8, .2))), (rem, .4, X(rh='open', worry=.6, mouth='sad')), (e8, .4, X(rh='present', worry=0, mouth='smile')), (adv, .4, X(rh='chin', look=.3, gaze=(.6, .6), brow=.7)), (just, .4, X(rh='up', lh='up', look=0, gaze=(0, 0), brow=1.2, mouth='grin')), (fam, .02, X(x=199.1, y=-.95, keep=True, lh='hip', rh=(.36, .36, -.14), look=.3, gaze=(.6, -.5), brow=.6, mouth='flat')), (c('पूरे परिवार'), .4, X(lh='open', look=0, gaze=(0, 0), shrug=.6, mouth='sad'))])
    ma.play([(0, 0, X(x=201.0, y=-.7, lh='hip', rh='hip', look=-.4, gaze=(-.8, 0), worry=-.3))])
    def f(t):
        i = shots(t, D, (-1, (0, -6.8, 1.9), (0, 0, 1.42), (0, -6.2, 1.85), (0, 0, 1.44)), (fam, (200, -5.6, 1.8), (200, 0, 1.36), (200, -5.0, 1.75), (200, 0, 1.38)))
        raju.pose(t)
        if i == 0:
            tag('₹5,000 ÷ ₹640 = 7.8 साल', .25, .84, .145, INK, YEL, pop(t, c('छह सौ') - .1, mv)); y = 7.8125 * ss(t, .9, y7 + 1.3) if t < mv else mix(7.8125, 5, ss(t, mv + .1, mv + .6)) if t < e8 else mix(5, 8, ss(t, e8 + .1, c('पाँच हज़ार एक'))); s = pop(t, .15); fl = y % 1 if t < y7 + 1.3 else 0
            leaf('l0', (.05, .1, 1.62), (PI / 2, 0, 0), 1.55 * s, 'साल', f'{y:.1f}' if abs(y - round(y)) > .02 else str(round(y)), ORG, size=.42)
            if fl > .02 and t > .9: leaf('l1', V((.05 + .5 * fl, -.10 - .3 * fl, 1.62 - 2.6 * fl * fl)), (PI / 2, .7 * fl, 0), 1.55, 'साल', str(int(y)), ORG, size=.42)
            card('pn', 1.20, -.12, 1.05, 1.25, PAPER, s, 5, .06); T('बचत जमा', 1.20, .40, .11, INK, s, layer=9); v = 640 * y; bar('bb', .80, -.60, 1.02, .20, '#d5dde6', 7); bar('ba', .80, -.60, 1.02, -.60 + .80 * min(1, v / 5000), GRN, 9); bar('bl', .74, .195, 1.08, .205, RED, 11); T('₹5,000', 1.36, .20, .095, RED, s, layer=9); T(inr(v if t > mv else 640 * y), 1.36, -.25, .115, GRN, s, layer=9, k='sv')
            z = cl((t - mv - .5) / 3.4)
            if 0 < z < 1: x = mix(.05, -4.2, z); icebox('fz', (x, .5, .10), 0, CB, .62); [put(f'wh{k}', 'rod', INK, (x + g, .28, .07), SOUTH, (.07, .07, .05)) for k, g in enumerate((-.2, .2))]; tag('बिक गया!', *at((x, .3, 1.42)), .085, WHT, RED, min(1, 4 * z))
            tag('5 साल: अभी ₹1,800 बाकी', .15, -.84, .14, WHT, RED, pop(t, c('अठारह') - .2, e8)); tag('8 साल: ₹120 आगे', .15, -.84, .15, WHT, GRN, pop(t, just)); note('दर और खपत स्थिर मानकर', t, .3, rem - .2, y=-.93); tag('घर बदला, फ्रिज बेचा', 0, .84, .135, WHT, BLU, pop(t, mv + .3, e8)); tag('8 साल चलाया', 0, .84, .135, WHT, BLU, pop(t, e8 + .1))
        else: ma.pose(t); idli('id', raju.R + V((.10, -.05, .04)), 2, 1.0); tag('₹120 का नाश्ता', 0, .82, .15, INK, YEL, pop(t, fam + .2)); tag('पूरे परिवार का? मुश्किल!', 0, -.82, .13, WHT, RED, pop(t, c('पूरे परिवार')))
    return f, [(.9, 'ticks'), (y7 + 1.3, 'ding'), (mv + .1, 'whoosh'), (c('अठारह'), 'error'), (e8 + .1, 'rise'), (just, 'boing'), (fam, 'whoosh'), (c('पूरे परिवार'), 'slip')]

def s5(c, D):
    shop(0); sir, gap, same, yrs, mach, my = c('सर, पाँच') - .1, c('अब कीमत') - .1, c('बिजली की बचत') - .1, c('पैसा वसूल') - .1, c('मशीन वही') - .1, c('लेकिन मेरा') - .1
    raju.play([(0, 0, X(x=-.2, y=-.9, lh='rest', rh='rest', mouth='flat')), (.1, 1.3, X(x=-1.9, yaw=-.9)), (sir, .5, X(yaw=0, look=.6, gaze=(1, 0), eye=1.4, brow=1.2, mouth='o', rh='open')), (gap, .4, X(eye=1, rh='present', lh='hip', brow=.6, mouth='smile')), (yrs, .4, X(rh='chin', look=.4, gaze=(.7, .2))), (mach, .4, X(rh='open', lh='open', look=0, gaze=(0, 0))), (my, .4, X(rh='up', lh='hip', mouth='grin', brow=1))])
    sales.play([(0, 0, X(x=3.9, y=-.5, lh='rest', rh='rest')), (c('और तभी'), .9, X(x=2.75, lh='up', mouth='o')), (sir, .4, X(lh='present', look=-.3, gaze=(-.6, 0), mouth='grin'))])
    def f(t):
        i = shots(t, D, (-1, (.2, -6.8, 1.9), (.2, 0, 1.36), (.2, -6.2, 1.85), (.25, 0, 1.38)), (yrs, (-.6, -5.4, 1.8), (-.5, 0, 1.42), (-.6, -4.9, 1.75), (-.5, 0, 1.44)))
        icebox('fb', (1.45, .8, 0), 0, CB, 1.12); raju.pose(t); sales.pose(t); s = pop(t, sir + .3)
        if s and i == 0: price('of', (1.45, .10, 2.18), '₹2,000 छूट!', WHT, 1.3 * s, RED)
        if i == 0:
            tag('₹5,000 − ₹2,000 = ₹3,000', 0, .84, .14, INK, YEL, pop(t, gap + .2)); tag('बचत वही ₹640/साल', 0, -.84, .125, WHT, GRN, pop(t, same)); note('उदाहरण की छूट', t, sir, gap)
        else:
            y = mix(7.81, 4.69, ss(t, yrs + .2, c('चार साल') + .1)); calc('ca', (.35, -1.0, 1.35), (PI / 2, 0, -.10), 1.75, f'{y:.2f}', press=int(t * 9) % 16 if t < c('चार साल') else -1); tag('₹3,000 ÷ ₹640', -.95, .82, .13, INK, YEL, pop(t, yrs + .2, mach)); tag('करीब 4 साल 8 महीने', 0, -.84, .15, WHT, GRN, pop(t, c('चार साल') + .1, mach)); tag('मशीन वही, फ़ैसला नया', 0, .84, .15, WHT, BLU, pop(t, mach + .1))
    return f, [(c('और तभी'), 'steps'), (sir + .3, 'cash'), (gap + .2, 'pop'), (same, 'pop'), (yrs + .3, 'ticks'), (c('चार साल'), 'ding'), (my, 'boing')]

def s6(c, D):
    room(0); studio(200, '#e3f3ea', '#c8dccf'); shop(400); real, rate, chk, two_, u1, u2, q1, q2 = c('घर की गर्मी') - .1, c('हमने यहाँ') - .1, c('अपनी तुलना') - .1, c('अगली बार') - .1, c('एक आखिरी') - .1, c('दूसरी सालाना') - .1, c('आपके फ्रिज') - .1, c('और सच') - .1; W3 = (('जगह', 'जगह', BLU), ('सर्विस', 'सर्विस और', ORG), ('वारंटी', 'वारंटी ज़रूर', GRN))
    raju.play([(0, 0, X(x=-.9, y=-.7, lh='hip', rh='present', look=.4, gaze=(.8, 0), mouth='grin', brow=.6)), (real, .4, X(rh='open', lh='open', look=0, gaze=(0, 0))), (rate, .02, X(x=198.4, y=-.8, keep=True, rh='present', lh='hip', look=.4, gaze=(.8, .1))), (chk, .4, X(rh='point', brow=.8)), (two_, .02, X(x=399.35, y=-.9, keep=True, lh=(.20, .42, -.06), rh=(-.02, .42, -.06), look=.3, gaze=(.5, 0))), (q1, .02, X(x=0, y=-.95, keep=True, lh='open', rh='point', look=0, gaze=(0, 0), lean=.06, brow=.7, mouth='smile')), (q2, .4, X(lh='brow', rh='hip', lean=.12, brow=1.1, mouth='grin'))])
    def f(t):
        i = shots(t, D, (-1, (.1, -6.0, 1.8), (.1, 0, 1.24), (.1, -5.4, 1.75), (.1, 0, 1.26)), (rate, (200, -5.8, 1.8), (200, 0, 1.42), (200, -5.3, 1.75), (200, 0, 1.44)), (two_, (399.8, -6.0, 1.8), (399.9, 0, 1.42), (399.8, -5.6, 1.75), (399.9, 0, 1.42)), (q1, (0, -4.4, 1.7), (0, 0, 1.42), (0, -3.4, 1.7), (0, 0, 1.50)))
        raju.pose(t)
        if i == 0:
            o = 1 - ss(t, real - .5, real); icebox('fb', (1.15, .5, 0), o, CB, 1.05); u = ss(t, .3, 1.1)
            if o > .02: pot('pt', (1.15, mix(-1.1, .52, u), .60 + .4 * math.sin(PI * u)), .95)
            tag('डिब्बा अंदर!', 1.15, .80, .12, WHT, GRN, pop(t, 1.1, real)); [tag(a, (-1.2, -.25, .85)[j], .84, .115, WHT, col, pop(t, c(w) - .1)) for j, (a, w, col) in enumerate((('घर की गर्मी', 'घर की गर्मी', ORG), ('सेटिंग', 'सेटिंग', BLU), ('आपका इस्तेमाल', 'आपका इस्तेमाल', PURP)))]
        elif i == 1:
            icebox('fb', (201.15, .6, 0), 0, CB, 1.12); s = pop(t, rate + .2); p = V((201.22, -.04, .98)); s *= 1.12
            if s: put('mg', ('card', 1.0, .52, .06), YEL, p, SOUTH, s); put('mr', 'ball', RED, p + V((0, -.03, .22)) * s, sc=.05 * s); text3('m1', 'अतिरिक्त कीमत', INK, p + V((0, -.03, .10)), size=.135 * s); text3('m2', '÷ सालाना बचत', INK, p + V((0, -.03, -.09)), size=.135 * s)
            tag('दर स्थिर; मरम्मत और बेचने की कीमत अलग', 0, .85, .115, WHT, INK, pop(t, rate + .3, chk)); [tag(a, -.75 + .75 * j, .85, .13, WHT, col, pop(t, c(w) - .1)) for j, (a, w, col) in enumerate(W3)]
        elif i == 2:
            icebox('fb', (401.25, .6, 0), 0, CB, 1.12); price('p1', (401.25, .10, 2.15), '₹30,000', INK, 1.1); price('p2', (401.25, .10, 1.55), '170 यूनिट/साल', WHT, .95, BLU); phone('ph', (raju.L + raju.R) / 2 + V((0, -.08, .05)), (PI / 2, 0, PI + .35), .62, [], '', 0, None)
            for j, (t0, tx, col, bg) in enumerate(((u1, '₹30,000', INK, YEL), (u2, '170 यूनिट', WHT, BLU))):
                s = pop(t, t0 + .2); hudveil('fl', '#ffffff', .85 * (1 - ss(t, t0 + .1, t0 + .35)) if t0 + .05 < t < t0 + .4 else 0) if t0 + .05 < t < t0 + .4 else None
                if s: card(f'ph{j}', -1.28, .50 - .62 * j, .78, .52, '#ffffff', s, 5, .03); card(f'pi{j}', -1.28, .54 - .62 * j, .70, .38, '#cfe6dc', s, 7, .01, None); tag(tx, -1.28, .54 - .62 * j, .10, col, bg, s, 9); T(('आखिरी कीमत', 'सालाना यूनिट')[j], -1.28, .295 - .62 * j, .06, INK, s, layer=12)
            tag('दो फोटो खींचिए', .45, .85, .14, INK, YEL, pop(t, two_ + .2))
        else:
            tag('आपके फ्रिज पर कितनी यूनिट?', 0, .84, .14, WHT, BLU, pop(t, q1 + .1, q2)); tag('सबसे बड़ा डिब्बा किस चीज़ का?', 0, .84, .14, INK, YEL, pop(t, q2 + .1)); tag('कमेंट में लिखिए', 0, -.84, .11, WHT, RED, pop(t, q2 + .6)); u = ss(t, D - .55, D - .08)
            q = R.cam_mat.to_quaternion(); a = 1.75 * (1 - u); k = 1.5 * R.K; e = R.cam_mat @ V((1.9 * k, 0, -1.5)); r_ = q @ Quaternion((0, 1, 0), a); w = 3.9 * k      # the fridge door closes on the camera
            if t > D - .6: put('dor', 'cube', '#ffffff', e + r_ @ V((-w / 2, 0, 0)), r_, (w, 2.3 * k, .05), False); [put(f'dos{j}', 'cube', '#cfe6f2', e + r_ @ V((-w / 2, (-.6 + .75 * j) * k, .05)), r_, (w * .9, .10 * k, .10), False) for j in range(2)]
    return f, [(.3, 'slip'), (1.1, 'ding'), (rate + .2, 'pop')] + [(c(w), 'pop') for _, w, _ in W3] + [(u1 + .1, 'click'), (u2 + .1, 'click'), (q1 + .1, 'pop'), (q2 + .1, 'boing'), (D - .15, 'thud')]

def thumb(c, D):
    studio(0, '#ffd98a', '#e6b45a'); raju.play([(0, 0, X(x=-.95, y=-1.0, rh=V((-.33, -1.30, 1.72)), lh='cheek', look=.3, gaze=(.6, .2), eye=1.35, brow=1.2, mouth='o'))])
    def f(t):
        CUTS[:] = [-1]; camera((0, -4.9, 1.7), (0, 0, 1.52)); raju.pose(0); elabel('el', (.95, -.2, 1.22), 1.02, '170', 1, col=RED); tag('5 स्टार या ₹5,000?', -.05, .82, .25, WHT, RED)
    return f, []
SCENES = [s1, s2, s3, s4, s5, s6]
