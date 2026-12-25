# SPDX-License-Identifier: GPL-3.0-or-later
"""E08 as a Short: 11 at night, solar zero, battery zero, and the fan at full speed. A ghost? No: the grid, and what the meter writes down."""
import facts
from tall import *
memo.__defaults__ = (-9, 1e9, .672)      # below the large titles
F = facts.e08(); LEADS = {1: .05}; MOOD = {1: (.9, 1, .9, 1), 2: (.8, .7, .6, .5), 3: (.9, .7, .6, .5), 4: (.5, .6, .7, .7), 5: (.8, .7, .6, .6), 6: (.9, .7, .6, .7), 7: (.7, .8, .8, .7)}
DAY, DUSK = '#9fd8f7', '#23356e'
def ghost(n, p, t, s=1.):
    """A friendly ghost: a white sheet with eyes."""
    p = V(p) + V((.10 * math.sin(t * 2.1), 0, .10 * math.sin(t * 3.3))); put(n + 'h', 'ball', '#f4f7ff', p + V((0, 0, .18 * s)), sc=(.40 * s, .26 * s, .42 * s)); put(n + 'b', 'rod', '#f4f7ff', p + V((0, 0, -.52 * s)), sc=(.40 * s, .26 * s, .70 * s))
    for j in range(4): put(f'{n}f{j}', 'ball', '#f4f7ff', p + V(((-.30 + .20 * j) * s, 0, (-.54 - .05 * math.sin(t * 8 + j * 1.6)) * s)), sc=(.105 * s, .20 * s, .14 * s))
    for g in (-1, 1): put(f'{n}e{g}', 'ball', INK, p + V((g * .14 * s, -.26 * s, .22 * s)), sc=(.065 * s, .03 * s, .10 * s), shadow=False); put(f'{n}a{g}', 'ball', '#f4f7ff', p + V((g * .46 * s, -.10 * s, (-.02 + .06 * math.sin(t * 6 + g)) * s)), (0, g * .7, 0), (.17 * s, .10 * s, .09 * s))
    put(n + 'm', 'ball', INK, p + V((0, -.27 * s, .02 * s)), sc=(.07 * s, .03 * s, (.07 + .04 * abs(math.sin(t * 9))) * s), shadow=False)
def copy(n, loc, s, a, b, t, ta=-9, tb=-9):
    """The meter as a copy-book: units out and units in."""
    board(n, loc, 1.75, 1.75, [r for r in [('बाहर:', -.72, .33, .24, INK, 'l'), (a, .50, .33, .44 * pulse(t, ta, .25), OUT, 'c'), ('अंदर:', -.72, -.36, .24, INK, 'l'), (b, .50, -.36, .44 * pulse(t, tb, .25), IN, 'c')] if r[0]], s or .001, top=('मीटर की कॉपी', BLU))
def sunny(t, x):
    """The same window at noon."""
    put('wn2', 'cube', '#f6f0e4', (x, .93, 1.95), sc=(1.12, .06, 1.02)); put('wk2', 'cube', '#8fd3fb', (x, .880, 1.95), sc=(.98, .05, .88)); c_ = V((x + .02, .845, 1.98)); put('su', 'rod', '#ffd23d', c_, FACE, (.20, .20, .02), False); [put(f'sr{j}', 'cube', '#ffd23d', c_ + V((.29 * math.cos(j * PI / 4 + t * .4), 0, .29 * math.sin(j * PI / 4 + t * .4))), Quaternion((0, 1, 0), -(j * PI / 4 + t * .4)), (.10, .01, .035), False) for j in range(8)]
def moonface(t, talk, x=.24, y=.36, r=.24):
    hud('mo', 'ball', '#fff3c4', x, y, V((1, 1, .06)) * r, layer=6)
    for g in (-1, 1): hud(f'me{g}', 'ball', INK, x + g * .30 * r, y + .15 * r, V((.085, .12 if (t % 2.6) > .12 else .016, .02)) * r, layer=8); hud(f'mc{g}', 'ball', '#ffc98a', x + g * .52 * r, y - .16 * r, .11 * r, layer=8)
    hud('mm', 'ball', INK, x, y - .28 * r, V((.18, .04 + (.10 * abs(math.sin(t * 11)) if talk else 0), .02)) * r, layer=8)

def s1(c, D):       # the hook, then the first call to subscribe
    room(0); studio(200, '#e23d3d', '#b32a2a'); studio(400, '#6a4fc4', '#47329a'); studio(600, '#7a5cc0', '#54408f'); studio(800, '#38b878', '#228a55'); sol, bat, fan_, gh, els, sub_, btn = c('सोलर ज़ीरो') - .06, c('बैटरी ज़ीरो') - .06, c('फिर भी पंखा') - .06, c('घर में भूत') - .06, c('या बिजली') - .06, c('सब्सक्राइब अभी') - .06, c('ये बटन') - .06; tap = c('सब्सक्राइब अभी') + .55
    raju.play([(0, 0, X(x=0, y=-1.0, lh='hip', rh='point', gaze=(.1, .9), brow=1.2, mouth='o', eye=1.2)), (sol, .02, X(x=200, y=-1.0, keep=True, lh='present', rh='hip', gaze=(-.2, .8))), (bat, .2, X(rh='present', lh='hip', gaze=(.2, .8), mouth='wavy')), (fan_, .02, X(x=0, y=-1.0, keep=True, lh='up', rh='up', eye=1.4, brow=1.4, mouth='o', gaze=(0, .9))), (gh, .02, X(x=399.38, y=-1.0, keep=True, lh='hug', rh='hug', shake=1, crouch=.12, worry=.9, eye=1.5, look=.4, gaze=(.9, .3), mouth='wavy')), (els, .02, X(x=600, y=-1.0, keep=True, rh='chin', lh='hip', shake=0, crouch=0, worry=0, eye=1.1, look=0, gaze=(.2, .7), mouth='o')), (sub_, .02, X(x=800, y=-1.0, keep=True, rh='point', lh='hip', gaze=(0, .8), mouth='grin', eye=1, brow=1)), (btn, .3, X(rh='up', lh='up', gaze=(0, 0), eye=1.15))])
    def f(t):
        i = go(t, D, (-1, 0, 1.85, 5.9, 5.5), (sol, 200, 1.85, 5.9, 5.5), (fan_, 0, 1.95, 5.4, 4.9), (gh, 400, 1.78, 5.9, 5.4), (els, 600, 1.72, 5.0, 4.6), (sub_, 800, 1.75, 5.9, 5.5)); raju.pose(t)
        if i in (0, 2): fan('fn', (0, -.3, 3.02), t, 1.15, 1. if i == 0 else 1.6); window(t, 1.25); night(.42); title('रात 11 बजे!', t, -.2, sol, INK, YEL, .15); title('फिर भी फुल स्पीड!', t, fan_, gh, WHT, GRN, .115); burst(t, fan_, YEL, 0, .3)
        elif i == 1: sheet('sa', t, sol, [('सोलर: 0', 0, .0, .17, RED, sol)], .56, 1.0, .24); sheet('sb', t, bat, [('बैटरी: 0', 0, .0, .17, RED, bat)], .30, 1.0, .24); title('सब ज़ीरो!', t, sol, fan_, INK, YEL, .15)
        elif i == 3: ghost('gh', (400.55, .1, 1.75 + .5 * (1 - bounce_up(t, gh))), t, 1.35); title('घर में भूत है?!', t, gh, els, WHT, RED, .14)
        elif i == 4: title('बिजली कहाँ से आई?', t, els, sub_, INK, YEL, .11); [T('?', -.30 + .30 * j, .52 + .05 * math.sin(t * 5 + j), .24, WHT, pop(t, els + .1 * j), k=f'q{j}') for j in range(3)]
        else: channel(t, sub_, tap, .45); title('ये रात में भी चलता है!', t, btn, 1e9, INK, YEL, .10)
    return f, [(.02, 'night'), (sol, 'error'), (bat, 'error'), (fan_, 'whoosh'), (gh, 'boing'), (els, 'pop'), (sub_, 'whoosh'), (tap, 'click'), (tap + .1, 'ding'), (btn, 'pop')]

def s2(c, D):       # first suspect: the moon
    plaza(0); plaza(200); also, yes, weak, low, no = c('चाँदनी भी') - .06, c('सही बात') - .06, c('लेकिन हमारे') - .06, c('कमज़ोर') - .08, c('बिजली नहीं') - .1
    raju.play([(0, 0, X(x=-.45, y=-1.2, rh='up', lh='hip', look=.4, gaze=(.7, .8), mouth='grin', brow=.9)), (also, .3, X(rh='point', mouth='o')), (yes, .3, X(rh='open', mouth='smile', nod=.12)), (weak, .02, X(x=199.45, y=-1.2, keep=True, rh='palm', nod=0, look=.4, gaze=(.7, .2), brow=.5, mouth='flat')), (no, .3, X(rh='open', lh='open', shrug=.5, look=0, gaze=(0, 0), mouth='wavy'))])
    def f(t):
        i = go(t, D, (-1, 0, 1.90, 6.4, 6.0), (weak, 200, 1.70, 6.4, 5.9)); raju.pose(t); night(.46)
        if i == 0: moonface(t, also < t < yes, .20, .40, .27); title('चाँद से पूछते हैं!', t, -.2, also, INK, YEL, .12); title('चाँदनी = सूरज की रोशनी', t, also, yes, INK, YEL, .095); title('सही बात!', t, yes, weak, WHT, GRN, .15)
        else:
            moonface(t, 0, .34, .52, .14); roofpanel('rp', (200.55, .4, .98), .80, 0); title('लेकिन पैनल के लिए...', t, weak, low, WHT, INK, .10); title('बहुत कमज़ोर!', t, low, no, WHT, RED, .125); title('पंखा नहीं चलेगा!', t, no, 1e9, WHT, RED, .115); s = pop(t, low); s and tag('लगभग 0', -.22, .50, .12, INK, YEL, s); memo('घर के आम सोलर पैनल की बात', t, weak)
    return f, [(.05, 'night'), (also, 'pop'), (yes, 'ding'), (weak, 'whoosh'), (low, 'error'), (no, 'sad')]

def s3(c, D):       # the day: 10 from the roof, 4 used, 6 out
    studio(0, DAY, '#a9cf7a'); studio(200, '#e3f3ea', '#c8dccf'); used, rest, ex, wr, store = c('जब धूप') - .06, c('बाकी छह') - .06, c('इसे एक्सपोर्ट') - .06, c('मीटर की कॉपी') - .06, c('उसके अंदर') - .06
    raju.play([(0, 0, X(x=1.02, y=-2.6, rh='up', lh='hip', gaze=(0, .8), mouth='grin', brow=.8)), (used, .3, X(rh='hip', lh='present', gaze=(-.3, .7), mouth='smile')), (rest, .3, X(rh='point', lh='hip', gaze=(.5, .6), brow=1, mouth='o')), (ex, .02, X(x=200, y=-1.0, keep=True, rh='up', lh='hip', gaze=(0, .8), mouth='o')), (store, .3, X(rh='palm', lh='palm', gaze=(0, 0), mouth='grin', brow=1.1))])
    def f(t):
        i = go(t, D, (-1, .32, 1.28, 9.5, 9.1), (ex, 200, 1.85, 6.0, 5.5)); raju.pose(t)
        if i == 0:
            n, h, o = int(round(10 * ss(t, .5, used - .5))), int(round(4 * ss(t, used + .8, rest - 1.0))), int(round(6 * ss(t, rest + .2, rest + 1.8))); home(t, 0, 1., 1, out_=t > rest, reg=(str(o), '0')); skysun(t, .36, .55, .75)
            title(f'सोलर से: {n} यूनिट', t, -.2, used, INK, YEL, .12, k='n'); title(f'घर ने पी: {h} यूनिट', t, used, rest, WHT, BLU, .12, k='h'); title(f'बाहर गई: {o} यूनिट', t, rest, ex, WHT, OUT, .12, k='o'); memo('एक दिन का उदाहरण', t, .3)
        else: copy('mc', (200, .2, 3.0), bounce_up(t, ex), '6' if t > wr + .5 else '', '0', t, wr + .5); title('इसे कहते हैं एक्सपोर्ट', t, ex, wr, WHT, OUT, .10); title('मीटर ने लिखा: 6', t, wr, store, INK, YEL, .12); title('मीटर टंकी नहीं है!', t, store, 1e9, WHT, RED, .115)
    return f, [(0, 'rise'), (used, 'pop'), (rest, 'whoosh'), (rest + 1.8, 'ding'), (ex, 'whoosh'), (wr + .5, 'stamp'), (store, 'boing')]

def s4(c, D):       # the night: 5 units from the grid
    studio(0, DUSK, '#2f4a55'); studio(200, '#e3f3ea', '#c8dccf'); studio(400, '#7a5cc0', '#54408f'); room(600); fan_, light, imp, five, q, ans = c('पंखा चलाया') - .06, c('लाइट जलाई') - .06, c('पूरी रात') - .06, c('पाँच यूनिट') - .08, c('तो रात') - .06, c('ग्रिड से!') - .05
    raju.play([(0, 0, X(x=1.02, y=-2.6, rh='open', lh='open', shrug=.4, gaze=(0, .8), mouth='flat', brow=.5)), (fan_, .3, X(rh='hip', lh='present', shrug=0, gaze=(-.3, .7), mouth='smile')), (imp, .02, X(x=200, y=-1.0, keep=True, rh='up', lh='hip', gaze=(0, .8), mouth='o', brow=.9)), (q, .02, X(x=400, y=-1.0, keep=True, rh='chin', lh='hip', gaze=(.1, .6), brow=1.2, mouth='o')), (ans, .02, X(x=600, y=-1.0, keep=True, rh='up', lh='up', gaze=(0, 0), eye=1.25, mouth='grin'))])
    def f(t):
        i = go(t, D, (-1, .32, 1.28, 9.5, 9.1), (imp, 200, 1.85, 6.0, 5.5), (q, 400, 1.72, 5.2, 4.7), (ans, 600, 1.90, 5.6, 5.3)); raju.pose(t)
        if i == 0: home(t, 0, 0., t > light, in_=t > fan_, spin=1 if t > fan_ else 0, reg=('6', '0')); hud('mo', 'ball', '#fff3c4', -.38, .57, .085, layer=1); title('सोलर: लगभग 0', t, -.2, fan_, WHT, GREY, .13); title('पंखा, लाइट, फ्रिज चालू!', t, fan_, imp, INK, YEL, .10)
        elif i == 1: copy('mc', (200, .2, 3.0), bounce_up(t, imp), '6', '5' if t > five + .3 else '', t, -9, five + .3); title('ग्रिड से ली: ?', t, imp, five, WHT, IN, .13); title('ग्रिड से ली: 5!', t, five, q, WHT, IN, .13); memo('एक रात का उदाहरण', t, imp, 1e9, .13)
        elif i == 2: title('पंखे को किसने चलाया?', t, q, ans, INK, YEL, .10); [T('?', -.30 + .30 * j, .52 + .05 * math.sin(t * 5 + j), .24, WHT, pop(t, q + .1 * j), k=f'q{j}') for j in range(3)]
        else: fan('fn', (600, -.3, 3.02), t, 1.15, 1.3); window(t, 601.25); night(.30); title('ग्रिड से!', t, ans, 1e9, WHT, GRN, .19); burst(t, ans, YEL, 0, .2); tag('भूत नहीं, बिजली का नेटवर्क', 0, .585, .08, WHT, INK, pop(t, ans + .35))
    return f, [(0, 'night'), (fan_, 'switch'), (light, 'click'), (imp, 'whoosh'), (five + .3, 'stamp'), (q, 'whoosh'), (ans, 'tada')]

def s5(c, D):       # one for one: 6 out, 5 back, 1 left
    studio(0, '#fdf0d5', '#e9d3a6'); one, six, five, eq, cr = c('एक यूनिट के') - .06, c('छह बाहर') - .06, c('पाँच वापस') - .06, c('पाँच का हिसाब') - .06, c('एक यूनिट का क्रेडिट') - .06
    raju.play([(0, 0, X(x=0, y=-1.0, rh='present', lh='present', gaze=(0, .7), brow=.6)), (one, .3, X(rh='up', lh='up', gaze=(0, .4), brow=.9)), (six, .3, X(lh='up', rh='hip', gaze=(-.2, .9), mouth='o')), (five, .3, X(rh='up', lh='hip', gaze=(.2, .8), mouth='o')), (eq, .3, X(rh='palm', lh='palm', gaze=(0, 0), mouth='smile')), (cr, .3, X(rh='point', lh='hip', mouth='grin', eye=1.2, brow=1.1, gaze=(.3, .8)))])
    def disc(k, x, y, s, col, tx):
        if s > .01: hud(k + 'o', 'ball', INK, x, y, V((.080, .080, .01)) * s, layer=5); hud(k + 'i', 'ball', col, x, y, V((.069, .069, .01)) * s, layer=7); T(tx, x, y, .085, WHT, s, layer=11, k=k)
    def f(t):
        go(t, D, (-1, 0, 1.80, 6.0, 5.6), (six, 0, 1.80, 5.8, 5.4)); raju.pose(t)
        if t < six: title('मान लो: नेट मीटरिंग', t, -.2, one, INK, YEL, .105); title('1 के बदले 1!', t, one, six, WHT, BLU, .14); s = pop(t, .4); disc('a', -.27, .42, 2.0 * s, OUT, '1'); s = pop(t, one); s and T('=', 0, .42, .22, INK, s); disc('b', .27, .42, 2.0 * pop(t, one + .1), IN, '1'); memo('सिर्फ़ उदाहरण; एक ही हिसाब की अवधि', t, .3)
        else:
            for k in range(6): g = ss(t, eq + .12 * k, eq + .12 * k + .3) if k < 5 else 0; x = -.425 + .17 * k; last = (1 + .22 * ss(t, cr, cr + .3) + .06 * math.sin(t * 7) * (t > cr)) if k == 5 else 1; disc(f'o{k}', x, .55 - .06 * g, pop(t, six + .06 * k) * last * (1 - .15 * g), OUT if g < .5 else '#b8c4cf', '1'); k < 5 and disc(f'i{k}', x, .33 + .06 * g, pop(t, five + .06 * k) * (1 - .15 * g), IN if g < .5 else '#b8c4cf', '1')
            title('बाहर गईं: 6', t, six, five, WHT, OUT, .13); title('वापस लीं: 5', t, five, eq, WHT, IN, .13); title('5 का हिसाब बराबर', t, eq, cr, INK, YEL, .115); title('बचा: 1 यूनिट!', t, cr, 1e9, WHT, GRN, .13); burst(t, cr, YEL, .42, .55)
    return f, [(0, 'paper'), (one, 'ding'), (six, 'pop'), (five, 'pop'), (eq, 'pen'), (eq + .5, 'pen'), (cr, 'tada')]

def s6(c, D):       # is the unit money? Not necessarily
    studio(0, '#38b878', '#228a55'); studio(200, '#dcebfa', '#c3d5e6'); studio(400, '#e23d3d', '#b32a2a'); no, nxt, pay, rate, rule, zero, two = c('ज़रूरी नहीं') - .06, c('बची यूनिट') - .06, c('या उसका') - .06, c('किस दर') - .06, c('ये आपके') - .06, c('इसलिए बिल') - .06, c('शून्य रुपये') - .06
    raju.play([(0, 0, X(x=-.05, y=-1.0, rh='up', lh='up', mouth='grin', eye=1.3, brow=1.1, gaze=(0, .6))), (no, .02, X(x=200, y=-1.0, keep=True, rh='palm', lh='hip', eye=1, mouth='flat', brow=.4, gaze=(0, 0))), (nxt, .3, X(rh='chin', gaze=(0, .8), mouth='o')), (rule, .3, X(rh='up', lh='hip', gaze=(0, 0), brow=.9)), (zero, .02, X(x=400, y=-1.0, keep=True, lh='present', rh='hip', gaze=(-.2, .8), brow=1, mouth='o')), (two, .3, X(rh='present', lh='present', gaze=(0, .8), mouth='grin'))])
    def f(t):
        i = go(t, D, (-1, 0, 1.75, 5.8, 5.4), (no, 200, 1.80, 6.0, 5.6), (zero, 400, 1.72, 5.4, 4.9)); raju.pose(t)
        if i == 0:
            title('कल सुबह पैसा बैंक में?', t, -.2, no, INK, YEL, .095); slip('ph', 0, .42, bounce_up(t, .2), 'बैंक', '#12805c', [('यूनिट का पैसा', .08, .07, INK), ('???', -.08, .16, RED)])
            for k in range(8): u = (t * .7 + k * .37) % 1; coin(f'cn{k}', ((-1.3 + .371 * k), -.2, 4.3 - 3.2 * u), (PI / 2, t * 5 + k, 0), .13)
        elif i == 1: title('ज़रूरी नहीं!', t, no, rule, WHT, RED, .14); title('आपके कनेक्शन के नियम!', t, rule, 1e9, WHT, BLU, .10); sheet('rl', t, no + .2, [('यूनिट आगे जाएगी?', 0, .13, .105, INK, nxt), ('या भुगतान होगा?', 0, -.01, .105, INK, pay), ('किस दर पर?', 0, -.15, .105, RED, rate)], .43, 1.0, .52)
        else: title('ये एक बात नहीं!', t, zero, two, INK, YEL, .125); title('अलग-अलग बातें!', t, two, 1e9, INK, YEL, .125); T('0 यूनिट', 0, .545, .18, WHT, pop(t, zero + .2), k='z1'); T('≠ ₹0', 0, .33, .22, WHT, pop(t, two), k='z2'); burst(t, two, YEL, 0, .4)
    return f, [(0, 'coin'), (.6, 'coin'), (no, 'error'), (nxt, 'paper'), (pay, 'pop'), (rate, 'pop'), (rule, 'stamp'), (zero, 'whoosh'), (two, 'tada')]

def s7(c, D):       # the next riddle, for the comments
    room(0); room(200); studio(400, '#ffd45e', '#e0a92f'); ran, day, cut_, you = c('रात में सूरज') - .06, c('अगले दिन') - .06, c('लेकिन बिजली गई') - .06, c('आपको क्या') - .06; ang = lambda t: 11 * t if t < cut_ + .2 else 11 * (cut_ + .2) + 12 * (1 - math.exp(-(t - cut_ - .2) / 1.1))
    raju.play([(0, 0, X(x=0, y=-1.0, rh='up', lh='hip', brow=1, mouth='o')), (ran, .3, X(rh='point', gaze=(.1, .9), mouth='grin')), (day, .02, X(x=200, y=-1.0, keep=True, rh='brow', lh='hip', gaze=(.6, .6), mouth='grin')), (cut_, .25, X(rh='open', lh='open', gaze=(0, .9), eye=1.4, worry=.7, mouth='o')), (you, .02, X(x=400, y=-1.0, keep=True, worry=0, eye=1.1, rh='point', lh='hip', gaze=(0, 0), brow=1.1, lean=.12))])
    def f(t):
        i = go(t, D, (-1, 0, 1.88, 5.8, 5.4), (day, 200, 1.88, 5.8, 5.4), (you, 400, 1.66, 4.7, 4.2)); raju.pose(t)
        if i == 0: fan('fn', (0, -.3, 3.02), t, 1.15, 1.); window(t, 1.25); night(.38); title('अगली पहेली!', t, -.2, ran, INK, YEL, .14); title('सूरज नहीं, पंखा चालू!', t, ran, day, WHT, GRN, .10)
        elif i == 1: fan('fn', (200, -.3, 3.02), t, 1.15, 1., angle=ang(t)); sunny(t, 201.25); title('कड़क धूप!', t, day, cut_, INK, YEL, .14); title('बिजली गई, पंखा बंद!', t, cut_, 1e9, WHT, RED, .105)
        else: title('पैनल या कुछ और?', t, you, 1e9, WHT, RED, .115); tag('कमेंट में लिखो!', 0, .635, .095, INK, WHT, pop(t, you + .3) * (1 + .04 * math.sin(t * 7)))
    return f, [(0, 'night'), (ran, 'ding'), (day, 'whoosh'), (cut_, 'click'), (cut_ + .2, 'slide'), (you, 'pop')]
SCENES = [s1, s2, s3, s4, s5, s6, s7]
