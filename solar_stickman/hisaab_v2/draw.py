# SPDX-License-Identifier: GPL-3.0-or-later
"""python draw.py SCENE.blend OUTDIR FRAMES on|off|both [SCALE]   - draws frames with (on) or without (off) Raju.
both: into OUTDIR/A and OUTDIR/B. B is then A with the region around Raju and his shadow drawn again without him: the same picture for a third of the work.
FRAMES: 1-500, 1-500/4 (every 4th) or 10,20,30. SCALE: percent; 150 is drawn without anti-aliasing for make.py to shrink (default).
Frames that exist are skipped, so an interrupted render can simply be started again."""
import math, os, shutil, sys, bpy
from mathutils import Vector as V
from bpy_extras.object_utils import world_to_camera_view as see
blend, out, a, who = sys.argv[1:5]; scale = int(sys.argv[5]) if len(sys.argv) > 5 else 150; JPG = 96
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(blend)); sc = bpy.context.scene; r = sc.render
if '-' in a: a, _, step = a.partition('/'); lo, hi = map(int, a.split('-')); frames = range(lo, hi + 1, int(step or 1))
else: frames = [int(x) for x in a.split(',')]
r.resolution_percentage = scale; sc.display.render_aa = 'OFF' if scale > 60 and scale != 100 else '5'; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = JPG
W, H = int(r.resolution_x * scale / 100), int(r.resolution_y * scale / 100); L = V((.45, .77, -.45))       # the way the shadows fall (Blender turns display.light_direction: y and z change places)
in_a = [o for o in sc.objects if 'raju.' in o.name or 'onlyA' in o.name]; in_b = [o for o in sc.objects if 'onlyB' in o.name]
if who != 'both':
    for o in (in_b if who == 'on' else in_a): bpy.data.objects.remove(o)
elif in_b: sys.exit('onlyB objects: draw on and off one after the other')
objs = [o for o in sc.objects if o.type != 'CAMERA']; os.makedirs(out, exist_ok=True)
def small(o): return max(o.matrix_world.to_scale()) < 1e-3
def show(os_, on):
    for o in os_:
        h = not on or small(o)
        if o.hide_render != h: o.hide_render = h
def render(p): t = p[:-4] + '.part.jpg'; r.filepath = t; bpy.ops.render.render(write_still=True); return t
def region():
    """The part of the picture that Raju, his shadow and his contact shading can touch: pixels (x0, y0, x1, y1) from the bottom left; None: nowhere."""
    P = [o.matrix_world @ V(c) for o in in_a if not small(o) for c in o.bound_box]
    if not P: return None
    low = min(p.z for p in P) - .6; P += [p + L * ((p.z - low) / -L.z) * k for p in P for k in (.35, .7, 1)]; q = []; m = sc.camera.matrix_world.inverted()
    for p in P:
        d = -(m @ p).z
        if d < .3: return 0, 0, W, H
        v = see(sc, sc.camera, p); pad = .3 * sc.camera.data.lens / sc.camera.data.sensor_width / d; q += [(v.x - pad, v.y - pad * W / H), (v.x + pad, v.y + pad * W / H)]
    x0, y0 = (max(0, min(z[i] for z in q)) for i in (0, 1)); x1, y1 = (min(1, max(z[i] for z in q)) for i in (0, 1))
    return (int(x0 * W), int(y0 * H), math.ceil(x1 * W), math.ceil(y1 * H)) if x1 > x0 and y1 > y0 else None
if who == 'both': [os.makedirs(f'{out}/{x}', exist_ok=True) for x in 'AB']
for f in frames:
    n = f'{f:05d}.jpg'; p = os.path.join(os.path.abspath(out), 'A' if who == 'both' else '', n); pb = os.path.join(os.path.abspath(out), 'B', n)
    if os.path.exists(p) and (who != 'both' or os.path.exists(pb)): continue
    sc.frame_set(f); show(objs, True); r.use_border = False; ta = render(p)
    if who == 'both':
        from PIL import Image
        g = region(); tb = pb[:-4] + '.part.jpg'
        if not g: shutil.copy(ta, tb)
        else:
            E = 24; x0, y0, x1, y1 = max(0, g[0] - E), max(0, g[1] - E), min(W, g[2] + E), min(H, g[3] + E)             # a margin that is drawn but not used
            show(in_a, False); r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = (x0 + .01) / W, (x1 + .01) / W, (y0 + .01) / H, (y1 + .01) / H; tb = render(pb)
            part = Image.open(tb); part.load(); assert part.size == (x1 - x0, y1 - y0), (part.size, x0, y0, x1, y1); im = Image.open(ta).convert('RGB'); im.paste(part.crop((g[0] - x0, y1 - g[3], g[2] - x0, y1 - g[1])), (g[0], H - g[3])); im.save(tb, quality=JPG, subsampling=0)
        os.replace(tb, pb)
    os.replace(ta, p)
