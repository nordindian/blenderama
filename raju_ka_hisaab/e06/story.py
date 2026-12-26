# SPDX-License-Identifier: GPL-3.0-or-later
"""E06: what does a scooter battery cost, and does it have to be changed at all? Midnight panic, two bottles, the warranty paper."""
import facts
from props2 import *
F = facts.e06(); LEADS = {1: .4}; TAILS = {1: .5, 5: .5, 6: 1.2}; MOOD = {1: (.5, .5, .8, .7), 2: (.8, .6, .5, .3), 3: (.9, .5, .6, .3), 4: (.9, .4, .5, .3), 5: (.9, .8, .5, .3), 6: (.9, .9, .7, .6)}
SCO = '#2f8fd0'; dost = Friend('dost', '#e8703a', ('cap',)); mech = Friend('mech', '#2f7de0', ('cap', 'moustache'))
def s1(c, D):
    street(0); plaza(300); w, st, bill_, idea, bhai, all_ = c('मेरे स्कूटर') - .1, c('अब सुबह') - .1, c('साठ हज़ार') - .1, c('ये सवाल') - .1, c('भाई') - .1, c('वो सब') - .1
    raju.play([(0, 0, X(x=-1.9, y=-2.3, lh='hip', rh='rest', mouth='flat', look=.3, gaze=(.5, .4))), (w, .4, X(rh='cheek', lh='cheek', eye=1.4, brow=1.2, mouth='o', look=.4, gaze=(.9, -.2))), (st, .4, X(rh='present', lh='chin', eye=1, worry=.7, look=.6, gaze=(.9, -.2), mouth='wavy')), (bill_, .4, X(rh='open', lh='cheek', brow=1)), (idea, .02, X(x=299.0, y=-.9, keep=True, worry=.2, lh='rest', rh='hip', look=.5, gaze=(.9, 0), mouth='flat', brow=.3)), (all_, .4, X(lh='cheek', rh='cheek', worry=.8, mouth='wavy', eye=1.3))])
    dost.play([(0, 0, X(x=301.0, y=-.9, lh='hip', rh='rest', look=-.5, gaze=(-.8, 0))), (bhai, .4, X(lh='present', rh='hip', mouth='o', brow=.6)), (all_, .4, X(lh='point', rh='present', mouth='grin'))])
    def f(t):
        i = shots(t, D, (-1, (-.2, -10.4, 2.1), (-.2, 0, 1.75), (-.2, -9.9, 2.05), (-.2, 0, 1.75)), (w, (-1.0, -7.4, 1.9), (-.9, 0, 1.42), (-.9, -7.0, 1.85), (-.8, 0, 1.44)), (st, (-.2, -8.6, 1.9), (-.2, 0, 1.50), (-.2, -8.1, 1.85), (-.1, 0, 1.50)), (idea, (300, -6.2, 1.9), (300, 0, 1.36), (300, -5.7, 1.85), (300, 0, 1.38)))
        if i < 3:
            scooter('sc', (.95, -2.5, .03), SCO, 1.15); raju.pose(t); moon(1.58, .80, 1.1, 6); clock('ck', (-.30, -2.2, 2.30), 11.98 if t < .5 else 12, 0, .95) if i == 0 else None; night(.52)
            if i == 1: s = pop(t, w + .05); phone('ph', (.12, -3.6, 1.55), SOUTH, 1.45 * s, [('आज की याद', .20, .060, INK, None), ('वारंटी की', .06, .080, RED, None), ('आखिरी', -.07, .080, RED, None), ('तारीख', -.20, .080, RED, None)], 'रिमाइंडर', 0) if s else None
            if i == 0: tag('रात 12:00', -1.15, .80, .15, INK, YEL, pop(t, .3))
            if i == 2:
                s = pop(t, st + .15, bill_ + .1); bubble('bu', .30, .62, .95, .50, s); (hudpumpkin(.10, .60, .75 * s), tag('कद्दू?!', .50, .62, .10, WHT, ORG, s)) if s else None; tag('₹60,000 का बिल?', .2, .72, .17, WHT, RED, pop(t, bill_ + .15))
        else:
            raju.pose(t); dost.pose(t); s = pop(t, bhai + .5)
            if s: battery('bt', (300, .5, .05), .30 + .5 * ss(t, all_, D), 1.0 * s, t, face='', col=ORG); wallet('wa', (299.0, -.4, 2.15), (0, 0, 0), 1.3 * s)
            if t > all_:
                for k in range(6): u = cl((t - all_ - .1 - .28 * k) / .9); coin(f'cn{k}', V((299.0, -.42, 2.2)).lerp(V((300, .4, 1.75)), u) + V((0, 0, .5 * math.sin(PI * u))), s=.12) if 0 < u < 1 else None
            tag('सारी बचत बैटरी में?', 0, .82, .15, INK, YEL, pop(t, all_ + .1))
    return f, [(0., 'night'), (.35, 'bell'), (w, 'beep'), (w + .3, 'beep'), (st + .2, 'boing'), (bill_ + .1, 'error'), (idea, 'whoosh'), (all_, 'cash'), (all_ + .6, 'coin')]
def at_w(x, y, d=3.0): k = R.K * d; return R.cam_mat @ V((x * k, y * k, -d))

def s2(c, D):
    studio(0, '#dcebfa', '#c3d5e6'); studio(200, '#fdf0d5', '#e9d3a6'); m, k_, sv, q, say, sixty, but = c('कीमत मॉडल') + .25, c('क्षमता') - .1, c('सर्विस') - .1, c('आपके स्कूटर') - .1, c('इसलिए मैंने') - .1, c('साठ हज़ार') - .1, c('मगर पहले') - .1
    raju.play([(0, 0, X(x=-1.5, y=-.8, rh='present', lh='hip', look=.4, gaze=(.8, 0), brow=.5)), (q, .4, X(rh='point', brow=.8)), (say, .02, X(x=199.0, y=-.9, keep=True, rh='open', lh='hip', look=.5, gaze=(.8, 0), mouth='smile')), (sixty, .4, X(rh='up', brow=.8)), (but, .4, X(rh='palm', lh='open', look=.3, gaze=(.5, 0), brow=1.1, mouth='o', lean=.05))])
    dost.play([(0, 0, X(x=201.2, y=-.9, lh='hip', rh='rest', look=-.5, gaze=(-.8, 0))), (sixty, .4, X(lh='up', mouth='grin')), (but, .4, X(lh='scratch', worry=.5, mouth='flat', brow=.6))])
    def f(t):
        i = shots(t, D, (-1, (0, -6.6, 1.8), (.1, 0, 1.12), (0, -6.0, 1.75), (.15, 0, 1.14)), (q, (.3, -5.8, 1.8), (.3, 0, 1.22), (.3, -5.4, 1.75), (.3, 0, 1.24)), (say, (200.1, -5.8, 1.85), (200.1, 0, 1.36), (200.1, -5.2, 1.8), (200.1, 0, 1.38)))
        raju.pose(t)
        if i < 2:
            scooter('sc', (.75, .3, 0), SCO, 1.25, batt=.8)
            if i == 0: tag('पूरे पैक की कीमत किस पर?', 0, .84, .13, INK, YEL, pop(t, .3, m)); [tag(a, -1.1 + 1.0 * j, .84, .125, WHT, col, pop(t, t0)) for j, (a, t0, col) in enumerate((('मॉडल', m, BLU), ('क्षमता (kWh)', k_, GRN), ('सर्विस की शर्तें', sv, ORG)))]
            else: s = pop(t, q + .5); board('qb', (1.45, -.9, 1.62), 1.25, 1.15, [('पैक: ₹ ____', 0, .12, .15, INK, 'c'), ('मज़दूरी: ₹ ____', 0, -.13, .15, INK, 'c'), ('टैक्स: ₹ ____', 0, -.38, .15, INK, 'c')], s or .001, top=('लिखित कोटेशन', BLU)); 
        else:
            dost.pose(t); s = pop(t, sixty)
            if s: board('sx', (200.1, .3, 1.72), 1.6, .85, [('₹60,000', 0, .10, .29, RED, 'c'), ('सिर्फ़ मान लिया', 0, -.24, .15, GREY, 'c')], s)
            tag('पूरा पैक बदलना भी है क्या?', 0, .84, .15, WHT, BLU, pop(t, but + .2))
    return f, [(.3, 'pop'), (m, 'pop'), (k_, 'pop'), (sv, 'pop'), (q + .5, 'paper'), (say, 'whoosh'), (sixty, 'stamp'), (but + .2, 'boing')]

def s3(c, D):
    studio(0, '#d7eefb', '#bcd9ea'); studio(200, '#e3f3ea', '#c8dccf'); mean, big, small_, up, both, eq, new, old, pct, scr, two = c('क्या इसका') - .1, c('एक बड़ी') - .1, c('और एक छोटी') - .1, c('दोनों ऊपर') - .1, c('दोनों सौ') - .1, c('पानी बराबर') - .1, c('मान लीजिए नई') - .1, c('कुछ साल') - .1, c('मतलब पहले') - .1, c('फिर भी चार्ज') - .1, c('अब समझ') - .1
    raju.play([(0, 0, X(x=0, y=-.8, rh='present', lh='hip', look=.4, gaze=(.7, .3), mouth='grin', brow=.6)), (mean, .4, X(rh='chin', look=0, gaze=(0, 0), mouth='flat', brow=.8)), (big, .4, X(lh='present', rh='rest', look=-.5, gaze=(-.8, -.1), brow=.5)), (small_, .4, X(rh='present', look=.5, gaze=(.8, -.1))), (up, .4, X(lh='present', rh='present', look=0, gaze=(0, 0))), (both, .4, X(lh='up', rh='up', mouth='grin')), (eq, .4, X(lh='open', rh='chin', look=.1, brow=1, mouth='o')), (new, .02, X(x=200, y=-.8, keep=True, lh='present', rh='hip', look=-.5, gaze=(-.8, 0), brow=.5, mouth='smile')), (old, .4, X(rh='present', lh='hip', look=.5, gaze=(.8, 0))), (pct, .4, X(rh='up', brow=.9)), (scr, .4, X(rh='open', lh='open', look=0, gaze=(0, 0), brow=.8)), (two, .4, X(lh='present', rh='present', mouth='grin'))])
    def f(t):
        i = shots(t, D, (-1, (0, -6.4, 1.9), (0, 0, 1.32), (0, -5.9, 1.85), (0, 0, 1.34)), (big, (0, -6.8, 1.8), (0, 0, 1.24), (0, -6.2, 1.75), (0, 0, 1.24)), (new, (200, -7.0, 1.9), (200, 0, 1.36), (200, -6.5, 1.85), (200, 0, 1.36)), (two, (200, -6.4, 1.85), (200, 0, 1.36), (200, -5.9, 1.8), (200, 0, 1.38)))
        raju.pose(t)
        if i == 0:
            s = pop(t, .1); put('scr', ('card', 1.5, .95, .10), INK, (1.55, .2, 1.45), SOUTH, s or .001); put('scs', ('card', 1.38, .83, .07), '#16302a', (1.55, .16, 1.45), SOUTH, s or .001); text3('sct', '100%', '#7dffb0', (1.55, .12, 1.53), size=.42 * (s or .001)); text3('scu', 'स्कूटर की स्क्रीन', '#cfeadd', (1.55, .12, 1.17), size=.12 * (s or .001)); scooter('sc', (-1.75, .5, 0), SCO, 1.05); tag('यानी नई जैसी?', 0, .84, .15, INK, YEL, pop(t, mean + .1))
        elif i == 1:
            for n, x, r, h, t0, nme in (('b1', -1.55, .42, 1.25, big, 'बड़ी'), ('b2', 1.55, .32, .86, small_, 'छोटी')):
                s = pop(t, t0)
                if not s: continue
                L = ss(t, up, up + 1.0); bottle(n, (x, .2, 0), .02 + .98 * L, r, h, name=nme, s=s)
                if up < t < up + 1.0: line(n + 'pr', (x, .2, 2.6), (x, .2, .1 + h * L), .05, '#7cc4f5')
                tag('100%', x * .72, .62 if n == 'b1' else .36, .16, WHT, GRN, pop(t, both + (.0 if n == 'b1' else .3)), k=n)
            tag('पानी बराबर है क्या?', 0, .84, .15, INK, YEL, pop(t, eq)); countdown(t, eq + .75, 1.2, 0, -.72)
        else:
            sa, sb = pop(t, new + .5), pop(t, old + .2)
            if sa: battery('bn', (198.2, .2, .05), 1.0 if t < scr else 1, 1.15 * sa, t); tag('नई: 3.0 यूनिट', -1.0, .84 if i == 2 else .84, .135, WHT, GRN, pop(t, c('तीन यूनिट') - .2, two))
            if sb:
                battery('bo', (201.8, .2, .05), 1.0, 1.15 * .86 * sb, t, .8, col='#7fb58a'); tag('अब: 2.4 यूनिट', 1.0, .84, .135, WHT, ORG, pop(t, c('दो दशमलव') - .1, two))
            tag('2.4 ÷ 3 = 80% क्षमता', 0, -.80, .15, INK, YEL, pop(t, c('अस्सी') - .1, scr)); tag('स्क्रीन: फिर भी 100%', 0, -.80, .15, '#7dffb0', '#16302a', pop(t, scr + .4, two)); tag('चार्ज: अभी कितना भरा?', -.80, .84, .115, WHT, BLU, pop(t, c('चार्ज कितना') - .1)); tag('सेहत: कितना भर सकता है?', .82, .84, .115, WHT, ORG, pop(t, c('सेहत कैसी') - .2)); note('एक जैसे टेस्ट का काल्पनिक उदाहरण', t, new, two)
    return f, [(.1, 'beep'), (mean + .1, 'pop'), (big, 'pop'), (small_, 'pop'), (up, 'pour'), (both, 'ding'), (both + .3, 'ding'), (eq, 'boing'), (new, 'whoosh'), (old + .2, 'pop'), (c('अस्सी') - .1, 'ding'), (scr + .4, 'beep'), (two, 'idea')]

def s4(c, D):
    studio(0, '#fdf0d5', '#e9d3a6'); studio(200, '#e6e4fa', '#c9c6e6'); studio(400, '#dcebfa', '#c3d5e6'); yr, km, cap, plan, lim, hlth, first, rng, srv, ask, why, cov, tax = c('कितने साल') - .1, c('कितने किलोमीटर') - .1, c('और बैटरी की') - .1, c('मिसाल के') - .1, c('इसकी सीमा') - .1, c('इसमें बैटरी') - .1, c('पहले देखिए') - .1, c('सिर्फ़ रेंज') - .1, c('अधिकृत') - .1, c('पूछिए') - .1, c('पूरे पैक की') - .1, c('वारंटी क्या') - .1, c('और टैक्स') - .1
    raju.play([(0, 0, X(x=-1.5, y=-.8, rh='present', lh='hip', look=.5, gaze=(.8, .1), brow=.6)), (cap, .4, X(rh='point', brow=.9)), (plan, .02, X(x=198.4, y=-.8, keep=True, rh='present', look=.5, gaze=(.8, .1), brow=.5)), (hlth, .4, X(rh='up')), (first, .4, X(rh='palm', lh='open', look=0, gaze=(0, 0), lean=.05, brow=.9)), (rng, .02, X(x=398.8, y=-.9, keep=True, lean=0, rh='palm', lh='hip', look=.2, gaze=(.3, 0), brow=.2, mouth='flat')), (srv, .4, X(rh='present', look=.5, gaze=(.9, 0), mouth='smile', brow=.6)), (ask, .4, X(rh='point', lh='hip', brow=.9))])
    mech.play([(0, 0, X(x=401.6, y=-.9, lh='rest', rh='rest', look=-.4, gaze=(-.8, 0))), (srv + .3, .4, X(lh=(-.18, .42, -.05), rh='hip', mouth='grin')), (ask, .4, X(look=-.5, brow=.7, mouth='smile'))])
    def f(t):
        i = shots(t, D, (-1, (.1, -5.6, 1.9), (.15, 0, 1.42), (.1, -5.1, 1.85), (.2, 0, 1.44)), (plan, (200.1, -5.8, 1.9), (200.2, 0, 1.42), (200.1, -5.3, 1.85), (200.25, 0, 1.44)), (rng, (400.2, -6.0, 1.85), (400.2, 0, 1.36), (400.2, -5.5, 1.8), (400.2, 0, 1.38)))
        raju.pose(t)
        if i == 0:
            u = ss(t, .1, .7); board('wp', (1.0, .1, 1.50), 2.3, max(.35, 1.75 * u), [('कितने साल?', -.72, .32, .19 * pop(t, yr), INK, 'l'), ('कितने किलोमीटर?', -.72, -.05, .19 * pop(t, km), INK, 'l'), ('क्षमता घटे तो शर्त?', -.72, -.42, .19 * pop(t, cap + .2), INK, 'l')], 1, top=('आपकी वारंटी का कागज़', BLU))
            for j, t0 in enumerate((yr, km, cap + .2)): s = pop(t, t0); put(f'ck{j}', ('card', .20, .20, .03), YEL, (1.0 - .90, .05, 1.82 - .37 * j), SOUTH, s) if s else None
        elif i == 1:
            s = pop(t, plan + .1); s and board('ec', (201.0, .1, 1.48), 2.25, 1.95, [('Eight70', 0, .54, .30, PURP, 'c'), ('अलग से लिया जाने वाला प्लान', 0, .26, .13 * pop(t, c('एक अलग') - .1), INK, 'c'), ('8 साल या 80,000 किमी', 0, -.02, .185 * pop(t, c('अस्सी हज़ार') - .1), BLU, 'c'), ('जो पहले पूरा हो', 0, -.25, .13 * pop(t, c('जो भी') - .1), GREY, 'c'), ('सेहत 70% से नीचे:', 0, -.50, .16 * pop(t, c('सत्तर') - .2), INK, 'c'), ('शर्तों के मुताबिक बदलाव', 0, -.74, .14 * pop(t, c('शर्तों के') - .1), INK, 'c')], s, top=('एक उदाहरण: Ather', PURP))
            tag('आपके स्कूटर पर ये प्लान है?', 0, .86, .14, INK, YEL, pop(t, first + .1)); source('Ather Energy, वारंटी FAQ (दिसंबर 2026 में देखा)', t, plan + .4)
        else:
            mech.pose(t); 
            if i == 2 and t < srv + .2: tag('सिर्फ़ रेंज से फ़ैसला नहीं', 0, .84, .14, WHT, RED, pop(t, rng + .1, srv))
            s = pop(t, srv + .5)
            if s: p = mech.L + V((-.10, -.10, -.22)); board('rp', p, .62, .78, [('जाँच', 0, .02, .13, INK, 'c'), ('रिपोर्ट', 0, -.16, .13, INK, 'c')], s, top=('सर्विस', GRN))
            tag('जाँच रिपोर्ट + लिखित खर्च', 0, .84, .14, WHT, GRN, pop(t, c('जाँच रिपोर्ट') - .1, ask)); [tag(a, 0, .85 - .215 * j, .105, WHT, col, pop(t, t0)) for j, (a, t0, col) in enumerate((('पूरा पैक ही क्यों?', why, BLU), ('वारंटी क्या कवर करेगी?', cov, PURP), ('टैक्स और मज़दूरी शामिल?', tax, ORG)))]
    return f, [(.1, 'paper'), (yr, 'pop'), (km, 'pop'), (cap + .2, 'pop'), (plan, 'card'), (lim, 'pop'), (c('सत्तर'), 'ding'), (first + .1, 'boing'), (rng, 'whoosh'), (srv + .5, 'paper'), (why, 'pop'), (cov, 'pop'), (tax, 'pop')]

def s5(c, D):
    studio(0, '#fff0d6', '#e6cfa6'); q40, a60, pk, zero, but, n90, same, l30, both, no, oth = c('चालीस हज़ार') - .1, c('साठ हज़ार रुपये') - .1, c('अगर इसी') - .1, c('तो अभी तक') - .1, c('लेकिन अगर') - .1, c('बचत नब्बे') - .1, c('उसी कीमत') - .1, c('तो तीस') - .1, c('ये दोनों') - .1, c('कोई भी') - .1, c('खरीद और') - .1
    raju.play([(0, 0, X(x=0, y=-.8, lh='open', rh='open', brow=.5)), (q40, .4, X(lh='present', rh='chin', look=-.3, gaze=(-.6, .4), brow=.9)), (a60, .4, X(rh='up', mouth='grin', look=-.4)), (pk, .4, X(rh='hip', lh='present', mouth='flat', worry=.5)), (zero, .4, X(lh='cheek', rh='open', mouth='sad', worry=.8)), (but, .4, X(rh='present', lh='hip', worry=0, look=.5, gaze=(.8, .2), brow=.9, mouth='smile')), (n90, .4, X(rh='up', mouth='grin')), (l30, .4, X(lh='up', brow=1)), (both, .4, X(lh='open', rh='open', look=0, gaze=(0, 0), brow=.4, mouth='smile')), (no, .4, X(lh='palm', rh='palm', brow=.7))])
    def f(t):
        i = shots(t, D, (-1, (0, -7.2, 1.95), (0, 0, 1.44), (0, -6.8, 1.9), (0, 0, 1.46)), (both, (0, -6.4, 1.9), (0, 0, 1.46), (0, -6.0, 1.85), (0, 0, 1.46)))
        raju.pose(t); s1_, s2_ = pop(t, q40 - .2), pop(t, but)
        if s1_: board('l', (-2.02, .2, 1.52), 1.95, 2.05, [('40,000 किमी × ₹1.50', 0, .48, .165, INK, 'c'), ('= ₹60,000', 0, .20, .23 * pop(t, a60), GRN, 'c'), ('नया पैक − ₹60,000', 0, -.18, .165 * pop(t, c('साठ हज़ार का') - .1), RED, 'c'), ('बचा: ₹0', 0, -.62, .29 * pop(t, c('बराबर हो') - .1), INK, 'c')], s1_, top=('बदलना पड़ा', RED))
        if s2_: board('r', (2.02, .2, 1.52), 1.95, 2.05, [('60,000 किमी × ₹1.50', 0, .48, .165 * pop(t, c('साठ हज़ार किलोमीटर') - .1), INK, 'c'), ('= ₹90,000', 0, .20, .23 * pop(t, n90), GRN, 'c'), ('नया पैक − ₹60,000', 0, -.18, .165 * pop(t, same), RED, 'c'), ('बचा: ₹30,000', 0, -.62, .235 * pop(t, l30), GRN, 'c')], s2_, top=('और चला, फिर बदला', GRN))
        tag('मान लिया: बिजली पर हर किमी ₹1.50 की बचत', 0, .86, .115, INK, YEL, pop(t, .3, both)); countdown(t, c.end('कितने हुए') + .05, .85, 0, -.72); tag('सिर्फ़ उदाहरण', 0, .86, .15, WHT, ORG, pop(t, both, no)); tag('कोई तय तारीख नहीं', 0, .86, .15, WHT, BLU, pop(t, no + .1, oth)); tag('खरीद और बाकी खर्च अलग', 0, .86, .135, WHT, INK, pop(t, oth))
    return f, [(.3, 'pop'), (q40 - .2, 'card'), (a60, 'cash'), (c('साठ हज़ार का'), 'error'), (zero, 'slip'), (but, 'card'), (n90, 'cash'), (same, 'error'), (l30, 'ding'), (both, 'pop'), (no + .1, 'pop'), (oth, 'pop')]

def s6(c, D):
    street(0); room(200); msg, wrote, said, you, chk = c('दोस्त का') - .1, c('लिखा था') - .1, c('मैंने कहा') - .1, c('आपका स्कूटर') - .1, c('कभी बैटरी') - .1; go = D - 1.75
    raju.play([(0, 0, X(x=-1.15, y=-3.0, lh='up', rh='up', mouth='grin', brow=.9, look=.4, gaze=(.8, -.2))), (msg, .4, X(lh='hip', rh=(.20, .40, -.05), look=.2, gaze=(.5, -.5), mouth='smile')), (said, .02, X(x=199.6, y=-.6, keep=True, lh='hip', rh='up', look=.3, gaze=(.6, .5), mouth='grin', brow=1)),
               (you, .02, X(x=-1.0, y=-3.3, keep=True, lh=(.02, .40, -.12), rh=(-.02, .40, -.12), look=0, gaze=(0, 0), brow=.6, mouth='smile')), (you + 1.0, .5, X(lh=(.20, .12, .44), rh=(.20, .12, .44))), (you + 1.7, .35, X(lh=(.02, .24, .02), rh=(-.02, .24, .02))), (chk, .35, X(lh='hip', rh='open', brow=.9)), (go - .55, .5, X(x=.86, y=-3.02, z=.29, yaw=PI / 2 - .001, crouch=.95, lean=.14, look=-.7, lh=lambda t: V((1.62 + ride(t), -3.42, 1.24)), rh=lambda t: V((1.62 + ride(t), -2.62, 1.24)), mouth='grin'))])
    def ride(t): u = max(0., t - go); return 1.6 * u * u
    def f(t):
        i = shots(t, D, (-1, (0, -9.0, 1.9), (0, 0, 1.45), (0, -8.5, 1.85), (0, 0, 1.45)), (msg, (-.45, -7.0, 1.8), (-.45, 0, 1.40), (-.45, -6.6, 1.8), (-.45, 0, 1.42)), (said, (200.3, -5.4, 1.85), (200.3, 0, 1.62), (200.3, -4.9, 1.8), (200.3, 0, 1.66)), (you, (0, -8.4, 1.8), (0, 0, 1.36), (.2, -8.0, 1.8), (.2, 0, 1.36)))
        if i != 2:
            d = ride(t) if i == 3 else 0; raju.ox = d; scooter('sc', (.98 + d, -3.0, .03), SCO, 1.15, on_=1 if t > .5 else 0, dist=d); raju.pose(t); skysun(t, 1.35, .72, .30) if i == 0 else None; tag('चल पड़ा!', .55, .80, .16, WHT, GRN, pop(t, .5, msg))
            if i == 1:
                s = pop(t, msg + .1); phone('ph', (.50, -4.0, 1.60), SOUTH, 1.25 * (s or .001), [('बैटरी', .14, .085, INK, None), ('बदली क्या?', .02, .072, INK, None)] if t > wrote else [], 'दोस्त', 0)
            if i == 3:
                p0 = (raju.L + raju.R) / 2; u = ss(t, you + 1.0, you + 1.5); helmet(raju, u, start=p0 + V((0, -.05, .02)) if u < .02 or t < you + 1.0 else V((-1.0, -3.72, 1.30))); tag('आपका स्कूटर कितने किमी चला है?', 0, .84, .135, WHT, BLU, pop(t, you + .1, chk)); tag('कभी बैटरी की जाँच करवाई?', 0, .84, .14, INK, YEL, pop(t, chk)); tag('हेलमेट: पक्का!', -1.05, .52, .10, WHT, GRN, pop(t, you + 1.9, go - .6))
        else:
            raju.ox = 0; raju.pose(t); clock('wc', (201.15, .98, 2.25), 7, 5 + (t - said) * 8, 1.35); p = raju.R + V((.0, -.06, .12)); put('aa', 'rod', '#e0a100', p, (0, .3, 0), (.05, .05, .17)); put('ab', 'rod', INK, p + V((.045, 0, .15)), (0, .3, 0), (.05, .05, .05)); tag('हाँ! दीवार की घड़ी की', -.62, .86, .15, INK, YEL, pop(t, c('हाँ') - .05))
    return f, [(.5, 'motor'), (.6, 'ding'), (msg + .1, 'beep'), (wrote, 'pop'), (said, 'whoosh'), (c('दीवार'), 'boing'), (c('दीवार') + .5, 'ticks'), (you + 1.7, 'click'), (chk, 'pop'), (go, 'motor')]

def thumb(c, D):
    studio(0, '#ffd1c7', '#e59c8a'); raju.play([(0, 0, X(x=-1.25, y=-1.3, lh='cheek', rh='cheek', look=.3, gaze=(.7, 0), eye=1.45, brow=1.3, worry=.6, mouth='wavy'))])
    def f(t):
        CUTS[:] = [-1]; camera((0, -5.2, 1.7), (0, 0, 1.36)); raju.pose(0); scooter('sc', (.95, .2, 0), SCO, 1.25, batt=.25); q = Quaternion((0, 1, 0), .12) @ SOUTH; put('st', ('card', 1.75, .50, .06), RED, (.95, -.9, .55), q, 1); put('st2', ('card', 1.64, .40, .04), '#ffffff', (.95, -.93, .55), q, 1); text3('st3', 'वारंटी ख़त्म?', RED, (.95, -.96, .55), q, .26); tag('₹60,000 अभी देने हैं?', 0, .80, .235, WHT, RED)
    return f, []
SCENES = [s1, s2, s3, s4, s5, s6]
