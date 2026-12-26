# SPDX-License-Identifier: GPL-3.0-or-later
"""E08: 11 at night, solar 0 W, no battery, and the fan turns. The grid, and what the meter writes down."""
import facts
from props2 import *
F = facts.e08(); LEADS = {1: .3}; TAILS = {1: .7, 2: .4, 6: 1.2}; MOOD = {1: (.4, .4, .7, .6), 2: (.6, .5, .5, .4), 3: (.9, .6, .5, .3), 4: (.4, .5, .5, .3), 5: (.8, .6, .5, .3), 6: (.8, .7, .7, .5)}
DAY, DUSK = '#9fd8f7', '#23356e'
def s1(c, D):
    room(0); app, no, fan_, bill_, who = c('ऐप में') - .1, c('घर में बैटरी') - .1, c('फिर भी ऊपर') - .1, c('और महीने') - .1, c('ये पंखा') - .1
    raju.play([(0, 0, X(x=-.9, y=-.9, look=.1, gaze=(.2, .9), brow=.7, lh='hip', rh='rest', mouth='flat')), (app, .4, X(rh=(.22, .38, -.02), look=.3, gaze=(.6, -.2), brow=.9, mouth='o')), (no, .4, X(lh='open', shrug=.5)), (fan_, .4, X(rh='point', lh='hip', shrug=0, look=.1, gaze=(.2, 1), brow=1.2, eye=1.3)), (bill_, .4, X(rh='present', look=.5, gaze=(.8, .2), eye=1, brow=.6, mouth='smile')), (who, .4, X(rh='chin', lh='hip', look=0, gaze=(0, 0), brow=1.1, mouth='o', lean=.06))])
    def f(t):
        i = shots(t, D, (-1, (.1, -6.6, 1.5), (.1, 0, 1.72), (.1, -6.1, 1.5), (.1, 0, 1.76)), (app, (.1, -5.0, 1.75), (.1, 0, 1.50), (.1, -4.7, 1.75), (.1, 0, 1.50)), (fan_, (-.1, -5.8, 1.35), (0, 0, 1.86), (-.1, -5.3, 1.35), (0, 0, 1.90)), (bill_, (.1, -5.6, 1.7), (.1, 0, 1.56), (.1, -5.1, 1.7), (.1, 0, 1.60)), (who, (-.1, -6.0, 1.35), (0, 0, 1.80), (-.1, -5.5, 1.35), (0, 0, 1.84)))
        window(t, 1.55); fan('fn', (0, -.3, 3.02), t, 1.15, 1.); raju.pose(t); night(.36); tag('रात 11:00', -1.18, .82, .15, INK, YEL, pop(t, .3, app))
        if i == 1: s = pop(t, app + .1); phone('ph', (.62, -1.9, 1.52), SOUTH, 1.5 * (s or .001), [('11:00 PM', .20, .055, GREY, None), ('सोलर', .11, .06, INK, None), ('0 W', -.02, .13, RED, None)] + ([('बैटरी: नहीं', -.17, .055, WHT, INK)] if t > no else []), 'सोलर ऐप', 0)
        tag('फिर भी चल रहा है!', 0, -.74, .15, WHT, GRN, pop(t, fan_ + .4, bill_)); s = pop(t, bill_ + .1, who + .1); s and board('bl', (.75, -1.2, 1.62), 1.30, 1.05, [('रात की यूनिट', 0, .04, .16, INK, 'c'), ('कट गई!', 0, -.24, .21, GRN, 'c')], s, top=('महीने का हिसाब', BLU)); tag('किसकी बिजली से?', 0, .84, .19, INK, YEL, pop(t, who + .2))
    return f, [(0, 'night'), (app + .1, 'beep'), (no, 'pop'), (fan_, 'whoosh'), (bill_ + .1, 'paper'), (who + .2, 'boing')]

def s2(c, D):
    plaza(0); plaza(200); yes, weak, cld, dep, back = c('सही बात') - .1, c('लेकिन हमारे') - .1, c('बादल वाले') - .1, c('कितनी बिजली') - .1, c('चलिए') - .1
    raju.play([(0, 0, X(x=-1.5, y=-1.2, rh='up', lh='hip', look=.4, gaze=(.7, .8), mouth='grin', brow=.9)), (c('चाँदनी भी'), .4, X(rh='point', mouth='o')), (yes, .4, X(rh='open', nod=.12, mouth='smile')), (weak, .4, X(rh='palm', nod=0, look=.4, gaze=(.7, .2), brow=.5, mouth='flat')), (c('बिजली नहीं'), .4, X(rh='open', lh='open', shrug=.5)), (cld, .02, X(x=198.5, y=-1.2, keep=True, shrug=0, rh='present', lh='hip', look=.4, gaze=(.8, .5), mouth='smile', brow=.6)), (dep, .4, X(rh='chin', brow=.8)), (back, .4, X(rh=lambda t: V((199.25 + .16 * math.cos(-t * 9), -1.62, 1.42 + .16 * math.sin(-t * 9))), mouth='grin', brow=.9))])
    def f(t):
        i = shots(t, D, (-1, (0, -6.8, 1.6), (0, 0, 1.62), (0, -6.4, 1.6), (0, 0, 1.64)), (weak, (0, -6.6, 1.8), (0, 0, 1.52), (0, -6.1, 1.75), (0, 0, 1.52)), (cld, (200, -6.8, 1.8), (200, 0, 1.56), (200, -6.3, 1.75), (200, 0, 1.56)))
        raju.pose(t)
        if i < 2:
            night(.46); roofpanel('rp', (.75, .2, .95 if i else .85), 1.25, 0)
            hud('mo', 'ball', '#fff3c4', .95, .50 if i == 0 else .60, V((1, 1, .06)) * (.30 if i == 0 else .20), layer=6); ex, ey, k = .95, .50 if i == 0 else .60, 1. if i == 0 else .67
            for g in (-1, 1): hud(f'me{g}', 'ball', INK, ex + g * .085 * k, ey + .05 * k, V((.025, .036 if (t % 2.6) > .12 else .005, .01)) * k, layer=8); hud(f'mc{g}', 'ball', '#ffd58a', ex + g * .15 * k, ey - .05 * k, .035 * k, layer=8)
            hud('mm', 'ball', INK, ex, ey - .08 * k, V((.055, .012 + (.022 * abs(math.sin(t * 11)) if c('चाँदनी भी') < t < yes else 0), .01)) * k, layer=8)
            tag('चाँदनी = सूरज की ही रोशनी', -.55, .84, .115, INK, YEL, pop(t, c('चाँदनी भी') + .1, weak)); tag('सही बात!', -.30, .46, .12, WHT, GRN, pop(t, yes, weak))
            if i == 1: tag('आम पैनल, चाँदनी में', -.62, .84, .115, WHT, INK, pop(t, weak + .3)); tag('लगभग 0', .42, -.62, .20, WHT, RED, pop(t, c('कमज़ोर') - .1)); s = pop(t, c('बिजली नहीं') - .2); tag('पंखे लायक बिजली नहीं', .42, -.86, .10, INK, WHT, s)
        else:
            u = ss(t, back + .4, D); w = .5 + .28 * math.sin((t - cld) * 1.7); roofpanel('rp', (200.65, .2, .95), 1.25, 1); skysun(t, 1.25, .66, .34)
            for j, (dx, dy, r) in enumerate(((-.18, 0, .13), (0, .05, .17), (.18, 0, .14), (.05, -.05, .13))): hud(f'cl{j}', 'ball', '#e4eaf1', 1.05 + dx + .10 * math.sin(t * .8) + 1.2 * u, .55 + dy, V((r, r * .8, .05)), layer=12)
            for j in range(5): a, z = .12 + j * .27, (t * .8 + j * .21) % 1; put(f'ry{j}', 'ball', '#ffe680', (200 + a - .05 + .3 * (1 - z), .0, 1.30 + 1.1 * (1 - z)), sc=.04 + .02 * w, shadow=False)
            tag('बादल में: बिखरी हुई धूप', -.55, .84, .115, WHT, BLU, pop(t, c('आसमान में'), dep)); k = pop(t, dep, back); tag('कितनी बिजली? रोशनी पर निर्भर', -.45, .84, .105, INK, YEL, k)

            if t > back: clock('ck', (201.0, -1.6, 1.75), 12, -60 * 13 * (1 - u), 1.2 * pop(t, back + .05)); tag('वापस दोपहर में', -.35, .84, .15, WHT, INK, pop(t, back + .2))
    return f, [(.05, 'night'), (c('चाँदनी भी'), 'pop'), (yes, 'ding'), (weak, 'slide'), (c('कमज़ोर'), 'error'), (cld, 'whoosh'), (dep, 'pop'), (back + .1, 'rise'), (back + .6, 'ticks')]

def s3(c, D):
    street(400); studio(0, DAY, '#a9cf7a'); studio(200, '#e3f3ea', '#c8dccf'); got, used, rest, mt, ex, store = c('दिन भर') - .1, c('जब धूप') - .1, c('बाकी छह') - .1, c('गेट के') - .1, c('इसे एक्सपोर्ट') - .1, c('उसके अंदर') - .1
    raju.play([(0, 0, X(x=-2.55, y=-1.1, rh='present', lh='hip', look=.5, gaze=(.8, .2), mouth='grin', brow=.7)), (got, .4, X(rh='up', gaze=(.8, .8))), (used, .4, X(rh='present', gaze=(.9, .1), mouth='smile')), (rest, .4, X(rh='point', brow=.9)), (mt, .02, X(x=.72, y=-1.1, keep=True, rh='present', look=.5, gaze=(.8, -.1))), (ex, .4, X(rh='up', brow=.8)), (store, .4, X(rh=(.42, .34, -.10), lh='chin', look=.6, gaze=(.9, -.1), brow=1.1, mouth='o', lean=.05))])
    def f(t):
        i = shots(t, D, (-1, (.3, -8.4, 2.1), (.3, 0, 1.62), (.3, -7.9, 2.05), (.3, 0, 1.62)), (mt, (1.5, -5.0, 1.75), (1.5, 0, 1.36), (1.5, -4.5, 1.7), (1.5, 0, 1.34)))
        n = int(round(10 * ss(t, got + .5, used - .3))); h = int(round(4 * ss(t, used + 1.0, rest - 1.2))); o = int(round(6 * ss(t, rest + .3, rest + 2.4))); home(t, 0, 1., 1, out_=t > rest, reg=(str(o), '0')); raju.pose(t)
        if i == 0: skysun(t, -1.42, .70, .55); [tag(a, x, .86, .125, WHT, col, pop(t, t0), k=a) for a, x, col, t0 in ((f'सोलर से: {n}', -.62, '#c98a00', got + .3), (f'घर में: {h}', .28, BLU, used + .6), (f'बाहर: {o}', 1.12, OUT, rest + .1))]; note('यूनिट, एक दिन का उदाहरण', t, got)
        else: tag('एक्सपोर्ट: बाहर 6', .0, .84, .16, WHT, OUT, pop(t, ex, store)); tag('मीटर = कॉपी, टंकी नहीं', 0, .84, .16, INK, YEL, pop(t, store + .1))
    return f, [(.1, 'pop'), (got + .3, 'rise'), (used + .6, 'pop'), (rest + .1, 'whoosh'), (mt, 'whoosh'), (mt + .8, 'tick'), (ex, 'stamp'), (store + .1, 'boing')]

def s4(c, D):
    studio(0, DUSK, '#2f4a55'); fan_, light, imp, w5, q, grid, day6, ans = c('पंखा चलाया') - .1, c('लाइट जलाई') - .1, c('पूरी रात') - .1, c('मीटर में ये') - .1, c('तो रात') - .1, c('ग्रिड से।') - .1, c('और दिन की') - .1, c('उसका जवाब') - .1
    raju.play([(0, 0, X(x=-2.55, y=-1.1, rh='open', lh='hip', look=.5, gaze=(.8, .7), mouth='flat', brow=.5)), (fan_, .4, X(rh='present', gaze=(.9, .3), mouth='smile')), (imp, .4, X(rh='point', gaze=(1, .2), brow=.8)), (w5, .02, X(x=.72, y=-1.1, keep=True, rh='present', look=.5, gaze=(.8, -.1))), (q, .02, X(x=-2.55, y=-1.1, keep=True, rh='chin', look=.4, gaze=(.6, .5), brow=1, mouth='o')), (grid - .05, .3, X(rh='up', mouth='grin', eye=1.2)), (day6, .4, X(rh='open', lh='open', look=0, gaze=(0, 0), eye=1, mouth='flat', shrug=.4))])
    def f(t):
        i = shots(t, D, (-1, (.3, -8.2, 2.1), (.3, 0, 1.62), (.3, -7.7, 2.05), (.3, 0, 1.62)), (w5, (1.5, -5.0, 1.75), (1.5, 0, 1.36), (1.5, -4.5, 1.7), (1.5, 0, 1.34)), (q, (.3, -8.2, 2.1), (.3, 0, 1.62), (.3, -7.6, 2.05), (.3, 0, 1.62)))
        n = int(round(5 * ss(t, imp + .4, w5 + .9))); home(t, 0, 0., t > light, in_=t > fan_, spin=1 if t > fan_ else 0, reg=('6', str(n))); raju.pose(t)
        if i != 1: hud('mo', 'ball', '#fff3c4', -1.40, .70, .13, layer=1)
        tag('सोलर: लगभग 0', -.05, .86, .15, WHT, GREY, pop(t, c('सोलर की') - .1, fan_)); tag(f'ग्रिड से घर: {n} यूनिट', .25, .86, .15, WHT, IN, pop(t, imp + .2, w5)); tag('इम्पोर्ट: अंदर 5', 0, .84, .16, WHT, IN, pop(t, w5 + 1.0, q)); tag('पंखे की बिजली कहाँ से?', .2, .86, .15, INK, YEL, pop(t, q, grid)); tag('ग्रिड से!', .2, .86, .22, WHT, GRN, pop(t, grid, day6)); tag('दिन की 6 यूनिट का क्या हुआ?', .2, .86, .14, INK, YEL, pop(t, day6, ans)); tag('जवाब: बिल में', .2, .86, .16, WHT, BLU, pop(t, ans)); note('एक रात का उदाहरण', t, fan_)
    return f, [(0, 'night'), (fan_, 'switch'), (light, 'click'), (imp + .2, 'pop'), (w5, 'whoosh'), (w5 + 1, 'stamp'), (q, 'pop'), (grid, 'ding'), (day6, 'boing'), (ans, 'paper')]

def s5(c, D):
    studio(0, '#fdf0d5', '#e9d3a6'); studio(200, '#dcebfa', '#c3d5e6'); one, six, eq, cr, money, no, rate, rule, fix, zero = c('एक यूनिट के') - .1, c('छह बाहर') - .1, c('पाँच का हिसाब') - .1, c('एक यूनिट का क्रेडिट') - .1, c('क्या इसका') - .1, c('ज़रूरी') - .1, c('किस दर') - .1, c('ये आपके') - .1, c('फ़िक्स्ड') - .1, c('इसलिए बिल') - .1
    raju.play([(0, 0, X(x=-1.95, y=-.9, rh='present', lh='hip', look=.5, gaze=(.8, .2), brow=.6)), (six, .4, X(rh='up', brow=.9)), (cr, .4, X(rh='point', mouth='grin', brow=.9)), (money, .02, X(x=198.7, y=-.9, keep=True, rh='present', lh='cheek', look=.5, gaze=(.8, .2), mouth='grin', eye=1.3)), (no, .4, X(rh='palm', lh='hip', eye=1, mouth='flat', brow=.4)), (rule, .4, X(rh='present', brow=.7, mouth='smile')), (zero, .4, X(rh='up', look=0, gaze=(0, 0), brow=.9))])
    def f(t):
        i = shots(t, D, (-1, (.1, -6.8, 1.9), (.1, 0, 1.46), (.1, -6.3, 1.85), (.1, 0, 1.46)), (money, (200.1, -6.0, 1.85), (200.1, 0, 1.44), (200.1, -5.5, 1.8), (200.1, 0, 1.44)), (no, (200.2, -6.6, 1.9), (200.2, 0, 1.46), (200.2, -6.1, 1.85), (200.2, 0, 1.46)))
        raju.pose(t)
        if i == 0:
            tag('इस उदाहरण में: 1 के बदले 1', .3, .86, .14, INK, YEL, pop(t, one, six)); note('काल्पनिक नेट मीटरिंग, एक ही हिसाब की अवधि', t, .5)
            for k in range(6):
                a, b = pop(t, .5 + .1 * k), pop(t, .9 + .1 * k) if k < 5 else 0; x = -.95 + .56 * k; g = ss(t, eq + .15 * k, eq + .15 * k + .4) if k < 5 else 0
                if a: token(f'o{k}', (x, .1, 2.02 - .22 * g), 1.35 * a * (1 - .25 * g), OUT if not g else '#b8c4cf', '1' if g < 1 else '0', WHT)
                if b: token(f'i{k}', (x, .1, 1.18 + .22 * g), 1.35 * b * (1 - .25 * g), IN if not g else '#b8c4cf', '1' if g < 1 else '0', WHT)
            tag('बाहर गईं 6', .3, .74 if t > six else .60, .115, WHT, OUT, pop(t, six, eq)); tag('वापस लीं 5', .3, -.52, .115, WHT, IN, pop(t, c('पाँच वापस') - .1, eq)); tag('5 का हिसाब बराबर', .1, .82, .15, WHT, INK, pop(t, eq + .1, cr)); tag('क्रेडिट: 1 यूनिट', .3, .82, .18, WHT, GRN, pop(t, cr + .1))
        elif i == 1: s = pop(t, money + .1); phone('ph', (200.75, -1.2, 1.55), SOUTH, 1.45 * (s or .001), [('कल सुबह', .17, .065, INK, None), ('पैसा आएगा', .06, .065, INK, None), ('???', -.10, .13, RED, None)], 'बैंक', 0); tag('यूनिट का क्रेडिट = नकद?', 0, .84, .145, INK, YEL, pop(t, money + .5))
        else:
            tag('ज़रूरी नहीं', .1, .86, .17, WHT, RED, pop(t, no, rule)); tag('आपके कनेक्शन के नियम', .1, .86, .15, WHT, BLU, pop(t, rule, fix)); s = pop(t, no + .3); board('rl', (200.95, .2, 1.44), 2.2, 1.80, [('यूनिट आगे जाएगी?', 0, .36, .17 * pop(t, c('बची यूनिट') - .1), INK, 'c'), ('या भुगतान होगा?', 0, .08, .17 * pop(t, c('या उसका') - .1), INK, 'c'), ('किस दर पर?', 0, -.20, .17 * pop(t, rate), INK, 'c'), ('+ फ़िक्स्ड चार्ज', 0, -.56, .19 * pop(t, fix + .1), RED, 'c')], s or .001, top=('नियम पढ़िए', BLU)); tag('0 यूनिट ≠ ₹0', .1, .86, .21, INK, YEL, pop(t, zero + .1))
    return f, [(.5, 'pop'), (.9, 'pop'), (six, 'pop'), (eq, 'pen'), (eq + .4, 'pen'), (cr + .1, 'ding'), (money, 'coin'), (no, 'error'), (rate, 'pop'), (fix + .1, 'thud'), (zero + .1, 'tada')]

def s6(c, D):
    studio(0, DUSK, '#2f4a55'); studio(200, DUSK, '#2f4a55'); room(400); can_, mine, rid, ran, day, cut_, you = c('तो रात में') - .1, c('मेरे घर') - .1, c('अब अगली') - .1, c('रात में सूरज') - .1, c('अगले दिन') - .1, c('लेकिन बिजली गई') - .1, c('आपको क्या') - .1
    raju.play([(0, 0, X(x=-1.9, y=-1.0, rh='present', lh='hip', look=.5, gaze=(.8, .2), brow=.6)), (can_, .4, X(rh='up', mouth='grin')), (mine, .02, X(x=198.6, y=-1.0, keep=True, rh='open', lh='open', shrug=.5, look=.3, gaze=(.6, 0), mouth='flat')), (rid, .02, X(x=399.3, y=-.9, keep=True, shrug=0, rh='up', lh='hip', look=0, gaze=(0, 0), brow=1, mouth='o')), (ran, .4, X(rh='point', look=.2, gaze=(.3, 1), mouth='smile')), (day, .4, X(rh='brow', look=.5, gaze=(.9, .4), mouth='grin')), (cut_, .3, X(rh='open', lh='open', look=.1, gaze=(.2, 1), eye=1.3, worry=.6, mouth='o')), (you, .4, X(rh='chin', lh='hip', look=0, gaze=(0, 0), eye=1, worry=0, brow=1.1, mouth='flat', lean=.06))])
    ang = lambda t: 11 * t if t < cut_ + .2 else 11 * (cut_ + .2) + 11 * 1.1 * (1 - math.exp(-(t - cut_ - .2) / 1.1))
    def f(t):
        i = shots(t, D, (-1, (.65, -8.4, 1.9), (.65, 0, 1.50), (.65, -7.9, 1.85), (.65, 0, 1.50)), (mine, (199.6, -5.6, 1.8), (199.6, 0, 1.44), (199.6, -5.2, 1.75), (199.6, 0, 1.44)), (rid, (400, -6.2, 1.5), (400, 0, 1.74), (400, -5.8, 1.5), (400, 0, 1.76)), (day, (400, -6.2, 1.5), (400, 0, 1.76), (400, -5.4, 1.5), (400, 0, 1.80)))
        raju.pose(t)
        if i == 0:
            fr = mix(.92, .62, ss(t, can_, mine)); battery('bt', (.25, .2, .05), fr, 1.05, t); roomlet('rm', (2.35, .5, 0), 1.0, 1); fan('f2', (2.1, .3, 2.06), t, .62, 1 if t > can_ else 0); line('bw', (.62, .0, .95), (.95, -.1, .95), .03, INK); flow('bf', [V((.62, -.1, .95)), V((1.35, -.5, .95)), V((1.95, -.3, 1.70))], t, GRN, 1., .25, .05) if t > can_ else None; tag('बैटरी + सही सिस्टम', .1, .86, .15, WHT, GRN, pop(t, c('वाली बैटरी') - .1)); tag('दूसरा घर', .95, .56, .10, INK, WHT, pop(t, .3))
        elif i == 1: s = pop(t, mine + .1); board('nb', (200.4, 0, 1.45), 1.3, 1.15, [('0', 0, -.12, .50, RED, 'c')], s or .001, top=('मेरी बैटरियाँ', INK))
        else:
            dn = i == 3 or t >= day; fan('fn', (400, -.3, 3.02), t, 1.15, 1., angle=ang(t)); window(t, 401.55) if not dn else (put('wn2', 'cube', '#f6f0e4', (401.55, .93, 1.95), sc=(1.12, .06, 1.02)), put('wk2', 'cube', '#8fd3fb', (401.55, .880, 1.95), sc=(.98, .05, .88)), put('su', 'rod', '#ffd23d', (401.72, .845, 2.10), FACE, (.20, .20, .02), False), [put(f'sr{j}', 'cube', '#ffd23d', V((401.72, .85, 2.10)) + V((.29 * math.cos(j * PI / 4 + t * .4), 0, .29 * math.sin(j * PI / 4 + t * .4))), Quaternion((0, 1, 0), -(j * PI / 4 + t * .4)), (.10, .01, .035), False) for j in range(8)])
            if not dn: night(.34)
            tag('अगली पहेली', 0, .84, .17, INK, YEL, pop(t, rid + .1, ran)); tag('सूरज नहीं: पंखा चालू', 0, -.76, .15, WHT, GRN, pop(t, ran + .2, day)); tag('कड़क धूप', 1.05, -.42, .13, INK, YEL, pop(t, day + .2)); tag('बिजली गई: पंखा बंद!', -.1, -.76, .16, WHT, RED, pop(t, cut_ + .6, you)); tag('गड़बड़ पैनल में, या कहीं और?', 0, -.76, .15, INK, YEL, pop(t, you + .2))
    return f, [(0, 'night'), (c('वाली बैटरी'), 'pop'), (can_, 'switch'), (mine + .1, 'boing'), (rid + .1, 'pop'), (ran + .2, 'ding'), (day, 'whoosh'), (cut_, 'click'), (cut_ + .2, 'slide'), (you + .2, 'boing')]

def thumb(c, D):
    studio(0, '#1d2c63', '#33457f'); raju.play([(0, 0, X(x=-1.35, y=-1.2, rh='point', lh='hip', look=.3, gaze=(.6, .9), eye=1.4, brow=1.3, mouth='o'))])
    def f(t):
        CUTS[:] = [-1]; camera((0, -5.2, 1.7), (0, 0, 1.36)); raju.pose(0); hud('mo', 'ball', '#fff3c4', 1.38, .10, .22, layer=1); fan('fn', (.25, .1, 1.95), .1, 1.0, 1); phone('ph', (.65, -.9, .88), SOUTH, 1.45, [('सोलर', .14, .075, INK, None), ('0 W', -.04, .17, RED, None)], '11:00 PM', 0); tag('रात में सोलर बिजली?', 0, .80, .25, INK, YEL)
    return f, []
SCENES = [s1, s2, s3, s4, s5, s6]
