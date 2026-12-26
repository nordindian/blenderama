# SPDX-License-Identifier: GPL-3.0-or-later
"""E03 as a Short: petrol or electric, ₹3 lakh more, two people with opposite answers, and both are right."""
import facts
from tall import *
memo.__defaults__ = (-9, 1e9, .672)      # below the large titles
F = facts.e03(); LEADS = {1: .05}; MOOD = {1: (.9, 1, .9, 1), 2: (.9, .6, .6, .7), 3: (.9, .6, .6, .6), 4: (.9, .7, .6, .6), 5: (.9, .7, .6, .7), 6: (.8, .8, .7, .8), 7: (.9, .9, .8, .8)}
PET, EVC = '#e8703a', '#1f9d6b'; sis = Friend('sis', PINK, ('bun',)); SIT = V((.2, 0, 0))
def tape(t, t0):
    """A plaster over Raju's mouth: 'बोलती बंद'."""
    s = bounce_up(t, t0); q = raju.q
    if s > .01: [put(f'tp{g}', ('card', .26, .075, .03), '#ffd9a0' if g > 0 else '#f7c680', raju.head + q @ V((0, -.285, -.085)), q @ SOUTH @ Quaternion((0, 0, 1), g * .5), s, False) for g in (1, -1)]
def ring(ox):
    """A boxing ring behind them."""
    for j in range(3): static(f'rg{ox}{j}', 'cube', (RED, WHT, BLU)[j], (ox, .9, .75 + .36 * j), sc=(5.0, .05, .06))
    for g in (-1, 1): static(f'rp{ox}{g}', 'rod', YEL, (ox + g * 1.75, .9, 0), sc=(.08, .08, 1.75))

def s1(c, D):       # the hook, then the first call to subscribe
    studio(0, '#38b878', '#228a55'); studio(200, '#ff8a4a', '#d9622a'); studio(400, '#e85d9e', '#b83f78'); studio(600, '#7a5cc0', '#54408f'); studio(800, '#2f7de0', '#1f57a8'); three, mad, sist, shut, sunk, sub_, free, fight = c('तीन लाख') - .06, c('पागल') - .06, c('और बहन') - .06, c('बोलती बंद') - .06, c('पैसे किसके') - .06, c('पेट्रोल महँगा') - .06, c('सब्सक्राइब मुफ़्त') - .06, c('फिर दंगल') - .06; tap = c('बटन दबाओ') + .3
    ring(800); raju.play([(0, 0, X(x=0, y=-1.5, lh='present', rh='present', mouth='o', eye=1.3, brow=1.2)), (three, .25, X(lh='cheek', rh='cheek', eye=1.45, worry=.6)), (mad, .02, X(x=200, y=-1.0, keep=True, lh='flail', rh='flail', lean=.10, worry=-.5, eye=1.4, brow=1)), (sist, .02, X(x=399.35, y=-1.0, keep=True, lh='rest', rh='open', lean=0, worry=.2, look=.4, gaze=(.9, 0), eye=1.2)), (shut, .2, X(lh='cheek', rh='rest', eye=1.5, brow=1.4, lean=-.05)), (sunk, .02, X(x=600, y=-1.0, keep=True, lh='open', rh='chin', eye=1.2, brow=1.1, look=0, gaze=(0, .7), mouth='o', lean=0)), (sub_, .02, X(x=799.42, y=-1.0, keep=True, rh='point', lh='hip', gaze=(.2, .8), mouth='grin', eye=1, brow=1)), (fight, .25, X(lh=(-.10, .42, .10), rh=(.16, .46, .22), look=.5, gaze=(.9, 0), worry=-.5, crouch=.10))])
    sis.play([(0, 0, X(x=400.62, y=-1.0, lh='point', rh='hip', look=-.4, gaze=(-.9, 0), worry=-.5, mouth='o', lean=.08)), (shut, .3, X(lh='hip', mouth='grin', worry=0, brow=1)), (sub_, .02, X(x=800.55, y=-1.0, keep=True, lean=0, lh='present', rh='up', look=0, gaze=(-.2, .8), mouth='grin')), (fight, .25, X(rh=(.10, .42, .10), lh=(-.16, .46, .22), look=-.5, gaze=(-.9, 0), worry=-.5, crouch=.10))])
    def f(t):
        i = go(t, D, (-1, 0, 1.70, 6.6, 6.0), (mad, 200, 1.62, 4.4, 3.8), (sist, 400, 1.72, 5.5, 5.0), (sunk, 600, 1.80, 5.7, 5.2), (sub_, 800, 1.75, 6.0, 5.6)); raju.pose(t)
        if i == 0:
            static('sk', 'cube', '#2b9c65', (0, .9, 1.05), sc=(3.3, 1.5, 2.1)); car('ce', (0, .8, 2.1), EVC, .92, 0, 'EV'); title('EV के लिए ₹3 लाख ज़्यादा?', t, -.2, mad, WHT, RED, .092); burst(t, .02, WHT, 0, .3)
            if t > three:
                for k in range(9): a = ((t - three) * 1.1 + k * .37) % 1.3; coin(f'cn{k}', (-1.5 + 3.0 * ((k * 5) % 9) / 8, -.7, 4.4 - 3.6 * a), (PI / 2, t * 6 + k, 0), .14)
        elif i == 1: title('पागल हो क्या?!', t, mad, sist, WHT, RED, .14); burst(t, mad, YEL, 0, .1)
        elif i == 2: sis.pose(t); tape(t, shut); title('फिर बहन बोली...', t, sist, shut, INK, YEL, .125); title('राजू की बोलती बंद!', t, shut, sunk, WHT, RED, .115); burst(t, shut, YEL, -.2, .05)
        elif i == 3:
            put('wt', 'cube', '#2470e0', (600, .3, 2.95), sc=(2.5, .5, .75)); put('wg', 'cube', '#5aa7ff', (600, .3, 3.34), sc=(2.5, .5, .04)); static('wb', 'cube', '#5b45a0', (600, .5, 2.52), sc=(2.7, .7, .12))
            for k in range(5): a = cl((t - sunk - .1 - .22 * k) / .9); coin(f'cs{k}', (599.0 + .5 * k, 0, mix(4.35, 2.78, a * a) + .02 * math.sin(t * 4 + k)), (PI / 2, 5 * a + k, 0), .15)
            title('पैसे किसके डूबे?', t, sunk, sub_, WHT, RED, .125)
        else: sis.pose(t); channel(t, sub_, tap, .45); title('पेट्रोल: महँगा', t, sub_, free, WHT, ORG, .12); title('सब्सक्राइब: मुफ़्त!', t, free, fight, WHT, GRN, .12); title('अब दंगल!', t, fight, 1e9, WHT, RED, .15)
    return f, [(.02, 'motor'), (three, 'cash'), (mad, 'zap'), (sist, 'whoosh'), (shut, 'error'), (sunk, 'slip'), (sunk + .9, 'sad'), (sub_, 'whoosh'), (tap, 'click'), (tap + .1, 'ding'), (fight, 'bell')]

def s2(c, D):       # two prices, three lakh apart
    studio(0, '#ffe3d3', '#e6bba2'); studio(200, '#d9f2e4', '#b5d9c5'); studio(400, '#dcebfa', '#c3d5e6'); road(600); p10, ev, e13, gap, l3, q, back = c('दस लाख') - .3, c('उसी काम') - .08, c('तेरह लाख') - .3, c('यानी इलेक्ट्रिक') - .06, c('तीन लाख') - .06, c('सवाल है') - .06, c('वापस आएँगे') - .06
    raju.play([(0, 0, X(x=0, y=-1.5, lh='hip', rh='up', gaze=(0, .8), mouth='grin', brow=.8)), (ev, .02, X(x=200, y=-1.5, keep=True)), (e13, .3, X(rh='present', mouth='o', brow=1)), (gap, .02, X(x=400, y=-1.4, keep=True, lh='present', rh='present', gaze=(0, .6))), (l3, .3, X(lh='cheek', rh='cheek', eye=1.4, brow=1.3, gaze=(0, 0))), (q, .02, X(x=660, y=-2.2, keep=True))])      # only the car on the road
    def f(t):
        i = go(t, D, (-1, 0, 1.92, 6.7, 6.3), (ev, 200, 1.92, 6.7, 6.3), (gap, 400, 1.95, 6.9, 6.4), (q, 600, 1.30, 7.4, 7.0)); raju.pose(t)
        if i < 2:
            x, col, n, v, a, la = ((0, PET, 'पेट्रोल', 1000000, p10, 'पेट्रोल कार'), (200, EVC, 'EV', 1300000, e13, 'इलेक्ट्रिक कार'))[i]; static(f'pd{i}', 'cube', col, (x, .9, 1.0), sc=(3.4, 1.6, 2.0)); static(f'pe{i}', 'cube', WHT, (x, .9, 2.02), sc=(3.5, 1.7, .06)); car(f'c{i}', (x, .8, 2.06), col, .92, 0, n); title(la, t, (-.2, ev)[i], (ev, gap)[i], WHT, col, .125); tag(inr(roll(0, v, t, a, .8)), 0, .60, .125, INK, YEL, pop(t, a), k='pr'); memo('उदाहरण की कीमत', t, .3, y=.495)
        elif i == 2:
            for x, h, col, n, tx in ((-.80, 1.98, PET, 'पेट्रोल', '₹10 लाख'), (.80, 2.42, EVC, 'EV', '₹13 लाख')): static(f'q{x}', 'cube', '#eaf1f8', (400 + x, .9, h / 2), sc=(1.5, 1.2, h)); car(f'k{x}', (400 + x, .7, h), col, .42, 0, n); tag(tx, *at((400 + x, .2, h + .95)), .085, WHT, col, 1)
            title('EV खरीदते ही...', t, gap, l3, INK, YEL, .125); title('₹3 लाख ज़्यादा!', t, l3, q, WHT, RED, .135); burst(t, l3, YEL, 0, .3)
        else:
            d = 6.0 * (t - q); moving(600, d); car('ce', (600 + .12 * math.sin(t), .2, .03), EVC, .98, d, 'EV', driver='bun', shake=.008 * math.sin(t * 34)); title('5 साल चलाओ...', t, q, back, WHT, BLU, .125); title('₹3 लाख वापस आएँगे?', t, back, 1e9, WHT, RED, .105)
            for k in range(6): a = ((t - q) * .7 + k / 6) % 1; coin(f'cv{k}', (599.0 + .4 * k, .1, 2.0 + 1.9 * a), (PI / 2, t * 5 + k, 0), .13 * math.sin(PI * a))
    return f, [(0, 'whoosh'), (p10, 'meterrun'), (ev, 'whoosh'), (e13, 'meterrun'), (gap, 'whoosh'), (l3, 'error'), (q, 'motor'), (back, 'boing')]

def s3(c, D):       # ₹500 against ₹120 for 100 km
    studio(0, '#ffe3d3', '#e6bba2'); studio(200, '#d9f2e4', '#b5d9c5'); studio(400, '#fdf0d5', '#e9d3a6'); lt, km, five, r500, ev, u15, r120, per = c('सौ रुपये') - .08, c('माइलेज') - .08, c('पाँच लीटर') - .08, c('पाँच सौ') - .06, c('मान लीजिए') - .06, c('पंद्रह') - .08, c('एक सौ बीस') - .06, c('यानी हर') - .06; r380 = c('तीन रुपये') - .06; hund = c('तो सौ') - .08; r8 = c('आठ रुपये') - .08
    raju.play([(0, 0, X(x=0, y=-1.5, lh='hip', rh='present', gaze=(.2, .6), brow=.6)), (r500, .25, X(lh='cheek', rh='open', eye=1.35, brow=1.2, mouth='o', gaze=(0, 0))), (ev, .02, X(x=200, y=-1.5, keep=True, eye=1, lh='present', rh='hip', gaze=(-.2, .6), mouth='smile')), (r120, .25, X(lh='up', rh='up', mouth='grin', eye=1.15, gaze=(0, 0))), (per, .02, X(x=400, y=-1.0, keep=True, eye=1, lh='hip', rh='point', gaze=(0, .8))), (r380, .3, X(rh='up', gaze=(0, 0), brow=1.1))])
    def f(t):
        i = go(t, D, (-1, 0, 1.75, 6.7, 6.2), (ev, 200, 1.75, 6.7, 6.2), (per, 400, 1.75, 5.9, 5.5)); raju.pose(t)
        if i == 0:
            static('sk', 'cube', '#f3c7ad', (0, .9, .95), sc=(3.4, 1.6, 1.9)); d = 100 * ss(t, 0, five); rollers('rq', (0, .8, 1.90), d * .6, .92); car('cp', (0, .8, 2.07), PET, .88, d * .6, 'पेट्रोल', shake=.010 * math.sin(t * 34) * (d < 100))
            for j in range(5): s = bounce_up(t, five + .12 * j); can(f'cn{j}', ((-1.28, -.90, -.52, .72, 1.15)[j], -1.0, 1.35), .78 * s) if s > .01 and t < r500 else None
            title('₹100 लीटर', t, lt, km, WHT, PET, .13); title('1 लीटर में 20 किमी', t, km, hund, WHT, BLU, .115); title('100 किमी = 5 लीटर', t, hund, r500, INK, YEL, .115); title('100 किमी = ₹500!', t, r500, ev, WHT, RED, .125); burst(t, r500, YEL, 0, .2); memo('उदाहरण के आँकड़े', t, .3)
        elif i == 1:
            static('sl', 'cube', '#a5d3ba', (200, .9, .95), sc=(3.4, 1.6, 1.9)); car('ce', (200.25, .8, 1.90), EVC, .80, 0, 'EV'); v = 15 * ss(t, ev + .3, u15 + .4); meter('me', (199.0, .15, 3.42), str(int(v)), 1.1, name='घर का मीटर'); cable('cb', (199.0, .10, 3.05), (199.5, .10, 2.50), sag=.12, k=5)
            title('घर पर चार्ज', t, ev, u15, INK, YEL, .125); title('100 किमी = 15 यूनिट', t, u15, r8, WHT, BLU, .105); title('15 × ₹8', t, r8, r120, INK, YEL, .13); title('100 किमी = ₹120!', t, r120, per, WHT, GRN, .12); burst(t, r120, YEL, 0, .2); memo('उदाहरण; चार्जिंग का नुकसान शामिल', t, ev + .3)
        else: sheet('sh', t, per, [('पेट्रोल: ₹500', 0, .165, .10, PET, per + .1), ('EV: ₹120', 0, .05, .10, EVC, per + .35), ('100 किमी पर ₹380 कम', 0, -.075, .085, INK, per + .7), ('₹3.80 हर किमी!', 0, -.20, .125, GRN, r380)], .385, 1.0, .58); title('EV चलाना सस्ता!', t, per, 1e9, WHT, GRN, .12); memo('उदाहरण के आँकड़े', t, per)
    return f, [(0, 'motor'), (lt, 'pop'), (five, 'pop'), (r500, 'cash'), (ev, 'whoosh'), (u15 - .4, 'meterrun'), (r120, 'ding'), (per, 'paper'), (r380, 'tada')]

def s4(c, D):       # Raju drives little: petrol wins, and the cat keeps its place
    plaza(0); studio(200, '#ffe3d3', '#e6bba2'); studio(400, '#ffd45e', '#e0a92f'); k800, k48, sv, r182, but, win, r117, ct, park = c('आठ सौ किलो') - .08, c('अड़तालीस') - .08, c('हर किलोमीटर') - .06, c('एक लाख बयासी') - .08, c('लेकिन') - .06, c('तो पाँच साल बाद') - .06, c('एक लाख सत्रह') - .08, c('बिल्ली') - .06, c('उसकी पार्किंग') - .06
    raju.play([(0, 0, X(x=.45, y=-1.5, lh='present', rh='hip', gaze=(-.4, .3), mouth='grin', brow=.6)), (k48, .3, X(lh='open')), (sv, .02, X(x=200, y=-1.0, keep=True, lh='hip', rh='present', gaze=(.2, .8), mouth='smile')), (r182, .3, X(rh='up', mouth='grin')), (but, .3, X(lh='cheek', rh='cheek', eye=1.35, worry=.8, mouth='wavy', gaze=(0, 0))), (win, .02, X(x=400, y=-1.0, keep=True, eye=1.1, worry=0, lh='up', rh='hip', mouth='o', gaze=(0, 0))), (r117, .25, X(lh='up', rh='up', mouth='grin', brow=1.2))] + [(r117 + .5 + .3 * k, .28, X(crouch=.12 * (k % 2 == 0), tilt=.10 * (-1) ** k)) for k in range(8)] + [(ct, .02, X(x=.85, y=-1.2, keep=True, crouch=0, tilt=0, rh='hip', lh='open', look=-.4, gaze=(-.7, .5), mouth='smile', brow=.8))])
    def f(t):
        i = go(t, D, (-1, 0, 1.80, 6.9, 6.5), (sv, 200, 1.75, 5.9, 5.5), (win, 400, 1.80, 6.6, 6.1), (ct, 0, 1.90, 5.4, 4.8)); raju.pose(t)
        if i in (0, 3):
            static('sk', 'cube', '#e3b98a', (0, .9, .55), sc=(3.5, 1.7, 1.1)); car('cp', (0, .8, 1.1), PET, .92, 0, 'पेट्रोल'); w = ss(t, park, park + .4); cat('ct', (-.15, .6, 2.38), t, 1.15, awake=w); zz('zz', (-.2, 0, 2.75), t, 1 - w)
            title('मैं: महीने में 800 किमी', t, k800, k48 - .3, WHT, BLU, .10); title(f'5 साल: {inr(round(48 * ss(t, k48 - .3, k48 + .4)) * 1000)[1:]} किमी', t, k48 - .3, sv, INK, YEL, .105, k='k'); title('राजू की गाड़ी', t, -.2, k800, WHT, PET, .12); title('बिल्ली भी खुश!', t, ct, park, INK, YEL, .125); title('पार्किंग बच गई!', t, park, 1e9, WHT, GRN, .125)
        elif i == 1:
            sheet('sh', t, sv, [('48,000 किमी × ₹3.80', 0, .165, .09, INK, sv + .1), ('बचत: ₹1,82,400', 0, .045, .115, GRN, r182), ('दिए थे ज़्यादा:', 0, -.085, .085, INK, but), ('₹3,00,000', 0, -.195, .125, RED, but + .35)], .385, 1.0, .58); title('बचत कितनी हुई?', t, sv, r182, INK, YEL, .12); title('₹1,82,400 बचे!', t, r182, but, WHT, GRN, .12); title('दिए थे ₹3 लाख!', t, but, win, WHT, RED, .125); memo('सिर्फ़ खरीद + चलाने का खर्च', t, sv)
        else: static('sm', 'cube', '#e0a92f', (400, .9, 1.0), sc=(3.4, 1.6, 2.0)); car('cw', (400, .8, 2.0), PET, .90, 0, 'पेट्रोल'); title('मेरे लिए पेट्रोल सस्ती!', t, win, r117, WHT, PET, .10); title('₹1,17,600 सस्ती!', t, r117, ct, WHT, GRN, .115); confetti('cf', (400, .2, 1.4), t, r117, 40, 2.0); memo('5 साल बाद, इस उदाहरण में', t, win)
    return f, [(0, 'whoosh'), (k800, 'pop'), (k48 - .3, 'meterrun'), (sv, 'paper'), (r182, 'cash'), (but, 'error'), (win, 'whoosh'), (r117, 'tada'), (ct, 'whoosh'), (park, 'sparkle')]

def s5(c, D):       # the sister drives twice as far: electric wins; and where the two are equal
    road(0); studio(200, '#d9f2e4', '#b5d9c5'); studio(400, '#dcebfa', '#c3d5e6'); k96, sv, r364, ahead, r64, eq, k79 = c('पाँच साल में') - .06, c('अब बचत') - .06, c('तीन लाख चौंसठ') - .08, c('तीन लाख निकालने') - .06, c('चौंसठ हज़ार', 1) - .08, c('बराबरी') - .06, c('लगभग') - .06; g = c.end('कितना लंबा है') + .08; n96 = c('छियानवे') - .1
    sis.play([(0, 0, X(x=200, y=-1.0, rh='present', lh='hip', gaze=(.2, .8), mouth='grin')), (r364, .3, X(rh='up', brow=1)), (r64, .25, X(lh='up', rh='up', gaze=(0, 0), mouth='grin', brow=1.2))] + [(r64 + .4 + .3 * k, .28, X(crouch=.12 * (k % 2 == 0), tilt=.10 * (-1) ** k)) for k in range(6)])
    raju.play([(0, 0, X(x=400, y=-1.0, rh='chin', lh='hip', gaze=(0, .8), brow=.6, mouth='flat')), (k79, .25, X(rh='up', lh='up', gaze=(0, 0), brow=1.2, eye=1.2, mouth='o'))])
    def f(t):
        i = go(t, D, (-1, 0, 1.25, 7.2, 6.8), (sv, 200, 1.75, 5.9, 5.4), (eq, 400, 1.75, 5.9, 5.5))
        if i == 0:
            d = 8 * t; moving(0, d); car('ce', (.12 * math.sin(t), -.6, .03), EVC, 1.02, d, 'EV', driver='bun', shake=.008 * math.sin(t * 34)); title('बहन: महीने में 1,600 किमी', t, -.2, k96, WHT, PINK, .088); title('5 साल में...', t, k96, n96, INK, YEL, .125); title(f'{inr(round(96 * ss(t, n96, n96 + .6)) * 1000)[1:]} किमी!', t, n96, sv, INK, YEL, .13, k='k'); memo('राजू से दोगुना', t, .4)
        elif i == 1: sis.pose(t); sheet('sh', t, sv, [('96,000 किमी × ₹3.80', 0, .165, .09, INK, sv + .1), ('= ₹3,64,800', 0, .045, .125, GRN, r364), ('ज़्यादा दिए: ₹3,00,000', 0, -.085, .09, RED, ahead), ('₹64,800 आगे!', 0, -.212, .115, EVC, r64)], .385, 1.0, .58); title('बहन की बचत?', t, sv, r364, INK, YEL, .125); title('₹3,64,800!', t, r364, ahead, WHT, GRN, .125); title('3 लाख निकाल दो...', t, ahead, r64, WHT, RED, .115); title('EV जीत गई!', t, r64, eq, WHT, EVC, .125); confetti('cf', (200, .2, 1.4), t, r64, 40, 2.0); memo('सिर्फ़ खरीद + चलाने का खर्च', t, sv)
        else:
            raju.pose(t); title('कितने किमी पर बराबर?', t, eq, k79, INK, YEL, .10); title('करीब 79,000 किमी!', t, k79, 1e9, WHT, GRN, .11); burst(t, k79, YEL, 0, .4); think(t, g, .165); u = ss(t, k79, k79 + .5)
            sheet('s2', t, eq, [('₹3,00,000 ÷ ₹3.80', 0, .10, .10, INK, eq + .3), ('= ?' if t < k79 else '= 79,000 किमी', 0, -.07, .135, GRN, eq + .5)], .455, 1.0, .42); memo('उदाहरण: घर की चार्जिंग', t, eq)
    return f, [(0, 'motor'), (n96, 'meterrun'), (sv, 'whoosh'), (r364, 'cash'), (ahead, 'slip'), (r64, 'tada'), (eq, 'boing'), (g, 'ticks'), (k79, 'ding')]

def s6(c, D):       # no charger at home: the answer turns over
    plaza(0); studio(200, '#ffe9c9', '#e6c79c'); no, out, r20, r300, y96, r192, flip = c('चार्जर ही') - .08, c('मान लीजिए') - .06, c('बीस रुपये') - .08, c('सौ किलोमीटर') - .06, c('छियानवे') - .06, c('एक लाख बानवे') - .08, c('लो, जवाब') - .06
    raju.play([(0, 0, X(x=-.50, y=-1.6, look=.4, gaze=(.8, 0), rh='open', lh='hip', brow=.6, mouth='flat')), (out, .3, X(rh='rest', lh='chin', look=.2, gaze=(.6, .6))), (r300, .3, X(lh='cheek', rh='cheek', eye=1.35, brow=1.2, mouth='o', gaze=(0, 0))), (y96, .02, X(x=199.45, y=-1.0, keep=True, eye=1, lh='hip', rh='present', gaze=(.3, .8), mouth='flat')), (flip, .25, X(lh='flail', rh='flail', eye=1.45, brow=1.4, mouth='o', gaze=(0, 0)))])
    sis.play([(0, 0, X(x=.55, y=-1.6, lh='open', rh='open', look=-.4, gaze=(-.8, 0), worry=.8, mouth='o')), (r300, .3, X(lh='cheek', rh='rest', mouth='wavy', look=0, gaze=(0, 0))), (y96, .02, X(x=200.5, y=-1.0, keep=True, lh='chin', rh='hip', gaze=(-.2, .8))), (flip, .25, X(lh='cheek', rh='cheek', eye=1.45, brow=1.2, mouth='o', gaze=(0, 0)))])
    def f(t):
        i = go(t, D, (-1, 0, 1.85, 7.0, 6.6), (y96, 200, 1.75, 5.9, 5.5)); raju.pose(t); sis.pose(t)
        if i == 0:
            static('sk', 'cube', '#e3b98a', (0, .9, .85), sc=(3.7, 1.7, 1.7)); car('ce', (-.42, .8, 1.7), EVC, .76, 0, 'EV'); charger('ch', (1.38, .7, 1.7), .95, '₹20' if t > r20 else '', col=ORG); 
            if t > out: cable('cb', (1.30, .40, 2.6), (.65, .30, 2.25), sag=.25, k=6)
            title('घर पर चार्जर नहीं?', t, -.2, out, WHT, RED, .115); title('बाहर: ₹20 यूनिट!', t, out, r300, WHT, ORG, .12); title('100 किमी: ₹120 नहीं, ₹300!', t, r300, y96, WHT, RED, .083); memo('मान लिया: सारी चार्जिंग बाहर', t, out)
        else:
            sheet('sh', t, y96, [('96,000 किमी × ₹2', 0, .165, .095, INK, y96 + .1), ('बचत: ₹1,92,000', 0, .045, .115, GRN, r192), ('ज़्यादा दिए: ₹3,00,000', 0, -.085, .09, RED, r192 + .5), ('पेट्रोल सस्ती!', 0, -.212, .11, PET, flip)], .385, 1.0, .58); title('अब बचत कितनी?', t, y96, r192, INK, YEL, .12); title('सिर्फ़ ₹1,92,000!', t, r192, flip, WHT, ORG, .12); title('जवाब पलट गया!', t, flip, 1e9, WHT, RED, .125); burst(t, flip, YEL, 0, .3); memo('ब्याज, बीमा, सर्विस अलग जोड़िए', t, y96)
    return f, [(0, 'whoosh'), (no, 'error'), (out, 'pop'), (r20, 'cash'), (r300, 'error'), (y96, 'paper'), (r192, 'pop'), (flip, 'boing')]

def s7(c, D):       # both pass, and the question for the comments
    plaza(0); studio(400, '#ffd45e', '#e0a92f'); real, you, ngt = c('असली सवाल') - .06, c('आपकी कार') - .06, c('रात को') - .08
    raju.play([(0, 0, X(x=-.55, y=-1.2, lh='hip', rh='up', look=.4, gaze=(.7, .1), mouth='grin', brow=1)), (real, .02, X(x=400, y=-1.0, keep=True, look=0, rh='point', lh='hip', lean=.10, gaze=(0, 0), mouth='o')), (ngt, .3, X(lh='brow', rh='hip', lean=.16, brow=1.2))])
    sis.play([(0, 0, X(x=.55, y=-1.2, lh='up', rh='hip', look=-.4, gaze=(-.7, .1), mouth='grin', brow=1))])
    def f(t):
        i = go(t, D, (-1, 0, 1.75, 5.9, 5.5), (real, 400, 1.68, 4.9, 4.4), (ngt, 400, 1.62, 4.1, 3.6)); raju.pose(t)
        if i == 0:
            sis.pose(t); title('दोनों पास!', t, -.2, real, WHT, GRN, .15); confetti('cf', (0, .2, 1.4), t, .1, 50, 2.0)
            for g, n, col in ((-1, 'पेट्रोल', PET), (1, 'EV', EVC)): tag('800 किमी' if g < 0 else '1,600 किमी', g * .27, .575, .07, WHT, INK, pop(t, .3)); tag(n, g * .27, .41, .11, WHT, col, pop(t, .45))
        else: title('महीने में कितने किमी?', t, you, ngt, WHT, BLU, .105); title('असली सवाल!', t, real, you, INK, YEL, .13); title('रात को चार्ज कहाँ?', t, ngt, 1e9, WHT, RED, .115); tag('कमेंट में लिखो!', 0, .635, .095, INK, WHT, pop(t, you + .35) * (1 + .04 * math.sin(t * 7)))
    return f, [(0, 'tada'), (real, 'whoosh'), (you, 'pop'), (ngt, 'pop')]
SCENES = [s1, s2, s3, s4, s5, s6, s7]
