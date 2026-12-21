# SPDX-License-Identifier: GPL-3.0-or-later
"""python render.py FILE.blend OUTDIR FRAMES [SCALE%]   FRAMES: 1-500, 1-500/4 (every 4th) or 10,20,30
Frames that already exist are skipped, so an interrupted render can simply be run again."""
import os, sys, bpy
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(sys.argv[1])); sc = bpy.context.scene
a = sys.argv[3]
if '-' in a: a, _, step = a.partition('/'); lo, hi = map(int, a.split('-')); frames = range(lo, hi + 1, int(step or 1))
else: frames = [int(x) for x in a.split(',')]
if len(sys.argv) > 4: sc.render.resolution_percentage = int(sys.argv[4])
im = sc.render.image_settings; im.file_format = 'JPEG'; im.quality = 97
os.makedirs(sys.argv[2], exist_ok=True)
for f in frames:
    out = os.path.join(os.path.abspath(sys.argv[2]), f'{f:05d}.jpg'); tmp = out[:-4] + '.part.jpg'
    if os.path.exists(out): continue
    sc.frame_set(f); sc.render.filepath = tmp; bpy.ops.render.render(write_still=True); os.replace(tmp, out)
