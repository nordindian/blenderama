# SPDX-License-Identifier: GPL-3.0-or-later
"""python draw.py SCENE.blend OUTDIR FRAMES on|off [SCALE]   - draws frames with (on) or without (off) Raju.
FRAMES: 1-500, 1-500/4 (every 4th) or 10,20,30. SCALE: percent; 200 draws double size without anti-aliasing for encode to shrink (default).
Frames that exist are skipped, so an interrupted render can simply be started again."""
import os, sys, bpy
blend, out, a, who = sys.argv[1:5]; scale = int(sys.argv[5]) if len(sys.argv) > 5 else 200
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(blend)); sc = bpy.context.scene; hide = ('onlyB',) if who == 'on' else ('raju.', 'onlyA')
if '-' in a: a, _, step = a.partition('/'); lo, hi = map(int, a.split('-')); frames = range(lo, hi + 1, int(step or 1))
else: frames = [int(x) for x in a.split(',')]
sc.render.resolution_percentage = scale; sc.display.render_aa = 'OFF' if scale > 60 and scale != 100 else '5'; im = sc.render.image_settings; im.file_format = 'JPEG'; im.quality = 96
for o in [o for o in sc.objects if any(h in o.name for h in hide)]: bpy.data.objects.remove(o)
objs = [o for o in sc.objects if o.type != 'CAMERA']; os.makedirs(out, exist_ok=True)
for f in frames:
    p = os.path.join(os.path.abspath(out), f'{f:05d}.jpg'); tmp = p[:-4] + '.part.jpg'
    if os.path.exists(p): continue
    sc.frame_set(f)
    for o in objs:
        h = max(o.matrix_world.to_scale()) < 1e-3
        if o.hide_render != h: o.hide_render = h
    sc.render.filepath = tmp; bpy.ops.render.render(write_still=True); os.replace(tmp, p)
