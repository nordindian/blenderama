# SPDX-License-Identifier: GPL-3.0-or-later
"""E09 as a Short: 5 kW on the roof, blazing sun, and no light at home. One line on the quotation explains it."""
import facts
from tall import *
memo.__defaults__ = (-9, 1e9, .672)      # below the large titles
F = facts.e09(); LEADS = {1: .05}; MOOD = {1: (.9, 1, .9, 1), 2: (.8, .7, .7, .6), 3: (.8, .6, .6, .6), 4: (.6, .5, .6, .5), 5: (.9, .7, .6, .6), 6: (.8, .7, .6, .6), 7: (.8, .9, .8, .8)}
DAY = '#9fd8f7'; w1 = Friend('w1', '#f08a24', ('helmet',)); w2 = Friend('w2', '#f08a24', ('helmet', 'moustache')); ins = Friend('ins', '#1f9d6b', ('cap', 'moustache')); tech = Friend('tech', '#1f9d6b', ('helmet', 'glasses')); padosi = Friend('padosi', '#c2479a', ('bun',))
def sunny(t, x):
    """The window at noon."""
    put('wn2', 'cube', '#f6f0e4', (x, .93, 1.95), sc=(1.12, .06, 1.02)); put('wk2', 'cube', '#8fd3fb', (x, .880, 1.95), sc=(.98, .05, .88)); c_ = V((x + .02, .845, 1.98)); put('su', 'rod', '#ffd23d', c_, FACE, (.20, .20, .02), False); [put(f'sr{j}', 'cube', '#ffd23d', c_ + V((.29 * math.cos(j * PI / 4 + t * .4), 0, .29 * math.sin(j * PI / 4 + t * .4))), Quaternion((0, 1, 0), -(j * PI / 4 + t * .4)), (.10, .01, .035), False) for j in range(8)]
def paper(n, x, z, s, t, glow=0., big=1.):
    """The quotation, with the line nobody read."""
    board(n, (x, .2, z), 2.2, 1.75, [('5 kW', 0, .17, .56 * big, BLU, 'c')], s or .001, top=('सोलर कोटेशन (काल्पनिक)', INK))
    if s: glow and put(n + 'g', ('card', 2.02, .50, .05), YEL, (x, .10, z - .56 * s), SOUTH, s * glow); text3(n + 's', 'ऑन ग्रिड, बिना बैकअप', RED if glow else GREY, (x, .02, z - .56 * s), size=(.125 + .07 * glow) * s)

def s1(c, D):       # the hook, then the first call to subscribe
    plaza(0); studio(200, '#ff8a4a', '#d9622a'); room(400); studio(600, '#e23d3d', '#b32a2a'); studio(800, '#38b878', '#228a55'); hot, dark, stop, sw, cheat, sub_, btn = c('सिर पर आग') - .06, c('और घर में') - .06, c('पंखा बंद') - .06, c('राजू पसीना') - .06, c('इंस्टॉलर ने') - .06, c('सब्सक्राइब अभी') - .06, c('इस चैनल') - .06; tap = c('सब्सक्राइब अभी') + .55
    ang = lambda t: 9 * 1.2 * (1 - math.exp(-max(0, t - dark + .3) / 1.2))
    raju.play([(0, 0, X(x=-.45, y=-1.2, rh='present', lh='hip', look=.4, gaze=(.8, .1), mouth='grin', brow=.9)), (hot, .02, X(x=200, y=-1.0, keep=True, rh='brow', lh='open', look=0, gaze=(0, .9), eye=1.3, mouth='o', brow=1.1)), (dark, .02, X(x=400, y=-1.0, keep=True, rh='open', lh='open', gaze=(0, .9), eye=1.45, mouth='o', brow=1.3)), (sw, .25, X(rh='cheek', lh='cheek', worry=.9, mouth='wavy', gaze=(0, 0))), (cheat, .02, X(x=599.4, y=-1.0, keep=True, worry=0, rh='point', lh='hip', look=.5, gaze=(.9, 0), brow=.2, mouth='flat', eye=1.1)), (sub_, .02, X(x=800, y=-1.0, keep=True, rh='point', lh='hip', look=0, gaze=(0, .8), mouth='grin', eye=1, brow=1)), (btn, .3, X(rh='up', lh='up', gaze=(0, 0), eye=1.15))])
    ins.play([(0, 0, X(x=600.65, y=-1.0, lh='palm', rh='palm', look=-.3, gaze=(-.8, .1), mouth='grin', brow=1, shrug=.4))])
    def f(t):
        i = go(t, D, (-1, 0, 1.70, 6.2, 5.8), (hot, 200, 1.75, 5.6, 5.1), (dark, 400, 1.92, 5.9, 5.4), (cheat, 600, 1.72, 5.8, 5.4), (sub_, 800, 1.75, 5.9, 5.5)); raju.pose(t)
        if i == 0: roofpanel('rp', (.55, .4, 1.05), .92, 1); skysun(t, .36, .52, 1.0); title('छत पर 5 kW!', t, -.2, hot, WHT, BLU, .15)
        elif i == 1: raju.sweat(t); [hud(f'ry{j}', 'tri', YEL, .62 * math.cos(j * PI / 4 + t), .44 + .62 * math.sin(j * PI / 4 + t), .11, j * PI / 4 + t - PI / 2, 2) for j in range(8)]; hud('sn', 'ball', '#ffd23d', 0, .44, .24 * pulse(t, hot + .1, .2), layer=3); title('ऊपर से आग!', t, hot, dark, INK, YEL, .14)
        elif i == 2: fan('fn', (400, -.3, 3.02), t, 1.15, 1., angle=ang(t)); sunny(t, 401.25); raju.sweat(t, t > sw); title('घर में बत्ती गुल!', t, dark, stop, WHT, RED, .125); title('पंखा बंद!', t, stop, sw, WHT, RED, .16); title('राजू पसीना पसीना!', t, sw, cheat, WHT, ORG, .11)
        elif i == 3: ins.pose(t); title('चूना लगा दिया?!', t, cheat, sub_, INK, YEL, .13); burst(t, cheat, WHT, 0, .3)
        else: channel(t, sub_, tap, .45); title('यहाँ पावर कट नहीं!', t, btn, 1e9, INK, YEL, .11)
    return f, [(.02, 'ding'), (hot, 'whoosh'), (dark, 'click'), (dark + .1, 'stop'), (stop, 'error'), (sw, 'boing'), (cheat, 'zap'), (sub_, 'whoosh'), (tap, 'click'), (tap + .1, 'ding'), (btn, 'pop')]

def s2(c, D):       # the biggest number, and the line below it
    studio(0, '#fdf0d5', '#e9d3a6'); studio(200, '#ffd9cf', '#e8b0a0'); big, five, line_, mean = c('मैंने सबसे') - .06, c('पाँच किलोवॉट') - .06, c('ऑन ग्रिड') - .06, c('इस लाइन') - .06
    raju.play([(0, 0, X(x=0, y=-1.0, rh='present', lh='hip', gaze=(.1, .8), brow=.5, mouth='smile')), (big, .3, X(rh='up', mouth='grin', eye=1.2, brow=.9)), (line_, .3, X(rh='chin', lh='hip', mouth='o', eye=1.35, brow=1.3, gaze=(0, .7))), (mean, .02, X(x=200, y=-1.0, keep=True, rh='cheek', lh='cheek', worry=.8, mouth='wavy', eye=1.2, gaze=(0, 0)))])
    def f(t):
        i = go(t, D, (-1, 0, 1.85, 6.2, 5.8), (five, 0, 1.85, 5.8, 5.4), (mean, 200, 1.68, 4.9, 4.3)); raju.pose(t)
        if i < 2: paper('q', 0, 3.02, bounce_up(t, -.05), t, ss(t, line_, line_ + .2), pulse(t, five, .2)); title('इंस्टॉलर का कागज़', t, -.2, big, INK, YEL, .11); title('सबसे बड़ा नंबर पढ़ा!', t, big, line_, WHT, BLU, .10); title('नीचे वाली लाइन?!', t, line_, 1e9, WHT, RED, .115)
        else: title('अब समझ आया!', t, mean, 1e9, WHT, RED, .135); sheet('ln', t, mean + .15, [('ऑन ग्रिड,', 0, .07, .13, INK, mean + .15), ('बिना बैकअप', 0, -.08, .14, RED, mean + .35)], .48, .92, .38)
    return f, [(0, 'paper'), (big, 'pop'), (five, 'ding'), (line_, 'error'), (mean, 'whoosh'), (mean + .35, 'sad')]

def s3(c, D):       # the inverter keeps in step with the grid
    studio(0, '#e6e4fa', '#c9c6e6'); studio(200, '#ffd9cf', '#e8b0a0'); step, gone, stop = c('उसके साथ') - .06, c('ग्रिड की सप्लाई') - .06, c('तो इसने') - .06
    raju.play([(0, 0, X(x=0, y=-1.0, rh='present', lh='present', gaze=(0, .8), mouth='smile', brow=.6)), (step, .3, X(rh=lambda t: V((.42, -1.35, 1.40 + .16 * math.sin(t * 6))), lh=lambda t: V((-.42, -1.35, 1.40 - .16 * math.sin(t * 6))), mouth='grin', brow=.9, gaze=(0, 0))), (gone, .02, X(x=200, y=-1.0, keep=True, rh='open', lh='open', eye=1.35, mouth='o', brow=1.1, gaze=(0, .8))), (stop, .3, X(rh='cheek', lh='cheek', worry=.7, mouth='wavy', gaze=(0, .4)))])
    def f(t):
        i = go(t, D, (-1, 0, 1.80, 6.0, 5.5), (gone, 200, 1.80, 5.9, 5.4)); raju.pose(t); ga = 1 - ss(t, gone, gone + .15); ia = 1 - ss(t, stop + .1, stop + .5)
        for j, (y, col, nme, a, fg) in enumerate(((.555, BLU, 'ग्रिड', ga, WHT), (.285, YEL, 'इन्वर्टर', ia, INK))):
            card(f'cw{j}', 0, y, 1.02, .235, PAPER if i == 0 else '#dfe5ec', pop(t, -.2), 3, .04)
            for k in range(26): x = -.17 + .024 * k; hud(f'wv{j}{k}', 'ball', col if a > .3 else '#8b98a8', x, y + .080 * a * math.sin(k * .50 - t * 5), .0135, layer=9)
            T(nme, -.345, y, fit(nme, .085, .27), INK, 1, layer=9, k=f'n{j}')
        title('ग्रिड को देखता है', t, -.2, step, INK, YEL, .115); title('ताल से ताल!', t, step, gone, WHT, GRN, .14); title('ग्रिड गायब!', t, gone, stop, WHT, RED, .15); title('तो ये भी बंद!', t, stop, 1e9, WHT, RED, .14); memo('मेरे वाले सिस्टम में; समझाने का चित्र', t, .3, 1e9, .125)
    return f, [(0, 'motor'), (step, 'ding'), (gone, 'click'), (gone + .1, 'stop'), (stop + .3, 'error')]

def s4(c, D):       # why: people work on the line
    plaza(0); studio(200, '#e0f5e4', '#bfe0c6'); plaza(400); many, dan, thus, name, imp, mean, no = c('अब अगर') - .06, c('ख़तरा हो') - .1, c('इस तरह') - .06, c('एंटी') - .08, c('और एक ज़रूरी') - .06, c('इसका मतलब') - .06, c('बिल्कुल नहीं') - .1
    raju.play([(0, 0, X(x=-.95, y=-2.2, rh='present', lh='hip', look=.4, gaze=(.7, .2), brow=.5, mouth='flat')), (many, .3, X(rh='open', brow=.9)), (dan, .3, X(rh='palm', lh='palm', eye=1.3, mouth='o')), (thus, .02, X(x=200, y=-1.0, keep=True, eye=1, rh='present', lh='hip', look=0, gaze=(0, .8), mouth='smile', brow=.6)), (name, .3, X(rh='up', mouth='grin', brow=.9)), (imp, .02, X(x=399.45, y=-1.0, keep=True, rh='up', gaze=(0, 0), brow=1, mouth='flat')), (no, .3, X(rh='palm', lh='palm', brow=1.2, mouth='o', eye=1.2))])
    w1.play([(0, 0, X(x=.10, y=-.3, lh='rest', rh='up', look=.2, gaze=(.2, .9))), (dan, .3, X(eye=1.4, mouth='o', rh='cheek', lh='cheek'))]); w2.play([(0, 0, X(x=.95, y=-.3, lh='chin', rh='rest', look=-.3)), (dan, .3, X(eye=1.4, mouth='o', lh='flail', rh='flail'))])
    def f(t):
        i = go(t, D, (-1, 0, 1.95, 7.8, 7.3), (thus, 200, 1.80, 6.0, 5.6), (imp, 400, 1.70, 6.2, 5.7)); raju.pose(t)
        if i == 0:
            w1.pose(t); w2.pose(t); pole('p1', (-1.5, 1.0, 0), 3.5); pole('p2', (1.85, 1.0, 0), 3.5); [line(f'l{g}', (-5, .9 + g * .1, 3.44), (5, .9 + g * .1, 3.44), .03, INK) for g in (-1, 1)]; barrier('br', (.55, -1.6, 0), 1.9, .85); title('कंपनी की सप्लाई बंद', t, -.2, many, WHT, GREY, .10); title('फिर भी बिजली आए तो?', t, many, dan, INK, YEL, .095); title('ख़तरा!', t, dan, thus, WHT, RED, .18); memo('लाइन की मरम्मत; काल्पनिक गली', t, .2, dan)
            if t > many + .4: a = pop(t, many + .4); flow('fa', [V((-3.0, .75, 3.44)), V((.2, .75, 3.44))], t, RED, 1.4, .34, .085 * a); flow('fb', [V((3.4, .75, 3.44)), V((.7, .75, 3.44))], t, RED, 1.4, .34, .085 * a)
            s = pop(t, dan); s and (warn('wn', (.45, .4, 2.95), .72 * s * pulse(t, dan, .3)), burst(t, dan, RED, .1, .3))
        elif i == 1: shield('sh', (200, .2, 2.95), 1.45 * bounce_up(t, thus + .1) + .001); title('कटी लाइन, कटी ही रहे', t, thus, name, INK, YEL, .10); title('एंटी आइलैंडिंग!', t, name, 1e9, WHT, GRN, .13)
        else:
            roofpanel('rp', (400.55, .3, 1.02), .86, 1); skysun(t, .36, .52, 1.0); title('एक ज़रूरी बात!', t, imp, mean, INK, YEL, .125); title('पंखा रुका = सुरक्षित?', t, mean, no, INK, YEL, .105); title('पैनल, तार मत छुओ!', t, no, 1e9, WHT, RED, .115); s = pop(t, no); s and warn('wn', (400.58, -.5, 1.30), .68 * s * (1 + .05 * math.sin(t * 8)))
    return f, [(0, 'click'), (many + .4, 'zap'), (dan, 'error'), (thus, 'whoosh'), (name, 'stamp'), (imp, 'whoosh'), (mean, 'pop'), (no, 'stop')]

def s5(c, D):       # the neighbour's fan turns
    studio(0, DAY, '#a9cf7a'); there, what, sys_, iso, feed = c('वहाँ तो') - .06, c('उसने क्या') - .06, c('उसके पास') - .06, c('पावर कट') - .06, c('फिर बैटरी') - .06; sep = c('सुरक्षित तरीके') - .06; chosen = c('उन चीज़ों') - .06
    raju.play([(0, 0, X(x=-1.50, y=-1.2, lh='hip', rh='brow', look=.5, gaze=(.9, .5), mouth='flat')), (there, .3, X(rh='point', eye=1.45, mouth='o', brow=1.3)), (what, .3, X(rh='chin', eye=1, brow=.9)), (feed, .3, X(rh='up', mouth='grin'))])
    def f(t):
        go(t, D, (-1, .15, 1.35, 8.4, 7.9), (there, .70, 1.80, 5.4, 5.0), (what, .15, 1.35, 8.2, 8.0), (iso, .22, 1.35, 8.4, 8.1)); raju.pose(t)
        roomlet('rm', (.95, .5, 0), 1.0, 1, '#c2479a'); fan('fn', (.75, .1, 1.84), t, .80, 1.); lamp('lp', (1.68, .3, 2.08), 1, .6); roofpanel('rp', (.95, .6, 2.80), 1.0, 1); s = pop(t, sys_ + .1); s and battery('bt', (-.62, -.7, .05), .85 - .2 * ss(t, feed, D),   .78 * s, t); u = ss(t, sep, sep + .4); G, H = V((2.75, .3, 3.10)), V((1.95, .1, 2.30)); line('g1', G, G.lerp(H, .5 - .24 * u), .035, INK); line('g2', H, H.lerp(G, .5 - .24 * u), .035, GRN if u else INK)
        if u: put('gx', 'ball', RED, G.lerp(H, .5), sc=.11 * u)
        if t > feed: flow('ff', [V((-.30, -.8, .85)), V((.1, -.8, 1.1)), V((.62, -.2, 1.62))], t, GRN, 1.1, .26, .06); flow('fg', [V((.60, .2, 2.75)), V((.72, -.1, 1.98))], t, YEL, 1.0, .26, .06)
        title('सामने वाला घर', t, -.2, there, INK, YEL, .125); title('यहाँ पंखा चल रहा!', t, there, what, WHT, GRN, .11); title('क्या अलग लगवाया?', t, what, sys_, INK, YEL, .11); title('बैकअप वाला सिस्टम!', t, sys_, iso, WHT, GRN, .105); title('बाहर की लाइन से अलग', t, iso, feed, WHT, RED, .095); title('बैटरी + सोलर से', t, feed, chosen, WHT, GRN, .12); title('सिर्फ़ चुनी हुई चीज़ें', t, chosen, 1e9, WHT, BLU, .105); memo('सिस्टम का सरल चित्र', t, iso)
    return f, [(0, 'pop'), (there, 'tada'), (what, 'boing'), (sys_ + .1, 'pop'), (sep, 'click'), (feed, 'switch'), (chosen, 'ding')]

def s6(c, D):       # three answers to get in writing
    studio(0, '#e3f3ea', '#c8dccf'); studio(200, '#dcebfa', '#c3d5e6'); q1, q2, q3, safe = c('पावर कट में') - .06, c('एक साथ') - .06, c('और बिना धूप') - .06, c('इसकी जाँच') - .06
    raju.play([(0, 0, X(x=0, y=-1.0, rh='present', lh='hip', gaze=(.1, .8), brow=.6, mouth='smile')), (q1, .3, X(rh='up', mouth='o')), (q2, .3, X(lh='up', rh='hip')), (q3, .3, X(rh='point', lh='hip', brow=.9)), (safe, .02, X(x=199.35, y=-1.0, keep=True, rh='present', lh='hip', look=.5, gaze=(.8, 0), mouth='grin'))]); tech.play([(0, 0, X(x=200.65, y=-1.0, lh='hip', rh='up', look=-.3, gaze=(-.5, 0), mouth='grin', brow=.6))])
    def f(t):
        i = go(t, D, (-1, 0, 1.80, 6.0, 5.6), (safe, 200, 1.75, 5.9, 5.5)); raju.pose(t)
        if i == 0: sheet('q', t, .1, [('1. क्या चलेगा?', 0, .115, .115, INK, q1), ('2. एक साथ कितना?', 0, -.035, .115, INK, q2), ('3. कितनी देर?', 0, -.185, .115, INK, q3)], .40, 1.02, .66, top=('कोटेशन पर लिखवाओ', BLU)); title('3 जवाब लिखित में!', t, -.2, 1e9, INK, YEL, .11)
        else: tech.pose(t); shield('sh', (200.0, .4, 3.05), .95 * bounce_up(t, safe + .1) + .001); title('सही तकनीशियन से ही!', t, safe, 1e9, WHT, GRN, .10)
    return f, [(0, 'paper'), (q1, 'pen'), (q2, 'pen'), (q3, 'pen'), (safe, 'whoosh'), (safe + .3, 'stamp')]

def s7(c, D):       # the question for the comments, and Wi-Fi
    studio(0, '#ffd45e', '#e0a92f'); studio(200, '#7a5cc0', '#54408f'); three, which, home_, wifi = c('तीन चीज़ें') - .06, c('तो कौन सी') - .06, c('मेरे घर में') - .06, c('वाई फ़ाई') - .1
    raju.play([(0, 0, X(x=0, y=-1.0, rh='point', lh='hip', brow=1, mouth='o', lean=.08)), (three, .3, X(rh='up', lh='open')), (which, .3, X(rh='chin', lh='hip', lean=.14, brow=1.2)), (home_, .02, X(x=200, y=-1.0, keep=True, lean=0, lh='present', rh='hip', gaze=(-.2, .8), mouth='grin')), (wifi, .3, X(rh='open', lh='open', shrug=.6, eye=1.2, gaze=(0, 0)))])
    def f(t):
        i = go(t, D, (-1, 0, 1.68, 5.0, 4.6), (which, 0, 1.64, 4.4, 4.1), (home_, 200, 1.80, 5.8, 5.3)); raju.pose(t)
        if i < 2: title('सिर्फ़ 3 चीज़ें चुनो!', t, -.2, which, WHT, BLU, .11); title('कौन सी चुनोगे?', t, which, home_, WHT, RED, .125); tag('कमेंट में लिखो!', 0, .635, .095, INK, WHT, pop(t, .3) * (1 + .04 * math.sin(t * 7)))
        else:
            fan('fn', (199.25, .2, 2.92), t, .80, 1.); s = pop(t, wifi); s and router('ro', (200.68, .2, 2.78), t, 1.15 * s); tag('1', -.27, .26, .10, INK, YEL, pop(t, home_ + .1)); tag('2', .33, .26, .10, INK, YEL, s); title('पंखे के बाद...', t, home_, wifi, INK, YEL, .125); title('Wi-Fi!', t, wifi, 1e9, WHT, RED, .18); burst(t, wifi, YEL, .3, .5)
    return f, [(0, 'whoosh'), (three, 'pop'), (which, 'pop'), (home_, 'whoosh'), (wifi, 'tada')]
SCENES = [s1, s2, s3, s4, s5, s6, s7]
