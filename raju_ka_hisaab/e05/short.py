# SPDX-License-Identifier: GPL-3.0-or-later
"""E05 as a Short: ₹5,000 more for five stars, and after eight years one plate of idli."""
import facts
from tall import *
F = facts.e05(); LEADS = {1: .05}; MOOD = {1: (.9, 1, .9, 1), 2: (.8, .9, .8, .8), 3: (.9, .6, .6, .6), 4: (.9, .7, .6, .6), 5: (.9, .7, .8, .6), 6: (.9, .9, .8, .8), 7: (.9, .8, .7, .7)}
CA, CB = '#8fc3de', '#9fd3b4'; ma = Friend('ma', PURP, ('long', 'bun', 'glasses')); sales = Friend('sale', '#e23d3d', ('moustache',))
def shop(ox): studio(ox, '#fff0d6', '#e3d3b8'); static(f'sp{ox}.a', 'cube', '#f6d9a6', (ox, 6.85, .9), sc=(60, .1, 1.8), shadow=False); static(f'sp{ox}.b', 'cube', '#e8a04a', (ox, 6.82, 1.85), sc=(60, .1, .10), shadow=False)
def two(ox=0, oa=0, ob=0, d=.98): icebox('fa', (ox - d, .7, 0), oa, CA, 1.12); icebox('fb', (ox + d, .7, 0), ob, CB, 1.12)
def stars(ox, z=2.28, s=.12, k=5): [star(f'st{i}', (ox - .5 * (k - 1) * .23 + .23 * i, .2, z), s) for i in range(k)]

def s1(c, D):       # the hook, then the first call to subscribe
    studio(0, '#ffb443', '#e08a2a'); room(200); studio(400, '#2f7de0', '#1f57a8'); w8, got, truth, sub_ = c('आठ साल') - .08, c('और कमाई') - .08, c('पाँच स्टार') - .08, c('सब्सक्राइब फ़्री') - .06; idl, tap = c('बस एक') - .05, c('सब्सक्राइब दबाओ') + .35; fr = c('फ्रिज नहीं')
    raju.play([(0, 0, X(x=0, y=-1.0, lh='up', rh='up', mouth='o', eye=1.35, brow=1.3)), (w8, .3, X(lh='chin', rh='hip', eye=1, brow=-.2, mouth='flat', gaze=(0, .6))), (got, .02, X(x=200, y=-1.0, keep=True, lh='hip', rh=(.10, .44, .02), gaze=(.2, -.3), mouth='grin', brow=1)), (idl, .25, X(mouth='sad', worry=.9, eye=1.3, lh='cheek')), (truth, .25, X(lean=.12, lh='point', worry=0, brow=1.1, eye=1.1, gaze=(0, 0), mouth='o')), (sub_, .02, X(x=400, y=-1.0, keep=True, lean=0, rh='up', lh='present', mouth='grin', eye=1.1)), (fr, .3, X(lh='palm', rh='palm', worry=-.3)), (tap - .45, .3, X(rh='point', lh='hip', gaze=(0, .8), worry=0, brow=1))])
    def f(t):
        i = go(t, D, (-1, 0, 1.75, 5.2, 4.6), (w8, 0, 1.85, 6.4, 5.9), (got, 200, 1.62, 4.9, 4.2), (truth, 200, 1.55, 3.7, 3.1), (sub_, 400, 1.75, 5.9, 5.5)); raju.pose(t)
        if i == 0:
            burst(t, .02, WHT, 0, .1); title('₹5,000 एक्स्ट्रा!', t, -.2, w8, WHT, RED, .15)
            for k in range(14): a = (t * 1.1 + k * .37) % 1.3; coin(f'cn{k}', (-1.5 + 3.0 * ((k * 5) % 14) / 13, -.3, 4.3 - 3.6 * a), (PI / 2, t * 6 + k, 0), .15)
        elif i == 1:
            y = 1 + 7 * ss(t, w8, got - .25); u = y % 1 if y < 8 else 0; leaf('l0', (0, .3, 2.75), (PI / 2, 0, 0), 1.75, 'साल', str(min(8, int(y) + (u > 0))), ORG, size=.44); title('8 साल इंतज़ार', t, w8, got, WHT, BLU, .125)
            if u > .02: leaf('l1', V((.7 * u, -.10 - .3 * u, 2.75 - 2.6 * u * u)), (PI / 2, .7 * u, 0), 1.75, 'साल', str(int(y)), ORG, size=.44)
        elif i <= 3:
            s = bounce_up(t, idl) if t > idl else 0
            if s > .01: idli('id', raju.R + V((.02, -.08, .05)), 2, 1.15 * s)
            title('और कमाई?', t, got, idl, k='q'); title('बस ₹120!', t, idl, truth, WHT, RED, .17); burst(t, idl, YEL, .2, .0); title('5 स्टार का कड़वा सच', t, truth, 1e9, WHT, RED, .12)
        else:
            channel(t, sub_, tap, .50); x_ = pop(t, fr); 
            if x_: icebox('fz', (400.95, .5, 0), 0, CB, .78 * x_)
    return f, [(.02, 'cash'), (w8, 'ticks'), (got, 'whoosh'), (idl, 'sad'), (truth, 'boing'), (sub_, 'whoosh'), (fr, 'error'), (tap, 'click'), (tap + .1, 'ding')]

def s2(c, D):       # the pot decides, then the question
    room(0); shop(200); put_, fit_, mine, back = c('अंदर आना') - .1, c('डिब्बा दोनों') - .08, c('अब मेरी') - .08, c('तो वो पैसे') - .08; five = c('पाँच स्टार') - .08; m5 = c('पाँच हज़ार') - .08
    raju.play([(0, 0, X(x=-.62, y=-.9, look=.5, gaze=(1, 0), brow=1, mouth='o')), (put_, .35, X(lh=(.10, .42, -.16), rh=(-.02, .42, -.16), eye=1.35, crouch=.25, worry=.6, mouth='wavy')), (fit_, .02, X(x=200, y=-1.0, keep=True, crouch=0, worry=0, eye=1, lh='present', rh='present', look=0, gaze=(0, 0), mouth='grin', brow=.9)), (mine, .3, X(lh='hip', rh='up', brow=.6)), (m5, .3, X(rh='flail', lh='flail', eye=1.3, brow=1.2, mouth='o')), (back, .3, X(rh='chin', lh='hip', eye=1, gaze=(0, .7), brow=.4, mouth='flat'))])
    ma.play([(0, 0, X(x=.62, y=-.9, lh='point', rh='hip', look=-.5, gaze=(-1, 0), worry=-.5))])
    def f(t):
        i = go(t, D, (-1, 0, 1.55, 5.0, 4.6), (fit_, 200, 1.75, 6.2, 5.8), (back, 200, 1.75, 5.6, 5.2)); raju.pose(t)
        if i == 0:
            ma.pose(t); u = ss(t, .35, put_ + .15); a = V((.55, -1.35, .62)); b = (raju.L + raju.R) / 2 + V((0, -.02, -.30)); pot('pt', a.lerp(b, u) + V((0, 0, .35 * math.sin(PI * u))), 1.15, .05 * abs(math.sin(t * 14)) * (0 < u < 1)); title('मम्मी की शर्त', t, -.2, c('इडली का') - .1, WHT, PURP); title('ये डिब्बा अंदर आए!', t, c('इडली का') - .1, 1e9, INK, YEL)
        else:
            o = ss(t, fit_, fit_ + .3) * (1 - ss(t, mine, mine + .3)); two(200, o, o)
            for n, x, t0 in (('pa', 199.02, fit_ + .15), ('pb', 200.98, fit_ + .4)): u = ss(t, t0, t0 + .4); pot(n, (x, mix(-.9, .72, u), .63 + .4 * math.sin(PI * u)), .95) if t0 < t < mine + .35 else None
            title('दोनों में आ गया!', t, fit_ + .5, mine + .1, WHT, GRN); s = pop(t, five)
            if s: stars(200.98, 2.32, .125 * s); tag('5 स्टार', .29, .42, .085, INK, YEL, s)
            tag('₹5,000\nज़्यादा', -.28, .45, .105, WHT, RED, pop(t, m5) * pulse(t, m5 + .1)); title('वापस कब आएँगे?', t, back, 1e9, WHT, RED, .125)
    return f, [(.35, 'slip'), (put_ + .15, 'thud'), (fit_ + .15, 'slip'), (fit_ + .5, 'ding'), (five, 'pop'), (m5, 'cash'), (back, 'boing')]

def s3(c, D):       # the one line on the label
    shop(0); yr, kwh = c('साल में') - .08, c('ये किलोवॉट') - .08; line_ = c('छोटी सी') - .08
    raju.play([(0, 0, X(x=-.5, y=-.9, rh='point', lh='hip', look=.2, gaze=(.4, .9), nod=-.12, brow=.9, mouth='o')), (yr, .3, X(rh='up', brow=1.2, eye=1.15)), (kwh, .3, X(lh='open', rh='present', look=0, gaze=(0, 0), nod=0, mouth='grin'))])
    def f(t):
        go(t, D, (-1, 0, 1.85, 6.2, 5.8), (yr, .05, 2.15, 4.9, 4.4), (kwh, 0, 1.85, 5.6, 5.3)); raju.pose(t); g = ss(t, line_, line_ + .25); elabel('el', (.05, .2, 2.72), .98 * (.6 + .4 * bounce_up(t, -.3)), '170', g, 5, RED if t > yr else INK)
        x, y = at((.86, .1, 2.33)); hud('ar', 'tri', RED, x + .05 + .02 * math.sin(t * 9), y, .085 * pop(t, line_), PI, 12)
        title('सितारे नहीं, ये देखो!', t, -.2, yr, INK, YEL); title('साल भर की यूनिट', t, yr, kwh, WHT, RED, .115); title('1 यूनिट = 1 kWh', t, kwh, 1e9, WHT, BLU, .115); memo('क्षमता एक जैसी हो, तभी तुलना कीजिए', t, .3)
    return f, [(0, 'whoosh'), (line_, 'ding'), (yr, 'pop'), (kwh, 'pop')]

def s4(c, D):       # 80 units, ₹640
    shop(0); a2, b1, b2, gap, sv = c('सालाना खपत ढाई') - .08, c('दूसरा तीस') - .08, c('सालाना खपत एक') - .08, c('दोनों के बीच') - .08, c('बचत छह') - .08; n80 = c('अस्सी') - .08; n640 = c('छह सौ') - .08
    raju.play([(0, 0, X(x=0, y=-1.0, lh='present', rh='hip', look=-.5, gaze=(-.8, .2), brow=.6)), (b1, .3, X(rh='present', lh='hip', look=.5, gaze=(.8, .2))), (gap, .3, X(lh='present', rh='present', look=0, gaze=(0, .6), brow=.9)), (n640, .25, X(lh='up', rh='up', mouth='grin', eye=1.2, brow=1.2, gaze=(0, 0)))])
    def f(t):
        go(t, D, (-1, 0, 1.75, 6.3, 6.0), (gap, 0, 1.75, 5.9, 5.5)); two(); raju.pose(t); s1_, s2_, s3_, s4_ = pop(t, -.1), pop(t, a2), pop(t, b1), pop(t, b2); u = 1 - ss(t, gap - .05, gap + .2)
        if u > .01:
            for n, x, s, tx, z, bg, fg in (('p1', -.98, s1_, '₹25,000', 2.40, YEL, INK), ('p3', .98, s3_, '₹30,000', 2.40, YEL, INK)):
                if s * u > .01: price(n, (x, .1, z), tx, fg, 1.25 * s * u, bg)
        for n, x, s, tx, bg in (('p2', -.98, s2_, '250 यूनिट', BLU), ('p4', .98, s4_, '170 यूनिट', GRN)):
            if s: price(n, (x, .05, 1.50), tx, WHT, 1.08 * s, bg)
        title('₹25,000 या ₹30,000?', t, -.2, a2, k='q'); title('सालाना खपत?', t, a2, gap, WHT, BLU); sheet('sh', t, gap, [('250 − 170', 0, .13, .10, INK, gap + .1), ('= 80 यूनिट/साल', 0, .0, .115, BLU, n80), ('80 × ₹8 = ₹640', 0, -.145, .115, GRN, sv)], .42, 1.02, .46); title('बचत ₹640 साल की!', t, n640, 1e9, WHT, GRN, .115); memo('उदाहरण के फ्रिज; बिजली ₹8/यूनिट मानी', t, .3)
    return f, [(0, 'pop'), (a2, 'pop'), (b1, 'pop'), (b2, 'pop'), (gap, 'card'), (n80, 'ding'), (n640, 'cash')]

def s5(c, D):       # seven years ten months, and the idli
    studio(0, '#fde0c8', '#e8c09c'); room(200); y7, e8, how, just, fam = c('तो करीब') - .08, c('आठ साल तक') - .08, c('यानी आठ') - .08, c('सिर्फ़ एक सौ') - .08, c('इडली तो') - .08; whole = c('पूरे परिवार') - .08; v5 = c('पाँच हज़ार एक') - .08
    raju.play([(0, 0, X(x=-.45, y=-1.0, rh='present', lh='hip', look=.3, gaze=(.5, .8), brow=.5)), (y7, .3, X(rh='cheek', lh='cheek', eye=1.4, brow=1.3, mouth='o')), (e8, .3, X(rh='present', lh='hip', eye=1, mouth='smile')), (how, .3, X(rh='chin', gaze=(.4, .9), brow=.8)), (just, .02, X(x=200, y=-1.0, keep=True, lh='flail', rh='flail', look=0, gaze=(0, 0), eye=1.45, brow=1.4, mouth='o')), (fam, .02, X(x=199.45, lh='hip', rh=(.30, .42, -.10), look=.3, gaze=(.5, -.4), eye=1, brow=.5, mouth='flat')), (whole, .3, X(lh='open', shrug=.6, look=.4, gaze=(.9, 0), mouth='sad', worry=.6))])
    ma.play([(0, 0, X(x=200.55, y=-.8, lh='hip', rh='hip', look=-.4, gaze=(-.8, 0), worry=-.6, mouth='flat'))])
    def f(t):
        i = go(t, D, (-1, 0, 1.80, 6.2, 5.8), (just, 200, 1.72, 3.9, 3.4), (fam, 200, 1.60, 5.0, 4.6)); raju.pose(t)
        if i == 0:
            y = 7.8125 * ss(t, .7, y7 + .7) if t < e8 else mix(7.8125, 8, ss(t, e8, e8 + .5)); v = 640 * y; tx = '7 साल 10 महीने' if t > y7 + .7 and t < e8 else f'{int(y)} साल'
            card('pn', 0, .395, 1.02, .52, PAPER, 1, 3, .045); T('₹5,000 ÷ ₹640', 0, .568, .088, INK, pop(t, .05, e8), layer=9); T('बिजली की बचत', 0, .565, .080, INK, pop(t, e8), layer=9); T(tx, 0, .435, .120, ORG, 1, layer=9, k='yr'); bar('b0', -.44, .25, .44, .34, '#d5dde6', 7); bar('b1', -.44, .25, -.44 + .82 * min(1.07, v / 5000), .34, GRN, 9); bar('b2', .375, .24, .387, .36, RED, 11); T(inr(v) if t < v5 + .1 else '₹5,120', -.44, .188, .062, GRN, 1, 'l', 9, k='v'); T('₹5,000', .44, .188, .062, RED, 1, 'r', 9)
            title('पैसा वसूल: करीब 7 साल 10 महीने!', t, y7, e8, WHT, RED, .10); title('8 साल बाद कमाई?', t, how, just); memo('दर और खपत स्थिर मानी; मरम्मत अलग', t, .3)
        elif i == 1: burst(t, just, WHT, 0, .1); title('सिर्फ़ ₹120!', t, just, fam, WHT, RED, .18)
        else: ma.pose(t); idli('id', raju.R + V((.06, -.06, .05)), 2, 1.15); title('₹120 = एक प्लेट इडली', t, fam, whole, INK, YEL); title('पूरा परिवार? भूखा!', t, whole, 1e9, WHT, RED, .115)
    return f, [(.7, 'ticks'), (y7 + .7, 'thud'), (e8, 'rise'), (how, 'pop'), (just, 'boing'), (fam, 'whoosh'), (whole, 'sad')]

def s6(c, D):       # a discount changes the answer
    shop(0); gap, same, yrs, mach, my = c('अब कीमत') - .08, c('बिजली की') - .08, c('पैसा वसूल') - .08, c('मशीन वही') - .08, c('लेकिन मेरा') - .08; off = c('दो हज़ार') - .08; k3, n4 = c('तीन हज़ार') - .08, c('चार साल') - .08
    raju.play([(0, 0, X(x=-.55, y=-.9, lh='rest', rh='open', look=.6, gaze=(1, 0), eye=1.45, brow=1.3, mouth='o')), (gap, .3, X(eye=1, rh='present', lh='hip', look=.1, gaze=(.2, .9), brow=.7, mouth='grin')), (yrs, .3, X(rh='chin', gaze=(.2, .9))), (n4, .3, X(rh='up', lh='up', eye=1.2, mouth='grin', brow=1.2)), (mach, .3, X(rh='open', lh='open', look=0, gaze=(0, 0), eye=1)), (my, .3, X(rh='up', lh='hip', mouth='grin', brow=1))])
    sales.play([(0, 0, X(x=2.2, y=-.7, lh='up', rh='rest', mouth='o')), (.02, .7, X(x=.68, lh='up')), (.75, .3, X(yaw=0, lh='present', look=-.4, gaze=(-.8, 0), mouth='grin'))])
    def f(t):
        i = go(t, D, (-1, .05, 1.62, 5.4, 5.0), (gap, 0, 1.75, 6.2, 5.8), (mach, .08, 1.72, 5.6, 5.2)); icebox('fb', (.05, 1.0, 0), 0, CB, 1.12); raju.pose(t); sales.pose(t); title('₹2,000 की छूट!', t, off, gap, WHT, RED, .14); burst(t, off, YEL, 0, .5)
        sheet('sh', t, gap, [('₹5,000 − ₹2,000 = ₹3,000', 0, .13, .085, INK, gap + .1), ('₹3,000 ÷ ₹640', 0, .0, .095, INK, same), ('4 साल 8 महीने', 0, -.145, .125, GRN, n4)], .42, 1.02, .46, mach); title('अब ₹3,000 का फ़र्क', t, k3, yrs); title('पैसा वसूल जल्दी!', t, n4, mach, WHT, GRN); title('मशीन वही, फ़ैसला नया', t, mach, 1e9, WHT, BLU, .11); memo('उदाहरण की छूट', t, gap, mach)
    return f, [(0, 'steps'), (off, 'cash'), (gap, 'card'), (k3, 'pop'), (n4, 'tada'), (mach, 'whoosh'), (my, 'boing')]

def s7(c, D):       # two photos, and a question for the comments
    shop(0); room(200); u1, u2, q1, q2 = c('एक आखिरी') - .08, c('दूसरी सालाना') - .08, c('आपके फ्रिज') - .08, c('और सच') - .08
    raju.play([(0, 0, X(x=-.35, y=-1.0, lh=(.20, .42, .02), rh=(-.02, .42, .02), look=.3, gaze=(.5, .3), brow=.8)), (q1, .02, X(x=200, y=-1.0, keep=True, lh='open', rh='point', look=0, gaze=(0, 0), lean=.1, brow=.9, mouth='o')), (q2, .3, X(lh='brow', rh='hip', lean=.18, brow=1.2, mouth='grin'))])
    def f(t):
        i = go(t, D, (-1, .1, 1.75, 6.0, 5.6), (q1, 200, 1.70, 4.4, 3.4)); raju.pose(t)
        if i == 0:
            icebox('fb', (.70, .7, 0), 0, CB, 1.12); price('p1', (.70, .1, 1.62), '₹30,000', INK, 1.0); price('p2', (.70, .1, 1.12), '170 यूनिट/साल', WHT, .85, BLU); phone('ph', (raju.L + raju.R) / 2 + V((0, -.08, .05)), (PI / 2, 0, PI + .35), .62, [], '', 0, None); title('दुकान में 2 फोटो खींचो!', t, -.2)
            for j, (t0, tx, la, col, bg) in enumerate(((u1, '₹30,000', 'आखिरी कीमत', INK, YEL), (u2, '170 यूनिट', 'सालाना यूनिट', WHT, BLU))):
                if t0 < t < t0 + .3: hudveil('fl', '#ffffff', .9 * (1 - ss(t, t0, t0 + .28)))
                s = pop(t, t0 + .1); x = -.27 + .54 * j
                if s: card(f'ph{j}', x, .50, .50, .42, '#ffffff', s, 5, .025); card(f'pi{j}', x, .54, .45, .29, '#cfe6dc', s, 7, .01, None); tag(tx, x, .54, .068, col, bg, s, 9); T(la, x, .335, .052, INK, s, layer=12)
        else: title('आपके फ्रिज पर कितनी यूनिट?', t, q1, q2, WHT, BLU, .10); title('सबसे बड़ा डिब्बा किसका?', t, q2, 1e9, INK, YEL, .11); tag('कमेंट में लिखो!', 0, .66, .095, WHT, RED, pop(t, q1 + .35) * (1 + .04 * math.sin(t * 7)))
    return f, [(u1, 'click'), (u2, 'click'), (q1, 'whoosh'), (q2, 'boing')]
SCENES = [s1, s2, s3, s4, s5, s6, s7]
