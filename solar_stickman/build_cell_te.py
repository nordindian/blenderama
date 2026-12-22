# SPDX-License-Identifier: GPL-3.0-or-later
"""python build_cell_te.py OUT.blend [SCENES]   - vertical Telugu Short: Raju makes an EV battery cell.
In a scene, t is seconds since its narration began and P[i] is when caption i starts."""
from factory import *
from cell_te_script import S
STEPS = {2: 'మిక్సింగ్', 3: 'కోటింగ్', 4: 'డ్రైయింగ్', 5: 'రోలింగ్', 6: 'స్టాకింగ్', 7: 'ప్యాకింగ్', 8: 'ఫార్మేషన్'}
X = lambda k: 100 * k
def cam(k, x=0, y=-10.5, z=2.6, tz=1.45, tx=0, ty=0): camera((X(k) + x, y, z), (X(k) + tx, ty, tz - .55))
def on(t, a, b=1e9): return a <= t < b
WOOD, BREAD = '#c98d52', '#eebf77'

def build():
    for k in (0, 1, 2, 4, 5, 6, 7, 8, 9): hall(X(k), *(('#fbe3c4', '#ef8f5a') if k == 0 else ('#d3e4f0', '#5fa8d3') if k % 2 else ('#dcebd6', '#6dba8a')))
    hall(X(3), back=70, windows=False)
    # 0 kitchen counter
    box('k.t', '#8a5a3b', 0, -.6, .95, 3.6, 1.7, .12); box('k.b', '#b9774c', 0, -.5, .45, 3.3, 1.4, .9); static('k.p', 'rod', '#30343f', (0, -.6, 1.08), sc=(1.0, .8, .07)); cyl('k.h', '#30343f', (.9, -.7, 1.12), (1.75, -1.0, 1.16), .06); static('k.g', 'rod', '#ff7a1a', (0, -.6, 1.02), sc=(.6, .5, .05))
    # 1 mixer
    x = X(1); static('m.v', 'rod', STEEL, (x, .7, .25), sc=(1.5, 1.5, 1.75)); static('m.i', 'rod', '#6d7988', (x, .7, 1.99), sc=(1.4, 1.4, .02)); static('m.r', 'rod', ALU, (x, .7, .7), sc=(1.54, 1.54, .12)); static('m.r2', 'rod', ALU, (x, .7, 1.5), sc=(1.54, 1.54, .12)); box('m.top', BLU, x, .7, 5.05, 1.5, 1.0, .8); cyl('m.sh', ALU, (x, .7, 1.7), (x, .7, 4.8), .09)
    for i, a in enumerate((.6, 2.5, 3.8, 5.7)): cyl(f'm.l{i}', DARK, (x + 1.2 * cos(a), .7 + 1.2 * sin(a), 0), (x + 1.2 * cos(a), .7 + 1.2 * sin(a), .3), .1)
    for i, sg in enumerate((-1, 1)): cyl(f'm.c{i}', DARK, (x + sg * 2.1, 1.7, 0), (x + sg * 2.1, 1.7, 5.1), .1)
    box('m.cb', DARK, x, 1.7, 5.1, 4.4, .25, .25)
    # 2 coaters
    x = X(2)
    for i, (y, z) in enumerate(((1.7, 3.25), (.5, 1.95))):
        for j, a in enumerate((-2.0, .5, 1.9)): box(f'c.l{i}{j}', DARK, x + a, y + .5, z / 2, .12, .12, z)
        box(f'c.d{i}', BLU, x - .75, y, z + .52, .5, 1.05, .6); static(f'c.n{i}', ('prism', ((-.25, .22), (.25, .22), (.05, 0), (-.05, 0)), 1.0), INK, (x - .75, y, z + .06)); box(f'c.h{i}', SLUR, x - .75, y, z + .84, .4, .9, .06)
    # 3 the long oven
    x = X(3); box('o.b', '#eef2f5', x - .9, 32, 1.75, 2.5, 62, 1.9, shadow=False); box('o.t', ORG, x - .9, 32, 2.75, 2.6, 62, .16, shadow=False); box('o.f', DARK, x - .9, .98, 1.5, 2.0, .1, .8); box('o.g', '#ff9a3c', x - .9, .94, 1.5, 1.8, .1, .62); box('o.i', '#ffd45e', x - .9, .9, 1.5, 1.4, .1, .4); box('o.u', DARK, x - .9, 32, .4, 2.0, 61, .8, shadow=False)
    for i in range(20): box(f'o.w{i}', '#ff8a2c', x + .36, 2.4 + 3 * i, 1.8, .06, 1.3, .7, shadow=False); static(f'o.c{i}', 'rod', STEEL, (x - .9, 3.5 + 3 * i, 2.8), sc=(.22, .22, .8), shadow=False)
    # 4 press rolls / 5 slitter
    x = X(4)
    for i, sg in enumerate((-1, 1)): box(f'r.p{i}', DARK, x + sg * 1.05, 1.7, 2.0, .3, .3, 4.0)
    box('r.b', BLU, x, 1.7, 4.1, 2.6, .5, .5); box('r.f', BLU, x, 1.3, .15, 2.6, 1.6, .3); box('r.t', WOOD, x - 1.35, -2.0, .82, 1.0, .7, .08); box('r.tl', WOOD, x - 1.35, -2.0, .4, .12, .12, .8); static('r.ch', 'rod', '#f3d9a0', (x - 1.35, -2.05, .86), sc=(.33, .27, .02))
    x = X(5); cyl('s.ax', DARK, (x - 2.2, .55, 2.75), (x + 2.2, .55, 2.75), .06)
    for i, sg in enumerate((-1, 1)): box(f's.p{i}', BLU, x + sg * 2.2, .6, 1.5, .25, .5, 3.0)
    # 6 stacking table
    x = X(6); box('t.t', ALU, x, -.4, .92, 2.9, 1.6, .1)
    for i, (a, b) in enumerate(((-1.3, -1), (1.3, -1), (-1.3, .2), (1.3, .2))): box(f't.l{i}', DARK, x + a, b, .44, .1, .1, .88)
    # 7 packing table
    x = X(7); box('p.t', ALU, x, 0, .72, 3.4, 1.7, .12); box('p.b', '#5fa8d3', x, .05, .34, 3.0, 1.4, .68); box('p.c', STEEL, x - .25, 0, 1.55, 1.5, .8, 1.5); box('p.w', INK, x - .25, -.39, 1.52, 1.26, .06, 1.2)
    # 8 formation racks / 9 ageing shelves
    for k in (8, 9):
        for i in range(4):
            box(f'q{k}s{i}', DARK, X(k), 3.4, 1.35 + 1.05 * i, 5.6, .8, .07, shadow=False)
            for j in range(7): xx = X(k) - 2.4 + .8 * j; box(f'q{k}c{i}{j}', (BLU, '#3f8df0')[j % 2], xx, 3.3, 1.73 + 1.05 * i, .55, .3, .62, shadow=False); box(f'q{k}t{i}{j}', ALU, xx, 3.3, 2.07 + 1.05 * i, .57, .32, .06, shadow=False)
        for i, sg in enumerate((-1, 1)): box(f'q{k}p{i}', DARK, X(k) + sg * 2.8, 3.4, 2.4, .1, .8, 4.8, shadow=False)
    x = X(8); box('f.t', WOOD, x - .55, -1.2, .62, 1.1, .8, .1); box('f.l', WOOD, x - .55, -1.1, .3, .16, .16, .6); box('f.c', '#2b3a55', x - 1.65, .3, .75, .9, .7, 1.5); box('f.s', '#7ef0c0', x - 1.65, -.07, 1.1, .6, .04, .4)
    # 10 the road
    x = X(10); box('g.g', '#8fce6e', x, 20, -.06, 100, 70, .1, shadow=False); box('g.r', '#5d6673', x, -1.2, -.03, 100, 4.6, .1, shadow=False)
    for i in range(14): box(f'g.d{i}', WHT, x - 13 + 2 * i, -1.2, .03, 1, .1, .02, shadow=False)
    for i, (a, b, c) in enumerate(((-6, 5, '#7cc062'), (2, 6, '#86c96a'), (9, 5, '#7cc062'))): static(f'g.h{i}', 'ball', c, (x + a, 28, -1), sc=(7, 5, b), shadow=False)
    box('g.f', '#e9eef3', x + 1.2, 9, 2, 7, 3, 4, shadow=False); box('g.fb', '#5fa8d3', x + 1.2, 8.9, 3.6, 7.1, 3, .8, shadow=False)
    for i in range(3): static(f'g.v{i}', ('prism', ((0, 0), (2.33, 0), (2.33, 1.2)), 3), '#c9d4de', (x - 2.3 + 2.33 * i, 9, 4), shadow=False)

def steam(n, p, t, k=4, col=WHT):
    for i in range(k): u = (t * .55 + i / k) % 1; put(f'{n}{i}', 'ball', col, V(p) + V((.35 * sin(i * 2.6 + t), 0, 1.3 * u)), sc=(.05 + .13 * u) * (1 - u) * 1.6, shadow=False)

def s1(t, D, P):
    k = ss(t, P[3] - .2, P[3] + .5); cam(0, 0, mix(-9.6, -8.8, k), 4.0, mix(1.7, 1.8, k), ty=-.4)
    f = P[1] + .9; g = P[2]                                                     # the dosa flies up at f and is a cell when it lands at g
    a = t * 7; r = .5 * cl(t / 1.8); tip = V((r * cos(a) * 1.1, -.6 + r * sin(a) * .8, 1.22)) if t < f - .3 else V((.75, -.7, 1.45 + .4 * ss(t, f - .15, f)))
    wave = t > P[3]
    raju.pose(t, (0 if t < P[2] else mix(0, -.85, ss(t, P[2], P[2] + .3)), .75, .35), lh=(-.42, .1, .45 + .1 * sin(t * 12)) if wave else (-.36, .2, -.1), rh=(.42, .25, .1) if wave else tip + V((.1, .3, .45)), talk=t < P[-1], mouth='o' if on(t, f, g + .3) else None, tilt=.1 * sin(t * 6) if wave else 0)
    if not wave: line('ld', raju.R, tip, .025, ALU); put('ldc', 'ball', ALU, tip, sc=(.12, .12, .07))
    if t < g:
        s = .15 + .75 * ss(t, 0, 1.8); u = cl((t - f) / (g - f)); z = 1.14 + 5.6 * u * (1 - u); put('dosa', 'rod', '#f3cf8a', (0, -.6, z), (u * 4 * PI, 0, 0), (s, .8 * s, .03))
        for i in range(3): put(f'dr{i}', 'rod', '#d99a4e', V((0, -.6, z)) + Euler((u * 4 * PI, 0, 0)).to_quaternion() @ V((0, 0, .008 + .004 * i)), (u * 4 * PI, 0, 0), (s * (.85 - .27 * i), .8 * s * (.85 - .27 * i), .025)) if i % 2 == 0 else put(f'dr{i}', 'rod', '#f3cf8a', V((0, -.6, z)) + Euler((u * 4 * PI, 0, 0)).to_quaternion() @ V((0, 0, .008 + .004 * i)), (u * 4 * PI, 0, 0), (s * (.85 - .27 * i), .8 * s * (.85 - .27 * i), .025))
    else:
        h = abs(sin((t - g) * 5)) * .22; sq = 1 + .25 * math.exp(-(t - g) * 6) * cos((t - g) * 22); cell('cel', (0, -.75, 1.14 + h), 1.15, t, mood='happy' if t < P[3] else 'happy', sc=(1 / sq if sq else 1, sq), la=(-.55, -.05, .8), ra=(.55, -.05, .8))
    steam('st', (0, -.6, 1.3), t); confetti(t, g, 0, .1)
    label('hk', 'బ్యాటరీ = దోశ ?!', 0, .76, .15, INK, YEL, pop(t, -.1) * (1 + .03 * sin(t * 6)), layer=4, rot=.03 * sin(t * 3)); label('hk2', 'EV సెల్ తయారీ', 0, .54, .085, WHT, RED, pop(t, .35), layer=2)

def s2(t, D, P):
    x = X(1); spin = ss(t, P[4], P[4] + .4); w = 2 * t + 9 * max(0, min(t, P[6] + .2) - P[4]) * spin; z = 2.03
    cam(1, 0, -10.8, 5.6, 1.95)
    put('sl0', 'rod', '#8fa3b5', (x, .7, z - .02), sc=(1.38, 1.38, .02)); d = ss(t, P[1] + .3, P[5])
    if d: put('sl1', 'rod', SLUR, (x, .7, z), sc=(1.38 * d, 1.38 * d, .02))
    for i in range(2): put(f'pd{i}', 'cube', ALU, (x, .7, 2.15), (0, 0, w + i * PI / 2), (2.2, .14, .3))
    for i in range(9):
        a = -w * .55 + i * .7; r = .28 + .115 * i; put(f'sw{i}', 'ball', '#5a6072', (x + r * cos(a), .7 + r * sin(a), z + .02), (0, 0, a), (.05, .2, .02), False)
    for i, (a, xx, c, kind) in enumerate(((P[1], -.95, '#23262e', 'cube'), (P[2], 0, '#ffffff', 'rod'), (P[3], .95, '#4cb8e8', 'rod'))):
        k = pop(t, a - .15, P[4] - .1)
        if k:
            c0 = V((x + xx, .1, 3.55)); r = 2.5 * ss(t, a, a + .3); put(f'in{i}', kind, c, c0 + (V((0, 0, 0)) if kind == 'cube' else Euler((0, r, 0)).to_quaternion() @ V((0, 0, -.3))), (0, r, 0), tuple(v * k for v in ((.6, .4, .75) if kind == 'cube' else (.24, .24, .6))))
            for j in range(7): u = ((t - a) * 1.8 + j / 7) % 1; t > a + .2 and put(f'dp{i}{j}', 'ball', c, c0 + V((.25 + .05 * sin(j * 3), .3 * u, -.35 - 1.15 * u)), sc=.075, shadow=False)
        label(f'il{i}', ('పౌడర్', 'బైండర్', 'ద్రావకం')[i], xx * .39, .575, .062, WHT, (INK, '#8b5fd0', '#1b87b8')[i], pop(t, a, P[4] + .1))
    if on(t, P[4], P[6]):                                                          # Raju goes for a ride on the paddle
        a = -w * .9; q = V((x + 1.0 * cos(a), .7 + 1.0 * sin(a), 2.25)); raju.pose(t, q, yaw=a + PI / 2, lean=-.25, lh=V((x, .7, 3.2)), rh=V((x, .7, 3.0)), mouth='o', walk=t * 14)
        for i in range(8): u = (t * 1.7 + i / 8) % 1; b = i * 2.4 - w; put(f'spl{i}', 'ball', SLUR, (x + (1.1 + .8 * u) * cos(b), .5 + (1.1 + .8 * u) * sin(b), 2.1 + 1.8 * u * (1 - u) * 2), sc=.09 * (1 - u) + .02, shadow=False)
    else:
        dz = t > P[6]; raju.pose(t, (x - 1.05, -2.0, 0), rh=None if dz else (.36, .15, .5), lh=(-.3, .1, .2) if dz else None, talk=True, tilt=.22 * sin(t * 7) if dz else 0, lean=.1 * sin(t * 5) if dz else 0)
        if dz:
            for i in range(4): a = t * 6 + i * PI / 2; put(f'star{i}', BOLT, YEL, raju.head + V((.42 * cos(a), .42 * sin(a), .42)), (0, a, 0), .22, False)
    label('sln', 'స్లర్రీ', .16, -.10, .13, INK, YEL, pop(t, P[6] - .05), layer=6, rot=.05)

def s3(t, D, P):
    x = X(2); cam(2, 0, -10.6, 5.2, 2.05)
    for i, (y, z, col, a) in enumerate(((1.7, 3.25, FOIL, P[3]), (.5, 1.95, CU, P[4]))):
        hot = on(t, a, a + 1.3); roll(f'rl{i}', (x - 2.0, y, z - .36), .38, 1.0, t, col, -t * 2.8); web(f'wb{i}', x, -2.0, 3.4, y, z, 1.0, t, col, coat=-.7)
        for j in range(4): u = (t * 1.6 + j / 4) % 1; put(f'pr{i}{j}', 'ball', SLUR, (x - .75, y - .5, z + .5 - .4 * u), sc=(.05, .03, .09), shadow=False)
        label(f'fl{i}', ('+  అల్యూమినియం', '−  కాపర్')[i], (.17, .30)[i], (.53, .155)[i], .075, INK, ('#ffffff', '#ffc89a')[i], pop(t, a - .05) * (1 + .06 * sin(t * 12) * hot), layer=5)
    d = on(t, P[1] - .1, P[3] + .3); a = t * 8; tip = V((x - .95 + .3 * cos(a), -2.55 + .2 * sin(a), 1.02)) if d else None
    raju.pose(t, (x - .95, -1.75, 0), rh=tip + V((.05, .1, .35)) if d else (.45, .1, .42), lh=None if d else (-.3, 0, .1), talk=True, tilt=.05 * sin(t * 5), look=None if d else .3)
    k = pop(t, P[1] - .1, P[3] - .1)
    if k:
        put('mt', 'rod', DARK, (x - .95, -2.55, 0), sc=(.05, .05, .85)); put('mp', 'rod', INK, (x - .95, -2.55, .86), sc=(.55 * k, .45 * k, .05)); q = ss(t, P[1], P[3] - .4); put('md', 'rod', '#f3cf8a', (x - .95, -2.55, .92), sc=(.48 * q + .05, .39 * q + .04, .02)); line('ml', raju.R, tip, .02, ALU); put('mc', 'ball', ALU, tip, sc=(.09, .09, .05))

def s4(t, D, P):
    x = X(3); u = ss(t, P[1], P[2]); cam(3, mix(1.0, 2.3, u), mix(-9.8, -9.2, u), mix(2.6, 4.7, u), mix(1.6, .75, u), tx=mix(0, -.3, u), ty=mix(1, 4, u))
    put('ow', 'cube', CU, (x - .9, -2.4, 1.38), sc=(1.3, 6.8, .03))
    for i in range(9):
        a = 1 - ((t * 1.3 + i * 1.0) % 9); b = max(a - .85, -5.8)
        if a > -5.7: put(f'oc{i}', 'cube', SLUR, (x - .9, (a + b) / 2, 1.42), sc=(1.1, a - b, .05))
    for i in range(6): v = (t * .7 + i / 6) % 1; put(f'hw{i}', 'cone', '#ff8a2c' if i % 2 else YEL, (x - 1.7 + .32 * i, .6, 2.5 + 1.1 * v), sc=(.1 * (1 - v), .1 * (1 - v), .3), shadow=False)
    hot = t > P[2] - .1; fan = .25 * sin(t * 22); raju.pose(t, (x + 1.35, -1.6, 0), lh=(-.36, .2, .42 + fan * .4) if t > P[1] else None, rh=(.3, .1, -.2) if not hot else (.2, .22, .5), talk=True, lean=-.12 if hot else 0, tilt=.12 * sin(t * 4), mouth='o' if hot else None, yaw=-.15)
    if t > P[1]: put('fan', 'rod', '#ffe08a', raju.L + V((.02, -.05, .22)), (PI / 2, fan * 2, 0), (.24, .24, .02))
    for i in range(6): v = (t * 1.5 + i / 6) % 1; t > P[1] and put(f'sw_{i}', 'ball', '#3aa9e6', raju.head + V(((-1) ** i * (.28 + .22 * v), -.15, .15 + .3 * v - .9 * v * v)), sc=(.035, .035, .055), shadow=False)
    label('len', '100 మీటర్ల దాకా!', .02, .52, .1, INK, YEL, pop(t, P[1] + .5, P[2] + 9), layer=5); label('tmp', '50–160°C', -.25, .33, .075, WHT, RED, pop(t, P[2] - .1), layer=5)

def s5(t, D, P):
    if t < P[3] - .1:
        x = X(4); sh = .03 * sin(t * 40) * on(t, P[2], P[2] + .8); cam(4, 0, -10.6, 3.4 + sh, 2.0 + sh)
        web('rw', x, -3.2, 3.2, 1.0, 2.0, 1.1, t, FOIL, coat=-3.2, coat2=0, thick=.17, speed=1.2); g = .85
        for i, sg in enumerate((-1, 1)):
            c = V((x, 1.0, 2.0 + sg * (g + .05))); put(f'rr{i}', 'rod', ALU, c + V((0, .65, 0)), (PI / 2, 0, 0), (g, g, 1.3)); put(f'rk{i}', 'rod', BLU, c + V((0, .66, 0)), (PI / 2, 0, 0), (.3, .3, 1.36))
            for j in range(3): put(f'rs{i}{j}', 'cube', STEEL, c + V((0, -.66, 0)), (0, sg * -t * 1.4 + j * PI / 3, 0), (1.45, .02, .09), False)
            k = pop(t, P[2]) * (1 + .15 * sin(t * 10)); k and put(f'ra{i}', ('prism', ((-.12, .4), (.12, .4), (.12, 0), (.28, 0), (0, -.35), (-.28, 0), (-.12, 0)), .1), RED, (x + 1.35, .2, 2.0 + sg * (1.05 + .12 * sin(t * 9))), (0, 0 if sg > 0 else PI, 0), k)
        a = .22 * sin(t * 6); pin = V((x - 1.35 + .02, -2.2 + .1 * sin(t * 6), .98)); raju.pose(t, (x - 1.35, -1.35, 0), lean=.25 + .1 * sin(t * 6), lh=pin + V((-.3, 0, 0)), rh=pin + V((.3, 0, 0)), talk=True)
        put('pin', 'rod', '#a9693a', pin + V((-.26, 0, 0)), (0, PI / 2, 0), (.075, .075, .52)); put('pih', 'rod', WOOD, pin + V((-.4, 0, 0)), (0, PI / 2, 0), (.035, .035, .8))
        label('ch', 'చపాతీ కర్ర', -.27, .10, .05, INK, BREAD, pop(t, P[1], P[2]), layer=5); label('nk', 'నొక్కు!', .33, .56, .1, WHT, RED, pop(t, P[2]), layer=5, rot=.08)
    else:
        x = X(5); cam(5, 0, -10.0, 4.6, 1.8); w = 3.0
        put('sw.t', 'cube', CU, (x, 1.9, 2.95), (.16, 0, 0), (w, 2.7, .03))
        for i in range(4): v = (t * .9 + i / 4) % 1; y = 3.2 - 2.55 * v; put(f'sw.p{i}', 'cube', SLUR, (x, y, 2.95 + (y - 1.9) * .16 + .03), (.16, 0, 0), (w * .94, .5, .05))
        for j in range(5):
            sp = 1.13; a = x + (j - 2) * .6 * sp; put(f'sr{j}', 'cube', CU, (a, -.7, 2.4), (.27, 0, 0), (.5, 2.6, .03))
            for i in range(4): v = (t * .9 + i / 4) % 1; y = .5 - 2.4 * v; put(f'sr{j}{i}', 'cube', SLUR, (a, y, 2.4 + (y + .7) * .27 + .03), (.27, 0, 0), (.5, .5, .05))
        for j in range(4): put(f'kn{j}', 'rod', WHT, (x + (j - 1.5) * .68 - .02, .55, 2.75), (0, PI / 2, 0), (.42, .42, .045)); put(f'kd{j}', 'cube', DARK, (x + (j - 1.5) * .68 + .03, .55, 2.75), (t * 9, 0, 0), (.02, .7, .06)); 
        raju.pose(t, (x - .9, -2.6, 0), rh=(.36, .1, .46 + .05 * sin(t * 12)), lh=(-.36, .1, .46 - .05 * sin(t * 12)), talk=True); label('cut', 'కట్! కట్! కట్!', 0, .6, .1, INK, YEL, pop(t, P[3]), layer=5, rot=.04 * sin(t * 9))

LAY = (('యానోడ్', '#3a3f4c', CU), ('సెపరేటర్', SEP, None), ('కాథోడ్', '#5b6a86', FOIL), ('సెపరేటర్', SEP, None))
def s6(t, D, P):
    x = X(6)
    if t < P[6] - .1:
        cam(6, 0, -9.6, 4.4, 1.75); sq = ss(t, P[5], P[5] + .4); st = mix(.4, .1, sq)
        for i in range(12):
            a = P[1 + i] - .05 if i < 4 else P[5] - .1 + .06 * (i - 4); u = bounce(t, a, a + .4)
            if t < a: continue
            nm, c, tab = LAY[i % 4]; z = mix(4.3, 1.02 + st * i, u); put(f'ly{i}', 'cube', c, (x, -.45, z), sc=(1.55, 1.0, .06 if i % 2 == 0 else .035))
            if tab: put(f'lt{i}', 'cube', tab, (x + (-.45 if i % 4 == 0 else .45), .12, z), sc=(.3, .3, .035))
            if i < 4: X_, Y_ = screen((x, -.95, z)); label(f'ln{i}', nm, (-.4, .4)[i % 2], Y_ + .01, .052, WHT if i % 2 == 0 else INK, (INK, WHT, '#4a5b7c', WHT)[i], pop(t, a, P[5] - .1), layer=5)
        k = ss(t, P[5] + .35, P[5] + .6)
        if k: put('br', 'cube', BREAD, (x, -.45, mix(4.2, 1.02 + .1 * 12 + .06, k)), sc=(1.75, 1.2, .2)); put('br2', 'cube', '#c98d52', (x, -.45, mix(4.2, 1.02 + .1 * 12 + .16, k)), sc=(1.75, 1.2, .05))
        label('sd', 'శాండ్‌విచ్!', 0, .56, .12, INK, YEL, pop(t, P[5] + .1), layer=5)
        g = [p for p in P[1:5] if t > p - .3]; h = .5 * abs(sin(t * 5)); raju.pose(t, (x, 1.15, .5), lh=(-.5, .5, .1 + .3 * h), rh=(.5, .5, .1 + .3 * h), talk=True)
    else:
        k = cl((t - P[6]) / 1.75); k = k * k * (3 - 2 * k); xr = mix(-1.35, .95, k); r = math.sqrt(.02 + .27 * k); cam(6, 12, -9.6, 3.4, 1.5, tx=12); x += 12
        if k < .995:
            for i, c in enumerate(('#3a3f4c', SEP, '#5b6a86')): put(f'mt{i}', 'cube', c, (x + (xr + 1.6) / 2, -1.2, .02 + .025 * i), sc=(1.6 - xr, 1.3, .024))
        roll('jr', (x + xr, -1.2, r + .02), r, 1.3, t, SEP, k * 14, CU)
        for i in range(4): put(f'jl{i}', 'rod', ('#3a3f4c', SEP)[i % 2], (x + xr, -.55 - .001 * i, r + .02), (PI / 2, 0, 0), (r * (.93 - .16 * i), r * (.93 - .16 * i), 1.302 + .004 * i))
        done = k > .99; raju.pose(t, (x + xr - .75, -1.0, abs(sin(t * 8)) * .12 if done else 0), yaw=.0 if done else 1.35, lean=0 if done else .5, lh=(-.35, 0, .5) if done else V((x + xr - .1, -1.5, 2 * r)), rh=(.35, 0, .5) if done else V((x + xr - .1, -.8, 2 * r)), walk=None if done else k * 16, talk=True)
        label('jr.', 'చుట్టేయ్!', 0, .52, .12, INK, YEL, pop(t, P[6]), layer=5, rot=.05 * sin(t * 6))

def drop(n, p, t, s=1, mood=False, tilt=0):
    p = V(p); put(n + 'b', 'ball', '#35aef0', p + V((0, 0, .32 * s)), (0, tilt, 0), .3 * s); put(n + 'c', 'cone', '#35aef0', p + V((.0, 0, .47 * s)), (0, tilt, 0), (.255 * s, .255 * s, .42 * s))
    for i, sg in enumerate((-1, 1)): put(f'{n}e{i}', 'ball', WHT, p + V((sg * .1, -.27, .38)) * s, sc=(.07 * s, .03, .08 * s), shadow=False); put(f'{n}p{i}', 'ball', INK, p + V((sg * .1 - .02, -.3, .38)) * s, sc=(.035 * s, .02, .04 * s), shadow=False)
    put(n + 'm', 'smile', INK, p + V((0, -.3, .2)) * s, (0, PI if mood else 0, 0), (.09 * s, .15, .07 * s), False)

def s7(t, D, P):
    x = X(7); no = ss(t, P[4] - .15, P[4] + .25); cam(7, 0, mix(-9.4, -9.9, no), mix(3.8, 3.4, no), mix(1.95, 1.75, no)); cx = x - .25
    d = ss(t, P[1] - .1, P[1] + .8); z = mix(3.0, 1.52, d)
    if d < 1 or t < P[1] + .8:
        for i in range(9): put(f'jk{i}', 'cube', (('#3a3f4c', SEP, '#5b6a86', SEP)[i % 4]), (cx - .5 + .125 * i, 0, z + .75), sc=(.11, .55, 1.15))
        hook = V((cx, 0, z + 1.6)); line('ho', hook, hook + V((0, 0, 3)), .04, DARK); put('hoo', 'cube', ORG, hook, sc=(1.2, .3, .2))
    if t > P[1] + .3:                                                                # what sits behind the window
        for i in range(9): put(f'wl{i}', 'cube', (('#3a3f4c', SEP, '#5b6a86', SEP)[i % 4]), (cx - .5 + .125 * i, -.42, 1.52), sc=(.11, .02, 1.12 * ss(t, P[1] + .3, P[1] + .8)))
    k = ss(t, P[2] - .25, P[2] + .1)
    if k: put('lid', 'cube', ALU, (cx, 0, mix(3.6, 2.33, k)), sc=(1.56, .86, .08)); [put(f'ltm{i}', 'cube', c, (cx + xx, 0, mix(3.6, 2.33, k) + .1), sc=(.26, .3, .14)) for i, (xx, c) in enumerate(((-.5, RED), (.5, INK)))]; put('hol', 'rod', INK, (cx, 0, mix(3.6, 2.33, k) + .035), sc=(.09, .09, .012))
    if on(t, P[2], P[3] - .05):
        u = cl((t - P[2] - .1) / (P[3] - P[2] - .15)); p = V((cx - .78 + 1.56 * u, -.43, 2.33)); h = p + V((0, -.1, 1.15)); put('lz', 'cube', DARK, h + V((0, 0, .3)), sc=(.3, .3, .6)); put('lzc', 'cone', RED, h, (PI, 0, 0), (.13, .13, .22)); line('lb', h, p, .02, RED, False); sparks('sp', p, t, .75, 14)
    f = ss(t, P[3] - .1, P[3] + .25) * (1 - ss(t, P[4] - .3, P[4]))
    if f:
        nz = V((cx, 0, mix(4.5, 2.62, f))); line('nz', nz, nz + V((0, 0, 3)), .09, GRN); put('nzt', 'cone', DARK, nz + V((0, 0, .05)), (PI, 0, 0), (.09, .09, .22))
        for i in range(3): u = (t * 3 + i / 3) % 1; put(f'el{i}', 'ball', '#c8f04a', nz + V((0, 0, -.14 - .18 * u)), sc=.045, shadow=False)
    lv = ss(t, P[3] + .2, P[4] - .1)
    if lv: put('lvl', 'cube', '#c8f04a', (cx, -.445, .95 + .57 * lv), sc=(1.22, .012, 1.14 * lv * .98), shadow=False); [put(f'lx{i}', 'cube', '#5b6a3a', (cx - .5 + .25 * i, -.455, .95 + .57 * lv), sc=(.07, .012, 1.1 * lv), shadow=False) for i in range(5)]
    label('ely', 'ఎలక్ట్రోలైట్', .0, .56, .1, INK, '#c8f04a', pop(t, P[3], P[4] - .15), layer=5); label('wld', 'వెల్డింగ్', 0, .56, .1, WHT, RED, pop(t, P[2], P[3] - .1), layer=5)
    if no:
        b = t - P[5]; hit = P[5] - .25; 
        for i in range(3): s_ = ss(t, P[4] - .1 + .15 * i, hit); e = ss(t, hit, hit + .9); drop(f'wd{i}', (x + mix(3.2, .95 + .55 * i, s_) + 3.5 * e, -1.9 + .25 * i, abs(sin(t * 9 + i)) * .22 + 1.2 * e * (1 - e) * 4), t, .95, e > 0, 5 * e)
        raju.pose(t, (x - .55, -2.1, 0), yaw=.35, rh=(.52, .3, .05), lh=(-.35, .1, .35 + .08 * sin(t * 10)), talk=True, crouch=.15, sad=False); sx, sy = screen((x + .15, -2.8, 1.75)); label('ne', 'NO ENTRY', .12, .56, .11, WHT, RED, pop(t, P[4]), layer=6, rot=-.05); 
        s_ = pop(t, P[4] + .1); hud('ns', ('card', 2, 2, 1), RED, sx + .1, sy, .095 * s_, layer=5); hud('nb', ('card', 1.3, .32, .05), WHT, sx + .1, sy, .095 * s_, layer=6)
    else: raju.pose(t, (x + 1.35, -1.9, 0), lh=(-.42, .2, .35 + .1 * sin(t * 5)), rh=None, talk=True, yaw=-.2)

def s8(t, D, P):
    x = X(8); cam(8, 0, -9.0, 2.6, 1.5); eat = t > P[2]; joy = t > P[4]; c = V((x - .55, -1.25, .67 + (abs(sin((t - P[4]) * 7)) * .28 if joy else 0)))
    for i in range(28): r, q = divmod(i, 7); put(f'led{i}{"g" if (int(t * 3) + i * 5) % 4 else "y"}', 'ball', GRN if (int(t * 3) + i * 5) % 4 else YEL, (x - 2.4 + .8 * q, 3.12, 1.6 + 1.05 * r), sc=.05, shadow=False)
    mood = 'talk' if joy else 'o' if (on(t, P[2] - .1, P[2] + .6) or on(t, P[3], P[4] - .4) and (t * 4) % 1 < .6) else 'happy'
    at = cell('cel', c, 1.35, t, tilt=.12 * sin(t * 8) if joy else 0, mood=mood, la=(-.5, -.1, .85) if joy else None, ra=(.5, -.1, .85) if joy else None, look=0 if joy else .8)
    put('bib', ('prism', ((-.2, .16), (.2, .16), (.16, -.1), (0, -.19), (-.16, -.1)), .03), '#ff9ab0', at(0, -.15, .30), (0, .12 * sin(t * 8) if joy else 0, 0), 1.35)
    for i, (xx, col) in enumerate(((-.18, RED), (.18, INK))): path(f'wr{i}', [(x - 1.65 + .2 * i, .2, 1.5), (x - 1.65 + .25 * i, -.3, 2.55 + .2 * i), at(xx, 0, 1.45), at(xx, 0, 1.15)], .028, col, ss(t, .2, 1.4), False)
    y = 0 if not eat else sin(t * 6) * .5 + .5; sp = V((x + mix(.55, .12, y), -1.75, mix(1.75, 1.42, y))) if t < P[4] - .2 else V((x + .75, -1.75, 1.9))
    raju.pose(t, (x + 1.05, -1.6, 0), yaw=-.45, lh=sp + V((.35, .05, .02)), rh=None if not joy else (.36, .05, .5), talk=t < P[4] - .2, lean=.1, crouch=.1)
    line('spn', raju.L, sp, .022, ALU); put('spc', 'ball', ALU, sp, sc=(.13, .1, .05)); (not joy) and bolt('spb', sp + V((0, 0, .2)), .42 + .05 * sin(t * 9), .2)
    n = 5 * ss(t, P[2] + .2, P[4] + .5); hud('bt', ('card', .5, .15, .03), INK, .0, .555, pop(t, P[2] - .1), layer=4); hud('btn', ('card', .03, .07, .01), INK, .265, .555, pop(t, P[2] - .1), layer=4)
    for i in range(5): n > i and hud(f'br{i}', ('card', .078, .11, .015), (RED, ORG, YEL, '#9bd84a', GRN)[i], -.186 + .093 * i, .555, min(1, n - i), layer=5)
    label('ap', 'అన్నప్రాసన!', 0, .56, .12, INK, YEL, pop(t, P[1] + .5, P[2] - .15), layer=6); bubble('b1', 'ఆహా! సూపర్!', at(0, 0, 1.1), t, P[4], dx=.18, dy=.20, size=.07); confetti(t, P[4], -.1, .1)

def s9(t, D, P):
    x = X(9); cam(9, 0, -9.2, 2.6, 1.5); rj = P[2]; k = on(t, P[0], P[1] - .15)
    if t < P[1] - .1:
        for i, (a, s_) in enumerate(((-.2, 'రోజు 1'), (P[0] + .55, 'రోజు 7'), (P[0] + 1.1, 'రోజు 14'), (P[0] + 1.6, 'రోజు 21'))): b = (P[0] + .55, P[0] + 1.1, P[0] + 1.6, 99)[i]; on(t, a, b) and label(f'cal{i}', s_, 0, .55, .13, INK, WHT, 1 + .15 * math.exp(-(t - a) * 9), layer=5)
        raju.pose(t, (x + mix(-1.6, .9, cl(t / 2.2)), -1.6, 0), yaw=.0, lean=.1, rh=(.38, .3, .2), look=.5 * sin(t * 3), walk=t * 7, talk=True, mouth='flat'); put('mg', 'rod', DARK, raju.R + V((0, -.02, .28)), (PI / 2, 0, 0), (.25, .25, .05)); put('mgl', 'rod', '#bfe8fb', raju.R + V((0, -.05, .28)), (PI / 2, 0, 0), (.2, .2, .05)); line('mgh', raju.R - V((0, 0, .1)), raju.R + V((0, 0, .06)), .035, RED)
        return
    e = t - rj; good = t > P[3] - .2
    put('cv', 'cube', DARK, (x, -1.2, .45), sc=(6, 1.0, .14)); [put(f'cvl{i}', 'cube', STEEL, (x - 3 + (i * .6 + t * .7) % 6, -1.2, .53), sc=(.06, .98, .02)) for i in range(10)]; [put(f'cvg{i}', 'cube', DARK, (x + a, -1.2, .2), sc=(.12, .7, .4)) for i, a in enumerate((-1.8, 1.8))]
    if t < rj + .9:
        f = max(0, e); q = V((x - .2 + 3.4 * f, -1.2, .54 + 3.6 * f - 5.5 * f * f * .6)); cell('bad', q, 1.25, t, tilt=7 * f, mood='sad', col='#8a93a5', ra=(.5, -.05, .75) if f else None)
        g = 1 - .72 * ss(t, P[1] + .2, P[2] - .1); hud('vb', ('card', .13, .46, .03), INK, .40, .30, pop(t, P[1] - .1, rj + .05), layer=4); s_ = pop(t, P[1] - .1, rj + .05); s_ and hud('vf', ('card', 1, 1, .01), GRN if g > .6 else RED, .40, .30 - .205 + .205 * g, (.09 * s_, .41 * g * s_, 1), layer=5) if g > .6 else s_ and hud('vf2', ('card', 1, 1, .01), RED, .40, .30 - .205 + .205 * g, (.09 * s_, .41 * g * s_, 1), layer=5)
        label('vt', 'వోల్టేజ్', .40, .60, .055, WHT, INK, pop(t, P[1] - .1, rj + .05), layer=5)
    label('rjt', 'రిజెక్ట్!', .08, .56, .14, WHT, RED, pop(t, rj, P[3] - .1), layer=6, rot=.12)
    kick = on(t, rj - .15, rj + .3); raju.pose(t, (x - 1.35, -1.8, abs(sin(t * 8)) * .15 if t > P[4] else 0), rh=V((x - .5, -1.35, 1.2)) if kick else (.36, .05, .5) if t > P[4] else (.3, .1, 0), lh=(-.36, .05, .5) if t > P[4] else None, talk=t < P[5] - .1, lean=.3 if kick else 0, yaw=.5 if kick else 0)
    if good:
        a = ss(t, P[3] - .2, P[3] + .35); h = abs(sin((t - P[4]) * 6)) * .3 if t > P[4] else 0; at = cell('gud', (x + mix(3.4, .15, a), -1.2, .54 + h), 1.35, t, mood='talk' if t > P[5] else 'happy', la=(-.5, -.05, .85) if t > P[4] else None, ra=(.5, -.05, .85) if t > P[4] else None)
        for i in range(3): tick(f'tk{i}', -.16 + .16 * i, .40, .055, pop(t, P[3] + .3 + .2 * i))
        label('psd', 'PASS', 0, .565, .15, WHT, GRN, pop(t, P[4], P[5] - .15), layer=6, rot=-.06); confetti(t, P[4], 0, .15); bubble('b2', 'నేను పాస్!', at(0, 0, 1.1), t, P[5], dx=.05, dy=.23, size=.065)

def s10(t, D, P):
    x = X(10); sub = P[3] - .1; cam(10, 0, -11.5, 3.0, 1.75)
    cx = x - .05; go = 9 * ss(t, sub + 6, sub + 8); car('car', (cx + mix(-6.5, 0, ss(t, P[1] - 1.1, P[1])), .1, 0), t, .95, go=t * 3 if t < P[1] else 0)
    if t < P[1] + 1.2:
        for i in range(4):
            a = P[1] - .15 + .22 * i; u = cl((t - a) / .5); p = V((x - 1.35 + .9 * i, -2.6, abs(sin(t * 7 + i)) * .12)); q = V((cx, 0, 1.2)); r = p.lerp(q, u) + V((0, 0, 5 * u * (1 - u)))
            u < 1 and cell(f'q{i}', r, 1.0 * (1 - .6 * u), t + i, tilt=u * 6, col=(BLU, GRN, ORG, '#8b5fd0')[i], la=(-.5, -.05, .75), ra=(.5, -.05, .75))
    raju.pose(t, (x + mix(-3.4, -.95, ss(t, P[1] + .6, P[1] + 1.3)), -2.9, abs(sin(t * 6)) * .15 if t > P[4] else 0), walk=t * 9 if t < P[1] + 1.3 else None, yaw=1.2 if t < P[1] + 1.25 else 0, lh=(-.35, 0, .5) if t > P[1] + 1.3 else None, rh=(.35, 0, .5 + .06 * sin(t * 10)) if t > P[1] + 1.3 else None, talk=t < P[-1]) if t > P[1] + .5 else None
    if t > sub: cell('cel', (x + .95, -2.9, abs(sin(t * 6 + 1)) * .2), 1.2, t, la=(-.5, -.05, .85), ra=(.5, -.05, .85))
    label('q1', 'సెల్స్', 0, .58, .13, INK, YEL, pop(t, .1, P[1] - .2), layer=5); label('q2', 'బ్యాటరీ ప్యాక్ ఎలా?', 0, .63, .11, WHT, BLU, pop(t, P[1], sub - .1), layer=5); label('q3', 'పెద్ద వీడియోలో!', 0, .39, .09, INK, YEL, pop(t, P[2], sub - .1), layer=5)
    s = pop(t, sub)
    if s: hud('ch', ('card', 1.0, .22, .06), WHT, 0, .76, s, layer=4); hud('chi', ('card', .17, .125, .04), RED, -.385, .76, s, layer=5); hud('cht', 'tri', WHT, -.382, .76, .055 * s, layer=6); hudtext('chn', 'InfoCapsule4U', .09, .76, .118, INK, s, layer=5)
    c = P[4] + .75; press = 1 - .1 * ss(t, c, c + .1) * (1 - ss(t, c + .15, c + .3)); s = pop(t, P[4] - .1) * press * (1 + .025 * sin(t * 5) * (t > c))
    if s: label('sub', 'సబ్‌స్క్రైబ్ చేయండి', 0, .50, .10, WHT, RED, s, layer=4)
    if t > c: tick('subt', .42, .60, .055, pop(t, c + .1), layer=7); confetti(t, c + .1, 0, .5, layer=2)
    if on(t, P[4], c + 1.6): u = ss(t, P[4], c); hud('cur0', 'arrow', WHT, mix(.5, .13, u), mix(-.1, .50, u), .13 * press, layer=12); hud('cur1', 'arrow', INK, mix(.5, .13, u) - .008, mix(-.1, .50, u) + .013, .153 * press, layer=11)
    e = pop(t, P[-1] + .35); label('cr1', 'Voice: Sarvam AI', 0, -.40, .042, WHT, INK, e); label('cr2', 'Facts: batterydesign.net  •  PEM RWTH Aachen / VDMA', 0, -.49, .028, WHT, INK, e)

def overlay(i, t, end, P, C):
    if i in STEPS:
        x = mix(-1.4, 0, ss(t, -.2, .15)) + 1.4 * ss(t, end - .2, end); _, w, _h = text(f'stp{i}', STEPS[i], WHT); w = round(w * .105 + .16, 3); l = -(w + .2) / 2 + x
        hud(f'sb{i}', ('card', w, .22, .06), INK, l + .2 + w / 2, .82, layer=4); hudtext(f'stp{i}', STEPS[i], l + .205 + w / 2, .82, .105, WHT, layer=5); hud(f'sn{i}', ('card', .24, .24, .12), YEL, l + .11, .82, layer=6); hudtext(f'sm{i}', str(i - 1), l + .11, .82, .15, INK, layer=7)
    for j, s in enumerate(C):
        if P[j] - .05 <= t < P[j + 1] - (.05 if j < len(C) - 1 else 0):
            nm = f'cap{i}.{j}'; _, w, h = text(nm, s, WHT); z = round(min(.078, 1.02 / (w + 1.1)), 4); label(nm, s, 0, -.415 - (h + .95) * z / 2, z, WHT, INK, mix(.75, 1, ss(t, P[j] - .05, P[j] + .08)), layer=14)

SFX = [(1, 1, .9, 'whoosh'), (1, 2, 0, 'ding'), (1, 0, 0, 'pop'), (1, 0, .4, 'pop'), (2, 0, 0, 'whoosh'), (2, 1, .1, 'thud'), (2, 2, .1, 'pop'), (2, 3, .1, 'pop'), (2, 4, 0, 'whoosh'), (2, 4, .5, 'whoosh'), (2, 4, 1.0, 'whoosh'), (2, 6, 0, 'pop'), (3, 0, 0, 'whoosh'), (3, 1, 0, 'pop'), (3, 3, 0, 'ding'), (3, 4, 0, 'ding'), (4, 0, 0, 'whoosh'), (4, 1, .5, 'pop'), (4, 2, -.1, 'pop'),
       (5, 0, 0, 'whoosh'), (5, 1, 0, 'pop'), (5, 2, 0, 'thud'), (5, 2, .5, 'thud'), (5, 3, 0, 'click'), (5, 3, .3, 'click'), (5, 3, .6, 'click'), (6, 0, 0, 'whoosh'), (6, 5, .1, 'whoosh'), (6, 5, .55, 'thud'), (6, 6, 0, 'whoosh'), (6, 7, .55, 'ding'), (7, 0, 0, 'whoosh'), (7, 1, .7, 'thud'), (7, 2, 0, 'click'), (7, 2, .1, 'drill'), (7, 3, .1, 'pop'), (7, 4, 0, 'thud'), (7, 5, -.2, 'whoosh'),
       (8, 0, 0, 'whoosh'), (8, 1, .5, 'ding'), (8, 2, .3, 'pop'), (8, 3, .1, 'pop'), (8, 4, 0, 'ding'), (9, 0, .55, 'click'), (9, 0, 1.1, 'click'), (9, 0, 1.6, 'click'), (9, 1, .1, 'pop'), (9, 2, 0, 'thud'), (9, 2, .1, 'whoosh'), (9, 3, .3, 'click'), (9, 3, .5, 'click'), (9, 3, .7, 'click'), (9, 4, 0, 'ding'), (10, 0, 0, 'pop'), (10, 1, -1, 'whoosh'), (10, 2, 0, 'pop'), (10, 3, 0, 'pop'), (10, 4, 0, 'pop'), (10, 4, .75, 'click'), (10, 4, .85, 'ding')]
SFX += [(6, i, .1, 'thud') for i in (1, 2, 3, 4)] + [(10, 1, .2 * i, 'pop') for i in range(4)]
if __name__ == '__main__': run(sys.argv[1], S, [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10], 'voice_cell_te', SFX, True, build, overlay, only=[int(v) for v in sys.argv[2].split(',')] if len(sys.argv) > 2 else None)
