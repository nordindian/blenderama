# SPDX-License-Identifier: GPL-3.0-or-later
"""python build.py OUT.blend   - author every scene, bake keyframes, save the .blend"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy
import rig, scenes

EXPOSURE = 1.15   # Workbench studio light is dim; lift everything but the sky
LEAD, TAIL, END_HOLD = .35, .45, 2.5
DUR = [9.64, 11.08, 11.15, 15.16, 7.31, 13.24, 7.24, 10.45, 11.47]   # voice/sN.mp3 lengths

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
rig.FONT = bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf')
cam = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')); sc.collection.objects.link(cam)
cam.data.lens = 35; cam.data.sensor_width = 36; cam.data.clip_start = .1; cam.data.clip_end = 300; sc.camera = cam
scenes.build()

n = 0; starts = []
for i, (fn, d) in enumerate(zip(scenes.SCENES, DUR)):
    frames = round((LEAD + d + (END_HOLD if i == 8 else TAIL)) * rig.FPS); starts.append(n / rig.FPS + LEAD)
    for k in range(frames):
        rig.frame = n + k + 1; t = k / rig.FPS - LEAD; end = d + (END_HOLD if i == 8 else TAIL)
        fn(t, end)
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
json.dump({'frames': n, 'fps': rig.FPS, 'starts': starts, 'sfx': [(starts[a - 1] + b, c) for a, b, c in scenes.SFX]}, open(os.path.splitext(sys.argv[1])[0] + '.json', 'w'))
print('frames', n, 'seconds', n / rig.FPS, 'objects', len(bpy.data.objects))
