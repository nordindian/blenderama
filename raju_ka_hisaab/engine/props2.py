# SPDX-License-Identifier: GPL-3.0-or-later
"""More props for the series: cars, roads, charger, receipts, graphs, cat, chai. Import after props."""
from props import *
import props as _p
from raju import raju
PINK, PURP = '#e85d9e', '#7a5cc0'
FACE = Quaternion((1, 0, 0), PI / 2)
def yawed(a): return Quaternion((0, 0, 1), a)

# ---------- cars, seen from the side, front towards +x ----------
def _car(col):
    d = 1.35; return Kit([('b', ('prism', ((-1.72, .30), (1.70, .30), (1.76, .60), (1.66, .80), (1.02, .90), (-1.40, .92), (-1.74, .82)), d), col, (0, 0, 0), (0, 0, 0), 1), ('c', ('prism', ((1.02, .88), (.48, 1.38), (-.78, 1.40), (-1.42, .90)), d - .16), col, (0, 0, 0), (0, 0, 0), 1),
        ('g', ('prism', ((.86, .92), (.42, 1.31), (-.02, 1.32), (-.02, .92)), d - .10), '#bfe6f7', (0, 0, 0), (0, 0, 0), 1), ('h', ('prism', ((-.10, .92), (-.10, 1.32), (-.72, 1.33), (-1.16, .92)), d - .10), '#bfe6f7', (0, 0, 0), (0, 0, 0), 1),
        B('k', INK, 0, 0, .31, 3.44, d + .03, .09), ('l', 'ball', '#fff3b0', (1.66, -.45, .68), (0, 0, 0), (.09, .16, .09)), ('m', 'ball', '#e23d3d', (-1.70, -.45, .74), (0, 0, 0), (.06, .16, .07)), B('d', INK, -.32, -d / 2 - .012, .80, .16, .02, .03), B('e', INK, .62, -d / 2 - .012, .80, .16, .02, .03)])
CARS = {}
def car(n, loc, col, s=1, dist=0., label='', yaw=0, driver=None, shake=0.):
    """dist: metres driven, turns the wheels."""
    loc = V(loc) + V((0, 0, shake)); CARS.setdefault(col, _car(col)).put(n, loc, yaw, s); q = yawed(yaw); f = lambda x, y, z: loc + q @ (V((x, y, z)) * s); a = -dist / (.30 * s)
    for i, x in enumerate((-1.08, 1.10)):
        for j, y in enumerate((-.60, .74)): put(f'{n}w{i}{j}', 'rod', INK, f(x, y, .30), q @ FACE, (.30 * s, .30 * s, .15 * s)); put(f'{n}u{i}{j}', 'rod', '#c3ccd6', f(x, y - .15, .30), q @ FACE, (.16 * s, .16 * s, .012 * s), False)
        for j in range(3): b = a + j * PI / 3; put(f'{n}p{i}{j}', 'cube', '#5b6678', f(x, -.768, .30), q @ Quaternion((0, 1, 0), b), (.30 * s, .012 * s, .035 * s), False)
    if label: text3(n + 't', label, WHT, f(-.20, -.69, .60), q @ SOUTH, .20 * s)
    if driver: put(n + 'dh', 'ball', '#ffffff', f(.26, -.64, 1.08), q, (.17 * s, .03 * s, .17 * s), False); put(n + 'dk', 'ball', INK, f(.24, -.645, 1.17), q, (.18 * s, .03 * s, .10 * s), False); put(n + 'de', 'ball', INK, f(.34, -.665, 1.09), q, (.018 * s, .012 * s, .03 * s), False); [put(n + 'db', 'ball', INK, f(.05, -.64, 1.18), q, (.07 * s, .03 * s, .07 * s), False)] if driver == 'bun' else 0
def podium(n, loc, r=2.0, col='#dfe8f0', rim=BLU): loc = V(loc); static(n + 'a', 'rod', col, loc, sc=(r, r * .55, .14)); static(n + 'b', 'rod', rim, loc, sc=(r + .06, r * .55 + .06, .08))
def rollers(n, loc, dist, s=1):
    """A test bench: the car drives without leaving."""
    loc = V(loc); static(n + 'p', 'cube', '#5b6678', loc + V((0, 0, .06)), sc=(4.1 * s, 1.9 * s, .12))
    for i, x in enumerate((-1.30, -.86, .88, 1.32)):
        p = loc + V((x * s, -.95 * s, .13)); put(f'{n}r{i}', 'rod', '#93a0ae', p, (-PI / 2, 0, 0), (.13, .13, 1.9 * s)); put(f'{n}m{i}', 'cube', YEL, p + V((0, -.01, 0)), Quaternion((0, 1, 0), dist / .13), (.20, .02, .04), False)
def odo(n, loc, val, s=1, unit='किमी', q=SOUTH):
    q = quat(q); f = on(loc, q, s); put(n + 'b', 'cube', INK, f(0, 0), q, (1.5 * s, .46 * s, .10 * s)); put(n + 's', 'cube', '#16302a', f(0, 0, .052), q, (1.40 * s, .36 * s, .01 * s), False); text3(n + 'v', f'{inr(val)[1:]} {unit}', '#ffe066', f(0, 0, .062), q, .20 * s)
def can(n, loc, s=1): Kit([B('b', '#e03131', 0, 0, .22, .34, .18, .42), B('h', '#a11d1d', 0, 0, .47, .20, .05, .05), ('c', 'rod', INK, (.11, 0, .43), (0, 0, 0), (.035, .035, .07))]).put(n, loc, 0, s)
def charger(n, loc, s=1, show='', col=GRN, on_=True):
    """A car charging post without any brand."""
    loc = V(loc); Kit([B('b', '#f4f6f8', 0, 0, .95, .62, .42, 1.86), B('f', '#5b6678', 0, 0, .04, .78, .56, .08), B('s', '#16302a', 0, -.215, 1.42, .48, .02, .34), B('k', INK, .20, -.215, 1.02, .10, .06, .22)]).put(n, loc, 0, s); put(n + 'c', 'cube', col, loc + V((0, -.005 * s, 1.80 * s)), sc=(.64 * s, .43 * s, .18 * s))
    if show: text3(n + 't', show, '#7dffb0', loc + V((0, -.235 * s, 1.42 * s)), size=min(.15, .42 / core.text(nm('3', show, '#7dffb0'), show, '#7dffb0')[1]) * s)
def cable(n, a, b, col=INK, r=.028, sag=.35, k=9):
    a, b = V(a), V(b); P = [a.lerp(b, i / k) - V((0, 0, sag * math.sin(PI * i / k))) for i in range(k + 1)]
    for i in range(k): line(f'{n}{i}', P[i], P[i + 1], r, col); put(f'{n}j{i}', 'ball', col, P[i], sc=r, shadow=False)
    return P
def receipt(n, loc, w, h, rows, s=1, q=SOUTH, top=None, col='#ffffff'):
    """Paper from a till with a toothed lower edge. rows as for board()."""
    q = quat(q); f = on(loc, q, s); put(n + 'p', 'cube', col, f(0, 0), q, (w * s, h * s, .02 * s)); m = int(w / .1)
    for i in range(m): put(f'{n}z{i}', 'cube', col, f(-w / 2 + (i + .5) * w / m, -h / 2), q @ Quaternion((0, 0, 1), PI / 4), (.066 * s, .066 * s, .019 * s), False)
    if top: put(n + 'h', 'cube', top[1], f(0, h / 2 - .13, .004), q, (w * s, .26 * s, .02 * s), False); text3(n + 'ht', top[0], WHT, f(0, h / 2 - .13, .018), q, .145 * s)
    for i, (tx, x, y, sz, c, al) in enumerate(rows):
        if sz < .004: continue
        ww = core.text(nm('3', tx, c), tx, c)[1] * sz; text3(f'{n}r{i}', tx, c, f(x + {'l': ww / 2, 'c': 0, 'r': -ww / 2}[al], y, .014), q, sz * s)
def cat(n, loc, t, s=1, col='#e39a4a', yaw=0, awake=0.):
    """The neighbourhood cat, curled up asleep."""
    b = 1 + .035 * math.sin(t * 2.1); Kit([('t', 'ball', col, (.05, 0, .13), (0, 0, 0), (.30, .19, .145 * b)), ('h', 'ball', col, (-.27, -.07, .14 + .10 * awake), (0, 0, 0), (.135, .12, .115)), ('a', 'cone', col, (-.34, -.07, .21 + .10 * awake), (0, 0, 0), (.045, .035, .09)), ('b', 'cone', col, (-.20, -.07, .21 + .10 * awake), (0, 0, 0), (.045, .035, .09)), ('w', 'ball', '#fff3df', (-.31, -.17, .11 + .10 * awake), (0, 0, 0), (.055, .03, .04)), ('n', 'ball', '#b3543a', (-.31, -.20, .13 + .10 * awake), (0, 0, 0), .013),
        *([('e', 'cube', INK, (-.35, -.172, .165), (0, 0, 0), (.045, .012, .010)), ('f', 'cube', INK, (-.24, -.178, .165), (0, 0, 0), (.045, .012, .010))] if awake < .5 else [('e', 'ball', INK, (-.35, -.165, .265), (0, 0, 0), .016), ('f', 'ball', INK, (-.24, -.170, .265), (0, 0, 0), .016)])]).put(n, loc, yaw, s)
    q = yawed(yaw)
    for i in range(6): a = -.6 + i * .42; put(f'{n}y{i}', 'ball', col if i < 5 else '#fff3df', V(loc) + q @ V(((.05 + .33 * math.cos(a)) * s, (-.05 - .19 * math.sin(a)) * s, .06 * s)), sc=.045 * s)
def zz(n, loc, t, on_=1.):
    for i in range(3): u = (t * .45 + i / 3) % 1; T('z', *at(V(loc) + V((.12 * math.sin(u * 5) + .3 * u, 0, .75 * u))), .07 + .08 * u, INK, on_ * math.sin(PI * u), k=f'{n}{i}')
def chai(n, loc, t, s=1, hot=1.):
    """A glass of tea; the steam gets less as `hot` goes to 0."""
    loc = V(loc); put(n + 'g', 'rod', '#b86a2e', loc + V((0, 0, .02 * s)), sc=(.085 * s, .085 * s, .17 * s)); put(n + 'r', 'rod', '#f2e3d0', loc, sc=(.095 * s, .095 * s, .03 * s)); put(n + 'o', 'rod', '#dff1f7', loc + V((0, 0, .185 * s)), sc=(.095 * s, .095 * s, .05 * s))
    for i in range(3): u = (t * .5 + i / 3) % 1; veil(f'{n}s{i}', 'ball', '#ffffff', loc + V((.05 * math.sin(u * 6 + i) * s, 0, (.27 + .20 * u) * s)), (0, 0, 0), (.022 * s * (1 + u), .02 * s, .055 * s * (1 + u)), .55 * hot * math.sin(PI * u))
def key_(n, p, t, col=BLU, s=1): p = V(p) + V((0, -.10, -.10)); a = .3 * math.sin(t * 5); q = Quaternion((0, 1, 0), a); put(n + 'r', 'rod', YEL, p, q @ FACE, (.055 * s, .055 * s, .02 * s)); put(n + 'k', 'cube', '#93a0ae', p + q @ V((0, 0, -.13 * s)), q, (.035 * s, .02 * s, .17 * s)); put(n + 'f', 'cube', col, p + q @ V((.07 * s, 0, -.12 * s)), q @ Quaternion((0, 1, 0), .3), (.09 * s, .035 * s, .15 * s))

# ---------- roads ----------
def road(ox, seed=3):
    skyline(ox, 14, seed); static(f'rd{ox}', 'cube', '#7d838d', (ox, -.4, .0), sc=(90, 5.2, .05)); static(f'rk{ox}', 'cube', '#e6dfd0', (ox, 2.35, .05), sc=(90, .35, .14)); static(f'rj{ox}', 'cube', '#e6dfd0', (ox, -3.1, .05), sc=(90, .25, .12))
def moving(ox, d, w=26.):
    """What rushes past while a car stays in the picture: dashes, trees, stones with the distance."""
    for i in range(10): put(f'md{i}', 'cube', '#ffffff', (ox - w / 2 + (i * w / 10 - d) % w, -.55, .03), sc=(1.3, .12, .01), shadow=False)
    for i in range(4): x = ox - w / 2 + (i * w / 4 + 1.5 - d) % w; Kit(tree('t', 0, 0, 2.8 + .5 * (i % 2))).put(f'mt{i}', (x, 3.6, 0)); y = ox - w / 2 + (i * w / 4 + 4.6 - d) % w; put(f'ms{i}', 'cube', '#ffffff', (y, 2.35, .35), sc=(.30, .16, .55)); put(f'mu{i}', 'cube', YEL, (y, 2.35, .66), sc=(.31, .17, .14))

# ---------- pictures of numbers ----------
def bars(k, t, x, y, w, rows, h=.13, gap=.30, size=.085):
    """Horizontal bars on the screen: rows = [(label, share 0..1, value text, colour, when), ...]"""
    for i, (la, u, val, col, t0) in enumerate(rows):
        s = pop(t, t0)
        if not s: continue
        yy = y - gap * i; g = ss(t, t0 + .1, t0 + .9); card(f'{k}{i}', x + w / 2, yy, w + .05, h + .05, PAPER, s, 5, .03); bar(f'{k}b{i}', x, yy - h / 2, x + max(.002, w * u * g * s), yy + h / 2, col, 7); T(la, x, yy + h / 2 + .035 + size * .62, size, INK, s, 'l', 9, k=k + 'a'); T(val, x + w, yy + h / 2 + .035 + size * .62, size * 1.12, col, s, 'r', 9, k=k + 'v')
def plate_(k, x, y, w, h, s=1, col='#ffffff', a=1): card('pl' + k, x, y, w, h, col, s, 3, .06)
def graph(n, loc, w, h, xmax, ymax, t, curves, marks=(), s=1, q=SOUTH, xlab='', ylab='', ticks=()):
    """Axes on a sheet. curves = [(f, x end now, colour), ...] with straight pieces; marks = [(x, y, text, colour, pop), ...]"""
    q = quat(q); f = on(loc, q, s); P = lambda x, y, d=.03: f(-w / 2 + w * x / xmax, -h / 2 + h * y / ymax, d); put(n + 'e', 'cube', INK, f(.04, .02, -.012), q, ((w + .74) * s, (h + .74) * s, .02 * s)); put(n + 'p', 'cube', PAPER, f(.04, .02), q, ((w + .70) * s, (h + .70) * s, .024 * s), False)
    line(n + 'x', P(0, 0), P(xmax * 1.03, 0), .012 * s, INK, False); line(n + 'y', P(0, 0), P(0, ymax * 1.05), .012 * s, INK, False)
    if xlab: text3(n + 'xl', xlab, GREY, f(.1, -h / 2 - .23, .02), q, .125 * s)
    for i, (v, tx) in enumerate(ticks): line(f'{n}tk{i}', P(v, 0), P(v, ymax * .03), .010 * s, INK, False); text3(f'{n}tt{i}', tx, INK, P(v, 0) + q @ V((0, -.085 * s, 0)), q, .105 * s)
    if ylab: text3(n + 'yl', ylab, GREY, f(-w / 2 + .30, h / 2 + .22, .02), q, .135 * s)
    for i, (g, xe, col) in enumerate(curves):
        m = 24
        for j in range(m):
            a, b = xmax * j / m, min(xe, xmax * (j + 1) / m)
            if a < xe: line(f'{n}c{i}.{j}', P(a, g(a)), P(b, g(b)), .020 * s, col, False)
        if xe > 0: put(f'{n}d{i}', 'ball', col, P(xe, g(xe), .04), sc=.05 * s, shadow=False)
    for i, (x, y, tx, col, u) in enumerate(marks):
        if u: put(f'{n}m{i}', 'ball', col, P(x, y, .05), sc=.06 * s * u, shadow=False); tag(tx, *at(P(x, y), 0, .11), .085, WHT, col, u)
    return P

# ---------- EV charging and the inside of a cell ----------
_toy = {}
def toycar(n, loc, col, s=1, yaw=0):
    """A small simple car, 1.2 long, front towards +x."""
    if col not in _toy: _toy[col] = Kit([('b', ('prism', ((-.60, .10), (.60, .10), (.62, .22), (.36, .32), (-.50, .33), (-.61, .28)), .48), col, (0, 0, 0), (0, 0, 0), 1), ('c', ('prism', ((.36, .31), (.17, .49), (-.28, .50), (-.50, .32)), .42), '#bfe6f7', (0, 0, 0), (0, 0, 0), 1), ('r', ('prism', ((.18, .47), (.17, .51), (-.28, .52), (-.29, .48)), .44), col, (0, 0, 0), (0, 0, 0), 1)] + [(f'w{i}', 'rod', INK, (x, -.20, .11), (PI / 2, 0, 0), (.11, .11, .06)) for i, x in enumerate((-.37, .38))] + [(f'h{i}', 'rod', '#c3ccd6', (x, -.255, .11), (PI / 2, 0, 0), (.055, .055, .01)) for i, x in enumerate((-.37, .38))])
    _toy[col].put(n, loc, yaw, s)
def battery(n, loc, frac, s=1, t=0, old=0., face='smile', col=None, yaw=0, big=''):
    """A cartoon battery that stands up, 1.0 x 1.5 at s=1. old 0..1: white moustache, brows and a stick."""
    loc = V(loc); q = yawed(yaw); f = lambda x, y, z: loc + q @ (V((x, y, z)) * s); col = col or (GRN if frac > .5 else ORG if frac > .22 else RED); h = 1.30 * max(.02, frac)
    put(n + 'o', 'cube', INK, f(0, .02, .75), q, (1.02 * s, .50 * s, 1.50 * s)); put(n + 'i', 'cube', '#eef3f7', f(0, -.02, .75), q, (.90 * s, .46 * s, 1.38 * s)); put(n + 'f', 'cube', col, f(0, -.035, .09 + h / 2), q, (.84 * s, .46 * s, h * s), False); put(n + 't', 'cube', INK, f(0, .02, 1.57), q, (.40 * s, .34 * s, .16 * s))
    if big: text3(n + 'b', big, INK, f(0, -.28, .42), q @ SOUTH, .20 * s)
    if face:
        bl = .12 if (t * .4) % 1 < .04 else 1
        for g in (-1, 1): put(f'{n}e{g}', 'ball', INK, f(g * .17, -.27, .92), q, (.055 * s, .02 * s, .085 * bl * s), False)
        if old > .1:
            for g in (-1, 1): put(f'{n}m{g}', 'ball', '#ffffff', f(g * .12, -.29, .70), q @ Quaternion((0, 1, 0), g * .4), (.15 * old * s, .04 * s, .055 * old * s)); put(f'{n}w{g}', 'ball', '#ffffff', f(g * .18, -.28, 1.05), q @ Quaternion((0, 1, 0), g * .3), (.10 * old * s, .03 * s, .035 * s), False)
            put(n + 'st', 'rod', '#8a5a32', f(.78, -.25, 0), q, (.035 * s, .035 * s, .80 * old * s)); put(n + 'sk', 'ball', '#8a5a32', f(.74, -.25, .80 * old), q, (.10 * s, .05 * s, .05 * s)); line(n + 'ar', f(.50, -.1, .72), f(.76, -.25, .82 * old), .035 * s, INK)
        else: put(n + 'mo', 'smile', INK, f(0, -.28, .80 if face == 'smile' else .62), q @ Quaternion((0, 1, 0), 0 if face == 'smile' else PI), (.11 * s, .25 * s, .11 * s), False)
def dial(n, loc, val, top, name, s=1, col=BLU, unit='kW', t=0):
    """A round gauge that faces the camera, .95 in radius at s=1."""
    loc = V(loc); f = lambda x, z, d: loc + V((x * s, -d * s, z * s)); put(n + 'o', 'rod', INK, f(0, 0, 0), SOUTH, (1.0 * s, 1.0 * s, .10 * s)); put(n + 'w', 'rod', '#ffffff', f(0, 0, .02), SOUTH, (.93 * s, .93 * s, .10 * s), False)
    A = lambda u: math.radians(-125 + 250 * u)
    for i in range(21): u = i / 20; a = A(u); put(f'{n}t{i}', 'cube', col if u <= val / top + .001 else '#c7d0dc', f(math.sin(a) * .78, math.cos(a) * .78, .125), (0, a, 0), (.065 * s, .02 * s, .16 * s), False)
    a = A(val / top + .004 * math.sin(t * 9)); put(n + 'n', 'cube', RED, f(math.sin(a) * .30, math.cos(a) * .30, .15), (0, a, 0), (.045 * s, .02 * s, .62 * s), False); put(n + 'c', 'rod', INK, f(0, 0, .12), SOUTH, (.09 * s, .09 * s, .05 * s), False); text3(n + 'v', f'{round(val)} {unit}', INK, f(0, -.45, .13), size=.25 * s)
    w = core.text(nm('3', name, WHT), name, WHT)[1] * .22; put(n + 'lb', ('card', round(w + .24, 2), .40, .10), col, f(0, -1.24, .02), SOUTH, s); text3(n + 'l', name, WHT, f(0, -1.24, .05), size=.22 * s)
def flakes(t, k=16, a=1.):
    for i in range(k): h = lambda j: math.sin(i * 12.9898 + j * 78.233) * 43758.5453 % 1; hud(f'sn{i}', 'ball', '#ffffff', -1.75 + 3.5 * h(1) + .06 * math.sin(t * 1.5 + i), 1.05 - (h(2) * 2.1 + t * (.25 + .2 * h(3))) % 2.1, .012 + .012 * h(4), layer=2) if a else 0
GAR = [(c, f) for f in range(4) for c in range(3)]
def garage(n, loc, s=1):
    """An open car park, four floors with three places each: 4.4 wide, 3.3 high; cars come in from the right."""
    P = [B('bk', '#b8c4d0', .1, .75, 1.62, 4.5, .06, 3.3)] + [B(f'f{i}', '#5b6678', .1, .1, .82 * i + .03, 4.5, 1.35, .10) for i in range(5)] + [B(f'p{i}', '#8794a3', -2.12 + 1.45 * i, .55, 1.62, .10, .10, 3.2) for i in range(4)] + [B(f'y{i}{j}', YEL, -1.42 + 1.45 * i, -.30, .82 * j + .085, .05, .5, .01) for i in range(3) for j in range(4)]
    Kit(P).put(n, loc, 0, s)
def slot(loc, k, s=1): c, f = GAR[k]; return V(loc) + V(((-1.42 + 1.45 * c) * s, -.12 * s, (.82 * f + .085) * s))
def graphite(n, loc, w=4.2, layers=5, gap=.62, s=1):
    """Stylised graphite: dark sheets with honeycomb dots, lithium goes in between. Origin: lower left corner of the first gap."""
    loc = V(loc)
    for i in range(layers):
        z = i * gap * s; put(f'{n}l{i}', 'cube', '#2a313d', loc + V((w / 2 * s, .1, z)), sc=(w * s, .9 * s, .055 * s))
        for j in range(15): put(f'{n}d{i}.{j}', 'ball', '#6d7a8c', loc + V((w * (j + .5) / 15 * s, -.36 * s, z + (.02 if j % 2 else -.02) * s)), sc=.058 * s, shadow=False)
def ion(n, p, s=1, on=1.): put(n, 'ball', '#2f8bff', p, sc=.115 * s * on); put(n + 'h', 'ball', '#a9d2ff', V(p) + V((-.035 * s, -.09 * s, .035 * s)), sc=.03 * s * on, shadow=False)
def dhaba(ox, x=2.9, y=1.5):
    """A roadside eatery: thatched roof, counter with a kettle, a bench. No brand."""
    b = lambda n, c, a, d, z, w, e, h, s=True: static(f'dh{ox}.{n}', 'cube', c, (ox + x + a, y + d, z), sc=(w, e, h), shadow=s)
    b('w', '#e9b384', 0, 1.2, 1.15, 3.6, .1, 2.3); b('c', '#b9764a', 0, -.35, .48, 3.0, .55, .96); b('t', '#8a5a32', 0, -.35, .99, 3.2, .70, .08)
    for i, (a, d) in enumerate(((-1.75, -.9), (1.75, -.9), (-1.75, 1.2), (1.75, 1.2))): static(f'dh{ox}.p{i}', 'rod', '#8a5a32', (ox + x + a, y + d, 0), sc=(.07, .07, 2.5))
    for i in range(5): static(f'dh{ox}.r{i}', 'cube', ('#d8ae5a', '#c99b45')[i % 2], (ox + x, y - 1.05 + i * .60, 2.42 + .17 * i), (.28, 0, 0), (4.3, .72, .10))
    static(f'dh{ox}.s', ('card', 1.7, .52, .10), RED, (ox + x, y - 1.36, 2.62), SOUTH, (1, 1, 1)); static(f'dh{ox}.st', core.text(nm('3', 'ढाबा', WHT), 'ढाबा', WHT)[0], WHT, (ox + x, y - 1.40, 2.62), SOUTH, (.36, .36, .36))
    static(f'dh{ox}.k', 'ball', '#aab4c0', (ox + x - .8, y - .35, 1.18), sc=(.21, .21, .17)); static(f'dh{ox}.kl', 'cone', '#aab4c0', (ox + x - 1.0, y - .35, 1.16), (0, -.9, 0), (.05, .05, .22)); static(f'dh{ox}.kn', 'ball', INK, (ox + x - .8, y - .35, 1.37), sc=(.035, .035, .035))
    for i in range(3): static(f'dh{ox}.g{i}', 'rod', '#b86a2e', (ox + x + .1 + .28 * i, y - .45, 1.03), sc=(.06, .06, .15))
    b('b', '#8a5a32', -3.0 + 0.2, -1.0, .40, 1.3, .42, .07); b('b1', '#8a5a32', -3.3, -1.0, .19, .08, .36, .38); b('b2', '#8a5a32', -2.3, -1.0, .19, .08, .36, .38)
def chargebar(t, u, s=1, y=.80, w=1.7, label='', col=GRN):
    """The battery level on the screen, 0..1."""
    if not s: return
    card('chb', 0, y, w + .52, .25, PAPER, s, 5, .08); bar('chg', -w / 2 - .18, y - .065, -w / 2 - .18 + max(.002, w * u), y + .065, col, 8); card('chi', -.18, y, w + .03, .16, '#d5dde6', s, 7, .03, None); T(f'{int(100 * u)}%', w / 2 + .07, y, .14, INK, s, layer=12, k='chp')

# ---------- the fridge shop ----------
def icebox(n, loc, open_=0., col='#8fc3de', s=1, w=.92, h=1.78, d=.74, shelf=True):
    """A fridge that can be opened (0..1), hinge on the right. Inside: one shelf and the vegetable box."""
    loc = V(loc); P = lambda k, c, x, y, z, a, b, e: put(n + k, 'cube', c, loc + V((x, y, z)) * s, sc=V((a, b, e)) * s); zf = h * .70 if h > 1.2 else h - .04; lo = .10
    P('bk', '#eef3f7', 0, d / 2 - .03, h / 2, w, .06, h - .08); P('sl', col, -w / 2 + .025, 0, h / 2, .05, d, h - .06); P('sr', col, w / 2 - .025, 0, h / 2, .05, d, h - .06); P('tp', col, 0, 0, h - .03, w, d, .06); P('bt', col, 0, 0, .07, w, d, .06); P('ft', INK, 0, 0, .02, w * .86, d * .8, .05)
    if h > 1.2: P('md', '#eef3f7', 0, 0, zf, w - .06, d, .06); P('fd', col, 0, -d / 2 - .025, (zf + h) / 2 + .005, w, .05, h - zf - .03); P('fh', '#5b6678', -w / 2 + .10, -d / 2 - .07, (zf + h) / 2 - .02, .035, .04, (h - zf) * .55)
    if shelf and h > 1.2: P('sh', '#bcdcea', 0, .02, lo + .32, w - .10, d - .12, .02); P('vg', '#a9dcf5', 0, .02, lo + .12, w - .14, d - .16, .17)
    a = open_ * 1.95; q = yawed(a); hg = loc + V((w / 2, -d / 2, 0)) * s; f = lambda x, y, z: hg + q @ (V((x, y, z)) * s); dh = zf - lo - .01; put(n + 'dr', 'cube', col, f(-w / 2, -.025, lo + dh / 2), q, (w * s, .05 * s, dh * s)); put(n + 'di', 'cube', '#ffffff', f(-w / 2, .008, lo + dh / 2), q, ((w - .08) * s, .02 * s, (dh - .08) * s)); put(n + 'dh', 'cube', '#5b6678', f(-w + .10, -.07, lo + dh * .72), q, (.035 * s, .04 * s, dh * .36 * s))
    if open_ > .1 and h > 1.2: put(n + 'b1', 'cube', '#cfe6f2', f(-w / 2, .06, lo + dh * .42), q, ((w - .14) * s, .10 * s, .05 * s)); [put(f'{n}bo{i}', 'rod', c, f(-w / 2 - .22 + .2 * i, .06, lo + dh * .44), q, (.045 * s, .045 * s, .20 * s)) for i, c in enumerate(('#e8703a', '#ffffff', '#1fa35c'))]
def pot(n, loc, s=1, lid=0., yaw=0):
    """The big steel idli pot, .74 wide with its handles. lid: how high the lid is lifted."""
    loc = V(loc); c, e = '#c3ccd6', '#93a0ae'; put(n + 'b', 'rod', c, loc, sc=(.29 * s, .29 * s, .34 * s)); put(n + 'r', 'rod', e, loc + V((0, 0, .325 * s)), sc=(.305 * s, .305 * s, .03 * s)); put(n + 'k', 'rod', e, loc + V((0, 0, .15 * s)), sc=(.295 * s, .295 * s, .018 * s)); z = (.35 + lid) * s
    put(n + 'l', 'dome', c, loc + V((0, 0, z)), sc=(.29 * s, .29 * s, .11 * s)); put(n + 'n', 'ball', INK, loc + V((0, 0, z + .13 * s)), sc=.04 * s)
    for g in (-1, 1): put(f'{n}h{g}', 'cube', INK, loc + V((g * .33 * s, 0, .25 * s)), sc=(.09 * s, .16 * s, .035 * s))
STAR = ('prism', tuple((round((1 if i % 2 == 0 else .42) * math.sin(i * PI / 5), 3), round((1 if i % 2 == 0 else .42) * math.cos(i * PI / 5), 3)) for i in range(10)), .3)
def star(n, loc, s, col=YEL): put(n, STAR, col, loc, sc=s, shadow=False)
def elabel(n, loc, s=1, units='?', hl=0., stars=5, col=INK):
    """An invented energy label, 1.5 x 1.9: stars above, the yearly units below. hl 0..1 makes the line of units glow."""
    loc = V(loc); f = lambda x, z, d=.03: loc + V((x * s, -d * s, z * s)); put(n + 'e', 'cube', INK, f(0, 0, -.01), sc=(1.56 * s, .03 * s, 1.96 * s)); put(n + 'p', 'cube', '#ffffff', f(0, 0, 0), sc=(1.5 * s, .04 * s, 1.9 * s), shadow=False); put(n + 'h', 'cube', GRN, f(0, .82, .01), sc=(1.5 * s, .04 * s, .26 * s), shadow=False); text3(n + 'ht', 'उदाहरण का लेबल', WHT, f(0, .82, .04), size=.135 * s)
    for i in range(5): star(f'{n}s{i}', f(-.52 + .26 * i, .45, .04), .125 * s, YEL if i < stars else '#d5dde6')
    if hl: put(n + 'g', 'cube', '#fff0a8', f(0, -.40, .012), sc=(1.40 * s * hl, .04 * s, .72 * s), shadow=False)
    for i, (z, w) in enumerate(((.18, 1.0), (.06, 1.2), (-.86, .9))): put(f'{n}l{i}', 'cube', '#d5dde6', f(0, z, .02), sc=(w * s, .02 * s, .045 * s), shadow=False)
    text3(n + 'a', 'सालाना खपत', INK, f(0, -.19, .045), size=.155 * s); text3(n + 'u', units, col, f(0, -.45, .045), size=.27 * s); text3(n + 'k', 'यूनिट (kWh) / साल', GREY, f(0, -.68, .045), size=.105 * s)
def price(n, loc, txt, col=INK, s=1, bg=YEL):
    """A price tag on a stand of its own size."""
    w = core.text(nm('3', txt, col), txt, col)[1] * .20 + .22; put(n + 'b', ('card', round(w, 2), .34, .06), bg, loc, SOUTH, s); text3(n + 't', txt, col, V(loc) + V((0, -.03, 0)), size=.20 * s)
def idli(n, loc, k=2, s=1):
    loc = V(loc); put(n + 'p', 'rod', '#eef2f6', loc, sc=(.30 * s, .30 * s, .02 * s)); [put(f'{n}i{i}', 'ball', '#ffffff', loc + V(((-.11 + .22 * (i % 2)) * s if k > 1 else 0, (-.06 + .13 * (i // 2)) * s, .05 * s)), sc=(.105 * s, .105 * s, .045 * s)) for i in range(k)]; put(n + 'c', 'rod', '#4f9a3a', loc + V((.0, .17 * s, .02 * s)), sc=(.06 * s, .06 * s, .02 * s))

# ---------- the scooter and its battery ----------
_sc = {}
def scooter(n, loc, col='#2f8fd0', s=1, on_=0, dist=0., batt=None, yaw=0):
    """An electric scooter without a brand, front towards +x, seat .80 high. batt 0..1 shows its battery through the body."""
    loc = V(loc); q = yawed(yaw); f = lambda x, y, z: loc + q @ (V((x, y, z)) * s)
    if col not in _sc: _sc[col] = Kit([B('fl', INK, .12, 0, .27, .66, .36, .07), ('ap', ('prism', ((.36, .24), (.50, .22), (.66, .92), (.52, .97)), .44), col, (0, 0, 0), (0, 0, 0), 1), ('rb', ('prism', ((-.82, .34), (-.16, .24), (-.10, .62), (-.22, .70), (-.92, .70), (-1.00, .54)), .42), col, (0, 0, 0), (0, 0, 0), 1), ('st', ('prism', ((-.90, .70), (-.14, .69), (-.10, .75), (-.32, .79), (-.86, .83)), .36), INK, (0, 0, 0), (0, 0, 0), 1),
        ('ff', 'ball', col, (.64, 0, .42), (0, .15, 0), (.29, .11, .13)), ('hd', 'ball', col, (.60, 0, 1.00), (0, 0, 0), (.15, .20, .12)), ('sp', 'rod', INK, (.55, 0, .90), (0, -.2, 0), (.03, .03, .16)), ('hb', 'rod', INK, (.54, .34, 1.05), (PI / 2, 0, 0), (.028, .028, .68)), ('m1', 'ball', INK, (.52, -.34, 1.18), (0, 0, 0), (.05, .07, .05)), ('m2', 'ball', INK, (.52, .34, 1.18), (0, 0, 0), (.05, .07, .05)), ('sd', 'rod', '#5b6678', (-.12, -.16, .24), (-2.7, 0, 0), (.02, .02, .26))])
    _sc[col].put(n, loc, yaw, s)
    for i, x in enumerate((-.62, .66)): put(f'{n}w{i}', 'rod', INK, f(x, .07, .24), q @ FACE, (.24 * s, .24 * s, .14 * s)); put(f'{n}u{i}', 'rod', '#c3ccd6', f(x, -.05, .24), q @ FACE, (.13 * s, .13 * s, .03 * s), False); [put(f'{n}p{i}{j}', 'cube', '#5b6678', f(x, -.085, .24), q @ Quaternion((0, 1, 0), dist / .24 + j * PI / 3), (.24 * s, .012 * s, .03 * s), False) for j in range(3)]
    put(n + 'hl', 'ball', '#fff3b0' if on_ else '#dfe5ec', f(.72, 0, 1.0), q, (.05 * s, .11 * s, .07 * s), False); put(n + 'tl', 'ball', RED if on_ else '#8a2a2a', f(-.98, 0, .60), q, (.03 * s, .10 * s, .05 * s), False)
    if on_: veil(n + 'bm', 'cone', '#fff3b0', f(2.0, 0, .85), q @ Quaternion((0, 1, 0), -PI / 2 - .1), (.42 * s, .30 * s, 1.35 * s), a=.28)
    if batt is not None: h = .30; put(n + 'bo', 'cube', INK, f(-.52, -.235, .50), q, (.56 * s, .03 * s, h * s + .04)); put(n + 'bi', 'cube', '#eef3f7', f(-.52, -.25, .50), q, (.52 * s, .02 * s, h * s), False); put(n + 'bf', 'cube', GRN if batt > .4 else ORG, f(-.52 - .25 * (1 - batt), -.262, .50), q, (.50 * batt * s, .02 * s, (h - .05) * s), False)
def helmet(who, u=1., col='#e23d3d', start=None):
    """The helmet of `who`; u 0..1: from `start` (a place) onto the head. Chin strap when it sits."""
    h, q = who.head, who.q; p = h + q @ V((0, .02, .11)); a = V(start).lerp(p, u) + V((0, 0, .25 * math.sin(PI * u))) if start is not None and u < 1 else p; put('hel', 'dome', col, a, q @ Quaternion((1, 0, 0), -.10), (.335, .345, .30)); put('hel2', 'rod', col, a - q @ V((0, 0, .10)), q, (.335, .345, .11)); put('hel3', 'cube', '#ffffff', a + q @ V((0, -.335, .10)), q @ Quaternion((1, 0, 0), -.45), (.10, .02, .16), False)
    if u >= 1: [line(f'hst{g}', h + q @ V((g * .26, -.06, -.04)), h + q @ V((0, -.10, -.285)), .018, INK) for g in (-1, 1)]
def bottle(n, loc, level, r=.30, h=1.0, col='#4aa8f0', cap='#2f7de0', name='', s=1):
    loc = V(loc); put(n + 'w', 'rod', col, loc + V((0, 0, .03 * s)), sc=(r * .92 * s, r * .92 * s, max(.01, h * level) * s)); veil(n + 'g', 'rod', '#cfeaf8', loc, sc=(r * s, r * s, (h + .06) * s), a=.38); put(n + 'b', 'rod', '#8fb9d6', loc, sc=(r * 1.02 * s, r * 1.02 * s, .04 * s)); put(n + 'c', 'rod', '#8fb9d6', loc + V((0, 0, (h + .06) * s)), sc=(r * .55 * s, r * .55 * s, .10 * s)); put(n + 'd', 'rod', cap, loc + V((0, 0, (h + .16) * s)), sc=(r * .62 * s, r * .62 * s, .10 * s))
    if name: w = core.text(nm('3', name, WHT), name, WHT)[1] * .15; put(n + 'l', ('card', round(w + .16, 2), .28, .06), INK, loc + V((0, -(r + .05) * s, .42 * h * s)), SOUTH, s); text3(n + 't', name, WHT, loc + V((0, -(r + .08) * s, .42 * h * s)), size=.15 * s)
def pumpkin(n, loc, s=1):
    for i in range(5): a = i * 2 * PI / 5; put(f'{n}{i}', 'ball', '#f0861f' if i % 2 else '#e87512', V(loc) + V((.16 * math.cos(a), .16 * math.sin(a), .24)) * s, sc=(.22 * s, .22 * s, .25 * s))
    put(n + 's', 'rod', '#4f8a3a', V(loc) + V((0, 0, .44)) * s, (.2, 0, 0), (.04 * s, .04 * s, .14 * s))
def hudpumpkin(x, y, s, layer=12):
    for i, (a, w, c) in enumerate(((-.13, .13, '#e87512'), (.13, .13, '#e87512'), (-.05, .13, '#f0861f'), (.05, .13, '#f0861f'))): hud(f'pk{i}', 'ball', c, x + a * s, y, V((w, .20, .03)) * s, layer=layer + i)
    hud('pks', 'cube', '#4f8a3a', x + .01 * s, y + .23 * s, V((.04, .10, .02)) * s, -.2, layer)
def bubble(n, x, y, w, h, s=1, fx=-1):
    """A thought bubble on the screen; fx: the side its little dots go to."""
    if s: card(n, x, y, w, h, '#ffffff', s, 3, min(.18, h * .4)); [hud(f'{n}d{i}', 'ball', '#ffffff', x + fx * (w * .38 + .09 * i), y - h / 2 - .06 - .07 * i, (.045 - .013 * i) * s, layer=3) for i in range(3)]

# ---------- the electricity network, small ----------
def magnifier(n, p, s=1, show='', tilt=.5):
    """A magnifying glass in the hand at p; the lens stands above it, facing the camera. show: 'eye' or 'crumb'."""
    p = V(p); c = p + V((0, -.06, .42 * s)); put(n + 'h', 'rod', '#8a4b2a', p + V((0, -.06, -.10 * s)), sc=(.035 * s, .035 * s, .30 * s)); put(n + 'r', 'rod', INK, c, FACE, (.27 * s, .27 * s, .05 * s)); put(n + 'g', 'rod', '#d8f0fb', c + V((0, -.03 * s, 0)), FACE, (.23 * s, .23 * s, .04 * s), False)
    if show == 'eye': put(n + 'e', 'ball', WHT, c + V((0, -.08 * s, 0)), sc=(.19 * s, .03 * s, .19 * s), shadow=False); put(n + 'p', 'ball', INK, c + V((.03 * s, -.11 * s, 0)), sc=(.09 * s, .02 * s, .12 * s), shadow=False)
    if show == 'crumb': SAMOSA.put(n + 'sm', c + V((0, -.10 * s, -.09 * s)), 0, 1.15 * s)
def token(n, p, s=1, col=YEL, txt='', fg=INK, turn=0.):
    """One unit of energy: a flat disc facing the camera."""
    q = Quaternion((0, 0, 1), turn) @ FACE; put(n + 'a', 'rod', INK, V(p) + V((0, .02, 0)), q, (.175 * s, .175 * s, .05 * s)); put(n + 'b', 'rod', col, V(p) + V((0, -.012, 0)), q, (.150 * s, .150 * s, .05 * s), False)
    if txt: text3(n + 't', txt, fg, V(p) + V((0, -.075 * s, 0)), size=.19 * s)
def hut(n, loc, s=1, col='#ffe1b0', roof='#d9683a', lit=1):
    loc = V(loc); put(n + 'b', 'cube', col, loc + V((0, 0, .36)) * s, sc=(.80 * s, .60 * s, .72 * s)); put(n + 'r', ('prism', ((-.50, 0), (.50, 0), (0, .36)), .72), roof, loc + V((0, 0, .72)) * s, sc=s); put(n + 'd', 'cube', '#2f7d86', loc + V((-.18, -.31, .21)) * s, sc=(.18 * s, .02, .40 * s), shadow=False); put(n + 'w', 'cube', '#ffe680' if lit else '#6b7a90', loc + V((.18, -.31, .42)) * s, sc=(.22 * s, .02, .20 * s), shadow=False)
def pole(n, loc, h=2.3, s=1, box=False):
    loc = V(loc); put(n + 'p', 'rod', '#8b98a8', loc, sc=(.05 * s, .05 * s, h)); put(n + 'c', 'cube', '#6b7787', loc + V((0, 0, h - .12)), sc=(.62 * s, .07, .07)); [put(f'{n}i{g}', 'rod', '#ffffff', loc + V((g * .25 * s, 0, h - .08)), sc=(.035, .035, .10)) for g in (-1, 1)]
    if box: put(n + 'x', 'cube', '#7f8fa3', loc + V((0, -.16, h - .66)), sc=(.62 * s, .30, .56 * s)); [put(f'{n}f{j}', 'cube', '#647386', loc + V(((j - 1.5) * .14 * s, -.325, h - .66)), sc=(.05, .03, .46 * s)) for j in range(4)]
def warm(n, p, t, s=1, k=3):
    """Soft heat above something: little warm balls that rise and fade."""
    for i in range(k): u = (t * .55 + i / k) % 1; put(f'{n}{i}', 'ball', mixc('#ff8a3c', '#ffd9a8', u), V(p) + V((.09 * math.sin(6 * u + i * 2), -.05, .10 + .50 * u)) * s, sc=.075 * s * math.sin(PI * min(1, u * 1.05)) + .001, shadow=False)
def mixc(a, b, u): f = lambda c: [int(c[i:i + 2], 16) for i in (1, 3, 5)]; u = round(u * 6) / 6; return '#%02x%02x%02x' % tuple(int(x + (y - x) * u) for x, y in zip(f(a), f(b)))
def roofpanel(n, loc, s=1, glow=1.):
    q = Quaternion((1, 0, 0), .55); loc = V(loc); put(n + 'f', 'cube', '#c9d3de', loc, q, (1.70 * s, .92 * s, .05 * s)); put(n + 'g', 'cube', '#1c4fa0' if glow > .3 else '#1b2c55', loc + q @ V((0, 0, .03 * s)), q, (1.62 * s, .84 * s, .03 * s), False)
    for j in range(5): put(f'{n}v{j}', 'cube', '#7fa6e0' if glow > .3 else '#40548a', loc + q @ V(((j - 2) * .325 * s, 0, .05 * s)), q, (.018 * s, .84 * s, .012), False)
    put(n + 'h', 'cube', '#7fa6e0' if glow > .3 else '#40548a', loc + q @ V((0, 0, .05 * s)), q, (1.62 * s, .018 * s, .012), False); [line(f'{n}l{g}', loc + V((g * .6 * s, .30 * s, -.42 * s)), loc + V((g * .6 * s, .30 * s, .12 * s)), .025 * s, '#8b98a8') for g in (-1, 1)]
def inverter(n, loc, s=1, on_=1, txt=''):
    loc = V(loc); put(n + 'b', ('card', .50, .66, .06), '#f4f6f9', loc, SOUTH, s); put(n + 'e', ('card', .54, .70, .07), INK, loc + V((0, .02, 0)), SOUTH, s); put(n + 's', ('card', .36, .20, .03), '#16302a' if on_ else '#3a4452', loc + V((0, -.03, .12 * s)), SOUTH, s); put(n + 'd', 'ball', GRN if on_ else RED, loc + V((0, -.05, -.16 * s)), sc=.045 * s, shadow=False)
    if txt: text3(n + 't', txt, '#7dffb0' if on_ else '#ff9a8a', loc + V((0, -.05, .12 * s)), size=.12 * s)

def window(t, x, y=.93, z=1.95):
    """A night window with the moon in it, on the wall of the room."""
    static('wn', 'cube', '#f6f0e4', (x, y, z), sc=(1.12, .06, 1.02)); static('wk', 'cube', '#1c2c66', (x, y - .035, z), sc=(.98, .05, .88)); put('wm', 'rod', '#fff6cf', (x + .16, y - .065, z + .14), FACE, (.17, .17, .02), False); [put(f'ws{j}', 'ball', WHT, (x + a, y - .07, z + b), sc=.016 + .006 * math.sin(t * 2 + j), shadow=False) for j, (a, b) in enumerate(((-.30, .28), (-.12, .02), (.34, -.22), (-.34, -.20)))]
PV, IV, HM, MT, GR = V((-.35, .3, 2.72)), V((-1.62, -.62, 1.35)), V((-.35, -.4, 1.5)), V((1.72, -.35, 1.12)), V((2.75, .6, 2.28))
OUT, IN = GRN, ORG
def home(t, ox, sun=1., home_=1., out_=0., in_=0., spin=1., reg=('0', '0'), acside=1, grid=1):
    """The cut-open home: panel, inverter outside, fan, light, fridge, the meter at the gate, the street line. One direction at a time."""
    o = V((ox, 0, 0)); roomlet('rm', o + V((-.35, .3, 0)), 1.0, 0); roofpanel('rp', o + PV + V((0, .1, .12)), 1.25, sun); inverter('iv', o + IV, 1.0, sun > .3 and acside, ('AC' if acside else 'बंद') if sun > .3 else '0'); fan('fn', o + V((-.75, .1, 2.06)), t, .62, spin); lamp('lp', o + V((.20, .1, 2.08)), 1 if home_ and spin and sun < .3 else 0, .6); fridge('fg', o + V((.62, .55, .09)), .70)
    put('gp', 'cube', '#c9b48f', o + V((1.72, -.10, .72)), sc=(.52, .34, 1.44))
    put('mb', ('card', .62, .80, .05), INK, o + MT + V((0, .05, .12)), SOUTH, 1); put('mf', ('card', .57, .75, .04), '#eef3f7', o + MT + V((0, .02, .12)), SOUTH, 1)
    for j, (nme, v, col) in enumerate((('बाहर', reg[0], OUT), ('अंदर', reg[1], IN))): p = o + MT + V((0, -.02, .29 - .34 * j)); put(f'mr{j}', ('card', .50, .28, .03), '#16302a', p, SOUTH, 1); text3(f'mn{j}', nme, '#dfe8f0', p + V((-.12, -.03, 0)), size=.095); text3(f'mv{j}', v, '#7dffb0' if col == OUT else '#ffc27d', p + V((.15, -.03, 0)), size=.20)
    pole('pl', o + V((2.75, .6, 0)), 2.4, 1.0); [line(f'sl{g}', o + V((2.75 + g * .25, .6, 2.36)), o + V((5.4 + g * .25, .8, 2.30)), .02, INK) for g in (-1, 1)]
    line('w1', o + PV + V((-.95, -.1, -.1)), o + IV + V((0, .05, .3)), .022, INK); line('w2', o + IV + V((.25, .05, 0)), o + V((-1.0, -.45, 1.35)), .022, INK); line('w3', o + V((.95, -.45, 1.35)), o + MT + V((-.3, .05, .15)), .022, INK); line('w4', o + MT + V((.3, .05, .25)), o + GR, .022, INK)
    if sun > .3: flow('f1', [o + PV + V((-.95, -.15, -.1)), o + IV + V((0, -.05, .3))], t if acside else 0, YEL, 1.0, .30, .05); flow('f2', [o + IV + V((.25, -.05, 0)), o + V((-.9, -.70, 1.35))], t, YEL, 1.0, .30, .05) if acside else None
    A, B_, C_ = o + V((.95, -.55, 1.35)), o + MT + V((-.3, -.1, .15)), o + MT + V((.3, -.1, .25)); G = o + GR + V((0, -.1, 0))
    if out_: flow('fo', [A, B_], t, OUT, 1.2, .28, .055); flow('fp', [C_, G], t, OUT, 1.2, .28, .055)
    if in_: flow('fi', [G, C_], t, IN, 1.2, .28, .055); flow('fj', [B_, A], t, IN, 1.2, .28, .055)

# ---------- power cut, and the compressor bet ----------
def quote(n, p, t, s=1, wave=0.):
    """The solar quotation, folded into a hand fan."""
    p = V(p); a = .55 * math.sin(t * 9) * wave
    for i in range(7): q = Quaternion((0, 1, 0), (i - 3) * .24 + a); put(f'{n}{i}', 'cube', '#ffffff' if i % 2 else '#cfe0f5', p + q @ V((0, -.05 - .004 * i, .30 * s)), q, (.13 * s, .012, .58 * s)); put(f'{n}l{i}', 'cube', BLU, p + q @ V((0, -.062 - .004 * i, .44 * s)), q, (.075 * s, .006, .03 * s), False)
    put(n + 'k', 'ball', '#8a4b2a', p + V((0, -.06, .02)), sc=.05 * s)
def sandal(n, loc, s=1, yaw=0): Kit([('a', 'ball', '#2f6fd0', (0, 0, .03), (0, 0, 0), (.11, .25, .035)), ('b', 'rod', INK, (-.09, -.05, .05), (0, .62, -.35), (.018, .018, .16)), ('c', 'rod', INK, (.09, -.05, .05), (0, -.62, .35), (.018, .018, .16))]).put(n, loc, yaw, s)
def warn(n, loc, s=1):
    q = SOUTH; loc = V(loc); put(n + 'a', ('prism', ((-.62, -.40), (.62, -.40), (0, .66)), .05), INK, loc, sc=s); put(n + 'b', ('prism', ((-.50, -.33), (.50, -.33), (0, .53)), .05), YEL, loc + V((0, -.03 * s, 0)), sc=s, shadow=False); put(n + 'c', ('prism', ((.06, .34), (-.16, -.02), (-.02, -.02), (-.08, -.28), (.17, .08), (.03, .08)), .04), INK, loc + V((0, -.065 * s, 0)), sc=s, shadow=False)
def cone_(n, loc, s=1): Kit([('a', 'cone', '#f0672a', (0, 0, .04), (0, 0, 0), (.16, .16, .52)), ('b', 'rod', WHT, (0, 0, .20), (0, 0, 0), (.115, .115, .09)), B('c', '#c94f1c', 0, 0, .02, .40, .40, .04)]).put(n, loc, 0, s)
def barrier(n, loc, w=2.2, s=1):
    loc = V(loc)
    for j in range(8): put(f'{n}s{j}', 'cube', RED if j % 2 else WHT, loc + V(((j - 3.5) * w / 8 * s, 0, .70 * s)), sc=(w / 8 * s, .06 * s, .20 * s))
    [put(f'{n}l{g}', 'cube', '#6b7787', loc + V((g * w * .42 * s, 0, .35 * s)), sc=(.07 * s, .10 * s, .70 * s)) for g in (-1, 1)]
def shield(n, loc, s=1, col=GRN): loc = V(loc); P = ((-.42, .45), (0, .56), (.42, .45), (.40, -.08), (0, -.56), (-.40, -.08)); put(n + 'a', ('prism', P, .08), INK, loc, sc=1.14 * s); put(n + 'b', ('prism', P, .08), col, loc + V((0, -.04 * s, 0)), sc=s, shadow=False); line(n + 'c', loc + V((-.18, -.12, 0)) * 1 if s == 0 else loc + V((-.18 * s, -.11 * s, .0)), loc + V((-.03 * s, -.11 * s, -.18 * s)), .045 * s, WHT, False); line(n + 'd', loc + V((-.03 * s, -.11 * s, -.18 * s)), loc + V((.22 * s, -.11 * s, .20 * s)), .045 * s, WHT, False)
def router(n, loc, t, s=1):
    loc = V(loc); put(n + 'b', 'cube', INK, loc + V((0, 0, .06 * s)), sc=(.46 * s, .28 * s, .10 * s)); [put(f'{n}a{g}', 'rod', INK, loc + V((g * .17 * s, .06 * s, .10 * s)), (0, g * .15, 0), (.018 * s, .018 * s, .36 * s)) for g in (-1, 1)]
    for j in range(3): r, on_ = (.12 + .11 * j) * s, (t * 1.6 - j * .33) % 1 < .6; [put(f'{n}w{j}{k}', 'ball', BLU if on_ else '#c7d6ea', loc + V((r * math.sin(a), 0, .52 * s + r * math.cos(a))), sc=.026 * s, shadow=False) for k, a in enumerate(np.linspace(-.8, .8, 5 + 2 * j))]
def compressor(n, loc, run, turn, s=1, col=BLU, name=''):
    """Outdoor unit with its compressor; run 0..1 lights the lamp and shakes it a little, turn is the angle of the blades."""
    loc = V(loc) + V((.008 * math.sin(turn * 3.1) * min(1, run * 1.5), 0, 0)); f = lambda x, y, z: loc + V((x, y, z)) * s
    put(n + 'b', 'cube', '#eef2f6', f(0, 0, .52), sc=(1.30 * s, .52 * s, .90 * s)); [put(f'{n}f{g}', 'cube', '#6b7787', f(g * .42, 0, .04), sc=(.18 * s, .56 * s, .08 * s)) for g in (-1, 1)]; put(n + 'g', 'rod', INK, f(-.20, -.265, .54), FACE, (.38 * s, .38 * s, .03 * s)); put(n + 'h', 'rod', '#33405a', f(-.20, -.285, .54), FACE, (.35 * s, .35 * s, .03 * s), False)
    for i in range(4): a = turn + i * PI / 2; q = Quaternion((0, 1, 0), a); put(f'{n}v{i}', 'cube', '#aebccb', f(-.20, -.315, .54) + q @ V((0, 0, .17 * s)), q @ Quaternion((0, 0, 1), .5), (.12 * s, .02 * s, .30 * s), False)
    put(n + 'l', 'ball', GRN if run > .02 else '#8b98a8', f(.42, -.27, .80), sc=.06 * s, shadow=False); put(n + 'k', 'cube', col, f(.42, -.262, .44), sc=(.30 * s, .02 * s, .36 * s), shadow=False)
    if name: text3(n + 't', name, WHT, f(.42, -.285, .44), size=.26 * s)
def stopwatch(n, loc, mins, s=1, col=BLU, top=60):
    loc = V(loc); put(n + 'o', 'rod', INK, loc, FACE, (.52 * s, .52 * s, .10 * s)); put(n + 'w', 'rod', '#ffffff', loc + V((0, -.03 * s, 0)), FACE, (.46 * s, .46 * s, .08 * s), False); put(n + 'k', 'cube', INK, loc + V((0, 0, .58 * s)), sc=(.16 * s, .10 * s, .16 * s))
    for i in range(24): a = (i + .5) * PI / 12; on_ = (i + .5) / 24 * top <= mins + .01; put(f'{n}t{i}', 'cube', col if on_ else '#d5dde6', loc + V((.37 * s * math.sin(a), -.125 * s, .37 * s * math.cos(a))), (0, a, 0), (.075 * s, .02 * s, .11 * s), False)
    text3(n + 'v', f'{int(round(mins))}', INK, loc + V((0, -.14 * s, .03 * s)), size=.34 * s); text3(n + 'u', 'मिनट', GREY, loc + V((0, -.14 * s, -.18 * s)), size=.13 * s)
