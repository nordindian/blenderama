# SPDX-License-Identifier: GPL-3.0-or-later
"""python build_india.py OUT.blend   - vertical (9:16) Hindi version for India: flat RCC roof, PM Surya Ghar, net meter.
In every scene `t` is seconds since its narration started, so the constants are spoken-word times."""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy
from mathutils import Quaternion, Vector as V
import rig as R
from rig import Man, bounce, camera, cl, hud, hudtext, label, line, mix, path, pop, put, screen, ss, static, text, tick
from scenes import callout, grid_mesh, paper

INK, ALU, YEL, ORG, GRN, RED, BLU, WOOD = '#1d2433', '#c3ccd6', '#ffc21a', '#ff7a1a', '#26a65b', '#e23d3d', '#2f7de1', '#c98d52'
HALF = .45; R.K = HALF                      # tan of half the vertical view angle; hud x runs -.5625..+.5625, y -1..1
LEAD, TAIL, HOLD = .3, .3, 4.0
DUR = [12.2, 12.2, 12.2, 11.47, 7.16, 13.17, 12.28, 10.37, 10.61, 7.47]     # voice_india/sN.mp3
raju, pro, pal, disc, insp = Man('raju', None), Man('pro', YEL, ORG), Man('pal', BLU, ORG), Man('disc', '#ffffff', GRN), Man('sparky', BLU, '#ff9d2e')
PI = math.pi

# ---------- house with a flat concrete roof; the camera looks north, so the panels face it (south) ----------
RZ = 5.0; TA = math.radians(20); FY, FZ = 1.15, RZ + .5
def P(u, v, w=0): return V((u, FY + v * math.cos(TA) - w * math.sin(TA), FZ + v * math.sin(TA) + w * math.cos(TA)))
RT = (TA, 0, 0); PW, PH = .98, 1.42; RAF = (-1.25, 0, 1.25); PUR = (.35, 1.1, 1.85, 2.6); PAN = [((i - 1) * PW, .74 + j * PH) for j in range(2) for i in range(3)]

_obj = R.obj
def checked(name, kind, *a, **k):
    o = _obj(name, kind, *a, **k); assert o.data == R.mesh(kind), f'two different things are called {name}'; return o
R.obj = checked

def box(n, col, x, y, z, a, b, c, **k): static(n, 'cube', col, (x, y, z), sc=(a, b, c), **k)
def build():
    grid_mesh(); box('ground', '#a9cf7a', 0, 60, -.5, 900, 200, 1, shadow=False); box('street', '#b9b3a8', 0, -5.6, -.02, 180, 7, .06, shadow=False)
    for i, (x, y, w, h, c) in enumerate(((-9, 16, 6, 4.2, '#f7b7a3'), (-2, 22, 6, 6.2, '#cfe3b4'), (6.5, 17, 6, 5.0, '#b9d7ee'), (14, 24, 7, 7, '#f6d58a'), (-17, 26, 7, 6.5, '#d8c5ea'), (2.5, 34, 7, 8, '#f3c9b0'))):
        box(f'nb{i}', c, x, y, h / 2, w, 5, h, shadow=False); box(f'nbp{i}', '#ffffff', x, y, h, w + .2, 5.2, .3, shadow=False); static(f'nbt{i}', 'rod', '#2b2f38', (x + 1.4, y, h), sc=(.6, .6, 1.1), shadow=False)
        for j in range(2): box(f'nbw{i}{j}', '#7fa7c0', x - 1.3 + 2.6 * j, y - 2.55, h * .6, 1, .1, 1.1, shadow=False)
    box('walls', '#ffe2b8', 0, 2.5, 2.5, 5, 5, 5); box('band', '#e0763c', 0, 2.5, 2.5, 5.14, 5.14, .2); box('slab', '#d3ccc0', 0, 2.5, RZ - .04, 5.3, 5.3, .16)
    for n, x, y, a, b in (('pf', 0, -.08, 5.3, .13), ('pb', 0, 5.08, 5.3, .13), ('pl', -2.58, 2.5, .13, 5.2), ('pr', 2.58, 2.5, .13, 5.2)): box(n, '#ffe2b8', x, y, RZ + .22, a, b, .42); box(n + 'c', '#e0763c', x, y, RZ + .45, a + .06, b + .06, .06)
    box('door', '#3f7f8c', -1.2, -.03, 1.0, 1, .1, 2); static('knob', 'ball', YEL, (-.85, -.1, 1), sc=(.05, .05, .05))
    for i, (x, z) in enumerate(((1.2, 1.35), (-1.3, 3.75), (1.3, 3.75))):
        box(f'wf{i}', '#ffffff', x, -.02, z, 1.3, .1, 1.15)
        for j in range(4): box(f'wg{i}{j}', '#5b6678', x - .39 + .26 * j, -.11, z, .035, .03, 1.0)
    box('chaj', '#e0763c', 1.2, -.25, 2.08, 1.6, .5, .08); box('chaj2', '#e0763c', -1.2, -.3, 2.2, 1.5, .6, .08)
    static('tank', 'rod', '#23272f', (1.75, 4.4, RZ + .04), sc=(.5, .5, 1.05)); static('tanktop', 'cone', '#23272f', (1.75, 4.4, RZ + 1.09), sc=(.5, .5, .2)); static('tanklid', 'rod', '#3a4050', (1.75, 4.4, RZ + 1.2), sc=(.18, .18, .1))
    # wiring diagram (x=200) and meter wall (x=300)
    box('v.wall', '#e8f1f8', 200, 1.2, 3, 20, .2, 12, shadow=False); box('v.floor', '#d9b88f', 200, -4, -.03, 20, 11, .1)
    box('w.wall', '#ffe2b8', 300, 1, 3, 20, .2, 12, shadow=False); box('w.floor', '#b9a58c', 300, -4, -.03, 20, 11, .1)

def sun(t, hx=.43, hy=.87, s=.8, d=60):
    """Placed far away on the screen position (hx, hy)."""
    q = R.cam_mat.to_quaternion(); at = lambda x, y: R.cam_mat @ V((x * R.K * d, y * R.K * d, -d)); e = s * d / 60
    put('sun', 'ball', YEL, at(hx, hy), sc=2.0 * e, shadow=False)
    for i in range(10):
        a = i * PI / 5 + t * .25; r = (.105 + .005 * math.sin(t * 3 + i)) * s
        put(f'ray{i}', 'cone', YEL, at(hx + math.cos(a) * r, hy + math.sin(a) * r), q @ Quaternion((0, 0, 1), a) @ Quaternion((0, 1, 0), PI / 2), (.28 * e, .28 * e, 1.3 * e), False)
def windows(on):
    for i, (x, z) in enumerate(((1.2, 1.35), (-1.3, 3.75), (1.3, 3.75))): put(f'gl{int(on)}{i}', 'cube', '#ffe066' if on else '#9fd3ee', (x, -.06, z), sc=(1.12, .06, .98))
def hair(m): put('hair', 'dome', INK, m.head + m.hq @ V((0, .03, .08)), m.hq @ Quaternion((1, 0, 0), -.3), (.285, .29, .22))
def rj(t, *a, **k): raju.pose(t, *a, **k); hair(raju)

def blocks(f=lambda i: 0):
    for i in range(6):
        d = f(i)
        if d is None: continue
        u, v = RAF[i % 3], (.1, 2.75)[i // 3]; b = P(u, v); put(f'bl{i}', 'cube', '#9b9a96', (u, b.y, RZ + .19 + d), sc=(.46, .46, .30)); put(f'bb{i}', 'cube', '#5d6978', (u, b.y, RZ + .35 + d), sc=(.24, .24, .03))
def frame_(g=1.0):
    """Steel structure; g 0..1 grows legs, then rafters, then purlins."""
    a, b, c = cl(g * 3), cl(g * 3 - 1), cl(g * 3 - 2)
    for i, u in enumerate(RAF):
        for j, v in enumerate((.1, 2.75)):
            p = P(u, v, -.07); z0 = RZ + .34
            if a > .02: line(f'lg{i}{j}', (u, p.y, z0), (u, p.y, mix(z0, p.z, a)), .04, '#8794a3')
        if b > .02: v1 = mix(-.05, 2.95, b); put(f'rf{i}', 'cube', '#8794a3', P(u, (v1 - .05) / 2, -.07), RT, (.07, v1 + .05, .07))
        if a >= 1 and b > .5: q = P(u, 2.75, -.07); line(f'br{i}', (u, q.y, RZ + .5), P(u, 1.7, -.07), .025, '#8794a3')
    for j, v in enumerate(PUR):
        k = cl(c * 4 - j)
        if k > .02: put(f'pu{j}', 'cube', ALU, P(0, v, .0), RT, (3.05 * k, .07, .07))
def panel(i, w=.07, tilt=0, name='p'):
    u, v = PAN[i]; q = (TA + tilt, 0, 0); c = P(u, v, w); n = V((0, -math.sin(TA + tilt), math.cos(TA + tilt)))
    put(f'{name}f{i}', 'cube', '#dfe5ec', c, q, (PW - .03, PH - .03, .05)); put(f'{name}c{i}', 'cube', '#17386b', c + n * .01, q, (PW - .1, PH - .1, .05)); put(f'{name}g{i}', 'grid', '#7ea3d8', c + n * .04, q, (PW - .1, PH - .1, 1), False)
def system(): blocks(); frame_(); [panel(i) for i in range(6)]
def anchor(x, s=1):
    if s: put(f'an{x}', 'cube', RED, (x, 4.6, RZ + .1), sc=(.3 * s, .3 * s, .14)); put(f'ar{x}', 'ball', RED, (x, 4.6, RZ + .22), sc=.09 * s)
def rope(m, x, k=1): a, b = V((x, 4.6, RZ + .22)), m.back; path('rope' + m.n, [a, (a + b) / 2 - V((0, 0, .2)), b], .022, '#ffe14d', k)
def crew(t, ha=None, hb=None, cr=0, lean=0, y=1.35):
    pro.pose(t, (-2.0, y, RZ + .04), yaw=1.15, harness=1, rh=ha, crouch=cr, lean=lean); pal.pose(t + .4, (2.0, y, RZ + .04), yaw=-1.15, harness=1, lh=hb, crouch=cr, lean=lean); anchor(-2.2); anchor(1.0); rope(pro, -2.2); rope(pal, 1.0)

def outside(t, D, z=0): k = ss(t, 0, D); camera((mix(-.5, .5, k), -15.0 + z, 6.4), (0, 1, .85))
def rooftop(t, D, z=0): k = ss(t, 0, D); camera((mix(-.35, .35, k), -7.9 + z, 10.2), (0, 2.0, RZ - .45)); windows(False)

def step(n, s, t, end):
    x = -1.3 * (1 - ss(t, .0, .4)) - 1.3 * ss(t, end - .3, end); size = .09; _, w, _ = text(f'st{n}', s, '#ffffff'); w = round(w * size + .16, 3); L = -w / 2 - .02 + x
    hud(f'sb{n}', ('card', w, .165, .05), INK, L + .10 + w / 2, .80, layer=4); hudtext(f'st{n}', s, L + .125 + w / 2, .80, size, '#ffffff', layer=5)
    hud(f'sn{n}', ('card', .21, .21, .105), '#ffb400', L + .05, .80, layer=6); hudtext(f'sm{n}', str(n), L + .05, .80, .13, INK, layer=7)

# ---------- scenes ----------
def s1(t, D):
    outside(t, D); sun(t); windows(False)
    if 1.5 < t < 4.9:                       # sun on the roof
        for i in range(12): q = (t * .7 + i / 12) % 1; a = R.cam_mat @ V((.40 * HALF * 16, .82 * HALF * 16, -16)); put(f'ph{i}', 'ball', YEL, a.lerp(V((-1.8 + (i * 5 % 12) * .33, 2.2, RZ + .1)), q), sc=.09 * min(1, q * 5), shadow=False)
    b = pop(t, 4.7, 7.1); g = mix(1, 1.6, ss(t, 5.5, 6.3)); x = mix(-3.6, -.5, ss(t, -.3, 1.1)); w = t < 1.05
    a = dict(yaw=PI / 2, walk=t * 9) if w else dict(rh=(.42, .1, .45 + .1 * math.sin(t * 14))) if t < 2 else dict(rh=(.35, -.1, .55), tilt=-.12) if t < 4.7 else dict(lh=(-.28, .1, .3), rh=(.28, .1, .3), sad=True, tilt=.12 * math.sin(t * 9)) if t < 7.1 else dict(rh=(.35, -.1, .55), lh=(-.35, 0, .5))
    rj(t, (x, -1.3, 0), **a)
    if t < 2.6: X, Y = screen(raju.head); label('nm', 'राजू', X, Y + .11, .07, INK, YEL, pop(t, .4, 2.3))
    if b:
        X, Y = screen(raju.head); r = .06 * math.sin(t * 20) * ss(t, 5.5, 5.9); X += .30; Y += .10; s = b * g
        hud('bill', ('card', .27, .34, .02), '#ffffff', X, Y, s, r, 1); hudtext('bh', 'बिजली का बिल', X, Y + .12 * s, .034, INK, s, r, 2); hudtext('br', '₹₹₹', X, Y - .03 * s, .12, RED, s, r, 2)
    label('ttl', 'छत पर सोलर\nकैसे लगता है?', 0, .58, .12, INK, YEL, pop(t, 7.3), layer=5)

def s2(t, D):
    k = ss(t, 9.6, 10.4); camera((0, mix(-10.3, -10.8, k), 1.9), (0, 0, .85)); windows(False)
    rj(t, (mix(-.95, -.62, k), -2.2, 0), yaw=mix(.6, 1.2, k), rh=(.12, .38, -.05) if t < 9.6 else V((0, -2.35, 1.02 + .05 * math.sin(t * 13) * (t > 10.7))) if t > 10.6 else None, talk=False)
    if t < 9.6: put('phs', 'cube', INK, raju.R + V((.02, -.04, .1)), (0, 0, .6), (.13, .03, .24))
    s = pop(t, 2.0, 6.2)
    if s:                                   # generic phone screen, not a copy of the real portal
        X, Y = .16, .24; f = lambda dx, dy: (X + dx * s, Y + dy * s)
        hud('ph', ('card', .54, .86, .06), INK, *f(0, 0), s, layer=2); hud('phw', ('card', .49, .79, .04), '#ffffff', *f(0, 0), s, layer=3); hud('phb', ('card', .49, .17, .04), ORG, *f(0, .31), s, layer=4)
        hudtext('pht', 'पीएम सूर्य घर', *f(0, .31), .075, '#ffffff', s, layer=5); hudtext('phu', 'pmsuryaghar.gov.in', *f(0, .19), .037, BLU, s, layer=5)
        for i, w in enumerate(('रजिस्टर', 'बिजली कनेक्शन', 'बैंक खाता')):
            y = .09 - i * .125; hud(f'fl{i}', ('card', .42, .095, .02), '#e8edf3', *f(0, y), s, layer=4); hudtext(f'fw{i}', w, *f(-.035, y), .038, INK, s, layer=5); tick(f'ft{i}', *f(.165, y), .028, pop(t, 3.2 + .55 * i, 6.2), layer=5)
        p = 1 - .1 * ss(t, 5.15, 5.25) * (1 - ss(t, 5.3, 5.45)); label('apl', 'अप्लाई करें', *f(0, -.30), .06, '#ffffff', GRN if t > 5.2 else BLU, s * p, layer=6)
    paper('ok', .14, .22, pop(t, 6.4, 9.9) * .72, -.05, 'डिस्कॉम', 'मंज़ूर', (t - 8.6) / .15)
    if t > 9.7:
        x = mix(3.0, .62, ss(t, 9.7, 10.6)); w = t < 10.55; pro.pose(t, (x, -2.2, 0), yaw=-1.2, walk=t * 9 if w else None, rh=None if w else V((.04, -2.35, 1.02 + .05 * math.sin(t * 13))))
        label('rv', 'रजिस्टर्ड वेंडर', .02, .46, .08, INK, YEL, pop(t, 10.5)); tick('rvt', .0, .30, .055, pop(t, 11.1))

def s3(t, D):
    k = ss(t, 8.0, 9.0); windows(False); a, b = V((-.2, -7.0, 9.8)), V((0, 2.0, RZ - .45)); c, d = V((-1.0, -4.6, 7.7)), V((-.75, 1.5, RZ + .1)); camera(a.lerp(c, k), b.lerp(d, k))
    hz = pop(t, 10.0); x = mix(-2.0, -1.0, ss(t, .2, 1.6)); w = .2 < t < 1.55; an = V((-1.6, 4.6, RZ + .22))
    pro.pose(t, (x, 1.5, RZ + .04), yaw=PI / 2 if w else mix(.5, 0, k), walk=t * 9 if w else None, harness=hz, talk=2.9 < t < 7.4, lh=(-.15, .3, -.12) if t < 8.2 else (-.3, .05, .1) if hz else (-.2, .2, -.2), rh=(.4, .25, .1 + .05 * math.sin(t * 5)) if 2.6 < t < 8 else (.3, .05, .1) if hz else None)
    if t < 8.2: put('clip', 'cube', WOOD, pro.L + V((.08, -.05, .06)), (1.1, 0, 0), (.3, .4, .03)); put('clipp', 'cube', '#ffffff', pro.L + V((.08, -.07, .08)), (1.1, 0, 0), (.25, .33, .03))
    if hz: put('an', 'cube', RED, (-1.6, 4.6, RZ + .1), sc=(.3, .3, .14)); path('rp', [an, (an + pro.back) / 2 - V((0, 0, .15)), pro.back], .026, '#ffe14d', ss(t, 10.4, 10.9))
    for i, (tt, w_, p, dx, dy, c) in enumerate(((4.3, 'मज़बूती', (.7, .5, RZ + .05), .10, .09, INK), (5.3, 'वॉटरप्रूफ़िंग', (1.0, 2.0, RZ + .05), -.08, .13, BLU), (6.6, 'छाया', (1.7, 3.6, RZ + .05), -.10, .19, '#6a5acd'))):
        s = pop(t, tt, 8.0); callout(f'ck{i}', w_, p, dx, dy, s, c, .065)
        if s and t > tt + .45: X, Y = screen(p); _, W, _ = text(f'ck{i}', w_, INK); tick(f'ct{i}', X + dx - (W * .065 / 2 + .085), Y + dy, .035, pop(t, tt + .45, 8.0), layer=8)
    s = pop(t, 6.6, 8.0)
    if s: put('shade', 'rod', '#8f887c', (1.75, 3.6, RZ + .045), sc=(.55 * s, .75 * s, .01), shadow=False)
    if 5.3 < t < 8:                         # rain bounces off
        for i in range(8): q = ((t - 5.3) * 1.3 + i * .37) % 1; put(f'dr{i}', 'ball', '#3f9df0', (.55 + (i * .53 % 1) * 1.0, 1.7 + (i * .31 % 1) * .7, RZ + .1 + 1.6 * (1 - q)), sc=(.04, .04, .09), shadow=False)
    if hz: callout('hn', 'हार्नेस', pro.head - V((-.1, .1, .5)), .26, .06, hz, BLU, .08)
    s = pop(t, 8.2, 9.9); label('ht', 'ऊँचाई = ख़तरा', .27, .22, .062, '#ffffff', RED, s)

def s4(t, D):
    rooftop(t, D); f = lambda i: None if t < 2.0 + i * .22 else 2.6 * (1 - bounce(t, 2.0 + i * .22, 2.5 + i * .22)); blocks(f); g = cl((t - 4.7) / 2.3)
    if g: frame_(g)
    m = math.sin(t * 9) * .05; busy = 2 < t < 7.1; crew(t, (.25, .4, -.1 + m) if busy else None, (-.25, .4, -.1 - m) if busy else None, .35 * busy, .2 * busy)
    callout('bk', 'सीमेंट के ब्लॉक', (0, P(0, .1).y, RZ + .2), 0, -.15, pop(t, 3.3, 5.0), INK, .062); callout('sl', 'स्टील स्ट्रक्चर', P(0, 2.6), 0, .12, pop(t, 5.5, 7.4), BLU, .062)
    s = pop(t, 7.5)
    if s:                                   # tilt, and an arrow pointing south (towards the camera)
        a, b = V((0, .9, RZ + .55)), V((0, mix(.9, -.35, ss(t, 7.6, 8.1)), RZ + .55)); line('ar', a, b, .06, ORG, False); put('arh', 'cone', ORG, b, (PI / 2, 0, 0), (.2 * s, .2 * s, .75 * s), False)
        label('dk', 'दक्षिण', *[c + d for c, d in zip(screen(b), (.22, -.03))], .075, '#ffffff', ORG, s)
        q = pop(t, 8.45)                    # side view of the tilt
        if q:
            f = lambda dx, dy: (.33 + dx * q, .55 + dy * q); hud('ti', ('card', .36, .27, .04), '#ffffff', *f(0, 0), q, layer=6); e = TA * ss(t, 8.6, 9.2); L = .25
            hud('ti0', ('card', 1, 1, .01), '#8794a3', *f(0, -.03), (L * q, .012 * q, 1), layer=7); hud('ti1', ('card', 1, 1, .01), '#17386b', *f(-L / 2 + L / 2 * math.cos(e), -.03 + L / 2 * math.sin(e)), (L * q, .02 * q, 1), e, 8); hudtext('tit', 'झुकाव', *f(0, -.09), .055, RED, q, layer=8)
    if t > 9.7:
        sun(t, -.38, .57, .75 * pop(t, 9.7), 7); src = R.cam_mat @ V((-.33 * HALF * 14, .5 * HALF * 14, -14))
        for i in range(12): q = (t * .8 + i / 12) % 1; put(f'ph{i}', 'ball', YEL, src.lerp(P(-1.3 + (i * 5 % 12) * .24, .4 + (i * 7 % 12) * .2), q), sc=.075 * min(1, q * 5), shadow=False)

def s5(t, D):
    rooftop(t, D, .3); blocks(); frame_()
    for i in range(6):
        t0 = 2.3 + i * .42
        if t > t0: panel(i, .07 + 2.6 * (1 - bounce(t, t0, t0 + .5)), .4 * (1 - ss(t, t0, t0 + .45)))
    for i in range(4):
        for j in range(4):
            s = pop(t, 5.1 + i * .08 + j * .05)
            if s: put(f'cl{i}{j}', 'cube', ORG, P((i - 1.5) * PW, PUR[j], .12 + .4 * (1 - min(1, s))), RT, (.10 * s, .14 * s, .07))
    m = .06 * math.sin(t * 9); up = 2.2 < t < 5; work = 5 <= t < 6.4; h = (.25, .35, .35 + m) if up else (.25, .4, -.12 + m) if work else (.34, 0, .55) if t > 6.5 else None
    crew(t, h, None if h is None else (-h[0], h[1], h[2]), .3 * work, .2 * work)
    callout('cc', 'क्लैंप', P(.5 * PW, PUR[0], .15), .12, -.17, pop(t, 5.3), ORG, .075); X, Y = screen(P(0, 2.9)); tick('dn', X, Y + .1, .06, pop(t, 6.4))

def s6(t, D):
    if t < 8.65:                            # sun -> panel -> inverter -> home, top to bottom
        k = ss(t, 0, 8.6); camera((200 + mix(-.15, .15, k), -10.2, 1.8), (200, 0, .95)); q = (1.15, 0, 0); c = V((199.75, .5, 3.45)); on = t > 6.9
        put('v.pf', 'cube', '#dfe5ec', c, q, (2.0, 1.25, .08)); put('v.pc', 'cube', '#17386b', c + V((0, -.03, .01)), q, (1.9, 1.15, .08)); put('v.pg', 'grid', '#7ea3d8', c + V((0, -.085, .03)), q, (1.9, 1.15, 1), False)
        x = 199.75; s = pop(t, 2.3); a = pop(t, 4.0); b = pop(t, 6.3)
        if a: line('v.w1', (x, .4, 3.05), (x, .4, 2.45), .045, INK)
        if s: put('v.inv', 'cube', '#ffffff', (x, .4, 2.05), sc=(.95 * s, .3, .75 * s)); put('v.ivb', 'cube', BLU, (x, .24, 2.27), sc=(.95 * s, .02, .13 * s)); put('v.led', 'ball', '#4be07f', (x + .33, .23, 1.82), sc=.045 * s); label('inv', 'इन्वर्टर', *screen((x - 1.15, .2, 2.05)), .062, '#ffffff', INK, s)
        if b: line('v.w2', (x, .4, 1.66), (x, .4, .45), .045, INK); line('v.w3', (x, .4, .45), (199.1, .4, .45), .045, INK)
        for i in range(5):
            u = (t * .9 + i / 5) % 1
            if a: put(f'e{i}', 'ball', YEL, (x, .33, mix(3.0, 2.5, u)), sc=.075 * a, shadow=False)
            if b: put(f'f{i}', 'ball', ORG, (x + .06 * math.sin(t * 14 + i), .33, mix(1.6, .5, i / 4)), sc=.075 * b, shadow=False)
        label('dc', 'DC', *screen((x + .75, .3, 2.75)), .085, INK, YEL, a); label('ac', 'AC', *screen((x + .55, .3, 1.15)), .085, '#ffffff', ORG, b)
        put('v.lp', 'rod', WOOD, (198.95, .3, 0), sc=(.22, .22, .06)); line('v.ls', (198.95, .3, 0), (198.95, .3, 1.05), .035, WOOD); put('v.l1' if on else 'v.l0', 'cone', '#ffe066' if on else '#9aa5b3', (198.95, .3, 1.0), sc=(.32, .32, .5))
        rj(t, (201.05, -.4, abs(math.sin((t - 6.9) * 8)) * .10 if on else 0), yaw=-.4, lh=(-.33, 0, .55) if on else (-.35, .1, .3) if t > 2.5 else None, rh=(.33, 0, .55) if on else None); return
    outside(t, D + 4, .6); windows(True); system(); e = ss(t, 9.7, 10.9)      # earthing and lightning arrester
    sun(t)
    g = [P(1.25, .1, -.07), V((2.72, .6, RZ + .55)), V((2.72, -.12, RZ + .4)), V((2.72, -.12, .1)), V((2.72, -.6, .05))]
    if e: path('gnd', g, .05, '#2fd06f', e); put('pit', 'cube', '#6d7078', (2.72, -.7, .08), sc=(.5, .5, .16)); callout('er', 'अर्थिंग', V((2.72, -.12, 1.3)), -.24, .0, pop(t, 10.1), GRN, .075)
    s = pop(t, 11.0); m = V((-2.2, 4.6, RZ))
    if s:
        line('la', m, m + V((0, 0, 1.75 * s)), .05, '#b8733a'); put('la1', 'cone', '#b8733a', m + V((0, 0, 1.75 * s)), sc=(.09, .09, .35)); put('pit2', 'cube', '#6d7078', (-2.72, -.35, .08), sc=(.5, .5, .16)); path('lad', [m + V((0, 0, .1)), V((-2.72, 4.6, RZ + .55)), V((-2.72, -.12, RZ + .55)), V((-2.72, -.12, .1))], .04, '#b8733a')
        label('lat', 'लाइटनिंग\nअरेस्टर', -.25, .22, .06, '#ffffff', INK, s)
        if 11.7 < t < 12.4 and (t * 9) % 2 < 1.4: T = m + V((0, 0, 2.1)); path('zap', [T + V((1.3, 0, 2.5)), T + V((.6, 0, 1.6)), T + V((.85, 0, 1.3)), T], .06, YEL, 1, False)
    rj(t, (-.3, -1.3, 0), rh=(.35, -.1, .55), tilt=-.1)

def s7(t, D):
    k = ss(t, 6.9, 7.8); camera((300 + .5 * k, mix(-9.4, -10.2, k), 1.9), (300 + .5 * k, 0, .85))
    x0 = 299.4; put('mb', 'cube', '#8e9aa8', (x0, .8, 2.35), sc=(1.0, .18, 1.25)); n = pop(t, 5.4)
    if n:
        d = mix(1.6, 0, bounce(t, 5.4, 6.0)); put('mt', 'cube', '#ffffff', (x0, .62 - d * .3, 2.35 + d), sc=(.78, .16, .95)); put('mts', 'cube', '#bfe3c2', (x0, .52 - d * .3, 2.55 + d), sc=(.58, .03, .28)); put('mtr', 'cube', RED, (x0 - .15, .52 - d * .3, 2.12 + d), sc=(.16, .03, .16)); put('mtg', 'cube', GRN, (x0 + .15, .52 - d * .3, 2.12 + d), sc=(.16, .03, .16))
        if t > 6: label('nml', 'नेट मीटर', *screen((x0, .5, 3.35)), .08, INK, YEL, pop(t, 6.0))
    else: put('om', 'rod', '#ffffff', (x0, .71, 2.4), (PI / 2, 0, 0), (.32, .32, .08))
    x = mix(303, 300.6, ss(t, 1.4, 2.7)); w = 1.4 < t < 2.65; out = ss(t, 7.0, 8.0); wk = 7.0 < t < 8.0
    if t < 8.0:
        disc.pose(t, (x + 3 * out, -.3, 0), yaw=-PI / 2 if w else PI / 2 if wk else -2.2 if t < 6.4 else -.3, walk=t * 9 if w or wk else None, lh=(-.12, .3, -.1) if t < 5.2 else (-.2, .4, .5) if t < 6.2 else (-.12, .3, -.1), talk=2.8 < t < 5)
        if t < 5.2: put('clip', 'cube', WOOD, disc.L + V((.05, -.08, .1)), (1.3, 0, 0), (.3, .4, .03)); put('clipp', 'cube', '#ffffff', disc.L + V((.05, -.11, .1)), (1.3, 0, 0), (.25, .33, .03))
        X, Y = screen(disc.head); label('dl', 'डिस्कॉम', X, Y + .13, .058, '#ffffff', GRN, pop(t, 2.7, 6.8))
    tick('ins', *screen((x0, .5, 2.4)), .085, pop(t, 4.0, 5.2))
    if t > 7.3:                             # spare power goes out to the grid pole
        s = pop(t, 7.3); px = 301.75; put('pole', 'cube', '#8c8478', (px, .6, 1.6 * s), sc=(.14, .14, 3.2 * s)); put('arm', 'cube', '#8c8478', (px, .6, 2.95 * s), sc=(1.0, .1, .1))
        for i in range(2): put(f'ins{i}', 'ball', '#ffffff', (px - .4 + .8 * i, .6, 3.08 * s), sc=.075)
        a, b = V((x0 + .5, .6, 2.6)), V((px - .4, .6, 3.02)); m = (a + b) / 2 - V((0, 0, .22)); path('gw', [a, m, b], .035, INK, ss(t, 7.4, 7.9)); label('gr', 'ग्रिड', *screen((px - .05, .5, 3.45)), .075, '#ffffff', BLU, pop(t, 8.3))
        if t > 7.9:
            for i in range(7): q = (t * .55 + i / 7) % 1; p = a.lerp(m, q * 2) if q < .5 else m.lerp(b, q * 2 - 1); put(f'gd{i}', 'ball', YEL, p - V((0, .06, 0)), sc=.085, shadow=False)
        rj(t, (299.35, -.6, 0), yaw=.5, rh=(.4, .1, .4) if t < 9.6 else (.2, .35, .05))
    s = pop(t, 9.7)
    if s:
        X, Y = .22, .08; f = lambda dx, dy: (X + dx * s, Y + dy * s); hud('eb', ('card', .56, .52, .03), '#ffffff', *f(0, 0), s, layer=6); hudtext('ebh', 'बिजली का बिल', *f(0, .19), .06, INK, s, layer=7); hud('ebl', ('card', 1, 1, .01), '#b9c3d0', *f(0, .13), (.48 * s, .008, 1), layer=7)
        q = pop(t, 10.1); hud('eb1', 'tri', RED, *f(-.215, .045), .055 * q, -PI / 2, 8); hudtext('ebt1', 'ग्रिड से ली', *f(.03, .045), .062, RED, q, layer=7); q = pop(t, 10.6); hud('eb2', 'tri', GRN, *f(-.215, -.065), .055 * q, PI / 2, 8); hudtext('ebt2', 'ग्रिड को दी', *f(.03, -.065), .062, GRN, q, layer=7)
        q = pop(t, 11.2); hudtext('ebt3', '= हिसाब', *f(0, -.185), .07, INK, q, layer=7)

def s8(t, D):
    k = ss(t, 0, D); camera((mix(.2, -.2, k), -10.8, 1.9), (0, 0, .85)); windows(True); hop = abs(math.sin(t * 7)) * .22 if t > 7.6 else 0
    rj(t, (-.55, -2.2, hop), rh=(.36, .05, .5), lh=(-.35, 0, .5) if t > 6 else None, tilt=-.08 if t < 6 else 0)
    label('sq', 'सब्सिडी', 0, .82, .10, '#ffffff', ORG, pop(t, .5), layer=4); label('el', 'पात्र घर', -.30, .655, .062, '#ffffff', BLU, pop(t, 1.7)); label('kw', '3 kW या ज़्यादा', .17, .655, .062, '#ffffff', BLU, pop(t, 3.1))
    s = pop(t, 6.0); label('amt', '₹78,000 तक', 0, .455, .12, INK, YEL, s * (1 + .015 * math.sin(t * 6)), layer=4)
    b = pop(t, 7.8); c = V((.75, -1.6, 0))
    if b:
        put('bk0', 'cube', '#ffffff', c + V((0, 0, .5 * b)), sc=(1.05 * b, .5, .95 * b)); put('bk1', ('prism', ((-.68, 0), (.68, 0), (0, .42)), .6), BLU, c + V((0, 0, 1.0 * b)), sc=b); label('bkl', 'बैंक खाता', *screen(c + V((0, -.3, .5))), .055, '#ffffff', INK, b)
        for i in range(8): q = (t * .8 + i / 8) % 1; put(f'cn{i}', 'rod', YEL, c + V((.35 * math.sin(i * 2.4), .1, mix(2.35, 1.2, q))), (PI / 2, t * 4 + i, 0), (.12 * min(1, 6 * (1 - q)), .12 * min(1, 6 * (1 - q)), .04), False)
    label('tc', 'शर्तें लागू, पोर्टल पर जाँचें', 0, .30, .036, '#ffffff', '#5b6678', pop(t, 6.6))

def s9(t, D):
    k = ss(t, 7.6, 8.4); camera((0, mix(-10.4, -10.9, k), 1.9), (0, 0, .85)); windows(True); nope = 1.2 < t < 8; hire = t > 8.0
    rj(t, (0, -2.4, 0), tilt=.12 * math.sin(t * 9) if nope else 0, **(dict(lh=(-.42, .1, .1), rh=(.38, .15, 0), sad=nope) if t < 8 else dict(rh=(.34, 0, .52), lh=(-.34, 0, .52))))
    if t < 8: put('hm1', 'rod', WOOD, raju.L + V((0, 0, -.12)), sc=(.035, .035, .5)); put('hm2', 'cube', '#5d6978', raju.L + V((0, 0, .42)), sc=(.36, .13, .14))
    label('diy', 'ख़ुद लगाने की\nगाइड नहीं', 0, .65, .095, '#ffffff', RED, pop(t, 1.3, 7.8)); X, Y = screen(raju.head); tick('no', X + .2, Y + .06, .06, pop(t, 2.6, 7.8), ok=False)
    label('w1', 'करंट', -.37, .37, .072, INK, YEL, pop(t, 3.7, 7.8)); label('w2', 'गिरना', .37, .37, .072, INK, YEL, pop(t, 4.5, 7.8)); s = pop(t, 6.4, 7.8); label('w3', 'जानलेवा', 0, .37, .062, '#ffffff', RED, s)
    if t > 7.8:
        w = t < 8.8; e = ss(t, 7.9, 8.8); pro.pose(t, (mix(-3.2, -1.15, e), -2.4, 0), harness=1, yaw=1.2 if w else 0, walk=t * 9 if w else None, lh=None if w else (-.33, 0, .5)); pal.pose(t, (mix(3.2, 1.15, e), -2.4, 0), harness=1, yaw=-1.2 if w else 0, walk=t * 9 if w else None, rh=None if w else (.33, 0, .5))
        label('hire', 'रजिस्टर्ड वेंडर\nसे ही करवाएँ', 0, .56, .12, INK, YEL, pop(t, 8.4)); tick('hk', 0, .29, .06, pop(t, 9.4))

def s10(t, D):
    k = ss(t, -.3, 2.5); camera((mix(.6, 0, k), mix(-15.4, -14.8, k), 6.4), (0, 1, .85)); sun(t); windows(True); system()
    for i, (m, x) in enumerate(((pro, -1.75), (raju, 0), (pal, 1.75))):
        hop = abs(math.sin(t * 6 + i)) * .2 if 5.8 < t < 8.4 else 0; a = dict(rh=(.36, 0, .5 + .06 * math.sin(t * 9 + i))) if t < 4 else dict(lh=(-.34, 0, .55), rh=(.34, 0, .55))
        m.pose(t, (x, -1.4, hop), harness=1 if m is not raju else 0, talk=m is raju and t < 7.3, **a)
        if m is raju: hair(m)
    label('like', 'वीडियो पसंद आया?', 0, .70, .10, INK, YEL, pop(t, .1, 3.7)); s = pop(t, 4.0)
    if s: hud('ch', ('card', 1.0, .22, .06), '#ffffff', 0, .76, s, layer=4); hud('chi', ('card', .17, .125, .04), RED, -.385, .76, s, layer=5); hud('cht', 'tri', '#ffffff', -.382, .76, .055 * s, layer=6); hudtext('chn', 'InfoCapsule4U', .09, .76, .118, INK, s, layer=5)
    press = 1 - .1 * ss(t, 6.55, 6.65) * (1 - ss(t, 6.7, 6.85)); s = pop(t, 5.6) * press * (1 + .025 * math.sin(t * 5) * (t > 7))
    if s: label('sub', 'सब्सक्राइब करें', 0, .52, .10, '#ffffff', RED, s, layer=4)
    if t > 6.7: tick('subt', .42, .60, .055, pop(t, 6.75), layer=7)
    c = ss(t, 5.9, 6.5)
    if 5.8 < t < 8.2: hud('cur0', 'arrow', '#ffffff', mix(.5, .13, c), mix(-.1, .50, c), .13 * press, layer=12); hud('cur1', 'arrow', INK, mix(.5, .13, c) - .008, mix(-.1, .50, c) + .013, .153 * press, layer=11)
    label('cr2', 'Voice: elevenlabs.io', 0, -.58, .036, '#ffffff', INK, pop(t, 7.9))

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
STEPS = {1: 'आवेदन', 2: 'छत की जाँच', 3: 'स्ट्रक्चर', 4: 'सोलर पैनल', 5: 'वायरिंग', 6: 'नेट मीटर'}
CAPS = [[(0, 1.4, 'मिलिए राजू से।'), (1.5, 4.6, 'इनकी छत पर\nदिन भर धूप रहती है,'), (4.64, 7.1, 'और बिजली का बिल\nबढ़ता ही जाता है।'), (7.28, 12.4, 'चलिए देखते हैं, भारत में घर की\nछत पर सोलर कैसे लगता है।')],
        [(0, 2.3, 'स्टेप एक: आवेदन।'), (2.4, 6.2, 'पीएम सूर्य घर पोर्टल पर\nरजिस्टर करके अप्लाई करें।'), (6.32, 10.0, 'बिजली कंपनी, यानी डिस्कॉम,\nमंज़ूरी देती है।'), (10.08, 12.4, 'फिर रजिस्टर्ड वेंडर चुनें।')],
        [(0, 2.7, 'स्टेप दो: छत की जाँच।'), (2.88, 5.24, 'वेंडर पक्की छत की मज़बूती,'), (5.28, 8.05, 'वॉटरप्रूफ़िंग और छाया\nदेखता है।'), (8.12, 12.4, 'ऊँचाई पर काम करते समय,\nहार्नेस पहनना ज़रूरी है।')],
        [(0, 2.05, 'स्टेप तीन: स्ट्रक्चर।'), (2.1, 4.84, 'सीमेंट के मज़बूत ब्लॉक पर,'), (4.88, 7.2, 'स्टील का स्ट्रक्चर\nकसा जाता है।'), (7.24, 9.76, 'इसे दक्षिण की ओर\nझुकाकर रखते हैं,'), (9.8, 11.7, 'ताकि ज़्यादा धूप मिले।')],
        [(0, 2.4, 'स्टेप चार: पैनल।'), (2.64, 5.08, 'हर पैनल को स्ट्रक्चर पर रखकर,'), (5.12, 7.4, 'क्लैंप से कस दिया जाता है।')],
        [(0, 2.3, 'स्टेप पाँच: वायरिंग।'), (2.56, 5.55, 'इन्वर्टर, पैनल की\nडीसी बिजली को,'), (5.6, 8.6, 'घर में चलने वाली\nएसी बिजली में बदलता है।'), (8.8, 13.4, 'सुरक्षा के लिए, अर्थिंग और\nलाइटनिंग अरेस्टर भी लगते हैं।')],
        [(0, 2.5, 'स्टेप छह: नेट मीटर।'), (2.8, 5.08, 'डिस्कॉम सिस्टम की\nजाँच करती है,'), (5.12, 7.12, 'और नेट मीटर लगाती है।'), (7.16, 9.76, 'अब बची हुई बिजली\nग्रिड में जाती है,'), (9.8, 12.5, 'और बिल में उसका\nहिसाब होता है।')],
        [(0, 1.5, 'और सब्सिडी?'), (1.68, 6.0, 'पात्र घरों को, तीन किलोवॉट\nया उससे बड़े सिस्टम पर,'), (6.08, 7.86, 'अठहत्तर हज़ार रुपये तक,'), (7.92, 10.6, 'सीधे बैंक खाते में\nमिल सकते हैं।')],
        [(0, 3.6, 'याद रखें, यह ख़ुद लगाने की\nगाइड नहीं है।'), (3.68, 8.08, 'करंट और ऊँचाई से गिरना,\nदोनों जानलेवा हो सकते हैं।'), (8.12, 10.8, 'काम रजिस्टर्ड वेंडर से ही\nकरवाएँ।')],
        [(0, 1.3, 'वीडियो पसंद आया?'), (1.48, 7.7, 'ऐसे ही और वीडियो के लिए\nInfoCapsule4U को सब्सक्राइब करें!')]]
SFX = [(1, 4.7, 'pop'), (1, 5.5, 'whoosh'), (1, 7.3, 'ding'), (2, 2.0, 'whoosh'), (2, 3.2, 'click'), (2, 3.75, 'click'), (2, 4.3, 'click'), (2, 5.2, 'pop'), (2, 6.4, 'whoosh'), (2, 8.7, 'thud'), (2, 11.1, 'ding'),
       (3, 4.3, 'pop'), (3, 5.3, 'pop'), (3, 6.6, 'pop'), (3, 8.2, 'whoosh'), (3, 10.0, 'click'), (3, 10.8, 'click'), (4, 4.8, 'drill'), (4, 7.5, 'pop'), (4, 8.45, 'pop'), (4, 9.7, 'ding'), (5, 6.4, 'ding'),
       (6, 2.3, 'pop'), (6, 4.0, 'pop'), (6, 6.3, 'pop'), (6, 6.9, 'ding'), (6, 9.7, 'whoosh'), (6, 11.0, 'pop'), (6, 11.7, 'thud'), (7, 4.0, 'ding'), (7, 5.9, 'thud'), (7, 7.3, 'pop'), (7, 9.7, 'whoosh'), (7, 11.2, 'pop'),
       (8, .5, 'pop'), (8, 1.7, 'pop'), (8, 3.1, 'pop'), (8, 6.0, 'ding'), (8, 7.8, 'pop'), (9, 1.3, 'thud'), (9, 3.7, 'pop'), (9, 4.5, 'pop'), (9, 8.4, 'ding'), (10, .1, 'pop'), (10, 4.0, 'whoosh'), (10, 5.6, 'pop'), (10, 6.6, 'click'), (10, 6.75, 'ding')]
SFX += [(4, 2.35 + i * .22, 'thud') for i in range(6)] + [(5, 2.65 + i * .42, 'thud') for i in range(6)] + [(5, 5.1 + i * .08, 'click') for i in range(4)]

if __name__ == '__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    R.FONT = bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'); R.SHAPED_FONT = os.path.join(HERE, 'fonts', 'Mukta-ExtraBold.ttf')
    cam = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')); sc.collection.objects.link(cam)
    cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 24; cam.data.lens = 12 / HALF; cam.data.clip_start = .1; cam.data.clip_end = 300; sc.camera = cam
    build(); n = 0; starts = []
    for i, (fn, d) in enumerate(zip(SCENES, DUR)):
        end = d + (HOLD if i == 9 else TAIL); fr = round((LEAD + end) * R.FPS); starts.append(n / R.FPS + LEAD); sc.timeline_markers.new(f'scene {i + 1}', frame=n + 1)
        for k in range(fr):
            R.frame = n + k + 1; t = k / R.FPS - LEAD; fn(t, end)
            if i in STEPS: step(i, STEPS[i], t, 8.7 if i == 5 else end)      # the banner would hide the lightning arrester
            for j, (a, b, s) in enumerate(CAPS[i]):
                if max(a - .1, CAPS[i][j - 1][1] if j else -9) <= t < b: nm = f'cap{i}.{j}'; _, w, _h = text(nm, s, '#ffffff'); label(nm, s, 0, -.42, round(min(.074, .98 / (w + 1.1)), 4), '#ffffff', INK, mix(.8, 1, ss(t, a - .1, a + .05)), layer=14)
        n += fr
    R.bake(n); sc.frame_start, sc.frame_end = 1, n
    r = sc.render; r.engine = 'BLENDER_WORKBENCH'; r.fps = R.FPS; r.resolution_x, r.resolution_y = 1080, 1920
    E = 1.15; sc.world = bpy.data.worlds.new('sky'); sc.world.color = [c / 2 ** E for c in R.rgb('#aee0ff')[:3]]; sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = E
    s = sc.display.shading; s.light = 'STUDIO'; s.color_type = 'OBJECT'; s.background_type = 'WORLD'; s.show_shadows = True; s.shadow_intensity = .3; s.show_cavity = False; s.show_object_outline = False; s.show_specular_highlight = False
    sc.display.light_direction = (-.45, .45, .77); sc.display.render_aa = '5'
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(sys.argv[1]), compress=True)
    json.dump({'frames': n, 'fps': R.FPS, 'starts': starts, 'voice': 'voice_india', 'sfx': [(starts[a - 1] + b, c, 1.95) for a, b, c in SFX]}, open(os.path.splitext(sys.argv[1])[0] + '.json', 'w')); print('frames', n, n / R.FPS)
