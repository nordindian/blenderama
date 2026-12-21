# SPDX-License-Identifier: GPL-3.0-or-later
"""The nine scenes. `t` is seconds since the scene's narration started, so the
constants below are the spoken-word times from the voice-over."""
import math
from mathutils import Vector as V
import rig as R
from rig import (Man, bounce, camera, cl, hud, hudtext, label, line, mix, path, pop, put, screen, ss, static, tick)

INK, WOOD, ALU, SKY = '#1d2433', '#c98d52', '#c3ccd6', '#aee0ff'
YEL, ORG, GRN, RED, BLU = '#ffc21a', '#ff7a1a', '#26a65b', '#e23d3d', '#2f7de1'
sam = Man('sam', None); pro = Man('pro', YEL, ORG); pal = Man('pal', BLU, ORG)
sparky = Man('sparky', BLU, '#ff9d2e'); insp = Man('insp', '#ffffff', GRN)

# ---------- roof coordinates: u along eave, v up the slope, w off the surface ----------
ANG = math.atan2(2.4, 3.5); CA, SA = math.cos(ANG), math.sin(ANG); EAVE = V((0, -.5, 2.8)); SLOPE = math.hypot(2.4, 3.5)
def roof(u, v, w=0): return EAVE + V((u, v * CA - w * SA, v * SA + w * CA))
def roofz(p): return EAVE.z + (p.y - EAVE.y) * math.tan(ANG)
RT = (ANG, 0, 0); PU = [(i - 2) * 1.14 for i in range(5)]; MU = (-2.55, -.85, .85, 2.55); RV = (1.9, 2.85); PV = 2.37

def grid_mesh():
    import bmesh, bpy
    bm = bmesh.new()
    def bar(x, y, w, h): bm.faces.new([bm.verts.new((x + a * w / 2, y + b * h / 2, 0)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    for i in range(1, 6): bar(-.5 + i / 6, 0, .012, 1)
    for j in range(1, 10): bar(0, -.5 + j / 10, 1, .007)
    m = bpy.data.meshes.new('grid'); bm.to_mesh(m); bm.free(); R._mesh['grid'] = m

def build():
    grid_mesh()
    static('ground', 'cube', '#8fce6e', (150, 20, -.5), sc=(500, 90, 1), shadow=False)
    for i, (x, y, sx, sz) in enumerate(((-16, 40, 16, 6), (10, 46, 22, 8), (30, 42, 14, 5), (92, 40, 18, 6), (118, 44, 20, 8), (190, 42, 18, 6), (214, 44, 18, 7))):
        static(f'hill{i}', 'ball', '#7cc062' if i % 2 else '#86c96a', (x, y, -1), sc=(sx, 8, sz), shadow=False)
    for i, (x, y, z, s) in enumerate(((-10, 25, 7.8, .9), (1.5, 30, 10.2, .8), (93, 28, 9, 1.1), (107, 30, 10.5, 1), (193, 30, 8.6, .9), (208, 28, 8.0, .8))):
        for j, (dx, dz, r) in enumerate(((-1.5, 0, .9), (0, .3, 1.3), (1.5, 0, 1))):
            static(f'cloud{i}.{j}', 'ball', '#ffffff', (x + dx * s, y, z + dz * s), sc=(r * s * 1.3, r * s, r * s * .8), shadow=False)
    # house
    static('walls', 'cube', '#fff1d6', (0, 3, 1.5), sc=(8, 6, 3))
    static('gable', ('prism', ((-3, 0), (3, 0), (0, 2.06)), 8), '#fff1d6', (0, 3, 3), (0, 0, math.pi / 2))
    for i, sg in enumerate((1, -1)):
        c = roof(0, SLOPE / 2, -.08) if sg > 0 else V((0, 6 - roof(0, SLOPE / 2, -.08).y, roof(0, SLOPE / 2, -.08).z))
        static(f'roof{i}', 'cube', '#b5533c', c, (sg * ANG, 0, 0), (8.7, SLOPE + .06, .15))
    for i in range(1, 8): static(f'course{i}', 'cube', '#9c4431', roof(0, i * SLOPE / 8, 0), RT, (8.7, .035, .02))
    static('door', 'cube', '#3f7f8c', (0, -.02, 1), sc=(1, .1, 2)); static('knob', 'ball', YEL, (.35, -.1, 1), sc=.05 * V((1, 1, 1)))
    for i, x in enumerate((-2.4, 2.4)):
        static(f'wf{i}', 'cube', '#ffffff', (x, -.01, 1.6), sc=(1.5, .1, 1.3)); static(f'wb{i}', 'cube', '#ffffff', (x, -.1, 1.6), sc=(.07, .06, 1.2))
    static('trunk', 'rod', '#8a5a3a', (6.3, 1.5, 0), sc=(.22, .22, 2.4))
    for i, (x, y, z, r) in enumerate(((6.3, 1.5, 3.4, 1.3), (5.6, 1.4, 2.8, .9), (7.1, 1.6, 2.9, 1), (6.4, 1.3, 4.4, .8))): static(f'leaf{i}', 'ball', '#4ea64b', (x, y, z), sc=(r, r, r))
    # step 3 cut-away (x=100): profile of a roof, uphill to the right
    static('c.rafter', 'cube', WOOD, cut(0, -.62, -.72), CR, (9.6, .5, .85))
    static('c.deck', 'cube', '#e6bf86', cut(0, -.09, 0), CR, (9.6, 2, .18))
    for i in range(7): static(f'c.sh{i}', 'cube', '#b5533c' if i % 2 else '#a34a35', cut(-4.9 + 1.4 * i, .135, 0), CS, (1.9, 2, .1))
    # step 7 utility wall (x=300)
    static('w.wall', 'cube', '#f3dcc0', (300, 1, 2.5), sc=(16, .2, 6)); static('w.floor', 'cube', '#b9a58c', (300, -2, .0), sc=(16, 6, .1)); static('w.base', 'cube', '#ffffff', (300, .87, .15), sc=(16, .1, .3))
    static('w.box', 'cube', '#8e9aa8', (300, .75, 1.3), sc=(1.3, .3, 1.9)); static('w.in', 'cube', '#3a4353', (300, .59, 1.3), sc=(1.12, .04, 1.72))
    for i in range(4):
        for j in range(2): static(f'w.br{i}{j}', 'cube', '#dfe5ec', (299.76 + j * .48, .55, 1.45 - i * .27), sc=(.36, .08, .17))
    static('w.cond', 'rod', ALU, (300, .75, 2.2), sc=(.09, .09, 3.6))
    static('w.meter', 'cube', '#8e9aa8', (302, .8, 1.75), sc=(.8, .2, 1)); static('w.mface', 'rod', '#ffffff', (302, .7, 1.85), (math.pi / 2, 0, 0), (.3, .3, .1))

CTILT = math.radians(16); CR = (0, -CTILT, 0); CS = (0, -CTILT + math.atan2(.17, 1.9), 0); C0 = V((100, 0, 2.0))
def cut(s, w, y=0): return C0 + V((s * math.cos(CTILT) - w * math.sin(CTILT), y, s * math.sin(CTILT) + w * math.cos(CTILT)))

def sun(t, x=8.5, z=8.6):
    put('sun', 'ball', YEL, (x, 24, z), sc=1.5, shadow=False)
    for i in range(10):
        a = i * math.pi / 5 + t * .25; r = 2.0 + .1 * math.sin(t * 3 + i)
        put(f'ray{i}', 'cone', YEL, (x + math.cos(a) * r, 24, z + math.sin(a) * r), (0, math.pi / 2 - a, 0), (.2, .2, .9), False)

def windows(on):
    for i, x in enumerate((-2.4, 2.4)): put(f'glass{int(on)}{i}', 'cube', '#ffe066' if on else '#9fd3ee', (x, -.05, 1.6), sc=(1.3, .08, 1.1))

def panel(i, u, v, w, tilt=0, sc=1):
    P = roof(u, v, w); q = (ANG + tilt, 0, 0); n = V((0, -math.sin(ANG + tilt), math.cos(ANG + tilt)))
    put(f'pf{i}', 'cube', '#dfe5ec', P, q, (1.11 * sc, 1.75 * sc, .06)); put(f'pc{i}', 'cube', '#17386b', P + n * .01, q, (1.03 * sc, 1.67 * sc, .06))
    put(f'pg{i}', 'grid', '#7ea3d8', P + n * .045, q, (1.03 * sc, 1.67 * sc, 1), False)

def mounts():
    for i, u in enumerate(MU):
        for j, v in enumerate(RV):
            put(f'mf{i}{j}', 'cube', '#8794a3', roof(u, v + .05, .015), RT, (.3, .34, .02)); put(f'ml{i}{j}', 'cube', ALU, roof(u, v, .06), RT, (.1, .1, .12))
def rail(j, c, drop=0, du=0): put(f'rail{j}', 'cube', ALU, roof(du, RV[j], .15) + V((0, 0, drop)), RT, (5.9, .08, .08))
def inverters(t, t0):
    for i, u in enumerate(PU):
        s = pop(t, t0 + i * .32)
        if s: put(f'mi{i}', 'cube', INK, roof(u, RV[1] - .17, .12), RT, (.34 * s, .22 * s, .07)); put(f'ml.led{i}', 'ball', '#4be07f', roof(u + .1, RV[1] - .19, .158), sc=.028 * s)
def rope(man, u=0):
    a = roof(u, SLOPE - .12, .1); b = man.back; m = (a + b) / 2 - V((0, 0, .12))
    path('rope' + man.n, [a, m, b], .022, '#ffe14d')
def anchor(u, s=1):
    if s: put(f'anc{u}', 'cube', RED, roof(u, SLOPE - .12, .04), RT, (.3 * s, .22 * s, .08)); put(f'anr{u}', 'ball', RED, roof(u, SLOPE - .12, .1), sc=.09 * s)
def callout(name, s, p, dx, dy, sc, bg=INK, size=.08):
    """Label joined to a world point by a leader line."""
    if sc <= .01: return
    x, y = screen(p); X, Y = x + dx, y + dy; L = math.hypot(dx, dy)
    hud(name + '.ln', ('card', 1, 1, .01), bg, x + dx / 2 * sc, y + dy / 2 * sc, (L * sc, .014, 1), math.atan2(dy, dx)); hud(name + '.dot', ('card', 2, 2, 1), bg, x, y, .02 * sc)
    label(name, s, X, Y, size, bg=bg, sc=sc)
def paper(name, x, y, sc, rot, head, stamp='', st=0, hold=''):
    if sc <= .01: return
    c, s = math.cos(rot), math.sin(rot); at = lambda a, b: (x + (a * c - b * s) * sc, y + (a * s + b * c) * sc)
    hud(name + '.sh', ('card', .8, 1.0, .05), '#7f8da0', *at(.02, -.025), sc, rot, 8); hud(name + '.p', ('card', .8, 1.0, .05), '#ffffff', *at(0, 0), sc, rot, 9)
    hudtext(name + '.h', head, *at(0, .32), .095, INK, sc, rot, 10)
    for i in range(4): hud(f'{name}.l{i}', ('card', 1, 1, .1), '#b9c3d0', *at(-.05 * (i % 2), .14 - i * .11), ((.6 - .1 * (i % 2)) * sc, .035 * sc, 1), rot, 10)
    if st > 0:
        z = mix(2.2, 1, cl(st)); hud(name + '.sb', ('card', .7, .2, .04), GRN, *at(0, -.33), sc * z, rot + .12, 12); hudtext(name + '.st', stamp, *at(0, -.33), .09, '#ffffff', sc * z, rot + .12, 13)

# ---------- scenes ----------
def s1(t, D):
    k = ss(t, -.3, 3); camera((mix(-2, 0, k), mix(-16, -12.8, k), mix(4.5, 3.4, k)), (0, 1, mix(3.0, 2.35, k)))
    sun(t); windows(False)
    b = pop(t, 3.8, 6.4); grow = mix(1, 1.75, ss(t, 4.5, 5.1)); hop = abs(math.sin((t - 6.4) * 7)) * .3 if 6.4 < t < 7.6 else 0
    p = (mix(-3.4, -1.6, ss(t, -.3, 1.1)), -2.6, hop); w = t * 9 if t < 1.1 else None
    if t < 1.1: a = dict(yaw=math.pi / 2, walk=w)
    elif t < 1.9: a = dict(rh=(.45, .1, .45 + .1 * math.sin(t * 14)))
    elif t < 3.7: a = dict(rh=(.35, -.1, .55), tilt=-.12)
    elif t < 6.3: a = dict(lh=(-.28, .1, .3), rh=(.28, .1, .3), sad=True, tilt=.12 * math.sin(t * 9))
    elif t < 7.6: a = dict(lh=(-.35, 0, .55), rh=(.35, 0, .55))
    else: a = dict(rh=(.35, -.2, .5), yaw=.3)
    sam.pose(t, p, **a)
    if t < 3.5: label('nm', 'SAM', *[c + d for c, d in zip(screen(sam.head), (0, .24))], .075, INK, YEL, pop(t, .4, 2.8))
    if b:
        x, y = screen((.15, -2.6, 1.7)); r = .06 * math.sin(t * 20) * ss(t, 4.5, 4.9)
        hud('bill', ('card', .42, .54, .03), '#ffffff', x, y, b * grow, r, 1); hudtext('billh', 'POWER BILL', x, y + .19 * b * grow, .055, INK, b * grow, r, 2); hudtext('bill$', '$$$', x, y - .05 * b * grow, .19, RED, b * grow, r, 2)
    s = pop(t, 7.4)
    label('ttl', 'HOW SOLAR PANELS\nGET INSTALLED', 0, .62, .17, INK, YEL, s)

def s2(t, D):
    k = ss(t, 0, D); camera((mix(.6, 1.3, k), -14, 5.0), (mix(.6, 1.1, k), 1, 2.55)); sun(t, 12.5); windows(False); 
    sam.pose(t, (-3.2, -2.2, 0), yaw=.5, tilt=.05); x = mix(-6.5, -1.7, ss(t, -.3, 1.8)); w = t * 9 if t < 1.7 else None
    pro.pose(t, (x, mix(-3.3, -2.3, ss(t, .7, 1.8)), 0), yaw=math.pi / 2 if w else (.35 if t < 3 else 2.6), walk=w, lh=(-.15, .3, -.12), rh=None if t < 3 else (.35, .3, .45 + .05 * math.sin(t * 5)), talk=t < 7.6)
    put('clip', 'cube', WOOD, pro.L + V((.08, -.05, .06)), (1.1, 0, 0), (.3, .4, .03)); put('clipp', 'cube', '#ffffff', pro.L + V((.08, -.07, .08)), (1.1, 0, 0), (.25, .33, .03))
    a = pop(t, 3.64, 7.0); callout('q1', 'CONDITION', roof(-1.3, 2.4), .02, .30, a); 
    if t > 4 and a: x, y = screen(roof(-1.3, 2.4)); tick('tk', x + .34, y + .30, .06, pop(t, 4.0, 7.0))
    a = pop(t, 4.4, 7.0)
    if a:
        e = ss(t, 4.4, 5.0); p = roof(4.2, .2 + 3.6 * e, .08); line('ang', roof(4.2, .2, .08), p, .05, YEL); put('angc', 'cone', YEL, p, (ANG - math.pi / 2, 0, 0), (.14, .14, .26))
        callout('q2', 'ANGLE', roof(4.2, 2.6), -.42, .36, a)
    a = pop(t, 5.44, 7.0)
    if a:
        for i, (u, v, r) in enumerate(((3.4, 1.4, .8), (2.8, .8, .6), (3.7, .8, .6))): put(f'shd{i}', 'rod', '#7c3524', roof(u, v, .012), RT, (r * a, r * a, .012), False)
        callout('q3', 'SHADE', roof(3.3, 1.2), .52, -.28, a)
    for i, u in enumerate(PU):
        s = pop(t, 6.5 + i * .14)
        if s:
            for j, (du, dv, a_, b_) in enumerate(((0, .85, 1, .05), (0, -.85, 1, .05), (.5, 0, .05, 1.75), (-.5, 0, .05, 1.75))): put(f'lay{i}{j}', 'cube', '#ffffff', roof(u + du * s, PV + dv * s, .03), RT, (a_ * s, b_ * s, .02), False)
    paper('permit', 1.12, .12, pop(t, 7.76, d=.4) * .95, -.06, 'PERMIT', 'APPROVED', (t - 9.0) / .15)

def s3(t, D):
    windows(False); sun(t)
    lx = -2.9; A, B = V((lx, -2.0, 0)), V((lx, -.62, 3.7))
    for sg in (-.27, .27): line(f'lad{sg}', A + V((sg, 0, 0)), B + V((sg, 0, 0)), .045, '#e8a33d')
    for i in range(1, 11): p = A.lerp(B, i / 11.); line(f'rung{i}', p - V((.27, 0, 0)), p + V((.27, 0, 0)), .03, '#e8a33d')
    if t < 9.45:      # on the ground until the harness is on
        k = ss(t, 6.8, 8.3); camera(V((-1.2, -14, 4.2)).lerp(V((-1.7, -8.3, 1.9)), k), V((-.9, 1, 2.35)).lerp(V((-1.5, 0, 1.35)), k))
        x = mix(-6.6, -1.75, ss(t, -.3, 1.9)); w = t * 9 if t < 1.8 else None; hz = pop(t, 8.48)
        kw = dict(yaw=math.pi / 2) if w else dict(lh=(-.35, .1, .55), tilt=.08) if t < 4 else dict(yaw=-.5, lh=(-.42, .2, .42)) if t < 6.8 else dict(lh=(-.18, .2, -.25), rh=(.18, .2, -.25)) if t < 8.6 else dict(lh=(-.3, .05, -.22), rh=(.3, .05, -.22))
        pro.pose(t, (x, -2.4, 0), walk=w, harness=hz, talk=2 < t < 6.8, **kw)
        if hz: callout('hn', 'HARNESS', pro.head - V((-.1, .1, .55)), .5, .12, hz, BLU, .1)
        a = pop(t, 4.2, 6.7)
        if a:
            X = -4.75; top = V((X, -.6, 2.8 * ss(t, 4.2, 4.8))); path('rul', [V((X, -.6, .05)), top], .04, RED)
            put('ru1', 'cone', RED, top, sc=(.12, .12, .22)); put('ru2', 'cone', RED, (X, -.6, .25), (math.pi, 0, 0), (.12, .12, .22)); x, y = screen((X, -.6, 1.4)); label('six', '6 FT +', x - .03, y, .095, bg=RED, sc=a)
        return
    k = ss(t, 9.45, D); camera((-1.2 + .3 * k, -5.6, 5.5), (-1.0, 1.6, 4.55)); an = roof(-.2, SLOPE - .12, .1)
    tug = .22 * math.sin((t - 10.5) * 14) * (1 - ss(t, 10.5, 11.3)) if t > 10.5 else 0
    pro.pose(t, roof(-1.9, 1.9), yaw=.25, ground=roofz, harness=1, lean=tug, lh=(-.35, 0, .5) if t > 10.5 else None, rh=(.2, .1, -.35))
    anchor(-.2, pop(t, 9.55)); path('rope', [an, (an + pro.back) / 2 - V((0, 0, .12 * (1 - ss(t, 10.4, 10.6)))), pro.back], .03, '#ffe14d', ss(t, 9.55, 10.0))
    callout('an', 'ANCHOR', an, .42, .16, pop(t, 10.2), RED, .1)

def s4(t, D):
    camera((99.5 + .3 * ss(t, 0, D), -9.0, 4.1), (99.8, 0, 2.45)); 
    sj = -.7; w0 = .27 * .5 + .05; on = 1 - ss(t, 6.5, 7.9)
    # flashing slides uphill, under the next shingle
    F = lambda s, w, y=0: cut(sj, .185) + (cut(1, 0) - cut(0, 0)) * 0 + V((math.cos(-CS[1]) * s - math.sin(-CS[1]) * w, y, math.sin(-CS[1]) * s + math.cos(-CS[1]) * w))
    if t > 5.9: put('flash', 'cube', '#dfe7ef', F(-.1 - 3.2 * on, .03 + .3 * on, -.45), CS, (1.7, 1.12, .05))
    # bolt + L-foot
    b = ss(t, 11.6, 12.3); drive = ss(t, 12.7, 14.6); bs = .05
    if t > 11.6:
        z = mix(1.7, 1.22, b) - .98 * drive
        foot = mix(2.6, 0, bounce(t, 11.6, 12.4)); put('lf1', 'cube', ALU, F(bs, .11 + foot, -.72), CS, (.75, .5, .1)); put('lf2', 'cube', ALU, F(bs - .33, .42 + foot, -.72), CS, (.1, .5, .72))
        spin = t * 22 * (0 < drive < 1); T = F(bs + .1, z, -.985); q = V((0, 0, 1)).rotation_difference(F(0, 1) - F(0, 0))
        from mathutils import Quaternion as Q
        q = q @ Q((0, 0, 1), spin); put('bolt', 'rod', '#5d6978', T - (F(0, 1) - F(0, 0)) * 1.25, q, (.065, .065, 1.25)); put('btip', 'cone', '#5d6978', T - (F(0, 1) - F(0, 0)) * 1.25, q @ Q((1, 0, 0), math.pi), (.065, .065, .16)); put('bhead', 'cube', '#46505e', T, q, (.26, .26, .13))
        for i in range(9): put(f'thr{i}', 'rod', '#46505e', T - (F(0, 1) - F(0, 0)) * (.55 + i * .08), q, (.085, .085, .025))
    st = cut(1.05, .3, -.5)
    if t < 11.7: pro.pose(t, st + V((.5, 0, .13)), yaw=-.5 if t < 5.8 else -.9, lh=(-.35, .2, -.05 if t < 5.8 else .05), rh=None, talk=t < 5.4, crouch=.05, harness=1)
    else:
        n = F(0, 1) - F(0, 0); T = F(bs + .1, mix(1.7, 1.22, b) - .98 * drive, -.985); bz = T + n * .1; h = bz + n * .42 + V((.30, 0, 0)); j = .012 * math.sin(t * 90) * (0 < drive < 1)
        pro.pose(t, st - V((.62, 0, .17)), yaw=-1.35, lean=.25 + .45 * drive, crouch=.75 * drive, harness=1, lh=h + V((0, 0, j)), rh=h + V((0, 0, -.05)))
        line('dr1', bz, bz + n * .2, .05, INK); line('dr2', bz + n * .18, bz + n * .62, .13, YEL); line('dr3', bz + n * .42, h + V((.06, 0, -.02)), .06, INK); put('dr4', 'cube', INK, h + V((.12, 0, -.05)), sc=(.12, .16, .28))
    # rain
    if 8.3 < t < 11.4:
        for i in range(14):
            q = ((t - 8.3) * .75 + i * .37) % 1.6; t0 = (t - 8.3) - q / .75 
            if t0 < -.35 or t > 11.1 and q < .3: continue
            y = -.95 + (i * .53 % 1) * 1.1; s = .75 - (i * .41 % 1) * .7
            if q < .45: p = cut(s, .3, y) + V((0, 0, 3.2 * (1 - q / .45))); sc = (.05, .05, .11)
            else: ds = (q - .45) * 4.6; p = cut(s - ds, .30, y); sc = (.12, .07, .05)
            put(f'dp{i}', 'ball', '#3f9df0', p, CR, sc, False)
    callout('l1', 'SHINGLES', cut(-2.6, .25, -1), -.1, .4, pop(t, 2.6, 5.7)); callout('l2', 'RAFTER', cut(-1.9, -.6, -1), .3, -.17, pop(t, 4.6)); callout('l3', 'FLASHING', F(-.6, .05, -1), -.45, .42, pop(t, 7.2, 11.4), BLU); callout('l4', 'BOLT', F(bs + .1, .9 - .5 * drive, -1), -.55, .3, pop(t, 12.3), RED)

def crew(t, ha=None, hb=None, cr=0, lean=0, ga=None, **k):
    pro.pose(t, roof(-3.5, 1.75), yaw=1.2, ground=roofz, harness=1, crouch=cr, lean=lean, rh=ha, lh=ga, **k); pal.pose(t + .4, roof(3.5, 1.75), yaw=-1.2, ground=roofz, harness=1, crouch=cr, lean=lean, lh=hb, **k)
    anchor(-3.3); anchor(3.3); rope(pro, -3.3); rope(pal, 3.3)
def roofcam(t, D, z=0): k = ss(t, 0, D); camera((mix(-.7, .7, k), -8.6 + z, 6.9), (0, 1.5, 4.0))

def s5(t, D):
    roofcam(t, D); windows(False); mounts()
    a = 1.25 * (1 - bounce(t, 3.3, 4.0)) + 3 * (1 - ss(t, 2.1, 2.9)); b = 1.25 * (1 - bounce(t, 2.5, 3.2)) + 3 * (1 - ss(t, 1.4, 2.1))
    if t > 1.4: rail(1, 0, b)
    if t > 2.1: rail(0, 0, a)
    j, d = (1, b) if t < 3.2 else (0, a); g = 1.2 < t < 4.1; dn = 1 - cl(d / 1.25)
    e = lambda s: roof(s * 2.9, RV[j], .2) + V((0, 0, d))
    crew(t, e(-1) if g else None, e(1) if g else None, .75 * dn if g else .75 * (1 - ss(t, 4.1, 4.5)) * (t > 4), .45 * dn if g else .45 * (1 - ss(t, 4.1, 4.5)) * (t > 4))
    s = pop(t, 4.6, 6.6)
    if s:
        p = roof(0, RV[0], .30); put('lvl', 'cube', YEL, p, RT, (1.5 * s, .09, .17 * s)); put('lvg', 'cube', '#c9f27b', p + V((0, -.05, .03)), RT, (.34 * s, .06, .13 * s)); put('lvb', 'ball', '#ffffff', p + V((.14 * math.sin(t * 9) * math.exp(-(t - 4.6) * 3), -.1, .06)), sc=(.055 * s, .03, .04 * s))
        callout('lv', 'LEVEL', p, .0, -.36, s)
        x, y = screen(p); tick('lvt', x + .21, y - .36, .06, pop(t, 5.3, 6.6))

def s6(t, D):
    if t < 5.75 or t > 9.95:
        roofcam(t, D); windows(False); mounts(); rail(0, 0); rail(1, 0); inverters(t, 3.3)
        w = t > 10; g = [roof(-2.9, RV[0] - .07, .2), roof(-2.9, RV[1] + .07, .2), roof(2.9, RV[1] + .07, .2), roof(2.9, RV[0] - .07, .2)]; e = None
        if w: e = path('gnd', [roof(-3.0, RV[0], .22), roof(-3.0, RV[1], .22), roof(2.95, RV[1] + .02, .22), roof(2.95, RV[0], .22), roof(2.95, .1, .06)], .035, '#2fd06f', ss(t, 10.1, 12.2)); callout('gl', 'GROUND WIRE', roof(0, RV[1], .22), 0, .34, pop(t, 10.4), GRN)
        crew(t, (.3, .35, -.2 + .05 * math.sin(t * 8)), None if w else (-.3, .35, -.2 - .05 * math.sin(t * 8)), .35, .3)
        callout('il', 'MICROINVERTERS', roof(PU[2], RV[1] - .16, .2), 0, -.42, pop(t, 4.5) if t < 6 else 0); return
    k = ss(t, 5.75, 10); camera((200 + mix(-.3, .3, k), -7.4, 2.4), (200, 0, 1.75)); z = 1.45
    put('d.f', 'cube', '#dfe5ec', (197.55, .1, 1.7), (1.35, 0, 0), (1.45, 2.2, .1)); put('d.c', 'cube', '#17386b', (197.55, .06, 1.7), (1.35, 0, 0), (1.34, 2.08, .1)); put('d.g', 'grid', '#7ea3d8', (197.55, 0, 1.71), (1.35, 0, 0), (1.34, 2.08, 1), False)
    line('d.w1', (198.2, 0, z), (199.6, 0, z), .05, INK); line('d.w2', (200.5, 0, z), (201.9, 0, z), .05, INK)
    put('d.m', 'cube', INK, (200, 0, z), sc=(1.1, .4, .8)); put('d.led', 'ball', '#4be07f', (200.35, -.2, z + .22), sc=.06)
    label('d.ml', 'MICROINVERTER', *screen((200, 0, z - .75)), .075)
    a = pop(t, 6.6); b = pop(t, 8.0); on = t > 8.8
    for i in range(6):
        q = ((t * .8 + i / 6) % 1); put(f'e{i}', 'ball', YEL, (mix(198.2, 199.5, q), -.02, z), sc=.095 * min(1, a + .001), shadow=False)
        put(f'f{i}', 'ball', ORG, (200.65 + i * .23 + .11 * math.sin(t * 13), -.02, z), sc=.095 * min(1, b + .001), shadow=False)
    if a: label('dc', 'DC', *screen((198.9, 0, z + 1.25)), .13, INK, YEL, a); path('dcl', [V((198.4, 0, z + .6)), V((199.4, 0, z + .6))], .035, YEL, ss(t, 6.6, 7.2), False)
    if b: label('ac', 'AC', *screen((201.15, 0, z + 1.25)), .13, '#ffffff', ORG, b); path('acl', [V((200.65 + i / 20, 0, z + .6 + .2 * math.sin(i / 20 * math.tau * 1.5))) for i in range(21)], .035, ORG, ss(t, 8.0, 8.7), False)
    line('lp', (202.05, .1, 0), (202.05, .1, 1.7), .05, WOOD); put('lpb', 'rod', WOOD, (202.05, .1, 0), sc=(.3, .3, .07)); put('lps1' if on else 'lps0', 'cone', '#ffe066' if on else '#9aa5b3', (202.05, .1, 1.65), sc=(.42, .42, .75))
    sam.pose(t, (202.95, -.1, abs(math.sin((t - 8.8) * 8)) * .12 if on else 0), yaw=-.35, lh=(-.35, 0, .55) if on else None, rh=(.35, 0, .55) if on else None)

def s7(t, D):
    windows(False); mounts(); rail(0, 0); rail(1, 0); inverters(9, 0)
    if 3.0 < t < 4.72:   # close-up: cable from the microinverter into the panel
        k = ss(t, 3, 4.7); camera((-1.75 + .2 * k, -4.6, 6.3), (-1.35, 1.6, 4.35)); u = PU[0] + 1.45; panel(0, u, PV, 1.1, .6)
        a = roof(PU[0] + .1, RV[1] - .27, .13); b = roof(u - .5, PV - .3, .98)
        path('cb', [a, a + V((.08, -.22, 0)), a + V((.4, -.4, .12)), b + V((-.14, -.2, -.12)), b + V((.03, -.08, 0))], .035, ORG, ss(t, 3.15, 4.05)); put('sock', 'cube', INK, b + V((.05, -.07, 0)), (ANG + .6, 0, 0), (.16, .16, .08))
        pro.pose(t, roof(.25, 1.75), yaw=-1.3, ground=roofz, harness=1, lh=(-.1, .5, .05), rh=(.1, .5, -.25)); anchor(1.3); rope(pro, 1.3)
        callout('mi', 'MICROINVERTER', roof(PU[0], RV[1] - .17, .15), -.1, -.42, pop(t, 3.1)); q = pop(t, 4.05)
        if q: x, y = screen(b); tick('plt', x - .16, y + .18, .085, q); label('pl', 'PLUGGED IN', x - .52, y + .18, .1, bg=ORG, sc=q)
        return
    roofcam(t, D); lay = bounce(t, 4.75, 5.15)
    if t > 1.4: panel(0, PU[0], PV, .23 + 1.15 * (1 - lay) + 3.5 * (1 - ss(t, 1.4, 2.3)), .55 * (1 - lay))
    for i in range(1, 5):
        t0 = 4.75 + i * .2
        if t > t0 - .25: panel(i, PU[i], PV, .23 + 2.6 * (1 - bounce(t, t0 - .25, t0 + .2)))
    for i in range(6):
        for j in range(2):
            s = pop(t, 5.95 + i * .07)
            if s: put(f'cl{i}{j}', 'cube', ORG, roof((i - 2.5) * 1.14, RV[j], .27 + .5 * (1 - min(1, s))), RT, (.12 * s, .16 * s, .07))
    callout('cll', 'CLAMPS', roof(.57, RV[0], .3), .1, -.38, pop(t, 6.1), ORG)
    up = t < 4.9; crew(t, (.3, .35, .3) if up and t > 1.4 else ((.25, .3, -.35) if t > 1.4 else None), None if t < 5.6 else (-.35, .1, .5), .1 + .4 * ss(t, 4.9, 5.4) * (1 - ss(t, 6.2, 6.6)), .15)

def wall(t, on, k=0): 
    put('w.lv', 'cube', GRN if on else RED, (300, .5, 1.97 if on else 1.79), sc=(.2, .16, .22)); put('w.ls', 'cube', '#8e9aa8', (300, .55, 1.88), sc=(.5, .05, .46))
def s8(t, D):
    k = ss(t, 5.6, 6.6); camera((300 + .25 * k, -7.2, 2.1), (300 + .25 * k, 1, 1.6)); wall(t, False)
    e = ss(t, 2.4, 4.8); p = path('cab', [V((299.2, .5, 4.6)), V((299.2, .5, 2.6)), V((299.2, .45, 1.6)), V((299.45, .45, 1.45)), V((299.76, .5, 1.45))], .05, ORG, e)
    work = 2.2 < t < 5.2; x = mix(297.0, 298.85, ss(t, -.3, 1.3)); wk = t < 1.2
    sparky.pose(t, (x, -.15, 0), yaw=math.pi / 2 if wk else (2.3 if t < 5.4 else .6), walk=t * 9 if wk else None, rh=None if t < 1.4 else None, lh=V(p) if work and p else ((-.2, .1, -.4) if t < 7.2 else (-.35, 0, .5)))
    q = pop(t, 5.0, 5.9)
    if q: put('spk', 'ball', YEL, (299.76, .4, 1.45), sc=.12 * q); label('con', 'CONNECTED', *screen((299.9, .4, 2.65)), .1, INK, YEL, q)
    if t > 5.5:
        x = mix(304.6, 301.35, ss(t, 5.5, 6.9)); wk = t < 6.8; insp.pose(t, (x, -.3, 0), yaw=-math.pi / 2 if wk else -2.4 if t < 7.4 else -.3, walk=t * 9 if wk else None, lh=(-.12, .3, -.1), rh=(.1, .32, 0) if not wk else None)
        c = insp.L; put('clip', 'cube', WOOD, c + V((.05, -.1, .1)), (1.3, 0, 0), (.32, .42, .03)); put('clipp', 'cube', '#ffffff', c + V((.05, -.13, .1)), (1.3, 0, 0), (.27, .35, .03))
    x, y = screen((300, .5, 1.3)); tick('ok', x, y, .17, pop(t, 7.1, 8.2))
    paper('pto', .0, -.12, pop(t, 8.16, d=.4) * 1.25, .04, 'PERMISSION\nTO OPERATE', 'GRANTED', (t - 9.0) / .15)

def s9(t, D):
    if t < 1.05:
        camera((300.2, -5.0, 2.1), (300.1, 1, 1.55)); on = t > .5; wall(t, on); sam.pose(t, (299.62, .12, 0), yaw=2.6, lh=V((299.95, .42, mix(1.75, 1.97, ss(t, .3, .5))))); return
    k = ss(t, 1.05, 3.4); m = ss(t, 3.4, 4.6); camera((mix(1.5, 0, k), mix(-16, -13.8, k) + 1.2 * m, 4.4 - .6 * m), (0, 1, 2.6 - .25 * m)); sun(t, 9.5, 8.6); windows(True); mounts(); rail(0, 0); rail(1, 0)
    for i in range(5): panel(i, PU[i], PV, .23)
    if t < 7.6:
        S = V((6.0, 10, 7.4))
        for i in range(15): q = (t * .55 + i / 15) % 1; put(f'ph{i}', 'ball', YEL, S.lerp(roof(PU[i * 2 % 5], PV, .3), q), sc=.1 * min(1, q * 6), shadow=False)
    d = lambda o: abs(math.sin(t * 6 + o)) * .22 if t < 3.4 else 0; arms = lambda o: dict(lh=(-.35, 0, .45 + .12 * math.sin(t * 12 + o)), rh=(.35, 0, .45 - .12 * math.sin(t * 12 + o))) if t < 3.4 else {}
    nope = 5.8 < t < 9.6; hire = t > 9.7
    a = arms(0) or (dict(lh=(-.42, .1, .1), rh=(.38, .15, .0), sad=nope) if t < 9.6 else dict(rh=(.36, .1, .2)))
    sam.pose(t, (0, -3, d(0)), tilt=.12 * math.sin(t * 9) if nope else 0, **a)
    if 3.4 < t < 9.6:   # Sam considers doing it alone
        put('hm1', 'rod', WOOD, sam.L + V((0, 0, -.12)), sc=(.035, .035, .5)); put('hm2', 'cube', '#5d6978', sam.L + V((0, 0, .42)), sc=(.36, .13, .14))
    w = hire and t < 10.4
    pro.pose(t, (mix(-2.2, -1.25, ss(t, 9.6, 10.3)), -3, d(1)), harness=1, yaw=1.2 if w else 0, walk=t * 9 if w else None, **(arms(1) or (dict(rh=(.42, .05, .02), lh=(-.35, 0, .5)) if t > 10.4 else {})))
    pal.pose(t, (mix(2.2, 1.3, ss(t, 9.6, 10.3)), -3, d(2)), harness=1, yaw=-1.2 if w else 0, walk=t * 9 if w else None, **(arms(2) or (dict(rh=(.35, 0, .5)) if t > 10.4 else {})))
    s = pop(t, 5.9, 9.6); label('diy', 'NOT A DIY GUIDE', 0, .8, .15, '#ffffff', RED, s); 
    if s: x, y = screen(sam.head); tick('no', x + .30, y + .27, .09, pop(t, 6.2, 9.6), ok=False)
    label('w1', 'FALLS KILL', -1.1, .52, .1, INK, YEL, pop(t, 7.64, 9.6)); label('w2', 'ELECTRICITY KILLS', 1.1, .52, .1, INK, YEL, pop(t, 8.16, 9.6))
    label('hire', 'HIRE A LICENSED PRO', 0, .8, .17, INK, YEL, pop(t, 10.0))
    if CREDIT: label('cr', 'Made with Blender  |  Voice: elevenlabs.io', 0, -.9, .06, '#ffffff', INK, pop(t, 11.6))

CREDIT = True
def s10(t, D):
    """Subscribe call to action (Hindi version)."""
    k = ss(t, -.3, 2.5); camera((mix(.8, 0, k), mix(-14.2, -13.2, k), 3.7), (0, 1, 2.35)); sun(t, 9.5, 8.6); windows(True); mounts(); rail(0, 0); rail(1, 0)
    for i in range(5): panel(i, PU[i], PV, .23)
    hop = lambda o: abs(math.sin(t * 6 + o)) * .2 if 5.8 < t < 8.2 else 0
    wave = lambda o: (.36, 0, .5 + .06 * math.sin(t * 9 + o))
    for i, (m, x) in enumerate(((sparky, -3.3), (pro, -1.65), (sam, 0), (pal, 1.65), (insp, 3.3))):
        a = dict(rh=wave(i)) if t < 4 else dict(lh=(-.34, 0, .55), rh=(.34, 0, .55))
        m.pose(t, (x, -3, hop(i)), harness=1 if m in (pro, pal) else 0, talk=m is sam and t < 7.3, **a)
    label('like', 'वीडियो पसंद आया?', 0, .66, .13, INK, YEL, pop(t, .1, 3.7))
    s = pop(t, 4.0)
    if s:
        hud('ch', ('card', 1.75, .36, .1), '#ffffff', 0, .72, s, layer=4); hud('chi', ('card', .27, .2, .06), RED, -.68, .72, s, layer=5); hud('cht', 'tri', '#ffffff', -.675, .72, .09 * s, layer=6)
        hudtext('chn', 'InfoCapsule4U', .16, .72, .2, INK, s, layer=5)
    press = 1 - .1 * ss(t, 6.55, 6.65) * (1 - ss(t, 6.7, 6.85)); s = pop(t, 5.6) * press * (1 + .025 * math.sin(t * 5) * (t > 7))
    if s: label('sub', 'सब्सक्राइब करें', 0, .29, .15, '#ffffff', RED, s, layer=4)
    if t > 6.7: tick('subt', .66, .29, .1, pop(t, 6.75), layer=7)
    c = ss(t, 5.9, 6.5)
    if 5.8 < t < 8.2: hud('cur0', 'arrow', '#ffffff', mix(1.5, .22, c), mix(-.5, .28, c), .2 * press, layer=12); hud('cur1', 'arrow', INK, mix(1.5, .22, c) - .012, mix(-.5, .28, c) + .02, .235 * press, layer=11)
    label('cr2', 'Made with Blender  |  Voice: elevenlabs.io', 0, -.92, .05, '#ffffff', INK, pop(t, 8.4))

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]
TITLES = [None, 'CHECK THE ROOF', 'SAFETY FIRST', 'THE MOUNTS', 'THE RAILS', 'THE WIRING', 'THE PANELS', 'THE HOOKUP', None]
# (scene number, narration time, sound)
SFX = [(1, 3.8, 'pop'), (1, 4.5, 'whoosh'), (1, 7.4, 'ding'), (2, 3.64, 'pop'), (2, 4.4, 'pop'), (2, 5.44, 'pop'), (2, 7.76, 'whoosh'), (2, 9.1, 'thud'),
       (3, 4.2, 'pop'), (3, 8.48, 'click'), (3, 9.55, 'pop'), (3, 10.5, 'click'), (4, 6.5, 'whoosh'), (4, 7.8, 'click'), (4, 12.3, 'thud'), (4, 12.7, 'drill'),
       (5, 3.0, 'thud'), (5, 3.8, 'thud'), (5, 5.3, 'ding'), (6, 6.6, 'pop'), (6, 8.0, 'pop'), (6, 8.8, 'ding'), (6, 10.1, 'whoosh'), (7, 4.1, 'click'),
       (8, 5.0, 'click'), (8, 7.1, 'ding'), (8, 9.1, 'thud'), (9, .5, 'click'), (9, 1.05, 'ding'), (9, 5.9, 'thud'), (9, 10.0, 'ding')]
SFX_CTA = [(10, .1, 'pop'), (10, 4.0, 'whoosh'), (10, 5.6, 'pop'), (10, 6.6, 'click'), (10, 6.75, 'ding')]
SFX += [(6, 3.3 + i * .32, 'pop') for i in range(5)] + [(7, 5.0 + i * .2, 'thud') for i in range(5)] + [(7, 5.95 + i * .07, 'click') for i in range(6)]
