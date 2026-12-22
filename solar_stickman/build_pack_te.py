# SPDX-License-Identifier: GPL-3.0-or-later
"""python build_pack_te.py OUT.blend [SCENES]   - 16:9 Telugu video: Chitti the cell becomes part of an EV battery pack.
In a scene, t is seconds since its narration began and P[i] is when caption i starts."""
from factory import *
from pack_te_script import S
from build_cell_te import drop
X = lambda k: 100 * k
def cam(k, x=0, y=-11.5, z=2.9, tz=1.45, tx=0, ty=0): camera((X(k) + x, y, z), (X(k) + tx, ty, tz))
def on(t, a, b=1e9): return a <= t < b
def hop(t, h=.2, w=7): return abs(sin(t * w)) * h
def who(c): return NOW['who'] == c
UP = dict(lh=(-.35, 0, .5), rh=(.35, 0, .5)); LA, RA = (-.52, -.05, .85), (.52, -.05, .85)
PINK, PUR, PASTE, TEAL = '#ff6fa3', '#8b5fd0', '#f4a6c0', '#26b99a'; COLS = (BLU, GRN, ORG, PUR, TEAL, '#e2559b')
def chitti(p, s, t, **k): k.setdefault('mood', 'talk' if who('C') else 'happy'); return cell('cel', p, s, t, **k)
def mini(n, p, s, t, col=BLU, mood=1, sc=(1, 1), tilt=0):
    p = V(p); a, b = sc; q = Euler((0, tilt, 0)).to_quaternion(); at = lambda x, y, z: p + q @ V((x * a * s, y * s, z * b * s))
    put(n + 'b', 'cube', col, at(0, 0, .4), q, (.62 * a * s, .26 * s, .8 * b * s)); put(n + 'l', 'cube', ALU, at(0, 0, .82), q, (.64 * a * s, .28 * s, .06 * s))
    for i, sg in enumerate((-1, 1)): put(f'{n}e{i}', 'ball', WHT, at(sg * .13, -.13, .54), q, (.09 * s, .04 * s, .1 * s), False); put(f'{n}p{i}', 'ball', INK, at(sg * .13, -.17, .54), q, (.045 * s, .02 * s, .055 * s), False); put(f'{n}t{i}', 'cube', (RED, INK)[i], at(sg * .18, 0, .9), q, (.15 * s, .13 * s, .1 * s))
    if mood is not None: put(n + 'm', 'smile', INK, at(0, -.14, .36 if mood else .27), q @ Quaternion((0, 1, 0), 0 if mood else PI), (.1 * s, .2 * s, .1 * s), False)
def mod(n, p, s=1, col=BLU, face=False):
    p = V(p); at = lambda x, y, z: p + V((x, y, z)) * s; f = lambda *v: tuple(a * s for a in v)
    put(n + 'b', 'cube', col, at(0, 0, .28), sc=f(.86, .94, .56)); put(n + 'l', 'cube', ALU, at(0, 0, .58), sc=f(.88, .96, .05))
    for i, sg in enumerate((-1, 1)): put(f'{n}t{i}', 'cube', (RED, INK)[i], at(sg * .3, 0, .64), sc=f(.14, .2, .09))
    if face: [(put(f'{n}e{i}', 'ball', WHT, at(sg * .14, -.47, .34), sc=f(.09, .03, .1), shadow=False), put(f'{n}p{i}', 'ball', INK, at(sg * .14, -.5, .34), sc=f(.045, .02, .055), shadow=False)) for i, sg in enumerate((-1, 1))]
CX = [-2.4 + .96 * i for i in range(6)]; RY = [-1.06, 0, 1.06]
def tray(n, c, s=1, t=0, cool=0, plate=1):
    c = V(c); at = lambda x, y, z: c + V((x, y, z)) * s; f = lambda *v: tuple(a * s for a in v)
    put(n + 'b', 'cube', DARK, at(0, 0, .07), sc=f(6.3, 3.7, .14))
    for i, (x, y, a, b) in enumerate(((0, -1.8, 6.3, .12), (0, 1.8, 6.3, .12), (-3.1, 0, .12, 3.7), (3.1, 0, .12, 3.7))): put(f'{n}r{i}', 'cube', STEEL, at(x, y, .42), sc=f(a, b, .62))
    if plate:
        put(n + 'p', 'cube', ALU, at(0, 0, .18), sc=f(5.95 * plate, 3.35 * plate, .06))
        if cool:
            for r in range(6):
                y = -1.4 + .56 * r; put(f'{n}h{r}', 'cube', '#3aa9e6', at(0, y, .215), sc=f(5.7 * cool, .2, .03), shadow=False)
                for j in range(5): u = (t * .35 + j / 5) % 1; u = u if r % 2 else 1 - u; cool > .9 and put(f'{n}w{r}{j}', 'cube', '#c9efff', at(-2.75 + 5.5 * u, y, .235), sc=f(.35, .1, .02), shadow=False)
    return at
def robot(n, base, tip, col=ORG, L=(3.1, 3.0)):
    b, tip = V(base), V(tip); sh = b + V((0, 0, 1.0)); w = tip + V((0, 0, .55)); e, w = R.ik(sh, w, *L, (0, 0, 1))
    put(n + 'b', 'rod', DARK, b, sc=(.55, .55, .3)); put(n + 'c', 'rod', col, b, sc=(.38, .38, 1.0)); line(n + 'u', sh, e, .2, col); line(n + 'f', e, w, .15, col); line(n + 'g', w, tip, .1, DARK); put(n + 'h', 'cube', DARK, tip, sc=(.9, .3, .1))
    for i, (q, r) in enumerate(((sh, .3), (e, .25), (w, .18))): put(f'{n}j{i}', 'ball', DARK, q, sc=r)
def bull(n, p, s, t, col, tired=0, walk=0):
    p = V(p); at = lambda x, y, z: p + V((x, y, z)) * s; f = lambda *v: tuple(a * s for a in v); h = .75 - .45 * tired; INKS = '#3a2f2a'
    put(n + 'b', 'ball', col, at(0, 0, h + .1), sc=f(.72, .34, .4)); put(n + 'u', 'ball', col, at(.35, 0, h + .42), sc=f(.24, .2, .22)); hd = (.95, 0, h + .38 - .35 * tired); put(n + 'h', 'ball', col, at(*hd), sc=f(.24, .2, .22)); put(n + 'n', 'ball', '#f3c9b0', at(hd[0] + .19, 0, hd[2] - .07), sc=f(.13, .14, .11))
    for i, sg in enumerate((-1, 1)):
        put(f'{n}o{i}', 'cone', '#f5efe0', at(hd[0] - .05, sg * .13, hd[2] + .15), (sg * -.4, .15, 0), f(.06, .06, .36)); put(f'{n}y{i}', 'ball', INK, at(hd[0] + .1, sg * .165, hd[2] + .07), sc=f(.035, .025, .04 if not tired else .012))
        for j, x in enumerate((-.42, .42)): a = .22 * sin(walk + PI * ((i + j) % 2)) * (1 - tired); line(f'{n}g{i}{j}', at(x, sg * .16, h - .1), at(x + a + .3 * tired, sg * .18, .03), .06 * s, INKS if tired else col)
    line(n + 't', at(-.7, 0, h + .25), at(-.92, 0, h - .3), .03 * s, INKS)
    if tired: put(n + 'to', 'ball', '#ff7a8a', at(hd[0] + .28, 0, hd[2] - .17), sc=f(.05, .05, .09))
def garland(n, pts, r=.09):
    pts = [V(p) for p in pts]
    for i in range(len(pts) - 1):
        for j in range(5): put(f'{n}{i}{j}', 'ball', (ORG, YEL)[(i * 5 + j) % 2], pts[i].lerp(pts[i + 1], j / 5), sc=r)
def subs(t, a, press, x=0, y=.55, out=1e9, bell=True):
    """Channel card, subscribe button and a click at `press`."""
    s = pop(t, a, out)
    if not s: return
    k = 1 - .1 * ss(t, press, press + .1) * (1 - ss(t, press + .15, press + .3)); hud('ch', ('card', 1.35, .27, .07), WHT, x, y, s, layer=6); hud('chi', ('card', .23, .165, .05), RED, x - .52 * s, y, s, layer=7); hud('cht', 'tri', WHT, x - .516 * s, y, .075 * s, layer=8); hudtext('chn', 'InfoCapsule4U', x + .13 * s, y, .122, INK, s, layer=7)
    done = t > press + .12; b = pop(t, a + .25, out) * k * (1 + .03 * sin(t * 6)); label('sbt' + ('d' if done else ''), 'సబ్‌స్క్రైబ్ చేసేశా!' if done else 'సబ్‌స్క్రైబ్ చేయండి', x, y - .32, .13, WHT, GRN if done else RED, b, layer=6)
    c = ss(t, press - .8, press)
    if on(t, press - .8, press + .9): hud('cur0', 'arrow', WHT, x + mix(.8, .2, c), y + mix(-.8, -.34, c), .17 * k, layer=12); hud('cur1', 'arrow', INK, x + mix(.8, .2, c) - .01, y + mix(-.8, -.34, c) + .016, .2 * k, layer=11)
    confetti(t, press + .1, x, y - .1, layer=5, n=34, spread=1.0)

def outdoors(k, building=True):
    x = X(k); box(f'd{k}g', '#8fce6e', x, 20, -.06, 100, 70, .1, shadow=False); box(f'd{k}r', '#5d6673', x, -1.2, -.03, 100, 4.6, .1, shadow=False)
    for i in range(16): box(f'd{k}d{i}', WHT, x - 16 + 2 * i, -1.2, .03, 1, .1, .02, shadow=False)
    for i, (a, b, c) in enumerate(((-16, 5, '#7cc062'), (-4, 7, '#86c96a'), (9, 5, '#7cc062'), (20, 6, '#86c96a'))): static(f'd{k}h{i}', 'ball', c, (x + a, 32, -1), sc=(10, 5, b), shadow=False)
    if building:
        box(f'd{k}f', '#e9eef3', x + 5, 9, 2, 10, 3, 4, shadow=False); box(f'd{k}b', '#5fa8d3', x + 5, 8.9, 3.6, 10.1, 3, .8, shadow=False)
        for i in range(4): static(f'd{k}v{i}', ('prism', ((0, 0), (2.5, 0), (2.5, 1.2)), 3), '#c9d4de', (x + 2.5 * i, 9, 4), shadow=False)
def build():
    pal = (('#fbe3c4', '#ef8f5a'), ('#d3e4f0', '#5fa8d3'), ('#dcebd6', '#6dba8a'), ('#e6dcf2', '#9a7fd0'))
    for k in (0, 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14): hall(X(k), *(('#4a3440', '#b13b3b') if k == 10 else pal[k % 4]))
    box('j7f', '#31407a', X(7), 6, 2, 46, .2, 16, shadow=False); box('j7g', '#27345f', X(7), -2, -.05, 46, 18, .1, shadow=False)
    outdoors(15); outdoors(17, False); box('z0', '#c98d52', X(0), 0, .35, 1.7, 1.2, .7); box('z0b', '#a9693a', X(0), -.61, .35, 1.72, .03, .12)
    # 2 three stands and the block of flats
    x = X(2)
    for i in range(3): box(f'sd{i}', (YEL, TEAL, PINK)[i], x - 4 + 4 * i, 1.0, .3, 2.6, 1.6, .6)
    # 3 conveyor and scanner
    for k in (3,): x = X(k); box('cv', DARK, x, 0, .55, 14, 1.0, .14); [box(f'cvl{i}', DARK, x - 6 + 3 * i, 0, .25, .14, .8, .5) for i in range(5)]; [box(f'sc{i}', BLU, x + sg * .75, 0, 1.55, .2, 1.1, 2.0) for i, sg in enumerate((-1, 1))]; box('sct', BLU, x, 0, 2.65, 1.7, 1.1, .3)
    # 4, 5 benches
    for k in (4, 5): x = X(k); box(f'bn{k}', ALU, x, 0, .8, 8.6, 1.7, .12); [box(f'bl{k}{i}', DARK, x + a, b, .38, .12, .12, .76) for i, (a, b) in enumerate(((-4, -.6), (4, -.6), (-4, .6), (4, .6)))]
    # 6 classroom
    x = X(6); box('bb', '#7a4f2d', x, 4.2, 3.6, 7.4, .12, 2.9, shadow=False); box('bb2', '#1f5a44', x, 4.1, 3.6, 7.1, .1, 2.6, shadow=False); box('dais', '#a9693a', x, 2.6, .2, 7.4, 1.8, .4)
    for i in range(5): box(f'dk{i}', WOODC, x - 3.3 + 1.9 * i, -.7, .62, 1.3, .7, .08); box(f'dl{i}', '#8a5a3b', x - 3.3 + 1.9 * i, -.6, .3, 1.1, .1, .6)
    for k in (8, 9, 10, 11, 12): x = X(k); box(f'tb{k}', '#5b6678', x, 0, .28, 6.9, 4.1, .56); box(f'tc{k}', YEL, x, -2.06, .45, 6.9, .02, .12)
    # 13 car lift
    x = X(13); [box(f'lf{i}', BLU, x + sg * 3.0, .9, 2.2, .35, .5, 4.4) for i, sg in enumerate((-1, 1))]
WOODC = '#c98d52'

def s1(t, D, P):
    x = X(0); far = ss(t, P[5] - .1, P[5] + .8); cam(0, 0, mix(-7.6, -12.5, far) - 2.4 * ss(t, P[3] - .4, P[3]) * (1 - ss(t, P[4], P[4] + .4)) + .5 * ss(t, 0, P[4]) * (1 - far), mix(2.1, 5.2, far), mix(1.75, 1.7, far))
    zoom = on(t, P[3] - .05, P[4] + .1); a = (t - P[3]) * 4.4
    if zoom: c = V((x + 1.7 * sin(a), -1.3 + .5 * cos(a), .0)); car('toy', c, t, .5, RED, go=t * 6); chitti(c + V((-.05, 0, .74)), .95, t, la=LA, ra=RA, tilt=.15 * sin(t * 12)); label('zm', 'జూమ్!', .9, .4, .16, INK, YEL, pop(t, P[3]), rot=.1)
    else:
        sh = on(t, P[6] - .1, P[7]); chitti((x, -.25, .7 + hop(t, .15) * who('C')), 1.35, t, mood='o' if sh else None or ('talk' if who('C') else 'happy'), la=LA if t < P[1] or sh or t > P[7] else None, ra=(.52, -.05, .7 + .15 * sin(t * 12)) if t < P[1] or sh or t > P[7] else None, look=.9 if on(t, P[4], P[5]) else 0)
    if on(t, P[2], P[3]):
        s = pop(t, P[2]); [hud(f'th{i}', ('card', 2, 2, 1), WHT, .28 + .12 * i, .28 + .1 * i, (.03 + .02 * i) * s, layer=3) for i in range(2)]; hud('thc', ('card', .95, .5, .25), WHT, .95, .6, s, layer=3); hud('tq', ('card', .5, .13, .06), TEAL, .95, .57, s, layer=4); hud('tq2', ('card', .28, .12, .05), TEAL, .93, .66, s, layer=4); [hud(f'tw{i}', ('card', 2, 2, 1), INK, .95 + sg * .15, .51, .05 * s, layer=5) for i, sg in enumerate((-1, 1))]
    if t > P[4] - .5: rj(t, (x + mix(6, 2.3, ss(t, P[4] - .5, P[4] + .2)), -1.0, 0), walk=t * 9 if t < P[4] + .2 else None, yaw=-1.2 if t < P[4] + .2 else -.5 * (t < P[5]), lh=(-.45, .1, .2 + .08 * sin(t * 6)) if t > P[4] + .2 else None, rh=(.4, .1, .45) if t > P[7] else None)
    if t > P[5] - .1:
        for i in range(48):
            r, q = divmod(i, 12); b = P[5] + .025 * i; s = pop(t, b)
            if s: mini(f'cr{i}', (x - 5.8 + 1.05 * q + .5 * (r % 2), .9 + .95 * r, .55 * r + hop(t + i * .37, .12, 5)), s * .95, t, COLS[(i * 5) % 6])
    label('hn', 'చిట్టి', -.95, .3, .13, INK, YEL, pop(t, .2, P[2] - .1), rot=.06); label('hu', 'వందల సెల్స్!', 0, .78, .15, WHT, RED, pop(t, P[5] + .5, P[7] - .1), rot=-.03)
    label('tt', 'EV బ్యాటరీ ప్యాక్', 0, .82, .15, INK, YEL, pop(t, P[7]), layer=5); label('tt2', 'ఎలా తయారవుతుంది?', 0, .50, .11, WHT, INK, pop(t, P[8] - .1), layer=4)

def s2(t, D, P):
    x = X(1); cam(1, .2 * sin(t * .4), -11.0, 2.7, 1.9); ask = t > P[3] - .05
    a, b = screen((x, 4.3, 5.2)); label('sgn', 'బ్యాటరీ ప్యాక్ ఫ్యాక్టరీ', a, b, .15, YEL, INK, pop(t, -1, P[3] - .1), layer=-6)
    rj(t, (x - 1.7, -2.6, 0), rh=(.45, .1, .3 + .08 * sin(t * 6)) if t < P[1] or ask else (.5, .1, .0) if t < P[2] else None, lh=(-.4, .1, .4) if ask else None, yaw=0 if t < P[1] or ask else .4)
    w = ss(t, P[1] - .6, P[1] + .4); st(t, (x + mix(6.5, 1.7, w), -2.6, 0), walk=t * 9 if 0 < w < 1 else None, yaw=-1.2 if w < 1 else 0, rh=(.4, .1, .45 + .1 * sin(t * 14)) if on(t, P[1] + .4, P[2] + .8) else None, lh=(-.18, .2, .55) if on(t, P[2] + .8, P[3]) else None)
    label('nr', 'రాజు', -.72, .30, .1, INK, YEL, pop(t, .15, P[3] - .1)); label('ns', 'సీత', .68, .30, .1, WHT, PINK, pop(t, P[1] + .4, P[3] - .1))
    for i in range(5): label(f'q{i}', '?' + ' ' * i, .78 + .42 * cos(i * 1.3 + 1), .30 + .26 * abs(sin(i * 1.7 + 1)), .13 + .02 * (i % 3), INK, (YEL, TEAL, ORG)[i % 3], pop(t, P[2] + .6 + .15 * i, P[3] - .1), rot=.2 * sin(t * 5 + i))
    subs(t, P[3] + .9, P[4] + 1.3, 0, .62)
    if ask: s = pop(t, P[3] + .3); s and chitti((x, -3.0, hop(t, .22) if t > P[5] - .1 else 0), 1.15 * s, t, la=(-.12, -.3, .5 + .05 * sin(t * 14)), ra=(.12, -.3, .5 + .05 * sin(t * 14)))

def s3(t, D, P):
    x = X(2); bd = ss(t, P[4] - .15, P[4] + .3); cam(2, 0, -12.2, 3.6, 1.75)
    k = pop(t, P[1]); z = .6
    if k: cell('cel', (x - 4, .9, z + hop(t, .06, 4)), 1.5 * k, t, la=(-.5, -.05, .7), ra=(.5, -.05, .7))
    k = pop(t, P[2])
    if k:
        [mini(f'fm{i}', (x - .72 + .48 * i, .7 + .1 * (i % 2), z + .08 + hop(t + i * .4, .05, 5)), (1.0, 1.15, .75, .62)[i] * k * .95, t, COLS[i]) for i in range(4)]
        put('fb', 'cube', DARK, (x, .85, z + .05), sc=(2.3 * k, 1.1, .1)); [put(f'fs{i}', 'cube', DARK, (x + sg * 1.12, .85, z + .55 * k), sc=(.08, 1.1, 1.1 * k)) for i, sg in enumerate((-1, 1))]; put('fr', ('prism', ((-1.4, 0), (1.4, 0), (0, .75)), 1.2), RED, (x, .95, z + 1.15 * k), sc=k)
    k = pop(t, P[3])
    if k:
        put('ap', 'cube', '#ffe2b8', (x + 4, 1.1, z + 1.6 * k), sc=(2.3 * k, 1.1, 3.2 * k)); put('apr', 'cube', RED, (x + 4, 1.1, z + 3.25 * k), sc=(2.5 * k, 1.3, .14))
        for i in range(9): r, q = divmod(i, 3); c = V((x + 4 + (.72 * (q - 1)) * k, .53, z + (.55 + 1.0 * r) * k)); put(f'aw{i}', 'cube', '#7fc4e8', c, sc=(.58 * k, .04, .72 * k)); mini(f'am{i}', c + V((0, -.02, -.34 * k)), .62 * k, t + i, COLS[(i * 2) % 6], mood=1)
    for i, (s_, p, c) in enumerate((('సెల్ = మనిషి', 1, YEL), ('మాడ్యూల్ = ఫ్యామిలీ', 2, TEAL), ('ప్యాక్ = అపార్ట్‌మెంట్', 3, PINK))): label(f'cl{i}', s_, (-1.12, 0, 1.12)[i], .74, .085, INK if i == 0 else WHT, c if i != 1 else '#14806b', pop(t, P[p] + .2, P[4] - .2))
    if t < P[4] + .3: rj(t, (x - 1.65, -2.2, 0), rh=(.45, .15, .3 + .08 * sin(t * 6)) if who('R') else None, yaw=.2); st(t, (x + 1.65, -2.2, 0), lh=(-.4, .15, .35 + .1 * sin(t * 7)) if who('M') else (-.18, .2, .5), yaw=-.2)
    if bd:
        y = mix(-2.3, .02, bd); hud('bdf', ('card', 3.1, 1.72, .08), '#7a4f2d', 0, y, layer=3); hud('bdb', ('card', 3.0, 1.62, .06), '#fff8e6', 0, y, layer=4); n12 = cl((t - P[4] - .5) / 2.6) * 12; n18 = 1 + 17 * cl((t - P[5]) / 1.5)
        for m in range(18):
            r, q = divmod(m, 6); s = 1 if m == 0 else cl(n18 - m)
            if m >= n18 or not s: continue
            cx, cy = -1.05 + .42 * q, y + .27 - .30 * r; hud(f'mb{m}', ('card', .37, .25, .03), DARK, cx, cy, s, layer=5)
            for i in range(12): i < n12 and hud(f'mc{m}.{i}', ('card', .044, .08, .008), COLS[(m * 5) % 6], cx - .14 + .056 * (i % 6), cy + .05 - .1 * (i // 6), s, layer=6)
        label('b12', '12 సెల్స్', -.95, y + .60, .11, WHT, BLU, pop(t, P[4] + 1.9), layer=7); label('b18', '× 18 మాడ్యూల్స్', .0, y + .60, .11, WHT, ORG, pop(t, P[5] + .3), layer=7); label('b216', '= 216 సెల్స్!', 1.0, y + .60, .11, INK, YEL, pop(t, P[6] + .3) * (1 + .04 * sin(t * 8)), layer=7); hudtext('src', 'Peugeot e-208  •  batterydesign.net', 0, y - .70, .045, '#5b6678', layer=5); confetti(t, P[6] + .5, .95, .5)

def s4(t, D, P):
    if on(t, P[4] - .1, P[6] - .05):
        x = X(17); tr = ss(t, P[5] - .1, P[5] + .5); w = min(t, P[5]) - P[4]; dx = -1.5 + .8 * w; cam(17, 0, -10.5, 2.6, 1.3)
        for i, (y, c) in enumerate(((-1.0, '#f4efe6'), (-2.1, '#b9774c'))): bull(f'bu{i}', (x + dx + 1.9, y, 0), 1.15, t, c, tired=tr if i else 0, walk=w * 9)
        put('yk', 'rod', WOODC, (x + dx + 2.3, -.6, 1.55 - .1 * tr), (PI / 2, 0, 0), (.06, .06, 1.9)); line('shf', (x + dx + 2.3, -1.55, 1.5 - .1 * tr), (x + dx - .6, -1.55, .95), .06, WOODC); put('crb', 'cube', WOODC, (x + dx - 1.4, -1.55, 1.05), sc=(2.2, 1.3, .14)); [put(f'crs{i}', 'cube', '#a9693a', (x + dx - 1.4, -1.55 + sg * .6, 1.35), sc=(2.2, .08, .5)) for i, sg in enumerate((-1, 1))]
        for i, y in enumerate((-2.35, -.75)):
            c = V((x + dx - 1.4, y, .75)); put(f'cw{i}', 'rod', '#6b4226', c + V((0, .05, 0)), (PI / 2, 0, 0), (.75, .75, .1)); put(f'cwi{i}', 'rod', '#e6c79c', c + V((0, -.02, 0)), (PI / 2, 0, 0), (.62, .62, .06)); [put(f'cs{i}{j}', 'cube', '#6b4226', c + V((0, -.1, 0)), (0, w * 1.1 + j * PI / 4, 0), (1.3, .04, .08)) for j in range(4)]
        rj(t, (x + dx - 1.6, -1.7, 1.12), sit=1, rh=(.4, .3, .1 + .1 * sin(t * 9)), mouth='o' if tr > .5 else None, lh=(-.35, .1, .5) if tr > .5 else None); label('sto', 'స్టాప్!', .75, .62, .15, WHT, RED, pop(t, P[5] + .4), rot=.08); label('zz', 'Zzz', 1.12, -.12, .1, INK, WHT, pop(t, P[5] + .9), rot=.15); return
    x = X(3); cam(3, 0, -11.2, 3.0, 1.5)
    if t < P[4]:
        for i in range(9):
            u = (i * 1.7 + t * 1.3) % 15.3 - 7.65; mini(f'cc{i}', (x + u, 0, .63), 1.25, t, COLS[i % 6]); ok = u > .3
            if ok: a, b = screen((x + u, 0, 2.05)); tick(f'ct{i}', a, b, .055, cl((u - .3) * 3))
        hud_ = .5 + .5 * sin(t * 9); put('sbm', 'cube', '#7ef0ff', (x, -.1, .75 + 1.6 * (.5 + .5 * sin(t * 3))), sc=(1.3, .9, .05), shadow=False)
        label('vv', 'వోల్టేజ్', -.55, .55, .11, WHT, BLU, pop(t, P[2])); label('rr', 'రెసిస్టెన్స్', .55, .55, .11, WHT, PUR, pop(t, P[2] + .8)); label('scn', 'స్కాన్', 0, .62, .11, INK, '#7ef0ff', pop(t, P[1], P[2] - .1))
        rj(t, (x - 3.0, -2.4, 0), rh=(.45, .15, .35 + .06 * sin(t * 8)) if who('R') else None, yaw=.2); st(t, (x + 3.0, -2.4, 0), lh=(-.18, .2, .52) if who('M') else None, rh=(.35, .15, .3 + .1 * sin(t * 8)) if who('M') else None, yaw=-.2)
    else:
        cam(3, 14, -10.4, 2.7, 1.5, tx=14); x += 14; fit = t > P[8] - .1; tg = .12 * sin(t * 5)
        for i in range(5):
            weak = i == 2; p = V((x - 2.6 + 1.3 * i + (0 if weak else tg), -.2, .0 + (0 if weak else hop(t + i, .06, 5)))); mini(f'tm{i}', p, 1.6 if not weak else 1.4, t, '#8a93a5' if weak else COLS[i], mood=0 if weak else 1, tilt=(.35 + .05 * sin(t * 3)) if weak else 0, sc=(1.08, .85) if weak else (1, 1))
        line('rope', (x - 3.6, -.5, .55), (x + 3.6, -.5, .55), .04, WOODC)
        a, b = screen((x, -.2, 1.7)); label('wk', 'బలహీనం', a, b + .07, .085, WHT, RED, pop(t, P[6] + .4, P[8] - .1))
        for i in range(3): put(f'ar{i}', ('prism', ((-.3, .1), (.1, .1), (.1, .24), (.42, 0), (.1, -.24), (.1, -.1), (-.3, -.1)), .08), RED, (x + 3.0 - 1.1 * ((t * .8 + i / 3) % 1) * 3, -.6, 2.1), (0, PI, 0), pop(t, P[7]) * .9, False) if t > P[7] and not fit else None
        rj(t, (x - 3.4, -2.4, 0), rh=(.45, .15, .35 + .06 * sin(t * 8)) if who('R') else None, yaw=.2)
        if fit: k = pop(t, P[8] - .1); at = chitti((x + 1.0, -2.6, hop(t, .25)), 1.5 * k, t, la=(-.45, -.05, .8 + .1 * sin(t * 12)), ra=(.45, -.05, .8 - .1 * sin(t * 12))); label('sel', 'సెలెక్ట్!', .28, .58, .15, WHT, GRN, pop(t, P[8] + .4), rot=-.06); confetti(t, P[8] + .4, .25, .1)
        else: st(t, (x + 3.4, -2.4, 0), lh=(-.18, .2, .5), yaw=-.2)

def s5(t, D, P):
    x = X(4); press = P[4]; cam(4, 0, -10.8, 3.1, 1.6)
    if t < P[3] - .05:
        g = who('C'); at = chitti((x, -.1, .86 + (.05 * sin(t * 30) if g else 0)), 1.7, t, tilt=.14 * sin(t * 16) if g else 0, la=(-.35, -.2, .5) if g else None, ra=(.35, -.2, .5) if g else None, mood='talk' if g else 'happy')
        u = sin(t * 2.2); h = V((x + .8 * u, -.35, 3.7)); put('nz', 'cube', DARK, h, sc=(.4, .4, .7)); put('nzc', 'cone', PUR, h + V((0, 0, -.35)), (PI, 0, 0), (.16, .16, .25)); line('ns', h + V((0, .3, .3)), h + V((0, .3, 4)), .06, DARK)
        t > P[1] - .1 and put('pl', 'cone', '#c9a6ff', h + V((0, .5, -1.05)), sc=(.4 + .05 * sin(t * 30), .3, .6), shadow=False)
        for i in range(14): v = (t * .5 + i / 14) % 1; put(f'bb{i}', 'ball', ('#d9f3ff', '#ffe1f0', '#e8dcff')[i % 3], (x + 1.5 * sin(i * 2.4) + .15 * sin(t * 3 + i), -.6 + .3 * cos(i * 2.4), .95 + 2.2 * v), sc=.05 + .1 * (1 - v) * (i % 3 + 1) / 3, shadow=False)
        label('bth', 'క్లీనింగ్!', -.75, .62, .13, WHT, PUR, pop(t, P[1], P[2] - .1)); label('gig', 'హిహిహి!', -.75, .5, .14, INK, YEL, pop(t, P[2]), rot=.12 * sin(t * 10))
    else:
        sq = ss(t, press, press + .7); br = 1 + (.09 * (.5 - .5 * cos((t - P[6]) * 3.2)) if on(t, P[6], P[8]) else 0); d = mix(.62, .315, sq) * br; n = 9
        for i in range(n):
            a = P[3] + .3 + .13 * i; k = bounce(t, a, a + .35)
            if t < a: continue
            put(f'sb{i}', 'cube', COLS[i % 2 * 3 if i % 2 else 0], (x + (i - 4) * d, 0, .86 + .62 + 3 * (1 - k)), sc=(.27 * br, 1.0, 1.2)); put(f'sl{i}', 'cube', ALU, (x + (i - 4) * d, 0, .86 + 1.24 + 3 * (1 - k)), sc=(.28 * br, 1.02, .05)); [put(f'se{i}{j}', 'ball', WHT if j < 2 else INK, (x + (i - 4) * d + (-.06, .06)[j % 2], -.5 - .02 * (j > 1), 1.75 + 3 * (1 - k)), sc=(.05, .02, .07) if j < 2 else (.025, .02, .035), shadow=False) for j in range(4)]
            if i < n - 1 and t < press + .6: put(f'gl{i}', 'cube', '#fff3a8', (x + (i - 4) * d + .15, 0, 1.45 + 3 * (1 - k)), sc=(.03, .8, .9))
        e = mix(4.6, 4 * d + .28, ss(t, press - .3, press + .7))
        for i, sg in enumerate((-1, 1)): put(f'ep{i}', 'cube', STEEL, (x + sg * e, 0, 1.55), sc=(.2, 1.25, 1.4)); put(f'er{i}', 'rod', DARK, (x + sg * (e + .1), 0, 1.55), (0, sg * PI / 2, 0), (.12, .12, 2.5)); on(t, press) and put(f'ea{i}', ('prism', ((-.3, .1), (.1, .1), (.1, .24), (.42, 0), (.1, -.24), (.1, -.1), (-.3, -.1)), .08), RED, (x + sg * (e + .9 + .1 * sin(t * 8)), -.5, 2.65), (0, 0 if sg < 0 else PI, 0), 1.1, False)
        label('jig', 'జిగురు', -.62, .62, .1, INK, '#fff3a8', pop(t, P[3], press - .1)); label('bg', 'బిగించు!', 0, .76, .14, WHT, RED, pop(t, press + .1, P[5] + 1.2)); label('up', 'ఉబ్బుతాయి', 0, .76, .13, INK, YEL, pop(t, P[6], P[7] - .1)); label('brt', 'ఊపిరి!', 0, .76, .13, WHT, TEAL, pop(t, P[7], P[8] - .1) * (1 + .1 * sin(t * 3.2)))
        k = pop(t, P[8])
        if k: hud('gg', ('card', 2, 2, 1), WHT, 0, .66, .2 * k, layer=4); hud('gg2', ('card', 1.7, 1.7, .85), '#e8f7ee', 0, .66, .2 * k, layer=5); a = PI / 2 - .9 * sin((t - P[8]) * 5) * math.exp(-(t - P[8]) * 1.6); hud('gn', ('card', .15, .02, .01), RED, .06 * cos(a) * k, .66 + .06 * sin(a) * k, k, a, layer=6); label('ggl', 'సరైన ఒత్తిడి', .55, .66, .1, WHT, GRN, k)
        rj(t, (x - 3.1, -2.5, 0), rh=(.45, .15, .3 + .08 * sin(t * 7)) if who('R') else None, lh=(-.3, .1, .3) if on(t, P[7], P[8]) else None, yaw=.2); st(t, (x + 3.1, -2.5, 0), **(UP if who('M') else {}), yaw=-.2, mouth='o' if on(t, press + .3, P[5]) else None)

def s6(t, D, P):
    x = X(5); cam(5, 0, -10.6, 3.3, 1.65); dia = on(t, P[5] - .1, P[7] - .1); n = 6; g = 1.05
    lift = .86; hot = t > P[7] - .1
    for i in range(n):
        xx = x + (i - 2.5) * g; c = COLS[i % 2 * 3 if i % 2 else 0]; mini(f'wc{i}', (xx, 0, lift), 1.35, t, c, sc=(1, 1))
        if i < n - 1: k = ss(t, .15 * i, .15 * i + .3) * (1 - ss(t, P[1] + .5, P[1] + .8)); k and (line(f'hh{i}', (xx + .4, -.2, 1.45), (xx + .4 + (g - .8) * k, -.2, 1.45 + .04 * sin(t * 6 + i)), .045, INK), put(f'hb{i}', 'ball', INK, (xx + g / 2, -.2, 1.45), sc=.075))
        a = P[1] + .7 + .18 * i
        if i < n - 1 and t > a:
            b = bounce(t, a, a + .35); red = hot and i == 2 and t < P[8] + .4; put(f'bs{i}{int(red)}', 'cube', '#ff4a2a' if red else CU, (xx + g / 2, 0, 2.19 + 2.5 * (1 - b)), sc=(.78, .22, .07))
    if t > P[2]:
        u = (t - P[2]) / 1.5; q = min(5, int(u * 5)); lz = u < 1
        if lz: p = V((x + (-2.5 + u * 5) * g, 0, 2.24)); h = p + V((0, -.05, 1.3)); put('lz', 'cube', DARK, h + V((0, 0, .3)), sc=(.35, .35, .6)); put('lzc', 'cone', RED, h, (PI, 0, 0), (.15, .15, .25)); line('lb', h, p, .025, RED, False); sparks('sp', p, t, .9, 16); line('la', h + V((0, 0, .6)), h + V((0, 0, 4)), .06, DARK)
        elif not hot:
            for i in range(4): v = ((t - P[2]) * .5 + i / 4) % 1; bolt(f'bz{i}', (x + (-2.6 + 5.2 * v) * g, -.15, 2.55 + .06 * sin(t * 9 + i)), .5, .2)
    label('bsb', 'బస్‌బార్', 0, .72, .13, WHT, '#b8632a', pop(t, P[1] + .6, P[2] - .1)); label('lwd', 'లేజర్ వెల్డింగ్!', -.95, .74, .13, WHT, RED, pop(t, P[2], P[3] - .1))
    if dia:
        for j, (p, nm, res, c) in enumerate(((P[5], 'సిరీస్', 'వోల్టేజ్', RED), (P[6], 'ప్యారలల్', 'కెపాసిటీ', GRN))):
            s = pop(t, p - .05, P[7] - .3); cx = (-.82, .82)[j]
            if not s: continue
            hud(f'db{j}', ('card', 1.56, 1.5, .08), '#fff8e6', cx, .22, s, layer=5); label(f'dn{j}', nm, cx, .80, .11, WHT, INK, s, layer=7)
            for i in range(3):
                bx, by = (cx + (i - 1) * .42 * s, .42) if j == 0 else (cx - .1, .20 + (.56 - .24 * i - .2) * s); w = .3 if j == 0 else .5; hud(f'dc{j}{i}', ('card', w, .19, .03), BLU, bx, by, s, layer=7); hud(f'dp{j}{i}', ('card', .035, .09, .01), RED, bx + (w / 2 + .017) * s, by, s, layer=7); hudtext(f'dv{j}{i}', '+' if i % 1 == 0 else '+', bx + (w / 2 - .06) * s, by, .09, WHT, s, layer=8)
                if j == 0 and i < 2: hud(f'dl{i}', ('card', .11, .03, .01), CU, bx + .21 * s, by, s, layer=6)
            if j == 1: [hud(f'dr{i}', ('card', .03, .56, .01), CU, cx - .1 + sg * .33 * s, .32, s, layer=6) for i, sg in enumerate((-1, 1))]
            g_ = ss(t, p + .5, p + 1.6); y0 = -.15; hud(f'dg{j}', ('card', 1.0, .14, .03), '#d9d3c0', cx, y0, s, layer=6); hud(f'df{j}', ('card', 1, .14, .03), c, cx - .5 * s + (.17 + .33 * g_) * s, y0, ((.34 + .66 * g_) * s, s, s), layer=7); label(f'dt{j}', res, cx, y0 - .21, .1, WHT, c, s, layer=7)
    if hot:
        for i in range(5): v = (t * .9 + i / 5) % 1; t < P[8] + .4 and put(f'smk{i}', 'ball', '#8a93a5', (x + .2 * sin(i * 2 + t), -.1, 2.35 + 1.4 * v), sc=.06 + .16 * v * (1 - v) * 2, shadow=False)
        label('ht', 'వేడి!', 0, .80, .15, WHT, RED, pop(t, P[7] + .2, P[8] - .1), rot=.06 * sin(t * 12)); [tick(f'wt{i}', *screen((x + (i - 2) * g, 0, 2.75)), .06, pop(t, P[8] + .5 + .2 * i)) for i in range(5)]
    if not dia: rj(t, (x - 3.3, -2.5, 0), rh=(.45, .15, .3 + .08 * sin(t * 7)) if who('R') else None, yaw=.2); st(t, (x + 3.3, -2.5, 0), lh=(-.18, .2, .52) if t > P[3] - .3 else None, rh=(.4, .1, .35) if who('M') else None, yaw=-.2)

def teacher(p, t, point=0, alarm=0):
    p = V(p); c = '#16835c' if not alarm else RED; at = lambda x, y, z: p + V((x, y, z)); n = 'tA' if alarm else 'tN'
    put(n + 'b', 'cube', c, at(0, 0, 1.25), sc=(1.5, .16, 1.15)); [put(f'tg{i}', 'cube', YEL, at(-.6 + .2 * i, -.09, .74), sc=(.1, .02, .1)) for i in range(7)]; put('tch', 'cube', INK, at(0, -.1, 1.72), sc=(.6, .04, .1))
    for i, sg in enumerate((-1, 1)):
        put(f'tf{i}', 'rod', INK, at(sg * .3, -.09, 1.35), (PI / 2, 0, 0), (.25, .25, .05)); put(f'te{i}', 'rod', WHT, at(sg * .3, -.11, 1.35), (PI / 2, 0, 0), (.2, .2, .05)); put(f'tp{i}', 'ball', INK, at(sg * .3 + .07 * sin(t * 1.7), -.18, 1.35), sc=(.08, .02, .1), shadow=False); line(f'tl{i}', at(sg * .35, 0, .7), at(sg * .35, 0, .02), .06, INK); put(f'ts{i}', 'ball', INK, at(sg * .35, -.05, .05), sc=(.1, .15, .06))
    put('tb', 'cube', INK, at(0, -.12, 1.36), sc=(.14, .03, .05)); put('tm' + n, 'smile' if not alarm else 'ball', INK, at(0, -.1, .98), sc=(.14, .2, .1) if not alarm else (.09, .02, .1), shadow=False); h = at(1.2, -.2, 1.5 + .12 * sin(t * 5)); line('ta', at(.75, 0, 1.3), h, .05, INK); line('tst', h, h + V((.75, -.2, .45)), .025, WOODC); line('ta2', at(-.75, 0, 1.3), at(-1.1, -.1, .8), .05, INK)

def s7(t, D, P):
    x = X(6); hot = on(t, P[4] - .1, P[5] + 1.4); cut = t > P[6] - .05; cam(6, 0, mix(-11.8, -11.2, ss(t, P[4] - .2, P[4] + .3) * (1 - ss(t, P[5], P[5] + .6))), 3.3, 1.9)
    teacher((x - .2, 2.4, .4 + hop(t, .06) * who('R')), t, alarm=cut and (t * 4) % 1 < .5)
    if cut:
        for i, sg in enumerate((-1, 1)): put(f'al{i}{int(t * 4) % 2}', 'ball', RED if int(t * 4) % 2 else '#7a1f1f', (x + sg * 3.3, 4.0, 5.3), sc=.25, shadow=False)
    a, b = screen((x, 4, 4.0)); label('bms', 'BMS', a, b, .24, WHT, '#1f5a44', pop(t, P[1] - .3), layer=-5); a, b = screen((x, 4, 2.95)); label('bmf', 'బ్యాటరీ మేనేజ్‌మెంట్ సిస్టమ్', a, b, .085, YEL, '#1f5a44', pop(t, P[1] + .9), layer=-5)
    label('tc', 'క్లాస్ టీచర్!', .9, .62, .12, WHT, PUR, pop(t, P[2], P[3] - .1), rot=.05); label('v', 'వోల్టేజ్', -1.15, .62, .1, WHT, BLU, pop(t, P[3], P[4] - .1)); label('tmp', 'టెంపరేచర్', 1.15, .62, .1, WHT, RED, pop(t, P[3] + .7, P[4] - .1))
    for i in range(5):
        p = V((x - 3.3 + 1.9 * i, .1, .35))
        if i == 3:
            c = RED if hot and (t * 5) % 1 < .6 else BLU; cell('hot' if c == RED else 'cel', p + V((0, 0, hop(t, .12, 9) if who('C') else 0)), 1.35, t, mood='talk' if who('C') else 'sad' if hot else 'happy', col=c, limbs=True, ra=(.5, -.05, 1.0 + .06 * sin(t * 14)) if t > P[4] - .2 and hot else None)
            if hot: line('thm', p + V((.05, -.25, .75)), p + V((.5, -.5, 1.0)), .035, WHT); put('thb', 'ball', RED, p + V((.05, -.25, .75)), sc=.06); [put(f'hs{j}', 'ball', '#ffb08a', p + V((.3 * sin(j * 2.2), 0, 1.5 + .7 * ((t + j / 4) % 1))), sc=.07 * (1 - (t + j / 4) % 1), shadow=False) for j in range(4)]
        else: mini(f'st{i}', p + V((0, 0, .22 + hop(t + i, .04, 4))), 1.25, t, COLS[i + 1])
    f = ss(t, P[5], P[5] + .4) * (1 - ss(t, P[6] - .3, P[6]))
    if f: put('fnb', 'rod', DARK, (x + 3.6, -1.3, 0), sc=(.3 * f, .3 * f, .08)); line('fns', (x + 3.6, -1.3, 0), (x + 3.6, -1.3, 1.5 * f), .05, DARK); put('fnr', 'rod', WHT, (x + 3.55, -1.25, 1.6), (0, -PI / 2, .3), (.42 * f, .42 * f, .06)); [put(f'fnp{j}', 'cube', '#3aa9e6', (x + 3.48, -1.27, 1.6), Euler((0, 0, .3)).to_quaternion() @ Euler((t * 18 + j * PI / 3, 0, 0)).to_quaternion(), (.03, .1, .74 * f), False) for j in range(3)]; [put(f'sno{j}', 'ball', '#bfeaff', (x + 3.1 - 1.4 * ((t * 1.3 + j / 6) % 1), -1.0 + .5 * ((t * 1.3 + j / 6) % 1), 1.5 + .3 * sin(j * 2)), sc=.05, shadow=False) for j in range(6)]; label('cln', 'కూలింగ్', 1.15, .55, .11, WHT, '#1b87b8', pop(t, P[5] + .1, P[6] - .1))
    label('ctt', 'కరెంట్ కట్!', 1.24, .40, .13, WHT, RED, pop(t, P[6] + .9), rot=.04 * sin(t * 14))
    rj(t, (x - 4.0, -2.7, 0), rh=(.45, .15, .35 + .08 * sin(t * 7)) if who('R') else None, yaw=.25)

def s8(t, D, P):
    x = X(7); cam(7, .3 * sin(t * .5), -10.8, 2.7, 1.75); ch = mix(.05, .35, ss(t, P[1], P[2])) if t < P[3] else mix(.35, 1, ss(t, P[3], P[4])); ch = 1 if t > P[4] else ch; full = ch > .985
    for i in range(16): put(f'dt{i}', 'ball', (YEL, PINK, TEAL)[i % 3], (x + 7 * sin(i * 2.1), 5.5, 3.5 + 3 * cos(i * 3.3 + t * .3)), sc=.06 + .04 * sin(t * 4 + i), shadow=False)
    s = pop(t, -.1) * (1 + .03 * sin(t * 7) * full); y = .34; hud('bo', ('card', 2.3, .62, .12), WHT, 0, y, s, layer=3); hud('bn', ('card', .08, .24, .02), WHT, 1.19, y, s, layer=3); hud('bi', ('card', 2.2, .52, .08), '#59142a', 0, y, s, layer=4)
    c = GRN if full else RED if ch < .3 else ORG; hud(f'bf{c}', ('card', 2.2, .52, .08), c, -1.1 * (1 - ch) * s, y, (s * ch, s, s), layer=5); k = f'{int(ch * 100 + .5)}%'; hudtext('sbw', 'సబ్‌స్క్రైబ్', 0, y, .22, WHT, s, layer=6)
    pc = int(ch * 20 + .5) * 5; label(f'pc{pc}', f'{pc}%', 1.42, y + .28, .1, INK, YEL, s, layer=7); label('ich', 'InfoCapsule4U', 0, .80, .14, INK, WHT, pop(t, P[3] - .2), layer=5); confetti(t, P[4] + .1, 0, .3, n=40, spread=1.4)
    pump = sin(t * 9) if t > P[2] else 0; st(t, (x + 2.4, -2.6, 0), lh=(-.45, .1, .4 + .05 * sin(t * 9)) if who('M') else None, rh=(.3, .1, .3) if who('M') else None, yaw=-.2)
    if t > P[2] - .2: put('pb', 'cube', DARK, (x - 1.55, -2.75, .06), sc=(.6, .35, .12)); put('pc', 'rod', YEL, (x - 1.55, -2.75, .1), sc=(.12, .12, .55)); ph = V((x - 1.55, -2.75, .85 + .2 * pump)); line('pr', (x - 1.55, -2.75, .6), ph, .03, ALU); line('pa', ph + V((-.3, 0, 0)), ph + V((.3, 0, 0)), .04, INK); path('pw', [(x - 1.55, -2.4, .15), (x - .6, -2.2, .12), (x - .3, -2.0, 1.4), (x - .3, -1.9, 2.3)], .035, YEL); rj(t, (x - 1.55, -2.35, 0), lean=.35 - .12 * pump, crouch=.15 - .12 * pump, lh=ph + V((-.28, 0, 0)), rh=ph + V((.28, 0, 0)))
    else: rj(t, (x - 2.0, -2.6, 0), **(UP if t > P[1] + 1 else {}), mouth='o' if t > P[1] + 1 else None, yaw=.2)
    chitti((x + .6, -2.9, hop(t, .3) if t > P[4] - .1 else 0), 1.2, t, la=LA if t > P[4] - .1 else None, ra=RA if t > P[4] - .1 else None)

def packcam(k, t, z=7.4, y=-9.6, tz=.75): cam(k, .35 * sin(t * .35), y, z, tz, ty=-.3)
def s9(t, D, P):
    x = X(8); cl_ = ss(t, P[4] - .1, P[4] + .7); packcam(8, t, mix(6.6, 7.6, cl_), mix(-10.6, -9.0, cl_)); at = tray('tr', (x, 0, .56 + 2.4 * (1 - bounce(t, -.2, .5))), 1, t, cool=ss(t, P[3] - .1, P[3] + .5) if t < P[4] + 9 else 0, plate=pop(t, P[1] + 1.2) or .001)
    label('tr_', 'ప్యాక్ ట్రే', -.75, .72, .13, INK, YEL, pop(t, P[1], P[4] - .1)); label('cp', 'కూలింగ్ ప్లేట్', .55, .72, .13, WHT, '#1b87b8', pop(t, P[1] + 1.4, P[4] - .1))
    if on(t, P[2] - .1, P[3] + .3): k = pop(t, P[2] - .1, P[3]); hud('ac', ('card', .95, .3, .06), WHT, 0, .32, k, layer=5); hud('acv', ('card', .8, .05, .02), DARK, 0, .32 - .09 * k, k, layer=6); hudtext('acl', 'ఏసీ?!', 0, .32 + .05 * k, .11, '#1b87b8', k, layer=6); [hud(f'acw{i}', ('card', .02, .16, .01), '#8fdcff', -.3 + .15 * i + .02 * sin(t * 9 + i), .10 - .06 * ((t * 2 + i / 5) % 1), k, layer=5) for i in range(5)]
    if on(t, P[3], P[4]): [put(f'ha{i}', ('prism', ((-.1, 0), (.1, 0), (.1, .35), (.24, .35), (0, .65), (-.24, .35), (-.1, .35)), .06), '#ff6a3a', (x - 2.2 + 1.1 * i, 0, .9 + .9 * ((t * .9 + i * .2) % 1)), sc=.9 * (1 - ((t * .9 + i * .2) % 1)), shadow=False) for i in range(5)]
    if t > P[4]:                                                                    # paste goes on as an X under each module place
        n = cl((t - P[4] - .1) / 2.6) * 18
        for i in range(18):
            r, q = divmod(i, 6); u = cl(n - i)
            if u: [put(f'px{i}{j}', 'cube', PASTE, at(CX[q], RY[r], .26), (0, 0, a), (.85 * u, .12, .05), False) for j, a in enumerate((.8, -.8))]
        i = min(17, int(n)); r, q = divmod(i, 6)
        if n < 18: tip = at(CX[q] + .3 * sin(t * 20), RY[r], .32); put('gc', 'cone', PINK, tip + V((0, 0, .3)), (PI, 0, 0), (.1, .1, .3)); put('gb', 'rod', WHT, tip + V((0, 0, .3)), sc=(.14, .14, .6)); robot('rb', (x + 4.6, 2.2, 0), tip + V((0, 0, .95)), BLU)
        k = pop(t, P[4] + 1.0, P[5] - .1); label('jm', 'బ్రెడ్ + జామ్!', -.9, .74, .12, WHT, '#c2456f', k); label('thp', 'థర్మల్ పేస్ట్', .75, .74, .12, INK, PASTE, pop(t, P[4] + .1))
        if k: put('bdr', 'cube', '#eebf77', (x - 4.3, -1.3, 1.5), (.9, 0, .2), (1.2 * k, 1.1 * k, .2)); put('bdj', 'cube', '#d8315b', (x - 4.3, -1.38, 1.6), (.9, 0, .2), (.95 * k, .8 * k * ss(t, P[4] + 1.1, P[4] + 1.8) + .01, .2))
        k = pop(t, P[5])
        if k: [put(f'ab{i}', 'ball', '#d9f3ff', at(-1.4 + 1.4 * i, -.4, .7 + .1 * sin(t * 4 + i)), sc=.24 * k * (1 - ss(t, P[5] + 1.2 + .2 * i, P[5] + 1.3 + .2 * i)), shadow=False) for i in range(3)]; label('nb', 'గాలి బుడగలు', -.75, .74, .11, WHT, INK, k); tick('nbx', -.18, .74, .07, pop(t, P[5] + .8), ok=False)
    if t < P[4] - .05: rj(t, (x - 4.1, -2.4, 0), rh=(.45, .15, .3 + .08 * sin(t * 7)) if who('R') else None, yaw=.3); st(t, (x + 4.1, -2.4, 0), **(UP if who('M') else {}), yaw=-.3)
    elif t > P[5] - .1: st(t, (x + 3.7, -2.6, 0), yaw=-.3, lh=(-.18, .2, .5))

def modules(n, at, t, f, face=False, skip=()):
    for i in range(18):
        if i in skip: continue
        h = f(i)
        if h is not None: r, q = divmod(i, 6); mod(f'{n}{i}.', at(CX[q], RY[2 - r], .27 + h), 1, (BLU, '#3f8df0')[(q + r) % 2], face)
def s10(t, D, P):
    x = X(9); packcam(9, t, 6.9, -10.6, .9); at = tray('tr', (x, 0, .56), 1, t, 1); T0, dt = P[1] - .2, (P[3] - .3 - P[1]) / 9
    def f(i):
        r, q = divmod(i, 6); b = T0 + (r * 3 + min(q, 5 - q)) * dt; u = (t - b) / dt; return None if u < 0 else max(0, 2.2 * (1 - ss(u, .1, .85)))
    modules('m', at, t, f, face=True)
    for k, sg in enumerate((-1, 1)):                                              # two arms take turns over even and odd modules
        r, q = divmod(max(0, min(8, int((t - T0) / dt))) if t > T0 else 0, 3); q = 5 - q if k else q; u = ((t - T0) / dt) % 1 if T0 < t < P[3] - .3 else .0; h = 2.2 * (1 - ss(u, .1, .7)) if u < .85 else 2.2 * ss(u, .85, 1); robot(f'rb{k}', (x + sg * 5.0, 1.6, 0), at(CX[q], RY[2 - r], .95 + h) if t < P[3] else (x + sg * 3.6, 1.2, 3.0), (ORG, TEAL)[k])
    if on(t, P[2] - .2, P[3]): chitti((x - .3, -2.7, hop(t, .35)), 1.5, t, la=LA, ra=RA); label('nh', 'కొత్త ఇల్లు!', 0, .78, .14, INK, YEL, pop(t, P[2]), rot=.05 * sin(t * 6)); confetti(t, P[2], 0, .3)
    label('gp', 'గృహప్రవేశం!', 0, .78, .13, WHT, RED, pop(t, .9, P[2] - .1))
    if t > P[1] and t < P[3] + 9:
        for i in range(7): c = V((x - 3 + i, -1.9, 1.42 - .12 * (i % 2))); put(f'ml{i}', 'cone', '#3aa655', c, (PI, 0, 0), (.13, .04, .3), False)
        line('mls', (x - 3.1, -1.9, 1.43), (x + 3.1, -1.9, 1.43), .025, '#3aa655')
    if t > P[3]:
        i = min(17, int((t - P[3]) * 6)); r, q = divmod(i, 6); tip = at(CX[q], RY[2 - r] - .3, .95); put('dr', 'rod', DARK, tip, sc=(.05, .05, .5)); put('drb', 'cube', YEL, tip + V((0, 0, .75)), sc=(.3, .3, .55)); line('drl', tip + V((0, 0, 1)), tip + V((0, 0, 5)), .04, DARK)
        for j in range(i + 1): r, q = divmod(j, 6); [put(f'sw{j}{k}', 'rod', INK, at(CX[q] + sg * .32, RY[2 - r] - .36, .86), sc=(.05, .05, .05), shadow=False) for k, sg in enumerate((-1, 1))]
        label('tq', 'సరైన క్రమం + సరైన బిగువు', 0, .80, .11, WHT, INK, pop(t, P[3] + .2, P[4] - .1)); label('t1', 'ఎక్కువ', -.55, .80, .12, WHT, RED, pop(t, P[4])); tick('t1x', -.93, .80, .06, pop(t, P[4] + .2), ok=False); label('t2', 'తక్కువ', .55, .80, .12, WHT, RED, pop(t, P[4] + 1.2)); tick('t2x', .93, .80, .06, pop(t, P[4] + 1.4), ok=False)
    rj(t, (x - 4.0, -2.8, 0), rh=(.45, .15, .3 + .08 * sin(t * 7)) if who('R') else None, yaw=.3)

def s11(t, D, P):
    x = X(10); grd = t > P[7] - .1
    for i, sg in enumerate((-1, 1)): b = int(t * 2.5) % 2; put(f'al{i}{b}', 'ball', RED if b else '#7a1f1f', (x + sg * 6.0, 4.0, 4.6), sc=.3, shadow=False)
    if grd or on(t, P[6] - .1, P[7]):
        cam(10, 14, -10.4, 2.7, 1.6, tx=14); x += 14; shut = ss(t, P[7] + 2.0, P[7] + 2.4)
        for i, sg in enumerate((-1, 1)):
            p = V((x + sg * 2.0, -1.6, 0)); s = 1.4; at = cell(f'gd{i}', p, s, t, mood='talk' if False else 'happy', col=(ORG, TEAL)[i], la=(-.5, -.05, .3) if not shut else LA, ra=(.5, -.05, .3) if not shut else RA); put(f'gc{i}', 'rod', '#8a6a2f', at(0, 0, 1.12), sc=(.45, .42, .16)); put(f'gt{i}', 'dome', '#8a6a2f', at(0, .03, 1.2), sc=(.42, .4, .22)); put(f'gb{i}', 'ball', YEL, at(0, -.28, 1.2), sc=(.08, .04, .08), shadow=False)
            put(f'gp{i}', 'cube', DARK, (x + sg * 1.15, -.2, 1.5), sc=(.25, .4, 3.0)); q = sg * mix(1.05, .51, 1) ; put(f'gg{i}', 'cube', RED, (x + sg * (.51 + .9 * (1 - shut)), -.1 + .0, 1.4), sc=(1.0, .1, 2.6)); [put(f'gr{i}{j}', 'cube', WHT, (x + sg * (.51 + .9 * (1 - shut)), -.17, .5 + .6 * j), sc=(.95, .02, .12), shadow=False) for j in range(4)]
        for i in range(5):
            v = (t * .55 + i / 5) % 1; b = shut > .5; xx = -4.5 + 9 * v; 
            if b: xx = -4.5 + 3.9 * min(1, v * 1.6)
            put(f'bz{i}', BOLT, YEL if not b else RED, (x + xx, .3 if not b else -.5, 1.5 + .1 * sin(t * 12 + i)), (0, .3, 0), .8, False)
        label('fu', 'ఫ్యూజ్', -.62, .56, .12, WHT, ORG, pop(t, P[6] + .4, P[7] + 1.8)); label('co', 'కాంటాక్టర్', .62, .56, .12, WHT, '#14806b', pop(t, P[6] + 1.0, P[7] + 1.8)); label('gte', 'గేట్ క్లోజ్!', 0, .80, .15, WHT, RED, pop(t, P[7] + 2.0), rot=.04 * sin(t * 12))
        st(t, (x + 3.7, -2.2, 0), yaw=-.3, lh=(-.4, .15, .3) if who('M') else None) if t < P[7] + 9 else None; rj(t, (x - 3.7, -2.2, 0), yaw=.3, rh=(.45, .15, .3 + .08 * sin(t * 7)) if who('R') else None); return
    packcam(10, t, 7.0, -10.2, .85); at = tray('tr', (x, 0, .56), 1, t); modules('m', at, t, lambda i: 0); n = 0
    for i in range(17):                                                            # busbars, the last ones left out until the end
        r, q = divmod(i, 6); a = P[2] - .1 + .12 * i if i not in (5, 11) else P[5] + .6 + .9 * (i == 11); k = bounce(t, a, a + .3)
        if t < a: continue
        n += 1
        if q < 5: put(f'hb{i}', 'cube', ORG, at(CX[q] + .48, RY[2 - r], .97 + 2 * (1 - k)), sc=(.52, .16, .08))
        else: put(f'hb{i}', 'cube', ORG, at(CX[5] + .3 if r % 2 == 0 else CX[5] + .3, RY[2 - r] - .53, .97 + 2 * (1 - k)), sc=(.16, 1.1, .08))
    v = 400 * n / 17; vv = min(400, int(round(v / 25)) * 25); vv = 375 if n < 17 and vv >= 400 else vv
    k = pop(t, P[2] - .2, P[4] - .1) if t < P[4] + .3 else pop(t, P[5] + .4)
    if k: hud('vm', ('card', .82, .3, .05), INK, 0, .74, k, layer=4); hudtext(f'vv{vv}', f'{vv} V', 0, .74, .16, '#7ef0a0' if vv < 60 else '#ffcf3a' if vv < 300 else '#ff6a5a', k, layer=5)
    label('hv', 'హై వోల్టేజ్!', 0, .78, .17, INK, YEL, pop(t, .8, P[2] - .3), rot=.03 * sin(t * 10)); label('nj', 'జోకులు వద్దు!', 0, .42, .1, WHT, RED, pop(t, P[1] + .5, P[2] - .3))
    if on(t, P[3], P[4]): k = pop(t, P[3]); [hud(f'dg{i}', 'tri', YEL, sg * 1.35, .55, .42 * k * (1 + .06 * sin(t * 12)), PI / 2, layer=4) for i, sg in enumerate((-1, 1))]; [hudtext(f'dx{i}', '!' + ' ' * i, sg * 1.35, .53, .24, INK, k, layer=6) for i, sg in enumerate((-1, 1))]; label('dl', 'ప్రమాదం!', 0, .44, .12, WHT, RED, k)
    if on(t, P[4], P[6]): label('tr1', 'శిక్షణ', -.98, .78, .11, WHT, GRN, pop(t, P[4] + .3, P[5] + .2)); label('tr2', 'ఇన్సులేటెడ్ టూల్స్', .75, .78, .11, WHT, ORG, pop(t, P[4] + 1.4, P[5] + .2)); label('lb', 'చివరి బస్‌బార్', 0, .43, .1, INK, YEL, pop(t, P[5] + .5))
    glove = t > P[4]; w = ss(t, P[4], P[4] + .6); rp = V((x + mix(-4.1, 3.9, 0), -2.7, 0)); rj(t, (x + mix(-4.1, 4.0, ss(t, P[4], P[4] + 1.4)), mix(-2.7, -2.4, w), 0), walk=t * 10 if on(t, P[4], P[4] + 1.4) else None, yaw=1.3 if on(t, P[4], P[4] + 1.4) else (.3 if not glove else -.9), mouth='flat', rh=(.4, .25, .1 + .06 * sin(t * 8)) if t > P[5] else (.35, 0, .5) if t < P[2] else None, lh=(-.35, 0, .5) if t < P[2] else (-.4, .3, .15) if t > P[5] else None)
    if glove: [put(f'gl{i}', 'ball', '#ff5a1f', h, sc=(.12, .12, .13)) for i, h in enumerate((raju.L, raju.R))]; put('gog', 'cube', '#7fd4ff', raju.head + raju.hq @ V((0, -.25, .05)), raju.hq, (.4, .08, .13))
    st(t, (x + (4.1 if not glove else -4.1), -2.7, 0), yaw=-.3 if not glove else .3, mouth='o' if on(t, P[3], P[4]) else None, lh=(-.18, .2, .5))

def s12(t, D, P):
    x = X(11); packcam(11, t, mix(7.2, 6.2, ss(t, P[2], P[2] + 1)), -10.8, 1.0); at = tray('tr', (x, 0, .56), 1, t); (k0 := bounce(t, P[1] + 1.7, P[1] + 2.3)) < .75 and t < P[1] + 2.05 and modules('m', at, t, lambda i: 0); rain = on(t, P[3] - .1, P[4] + .2)
    u = cl((t - P[1]) / 1.5); L = [(-3.1, -1.8), (3.1, -1.8), (3.1, 1.8), (-3.1, 1.8), (-3.1, -1.8)]; end = path('se', [at(a, b, .76) for a, b in L], .055, '#ff4fa0', u)
    if on(t, P[1] - .2, P[1] + 1.6): put('szc', 'cone', '#ff4fa0', end + V((0, 0, .35)), (PI, 0, 0), (.1, .1, .33)); put('szb', 'rod', WHT, end + V((0, 0, .35)), sc=(.13, .13, .5)); robot('rb', (x + 1.5, 3.3, 0), end + V((0, 0, .9)), TEAL)
    a = P[1] + 1.7; k = bounce(t, a, a + .6)
    if t > a:
        h = .82 + 3 * (1 - k); put('lid', 'cube', ALU, at(0, 0, h), sc=(6.4, 3.8, .12)); [put(f'lr{i}', 'cube', '#aab5c1', at(-2 + 1.33 * i, 0, h + .08), sc=(.5, 3.2, .05)) for i in range(4)]
        for i in range(14): xx, yy = (-3.0 + 1.0 * i, -1.78) if i < 7 else (-3.0 + (i - 7), 1.78); b = P[2] - .1 + .06 * i; t > b and put(f'ls{i}', 'rod', INK, at(xx, yy, h + .06), sc=(.07, .07, .06 * pop(t, b) + .001), shadow=False)
    if on(t, P[2] - .1, P[3]):
        k = pop(t, P[2] - .1, P[3] - .15); c = V((x - 1.5, -.4, 1.42)); [(put(f'tf{i}', 'rod', ALU, c + V((0, 0, .5 * i * k)), sc=(.6 * k, .6 * k, .46 * k)), put(f'tr{i}', 'rod', STEEL, c + V((0, 0, (.5 * i + .4) * k)), sc=(.63 * k, .63 * k, .06 * k))) for i in range(3)]; put('tft', 'dome', ALU, c + V((0, 0, 1.5 * k)), sc=(.6 * k, .6 * k, .2 * k)); [line(f'tfh{i}', c + V((sg * .66 * k, 0, .1)), c + V((sg * .66 * k, 0, 2.0 * k)), .035, DARK) for i, sg in enumerate((-1, 1))]; line('tfa', c + V((-.66 * k, 0, 2.0 * k)), c + V((.66 * k, 0, 2.0 * k)), .05, DARK); label('tfl', 'టిఫిన్ బాక్స్!', .55, .66, .12, INK, YEL, k)
    label('sel', 'సీలెంట్', 0, .78, .13, WHT, '#d8327f', pop(t, P[1], P[2] - .1))
    if rain:
        k = pop(t, P[3] - .1, P[4]); [put(f'cd{i}', 'ball', '#8fa0b5', (x + a, .2, 3.75 + b), sc=(1.0 * c * k, .7 * c * k, .6 * c * k), shadow=False) for i, (a, b, c) in enumerate(((-1.4, 0, .9), (0, .3, 1.2), (1.4, 0, 1), (.6, -.1, 1), (-.7, -.1, .9)))]
        for i in range(26): v = (t * 1.8 + i * .137) % 1; put(f'rn{i}', 'ball', '#35aef0', (x + 3.1 * sin(i * 2.4), -1.5 + 1.6 * cos(i * 1.7), 3.5 - 2.0 * v), sc=(.04, .04, .14), shadow=False)
        for i in range(2): drop(f'wd{i}', (x - 1.2 + 2.4 * i, -1.3, 1.5 + hop(t + i, .3)), t, .9)
    if t > P[4]:
        label('lt', 'లీక్ టెస్ట్!', 0, .80, .15, WHT, GRN, pop(t, P[4], P[5] - .1)); label('ga', 'గాలి ఒత్తిడి', -.72, .78, .12, WHT, BLU, pop(t, P[5])); label('he', 'హీలియం (He)', .72, .78, .12, INK, YEL, pop(t, P[5] + 1.1))
        path('hs', [(x - 4.7, .6, .3), (x - 4.0, .5, .3), (x - 3.7, .3, .8), at(-3.15, .2, .5)], .07, BLU, ss(t, P[4], P[4] + .6)); put('cmp', 'rod', RED, (x - 4.7, .8, 0), sc=(.45, .45, 1.3)); put('cmg', 'rod', WHT, (x - 4.7, .38, .9), (PI / 2, 0, 0), (.2, .2, .06)); a = t * 2; put('cmn', 'cube', RED, (x - 4.7, .30, .9), (0, .8 * sin(a), 0), (.03, .02, .3))
        [put(f'hb{i}', 'ball', '#ffe98a', at(3.2 + .9 * ((t * .7 + i / 7) % 1), -1.6 + .1 * sin(i * 3), .8 + .9 * ((t * .7 + i / 7) % 1)), sc=.15 * (1 - (t * .7 + i / 7) % 1), shadow=False) for i in range(7) if t > P[6] - .1]
        k = pop(t, P[6] + .1); p = at(3.35, -1.9, .85); s_ = screen(p); hud('mgr', ('card', 2, 2, 1), INK, *s_, .17 * k, layer=5); hud('mgl', ('card', 1.7, 1.7, .85), '#ffd9d2', *s_, .17 * k, layer=6); k and tick('mgx', *s_, .09 * k, 1, layer=7, ok=False); label('fnd', 'దొరికింది!', s_[0] + .05, s_[1] - .3, .1, WHT, RED, pop(t, P[6] + .4), layer=8)
    st(t, (x + 4.2, -2.9, 0), yaw=-.3, **(UP if who('M') else {})) if t < P[5] + .5 else None; rj(t, (x - 4.1, -3.0, 0), yaw=.2, rh=(.45, .15, .3 + .08 * sin(t * 7)) if who('R') else None)

def s13(t, D, P):
    x = X(12); packcam(12, t, 5.6, -11.2, 1.35); at = tray('tr', (x, 0, .56), 1, t); put('lid', 'cube', ALU, at(0, 0, .82), sc=(6.4, 3.8, .12)); [put(f'lr{i}', 'cube', '#aab5c1', at(-2 + 1.33 * i, 0, .9), sc=(.5, 3.2, .05)) for i in range(4)]; ok = t > P[4] - .05
    path('cb', [(x - 4.4, -1.6, 1.3), (x - 3.9, -1.2, .8), at(-3.15, -.8, .45)], .05, YEL)
    put('ltb', 'cube', DARK, (x - 4.7, -1.6, 1.0), sc=(1.3, .8, .08)); put('lts', 'cube', INK, (x - 4.7, -1.3, 1.45), (-.25, 0, 0), (1.3, .06, .85)); put('ltt', 'cube', WOODC, (x - 4.7, -1.6, .48), sc=(1.0, .7, .95))
    if t < P[2]:
        q = ss(t, P[1] + .3, P[2] - .2); s = pop(t, P[1] - .1, P[2] - .2); hud('pb', ('card', 1.7, .42, .06), INK, 0, .68, s, layer=4); hudtext('pbt', 'సాఫ్ట్‌వేర్ లోడింగ్...', 0, .68 + .09 * s, .1, WHT, s, layer=5); hud('pbb', ('card', 1.4, .1, .04), '#4a5566', 0, .68 - .1 * s, s, layer=5); q > .01 and hud('pbf', ('card', 1.4, .1, .04), GRN, -.7 * s * (1 - q), .68 - .1 * s, (s * q, s, s), layer=6)
        [bolt(f'cz{i}', V((x - 4.2, -1.45, 1.1)).lerp(at(-3.1, -.8, .5), (t * 1.2 + i / 3) % 1), .3) for i in range(3) if t > P[1]]
    elif t < P[5]:
        for i, s_ in enumerate(('ఛార్జింగ్', 'డిశ్చార్జింగ్', 'సెన్సర్లు')): a = P[2] + .4 + .75 * i; label(f'ts{i}', s_, -1.05 + 1.05 * i, .72, .11, WHT, (GRN, ORG, BLU)[i], pop(t, a)); tick(f'tt{i}', -1.05 + 1.05 * i, .48, .075, pop(t, P[4] - .1 + .15 * i) if t > P[4] - .1 else 0)
    if on(t, P[3] - .1, P[4]): chitti((x + .4, -2.7, .04 * sin(t * 40)), 1.6, t, tilt=.05 * sin(t * 35), la=(-.12, -.28, .42), ra=(.12, -.28, .42), mood='o' if (t * 5) % 1 < .5 else 'sad'); [put(f'sw{i}', 'ball', '#3aa9e6', (x + .4 + (-1) ** i * (.6 + .3 * ((t * 1.5 + i / 6) % 1)), -2.8, 1.5 + .3 * ((t * 1.5 + i / 6) % 1)), sc=.05, shadow=False) for i in range(6)]
    k = bounce(t, P[5] + .5, P[5] + .8)
    if t > P[5]:
        z = mix(5, 1.5, k); u = ss(t, P[5] + 1.1, P[5] + 1.5); put('sth', 'rod', WOODC, (x, 0, z + 3 * u), sc=(.25, .25, .9)); put('stb', 'cube', '#a9693a', (x, 0, z + 3 * u), sc=(2.2, 1.0, .25)); label('apv', 'APPROVED', 0, .60, .2, WHT, GRN, pop(t, P[5] + .85), rot=.06, layer=5); confetti(t, P[5] + .85, 0, .2, n=40, spread=1.4)
        if t > P[5] + .9: chitti((x + 1.4, -2.7, hop(t, .45, 8)), 1.5, t, la=LA, ra=RA)
    rj(t, (x - 2.1, -3.0, hop(t, .15) if t > P[5] + .8 else 0), yaw=-.4 if t < P[2] else 0, **(UP if ok else dict(rh=(.45, .15, .3 + .08 * sin(t * 7)) if who('R') else None))); st(t, (x + 3.9, -2.9, hop(t + 1, .15) if t > P[5] + .8 else 0), yaw=-.3 if not ok else 0, **(UP if ok else {}))

def s14(t, D, P):
    x = X(13); wed = t > P[3] - .1; up = ss(t, P[5] + .2, P[6] - .5); drive = t > P[7] - .05
    if not wed:
        cam(13, -14, -10.6, 2.7, 1.7, tx=-14); x -= 14; c = V((x, 1.2, 2.55)); m = ss(t, P[1], P[2] + 2.6); put('ck', 'rod', INK, c + V((0, .1, 0)), (PI / 2, 0, 0), (1.55, 1.55, .15)); put('ckf', 'rod', WHT, c + V((0, .0, 0)), (PI / 2, 0, 0), (1.4, 1.4, .1))
        for i in range(12): a = i * PI / 6; put(f'ct{i}', 'cube', INK, c + V((1.2 * sin(a), -.12, 1.2 * cos(a))), (0, a, 0), (.06, .03, .2), False)
        put('ch', 'cube', INK, c + Euler((0, m * PI / 6, 0)).to_quaternion() @ V((0, -.14, .35)), (0, m * PI / 6, 0), (.1, .03, .75), False); put('cm', 'cube', RED, c + Euler((0, m * 2 * PI, 0)).to_quaternion() @ V((0, -.18, .5)), (0, m * 2 * PI, 0), (.07, .03, 1.1), False); put('cd', 'ball', INK, c + V((0, -.2, 0)), sc=(.1, .04, .1), shadow=False)
        label('k50', '50 kWh ప్యాక్', -.95, .55, .12, WHT, BLU, pop(t, P[1] + 1.2)); label('h1', '≈ 1 గంట'.replace('≈ ', 'సుమారు '), .95, .55, .14, INK, YEL, pop(t, P[2] + 2.0)); label('hs', 'అంచనా: batterydesign.net', .95, .33, .055, WHT, INK, pop(t, P[2] + 2.3))
        rj(t, (x - 2.7, -2.0, 0), yaw=.2, rh=(.45, .15, .35 + .08 * sin(t * 7)) if who('R') else None); st(t, (x + 2.7, -2.0, 0), yaw=-.2, lh=(-.4, .1, .4) if who('M') else None); return
    if drive:
        cam(15, -6, -11.5, 2.9, 1.5, tx=-6); xx = X(15) - 6; d = max(0, t - P[7]); p = V((xx - 7 + 9.5 * d ** 1.3 * .8, -.6, 0)); car('car', p, t, 1.15, TEAL, go=d * 12); put('pk', 'cube', STEEL, p + V((0, 0, .36)), sc=(2.2, 1.5, .2)); cell('cel', p + V((.35, -.98, .55)), .85, t, mood='talk', la=LA, ra=RA)
        [put(f'dst{i}', 'ball', '#e8e2d4', p + V((-2.6 - 1.4 * ((t * 1.6 + i / 6) % 1), -.4 + .1 * i, .25 + .5 * ((t * 1.6 + i / 6) % 1))), sc=.12 + .2 * ((t * 1.6 + i / 6) % 1) * (1 - (t * 1.6 + i / 6) % 1) * 2, shadow=False) for i in range(6)]; label('zz', 'జూమ్!', 0, .72, .22, INK, YEL, pop(t, P[7]), rot=.06); return
    cam(13, 0, -10.8, 2.9, 1.9); z = 1.8; at = car('car', (x, .2, z), t, 1.25, TEAL); [put(f'la{i}', 'cube', YEL, (x + sg * 1.9, .5, z + .42), sc=(2.0, .16, .1)) for i, sg in enumerate((-1, 1))]
    pz = mix(.55, z + .30, up); put('pk', 'cube', DARK, (x, .1, pz), sc=(2.5, 1.6, .26)); put('pkl', 'cube', ALU, (x, .1, pz + .15), sc=(2.55, 1.65, .05)); line('jk', (x, .1, 0), (x, .1, pz - .1), .16, BLU); put('jkb', 'cube', DARK, (x, .1, .1), sc=(1.6, 1.2, .2)); [put(f'pe{i}', 'ball', WHT if i < 2 else INK, (x + (-.2, .2)[i % 2], -.72 - .03 * (i > 1), pz + .02), sc=(.11, .03, .1) if i < 2 else (.05, .02, .055), shadow=False) for i in range(4)]
    g = pop(t, P[4] - .1)
    if g: garland('ga', [at(1.9, -.95, 1.0), at(1.5, -1.0, .75), at(1.0, -1.0, .72), at(.6, -.95, 1.0)], .1 * g); garland('gb', [(x - 1.1, -.78, pz + .12), (x - .6, -.85, pz - .12), (x + .6, -.85, pz - .12), (x + 1.1, -.78, pz + .12)], .075 * g)
    for i in range(24): v = (t * .45 + i * .173) % 1; t > P[4] and put(f'fl{i}', 'ball', (PINK, YEL, ORG, WHT)[i % 4], (x + 3.6 * sin(i * 2.4) + .2 * sin(t * 3 + i), -1.5 + .8 * cos(i), 5.2 - 5.0 * v), sc=(.06, .06, .025), shadow=False)
    label('mh', 'శుభ ముహూర్తం!', 0, .82, .12, WHT, RED, pop(t, P[3], P[4] - .1)); label('pl', 'కారు + బ్యాటరీ = పెళ్లి!', 0, .82, .12, INK, YEL, pop(t, P[4], P[5] + .2)); on(t, P[5] + .3, P[6]) and [put(f'ua{i}', ('prism', ((-.1, 0), (.1, 0), (.1, .35), (.24, .35), (0, .65), (-.24, .35), (-.1, .35)), .06), GRN, (x + sg * 1.9, -.9, .7 + .3 * sin(t * 8)), sc=1.3, shadow=False) for i, sg in enumerate((-1, 1))]
    label('fx', 'ఫిక్స్!', 0, .82, .13, WHT, GRN, pop(t, P[6] - .5)); confetti(t, P[6] - .5, 0, .3, n=40, spread=1.4); rj(t, (x - 3.6, -2.3, hop(t, .1) if t > P[4] else 0), yaw=.2, **(UP if t > P[4] else dict(rh=(.45, .15, .35)))); st(t, (x + 3.6, -2.3, hop(t + 1, .1) if t > P[4] else 0), yaw=-.2, **(UP if t > P[4] else {}))
    if t > P[6] - .1: chitti((x + 2.0, -2.9, hop(t, .3)), 1.3, t, la=LA, ra=RA)

def s15(t, D, P):
    x = X(14); cam(14, 0, -11.4, 6.2, 1.1); n = 0
    for j, (xx, a) in enumerate(((-2.6, -.2), (2.6, P[1] - .1))):
        k = pop(t, a)
        if not k: continue
        c = V((x + xx, .4, .3)); s = .74 * k; at = tray(f'ty{j}', c, s, t, 0)
        if j == 0: [mod(f'ma{i}.', at(CX[i % 6], RY[2 - i // 6], .27), s, (BLU, '#3f8df0')[(i + i // 6) % 2]) for i in range(18)]
        else:
            for i in range(66):
                r, q = divmod(i, 22); b = P[1] + .5 + .03 * i; u = bounce(t, b, b + .3)
                if t > b: put(f'cl{i}', 'cube', COLS[(q + r) % 6], at(-2.72 + .26 * q, RY[2 - r], .52 + 2.5 * (1 - u)), sc=(.215 * s, 1.0 * s, .56 * s)); put(f'ct{i}', 'cube', ALU, at(-2.72 + .26 * q, RY[2 - r], .81 + 2.5 * (1 - u)), sc=(.22 * s, 1.0 * s, .03 * s))
    label('l1', 'సెల్ - మాడ్యూల్ - ప్యాక్', -.80, .70, .1, WHT, INK, pop(t, .2)); label('l2', 'సెల్ టు ప్యాక్ (CTP)', .80, .70, .11, INK, YEL, pop(t, P[2] - .1)); label('nw', 'కొత్త ట్రెండ్!', .8, .42, .1, WHT, RED, pop(t, P[1], P[2] - .2), rot=.06)
    label('ho', 'డైరెక్ట్ హాస్టల్!', .80, .39, .12, WHT, PUR, pop(t, P[3] + 1.0, P[4] - .1), rot=.05); label('g1', 'తక్కువ భాగాలు', .80, .39, .1, WHT, GRN, pop(t, P[4] + .4)); label('g2', 'ఎక్కువ ఎనర్జీ!', 1.05, -.42, .12, INK, YEL, pop(t, P[5] + .5)); t > P[5] and [bolt(f'be{i}', (x + 1.2 + .7 * i, -.6, 1.9 + .15 * sin(t * 7 + i)), .7 * pop(t, P[5] + .2 + .1 * i), .1) for i in range(5)]
    rj(t, (x - .55, -3.4, 0), rh=(.45, .15, .35 + .08 * sin(t * 7)) if who('R') else None); st(t, (x + .55, -3.4, 0), rh=(.4, .1, .45) if who('M') else None, lh=(-.18, .2, .5) if not who('M') else None)

def s16(t, D, P):
    x = X(15); cam(15, 0, -11.8, 2.9, 1.75); car('car', (x + .0, .6, 0), t, 1.2, TEAL); done = t > P[-1]
    rj(t, (x - 2.3, -2.7, hop(t, .15) if done else 0), rh=(.36, .05, .5 + .06 * sin(t * 10)) if who('R') or done else None, lh=(-.35, 0, .5) if done else None); st(t, (x + 2.3, -2.7, hop(t + .5, .15) if done else 0), **(UP if who('M') or done else {})); chitti((x + .1, -3.0, hop(t, .22)), 1.3, t, la=(-.52, -.05, .8 + .12 * sin(t * 12)), ra=(.52, -.05, .8 - .12 * sin(t * 12)))
    for i, s_ in enumerate(('టెస్టింగ్', 'వెల్డింగ్', 'BMS', 'కూలింగ్', 'సీలింగ్')): a = .3 + .35 * i; k = pop(t, a, P[2] - .15); label(f'rc{i}', s_, -1.2 + .6 * i, .72, .085, WHT, (BLU, RED, PUR, '#1b87b8', '#d8327f')[i], k); tick(f'rt{i}', -1.2 + .6 * i, .50, .055, pop(t, a + .2, P[2] - .15))
    k = pop(t, P[2], P[3] - .1); label('cm', 'కామెంట్ చేయండి!', 0, .66, .15, INK, WHT, k); k and [hud(f'cd{i}', ('card', 2, 2, 1), TEAL, -.12 + .12 * i, .40, .035 * k * (1 + .4 * sin(t * 8 - i)), layer=4) for i in range(3)]
    k = pop(t, P[3], P[4] - .1); label('lk', 'లైక్ చేయండి!', 0, .62, .16, WHT, BLU, k, rot=.03 * sin(t * 9)); subs(t, P[4] - .05, P[4] + 1.7, 0, .72)
    e = pop(t, P[-1] + .3); label('cr1', 'Voice: Sarvam AI', 0, -.72, .06, WHT, INK, e, layer=6); label('cr2', 'Facts: batterydesign.net  •  PEM RWTH Aachen / VDMA  •  Simplified for learning', 0, -.88, .042, WHT, INK, e, layer=6)

STEPS = {4: 'ఎంట్రన్స్ ఎగ్జామ్', 5: 'క్లీనింగ్, స్టాకింగ్', 6: 'బస్‌బార్ వెల్డింగ్', 7: 'BMS', 9: 'ట్రే, కూలింగ్', 10: 'మాడ్యూల్స్ ఫిట్టింగ్', 11: 'హై వోల్టేజ్', 12: 'సీలింగ్, లీక్ టెస్ట్', 13: 'ఫైనల్ టెస్ట్'}; NUM = {4: 1, 5: 2, 6: 3, 7: 4, 9: 5, 10: 6, 11: 7, 12: 8, 13: 9}
def overlay(i, t, end, P, C):
    if i not in STEPS: return
    a = mix(-1.6, 0, ss(t, -.1, .3)) - 1.6 * ss(t, end - .3, end); _, w, h = text('stp', STEPS[i], WHT); w = round(w * .08 + .2, 3); y = -.86
    hud('sb', ('card', w, .17, .05), INK, -1.54 + w / 2 + a, y, layer=8); hudtext('stp', STEPS[i], -1.51 + w / 2 + a, y, .08, WHT, layer=9); hud('sn', ('card', .22, .22, .11), YEL, -1.58 + a, y, layer=10); hudtext('sm', str(NUM[i]), -1.58 + a, y, .13, INK, layer=11)

SFX = [(1, 0, .2, 'pop'), (1, 2, 0, 'pop'), (1, 3, 0, 'whoosh'), (1, 5, .1, 'whoosh'), (1, 5, .6, 'ding'), (1, 7, 0, 'ding'), (2, 0, .1, 'pop'), (2, 1, .4, 'pop'), (2, 2, .7, 'pop'), (2, 2, 1, 'pop'), (2, 3, .9, 'pop'), (2, 4, 1.3, 'click'), (2, 4, 1.4, 'ding'), (3, 1, 0, 'pop'), (3, 2, 0, 'pop'), (3, 3, 0, 'pop'), (3, 4, -.1, 'whoosh'), (3, 4, 1.9, 'pop'), (3, 5, .3, 'pop'), (3, 6, .3, 'ding'),
       (4, 0, 0, 'whoosh'), (4, 1, 0, 'pop'), (4, 2, 0, 'click'), (4, 2, .8, 'click'), (4, 4, -.1, 'whoosh'), (4, 5, .3, 'thud'), (4, 6, 0, 'whoosh'), (4, 8, .4, 'ding'), (5, 0, 0, 'whoosh'), (5, 1, 0, 'pop'), (5, 2, 0, 'pop'), (5, 4, 0, 'whoosh'), (5, 4, .7, 'thud'), (5, 6, 0, 'pop'), (5, 7, 0, 'pop'), (5, 8, .6, 'ding'), (6, 0, 0, 'whoosh'), (6, 2, 0, 'drill'), (6, 3, 0, 'ding'), (6, 5, 0, 'pop'), (6, 6, 0, 'pop'), (6, 7, .2, 'thud'), (6, 8, 1.3, 'ding'),
       (7, 0, 0, 'whoosh'), (7, 1, 0, 'ding'), (7, 2, 0, 'pop'), (7, 3, 0, 'pop'), (7, 3, .7, 'pop'), (7, 5, 0, 'whoosh'), (7, 6, .9, 'thud'), (8, 0, 0, 'pop'), (8, 1, 1, 'thud'), (8, 4, .1, 'ding'), (9, 0, .5, 'thud'), (9, 1, 1.3, 'pop'), (9, 2, 0, 'pop'), (9, 3, 0, 'whoosh'), (9, 4, 0, 'pop'), (9, 5, .8, 'click'), (10, 0, .9, 'pop'), (10, 2, 0, 'ding'), (10, 3, 0, 'drill'), (10, 4, 0, 'pop'), (10, 4, 1.2, 'pop'),
       (11, 0, .8, 'thud'), (11, 1, .5, 'thud'), (11, 2, 0, 'whoosh'), (11, 3, 0, 'thud'), (11, 4, .3, 'pop'), (11, 4, 1.4, 'pop'), (11, 5, .9, 'thud'), (11, 5, 1.8, 'ding'), (11, 6, .4, 'pop'), (11, 6, 1, 'pop'), (11, 7, 2.3, 'thud'), (12, 1, 0, 'whoosh'), (12, 1, 2.2, 'thud'), (12, 2, 0, 'pop'), (12, 3, 0, 'whoosh'), (12, 4, 0, 'ding'), (12, 5, 0, 'pop'), (12, 5, 1.1, 'pop'), (12, 6, .3, 'ding'),
       (13, 1, 0, 'pop'), (13, 2, .4, 'pop'), (13, 2, 1.15, 'pop'), (13, 2, 1.9, 'pop'), (13, 4, 0, 'ding'), (13, 5, .7, 'thud'), (13, 5, .85, 'ding'), (14, 1, 1.2, 'pop'), (14, 2, 2.0, 'ding'), (14, 3, 0, 'pop'), (14, 4, 0, 'ding'), (14, 5, .2, 'drill'), (14, 6, -.5, 'thud'), (14, 7, 0, 'whoosh'), (15, 1, 0, 'whoosh'), (15, 2, 0, 'pop'), (15, 3, 1, 'pop'), (15, 4, .4, 'pop'), (15, 5, .5, 'ding'),
       (16, 2, 0, 'pop'), (16, 3, 0, 'pop'), (16, 4, 0, 'pop'), (16, 4, 1.7, 'click'), (16, 4, 1.8, 'ding'), (16, 6, .3, 'whoosh')]
SFX += [(6, 1, .95 + .18 * i, 'click') for i in range(5)] + [(9, 4, .1 + .29 * i, 'click') for i in range(9)] + [(10, 1, .35 + .52 * i, 'thud') for i in range(9)] + [(16, 0, .3 + .35 * i, 'pop') for i in range(5)] + [(5, 3, .55 + .13 * i, 'click') for i in range(9)]
if __name__ == '__main__': run(sys.argv[1], S, [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16], 'voice_pack_te', SFX, False, build, overlay, hold=4.5, tails={14: 1.9, 1: .9}, only=[int(v) for v in sys.argv[2].split(',')] if len(sys.argv) > 2 else None)
