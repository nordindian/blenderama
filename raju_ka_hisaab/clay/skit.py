# SPDX-License-Identifier: GPL-3.0-or-later
"""python skit.py OUTDIR W H SPP FRAMES   - "Raju and the AC", a clay skit without words. FRAMES: all, 10-90, 5,40,80 or i/n (every n-th picture, starting at i).
12 pictures a second, every pose is set again for every picture, as in a real stop-motion film."""
import json, sys, time
from stage import *
FPS = 12; VOICE = dict(hot=.15, oho=4.6, beep=7.5, joy=10.4, cold=14.8, coo=18.4, stuck=21.6, bill=27.4, yell=30.7, phew=36.1, wink=39.2, outro=40.9)
CUTS = [0, 4.4, 7.4, 9.7, 14.2, 20.4, 24.0, 26.5, 29.7, 33.2, 35.3, 40.6, 46.3]; NAMES = 'hot see press cool shiver ice meter door shock fix calm end'.split(); TOTAL = int(CUTS[-1] * FPS)
ease = lambda t: (lambda x: x * x * (3 - 2 * x))(min(1, max(0, t))); back = lambda t: (lambda x: 1 + 2.4 * (x - 1) ** 3 + 1.4 * (x - 1) ** 2)(min(1, max(0, t))); ramp = lambda t, a, b: ease((t - a) / (b - a)); hit = lambda t, a, d: max(0., 1 - abs(t - a) / d)
def mix(a, b, t):
    if isinstance(a, (tuple, list)) and not isinstance(a[0], str): return tuple(mix(x, y, t) for x, y in zip(a, b))
    return a + (b - a) * t if isinstance(a, (int, float)) else (b if t >= .5 else a)
def keys(t, K, d=.26):                          # pose to pose: hold, then snap over with a little overshoot
    K = [(k, {**Raju.REST, **p}) for k, p in K]; p = K[0][1]
    for k, q in K[1:]:
        if t >= k: p = {n: mix(p[n], q[n], back((t - k) / d)) for n in p}
    return p
SMILE = dict(brows=((.012, -.08), (.012, -.08)), lids=(.12, .12), mouth='smile'); EVIL = dict(brows=((-.012, .32), (-.012, .32)), lids=(.36, .36), low=.35, mouth='grin'); SAD = dict(brows=((.012, -.38), (.012, -.38)), lids=(.42, .42), mouth='frown'); SHOCK = dict(brows=((.045, -.12), (.045, -.12)), lids=(-.12, -.12), low=-.3); HUG = dict(hands=((.20, -.36, .44), (-.20, -.41, .36)), hpose=('open', 'open'), hrot=((1.15, 0, math.pi), (1.15, 0, math.pi)), bend=((-.8, -.9, -.4), (.8, -.9, -.4)), feet=((-.12, -.02, .03), (.12, -.02, .03)), frot=((0, 0, .12), (0, 0, -.12)))

class Skit:
    def __init__(s, env):
        s.S = bpy.context.scene; s.r = Raju(); s.g = Stage(); s.env = env; g, r = s.g, s.r
        for o, i in ((g.phone, 0), (g.mini, 1), (g.cup, 1)): o.parent = r.hand[i][1]
        s.hat = put('hat', g.cap(), g.snow, par=r.head); fb = random.Random(8); s.frost = put('frost', join([ball((q * (.045 + .024 * k), -.262 + .006 * k, .165 + .012 * math.sin(k)), .014 + .004 * (k % 2), 8) for q in (-1, 1) for k in range(6)] + [ball(r.on([(x, z)], .030)[0], fb.uniform(.008, .016), 8) for x, z in [(fb.uniform(-.19, .19), fb.uniform(-.27, -.215)) for _ in range(20)]]), g.snow, par=r.head); s.nose = put('ni', tube([(0, 0, 0), (0, 0, -.06), (.004, 0, -.15)], A([.022, .015, .002]), 9), bpy.data.materials['icem'], (.012, -.345, -.075), par=r.head); kk = np.linspace(0, 1, 60); sg = 16 * 9; U, W = np.meshgrid(np.arange(sg) / 9, kk * 9); s.cuff = put('cuff', tube(np.stack([0 * kk, .02 * kk, -.03 - .62 * kk], 1), .080 + .05 * kk, sg, disp=np.where((kk < .16)[:, None], np.abs(np.sin(U * math.pi * 1.5)) ** .7 * .7, knit(U, W)) * .0155), r.wool, par=r.hand[1][1])
        def area(loc, tgt, size): l = bpy.data.lights.new('a', 'AREA'); l.size = size; o = bpy.data.objects.new('a', l); o.location = loc; o.rotation_euler = (V(tgt) - V(loc)).to_track_quat('-Z', 'Y').to_euler(); COLL().objects.link(o); return l, V(loc), V(tgt), o
        s.key, s.fill, s.rim = area((-2.2, -3, 3.8), (0, 0, 1.3), 1.5), area((2.8, -2.6, 2.0), (0, 0, 1.2), 2.2), area((1.5, .9, 4.0), (0, -.1, 1.6), .8); w = bpy.data.worlds.new('w'); s.S.world = w; w.use_nodes = True; s.w = w.node_tree.nodes['Background']; c = bpy.data.cameras.new('c'); s.cam = bpy.data.objects.new('c', c); COLL().objects.link(s.cam); s.S.camera = s.cam; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36
        s.cold = [n for m in bpy.data.materials if m.name.startswith('skin') for n in m.node_tree.nodes if n.name.startswith('cold')]; s.skyp = g.sky.node_tree.nodes['Principled BSDF']; s.skyc = next(n for n in g.sky.node_tree.nodes if n.type == 'MIX_RGB')
    def shoot(s, loc, tgt, lens, x=0): s.cam.location = V(loc) + V((x, 0, 0)); s.cam.rotation_euler = (V(tgt) - V(loc)).to_track_quat('-Z', 'Y').to_euler(); s.cam.data.lens = lens
    def light(s, cold, x=0):
        for (l, loc, tgt, o), e, a, b in ((s.key, 185, (1, .86, .68), (.62, .80, 1)), (s.fill, 45, (.80, .86, 1), (.55, .72, 1)), (s.rim, 70, (1, .88, .70), (.75, .90, 1))): l.energy = e * (1 - .22 * cold); l.color = lerp(a, b, cold); o.location = loc + V((x, 0, 0))
        s.w.inputs[0].default_value = (*lerp((.55, .47, .40), (.33, .45, .65), cold), 1); s.w.inputs[1].default_value = .40; c = (*lerp((.30, .62, .92), (.42, .50, .60), cold), 1); s.skyc.inputs[1].default_value = c; s.skyp.inputs['Emission Color'].default_value = c
        for n in s.cold: n.inputs[0].default_value = 0.45 * cold
    def say(s, t, p, k):                        # the mouth follows the loudness of the voice
        p = {**p, 'look': (p.get('look', (0, 0))[0], -p.get('look', (0, 0))[1])}      # the puppet counts downwards, the timeline upwards
        for n, a in VOICE.items():
            e = s.env[n]; i = int((t - a) * FPS + .5)
            if n != 'coo' and 0 <= i < len(e): v = e[i]; h = (k * 7 + len(n)) % 3
            if n == 'yell' and 0 <= i < 30: return {**p, 'mouth': 'yell' if v > .3 else 'a'}
            if n != 'coo' and 0 <= i < len(e): return {**p, 'mouth': p['mouth'] if v < .22 else ('o', 'e', 'o')[h] if v < .55 else ('yell' if n == 'yell' else ('a', 'a', 'e')[h])}
        return p
    def set(s, k):
        t = k / FPS + 1e-6; n = max(i for i, c in enumerate(CUTS[:-1]) if t >= c); name = NAMES[n]; u = t - CUTS[n]; g, r = s.g, s.r; boil(k // 3); w = lambda f, a=1, ph=0: a * math.sin(2 * math.pi * f * t + ph)
        cold = dict(cool=.30 * ramp(u, 2.0, 4.4), shiver=.30 + .70 * ramp(u, .2, 3.4), ice=1, door=1, shock=1).get(name, 0); room = name not in ('press', 'meter', 'fix'); s.light(cold if room else 0, dict(press=20, fix=20, meter=30).get(name, 0))
        for o in (g.phone, g.mini, g.cup, g.ice, g.bill, g.bd, g.pig, g.sun, s.hat, s.frost, s.nose, g.acsnow, g.icicles): show(o, False)
        for o in [x for x, *_ in g.flakes] + g.swirl + [x for x, *_ in g.shard] + g.mounds + g.drops + g.smoke + g.coins: o.hide_render = True
        for m in s.r.root.children: pass
        wide = lambda z=0: s.shoot((0, -5.7 + z, 1.74), (0, .3, 1.60), 57); mid = lambda z=0, y=1.47: s.shoot((0, -3.7 + z, y + .12), (0, 0, y), 66)
        g.flap.rotation_euler = (0, 0, 0); g.sun.rotation_euler = (0, .10 * (k // 4), 0); show(g.sun, cold < .5); show(s.cuff, False); p = dict(SMILE)
        if name == 'hot':
            mid(.25 * ease(u / 4)); q = keys(t, [(0, {**SAD, 'mouth': 'a', 'head': (.10, .10, -.10), 'look': (0, -.35), 'lean': (.06, 0, .05)}), (1.1, {**SAD, 'mouth': 'o', 'head': (-.16, -.14, .14), 'look': (-.3, .35), 'lean': (-.05, 0, -.05)}), (2.2, {**SAD, 'mouth': 'a', 'head': (.14, .16, -.06), 'look': (.3, -.2), 'lean': (.08, .04, 0)}), (3.3, {**SAD, 'mouth': 'a', 'head': (.05, -.08, .16), 'look': (0, .2)})])
            q.update(hands=((-.40 + w(2.6, .05), -.42, .80 + w(2.6, .05, 1)), (.30, -.46, .98 + w(1.2, .05)) if 1.0 < u < 2.2 else (.50, -.22, .22)), hpose=('fist', 'open'), hrot=((-.2, w(2.6, .45), .2), (0, 0, 0)), bend=((-1, -.1, -.5), (1, -.1, -.4))); p = q; show(g.phone, True); s.sweat(u, k)
        elif name == 'see':
            mid(); p = keys(t, [(4.4, {**SAD, 'mouth': 'a', 'head': (.08, 0, 0)}), (4.75, {**SHOCK, 'mouth': 'o', 'look': (.55, -.25), 'head': (0, .06, .35), 'hands': ((-.48, -.15, .15), (.40, -.42, .62))}), (5.7, {**SMILE, 'look': (.45, -.10), 'head': (0, -.12, .28), 'hands': ((-.30, -.42, .55), (.36, -.46, .72)), 'hpose': ('point', 'fist')}), (6.45, {**EVIL, 'look': (0, .05), 'head': (-.05, .10, 0), 'hands': ((-.26, -.44, .62), (.34, -.46, .74)), 'hpose': ('fist', 'fist')})]); p['hpose'] = (p['hpose'][0], 'fist'); show(g.mini, u > .3); p['hrot'] = ((0, 0, 0), (-.5, 0, 0)); p['pos'] = (0, 0, .03 * abs(w(3)) if u > 2.1 else 0); s.sweat(u + 4.4, k, 5)
        elif name == 'press': s.remote([30, 30, 28, 26, 24, 22, 20, 18, 16, 16, 16], u, .20, -1); return name
        elif name == 'cool':
            wide(); on = ramp(u, .15, .5); g.flap.rotation_euler = (.75 * on, 0, 0); p = keys(t, [(9.7, {**EVIL, 'look': (0, .55), 'head': (-.22, 0, 0), 'hands': ((-.48, -.15, .2), (.42, -.40, .70)), 'hpose': ('open', 'fist')}), (10.35, {**SMILE, 'mouth': 'grin', 'lids': (.9, .9), 'head': (-.20, .10, 0), 'hands': ((-.62, -.10, 1.0), (.62, -.10, 1.0)), 'bend': ((-1, .1, -.6), (1, .1, -.6)), 'hpose': ('open', 'open')})]); b = u > .9
            if b: p.update(lean=(0, w(1.6, .13), w(1.6, .16)), head=(-.12, w(1.6, .16, 1.2), w(1.6, -.12)), bob=-.035 + .035 * abs(w(1.6)), hands=((-.60 + w(1.6, .07), -.12, .95 + w(1.6, .14)), (.60 + w(1.6, .07), -.12, .95 - w(1.6, .14)))); L = w(1.6) > 0; p['feet'] = ((-.165, -.02, .03 + .07 * max(0, w(1.6))), (.165, -.02, .03 + .07 * max(0, -w(1.6))))
            show(g.mini, u < .7); s.wind(u, k, on); s.fallen(cold * .5)
        elif name == 'shiver':
            z = ramp(u, 1.2, 4.6); (mid if u < 2.9 else wide)(0 if u >= 2.9 else -.15); a = [(14.2, {**SMILE, 'mouth': 'grin', 'head': (-.1, 0, 0)}), (14.75, {**SHOCK, 'mouth': 'flat', 'look': (0, .45), 'head': (-.10, 0, 0), 'lids': (.0, .0)}), (15.4, {**SAD, **HUG, 'mouth': 'chatter', 'look': (.35, 0), 'lids': (.25, .25)}), (17.3, {**SAD, **HUG, 'mouth': 'chatter', 'look': (-.5, -.35), 'head': (.10, 0, -.25), 'lids': (.2, .2)}), (18.6, {**SAD, **HUG, 'mouth': 'wavy', 'look': (.5, -.40), 'head': (.12, 0, .28), 'lids': (.12, .12)})]; p = keys(t, a)
            if u > 1.1: j = .012 + .012 * z; p['pos'] = (j * (-1) ** k, 0, 0); p['head'] = tuple(A(p['head']) + A([.02 * (-1) ** (k // 2), .05 * (-1) ** k, 0])); p['bob'] = -.05
            s.wind(u + 4, k, 1); g.flap.rotation_euler = (.75, 0, 0); s.snow(t, .2 + .8 * cold); s.fallen(cold); s.frosty(ramp(u, 1.6, 4.2))
            if u > 3.0: s.bird((lerp((1.5, -1.05, .02), (-1.6, -1.05, .02), min(1, max(0, (u - 3.0) / 3.0)) if u < 3.9 else .30 + .0 * u if u < 5.0 else .30 + (u - 5.0) / 1.2 * .75)), -1.35 if not 3.9 < u < 5.0 else -.55, k, look=3.9 < u < 5.0, slide=True)
        elif name in ('ice', 'door', 'shock'):
            p = {**SHOCK, **HUG, 'mouth': 'wavy', 'lids': (.05, .05), 'bob': -.05}; g.flap.rotation_euler = (.75, 0, 0); s.fallen(1); s.frosty(1); show(g.ice, True); g.ice.scale = (1, 1, 1)
            if name == 'ice': mid(-.55, 1.42) if u < 9 else 0; q = max(.02, back(u / .35)); g.ice.scale = (q, q, 1); p['look'] = (0, 0) if u < .9 else (.7, 0) if u < 1.5 else (-.7, 0) if u < 2.1 else (0, -.3) if u < 2.6 else (.62, -.30); p['lids'] = (1, 1) if int(u * FPS) in (13, 14, 26) else (.05, .05); s.snow(t, .6); u > 2.2 and s.bird(lerp((1.0, -.72, .42), (.40, -.72, .42), ramp(u, 2.2, 2.6)), -1.9, k, peck=u > 2.75)
            elif name == 'door':
                s.shoot((.08, -5.7, 1.95), (.08, .3, 1.36), 54); p['look'] = (.60, -.10) if u < 1.5 else (.45, -.45); s.snow(t, .5); P = np.array([(1.0, 1.40, .66), (1.0, 1.28, .66), (.99, 1.12, .50), (.97, 1.02, .20), (.92, .90, .035), (.75, .55, .03), (.72, .2, .05), (.74, -.2, .03), (.60, -.62, .03), (.25, -.88, .06), (-.1, -1.0, .03), (-.42, -1.05, .035), (-.62, -1.08, .12), (-.70, -1.09, .26), (-.62, -1.10, .36), (-.50, -1.10, .33)]); x = np.linspace(0, 1, len(P)); xx = np.linspace(0, 1, 120); from scipy.interpolate import PchipInterpolator as PI; Q = np.stack([PI(x, P[:, c])(xx) for c in range(3)], 1); T = np.gradient(Q, axis=0); sd = np.cross(T, [0, 0, 1.]); sd = sd / (np.linalg.norm(sd, axis=1)[:, None] + 1e-9); sd = sd * np.sign((sd[60] @ [1, 0, 0]) or 1); sd[:30] = [1, 0, 0]; sd = np.array([q if q @ [1, .15, 0] > 0 else -q for q in sd]); ker = np.ones(17) / 17; sd = np.stack([np.convolve(np.pad(sd[:, c], 8, 'edge'), ker, 'valid') for c in range(3)], 1); L = .02 + 4.6 * ramp(u, .45, 3.0) if u > .3 else .0; show(g.bill, L > 0); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; at = np.linspace(0, min(max(L, .01), d[-1]), g.NB); g.paper(Q, max(L, .01), .40, np.stack([np.interp(at, d, sd[:, c]) for c in range(3)], 1), -1)
            else:
                B = 1.0; mid(.0 if u > B else -.25 * ease(u / B)); top = .55 + .80 * ramp(u, .0, .75) - .75 * ramp(u, 1.35, 1.8); z = np.linspace(top, -.6, 60); g.paper(np.stack([.02 * np.sin(z * 5 + u * 3), -.98 - .03 * np.sin(z * 6 + u * 4) + (.25 * max(0, u - B)), z], 1), 9, .62, (1, 0, 0), -1); show(g.bill, u < 1.9); p['look'] = (0, -.62); p['lids'] = (-.15, -.15)
                if u > B:
                    fl = (-1) ** (k // 2) * min(1, max(0, u - B - .35) * 4); show(g.ice, False); s.frosty(0); s.cold and [setattr(c.inputs[0], 'default_value', .20) for c in s.cold]; q = back((u - B) / .22); p = {**SHOCK, 'mouth': 'yell', 'lids': (-.25, -.25), 'low': -.6, 'brows': ((.065, -.15), (.065, -.15)), 'look': (.05 * (-1) ** k, 0), 'hands': ((-.44 * q + .07 * fl, -.32, 1.02 + .13 * fl), (.44 * q + .07 * fl, -.32, 1.02 - .13 * fl)), 'bend': ((-1, .1, -.3), (1, .1, -.3)), 'head': (-.10 + .03 * (-1) ** k, .10 * fl, .14 * fl), 'lean': (0, .05 * fl, .06 * fl), 'squash': 1 + .10 * hit(u, B + .15, .3), 'pos': (0, 0, .16 * max(0, math.sin(math.pi * min(1, (u - B) / .5))))}; v = u - B
                    for o, a, b, sp in g.shard: q = a + b * v + A([0, 0, -4.4]) * v * v; o.hide_render = bool(q[2] < .03 or v > 1.6); o.location = q; o.rotation_euler = (sp * v, sp * .7 * v, sp * .4 * v)
        elif name == 'meter':
            s.shoot((0, -4.6, .16), (0, 0, .13), 52, 30); f = ramp(u, .1, 1.4); j = .035 * f; g.mb.location = (j * (-1) ** k, 0, j * .8 * (-1) ** (k // 2)); g.mb.rotation_euler = (0, .035 * f * (-1) ** (k // 3), 0); g.mb.scale = (1 + .05 * f * (-1) ** k,) * 3; g.needle.rotation_euler = (0, -1.15 + 2.25 * f + .10 * f * (-1) ** k, 0)
            for i, row in enumerate(g.dig): n_ = int((u * 9 * (1 + f * 3) * (1 + i * .8) + i * 3) % 10); [show(o, m == n_) for m, o in enumerate(row)]
            for i, e in enumerate(g.meye): e.rotation_euler = (0, 0, 0); e.children[1].location = (.07 * math.sin(k * 1.9 + i * 2) * f, 0, .07 * math.cos(k * 1.9 + i * 2) * f); e.scale = (1 + .12 * f,) * 3
            for i, o in enumerate(g.smoke): v = (u * .8 + i / 9) % 1; o.hide_render = u < .7; o.location = (((-1) ** i) * (.62 + .30 * v) + .08 * math.sin(i * 5), -.1, .85 + 1.2 * v); o.scale = (.06 + .17 * v,) * 3
            for i, o in enumerate(g.coins): v = u - .5 - i * .17; on = 0 < v < 1.1; show(o, on); o.location = ((i % 3 - 1) * .3 + (i * 37 % 7 - 3) * .28 * v, -.75 - .25 * v, .9 + 2.6 * v - 3.6 * v * v); o.rotation_euler = (.4 * math.sin(v * 9 + i), .3 * math.sin(i), .9 * math.sin(v * 8 + i))
        elif name == 'fix': s.remote([16, 16, 18, 20, 22, 24, 24, 24, 24, 24, 24, 24], u, .20, 1); return name
        elif name == 'calm':
            wide(.9) if u < 0 else mid(-.75, 1.38); p = keys(t, [(35.3, {**SMILE, 'mouth': 'smile', 'lids': (.95, .95), 'head': (.12, 0, -.10), 'hands': ((-.42, -.20, .16), (.10, -.50, .56)), 'hpose': ('open', 'fist')}), (36.0, {**SMILE, 'mouth': 'grin', 'lids': (1., 1.), 'head': (-.16, .06, 0), 'hands': ((-.42, -.20, .16), (.34, -.46, .58)), 'hpose': ('open', 'fist')}), (37.6, {**SMILE, 'lids': (.15, .15), 'look': (0, .72), 'head': (-.10, 0, 0), 'hands': ((-.42, -.20, .16), (.34, -.46, .58)), 'hpose': ('open', 'fist')}), (38.7, {**SMILE, 'mouth': 'grin', 'lids': (.1, .1), 'head': (0, .12, 0), 'hands': ((-.42, -.50, .62), (.34, -.44, .52)), 'hpose': ('thumb', 'fist')}), (39.15, {**SMILE, 'mouth': 'grin', 'lids': (.1, 1.), 'brows': ((.03, -.1), (-.02, .1)), 'head': (0, .20, 0), 'hands': ((-.42, -.54, .66), (.34, -.44, .52)), 'hpose': ('thumb', 'fist')}), (39.75, {**SMILE, 'mouth': 'grin', 'lids': (.1, .1), 'head': (0, .12, 0), 'hands': ((-.42, -.52, .64), (.34, -.44, .52)), 'hpose': ('thumb', 'fist')})]); p['hrot'] = ((0, 0, math.pi / 2 if u > 3.4 else 0), (-1.0, 0, 0)); p['bend'] = ((-1, -.1, -.6), (1, -.1, -.6)); show(g.cup, True); s.upright(g.cup); [setattr(o, 'location', (.03 * (i - 1), 0, .10 + .05 * ((k // 2 + i) % 3))) for i, o in enumerate(g.steam)]
            r.pose(**s.say(t, p, k)); s.on_head(u, k); s.upright(g.cup); return name
        elif name == 'end':
            s.shoot((0, -4.6, 1.72), (0, 0, 1.42), 56); a = back(u / .35); p = {**SMILE, 'mouth': 'grin', 'head': (.02, w(.9, .07), w(.45, .10)), 'look': (0, 0), 'hands': ((-.62, -.46, .30 * a), (.62, -.46, .30 * a)), 'hpose': ('fist', 'fist'), 'bend': ((-1, 0, -.4), (1, 0, -.4)), 'lids': (1, 1) if int(u * FPS) % 31 in (20, 21) else (.12, .12), 'lean': (0, w(.9, .02), 0)}; show(g.bd, True); g.bd.location = (0, -.62, .62 + .22 * a - .30); g.bd.scale = (.86,) * 3; g.bd.rotation_euler = (-.05, w(.9, .02), 0); g.bd.location.z += .08; r.pose(**s.say(t, p, k)); s.on_head(9, k); return name
        r.pose(**s.say(t, p, k)); return name
    # ----- things that happen in several shots
    def sweat(s, u, k, n=12):
        for i, o in enumerate(s.g.drops[:n]):
            v = (u * .75 + i * .271) % 1; a = (-1) ** i * (.35 + .13 * (i % 4)); o.parent = s.r.head; o.hide_render = False
            if i % 3: x = math.sin(a) * .262; o.location = (x, -math.cos(a) * .262 - .012, .24 - .30 * v); o.rotation_euler = (0, 0, 0); o.scale = (1.15,) * 3        # runs down the face
            else: o.location = (math.sin(a) * (.26 + .55 * v), -.2, .24 + .75 * v - 1.25 * v * v); o.rotation_euler = (0, a * 2.0, 0); o.scale = (1.5,) * 3       # flies off
    def wind(s, u, k, on):
        for i, o in enumerate(s.g.swirl): v = (u * .62 + i / 6) % 1; o.hide_render = on < .5 or u < .45 or (i % 3 < 2 and v > .52); x = (i % 3 - 1) * .52; o.location = (x + .35 + .10 * math.sin(i * 3), 1.05 - 1.7 * v, 2.62 - 1.55 * v); o.rotation_euler = (0, .9 + .25 * math.sin(i), 0); o.scale = (.35 + .75 * math.sin(math.pi * min(1, v * 1.15)) ** .8,) * 3
    def snow(s, t, amount):
        for i, (o, x, y, ph, sp) in enumerate(s.g.flakes): v = (t * .42 * sp + ph) % 1; o.hide_render = i / len(s.g.flakes) > amount; o.location = (x + .16 * math.sin(6 * v + i), y, 3.5 - 3.5 * v); o.scale = (.75 + .6 * ph,) * 3
    def fallen(s, c):
        for o in s.g.mounds: o.hide_render = c < .04; o.scale = (.75 + .25 * c, .75 + .25 * c, max(.01, c))
        for o in (s.g.acsnow, s.g.icicles): show(o, c > .15); o.scale = (1, 1, max(.02, min(1, (c - .1) * 1.2)))
    def frosty(s, a): [show(o, a > .08) for o in (s.hat, s.frost, s.nose)]; s.hat.scale = (.84 + .16 * a,) * 3; s.nose.scale = (1, 1, max(.02, a))
    def bird(s, loc, turn, k, look=False, peck=False, slide=False): g = s.g; show(g.pig, True); g.pig.parent = None; g.pig.location = loc; g.pig.scale = (1.15,) * 3; g.pig.rotation_euler = (0, 0, turn); b = (k // 2) % 2; g.pigh.location = (0, -.07 - (.07 * b if peck else .025 * b), .33 - (.03 * b if peck else 0)); g.pigh.rotation_euler = (.5 * b if peck else -.25 if look else 0, .35 if look and b else 0, .45 if look else 0)
    def on_head(s, u, k): g = s.g; show(g.pig, u > 1.95); g.pig.parent = s.r.head; h = back((u - 1.95) / .3); g.pig.location = (0, .03, .325 + .5 * (1 - h)); g.pig.scale = (.92,) * 3; g.pig.rotation_euler = (0, 0, .35); g.pigh.location = (0, -.07, .33); g.pigh.rotation_euler = (0, .22 * ((k // 5) % 2), .3 * ((k // 9) % 2)); show(g.muff, False)
    def upright(s, o): bpy.context.view_layer.update(); p = o.parent.matrix_world; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = p.to_quaternion().inverted(); o.location = p.inverted() @ (p @ V((0, 0, .055)) + V((0, -.075, .03)))
    def remote(s, seq, u, step, way):
        g = s.g; i = min(len(seq) - 1, int(u / step)); n = seq[i]; [show(o, m == n) for m, o in g.temp.items()]; live = 0 < i < len(seq) and seq[i] != seq[i - 1]; ph = (u / step) % 1; push = live and ph < .5; g.rb.location = (0, 0, -.02 if push else 0); g.rb.rotation_euler = (-.06, .05 * math.sin(u * 3), .06); c = lerp((.30, .62, .95), (.95, .45, .10), (n - 16) / 14 if way < 0 else (n - 16) / 8); s.rb(c); [setattr(b, 'location', (0, -.15 + (.035 if push and (j == 1) == (way < 0) else 0), z)) for j, (b, z) in enumerate(zip(g.bt, (-.26, -.66)))]
        s.shoot((0, -4.6, .10), (0, 0, .04), 52, 20); r = s.r; h = r.hand[1][1]; r.pose(pos=(20.62, -1.02, -2.62 + (.36 if way > 0 else 0)), hands=((-.47, -.12, .1), (.0, .0, .9)), hpose=('open', 'point')); r.root.scale = (1, 1, 1); h.parent = r.root; h.rotation_mode = 'XYZ'; z = (-.40 if way > 0 else -.80); h.location = V((20.16, -.60 + (.10 if push else 0), z - .36)) - V(r.root.location); h.rotation_euler = (-.38, -.16, .0); h.scale = (2.6,) * 3; [show(q, False) for q in r.root.children]; show(r.hand[1][0]['point'], True); show(s.cuff, True); s.big = True
    def rb(s, c): n = next(x for x in s.g.rbg.node_tree.nodes if x.type == 'MIX_RGB'); n.inputs[1].default_value = (*c, 1)
    def tidy(s):                                # the hand goes back on its arm after a close-up
        if getattr(s, 'big', 0): h = s.r.hand[1][1]; h.parent = s.r.body; h.scale = (1, 1, 1); s.big = False; [show(q, True) for q in s.r.root.children]
def envelopes():
    import subprocess; out = {}
    for n in VOICE:
        x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{HERE}/voice/{n}.wav' if n != 'outro' else f'{HERE}/../e02/voice_short/s8.mp3', '-f', 'f32le', '-ac', '1', '-ar', '24000', '-'], capture_output=True, check=True).stdout, np.float32); h = 24000 // FPS; e = np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1)); out[n] = (e / np.percentile(e, 92)).clip(0, 1).tolist()
    return out
if __name__ == '__main__':
    out, W, H, spp, fr = sys.argv[1], *map(int, sys.argv[2:5]), sys.argv[5]; bpy.ops.wm.read_factory_settings(use_empty=True); t0 = time.time(); K = Skit(envelopes()); S = bpy.context.scene; print('built', round(time.time() - t0, 1), flush=True); os.makedirs(out, exist_ok=True)
    F = range(TOTAL) if fr == 'all' else range(int(fr.split('/')[0]), TOTAL, int(fr.split('/')[1])) if '/' in fr else range(int(fr.split('-')[0]), int(fr.split('-')[1])) if '-' in fr else [int(x) for x in fr.split(',')]
    S.render.engine = 'CYCLES'; y = S.cycles; y.samples = spp; y.use_denoising = True; y.denoising_quality = 'FAST'; y.denoising_prefilter = 'FAST'; y.max_bounces = 3; y.diffuse_bounces = 2; y.glossy_bounces = 1; y.transparent_max_bounces = 6; y.use_adaptive_sampling = True; y.adaptive_threshold = .06; y.adaptive_min_samples = 4; y.caustics_reflective = y.caustics_refractive = False; S.render.use_persistent_data = True; S.render.threads_mode = 'FIXED'; S.render.threads = int(os.environ.get('THREADS', 4)); S.render.resolution_x, S.render.resolution_y = W, H; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .15
    for k in F:
        p = f'{out}/{k:04d}.png'
        if os.path.exists(p): continue
        K.tidy(); n = K.set(k); t0 = time.time(); S.render.filepath = p + '.part.png'; bpy.ops.render.render(write_still=True); os.replace(p + '.part.png', p); print(k, n, round(time.time() - t0, 1), flush=True)
