# SPDX-License-Identifier: GPL-3.0-or-later
"""python build.py OUT.blend   - "Var som Magnus": a vertical (9:16) job-interview sketch in Swedish.
Uses the stick-figure rig in ../solar_stickman."""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'solar_stickman'))
import bpy
from mathutils import Euler, Quaternion, Vector as V
import rig as R
from rig import Man, bounce, camera, cl, hud, hudtext, label, line, mix, pop, put, ss, static, text, tick

INK, YEL, GRN, RED, BLU = '#1d2433', '#ffc21a', '#26a65b', '#e23d3d', '#2f7de1'
HALF = .45; R.K = HALF                       # tan of half the vertical view angle; hud x runs -.5625..+.5625, y -1..1
END = 28.6
VOICE = [.35, 5.1, 11.0, 15.6, 19.9, 21.9]   # start of voice/v1..v6.mp3
VLEN = [4.36, 3.47, 2.19, 3.00, 1.23, 5.96]
CUT = dict(desk=2.1, ask=5.0, think=8.8, wide=13.3, rent=15.5, boss=18.8, shake=21.7, end=24.5)
SFX = [(.55, 'pop'), (2.1, 'whoosh'), (9.1, 'pop'), (9.5, 'pop'), (9.9, 'pop'), (10.45, 'buzz'), (13.4, 'crickets'), (14.35, 'tap'), (14.52, 'tap'),
       (22.1, 'whoosh'), (22.75, 'stamp'), (24.75, 'ding'), (26.25, 'thud')]
CAPS = [(.35, 2.05, 'Det här är\nMagnus.', INK, '#ffffff'), (2.2, 4.95, 'Magnus är på\nanställningsintervju.', INK, '#ffffff'),
        (5.1, 6.75, 'Så, Magnus.', '#ffffff', '#7a4fc9'), (6.8, 8.75, 'Varför vill du\njobba hos oss?', '#ffffff', '#7a4fc9'),
        (11.0, 13.3, 'För att jag\nbehöver pengar.', '#ffffff', BLU), (15.6, 18.75, 'Man kan inte betala\nhyran med passion.', '#ffffff', BLU),
        (19.9, 21.6, 'När kan du\nbörja?', '#ffffff', '#7a4fc9'), (21.9, 24.45, 'Magnus ljuger inte\npå intervjuer.', INK, '#ffffff'),
        (24.6, 26.2, 'Magnus är smart.', INK, '#ffffff')]
magnus, boss = Man('magnus', None), Man('boss', None, '#7a4fc9')
MX, BX, YAW, SX = -1.08, 1.08, 1.0, 50.0

def on(t, i): return VOICE[i] <= t < VOICE[i] + VLEN[i] - .1

def dress_magnus(shades=None):
    m = magnus; q = m.hq; tie = m.sh + m.f * .075
    b = Quaternion((0, 0, 1), math.atan2(m.f.x, -m.f.y))
    put('tie.k', 'cube', RED, tie - m.sp * .04, b, (.07, .04, .06)); put('tie.b', 'cube', RED, tie - m.sp * .21, b, (.095, .03, .30))
    if shades is not None:
        h = m.head + V((0, 0, shades))
        for i, sg in enumerate((-1, 1)): put(f'sh{i}', 'cube', '#111111', h + q @ V((sg * .105, -.27, .055)), q, (.17, .05, .11), False)
        put('shb', 'cube', '#111111', h + q @ V((0, -.27, .09)), q, (.40, .05, .035), False)

def dress_boss(brow=0):
    b = boss; q = b.hq
    put('hair', 'dome', '#8a4b2a', b.head + q @ V((0, .035, .07)), q @ Quaternion((1, 0, 0), -.35), (.29, .30, .25))
    put('bun', 'ball', '#8a4b2a', b.head + q @ V((0, .16, .30)), q, .11)
    for i, sg in enumerate((-1, 1)): put(f'brow{i}', 'cube', '#5e3019', b.head + q @ V((sg * .10, -.262, .125 + brow * .03)), q @ Quaternion((0, 1, 0), sg * .12), (.085, .02, .018))

def text3(name, s, col, loc, size):
    k, w, h = text(name, s, col); static(name, k, col, loc, (math.pi / 2, 0, 0), (size, size, size), shadow=False)

def build():
    static('floor', 'cube', '#d9b88f', (25, 0, -.05), sc=(90, 12, .1), shadow=False)
    static('wall', 'cube', '#dcebf5', (25, 1.6, 4), sc=(90, .2, 8), shadow=False); static('skirt', 'cube', '#ffffff', (25, 1.47, .1), sc=(90, .08, .2), shadow=False)
    # desk
    static('desk', 'cube', '#b98350', (0, .05, .74), sc=(1.12, .85, .07)); static('dfront', 'cube', '#a06f40', (0, -.25, .37), sc=(.98, .05, .70))
    static('cup', 'rod', '#ffffff', (.35, -.15, .775), sc=(.05, .05, .12)); static('cv', 'cube', '#ffffff', (.16, -.12, .782), (0, 0, .2), (.24, .32, .01))
    for i in range(4): static(f'cvl{i}', 'cube', '#9aa6b5', V((.16, -.12, .79)) + V((.02 * i - .02, .09 - .06 * i, 0)), (0, 0, .2), (.17, .02, .004))
    for i, (x, sg) in enumerate(((MX, 1), (BX, -1))):
        f = V((math.sin(sg * YAW), -math.cos(sg * YAW), 0)); c = V((x, 0, 0)); r = (0, 0, sg * YAW)
        static(f'seat{i}', 'cube', '#4a5568', c + V((0, 0, .39)), r, (.46, .46, .07)); static(f'cb{i}', 'cube', '#4a5568', c - f * .23 + V((0, 0, .74)), r, (.44, .05, .55)); static(f'cl{i}', 'rod', '#8e9aa8', c, sc=(.04, .04, .38)); static(f'cf{i}', 'rod', '#8e9aa8', c, sc=(.22, .22, .04))
    # wall decoration
    static('pot', 'rod', '#c96f4a', (-1.95, 1.0, 0), sc=(.2, .2, .4))
    for i, a in enumerate((-.7, -.35, 0, .35, .7)): static(f'lf{i}', 'ball', '#3f9b56', (-1.95 + math.sin(a) * .45, 1.0, .75 + math.cos(a) * .35), (0, a, 0), (.1, .06, .42))
    # hallway where Magnus is introduced
    static('dr', 'cube', '#6b8fb3', (SX + .95, 1.42, 1.15), sc=(1.05, .06, 2.3)); static('kn', 'ball', YEL, (SX + .55, 1.35, 1.1), sc=(.05, .05, .05))
    static('sg', 'cube', '#ffffff', (SX + .95, 1.38, 1.75), sc=(.8, .03, .26)); text3('sgt', 'INTERVJU', INK, (SX + .95, 1.36, 1.75), .13)

def wide(t, a):
    k = ss(t, a, a + 4); camera((0, mix(-7.3, -6.9, k), 1.9), (0, 0, 1.32))
def poster():
    put('po', 'cube', '#ffffff', (0, 1.46, 2.42), sc=(1.75, .05, .82), shadow=False); put('pi', 'cube', YEL, (0, 1.43, 2.42), sc=(1.62, .04, .69), shadow=False)
    put('pt', text('pt', 'Vi är som\nen familj!', INK)[0], INK, (0, 1.40, 2.42), (math.pi / 2, 0, 0), .24, False)
def close(who, t, a):
    sg = -1 if who == 'm' else 1; k = ss(t, a, a + 3.5); camera((sg * .25, mix(-3.7, -3.35, k), 1.45), (sg * .98, 0, 1.46))

def seated(t, m={}, b={}):
    magnus.pose(t, (MX, 0, 0), YAW, sit=1, **{**dict(lh=(-.05, .40, -.36), rh=(.12, .40, -.36), mouth='flat', look=.72, talk=on(t, 2) or on(t, 3)), **m}); dress_magnus()
    brow = b.pop('brow', 0) if b else 0
    boss.pose(t, (BX, 0, 0), -YAW, sit=1, **{**dict(lh=(-.02, .46, -.17), rh=(.16, .44, -.17), look=-.72, talk=on(t, 1) or on(t, 4)), **b}); dress_boss(brow)

def frame(t):
    c = CUT
    if t < c['desk']:                                   # "Det här är Magnus."
        camera((SX, mix(-5.6, -5.2, ss(t, 0, 2.2)), 1.55), (SX, 0, 1.42))
        magnus.pose(t, (SX - .1, 0, 0), .12, mouth='flat', rh=(.34, .12, .42 + .05 * math.sin(t * 11)) if .5 < t < 1.8 else None); dress_magnus()
    elif t < c['ask']: wide(t, c['desk']); poster(); seated(t)
    elif t < c['think']:                                # the question
        close('b', t, c['ask']); g = .05 * math.sin(t * 5); seated(t, b=dict(brow=ss(t, 6.8, 7.1), rh=(.22, .38, .02 + g) if t > 6.8 else (.16, .44, -.17)))
    elif t < c['wide']:                                 # what people usually say ... and what Magnus says
        close('m', t, c['think']); lk = mix(.72, .15, ss(t, 9.0, 9.3) * (1 - ss(t, 10.6, 10.9))); seated(t, m=dict(look=lk, tilt=.10 * ss(t, 9.0, 9.4) * (1 - ss(t, 10.6, 10.9))))
        s = pop(t, 9.0, 10.8)
        if s:
            hud('th', ('card', .92, .56, .16), '#ffffff', 0, .47, s, layer=2)
            for i, (x, y, r) in enumerate(((-.02, .135, .035), (-.045, .075, .022))): hud(f'thb{i}', ('card', 2, 2, 1), '#ffffff', x, y, r * s, layer=2)
            for i, w in enumerate(('Min passion?', 'Er vision?', 'Utvecklas?')):
                y = .47 + (1 - i) * .15; a = 9.1 + .4 * i; k = pop(t, a, 10.8)
                if k: hudtext(f'tw{i}', w, 0, y, .085, '#5b6678', k, layer=3)
                x = ss(t, 10.4 + .06 * i, 10.52 + .06 * i) * s
                if x: hud(f'tx{i}', ('card', 1, 1, .1), RED, 0, y, (.72 * x, .018, 1), .06, layer=5)
    elif t < c['rent']:                                 # awkward silence
        wide(t, c['wide']); poster(); seated(t, m=dict(look=mix(.72, 0, ss(t, 14.2, 14.4) * (1 - ss(t, 15.1, 15.3)))), b=dict(mouth='o', brow=1.6))
        k = cl((t - 14.0) / .35); z = mix(.87, .045, k * k); tb = 6 * k if k < 1 else 6.0      # the pen drops
        if t < 14.0: z = .87
        q = Euler((0, 1.2 + tb if k < 1 else math.pi / 2, .4)).to_quaternion(); p = V((.67, -.40, z)); line('pen', p - q @ V((0, 0, .11)), p + q @ V((0, 0, .11)), .016, RED)
    elif t < c['boss']: close('m', t, c['rent']); seated(t, m=dict(rh=(.24, .36, -.02 + .04 * math.sin(t * 5)) if on(t, 3) else (.12, .40, -.36)))
    elif t < c['shake']:                                # she is sold
        close('b', t, c['boss']); k = ss(t, 19.35, 19.7); seated(t, b=dict(mouth='o' if t < 19.4 else None, brow=1.6 * (1 - k), lean=.22 * k))
    elif t < c['end']:                                  # handshake
        a = c['shake']; camera((0, mix(-6.9, -6.5, ss(t, a, a + 3)), 1.9), (0, -1, 1.45)); sh = .06 * math.sin((t - a) * 13) * (1 - ss(t, 23.6, 24.2)); h = V((0, -1.14, 1.02 + sh))
        magnus.pose(t, (-.56, -1, 0), 1.2, mouth='flat', rh=h + V((-.03, 0, 0))); dress_magnus(); boss.pose(t, (.56, -1, 0), -1.2, rh=h + V((.03, 0, 0))); dress_boss()
        k = cl((t - 22.6) / .16)
        if t > 22.6: label('hired', 'ANSTÄLLD', 0, .33, .12, '#ffffff', GRN, mix(2.2, 1, k), rot=.10, layer=6)
    else:                                               # "Var som Magnus."
        a = c['end']; camera((SX - .1, mix(-4.9, -4.4, ss(t, a, a + 4)), 1.55), (SX - .1, 0, 1.52)); k = bounce(t, 25.3, 26.25)
        up = ss(t, 26.3, 26.6); magnus.pose(t, (SX - .1, 0, 0), 0, mouth='flat' if t < 26.4 else None, lh=(-.24, .06, -.44), rh=V((mix(.24, .30, up), mix(.04, .22, up), mix(-.5, .12, up))).to_tuple()); dress_magnus(mix(2.6, 0, k))
        if up > .5: put('thumb', 'rod', INK, magnus.R + V((0, 0, .03)), sc=(.032, .032, .15))
        s = pop(t, 26.35)
        if s: label('big', 'VAR SOM\nMAGNUS.', 0, .56, .15, INK, YEL, s * (1 + .015 * math.sin(t * 6)), layer=6)
        if t > 26.9: label('cr', 'Röst: elevenlabs.io', 0, .335, .036, '#ffffff', INK, pop(t, 26.9))
    for i, (a, b, s, fg, bg) in enumerate(CAPS):
        if a <= t < b: label(f'cap{i}', s, 0, .6, .108 if 'anställ' not in s else .100, fg, bg, pop(t, a, b - .2, .25), layer=8)

def make(out, end, frame, setup, meta):
    """Author every frame, bake it to keyframes and save the .blend with its timing file."""
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    R.FONT = bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf')
    cam = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')); sc.collection.objects.link(cam)
    cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 24; cam.data.lens = 12 / HALF; cam.data.clip_start = .1; cam.data.clip_end = 200; sc.camera = cam
    setup(); n = round(end * R.FPS)
    for i in range(n): R.frame = i + 1; frame(i / R.FPS)
    R.bake(n); sc.frame_start, sc.frame_end = 1, n
    r = sc.render; r.engine = 'BLENDER_WORKBENCH'; r.fps = R.FPS; r.resolution_x, r.resolution_y = 1080, 1920
    E = 1.15; sc.world = bpy.data.worlds.new('sky'); sc.world.color = [c / 2 ** E for c in R.rgb('#dcebf5')[:3]]
    sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = E
    s = sc.display.shading; s.light = 'STUDIO'; s.color_type = 'OBJECT'; s.background_type = 'WORLD'
    s.show_shadows = True; s.shadow_intensity = .3; s.show_cavity = False; s.show_object_outline = False; s.show_specular_highlight = False
    sc.display.light_direction = (-.45, .45, .77); sc.display.render_aa = '5'
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(out), compress=True)
    json.dump({'len': n / R.FPS, **meta}, open(os.path.splitext(out)[0] + '.json', 'w')); print('frames', n)

if __name__ == '__main__': make(sys.argv[1], END, frame, build, {'voice': VOICE, 'sfx': SFX})
