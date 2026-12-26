# SPDX-License-Identifier: GPL-3.0-or-later
"""Clay Raju: a stop-motion puppet made in Python. Shapes are blended ellipsoids (signed distance fields turned into meshes), ropes and strokes of clay; the mouths are swapped like in real clay films."""
import bpy, bmesh, math, os, random
import numpy as np
from mathutils import Vector, Matrix, Euler, bvhtree
from skimage import measure
HERE = os.path.dirname(os.path.abspath(__file__)); rnd = random.Random(5); V = Vector; A = np.array

# ---------- clay materials: one tiling picture of noise (red: thumb marks, green: fine grain), much faster to draw than computed noise
BOIL, _N = [], []                               # mapping nodes that jump a little every few pictures: the clay "boils"
def noise_picture(n=1024):
    if not _N:
        r = np.random.default_rng(3); f = np.fft.fftfreq(n) * n; q = np.hypot(*np.meshgrid(f, f)); band = lambda lo, hi, p: (lambda x: (x - x.min()) / (x.max() - x.min()))(np.fft.ifft2(np.fft.fft2(r.standard_normal((n, n))) * np.exp(-(q / hi) ** 2) * (1 - np.exp(-(q / lo) ** 2)) / (q + 1) ** p).real)
        px = np.ones((n, n, 4), np.float32); px[..., 0] = band(3, 40, 1.2); px[..., 1] = band(18, 170, .8); px[..., 2] = band(2, 120, 1.3); im = bpy.data.images.new('noise', n, n, float_buffer=False); im.colorspace_settings.name = 'Non-Color'; im.pixels.foreach_set(px.ravel()); im.pack(); _N.append(im)
    return _N[0]
def clay(name, col, rough=.55, var=.16, bump=.35, scale=9., attr=None, worn=None, coat=0, metal=0, emit=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; N = lambda k: t.nodes.new('ShaderNode' + k); L = t.links.new; p = t.nodes['Principled BSDF']; p.inputs['Roughness'].default_value = rough; p.inputs['Specular IOR Level'].default_value = .35; p.inputs['Coat Weight'].default_value = coat; p.inputs['Metallic'].default_value = metal
    if emit: p.inputs['Emission Color'].default_value = (*col, 1); p.inputs['Emission Strength'].default_value = emit
    p.inputs['Base Color'].default_value = (*col, 1)
    if not (var or bump or attr or worn): return m
    c = N('TexCoord'); mp = N('Mapping'); mp.inputs['Scale'].default_value = (scale / 9,) * 3; L(c.outputs['Object'], mp.inputs[0]); im = N('TexImage'); im.image = noise_picture(); im.projection = 'BOX'; im.projection_blend = .3; L(mp.outputs[0], im.inputs[0]); BOIL.append(mp); sep = N('SeparateColor'); L(im.outputs[0], sep.inputs[0])
    mix = N('MixRGB'); mix.blend_type = 'MULTIPLY'; mix.inputs[0].default_value = 1; r = N('ValToRGB'); r.color_ramp.elements[0].position = .3; r.color_ramp.elements[0].color = (1 - var * 1.6,) * 3 + (1,); r.color_ramp.elements[1].position = .7; r.color_ramp.elements[1].color = (1 + var * .5,) * 3 + (1,); L(sep.outputs[0], r.inputs[0]); L(r.outputs[0], mix.inputs[2])
    if attr: a = N('Attribute'); a.attribute_name = attr; L(a.outputs['Color'], mix.inputs[1])
    elif worn: q = N('ValToRGB'); q.color_ramp.elements[0].position = .48; q.color_ramp.elements[0].color = (*col, 1); q.color_ramp.elements[1].position = .72; q.color_ramp.elements[1].color = (*worn, 1); L(sep.outputs[2], q.inputs[0]); L(q.outputs[0], mix.inputs[1])
    else: mix.inputs[1].default_value = (*col, 1)
    out = mix.outputs[0]
    if name.startswith('skin'): cm = N('MixRGB'); cm.name = 'cold'; cm.inputs[0].default_value = 0; cm.inputs[2].default_value = (.16, .27, .55, 1); L(out, cm.inputs[1]); out = cm.outputs[0]
    L(out, p.inputs['Base Color'])
    if bump: h = N('Math'); h.operation = 'MULTIPLY_ADD'; h.inputs[1].default_value = .22; L(sep.outputs[1], h.inputs[0]); L(sep.outputs[0], h.inputs[2]); b = N('Bump'); b.inputs['Strength'].default_value = min(1, bump * 1.6); b.inputs['Distance'].default_value = .035 * 9 / scale; L(h.outputs[0], b.inputs['Height']); L(b.outputs[0], p.inputs['Normal'])
    return m
def boil(k): [setattr(n.inputs['Location'], 'default_value', (.37 * k % 1, .61 * k % 1, .23 * k % 1)) for n in BOIL]

# ---------- meshes
def mk(name, v, f, mat, parent=None, loc=(0, 0, 0), smooth=True):
    me = bpy.data.meshes.new(name); v = np.asarray(v, np.float32); f = np.asarray(f, np.int32); me.vertices.add(len(v)); me.vertices.foreach_set('co', v.ravel()); k = f.shape[1]; me.loops.add(f.size); me.loops.foreach_set('vertex_index', f.ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start', np.arange(0, f.size, k, dtype=np.int32)); me.update(calc_edges=True)
    me.polygons.foreach_set('use_smooth', np.full(len(f), smooth)); mat and me.materials.append(mat); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.parent = parent; o.location = loc; return o
def empty(name, parent=None, loc=(0, 0, 0)): o = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(o); o.parent = parent; o.location = loc; return o
def join(parts):                                # [(v, f)] -> one (v, f)
    n = 0; vs, fs = [], []
    for v, f in parts: vs.append(v); fs.append(np.asarray(f) + n); n += len(v)
    return np.concatenate(vs), np.concatenate(fs)
def quads(rings, seg, closed_ends=False):
    i, j = np.meshgrid(np.arange(rings - 1), np.arange(seg), indexing='ij'); i, j = i.ravel(), j.ravel(); k = (j + 1) % seg; return np.stack([i * seg + j, i * seg + k, (i + 1) * seg + k, (i + 1) * seg + j], 1)
def frames(P, up=(0, -1, 0)):                   # a frame that does not twist, along a path
    P = np.asarray(P, float); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-12; u = np.asarray(up, float); u = u - T[0] * (u @ T[0])
    if np.linalg.norm(u) < 1e-4: u = A([1., 0, 0]) - T[0] * T[0][0]
    N = np.empty_like(P); n = u / np.linalg.norm(u)
    for k in range(len(P)): n = n - T[k] * (n @ T[k]); n /= np.linalg.norm(n) + 1e-12; N[k] = n
    return T, N, np.cross(T, N)
def tube(P, R, seg=10, up=(0, -1, 0), disp=None, flat=1.):
    P = np.asarray(P, float); T, N, B = frames(P, up); a = np.arange(seg) * 2 * math.pi / seg; R = np.broadcast_to(np.asarray(R, float), (len(P),))[:, None]; R = R + (disp if disp is not None else 0)
    return (P[:, None] + (np.cos(a)[None] * R)[..., None] * N[:, None] * flat + (np.sin(a)[None] * R)[..., None] * B[:, None]).reshape(-1, 3), quads(len(P), seg)
def bez(a, b, c, n): t = np.linspace(0, 1, n)[:, None]; return (1 - t) ** 2 * A(a) + 2 * t * (1 - t) * A(b) + t ** 2 * A(c)
def rope(P, r, turns, strands=3, seg=12):        # twisted clay rope
    T, N, B = frames(P); s = np.linspace(0, 1, len(P)); e = np.clip(np.minimum(s, 1 - s) / .07, 0, 1) ** .5; out = []
    for j in range(strands): w = 2 * math.pi * (turns * s + j / strands); out.append(tube(P + (r * .52 * e)[:, None] * (np.cos(w)[:, None] * N + np.sin(w)[:, None] * B), r * .56 * (.25 + .75 * e), seg))
    return join(out)
def ball(c, r, n=24): c = A(c, float); r = np.broadcast_to(A(r, float), (3,)); t = np.linspace(.0001, math.pi - .0001, n); p = np.arange(n * 2) * math.pi / n; return (np.stack([np.sin(t)[:, None] * np.cos(p), np.sin(t)[:, None] * np.sin(p), np.cos(t)[:, None] * np.ones(n * 2)], -1) * r + c).reshape(-1, 3), quads(n, n * 2)

# ---------- signed distance sculpting
def ell(P, c, r): q = P - A(c); r = A(r); k0 = np.linalg.norm(q / r, axis=-1); k1 = np.linalg.norm(q / r ** 2, axis=-1); return k0 * (k0 - 1) / (k1 + 1e-9)
def cap(P, a, b, ra, rb=None): a, b = A(a, float), A(b, float); d = b - a; h = np.clip(((P - a) @ d) / (d @ d), 0, 1); return np.linalg.norm(P - a - h[..., None] * d, axis=-1) - (ra + ((rb if rb is not None else ra) - ra) * h)
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h)
def smax(a, b, k): return -smin(-a, -b, k)
def sculpt(fn, lo, hi, step):
    ax = [np.arange(l, h, step) for l, h in zip(lo, hi)]; G = np.stack(np.meshgrid(*ax, indexing='ij'), -1).astype(np.float32); v, f, _, _ = measure.marching_cubes(fn(G), 0, spacing=(step,) * 3); return v + A(lo), f

# ---------- knitted wool as relief
def knit(u, v):                                 # u in stitches around, v in rows: V-shaped stitches
    d = np.abs(u % 1 - .5) * 2; t = (v - .62 * d) % 1; return np.sin(np.pi * t) ** .65 * np.sin(np.pi * np.clip(d * .92 + .04, 0, 1)) ** .45
SKIN, DARK, HAIRC = A([.60, .215, .075]), A([.10, .035, .016]), A([.012, .010, .010])
sm = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))

class Raju:
    EYE = .100, -.196, .048
    def __init__(s):
        s.skin = clay('skin', SKIN, .5, .10, .3, 11, attr='col'); s.skin2 = clay('skin2', SKIN, .5, .10, .3, 11); s.wool = clay('wool', (.020, .024, .085), .82, .14, .15, 14); s.jean = clay('jean', (.018, .055, .20), .8, .12, .5, 8, worn=(.13, .20, .36)); s.hair = clay('hair', HAIRC, .42, .2, .25, 14); s.shoe = clay('shoe', (.014, .017, .055), .6, .15, .3, 14); s.sole = clay('sole', (.72, .66, .55), .6, .1, .3, 12)
        s.white = clay('eyewhite', (.86, .84, .80), .18, .02, .02, 5, coat=.6); s.iris = clay('iris', (.10, .035, .012), .2, .1, .02, 30, coat=.6); s.pupil = clay('pupil', (.004, .004, .004), .15, 0, 0, 5, coat=.8); s.lip = clay('lip', (.44, .115, .065), .45, .08, .2, 16); s.inside = clay('inside', (.045, .006, .006), .6, .1, .1, 9); s.tongue = clay('tongue', (.62, .13, .11), .4, .08, .2, 14); s.teeth = clay('teeth', (.85, .80, .68), .3, .03, .05, 9); s.gold = clay('gold', (.95, .55, .10), .3, .05, .2, 20, metal=1); s.black = clay('blackclay', (.012, .012, .014), .3, .1, .1, 9, coat=.3); s.grey = clay('strap', (.42, .42, .40), .6, .08, .2, 12); s.green = clay('phone', (.105, .135, .035), .55, .1, .25, 9)
        s.root = empty('root'); s.body = empty('body', s.root, (0, 0, .70)); s.neck = empty('neck', s.body, (0, 0, .70)); s.head = empty('head', s.neck, (0, -.01, .29)); s.dyn = {}
        s._head(); s._torso(); s._hands(); s._legs(); s.T = {}
    # ----- head
    def _head(s):
        def f(P):
            X = np.stack([np.abs(P[..., 0]), P[..., 1], P[..., 2]], -1); d = ell(P, (0, .01, .06), (.258, .265, .275)); d = smin(d, ell(P, (0, -.015, -.115), (.262, .225, .205)), .10); d = smin(d, ell(X, (.135, -.145, -.070), (.112, .098, .092)), .05); d = smin(d, ell(P, (0, -.165, -.245), (.10, .072, .062)), .06)
            d = smin(d, cap(X, (.045, -.232, .125), (.155, -.200, .118), .030, .024), .04); d = smin(d, cap(P, (0, -.235, .08), (0, -.292, -.015), .026, .040), .035); d = smin(d, ell(P, (0, -.318, -.040), (.062, .052, .048)), .018); d = smin(d, ell(X, (.052, -.283, -.050), (.036, .038, .032)), .014)
            d = smax(d, -ell(X, s.EYE, (.077, .072, .074)), .02); d = smin(d, cap(X, (.050, -.243, -.030), (.145, -.222, -.020), .012, .010), .022)                           # sockets, bags under the eyes
            e = smax(ell(X, (.272, .035, .000), (.036, .060, .080)), -ell(X, (.300, .012, .006), (.026, .034, .050)), .012); d = smin(d, e, .02); return smin(d, cap(P, (0, .03, -.2), (0, .03, -.36), .125), .05)
        v, fa = sculpt(f, (-.36, -.42, -.40), (.36, .32, .38), .0085); o = mk('head', v, fa, s.skin, s.head); s.bvh = bvhtree.BVHTree.FromPolygons([tuple(p) for p in v], [tuple(int(i) for i in q) for q in fa]); x, y, z = v.T; a = np.arctan2(np.abs(x), -y)
        zt = np.interp(a, [0, .30, .55, .85, 1.2, 1.42], [-.205, -.190, -.140, -.085, .01, .05]); beard = sm(zt - z, -.012, .018) * sm(1.62 - a, 0, .12) * sm(z, -.36, -.30); el = np.arctan2(z - .06, np.hypot(x, y)); hair = sm(np.arctan2(z - .06, -y - .02 * 0), .80, .95) * (z > .1) + (a > 1.7) * (z > -.08); hair = np.clip(hair * (np.abs(x) < .262 + .2 * (z > .12)), 0, 1); s.beard = beard
        blush = .30 * np.exp(-(((np.abs(x) - .15) / .06) ** 2 + ((z + .06) / .05) ** 2)) * (y < 0) + .35 * np.exp(-((x / .06) ** 2 + ((z + .045) / .045) ** 2)) * (y < -.25); c = SKIN[None] * (1 - blush[:, None]) + A([.66, .15, .07]) * blush[:, None]; c = c * (1 - .80 * beard[:, None]) + DARK * .80 * beard[:, None]; c = c * (1 - hair[:, None]) + HAIRC * hair[:, None]
        ca = o.data.color_attributes.new('col', 'FLOAT_COLOR', 'POINT'); ca.data.foreach_set('color', np.concatenate([c, np.ones((len(c), 1))], 1).astype(np.float32).ravel())
        nor = np.empty(len(v) * 3, np.float32); o.data.vertices.foreach_get('normal', nor); nor = nor.reshape(-1, 3); S = []                # beard: small strokes of clay that lie on the skin
        idx = [i for i in range(len(v)) if beard[i] > .35]; rnd.shuffle(idx); got = []
        for i in idx:
            if len(got) and np.min(np.linalg.norm(v[got] - v[i], axis=1)) < .0125: continue
            got.append(i); n = nor[i]; g = A([0, -.35, -1.]) + A([rnd.uniform(-.35, .35), 0, 0]); g = g - n * (g @ n); g /= np.linalg.norm(g); L = .034 + .020 * rnd.random(); P = np.stack([v[i] + g * L * k + n * (.0045 + .012 * math.sin(k * 2.2)) for k in (0, .3, .65, 1)]); S.append(tube(P, A([.0062, .0085, .0065, .0015]), 6))
        mk('beard', *join(S), s.hair, s.head)
        S = []                                  # moustache and the patch under the lip
        for q in (-1, 1):
            for k in range(7): S.append(tube(s.on([(q * (.008 + .118 * t), -.090 - .0065 * k * (1 - t * .7) - .020 * math.sin(t * 2.6) + .030 * t ** 3) for t in np.linspace(0, 1, 9)], .006 + .003 * (k % 2)), .0085 * np.sin(np.linspace(.5, 3.0, 9)) ** .7 + .0008, 7))
        for k in range(7): x0 = (k - 3) * .0085; S.append(tube(s.on([(x0 * (1 - .4 * t), -.212 - .034 * t) for t in np.linspace(0, 1, 5)], .006), A([.006, .008, .0075, .005, .001]), 6))
        mk('moustache', *join(S), s.hair, s.head)
        S = []; E = lambda ph, t, r=.018: A([0, .01, .06]) + A([.258 + r, .265 + r, .275 + r]) * A([math.sin(ph) * math.sin(t), -math.cos(t), math.cos(ph) * math.sin(t)])      # hair: twisted ropes from the forehead over the top
        for i, ph in enumerate(np.linspace(-1.42, 1.42, 13)):
            t0 = .93 + .10 * abs(ph) + rnd.uniform(-.04, .05); t1 = 2.75 - .25 * abs(ph); P = np.stack([E(ph + .05 * math.sin(t * 5 + i * 2), t, .017 + .006 * math.sin(t * 7 + i)) for t in np.linspace(t0, t1, 46)]); S.append(rope(P, .037, 4.5 + rnd.random()))
        for i, ph in enumerate(np.linspace(-1.05, 1.05, 9)): P = np.stack([E(ph + .16 * k, .86 + .07 * abs(ph) + .05 * math.sin(k * 3.1), .030) for k in np.linspace(-.8, .8, 16)]); S.append(rope(P, .026, 1.6))
        for q in (-1, 1): [S.append(tube(np.stack([v_ for v_ in [A([q * (.262 + .006 * j % 2), -.085 + .028 * j, .10 - .045 * k]) for k in range(4)]]), A([.014, .015, .012, .003]), 7)) for j in range(3)]
        mk('hair', *join(S), s.hair, s.head)
        s.eye, s.lid, s.low, s.brow = [], [], [], []
        for q in (-1, 1):
            c = (q * s.EYE[0], s.EYE[1], s.EYE[2]); e = empty('eye', s.head, c); mk('w', *ball((0, 0, 0), .0665, 28), s.white, e); disc = lambda r, off, mat: mk('d', *(lambda R, T: (np.stack([(np.sin(R)[:, None] * np.cos(T)).ravel(), -(np.cos(R)[:, None] * np.ones_like(T)).ravel(), (np.sin(R)[:, None] * np.sin(T)).ravel()], 1) * (.0665 + off), quads(len(R), len(T))))(np.linspace(.0001, r / .0665, 8), np.arange(32) * math.pi / 16), mat, e); disc(.034, .0012, s.iris); disc(.0185, .0022, s.pupil); mk('glint', *ball((-.012, -.0668, .014), .0055, 8), s.white, e); s.eye.append(e)
            def dome(up, r=.0735): t = np.linspace(.0001, math.pi / 2, 14); p = np.arange(40) * math.pi / 20; v = np.stack([np.sin(t)[:, None] * np.cos(p), np.sin(t)[:, None] * np.sin(p), up * np.cos(t)[:, None] * np.ones(40)], -1).reshape(-1, 3) * r; rim = tube(np.stack([np.cos(np.linspace(0, 2 * math.pi, 41)) * r, np.sin(np.linspace(0, 2 * math.pi, 41)) * r, np.zeros(41)], 1), .0052, 8, (0, 0, 1)); return join([(v, quads(14, 40)), rim])
            s.lid.append(mk('lid', *dome(1), s.skin2, s.head, c)); s.low.append(mk('low', *dome(-1, .0725), s.skin2, s.head, c)); S = []; pv = A([q * .10, -.245, .148])
            for k in range(20): t = k / 19; x = q * (.030 + .135 * t); z = .139 + .030 * math.sin(math.pi * (t * .72 + .08)) - .012 * t; p = s.on([(x, z), (x + q * .021, z + .010 - .02 * t), (x + q * .040, z + .005 - .03 * t)], .013); S.append(tube(p, A([.0085, .0105, .002]) * (1.15 - .4 * t), 7)); p2 = s.on([(x, z - .013), (x + q * .022, z - .006 - .015 * t), (x + q * .040, z - .008 - .025 * t)], .012); S.append(tube(p2, A([.0085, .010, .002]) * (1.1 - .45 * t), 7))
            vv, ff = join(S); s.brow.append(mk('brow', vv - pv, ff, s.hair, s.head, pv))
        s._mouths()
    def on(s, xz, off):                         # points of the front view, laid on the skin
        out = []
        for x, z in xz: h = s.bvh.ray_cast(V((x, -1, z)), V((0, 1, 0)))[0]; y = h.y if h else -.2; out.append((x, y - off, z))
        return A(out)
    def patch(s, out, off, mat, par, z0): n = len(out); R = np.linspace(.001, 1, 9); c = out.mean(0); P = [tuple(c + (p - c) * r) for r in R for p in out]; v = s.on([(x, z + z0) for x, z in P], off); return mk('patch', v, quads(9, n), mat, par)
    def _mouths(s):
        s.mouth = {}; a = np.linspace(0, 2 * math.pi, 40, endpoint=False); C, S_ = np.cos(a), np.sin(a); Z = -.158; ring = lambda o, r=.0085, off=.008: tube(np.concatenate([s.on([(x, z + Z) for x, z in o], off)] * 1 + [s.on([(o[0][0], o[0][1] + Z), (o[1][0], o[1][1] + Z)], off)]), r, 8)
        def line(name, z, w=.075, r=.010): e = empty(name, s.head); xs = np.linspace(-w, w, 25); mk('l', *tube(s.on([(x, z(x / w) + Z) for x in xs], .003), r * (1 - .55 * np.abs(xs / w) ** 3), 10), s.lip, e); s.mouth[name] = e; return e
        line('smile', lambda t: .022 * t * t - .004); line('flat', lambda t: .002 * math.sin(6 * t), .055); line('frown', lambda t: -.024 * t * t + .012, .062); line('wavy', lambda t: .008 * math.sin(t * 11), .070)
        def hole(name, o, teeth=0, low=0, tongue=0, r=.0085, up=0):
            e = empty(name, s.head); o = np.asarray(o); s.patch(o, .004 + up, s.inside, e, Z); mk('ring', *ring(o, r, .008 + up), s.lip, e); zt, zb = o[:, 1].max(), o[:, 1].min(); clipz = lambda lo, hi: np.stack([o[:, 0] * .90, np.clip(o[:, 1] * .90, lo, hi)], 1)
            if teeth: s.patch(clipz(zt * .90 - teeth, 9), .0065 + up, s.teeth, e, Z)
            if low: s.patch(clipz(-9, zb * .90 + low), .0065 + up, s.teeth, e, Z)
            if tongue: w = tongue; s.patch(np.stack([C * o[:, 0].max() * .62, S_ * w + zb * .62], 1), .0072 + up, s.tongue, e, Z)
            s.mouth[name] = e
        hole('a', np.stack([C * .052, S_ * .042 - .012], 1), .014, 0, .016, up=.008); hole('o', np.stack([C * .032, S_ * .036 - .006], 1)); hole('e', np.stack([np.sign(C) * np.abs(C) ** .7 * .068, S_ * .024 + .010 * C * C - .004], 1), .014, 0, 0); hole('yell', np.stack([C * (.074 - .010 * S_), S_ * .070 - .030], 1), .020, 0, .030, up=.024)
        hole('grin', np.stack([C * .084, np.where(S_ > 0, .016 * C * C * 1.0 + .004 * S_, S_ * .044 + .016 * C * C)], 1), .015, 0, .010); hole('chatter', np.stack([np.sign(C) * np.abs(C) ** .5 * .066, np.sign(S_) * np.abs(S_) ** .6 * .026], 1), .024, .021)
    # ----- body
    def _torso(s):
        cols, rows, cu, rv = 40, 25, 10, 9; seg = cols * cu; z = np.linspace(0, .70, rows * rv + 1); zz = [0, .05, .075, .16, .28, .42, .54, .62, .67, .70]; ax = np.interp(z, zz, [.292, .300, .325, .372, .392, .372, .325, .262, .185, .130]); ay = np.interp(z, zz, [.250, .258, .285, .335, .350, .300, .240, .190, .150, .125]); ker = np.ones(15) / 15; sm_ = lambda q: np.convolve(np.pad(q, 7, 'edge'), ker, 'valid'); ax, ay = sm_(ax), sm_(ay)
        a = np.arange(seg) * 2 * math.pi / seg; U, W = np.meshgrid(a / (2 * math.pi) * cols, z / .70 * rows); h = knit(U, W); rib = np.abs(np.sin(U * math.pi * 1.5)) ** .7; hem = (z < .062)[:, None]; h = np.where(hem, rib * .8, h) * .0165 + .006 * np.sin(U * .31 + W * .5) * np.sin(W * .33); h[0] -= .02
        belly = .035 * np.exp(-((z - .27) / .15) ** 2)[:, None] * np.clip(-np.sin(a), 0, 1); X = np.cos(a) * (ax[:, None] + h); Y = np.sin(a) * (ay[:, None] + h + belly); mk('sweater', np.stack([X, Y, np.broadcast_to(z[:, None], X.shape)], -1).reshape(-1, 3), quads(len(z), seg), s.wool, s.body)
        t = np.linspace(0, 2 * math.pi, 241); P = np.stack([.148 * np.cos(t), .140 * np.sin(t) - .004, np.full_like(t, .693) - .012 * np.sin(-t).clip(0)], 1); mk('collar', *tube(P, .030 + .007 * np.abs(np.sin(t * 24)), 14, (0, 0, 1)), s.wool, s.body)
    def _sleeve(s, P):
        n = len(P); cols, rows = 16, 15; seg = cols * 9; k = np.linspace(0, 1, n); R = np.interp(k, [0, .08, .3, .55, .84, .87, 1], [.100, .120, .118, .108, .097, .080, .078]); a = np.arange(seg) / seg * cols; U, W = np.meshgrid(a, k * rows); h = np.where((k > .86)[:, None], np.abs(np.sin(U * math.pi * 1.5)) ** .7 * .7, knit(U, -W)) * .0155; h[-1] -= .03; h[0] -= .04; return tube(P, R, seg, (0, -1, .01), h)
    def _hands(s):
        s.arm, s.hand, s.wrist = [], [], []; P = bez((0, 0, 0), (0, 0, -.2), (0, 0, -.4), 137)
        F = {}
        fx = (-.044, -.015, .015, .044)
        def base(P, *parts, k=.012, pal=(.062, .038, .060)): d = smin(ell(P, (0, 0, .055), pal), cap(P, (0, 0, -.04), (0, 0, .03), .040, .042), .03); [d := smin(d, p, k) for p in parts]; return d
        F['open'] = lambda P: base(P, *[cap(P, (x, 0, .085), (x * 1.55, -.012, .165 - 9 * x * x), .0205, .018) for x in fx], cap(P, (.040, -.008, .035), (.104, -.022, .085), .023, .019))
        fist = lambda P: [np.minimum(cap(P, (x, -.022, .098), (x, -.066, .082), .0215), cap(P, (x, -.066, .082), (x, -.055, .040), .0205)) for x in fx]
        F['fist'] = lambda P: base(P, *fist(P), cap(P, (.050, -.015, .035), (.034, -.080, .060), .022, .019), k=.007, pal=(.064, .046, .056)); F['thumb'] = lambda P: base(P, *fist(P), cap(P, (.045, -.010, .045), (.135, -.012, .052), .025, .021), k=.007, pal=(.064, .046, .056)); F['point'] = lambda P: base(P, *fist(P)[:3], cap(P, (.044, -.01, .085), (.050, -.015, .185), .0215, .018), cap(P, (.050, -.015, .035), (.020, -.080, .060), .022, .019), k=.007, pal=(.064, .046, .056))
        M = {k: sculpt(f, (-.13, -.13, -.09), (.17, .08, .22), .0058) for k, f in F.items()}; t = np.linspace(0, 2 * math.pi, 49)
        for q in (0, 1):
            s.arm.append(mk('sleeve', *s._sleeve(P), s.wool, s.body)); e = empty('hand', s.body); s.hand.append(({}, e))
            for k, (v, f) in M.items():
                g = -1 if q else 1; h = empty(k, e); mk(k, v * A([g, 1, 1]), f if g > 0 else f[:, ::-1], s.skin2, h); s.hand[q][0][k] = h
                if q: x = -g * -.015; rz, ry = (.112, -.008) if k == 'open' else (.080, -.066); x = .015 * -g if k != 'open' else .020 * -g; mk('ring', *tube(np.stack([x + .0235 * np.cos(t), ry + (.0235 * np.sin(t) if k == 'open' else .024 * np.sin(t)), np.full_like(t, rz)], 1) if k == 'open' else np.stack([x + .0245 * np.cos(t), np.full_like(t, -.062) + .0245 * np.sin(t), np.full_like(t, .062)], 1), .0062, 8, (0, 0, 1)), s.gold, h)
            if not q: w = empty('watch', e, (0, 0, -.085)); mk('strap', *tube(np.stack([.083 * np.cos(t), .083 * np.sin(t), np.zeros_like(t)], 1), .024, 10, (1, 0, 0), flat=.35), s.grey, w); d = [tube([(0, .066, 0), (0, .070, 0), (0, .098, 0), (0, .102, 0), (0, .1021, 0)], A([.0001, .046, .046, .040, .0001]), 32, (0, 0, 1))]; mk('face', *join(d), s.black, w); mk('hand', *join([tube([(0, .105, 0), (.010, .105, .026)], .0035, 6), tube([(0, .105, 0), (-.022, .105, .006)], .0035, 6)]), s.sole, w)
    # ----- legs
    def _leg(s, P):
        n = len(P); k = np.linspace(0, 1, n); seg = 56; R = np.interp(k, [0, .25, .5, .8, 1], [.130, .162, .150, .140, .148]); a = np.arange(seg) * 2 * math.pi / seg; g = np.exp(-((k - .90) / .12) ** 2)[:, None] * .016 * np.sin(k[:, None] * 62 + 1.3 * np.sin(a)) + np.exp(-((k - .50) / .13) ** 2)[:, None] * .010 * np.sin(k[:, None] * 48 + 1.8 * np.cos(a)) + .006 * np.sin(3 * a + k[:, None] * 9); g[-1] -= .03; return tube(P, R, seg, (0, -1, .01), g)
    def _legs(s):
        f = lambda P: smin(ell(P, (0, 0, .02), (.285, .245, .13)), smin(ell(P, (-.13, 0, -.06), (.165, .19, .12)), ell(P, (.13, 0, -.06), (.165, .19, .12)), .03), .05); mk('hips', *sculpt(f, (-.36, -.3, -.24), (.36, .3, .2), .014), s.jean, s.body); s.leg, s.foot = [], []; P = bez((0, 0, 0), (0, 0, -.2), (0, 0, -.5), 90)
        up = lambda P: smax(smin(ell(P, (0, -.075, .035), (.088, .155, .062)), cap(P, (0, .02, .03), (0, .03, .10), .082, .074), .05), -(P[..., 2] - .0), .01); so = lambda P: smax(smin(ell(P, (0, -.085, .0), (.100, .176, .040)), ell(P, (0, .035, .0), (.088, .085, .040)), .05), -(P[..., 2] + .030), .008)
        U, S_ = sculpt(up, (-.13, -.27, -.03), (.13, .15, .20), .009), sculpt(so, (-.13, -.29, -.05), (.13, .15, .06), .009); lace = []
        for i in range(4): y = -.135 + .032 * i; z = .098 + .013 * i; [lace.append(tube(bez((-.040 * q, y, z - .012), (0, y + .010, z + .014), (.040 * q, y + .026, z), 9), .0075, 7)) for q in (-1, 1)]
        for q in (-1, 1): a = np.linspace(0, 2 * math.pi, 22); lace.append(tube(np.stack([q * (.034 * (1 - np.cos(a))), -.030 - .03 * np.sin(a) * .8, .150 + .010 * np.sin(a)], 1), .007, 7))
        for q in (0, 1): s.leg.append(mk('leg', *s._leg(P), s.jean, s.root)); e = empty('foot', s.root); s.foot.append(e); mk('upper', *U, s.shoe, e); mk('sole', *S_, s.sole, e); mk('lace', *join(lace), s.shoe, e)
    # ----- posing: everything is set for every picture
    REST = dict(pos=(0, 0, 0), turn=0, lean=(0, 0, 0), squash=1., bob=0, head=(0, 0, 0), look=(0, 0), lids=(.15, .15), low=.0, brows=((0, 0), (0, 0)), mouth='smile', hands=((-.47, -.12, .10), (.47, -.12, .10)), hrot=((0, 0, 0), (0, 0, 0)), hpose=('open', 'open'), bend=((-1, .35, -.1), (1, .35, -.1)), feet=((-.165, -.02, .03), (.165, -.02, .03)), frot=((0, 0, -.16), (0, 0, .16)))
    def pose(s, **k):
        p = {**s.REST, **k}; s.root.location = p['pos']; s.root.rotation_euler = (0, 0, p['turn']); q = p['squash']; s.body.location = (0, 0, .70 + p['bob']); s.body.rotation_euler = p['lean']; s.body.scale = (q ** -.5, q ** -.5, q); s.head.rotation_euler = p['head']
        for i in (0, 1): s.eye[i].rotation_euler = (p['look'][1], 0, p['look'][0]); s.lid[i].rotation_euler = (-.95 + 1.65 * p['lids'][i], 0, 0); s.low[i].rotation_euler = (.75 - .95 * max(0, p['lids'][i] - .45) - .7 * p['low'], 0, 0); g = 1 if i else -1; s.brow[i].location = (g * .10, -.245, .148 + p['brows'][i][0]); s.brow[i].rotation_euler = (0, g * -p['brows'][i][1], 0)      # brow: (raise, angry +)
        for n, e in s.mouth.items(): [setattr(c, 'hide_render', n != p['mouth']) for c in e.children]
        for i in (0, 1):
            g = 1 if i else -1; H = A(p['hands'][i], float); Sh = A([g * .272, 0, .535]); d = H - Sh; L = np.linalg.norm(d); b = A(p['bend'][i], float); b = b / np.linalg.norm(b) * math.sqrt(max(.0009, .29 ** 2 - (L / 2) ** 2)) * 1.35; P = bez(Sh - A([g * .05, 0, -.01]), (Sh + H) / 2 + b, H, 137); v, _ = s._sleeve(P); me = s.arm[i].data; me.vertices.foreach_set('co', v.astype(np.float32).ravel()); me.update()
            t = P[-1] - P[-6]; t /= np.linalg.norm(t); e = s.hand[i][1]; e.location = H + t * .035; e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = V(t).to_track_quat('Z', 'Y') @ Euler(p['hrot'][i]).to_quaternion()
            for n, h in s.hand[i][0].items(): [setattr(c, 'hide_render', n != p['hpose'][i]) for c in h.children]
            f = A(p['feet'][i], float); s.foot[i].location = f; s.foot[i].rotation_euler = p['frot'][i]; bpy_ = Euler(p['lean']).to_matrix() @ V((g * .135, 0, -.03)); hip = A([bpy_.x, bpy_.y, .70 + p['bob'] + bpy_.z]); an = f + A([0, .025, .10]); mid = (hip + an) / 2 + A([0, -1, 0]) * max(0, .56 - np.linalg.norm(hip - an)) * .9; v, _ = s._leg(bez(hip, mid, an, 90)); me = s.leg[i].data; me.vertices.foreach_set('co', v.astype(np.float32).ravel()); me.update()
