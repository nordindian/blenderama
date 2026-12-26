# SPDX-License-Identifier: GPL-3.0-or-later
"""Props of the series, on top of the sets of the solar film (world.py). Things face the camera (-y); q turns flat things: SOUTH = upright, FLAT = lying on a table."""
from world import *
import core
X = dict; FLAT = Quaternion(); LEANING = Quaternion((1, 0, 0), math.radians(62))
def on(loc, q, s): q = quat(q); loc = V(loc); return lambda x, y, d=.0: loc + q @ V((x * s, y * s, d * s))      # a point on a flat thing
def note(s, t, t0=-9, t1=1e9, y=-.915): tag(s, 0, y, .055, WHT, INK, pop(t, t0, t1), 6)
def source(s, t, t0=-9, t1=1e9): tag('स्रोत: ' + s, 0, -.925, .042, INK, '#e8edf3', pop(t, t0, t1), 6)
def head(s, t, t0=-9, t1=1e9, fg=INK, bg=YEL, y=.82, size=.125, x=0): tag(s, x, y, size, fg, bg, pop(t, t0, t1))
def bounce_up(t, t0): u = cl((t - t0) / .55); return (1 - (1 - u) ** 3 + .10 * math.sin(PI * cl((u - .45) / .55)) if u < 1 else 1.) if t > t0 else 0.
def drop(t, t0, h=3., d=.42): u = cl((t - t0) / d); return h * (1 - u * u) if u < 1 else .10 * h * math.sin(PI * cl((t - t0 - d) / .22)) * .3

def bill(n, loc, q, s=1, amount=4000, col=RED, title='बिजली बिल'):
    """An electricity bill, .62 x .84 m at s=1, facing +z of q; the amount always fits."""
    q = quat(q); f = on(loc, q, s); a = inr(amount); put(n + 'p', 'cube', '#ffffff', f(0, 0), q, (.62 * s, .84 * s, .012 * s)); put(n + 'h', 'cube', BLU, f(0, .345, .012), q, (.62 * s, .15 * s, .012 * s)); text3(n, title, WHT, f(0, .345, .022), q, .085 * s)
    for i, (y, w) in enumerate(((.20, .46), (.14, .36), (-.22, .46), (-.28, .40), (-.34, .30))): put(f'{n}l{i}', 'cube', '#c7d0dc', f(-.23 + w / 2, y, .012), q, (w * s, .026 * s, .008 * s), False)
    text3(n, a, col, f(0, -.04, .02), q, min(.165, .53 / core.text(nm('3', a, col), a, col)[1]) * s)

# ---------- the table and what lies on it ----------
def table(ox=0, x=0, y=-1.2, w=3.0, d=1.0, z=.92, col='#a86f3f'):
    static(f'tb{ox}', 'cube', col, (ox + x, y, z - .04), sc=(w, d, .08)); static(f'tc{ox}', 'cube', '#e9c48f', (ox + x, y, z + .003), sc=(w - .12, d - .12, .006), shadow=False)
    for i, (a, b) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))): static(f'tl{ox}{i}', 'cube', '#8a5a32', (ox + x + a * (w / 2 - .12), y + b * (d / 2 - .1), z / 2 - .04), sc=(.09, .09, z - .06))
def calc(n, loc, q=LEANING, s=1, show='', col='#7dffb0', press=-1):
    """Raju's orange pocket calculator, .46 x .70 at s=1."""
    q = quat(q); f = on(loc, q, s); put(n + 'b', 'cube', ORG, f(0, 0), q, (.46 * s, .70 * s, .07 * s)); put(n + 'e', 'cube', '#c9601a', f(0, 0, -.02), q, (.49 * s, .73 * s, .05 * s)); put(n + 'd', 'cube', '#16302a', f(0, .22, .036), q, (.39 * s, .17 * s, .012 * s), False)
    if show: k = min(.12, .34 / max(1e-6, core.text(nm('3', show, col), show, col)[1])); text3(n + 'v', show, col, f(0, .22, .046), q, k * s)
    for i in range(16):
        x, y = -.14 + .0933 * (i % 4), .06 - .105 * (i // 4); dn = .012 if i == press else 0; put(f'{n}k{i}', 'cube', '#ffffff' if i % 4 < 3 else '#ffd9b8', f(x, y, .045 - dn), q, (.072 * s, .078 * s, .03 * s), False)
def phone(n, loc, q=LEANING, s=1, lines=(), title='मोहल्ला ग्रुप', send=1., head_='#12805c'):
    """A phone with a chat or an app, .40 x .78 at s=1. lines = [(text, height on the screen, size, colour, bubble colour or None), ...]"""
    q = quat(q); f = on(loc, q, s); put(n + 'b', 'cube', INK, f(0, 0), q, (.42 * s, .80 * s, .045 * s)); put(n + 's', 'cube', '#eef3ee' if head_ else '#101a2b', f(0, 0, .02), q, (.385 * s, .74 * s, .012 * s), False)
    if head_: put(n + 'h', 'cube', head_, f(0, .325, .024), q, (.385 * s, .09 * s, .012 * s), False); text3(n + 'ht', title, WHT, f(0, .325, .034), q, .048 * s)
    for j, (tx, y, sz, c, bub) in enumerate(lines):
        w = core.text(nm('3', tx, c), tx, c)[1] * sz
        if bub: put(f'{n}u{j}', ('card', round(w + .05, 2), round(sz * 1.75 * (1 + tx.count('\n') * .8), 2), .025), bub, f(0, y, .030), q, s, False)
        text3(f'{n}l{j}', tx, c, f(0, y, .036), q, sz * s)
    if send: put(n + 'g', 'rod', '#1fa35c', f(.145, -.31, .024), q, (.042 * s * send, .042 * s * send, .012 * s), False); put(n + 'ga', 'tri', WHT, f(.148, -.31, .040), q, .036 * s * send, False)
def remote(n, loc, q=LEANING, s=1, show='24', col='#7dffb0'):
    q = quat(q); f = on(loc, q, s); put(n + 'b', 'cube', '#f4f6f8', f(0, 0), q, (.20 * s, .56 * s, .06 * s)); put(n + 'd', 'cube', '#16302a', f(0, .16, .032), q, (.155 * s, .13 * s, .01 * s), False); text3(n + 'v', show, col, f(0, .16, .040), q, .095 * s)
    for i, (x, y, c) in enumerate(((0, .04, ORG), (-.045, -.05, '#93a0ae'), (.045, -.05, '#93a0ae'), (-.045, -.13, '#93a0ae'), (.045, -.13, '#93a0ae'))): put(f'{n}k{i}', 'rod', c, f(x, y, .03), q, (.028 * s, .028 * s, .016 * s), False)
SAMOSA = Kit([('b', 'cone', '#d98a2b', (0, 0, 0), (0, 0, 0), (.115, .085, .17)), ('c', 'ball', '#c77920', (0, 0, .015), (0, 0, 0), (.118, .088, .035)), ('e', 'cube', '#b96a18', (0, -.05, .07), (.42, 0, 0), (.006, .012, .12))])
def plate(n, loc, k, s=1, seed=0, r=.34):
    """A plate with k samosas."""
    loc = V(loc); put(n + 'p', 'rod', '#eef2f6', loc, sc=(r * s, r * s, .02 * s)); put(n + 'q', 'rod', '#cfd7e0', loc + V((0, 0, .012 * s)), sc=(r * .8 * s, r * .8 * s, .012 * s), shadow=False); P = [(0, 0, 0)] + [(.2 * math.cos(a), .2 * math.sin(a), 0) for a in np.arange(6) * PI / 3] + [(.10 * math.cos(a), .10 * math.sin(a), .13) for a in np.arange(3) * PI * 2 / 3 + .5] + [(0, 0, .26)]
    order = [1, 3, 5, 2, 4, 6, 0, 7, 8, 9, 10]
    for j in range(min(int(k), 11)): x, y, z = P[order[j]]; SAMOSA.put(f'{n}s{j}', loc + V((x * s, y * s, .025 * s + z * s)), j * 1.3 + seed, s)
def bowl(n, loc, col='#4f9a3a', s=1): loc = V(loc); put(n + 'b', 'dome', '#dfe5ec', loc + V((0, 0, .09 * s)), (PI, 0, 0), (.12 * s, .12 * s, .09 * s)); put(n + 'c', 'rod', col, loc + V((0, 0, .092 * s)), sc=(.105 * s, .105 * s, .012 * s), shadow=False)
def sweets(n, loc, s=1):
    Kit([B('b', '#e85d9e', 0, 0, .05, .42, .32, .10), B('i', '#fff3df', 0, 0, .101, .38, .28, .004)] + [(f'l{i}', 'ball', '#ffb03a', (-.12 + .12 * (i % 3), -.065 + .13 * (i // 3), .13), (0, 0, 0), .055) for i in range(6)]).put(n, loc, 0, s)
def finger(n, tip, s=1, down=0.):
    """A big flat pointing hand (a graphic), the tip of its finger at `tip`, drawn in 3D facing the camera."""
    q = R.cam_mat.to_quaternion(); f = lambda x, y, d: V(tip) + q @ V((x * s, y * s, d * s)); c = '#f2b48c'; put(n + 'a', ('card', .10, .34, .05), c, f(0, -.17 + .0, .10), q, s, False); put(n + 'b', ('card', .30, .26, .08), c, f(.09, -.42, .10), q, s, False); put(n + 'c', ('card', .20, .20, .02), BLU, f(.09, -.60, .11), q, s, False)
    for i in range(3): put(f'{n}k{i}', ('card', .065, .15, .03), '#e39f75', f(.085 + .07 * i, -.33, .11 + .004 * i), q, s, False)

# ---------- things in a home ----------
FRIDGE = Kit([B('b', '#8fc3de', 0, 0, .92, .78, .70, 1.78), B('u', '#a9d6ec', 0, -.36, 1.48, .74, .04, .60), B('l', '#a9d6ec', 0, -.36, .60, .74, .04, 1.10), B('h', '#5b6678', -.29, -.40, 1.42, .035, .04, .34), B('g', '#5b6678', -.29, -.40, .86, .035, .04, .42), B('f', '#5b6678', 0, 0, .02, .7, .6, .05)])
def fridge(n, loc, s=1, yaw=0): FRIDGE.put(n, loc, yaw, s)
def ac(n, loc, s=1, show=None, work=0., t=0, q=None, col='#7dffb0'):
    """Indoor unit of a split AC, 1.5 wide. work 0..1: how much cold air streams out."""
    loc = V(loc); Kit([B('b', '#f7f9fb', 0, 0, 0, 1.5, .28, .46), B('v', '#aab4c0', 0, -.13, -.17, 1.3, .05, .05), B('s', '#dfe5ec', 0, -.142, .02, 1.42, .01, .02)]).put(n, loc, 0, s)
    if show: text3(n + 't', show, '#1f8f57', loc + V((.5 * s, -.150 * s, .10 * s)), size=.15 * s)
    for j in range(round(9 * min(1, work))): u = (t * (.8 + .7 * work) + j * .37) % 1; k = math.sin(PI * u); put(f'{n}w{j}', 'ball', '#6cc8ff', loc + V(((-.55 + (j * 5 % 9) * .137) * s, (-.15 - .75 * u) * s, (-.25 - .95 * u) * s)), (.75, 0, 0), (.026 * s * k, .02 * s * k, .15 * s * k), False)
def fan(n, loc, t, s=1, speed=1., angle=None):
    """A ceiling fan; `angle` overrides the turning."""
    loc = V(loc); a = t * 9 * speed if angle is None else angle; put(n + 'r', 'rod', '#8794a3', loc + V((0, 0, .06 * s)), sc=(.025 * s, .025 * s, .5 * s)); put(n + 'm', 'rod', '#8a5a32', loc + V((0, 0, -.05 * s)), sc=(.15 * s, .15 * s, .13 * s)); put(n + 'c', 'dome', '#c98d52', loc + V((0, 0, -.05 * s)), (PI, 0, 0), (.13 * s, .13 * s, .06 * s))
    for i in range(3): b = a + i * 2 * PI / 3; q = Quaternion((0, 0, 1), b) @ Quaternion((1, 0, 0), .20); put(f'{n}b{i}', ('card', .78, .20, .06), '#b97c43', loc + Quaternion((0, 0, 1), b) @ V((.50 * s, 0, 0)), q, s); put(f'{n}a{i}', 'cube', '#8794a3', loc + Quaternion((0, 0, 1), b) @ V((.17 * s, 0, .0)), q, (.12 * s, .05 * s, .02 * s))
def lamp(n, loc, on_=1, s=1):
    """A bulb hanging on its wire from the ceiling."""
    loc = V(loc); put(n + 'w', 'rod', INK, loc, sc=(.012 * s, .012 * s, .8 * s)); put(n + 'h', 'rod', '#5b6678', loc + V((0, 0, -.08 * s)), sc=(.05 * s, .05 * s, .10 * s)); put(n + 'g', 'ball', '#ffd84a' if on_ else '#c9d2dc', loc + V((0, 0, -.18 * s)), sc=(.12 * s, .12 * s, .14 * s))
    if on_: veil(n + 'a', 'ball', '#ffe88a', loc + V((0, 0, -.18 * s)), sc=.30 * s, a=.28)
def mini(n, loc, s=1, shirt='#e8794a', yaw=0, sit_=True, hair=INK):
    """A small sitting or standing person in a model room."""
    z = .30 if sit_ else .55; P = [('h', 'ball', '#ffffff', (0, 0, z + .50), (0, 0, 0), .155), ('k', 'dome', hair, (0, .02, z + .545), (-.25, 0, 0), (.163, .163, .125)), ('t', 'rod', shirt, (0, 0, z), (0, 0, 0), (.085, .07, .34)), ('e', 'ball', INK, (-.055, -.142, z + .52), (0, 0, 0), .018), ('f', 'ball', INK, (.055, -.142, z + .52), (0, 0, 0), .018), ('m', 'smile', INK, (0, -.147, z + .47), (0, 0, 0), (.05, .12, .05))]
    for i, g in enumerate((-1, 1)): P += [(f'a{i}', 'rod', INK, (g * .10, 0, z + .02), (0, g * .25, 0), (.026, .026, .28))] + ([(f'l{i}', 'rod', INK, (g * .05, -.02, z), (PI / 2, 0, 0), (.032, .032, .24)), (f's{i}', 'rod', INK, (g * .05, -.25, .02), (0, 0, 0), (.032, .032, .28))] if sit_ else [(f'l{i}', 'rod', INK, (g * .05, 0, .02), (0, 0, 0), (.032, .032, z))])
    Kit(P).put(n, loc, yaw, s)
ROOMLET = Kit([B('f', '#c58b55', 0, 0, .04, 2.9, 2.0, .10), B('w', '#ffe9c9', 0, 1.0, 1.05, 2.9, .10, 2.1), B('l', '#ffdcae', -1.45, 0, 1.05, .10, 2.0, 2.1), B('o', '#fff6e6', -1.45, -.98, 1.05, .13, .05, 2.1), B('t', '#d9683a', 0, .99, 2.13, 3.06, .16, .08), B('u', '#d9683a', -1.45, 0, 2.13, .16, 2.06, .08),
               B('n', '#ffffff', -1.39, .1, 1.25, .04, .86, .80), B('g', '#a9dcf5', -1.365, .1, 1.25, .03, .74, .68), B('m', '#ffffff', -1.35, .1, 1.25, .03, .04, .70), B('s', '#5aa0b8', .15, .35, .27, 1.25, .55, .36), B('c', '#4a8ca3', .15, .62, .52, 1.25, .16, .50), B('p', '#4a8ca3', -.50, .35, .38, .12, .55, .42), B('q', '#4a8ca3', .80, .35, .38, .12, .55, .42), B('r', '#f3c9b0', .15, -.42, .095, 1.5, .8, .01)])
def roomlet(n, loc, s=1, people=1, shirt='#e8794a'):
    """A model of a room: floor, two walls, a window on the left, a sofa. AC and people are put in by the scene."""
    ROOMLET.put(n, loc, 0, s); loc = V(loc)
    for i in range(people): mini(f'{n}p{i}', loc + V(((.15 + (i - (people - 1) / 2) * .42) * s, .22 * s, .18 * s)), s, (shirt, '#7a5cc0', '#1fa35c', '#e85d9e')[i % 4])
def night(a=.40, col='#0c1b4d'): hudveil('night', col, a)
def moon(hx, hy, r=.5, d=14):
    k = R.K * d; p = R.cam_mat @ V((hx * k, hy * k, -d)); q = R.cam_mat.to_quaternion(); put('moon', 'ball', '#fff3c4', p, sc=r * d / 25, shadow=False); [put(f'moonc{i}', 'ball', '#e6d79a', p + q @ V((x * r * d / 25, y * r * d / 25, r * d / 25 * .82)), sc=(z * r * d / 25,) * 3, shadow=False) for i, (x, y, z) in enumerate(((-.3, .25, .2), (.25, -.1, .26), (-.1, -.4, .15)))]
def leaf(n, loc, q, s, top, big, col=BLU, fg=WHT, big_col=INK, size=.30):
    """One page of a tear-off calendar, .8 x .9."""
    q = quat(q); f = on(loc, q, s); put(n + 'p', 'cube', '#ffffff', f(0, 0), q, (.80 * s, .90 * s, .02 * s)); put(n + 'h', 'cube', col, f(0, .335, .008), q, (.80 * s, .23 * s, .02 * s), False); text3(n + 't', top, fg, f(0, .335, .024), q, .14 * s); text3(n + 'b', big, big_col, f(0, -.09, .014), q, size * s)
def board(n, loc, w, h, rows, s=1, q=SOUTH, top=None, col=PAPER):
    """A sheet of paper with lines of text: rows = [(text, x, y, size, colour, align), ...], x and y from the middle."""
    q = quat(q); f = on(loc, q, s); put(n + 'e', 'cube', INK, f(0, 0, -.01), q, ((w + .04) * s, (h + .04) * s, .02 * s)); put(n + 'p', 'cube', col, f(0, 0), q, (w * s, h * s, .024 * s), False)
    if top: put(n + 'h', 'cube', top[1], f(0, h / 2 - .11, .004), q, (w * s, .22 * s, .024 * s), False); text3(n + 'ht', top[0], WHT, f(0, h / 2 - .11, .022), q, .12 * s)
    for i, (tx, x, y, sz, c, al) in enumerate(rows):
        if sz < .004: continue
        ww = core.text(nm('3', tx, c), tx, c)[1] * sz; text3(f'{n}r{i}', tx, c, f(x + {'l': ww / 2, 'c': 0, 'r': -ww / 2}[al], y, .018), q, sz * s)
def strike(n, a, b, t, t0, col=RED, w=.02, d=.25):
    if t > t0: a, b = V(a), V(b); line(n, a, a.lerp(b, ss(t, t0, t0 + d)), w, col, False)
def beam(n, a, b, t, col=GRN, k=5):
    """Signal waves of a remote on their way."""
    a, b = V(a), V(b); q = V((0, 0, 1)).rotation_difference(b - a)
    for i in range(k): u = (t * 1.4 + i / k) % 1; put(f'{n}{i}', 'ball', col, a.lerp(b, u), q, V((1, 1, .3)) * (.03 + .05 * u) * math.sin(PI * u), False)
def countdown(t, t0, d=2., x=1.45, y=.0):
    """A quiet 'your turn' clock while the viewer thinks."""
    if not t0 < t < t0 + d: return
    n = math.ceil(t0 + d - t); s = pop(t, t0) * (1 + .12 * math.sin(PI * ((t - t0) % 1))); hud('cdr', 'ball', YEL, x, y, .19 * s, 0, 9); T(str(n), x, y, .24, INK, s, layer=30, k='cd')

# ---------- other people: they never speak ----------
import raju as _r; from raju import raju
class Friend(_r.Raju):
    """Somebody else with the same bones. look: bun, scarf, cap, helmet, moustache, glasses; shirt: a colour."""
    def __init__(s, n, shirt='#e85d9e', look=()): super().__init__(); s.n = n; s.shirt = shirt; s.looks = look
    def pose(s, t):
        a = super().pose(t); q, h = s.q, s.head; n = s.n; up = V((0, 0, 1)); hip = s.sh + (s.back - s.sh) * 0 - up * .46
        line(n + '.shirt', hip, s.sh + up * .03, .105, s.shirt); put(n + '.sb', 'ball', s.shirt, s.sh + up * .02, q, (.15, .11, .075))
        if 'bun' in s.looks: put(n + '.bun', 'ball', INK, h + q @ V((0, .22, .17)), q, .13); put(n + '.bind', 'ball', '#e03131', h + q @ V((0, -.268, .125)), q, .017, False)
        if 'long' in s.looks: put(n + '.long', 'ball', INK, h + q @ V((0, .13, -.12)), q, (.25, .16, .27))
        if 'cap' in s.looks: put(n + '.cap', 'dome', s.shirt, h + q @ V((0, .01, .12)), q @ Quaternion((1, 0, 0), -.15), (.30, .30, .20)); put(n + '.peak', 'ball', s.shirt, h + q @ V((0, -.27, .15)), q, (.17, .15, .02))
        if 'helmet' in s.looks: put(n + '.hat', 'dome', YEL, h + q @ V((0, .01, .09)), q @ Quaternion((1, 0, 0), -.12), (.32, .33, .26)); put(n + '.rim', 'rod', '#e0a100', h + q @ V((0, .0, .08)), q @ Quaternion((1, 0, 0), -.12), (.355, .375, .025))
        if 'moustache' in s.looks: [put(f'{n}.mu{i}', 'ball', INK, h + q @ V((g * .05, -.262, -.055)), q @ Quaternion((0, 1, 0), g * .35), (.062, .02, .022), False) for i, g in enumerate((-1, 1))]
        if 'glasses' in s.looks: [put(f'{n}.gl{i}r', ('card', .13, .10, .03), '#2470e0', h + q @ V((g * .092, -.30, .05)), q @ SOUTH, 1, False) for i, g in enumerate((-1, 1))] and None
        return a

# ---------- the end of every episode ----------
def endcard(c, D):
    plaza(0); k = c('सब्सक्राइब'); raju.play([(0, 0, X(x=-1.45, y=-1.2, rh='up', lh='hip', mouth='grin', brow=.8)), (.3, .4, X(rh='open', look=.35, gaze=(.6, .2))), (k - .1, .35, X(rh='point', look=.45, gaze=(.9, .1))), (k + .7, .3, X(rh='up', lh='up', look=0, gaze=(0, 0), eye=1.15))])
    def f(t):
        shots(t, D, (-1, (0, -6.6, 1.9), (0, 0, 1.45), (0, -6.2, 1.85), (0, 0, 1.45))); raju.pose(t); tag('अगला हिसाब किसका?', .52, .66, .17, INK, YEL, pop(t, -.05)); s = pop(t, c('इन्फ़ो') - .1)
        if s: card('ch', .55, .27, 1.80, .30, PAPER, s, 6, .08); card('ci', -.17, .27, .24, .17, RED, s, 8, .05, None); hud(nm('tri'), 'tri', WHT, -.165, .27, .085 * s, 0, 10); T('InfoCapsule4U', .69, .27, .15, INK, s, layer=9)
        p = k + .45; q = 1 - .1 * ss(t, p, p + .08) * (1 - ss(t, p + .14, p + .3)); done = t > p + .1; tag('सब्सक्राइब किया' if done else 'सब्सक्राइब', .55, -.05, .125, WHT, GREY if done else RED, pop(t, k - .15) * q); u = ss(t, p - .6, p - .1)
        if p - .7 < t: x, y = mix(1.5, .80, u), mix(-.55, -.10, u); hud('cu', 'arrow', WHT, x, y, .13 * q, layer=24); hud('cub', 'arrow', INK, x - .008, y + .012, .152 * q, layer=23)
        tag('आवाज़: Sarvam AI   •   उदाहरण के आँकड़े, वित्तीय सलाह नहीं', 0, -.90, .046, WHT, INK, pop(t, .3), 6); confetti('cf', (.6, .2, 1.2), t, p + .1, 50, 3.4)
    return f, [(.0, 'pop'), (c('इन्फ़ो') - .1, 'whoosh'), (p_ := k + .45, 'click'), (p_ + .1, 'tada')]
