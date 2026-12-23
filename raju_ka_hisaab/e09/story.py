# SPDX-License-Identifier: GPL-3.0-or-later
"""E09: full sun, 5 kW on the roof, and the fan stops with the power cut. One line on the quotation explains it."""
import facts
from props2 import *
F = facts.e09(); LEADS = {1: .3}; TAILS = {1: .7, 2: .5, 6: 1.0}; MOOD = {1: (.8, .7, .8, .5), 2: (.7, .5, .6, .3), 3: (.7, .3, .7, .4), 4: (.9, .6, .5, .3), 5: (.9, .7, .5, .3), 6: (.9, .7, .6, .4)}
DAY = '#9fd8f7'; w1, w2 = Friend('w1', '#f08a24', ('helmet',)), Friend('w2', '#f08a24', ('helmet', 'moustache')); tech = Friend('tech', '#1f9d6b', ('helmet', 'glasses')); padosi = Friend('padosi', '#c2479a', ('bun',))
def s1(c, D):
    plaza(0); room(200); noon, hot, me, cut_ = c('दोपहर के') - .1, c('धूप इतनी') - .1, c('और मैं') - .1, c('बिजली जाते') - .1
    raju.play([(0, 0, X(x=-1.5, y=-1.2, rh='present', lh='hip', look=.4, gaze=(.8, .1), mouth='grin', brow=.7)), (noon, .4, X(rh='brow', gaze=(.8, .9))), (hot, .3, X(rh='open', lh='open', eye=1.25, mouth='o', look=.1, gaze=(.3, -1))), *[(hot + .30 + .15 * k, .15, X(z=.15 if k % 2 == 0 else 0.)) for k in range(10)], (me, .02, X(x=199.6, y=-1.0, keep=True, z=0, rh=(.58, .20, -.20), lh='hip', look=.1, gaze=(.2, .9), eye=1, mouth='flat', worry=.6)), (cut_, .4, X(lh='open', look=0, gaze=(0, 0), brow=1.1, mouth='wavy'))])
    ang = lambda t: 9 * 1.3 * (1 - math.exp(-max(0, t - me + .6) / 1.3))
    def f(t):
        i = shots(t, D, (-1, (0, -6.8, 1.7), (0, 0, 1.56), (0, -6.3, 1.7), (0, 0, 1.56)), (me, (199.95, -6.4, 1.4), (200, 0, 1.76), (199.95, -5.8, 1.4), (200, 0, 1.76)), (cut_, (200, -5.0, 1.7), (200, 0, 1.52), (200, -4.5, 1.7), (200, 0, 1.52)))
        raju.pose(t)
        if i == 0: roofpanel('rp', (.95, .3, .95), 1.45, 1); skysun(t, 1.25, .62, .62); [(sandal(f'sd{g}', (-.52 + .30 * g, -.3, .02), 1.2, .15), warm(f'sw{g}', (-.52 + .30 * g, -.3, .05), t, .9, 3) if t > hot else None) for g in (0, 1)]; tag('5 kW सोलर', .85, -.66, .16, WHT, BLU, pop(t, c('पाँच किलोवॉट') - .1)); tag('दोपहर 12:00', -1.02, .82, .15, INK, YEL, pop(t, noon)); tag('चप्पल भी गरम!', -.10, -.88, .10, WHT, ORG, pop(t, c('चप्पल') - .1))
        else: fan('fn', (200, -.3, 3.02), t, 1.15, angle=ang(t)); quote('qt', raju.R, t, .88, 1.); tag('कोटेशन से हवा!', .62, .20, .12, INK, YEL, pop(t, c('कोटेशन से') - .1, cut_)); tag('मेरा सोलर कहाँ गया?', 0, .84, .18, WHT, RED, pop(t, c('मेरा सोलर') - .1)); s = pop(t, .1); sun_ = put('su', 'rod', '#ffd23d', (201.62, .86, 2.05), FACE, (.22, .22, .02), False); put('wa', 'cube', '#f6f0e4', (201.5, .93, 1.95), sc=(1.12, .06, 1.02)); put('wb', 'cube', '#8fd3fb', (201.5, .895, 1.95), sc=(.98, .05, .88), shadow=False)
    return f, [(.1, 'pop'), (noon, 'ding'), (hot, 'boing'), (hot + .35, 'boing'), (me, 'whoosh'), (me + .4, 'slide'), (c('कोटेशन से'), 'paper'), (cut_ + .1, 'error')]

def waves(t, a, sy=1.):
    """Two waves: the grid and the inverter that keeps in step with it."""
    for j, (y, col, nme) in enumerate(((.30, BLU, 'ग्रिड'), (-.12, YEL, 'इन्वर्टर'))):
        for k in range(26): x = -.35 + k * .072; hud(f'wv{j}{k}', 'ball', col, x, y + .13 * math.sin(k * .55 - t * 5 + (1 - sy) * j * 2), .026 * a, layer=9)
def s2(c, D):
    studio(0, '#fdf0d5', '#e9d3a6'); studio(200, DAY, '#a9cf7a'); studio(400, '#e6e4fa', '#c9c6e6'); big, five, small_, mean, dc, acx, sync, gone, stop = c('मैंने सबसे') - .1, c('पाँच किलोवॉट') - .1, c('ऑन ग्रिड') - .1, c('इस लाइन') - .1, c('पैनल धूप') - .1, c('घर के सामान') - .1, c('मेरे वाले') - .1, c('ग्रिड की सप्लाई') - .1, c('तो इसने') - .1
    raju.play([(0, 0, X(x=-1.75, y=-.9, rh='present', lh='hip', look=.5, gaze=(.8, .1), brow=.5)), (big, .4, X(rh='up', mouth='grin', eye=1.25, brow=.9)), (small_, .4, X(rh='point', eye=1, mouth='flat', gaze=(.8, -.2), lean=.1)), (mean, .4, X(rh='cheek', lean=0, worry=.7, mouth='wavy', look=0, gaze=(0, 0))), (dc, .02, X(x=197.45, y=-1.1, keep=True, worry=0, rh='up', look=.5, gaze=(.8, .7), mouth='smile')), (acx, .4, X(rh='present', gaze=(.9, .2))), (sync, .02, X(x=398.3, y=-.9, keep=True, rh=lambda t: V((398.95, -1.25, 1.30 + .14 * math.sin(t * 5))), lh='hip', look=.4, gaze=(.7, .1), mouth='grin', nod=.05)), (gone, .02, X(x=197.45, y=-1.1, keep=True, nod=0, rh='open', look=.5, gaze=(.9, .5), mouth='o', eye=1.25)), (stop, .4, X(rh='cheek', gaze=(.8, .2), worry=.6, mouth='wavy'))])
    def f(t):
        i = shots(t, D, (-1, (.1, -5.8, 1.85), (.15, 0, 1.46), (.1, -5.3, 1.8), (.2, 0, 1.46)), (mean, (.15, -5.3, 1.8), (.15, 0, 1.46), (.15, -5.1, 1.75), (.15, 0, 1.46)), (dc, (200.3, -8.4, 2.1), (200.3, 0, 1.62), (200.3, -7.8, 2.05), (200.3, 0, 1.62)), (sync, (400, -6.4, 1.85), (400, 0, 1.46), (400, -5.9, 1.8), (400, 0, 1.46)), (gone, (200.3, -8.2, 2.1), (200.3, 0, 1.62), (200.3, -7.6, 2.05), (200.3, 0, 1.62)))
        raju.pose(t)
        if i < 2:
            g = pop(t, small_); g and put('ql', ('card', 2.12, .52, .05), YEL, (1.05, -.02, 1.02), SOUTH, g); board('q', (1.05, .2, 1.50), 2.5, 2.0, [('5 kW', 0, .22, .50 * pulse(t, five, .2), BLU, 'c')], pop(t, .05) or .001, top=('सोलर कोटेशन (काल्पनिक)', INK)); text3('qs', 'ग्रिड से जुड़ा • बैकअप नहीं', RED if g else GREY, (1.05, -.09, 1.02), size=.165 if g else .11)
            tag('सबसे बड़ा नंबर!', .55, .86, .13, WHT, BLU, pop(t, big + .2, small_)); tag('ये लाइन छूट गई', .55, .86, .14, WHT, RED, pop(t, small_ + .3, mean))
        elif i == 3: waves(t, 1); tag('ग्रिड', -.62, .30, .10, WHT, BLU, 1); tag('इन्वर्टर', -.62, -.12, .10, INK, YEL, 1); tag('ग्रिड के साथ ताल', .3, .80, .16, INK, WHT, pop(t, sync + .3)); note('सिर्फ़ समझाने का चित्र', t, sync)
        else:
            dead = i == 4; home(t, 200, 1., 1, spin=1 if not dead else 0, reg=('0', '0'), acside=0 if t > stop and dead else 1 if not dead else 0) ; skysun(t, -1.42, .70, .5)
            tag('DC: पैनल से', -.62, .84, .13, INK, YEL, pop(t, dc + .1, sync)); tag('AC: घर के लिए', .55, .84, .13, WHT, BLU, pop(t, acx + .1, sync))
            if dead: tag('ग्रिड बंद', 1.05, .52, .13, WHT, INK, pop(t, gone + .1)); tag('AC आउटपुट बंद', .10, .86, .16, WHT, RED, pop(t, stop + .1)); tag('DC अब भी मौजूद', -.62, -.80, .11, INK, YEL, pop(t, stop + 1.2))
    return f, [(.05, 'card'), (five, 'ding'), (small_, 'pen'), (mean, 'slide'), (dc, 'whoosh'), (acx, 'pop'), (sync, 'pop'), (sync + 1.2, 'tick'), (sync + 2.4, 'tick'), (gone, 'click'), (stop, 'stop')]

def s3(c, D):
    plaza(0); plaza(200); plaza(400); off, many, dan, name, touch = c('कंपनी की') - .1, c('अब अगर') - .1, c('ख़तरा हो') - .15, c('इस तरह') - .1, c('और एक ज़रूरी') - .1; no = c('छूने के लिए') - .2
    raju.play([(0, 0, X(x=-2.35, y=-2.2, rh='present', lh='hip', look=.5, gaze=(.8, .1), brow=.5, mouth='flat')), (many, .4, X(rh='open', brow=.9)), (dan, .4, X(rh='palm', lh='palm', eye=1.25, mouth='o')), (name, .02, X(x=198.35, y=-1.0, keep=True, eye=1, rh='present', lh='hip', look=.5, gaze=(.8, .2), mouth='smile', brow=.6)), (touch, .02, X(x=398.4, y=-1.0, keep=True, rh='up', look=0, gaze=(0, 0), brow=1, mouth='flat')), (no, .3, X(rh='palm', lh='palm', lean=-.04, brow=1.1, mouth='o'))])
    w1.play([(0, 0, X(x=.55, y=-.4, lh='rest', rh='hip', look=.3)), (dan, .3, X(eye=1.3, mouth='o', look=-.4))]); w2.play([(0, 0, X(x=1.45, y=-.3, lh='chin', rh='rest', look=-.4))])
    def f(t):
        i = shots(t, D, (-1, (.1, -9.4, 2.0), (.1, 0, 1.62), (.1, -8.8, 1.95), (.1, 0, 1.62)), (name, (200, -6.4, 1.85), (200, 0, 1.50), (200, -5.9, 1.8), (200, 0, 1.50)), (touch, (400, -6.6, 1.85), (400, 0, 1.46), (400, -6.0, 1.8), (400, 0, 1.46)))
        raju.pose(t)
        if i == 0:
            w1.pose(t); w2.pose(t); pole('p1', (-1.3, 1.2, 0), 2.9); pole('p2', (3.1, 1.2, 0), 2.9); [line(f'l{g}', (-6 + 0, 1.2 + g * .1, 2.84), (7, 1.2 + g * .1, 2.84), .022, INK) for g in (-1, 1)]; barrier('br', (1.0, -1.5, 0), 2.6, .9); cone_('c1', (-.60, -1.6, 0)); cone_('c2', (2.65, -1.6, 0)); tag('लाइन की मरम्मत (काल्पनिक गली)', .1, .88, .10, WHT, INK, pop(t, .2)); tag('कंपनी की सप्लाई: बंद', .1, .67, .115, WHT, GREY, pop(t, off, many))
            for j, hx in enumerate((-2.9, 4.6)): hut(f'h{j}', (hx, 1.9, 0), 1.5, lit=0); roofpanel(f'r{j}', (hx, 1.6, 1.75), .62, 1)
            if t > many + .5: a = pop(t, many + .5); flow('fa', [V((-2.6, 1.1, 1.8)), V((-1.3, 1.1, 2.84)), V((.6, 1.1, 2.84))], t, RED, 1.2, .35, .07 * a); flow('fb', [V((4.2, 1.1, 1.8)), V((3.1, 1.1, 2.84)), V((1.4, 1.1, 2.84))], t, RED, 1.2, .35, .07 * a); tag('अगर ऐसा होता...', .1, .67, .115, INK, YEL, pop(t, many + .5, dan)); s = pop(t, dan); s and (warn('wn', (1.0, .9, 2.55), .62 * s * pulse(t, dan, .3)), tag('ख़तरा!', .1, .64, .16, WHT, RED, s))
        elif i == 1: s = pop(t, name + .2); shield('sh', (201.05, .3, 1.55), 1.45 * (s or .001)); tag('एंटी आइलैंडिंग', .1, .84, .19, WHT, GRN, pop(t, c('एंटी') - .15)); tag('कटे हुए हिस्से को अनजाने में चालू न रखना', .1, -.80, .095, INK, WHT, pop(t, c('अनजाने') - .1))
        else: roofpanel('rp', (401.0, .3, 1.0), 1.35, 1); skysun(t, 1.25, .60, .45); s = pop(t, no); warn('wn', (401.0, -.5, 1.18), .75 * s) if s else None; tag('पंखा रुका ≠ पैनल सुरक्षित', 0, .84, .155, INK, YEL, pop(t, c('इसका मतलब') - .1, no)); tag('पैनल और तार मत छुइए!', 0, .84, .18, WHT, RED, pop(t, no))
    return f, [(.2, 'pop'), (off, 'click'), (many + .5, 'zap'), (dan, 'error'), (name, 'whoosh'), (c('एंटी'), 'stamp'), (touch, 'whoosh'), (no, 'stop')]

def s4(c, D):
    studio(0, DAY, '#a9cf7a'); studio(200, '#dcebfa', '#c3d5e6'); turn, what, sys_, iso, feed, hyb, a1, a2, a3, a4 = c('वहाँ तो') - .1, c('उसने क्या') - .1, c('उसके पास') - .1, c('पावर कट') - .1, c('फिर बैटरी') - .1, c('सिर्फ़ हाइब्रिड') - .1, c('कौन सा मॉडल') - .1, c('बैटरी चाहिए') - .1, c('कौन से उपकरण') - .1, c('एक साथ कितना') - .1; sep = c('सुरक्षित तरीके') - .2
    raju.play([(0, 0, X(x=-2.3, y=-1.0, lh='brow', rh=(.60, .16, -.34), look=.5, gaze=(.9, .2), mouth='flat')), (turn, .3, X(lh='open', eye=1.35, mouth='o', brow=1.2)), (what, .4, X(lh='chin', eye=1, brow=.8)), (feed, .4, X(lh='up', mouth='grin')), (hyb, .02, X(x=198.4, y=-.9, keep=True, rh='palm', lh='hip', look=.2, gaze=(.3, 0), mouth='flat', brow=.6)), (a1, .4, X(rh='present', look=.5, gaze=(.8, .2), mouth='smile')), (a4, .4, X(rh='up', brow=.9))])
    def f(t):
        i = shots(t, D, (-1, (.45, -8.0, 1.9), (.45, 0, 1.54), (.40, -7.7, 1.85), (.40, 0, 1.54)), (hyb, (200.1, -6.2, 1.9), (200.1, 0, 1.46), (200.1, -5.6, 1.85), (200.1, 0, 1.46)))
        raju.pose(t)
        if i == 0:
            quote('qt', raju.R, t, .75, 1); roomlet('rm', (1.35, .5, 0), 1.0, 1, '#c2479a'); fan('fn', (1.1, .3, 2.06), t, .62, 1.); lamp('lp', (2.05, .3, 2.08), 1, .6); roofpanel('rp', (1.35, .6, 2.80), 1.1, 1); s = pop(t, sys_ + .2); battery('bt', (-.55, .1, .05), .82 - .15 * ss(t, feed, hyb), .85 * (s or .001), t); pole('pl', (3.75, .7, 0), 2.4); G = V((3.75, .6, 2.36)); H = V((2.78, .1, 1.75)); M = G.lerp(H, .5)
            u = ss(t, sep, sep + .5); line('g1', G, G.lerp(H, .5 - .22 * u), .024, INK); line('g2', H, H.lerp(G, .5 - .22 * u), .024, GRN if u else INK)
            if u: put('gx', 'ball', RED, M, sc=.09 * u)
            if t > feed: flow('ff', [V((-.05, -.15, .95)), V((.35, -.6, 1.05)), V((.95, -.2, 1.75))], t, GRN, 1.1, .26, .055); flow('fg', [V((.65, .3, 2.75)), V((.95, -.1, 1.95))], t, YEL, 1.0, .26, .05)
            tag('यहाँ पंखा चल रहा है!', .3, .86, .15, WHT, GRN, pop(t, turn, what)); tag('क्या अलग लगवाया?', .3, .86, .15, INK, YEL, pop(t, what, sys_)); tag('बैकअप वाला सिस्टम', .3, .86, .16, WHT, GRN, pop(t, sys_ + .1, iso)); tag('बाहर की लाइन से अलग', .3, .86, .15, WHT, RED, pop(t, sep, feed)); tag('सिर्फ़ चुनी हुई चीज़ें', .3, .86, .15, WHT, BLU, pop(t, c('उन चीज़ों') - .1)); note('सिस्टम का सरल चित्र', t, iso)
        else:
            board('hy', (201.0, .15, 1.44), 2.35, 2.0, [('कौन सा मॉडल?', -.72, .38, .165 * pop(t, a1), INK, 'l'), ('बैटरी चाहिए या नहीं?', -.72, .05, .165 * pop(t, a2), INK, 'l'), ('कौन से उपकरण?', -.72, -.28, .165 * pop(t, a3), INK, 'l'), ('एक साथ कितना लोड?', -.72, -.61, .165 * pop(t, a4), INK, 'l')], pop(t, hyb + .1) or .001, top=('"हाइब्रिड" है? तो पूछिए', PURP))
            for j, t0 in enumerate((a1, a2, a3, a4)): s = pop(t, t0); s and put(f'ck{j}', ('card', .18, .18, .03), YEL, (201.0 - .93, .08, 1.82 - .33 * j), SOUTH, s)
            tag('एक शब्द काफ़ी नहीं', 0, .86, .155, INK, YEL, pop(t, hyb + .3))
    return f, [(turn, 'tada'), (what, 'boing'), (sys_ + .2, 'pop'), (sep, 'click'), (feed, 'switch'), (hyb, 'whoosh'), (a1, 'pop'), (a2, 'pop'), (a3, 'pop'), (a4, 'pop')]

def s5(c, D):
    studio(0, '#fff0d6', '#e6cfa6'); studio(200, '#dcebfa', '#c3d5e6'); hrs, pf, pl, f100, l40, tot, wh, kwh, dont, x1, x2, x3 = c('चार घंटे चलानी') - .1, c('मान लीजिए') - .1, c('और एक लाइट') - .1, c('दोनों पंखे') - .1, c('चार लाइटें चालीस') - .1, c('कुल एक') - .1, c('चार घंटे के') - .1, c('यानी शून्य') - .1, c('इतने ही') - .1, c('बैटरी का कितना') - .1, c('इन्वर्टर में') - .1, c('और उपकरण') - .1; gag = D - 2.6
    raju.play([(0, 0, X(x=-2.1, y=-.9, rh='up', lh='hip', look=.4, gaze=(.7, .8), mouth='grin', brow=.6)), (pf, .4, X(rh='present', gaze=(.8, .4), mouth='smile')), (tot, .4, X(rh='up', brow=.9)), (wh, .4, X(rh='present', lh='chin', gaze=(.8, .1), mouth='flat')), (kwh, .4, X(rh='up', lh='hip', mouth='grin')), (dont, .02, X(x=198.4, y=-.9, keep=True, rh='palm', look=.2, gaze=(.4, 0), brow=.8, mouth='o')), (x1, .4, X(rh='present', look=.5, gaze=(.8, .2), mouth='flat', brow=.5)), (gag, .4, X(rh='up', lh='up', mouth='grin', eye=1.3, gaze=(.6, .9))), (gag + 1.1, .4, X(rh='cheek', lh='hip', eye=1, worry=.7, mouth='wavy'))])
    def f(t):
        i = shots(t, D, (-1, (0, -7.0, 1.8), (0, 0, 1.66), (0, -6.5, 1.75), (0, 0, 1.66)), (dont, (200.1, -6.2, 1.9), (200.1, 0, 1.50), (200.1, -5.7, 1.85), (200.1, 0, 1.52)))
        raju.pose(t)
        if i == 0:
            for j in range(2): s = pop(t, .2 + .25 * j); s and fan(f'fn{j}', (-.75 + 1.25 * j, .2, 2.95), t + j, .62 * s, 1)
            for j in range(4): s = pop(t, 1.0 + .15 * j); s and lamp(f'lp{j}', (1.35 + .42 * j, .2, 2.98), 1, .75 * s)
            s = pop(t, pf); s and board('bd', (.95, .15, 1.28), 3.0, 1.62, [('2 पंखे × 50 W', -1.32, .30, .185, INK, 'l'), ('= 100 W', 1.35, .30, .20 * pop(t, f100), BLU, 'r'), ('4 लाइट × 10 W', -1.32, -.02, .185 * pop(t, pl), INK, 'l'), ('= 40 W', 1.35, -.02, .20 * pop(t, l40), BLU, 'r'), ('कुल 140 W', 0, -.46, .29 * pop(t, tot, wh), GRN, 'c'), ('140 W × 4 घंटे = 560 Wh', 0, -.46, .20 * pop(t, wh + .2), GRN, 'c')], s, top=('पावर कट का हिसाब', BLU)); tag('4 घंटे', -1.22, .84, .15, INK, YEL, pop(t, hrs, kwh)); tag('0.56 यूनिट उपकरणों तक', .3, -.84, .15, WHT, GRN, pop(t, kwh)); note('पंखे और लाइट की वॉट मान ली गई है', t, pf, kwh)
        else:
            g = t > gag; battery('bt', (200.15, .2, .05), .56, .95, t, big='') if not g else None; tag('0.56 की बैटरी? सीधे मत खरीदिए', 0, .86, .14, WHT, RED, pop(t, dont + .2, x1))
            if not g: [((s := pop(t, t0)) and board(f'x{j}', (201.75, .15, 2.18 - .62 * j), 1.75, .50, [(a, 0, 0, .15, col, 'c')], s)) for j, (a, t0, col) in enumerate((('कितना हिस्सा काम का?', x1, GRN), ('इन्वर्टर का नुकसान?', x2, ORG), ('चालू होते समय पावर?', x3, RED)))]
            else: ac('ac', (200.7, .3, 2.05 + drop(t, gag, 2.2)), 1.15, '', 1., t); tag('और AC भी?', .55, -.30, .14, INK, WHT, pop(t, gag + .3)); tag('फिर से हिसाब करें!', 0, .86, .18, WHT, RED, pop(t, gag + 1.1))
    return f, [(.2, 'pop'), (.45, 'pop'), (1.0, 'click'), (1.3, 'click'), (pf, 'card'), (f100, 'calc'), (l40, 'calc'), (tot, 'ding'), (wh + .2, 'calc'), (kwh, 'ding'), (dont + .2, 'error'), (x1, 'pop'), (x2, 'pop'), (x3, 'pop'), (gag + .4, 'thud'), (gag + 1.1, 'boing')]

def s6(c, D):
    studio(0, '#e3f3ea', '#c8dccf'); room(200); q1, q2, q3, safe, by, ask, wifi = c('पावर कट में') - .1, c('एक साथ') - .1, c('और बिना धूप') - .1, c('इसकी जाँच') - .1, c('सुरक्षा को') - .1, c('और आप') - .1, c('वाई फ़ाई') - .15
    raju.play([(0, 0, X(x=-1.85, y=-.9, rh='present', lh='hip', look=.5, gaze=(.8, .2), brow=.6, mouth='smile')), (q2, .4, X(rh='up')), (q3, .4, X(rh='point', brow=.9)), (safe, .4, X(rh='present', look=.6, gaze=(.9, 0))), (by, .4, X(rh='palm', lh='palm', look=0, gaze=(0, 0), brow=.8, mouth='o')), (ask, .02, X(x=199.0, y=-.9, keep=True, rh='present', lh='hip', look=.3, gaze=(.6, .2), brow=.7, mouth='smile')), (wifi, .4, X(rh='up', lh='up', mouth='grin', brow=1, eye=1.2))])
    tech.play([(0, 0, X(x=2.05, y=-.9, lh='present', rh='hip', look=-.4, gaze=(-.8, 0), mouth='smile')), (safe, .4, X(lh='up', mouth='grin'))])
    def f(t):
        i = shots(t, D, (-1, (.05, -6.6, 1.9), (.05, 0, 1.48), (.05, -6.0, 1.85), (.05, 0, 1.48)), (ask, (200.1, -6.0, 1.7), (200.1, 0, 1.62), (200.1, -5.4, 1.7), (200.1, 0, 1.62)))
        raju.pose(t)
        if i == 0: tech.pose(t); board('ql', (.10, .15, 1.50), 2.1, 1.85, [('क्या चलेगा?', 0, .32, .22 * pop(t, q1), INK, 'c'), ('एक साथ कितना?', 0, -.06, .20 * pop(t, q2), INK, 'c'), ('कितनी देर?', 0, -.44, .22 * pop(t, q3), INK, 'c')], pop(t, .1) or .001, top=('कोटेशन पर 3 जवाब', BLU)); tag('योग्य सोलर तकनीशियन से ही', 0, .86, .14, WHT, GRN, pop(t, c('योग्य') - .1, by)); tag('सुरक्षा बायपास नहीं!', 0, .86, .17, WHT, RED, pop(t, by + .1))
        else:
            fan('fn', (199.9, -.2, 3.02), t, 1.0, 1.); s1_, s2_ = pop(t, c('सिर्फ़ तीन') - .1), pop(t, wifi)
            for j, a in enumerate(('1', '2', '3')): s1_ and board(f'k{j}', (199.98 + .92 * j, .1, 1.55), .84, .95, [('पंखा' if j == 0 and t > c('पंखे के बाद') - .1 else 'Wi-Fi' if j == 1 and t > wifi else '?', 0, -.10, .24, BLU if j else GRN, 'c')], s1_, top=(a, INK))
            if s2_: router('rt', (200.9, -.3, 2.12), t, .8 * s2_)
            tag('सिर्फ़ 3 चीज़ें: आप क्या चुनेंगे?', .1, -.72, .14, INK, YEL, pop(t, c('तो कौन सी') - .1))
    return f, [(.1, 'paper'), (q1, 'pen'), (q2, 'pen'), (q3, 'pen'), (safe, 'ding'), (by + .1, 'stop'), (ask, 'whoosh'), (c('तो कौन सी'), 'pop'), (wifi, 'tada')]

def thumb(c, D):
    studio(0, '#ffe08a', '#e8bd55'); raju.play([(0, 0, X(x=-1.40, y=-1.2, rh=(.58, .22, -.16), lh='hip', look=.2, gaze=(.6, .9), eye=1.3, worry=.7, mouth='wavy'))])
    def f(t):
        CUTS[:] = [-1]; camera((0, -5.2, 1.7), (0, 0, 1.36)); raju.pose(0); quote('qt', raju.R, .1, .9, 0); fan('fn', (.95, .1, 1.98), .1, 1.0, angle=.35); [put(f'st{j}', 'cube', RED if j % 2 else ORG, (.95 + .10 * math.sin(j * 1.1), -.10, 1.80 - .105 * j), (0, .5 * math.sin(j * 1.1), 0), (.10, .012, .12)) for j in range(6)]; hud('su', 'ball', '#ff9d1e', 1.42, .05, V((1, 1, .06)) * .26, layer=1); tag('5 kW सोलर, पंखा बंद?', 0, .80, .235, WHT, RED)
    return f, []
SCENES = [s1, s2, s3, s4, s5, s6]
