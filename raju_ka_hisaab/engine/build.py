# SPDX-License-Identifier: GPL-3.0-or-later
"""EP=2 python build.py OUTDIR [SCENE,SCENE...]   - one .blend per scene (sNN.blend) and one sNN.json with its frames, sounds, captions and a hash of everything that is drawn.
Scene 7 is the end card, scene 8 the thumbnail (one frame). Objects called ...raju... are left out of the version without Raju (draw.py off)."""
import hashlib, importlib.util, json, re, sys
from config import *
import core
from core import *
import world, props, cue
from raju import raju
def story():
    p = importlib.util.spec_from_file_location('story_ep', STORY); m = importlib.util.module_from_spec(p); p.loader.exec_module(m); return m
def print_of():
    h = hashlib.sha1(open(f'{HV2}/draw.py', 'rb').read()); D_ = bpy.data; g = lambda c, a, n, t=np.float32: (lambda x: (c.foreach_get(a, x), h.update(x.tobytes())))(np.empty(len(c) * n, t)); h.update(repr([round(c, 4) for c in bpy.context.scene.world.color]).encode())
    for o in sorted(bpy.context.scene.objects, key=lambda o: o.name):
        h.update(repr((o.name, o.type, o.data and o.data.name, [round(v, 5) for r in o.matrix_basis for v in r], [round(v, 4) for v in o.color], o.parent and o.parent.name)).encode()); ad = o.animation_data
        if ad and ad.action:
            for fc in sorted((fc for l in ad.action.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves), key=lambda c: (c.data_path, c.array_index)): h.update(f'{fc.data_path}{fc.array_index}'.encode()); g(fc.keyframe_points, 'co', 2)
    for m in sorted(D_.meshes, key=lambda m: m.name): h.update(f'{m.name}{len(m.loops)},{len(m.polygons)}'.encode()); g(m.vertices, 'co', 3)
    return h.hexdigest()[:12]
def build(i, out):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; world.init(); R.SHAPED_FONT = f'{SOLAR}/fonts/Mukta-ExtraBold.ttf'; R.LATIN = R.MERGE = True; R.PFX = f's{i + 1}.'; R.EDGE = 1.70
    if LNG == 'te': import telugu; R.SHAPED_FONT = f'{SOLAR}/fonts/BalooTammudu2-ExtraBold.ttf'; m = R.__dict__.setdefault('mesh_hi', R.shaped_mesh); R.shaped_mesh = lambda s: m(telugu.sign(cue.X, s), 1.09, 1.42)      # Telugu letters reach further down: smaller, with more room between two lines
    if SHORT: import tall; R.K = 18 / 35; R.EDGE = .53          # tall picture: x runs -.56..+.56, y -1..1
    st = story(); SC = st.SCENES + [tall.endcard if SHORT else props.endcard]; lead = getattr(st, 'LEADS', {}).get(i + 1, LEAD); subs = []
    cam = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')); sc.collection.objects.link(cam); cam.data.lens = 35; cam.data.sensor_width = 36; cam.data.clip_start = .1; cam.data.clip_end = 300; sc.camera = cam
    if i == len(SC): n, lead = 1, 0; raju.voice = lambda t, soft=False: 0.; fn, cues = st.thumb(None, 1)
    else:
        c = cue.Cue(i); n = round((lead + c.stop + getattr(st, 'TAILS', {}).get(i + 1, (1.0 if SHORT else 1.7) if i == len(SC) - 1 else TAIL)) * FPS); D = n / FPS - lead; raju.voice = Voice(f'{VOICE_DIR}/s{i + 1}.mp3'); fn, cues = SC[i](c, D); subs = [(l['start'], l['end'], l['text']) for l in c.lines]
        if SHORT: pic = fn; fn = lambda t: (pic(t), tall.spoken(c, t, D))
    for k in range(n): R.frame = k + 1; fn(k / FPS - lead)
    only_a = sorted({f for name, tr in R.tracks.items() if any(w in name for w in ('raju.', 'onlyA', 'onlyB')) for f in tr})
    core.bake(n); sc.frame_start, sc.frame_end = 1, n; r = sc.render; r.engine = 'BLENDER_WORKBENCH'; r.fps = FPS; r.resolution_x, r.resolution_y = WIDTH, HEIGHT
    E = 1.15; sc.world = bpy.data.worlds.new('sky'); sc.world.color = [c / 2 ** E for c in R.rgb(getattr(st, 'SKY', {}).get(i + 1, '#aee0ff'))[:3]]; sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = E
    s = sc.display.shading; s.light = 'STUDIO'; s.studio_light = 'outdoor.sl'; s.color_type = 'OBJECT'; s.background_type = 'WORLD'; s.show_shadows = True; s.shadow_intensity = .32; s.show_object_outline = False; s.show_specular_highlight = False
    s.show_cavity = True; s.cavity_type = 'WORLD'; s.cavity_ridge_factor = 0; s.cavity_valley_factor = 1.5; d = sc.display; d.matcap_ssao_distance = .5; d.matcap_ssao_samples = 8; d.matcap_ssao_attenuation = 1; d.light_direction = (-.45, .45, .77); d.render_aa = '5'
    os.makedirs(out, exist_ok=True); f = f'{out}/s{i + 1:02d}'; bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f + '.blend'), compress=True)
    import mix; sound = mix.sound; bad = {k for _, k in cues} - set(sound.SFX); assert not bad, f'unknown sounds: {bad}'
    json.dump(dict(scene=i + 1, frames=n, fps=FPS, lead=lead, sfx=sorted(cues), subs=subs, raju_frames=only_a, print=print_of()), open(f + '.json', 'w'), ensure_ascii=False); print(f'E{EP:02d} s{i + 1:02d}: {n} frames, {n / FPS:.1f} s, {len(bpy.data.objects)} objects', flush=True)
if __name__ == '__main__':
    todo = [int(x) - 1 for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else range(len(json.load(open(f'{VOICE_DIR}/timing.json'))['scenes']) + (not SHORT))
    if len(todo) == 1: build(todo[0], sys.argv[1])
    else:
        from concurrent.futures import ThreadPoolExecutor
        def run(i): p = subprocess.run([sys.executable, __file__, sys.argv[1], str(i + 1)], capture_output=True, text=True); print('\n'.join(l for l in p.stdout.split('\n') if re.match(r'E\d\d', l)), flush=True); return (i + 1, p.stderr[-1200:]) if p.returncode else None
        with ThreadPoolExecutor(min(4, os.cpu_count())) as ex: bad = [b for b in ex.map(run, todo) if b]
        for i, e in bad: print(f'scene {i} did not build:\n' + '\n'.join([l for l in e.split('\n') if l.strip(' ~^')][-7:]))
        if bad: sys.exit(1)
