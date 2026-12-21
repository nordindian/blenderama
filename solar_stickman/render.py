# SPDX-License-Identifier: GPL-3.0-or-later
"""python render.py FILE.blend OUTDIR FRAMES [SCALE%]   FRAMES: 1-500 or 10,20,30"""
import os, sys, bpy
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(sys.argv[1])); sc = bpy.context.scene
a = sys.argv[3]; fr = range(*[int(x) + i for i, x in enumerate(a.split('-'))]) if '-' in a else [int(x) for x in a.split(',')]
if len(sys.argv) > 4: sc.render.resolution_percentage = int(sys.argv[4])
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.compression = 10
for f in fr:
    sc.frame_set(f); sc.render.filepath = os.path.join(os.path.abspath(sys.argv[2]), f'{f:05d}.png'); bpy.ops.render.render(write_still=True)
