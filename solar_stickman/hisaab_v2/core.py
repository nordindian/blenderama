# SPDX-License-Identifier: GPL-3.0-or-later
"""Helpers on top of ../rig.py: see-through objects, groups of parts, camera shots, wall-to-wall Hindi typography, the voice as a curve."""
import math, os, subprocess, sys
from config import *
sys.path.insert(1, os.path.dirname(HERE))
import bpy, numpy as np
from mathutils import Euler, Quaternion, Vector as V
import rig as R
from rig import camera, cl, hud, hudtext, label, line, mix, obj, path, pop, put, quat, screen, ss, static, text
PI = math.pi; R.FPS = FPS
_put = R.put; _is = {}
def put(name, kind, col, loc, rot=(0, 0, 0), sc=1, shadow=True):
    """As in rig.py, but one name may change colour or shape over time (each look becomes its own object), and nothing is placed twice."""
    v = _is.setdefault(R.PFX + name, {}).setdefault((kind, col), len(_is[R.PFX + name])); name += f'~{v}' if v else ''
    assert R.frame not in R.tracks.get(R.PFX + name, ()), f'{name} is placed twice in frame {R.frame}'
    _put(name, kind, col, loc, rot, sc, shadow); return name
R.put = put

# ---------- see-through objects; alpha may change over time ----------
fades = {}
def veil(name, kind, col, loc, rot=(0, 0, 0), sc=1, a=.5):
    if a < .004: return
    name = put(name, kind, col, loc, rot, sc, False); fades.setdefault(R.PFX + name, {})[R.frame] = a
def hudveil(name, col, a, w=3.7, h=2.1, x=0, y=0, layer=-1):
    if a < .004: return
    hud(name, ('card', 1, 1, .001), col, x, y, (w, h, 1), 0, layer); fades.setdefault(R.PFX + name, {})[R.frame] = a
def bake(last):
    from bpy_extras import anim_utils
    R.bake(last)
    for n, tr in fades.items():
        o = bpy.data.objects[n]; act = o.animation_data.action; bag = anim_utils.action_ensure_channelbag_for_slot(act, o.animation_data.action_slot); fc = bag.fcurves.new('color', index=3); prev = None
        for f in sorted(tr):
            if tr[f] != prev: k = fc.keyframe_points.insert(f, tr[f]); k.interpolation = 'CONSTANT'
            prev = tr[f]

# ---------- groups of parts: (name, kind, colour, location, rotation, scale) ----------
class Kit:
    def __init__(s, parts): s.p = [(n, k, c, V(l), quat(r), (x,) * 3 if isinstance(x, (int, float)) else x) for n, k, c, l, r, x in parts]
    def _each(s, n, loc, yaw, g, skip):
        q = yaw if isinstance(yaw, Quaternion) else Quaternion((0, 0, 1), yaw); loc = V(loc)
        for a, k, c, l, r, x in s.p:
            if not (skip and a.startswith(skip)): yield f'{n}.{a}', k, c, loc + q @ (l * g), q @ r, tuple(v * g for v in x)
    def put(s, n, loc=(0, 0, 0), yaw=0, g=1, skip=(), shadow=True):
        if g > .002:
            for a in s._each(n, loc, yaw, g, skip): put(*a, shadow)
    def fix(s, n, loc=(0, 0, 0), yaw=0, g=1, skip=(), shadow=True):
        for a in s._each(n, loc, yaw, g, skip): static(*a, shadow)
def B(n, c, x, y, z, a, b, h, r=(0, 0, 0)): return (n, 'cube', c, (x, y, z), r, (a, b, h))      # a box, for Kit

# ---------- camera: a list of shots (start, from, looking at[, to, looking at, seconds]) ----------
CUTS = []                                       # the camera cuts of the scene, for raju.pose
def shots(t, D, *S, ox=0):
    CUTS[:] = [s[0] for s in S]
    i = max([j for j, s in enumerate(S) if t >= s[0]] or [0]); s = S[i]; o = V((ox, 0, 0)); end = S[i + 1][0] if i + 1 < len(S) else D
    if len(s) < 5: camera(o + V(s[1]), o + V(s[2])); return i
    k = ss(t, s[0], s[0] + (s[5] if len(s) > 5 else max(.5, end - s[0]))); camera(o + V(s[1]).lerp(V(s[3]), k), o + V(s[2]).lerp(V(s[4]), k)); return i
def shaken(t, a):      # hand-held jolt
    m = R.cam_mat.copy(); m.translation += m.to_quaternion() @ V((math.sin(t * 61) * a, math.sin(t * 47 + 1) * a, 0)); R.cam_mat = m; R.tracks['Camera'][R.frame] = (tuple(m.translation), tuple(m.to_quaternion()), (1, 1, 1))

# ---------- type (hud: x -1.78..1.78, y -1..1) ----------
ids = {}
def nm(*k): return ids.setdefault(k, f'id{len(ids)}_')
def width(s, size, col=INK, k=''): return text(nm('t', s, col, k), s, col)[1] * size
def T(s, x, y, size, col=INK, sc=1, al='c', layer=8, k=''):
    if sc <= .001: return
    w = width(s, size, col, k); x += {'l': w / 2, 'c': 0, 'r': -w / 2}[al]; hudtext(nm('t', s, col, k), s, x, y, size, col, sc, 0, layer)
def tag(s, x, y, size, fg=WHT, bg=INK, sc=1, layer=8, k=''): label(nm('l', s, fg, bg, k, size), s, x, y, size, fg, bg, sc, 0, layer)
def card(k, x, y, w, h, col=PAPER, sc=1, layer=2, r=.05, edge=INK, a=1):
    """A panel with a thin edge and a soft drop shadow."""
    if sc <= .001: return
    hud(nm('c', k), ('card', round(w, 3), round(h, 3), r), col, x, y, sc, 0, layer + .4)
    if edge: hud(nm('ce', k), ('card', round(w + .025, 3), round(h + .025, 3), r + .01), edge, x, y, sc, 0, layer)
def bar(k, x0, y0, x1, y1, col, layer=5):
    if x1 - x0 > .001 and y1 - y0 > .001: hud(nm('b', k), ('card', 1, 1, .001), col, (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0, y1 - y0, 1), 0, layer)
def inr(n):
    s = str(int(round(n))); a, b = s[:-3], s[-3:]; p = []
    while a: p.insert(0, a[-2:]); a = a[:-2]
    return '₹' + ','.join(p + [b])
def roll(v0, v1, t, t0, d=.7, steps=12):
    """A number that counts up or down to its final value."""
    k = round(ss(t, t0, t0 + d) * steps) / steps; v = v0 + (v1 - v0) * k
    if 0 < k < 1: q = 10 ** max(0, len(str(int(abs(v1 - v0)))) - 2); v = round(v / q) * q
    return v
def pulse(t, t0, a=.12): return 1 + a * math.sin(PI * cl((t - t0) / .35))
def at(p, dx=0, dy=0): x, y = screen(p); return x + dx, y + dy
def wipe(t, D, first=True, last=True, col=BLU):
    """A coloured panel sweeps across at a change of chapter."""
    if first and t < .2: x = mix(0, 4.4, ss(t, -.12, .2))
    elif last and t > D - .2: x = mix(-4.4, 0, ss(t, D - .2, D))
    else: return
    hud('wipe', ('card', 4.0, 2.2, .2), col, x, 0, layer=40); hud('wipe2', ('card', 4.0, 2.2, .2), YEL, x - .18, 0, layer=39)

# ---------- the voice as a curve: mouth and hands follow it ----------
class Voice:
    def __init__(s, f):
        x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '12000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32); n = 12000 // FPS
        e = np.sqrt(np.convolve(x ** 2, np.ones(n * 2) / (n * 2), 'same')[::n]); s.e = np.clip(e / np.percentile(e, 92), 0, 1.2); s.m = np.convolve(s.e, np.hanning(17) / np.hanning(17).sum(), 'same')
    def __call__(s, t, soft=False): a = s.m if soft else s.e; i = t * FPS; j = int(i); return 0. if i < 0 or j + 1 >= len(a) else float(a[j] + (a[j + 1] - a[j]) * (i - j))
