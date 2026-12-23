# SPDX-License-Identifier: GPL-3.0-or-later
"""E02 as a Short: the AC at 24 instead of 22 degrees, the party for ₹480 and the ₹192 that were really saved."""
import facts
from tall import *
memo.__defaults__ = (-9, 1e9, .672)      # below the large titles
F = facts.e02(); LEADS = {1: .05}; MOOD = {1: (.9, 1, .9, 1), 2: (.9, .7, .7, .6), 3: (.8, .7, .8, .7), 4: (.8, .6, .6, .6), 5: (.9, .7, .6, .8), 6: (.9, .7, .7, .7), 7: (.9, .9, .8, .8)}
def lime(t, n=26):
    """White lime comes down on Raju: 'चूना लगाना' is to be cheated."""
    for k in range(n): a = (t * 1.3 + k * .381) % 1.5; put(f'li{k}', 'ball', WHT, (-.42 + .60 * ((k * 7) % n) / n, -1.05 - .2 * (k % 3), 4.3 - 2.4 * a), sc=(.045 + .03 * (k % 3)) * (a < 1.0))
    s = ss(t, .1, .6); put('lh', 'dome', WHT, raju.head + raju.q @ V((0, .01, .10)), raju.q, (.30 * s, .30 * s, .20 * s)); [put(f'lr{g}', 'ball', WHT, raju.sh + V((g * .16, -.02, .04)), sc=(.12 * s, .10 * s, .05 * s)) for g in (-1, 1)]
def rain(t, ox, y=.1, k=9):
    for i in range(k): a = (t * .8 + i * .37) % 1.35; SAMOSA.put(f'rs{i}', (ox - 1.5 + 3.0 * ((i * 4) % k) / (k - 1), y, 4.4 - 3.4 * a), t * 4 + i, 1.7)

def s1(c, D):       # the hook, then the first call to subscribe
    studio(0, '#ff8a4a', '#d9622a'); studio(200, '#ffb443', '#e08a2a'); studio(400, '#7a5cc0', '#54408f'); studio(600, '#38b878', '#228a55'); studio(800, '#2f7de0', '#1f57a8'); party, half, less, you, sub_, cool, hot = c('चार सौ अस्सी') - .08, c('और असली') - .06, c('आधी से') - .06, c('कहीं आप') - .06, c('सब्सक्राइब दबाओ') - .06, c('एसी से') - .06, c('यहाँ से') - .06; tap = c('सब्सक्राइब दबाओ') + .5
    raju.play([(0, 0, X(x=0, y=-1.0, rh='up', lh='open', mouth='o', eye=1.45, brow=1.4)), (.9, .3, X(lh='cheek', worry=.7)), (party, .02, X(x=200, y=-1.0, keep=True, lh='up', rh=(.34, .30, .30), mouth='grin', eye=1.1, brow=1, worry=0))] + [(party + .3 + .3 * k, .28, X(crouch=.12 * (k % 2), tilt=.12 * (-1) ** k)) for k in range(8)] + [(half, .02, X(x=400, y=-1.0, keep=True, crouch=0, tilt=0, lh='cheek', rh='cheek', eye=1.4, brow=1.2, mouth='sad', worry=.9)), (you, .02, X(x=600, y=-1.0, keep=True, worry=0, rh='point', lh='hip', lean=.13, eye=1.1, brow=1.1, mouth='o')), (sub_, .02, X(x=800, y=-1.0, keep=True, lean=0, rh='point', lh='hip', gaze=(0, .8), mouth='grin', eye=1, brow=1)), (cool, .3, X(rh='hug', lh='hug', shake=.6, gaze=(0, 0))), (hot, .3, X(rh='up', lh='up', shake=0, brow=1.2, eye=1.15))])
    def f(t):
        i = go(t, D, (-1, 0, 1.75, 5.3, 4.7), (party, 200, 1.75, 5.9, 5.4), (half, 400, 1.80, 5.7, 5.2), (you, 600, 1.60, 4.1, 3.5), (sub_, 800, 1.75, 5.9, 5.5)); raju.pose(t)
        if i == 0: lime(t); remote('re', raju.R + V((0, -.12, .10)), SOUTH, 1.35, '24'); burst(t, .02, WHT, 0, .1); title('रिमोट ने चूना लगाया!', t, -.2, party, WHT, RED, .115)
        elif i == 1: rain(t, 200); plate('pl', raju.R + V((.02, -.06, .06)), 9, 1.0); title('₹480 की पार्टी!', t, party, half, INK, YEL, .14); burst(t, party, WHT, 0, .1)
        elif i == 2:
            n = round(mix(15, 6, ss(t, less, less + .5)))      # the heap of coins shrinks to two fifths
            for k in range(n): coin(f'hc{k}', (399.25 + 1.5 * (k % 5) / 4, .3, 2.75 + .32 * (k // 5)), (PI / 2, 0, 0), .16)
            title('असली बचत?', t, half, less, INK, YEL, .135); title('आधी से भी कम!', t, less, you, WHT, RED, .135); burst(t, less, YEL, 0, .25)
        elif i == 3: title('आप भी यही गलती?', t, you, sub_, WHT, RED, .125); burst(t, you, WHT, 0, .1)
        else: channel(t, sub_, tap, .45); title('एसी: ठंडी हवा', t, cool, hot, WHT, BLU, .115); title('यहाँ: गरम हिसाब!', t, hot, 1e9, WHT, RED, .12)
    return f, [(.02, 'boing'), (.1, 'thud'), (party, 'tada'), (half, 'whoosh'), (less, 'sad'), (you, 'zap'), (sub_, 'whoosh'), (tap, 'click'), (tap + .1, 'ding'), (hot, 'pop')]

def s2(c, D):       # the bill, 6 % for a degree, and 12 % of the whole bill
    studio(0, '#ffe9c9', '#e6c79c'); studio(200, '#dcebfa', '#c3d5e6'); studio(400, '#ffe9c9', '#e6c79c'); one, six, two, twelve, mul, res, ok, bad = c('मैंने सुना') - .08, c('छह फ़ीसदी') - .06, c('दो डिग्री') - .06, c('बारह फ़ीसदी') - .06, c('चार हज़ार का') - .08, c('चार सौ अस्सी') - .06, c('गुणा तो') - .08, c('फिर गड़बड़') - .06; g = c.end('गड़बड़ कहाँ हुई') + .08
    raju.play([(0, 0, X(x=0, y=-1.0, lh='hip', rh='up', gaze=(0, .9), nod=-.1, brow=.8, mouth='grin')), (one, .02, X(x=200, y=-1.0, keep=True, rh=(.30, .36, .16), lh='hip', nod=0, gaze=(.3, .1), mouth='smile')), (six, .3, X(lh='up', brow=1.1, gaze=(0, 0))), (two, .3, X(lh='point')), (twelve, .3, X(lh='up', mouth='grin', eye=1.1)), (mul, .02, X(x=400, y=-1.0, keep=True, eye=1, rh='point', lh='hip', gaze=(0, .8))), (res, .3, X(rh='up', lh='up', gaze=(0, 0), eye=1.15)), (ok, .3, X(rh='open', lh='hip', eye=1, brow=.6, mouth='smile')), (bad, .3, X(rh='scratch', lh='chin', tilt=.12, worry=.7, mouth='wavy'))])
    def f(t):
        i = go(t, D, (-1, 0, 1.90, 5.9, 5.5), (one, 200, 1.75, 5.9, 5.4), (mul, 400, 1.75, 5.9, 5.5), (bad, 400, 1.75, 5.5, 5.0)); raju.pose(t)
        if i == 0: bill('bl', (0, .5, 3.15 + drop(t, -.05, 2.0, .35)), SOUTH, 1.95, int(F.bill)); title('मेरा बिजली बिल', t, -.2, one, WHT, BLU, .12); memo('₹4,000: सिर्फ़ उदाहरण', t, .3)
        elif i == 1:
            remote('re', raju.R + V((0, -.12, .12)), SOUTH, 1.5, '22' if t < six else '23' if t < two + .3 else '24'); title('AC का कमाल?', t, one, six, INK, YEL, .125); title('+1° = करीब 6% कम', t, six, two, WHT, GRN, .115); title('+2° = करीब 12% कम', t, two + .2, 1e9, WHT, GRN, .112)
            sheet('sh', t, one + .2, [('22° से 23°', 0, .12, .10, BLU, one + .4), ('करीब 6% बिजली कम', 0, .015, .085, INK, six), ('22° से 24°', 0, -.10, .10, BLU, two), ('करीब 12% बिजली कम', 0, -.205, .085, INK, twelve)], .385, 1.0, .56); memo('स्रोत: ऊर्जा मंत्रालय / BEE, 2018 (अनुमान)', t, one)
        else:
            sheet('s2', t, mul, [('₹4,000 का 12%', 0, .10, .115, INK, mul), ('= ₹480', 0, -.07, .17, GRN, res)], .455, 1.0, .42); title('मेरा हिसाब', t, mul, ok, INK, YEL, .125); title('गुणा तो सही है!', t, ok, bad, WHT, GRN, .12); title('गड़बड़ कहाँ है?', t, bad, 1e9, WHT, RED, .13); think(t, g, .165); burst(t, res, YEL, 0, .4) if i == 2 else None
            if t > ok: R.tick('ok', .40, .39, .06, pop(t, ok + .2, bad), 30, True)
    return f, [(.2, 'thud'), (one, 'whoosh'), (six, 'beep'), (two + .3, 'beep'), (twelve, 'ding'), (mul, 'whoosh'), (res, 'cash'), (ok + .2, 'ding'), (bad, 'boing'), (g, 'ticks')]

def s3(c, D):       # what else is in the bill, and what the remote changes
    studio(0, '#ffe0d6', '#e3b8a6'); fr, fa, la, forget, rem, only = c('फ्रिज भी') - .08, c('पंखे भी') - .08, c('और वो बत्ती') - .08, c('जिसे मैं') - .08, c('रिमोट से') - .08, c('सिर्फ़ एसी') - .08
    raju.play([(0, 0, X(x=0, y=-1.1, rh='point', lh='hip', gaze=(0, .9), brow=.9, mouth='o', nod=-.1)), (fa, .3, X(lh='point', rh='hip')), (forget, .3, X(rh='cheek', lh='open', worry=.8, nod=0, gaze=(0, 0), mouth='wavy')), (rem, .3, X(rh=(.30, .36, .26), lh='hip', worry=0, gaze=(0, .6), mouth='o', brow=1)), (only, .3, X(lh='cheek', eye=1.4, brow=1.3, gaze=(0, 0)))])
    P = [(-.92, 4.02), (.92, 4.02), (-.92, 2.62), (.92, 2.62)]; T0 = (fr, fa, la, only); N = ('फ्रिज', 'पंखे', 'बत्ती', 'AC')
    def f(t):
        go(t, D, (-1, 0, 2.05, 6.7, 6.4), (rem, 0, 2.05, 6.5, 6.1)); raju.pose(t); title('इस बिल में सब हैं!', t, -.2, rem, INK, YEL, .115); title('रिमोट से बदला सिर्फ़ AC!', t, rem, 1e9, WHT, RED, .10)
        for j, ((x, z), t0, n) in enumerate(zip(P, T0, N)):
            s = bounce_up(t, t0 if j < 3 else .25); lit = t > only and j == 3; dark = t > only and j < 3
            if s < .01: continue
            put(f'cb{j}', ('card', 1.72, 1.26, .12), INK, (x, 1.0, z), SOUTH, s); put(f'ca{j}', ('card', 1.62, 1.16, .10), '#c9f2d6' if lit else '#cfd5dd' if dark else '#fffaf0', (x, .95, z), SOUTH, s, False); y = .75
            if j == 0: fridge('g0', (x, y, z - .50), .50 * s)
            if j == 1: fan('g1', (x, y, z + .02), t, .55 * s, 1 if not dark else .8)
            if j == 2: lamp('g2', (x, y, z - .04), int(t < forget or t > rem or math.sin(t * 9) > 0), .74 * s)
            if j == 3: ac('g3', (x, y, z + .14), .72 * s, '24' if t > rem else None, .8 * (t > .3), t)
            a, b = at((x, .5, z - .47)); tag(n, a + (.10 if j == 0 else 0), b, .056, WHT, GRN if lit else INK, s); 
            if t > only: R.tick(f'k{j}', a + .125, b + .165, .055, pop(t, only + .12 * j), 25, j == 3)
        if t > rem - .1: remote('re', raju.R + V((0, -.12, .12)), SOUTH, 1.2, '24')
    return f, [(0, 'whoosh'), (fr, 'pop'), (fa, 'pop'), (la, 'pop'), (forget, 'boing'), (rem, 'beep'), (only, 'error'), (only + .36, 'ding')]

def s4(c, D):       # why 24 needs less electricity, and whose estimate the 6 % is
    plaza(0); studio(200, '#dcebfa', '#c3d5e6'); out, keep_, t24, less, bee, one, six = c('एसी कमरे') - .08, c('अब उसी') - .08, c('चौबीस डिग्री') - .08, c('कम काम') - .08, c('भारत के') - .06, c('एक डिग्री') - .08, c('छह फ़ीसदी') - .08; o = V((-.12, .9, 1.95))
    raju.play([(0, 0, X(x=.2, y=-1.6, lh='brow', rh='hip', worry=.6, gaze=(-.3, .8), mouth='wavy')), (out, .3, X(lh='hip', rh='present', worry=0, gaze=(.5, .7), mouth='o')), (keep_, .3, X(rh=(.30, .36, .16), lh='open', gaze=(0, .2))), (less, .3, X(lh='up', rh='up', mouth='grin', gaze=(0, 0), brow=1)), (bee, .02, X(x=200, y=-1.0, keep=True, rh='present', lh='hip', brow=.7, mouth='smile', gaze=(.2, .8))), (six, .3, X(rh='up', gaze=(0, 0), brow=1.1))])
    def f(t):
        i = go(t, D, (-1, .1, 2.05, 7.2, 6.9), (keep_, .1, 2.05, 6.9, 6.5), (bee, 200, 1.75, 5.9, 5.5)); raju.pose(t)
        if i < 2:
            q = ss(t, t24, less); w = (.95 - .5 * q) * ss(t, out, out + .4); h = 1 - .25 * q; static('bs', 'cube', '#c9a36a', (-.12, .9, .95), sc=(3.1, 2.1, 1.9)); roomlet('rm', o, 1.0, 2); ac('ra', o + V((.45, .80, 1.72)), .72, '24' if t > t24 else '22', w, t)
            flow('h1', [o + V((-2.25, -.2, 1.75)), o + V((-1.45, .02, 1.30)), o + V((-.55, -.1, .95))], t, '#ff7a3d', .55 * h, .30, .065)
            if w > .05: flow('w1', [o + V((.55, .45, 1.50)), o + V((1.35, .40, 1.45)), o + V((1.75, .15, 1.60)), o + V((1.95, -.45, 2.0))], t, RED, .8 * w, .34 / w, .065)
            title('गर्मी अंदर आ रही है', t, -.2, out, WHT, ORG, .11); title('AC गर्मी बाहर फेंकता है', t, out, keep_, WHT, BLU, .10); title('22° की जगह 24°?', t, keep_, less, INK, YEL, .125); title('AC को कम मेहनत!', t, less, 1e9, WHT, GRN, .12); memo('समझाने वाला चित्र', t, .3)
        else:
            sheet('sh', t, bee, [('AC की सेटिंग +1°', 0, .06, .10, BLU, one), ('करीब 6% बचत', 0, -.12, .14, GRN, six)], .36, 1.0, .54, top=('BEE का अनुमान', INK)); title('ये नंबर किसका है?', t, bee, 1e9, INK, YEL, .115); memo('स्रोत: ऊर्जा मंत्रालय / BEE, 2018', t, bee + .2)
    return f, [(0, 'whoosh'), (out, 'pour'), (t24, 'beep'), (less, 'ding'), (bee, 'whoosh'), (six, 'pop')]

def s5(c, D):       # the right sum: only the units of the AC
    studio(0, '#e3f3ea', '#c8dccf'); studio(200, '#ffe9c9', '#e6c79c'); studio(400, '#dcebfa', '#c3d5e6'); room(600); u200, p8, shr, s16, s12, n24, m8, r192, oh, sweet = c('दो सौ यूनिट') - .08, c('आठ रुपये') - .08, c('यानी चार हज़ार') - .08, c('सोलह सौ') - .08, c('अब दो सौ') - .08, c('चौबीस।') - .06, c('और चौबीस') - .06, c('एक सौ बानवे') - .06, c('अरे भाई') - .06, c('चटनी') - .08
    raju.play([(0, 0, X(x=0, y=-1.0, lh='hip', rh='present', gaze=(.2, .9), brow=.7, mouth='smile')), (p8, .3, X(rh='up', gaze=(0, 0))), (shr, .02, X(x=200, y=-1.0, keep=True, rh='point', lh='hip', gaze=(0, .9))), (s16, .3, X(rh='up', lh='open', gaze=(0, 0), brow=1)), (s12, .02, X(x=400, y=-1.0, keep=True, rh='chin', lh='hip', gaze=(0, .8), brow=.6, mouth='flat')), (n24, .3, X(rh='up', mouth='grin', gaze=(0, 0))), (r192, .2, X(rh='cheek', lh='cheek', eye=1.45, brow=1.4, mouth='o')), (oh, .02, X(x=600, y=-.6, keep=True, eye=1.1, rh='present', lh='cheek', worry=.9, mouth='sad', gaze=(.3, -.5))), (sweet, .3, X(rh='flail', lh='flail', eye=1.3, mouth='wavy', gaze=(0, 0)))])
    def f(t):
        i = go(t, D, (-1, 0, 1.75, 5.9, 5.5), (shr, 200, 1.90, 5.9, 5.5), (s12, 400, 1.75, 5.9, 5.4), (oh, 600, 1.55, 4.9, 4.4)); raju.pose(t)
        if i == 0: ac('ac', (0, .5, 3.35), 1.25, '22', .9, t); title('अब सिर्फ़ AC का हिसाब', t, -.2, u200, INK, YEL, .105); title(f'{int(roll(0, 200, t, u200, .8))} यूनिट महीना', t, u200, p8, WHT, BLU, .12, k='u'); title('₹8 प्रति यूनिट', t, p8, 1e9, WHT, GRN, .125); memo('200 यूनिट और ₹8: सिर्फ़ उदाहरण', t, .3)
        elif i == 1:
            bill('bl', (200, .5, 3.15), SOUTH, 1.95, int(F.bill)); u = ss(t, s16, s16 + .5); h = .64
            if u > .02: put('sh', 'cube', '#9be3b4', (200, .44, 2.33 + h * u / 2), sc=(1.12, .02, h * u), shadow=False); tag('AC: ₹1,600', 0, at((200, .4, 2.58))[1], .085, WHT, GRN, pop(t, s16 + .2))
            title('₹4,000 में AC कितना?', t, shr, s16, INK, YEL, .105); title('सिर्फ़ ₹1,600!', t, s16, 1e9, WHT, GRN, .14)
        elif i == 2: sheet('s2', t, s12, [('200 यूनिट का 12%', 0, .165, .09, INK, s12), ('= 24 यूनिट', 0, .055, .115, BLU, n24), ('24 × ₹8', 0, -.07, .10, INK, m8), ('= ₹192', 0, -.20, .155, GRN, r192)], .38, 1.0, .58); title('कितनी यूनिट बचीं?', t, s12, n24, k='q'); title('24 यूनिट!', t, n24, r192, WHT, BLU, .125); title('असली बचत ₹192!', t, r192, 1e9, WHT, RED, .125); burst(t, r192, YEL, 0, .4); memo('12% भी सिर्फ़ अनुमान है', t, s12 + .2)
        else:
            table(600, 0, -1.45, 2.4, .8, .80); plate('pl', (599.55, -1.5, .80), 9, 1.05); bowl('bo', (600.02, -1.62, .80), s=1.2); sweets('sw', (600.50, -1.45, .80), 1.0 * bounce_up(t, sweet)) if t > sweet else None
            title('₹480 का ऑर्डर...', t, oh, sweet, WHT, ORG, .12); title('मिठाई भी जोड़ दी!', t, sweet, 1e9, WHT, RED, .12); tag('बजट: ₹192', 0, .645, .085, INK, YEL, pop(t, oh + .5))
    return f, [(0, 'whoosh'), (u200, 'ticks'), (p8, 'coin'), (shr, 'paper'), (s16, 'ding'), (s12, 'whoosh'), (n24, 'pop'), (r192, 'error'), (oh, 'sad'), (sweet, 'boing')]

def s6(c, D):       # the neighbour's half, and two hours more
    plaza(0); studio(200, '#ffd9cf', '#e8b0a0'); u100, u12, r96, same, half, but, two = c('महीने में') - .08, c('बारह यूनिट') - .08, c('छियानवे') - .08, c('एक ही रिमोट') - .08, c('और बचत') - .06, c('और अगर') - .06, c('दो घंटे') - .08
    raju.play([(0, 0, X(x=0, y=-1.5, rh='present', lh='hip', gaze=(.6, .6), brow=.7, mouth='grin')), (same, .3, X(lh='present', rh='present', gaze=(0, 0))), (half, .3, X(lh='open', rh='open', shrug=.7, eye=1.3, brow=1.2, mouth='o')), (but, .02, X(x=200, y=-1.0, keep=True, shrug=0, rh='up', lh='hip', eye=1.1, brow=1)), (two, .3, X(rh='flail', lh='flail', mouth='wavy', eye=1.35, worry=.7))])
    def f(t):
        i = go(t, D, (-1, 0, 2.0, 6.9, 6.5), (but, 200, 1.75, 5.9, 5.4)); raju.pose(t)
        if i == 0:
            for j, (x, u, r, col, roof) in enumerate(((-.98, '200 यूनिट', '₹192', '#ffe1b0', '#d9683a'), (.98, '100 यूनिट', '₹96', '#cfe6fb', '#2470e0'))):
                hut(f'h{j}', (x, .9, 1.9), 1.75, col, roof); static(f'hb{j}', 'cube', '#a9c47f', (x, .9, .95), sc=(1.75, 1.3, 1.9)); ac(f'a{j}', (x + .12, .28, 3.0), .62, '24', .9 if j == 0 else .4, t); a, b = at((x, .3, 1.62))
                tag('मेरा घर' if j == 0 else 'पड़ोसी', a, .56, .066, WHT, INK, pop(t, -.1 if j == 0 else .3)); tag(u, a, b + .06, .066, WHT, BLU, pop(t, .5 if j == 0 else u100)); tag(r, a, b - .08, .105, WHT, GRN if j == 0 else ORG, pop(t, 1.0 if j == 0 else r96) * pulse(t, half))
            title('पड़ोसी के घर वही AC', t, -.2, u100, INK, YEL, .105); title('पर चलता है कम!', t, u100, r96, WHT, BLU, .125); title('बचत सिर्फ़ ₹96!', t, r96, same, WHT, ORG, .125); title('वही AC, वही सेटिंग', t, same, half, INK, YEL, .11); title('बचत आधी!', t, half, but, WHT, RED, .125); burst(t, half, YEL, 0, .3); memo('यूनिट सिर्फ़ उदाहरण हैं', t, .3)
        else:
            u = 2 * ss(t, two, two + 1.0); clock('ck', (200, .4, 3.35), 11 + u, (u % 1) * 60, 1.7); title('24° है, तो देर तक चलाऊँ?', t, but, two, INK, YEL, .095); title('+2 घंटे = हिसाब पलटा!', t, two, 1e9, WHT, RED, .10)
    return f, [(0, 'whoosh'), (u100, 'pop'), (r96, 'cash'), (same, 'beep'), (half, 'boing'), (but, 'whoosh'), (two, 'ticks'), (two + 1.0, 'error')]

def s7(c, D):       # the message has changed, and the question for the comments
    room(0); studio(400, '#ffd45e', '#e0a92f'); sam, mit, you, hrs = c('समोसे मेरी') - .06, c('मिठाई अगली') - .06, c('आप रात') - .08, c('और कितने') - .08
    raju.play([(0, 0, X(x=0, y=-.9, lh='hip', rh=(.24, .42, .10), gaze=(.4, .2), mouth='smile', brow=.6)), (sam, .3, X(lh='up', mouth='grin', brow=1)), (mit, .3, X(lh='palm', rh='palm', mouth='wavy', worry=.5, gaze=(0, 0))), (you, .02, X(x=400, y=-1.0, keep=True, worry=0, rh='point', lh='hip', lean=.10, brow=.9, mouth='o')), (hrs, .3, X(lh='brow', rh='hip', lean=.16, brow=1.2))])
    def f(t):
        i = go(t, D, (-1, 0, 1.75, 5.7, 5.2), (you, 400, 1.68, 4.9, 4.4), (hrs, 400, 1.62, 4.1, 3.6)); raju.pose(t)
        if i == 0: slip('ph', 0, .40, 1.02 * bounce_up(t, -.2), 'मोहल्ला ग्रुप', '#12805c', ([('समोसे', .13, .10, INK), ('मेरी तरफ़ से!', .02, .085, INK)] if t > sam else [('लिख रहा हूँ...', .05, .07, GREY)]) + ([('मिठाई', -.10, .10, RED), ('अगली बार!', -.21, .085, RED)] if t > mit else [])); title('नया मैसेज!', t, -.2, mit, INK, YEL, .125); title('मिठाई कैंसिल!', t, mit, you, WHT, RED, .135)
        else: title('AC कितने डिग्री पर?', t, you, hrs, WHT, BLU, .115); title('और कितने घंटे?', t, hrs, 1e9, WHT, RED, .125); tag('कमेंट में लिखो!', 0, .635, .095, INK, WHT, pop(t, you + .35) * (1 + .04 * math.sin(t * 7)))
    return f, [(0, 'beep'), (sam, 'pop'), (mit, 'boing'), (you, 'whoosh'), (hrs, 'pop')]
SCENES = [s1, s2, s3, s4, s5, s6, s7]
