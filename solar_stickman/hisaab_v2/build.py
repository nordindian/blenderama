# SPDX-License-Identifier: GPL-3.0-or-later
"""python build.py OUTDIR [SCENE,SCENE...]   - one .blend per scene (sNN.blend) and one sNN.json with its frames, sounds and subtitles.
A file holds both audience-test versions: objects called ...raju... or ...onlyA... are drawn in version A only, ...onlyB... in B only (see draw.py)."""
import hashlib, json, sys
import core
from core import *
import world
from raju import raju
if SHORT: import short_story as story; from short_script import S
else: import story; from script import S

def ends():      # length of every scene in frames; the same for both versions
    P = json.load(open(f'{VOICE_DIR}/timing.json')); assert [len(p) for p in P] == [len(s) + 1 for s in S], 'run tts.py first'
    return P, [round((story.LEADS.get(i + 1, LEAD) + p[-1] + story.TAILS.get(i + 1, TAIL)) * FPS) for i, p in enumerate(P)]

def print_of():        # a hash of everything that is drawn: equal hash = equal pictures, so finished frames can be kept
    h = hashlib.sha1(open(f'{HERE}/draw.py', 'rb').read()); D_ = bpy.data; g = lambda c, a, n, t=np.float32: (lambda x: (c.foreach_get(a, x), h.update(x.tobytes())))(np.empty(len(c) * n, t))
    for o in sorted(bpy.context.scene.objects, key=lambda o: o.name):
        h.update(repr((o.name, o.type, o.data and o.data.name, [round(v, 5) for r in o.matrix_basis for v in r], [round(v, 4) for v in o.color], o.parent and o.parent.name)).encode()); ad = o.animation_data
        if ad and ad.action:
            for fc in sorted((fc for l in ad.action.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves), key=lambda c: (c.data_path, c.array_index)): h.update(f'{fc.data_path}{fc.array_index}'.encode()); g(fc.keyframe_points, 'co', 2)
    for m in sorted(D_.meshes, key=lambda m: m.name): h.update(f'{m.name}{len(m.loops)},{len(m.polygons)}'.encode()); g(m.vertices, 'co', 3)      # (Blender lists the faces of a sphere in changing order)
    return h.hexdigest()[:12]
def build(i, out):
    P, F = ends()
    if i == len(S): P, n, lead, D = [0], 1, 0, 1             # one extra scene of one frame: the thumbnail
    else: P, n = P[i], F[i]; lead = story.LEADS.get(i + 1, LEAD); D = n / FPS - lead
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; world.init()
    R.SHAPED_FONT = os.path.join(HERE, '..', 'fonts', 'Mukta-ExtraBold.ttf'); R.LATIN = R.MERGE = True; R.PFX = f's{i + 1}.'; R.EDGE = 1.70
    if SHORT: R.K = 18 / 35; R.EDGE = .53       # tall picture: x runs -.56..+.56, y -1..1
    cam = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')); sc.collection.objects.link(cam); cam.data.lens = 35; cam.data.sensor_width = 36; cam.data.clip_start = .1; cam.data.clip_end = 300; sc.camera = cam
    raju.voice = Voice(f'{VOICE_DIR}/s{min(i, len(S) - 1) + 1}.mp3'); fn, cues = (story.SCENES + [getattr(story, 'thumb', None)])[i](P, D)
    for k in range(n): R.frame = k + 1; fn(k / FPS - lead)
    only_a = sorted({f for name, tr in R.tracks.items() if any(w in name for w in ('raju.', 'onlyA', 'onlyB')) for f in tr})
    core.bake(n); sc.frame_start, sc.frame_end = 1, n; r = sc.render; r.engine = 'BLENDER_WORKBENCH'; r.fps = FPS; r.resolution_x, r.resolution_y = WIDTH, HEIGHT
    E = 1.15; sc.world = bpy.data.worlds.new('sky'); sc.world.color = [c / 2 ** E for c in R.rgb(story.SKY.get(i + 1, '#aee0ff'))[:3]]; sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = E
    s = sc.display.shading; s.light = 'STUDIO'; s.studio_light = 'outdoor.sl'; s.color_type = 'OBJECT'; s.background_type = 'WORLD'; s.show_shadows = True; s.shadow_intensity = .32; s.show_object_outline = False; s.show_specular_highlight = False
    s.show_cavity = True; s.cavity_type = 'WORLD'; s.cavity_ridge_factor = 0; s.cavity_valley_factor = 1.5; d = sc.display; d.matcap_ssao_distance = .5; d.matcap_ssao_samples = 8; d.matcap_ssao_attenuation = 1; d.light_direction = (-.45, .45, .77); d.render_aa = '5'      # soft shading where things meet
    os.makedirs(out, exist_ok=True); f = f'{out}/s{i + 1:02d}'; bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f + '.blend'), compress=True)
    subs = [(P[j], P[j + 1] - (.05 if j + 2 < len(P) else 0), (l[1] if len(l) > 1 and l[1] else l[0])) for j, l in enumerate(S[i])] if i < len(S) else []
    json.dump(dict(scene=i + 1, frames=n, fps=FPS, lead=lead, sfx=cues, subs=subs, raju_frames=only_a, print=print_of()), open(f + '.json', 'w'), ensure_ascii=False); print(f's{i + 1:02d}: {n} frames, {n / FPS:.1f} s, {len(bpy.data.objects)} objects, Raju in {len(only_a)}', flush=True)

if __name__ == '__main__':
    todo = [int(x) - 1 for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else range(len(S) + (not SHORT))
    if len(todo) == 1: build(todo[0], sys.argv[1])
    else:                                       # every scene in its own process: names and caches never mix
        from concurrent.futures import ThreadPoolExecutor
        run = lambda i: subprocess.run([sys.executable, __file__, sys.argv[1], str(i + 1)]).returncode
        with ThreadPoolExecutor(min(4, os.cpu_count())) as ex: bad = [i + 1 for i, c in zip(todo, ex.map(run, todo)) if c]
        if bad: sys.exit(f'scenes that did not build: {bad}')
