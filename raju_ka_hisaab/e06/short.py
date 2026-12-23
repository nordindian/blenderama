# SPDX-License-Identifier: GPL-3.0-or-later
"""E06 as a Short: the screen says 100 %, the battery is old inside, and what ₹60,000 for a new pack does to the savings."""
import facts
from tall import *
F = facts.e06(); LEADS = {1: .05}; MOOD = {1: (.9, 1, .9, 1), 2: (.6, .5, .8, .8), 3: (.9, .7, .6, .6), 4: (.9, .7, .6, .6), 5: (.9, .7, .6, .6), 6: (.9, .8, .8, .7), 7: (.9, .9, .8, .8)}
SCO, OLD_ = '#2f8fd0', '#7fb58a'; mech = Friend('mech', '#2f7de0', ('cap', 'moustache'))
def screen_(n, loc, s, txt='100%', low='स्कूटर की स्क्रीन'):
    """The scooter's display, large."""
    if s < .01: return
    x, y, z = loc; put(n + 'a', ('card', 1.9, 1.15, .12), INK, (x, y, z), SOUTH, s); put(n + 'b', ('card', 1.76, 1.01, .08), '#16302a', (x, y - .04, z), SOUTH, s); text3(n + 'c', txt, '#7dffb0', (x, y - .08, z + .12 * s), size=.55 * s); text3(n + 'd', low, '#cfeadd', (x, y - .08, z - .33 * s), size=.16 * s)
def slip(n, x, y, s, head_, col, rows):
    """A phone message or a bill on the screen: it stays bright at night. rows = [(text, dy, size, colour), ...]"""
    if s < .01: return
    card(n, x, y, .50, .62, PAPER, s, 5, .04); card(n + 'h', x, y + .245 * s, .47, .11, col, s, 7, .03, None); T(head_, x, y + .245 * s, fit(head_, .066, .42, WHT), WHT, s, layer=12, k=n)
    for i, (tx, dy, sz, c_) in enumerate(rows): T(tx, x, y + dy * s, fit(tx, sz, .44, c_), c_, s, layer=12, k=f'{n}{i}')
def think(t, t0, y):
    """2, 1: time to answer."""
    if t0 < t < t0 + 2: hud('thk', 'ball', YEL, 0, y, .105 * pop(t, t0) * (1 + .12 * math.sin(PI * ((t - t0) % 1))), 0, 9); T(str(math.ceil(t0 + 2 - t)), 0, y, .135, INK, pop(t, t0), layer=30, k='thk')
RIDE = dict(x=-.12, y=-.52, z=.29, yaw=PI / 2 - .001, crouch=.95, lean=.14, look=-.7, lh=V((.64, -.92, 1.24)), rh=V((.64, -.12, 1.24)), gaze=(0, 0), worry=0, mouth='grin', brow=.6, eye=1)

def s1(c, D):       # the hook, then the first call to subscribe
    studio(0, '#38b878', '#228a55'); studio(200, '#ff8a4a', '#d9622a'); studio(400, '#ffb443', '#e08a2a'); studio(600, '#2f7de0', '#1f57a8'); bat, you, k60, look_, sub_, war = c('और बैटरी') - .06, c('स्कूटर वालों') - .08, c('साठ हज़ार') - .08, c('लगने से') - .05, c('सब्सक्राइब ठोको') - .06, c('इसकी वारंटी') - .08; tap = c('सब्सक्राइब ठोको') + .5
    raju.play([(0, 0, X(x=0, y=-1.0, lh='up', rh='up', mouth='grin', brow=1.2, eye=1.1)), (bat, .02, X(x=199.28, y=-1.0, keep=True, lh='cheek', rh='cheek', look=.5, gaze=(1, 0), eye=1.45, brow=1.4, mouth='o')), (you, .02, X(x=400, y=-1.0, keep=True, look=0, gaze=(0, 0), rh='point', lh='hip', lean=.12, eye=1.1, brow=1.1)), (k60, .2, X(lh='flail', rh='flail', eye=1.45, brow=1.4, lean=0, worry=.6)), (look_, .3, X(rh='palm', lh='open', worry=0, eye=1.1, lean=.1)), (sub_, .02, X(x=600, y=-1.0, keep=True, lean=0, rh='point', lh='hip', gaze=(0, .8), mouth='grin', eye=1, brow=1)), (war, .3, X(rh='up', lh='present', gaze=(0, 0), eye=1.1))])
    def f(t):
        i = go(t, D, (-1, 0, 1.85, 5.6, 5.0), (bat, 200.05, 1.62, 5.9, 5.4), (you, 400, 1.60, 4.0, 3.5), (k60, 400, 1.70, 4.9, 4.4), (sub_, 600, 1.75, 5.9, 5.5)); raju.pose(t)
        if i == 0: screen_('sc', (0, .6, 3.02), 1.12); burst(t, .02, WHT, 0, .1); title('बैटरी का धोखा!', t, -.2, bat, WHT, RED, .14)
        elif i == 1: battery('bo', (200.50 + .02 * math.sin(t * 45) * (math.sin(t * 5) > .3), .1, .05), .8, 1.22, t, 1, col=OLD_); title('अंदर से बूढ़ी!', t, bat, you, WHT, RED, .15); burst(t, bat, YEL, .15, 0)
        elif i <= 3:
            title('स्कूटर वालों, सुनो!', t, you, k60, INK, YEL, .115); title('₹60,000 का झटका!', t, k60, 1e9, WHT, RED, .125); burst(t, k60, WHT, 0, .1); memo('₹60,000: सिर्फ़ उदाहरण', t, k60)
            if t > k60:
                for k in range(12): a = ((t - k60) * 1.2 + k * .37) % 1.3; coin(f'cn{k}', (398.5 + 3.0 * ((k * 5) % 12) / 11, -.2, 4.2 - 3.5 * a), (PI / 2, t * 6 + k, 0), .14)
        else: channel(t, sub_, tap, .45); title('वारंटी कभी ख़त्म नहीं!', t, war, 1e9, INK, YEL, .11)
    return f, [(.02, 'beep'), (bat, 'boing'), (you, 'whoosh'), (k60, 'zap'), (k60 + .15, 'cash'), (sub_, 'whoosh'), (tap, 'click'), (tap + .1, 'ding'), (war, 'pop')]

def s2(c, D):       # midnight: the guarantee is over
    street(0); w, st, bill_ = c('मेरे स्कूटर') - .08, c('अब सुबह') - .08, c('साठ हज़ार') - .08
    raju.play([(0, 0, X(x=-.95, y=-3.0, lh='hip', rh='rest', mouth='flat', look=.3, gaze=(.5, .9))), (w, .3, X(rh='cheek', lh='cheek', eye=1.4, brow=1.2, mouth='o', look=.4, gaze=(.9, 0))), (st, .3, X(rh='present', lh='chin', eye=1, worry=.7, look=.5, gaze=(.9, -.2), mouth='wavy')), (bill_, .25, X(rh='flail', lh='flail', eye=1.45, brow=1.3, mouth='o'))])
    def f(t):
        i = go(t, D, (-1, 0, 1.62, 9.4, 9.0), (w, 0, 1.50, 8.8, 8.4), (st, .1, 1.50, 9.2, 8.7)); night(.72, '#081238'); clock('ck', (.45, -2.2, 2.75), 11.98 if t < .45 else 12, 0, 1.25) if i == 0 else None
        scooter('sc', (.60 + .03 * math.sin(t * 40) * (st < t < bill_), -2.7, .03), SCO, 1.05); raju.pose(t)
        if i == 1: slip('ph', .20, .335, bounce_up(t, w), 'रिमाइंडर', '#12805c', [('आज:', .12, .07, INK), ('वारंटी की', .01, .10, RED), ('आखिरी', -.10, .10, RED), ('तारीख', -.21, .10, RED)])
        if i == 2 and t > bill_: slip('bl', .20, .335 + drop(t, bill_, 1.0, .35), 1, 'बैटरी का बिल', BLU, [('नया पैक', .10, .075, INK), ('₹60,000', -.04, .125, RED), ('(मान लिया)', -.19, .055, GREY)])
        title('रात के 12!', t, -.2, w, INK, YEL, .13); title('वारंटी ख़त्म!', t, w, st, WHT, RED, .14); title('सुबह स्टार्ट होगा?', t, st, bill_, INK, YEL); title('या ₹60,000 का बिल?', t, bill_, 1e9, WHT, RED, .115)
    return f, [(0, 'night'), (.3, 'bell'), (w, 'beep'), (w + .35, 'beep'), (st, 'boing'), (bill_ + .3, 'thud'), (bill_ + .4, 'error')]

def s3(c, D):       # two bottles, both full
    studio(0, '#d7eefb', '#bcd9ea'); small_, up, both, eq = c('और एक छोटी') - .08, c('दोनों ऊपर') - .08, c('दोनों सौ') - .08, c('पानी बराबर') - .08
    raju.play([(0, 0, X(x=0, y=-.6, lh='present', rh='hip', look=-.5, gaze=(-.8, -.1), brow=.6)), (small_, .3, X(rh='present', lh='hip', look=.5, gaze=(.8, -.1))), (up, .3, X(lh='present', rh='present', look=0, gaze=(0, 0), brow=.8)), (both, .3, X(lh='up', rh='up', mouth='grin', eye=1.15)), (eq, .3, X(lh='open', rh='chin', brow=1.1, mouth='o', gaze=(0, 0)))])
    def f(t):
        go(t, D, (-1, 0, 1.18, 6.0, 5.7), (eq, 0, 1.22, 5.6, 5.2)); raju.pose(t); L = ss(t, up, both + .1)
        for n, x, r, h, t0, nme in (('b1', -1.0, .40, 1.35, -.2, 'बड़ी'), ('b2', 1.0, .29, .85, small_, 'छोटी')):
            s = bounce_up(t, t0)
            if s < .01: continue
            bottle(n, (x, .1, 0), .02 + .98 * L, r, h, name=nme, s=s)
            if up < t < both + .1: line(n + 'pr', (x, .1, 3.1), (x, .1, .1 + h * L), .05, '#7cc4f5')
            a, b = at((x, .1, h + .62)); tag('100%', a, b, .095, WHT, GRN, pop(t, both + (.25 if n == 'b2' else 0)), k=n)
        think(t, c.end('पानी बराबर है क्या') + .1, .58); title('2 बोतल का टेस्ट', t, -.2, both, INK, YEL); title('दोनों 100% भरी!', t, both, eq, WHT, GRN); title('पानी बराबर है क्या?', t, eq, 1e9, WHT, BLU, .115)
    return f, [(0, 'pop'), (small_, 'pop'), (up, 'pour'), (both, 'ding'), (both + .25, 'ding'), (eq, 'boing'), (c.end('पानी बराबर है क्या') + .1, 'ticks')]

def s4(c, D):       # 3.0 and 2.4 units; the screen still says 100
    studio(0, '#e3f3ea', '#c8dccf'); studio(200, '#ffe0b8', '#e5bd88'); studio(400, '#dcebfa', '#c3d5e6'); two, ch, he = c('अब समझ') - .08, c('चार्ज कितना') - .08, c('और बैटरी की सेहत') - .05; n3, old, n24, pct, scr = c('तीन यूनिट') - .1, c('कुछ साल') - .08, c('दो दशमलव') - .08, c('मतलब पहले') - .08, c('फिर भी') - .08; n80, n100 = c('अस्सी') - .08, c('सौ दिखा') - .08
    raju.play([(0, 0, X(x=0, y=.55, lh='present', rh='hip', look=-.5, gaze=(-.8, -.1), brow=.6)), (old, .3, X(rh='present', lh='hip', look=.5, gaze=(.8, -.1))), (pct, .3, X(rh='up', lh='open', look=0, gaze=(0, 0), brow=1.1, mouth='o')), (scr, .02, X(x=199.15, y=-1.0, keep=True, rh='present', lh='hip', look=.3, gaze=(.7, .6), mouth='flat', brow=.4)), (n100, .3, X(rh='palm', lh='palm', shrug=.7, eye=1.3, brow=1.3, mouth='o', gaze=(0, 0), look=0)), (two, .02, X(x=400, y=-1.0, keep=True, shrug=0, rh='up', lh='hip', eye=1.1, brow=1, mouth='grin')), (ch, .3, X(lh='present', rh='hip', eye=1, gaze=(-.2, .8))), (he, .3, X(rh='present', lh='hip', gaze=(.2, .8)))])
    def f(t):
        i = go(t, D, (-1, 0, 1.30, 6.5, 6.2), (scr, 200.05, 1.50, 5.9, 5.4), (two, 400, 1.75, 5.9, 5.4)); raju.pose(t)
        if i == 0:
            battery('bn', (-1.02, .0, .05), 1.0, 1.0 * bounce_up(t, -.3), t); s = bounce_up(t, old)
            if s > .01: battery('bo', (.86, .0, .05), 1.0, .84 * s, t, 1, col=OLD_)
            tag('3 यूनिट', -.30, .33, .098, WHT, GRN, pop(t, n3) * pulse(t, n3 + .1)); tag('2.4 यूनिट', .29, .33, .098, WHT, ORG, pop(t, n24) * pulse(t, n24 + .1)); title('नई बैटरी', t, -.2, old, WHT, GRN); title('कुछ साल बाद...', t, old, pct, WHT, ORG); title('2.4 ÷ 3 = 80%', t, n80, 1e9, INK, YEL, .125); title('कितनी बची?', t, pct, n80, k='q'); memo('काल्पनिक उदाहरण, एक जैसा टेस्ट', t, .3)
        elif i == 2:
            title('ये 2 अलग सवाल हैं!', t, two, 1e9, INK, YEL, .11); sheet('sq', t, two + .1, [('चार्ज:', 0, .185, .10, BLU, ch), ('अभी कितना भरा है?', 0, .075, .095, INK, ch), ('सेहत:', 0, -.065, .10, ORG, he), ('कितना भर सकता है?', 0, -.175, .095, INK, he)], .42, 1.02, .52)
        else: battery('bo', (200.45, .5, .80), .8, 1.2, t, 1, col=OLD_); screen_('sc', (200.45, -.2, 1.02), .88 * (1 + .06 * math.sin(max(0, t - n100) * 9) * (t < n100 + 1))); title('स्क्रीन: फिर भी 100%!', t, scr, two, WHT, RED, .11); tag('असल में बची: 80%', .0, .66, .085, INK, YEL, pop(t, n100))
    return f, [(0, 'pop'), (n3, 'ding'), (old, 'whoosh'), (n24, 'pop'), (n80, 'ding'), (scr, 'whoosh'), (n100, 'beep'), (n100 + .3, 'boing'), (two, 'idea'), (ch, 'pop'), (he, 'pop')]

def s5(c, D):       # the paper and the workshop
    studio(0, '#fdf0d5', '#e9d3a6'); studio(200, '#dcebfa', '#c3d5e6'); studio(400, '#ffd9cf', '#e8b0a0'); rng, no_ = c('सिर्फ़ रेंज') - .08, c('तय मत') - .15; yr, km, cap, srv, rep, cost = c('कितने साल') - .08, c('कितने किलोमीटर') - .08, c('और बैटरी की') - .08, c('अधिकृत') - .08, c('जाँच रिपोर्ट') - .08, c('और लिखित') - .05
    raju.play([(0, 0, X(x=0, y=-1.0, lh='hip', rh='up', gaze=(0, .9), nod=-.1, brow=.8, mouth='grin')), (yr, .25, X(rh='point', lh='hip')), (km, .3, X(lh='up', rh='hip')), (cap, .3, X(rh='chin', lh='hip', mouth='flat', brow=1.1)), (rng, .02, X(x=400, y=-1.0, keep=True, rh='present', lh='hip', gaze=(.3, .9), nod=0, brow=.3, mouth='flat')), (no_, .3, X(rh='palm', lh='palm', lean=.08, gaze=(0, 0), brow=1.1, eye=1.15, mouth='o')), (srv, .02, X(x=199.25, y=-1.0, keep=True, lean=0, eye=1, rh='open', lh='hip', look=.4, gaze=(.9, 0), nod=0, mouth='smile', brow=.7)), (rep, .3, X(rh='point', brow=1))])
    mech.play([(0, 0, X(x=200.72, y=-.9, lh='rest', rh='hip', look=-.4, gaze=(-.8, 0), mouth='grin')), (rep, .3, X(lh=(-.06, .42, -.10), brow=.8))])
    def f(t):
        i = go(t, D, (-1, 0, 1.75, 5.9, 5.5), (rng, 400, 1.75, 5.6, 5.0), (srv, 200, 1.45, 5.7, 5.3)); raju.pose(t)
        if i == 1: screen_('sr', (400, .5, 3.0), 1.05 * bounce_up(t, rng), 'कम', 'रेंज'); title('सिर्फ़ रेंज देखकर?', t, rng, no_, k='q'); title('फ़ैसला मत करो!', t, no_, 1e9, WHT, RED, .125)
        elif i == 0: sheet('sh', t, -.2, [('1. कितने साल?', 0, .10, .11, INK, yr), ('2. कितने किलोमीटर?', 0, -.04, .10, INK, km), ('3. क्षमता घटे तो शर्त?', 0, -.18, .10, RED, cap)], .40, 1.02, .56, top=('आपकी वारंटी का कागज़', BLU)); title('ये 3 लाइनें पढ़ो!', t, -.2, 1e9, INK, YEL, .12)
        else:
            mech.pose(t); s = bounce_up(t, rep); p = mech.L + V((-.08, -.10, -.02))
            if s > .01: board('rp', p, .60, .68, [('जाँच', 0, .0, .14, INK, 'c'), ('रिपोर्ट', 0, -.19, .14, INK, 'c')], s, top=('सर्विस', GRN))
            title('सर्विस सेंटर से माँगो', t, srv, 1e9, WHT, BLU, .105); tag('जाँच रिपोर्ट', 0, .62, .10, WHT, GRN, pop(t, rep)); tag('लिखित खर्च', 0, .42, .10, WHT, ORG, pop(t, cost))
    return f, [(0, 'paper'), (yr, 'pop'), (km, 'pop'), (cap, 'boing'), (rng, 'whoosh'), (no_, 'error'), (srv, 'whoosh'), (rep, 'paper'), (cost, 'pop')]

def s6(c, D):       # what a pack of ₹60,000 does to the savings, twice
    road(0); studio(200, '#fff0d6', '#e6cfa6'); studio(400, '#e0f5e4', '#bfe0c6'); r15, q40, a60, pk, zero, but, n60, n90, same, l30, no, both = c('डेढ़ रुपये') - .08, c('चालीस हज़ार') - .08, c('साठ हज़ार रुपये') - .06, c('साठ हज़ार का') - .08, c('बराबर हो') - .1, c('लेकिन अगर') - .08, c('साठ हज़ार किलोमीटर') - .08, c('बचत नब्बे') - .06, c('उसी कीमत') - .08, c('तो तीस') - .08, c('कोई भी') - .08, c('ये दोनों') - .08; jeb = c('अगर इसी') - .08
    raju.play([(0, 0, X(**RIDE)), (a60, .02, X(x=200, y=-1.0, z=0, yaw=0, keep=True, crouch=0, lean=0, look=0, lh='up', rh='up', eye=1.2, brow=1.2)), (jeb, .3, X(lh='hip', rh='chin', eye=1, brow=.4, mouth='flat', gaze=(0, .7))), (pk, .3, X(lh='cheek', rh='cheek', eye=1.35, brow=1.2, mouth='o')), (zero, .3, X(lh='open', rh='open', shrug=.7, mouth='sad', worry=.9, eye=1, gaze=(0, 0))), (but, .02, X(**{**RIDE, 'keep': True, 'shrug': 0})), (n90, .02, X(x=400, y=-1.0, z=0, yaw=0, keep=True, crouch=0, lean=0, look=0, lh='up', rh='up', eye=1.2, brow=1.2)), (same, .3, X(lh='hip', rh='present', eye=1, brow=.5, gaze=(0, .7))), (l30, .25, X(lh='up', rh='fist', brow=1.2, eye=1.15, gaze=(0, 0))), (both, .3, X(lh='open', rh='open', brow=.5, eye=1, mouth='smile')), (no, .3, X(lh='palm', rh='palm', lean=.08, brow=.9, mouth='flat'))])
    def f(t):
        i = go(t, D, (-1, .05, 1.42, 6.2, 5.8), (a60, 200, 1.75, 5.9, 5.5), (but, .05, 1.42, 6.0, 5.6), (n90, 400, 1.75, 5.9, 5.5), (no, 400, 1.68, 4.9, 4.4)); 
        if i in (0, 2):
            d = 7.5 * t; moving(0, d); scooter('sc', (0, -.5, .03 + .008 * math.sin(t * 30)), SCO, 1.15, dist=d, batt=.8); raju.pose(t); helmet(raju); u = ss(t, .2, q40 + .5) if i == 0 else ss(t, but, n60 + .8); km = 40000 * u if i == 0 else 40000 + 20000 * u; tag(f'{inr(max(1000, round(km / 2000) * 2000))[1:]} किमी', 0, .60, .115, '#ffe066', '#16302a', 1, 9, k='km')
            if t > r15 and i == 0:
                for k in range(5): a = ((t - r15) * .9 + k / 5) % 1; coin(f'cn{k}', (-.5 - 1.0 * a, -.9, 1.0 + 1.6 * a), (PI / 2, t * 5 + k, 0), .13)
            title('पेट्रोल बनाम बिजली', t, -.2, r15, INK, YEL, .11); title('हर किमी ₹1.50 बचत', t, r15, q40, WHT, GRN, .11); title('कितने रुपये बचे?', t, q40, a60, k='q'); think(t, c.end('में कितने हुए') + .05, .365) if i == 0 else None; title('और चल गई तो?', t, but, n90, WHT, BLU, .125); memo('₹1.50: सिर्फ़ उदाहरण', t, r15, q40, .45)
        elif i == 1: raju.pose(t); sheet('sh', t, a60, [('40,000 × ₹1.50 = ₹60,000', 0, .15, .10, GRN, a60), ('नया पैक − ₹60,000', 0, .01, .10, RED, pk), ('बचा: ₹0', 0, -.145, .14, INK, zero)], .395, 1.02, .50); title('बचत ₹60,000!', t, a60, pk, WHT, GRN, .13); title('सारी बचत साफ़!', t, pk, but, WHT, RED, .125); memo('उदाहरण; खरीद और बाकी खर्च अलग', t, a60 + .2)
        else:
            raju.pose(t); title('बचत ₹90,000!', t, n90, l30, WHT, GRN, .13); title('दोनों सिर्फ़ उदाहरण!', t, both, no, INK, YEL, .11); title('₹30,000 जेब में!', t, l30, both, WHT, GRN, .12); title('कोई तय तारीख नहीं!', t, no, 1e9, WHT, BLU, .115)
            sheet('s2', t, n90, [('60,000 × ₹1.50 = ₹90,000', 0, .15, .10, GRN, n90), ('नया पैक − ₹60,000', 0, .01, .10, RED, same), ('बचे: ₹30,000', 0, -.145, .13, GRN, l30)], .395, 1.02, .50, no); memo('उदाहरण; खरीद और बाकी खर्च अलग', t, n90 + .2)
            if no > t > l30: confetti('cf', (400, .2, 1.4), t, l30, 30, 1.8)
            if t > no: tag('जाँच से तय होगा,\nकिलोमीटर से नहीं', 0, .47, .088, INK, YEL, pop(t, no + .9))
    return f, [(0, 'motor'), (r15, 'coin'), (q40, 'boing'), (c.end('में कितने हुए') + .05, 'ticks'), (a60, 'cash'), (pk, 'error'), (zero, 'sad'), (but, 'motor'), (n60, 'ticks'), (n90, 'cash'), (same, 'error'), (l30, 'tada'), (both, 'pop'), (no, 'whoosh'), (no + .9, 'pop')]

def s7(c, D):       # it starts, the friend's message, and the question for the comments
    street(0); room(200); studio(400, '#ffd45e', '#e0a92f'); msg, wrote, said, wall, you, chk = c('दोस्त का') - .08, c('बैटरी बदली') - .08, c('मैंने कहा') - .08, c('दीवार') - .08, c('आपका स्कूटर') - .08, c('कभी बैटरी') - .08
    raju.play([(0, 0, X(x=-.95, y=-3.0, lh='up', rh='up', mouth='grin', brow=1.1, look=.3, gaze=(.8, -.2), eye=1.15)), (msg, .3, X(lh='hip', rh=(.24, .42, .10), look=.3, gaze=(.7, .2), eye=1, mouth='smile')), (said, .02, X(x=199.35, y=-.7, keep=True, lh='hip', rh='up', look=.3, gaze=(.6, .5), mouth='grin', brow=1)), (you, .02, X(x=400, y=-1.0, keep=True, rh='point', lh='hip', look=0, gaze=(0, 0), lean=.10, brow=.9, mouth='o')), (chk, .3, X(lh='brow', rh='hip', lean=.16, brow=1.2))])
    def f(t):
        i = go(t, D, (-1, 0, 1.50, 9.2, 8.8), (msg, 0, 1.50, 8.8, 8.3), (said, 200, 1.80, 5.4, 4.8), (you, 400, 1.68, 4.9, 4.4), (chk, 400, 1.62, 4.1, 3.6))
        if i < 2:
            scooter('sc', (.60, -2.7, .03 + .008 * math.sin(t * 40) * (t > .3)), SCO, 1.05, on_=int(t > .3)); raju.pose(t); title('चल पड़ा!', t, .3, msg, WHT, GRN, .15); title('दोस्त का मैसेज', t, msg, said, INK, YEL)
            if i == 1: slip('ph', .20, .335, bounce_up(t, msg), 'दोस्त', '#12805c', [('बैटरी', .08, .13, INK), ('बदली क्या?', -.08, .11, INK)] if t > wrote else [('. . .', 0, .13, GREY)])
        elif i == 2:
            raju.pose(t); clock('wc', (200.62, .98, 2.72), 7, 5 + (t - said) * 8, 1.5 * (1 + .10 * math.sin(max(0, t - wall) * 14) * (wall < t < wall + .7))); p = raju.R + V((0, -.06, .14)); put('aa', 'rod', '#e0a100', p, (0, .3, 0), (.075, .075, .24)); put('ab', 'rod', INK, p + V((.066, 0, .215)), (0, .3, 0), (.075, .075, .07)); title('हाँ, बदल दी!', t, said + .4, wall, WHT, GRN); title('दीवार की घड़ी की!', t, wall, 1e9, INK, YEL, .12)
        else: raju.pose(t); title('कितने किलोमीटर चला?', t, you, chk, WHT, BLU, .11); title('जाँच करवाई है?', t, chk, 1e9, WHT, RED, .125); tag('कमेंट में लिखो!', 0, .635, .095, INK, WHT, pop(t, you + .35) * (1 + .04 * math.sin(t * 7)))
    return f, [(0, 'motor'), (.3, 'ding'), (msg, 'beep'), (wrote, 'pop'), (said, 'whoosh'), (wall, 'boing'), (wall + .3, 'ticks'), (you, 'whoosh'), (chk, 'pop')]
SCENES = [s1, s2, s3, s4, s5, s6, s7]
