# SPDX-License-Identifier: GPL-3.0-or-later
"""python build.py OUT.blend [hi]   - author every scene, bake keyframes, save the .blend"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy
import numpy as np
import rig, scenes

EXPOSURE = 1.15   # Workbench studio light is dim; lift everything but the sky
LEAD, TAIL, END_HOLD = .35, .45, 2.5
DUR = [9.64, 11.08, 11.15, 15.16, 7.31, 13.24, 7.24, 10.45, 11.47]   # voice/sN.mp3 lengths

L = None
if sys.argv[2:] == ['hi']:
    import lang_hi as L
    DUR, END_HOLD, rig.TR, rig.SHAPED_FONT = L.DUR, L.END_HOLD, L.TR, L.FONT
    scenes.CREDIT = False; scenes.SCENES.append(scenes.s10); scenes.TITLES.append(None); scenes.SFX += scenes.SFX_CTA
LAST = len(scenes.SCENES) - 1
def warp(i, t, inverse=False):
    """Narration time -> time in the original (English) scene."""
    if not L: return t
    a, b = zip(*L.WARP[i]); a, b = (b, a) if inverse else (a, b)
    return t + b[0] - a[0] if t < a[0] else t + b[-1] - a[-1] if t > a[-1] else float(np.interp(t, a, b))

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
rig.FONT = bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf')
cam = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')); sc.collection.objects.link(cam)
cam.data.lens = 35; cam.data.sensor_width = 36; cam.data.clip_start = .1; cam.data.clip_end = 300; sc.camera = cam
scenes.build()

n = 0; starts = []
for i, (fn, d) in enumerate(zip(scenes.SCENES, DUR)):
    frames = round((LEAD + d + (END_HOLD if i == LAST else TAIL)) * rig.FPS); starts.append(n / rig.FPS + LEAD)
    for k in range(frames):
        rig.frame = n + k + 1; t = k / rig.FPS - LEAD; end = d + (END_HOLD if i == LAST else TAIL)
        if L: rig.clock = t
        fn(warp(i, t), warp(i, end))
        if scenes.TITLES[i]: rig.title(i, scenes.TITLES[i], t, end)   # after fn: needs this frame's camera
    n += frames
    sc.timeline_markers.new(f'scene {i + 1}', frame=n - frames + 1)
rig.bake(n)

sc.frame_start, sc.frame_end = 1, n
r = sc.render; r.engine = 'BLENDER_WORKBENCH'; r.fps = rig.FPS; r.resolution_x, r.resolution_y = 1920, 1080
sc.world = bpy.data.worlds.new('sky'); sc.world.color = [c / 2 ** EXPOSURE for c in rig.rgb(scenes.SKY)[:3]]
sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = EXPOSURE
s = sc.display.shading; s.light = 'STUDIO'; s.color_type = 'OBJECT'; s.background_type = 'WORLD'
s.show_shadows = True; s.shadow_intensity = .3; s.show_cavity = False; s.show_object_outline = False; s.show_specular_highlight = False
sc.display.light_direction = (-.45, .45, .77); sc.display.render_aa = '5'
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(sys.argv[1]), compress=True)
json.dump({'frames': n, 'fps': rig.FPS, 'starts': starts, 'voice': L.VOICE if L else 'voice',
           'sfx': [(starts[a - 1] + warp(a - 1, b, True), c, warp(a - 1, b + 1.95, True) - warp(a - 1, b, True)) for a, b, c in scenes.SFX]}, open(os.path.splitext(sys.argv[1])[0] + '.json', 'w'))
print('frames', n, 'seconds', n / rig.FPS, 'objects', len(bpy.data.objects))
