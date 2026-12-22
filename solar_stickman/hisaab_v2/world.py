# SPDX-License-Identifier: GPL-3.0-or-later
"""Reusable sets and props. Kits can be placed anywhere, at any size: KIT.put(...) moves with time, KIT.fix(...) stands still.
Homes face the camera (south, -y); their origin is the middle of the front wall at ground level."""
import bmesh
from core import *
CREAM, TERRA, TEAL, SLATE, ALU, WOOD, CELL = '#ffe2b8', '#d9683a', '#3f7f8c', '#23272f', '#c3ccd6', '#c98d52', '#17386b'
SOUTH = Quaternion((1, 0, 0), PI / 2)           # makes flat things (text, cards) stand up and face the camera

def init():
    """Small extra meshes: a flat disc and the lines between solar cells."""
    bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=28, radius=1); m = bpy.data.meshes.new('disc'); bm.to_mesh(m); bm.free(); R._mesh['disc'] = m
    bm = bmesh.new(); f = lambda x, y, w, h: bm.faces.new([bm.verts.new((x + a * w / 2, y + b * h / 2, 0)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    for i in range(1, 6): f(-.5 + i / 6, 0, .014, 1)
    for j in range(1, 8): f(0, -.5 + j / 8, 1, .009)
    m = bpy.data.meshes.new('cells'); bm.to_mesh(m); bm.free(); R._mesh['cells'] = m

def text3(k, s, col, loc, rot=SOUTH, size=.1, shadow=False):
    """Text on a thing in the scene."""
    m, _, _ = text(nm('3', s, col), s, col); put(nm('3', k, s, col), m, col, loc, rot, size, shadow)

# ---------- solar ----------
PW, PH, TILT = 1.06, 1.75, math.radians(20)
def panel(n, x, y, z, tilt=TILT, w=PW, h=PH, wh=False):
    """One module: (x, y, z) is the middle of its lower edge."""
    q = (tilt, 0, 0); c, s = math.cos(tilt), math.sin(tilt); at = lambda d: (x, y + h / 2 * c - d * s, z + h / 2 * s + d * c)
    return [(n + 'f', 'cube', '#e6ebf1', at(0), q, (w - .03, h - .03, .05)), (n + 'c', 'cube', CELL, at(.012), q, (w - .10, h - .10, .05)), (n + 'g', 'cells', '#6f97d1', at(.042), q, (w - .1, h - .1, 1))]
def rack(n, cols, x0, y0, z0, legs=.35):
    """Mounting frame under two rows of modules."""
    c, s = math.cos(TILT), math.sin(TILT); p = []; W_ = cols * PW; q = (TILT, 0, 0); d = 2 * PH
    for j, v in enumerate((.35, 1.4, 2.1, 3.15)): p.append((f'{n}r{j}', 'cube', '#93a0ae', (x0 + W_ / 2, y0 + v * c, z0 + legs + v * s - .06), q, (W_, .07, .07)))
    for i in range(max(2, cols // 2 + 1)):
        x = x0 + .15 + (W_ - .3) * i / max(1, cols // 2 if cols > 2 else 1); p.append((f'{n}b{i}', 'cube', '#8794a3', (x, y0 + d / 2 * c, z0 + legs + d / 2 * s - .12), q, (.07, d * .96, .06)))
        for j, v in enumerate((.2, d - .2)): h = legs + v * s - .1; p.append((f'{n}l{i}{j}', 'cube', '#8794a3', (x, y0 + v * c, z0 + h / 2), (0, 0, 0), (.07, .07, h))); p.append((f'{n}k{i}{j}', 'cube', '#9b9a96', (x, y0 + v * c, z0 + .06), (0, 0, 0), (.3, .3, .14)))
    return p
def modules(n, cols, x0, y0, z0, legs=.35, only=None):
    c, s = math.cos(TILT), math.sin(TILT); p = []
    for r in (0, 1):
        for i in range(cols):
            if only is None or r * cols + i in only: p += panel(f'{n}{r}{i}', x0 + PW * (i + .5), y0 + r * PH * c, z0 + legs + r * PH * s)
    return p
TABLES = {3: ((3, .5),), 5: ((5, .5),), 10: ((5, .35), (5, 4.0))}       # kW: (modules side by side, distance from the front) of each table of two rows; 500 W modules
def solar(kw, z, x0=-3.25):
    p = []
    for j, (c, y) in enumerate(TABLES[kw]): p += rack(f'so.rk{j}', c, x0, y, z) + modules(f'so.pv{j}', c, x0, y, z)
    return p

# ---------- homes ----------
def tank(n, x, y, z): return [(n + 'b', 'rod', SLATE, (x, y, z), (0, 0, 0), (.45, .45, .95)), (n + 't', 'cone', SLATE, (x, y, z + .95), (0, 0, 0), (.45, .45, .18)), (n + 'l', 'rod', '#3a4050', (x, y, z + 1.04), (0, 0, 0), (.16, .16, .1))]
def ac_out(n, x, y, z): return [B(n + 'b', '#f4f6f8', x, y, z, .85, .32, .6), (n + 'r', 'rod', '#aab4c0', (x - .12, y - .155, z), (PI / 2, 0, 0), (.24, .24, .02)), (n + 'h', 'rod', '#5b6678', (x - .12, y - .17, z), (PI / 2, 0, 0), (.06, .06, .02)), B(n + 's', '#8794a3', x, y + .05, z - .33, .9, .4, .05)]
def window(n, x, z, w=1.2, h=1.1, chajja=TERRA, glass='#8fc7e6'):
    return [B(n + 'f', '#ffffff', x, -.02, z, w + .16, .1, h + .16), B(n + 'g', glass, x, -.055, z, w, .06, h), *[B(f'{n}b{j}', '#5b6678', x - w / 2 + w * (j + .5) / 4, -.10, z, .03, .03, h) for j in range(4)], B(n + 'c', chajja, x, -.24, z + h / 2 + .2, w + .4, .5, .07)]
def home(kw=None, wall=CREAM, trim=TERRA, floors=1, W_=7.4, D_=8.2, glass='#8fc7e6', unit=True):
    """A flat-roofed Delhi house. Returns the kit; .roof is the height of its roof."""
    H = 3.1 * floors + .25; p = [B('base', '#a9a29a', 0, D_ / 2, .12, W_ + .3, D_ + .3, .25), B('wall', wall, 0, D_ / 2, H / 2 + .12, W_, D_, H - .24), B('slab', '#d8d1c5', 0, D_ / 2, H, W_ + .3, D_ + .3, .16), B('floor', '#c9b79c', 0, D_ / 2, H + .085, W_ - .1, D_ - .1, .02)]
    for n, x, y, a, b in (('pf', 0, -.03, W_ + .16, .14), ('pb', 0, D_ + .03, W_ + .16, .14), ('pl', -W_ / 2 - .01, D_ / 2, .14, D_), ('pr', W_ / 2 + .01, D_ / 2, .14, D_)): p += [B(n, wall, x, y, H + .33, a, b, .55), B(n + 'c', trim, x, y, H + .63, a + .06, b + .06, .07)]
    p += [B('door', TEAL, -2.4, -.03, 1.3, 1.05, .1, 2.1), B('dfr', '#ffffff', -2.4, -.01, 1.33, 1.25, .08, 2.25), ('knob', 'ball', YEL, (-2.05, -.11, 1.25), (0, 0, 0), .05), B('dch', trim, -2.4, -.32, 2.62, 1.7, .66, .08), B('step', '#bdb5aa', -2.4, -.45, .1, 1.5, .8, .2)]
    p += window('wa', .3, 1.75, glass=glass, chajja=trim) + window('wb', 2.5, 1.75, glass=glass, chajja=trim)
    for f in range(1, floors): z = 3.1 * f; p += [B(f'bd{f}', trim, 0, D_ / 2, z + .2, W_ + .12, D_ + .12, .16)] + window(f'u{f}a', -2.4, z + 1.75, glass=glass, chajja=trim) + window(f'u{f}b', .3, z + 1.75, glass=glass, chajja=trim) + window(f'u{f}c', 2.5, z + 1.75, glass=glass, chajja=trim)
    p += [B('mbx', '#4b5563', -1.35, -.09, 1.6, .42, .16, .56), B('mbs', '#bfe8c9', -1.35, -.18, 1.7, .28, .02, .14)]
    if unit: p += ac_out('ac', 1.42, -.2, 3.1 * (floors - 1) + 2.95 if floors > 1 else 2.72)
    p += tank('tk', 2.95, D_ - 1.0, H + .08)
    if kw: p += solar(kw, H + .1)
    k = Kit(p); k.roof = H + .1; return k
def tree(n, x, y, h=3.2, g='#5aa84f'):
    p = [(n + 't', 'rod', '#8a6242', (x, y, 0), (0, 0, 0), (.13, .13, h * .55))]
    for i, (a, b, c, r) in enumerate(((0, 0, .75, .34), (-.24, .05, .60, .25), (.25, -.05, .62, .26), (.04, -.12, .95, .22))): p.append((f'{n}l{i}', 'ball', g if i % 2 else '#6bbb5e', (x + a * h, y + b * h, c * h), (0, 0, 0), (r * h, r * h, r * h * .9)))
    return p
def cloud(n, x, y, z, s=1): return [(f'{n}{i}', 'ball', '#ffffff', (x + a * s, y, z + b * s), (0, 0, 0), (r * s, r * s * .6, r * s * .75)) for i, (a, b, r) in enumerate(((-1.5, 0, .9), (0, .3, 1.3), (1.5, 0, 1)))]
def pole(n, x, y, h=5): return [(n + 'p', 'rod', '#8c8478', (x, y, 0), (0, 0, 0), (.09, .09, h)), B(n + 'a', '#8c8478', x, y, h - .4, 1.3, .1, .1), *[(f'{n}i{i}', 'ball', '#ffffff', (x - .5 + .5 * i, y, h - .28), (0, 0, 0), .07) for i in range(3)]]

NB = ('#f7b7a3', '#cfe3b4', '#b9d7ee', '#f6d58a', '#d8c5ea', '#f3c9b0')
def skyline(ox, y=16, seed=0, n=9, ground='#a9cf7a'):
    """Neighbouring buildings, trees and clouds behind a set."""
    static(f'gr{ox}', 'cube', ground, (ox, 40, -.5), sc=(160, 160, 1), shadow=False)
    for i in range(n):
        x = ox + (i - (n - 1) / 2) * 7.2 + (i * 37 + seed) % 5 * .5; yy = y + (i * 23 + seed) % 4 * 3.5; h = 3.4 + (i * 31 + seed) % 5 * .95; w = 5.6; c = NB[(i + seed) % 6]; k = [B('b', c, x, yy, h / 2, w, 5, h), B('p', '#ffffff', x, yy, h + .1, w + .25, 5.25, .28), *tank('t', x + 1.5 - i % 3, yy - 1, h + .2)]
        for f in range(int(h // 2.4)):
            for j in range(3): k.append(B(f'w{f}{j}', '#7fa7c0', x - 1.7 + 1.7 * j, yy - 2.52, 1.5 + 2.3 * f, .9, .08, 1.0))
        if i % 3 == 1: k += [('dt', 'rod', '#8794a3', (x - 1.8, yy - 1, h + .2), (0, 0, 0), (.03, .03, 1.2)), ('dd', 'dome', '#dfe5ec', (x - 1.8, yy - 1.1, h + 1.2), (1.1, .4, 0), (.4, .4, .14))]
        Kit(k).fix(f'nb{ox}.{i}', shadow=False)
    for i in range(6): Kit(tree('t', ox - 17 + 6.6 * i, y - 4.2 + i % 2, 2.6 + i % 3 * .4)).fix(f'tr{ox}.{i}', shadow=False)
    for i, (x, z, s) in enumerate(((-15, 15, 1.3), (2, 18, 1.5), (17, 14.5, 1.2))): Kit(cloud('c', ox + x, y + 26, z, s)).fix(f'cl{ox}.{i}', shadow=False)

def street(ox):
    """Raju's home with a yard, wall, gate and road."""
    skyline(ox, 17, 2); k = home(None, floors=2); k.fix(f'hm{ox}', (ox, 0, 0)); box = lambda n, c, x, y, z, a, b, h: static(f'st{ox}.{n}', 'cube', c, (ox + x, y, z), sc=(a, b, h))
    box('yard', '#d8c8ae', 0, -2.6, .01, 13, 5.4, .05); box('road', '#8d929b', 0, -9.6, .0, 90, 7, .05); box('kerb', '#d9d4c8', 0, -5.95, .06, 90, .35, .16)
    for i in range(9): box(f'dash{i}', '#ffffff', -20 + 5 * i, -9.6, .032, 1.8, .14, .01)
    for i, (x, w) in enumerate(((-5.4, 2.2), (4.3, 4.4))): box(f'cw{i}', CREAM, x, -5.4, .55, w, .2, 1.1); box(f'cc{i}', TERRA, x, -5.4, 1.13, w + .1, .3, .08)
    for i, x in enumerate((-4.3, 2.1)): box(f'gp{i}', CREAM, x, -5.4, .8, .36, .36, 1.6); static(f'st{ox}.gb{i}', 'ball', TERRA, (ox + x, -5.4, 1.72), sc=.2 * np.ones(3))
    for i in range(3): static(f'st{ox}.pot{i}', 'rod', '#c9572f', (ox + 1.0 + i * 1.0, -.7, .03), sc=(.2, .2, .32)); static(f'st{ox}.pl{i}', 'ball', '#4ea64b', (ox + 1.0 + i, -.7, .55), sc=(.27, .27, .32))
    Kit(tree('t', -5.6, -2.2, 3.6)).fix(f'st{ox}.tree', (ox, 0, 0)); Kit(pole('p', 6.6, -6.4, 6)).fix(f'st{ox}.pole', (ox, 0, 0))
    for i in range(3): line(f'st{ox}.wire{i}', (ox + 6.1 + .5 * i, -6.4, 5.7), (ox - 34 + .5 * i, -6.4, 6.6), .018, '#3a4050', False, True)
    return k.roof
def plaza(ox, ground='#f2d9a8', seed=0):
    """An open square: a round stage with the city behind it."""
    skyline(ox, 19, seed); static(f'pz{ox}', 'rod', ground, (ox, 0, -.02), sc=(9, 6.5, .04), shadow=True); static(f'pr{ox}', 'rod', '#e0b873', (ox, 0, -.03), sc=(9.35, 6.85, .035), shadow=True)
def studio(ox, wall='#b9dbf0', floor='#d6e2ea'):
    static(f'sd{ox}.w', 'cube', wall, (ox, 7, 6), sc=(60, .2, 24), shadow=False); static(f'sd{ox}.f', 'cube', floor, (ox, -3, -.05), sc=(60, 26, .1))
def room(ox):
    b = lambda n, c, x, y, z, a, d, h, s=True: static(f'rm{ox}.{n}', 'cube', c, (ox + x, y, z), sc=(a, d, h), shadow=s)
    b('w', '#ffe9c9', 0, 1.2, 3, 26, .2, 8, False); b('f', '#c58b55', 0, -4, -.05, 26, 11, .1); b('sk', '#ffffff', 0, 1.06, .1, 26, .08, .2)
    for i in range(9): b(f'fl{i}', '#b67d49', -12 + 3 * i, -4, .002, .03, 11, .004, False)
    b('wn', '#ffffff', -3.9, 1.08, 1.95, 1.7, .08, 1.5); b('wg', '#a9dcf5', -3.9, 1.03, 1.95, 1.5, .06, 1.3); b('wm', '#ffffff', -3.9, .99, 1.95, .06, .06, 1.3); b('wc', '#e8794a', -4.95, .95, 1.9, .5, .08, 1.9); b('wd', '#e8794a', -2.85, .95, 1.9, .5, .08, 1.9); b('wr', '#8a6242', -3.9, .92, 2.9, 2.8, .06, .06)
    b('rug', '#5aa0b8', -.3, -1.3, .01, 4.6, 2.2, .02)

# ---------- props ----------
def bill(n, loc, q, s=1, amount=3240, col=RED):
    """An electricity bill, .62 x .84 m at s=1, facing +z of q."""
    q = quat(q); loc = V(loc); f = lambda x, y, d=.012: loc + q @ V((x * s, y * s, d * s)); put(n + 'p', 'cube', '#ffffff', loc, q, (.62 * s, .84 * s, .012 * s)); put(n + 'h', 'cube', BLU, f(0, .345), q, (.62 * s, .15 * s, .012 * s)); text3(n, 'बिजली बिल', WHT, f(0, .345, .022), q, .085 * s)
    for i, (y, w) in enumerate(((.20, .46), (.14, .36), (-.22, .46), (-.28, .40), (-.34, .30))): put(f'{n}l{i}', 'cube', '#c7d0dc', f(-.23 + w / 2, y), q, (w * s, .026 * s, .008 * s), False)
    text3(n, inr(amount), col, f(0, -.04, .02), q, .165 * s)
def wallet(n, loc, q=(0, 0, 0), s=1, notes=True):
    Kit([B('a', '#7a4a2a', 0, 0, 0, .30, .07, .20), B('f', '#935c36', 0, -.04, .035, .305, .02, .13), ('b', 'ball', YEL, (.09, -.055, .0), (0, 0, 0), .018)] + ([B('n', '#5fbf86', -.02, .0, .10, .24, .02, .09), B('m', '#9b7bd1', .02, .02, .115, .22, .02, .09)] if notes else [])).put(n, loc, quat(q), s)
def coin(n, loc, q=(PI / 2, 0, 0), s=.12):
    q = quat(q); put(n, 'rod', '#ffb400', loc, q, (s, s, s * .28)); put(n + 'i', 'rod', YEL, V(loc) + q @ V((0, 0, s * .06)), q, (s * .8, s * .8, s * .26), False); text3(n, '₹', '#a86b00', V(loc) + q @ V((0, 0, s * .34)), q, s * 1.05)
def clock(n, loc, h, m, s=1):
    loc = V(loc); put(n + 'r', 'rod', INK, loc, SOUTH, (.46 * s, .46 * s, .05)); put(n + 'f', 'rod', '#ffffff', loc + V((0, -.02, 0)), SOUTH, (.41 * s, .41 * s, .05), False)
    for i in range(12): a = i * PI / 6; put(f'{n}t{i}', 'cube', INK, loc + V((math.sin(a) * .35 * s, -.075, math.cos(a) * .35 * s)), (0, a, 0), (.022, .01, .07 if i % 3 == 0 else .035), False)
    for k, a, l, w in (('h', (h + m / 60) * PI / 6, .20, .035), ('m', m * PI / 30, .31, .022)): put(n + k, 'cube', RED if k == 'm' else INK, loc + V((math.sin(a) * l / 2 * s, -.09 - .01 * (k == 'm'), math.cos(a) * l / 2 * s)), (0, a, 0), (w, .012, l * s), False)
    put(n + 'c', 'ball', INK, loc + V((0, -.1, 0)), sc=.028)
def meter(n, loc, reading, s=1, blink=True, name='बिजली मीटर', unit='यूनिट (kWh)'):
    loc = V(loc); f = lambda x, z, d: loc + V((x * s, -d * s, z * s)); put(n + 'b', 'cube', '#eef2f6', loc, sc=(.66 * s, .16 * s, .86 * s)); put(n + 'e', 'cube', '#7b8797', loc + V((0, .02, 0)), sc=(.72 * s, .14 * s, .92 * s)); put(n + 'l', 'cube', '#16302a', f(0, .17, .085), sc=(.54 * s, .02, .26 * s), shadow=False)
    text3(n, reading, '#7dffb0', f(0, .17, .10), size=.125 * s); text3(n + 'u', unit, INK, f(0, -.05, .09), size=.055 * s) if unit else 0; text3(n + 'n', name, '#5b6678', f(0, -.29 if unit else -.10, .09), size=(.055 if unit else .095) * s)
    if blink: put(n + 'd', 'ball', RED, f(-.2, -.17, .085), sc=.03 * s, shadow=False)
def sunball(n, loc, r, t, col=YEL):
    put(n, 'ball', col, loc, sc=r, shadow=False); q = R.cam_mat.to_quaternion()
    for i in range(10): a = i * PI / 5 + t * .3; put(f'{n}r{i}', 'cone', col, V(loc) + q @ V((math.cos(a), math.sin(a), 0)) * r * 1.3, q @ Quaternion((0, 0, 1), a) @ Quaternion((0, 1, 0), PI / 2), (r * .16, r * .16, r * .55), False)
def skysun(t, hx, hy, s=.5, d=13):
    k = R.K * d; sunball('sun', R.cam_mat @ V((hx * k, hy * k, -d)), s * d / 25, t)
def bulb(n, loc, s, on=1):
    if s < .01: return
    loc = V(loc); put(n + 'g', 'ball', YEL if on else '#dfe5ec', loc, sc=(.17 * s, .17 * s, .19 * s), shadow=False); put(n + 'b', 'rod', '#8794a3', loc + V((0, 0, -.27 * s)), sc=(.08 * s, .08 * s, .12 * s), shadow=False); q = R.cam_mat.to_quaternion()
    if on:
        for i in range(8): a = i * PI / 4; put(f'{n}r{i}', 'cube', YEL, loc + q @ V((math.cos(a), math.sin(a), 0)) * .31 * s, q @ Quaternion((0, 0, 1), a), (.10 * s, .025 * s, .02), False)
def flow(n, pts, t, col, rate=1., gap=.55, r=.06, a=0, b=1):
    """Dots that travel along a line, with an arrow head shape in the direction of travel."""
    pts = [V(p) for p in pts]; L = [(q - p).length for p, q in zip(pts, pts[1:])]; tot = sum(L); m = int(tot / gap)
    for i in range(m + 1):
        d = ((i + t * rate / gap) % (m + 1)) * gap; u = d / tot
        if d >= tot or not a <= u <= b: continue
        for p, q, l in zip(pts, pts[1:], L):
            if d <= l: put(f'{n}{i}', 'cone', col, p.lerp(q, d / l), V((0, 0, 1)).rotation_difference(q - p), (r, r, r * 2.6), False); break
            d -= l
def cables(n, pts, r, col): path(n, pts, r, col)
def puff(n, loc, t, t0, s=1):
    u = (t - t0) / .6
    if 0 < u < 1:
        for i in range(7): a = i * 2 * PI / 7; put(f'{n}{i}', 'ball', '#f1e4cc', V(loc) + V((math.cos(a) * (1.0 + u * .7), math.sin(a) * (.7 + .4 * u), .12 + .25 * u)) * s, sc=.26 * s * math.sin(PI * u) + .001, shadow=False)
def confetti(n, loc, t, t0, m=46, w=2.6):
    u = t - t0
    if 0 < u < 3.2:
        for i in range(m): h = lambda k: math.sin(i * 12.9898 + k * 78.233) * 43758.5453 % 1; vx, vz = (h(1) - .5) * w, 3.0 + h(2) * 2.2; put(f'{n}{i}', 'cube', (YEL, GRN, BLU, '#ff7a1a', '#e85d9e')[i % 5], V(loc) + V((vx * min(u, 1.4) * 1.3, (h(3) - .5) * 1.2, vz * u - 2.6 * u * u)), (u * 5 * h(4), u * 4 * h(5), i), (.07, .012, .045), False)
