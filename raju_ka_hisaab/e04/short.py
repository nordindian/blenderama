# SPDX-License-Identifier: GPL-3.0-or-later
"""E04 as a Short: up to 80 % a rocket, then a tortoise. Why a car charges slowly at the end, and whether fast charging spoils the battery."""
import facts
from tall import *
memo.__defaults__ = (-9, 1e9, .672)      # below the large titles
F = facts.e04(); LEADS = {1: .05}; MOOD = {1: (.9, 1, .9, 1), 2: (.9, .7, .7, .6), 3: (.8, .7, .6, .5), 4: (.9, .4, .6, .5), 5: (.9, .7, .6, .8), 6: (.7, .8, .8, .7), 7: (.9, .9, .8, .8)}
EVC = '#1f9d6b'; COLS = ('#e8703a', '#2f7de0', '#e85d9e', '#7a5cc0', '#1f9d6b', '#e0a100')
def rocket(n, loc, t, s=1):
    loc = V(loc); put(n + 'b', 'rod', '#f4f6f9', loc, sc=(.30 * s, .30 * s, 1.0 * s)); put(n + 'c', 'cone', RED, loc + V((0, 0, 1.0 * s)), sc=(.30 * s, .30 * s, .50 * s)); put(n + 'w', 'ball', '#9fdcff', loc + V((0, -.27 * s, .72 * s)), sc=(.13 * s, .06 * s, .13 * s)); put(n + 'r', 'rod', BLU, loc + V((0, 0, .02 * s)), sc=(.32 * s, .32 * s, .10 * s))
    for g in (-1, 1): put(f'{n}f{g}', ('prism', ((0, 0), (.30 * g, -.18), (0, .42)), .06), RED, loc + V((g * .28 * s, 0, .05 * s)), sc=s)
    for j, (c_, w, h) in enumerate((('#ffb02e', .24, .75), ('#fff0a0', .13, .45))): put(f'{n}l{j}', 'cone', c_, loc + V((0, -.02 * j, 0)), (PI, 0, 0), (w * s, w * s, h * s * (1 + .18 * math.sin(t * 40 + j))))
def tortoise(n, loc, t, s=1):
    """Towards +x, very slowly."""
    loc = V(loc); w = .03 * math.sin(t * 5); put(n + 's', 'dome', '#3f8f4a', loc + V((0, 0, .16 * s)), sc=(.72 * s, .50 * s, .52 * s)); put(n + 'u', 'rod', '#c9b26a', loc + V((0, 0, .10 * s)), sc=(.70 * s, .48 * s, .09 * s)); put(n + 'h', 'ball', '#9ccc6a', loc + V(((.90 + w) * s, -.06 * s, .38 * s)), sc=(.20 * s, .18 * s, .18 * s)); put(n + 'k', 'rod', '#9ccc6a', loc + V((.55 * s, -.03 * s, .18 * s)), (0, 1.0, 0), (.09 * s, .09 * s, .42 * s))
    for g in (-1, 1): put(f'{n}e{g}', 'ball', INK, loc + V(((.95 + .06 * g + w) * s, -.235 * s, .43 * s)), sc=.028 * s, shadow=False); put(f'{n}l{g}', 'ball', '#9ccc6a', loc + V((.42 * g * s + w * g * s, -.34 * s, .09 * s)), sc=(.14 * s, .12 * s, .10 * s))
    for j, (x, z) in enumerate(((-.30, .44), (.05, .56), (.36, .42))): put(f'{n}p{j}', 'ball', '#2d6e38', loc + V((x * s, -.33 * s, z * s)), sc=(.13 * s, .09 * s, .11 * s), shadow=False)
def dhabaset(t, show='', plug=1, x=-.35):
    static('hb', 'cube', '#d9b98a', (x, .9, .85), sc=(3.4, 1.7, 1.7)); car('ce', (x, .8, 1.7), EVC, .78, 0, 'EV'); charger('ch', (1.40, .7, 1.7), .95, show, on_=True)
    if plug: cable('cb', (1.32, .40, 2.6), (.72, .30, 2.25), sag=.25, k=6)

def s1(c, D):       # the hook, then the first call to subscribe
    studio(0, '#ff8a4a', '#d9622a'); studio(200, '#24406e', '#1a2f52'); studio(400, '#38b878', '#228a55'); studio(600, '#2f7de0', '#1f57a8'); studio(800, '#7a5cc0', '#54408f'); studio(1000, '#e23d3d', '#b32a2a'); roc, tor, tea, notf, ins, sub_, stuck = c('अस्सी फ़ीसदी') - .06, c('और उसके') - .06, c('चाय ठंडी') - .06, c('गाड़ी नहीं') - .06, c('आखिर') - .06, c('सब्सक्राइब अभी') - .06, c('ये बटन') - .06; tap = c('सब्सक्राइब अभी') + .55
    raju.play([(0, 0, X(x=-.35, y=-1.0, lh='flail', rh='point', worry=-.6, eye=1.35, brow=1, mouth='o', look=.4, gaze=(.8, .2))), (roc, .02, X(x=199.2, y=-1.0, keep=True, lh='up', rh='up', worry=0, look=.3, gaze=(.6, .8), mouth='grin', brow=1.2)), (tor, .02, X(x=399.45, y=-1.0, keep=True, lh='cheek', rh='hip', look=.4, gaze=(.8, -.6), mouth='wavy', eye=1.1, brow=.2)), (tea, .02, X(x=600, y=-1.0, keep=True, lh='hip', rh=(.24, .40, .02), look=.1, gaze=(.4, -.5), mouth='sad', worry=.8)), (notf, .25, X(lh='open', gaze=(0, 0), brow=1.1)), (ins, .02, X(x=800, y=-1.0, keep=True, lh='brow', rh='hip', lean=.14, worry=0, eye=1.3, brow=1.2, mouth='o')), (sub_, .02, X(x=1000, y=-1.0, keep=True, lean=0, rh='point', lh='hip', gaze=(0, .8), mouth='grin', eye=1, brow=1)), (stuck, .3, X(rh='up', lh='up', gaze=(0, 0), eye=1.15))])
    def f(t):
        i = go(t, D, (-1, .05, 1.75, 5.7, 5.2), (roc, 200, 1.95, 6.0, 5.8), (tor, 400, 1.72, 5.7, 5.3), (tea, 600, 1.66, 4.7, 4.1), (ins, 800, 1.62, 4.2, 3.6), (sub_, 1000, 1.75, 5.9, 5.5)); raju.pose(t)
        if i == 0: charger('ch', (.85, .2, 0), 1.35, '100', on_=True); title('फ़ास्ट चार्जर का धोखा!', t, -.2, roc, WHT, RED, .105); burst(t, .02, WHT, 0, .1)
        elif i == 1:
            u = (t - roc) / max(.1, tor - roc); rocket('rk', (200.45 + .02 * math.sin(t * 50), .3, mix(.7, 2.35, u ** 1.5)), t, 1.15); title('80% तक रॉकेट!', t, roc, tor, INK, YEL, .125); tag(f'{int(round(mix(20, 80, cl(u * 1.1))))}%', -.24, .48, .19, WHT, GRN, pop(t, roc), k='pc')
            for k in range(14): a = (t * 1.6 + k * .31) % 1; hud(f'st{k}', 'ball', WHT, -.52 + 1.04 * ((k * 5) % 14) / 13, 1 - 1.9 * a, V((.006, .035, .01)), layer=1)
        elif i == 2: tortoise('to', (mix(400.05, 400.35, (t - tor) / max(.1, tea - tor)), .3, .55), t, 1.05); static('ts', 'cube', '#2b9c65', (400.35, .4, .27), sc=(2.4, 1.3, .55)); title('उसके बाद कछुआ!', t, tor, tea, WHT, GRN, .115); tag('81%...', .20, .48, .17, WHT, ORG, pop(t, tor + .15)); burst(t, tor, YEL, .2, .1)
        elif i == 3: chai('tea', raju.R + V((.02, -.10, -.04)), t, 1.6, 0); title('चाय ठंडी!', t, tea, notf, WHT, BLU, .15); title('गाड़ी नहीं भरी!', t, notf, ins, WHT, RED, .125); tag('80%... 81%...', 0, .60, .10, INK, YEL, pop(t, notf + .15))
        elif i == 4: title('अंदर चल क्या रहा है?', t, ins, sub_, INK, YEL, .105); burst(t, ins, WHT, 0, .1)
        else: channel(t, sub_, tap, .45); title('ये 80 पर नहीं अटकता!', t, stuck, 1e9, INK, YEL, .10)
    return f, [(.02, 'zap'), (roc, 'whoosh'), (roc + .1, 'rise'), (tor, 'boing'), (tea, 'sad'), (notf, 'error'), (ins, 'whoosh'), (sub_, 'whoosh'), (tap, 'click'), (tap + .1, 'ding'), (stuck, 'pop')]

def s2(c, D):       # 100 is the limit of the post, the car asks for what it wants
    studio(0, '#ffe3d3', '#e6bba2'); studio(200, '#dbeafa', '#c5d6e6'); studio(400, '#e4f3e8', '#c9ddd0'); mx, can_, asks, f40, so, less = c('अधिकतम ताकत') - .08, c('मान लो') - .06, c('मगर इस') - .06, c('सिर्फ़ चालीस') - .06, c('तो सौ का') - .06, c('चालीस या') - .06
    raju.play([(0, 0, X(x=-.50, y=-1.0, rh='point', lh='hip', worry=-.5, eye=1.25, brow=1, mouth='o', look=.4, gaze=(.7, .5))), (mx, .3, X(rh='present', worry=0, eye=1, brow=.6, mouth='smile')), (can_, .02, X(x=200, y=-1.0, keep=True, lh='present', rh='hip', look=0, gaze=(-.4, .8))), (asks, .3, X(rh='present', lh='hip', gaze=(.4, .8))), (f40, .3, X(rh='up', brow=1.1, mouth='o', gaze=(0, 0))), (so, .02, X(x=400, y=-1.0, keep=True, lh='open', rh='open', shrug=.5)), (less, .3, X(lh='hip', rh='palm', shrug=0, brow=.9))])
    def f(t):
        i = go(t, D, (-1, .10, 1.90, 5.9, 5.4), (can_, 200, 1.85, 6.4, 6.0), (so, 400, 1.75, 5.9, 5.4)); raju.pose(t)
        if i == 0:
            charger('ch', (.78, .3, 0), 1.35, '', on_=True); s = bounce_up(t, -.1); put('bd', ('card', 1.9, .82, .10), INK, (0, .2, 3.30), SOUTH, s); put('be', ('card', 1.8, .72, .08), YEL, (0, .15, 3.30), SOUTH, s, False); text3('bt', '100 kW', INK, (0, .10, 3.30), size=.40 * s); title('100 तो लिखा है!', t, -.2, mx, WHT, RED, .125); title('ये सिर्फ़ अधिकतम है!', t, mx, can_, INK, YEL, .105)
        elif i == 1:
            dial('d1', (199.12, .3, 3.20), 100 * ss(t, can_, can_ + .7), 120, 'चार्जर देगा', .74, BLU, t=t); w = 100 - 60 * ss(t, asks, f40 + .3); s = pop(t, asks - .1); dial('d2', (200.88, .3, 3.20), w, 120, 'गाड़ी माँगेगी', .74 * s, ORG, t=t) if s else None
            title('चार्जर: 100 दे सकता है', t, can_, asks, WHT, BLU, .10); title('गाड़ी: बस 40 दो!', t, asks, 1e9, WHT, ORG, .125); memo('40 सिर्फ़ उदाहरण है', t, asks)
        else: sheet('sh', t, so, [('बोर्ड: 100 kW', 0, .14, .10, GREY, so + .1), ('गाड़ी: 40 kW', 0, .005, .10, ORG, so + .4), ('मिलेगा: 40 या कम', 0, -.14, .115, GRN, less)], .40, 1.0, .52); title('बोर्ड 100 का, पर...', t, so, less, INK, YEL, .115); title('मिलेगा 40 या कम!', t, less, 1e9, WHT, RED, .115)
    return f, [(0, 'whoosh'), (.15, 'ding'), (mx, 'pop'), (can_, 'rise'), (asks, 'slip'), (f40, 'pop'), (so, 'paper'), (less, 'boing')]

ORDER = [0, 4, 8, 9, 1, 5, 10, 6, 2, 3, 7, 11]
def s3(c, D):       # the car park, then the same thing inside the battery
    studio(0, '#e3e9f3', '#cbd3de'); studio(400, '#d9ecff', '#bcd3e8'); mor, inn, eve, slow, ions, gra, fullr, less, last, long_ = c('सुबह') - .06, c('गाड़ी आई') - .06, c('शाम को') - .06, c('अब गाड़ियाँ') - .06, c('कई लिथियम') - .06, c('ग्रेफाइट') - .08, c('जैसे-जैसे') - .06, c('चार्जिंग करंट') - .08, c('इसलिए आखिरी') - .06, c('ज़्यादा समय') - .08; G = V((-.05, 1.0, 1.75))
    raju.play([(0, 0, X(x=0, y=-1.5, rh='present', lh='hip', gaze=(.2, .8), brow=.6)), (inn, .3, X(rh='up', mouth='grin', gaze=(0, 0))), (eve, .3, X(rh='open', lh='open', brow=1, mouth='o', gaze=(0, .7))), (slow, .3, X(rh='palm', lh='hip', worry=.3, mouth='flat')), (ions, .02, X(x=400, y=-1.5, keep=True, worry=0, lh='hip', rh='present', gaze=(.2, .8), mouth='smile')), (fullr, .3, X(lh='open', rh='palm', brow=.8)), (last, .3, X(lh='open', rh='open', shrug=.6, gaze=(0, 0), mouth='wavy', brow=1.1))])
    LG = V((398.45, .9, 1.95)); gap = .52; cell = lambda k: LG + V((.42 + .74 * (k % 4), -.35, gap * (k // 4) + gap / 2)); O2 = [0, 5, 10, 15, 1, 6, 12, 4, 9, 2, 8, 13, 14, 3, 11, 7]
    static('gb', 'cube', '#b9c3d1', (-.05, 1.0, .86), sc=(4.4, 1.6, 1.72)); static('lb', 'cube', '#a9c6e0', (400, .9, .90), sc=(3.6, 1.3, 1.8))
    def f(t):
        i = go(t, D, (-1, 0, 2.35, 8.6, 8.2), (ions, 400, 2.10, 7.2, 6.8), (last, 400, 2.10, 6.8, 6.4)); raju.pose(t)
        if i == 0:
            garage('ga', G); n = 0
            for k, o in enumerate(ORDER):
                a, d = (inn - .2 + .24 * k, .5) if k < 7 else ((eve - .5 + .15 * (k - 7), .4) if k < 10 else (slow + .1 + .9 * (k - 10), 2.2)); u = cl((t - a) / d); u = 1 - (1 - u) ** 2 if k < 10 else u
                if t < a: continue
                p = slot(G, o); q = V((G.x + 3.3, p.y, p.z)); toycar(f'c{k}', q.lerp(p, u), COLS[k % 6], .92, PI); n += u > .95
            title('बैटरी = पार्किंग?', t, -.2, mor, INK, YEL, .12); title('सुबह: सीधे अंदर!', t, mor, eve, WHT, GRN, .115); title('शाम: बस 2 जगह!', t, eve, slow, WHT, PURP, .115); title('अब धीरे-धीरे...', t, slow, ions, WHT, ORG, .12); tag(f'जगह: {12 - n}', 0, .665, .085, WHT, GRN if n < 10 else RED, 1, k='sg')
        else:
            graphite('gr', LG, 3.15, gap=gap)
            for k, o in enumerate(O2):
                a = ions + .4 + .42 * k if k < 11 else fullr + .8 + 1.2 * (k - 11); d = .7 if k < 11 else 2.0; u = cl((t - a) / d)
                if t < a: continue
                p = cell(o); q = V((LG.x + 4.3, p.y, p.z)); w = 1 - (1 - u) ** 2; ion(f'i{k}', q.lerp(p, w) + V((0, 0, .012 * math.sin(t * 5 + k))), 1.1)
            title('अब बैटरी के अंदर', t, ions, gra, INK, YEL, .115); title('लिथियम आयन अंदर!', t, gra, fullr, WHT, BLU, .11); title('भर रही है, तो धीरे!', t, fullr, last, WHT, ORG, .11); title('आखिरी % सबसे धीमे!', t, last, 1e9, WHT, RED, .10)
            if i == 2: memo('हर गाड़ी की रफ़्तार अलग', t, last)
            elif t < fullr: memo('समझाने वाला चित्र', t, ions)
            else:
                s = pop(t, fullr); v = 1 - .72 * ss(t, fullr + .5, less + 1.0); card('cu', 0, .665, 1.0, .13, PAPER, s, 5, .04); T('करंट', -.36, .665, .072, INK, s, layer=9); card('ci', .13, .665, .66, .07, '#d5dde6', s, 7, .02, None); bar('cu', -.19, .635, -.19 + .64 * v, .695, ORG, 9)
    return f, [(0, 'whoosh')] + [(inn - .2 + .48 * k, 'slip') for k in range(4)] + [(eve, 'pop'), (slow, 'motor'), (ions, 'whoosh'), (ions + .5, 'pop'), (fullr, 'slip'), (last, 'boing')]

def s4(c, D):       # cold and fast: metal on the graphite
    studio(0, '#ff8a4a', '#d9622a'); studio(200, '#cfe6fb', '#b6cde2'); studio(400, '#cfe6fb', '#b6cde2'); studio(600, '#ffe1dc', '#e6b9b0'); cold, fast, metal, name, cap, low = c('बहुत ठंडे') - .06, c('बहुत तेज़') - .08, c('तो कुछ') - .06, c('इसे लिथियम') - .06, c('इससे बैटरी') - .06, c('घट सकती') - .08
    raju.play([(0, 0, X(x=0, y=-1.0, rh='point', lh='hip', lean=.10, brow=1.1, mouth='o', eye=1.15)), (cold, .02, X(x=199.35, y=-1.0, keep=True, lean=0, lh='hug', rh='hug', shake=1, crouch=.12, mouth='wavy', worry=.7, look=.3, gaze=(.8, .1), brow=.2)), (metal, .02, X(x=400, y=-1.5, keep=True, shake=.3, crouch=0, look=0, rh='present', lh='hip', gaze=(.2, .8))), (name, .3, X(rh='up', shake=0, mouth='o', worry=.2, brow=1.1, gaze=(0, 0))), (cap, .02, X(x=599.35, y=-1.0, keep=True, rh='present', lh='cheek', look=.3, gaze=(.8, 0), mouth='sad', worry=.8))])
    LG = V((398.45, .9, 1.95)); gap = .62; edge = LG.x + 2.35; static('lb', 'cube', '#9dbcd8', (400, .9, .90), sc=(3.6, 1.3, 1.8))
    def f(t):
        i = go(t, D, (-1, 0, 1.62, 4.4, 4.0), (cold, 200.05, 1.60, 5.7, 5.3), (metal, 400, 2.10, 7.2, 6.8), (cap, 600.05, 1.60, 5.7, 5.3)); raju.pose(t)
        if i == 0: title('अब असली सवाल!', t, -.2, cold, WHT, RED, .125); burst(t, 0, YEL, 0, .1)
        elif i == 1: battery('bt', (200.52 + .02 * math.sin(t * 45), .1, .05), .3, 1.2, t, col='#7fb6e8'); flakes(t, 26); title('बहुत ठंडी बैटरी', t, cold, fast, WHT, BLU, .12); title('+ बहुत तेज़ चार्ज?', t, fast, metal, WHT, RED, .115)
        elif i == 2:
            graphite('gr', LG, 2.35, 4, gap); flakes(t, 14)
            for k in range(9): ion(f'i{k}', LG + V((.45 + .72 * (k % 3), -.35, gap * (k // 3) + gap / 2 + .012 * math.sin(t * 5 + k))))
            for k in range(8): u = (t * .9 + k * .618) % 1; ion(f'j{k}', V((mix(edge + 1.5, edge + .12, u), .5, 2.05 + .23 * k)), .9 * math.sin(PI * min(1, u * 1.15)) if u < .87 else .01)
            g = ss(t, metal + .8, name + .6)
            for k in range(26):
                h = math.sin(k * 12.9898) * 43758.5453 % 1; s = cl(g * 26 - k)
                if s: put(f'm{k}', 'ball', ('#c9d2dc', '#e4e9ee', '#aeb9c5')[k % 3], V((edge + .05 + .10 * h, .45 - .12 * (k % 3), 2.0 + 1.8 * (k * .618 % 1))), (h, k, 0), (.15 * s, .12 * s, .13 * s))
            title('लिथियम सतह पर जमा!', t, metal, name, INK, YEL, .10); title('लिथियम प्लेटिंग!', t, name, cap, WHT, RED, .125); memo('कुछ परिस्थितियों में; समझाने वाला चित्र', t, metal)
        else:
            v = 1 - .22 * ss(t, low, low + .8); battery('bt', (600.52, .1, .05), .85, 1.2 * (1 + .02 * math.sin(t * 8)), t, ss(t, low, low + .5)); title('नुकसान क्या?', t, cap, low, INK, YEL, .125); title('क्षमता घट सकती है!', t, low, 1e9, WHT, RED, .105); s = pop(t, cap); card('cp', 0, .62, 1.0, .15, PAPER, s, 5, .04); T('क्षमता', -.35, .62, .075, INK, s, layer=9); card('ci', .15, .62, .62, .085, '#d5dde6', s, 7, .02, None); bar('cp', -.15, .585, -.15 + .60 * v, .655, GRN if v > .9 else ORG, 9)
    return f, [(0, 'zap'), (cold, 'whoosh'), (fast, 'zap'), (metal, 'whoosh'), (metal + .8, 'ticks'), (name, 'error'), (cap, 'whoosh'), (low, 'sad')]

def s5(c, D):       # 10 units: 10 minutes or half an hour
    studio(0, '#fdf0d5', '#e9d3a6'); studio(200, '#38b878', '#228a55'); k60, m10, k20, half, brd, tea = c('साठ किलोवॉट') - .08, c('दस मिनट') - .08, c('वही दस') - .06, c('आधा घंटा') - .06, c('इसलिए बोर्ड') - .06, c('चाय का') - .08
    raju.play([(0, 0, X(x=0, y=-1.0, lh='up', rh='hip', brow=.7)), (k60, .3, X(lh='present', gaze=(-.4, .8))), (m10, .3, X(lh='up', mouth='grin', gaze=(0, 0))), (k20, .3, X(rh='present', lh='hip', gaze=(.4, .8), mouth='o')), (half, .25, X(lh='cheek', rh='cheek', eye=1.4, brow=1.3, gaze=(0, 0))), (brd, .02, X(x=200, y=-1.0, keep=True, eye=1.1, lh='hip', rh='point', gaze=(0, .8), brow=.8)), (tea, .3, X(rh=(.30, .40, .02), lh='palm', gaze=(0, 0), mouth='grin'))])
    def f(t):
        i = go(t, D, (-1, 0, 1.85, 6.3, 5.9), (brd, 200, 1.75, 5.7, 5.2)); raju.pose(t)
        if i == 0:
            for j, (x, kw, mn, t0, t1, col) in enumerate(((-.86, 60, 10, k60, m10, GRN), (.86, 20, 30, k20, half, ORG))):
                s = pop(t, t0)
                if not s: continue
                u = ss(t, t0 + .2, t1 + .4); clock(f'k{j}', (x, .3, 2.92), 12, .01 + mn * u, 1.12 * s); y = at((x, .3, 3.60))[1]; tag(f'{kw} kW', .27 * x / .86, y, .085, WHT, BLU, s, k=f'w{j}'); tag(f'{round(mn * u)} मिनट', .27 * x / .86, at((x, .3, 2.12))[1], .092, WHT, col, s, k=f'm{j}')
            title('10 यूनिट भरनी हैं', t, -.2, k60, INK, YEL, .12); title('60 kW: 10 मिनट', t, k60, k20, WHT, GRN, .12); title('20 kW: ?', t, k20, half, WHT, ORG, .125); title('पूरे 30 मिनट!', t, half, brd, WHT, RED, .125); memo('औसत पावर, नुकसान अलग; उदाहरण', t, .5)
            if t < k60: battery('b9', (0, .3, 2.22), .25 + .35 * ss(t, .6, k60), 1.0 * bounce_up(t, -.1), t, col=BLU, big='+10')
        else:
            s = bounce_up(t, brd); put('bd', ('card', 1.9, .82, .10), INK, (200, .4, 3.10), SOUTH, s); put('be', ('card', 1.8, .72, .08), YEL, (200, .35, 3.10), SOUTH, s, False); text3('bt', '100 kW', INK, (200, .30, 3.10), size=.40 * s); strike('sx', (199.15, .1, 2.85), (200.85, .1, 3.35), t, brd + 1.6, RED, .05)
            title('बड़ा नंबर मत देखो!', t, brd, tea, WHT, RED, .11); title('चाय सोच-समझकर!', t, tea, 1e9, INK, YEL, .115)
            if t > tea - .2: [chai(f'g{k}', raju.R + V((.02 + .17 * (k - 1), -.12, .02)), t, 1.05 * pop(t, tea - .2), 1) for k in range(3)]; put('try', 'rod', '#8794a3', raju.R + V((.02, -.12, -.01)), sc=(.34 * pop(t, tea - .2), .20, .03))
    return f, [(0, 'pop'), (k60, 'ticks'), (m10, 'ding'), (k20, 'ticks'), (half, 'error'), (brd, 'whoosh'), (brd + 1.6, 'slip'), (tea, 'boing')]

def s6(c, D):       # one fast charge and the battery is finished?
    studio(0, '#ffe1dc', '#e6b9b0'); studio(200, '#e0f5e4', '#bfe0c6'); road(400); bad, no, trip, use = c('और बैटरी') - .06, c('ऐसा कोई') - .06, c('लंबी यात्रा') - .06, c('तो फ़ास्ट') - .08; g = c.end('बैटरी खराब') + .08
    raju.play([(0, 0, X(x=-.62, y=-1.0, rh='present', lh='cheek', look=.3, gaze=(.8, 0), worry=.7, mouth='o', brow=1)), (g, .3, X(rh='chin', mouth='flat', gaze=(0, .6))), (no, .02, X(x=199.35, y=-1.0, keep=True, worry=0, lh='palm', rh='palm', look=0, gaze=(0, 0), mouth='grin', brow=.9, eye=1.1)), (trip, .02, X(x=460, y=-1.0, keep=True))])
    def f(t):
        i = go(t, D, (-1, .05, 1.60, 5.7, 5.2), (no, 200.05, 1.60, 5.7, 5.3), (trip, 400, 1.30, 7.4, 7.0)); raju.pose(t)
        if i < 2: q = ss(t, bad, bad + .5) * (i == 0); battery('bt', (200 * i + .50, .1, .05), .8, 1.2 * (1 + .03 * math.sin(t * 9) * (i == 1)), t, q); title('1 बार फ़ास्ट चार्ज?', t, -.2, bad, INK, YEL, .11); title('बैटरी खराब?!', t, bad, no, WHT, RED, .125); think(t, g, .60); title('ऐसा कोई नियम नहीं!', t, no, trip, WHT, GRN, .105); tag('गर्मी और आदत का असर होता है', 0, .66, .062, WHT, INK, pop(t, no + .6)); burst(t, no, YEL, .2, .1)
        else:
            d = 8 * (t - trip); moving(400, d); car('ce', (400 + .12 * math.sin(t), -.4, .03), EVC, 1.0, d, 'EV', shake=.008 * math.sin(t * 34)); title('लंबी यात्रा?', t, trip, use, WHT, BLU, .125); title('ज़रूरत हो तो कीजिए!', t, use, 1e9, WHT, GRN, .10); memo('रोज़ की चार्जिंग: कंपनी की सलाह देखिए', t, use)
    return f, [(0, 'pop'), (bad, 'error'), (g, 'ticks'), (no, 'tada'), (trip, 'motor'), (use, 'ding')]

def s7(c, D):       # leave now, or one more tea? The question for the comments
    plaza(0); studio(400, '#ffd45e', '#e0a92f'); nxt, left, go_, tea, you, how = c('अगला पड़ाव') - .06, c('कुछ चार्ज') - .08, c('अब चलूँ') - .06, c('या एक चाय') - .06, c('आप लंबी') - .06, c('किस हिसाब') - .08
    raju.play([(0, 0, X(x=0, y=-1.5, rh=(.24, .40, .10), lh='hip', gaze=(.3, .1), brow=.6, mouth='smile')), (nxt, .3, X(lh='up', mouth='grin', gaze=(0, .6))), (go_, .3, X(lh='point', rh='rest', gaze=(0, 0), brow=1)), (tea, .3, X(rh=(.26, .42, .10), lh='hip', gaze=(.4, .1), mouth='grin', brow=1.2)), (you, .02, X(x=400, y=-1.0, keep=True, rh='point', lh='hip', lean=.10, gaze=(0, 0), mouth='o', brow=.9)), (how, .3, X(lh='brow', rh='hip', lean=.16, brow=1.2))])
    def f(t):
        i = go(t, D, (-1, .1, 1.95, 7.0, 6.6), (go_, .05, 1.75, 5.9, 5.4), (you, 400, 1.68, 4.9, 4.4), (how, 400, 1.62, 4.1, 3.6)); raju.pose(t)
        if i < 2:
            dhabaset(t, '88%', plug=int(t < go_))
            if i == 0:
                u = ss(t, nxt, left + .4); card('mp', 0, .60, 1.02, .20, PAPER, pop(t, .1), 5, .04); [bar(f'rt{j}', -.36 + .09 * j, .617, -.36 + .09 * j + .06, .633, GRN if j / 8 < u else '#c7d0dc', 8) for j in range(8)]; hud('ra', 'ball', EVC, -.38 + .74 * u, .625, .028, layer=12); hud('rb', 'ball', ORG, .38, .625, .028, layer=11); T('ढाबा', -.38, .555, .05, INK, 1, layer=9); T('अगला चार्जर', .30, .555, .05, INK, 1, layer=9)
                title('अगला पड़ाव कितनी दूर?', t, -.2, nxt, INK, YEL, .095); title('आराम से पहुँचूँगा!', t, nxt, left, WHT, GRN, .11); title('चार्ज भी बचेगा!', t, left, go_, WHT, BLU, .12)
            else: title('अब चलूँ?', t, go_, tea, WHT, GRN, .14); title('या एक चाय और?', t, tea, you, INK, YEL, .12); chai('tea', raju.R + V((.02, -.12, .02)), t, 1.5 * pop(t, tea), 1) if t > tea else None
        else: title('आप कब रुकते हो?', t, you, how, WHT, BLU, .115); title('बैटरी % या चाय?', t, how, 1e9, WHT, RED, .115); tag('कमेंट में लिखो!', 0, .635, .095, INK, WHT, pop(t, you + .35) * (1 + .04 * math.sin(t * 7)))
    return f, [(0, 'paper'), (nxt, 'ticks'), (left, 'ding'), (go_, 'whoosh'), (tea, 'pop'), (you, 'whoosh'), (how, 'pop')]
SCENES = [s1, s2, s3, s4, s5, s6, s7]
