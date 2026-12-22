# SPDX-License-Identifier: GPL-3.0-or-later
"""Small procedural-animation toolkit on top of bpy.

Every frame a scene function calls put()/line()/Man.pose()/label(). Anything not
placed on a frame is hidden. bake() then turns the result into ordinary keyframes,
so the saved .blend plays back in stock Blender without this script.
"""
import math
import bpy
import bmesh
import numpy as np
from mathutils import Euler, Matrix, Quaternion, Vector as V

FPS = 24
FONT = None
frame = 1            # frame being authored
clock = None         # real seconds when a scene is time-stretched (keeps blinking natural)
PFX = ''; SHARED = ()  # put before every moving object's name (one per scene, so scenes may reuse names), except these
tracks = {}          # object name -> {frame: (loc, quat, scale)}
cam_mat = Matrix()   # camera matrix on this frame
K = 2 * math.tan(math.atan(18 / 35)) / (2 * 16 / 9)  # half screen height at depth 1

# ---------- easing ----------
def cl(x): return max(0.0, min(1.0, x))
def ss(t, a, b):
    x = cl((t - a) / (b - a)); return x * x * (3 - 2 * x)
def mix(a, b, x): return a + (b - a) * x
def pop(t, a, out=1e9, d=.35):
    """0 -> overshoot -> 1 starting at a; shrinks away at `out`."""
    x = cl((t - a) / d)
    if x <= 0: return 0.0
    y = 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2
    return max(0.0, y * (1 - ss(t, out, out + .2)))
def bounce(t, a, b):
    x = cl((t - a) / (b - a))
    if x < .7: return (x / .7) ** 2
    y = (x - .85) / .15
    return 1 - .06 * (1 - y * y)

# ---------- materials / meshes ----------
def rgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(x / 12.92 if x < .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (1,)

_mesh = {}
def mesh(kind):
    if kind in _mesh: return _mesh[kind]
    bm = bmesh.new()
    if kind == 'cube': bmesh.ops.create_cube(bm, size=1)
    elif kind == 'ball': bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=16, radius=1)
    elif kind in ('rod', 'cone'):
        bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=1, radius2=1 if kind == 'rod' else 0, depth=1)
        bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, .5))
    elif kind == 'dome':
        bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=16, radius=1)
        r = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, 1), clear_inner=True)
        bmesh.ops.holes_fill(bm, edges=bm.edges)
    elif kind == 'smile':
        pts = [(math.cos(a) * 1, -math.sin(a) * .75) for a in np.linspace(.35, math.pi - .35, 14)]
        w = .16; ring = []
        for i, (x, z) in enumerate(pts):
            n = math.hypot(x, z); ring.append((x * (1 + w / n), z * (1 + w / n)))
        poly(bm, pts + ring[::-1], .1)
    elif kind == 'tri': bm.faces.new([bm.verts.new(p) for p in ((-.5, -.58, 0), (.5, 0, 0), (-.5, .58, 0))])
    elif kind == 'arrow':
        for q in (((0, 0), (0, -.82), (.58, -.58)), ((.17, -.55), (.34, -.98), (.5, -.91), (.32, -.5))): bm.faces.new([bm.verts.new((x, y, 0)) for x, y in q])
    elif kind[0] == 'card':       # ('card', w, h, r)
        _, w, h, r = kind; pts = []
        for cx, cy, a0 in ((w/2-r, h/2-r, 0), (r-w/2, h/2-r, 90), (r-w/2, r-h/2, 180), (w/2-r, r-h/2, 270)):
            for k in range(7):
                a = math.radians(a0 + 15 * k); pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        bm.faces.new([bm.verts.new((x, y, 0)) for x, y in pts])
    elif kind[0] == 'prism':      # ('prism', ((x,z),...), depth) extruded along y
        poly(bm, kind[1], kind[2])
    m = bpy.data.meshes.new(str(kind)[:40])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(m); bm.free()
    if kind in ('ball', 'rod', 'dome', 'cone'):
        m.shade_smooth()
        if kind != 'ball': m.set_sharp_from_angle(angle=math.radians(50))
    _mesh[kind] = m
    return m

def poly(bm, pts, d):
    a = [bm.verts.new((x, -d / 2, z)) for x, z in pts]; b = [bm.verts.new((x, d / 2, z)) for x, z in pts]
    n = len(pts)
    bm.faces.new(a); bm.faces.new(b[::-1])
    for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))

def obj(name, kind, col, shadow=True):
    o = bpy.data.objects.get(name)
    if o: return o
    o = bpy.data.objects.new(name, mesh(kind)); o.color = rgb(col)
    o.rotation_mode = 'QUATERNION'; o.display.show_shadows = shadow
    bpy.context.scene.collection.objects.link(o)
    return o

def quat(r): return r if isinstance(r, Quaternion) else Euler(r).to_quaternion()

def static(name, kind, col, loc, rot=(0, 0, 0), sc=(1, 1, 1), shadow=True):
    o = obj(name, kind, col, shadow)
    o.location = loc; o.rotation_quaternion = quat(rot); o.scale = sc
    return o

def put(name, kind, col, loc, rot=(0, 0, 0), sc=1, shadow=True):
    """Dynamic object: visible on this frame at this transform."""
    s = (sc,) * 3 if isinstance(sc, (int, float)) else tuple(sc)
    if min(abs(x) for x in s) < 1e-4 : return
    if PFX and not name.startswith(SHARED): name = PFX + name
    obj(name, kind, col, shadow)
    tracks.setdefault(name, {})[frame] = (tuple(loc), tuple(quat(rot)), s)

def line(name, a, b, r, col, shadow=True, fixed=False):
    a, b = V(a), V(b); d = b - a
    if d.length < 1e-3: return
    q = V((0, 0, 1)).rotation_difference(d)
    (static if fixed else put)(name, 'rod', col, a, q, (r, r, d.length), shadow)

def path(name, pts, r, col, upto=1.0, shadow=True):
    """Polyline with round joints, drawn on progressively."""
    pts = [V(p) for p in pts]; L = [(q - p).length for p, q in zip(pts, pts[1:])]
    left = sum(L) * cl(upto); end = pts[0]
    for i, l in enumerate(L):
        if left <= 0: break
        end = pts[i].lerp(pts[i + 1], min(1, left / l)); left -= l
        line(f'{name}.{i}', pts[i], end, r, col, shadow); put(f'{name}.j{i}', 'ball', col, end, sc=r, shadow=shadow)
    return end

# ---------- camera and screen-space labels ----------
def camera(pos, look):
    global cam_mat
    pos, look = V(pos), V(look)
    q = (look - pos).to_track_quat('-Z', 'Y')
    cam_mat = Matrix.LocRotScale(pos, q, None)
    tracks.setdefault('Camera', {})[frame] = (tuple(pos), tuple(q), (1, 1, 1))

def screen(p):
    c = cam_mat.inverted() @ V(p); return c.x / -c.z / K, c.y / -c.z / K

def hud(name, kind, col, x, y, sc=1, rot=0, layer=0):
    """x in -1.78..1.78, y in -1..1. Higher layer = nearer."""
    d = 2 - layer * .02; k = K * d
    s = (sc,) * 3 if isinstance(sc, (int, float)) else sc
    put(name, kind, col, cam_mat @ V((x * k, y * k, -d)), cam_mat.to_quaternion() @ Quaternion((0, 0, 1), rot), (s[0] * k, s[1] * k, s[2] * k), False)

TR = {}              # translations: English label -> label in the chosen language
LATIN = False        # True: set English and digits in SHAPED_FONT as well
MERGE = False; _fonts = {}
EDGE = None          # keep labels within +-EDGE of the centre, shrinking them if they are too wide
SHAPED_FONT = None   # set for scripts such as Devanagari, which need HarfBuzz shaping

def _curve_mesh(contours):
    cu = bpy.data.curves.new('g', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'
    for c in contours:
        sp = cu.splines.new('POLY'); sp.points.add(len(c) - 1); sp.use_cyclic_u = True
        for p, (x, y) in zip(sp.points, c): p.co = (x, y, 0, 1)
    o = bpy.data.objects.new('g', cu); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update()
    m = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(o); bpy.data.curves.remove(cu); return m

def shaped_mesh(s, scale=1.24, leading=1.2):
    """Text laid out by HarfBuzz; one fill per glyph so overlapping glyphs do not cancel out."""
    import uharfbuzz as hb
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    from fontTools.ttLib import TTFont
    face = hb.Face(hb.Blob.from_file_path(SHAPED_FONT)); font = hb.Font(face); tt = _fonts.get(SHAPED_FONT) or _fonts.setdefault(SHAPED_FONT, TTFont(SHAPED_FONT)); gs = tt.getGlyphSet(); k = scale / face.upem
    def outline(g):          # some fonts draw a letter with overlapping strokes, which would cancel out in the fill: merge them
        if (SHAPED_FONT, g) not in _fonts:
            pen = DecomposingRecordingPen(gs); gs[g].draw(pen)
            if MERGE:
                import pathops
                a = pathops.Path(); pen.replay(a.getPen(glyphSet=gs)); a.simplify(fix_winding=True, keep_starting_points=False); pen = DecomposingRecordingPen(gs); a.draw(pen)
            _fonts[SHAPED_FONT, g] = pen.value
        return _fonts[SHAPED_FONT, g]
    bm = bmesh.new(); y0 = 0
    for ln in s.split('\n'):
        buf = hb.Buffer(); buf.add_str(ln); buf.guess_segment_properties()
        if any('\u0900' <= ch <= '\u097f' for ch in ln): buf.script = 'Deva'      # mixed Latin/Hindi lines
        if any('\u0c00' <= ch <= '\u0c7f' for ch in ln): buf.script = 'Telu'
        hb.shape(font, buf); items = []; x = 0
        for i, p in zip(buf.glyph_infos, buf.glyph_positions): items.append((tt.getGlyphName(i.codepoint), x + p.x_offset, p.y_offset)); x += p.x_advance
        for g, gx, gy in items:
            cs = []; c = []
            for op, a in outline(g):
                if op == 'moveTo': c = [a[0]]
                elif op == 'lineTo': c.append(a[0])
                elif op == 'qCurveTo':
                    pts = list(a)
                    if pts[-1] is None: pts = pts[:-1]; c = [((pts[-1][0] + pts[0][0]) / 2, (pts[-1][1] + pts[0][1]) / 2)]; pts.append(c[0])
                    for j in range(len(pts) - 1):
                        q = pts[j]; e = pts[j + 1] if j == len(pts) - 2 else ((q[0] + pts[j + 1][0]) / 2, (q[1] + pts[j + 1][1]) / 2); b = c[-1]
                        for n in range(1, 7): u = n / 6; c.append(tuple((1 - u) ** 2 * b[d] + 2 * u * (1 - u) * q[d] + u * u * e[d] for d in (0, 1)))
                elif op in ('closePath', 'endPath') and c:
                    if c[0] == c[-1]: c = c[:-1]
                    cs.append([((px + gx - x / 2) * k, (py + gy) * k + y0) for px, py in c])
            if cs: m = _curve_mesh(cs); bm.from_mesh(m); bpy.data.meshes.remove(m)
        y0 -= leading * scale
    m = bpy.data.meshes.new('shaped'); bm.to_mesh(m); bm.free(); return m

_txt = {}
def text(name, s, col):
    name = PFX + name
    if name in _txt: return _txt[name]
    s = TR.get(s, s); assert not (TR and any('\u0c00' <= c <= '\u0c7f' for c in s)), f'no translation for {s}'
    if SHAPED_FONT and (LATIN or any(ord(ch) > 0x900 for ch in s)): return _store(name, shaped_mesh(s))
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = s; cu.font = FONT; cu.size = 1
    cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.space_line = .9; cu.resolution_u = 6
    tmp = bpy.data.objects.new(name + '_t', cu); bpy.context.scene.collection.objects.link(tmp)
    bpy.context.view_layer.update()
    m = bpy.data.meshes.new_from_object(tmp.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(tmp); bpy.data.curves.remove(cu)
    return _store(name, m)

def _store(name, m):
    co = np.empty(len(m.vertices) * 3); m.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    lo, hi = co.min(0), co.max(0); co -= (lo + hi) / 2; m.vertices.foreach_set('co', co.ravel())
    k = 'txt:' + name; _mesh[k] = m; _txt[name] = (k, *(hi - lo)[:2])
    return _txt[name]

def hudtext(name, s, x, y, size, col='#1d2433', sc=1, rot=0, layer=1):
    k, w, h = text(name, s, col); hud(name, k, col, x, y, sc * size, rot, layer); return w * size, h * size

def label(name, s, x, y, size=.085, fg='#ffffff', bg='#1d2433', sc=1, rot=0, layer=2):
    if sc <= .001: return
    _, w, h = text(name, s, fg)
    if EDGE:
        size = min(size, round(2 * EDGE / (w + 1.1), 4)); b = EDGE - (w + 1.1) * size / 2; x = max(-b, min(b, x))
    w, h = round(w * size + size * 1.1, 3), round(h * size + size * .95, 3)
    hud(name + '.bg', ('card', w, h, round(min(h * .35, size * .6), 3)), bg, x, y, sc, rot, layer)
    hudtext(name, s, x, y, size, fg, sc, rot, layer + 1)

def title(n, s, t, end):
    """Step banner, top-left; slides in and out."""
    x = mix(-3.3, 0, ss(t, .1, .55)) - 3.3 * ss(t, end - .45, end)
    _, w, _ = text(f'title{n}', s, '#ffffff'); w = round(w * .105 + .2, 3)
    left = -1.62 + x
    hud(f'tb{n}', ('card', w, .19, .06), '#1d2433', left + .16 + w / 2, .82, layer=4)
    hudtext(f'title{n}', s, left + .18 + w / 2, .82, .105, '#ffffff', layer=5)
    hud(f'tn{n}', ('card', .26, .26, .13), '#ffb400', left + .08, .82, layer=6)
    hudtext(f'tnum{n}', str(n), left + .08, .82, .15, '#1d2433', layer=7)

def tick(name, x, y, size, sc=1, layer=5, ok=True):
    if sc <= .001: return
    hud(name + '.c', ('card', 2, 2, 1), '#26a65b' if ok else '#e23d3d', x, y, size * sc, layer=layer)
    bars = ((-.38, -.12, .55, -.785), (.15, .08, 1.15, .87)) if ok else ((0, 0, 1.25, .785), (0, 0, 1.25, -.785))
    for i, (dx, dy, l, a) in enumerate(bars):
        hud(f'{name}.{i}', ('card', 1, 1, .1), '#ffffff', x + dx * size * sc, y + dy * size * sc, (l * size * sc, .24 * size * sc, 1), a, layer + 1 + i)

# ---------- stick figures ----------
def ik(a, c, l1, l2, bend):
    a, c = V(a), V(c); d = c - a; L = min(d.length, (l1 + l2) * .999); u = d.normalized() if d.length > 1e-5 else V((0, 0, -1))
    c = a + u * L
    x = (l1 * l1 - l2 * l2 + L * L) / (2 * L) if L > 1e-5 else 0
    h = math.sqrt(max(0, l1 * l1 - x * x)); b = V(bend); b = b - u * b.dot(u)
    b = b.normalized() if b.length > 1e-4 else V((0, 0, 1))
    return a + u * x + b * h, c

class Man:
    INK = '#1d2433'
    def __init__(s, name, hat, vest=None): s.n, s.hat, s.vest = name, hat, vest

    def pose(s, t, pos, yaw=0, lean=0, crouch=0, lh=None, rh=None, walk=None, ground=None, harness=0, sad=False, tilt=0, talk=False, sit=0, look=None, mouth=None):
        """lh/rh are world points, or (side, forward, up) offsets given as tuples. 'l' is screen-left when yaw=0.
        sit=1 is seated; look turns only the head; mouth is None, 'flat' or 'o'."""
        t = t if clock is None else clock; n = s.n; p = V(pos); f = V((math.sin(yaw), -math.cos(yaw), 0)); r = V((math.cos(yaw), math.sin(yaw), 0)); up = V((0, 0, 1))
        idle = math.sin(t * 3 + len(n)) * .012
        g = ground or (lambda q: q.z)
        feet = []
        for sg in (-1, 1):
            q = p + r * sg * .15 + f * .4 * sit; lift = 0
            if walk is not None:
                ph = walk + (math.pi if sg > 0 else 0); q += f * math.sin(ph) * .26; lift = max(0, math.cos(ph)) * .14
            q.z = g(q) + lift + .04; feet.append(q)
        hip = V((p.x, p.y, (feet[0].z + feet[1].z) / 2 if ground else p.z)) + up * (.80 - crouch * .42 - sit * .32 + idle * (1 - .6 * sit)) - f * crouch * .12
        spine = (up * math.cos(lean) + f * math.sin(lean)); chest = hip + spine * .56; sh = hip + spine * .50; head = chest + spine * .22 + up * .06
        for i, (q, sg) in enumerate(zip(feet, (-1, 1))):
            k, q = ik(hip + r * sg * .05, q, .43, .43, f + r * sg * .25 * (1 - sit) + up * sit)
            line(f'{n}.th{i}', hip, k, .055, s.INK); line(f'{n}.sn{i}', k, q, .055, s.INK); put(f'{n}.kn{i}', 'ball', s.INK, k, sc=.055)
            put(f'{n}.ft{i}', 'ball', s.INK, q + f * .06, (0, 0, yaw), (.07, .13, .055))
        put(f'{n}.hip', 'ball', s.INK, hip, sc=.055)
        line(f'{n}.sp', hip, chest + spine * .1, .055, s.INK)
        if s.vest: line(f'{n}.vest', hip + spine * .06, sh + spine * .05, .115, s.vest)
        if harness > 0:
            h = .13 * harness
            for i, a in enumerate((.10, .42)): line(f'{n}.hb{i}', hip + spine * a, hip + spine * (a + .055), h, '#2f7de1')
            for i, sg in enumerate((-1, 1)): line(f'{n}.hs{i}', hip + spine * .12 + r * sg * .08 + f * .115, sh + r * sg * .06 + f * .115, .026 * harness, '#2f7de1')
        for i, (h, sg) in enumerate(((lh, -1), (rh, 1))):
            if h is None:
                sw = -math.sin(walk + (math.pi if sg > 0 else 0)) * .3 if walk is not None else .04
                h = (sg * .24, sw, -.52)
            if isinstance(h, tuple): h = sh + r * h[0] + f * h[1] + up * h[2]
            e, w = ik(sh, h, .33, .33, r * sg * .8 - up * .6 - f * .2)
            line(f'{n}.ua{i}', sh, e, .05, s.INK); line(f'{n}.fa{i}', e, w, .05, s.INK)
            put(f'{n}.el{i}', 'ball', s.INK, e, sc=.05); put(f'{n}.hd{i}', 'ball', s.INK, w, sc=.075)
            if i == 0: s.L = w
            else: s.R = w
        put(f'{n}.shj', 'ball', s.INK, sh, sc=.055)
        q = Euler((-lean * .4, tilt, yaw if look is None else look), 'XYZ').to_quaternion()
        put(f'{n}.head', 'ball', '#ffffff', head, q, .27)
        blink = .15 if (t + len(n) * .7) % 2.9 < .12 else 1
        for i, sg in enumerate((-1, 1)): put(f'{n}.eye{i}', 'ball', s.INK, head + q @ V((sg * .095, -.25, .05)), q, (.032, .03, .05 * blink))
        if mouth == 'flat' and not (talk and (t * 7) % 2 < 1): put(f'{n}.mflat', 'cube', s.INK, head + q @ V((0, -.255, -.10)), q, (.12, .02, .018))
        elif mouth == 'o' or talk and (t * 7) % 2 < 1: put(f'{n}.mo', 'ball', s.INK, head + q @ V((0, -.255, -.09)), q, (.045, .02, .04))
        else: put(f'{n}.mouth', 'smile', s.INK, head + q @ V((0, -.262, -.06 if not sad else -.13)), q @ Quaternion((0, 1, 0), math.pi if sad else 0), (.085, .25, .085))
        if s.hat:
            put(f'{n}.hat', 'dome', s.hat, head + q @ V((0, 0, .115)), q, (.28, .285, .24)); put(f'{n}.brim', 'rod', s.hat, head + q @ V((0, -.07, .115)), q, (.30, .34, .03))
        s.back = sh - f * .12; s.head = head; s.hq = q; s.sh = sh; s.f = f; s.r = r; s.sp = spine

# ---------- bake to keyframes ----------
def bake(last):
    from bpy_extras import anim_utils
    for name, tr in tracks.items():
        o = bpy.data.objects[name]; o.rotation_mode = 'QUATERNION'
        fr = np.arange(1, last + 1); A = np.zeros((last, 10)); A[:, 3] = 1
        prev = None
        for i in range(last):
            v = tr.get(i + 1)
            if v is None:
                if prev is not None: A[i, :7] = A[i - 1, :7]
                A[i, 7:] = 0
            else:
                A[i] = (*v[0], *v[1], *v[2])
                if prev is not None and np.dot(prev, A[i, 3:7]) < 0: A[i, 3:7] *= -1
                prev = A[i, 3:7].copy()
        act = bpy.data.actions.new(name); ad = o.animation_data_create(); ad.action = act
        slot = act.slots.new('OBJECT', name); ad.action_slot = slot
        bag = anim_utils.action_ensure_channelbag_for_slot(act, slot)
        for path_, off, cnt in (('location', 0, 3), ('rotation_quaternion', 3, 4), ('scale', 7, 3)):
            for c in range(cnt):
                y = A[:, off + c]; keep = np.ones(last, bool); keep[1:] = np.abs(np.diff(y)) > 1e-6
                fc = bag.fcurves.new(path_, index=c); m = int(keep.sum()); fc.keyframe_points.add(m)
                fc.keyframe_points.foreach_set('co', np.column_stack((fr[keep], y[keep])).ravel())
                fc.keyframe_points.foreach_set('interpolation', [0] * m)   # CONSTANT
                fc.update()
