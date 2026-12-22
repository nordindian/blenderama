# SPDX-License-Identifier: GPL-3.0-or-later
"""Raju, the same black stick figure with a white head and black hair, with a real acting rig.

raju.play([(when, how long, {what changes}), ...]) then raju.pose(t) on every frame. What can change:
  x y z yaw      place and direction (0 = towards the camera). He walks there: each foot stays planted until it takes its next step.
  lean side crouch twist shrug   body        tilt nod look   head        gaze=(right, up) eyes        brow (up) worry (slant) eye (size)
  lh rh          hands: a name from HANDS, (side, forward, up) from the shoulder, a world point, or a function of time giving one
  mouth          smile grin flat o sad wavy          shake  trembling          keep=True  walk without turning (stumble, side step)
Blinking, breathing, shifting weight, lip movement and small beats of the hands come by themselves, the last two from the voice."""
from core import *
INK_ = '#1d2433'
HANDS = dict(rest=(.24, .04, -.52), hip=(.27, .0, -.40), chin=(.05, .30, .035), scratch=(.24, -.04, .57), cheek=(.30, .10, .30), open=(.42, .26, -.10), present=(.54, .16, .06), up=(.40, .10, .46), point=(.46, .28, .30),
             hold=(.13, .40, -.14), hug=(-.06, .20, -.16), think=(-.10, .24, -.22), down=(.30, .20, -.42), fist=(.26, .34, .10), flail=(.58, -.05, .22), palm=(.34, .40, .02), brow=(.12, .24, .52))
BASE = dict(x=0, y=0, z=0, yaw=0, lean=0, side=0, crouch=0, twist=0, shrug=0, tilt=0, nod=0, look=0, gaze=(0, 0), brow=0, worry=0, eye=1, lh='rest', rh='rest', mouth='smile', shake=0)
def soft(x):                      # a small anticipation, then a small overshoot
    x = cl(x); s = x * x * (3 - 2 * x); return s - .055 * math.sin(PI * cl(x / .3)) * (x < .3) + .05 * math.sin(PI * cl((x - .7) / .3)) * (x > .7)
def fwd(y): return V((math.sin(y), -math.cos(y), 0))
def rgt(y): return V((math.cos(y), math.sin(y), 0))
def feet_at(p, y): return [V((p[0], p[1], 0)) + rgt(y) * sg * .15 for sg in (-1, 1)]

class Raju:
    n = 'raju'
    def __init__(s): s.voice = lambda t, soft=False: 0.; s.ground = None
    def play(s, keys, ox=0):
        s.ox = ox; s.keys = []; st = dict(BASE); st.update(keys[0][2]); st = {k: v for k, v in st.items() if k != 'keep'}; busy = -9
        s.keys.append(dict(t=-99, d=.01, a=st, b=st, walk=None))
        for t, d, ch in keys[1:]:
            a = s._state(t); keep = ch.get('keep'); b = {**s.keys[-1]['b'], **{k: v for k, v in ch.items() if k != 'keep'}}; p, q = V((a['x'], a['y'], 0)), V((b['x'], b['y'], 0)); D = (q - p).length; w = None
            if D > .02 or abs(b['yaw'] - a['yaw']) > .12:
                assert t >= busy - .001, f'step at {t} starts before the last one ends at {busy}'; busy = t + d
                w = s._plan(p, q, a['yaw'], b['yaw'], D, keep); b0 = s.keys[-1]['b']
            s.keys.append(dict(t=t, d=d, a=a, b=b, walk=w))
    def _plan(s, p, q, y0, y1, D, keep):
        """Footsteps as (foot, from, to, yaw from, yaw to, start, end), start and end being shares of the way."""
        F = feet_at(p, y0); E = feet_at(q, y1); Y = [y0, y0]; out = []
        if D < .45: n = 0
        else: n = max(2, round(D / .46))
        h = math.atan2(q.x - p.x, p.y - q.y) if D > .02 and not keep else y1
        while h - y0 > PI: h -= 2 * PI
        while h - y0 < -PI: h += 2 * PI
        first = 0 if (q - p).dot(rgt(y0)) < 0 or n else 1; m = n + 1 if n else 2
        for j in range(1, m + 1):
            f = (first + j) % 2; last = j >= m - 1
            to = E[f] if last else p + (q - p) * (j / n) + rgt(h) * (.11 if f else -.11); yt = y1 if last else h
            out.append((f, F[f].copy(), V(to), Y[f], yt, (j - 1) / m, j / m)); F[f] = V(to); Y[f] = yt
        return dict(p=p, q=q, y0=y0, y1=y1, h=h, n=n, steps=out)
    def _state(s, t):
        k = [k for k in s.keys if t >= k['t']][-1]; x = cl((t - k['t']) / k['d']); e = soft(x); u = x if k['walk'] and k['walk']['n'] else x * x * (3 - 2 * x); out = {}
        for n, b in k['b'].items():
            a = k['a'][n]
            if n in ('lh', 'rh'): out[n] = b if x >= 1 else ('mix', a, b, e)
            elif n == 'mouth': out[n] = b
            elif n == 'gaze': out[n] = (mix(a[0], b[0], min(1, x * 3)), mix(a[1], b[1], min(1, x * 3)))      # eyes move first
            else: out[n] = a + (b - a) * (u if n in 'xyz' else cl(x * 1.5) if n in ('look', 'eye', 'brow') else e)
        return out
    def _hand(s, h, sg, c, t):
        if isinstance(h, tuple) and h and h[0] == 'mix': return s._hand(h[1], sg, c, t).lerp(s._hand(h[2], sg, c, t), h[3])
        if callable(h): return V(h(t))
        if isinstance(h, V): return h
        o = HANDS[h] if isinstance(h, str) else h; o = V((o[0] * (sg if isinstance(h, str) else 1), o[1], o[2]))
        if h != 'rest': o.z += .05 * s.voice(t, True) + .008 * math.sin(t * 2.3 + sg); o.x += sg * .02 * s.voice(t, True)
        return s.sh + c[0] * o.x + c[1] * o.y + V((0, 0, 1)) * o.z

    def pose(s, t):
        for k in s.keys:                        # a jump to another set happens in the very frame in which the camera cuts
            if k['d'] == .02: c = min(CUTS, key=lambda c: abs(c - k['t'])); assert abs(c - k['t']) < .1, f"jump at {k['t']} without a cut"; k['t'], k['d'] = c - .002, .001
        n = s.n; I = INK_; k = [k for k in s.keys if t >= k['t']][-1]; a = s._state(t); w = k['walk']; x = cl((t - k['t']) / k['d']); O = V((s.ox, 0, 0)); g = s.ground or (lambda p: a['z']); up = V((0, 0, 1)); talk = s.voice(t); beat = s.voice(t, True)
        # ----- feet: planted, or on the way to the next print
        if w:
            F = [None, None]; yaw = a['yaw']; walking = 1 if w['n'] else 0; stance = 0
            for f in (0, 1):
                S = [q for q in w['steps'] if q[0] == f]; pos, y, lift = S[0][1], S[0][3], 0
                for q in S:
                    u = cl((x - q[5]) / (q[6] - q[5]))
                    if x >= q[5]:
                        v = u * u * (3 - 2 * u); pos = q[1].lerp(q[2], v); y = mix(q[3], q[4], v); lift = math.sin(PI * u) * (.13 if w['n'] else .06)
                        if 0 < u < 1: stance = 1 if f == 0 else -1
                F[f] = (pos, y, lift)
            if w['n']:
                yaw = mix(mix(w['y0'], w['h'], ss(x, 0, .16)), w['y1'], ss(x, .80, 1)); m = len(w['steps']); bob = abs(math.sin(PI * x * m)) * .03 - .03; shift = math.sin(PI * ((x * m) % 1)) * stance * .035; swing = math.sin(PI * (x * m - .5)) * (-1) ** int(w['steps'][0][0] == 0) * ss(x, 0, .1) * (1 - ss(x, .9, 1)); a['lean'] += .07 * ss(x, 0, .1) * (1 - ss(x, .85, 1))
            else: bob = -.02 * math.sin(PI * x); shift = stance * .03; swing = 0
        else:
            y = k['b']['yaw']; F = [(p, y, 0) for p in feet_at((k['b']['x'], k['b']['y']), y)]; yaw = a['yaw']; walking = 0; bob = swing = 0; shift = .028 * math.sin(t * .9 + 1)
        f, r = fwd(yaw), rgt(yaw); mid = V((a['x'], a['y'], 0)); breath = .006 * math.sin(t * 2.4); ft = [p + O + up * (g(p + O) + lift + .04) for p, _, lift in F]
        base = (ft[0].z + ft[1].z) / 2 - .04 - (F[0][2] + F[1][2]) / 2 if s.ground else a['z']
        hip = mid + O + up * (base + .80 - a['crouch'] * .42 + bob + breath) + r * (shift - a['side'] * .10) - f * (a['crouch'] * .12 + a['lean'] * .10)
        spine = (up * math.cos(a['lean']) + f * math.sin(a['lean']) + r * math.sin(a['side'])).normalized(); cy = yaw + a['twist'] + swing * .10; cf, cr = fwd(cy), rgt(cy); chest = hip + spine * .56; sh = hip + spine * .50; s.sh = sh; hd = chest + spine * .22 + up * .06
        for i, sg in enumerate((-1, 1)):
            kn, q = R.ik(hip + r * sg * .05, ft[i], .43, .43, f + r * sg * .25); line(f'{n}.th{i}', hip, kn, .055, I); line(f'{n}.sn{i}', kn, q, .055, I); put(f'{n}.kn{i}', 'ball', I, kn, sc=.055)
            pitch = -.5 * math.sin(PI * cl(F[i][2] / .13)) if walking else 0; put(f'{n}.ft{i}', 'ball', I, q + fwd(F[i][1]) * .06, (pitch, 0, F[i][1]), (.07, .13, .055))
            veil(f'{n}.cs{i}', 'disc', '#10151f', V((ft[i].x, ft[i].y, g(ft[i]) + .012)) + fwd(F[i][1]) * .06, (0, 0, F[i][1]), (.13, .2, 1), .30 * (1 - F[i][2] / .2))
        put(f'{n}.hip', 'ball', I, hip, sc=.055); line(f'{n}.sp', hip, chest + spine * .1, .055, I); put(f'{n}.shj', 'ball', I, sh, sc=.055)
        # ----- head and face
        q = Euler((a['lean'] * .35 + a['nod'] + .05 * beat * math.sin(t * 5), a['tilt'], yaw + a['look'] + a['twist'] * .5), 'XYZ').to_quaternion(); jit = a['shake'] * .012 * math.sin(t * 50); hd = hd + r * jit; s.head, s.q, s.f, s.r = hd, q, f, r
        put(f'{n}.head', 'ball', '#ffffff', hd, q, .27); put(f'{n}.hair', 'dome', I, hd + q @ V((0, .03, .08)), q @ Quaternion((1, 0, 0), -.3), (.285, .29, .22))
        b = (t * .37 + .11 * math.sin(t * .8)) % 1; bl = 1 - .9 * math.sin(PI * cl(b / .055)) if b < .055 else 1; ez = a['eye']; gx, gz = a['gaze']; gx += .10 * math.sin(int(t * 1.3) * 2.7); on = lambda X, Z, d: q @ (V((X, -math.sqrt(max(.01, d * d - X * X - Z * Z)), Z)))
        for i, sg in enumerate((-1, 1)):
            X, Z = sg * .092 + gx * .055, .045 + gz * .045; put(f'{n}.eye{i}', 'ball', I, hd + on(X, Z, .257), q, (.032 * ez, .03, .050 * ez * bl))
            if bl > .5: put(f'{n}.gl{i}', 'ball', '#ffffff', hd + on(X + .009 + gx * .008, Z + .018 * ez + gz * .008, .287), q, (.0095 * ez, .008, .013 * ez), False)
            up_ = a['brow'] * .035 + .012 * beat; put(f'{n}.br{i}', 'cube', I, hd + on(sg * .098, .125 + up_, .277), q @ Quaternion((0, 1, 0), sg * (.10 + a['worry'] * .42)), (.082, .02, .016))
        m = a['mouth']; M = lambda Z, d=.262: hd + on(0, Z, d)
        if talk > .16 and m != 'wavy': put(f'{n}.mo', 'ball', I, M(-.095), q, (.040 + .012 * (m == 'smile'), .02, .012 + .040 * min(1, talk)))
        elif m == 'o': put(f'{n}.mo', 'ball', I, M(-.10), q, (.045, .02, .058))
        elif m == 'flat': put(f'{n}.mflat', 'cube', I, M(-.10), q, (.12, .02, .018))
        elif m == 'wavy':
            for j in range(4): X = -.06 + .04 * j; line(f'{n}.mw{j}', hd + on(X - .02, -.10 + (.012 if j % 2 else -.012), .272), hd + on(X + .02, -.10 + (-.012 if j % 2 else .012), .272), .009, I)
        elif m == 'grin': put(f'{n}.gr', 'dome', I, M(-.065, .256), q @ Quaternion((0, 1, 0), PI), (.088, .03, .080))
        else: put(f'{n}.mouth', 'smile', I, hd + q @ V((0, -.262, -.06 if m == 'smile' else -.13)), q @ Quaternion((0, 1, 0), 0 if m == 'smile' else PI), (.085, .25, .085))
        # ----- arms: each from its own shoulder
        W = []
        for i, (h, sg) in enumerate(((a['lh'], -1), (a['rh'], 1))):
            so = sh + cr * sg * (.055 + .02 * abs(a['shrug'])) + up * (.07 * a['shrug']); c = (cr, cf); p = s._hand(h, sg, c, t)
            if h == 'rest' and walking: p = p + cf * (-swing * sg * .24) + up * (abs(swing) * .06)
            p = p + up * (a['shake'] * .018 * math.sin(t * 44 + i * 2)) + cr * (a['shake'] * .014 * math.sin(t * 53 + i)); d = p - hd
            if d.length < .325: p = hd + d.normalized() * .325      # hands never go into the head
            e, p = R.ik(so, p, .33, .33, cr * sg * .8 - up * .6 - cf * .2); line(f'{n}.ua{i}', so, e, .05, I); line(f'{n}.fa{i}', e, p, .05, I); put(f'{n}.so{i}', 'ball', I, so, sc=.052); put(f'{n}.el{i}', 'ball', I, e, sc=.05); put(f'{n}.hd{i}', 'ball', I, p, sc=.075); W.append(p)
        s.L, s.R = W; s.back = sh - f * .12; return a
    def sweat(s, t, on=1):
        if on <= 0: return
        for i, (sx, ph) in enumerate(((.235, 0), (-.235, .5))):
            u = (t * .9 + ph) % 1; put(f'{s.n}.sw{i}', 'ball', '#5db7f5', s.head + s.q @ V((sx, -.17, .10 - .17 * u)), s.q, (.022 * on * math.sin(PI * min(1, u * 1.6 + .1)), .02, .036 * on * math.sin(PI * min(1, u * 1.6 + .1))), False)
raju = Raju()
