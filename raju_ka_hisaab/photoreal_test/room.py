# A photorealistic test picture for Raju E02: everything is modelled and shaded in Python, rendered with Cycles.
# python room.py OUT.png WIDTH HEIGHT SAMPLES [hero|close|toy]
import bpy, bmesh, sys, math, random, os, time
from mathutils import Vector, Matrix, noise, Euler
OUT, W, H, SPP = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); SHOT = sys.argv[5] if len(sys.argv) > 5 else 'hero'
D = os.path.dirname(os.path.abspath(__file__)); random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; C = S.collection

# ---------- materials
class M:
    """Principled material with a few helpers for procedural nodes."""
    def __init__(s, name, col=(.8, .8, .8), rough=.5, **k):
        s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.t = s.m.node_tree; s.p = s.t.nodes['Principled BSDF']; s.set('Base Color', (*col, 1)); s.set('Roughness', rough)
        for a, v in k.items(): s.set(a.replace('_', ' '), v)
    def set(s, n, v): s.p.inputs[n].default_value = v
    def n(s, kind, **k):
        x = s.t.nodes.new('ShaderNode' + kind)
        for a, v in k.items():
            if hasattr(x, a): setattr(x, a, v)
            else: x.inputs[a.replace('_', ' ')].default_value = v
        return x
    def l(s, a, b, o=0): s.t.links.new(a.outputs[o] if hasattr(a, 'outputs') else a, s.p.inputs[b] if isinstance(b, str) else b)
    def co(s, scale=(1, 1, 1), kind='Object', rot=(0, 0, 0)):
        c = s.n('TexCoord'); m = s.n('Mapping'); m.inputs['Scale'].default_value = scale; m.inputs['Rotation'].default_value = rot; s.t.links.new(c.outputs[kind], m.inputs[0]); return m
    def noise(s, co, scale, detail=6, rough=.55, dist=0): x = s.n('TexNoise', Scale=scale, Detail=detail, Roughness=rough, Distortion=dist); s.t.links.new(co.outputs[0], x.inputs['Vector']); return x
    def ramp(s, src, stops, o=0):
        r = s.n('ValToRGB'); e = r.color_ramp.elements
        while len(e) < len(stops): e.new(.5)
        for q, (at, c) in zip(e, stops): q.position = at; q.color = (*c, 1) if len(c) == 3 else c
        s.t.links.new(src.outputs[o], r.inputs[0]); return r
    def rr(s, src, a, b, lo=0, hi=1, o=0): r = s.n('MapRange'); [setattr(r.inputs[i], 'default_value', v) for i, v in ((1, lo), (2, hi), (3, a), (4, b))]; s.t.links.new(src.outputs[o], r.inputs[0]); return r
    def bump(s, src, strength, dist=.001, o=0, prev=None):
        b = s.n('Bump', Strength=strength, Distance=dist); s.t.links.new(src.outputs[o], b.inputs['Height']); prev and s.t.links.new(prev.outputs[0], b.inputs['Normal']); s.t.links.new(b.outputs[0], s.p.inputs['Normal']); return b
    def image(s, f): c = s.n('TexCoord'); i = s.n('TexImage'); i.image = bpy.data.images.load(f'{D}/{f}'); s.t.links.new(c.outputs['UV'], i.inputs[0]); s.l(i, 'Base Color'); return i
g3 = lambda v: (v, v, v)

def wood(name, dark, mid, light, scale=1, rough=(.22, .42), coat=.35):
    m = M(name); c = m.co((1.1 * scale, 14 * scale, 14 * scale)); a = m.noise(c, 1.6, 8, .6, 1.2); c2 = m.co((3 * scale, 160 * scale, 160 * scale)); b = m.noise(c2, 1.5, 4, .6)
    mix = m.n('MixRGB', blend_type='MULTIPLY'); mix.inputs[0].default_value = .55; r = m.ramp(a, [(.28, dark), (.5, mid), (.72, light)]); r2 = m.ramp(b, [(.35, g3(.45)), (.6, g3(1))]); m.t.links.new(r.outputs[0], mix.inputs[1]); m.t.links.new(r2.outputs[0], mix.inputs[2]); m.l(mix, 'Base Color')
    sm = m.noise(m.co(), 7, 5, .6); m.l(m.rr(sm, *rough, .35, .7), 'Roughness'); m.set('Coat Weight', coat); m.set('Coat Roughness', .12); m.bump(b, .12, .0006); return m.m
def plaster(name, col, bump=.12):
    m = M(name, col, .82); n1 = m.noise(m.co(), 1.3, 3); mix = m.ramp(n1, [(.3, tuple(x * .93 for x in col)), (.7, col)]); m.l(mix, 'Base Color'); m.bump(m.noise(m.co(), 170, 4, .6), bump, .0008); return m.m
def fabric(name, col, scale=900, sheen=.35):
    m = M(name, col, .92, Sheen_Weight=sheen, Sheen_Roughness=.4); co = m.co(kind='Object'); w1 = m.n('TexWave', Scale=scale / 6.3, bands_direction='X'); w2 = m.n('TexWave', Scale=scale / 6.3, bands_direction='Z'); w3 = m.n('TexWave', Scale=scale / 6.3, bands_direction='Y')
    for w in (w1, w2, w3): m.t.links.new(co.outputs[0], w.inputs['Vector'])
    a = m.n('Math', operation='ADD'); b = m.n('Math', operation='ADD'); m.t.links.new(w1.outputs[1], a.inputs[0]); m.t.links.new(w2.outputs[1], a.inputs[1]); m.t.links.new(a.outputs[0], b.inputs[0]); m.t.links.new(w3.outputs[1], b.inputs[1])
    n1 = m.noise(co, 60, 5, .7); m.l(m.ramp(n1, [(.3, tuple(x * .72 for x in col)), (.7, tuple(min(1, x * 1.12) for x in col))]), 'Base Color'); m.bump(b, .35, .0006); return m.m
def steel(name='steel', rough=(.13, .27)):
    m = M(name, (.72, .71, .69), .2, Metallic=1); n1 = m.noise(m.co((1, 1, 1)), 26, 6, .65); m.l(m.rr(n1, *rough, .35, .7), 'Roughness'); s = m.noise(m.co((400, 6, 6)), 1.5, 3); m.bump(s, .035, .0004); return m.m
def plastic(name, col, rough=.34, grain=.05):
    m = M(name, col, rough, Specular_IOR_Level=.45); n1 = m.noise(m.co(), 35, 6, .7); m.l(m.rr(n1, rough - .07, rough + .12, .35, .7), 'Roughness'); m.bump(m.noise(m.co(), 2600, 2), grain, .0002); return m.m
def glow(name, col, k): m = M(name, (0, 0, 0)); m.set('Emission Color', (*col, 1)); m.set('Emission Strength', k); return m.m
def glass(name='glass'):
    m = M(name, (1, 1, 1), .01, Transmission_Weight=1, IOR=1.47); out = next(n for n in m.t.nodes if n.type == 'OUTPUT_MATERIAL'); lp = m.n('LightPath'); tr = m.n('BsdfTransparent'); mx = m.n('MixShader'); m.t.links.new(lp.outputs['Is Shadow Ray'], mx.inputs[0]); m.t.links.new(m.p.outputs[0], mx.inputs[1]); m.t.links.new(tr.outputs[0], mx.inputs[2]); m.t.links.new(mx.outputs[0], out.inputs[0]); return m.m

# ---------- shapes
def obj(name, me, mat=None, loc=(0, 0, 0), rot=(0, 0, 0), smooth=True):
    o = bpy.data.objects.new(name, me); C.objects.link(o); o.location = loc; o.rotation_euler = rot
    if mat: me.materials.append(mat)
    if smooth: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    return o
def mesh(name, v, f): me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in v], [], f); me.update(); return me
def box(name, size, loc, mat, bevel=.005, seg=4, rot=(0, 0, 0), sub=0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); [setattr(v, 'co', Vector(a * b for a, b in zip(v.co, size))) for v in bm.verts]; me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = obj(name, me, mat, loc, rot)
    if bevel: b = o.modifiers.new('b', 'BEVEL'); b.width = min(bevel, min(size) * .499); b.segments = seg; b.harden_normals = True
    return o
def lathe(name, prof, mat, loc=(0, 0, 0), n=96, closed=False):
    v = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z) for r, z in prof for i in range(n)]; k = len(prof); f = [(j * n + i, j * n + (i + 1) % n, ((j + 1) % k) * n + (i + 1) % n, ((j + 1) % k) * n + i) for j in range(k if closed else k - 1) for i in range(n)]
    o = obj(name, mesh(name, v, f), mat, loc); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def grid(name, nx, ny, fn, mat, uv=False):
    v = [fn(i / nx, j / ny) for j in range(ny + 1) for i in range(nx + 1)]; f = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]; me = mesh(name, v, f)
    if uv: u = me.uv_layers.new(); [setattr(u.data[l.index], 'uv', ((l.vertex_index % (nx + 1)) / nx, (l.vertex_index // (nx + 1)) / ny)) for l in me.loops]
    return obj(name, me, mat)
def pillow(name, w, h, t, mat, loc, rot):
    n = 40
    def f(u, v, s): x, y = u * 2 - 1, v * 2 - 1; e = max(0, (1 - x ** 4) * (1 - y ** 4)) ** .55; k = 1 - .07 * (abs(x * y)) - .05 * (1 - abs(x)) * abs(y) ** 3 - .05 * (1 - abs(y)) * abs(x) ** 3; wr = .05 * noise.noise(Vector((x * 2.2, y * 2.2, s * 3 + w * 9))) * e; return (x * w / 2 * k, y * h / 2 * k, s * t / 2 * (e + wr))
    a = grid(name + 'a', n, n, lambda u, v: f(u, v, 1), mat); b = grid(name + 'b', n, n, lambda u, v: f(1 - u, v, -1), mat)
    for o in (a, b): o.location = loc; o.rotation_euler = rot
def text(name, s, size, mat, loc, rot): c = bpy.data.curves.new(name, 'FONT'); c.body = s; c.size = size; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = .0004; o = bpy.data.objects.new(name, c); C.objects.link(o); o.location = loc; o.rotation_euler = rot; c.materials.append(mat); return o

# ---------- room
wallM = plaster('wall', (.80, .72, .60)); sideM = plaster('side', (.84, .80, .73)); white = plastic('white', (.86, .86, .84), .32); offw = plastic('offw', (.80, .79, .75), .4); black = plastic('black', (.015, .015, .017), .3)
def tilefloor():
    m = M('floor', (.7, .66, .6), .12, Coat_Weight=.4, Coat_Roughness=.05); b = m.n('TexBrick', offset=0, Scale=1.0); b.inputs['Mortar Size'].default_value = .003; b.inputs['Brick Width'].default_value = .6; b.inputs['Row Height'].default_value = .6; co = m.co(); m.t.links.new(co.outputs[0], b.inputs['Vector']); v = m.noise(co, 3, 10, .65, 1.8); r = m.ramp(v, [(.35, (.60, .54, .46)), (.5, (.72, .67, .59)), (.62, (.78, .74, .67))]); m.t.links.new(r.outputs[0], b.inputs['Color1']); m.t.links.new(r.outputs[0], b.inputs['Color2']); b.inputs['Mortar'].default_value = (.35, .32, .28, 1); m.l(b, 'Base Color'); m.l(m.rr(m.noise(co, 9, 6), .07, .2, .35, .7), 'Roughness'); return m.m
YW, XL, XR, ZC = 3.3, -1.75, 1.9, 2.85
box('floor', (6, 8, .1), (0, .5, -.05), tilefloor(), 0); box('back', (6, .1, 3.2), (0, YW + .05, 1.4), wallM, 0); box('right', (.1, 8, 3.2), (XR + .05, .5, 1.4), sideM, 0); box('ceil', (6, 8, .1), (0, .5, ZC + .05), plaster('ceil', (.88, .87, .84)), 0); box('rear', (6, .1, 3.2), (0, -3, 1.4), sideM, 0)
# left wall with a window from y .7 to 2.3, z .85 to 2.25
y0, y1, z0, z1 = .75, 2.35, .85, 2.3
for a, b, c, d in ((-3.5, y0, 0, 3), (y1, 4.5, 0, 3), (y0, y1, 0, z0), (y0, y1, z1, 3)): box('left', (.16, b - a, d - c), (XL - .08, (a + b) / 2, (c + d) / 2), sideM, 0)
fr = plastic('frame', (.78, .77, .74), .35)
for y in (y0 + .03, (y0 + y1) / 2, y1 - .03): box('fr', (.05, .05, z1 - z0), (XL - .06, y, (z0 + z1) / 2), fr, .006)
for z in (z0 + .03, z1 - .03): box('fr', (.05, y1 - y0, .05), (XL - .06, (y0 + y1) / 2, z), fr, .006)
box('sill', (.22, y1 - y0 + .12, .035), (XL + .02, (y0 + y1) / 2, z0 - .01), fr, .008)
box('skirt', (6, .02, .1), (0, YW - .01, .05), wood('skirt', (.05, .02, .01), (.12, .05, .02), (.2, .09, .04)), .004)
# curtains: folds that move a little
cloth = fabric('curtain', (.62, .50, .33), 700, .5); p = cloth.node_tree.nodes['Principled BSDF']; p.inputs['Transmission Weight'].default_value = .0; p.inputs['Subsurface Weight'].default_value = .35; p.inputs['Subsurface Radius'].default_value = (.01, .008, .005)
for a, b in ((y0 - .28, y0 + .3), (y1 - .42, y1 + .3)):
    def f(u, v, a=a, b=b):
        y = a + (b - a) * u; amp = .035 * (.55 + .6 * (1 - v)); q = u * (b - a) * 62 + .9 * noise.noise(Vector((u * 3, v * 1.5, a))); return (XL + .1 + amp * math.sin(q) + .015 * noise.noise(Vector((u * 6, v * 3, a + 3))), y + .02 * math.sin(q * .5 + v * 2) * (1 - v), .04 + v * 2.46)
    grid('curt', 220, 40, f, cloth)
rod = lathe('rod', [(0, 0), (.012, 0), (.012, 2.5), (0, 2.5)], M('brass', (.45, .33, .16), .25, Metallic=1).m, (XL + .1, .3, 2.53)); rod.rotation_euler = (-math.pi / 2, 0, 0)

# ---------- split AC on the back wall
def ac(cx, z):
    y = YW; w, h, d = .92, .30, .215; prof = [(0, 0), (-.13, 0), (-.175, .02), (-.205, .075), (-.213, .15), (-.21, .24), (-.19, .285), (-.16, .3), (0, .3)]      # (y, z): the side of the case
    v = [(x, y + a, z + b) for x in (-w / 2, w / 2) for a, b in prof]; n = len(prof); f = [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)] + [tuple(range(n))[::-1], tuple(range(n, 2 * n))]
    me = mesh('ac', v, f); o = obj('ac', me, white, (cx, 0, 0), smooth=True); b = o.modifiers.new('b', 'BEVEL'); b.width = .012; b.segments = 5; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(50); o.modifiers.new('n', 'WEIGHTED_NORMAL')
    box('slot', (w * .84, .10, .012), (cx, y - .125, z + .012), black, .003, rot=(math.radians(-24), 0, 0)); fl = box('flap', (w * .83, .085, .008), (cx, y - .185, z - .018), white, .003, rot=(math.radians(38), 0, 0))
    for i in range(18): box('vane', (.0025, .05, .02), (cx - .37 + i * .0435, y - .12, z + .006), offw, 0, rot=(0, 0, .25))
    box('seam', (w + .002, .004, .0025), (cx, y - .2125, z + .088), M('seam', (.25, .25, .25), .6).m, 0)
    text('led', '24', .046, glow('led', (.45, .95, 1), 9), (cx + .33, y - .2165, z + .165), (math.pi / 2, 0, 0)); text('deg', '°C', .022, glow('led2', (.45, .95, 1), 9), (cx + .375, y - .2165, z + .172), (math.pi / 2, 0, 0))
    pipe = plastic('pipe', (.82, .81, .77), .5); box('pipe', (.05, .05, .7), (cx + .53, y - .03, z + .42), pipe, .01); box('pipe', (.12, .05, .05), (cx + .49, y - .03, z + .1), pipe, .01)
ac(.03, 2.16)

# ---------- sofa, cushions, lamp, plant, picture, switchboard
sofa = fabric('sofa', (.10, .17, .22), 620)
box('base', (1.75, .8, .24), (0, 2.78, .26), sofa, .05, 8)
for x in (-.42, .42): box('seat', (.82, .74, .19), (x, 2.70, .455), sofa, .07, 10)
for x in (-.42, .42): box('backc', (.80, .22, .50), (x, 3.06, .74), sofa, .09, 10, rot=(math.radians(-10), 0, 0))
for x in (-.98, .98): box('arm', (.22, .86, .52), (x, 2.76, .38), sofa, .08, 10)
pillow('c1', .44, .44, .17, fabric('mustard', (.62, .33, .05), 520), (-.55, 2.72, .77), (math.radians(72), 0, math.radians(14))); pillow('c2', .42, .42, .16, fabric('cream', (.72, .64, .50), 520), (.52, 2.74, .76), (math.radians(74), 0, math.radians(-16)))
for x in (-.8, .8): box('leg', (.05, .05, .14), (x, 2.45, .07), wood('leg', (.05, .02, .01), (.12, .05, .02), (.2, .09, .04)), .005)
sb = plastic('switch', (.88, .87, .83), .28); box('board', (.22, .012, .09), (1.02, YW - .006, 1.28), sb, .006)
for i in range(4): box('sw', (.026, .012, .048), (.95 + i * .034, YW - .014, 1.28), sb, .003, rot=(math.radians(7 if i % 2 else -7), 0, 0))
# picture on the wall: an abstract print
art = M('art', (1, 1, 1), .6); r = art.ramp(art.noise(art.co((1.4, 1, 2.2)), 1.7, 3, .5, 1.5), [(.30, (.05, .12, .16)), (.45, (.55, .30, .08)), (.56, (.80, .62, .36)), (.7, (.72, .22, .08))]); art.l(r, 'Base Color')
box('frame', (.42, .025, .56), (-.05, YW - .013, 1.56), wood('fr', (.03, .015, .01), (.07, .03, .015), (.12, .05, .03)), .004); box('mat', (.37, .01, .51), (-.05, YW - .026, 1.56), M('mat', (.85, .83, .78), .8).m, 0); box('art', (.26, .004, .38), (-.05, YW - .032, 1.56), art.m, 0)
# floor lamp, right
brass = M('brass2', (.55, .38, .16), .22, Metallic=1).m; lathe('pole', [(0, 0), (.14, 0), (.14, .015), (.012, .03), (.012, 1.45), (0, 1.45)], brass, (1.42, 2.92, 0)); sh = M('shade', (.9, .78, .58), .9); sh.set('Subsurface Weight', 0); sh.set('Emission Color', (1, .55, .22, 1)); sh.set('Emission Strength', 1.7); lathe('shade', [(.19, 1.32), (.13, 1.62)], sh.m, (1.42, 2.92, 0))
li = bpy.data.lights.new('bulb', 'POINT'); li.energy = 16; li.color = (1, .62, .32); li.shadow_soft_size = .05; o = bpy.data.objects.new('bulb', li); o.location = (1.42, 2.92, 1.44); C.objects.link(o)
# plant, left corner
leaf = M('leaf', (.05, .17, .035), .33, Subsurface_Weight=.12, Coat_Weight=.25); n1 = leaf.noise(leaf.co(), 9, 5); leaf.l(leaf.ramp(n1, [(.3, (.02, .085, .02)), (.7, (.08, .24, .05))]), 'Base Color'); lathe('pot', [(0, 0), (.12, 0), (.165, .3), (.15, .3), (.14, .26), (0, .26)], plaster('pot', (.50, .19, .09), .3), (-1.36, 2.95, 0))
for i in range(30):
    a = i * 2.4; L = .5 + .35 * random.random(); lean = .25 + .75 * random.random() * (i / 30 + .3); hgt = .55 + .75 * random.random()
    def f(u, v, a=a, L=L, lean=lean, hgt=hgt):
        t = v; r = lean * .42 * t ** 1.6 + .02; z = .26 + hgt * math.sin(min(1, t * 1.15) * math.pi / 2) - .22 * lean * t ** 4; wdt = .058 * (math.sin(math.pi * max(0, (t - .3) / .7)) ** .7 if t > .3 else .06); s = (u - .5) * 2; return (-1.36 + r * math.cos(a) - s * wdt * math.sin(a), 2.95 + r * math.sin(a) + s * wdt * math.cos(a), z + .018 * abs(s) * (t > .3) + .006 * math.sin(t * 30 + a))
    grid('leaf', 6, 34, f, leaf.m)

# ---------- table with the story of episode 2
T = .74; top = wood('table', (.055, .022, .010), (.17, .072, .028), (.30, .145, .06), 1.0); box('top', (1.5, .82, .035), (0, .68, T - .0175), top, .008, 5)
for x in (-.68, .68):
    for y in (.34, 1.02): box('tl', (.055, .055, T - .035), (x, y, (T - .035) / 2), top, .006)
# plate, bowl, chutney
PX, PY = .115, .70; st = steel(); lathe('plate', [(0, .003), (.092, .003), (.104, .009), (.122, .0125), (.127, .0135), (.1285, .0125), (.127, .0115), (.105, .0068), (.094, .0008), (0, .0008)], st, (PX, PY, T))
BX, BY = PX + .066, PY - .046; lathe('bowl', [(0, .002), (.020, .002), (.030, .012), (.0335, .028), (.0355, .030), (.0345, .031), (.0325, .029), (.029, .013), (.019, .0035), (0, .0035)], st, (BX, BY, T + .003))
ch = M('chutney', (.10, .19, .02), .22, Subsurface_Weight=.25, Coat_Weight=.5, Coat_Roughness=.08); ch.set('Subsurface Radius', (.004, .006, .002)); nn = ch.noise(ch.co(), 260, 5, .7); ch.l(ch.ramp(nn, [(.35, (.045, .11, .012)), (.6, (.13, .24, .03)), (.75, (.25, .33, .07))]), 'Base Color'); ch.bump(nn, .5, .0012)
grid('chut', 60, 60, lambda u, v: (lambda r, a: (BX + r * math.cos(a), BY + r * math.sin(a), T + .003 + .0215 + .0012 * noise.noise(Vector((r * math.cos(a) * 140, r * math.sin(a) * 140, 0)))))(v * .0318, u * 2 * math.pi), ch.m)
# samosas: a soft pyramid of dough with a pinched seam, blisters and fried colours
dough = M('dough', (.55, .27, .07), .42, Subsurface_Weight=.18, Coat_Weight=.14, Coat_Roughness=.32); dough.set('Subsurface Radius', (.006, .003, .001)); co = dough.co(); n1 = dough.noise(co, 28, 7, .62, .4); n2 = dough.noise(co, 240, 4, .6); vor = dough.n('TexVoronoi', Scale=150); dough.t.links.new(co.outputs[0], vor.inputs['Vector'])
mx = dough.n('MixRGB', blend_type='MULTIPLY'); mx.inputs[0].default_value = .5; dough.t.links.new(dough.ramp(n1, [(.28, (.17, .050, .008)), (.42, (.40, .145, .022)), (.56, (.60, .27, .050)), (.74, (.72, .40, .11))]).outputs[0], mx.inputs[1]); dough.t.links.new(dough.ramp(n2, [(.35, g3(.55)), (.62, g3(1))]).outputs[0], mx.inputs[2]); dough.l(mx, 'Base Color'); dough.l(dough.rr(n1, .36, .62, .3, .7), 'Roughness'); b1 = dough.bump(n2, .5, .0014); dough.bump(vor, .35, .0014, 0, b1)
def samosa(loc, rz, tilt=(0, 0), s=1., seed=0):
    A = [Vector((.040 * math.cos(a), .040 * math.sin(a), 0)) for a in (math.pi / 2, math.pi * 7 / 6, math.pi * 11 / 6)] + [Vector((0, .004, .066))]; ctr = Vector((0, 0, .019)); N = 44; bm = bmesh.new()
    for tri in ((0, 1, 3), (1, 2, 3), (2, 0, 3), (0, 2, 1)):
        a, b, c = (A[i] for i in tri); idx = {}
        for i in range(N + 1):
            for j in range(N + 1 - i): idx[i, j] = bm.verts.new(a + (b - a) * i / N + (c - a) * j / N)
        for i in range(N):
            for j in range(N - i):
                bm.faces.new((idx[i, j], idx[i + 1, j], idx[i, j + 1]))
                if i + j < N - 1: bm.faces.new((idx[i + 1, j], idx[i + 1, j + 1], idx[i, j + 1]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for v in bm.verts:
        p = v.co.copy(); d = p - ctr; q = ctr + d.normalized() * .031; k = .50 * (1 - max(0, p.z / .066) ** 2.2 * .75); r = p.lerp(q, k); e = Vector((seed * 3.1, seed * 1.7, 0))
        r += d.normalized() * (.0040 * noise.noise(p * 45 + e) + .0017 * noise.noise(p * 130 + e) + .0007 * noise.noise(p * 330 + e))
        t = max(0, 1 - abs(math.atan2(p.x, p.y)) / .15) if p.y > .004 and p.z > .003 else 0                         # the pinched seam runs down one edge
        r += Vector((0, 1, .25)) * t * (.0030 + .0007 * math.sin(p.z * 780 + seed)); r.z = max(r.z, .0008 + .0006 * noise.noise(p * 90)); v.co = r * s
    me = bpy.data.meshes.new('samosa'); bm.to_mesh(me); bm.free(); o = obj('samosa', me, dough.m, loc, (tilt[0], tilt[1], rz)); u = o.modifiers.new('s', 'SUBSURF'); u.levels = 1; u.render_levels = 1
Z = T + .0024
samosa((PX - .055, PY - .028, Z), 2.6, seed=1); samosa((PX - .012, PY + .052, Z), .7, seed=2, s=1.04); samosa((PX + .058, PY + .036, Z), -1.1, seed=3, s=.97); samosa((PX - .006, PY + .000, Z + .040), 4.1, (math.radians(26), math.radians(-14)), .95, 4); samosa((PX + .002, PY - .058, Z), 5.4, seed=5, s=.96)
# crumbs
for i in range(46):
    a, r = random.random() * 6.28, .05 + .12 * random.random() ** 1.5; s = .0006 + .0016 * random.random() ** 2; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=s)
    for v in bm.verts: v.co *= 1 + .5 * random.random()
    me = bpy.data.meshes.new('crumb'); bm.to_mesh(me); bm.free(); x, y = PX + r * math.cos(a), PY + r * math.sin(a); obj('crumb', me, dough.m, (x, y, T + s * .7 + (.0045 if r < .09 else .012 if r < .128 else 0)))
# chai in a small ribbed glass
GX, GY = .255, .90; g = glass(); prof = [(0, 0), (.024, 0), (.0265, .003), (.0345, .088), (.0347, .0895), (.0325, .0885), (.0250, .009), (.022, .0075), (0, .0075)]; o = lathe('glass', prof, g, (GX, GY, T), 120)
for v in o.data.vertices:
    r = math.hypot(v.co.x, v.co.y)
    if .012 < v.co.z < .064 and r > .0262 + (v.co.z * .06): pass
tea = M('tea', (.60, .31, .13), .10, Subsurface_Weight=.5, IOR=1.34); tea.set('Subsurface Radius', (.012, .006, .003)); lathe('tea', [(0, .0077), (.0226, .0074), (.0256, .0090), (.0318, .0700), (.0321, .0710), (.031, .0704), (0, .0702)], tea.m, (GX, GY, T))
foam = M('foam', (.62, .38, .20), .25, Subsurface_Weight=.4).m
for i in range(120):
    a = random.random() * 6.28; r = .0302 - .004 * random.random() ** 2.5; s = .0005 + .0011 * random.random(); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=6, radius=s); me = bpy.data.meshes.new('foam'); bm.to_mesh(me); bm.free(); obj('foam', me, foam, (GX + r * math.cos(a), GY + r * math.sin(a), T + .0705))
# the bill: folded paper, a little curled
paper = M('paper', (1, 1, 1), .62, Subsurface_Weight=.08); paper.image('bill.png'); paper.bump(paper.noise(paper.co(), 900, 3), .06, .0003); paper.set('Subsurface Radius', (.002, .002, .002)); bw, bh = .185, .2616; BA = math.radians(13); bx, by = -.125, .845
def sheet(u, v):
    x, y = (u - .5) * bw, (v - .5) * bh; z = .0012 + .010 * max(0, (u - .82) / .18) ** 2 * (.4 + v) + .013 * max(0, (v - .85) / .15) ** 2 + .0045 * (max(0, 1 - abs(v - .5) / .10)) ** 1.6 + .0009 * noise.noise(Vector((x * 25, y * 25, 1))) + .0009; return (bx + x * math.cos(BA) - y * math.sin(BA), by + x * math.sin(BA) + y * math.cos(BA), T + z)
grid('bill', 90, 120, sheet, paper.m, True)
# the remote control
RX, RY, RA = -.135, .575, math.radians(24)
def rem(x, y): return (RX + x * math.cos(RA) - y * math.sin(RA), RY + x * math.sin(RA) + y * math.cos(RA))
rl, rw, rh = .165, .052, .019; body = plastic('remote', (.84, .84, .81), .36, .12); box('remote', (rw, rl, rh), (*rem(0, 0), T + rh / 2), body, .0075, 8, (0, 0, RA)); zt = T + rh
box('bezel', (.043, .047, .0012), (*rem(0, .050), zt + .0002), M('bezel', (.02, .02, .022), .08, Coat_Weight=1).m, .0006, 3, (0, 0, RA))
lcd = M('lcd', (1, 1, 1), .12, Coat_Weight=1, Coat_Roughness=.03); im = lcd.image('lcd.png'); lcd.t.links.new(im.outputs[0], lcd.p.inputs['Emission Color']); lcd.set('Emission Strength', .22)
def scr(u, v): x, y = (u - .5) * .0365, (v - .5) * .039; return (*rem(x, y + .050), zt + .0011)
grid('lcd', 1, 1, scr, lcd.m, True)
bg = plastic('btn', (.50, .54, .57), .45, .1); bo = plastic('btno', (.80, .22, .03), .42, .1); tx = M('ink', (.95, .95, .95), .6).m
def button(x, y, w, h, m, s, sz=.0052): box('b', (w, h, .0035), (*rem(x, y), zt + .0008), m, .0017, 5, (0, 0, RA)); s and text('t', s, sz, tx, (*rem(x, y), zt + .0024), (0, 0, RA))
button(-.0125, .013, .014, .0085, bo, 'ON'); button(.0125, .013, .014, .0085, bg, 'MODE', .0036); button(0, -.004, .024, .0115, bg, '+', .010); button(0, -.019, .024, .0115, bg, '-', .010)
for i, s in enumerate(('FAN', 'SWING', 'TIMER', 'SLEEP')): button(-.0125 + .025 * (i % 2), -.036 - .015 * (i // 2), .016, .0085, bg, s, .0033)

if SHOT == 'toy':                               # Raju as a small vinyl figure that stands on the real table
    vb = M('vinylb', (.012, .012, .014), .30, Coat_Weight=.5, Coat_Roughness=.12).m; vw = M('vinylw', (.86, .85, .82), .26, Coat_Weight=.4, Coat_Roughness=.1).m; F = Vector((-.02, .60, T))
    def ball(p, r, m, sc=(1, 1, 1)): bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=32, radius=r); me = bpy.data.meshes.new('ball'); bm.to_mesh(me); bm.free(); o = obj('ball', me, m, F + Vector(p)); o.scale = sc; return o
    def limb(*pts, r=.0052):
        c = bpy.data.curves.new('limb', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 8; c.resolution_u = 16; c.use_fill_caps = True; s = c.splines.new('BEZIER'); s.bezier_points.add(len(pts) - 1)
        for b, q in zip(s.bezier_points, pts): b.co = q; b.handle_left_type = b.handle_right_type = 'AUTO'
        o = bpy.data.objects.new('limb', c); C.objects.link(o); o.location = F; c.materials.append(vb); [ball(q, r * 1.0, vb) for q in (pts[0], pts[-1])]
    limb((-.012, 0, .062), (-.017, -.004, .034), (-.018, 0, .006)); limb((.012, 0, .062), (.017, -.004, .034), (.019, 0, .006)); limb((0, 0, .058), (0, 0, .125), r=.0075); limb((0, 0, .118), (-.028, -.004, .104), (-.040, -.012, .128)); limb((0, 0, .118), (.026, -.004, .100), (.050, -.010, .112))
    for x in (-.018, .019): ball((x, -.005, .005), .0085, vb, (1, 1.45, .62))
    ball((-.040, -.012, .131), .0085, vb); ball((.052, -.010, .113), .0085, vb); hd = (0, -.002, .158); ball(hd, .030, vw);
    cap = ball((0, .0008, .1595), .0306, vb); bm = bmesh.new(); bm.from_mesh(cap.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < .010 - .012 * (v.co.y > .004)], context='VERTS'); bm.to_mesh(cap.data); bm.free()
    for x in (-.0098, .0098): e = ball((x, -.0292, .1585), .0046, vb, (.8, .45, 1.25))
    limb((-.008, -.0302, .1475), (0, -.0318, .1445), (.008, -.0302, .1475), r=.0011)

# ---------- light: daylight through the window, sky from Blender's own HDRI, warm lamp
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; nt = w.node_tree; e = nt.nodes.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(bpy.utils.resource_path('LOCAL') + '/datafiles/studiolights/world/city.exr'); nt.links.new(e.outputs[0], nt.nodes['Background'].inputs[0]); nt.nodes['Background'].inputs[1].default_value = 1.2
def area(loc, size, energy, col, target, name='a'):
    l = bpy.data.lights.new(name, 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = size; l.energy = energy; l.color = col; o = bpy.data.objects.new(name, l); o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); C.objects.link(o); o.visible_camera = False; return o
area((XL - .3, (y0 + y1) / 2, 1.6), (1.6, 1.4), 120, (.82, .91, 1), (0, 1.3, 1.0), 'sky')
sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = 15; sun.color = (1, .83, .62); sun.angle = math.radians(1.2); o = bpy.data.objects.new('sun', sun); o.rotation_euler = Vector((1.0, -.42, -.52)).to_track_quat('-Z', 'Y').to_euler(); C.objects.link(o)
area((.5, -1.9, 2.3), (1.6, 1.0), 14, (1, .9, .78), (0, .9, .8), 'fill')

# ---------- camera
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); C.objects.link(co); S.camera = co; cam.sensor_fit = 'VERTICAL'; cam.sensor_height = 36; cam.dof.use_dof = True
def shoot(loc, target, lens, focus, f): co.location = loc; co.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); cam.lens = lens; cam.dof.focus_distance = (Vector(focus) - Vector(loc)).length; cam.dof.aperture_fstop = f
if SHOT == 'close': shoot((.02, .12, 1.03), (.075, .74, .800), 50, (PX - .02, PY - .05, T + .04), 6.3)
elif SHOT == 'toy': shoot((-.03, -.12, .99), (-.0, .74, .885), 42, (-.02, .57, T + .15), 5.6)
else: shoot((-.01, -.10, 1.36), (.02, 1.45, 1.015), 26, (0, .66, T + .02), 8)
S.render.engine = 'CYCLES'; y = S.cycles; y.device = 'CPU'; y.samples = SPP; y.use_adaptive_sampling = True; y.adaptive_threshold = .02; y.use_denoising = True; y.denoiser = 'OPENIMAGEDENOISE'; y.max_bounces = 8; y.diffuse_bounces = 4; y.glossy_bounces = 4; y.transmission_bounces = 8; y.sample_clamp_indirect = 6; y.caustics_reflective = y.caustics_refractive = False
S.render.resolution_x, S.render.resolution_y = W, H; S.render.filepath = OUT; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = float(os.environ.get('EXP', .35)); t = time.time(); bpy.ops.render.render(write_still=True); print(f'{OUT}: {W}x{H}, {SPP} spp, {time.time() - t:.0f} s')
