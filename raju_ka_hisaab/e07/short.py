# SPDX-License-Identifier: GPL-3.0-or-later
"""E07 as a Short: 100 units came in, 90 were billed. A thief? Detective Raju learns that a subtraction is no proof."""
import facts
from tall import *
memo.__defaults__ = (-9, 1e9, .672)      # below the large titles
F = facts.e07(); LEADS = {1: .05}; MOOD = {1: (.9, 1, .9, 1), 2: (.9, .7, .7, .6), 3: (.8, .6, .6, .5), 4: (.8, .7, .6, .5), 5: (.9, .6, .6, .5), 6: (.9, .9, .8, .7), 7: (.9, .9, .8, .8)}
HEAT = '#ff8a3c'; eng = Friend('eng', '#2f7de0', ('helmet', 'moustache')); niy = Friend('niy', '#7a55c7', ('glasses',)); chor = Friend('chor', '#39414f', ('cap',))
def sack(n, p, s=1): p = V(p); put(n + 'a', 'ball', '#b98a4a', p + V((0, -.12, -.30 * s)), sc=(.36 * s, .28 * s, .38 * s)); put(n + 'b', 'cone', '#a87a3d', p + V((0, -.12, -.02 * s)), sc=(.17 * s, .15 * s, .22 * s)); put(n + 'c', ('prism', ((.06, .34), (-.16, -.02), (-.02, -.02), (-.08, -.28), (.17, .08), (.03, .08)), .04), YEL, p + V((0, -.42 * s, -.32 * s)), SOUTH, .55 * s, False)
def mask(who): put('mk', ('card', .40, .11, .04), INK, who.head + who.q @ V((0, -.262, .055)), who.q @ SOUTH, 1, False); [put(f'mk{g}', 'ball', WHT, who.head + who.q @ V((g * .092, -.292, .055)), who.q, (.045, .012, .035), False) for g in (-1, 1)]; [put(f'mp{g}', 'ball', INK, who.head + who.q @ V((g * .092 + .012, -.304, .055)), who.q, (.018, .010, .022), False) for g in (-1, 1)]
def grid(k, t, x, y, n, t0, col, txt='?', s=1., per=5, dx=.19, dy=.17, step=.04, fg=INK):
    """Units as discs on the screen; col and txt may be functions of the number."""
    for i in range(n):
        u = pop(t, t0 + step * i) * s
        if u: a, b = x + (i % per - (per - 1) / 2) * dx, y - (i // per) * dy; c_ = col(i) if callable(col) else col; hud(f'{k}o{i}', 'ball', INK, a, b, V((.080, .080, .01)) * u, layer=5); hud(f'{k}i{i}', 'ball', c_, a, b, V((.069, .069, .01)) * u, layer=7); x_ = txt(i) if callable(txt) else txt; x_ and T(x_, a, b, .085, fg, u, layer=11, k=f'{k}{i}')

def s1(c, D):       # the hook, then the first call to subscribe
    street(0); studio(200, '#2f7de0', '#1f57a8'); studio(400, '#e23d3d', '#b32a2a'); studio(600, '#7a5cc0', '#54408f'); studio(800, '#38b878', '#228a55'); came, bill_, who, money, sub_, btn = c('सौ यूनिट') - .06, c('बिल बना') - .06, c('दस यूनिट') - .06, c('और उसका') - .06, c('सब्सक्राइब अभी') - .06, c('ये बटन') - .06; tap = c('सब्सक्राइब अभी') + .55
    chor.play([(0, 0, X(x=-.35, y=-3.0, lh=(-.20, .30, -.05), rh=(.30, .20, .34), lean=.10, crouch=.22, look=.15, gaze=(.7, 0), mouth='grin', brow=.4))])
    raju.play([(0, 0, X(x=60, y=0)), (came, .02, X(x=200, y=-1.0, keep=True, lh='present', rh='hip', gaze=(-.2, .8), mouth='o', brow=1)), (bill_, .25, X(rh='present', lh='hip', gaze=(.2, .8), brow=.4, mouth='wavy')), (who, .02, X(x=400, y=-1.0, keep=True, lh='flail', rh='flail', eye=1.45, brow=1.4, mouth='o', gaze=(0, 0))), (money, .02, X(x=600, y=-1.0, keep=True, lh='cheek', rh='cheek', eye=1.35, worry=.8, mouth='wavy')), (sub_, .02, X(x=800, y=-1.0, keep=True, worry=0, rh='point', lh='hip', gaze=(0, .8), mouth='grin', eye=1, brow=1)), (btn, .3, X(rh='up', lh='up', gaze=(0, 0), eye=1.15))])
    def f(t):
        i = go(t, D, (-1, -.1, 1.55, 8.6, 7.8), (came, 200, 1.85, 5.9, 5.5), (who, 400, 1.75, 5.7, 5.2), (money, 600, 1.70, 5.2, 4.7), (sub_, 800, 1.75, 5.9, 5.5)); raju.pose(t)
        if i == 0: night(.50, '#081238'); chor.pose(t); mask(chor); sack('sk', chor.R + V((.52, .35, -.10)), .95); title('चोर घुस गया!', t, -.2, came, WHT, RED, .15); burst(t, .02, YEL, 0, .1)
        elif i == 1: sheet('sa', t, came, [('आई: 100', 0, .0, .17, BLU, came)], .56, 1.0, .24); sheet('sb', t, bill_, [('बिल बना: 90', 0, .0, .15, RED, bill_)], .30, 1.0, .24); title('पूरा मोहल्ला', t, came, bill_, WHT, BLU, .12); title('सिर्फ़ 90 का बिल?!', t, bill_, who, WHT, RED, .115); memo('काल्पनिक मोहल्ला', t, came, who, .14)
        elif i == 2: grid('g', t, 0, .57, 10, who - .2, YEL, '?', step=.02); title('10 यूनिट गायब!', t, who, money, INK, YEL, .13); burst(t, who, WHT, 0, .3)
        elif i == 3:
            title('पैसा आपकी जेब से?', t, money, sub_, WHT, RED, .11); wallet('wl', (600, -.6, 2.72), (PI / 2, 0, .1 * math.sin(t * 9)), 3.0)
            for k in range(8): a = ((t - money) * 1.1 + k / 8) % 1; coin(f'cn{k}', (600 + (1.5 * a) * (-1 if k % 2 else 1), -.3, 3.1 + 1.0 * a - 1.6 * a * a), (PI / 2, t * 6 + k, 0), .14)
        else: channel(t, sub_, tap, .45); title('इसे चोर नहीं चुरा सकता!', t, btn, 1e9, INK, YEL, .10)
    return f, [(.02, 'zap'), (.2, 'night'), (came, 'whoosh'), (bill_, 'error'), (who, 'boing'), (money, 'coin'), (money + .5, 'coin'), (sub_, 'whoosh'), (tap, 'click'), (tap + .1, 'ding'), (btn, 'pop')]

def s2(c, D):       # the detective, the crumb, and the question of the engineer
    studio(0, '#ffe08a', '#e8bd55'); studio(200, '#dcebfa', '#c3d5e6'); studio(400, '#ffd9cf', '#e8b0a0'); got, e, hot, stuck = c('मैंने सोचा') - .06, c('फिर इंजीनियर') - .06, c('राजू, तुम्हारे') - .06, c('बस, यहीं') - .06; w = c('तार गरम') - .06
    raju.play([(0, 0, X(x=0, y=-1.0, lh='flail', rh='flail', eye=1.4, brow=1.3, mouth='o')), (got, .25, X(rh=(.42, .30, -.06), lh='hip', look=.4, gaze=(.8, 0), eye=1.1, mouth='grin', brow=.9)), (e, .02, X(x=199.32, y=-1.0, keep=True, rh=(.30, .24, -.30), look=.5, gaze=(.9, 0), mouth='smile', brow=.5)), (w, .3, X(gaze=(.6, .8), mouth='o', brow=1.1, eye=1.25)), (stuck, .02, X(x=400, y=-1.0, keep=True, rh='scratch', lh='cheek', worry=.8, look=0, gaze=(.2, .8), eye=1, mouth='wavy'))])
    eng.play([(0, 0, X(x=200.72, y=-1.0, lh='rest', rh='hip', look=-.4, gaze=(-.8, 0), mouth='flat')), (hot, .3, X(lh='point', brow=.8, mouth='o')), (w, .3, X(lh='up', brow=1))])
    def f(t):
        i = go(t, D, (-1, 0, 1.75, 5.7, 5.2), (got, .10, 1.62, 4.6, 4.1), (e, 200, 1.75, 6.0, 5.6), (stuck, 400, 1.68, 4.9, 4.3)); raju.pose(t)
        if i < 2: grid('g', t, 0, .58, 10, -.3, YEL, '?', step=0) if i == 0 else magnifier('mg', raju.R, 1.25, 'crumb'); title('10 यूनिट गायब!', t, -.2, got, WHT, RED, .13); title('चोर पकड़ लिया!', t, got, e, WHT, GRN, .13); tag('सबूत: समोसे का टुकड़ा', 0, .635, .08, WHT, INK, pop(t, got + .5))
        elif i == 2:
            eng.pose(t); magnifier('mg', raju.R, .9, ''); title('इंजीनियर का सवाल', t, e, w, INK, YEL, .11); title('तार गरम कैसे हुए?', t, w, 1e9, WHT, ORG, .115); s = pop(t, w)
            if s: line('w1', (198.5, .4, 3.05), (201.5, .4, 3.05), .05 * s, INK); [warm(f'wm{j}', (198.95 + .53 * j, .3, 3.05), t + j * .4, 1.0, 3) for j in range(5)]
        else: magnifier('mg', raju.L + V((-.12, -.12, -.35)), .8, ''); title('जासूस फँस गया!', t, stuck, 1e9, WHT, RED, .125); [T('?', -.36 + .24 * j, .58 + .05 * math.sin(t * 5 + j), .20, INK, pop(t, stuck + .12 * j), k=f'q{j}') for j in range(4)]
    return f, [(0, 'error'), (got, 'tada'), (e, 'whoosh'), (w, 'zap'), (w + .5, 'boing'), (stuck, 'sad')]

def s3(c, D):       # warm wires; four of the ten units
    studio(0, '#dcebfa', '#c3d5e6'); studio(200, '#fdf0d5', '#e9d3a6'); res, tech, guess, four, six, th = c('प्रतिरोध') - .08, c('इसे तकनीकी') - .06, c('चलो, हमारी') - .06, c('चार यूनिट') - .08, c('छह अभी') - .06, c('क्या अब') - .06
    raju.play([(0, 0, X(x=0, y=-1.4, rh='present', lh='hip', gaze=(.2, .8), brow=.6)), (res, .3, X(rh='open', lh='open', brow=1, mouth='o')), (tech, .3, X(rh='up', lh='hip', mouth='smile', gaze=(0, 0))), (guess, .02, X(x=200, y=-1.0, keep=True, lh='present', rh='hip', gaze=(-.2, .8))), (four, .3, X(lh='up', mouth='grin', brow=.9)), (six, .3, X(lh='open', rh='open', mouth='flat', brow=.5)), (th, .3, X(rh=(.12, .36, .0), lh='hip', gaze=(0, 0), brow=1.2, mouth='grin', lean=.08))])
    def f(t):
        i = go(t, D, (-1, 0, 2.00, 7.4, 6.9), (guess, 200, 1.75, 5.9, 5.4)); raju.pose(t)
        if i == 0:
            pole('p1', (-1.45, .6, 0), 3.7, 1.1); pole('p2', (1.45, .6, 0), 3.7, 1.1, box=True); A, B_ = V((-1.45, .5, 3.66)), V((1.45, .5, 3.66)); [line(f'nw{g}', A + V((-1.2 if g < 0 else 0, .1, .02)), B_ + V((1.2 if g > 0 else 0, .1, .02)), .03, INK) for g in (-1, 1)]; flow('nf', [A - V((1.0, 0, 0)), B_ + V((1.0, 0, 0))], t, YEL, 1.3, .42, .085); h = ss(t, res, res + .5)
            if h > .02: [warm(f'nh{j}', A.lerp(B_, .12 + .19 * j) - V((0, .1, 0)), t + .37 * j, 1.5 * h, 3) for j in range(5)]
            title('तार में बिजली दौड़ी', t, -.2, res, INK, YEL, .11); title('कुछ बिजली = गर्मी!', t, res, tech, WHT, ORG, .115); title('तकनीकी नुकसान', t, tech, 1e9, WHT, RED, .125)
        else:
            hot = lambda k: k < 4 and t > four + .09 * k; grid('g', t, 0, .60, 10, guess, lambda k: HEAT if hot(k) else '#dfe6ee', lambda k: '' if hot(k) else '?', step=.03); title('चलो गिनते हैं', t, guess, four, INK, YEL, .125); title('गर्मी में गईं: 4', t, four, six, WHT, ORG, .125); title('6 अब भी गायब!', t, six, th, WHT, RED, .13); title('अब चोरी पक्की?', t, th, 1e9, INK, YEL, .12); memo('4: इंजीनियर का अंदाज़ा (काल्पनिक)', t, four, 1e9, .30)
            if t > th - .1: magnifier('mg', raju.R, .9, 'eye')
    return f, [(0, 'motor'), (res, 'zap'), (tech, 'stamp'), (guess, 'whoosh'), (four, 'ding'), (six, 'pop'), (th, 'boing')]

def s4(c, D):       # the game of dates, and what the check really proves
    studio(0, '#e3f3ea', '#c8dccf'); studio(200, '#e6e4fa', '#c9c6e6'); studio(400, '#ffd9cf', '#e8b0a0'); mv, dt, n92, sup, conf, sub_, ten = c('अगले महीने') - .08, c('तारीखें मिलाईं') - .06, c('नब्बे से') - .08, c('अब मान') - .06, c('चोरी की पुष्टि') - .08, c('सिर्फ़ घटाने') - .06, c('तो शुरू') - .06
    raju.play([(0, 0, X(x=0, y=-1.0, rh='present', lh='hip', gaze=(.4, .8), brow=.7)), (dt, .3, X(rh='chin', lh='present', gaze=(-.2, .8))), (n92, .3, X(rh='hip', lh='up', mouth='grin', brow=1, gaze=(0, 0))), (sup, .02, X(x=199.32, y=-1.0, keep=True, rh='chin', lh='hip', look=.4, gaze=(.7, .2), mouth='flat', brow=.6)), (conf, .3, X(rh='up', brow=1, mouth='o')), (sub_, .02, X(x=400, y=-1.0, keep=True, rh='palm', lh='palm', look=0, gaze=(0, 0), worry=.4, mouth='o')), (ten, .3, X(rh='cheek', lh='cheek', worry=.8, mouth='wavy', eye=1.35))])
    eng.play([(0, 0, X(x=200.72, y=-1.0, lh=(-.06, .42, -.05), rh='hip', look=-.3, gaze=(-.6, 0), mouth='flat')), (conf, .3, X(brow=.8))])
    def f(t):
        i = go(t, D, (-1, 0, 1.85, 6.2, 5.8), (sup, 200, 1.75, 6.0, 5.6), (sub_, 400, 1.75, 5.4, 4.9)); raju.pose(t)
        if i == 0:
            fl = ss(t, dt + .2, dt + 1.2); v = 92 if t > n92 + .4 else 90
            board('m1', (-.86, .25, 3.05), 1.45, 1.35, [(f'{v}', 0, -.06, .50 * pulse(t, n92 + .4, .2), GRN, 'c'), ('यूनिट', 0, -.46, .16, GREY, 'c')], bounce_up(t, -.2) or .001, top=('इस महीने', BLU)); board('m2', (.86, .25, 3.05), 1.45, 1.35, [('?', 0, -.16, .4 if t < .25 else 0, GREY, 'c')], bounce_up(t, -.05) or .001, top=('अगले महीने', PURP)); s = pop(t, .25); p = V((.86, .02, 2.95)).lerp(V((-.86, .02, 2.50)), fl) + V((0, -.3 * math.sin(PI * fl), .55 * math.sin(PI * fl)))
            if s: put('sl', ('card', 1.10, .38, .05), INK, p + V((0, .02, 0)), SOUTH, s); put('sm', ('card', 1.03, .31, .04), YEL, p, SOUTH, s); text3('sn', '2 यूनिट', INK, p + V((0, -.04, 0)), size=.21 * s)
            title('2 यूनिट कहाँ थीं?', t, -.2, mv, INK, YEL, .12); title('गलत महीने में!', t, mv, dt, WHT, RED, .125); title('तारीखें मिलाओ!', t, dt, n92 + .4, WHT, BLU, .12); title('90 से 92!', t, n92 + .4, sup, WHT, GRN, .15)
        elif i == 1:
            eng.pose(t); sheet('jr', t, sup + .1, [('4 यूनिट:', 0, .02, .13, INK, c('इन्हीं चार') - .08), ('चोरी पक्की', 0, -.12, .13, RED, conf)], .46, .98, .50, top=('कंपनी की जाँच', BLU)); title('मान लेते हैं...', t, sup, conf, INK, YEL, .125); title('जाँच से पता चला!', t, conf, sub_, WHT, GRN, .115); memo('सिर्फ़ इस कहानी में', t, conf, sub_, .15)
        else:
            sheet('sg', t, sub_, [('100 − 90 = 10', 0, .09, .15, INK, sub_), ('10 यूनिट चोरी?', 0, -.09, .125, RED, ten)], .45, 1.0, .42); title('सिर्फ़ घटाया, तो?', t, sub_, ten + .5, INK, YEL, .115); title('गलत इल्ज़ाम!', t, ten + .5, 1e9, WHT, RED, .14)
            if t > ten + .9: [hud(f'xx{g}', 'cube', RED, 0, .45, V((.46, .016, .01)) * pop(t, ten + .9), g * .38, 20) for g in (-1, 1)]
    return f, [(0, 'card'), (mv, 'error'), (dt + .2, 'whoosh'), (n92 + .4, 'ding'), (sup, 'whoosh'), (conf, 'stamp'), (sub_, 'paper'), (ten, 'boing'), (ten + .9, 'error')]

def s5(c, D):       # who pays? The meter at home, the regulator, two pockets
    studio(0, '#ffe1dc', '#e6b9b0'); studio(200, '#ece2f8', '#d0c2e2'); studio(400, '#fdf0d5', '#e9d3a6'); add, own, reg, who, yes, comp = c('तो क्या मेरे') - .06, c('आपके मीटर') - .06, c('कंपनी कितना') - .06, c('ये वहाँ') - .06, c('यानी मंज़ूर') - .06, c('और तय सीमा') - .06
    raju.play([(0, 0, X(x=0, y=-1.0, rh='point', lh='hip', brow=1.1, mouth='o', eye=1.15, lean=.08)), (add, .3, X(rh='cheek', lh='cheek', worry=.8, lean=0, gaze=(0, .7), mouth='wavy')), (own, .3, X(rh='up', lh='hip', worry=0, mouth='grin', gaze=(0, 0), brow=.8)), (reg, .02, X(x=199.32, y=-1.0, keep=True, rh='chin', lh='hip', look=.4, gaze=(.7, .3), eye=1, mouth='flat')), (yes, .02, X(x=400, y=-1.0, keep=True, lh='present', rh='hip', look=0, gaze=(-.3, .8), mouth='flat', brow=.6)), (comp, .3, X(rh='present', lh='hip', gaze=(.3, .8), mouth='smile'))])
    niy.play([(0, 0, X(x=200.72, y=-1.0, lh='rest', rh='hip', look=-.4, gaze=(-.8, 0), mouth='smile')), (who, .3, X(lh='up', brow=.8, mouth='grin'))])
    def f(t):
        i = go(t, D, (-1, 0, 1.68, 4.9, 4.5), (add, 0, 1.85, 6.1, 5.7), (reg, 200, 1.75, 6.0, 5.6), (yes, 400, 1.75, 6.0, 5.5)); raju.pose(t)
        if i == 0: title('अब असली सवाल!', t, -.2, add, WHT, RED, .125); burst(t, 0, YEL, 0, .1)
        elif i == 1:
            meter('mt', (-.02, .3, 3.02), '01842', 1.55); s = pop(t, add + .3, own + .1); s and tag('+4 यूनिट?', .30, .28, .10, WHT, RED, s * (1 + .05 * math.sin(t * 9))); title('चोरी उसकी, बिल मेरा?', t, add, own, WHT, RED, .10); title('मीटर सिर्फ़ आपके घर का!', t, own, 1e9, WHT, GRN, .10)
        elif i == 2: niy.pose(t); sheet('nr', t, reg, [('बिजली की दर में', 0, .10, .10, INK, reg), ('कितना खर्च जुड़े?', 0, -.04, .11, RED, reg + .3)] if t < who else [('बिजली नियामक', 0, .08, .125, PURP, who), ('तय करता है', 0, -.08, .11, INK, who + .1)], .45, 1.0, .40); title('दरें कौन तय करे?', t, reg, who, INK, YEL, .12); title('नियामक!', t, who, 1e9, WHT, PURP, .15)
        else:
            sheet('c1', t, yes, [('मंज़ूर खर्च:', 0, .055, .10, INK, yes), ('दरों पर असर संभव', 0, -.065, .098, RED, yes + .4)], .575, 1.0, .28); sheet('c2', t, comp, [('सीमा से ऊपर नुकसान:', 0, .055, .095, INK, comp), ('कंपनी के हिस्से भी', 0, -.065, .098, BLU, c('कंपनी के हिस्से') - .1)], .275, 1.0, .28); title('ग्राहक पर असर?', t, yes, comp, INK, YEL, .12); title('कंपनी पर भी!', t, comp, 1e9, WHT, BLU, .13); memo('हर राज्य के नियम अलग हैं', t, comp + .3, 1e9, .09)
    return f, [(0, 'zap'), (add, 'whoosh'), (add + .3, 'error'), (own, 'ding'), (reg, 'whoosh'), (who, 'stamp'), (yes, 'paper'), (comp, 'paper'), (c('कंपनी के हिस्से'), 'thud')]

def s6(c, D):       # case closed: 92, 8, 4 – and the message that was never sent
    studio(0, '#e6e4fa', '#c9c6e6'); studio(200, '#2f7de0', '#1f57a8'); studio(400, '#38b878', '#228a55'); b, los, q, ans, ten, ten2, ph = c('जाँच के') - .06, c('नुकसान आठ') - .06, c('चोरी कितनी') - .06, c('चार!') - .05, c('और मैंने') - .06, c('दस!') - .05, c('अच्छा हुआ') - .06
    raju.play([(0, 0, X(x=0, y=-1.0, rh='present', lh='hip', gaze=(.2, .8), brow=.7)), (los, .3, X(rh='open', lh='open', mouth='flat')), (q, .25, X(rh='chin', lh='hip', gaze=(0, 0), brow=1.2, mouth='o')), (ans, .2, X(rh='up', lh='up', mouth='grin', eye=1.2)), (ten, .02, X(x=200, y=-1.0, keep=True, rh='point', lh='hip', eye=1.1, mouth='o')), (ten2, .2, X(rh='cheek', lh='cheek', worry=.9, eye=1.4, mouth='wavy')), (ph, .02, X(x=399.45, y=-1.0, keep=True, rh=(.42, .36, .04), lh='brow', worry=.2, eye=1, look=.3, gaze=(.7, .1), mouth='grin', brow=.6))])
    def f(t):
        i = go(t, D, (-1, 0, 1.80, 6.0, 5.6), (ten, 200, 1.70, 5.0, 4.5), (ph, 400, 1.72, 5.4, 5.0)); raju.pose(t)
        if i == 0:
            card('cf', 0, .415, .80, .56, PAPER, pop(t, -.2), 3, .04)
            for k in range(100):
                s = pop(t, -.1 + .006 * k, d=.2); col = GRN if t > b and k < 92 else (HEAT if k < 96 else RED) if t > ans else ORG if t > los and k >= 92 else YEL if t < b else '#c3ccd6'
                if s: hud(f'd{k}', 'ball', col, -.337 + .075 * (k % 10), .640 - .050 * (k // 10), V((.021, .021, .006)) * s * (1.25 if t > los and k >= 92 else 1), layer=7)
            title('100 यूनिट आईं', t, -.2, b, WHT, BLU, .125); title('92 का बिल बना', t, b, los, WHT, GRN, .125); title('नुकसान: 8 यूनिट', t, los, q, WHT, ORG, .12); title('चोरी कितनी?', t, q, ans, INK, YEL, .14); title('सिर्फ़ 4!', t, ans, 1e9, WHT, RED, .17); burst(t, ans, YEL, 0, .2)
        elif i == 1: title('मैंने कितनी कही थी?', t, ten, ten2, INK, YEL, .105); title('10! सीधा इल्ज़ाम!', t, ten2, 1e9, WHT, RED, .12); T('10', 0, .53, .40, WHT, pop(t, ten2), k='tt'); burst(t, ten2, WHT, 0, .5)
        else: slip('pn', .22, .33, bounce_up(t, ph), 'मोहल्ला ग्रुप', '#12805c', [('चोर मिल गया!', .10, .07, INK), ('10 यूनिट!!', -.01, .08, INK), ('भेजा नहीं', -.16, .085, RED)]); title('बाल-बाल बचा!', t, ph, 1e9, WHT, GRN, .135)
    return f, [(0, 'rise'), (b, 'ding'), (los, 'pop'), (q, 'boing'), (ans, 'tada'), (ten, 'whoosh'), (ten2, 'error'), (ph, 'whoosh'), (ph + .4, 'beep')]

def s7(c, D):       # the question for the comments
    studio(0, '#ffd45e', '#e0a92f'); w = c('किस बात') - .06; raju.play([(0, 0, X(x=0, y=-1.0, rh='point', lh='hip', lean=.10, brow=1, mouth='o')), (w, .3, X(rh=(.12, .36, .0), lh='hip', lean=.16, brow=1.3, mouth='grin'))])
    def f(t):
        go(t, D, (-1, 0, 1.68, 4.9, 4.4), (w, 0, 1.62, 4.2, 3.8)); raju.pose(t); title('आपका पहला शक?', t, -.2, w, WHT, BLU, .125); title('चोर, तार या तारीख?', t, w, 1e9, WHT, RED, .11); tag('कमेंट में लिखो!', 0, .635, .095, INK, WHT, pop(t, .3) * (1 + .04 * math.sin(t * 7)))
        if t > w: magnifier('mg', raju.R, .9, 'eye')
    return f, [(0, 'whoosh'), (w, 'pop')]
SCENES = [s1, s2, s3, s4, s5, s6, s7]
