# SPDX-License-Identifier: GPL-3.0-or-later
"""E10: the samosa bet. 30 minutes at 1,600 W against 60 minutes at 600 W, then the real purchase and the guest room."""
import facts
from props2 import *
F = facts.e10(); LEADS = {1: .3}; TAILS = {1: .6, 4: .5, 6: 1.2}; MOOD = {1: (.9, .7, .8, .6), 2: (.8, .6, .5, .3), 3: (.8, .6, .5, .3), 4: (.9, .7, .7, .4), 5: (.9, .6, .5, .3), 6: (.9, .8, .7, .5)}
CA, CB = ORG, BLU; dk = Friend('dk', '#8a5cc0', ('moustache',)); d1, d2 = Friend('d1', '#e8703a', ('cap',)), Friend('d2', '#1f9d6b', ('long',))
Z = .92; turn = lambda t, v: 9 * v * t
def pair(t, x0, ra=1., rb=.45, s=1.15, dx=1.9, y=.3, ang=None):
    compressor('ca', (x0 - dx, y, 0), ra, ang(0) if ang else turn(t, 1.4) * (ra > 0), s, CA, 'A'); compressor('cb', (x0 + dx, y, 0), rb, ang(1) if ang else turn(t, .6), s, CB, 'B')
def s1(c, D):
    studio(0, '#fff0d6', '#e6cfa6'); a, b, who, me, dk_ = c('बाईं तरफ़') - .1, c('दाईं तरफ़') - .1, c('ज़्यादा बिजली') - .1, c('मैंने तो') - .1, c('अब दुकानदार') - .1; table(0, 0, -1.0, 1.15, .7, Z)
    raju.play([(0, 0, X(x=-.05, y=-.35, lh='rest', rh='up', mouth='grin', brow=.9)), (a, .4, X(lh='present', rh='hip', look=-.5, gaze=(-.8, .2), mouth='smile', brow=.5)), (b, .4, X(rh='present', lh='hip', look=.5, gaze=(.8, .2))), (who, .4, X(lh='chin', rh='hip', look=0, gaze=(0, 0), brow=1.1, mouth='o')), (me, .3, X(rh='present', lh='up', look=.5, gaze=(.8, .1), mouth='grin')), (dk_, .4, X(rh='chin', lh='hip', look=.6, gaze=(.9, 0), brow=.8, worry=.5, mouth='wavy'))])
    dk.play([(0, 0, X(x=1.35, y=-.8, look=-.4, gaze=(-.6, -.6), lh=(.10, .40, -.34), rh='hip', mouth='grin'))])
    def f(t):
        i = shots(t, D, (-1, (0, -7.2, 1.9), (0, 0, 1.40), (0, -6.6, 1.85), (0, 0, 1.40)), (who, (0, -6.4, 1.85), (0, 0, 1.40), (0, -6.0, 1.8), (0, 0, 1.40)), (dk_, (.55, -4.6, 1.8), (.55, 0, 1.44), (.55, -4.2, 1.75), (.55, 0, 1.44)))
        raju.pose(t); ma, mb = 30 * ss(t, a + .8, b - .3), 60 * ss(t, b + .3, who - .2)
        if i < 2: pair(t, 0, 1 if a < t < b - .3 else 0, .5 if t > b else 0); stopwatch('sa', (-1.9, .1, 2.02), ma, .92 * (pop(t, a - .5) or .001), CA); stopwatch('sb', (1.9, .1, 2.02), mb, .92 * (pop(t, b - .5) or .001), CB); tag('शर्त: 1 समोसा', 0, .84, .16, INK, YEL, pop(t, .3, who)); tag('ज़्यादा बिजली किसने खाई?', 0, .84, .15, WHT, RED, pop(t, who, me)); countdown(t, c.end('किसने खाई?') + .03, 1.1, 0, .56); tag('60 मिनट वाले ने!', 0, .84, .17, WHT, BLU, pop(t, me + .1, dk_)); note('काल्पनिक घंटा, सिर्फ़ कम्प्रेसर', t, a)
        else: dk.pose(t); bowl('ch', dk.L + V((-.02, -.16, -.02)), s=1.8); tag('चटनी? अभी से?', .1, .84, .16, INK, YEL, pop(t, dk_ + .3))
        plate('pl', (0, -1.0, Z), 0, 1.35); SAMOSA.put('sm', (0, -1.0, Z + .03), 0, 1.6)
    return f, [(.3, 'pop'), (a, 'motor'), (a + 1, 'ticks'), (b, 'motor'), (b + .5, 'ticks'), (who, 'boing'), (me + .1, 'tada'), (dk_, 'whoosh'), (dk_ + .3, 'pop')]

def s2(c, D):
    studio(0, '#dcebfa', '#c3d5e6'); studio(200, '#e6e4fa', '#c9c6e6'); studio(400, '#e3f3ea', '#c8dccf'); hom, acn, cut_, wish, tech, slow, work, heat = c('घर में लाइट') - .1, c('एसी के नाम') - .1, c('तो क्या बिजली') - .1, c('काश') - .1, c('एसी में') - .1, c('रफ़्तार') - .1, c('और कम्प्रेसर') - .1, c('इसी रेफ्रिजरेंट') - .1
    raju.play([(0, 0, X(x=0, y=-.9, lh='open', rh='open', brow=.6)), (hom, .4, X(lh='present', rh='hip', look=-.5, gaze=(-.8, .1))), (acn, .4, X(rh='present', lh='hip', look=.5, gaze=(.8, .5))), (cut_, .4, X(rh='up', lh='open', brow=1.1, mouth='o')), (wish, .3, X(rh='cheek', lh='cheek', worry=.8, mouth='wavy', brow=.5)), (tech, .02, X(x=198.4, y=-.9, keep=True, worry=0, lh='hip', rh='present', look=.5, gaze=(.8, .1), mouth='smile')), (slow, .4, X(rh=lambda t: V((199.0 + .13 * math.cos(9 * t), -1.3, 1.42 + .13 * math.sin(9 * t))), mouth='grin')), (work, .02, X(x=397.55, y=-1.0, keep=True, rh='present', mouth='smile')), (heat, .4, X(rh='up', brow=.8))])
    def f(t):
        i = shots(t, D, (-1, (0, -7.0, 1.9), (0, 0, 1.52), (0, -6.4, 1.85), (0, 0, 1.52)), (tech, (200.1, -6.2, 1.9), (200.1, 0, 1.44), (200.1, -5.6, 1.85), (200.1, 0, 1.44)), (work, (400.1, -7.8, 1.9), (400.1, 0, 1.52), (400.1, -7.2, 1.85), (400.1, 0, 1.52)))
        raju.pose(t)
        if i == 0:
            s = pop(t, hom)
            if s: battery('bb', (-2.05, .3, .05), .8, .72 * s, t); inverter('iv', (-1.42, .0, 1.62), 1.15 * s, 1, ''); lamp('lp', (-2.05, .2, 2.72), 1, .9 * s)
            dead = t > cut_ + .6; s = pop(t, acn); s and ac('ac', (1.75, .3, 2.12), 1.05 * s, '' if dead else '24', 0 if dead else 1, t); tag('नाम एक: इन्वर्टर', 0, .86, .15, INK, YEL, pop(t, .3, hom)); tag('घर का बैकअप', -1.12, .86, .115, WHT, GRN, pop(t, hom + .1)); tag('"इन्वर्टर" AC', 1.02, .86, .125, WHT, BLU, pop(t, acn + .1)); tag('बिजली गई = ये भी बंद', .92, -.18, .115, WHT, RED, pop(t, cut_ + .7)); night(.30 * ss(t, cut_ + .5, cut_ + .7) * (1 - .6 * ss(t, wish, wish + .4)))
        elif i == 1:
            v = .6 + .5 * math.sin((t - tech) * 1.5) if t > slow - .4 else .5; A_ = 9 * (.6 * (t - tech) - (.5 / 1.5) * (math.cos((t - tech) * 1.5) - 1)); compressor('cp', (200.95, .3, 0), v, A_, 1.75, CB, ''); tag('कम्प्रेसर की मोटर', .35, .86, .15, WHT, INK, pop(t, tech + .4, slow)); tag('तेज़' if v > .75 else 'धीरे' if v < .45 else 'बीच में', .35, .86, .20, WHT, ORG if v > .75 else BLU if v < .45 else GRN, pop(t, slow)); note('सिर्फ़ चाल बदलने का चित्र', t, tech)
        else:
            x = 400; ac('ac', (x - .55, .3, 2.10), 1.0, '24', 1, t); compressor('cp', (x + 1.9, .3, .55), 1, turn(t, 1.), 1.15, CB, ''); static('wall', 'cube', '#c98f6a', (x + .72, .6, 1.3), sc=(.16, 1.2, 2.6)); A_, B_, C_, E_ = V((x + .22, .05, 2.02)), V((x + 1.35, -.1, 1.55)), V((x + 1.35, -.1, 1.25)), V((x + .10, .05, 1.82)); line('p1', A_, B_, .035, '#e0733a'); line('p2', C_, E_, .035, '#4a9be8'); flow('f1', [A_, B_], t, RED, 1.2, .26, .055); flow('f2', [C_, E_], t, '#2f8bff', 1.2, .26, .055)
            tag('अंदर', -.45, .86, .13, WHT, BLU, pop(t, work + .2)); tag('बाहर', 1.12, .86, .13, WHT, ORG, pop(t, work + .2)); tag('गैस: दबाव बढ़ाओ, घुमाओ', .25, -.66, .125, INK, YEL, pop(t, c('गैस') - .1, heat)); s = pop(t, heat); s and (warm('hh', (x + 1.9, .1, 1.75), t, 2.0, 5), tag('कमरे की गर्मी बाहर', .25, -.66, .145, WHT, RED, s)); note('सरल चित्र', t, work)
    return f, [(.3, 'pop'), (hom, 'click'), (acn, 'ac'), (cut_ + .6, 'click'), (wish, 'sad'), (tech, 'whoosh'), (slow, 'motor'), (work, 'whoosh'), (c('गैस'), 'pop'), (heat, 'pop')]

def s3(c, D):
    studio(0, '#fff0d6', '#e6cfa6'); studio(200, '#dcebfa', '#c3d5e6'); on1, off1, on2, fanon, sun_, eve, slo, stop_ = c('कमरा गर्म') - .1, c('कमरा काफ़ी') - .1, c('गर्मी फिर') - .1, c('इस बीच') - .1, c('दोपहर में') - .1, c('शाम हुई') - .1, c('अब कमरा') - .1, c('ज़रूरत बहुत') - .1; inv = c('अब दूसरी') - .1
    raju.play([(0, 0, X(x=-2.35, y=-1.0, rh='present', lh='hip', look=.5, gaze=(.8, .2), brow=.5)), (on1, .4, X(rh='up', mouth='grin')), (off1, .4, X(rh='palm', mouth='flat')), (on2, .4, X(rh='up', mouth='smile')), (fanon, .4, X(rh='open', lh='open', shrug=.4)), (inv, .02, X(x=197.65, y=-1.0, keep=True, shrug=0, rh='present', lh='hip')), (sun_, .4, X(rh='up', mouth='grin', brow=.9)), (eve, .4, X(rh='present', mouth='smile', brow=.5)), (stop_, .4, X(rh='palm', brow=.8))])
    def fixed(t): return 1. if on1 + 1.5 < t < off1 + .8 or t > on2 + .8 else 0.
    def vary(t): return mix(mix(.55, 1.0, ss(t, sun_, sun_ + 1.5)), .30, ss(t, eve + .4, slo + .6)) * (1 - ss(t, stop_ + .9, stop_ + 1.4))
    N_ = 400; ph = [0.]
    for k in range(N_): ph.append(ph[-1] + 9 * vary(D * k / N_) * D / N_)
    def f(t):
        i = shots(t, D, (-1, (.15, -8.0, 1.95), (.15, 0, 1.56), (.15, -7.4, 1.9), (.15, 0, 1.56)), (inv, (200.15, -8.0, 1.95), (200.15, 0, 1.56), (200.15, -7.4, 1.9), (200.15, 0, 1.56)))
        raju.pose(t); o = 0 if i == 0 else 200; g = fixed if i == 0 else vary; t0 = on1 - .4 if i == 0 else inv; T_ = (inv if i == 0 else D) - t0; r = g(t)
        roomlet('rm', (o - .25, .4, 0), .92, 1); ac('ac', (o - .25, .95, 1.62), .72, '24', r, t); compressor('cp', (o + 1.75, .2, 0), r, turn(t, 1.3) if i == 0 and r else (0 if i == 0 else ph[min(N_, int(N_ * t / D))]), .92, CA if i == 0 else CB, 'A' if i == 0 else 'B')
        if i == 1 and t < eve + .9: [mini(f'g{j}', (o + dx + (1.5 * ss(t, eve + .2, eve + .9)), -.45, 0), .85, col_, 0, False) for j, (dx, col_) in enumerate(((-1.0, '#e8703a'), (.10, '#1f9d6b'), (.55, '#c2479a')))]
        x0, y0, w, h = .62, .28, 1.02, .34; s = pop(t, t0 + .1)
        if s:
            card('gr', x0 + w / 2, y0 + h / 2 + .06, w + .16, h + .34, PAPER, s, 5, .04); bar('gx', x0, y0 - .008, x0 + w, y0 + .008, INK, 7); bar('gy', x0 - .008, y0, x0 + .008, y0 + h + .06, INK, 7); T('कम्प्रेसर की चाल', x0 + w / 2, y0 + h + .13, .062, INK, s, 'c', 9)
            for k in range(44):
                tk = t0 + T_ * k / 44
                if tk < t: v = g(tk + .01); bar(f'gb{k}', x0 + w * k / 44, y0 + .01, x0 + w * (k + .92) / 44, y0 + .012 + h * v, (CA if i == 0 else CB), 8)
            T('समय', x0 + w - .02, y0 - .055, .05, GREY, s, 'r', 9)
        if i == 0: tag('फिक्स्ड स्पीड', -.75, .84, .14, WHT, CA, pop(t, .2)); tag('चालू: पूरी चाल', -.05, -.80, .13, WHT, GRN, pop(t, on1 + 1.5, off1 + .8)); tag('बंद', -.05, -.80, .15, WHT, GREY, pop(t, off1 + .8, on2 + .8)); tag('फिर चालू', -.05, -.80, .14, WHT, GRN, pop(t, on2 + .8, fanon)); tag('अंदर का पंखा चल सकता है', -.05, -.80, .115, INK, YEL, pop(t, fanon + .1))
        else: tag('इन्वर्टर AC', -.75, .84, .15, WHT, CB, pop(t, inv + .1)); hud('sk', 'ball', '#ffb21f', -1.45, mix(.52, -.2, ss(t, eve, eve + 1.2)), V((1, 1, .06)) * .13 * (1 - ss(t, eve + .7, eve + 1.2)) + V((.0001,) * 3), layer=0); tag('धूप + लोग: तेज़', -.05, -.80, .14, WHT, ORG, pop(t, c('तो ज़रूरत') - .1, eve)); tag('शाम: ज़रूरत कम', -.05, -.80, .14, INK, YEL, pop(t, eve + .1, slo)); tag('धीरे चलता रहा', -.05, -.80, .14, WHT, BLU, pop(t, slo + .1, stop_)); tag('बहुत कम ज़रूरत: रुक भी सकता है', -.05, -.80, .11, WHT, GREY, pop(t, stop_ + .3)); hudveil('eve', '#3a2a6b', .16 * ss(t, eve + .3, eve + 1.3), layer=-1)
    return f, [(on1 + 1.5, 'motor'), (off1 + .8, 'click'), (on2 + .8, 'motor'), (fanon, 'pop'), (inv, 'whoosh'), (sun_, 'rise'), (eve, 'slide'), (slo, 'pop'), (stop_ + .9, 'stop')]

def s4(c, D):
    studio(0, '#fdf0d5', '#e9d3a6'); studio(200, '#ffe3da', '#e8b9a8'); studio(400, '#e3f3ea', '#c8dccf'); pa, ha, ua, pb, ub, less, lost, one, only, eq = c('बाईं ओर') - .1, c('आधा घंटा') - .1, c('यानी शून्य') - .1, c('दाईं ओर') - .1, c('एक घंटे में') - .1, c('तो ज़्यादा') - .1, c('मेरा समोसा') - .1, c('इससे') - .1, c('सिर्फ़ चलने') - .1, c('कौन सा एसी') - .1; same = c('बराबर परिस्थितियों') - .15; table(200, 0, -1.0, 1.3, .7, Z)
    raju.play([(0, 0, X(x=0, y=-1.0, lh='open', rh='open', brow=.6)), (pa, .4, X(lh='present', rh='hip', look=-.5, gaze=(-.8, .2))), (ua, .4, X(lh='up', brow=.9)), (pb, .4, X(rh='present', lh='hip', look=.5, gaze=(.8, .2), brow=.5)), (ub, .4, X(rh='up', brow=1, eye=1.2)), (less, .4, X(rh='cheek', lh='hip', look=.1, worry=.7, mouth='wavy')), (lost, .02, X(x=199.0, y=-.6, keep=True, rh=(.52, .28, -.20), lh='cheek', worry=1, look=.5, gaze=(.9, -.2), mouth='sad', eye=1.3)), (lost + .9, .4, X(rh='open', lh='open', eye=1, shrug=.5)), (one, .02, X(x=400, y=-.9, keep=True, shrug=0, worry=0, rh='up', lh='hip', look=0, gaze=(0, 0), mouth='smile')), (only, .4, X(rh='palm', lh='open', brow=.8)), (eq, .4, X(lh='present', rh='present', brow=.6))])
    dk.play([(0, 0, X(x=201.15, y=-.6, look=-.4, gaze=(-.7, -.2), lh=(-.30, .30, -.24), rh='hip', mouth='grin')), (lost + .5, .5, X(lh=(-.02, .32, -.06), brow=.9))])
    def f(t):
        i = shots(t, D, (-1, (0, -7.2, 1.95), (0, 0, 1.54), (0, -6.7, 1.9), (0, 0, 1.54)), (lost, (200.1, -5.0, 1.8), (200.1, 0, 1.40), (200.1, -4.6, 1.75), (200.1, 0, 1.40)), (one, (400, -7.0, 1.9), (400, 0, 1.50), (400, -6.4, 1.85), (400, 0, 1.50)))
        raju.pose(t)
        if t < pa - .1 or i == 2 and t < eq - .1: o = 0 if i == 0 else 400; pair(t, o, 1, .5); stopwatch('sa', (o - 1.9, .1, 2.02), 30, .92, CA); stopwatch('sb', (o + 1.9, .1, 2.02), 60, .92, CB)
        if i == 0:
            for n, x, kw, frac, tp, tw, e, col, nm_ in (('a', -1.95, 1.6, .5, pa, ha, '0.8', CA, 'A'), ('b', 1.95, .6, 1., pb, pb + .9, '0.6', CB, 'B')):
                s = pop(t, tp - .2 if n == 'a' else tp - .3)
                if not s: continue
                put(n + 'e', 'cube', INK, (x, .33, 1.62), sc=(2.06 * s, .04, 2.06 * s)); put(n + 'p', 'cube', PAPER, (x, .30, 1.62), sc=(2.0 * s, .04, 2.0 * s), shadow=False); X0, Z0, K_ = x - .72, .98, .80; line(n + 'ax', (X0, .25, Z0), (X0 + 1.56, .25, Z0), .012, INK, False); line(n + 'ay', (X0, .25, Z0), (X0, .25, Z0 + 1.45), .012, INK, False); g = ss(t, tw, tw + .9)
                for k, (u, lab) in enumerate(((0, '0'), (.5, '30'), (1, '60'))): text3(f'{n}x{k}', lab, INK, (X0 + 1.5 * u, .24, Z0 - .11), size=.13)
                text3(n + 'mi', 'मिनट', GREY, (X0 + .75, .24, Z0 - .24), size=.10); z = Z0 + K_ * kw; line(n + 'lv', (X0, .235, z), (X0 + 1.5 * frac, .235, z), .022, col, False); text3(n + 'w', f'{int(kw * 1000):,} W', col, (X0 + (.47 if n == 'a' else .75), .22, z + .12), size=.16)
                if g > 0: put(n + 'ar', 'cube', col, (X0 + .75 * frac * g, .262, Z0 + K_ * kw / 2), sc=(1.5 * frac * g, .02, K_ * kw - .02), shadow=False)
                s2_ = pop(t, ua if n == 'a' else ub); s2_ and (put(n + 'nb', ('card', .78 if n == 'a' else 1.2, .36, .08), WHT, (X0 + .75 * frac, .22, Z0 + .28), SOUTH, s2_ * (.86 if n == 'a' else 1)), text3(n + 'nu', e if n == 'a' else e + ' यूनिट', INK, (X0 + .75 * frac, .16, Z0 + .28), size=.25 * s2_)); text3(n + 'nn', nm_, col, (x + .82, .24, 2.45), size=.26 * s)
            tag('A = 0.8 यूनिट', -1.02, .88, .13, WHT, CA, pop(t, ua + .3)); tag('B = 0.6 यूनिट', 1.02, .88, .13, WHT, CB, pop(t, ub + .3)); tag('देर तक चला, फिर भी कम!', 0, -.80, .15, INK, YEL, pop(t, less + .2)); note('काल्पनिक घंटा, सिर्फ़ कम्प्रेसर', t, .4, less)
        elif i == 1:
            dk.pose(t); u = ss(t, lost + .15, lost + .75); q = V((200, -1.0, Z + .03)).lerp(dk.L + V((0, -.12, .02)), u) + V((0, 0, .35 * math.sin(PI * u))); plate('pl', (200, -1.0, Z), 0, 1.35); SAMOSA.put('sm', q, 0, 1.5); bowl('ch', (200.45, -1.05, Z), s=1.5); tag('मेरा समोसा गया!', 0, .84, .18, WHT, RED, pop(t, lost + .1))
        else: tag('चलने का समय ≠ बिजली का खर्च', 0, .86, .15, WHT, RED, pop(t, only + .1, eq)); s = pop(t, eq); [(s and (roomlet(f'r{j}', (400 + g * 2.05, .6, 0), .78 * s, 1, col_), ac(f'a{j}', (400 + g * 2.05, .85, 1.40), .60 * s, '24', 1, t))) for j, (g, col_) in enumerate(((-1, '#e8703a'), (1, '#1f9d6b')))]; tag('एक जैसा कमरा, एक जैसी ठंडक', 0, .86, .14, WHT, BLU, pop(t, eq + .2, same)); tag('बराबर हालत में तुलना', 0, .86, .16, WHT, GRN, pop(t, same))
    return f, [(pa - .1, 'card'), (ha, 'rise'), (ua, 'ding'), (pb - .2, 'card'), (pb + .9, 'rise'), (ub, 'ding'), (less + .2, 'boing'), (lost, 'sad'), (lost + .3, 'whoosh'), (one, 'whoosh'), (only + .1, 'pop'), (eq, 'pop'), (same, 'ding')]

def s5(c, D):
    studio(0, '#ece2f8', '#d0c2e2'); studio(200, '#fff0d6', '#e6cfa6'); cap, lab, ise, mean, bigb, yr, n9, diff, r1600, gap, five = c('मेरे कमरे') - .1, c('फिर एक') - .1, c('लेबल पर') - .1, c('ये बताता') - .1, c('बड़ा नंबर') - .1, c('अब सालाना') - .1, c('और दूसरे पर') - .1, c('दो सौ') - .1, c('तो साल में') - .1, c('अगर दूसरा') - .1, c('तो इस') - .1; n11 = c('ग्यारह सौ') - .15
    raju.play([(0, 0, X(x=0, y=-1.0, lh='open', rh='chin', brow=.8)), (lab, .4, X(lh='present', rh='present', brow=.5)), (ise, .4, X(rh='point', lh='hip', look=.4, gaze=(.7, .1))), (bigb, .4, X(rh='up', mouth='grin', look=0)), (yr, .4, X(lh='present', rh='present', look=0)), (diff, .02, X(x=198.2, y=-.9, keep=True, rh='present', lh='hip', look=.5, gaze=(.8, .2), brow=.6)), (r1600, .4, X(rh='up', mouth='grin', brow=.9)), (gap, .4, X(rh='open', lh='cheek', mouth='flat')), (five, .4, X(rh='up', lh='hip', mouth='grin'))])
    def f(t):
        i = shots(t, D, (-1, (0, -7.4, 1.95), (0, 0, 1.56), (0, -6.8, 1.9), (0, 0, 1.56)), (yr, (0, -6.9, 1.9), (0, 0, 1.50), (0, -6.3, 1.85), (0, 0, 1.50)), (diff, (200, -6.6, 1.9), (200, 0, 1.46), (200, -6.0, 1.85), (200, 0, 1.46)))
        raju.pose(t)
        if i < 2:
            for j, (g, nm_, col, un, t0) in enumerate(((-1, 'A', CA, '1,100', n11), (1, 'B', CB, '900', n9))):
                s = pop(t, lab + .2 * j); s and (elabel(f'e{j}', (g * 1.72, .3, 1.24), .98 * s, un if t > t0 else '?', ss(t, yr, yr + .4), 3 + 2 * j, col), ac(f'ac{j}', (g * 1.72, .4, 2.62), .95 * s, nm_, 0, t))
            tag('मेरे कमरे को कितनी कूलिंग?', 0, .88, .13, INK, YEL, pop(t, cap, lab)); tag('एक जैसी क्षमता, एक ही अवधि', 0, -.86, .125, WHT, INK, pop(t, lab + .3, ise)); tag('ISEER', 0, .86, .20, WHT, PURP, pop(t, ise + .1, yr)); tag('वही बिजली, कितनी कूलिंग', 0, -.86, .125, INK, WHT, pop(t, mean, bigb)); tag('बड़ा नंबर = बेहतर दक्षता', 0, -.86, .135, WHT, GRN, pop(t, bigb, yr)); tag('सालाना यूनिट', 0, .86, .15, INK, YEL, pop(t, yr + .1)); note('काल्पनिक लेबल', t, yr)
        else:
            board('hs', (200.95, .15, 1.50), 2.5, 2.05, [('1,100 − 900 = 200 यूनिट', 0, .42, .165, INK, 'c'), ('200 × ₹8', 0, .10, .165 * pop(t, c('आठ रुपये') - .1), INK, 'c'), ('= ₹1,600 साल', 0, -.18, .23 * pop(t, r1600), GRN, 'c'), ('₹8,000 ÷ ₹1,600', 0, -.52, .165 * pop(t, gap), RED, 'c'), ('= 5 साल', 0, -.80, .25 * pop(t, five + .4), BLU, 'c')], pop(t, diff) or .001, top=('महँगा AC: फ़र्क ₹8,000', BLU)); tag('5 साल में अंतर पूरा', .1, .88, .15, WHT, GRN, pop(t, five + .8)); note('बिजली ₹8 यूनिट मानी है', t, diff + .3)
    return f, [(cap, 'pop'), (lab, 'thud'), (lab + .2, 'thud'), (ise + .1, 'card'), (bigb, 'ding'), (yr, 'pop'), (n11, 'pop'), (n9, 'pop'), (diff, 'whoosh'), (c('आठ रुपये'), 'calc'), (r1600, 'cash'), (gap, 'error'), (five + .4, 'ding')]

def calpage(n, loc, days, top, col, s=1, t=9.):
    """Twelve small months; the used ones are filled."""
    loc = V(loc); board(n, loc, 1.75, 1.55, [], s, top=(top, col))
    for k in range(12): put(f'{n}q{k}', ('card', .32, .26, .04), col if k in days else '#dde4ec', loc + V((-.57 + .38 * (k % 4), -.06, .24 - .36 * (k // 4))) * 1, SOUTH, s * (1 if t > .05 * k else .001))
def s6(c, D):
    studio(0, '#dcebfa', '#c3d5e6'); studio(200, '#e3f3ea', '#c8dccf'); room(400); g80, r640, y12, life, why, lst, w1_, w2_, w3_, w4_, w5_, nxt, watt, mem, chut, ask, last = c('मान लीजिए') - .1, c('तो छह सौ') - .1, c('वही आठ') - .1, c('ये मशीन') - .1, c('बस बताता') - .1, c('तो मेरी') - .1, c('सही साइज़') - .1, c('सालाना यूनिट') - .1, c('इंस्टॉलेशन') - .1, c('वारंटी') - .1, c('और आसपास') - .1, c('और अगली') - .1, c('वॉट कितने') - .1, c('याद है') - .1, c('आज मेरे') - .1, c('आपके घर') - .1, c('अगला हिसाब') - .1; table(400, 0, -1.2, 2.6, .8, Z)
    raju.play([(0, 0, X(x=0, y=-.9, rh='present', lh='hip', look=.5, gaze=(.8, .2), brow=.6)), (g80, .4, X(rh='up', brow=.8)), (r640, .4, X(lh='open', rh='open', look=0, gaze=(0, 0), mouth='flat')), (y12, .4, X(lh='cheek', rh='cheek', eye=1.35, brow=1.1, mouth='o')), (life, .4, X(lh='hip', rh='palm', eye=1, mouth='flat', brow=.5)), (why, .4, X(rh='present', mouth='smile')), (lst, .02, X(x=198.4, y=-.9, keep=True, rh='present', look=.5, gaze=(.8, .2))), (nxt, .4, X(rh='chin', look=0, gaze=(0, 0), brow=.8)), (watt, .3, X(rh='up', lh='up', mouth='grin', brow=1)), (mem, .02, X(x=400, y=-.55, keep=True, rh='open', lh='rest', look=-.3, gaze=(-.6, -.2), mouth='smile', brow=.5)), (chut, .4, X(lh='hip', rh=(.10, .38, -.10), look=.1, gaze=(.2, -.5), worry=.7, mouth='wavy')), (chut + 1.3, .4, X(rh=(.02, .34, .10), mouth='o')), (ask, .4, X(rh='point', worry=0, look=0, gaze=(0, 0), mouth='smile', brow=.7)), (last, .4, X(rh='up', lh='up', mouth='grin', brow=1))])
    d1.play([(0, 0, X(x=398.45, y=-.55, rh=(.10, .36, .0), lh='hip', look=.3, mouth='grin', gaze=(.5, 0)))]); d2.play([(0, 0, X(x=401.55, y=-.55, lh=(-.10, .36, .0), rh='hip', look=-.3, mouth='grin', gaze=(-.5, 0)))])
    def f(t):
        i = shots(t, D, (-1, (0, -7.0, 1.9), (0, 0, 1.48), (0, -6.6, 1.85), (0, 0, 1.48)), (r640, (0, -6.8, 1.9), (0, 0, 1.48), (0, -6.2, 1.85), (0, 0, 1.48)), (lst, (200.1, -6.2, 1.9), (200.1, 0, 1.46), (200.1, -5.6, 1.85), (200.1, 0, 1.46)), (mem, (400, -6.6, 1.85), (400, 0, 1.50), (400, -6.0, 1.8), (400, 0, 1.50)), (ask, (400, -5.6, 1.8), (400, 0, 1.50), (400, -5.0, 1.75), (400, 0, 1.50)))
        raju.pose(t)
        if i < 2:
            if t < r640: calpage('k1', (-1.82, .2, 1.50), {3, 4, 5, 6, 7, 8}, 'मेरा कमरा', BLU, pop(t, .05) or .001, t); calpage('k2', (1.82, .2, 1.50), {10}, 'मेहमानों वाला', PURP, pop(t, .25) or .001, t); tag('असली बचत: साल की 80 यूनिट', 0, .86, .145, INK, YEL, pop(t, g80 + .4))
            else: s1_, s2_ = pop(t, r640), pop(t, y12); s1_ and board('m1', (-1.85, .2, 1.55), 1.85, 1.35, [('80 × ₹8', 0, .10, .20, INK, 'c'), ('= ₹640 साल', 0, -.24, .23, GRN, 'c')], s1_, top=('मेहमानों वाला कमरा', PURP)); s2_ and board('m2', (1.85, .2, 1.55), 1.85, 1.35, [('₹8,000 ÷ ₹640', 0, .10, .175, INK, 'c'), ('= 12.5 साल', 0, -.24, .25, RED, 'c')], s2_, top=('वापस कब?', RED)); tag('मशीन की उम्र का वादा नहीं', 0, .86, .14, WHT, INK, pop(t, life + .1, why)); tag('कम इस्तेमाल: फ़ैसला बदल सकता है', 0, .86, .13, WHT, BLU, pop(t, why + .1))
        elif i == 2:
            L = (('सही साइज़', w1_), ('सालाना यूनिट', w2_), ('इंस्टॉलेशन समेत कीमत', w3_), ('वारंटी', w4_), ('आसपास की सर्विस', w5_)); board('ls', (200.95, .15, 1.48), 2.35, 2.1, [(a, -.72, .46 - .31 * j, .165 * pop(t, t0), INK, 'l') for j, (a, t0) in enumerate(L)], pop(t, lst) or .001, top=('राजू की लिस्ट', GRN))
            for j, (a, t0) in enumerate(L): s = pop(t, t0); s and put(f'ck{j}', ('card', .18, .18, .03), YEL, (200.95 - .93, .08, 1.94 - .31 * j), SOUTH, s)
            tag('शर्त से पहले: वॉट कितने हैं?', 0, .86, .16, WHT, RED, pop(t, watt))
        else:
            d1.pose(t); d2.pose(t); plate('pl', (400, -1.2, Z), 0, 1.3); [SAMOSA.put(f'sm{j}', h + V((0, -.10, .02)), 0, 1.25) for j, h in enumerate((d1.R, d2.L))]; bowl('ch', (400.42, -1.35, Z), s=1.5)
            if t > chut and t < ask: p = raju.R + V((0, -.10, .02)); line('sp', p, p + V((-.05, -.05, .20)), .018, '#8794a3'); put('sq', 'ball', '#4f9a3a', p + V((-.05, -.06, .23)), sc=(.055, .055, .035))
            tag('मेरे हिस्से: सिर्फ़ चटनी', 0, .84, .16, WHT, GRN, pop(t, chut + .2, ask)); tag('आपका AC किस कमरे में सबसे ज़्यादा?', 0, .86, .13, WHT, BLU, pop(t, ask + .1, last)); tag('अगला हिसाब किसका करें?', 0, .86, .155, INK, YEL, pop(t, last + .1))
    return f, [(.05, 'card'), (.25, 'card'), (g80 + .4, 'pop'), (r640, 'calc'), (y12, 'error'), (life + .1, 'pop'), (lst, 'whoosh')] + [(x, 'pen') for x in (w1_, w2_, w3_, w4_, w5_)] + [(watt, 'tada'), (mem, 'whoosh'), (chut + .2, 'sad'), (ask + .1, 'pop'), (last + .1, 'ding')]

def thumb(c, D):
    studio(0, '#bfe3ff', '#8fbfe0'); raju.play([(0, 0, X(x=0, y=-1.2, lh='cheek', rh='cheek', eye=1.4, brow=1.2, worry=.5, mouth='o'))])
    def f(t):
        CUTS[:] = [-1]; camera((0, -5.4, 1.7), (0, 0, 1.36)); raju.pose(0); compressor('ca', (-1.62, .2, 0), 1, .3, 1.0, CA, 'A'); compressor('cb', (1.62, .2, 0), 1, .6, 1.0, CB, 'B'); stopwatch('sa', (-1.62, -.1, 1.52), 30, .92, CA); stopwatch('sb', (1.62, -.1, 1.52), 60, .92, CB); tag('ज़्यादा चला, फिर भी सस्ता?', 0, .82, .20, WHT, RED)
    return f, []
SCENES = [s1, s2, s3, s4, s5, s6]
