# SPDX-License-Identifier: GPL-3.0-or-later
"""E07: 100 units came in, 90 were billed. Detective Raju learns that a subtraction is not proof of theft."""
import facts
from props2 import *
F = facts.e07(); LEADS = {1: .3}; TAILS = {1: .7, 2: .5, 6: .9}; MOOD = {1: (.9, .5, .8, .5), 2: (.8, .5, .6, .3), 3: (.8, .6, .5, .3), 4: (.8, .5, .6, .3), 5: (.8, .5, .5, .3), 6: (.9, .8, .7, .5)}
eng = Friend('eng', '#2f7de0', ('helmet', 'moustache')); niy = Friend('niy', '#7a55c7', ('glasses',)); HEAT = '#ff8a3c'
def s1(c, D):
    street(0); studio(200, '#e6e4fa', '#c9c6e6'); allb, ten, thief, e, warm_, stuck = c('सबके बिल') - .1, c('दस यूनिट') - .1, c('मैंने सोचा') - .1, c('फिर इंजीनियर') - .1, c('राजू') - .1, c('बस') - .1
    raju.play([(0, 0, X(x=-1.7, y=-2.9, rh=(.14, .34, -.02), lh='hip', look=.4, gaze=(.8, .2), brow=.6, lean=.08, crouch=.12)), (ten, .3, X(brow=1.2, eye=1.35, mouth='o', crouch=0, lean=0)), (thief, .02, X(x=199.0, y=-1.0, keep=True, rh=(.52, .28, -.22), lh='hip', look=.45, gaze=(.9, -.2), mouth='grin', eye=1, brow=.4)), (e, .4, X(look=.6, gaze=(.9, 0), mouth='flat', rh=(.34, .18, -.56))), (stuck, .4, X(lh='scratch', worry=.7, look=0, gaze=(.2, .8), mouth='wavy'))])
    eng.play([(0, 0, X(x=201.3, y=-1.0, lh='hip', rh='rest', look=-.5, gaze=(-.8, 0))), (warm_, .4, X(lh='point', brow=.8, mouth='o')), (stuck, .4, X(lh='chin', rh='hip', mouth='smile'))])
    def f(t):
        i = shots(t, D, (-1, (.2, -10.0, 2.0), (.2, 0, 1.55), (.2, -9.3, 1.95), (.2, 0, 1.55)), (thief, (200.0, -4.6, 1.8), (199.75, 0, 1.36), (200.0, -4.1, 1.75), (199.75, 0, 1.36)), (e, (200.2, -6.0, 1.85), (200.2, 0, 1.38), (200.2, -5.5, 1.8), (200.2, 0, 1.40)))
        raju.pose(t)
        if i == 0:
            magnifier('mg', raju.R, 1.0, 'eye'); s1_, s2_ = pop(t, .25), pop(t, allb); s1_ and board('a', (.55, -2.6, 1.75), 1.30, 1.25, [('100', 0, .04, .46, BLU, 'c'), ('यूनिट', 0, -.38, .17, GREY, 'c')], s1_, top=('मोहल्ले में आई', BLU)); s2_ and board('b', (2.05, -2.6, 1.75), 1.30, 1.25, [('90', 0, .04, .46, GRN, 'c'), ('यूनिट', 0, -.38, .17, GREY, 'c')], s2_, top=('बिलों में मिली', GRN)); tag('10 यूनिट गायब!', .35, .82, .19, WHT, RED, pop(t, ten)); note('पूरी कहानी और मोहल्ला काल्पनिक', t, .3)
        elif i == 1: magnifier('mg', raju.R, 1.25, 'crumb'); tag('चोर पकड़ लिया!', .62, .72, .15, INK, YEL, pop(t, thief + .2)); s = pop(t, thief + .5); tag('सबूत: समोसे का टुकड़ा', .62, .44, .085, WHT, INK, s)
        else:
            eng.pose(t); magnifier('mg', raju.R, .9 , '', 0); tag('तार गरम कैसे हुए?', 0, .82, .16, WHT, ORG, pop(t, c('तार गरम') - .1)); s = pop(t, c('तार गरम'))
            if s: line('w1', (199.4, .6, 1.62), (201.0, .6, 1.62), .045 * s, INK); [warm(f'wm{j}', (199.7 + .5 * j, .5, 1.66), t + j * .4, 1.1) for j in range(3)]
    return f, [(.25, 'card'), (allb, 'card'), (ten, 'error'), (thief, 'tada'), (e, 'whoosh'), (c('तार गरम'), 'boing'), (stuck, 'slide')]

def net(t, x=0, hot=0., txt=''):
    """The invented feeder: a source, two poles with a transformer, three houses."""
    put('sb', 'cube', '#5c86b8', (x - 1.25, .5, .55), sc=(.80, .60, 1.10)); put('sr', 'cube', '#40648f', (x - 1.25, .5, 1.13), sc=(.90, .70, .08)); text3('st', 'सप्लाई', WHT, (x - 1.25, .18, .80), size=.17); text3('sn', '100', YEL, (x - 1.25, .18, .50), size=.28); pole('p1', (x - .35, .6, 0), 2.2); pole('p2', (x + .75, .6, 0), 2.2, box=True)
    A, B_, C_, E_ = V((x - 1.25, .55, 1.16)), V((x - .35, .6, 2.18)), V((x + .75, .6, 2.18)), V((x + 1.45, .4, 1.06)); [line(f'nw{j}', a, b, .022, INK) for j, (a, b) in enumerate(((A, B_), (B_, C_), (C_, E_)))]
    for j, (hx, hy) in enumerate(((1.62, .5), (2.42, .1), (3.15, .55))): hut(f'h{j}', (x + hx, hy, 0), .92, ('#ffe1b0', '#d7ecd9', '#f7d3df')[j], ('#d9683a', '#3f8f6b', '#b34d7a')[j]); line(f'hw{j}', (x + hx - (.75 if j else .17), hy, 1.02), (x + hx, hy, 1.02), .016, INK) if j else None
    flow('nf', [A, B_, C_, E_], t, YEL, 1.2, .42, .065)
    if hot > 0: [warm(f'nh{j}', p, t + .37 * j, 1.25 * hot, 3) for j, p in enumerate((B_.lerp(C_, .32), B_.lerp(C_, .68), A.lerp(B_, .55)))]

def s2(c, D):
    studio(0, '#dcebfa', '#c3d5e6'); studio(200, '#fdf0d5', '#e9d3a6'); res, tr, tech, no, st, clue, six, th = c('प्रतिरोध') - .1, c('ट्रांसफ़ॉर्मर में') - .1, c('इसे तकनीकी') - .1, c('यानी किसी') - .1, c('चलो') - .1, c('दस में से') - .1, c('छह अभी') - .1, c('क्या अब') - .1
    raju.play([(0, 0, X(x=-2.35, y=-.7, rh='present', lh='hip', look=.5, gaze=(.9, .3), brow=.6)), (res, .4, X(rh='cheek', mouth='o', brow=1)), (tr, .4, X(rh='point', mouth='smile', brow=.7)), (tech, .4, X(rh='up')), (no, .4, X(rh='palm', lh='open', look=.2, gaze=(.3, 0), brow=.8)), (st, .02, X(x=200, y=-1.0, keep=True, lh='present', rh='hip', look=0, gaze=(0, .4), brow=.5)), (clue, .4, X(lh='up', mouth='grin', look=-.4, gaze=(-.6, .5))), (six, .4, X(lh='hip', rh=(.16, .34, .0), look=.4, gaze=(.7, .4), mouth='flat')), (th, .4, X(rh=(.12, .36, .0), look=0, gaze=(0, 0), brow=1.1, mouth='grin', lean=.07))])
    def f(t):
        i = shots(t, D, (-1, (.35, -8.0, 2.0), (.35, 0, 1.42), (.35, -7.5, 1.95), (.35, 0, 1.42)), (tr - .1, (.95, -5.6, 2.1), (1.0, 0, 1.62), (.95, -5.2, 2.05), (1.0, 0, 1.62)), (no, (.35, -8.0, 2.0), (.35, 0, 1.42), (.35, -7.6, 1.95), (.35, 0, 1.42)), (st, (200, -7.2, 1.9), (200, 0, 1.66), (200, -6.7, 1.85), (200, 0, 1.70)))
        raju.pose(t)
        if i < 3:
            net(t, .1, ss(t, res, res + .4)); warm('th', (.75 + .1, .40, 1.86), t, 1.7, 4) if t > tr else None; tag('कुछ ऊर्जा = गर्मी', .1, .84, .15, WHT, ORG, pop(t, c('गर्मी') - .15, tr)); tag('ट्रांसफ़ॉर्मर में भी', .1, .84, .14, WHT, ORG, pop(t, tr + .1, tech)); tag('तकनीकी नुकसान', .1, .84, .17, INK, YEL, pop(t, tech + .1, no)); tag('100 चलीं, पर 100 पहुँचीं नहीं', .1, .84, .14, WHT, BLU, pop(t, c('तो भी सौ') - .1)); tag('चोरी के बिना भी', .1, .62, .10, INK, WHT, pop(t, c('चोरी न') - .1))
        else:
            for k in range(10):
                s = pop(t, st + .05 + .06 * k); hot = k < 4 and t > clue - .3 + .1 * k; x, z = 200 + (k % 5 - 2) * .62, 2.62 - .46 * (k // 5)
                if s: token(f'k{k}', (x, .1, z), 1.2 * s, HEAT if hot else '#dfe6ee', '' if hot else '?'); warm(f'kw{k}', (x, .05, z + .05), t + k * .3, .55, 2) if hot else None
            magnifier('mg', raju.R, .95, 'eye' if t > th else '') if t > six + .1 else None; tag('गर्मी: 4 (अंदाज़ा)', -.92, -.72, .125, WHT, ORG, pop(t, c('चार यूनिट') - .1)); tag('बाकी: 6 ?', .98, -.72, .14, WHT, INK, pop(t, six)); tag('अब चोरी पकड़ी?', .0, .88, .12, WHT, RED, pop(t, th))
    return f, [(res, 'zap'), (tr, 'pop'), (tech + .1, 'stamp'), (no, 'whoosh'), (st, 'pop'), (st + .3, 'pop'), (clue, 'ding'), (six, 'pop'), (th, 'boing')]

def s3(c, D):
    studio(0, '#e3f3ea', '#c8dccf'); studio(200, '#e6e4fa', '#c9c6e6'); mv, dt, n92, four, sup, conf, sub_, wrong = c('अगले महीने') - .1, c('तारीखें') - .1, c('नब्बे से') - .1, c('अभी भी') - .1, c('अब मान') - .1, c('चोरी की पुष्टि') - .2, c('सिर्फ़ घटाने') - .1, c('तो शुरू') - .1
    raju.play([(0, 0, X(x=0, y=-.9, lh='hip', rh='present', look=.4, gaze=(.8, .2), brow=.6)), (dt, .4, X(rh='chin', lh='present', look=-.1, gaze=(0, .3))), (n92, .4, X(rh='hip', lh='up', look=-.4, gaze=(-.8, .2), mouth='grin', brow=.9)), (four, .4, X(lh='open', rh='open', look=0, gaze=(0, 0), mouth='flat', brow=.5)), (sup, .02, X(x=198.5, y=-.9, keep=True, lh='hip', rh='present', look=.5, gaze=(.8, .1))), (conf, .4, X(rh='up', brow=.9)), (sub_, .4, X(rh='palm', lh='palm', look=0, gaze=(0, 0), worry=.4, mouth='o')), (wrong, .4, X(rh='cheek', lh='cheek', worry=.8, mouth='wavy', eye=1.3))])
    eng.play([(0, 0, X(x=201.75, y=-.9, lh='present', rh='hip', look=-.4, gaze=(-.8, 0), mouth='smile')), (sub_, .4, X(lh='chin', brow=.7))])
    def f(t):
        i = shots(t, D, (-1, (0, -7.0, 1.95), (0, 0, 1.46), (0, -6.5, 1.9), (0, 0, 1.46)), (sup, (200.1, -6.4, 1.9), (200.1, 0, 1.46), (200.1, -5.9, 1.85), (200.1, 0, 1.46)), (sub_, (199.6, -5.4, 1.8), (199.6, 0, 1.46), (199.6, -4.9, 1.75), (199.6, 0, 1.46)))
        raju.pose(t)
        if i == 0:
            fl = ss(t, dt + .3, dt + 1.3); v = 92 if t > n92 + .5 else 90
            board('m1', (-1.80, .25, 1.62), 1.75, 1.85, [(f'{v}', 0, .12, .52 * pulse(t, n92 + .5, .2), GRN, 'c'), ('यूनिट का बिल', 0, -.36, .15, GREY, 'c')], pop(t, .05), top=('यह महीना', BLU)); board('m2', (1.80, .25, 1.62), 1.75, 1.85, [('अगले बिल में', 0, .30, .14, GREY, 'c')], pop(t, .2), top=('अगला महीना', PURP))
            s = pop(t, c('दो यूनिट') - .1); p = V((1.80, .10, 1.42)).lerp(V((-1.80, .10, .92)), fl) + V((0, -.9 * math.sin(PI * fl), 1.05 * math.sin(PI * fl)))
            if s: put('sl', ('card', 1.02, .34, .05), INK, p + V((0, .02, 0)), SOUTH, s); put('sm', ('card', .96, .28, .04), YEL, p, SOUTH, s); text3('sn', '2 यूनिट', INK, p + V((0, -.03, 0)), size=.18 * s)
            tag('गलत महीने में!', 1.02, .84, .125, WHT, RED, pop(t, mv, dt)); tag('सही अवधि में 92 यूनिट', 0, .86, .16, WHT, GRN, pop(t, n92 + .5, four)); tag('अभी भी 4 यूनिट का सवाल', 0, .86, .15, INK, YEL, pop(t, four)); [token(f'q{k}', ((k - 1.5) * .42, .1, 2.44), 1.05 * pop(t, four + .1 * k), '#dfe6ee', '?') for k in range(4) if pop(t, four + .1 * k)]
        elif i == 1:
            eng.pose(t); s = pop(t, sup + .2); s and board('rp', (200.15, .2, 1.55), 1.95, 1.75, [('4 यूनिट', 0, .22, .30 * pop(t, c('इन्हीं चार') - .1), INK, 'c'), ('चोरी की पुष्टि', 0, -.12, .20 * pop(t, conf), RED, 'c'), ('(सिर्फ़ इस कहानी में)', 0, -.48, .12, GREY, 'c')], s, top=('बिजली कंपनी की जाँच', INK)); tag('मान लेते हैं...', 0, .86, .13, INK, YEL, pop(t, sup + .1, conf)); tag('पता चला: जाँच से', 0, .86, .15, WHT, GRN, pop(t, c('ये बात हमें') - .1))
        else:
            s = pop(t, wrong); board('cp', (200.35, -.2, 1.62), 1.35, 1.15, [('100 − 90', 0, .08, .20, INK, 'c'), ('= 10 चोरी?', 0, -.24, .20 * pop(t, wrong), RED, 'c')], 1, top=('सिर्फ़ घटाया', RED)); tag('घटाना सबूत नहीं है', 0, .84, .17, WHT, RED, pop(t, wrong + .7)); strike('xx', (199.80, -.32, 1.30), (200.90, -.32, 1.46), t, wrong + 1.2, w=.018)
    return f, [(.05, 'card'), (.2, 'card'), (c('दो यूनिट'), 'paper'), (mv, 'error'), (dt + .3, 'whoosh'), (n92 + .5, 'ding'), (four, 'pop'), (sup, 'whoosh'), (conf, 'stamp'), (wrong, 'error'), (wrong + 1.2, 'pen')]

def s4(c, D):
    studio(0, '#dcebfa', '#c3d5e6'); studio(200, '#e6f5df', '#cadfbf'); studio(400, '#fdf0d5', '#e9d3a6'); pay, rec, nom, ex, came, pct, not_, atc, eff = c('लेकिन पैसे') - .1, c('बिजली तो') - .1, c('फिर भी') - .1, c('एक अलग') - .1, c('नौ सौ') - .1, c('वसूली हुई') - .1, c('इससे ये') - .1, c('जब आप') - .1, c('बिल बनने') - .1
    raju.play([(0, 0, X(x=0, y=-.9, lh='present', rh='present', brow=.7)), (pay, .4, X(lh='rest', rh='open', look=.5, gaze=(.8, .1), worry=.4, mouth='flat')), (rec, .4, X(lh='present', rh='hip', look=-.5, gaze=(-.8, .1), worry=0, mouth='smile')), (nom, .4, X(rh='open', lh='hip', look=.5, gaze=(.8, .1), worry=.5, mouth='wavy')), (ex, .02, X(x=198.3, y=-.9, keep=True, rh='present', lh='hip', worry=0, look=.5, gaze=(.8, .2), mouth='smile')), (pct, .4, X(rh='up', brow=.8)), (not_, .4, X(rh='palm', lh='palm', look=0, gaze=(0, 0), brow=.8, mouth='o')), (atc, .02, X(x=400, y=-.9, keep=True, lh='chin', rh='hip', look=0, gaze=(0, .4), brow=.6, mouth='flat')), (eff, .4, X(lh='present', rh='present', mouth='smile'))])
    def f(t):
        i = shots(t, D, (-1, (0, -6.8, 1.9), (0, 0, 1.42), (0, -6.3, 1.85), (0, 0, 1.42)), (ex, (200, -6.6, 1.9), (200, 0, 1.44), (200, -6.0, 1.85), (200, 0, 1.44)), (atc, (400, -6.8, 1.9), (400, 0, 1.46), (400, -6.2, 1.85), (400, 0, 1.46)))
        raju.pose(t)
        if i == 0:
            board('e', (-1.75, .2, 1.50), 1.75, 1.75, [('मीटर की रीडिंग', 0, .28, .16, INK, 'c'), ('दर्ज हो गई', 0, -.08, .20 * pop(t, rec), BLU, 'c'), ('यूनिट (kWh)', 0, -.52, .13, GREY, 'c')], pop(t, .05), top=('बिजली की कॉपी', BLU)); board('m', (1.75, .2, 1.50), 1.75, 1.75, [('बिल का पैसा', 0, .28, .16, INK, 'c'), ('अभी नहीं आया', 0, -.08, .19 * pop(t, pay + .3), RED, 'c'), ('रुपये (₹)', 0, -.52, .13, GREY, 'c')], pop(t, .3), top=('पैसे की कॉपी', GRN)); tag('यूनिट अलग, रुपये अलग', 0, .86, .15, INK, YEL, pop(t, nom + .1))
        elif i == 1:
            for k in range(10):
                s = pop(t, ex + .7 + .06 * k); x, z = 199.55 + .47 * (k % 5), 2.02 - .52 * (k // 5); got = t > came + .10 * k and k < 9
                if s: put(f'o{k}', 'rod', '#d5dde6', (x, .25, z), FACE, (.21 * s, .21 * s, .03), False); coin(f'c{k}', (x, .1, z), s=.20 * s * pop(t, came + .10 * k)) if got else None
            tag('बिल: ₹1,000', -.55, .84, .15, WHT, BLU, pop(t, c('हज़ार रुपये') - .1, not_)); tag('आए: ₹900', .62, .84, .15, WHT, GRN, pop(t, came, not_)); tag('वसूली 90%', .52, -.38, .17, INK, YEL, pop(t, pct)); tag('10% वसूली कम ≠ 10% चोरी', 0, .84, .15, WHT, RED, pop(t, not_ + .4)); note('अलग मिसाल: एक सिक्का = ₹100', t, ex + .5)
        else: tag('AT&C लॉस', 0, .84, .19, WHT, PURP, pop(t, atc + .3)); s1_, s2_ = pop(t, eff), pop(t, c('पैसे की वसूली') - .1); s1_ and board('x1', (398.35, .2, 1.45), 1.70, 1.20, [('बिजली का कितना', 0, .12, .16, INK, 'c'), ('बिल बना?', 0, -.16, .19, BLU, 'c')], s1_, top=('1', BLU)); s2_ and board('x2', (401.65, .2, 1.45), 1.70, 1.20, [('बिल का कितना', 0, .12, .16, INK, 'c'), ('पैसा आया?', 0, -.16, .19, GRN, 'c')], s2_, top=('2', GRN)); tag('+', 0, .30, .2, WHT, INK, 0); source('National Power Portal, शब्दावली', t, atc + .5)
    return f, [(.05, 'card'), (.3, 'card'), (pay + .3, 'error'), (rec, 'pen'), (nom + .1, 'pop'), (ex, 'whoosh'), (came, 'coin'), (came + .4, 'coin'), (came + .8, 'coin'), (pct, 'ding'), (not_ + .4, 'boing'), (atc + .3, 'card'), (eff, 'pop'), (c('पैसे की वसूली'), 'pop')]

def s5(c, D):
    street(0); studio(200, '#ece2f8', '#d0c2e2'); studio(400, '#fdf0d5', '#e9d3a6'); add, own, reg, dl, over, tgt, act, diff, yes, comp, st = c('तो क्या मेरे') - .1, c('आपके मीटर') - .1, c('कंपनी कितना') - .1, c('मिसाल के') - .1, c('लक्ष्य से ज़्यादा') - .1, c('अपनी गली') - .1, c('सही महीने') - .1, c('लक्ष्य से दो') - .1, c('यानी मंज़ूर') - .1, c('और तय सीमा') - .1, c('आपके राज्य') - .1
    raju.play([(0, 0, X(x=-1.5, y=-3.0, lh='hip', rh='open', brow=.9, look=.1)), (add, .4, X(rh='present', lh='cheek', worry=.7, look=.5, gaze=(.8, .2), mouth='wavy')), (own, .4, X(rh='point', lh='hip', worry=0, mouth='smile', brow=.5)), (reg, .02, X(x=198.4, y=-.9, keep=True, rh='chin', lh='hip', look=.5, gaze=(.8, .1), mouth='flat')), (dl, .4, X(rh='present', brow=.7)), (over, .4, X(rh='point', brow=.9)), (tgt, .02, X(x=398.1, y=-.9, keep=True, rh='present', look=.5, gaze=(.8, .3), brow=.5, mouth='smile')), (diff, .4, X(rh='up', brow=1, mouth='o')), (yes, .02, X(x=200, y=-.9, keep=True, lh='present', rh='rest', look=-.4, gaze=(-.8, .2), mouth='flat', brow=.5)), (comp, .4, X(rh='present', lh='hip', look=.4, gaze=(.8, .2))), (st, .4, X(rh='palm', lh='open', look=0, gaze=(0, 0), brow=.8, lean=.05, mouth='smile'))])
    niy.play([(0, 0, X(x=201.6, y=-.9, lh='rest', rh='hip', look=-.4, gaze=(-.8, 0), mouth='smile')), (c('वहाँ का बिजली') - .1, .4, X(lh='up', brow=.7))])
    def f(t):
        i = shots(t, D, (-1, (.1, -9.4, 1.95), (.1, 0, 1.55), (.1, -8.9, 1.9), (.1, 0, 1.55)), (reg, (200.1, -6.0, 1.9), (200.1, 0, 1.44), (200.1, -5.6, 1.85), (200.1, 0, 1.44)), (dl, (200.2, -6.0, 1.9), (200.2, 0, 1.46), (200.2, -5.4, 1.85), (200.2, 0, 1.46)), (tgt, (400, -6.6, 1.9), (400, 0, 1.46), (400, -6.0, 1.85), (400, 0, 1.46)), (yes, (200, -6.8, 1.9), (200, 0, 1.46), (200, -6.2, 1.85), (200, 0, 1.46)))
        raju.pose(t)
        if i == 0:
            meter('mt', (.55, -2.4, 1.62), '01842', 1.5); s = pop(t, add + .5, own + .4); s and board('b4', (2.10, -2.6, 1.70), 1.30, 1.15, [('+4', 0, .02, .44, RED, 'c'), ('यूनिट?', 0, -.36, .16, INK, 'c')], s, top=('मेरा बिल', RED)); tag('किसी की चोरी, मेरे मीटर में?', 0, .84, .14, WHT, RED, pop(t, add, own)); tag('आपका मीटर = आपके घर की रीडिंग', 0, .84, .135, WHT, GRN, pop(t, own + .1))
        elif i == 1: niy.pose(t); s = pop(t, c('वहाँ का बिजली') - .1); tag('दरों में कितना खर्च जुड़े?', 0, .86, .14, INK, YEL, pop(t, reg + .3, c('वहाँ का बिजली') - .1)); s and board('rg', (200.1, .3, 1.75), 1.45, .80, [('तय करता है', 0, -.16, .19, INK, 'c')], s, top=('बिजली नियामक', PURP)); 
        elif i == 2: board('dr', (201.0, .15, 1.50), 2.15, 1.85, [('नुकसान का लक्ष्य तय', 0, .34, .165 * pop(t, c('वितरण के') - .1), INK, 'c'), ('लक्ष्य से ज़्यादा नुकसान:', 0, -.05, .15 * pop(t, over), INK, 'c'), ('असर कंपनी के खाते में', 0, -.34, .175 * pop(t, c('कंपनी को उठाना') - .1), RED, 'c'), ('ऐतिहासिक उदाहरण', 0, -.72, .12, GREY, 'c')], pop(t, dl), top=('दिल्ली • 2017 के नियम 159–161', INK)); source('DERC टैरिफ़ रेगुलेशन 2017, नियम 158–161', t, dl + .4)
        elif i == 3:
            for x, v, t0, col, nm_ in ((399.5, 6, tgt + .4, BLU, 'काल्पनिक लक्ष्य'), (401.2, 8, act + .3, RED, 'नुकसान निकला')):
                u = ss(t, t0, t0 + .8)
                for k in range(v):
                    s = pop(t, t0 + .1 * k); s and put(f'bk{v}{k}', 'cube', col if k < 6 else ORG, (x, .1, .16 + .205 * k), sc=(.78 * s, .5 * s, .18 * s))
                if t > t0: text3(f'bv{v}', f'{v}%', INK, (x, -.2, .20 + .205 * v + .14), size=.30); text3(f'bn{v}', nm_, INK, (x, -.55, .02), size=.001)
            tag('काल्पनिक लक्ष्य', -.18, -.86, .10, WHT, BLU, pop(t, tgt + .4)); tag('नुकसान निकला', .70, -.86, .10, WHT, RED, pop(t, act + .3)); tag('2 प्रतिशत अंक ज़्यादा', .25, .84, .16, WHT, ORG, pop(t, diff))
        else:
            s1_, s2_ = pop(t, yes + .1), pop(t, comp); s1_ and board('w1', (198.2, .2, 1.52), 1.75, 1.50, [('मंज़ूर खर्च', 0, .16, .22, INK, 'c'), ('दरों पर असर', 0, -.18, .165, GREY, 'c'), ('हो सकता है', 0, -.44, .15, GREY, 'c')], s1_, top=('ग्राहक', BLU)); s2_ and board('w2', (201.8, .2, 1.52), 1.75, 1.50, [('सीमा से ऊपर', 0, .16, .20, RED, 'c'), ('का नुकसान', 0, -.12, .20, RED, 'c'), ('हिस्से आ सकता है', 0, -.44, .15, GREY, 'c')], s2_, top=('कंपनी', RED)); tag('अपने राज्य का टैरिफ़ आदेश देखिए', 0, .86, .145, INK, YEL, pop(t, st + .1))
    return f, [(add, 'error'), (own + .1, 'ding'), (reg, 'whoosh'), (c('वहाँ का बिजली'), 'stamp'), (dl, 'card'), (over, 'pop'), (c('कंपनी को उठाना'), 'thud'), (tgt, 'whoosh'), (tgt + .5, 'rise'), (act + .4, 'rise'), (diff, 'boing'), (yes, 'card'), (comp, 'card'), (st + .1, 'pop')]

def s6(c, D):
    studio(0, '#e6e4fa', '#c9c6e6'); street(200); a, b, q, ans, ten, ph, you = c('हमारे मोहल्ले') - .1, c('जाँच के') - .1, c('नुकसान आठ') - .1, c('चार!') - .05, c('और मैंने') - .1, c('अच्छा हुआ') - .1, c('आपको सबसे') - .1
    raju.play([(0, 0, X(x=-1.9, y=-.9, rh='up', lh='hip', brow=.8, look=.2)), (a, .4, X(rh='present', look=.5, gaze=(.8, .2))), (q, .4, X(rh='chin', look=.1, gaze=(0, 0), brow=1.1, mouth='o')), (ans, .3, X(rh='up', mouth='grin', brow=1)), (ten, .4, X(rh='cheek', worry=.6, mouth='wavy', look=0)), (ph, .02, X(x=199.1, y=-3.0, keep=True, worry=0, rh=(.22, .40, -.08), lh='brow', look=.3, gaze=(.6, -.4), mouth='smile')), (you, .4, X(rh='point', lh='hip', look=0, gaze=(0, 0), mouth='grin', brow=.7)), (you + 1.6, .4, X(rh=(.10, .32, .02)))])
    def f(t):
        i = shots(t, D, (-1, (0, -6.8, 1.9), (0, 0, 1.46), (0, -6.2, 1.85), (0, 0, 1.46)), (ph, (199.9, -7.6, 1.85), (199.9, 0, 1.52), (199.9, -7.1, 1.8), (199.9, 0, 1.52)))
        raju.pose(t)
        if i == 0:
            s = pop(t, .05); board('cf', (.75, .2, 1.46), 3.0, 1.95, [], s, top=('केस फ़ाइल: 10 यूनिट', INK))
            for k in range(100):
                sk = pop(t, a + .008 * k, d=.2); x, z = -.42 + .165 * (k % 10), 2.02 - .145 * (k // 10); col = GRN if t > b and k < 92 else HEAT if t > ans + .15 and k < 96 else RED if t > ans else YEL if t < b else '#c3ccd6'
                if sk: put(f'd{k}', 'rod', col, (x, .08, z), FACE, (.066 * sk, .066 * sk, .03), False)
            for j, (txt, col, t0) in enumerate((('बिल: 92', GRN, b + .1), ('गर्मी: 4', HEAT, ans + .5), ('साबित चोरी: 4', RED, ans))): s = pop(t, t0); s and text3(f'r{j}', txt, col, (1.72, .02, 1.86 - .36 * j), size=.135 * s)
            tag('चोरी कितनी साबित हुई?', 0, .86, .16, WHT, RED, pop(t, c('चोरी कितनी') - .1, ans)); countdown(t, c.end('साबित हुई') , max(.6, ans - c.end('साबित हुई')), -.95, .52); tag('चार!', 0, .86, .22, WHT, GRN, pop(t, ans, ten)); tag('मैंने कहा था: 10', 0, .86, .16, INK, YEL, pop(t, ten + .1))
        else:
            if t < you + .1 or 1: s = pop(t, ph + .1, you + 1.2); s and phone('pn', (200.45, -3.7, 1.66), SOUTH, 1.35 * s, [('चोर मिल गया!', .16, .052, INK, None), ('10 यूनिट!!', .05, .062, INK, None), ('भेजा नहीं', -.13, .066, WHT, RED)], 'मोहल्ला ग्रुप', 0)
            if t > you + 1.5: SAMOSA.put('sf', raju.R + V((0, -.10, .02)), 0, 1.3)
            tag('आपको किस पर शक हुआ था?', 0, .84, .155, WHT, BLU, pop(t, you + .1))
    return f, [(.05, 'paper'), (a, 'rise'), (b, 'ding'), (c('चोरी कितनी'), 'pop'), (ans, 'tada'), (ans + .5, 'pop'), (ten + .1, 'slide'), (ph, 'whoosh'), (ph + .8, 'wash'), (you + .1, 'pop')]

def thumb(c, D):
    studio(0, '#ffe08a', '#e8bd55'); raju.play([(0, 0, X(x=-1.45, y=-1.3, rh=(.46, .30, .02), lh='hip', look=.25, gaze=(.7, 0), eye=1.3, brow=1.1, mouth='o'))])
    def f(t):
        CUTS[:] = [-1]; camera((0, -5.2, 1.7), (0, 0, 1.36)); raju.pose(0); magnifier('mg', raju.R, 1.05, 'eye'); board('a', (.80, .1, 1.18), 1.25, 1.35, [('100', 0, .02, .50, BLU, 'c'), ('आई', 0, -.42, .20, INK, 'c')], 1, top=('यूनिट', BLU)); board('b', (2.02, .1, 1.18), 1.25, 1.35, [('90', 0, .02, .54, RED, 'c'), ('बिल', 0, -.42, .20, INK, 'c')], 1, top=('यूनिट', RED)); tag('10 यूनिट गायब!', .42, .80, .27, WHT, RED)
    return f, []
SCENES = [s1, s2, s3, s4, s5, s6]
