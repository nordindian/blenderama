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
    for i in range(3): u = (t * .5 + i / 3) % 1; veil(f'{n}s{i}', 'ball', '#ffffff', loc + V((.05 * math.sin(u * 6 + i) * s, 0, (.30 + .42 * u) * s)), (0, 0, 0), (.05 * s * (1 + u), .03 * s, .09 * s * (1 + u)), .75 * hot * math.sin(PI * u))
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
