# SPDX-License-Identifier: GPL-3.0-or-later
"""Things the battery videos share: the factory hall, the talking cell, the car, confetti, captions and the main loop.
Sets stand 100 m apart in x; every helper takes the set's X."""
import importlib, json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy
from mathutils import Euler, Quaternion, Vector as V
import rig as R
from rig import Man, bounce, camera, cl, hud, hudtext, label, line, mix, path, pop, put, screen, ss, static, text, tick
INK, ALU, YEL, ORG, GRN, RED, BLU, WHT = '#1d2433', '#c3ccd6', '#ffc21a', '#ff7a1a', '#26a65b', '#e23d3d', '#2f7de1', '#ffffff'
CU, FOIL, SLUR, SEP, STEEL, DARK, SKIN = '#e08a4a', '#dfe6ec', '#2b2e38', '#f7f3e3', '#8b98a8', '#4a5566', '#ffb3b3'
PI = math.pi; sin, cos = math.sin, math.cos
_obj = R.obj
def checked(name, kind, *a, **k):
    o = _obj(name, kind, *a, **k); assert o.data == R.mesh(kind), f'two different things are called {name}'; return o
R.obj = checked
HI = 'hi' in sys.argv[2:]; ONLY = next(([int(v) for v in a.split(',')] for a in sys.argv[2:] if a[0].isdigit()), None)      # python build_*.py OUT.blend [hi] [SCENES]
def words(n):
    m = importlib.import_module(f'{n}_{"hi" if HI else "te"}_script'); R.TR.update(getattr(m, 'LABELS', {})); return m.S, f'voice_{n}_{"hi" if HI else "te"}'
BOLT = ('prism', ((.12, .5), (-.26, -.06), (-.03, -.06), (-.12, -.5), (.26, .08), (.03, .08)), .12)
raju = Man('raju', YEL, ORG); sita = Man('sita', '#ff6fa3', GRN); NOW = {'who': None}      # who is speaking on this frame
def rj(t, pos, **k): k.setdefault('talk', NOW['who'] == 'R'); raju.pose(t, pos, **k)
def st(t, pos, **k):
    k.setdefault('talk', NOW['who'] == 'M'); sita.pose(t, pos, **k); h, q = sita.head, sita.hq
    put('sita.hr', 'dome', INK, h + q @ V((0, .03, .06)), q @ Quaternion((1, 0, 0), -.45), (.29, .295, .25)); put('sita.bd', 'ball', RED, h + q @ V((0, -.262, .115)), q, (.022, .012, .022), False)
    for i in range(5): put(f'sita.br{i}', 'ball', INK if i < 4 else '#ff6fa3', h + q @ V((.27 + .015 * i, .06, -.06 - .1 * i)) + V((.02 * sin(t * 4 + i * .6), 0, 0)), sc=(.06, .06, .065) if i < 4 else .05)

def box(n, col, x, y, z, a, b, c, **k): static(n, 'cube', col, (x, y, z), sc=(a, b, c), **k)
def cyl(n, col, a, b, r, **k): line(n, a, b, r, col, fixed=True, **k)
def hall(X, wall='#d3e4f0', band='#5fa8d3', back=4.5, w=46, windows=True):
    n = f'h{X}'; F = dict(shadow=False)
    box(n + 'fl', '#c4ccd4', X, back / 2 - 7, -.05, w, back + 16, .1, **F); box(n + 'ln', YEL, X, -.95 if back > 9 else 2.9, .006, w, .12, .012, **F)
    box(n + 'wl', wall, X, back + .1, 5, w, .2, 10.4, **F); box(n + 'bd', band, X, back - .02, .55, w, .1, 1.1, **F); box(n + 'b2', WHT, X, back - .03, 1.16, w, .1, .12, **F)
    for i in range(-3, 4):
        if windows:
            box(f'{n}wf{i}', WHT, X + i * 4.4, back - .04, 5.6, 2.9, .1, 1.9, **F); box(f'{n}wg{i}', '#a6dcf5', X + i * 4.4, back - .08, 5.6, 2.6, .1, 1.6, **F); box(f'{n}wm{i}', WHT, X + i * 4.4, back - .12, 5.6, .1, .1, 1.6, **F)
        static(f'{n}lp{i}', 'cone', '#ffb400' if i % 2 else '#ff7a59', (X + i * 4.4 + 2.2, back - 1.6, 6.3), sc=(.5, .5, .5), **F); static(f'{n}lb{i}', 'ball', '#fff6cf', (X + i * 4.4 + 2.2, back - 1.6, 6.28), sc=(.26, .26, .16), **F); cyl(f'{n}lc{i}', DARK, (X + i * 4.4 + 2.2, back - 1.6, 6.7), (X + i * 4.4 + 2.2, back - 1.6, 10), .025, **F)
    for i, c in enumerate(('#ff8a5c', '#7ac7a0')): cyl(f'{n}pp{i}', c, (X - w / 2, back - .2, 7.4 + .35 * i), (X + w / 2, back - .2, 7.4 + .35 * i), .11, **F)

def cell(n, p, s=1, t=0, yaw=0, tilt=0, mood='happy', col=BLU, limbs=True, la=None, ra=None, walk=None, sc=(1, 1), look=0, shadow=True, pitch=0):
    """The talking battery cell; p is the point between its feet. sc = (width, height) squash. la/ra: hand offsets."""
    p = V(p); q = Euler((pitch, tilt, yaw)).to_quaternion(); a, b = sc; at = lambda x, y, z: p + q @ V((x * a, y, z * b)) * s; f = lambda x, y, z: (x * a * s, y * s, z * b * s); z0 = .2 if limbs else 0
    put(n + '.b', 'cube', col, at(0, 0, z0 + .4), q, f(.62, .26, .8), shadow); put(n + '.l', 'cube', ALU, at(0, 0, z0 + .82), q, f(.64, .28, .06), shadow); put(n + '.w', 'cube', WHT, at(0, 0, z0 + .13), q, f(.625, .265, .07), shadow)
    for i, (x, c) in enumerate(((-.18, RED), (.18, INK))): put(f'{n}.t{i}', 'cube', c, at(x, 0, z0 + .9), q, f(.15, .13, .1), shadow)
    bl = .12 if (t + len(n) * .37) % 2.7 < .12 else 1
    for i, x in enumerate((-.13, .13)):
        put(f'{n}.e{i}', 'ball', WHT, at(x, -.13, z0 + .54), q, f(.092, .045, .1 * bl), False); put(f'{n}.p{i}', 'ball', INK, at(x + look * .03, -.172, z0 + .54), q, f(.045, .02, .055 * bl), False)
        if mood != 'sad': put(f'{n}.c{i}', 'ball', '#ff9ab0', at(x * 1.7, -.13, z0 + .38), q, f(.05, .015, .03), False)
    talk = mood == 'talk' and (t * 8) % 2 < 1
    if mood == 'o' or talk: put(n + '.mo', 'ball', INK, at(0, -.14, z0 + .34), q, f(.07, .02, .075), False)
    else: put(n + '.ms', 'smile', INK, at(0, -.14, z0 + (.37 if mood != 'sad' else .28)), q @ Quaternion((0, 1, 0), PI if mood == 'sad' else 0), f(.1, .2, .1), False)
    if limbs:
        for i, sg in enumerate((-1, 1)):
            w = sin(walk + (PI if sg > 0 else 0)) if walk is not None else 0
            line(f'{n}.g{i}', at(sg * .15, 0, .22), at(sg * .16, -.12 * w, .04 + max(0, w) * .08), .035 * s, INK, shadow); put(f'{n}.f{i}', 'ball', INK, at(sg * .16, -.12 * w - .04, .04 + max(0, w) * .08), q, f(.06, .1, .045), shadow)
            h = (la, ra)[i] or (sg * .5, -.05, .38 + .03 * sin(t * 5)); line(f'{n}.a{i}', at(sg * .3, 0, .58), at(*h), .032 * s, INK, shadow); put(f'{n}.h{i}', 'ball', INK, at(*h), sc=.055 * s, shadow=shadow)
    return at

def bubble(n, s, p, t, a, out=1e9, dx=.2, dy=.2, size=.06, fg=INK, bg=WHT):
    """Speech bubble next to the 3D point p."""
    k = pop(t, a, out)
    if k: x, y = screen(p); hud(n + '.tail', 'tri', bg, x + dx * .55, y + dy * .55, (.09 * k, .05 * k, 1), math.atan2(-dy, -dx), layer=7); label(n, s, x + dx, y + dy, size, fg, bg, k, layer=8)

def confetti(t, a, cx=0, cy=.2, n=26, spread=.55, name='cf', layer=11):
    u = t - a
    if 0 < u < 2.2:
        for i in range(n):
            g = i * 2.4; r = spread * (.35 + .65 * ((i * 7) % 11) / 11) * (1 - math.exp(-u * 4)); s = .028 * (1 - ss(u, 1.5, 2.2))
            hud(f'{name}{i}', ('card', 1, .6, .05), (YEL, RED, GRN, BLU, ORG)[i % 5], cx + cos(g) * r, cy + sin(g) * r + .25 * u - .42 * u * u, s, u * 5 + i, layer=layer)

def sparks(n, p, t, r=.5, k=10, col=YEL):
    for i in range(k):
        u = (t * 2.6 + i * .37) % 1; a = i * 2.1 + int(t * 2.6 + i * .37) * 1.3; d = V((cos(a), -.35, abs(sin(a)) * 1.2)) * r * u
        put(f'{n}{i}', 'ball', col if i % 3 else WHT, V(p) + d - V((0, 0, .7 * r * u * u)), sc=.05 * (1 - u) + .005, shadow=False)

def bolt(n, p, s, rot=0, col=YEL): put(n, BOLT, col, p, (0, rot, 0), s, False)

def car(n, p, t=0, s=1, col='#26b99a', go=0, open_=0):
    """An EV seen from the side, facing right; go = distance rolled."""
    p = V(p); at = lambda x, y, z: p + V((x, y, z)) * s; k = (s, s, s)
    put(n + '.b', ('prism', ((-2.1, .38), (2.05, .38), (2.18, .72), (1.95, .98), (1.15, 1.1), (-1.75, 1.14), (-2.15, 1.0)), 1.7), col, at(0, 0, 0), sc=k)
    put(n + '.r', ('prism', ((-1.72, 1.12), (1.12, 1.08), (.42, 1.66), (-1.0, 1.7)), 1.5), col, at(0, 0, 0), sc=k)
    put(n + '.w1', ('prism', ((-1.42, 1.16), (-.32, 1.15), (-.32, 1.58), (-.95, 1.59)), 1.54), '#d5f1ff', at(0, 0, 0), sc=k); put(n + '.w2', ('prism', ((-.22, 1.15), (.92, 1.12), (.38, 1.56), (-.22, 1.58)), 1.54), '#d5f1ff', at(0, 0, 0), sc=k)
    put(n + '.hl', 'cube', '#fff3b0', at(2.05, 0, .82), sc=(.16 * s, 1.5 * s, .1 * s)); put(n + '.tl', 'cube', RED, at(-2.08, 0, .88), sc=(.14 * s, 1.5 * s, .1 * s)); put(n + '.dr', 'cube', WHT, at(-.05, -.86, .95), sc=(.24 * s, .03 * s, .04 * s))
    for i, x in enumerate((-1.3, 1.3)):
        c = at(x, -.72, .38); put(f'{n}.y{i}', 'rod', INK, c + V((0, .14 * s, 0)), (PI / 2, 0, 0), (.38 * s, .38 * s, .3 * s)); put(f'{n}.m{i}', 'rod', ALU, c + V((0, -.12 * s, 0)), (PI / 2, 0, 0), (.21 * s, .21 * s, .06 * s))
        for j in range(3): put(f'{n}.s{i}{j}', 'cube', DARK, c + V((0, -.19 * s, 0)), (0, go / (.38 * s) + j * PI / 3, 0), (.38 * s, .02 * s, .05 * s))
    bolt(n + '.z', at(.1, -.9, .68), .42 * s); return at

def roll(n, c, r, w, t, col, turn=0, core=DARK):
    """A reel whose axis points at the viewer."""
    c = V(c); q = (PI / 2, 0, 0); put(n, 'rod', col, c + V((0, w / 2, 0)), q, (r, r, w)); put(n + '.k', 'rod', core, c + V((0, w / 2, 0)), q, (.28 * r + .05, .28 * r + .05, w + .04))
    for j in range(2): put(f'{n}.s{j}', 'cube', WHT, c + V((0, -w / 2 - .03, 0)), (0, turn + j * PI / 2, 0), (.5 * r + .08, .02, .06 * r + .02), False)

def web(n, X, x0, x1, y, z, w, t, col, coat=None, coat2=None, speed=1.1, thick=.05, L=.95, gap=.16):
    """A foil running to the right with patches of coating from x=coat on; from coat2 on the coating is pressed thinner."""
    put(n + '.f', 'cube', col, (X + (x0 + x1) / 2, y, z), sc=(x1 - x0, w, .025))
    if coat is None: return
    P_ = L + gap; k0 = math.floor((x0 - t * speed) / P_) - 1
    for k in range(k0, k0 + int((x1 - x0) / P_) + 4):
        a, b = k * P_ + t * speed, k * P_ + t * speed + L
        for i, (lo, hi, h) in enumerate(((coat, coat2 if coat2 is not None else x1, thick), (coat2, x1, thick * .4)) if coat2 is not None else ((coat, x1, thick),)):
            u, v = max(a, lo), min(b, hi)
            if v - u > .02:
                for m, sg in enumerate((1, -1)): put(f'{n}.c{k % 12}.{i}{m}', 'cube', SLUR, (X + (u + v) / 2, y, z + sg * (.0125 + h / 2)), sc=(v - u, w * .84, h))

# ---------- captions, music-free sound cues, the main loop ----------
def load(voice): return json.load(open(os.path.join(HERE, voice, 'timing.json')))
def run(out, S, scenes, voice, sfx, tall, build, overlay, lead=.25, tail=.25, hold=3.5, only=None, tails={}):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    R.FONT = bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'); R.SHAPED_FONT = os.path.join(HERE, 'fonts', 'Mukta-ExtraBold.ttf' if HI else 'BalooTammudu2-ExtraBold.ttf'); R.MERGE = True; R.LATIN = not tall; R.EDGE = .535 if tall else 1.7
    cam = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')); sc.collection.objects.link(cam); cam.data.clip_start = .1; cam.data.clip_end = 300; sc.camera = cam
    if tall: R.K = .45; cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 24; cam.data.lens = 12 / .45
    else: cam.data.lens = 35; cam.data.sensor_width = 36
    build(); TM = load(voice); n = 0; starts = []; cues = []; subs = []
    for i, (fn, P) in enumerate(zip(scenes, TM)):
        C = [c for _, a, b in S[i] for c in (b or a).split('|')]; assert len(P) == len(C) + 1, (i, len(P), len(C))
        q = 0; turns = []
        for w, a, b in S[i]: m = len((b or a).split('|')); turns.append((w, P[q], P[q + m] - .1)); q += m
        end = P[-1] + (hold if i == len(scenes) - 1 else tails.get(i + 1, tail)); fr = round((lead + end) * R.FPS); st = n / R.FPS + lead; starts.append(st); sc.timeline_markers.new(f'scene {i + 1}', frame=n + 1)
        cues += [(st + (P[p] if p < len(P) else 0) + d, k, 1.95) for a, p, d, k in sfx if a == i + 1]
        subs += [(st + P[j], st + P[j + 1] - .02, c) for j, c in enumerate(C)]
        R.PFX, R.SHARED = f'{i + 1}:', ('raju.', 'sita.', 'Camera')
        if not only or i + 1 in only:
            for k in range(fr): R.frame = n + k + 1; t = k / R.FPS - lead; NOW['who'] = next((w for w, a, b in turns if a <= t < b), None); fn(t, end, P); overlay(i + 1, t, end, P, C)
        n += fr
    R.bake(n); sc.frame_start, sc.frame_end = 1, n
    r = sc.render; r.engine = 'BLENDER_WORKBENCH'; r.fps = R.FPS; r.resolution_x, r.resolution_y = (1080, 1920) if tall else (1920, 1080)
    E = 1.15; sc.world = bpy.data.worlds.new('sky'); sc.world.color = [c / 2 ** E for c in R.rgb('#aee0ff')[:3]]; sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = E
    s = sc.display.shading; s.light = 'STUDIO'; s.color_type = 'OBJECT'; s.background_type = 'WORLD'; s.show_shadows = True; s.shadow_intensity = .3; s.show_cavity = False; s.show_object_outline = False; s.show_specular_highlight = False
    sc.display.light_direction = (-.45, .45, .77); sc.display.render_aa = '5'
    o = os.path.splitext(os.path.abspath(out))[0]; bpy.ops.wm.save_as_mainfile(filepath=o + '.blend', compress=True)
    json.dump({'frames': n, 'fps': R.FPS, 'starts': starts, 'phrases': TM, 'voice': voice, 'sfx': cues}, open(o + '.json', 'w'))
    f = lambda t: '%02d:%02d:%02d,%03d' % (t // 3600, t // 60 % 60, t % 60, int(t % 1 * 1000)); open(o + '.srt', 'w', encoding='utf-8').write('\n'.join(f'{i + 1}\n{f(a)} --> {f(b)}\n{x}\n' for i, (a, b, x) in enumerate(subs)))
    print('frames', n, 'seconds', n / R.FPS, 'objects', len(bpy.data.objects))
