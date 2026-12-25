# SPDX-License-Identifier: GPL-3.0-or-later
"""E10 as a Short: the samosa bet. Half an hour at 1,600 W against a full hour at 600 W, then the purchase and the guest room."""
import facts
from tall import *
memo.__defaults__ = (-9, 1e9, .672)      # below the large titles
F = facts.e10(); LEADS = {1: .05}; MOOD = {1: (.9, 1, .9, 1), 2: (.9, .7, .7, .5), 3: (.8, .6, .6, .5), 4: (.9, .7, .8, .8), 5: (.8, .6, .7, .7), 6: (.8, .6, .6, .7), 7: (.7, .9, .9, .8)}
CA, CB, Z = ORG, BLU, .92; dk = Friend('dk', '#8a5cc0', ('moustache',)); turn = lambda t, v: 9 * v * t
def duo(t, x, ra=1., rb=.45, y=.2, z=.0, s=.92, dx=.82):
    """The two machines side by side: A orange, B blue."""
    compressor('ca', (x - dx, y, z), ra, turn(t, 1.4) * (ra > 0), s, CA, 'A'); compressor('cb', (x + dx, y, z), rb, turn(t, .6) * (rb > 0), s, CB, 'B')
def splash(n, p, t, t0, col='#4f9a3a'):
    u = (t - t0) / .7
    if 0 < u < 1: [put(f'{n}{k}', 'ball', col, V(p) + V((math.cos(k * .9) * .75 * u, -.1 + .2 * math.sin(k * 2.1) * u, 1.5 * u - 2.0 * u * u + .15 * (k % 3) * u)), sc=.065 * (1 - .6 * u) * (1 + .4 * (k % 2)), shadow=False) for k in range(14)]

def s1(c, D):       # the hook, then the first call to subscribe
    studio(0, '#ffe08a', '#e8bd55'); studio(200, '#e23d3d', '#b32a2a'); studio(400, '#7a5cc0', '#54408f'); studio(800, '#38b878', '#228a55'); two, who, sixty, no, sam, sub_, see = c('दूसरा पूरा') - .06, c('ज़्यादा बिजली') - .06, c('घंटे वाले') - .06, c('गलत!') - .05, c('इसी जवाब') - .06, c('सब्सक्राइब अभी') - .06, c('फिर देखो') - .06; tap = c('सब्सक्राइब अभी') + .55; sink = c('डूब गया') - .1; table(400, 0, -1.2, .95, .7, Z)
    raju.play([(0, 0, X(x=0, y=-1.2, lh='present', rh='hip', gaze=(-.3, .7), brow=.9, mouth='o')), (two, .25, X(rh='present', lh='hip', gaze=(.3, .7))), (who, .25, X(rh='chin', lh='hip', gaze=(0, 0), brow=1.2, eye=1.2)), (sixty, .25, X(rh='up', lh='up', mouth='grin')), (no, .02, X(x=200, y=-1.0, keep=True, rh='flail', lh='flail', eye=1.45, brow=1.4, mouth='o')), (sam, .02, X(x=400, y=-.55, keep=True, rh='cheek', lh='cheek', worry=1, gaze=(0, -.6), mouth='wavy', eye=1.3, brow=.6)), (sub_, .02, X(x=800, y=-1.0, keep=True, worry=0, rh='point', lh='hip', gaze=(0, .8), mouth='grin', eye=1, brow=1)), (see, .3, X(rh='up', lh='up', gaze=(0, 0), eye=1.15))])
    def f(t):
        i = go(t, D, (-1, 0, 1.80, 6.2, 5.8), (no, 200, 1.70, 5.0, 4.5), (sam, 400, 1.50, 5.0, 4.5), (sub_, 800, 1.75, 5.9, 5.5)); raju.pose(t)
        if i == 0:
            stopwatch('sa', (-.82, .3, 2.95), 30 * ss(t, .1, two), 1.15 * bounce_up(t, -.15) + .001, CA); stopwatch('sb', (.82, .3, 2.95), 60 * ss(t, two + .1, who), 1.15 * bounce_up(t, -.05) + .001, CB); title('AC की शर्त!', t, -.2, two, INK, YEL, .15); title('आधा घंटा या 1 घंटा?', t, two, who, WHT, BLU, .105); title('किसने ज़्यादा पी?', t, who, sixty, WHT, RED, .125); title('घंटे वाले ने?', t, sixty, no, WHT, BLU, .135)
        elif i == 1: title('गलत!', t, no, sam, WHT, RED, .17); burst(t, no, YEL, 0, .3); [hud(f'nx{g}', 'cube', WHT, 0, .42, V((.24, .045, .02)) * pop(t, no), g * PI / 4, 4) for g in (-1, 1)]
        elif i == 2:
            p = (400, -1.35, Z); bowl('bw', p, s=2.8); u = ss(t, sink, sink + .35); SAMOSA.put('sm', V(p) + V((0, -.02, 1.15 - .98 * u * u)), .3, 1.55); splash('sp', V(p) + V((0, 0, .3)), t, sink + .3); title('मेरा समोसा डूबा!', t, sam, sub_, WHT, RED, .125)
        else: channel(t, sub_, tap, .45); title('शर्त किसने जीती?', t, see, 1e9, INK, YEL, .115)
    return f, [(.05, 'ticks'), (two, 'ticks'), (who, 'pop'), (sixty, 'pop'), (no, 'error'), (sam, 'whoosh'), (sink + .3, 'pour'), (sub_, 'whoosh'), (tap, 'click'), (tap + .1, 'ding'), (see, 'pop')]

def s2(c, D):       # sixty minutes, of course! And: an "inverter" AC is not a backup
    studio(0, '#fff0d6', '#e6cfa6'); room(200); studio(400, '#e6e4fa', '#c9c6e6'); table(0, 0, -1.3, 1.0, .7, Z); dk_, name, bat, wish, tech, spd = c('अब दुकानदार') - .06, c('एसी के नाम') - .06, c('बैटरी पर') - .06, c('काश') - .06, c('एसी में ये') - .06, c('रफ़्तार') - .1; cut_ = c('बिजली जाते') - .06
    raju.play([(0, 0, X(x=-.60, y=-.6, rh='up', lh='hip', mouth='grin', brow=1)), (dk_, .3, X(rh='chin', look=.6, gaze=(.9, -.1), worry=.5, mouth='wavy', brow=.9))  , (name, .02, X(x=200, y=-1.0, keep=True, worry=0, look=0, rh='point', lh='hip', gaze=(.1, .9), mouth='o', brow=.9)), (cut_, .3, X(rh='open', lh='open', eye=1.2)), (wish, .3, X(rh='cheek', lh='cheek', worry=.7, mouth='wavy', gaze=(0, .4))), (tech, .02, X(x=399.35, y=-1.0, keep=True, worry=0, eye=1, rh='present', lh='hip', look=.4, gaze=(.7, -.1), mouth='smile'))])
    dk.play([(0, 0, X(x=.68, y=-.6, look=-.4, gaze=(-.6, -.2), lh='rest', rh='hip', mouth='grin')), (dk_ - .3, .3, X(lh=(-.10, .42, -.18), brow=1))])
    def f(t):
        i = go(t, D, (-1, 0, 1.50, 5.8, 5.4), (dk_, .12, 1.52, 5.0, 4.6), (name, 200, 1.85, 6.0, 5.5), (tech, 400, 1.60, 6.0, 5.5)); raju.pose(t)
        if i < 2:
            dk.pose(t); SAMOSA.put('sm', (-.10, -1.3, Z + .02), .2, 1.4); s = pop(t, dk_ - .2); s and bowl('ch', dk.L + V((-.02, -.14, -.02)), s=1.9 * s); title('60 मिनट वाले ने!', t, -.2, dk_, WHT, BLU, .12); title('चटनी क्यों खुली?!', t, dk_, name, INK, YEL, .12); tag('शर्त: 1 समोसा', 0, .60, .09, WHT, INK, pop(t, .2))
        elif i == 2:
            dead = t > cut_ + .5; ac('ac', (200, .5, 2.98), 1.05, '' if dead else '24', 0 if dead else 1, t); night(.32 * ss(t, cut_ + .4, cut_ + .6)); title('इन्वर्टर AC', t, name, cut_, WHT, BLU, .14); title('बिजली गई, तो?', t, cut_, bat, INK, YEL, .13); title('बैटरी पर चलेगा?', t, bat, wish, INK, YEL, .12); title('काश! ऐसा नहीं होता', t, wish, tech, WHT, RED, .10)
        else:
            v = .6 + .5 * math.sin((t - spd) * 1.8) if t > spd else .6; A_ = 9 * (.6 * t - .28 * math.cos((t - spd) * 1.8) * (t > spd)); compressor('cp', (400.45, .2, 0), v, A_, 1.40, CB, ''); title('मोटर की चाल बदलती है', t, tech, spd, INK, YEL, .095); s = pop(t, spd); s and tag('तेज़!' if v > .8 else 'धीरे' if v < .4 else 'बीच में', 0, .56, .13, WHT, ORG if v > .8 else BLU if v < .4 else GRN, s); title('रफ़्तार बदलने का काम!', t, spd, 1e9, WHT, GRN, .095)
    return f, [(0, 'tada'), (dk_, 'boing'), (name, 'whoosh'), (cut_ + .4, 'click'), (bat, 'pop'), (wish, 'sad'), (tech, 'motor'), (spd, 'ding')]

def s3(c, D):       # on and off, or slowly all the time
    studio(0, '#fff0d6', '#e6cfa6'); studio(200, '#dcebfa', '#c3d5e6'); on1, off1, on2, inv, slow = c('कम्प्रेसर अपनी') - .06, c('तो बंद') - .08, c('दोबारा शुरू') - .1, c('अब दूसरी') - .06, c('अब कमरा') - .06; dn = c('धीरे चल') - .1
    raju.play([(0, 0, X(x=-.72, y=-1.0, rh='present', lh='hip', look=.4, gaze=(.7, .5), brow=.6)), (on1, .3, X(rh='up', mouth='grin')), (off1, .3, X(rh='palm', mouth='flat')), (on2, .3, X(rh='up', mouth='o', brow=1)), (inv, .02, X(x=199.28, y=-1.0, keep=True, rh='present', mouth='smile')), (dn, .3, X(rh='palm', mouth='grin'))])
    fixed = lambda t: 1. if on1 + .2 < t < off1 + .1 or t > on2 + .1 else 0.
    vary = lambda t: mix(1.0, .32, ss(t, slow, dn + .5))
    ph = [0.]; [ph.append(ph[-1] + 9 * vary(D * k / 400) * D / 400) for k in range(400)]
    def f(t):
        i = go(t, D, (-1, 0, 1.72, 6.2, 5.8), (inv, 200, 1.72, 6.2, 5.8)); raju.pose(t); g = (fixed, vary)[i]; col = (CA, CB)[i]; t0, T_ = (0, inv) if i == 0 else (inv, D - inv); r = g(t)
        compressor('cp', (200 * i + .55, .2, 0), r, turn(t, 1.3) if i == 0 and r else 0 if i == 0 else ph[min(400, int(400 * max(0, t) / D))], 1.12, col, 'AB'[i]); s = pop(t, t0 - .1)
        if s:
            card('gr', 0, .47, 1.02, .42, PAPER, s, 5, .04); bar('gx', -.44, .325, .44, .333, INK, 7); T('कम्प्रेसर की चाल', 0, .632, .055, INK, s, layer=9); T('समय', .40, .293, .045, GREY, s, layer=9)
            for k in range(44):
                tk = t0 + T_ * k / 44
                if tk < t: v = g(tk + .01); bar(f'gb{k}', -.44 + .88 * k / 44, .335, -.44 + .88 * (k + .94) / 44, .338 + .235 * v, col, 8)
        title('कमरा गर्म!', t, -.2, on1, WHT, RED, .14); title('चालू: पूरी चाल', t, on1, off1, WHT, CA, .125); title('ठंडा? बंद!', t, off1, on2, WHT, GREY, .14); title('गर्म? फिर चालू!', t, on2, inv, WHT, CA, .125); title('इन्वर्टर AC', t, inv, dn, WHT, CB, .14); title('धीरे, पर चालू!', t, dn, 1e9, WHT, GRN, .13)
    return f, [(on1 + .2, 'motor'), (off1 + .1, 'click'), (on2 + .1, 'motor'), (inv, 'whoosh'), (dn, 'ding')]

def s4(c, D):       # 0.8 against 0.6 units
    studio(0, '#fdf0d5', '#e9d3a6'); studio(200, '#e23d3d', '#b32a2a'); studio(400, '#ffe3da', '#e8b9a8'); pa, ua, pb, wb, ub, less, lost = c('बाईं ओर') - .06, c('यानी शून्य') - .06, c('दाईं ओर') - .06, c('छह सौ वॉट') - .08, c('एक घंटे में') - .06, c('तो ज़्यादा') - .06, c('मेरा समोसा') - .06; wa = c('सोलह सौ') - .08; na = c('शून्य दशमलव आठ') - .05; nb = c('शून्य दशमलव छह') - .05; table(400, 0, -1.2, .95, .7, Z)
    raju.play([(0, 0, X(x=0, y=-1.4, rh='open', lh='open', brow=.7)), (pa, .3, X(lh='present', rh='hip', gaze=(-.3, .8), mouth='o')), (ua, .3, X(lh='up', brow=1)), (pb, .3, X(rh='present', lh='hip', gaze=(.3, .8), brow=.6)), (ub, .3, X(rh='up', brow=1.1, eye=1.25)), (less, .02, X(x=200, y=-1.0, keep=True, rh='cheek', lh='cheek', worry=.7, eye=1.45, mouth='o', gaze=(0, 0))), (lost, .02, X(x=399.35, y=-.6, keep=True, rh=(.46, .34, -.16), lh='cheek', worry=1, look=.5, gaze=(.9, -.2), mouth='sad', eye=1.3))])
    dk.play([(0, 0, X(x=400.62, y=-.6, look=-.3, gaze=(-.6, 0), lh=(-.04, .36, .06), rh='hip', mouth='grin', brow=1))])
    def panel_(k, x, col, nme, t, t0, tw, tn, watt, mins, val):
        s = pop(t, t0)
        if not s: return
        card(k, x, .445, .50, .54, PAPER, s, 3, .04); card(k + 'h', x, .665, .48, .10, col, s, 5, .03, None); T(nme, x, .665, .065, WHT, s, layer=9, k=k); T(watt, x, .556, .080, INK, s * pop(t, tw), layer=9, k=k); T('× ' + mins, x, .472, .062, GREY, s * pop(t, tw + .25), layer=9, k=k); u = pop(t, tn); u and (T(val, x, .368, .132 * pulse(t, tn + .1, .15), col, s * u, layer=9, k=k), T('यूनिट', x, .265, .058, INK, s * u, layer=9, k=k))
    def f(t):
        i = go(t, D, (-1, 0, 1.70, 7.2, 6.8), (less, 200, 1.70, 5.2, 4.7), (lost, 400, 1.55, 5.2, 4.7)); raju.pose(t)
        if i == 0:
            duo(t, 0, 1, .5, .3, 0, .95, 1.05); panel_('pa', -.27, CA, 'A: आधा घंटा', t, pa, wa, na, '1,600 W', '½ घंटा', '0.8'); panel_('pb', .27, CB, 'B: पूरा घंटा', t, pb, wb, nb, '600 W', '1 घंटा', '0.6'); title('अब असली हिसाब!', t, -.2, pa, INK, YEL, .12); title('A ने पी: 0.8', t, na, pb, WHT, CA, .13); title('A: आधा घंटा', t, pa, na, WHT, CA, .13); title('B: पूरा 1 घंटा', t, pb, nb, WHT, CB, .13); title('B ने पी: सिर्फ़ 0.6!', t, nb, 1e9, WHT, CB, .11); memo('काल्पनिक घंटा, सिर्फ़ कम्प्रेसर', t, .3, 1e9, .128)
        elif i == 1: title('ज़्यादा देर, कम बिजली!', t, less, lost, WHT, GRN, .092); T('0.6 < 0.8', 0, .48, .22, WHT, pop(t, less + .3)); burst(t, less, YEL, 0, .4)
        else: dk.pose(t); bowl('ch', (400.05, -1.3, Z), s=2.2); u = min(1, (t - lost) / .5); SAMOSA.put('sm', dk.L + V((0, -.10, .02 + .12 * math.sin(PI * u))), .2, 1.5); title('मेरा समोसा गया!', t, lost, 1e9, WHT, RED, .125)
    return f, [(0, 'pop'), (pa, 'card'), (wa, 'calc'), (na, 'ding'), (pb, 'card'), (wb, 'calc'), (nb, 'ding'), (less, 'tada'), (lost, 'sad')]

def s5(c, D):       # the yearly units, the rupees, the years
    studio(0, '#e3f3ea', '#c8dccf'); studio(200, '#fdf0d5', '#e9d3a6'); a, b, diff, rate, yr, more, five = c('ग्यारह सौ') - .08, c('नौ सौ') - .08, c('दो सौ यूनिट') - .06, c('आठ रुपये') - .06, c('तो साल') - .06, c('अगर दूसरा') - .06, c('पाँच साल') - .08
    raju.play([(0, 0, X(x=0, y=-1.2, rh='up', lh='hip', gaze=(0, .7), brow=.7)), (a, .3, X(lh='present', rh='hip', gaze=(-.4, .7), mouth='o')), (b, .3, X(rh='present', lh='hip', gaze=(.4, .7))), (diff, .02, X(x=200, y=-1.0, keep=True, rh='present', lh='hip', gaze=(.1, .8), mouth='smile')), (yr, .3, X(rh='up', lh='up', mouth='grin', eye=1.2)), (more, .3, X(rh='chin', lh='hip', eye=1, mouth='flat')), (five, .3, X(rh='up', mouth='grin', brow=1))])
    def f(t):
        i = go(t, D, (-1, 0, 1.75, 6.6, 6.2), (diff, 200, 1.80, 6.0, 5.6)); raju.pose(t)
        if i == 0: elabel('la', (-.88, .3, 2.98), .98 * bounce_up(t, -.15) + .001, '1,100' if t > a else '?', ss(t, a, a + .3), 3, RED if t > a else INK); elabel('lb', (.88, .3, 2.98), .98 * bounce_up(t, 0) + .001, '900' if t > b else '?', ss(t, b, b + .3), 5, GRN if t > b else INK); title('सालाना यूनिट पढ़ो!', t, -.2, 1e9, INK, YEL, .11); memo('काल्पनिक लेबल', t, .3, 1e9, .10)
        else:
            sheet('m1', t, diff, [('200 यूनिट × ₹8', 0, .065, .11, INK, diff + .2), ('= ₹1,600 / साल', 0, -.07, .13, GRN, yr)], .55, 1.02, .30); sheet('m2', t, more, [('₹8,000 महँगा ÷ ₹1,600', 0, .065, .095, INK, more + .3), ('= 5 साल', 0, -.07, .14, BLU, five)], .23, 1.02, .30); title('200 यूनिट का फ़र्क', t, diff, yr, INK, YEL, .11); title('₹1,600 हर साल!', t, yr, more, WHT, GRN, .13); title('पर ₹8,000 महँगा?', t, more, five, WHT, RED, .115); title('5 साल में वसूल!', t, five, 1e9, WHT, BLU, .125); burst(t, five, YEL, 0, .3)
    return f, [(0, 'paper'), (a, 'pop'), (b, 'pop'), (diff, 'whoosh'), (rate, 'calc'), (yr, 'cash'), (more, 'paper'), (five, 'tada')]

def s6(c, D):       # the guest room
    room(0); studio(200, '#ffe1dc', '#e6b9b0'); few, eighty, rs, yrs = c('जहाँ साल') - .06, c('मान लीजिए') - .06, c('तो छह सौ') - .06, c('साढ़े बारह') - .1; back = c('वही आठ') - .06
    raju.play([(0, 0, X(x=0, y=-1.0, rh='present', lh='hip', gaze=(.1, .8), mouth='o', brow=.8)), (few, .3, X(rh='open', lh='open', shrug=.4, mouth='flat')), (eighty, .02, X(x=200, y=-1.0, keep=True, shrug=0, rh='present', lh='hip', gaze=(.1, .8))), (rs, .3, X(rh='chin', mouth='flat')), (yrs, .3, X(rh='cheek', lh='cheek', worry=.8, eye=1.5, brow=1.2, mouth='o', gaze=(0, 0)))])
    def f(t):
        i = go(t, D, (-1, 0, 1.85, 6.0, 5.6), (eighty, 200, 1.80, 6.0, 5.6), (yrs, 200, 1.78, 5.3, 4.9)); raju.pose(t)
        if i == 0: ac('ac', (0, .5, 2.98), 1.10, '', 0, t); [line(f'cw{k}', V((-.80, .30, 3.25)), V((-.80 + .42 * math.cos(-k * .5), .30, 3.25 + .42 * math.sin(-k * .5))), .010, '#ffffff', False) for k in range(4)]; title('मेहमानों वाला कमरा', t, -.2, few, INK, YEL, .105); title('AC साल में कुछ ही दिन', t, few, 1e9, WHT, RED, .09)
        else: sheet('m1', t, eighty, [('80 यूनिट × ₹8', 0, .065, .11, INK, eighty + .5), ('= ₹640 / साल', 0, -.07, .13, ORG, rs)], .55, 1.02, .30); sheet('m2', t, back, [('₹8,000 ÷ ₹640', 0, .065, .11, INK, back + .1), ('= 12.5 साल', 0, -.07, .14, RED, yrs)], .23, 1.02, .30); title('बचत सिर्फ़ 80 यूनिट', t, eighty, rs, INK, YEL, .105); title('₹640 सालाना', t, rs, yrs, WHT, ORG, .13); title('साढ़े 12 साल?!', t, yrs, 1e9, WHT, RED, .14); burst(t, yrs, YEL, 0, .3)
    return f, [(0, 'whoosh'), (few, 'sad'), (eighty, 'paper'), (rs, 'coin'), (back, 'calc'), (yrs, 'error')]

def s7(c, D):       # only the chutney is left, and the question for the comments
    studio(0, '#ffe3da', '#e8b9a8'); studio(200, '#ffd45e', '#e0a92f'); table(0, 0, -1.2, .95, .7, Z); ask = c('आपके घर') - .06; room_ = c('किस कमरे') - .06
    raju.play([(0, 0, X(x=0, y=-.6, rh='cheek', lh='hip', worry=.8, gaze=(0, -.6), mouth='sad', brow=.5)), (ask, .02, X(x=200, y=-1.0, keep=True, worry=0, rh='point', lh='hip', gaze=(0, 0), mouth='o', brow=1, lean=.10)), (room_, .3, X(rh='chin', lean=.14, brow=1.2, mouth='grin'))])
    def f(t):
        i = go(t, D, (-1, 0, 1.50, 5.0, 4.4), (ask, 200, 1.68, 4.9, 4.4)); raju.pose(t)
        if i == 0: plate('pl', (-.12, -1.2, Z), 0, 1.2); bowl('ch', (.30, -1.35, Z), s=2.0); title('मुझे मिली: चटनी!', t, -.2, ask, WHT, '#4f9a3a', .12)
        else: title('AC किस कमरे में?', t, ask, 1e9, WHT, RED, .12); tag('कमेंट में लिखो!', 0, .635, .095, INK, WHT, pop(t, ask + .3) * (1 + .04 * math.sin(t * 7)))
    return f, [(0, 'sad'), (ask, 'whoosh'), (room_, 'pop')]
SCENES = [s1, s2, s3, s4, s5, s6, s7]
