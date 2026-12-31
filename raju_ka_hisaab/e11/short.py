# SPDX-License-Identifier: GPL-3.0-or-later
"""E11: how these stickman films are made, in five steps, told by the stickman. Captions and signs are Hinglish in Latin letters (LINES in voice.py)."""
import os
import raju as _rj, script, tall
from tall import *
memo.__defaults__ = (-9, 1e9, .70)
MOOD = {1: (.9, 1, .9, 1), 2: (.8, .7, .7, .5), 3: (.8, .6, .6, .5), 4: (.9, .8, .8, .7), 5: (.7, .5, .5, .4), 6: (.9, .8, .9, .8), 7: (.9, .6, .7, .7), 8: (.8, .8, .8, .7)}; LEADS = {1: .05}
P_ = script.extra(11).PAGES; MONO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'JetBrainsMono-Bold.ttf'); NIGHT = '#151b2b'; LILAC = '#7a5cc0'
A, Bb, Cc = Friend('fa', '#8a5cc0', ('moustache',)), Friend('fb', '#e0457b', ('bun', 'glasses')), Friend('fc', '#2f8f5b', ('cap',))

# ---------- captions in Latin letters, page by page as they stand in voice.py ----------
_pg = {}
def spoken(c, t, D):
    if id(c) not in _pg:
        L, o = [], 0
        for l in c.lines:
            k = o
            for a, b in P_[l['text']]: L.append((c.map[k], b)); k += len(a)
            o += len(l['text']) + 1
        _pg[id(c)] = L
    L = _pg[id(c)]
    for k, (u, p) in enumerate(L):
        e = L[k + 1][0] if k + 1 < len(L) else D + 1
        if u - .04 <= t < e - .04: tag(p, 0, -.60, .080, YEL if any(x in p for x in '!₹$') else WHT, INK, .86 + .14 * bounce_up(t + .04, u) if t < u + .5 else 1, 20, k=f'cap{k}')
tall.spoken = spoken

# ---------- Raju in pieces: PART(name) gives (size, shift) of every part of him ----------
PART = [None]; HEAD = ('head', 'hair', 'eye', 'gl', 'br', 'mo', 'mw', 'mf', 'gr'); LIMB = ('ua', 'fa', 'el', 'hd', 'so', 'th', 'sn', 'kn', 'ft', 'cs')
def _part(n):
    if PART[0] is None or not n.startswith('raju.'): return 1, V((0, 0, 0))
    s, d = PART[0](n[5:]); return s, V(d)
_p, _l, _v = _rj.put, _rj.line, _rj.veil
def _put(n, kind, col, loc, rot=(0, 0, 0), sc=1, shadow=True):
    s, d = _part(n)
    if s > .01: return _p(n, kind, col, V(loc) + d, rot, tuple(x * s for x in ((sc,) * 3 if isinstance(sc, (int, float)) else sc)), shadow)
def _line(n, a, b, r, col, shadow=True, fixed=False):
    s, d = _part(n)
    if s > .01: a, b = V(a) + d, V(b) + d; _l(n, a, a.lerp(b, min(1, s)), r * min(1, s), col, shadow, fixed)
def _veil(n, kind, col, loc, rot=(0, 0, 0), sc=1, a=.5): _v(n, kind, col, loc, rot, sc, a * min(1, _part(n)[0]))
_rj.put, _rj.line, _rj.veil = _put, _line, _veil

# ---------- things on the screen ----------
_title = tall.title
def title(s, t, t0=-9, t1=1e9, *a, **k):          # one title at a time: the old one is gone when the next one comes
    if t < t1: _title(s, t, t0, 1e9, *a, **k)
def mono(s, x, y, size, col=WHT, sc=1, al='l', layer=12, k=''):
    if sc <= .01: return 0
    n = nm('m', s, col, k); keep = R.SHAPED_FONT; R.SHAPED_FONT = MONO; w = text(n, s, col)[1] * size; R.SHAPED_FONT = keep; hudtext(n, s, x + {'l': w / 2, 'c': 0, 'r': -w / 2}[al], y, size, col, sc, 0, layer); return w
def typed(k, s, x, y, size, t, t0, col=WHT, bg=NIGHT, cps=24, code=True, layer=12):
    """A line that is being typed: the whole line stands there, a cover of the background colour moves away."""
    if t < t0: return
    w = mono(s, x, y, size, col, 1, 'l', layer, k) if code else width(s, size, col, k)
    if not code: T(s, x, y, size, col, 1, 'l', layer, k)
    u = cl((t - t0) * cps / len(s)); h = size * 1.25
    if u < 1: bar(f'cv{k}', x + w * u, y - h / 2, x + w + .02, y + h / 2, bg, layer + 2); bar(f'cu{k}', x + w * u, y - h * .42, x + w * u + .014, y + h * .42, YEL, layer + 3)
def win(k, url, t, t0, t1=1e9, y=.405, h=.55, bg=WHT):
    """A browser window."""
    s = pop(t, t0) if t < t1 else 0
    if s < .01: return 0
    card(k, 0, y, 1.06, h, bg, s, 3, .035); top = y + (h / 2 - .045) * s; card(k + 't', 0, top, 1.04, .075, LG, s, 5, .03, None)
    for i, c in enumerate((RED, YEL, GRN)): hud(f'{k}d{i}', 'ball', c, -.485 + .038 * i, top, .012 * s, 0, 7)
    card(k + 'u', .07, top, .84, .052, WHT, s, 7, .025, None); T(url, .07, top, fit(url, .042, .78, GREY), GREY, s, layer=9, k=k); return s
def btn(k, s, x, y, size, col, t, t0, press, sc=1): tag(s, x, y, size, WHT, col, pop(t, t0) * sc * (1 - .14 * ss(t, press - .06, press + .03) * (1 - ss(t, press + .08, press + .22))), 14, k=k)
def mouse(t, *S):
    """The pointer: (arrives and clicks at, x, y), ..."""
    S = [(S[0][0] - 1, .50, S[0][2] - .4)] + list(S)
    if not S[0][0] + .3 < t < S[-1][0] + .5: return
    for (a, x0, y0), (b, x1, y1) in zip(S, S[1:]):
        if t < b or b == S[-1][0]: u = ss(t, max(a + .12, b - .55), b - .04); x, y = mix(x0, x1, u), mix(y0, y1, u); q = 1 - .15 * max(0, 1 - abs(t - b) / .09); hud('mou', 'arrow', WHT, x, y, .10 * q, layer=28); hud('moub', 'arrow', INK, x - .006, y + .009, .116 * q, layer=27); break
    for b, x, y in S[1:]:
        u = (t - b) / .3
        if 0 < u < 1: [hud(f'mr{i}', 'ball', YEL, x + .10 * u * math.cos(i * PI / 4), y + .10 * u * math.sin(i * PI / 4), .012 * (1 - u), 0, 26) for i in range(8)]
def row(k, s, y, t, t0, ok=None, size=.066, x=-.44, col=INK):
    """A line of a card with a tick or a cross in front."""
    p = pop(t, t0)
    if p < .01: return
    if ok is not None: R.tick(f'tk{k}', x, y, .036, p, 12, ok)
    T(s, x + (.060 if ok is not None else -.03), y, fit(s, size, .86, col), col, p, 'l', 11, k)
def step(n, s, t, t1=1e9): title(f'STEP {n}: {s}', t, -.2, t1, WHT, BLU, .105)
def wave(t, y, n=26, w=.98, h=.10, col=GRN):
    """The real voice, as bars."""
    for i in range(n): a = .010 + h * raju.voice(t - .03 * abs(i - n / 2)) * (.45 + .55 * abs(math.sin(i * 1.7 + t * 5))); x = -w / 2 + w * (i + .5) / n; bar(f'wv{i}', x - w / n * .32, y - a, x + w / n * .32, y + a, col, 12)

def s1(c, D):       # he is code; the friends ask; five steps
    studio(0, '#ffd84d', '#e3b52b'); studio(200, '#bfe3dc', '#9ccabf'); studio(400, '#ffd9c7', '#e8b49b'); studio(600, '#cfe0ff', '#a9c1ea')
    code, dost, ask, plan, sub = c('मैं पूरा') - .06, c('दोस्त रोज़') - .06, c('भाई') - .06, c('आज पूरा') - .06, c('सब्सक्राइब') - .06; u = code + .35
    raju.play([(0, 0, X(x=0, y=-1.2, rh='up', lh='up', mouth='grin', brow=1, eye=1.2)), (.9, .25, X(rh='palm', lh='palm', mouth='o')), (code, .02, X(x=200, keep=True, rh='rest', lh='rest', mouth='smile', eye=1)), (u, .25, X(rh='up', brow=1)), (u + .45, .25, X(lh='up')), (u + .9, .25, X(rh='hip', lh='hip', mouth='grin', lean=.06)),
               (dost, .02, X(x=399.35, keep=True, lean=0, rh='hip', lh='hip', look=.4, gaze=(.7, 0), mouth='smile')), (ask + .3, .3, X(rh='chin', gaze=(.4, .5), brow=1)), (plan, .02, X(x=600, keep=True, look=0, rh='point', lh='hip', gaze=(.2, .8), mouth='grin')), (sub, .3, X(rh='up', lh='up', gaze=(0, 0), eye=1.2))])
    A.play([(0, 0, X(x=400.55, y=-1.2, look=-.4, gaze=(-.7, 0), lh='open', rh='hip', mouth='o')), (ask, .3, X(lh='present', brow=1, lean=.08))]); Cc.play([(0, 0, X(x=401.35, y=.1, look=-.5, gaze=(-.8, 0), lh='up', rh='rest', mouth='grin'))])
    def f(t):
        i = go(t, D, (-1, 0, 1.45, 5.2, 4.7), (code, 200, 1.78, 6.1, 5.8), (dost, 400, 1.60, 6.0, 5.5), (plan, 600, 1.80, 6.4, 6.1)); raju.pose(t)
        if i == 0:
            title('HAATH SE BANAYA?', t, -.3, .9, INK, WHT, .115); title('BILKUL NAHI!', t, .9, code, WHT, RED, .14); s = pop(t, -.3)
            line('pen', (-.80 + .1 * math.sin(t * 9), -.6, 2.35), (-.30 + .1 * math.sin(t * 9), -.6, 3.05), .07, '#f0812b'); put('pent', 'cone', '#f3d7b0', (-.80 + .1 * math.sin(t * 9), -.6, 2.35), V((0, 0, 1)).rotation_difference(V((-.5, 0, -.7))), (.07, .07, .16)); t > .9 and R.tick('pno', 0, .47, .17, pop(t, .9), 12, False)
        elif i == 1:
            card('cd', 0, .42, 1.04, .46, NIGHT, pop(t, code), 3, .04); title('MAIN CODE HOON!', t, code, dost, INK, YEL, .125)
            for j, (s, a, col) in enumerate((('raju.rh = "up"', u - .25, '#7dffb0'), ('raju.lh = "up"', u + .2, '#7dffb0'), ('raju.mouth = "grin"', u + .65, '#ffd36b'))): typed(f'c{j}', s, -.46, .55 - .125 * j, .068, t, a, col, cps=45)
        elif i == 2: A.pose(t); Cc.pose(t); title('DOST ROZ POOCHTE HAIN', t, dost, ask, INK, YEL, .09); s = pop(t, ask); s and (tag('Bhai, ye banate\nkaise ho?', 0, .52, .115, INK, WHT, s, 8), hud('qt', 'tri', WHT, .16, .335, .12 * s, -PI / 2, 7))
        else:
            title('5 STEP MEIN SEEKHO', t, plan, sub, INK, YEL, .10); title('SUBSCRIBE DABAO!', t, sub, 1e9, WHT, RED, .115)
            for j, s in enumerate(('GitHub', 'Claude Code', 'Stickman', 'Awaaz', 'Render')): p = pop(t, plan + .25 + .22 * j); y = .69 - .118 * j; p and (card(f'st{j}', 0, y, .78, .10, WHT, p, 4, .035), hud(f'sn{j}', 'ball', BLU, -.33, y, .040 * p, 0, 9), T(str(j + 1), -.33, y, .058, WHT, p, layer=30, k=f'n{j}'), T(s, -.25, y, .066, INK, p, 'l', 11, f's{j}'))
    return f, [(0, 'pop'), (.9, 'error'), (code, 'whoosh'), (u, 'ticks'), (dost, 'pop'), (ask, 'boing'), (plan, 'whoosh'), (plan + .3, 'card'), (sub, 'ding')]

def s2(c, D):       # an account, the fork, or a repository of one's own
    studio(0, '#d9e8fb', '#b9cde8'); studio(200, '#ffe3c2', '#e6c095'); studio(400, '#d4f0dc', '#afd8bb')
    acc, repo, fork, crt, mine, big, own = c('गिटहब') - .06, c('ब्लेंडर का') - .06, c('फ़ोर्क दबाओ') + .15, c('क्रिएट') - .06, c('अब ब्लेंडर') - .06, c('भारी') - .06, c('तो अपना') - .06; form = c('फिर क्रिएट') - .06; done = c('फ़ोर्क।') + .15
    raju.play([(0, 0, X(x=0, y=-1.2, rh='point', lh='hip', gaze=(.2, .8), mouth='grin', brow=.6)), (repo, .3, X(rh='hip', lh='point', gaze=(-.2, .8))), (fork, .25, X(lh='hip', rh='up', gaze=(.5, .8), mouth='o')), (mine, .3, X(rh='up', lh='up', gaze=(0, .4), mouth='grin', eye=1.2)),
               (big, .02, X(x=199.25, keep=True, eye=1, rh=(-.05, .46, .10), lh=(.05, .46, -.04), look=.8, gaze=(.6, 0), lean=.10, side=.18, worry=.9, mouth='wavy', shake=.6)), (own, .02, X(x=400, keep=True, look=0, lean=0, side=0, worry=0, shake=0, rh='hold', lh='hold', gaze=(0, .6), mouth='grin'))])
    def f(t):
        i = go(t, D, (-1, 0, 1.78, 6.2, 5.9), (big, 200, 1.75, 6.6, 6.2), (own, 400, 1.78, 6.2, 5.8)); raju.pose(t)
        if i == 0:
            step(1, 'GITHUB', t, mine); title('AAPKI COPY!', t, mine, big, WHT, GRN, .13)
            if win('wa', 'github.com', t, -.2, repo): T('GitHub', 0, .53, .13, INK, pop(t, 0), layer=10); btn('su', 'Sign up', 0, .32, .080, GRN, t, .15, acc + 1.0); mouse(t, (acc + 1.0, .02, .30))
            if win('wb', 'github.com/blender/blender', t, repo, form):
                T('blender / blender', -.46, .54, .062, BLU, 1, 'l', 10); T('Official mirror of Blender', -.46, .455, .044, GREY, 1, 'l', 10)
                for j, w in enumerate((.50, .38, .46)): bar(f'fo{j}', -.46, .36 - .075 * j, -.41, .39 - .075 * j, YEL, 9); bar(f'fr{j}', -.38, .366 - .075 * j, -.38 + w, .384 - .075 * j, '#cfd7e2', 9)
                btn('fk', 'Fork', .37, .54, .062, INK, t, repo + .2, fork); mouse(t, (fork, .38, .52))
            if win('wc', 'github.com/blender/blender/fork', t, form, mine): T('Create a new fork', -.46, .54, .066, INK, 1, 'l', 10); card('ow', -.19, .425, .54, .085, LG, 1, 8, .02, None); T('aap / blender', -.43, .425, .052, INK, 1, 'l', 11); R.tick('mb', -.43, .325, .040, 1, 11, True); T('Copy the main branch only', -.38, .325, .044, GREY, 1, 'l', 11); btn('cf', 'Create fork', .22, .235, .066, GRN, t, form, done); mouse(t, (done, .24, .215))
            if win('wd', 'github.com/aap/blender', t, mine, big): T('aap / blender', 0, .49, .10, BLU, pulse(t, mine + .2), layer=10); T('forked from blender/blender', 0, .365, .050, GREY, 1, layer=10); tag('Public', 0, .26, .045, GREY, LG, 1, 10)
            burst(t, mine, YEL, 0, .4)
        elif i == 1:
            w = .02 * math.sin(t * 23); q = Quaternion((0, 1, 0), -.10 + w); put('bx', 'cube', '#c58b55', (200.42, -1.25, 1.02), q, (1.35, 1.0, 1.35)); put('bt', 'cube', '#e9c48f', (200.42, -1.262, 1.02), q, (.20, 1.0, 1.36), False); text3('bn', 'BLENDER', INK, (200.42, -1.80, 1.02), q @ SOUTH, .24); title('BHAARI LAGE?', t, big, 1e9, INK, YEL, .13)
        else:
            title('APNA KHAALI REPO', t, own, 1e9, WHT, GRN, .105); p = bounce_up(t, own); b = (raju.L + raju.R) / 2 + V((0, -.06, .0)); put('sb', 'cube', '#c58b55', b, (0, 0, 0), .34 * p + .001); text3('sn', 'repo', INK, b + V((0, -.185, 0)), SOUTH, .10)
            if win('we', 'github.com/new', t, own): T('New repository', -.46, .54, .066, INK, 1, 'l', 10); card('ow2', -.10, .42, .72, .085, LG, 1, 8, .02, None); typed('rn', 'mera-stickman', -.43, .42, .052, t, own + .25, INK, LG, 30, layer=11); btn('cr', 'Create repository', .10, .27, .062, GRN, t, own, D - .55); mouse(t, (D - .55, .20, .25)); memo('Fork zaroori nahi hai', t, own + .2, 1e9, .72)
    return f, [(0, 'whoosh'), (acc + 1.0, 'click'), (repo, 'pop'), (fork, 'click'), (form, 'card'), (done, 'click'), (mine, 'tada'), (big, 'thud'), (own, 'pop'), (D - .55, 'click')]

def s3(c, D):       # Claude Code, and what it costs
    studio(0, '#eadff7', '#cdbbe3'); studio(200, '#e23d3d', '#b32a2a'); studio(400, '#fdf0d5', '#e9d3a6'); op, conn, sach, no, pro, usd = c('क्लॉड') - .06, c('गिटहब जोड़') + .2, c('सच सुनो') - .06, c('नहीं मिलता') - .06, c('प्रो प्लान') - .06, c('महीने के') - .06
    raju.play([(0, 0, X(x=0, y=-1.2, rh='point', lh='hip', gaze=(.2, .8), mouth='grin')), (conn, .3, X(rh='fist', lh='fist', brow=1)), (sach, .02, X(x=200, keep=True, rh='palm', lh='hip', gaze=(0, 0), brow=0, mouth='flat', lean=.08)), (no, .25, X(rh='cheek', lh='cheek', worry=.8, mouth='o', eye=1.3)), (pro, .02, X(x=400, keep=True, worry=0, lean=0, eye=1, rh='chin', lh='hip', gaze=(.2, .8), mouth='flat')), (usd, .3, X(rh='open', lh='open', shrug=.5, mouth='wavy'))])
    def f(t):
        i = go(t, D, (-1, 0, 1.78, 6.2, 5.9), (sach, 200, 1.78, 6.0, 5.4), (pro, 400, 1.78, 6.2, 5.9)); raju.pose(t)
        if i == 0:
            step(2, 'CLAUDE CODE', t)
            if win('wa', 'claude.ai/code', t, -.1): T('Claude Code', 0, .54, .10, '#c9643f', 1, layer=10); btn('cg', 'Connect GitHub' if t < conn else 'GitHub connected', 0, .39, .070, INK if t < conn else GRN, t, .2, conn); s = pop(t, conn + .15); s and T('Repo:  aap / blender', 0, .255, .056, GREY, s, layer=10); mouse(t, (conn, .10, .37))
        elif i == 1:
            title('SACH SUNO!', t, sach, no, INK, YEL, .14); title('FREE MEIN NAHI!', t, no, 1e9, INK, YEL, .125); card('pf', 0, .42, .86, .44, WHT, pop(t, sach), 3, .04); T('FREE PLAN', 0, .55, .10, INK, pop(t, sach), layer=10); T('Claude Code', -.10, .38, .080, GREY, pop(t, sach + .2), layer=10); R.tick('xf', .27, .38, .058, pop(t, no) * pulse(t, no, .3), 12, False)
        else:
            title('PRO PLAN CHAHIYE', t, pro, usd, WHT, BLU, .105); title('$20 HAR MAHINE', t, usd, 1e9, WHT, RED, .12); card('pp', 0, .42, .86, .44, WHT, pop(t, pro), 3, .04); T('PRO PLAN', 0, .55, .10, BLU, pop(t, pro), layer=10); T('Claude Code', -.12, .43, .072, GREY, pop(t, pro + .15), layer=10); R.tick('xp', .24, .43, .045, pop(t, pro + .3), 12, True); T('$20 / mahina', 0, .295, .105, RED, pop(t, usd) * pulse(t, usd, .15), layer=10); memo('claude.com/pricing, Dec 2026 • saal bhar ka lo to $17', t, usd, 1e9, .715)
    return f, [(0, 'whoosh'), (op, 'pop'), (conn, 'click'), (conn + .1, 'ding'), (sach, 'thud'), (no, 'error'), (pro, 'card'), (usd, 'cash')]

def s4(c, D):       # one sentence, and he is put together before our eyes
    studio(0, '#d4f0dc', '#afd8bb'); studio(200, '#cfe0ff', '#a9c1ea'); say_, head_, hair, limb, here, walk, wav, learn, py = c('ब्लेंडर से') - .06, c('गोल') - .08, c('काले') - .08, c('पतले') - .08, c('और लो') - .06, c('अब बोलो') - .06, c('हाथ हिलाओ') - .06, c('आपको') - .06, c('पाइथन') - .06
    W = [(wav + .16 * k, .16, X(rh='up' if k % 2 == 0 else (.62, .10, .34))) for k in range(8)]
    raju.play([(0, 0, X(x=0, y=-1.2, rh='rest', lh='rest', mouth='flat')), (limb + .3, .3, X(gaze=(.5, -.5), mouth='o')), (here, .3, X(rh='up', lh='up', mouth='grin', eye=1.2, brow=1, gaze=(0, 0))), (walk - .25, .2, X(rh='rest', lh='rest', eye=1)), (walk + .30, .62, X(x=-.55)), (walk + .95, max(.5, wav - walk - 1.0), X(x=.15)), *W, (learn, .02, X(x=200, keep=True, rh='palm', lh='palm', mouth='smile', gaze=(0, 0))), (py, .3, X(rh='point', lh='hip', gaze=(.2, .8), mouth='grin'))])
    def part(t):
        def g(n):
            if n.startswith(('ua', 'fa', 'el', 'hd', 'so')): return bounce_up(t, limb), (0, 0, 0)
            if n.startswith(('th', 'sn', 'kn', 'ft', 'cs')): return bounce_up(t, limb + .35), (0, 0, 0)
            if n.startswith('hair'): return min(1, bounce_up(t, hair)), (0, 0, drop(t, hair, 1.2, .3))
            if n.startswith(HEAD): return 1 if t > head_ else 0, (0, 0, drop(t, head_, 2.2, .35))
            return bounce_up(t, limb - .1), (0, 0, 0)
        return g
    def f(t):
        i = go(t, D, (-1, 0, 1.78, 6.2, 5.9), (learn, 200, 1.80, 6.3, 6.0)); PART[0] = part(t) if t < here else None; raju.pose(t); PART[0] = None
        if i == 0:
            step(3, 'BAS BOLO!', t, here); title('MAIN HAAZIR!', t, here, walk, INK, YEL, .135); title('AB CHALO!', t, walk, wav, WHT, BLU, .14); title('HAATH HILAO!', t, wav, learn, WHT, GRN, .13); q = walk - .1
            if t < q and win('wa', 'claude.ai/code', t, .1, q, .405, .52, NIGHT):
                for j, (s, a) in enumerate((('Blender se stickman banao.', say_), ('Gol safed sir,', head_ - .1), ('kaale baal,', hair - .1), ('patle haath-pair.', limb - .1))): typed(f'p{j}', s, -.47, .535 - .092 * j, .051, t, a, WHT, NIGHT, 26)
            if t < head_: T('?', 0, -.12 + .02 * math.sin(t * 5), .42, '#7fb291', pop(t, 0), layer=2)
            if t >= q and win('wb', 'claude.ai/code', t, q, 1e9, .42, .34, NIGHT): typed('q0', 'Ab ise chalao.', -.47, .43, .068, t, walk, WHT, NIGHT, 26); typed('q1', 'Haath hilao.', -.47, .32, .068, t, wav - .1, WHT, NIGHT, 26)
            confetti('cf', (0, .2, 1.4), t, here, 40, 2.0)
        else:
            title('BLENDER SEEKHNA NAHI', t, learn, py, INK, YEL, .092); title('CODE CLAUDE LIKHTA HAI', t, py, 1e9, WHT, GRN, .088); card('cd', 0, .42, 1.06, .46, NIGHT, pop(t, learn), 3, .04)
            for j, (s, a, col) in enumerate((('pip install bpy', learn + .2, '#ffd36b'), ('import bpy', py - .2, '#7dffb0'), ('bpy.ops.mesh.\\', py + .15, '#7dffb0'), ('  primitive_uv_sphere_add()', py + .55, '#7dffb0'))): typed(f'c{j}', s, -.48, .56 - .092 * j, .050, t, a, col, cps=36)
            memo('Blender ka Python version: Python 3.13 chahiye', t, py, 1e9, .715)
    return f, [(0, 'whoosh'), (say_, 'ticks'), (head_ + .35, 'boing'), (hair + .3, 'pop'), (limb, 'pop'), (limb + .35, 'pop'), (here, 'tada'), (walk, 'ticks'), (wav, 'ding'), (learn, 'whoosh'), (py, 'ticks')]

def mic(n, x, y, z=1.42): static(n + 's', 'rod', '#5b6678', (x, y, 0), sc=(.025, .025, z - .1)); static(n + 'f', 'rod', INK, (x, y, 0), sc=(.22, .22, .05)); static(n + 'h', 'ball', '#93a0ae', (x, y, z + .05), sc=(.105, .105, .14)); static(n + 'b', 'rod', INK, (x, y, z - .16), sc=(.06, .06, .16))
def s5(c, D):       # three voices, and what each one really allows
    studio(0, '#d4f0ea', '#aed6cc'); studio(200, '#e23d3d', '#b32a2a'); studio(400, '#d9e8fb', '#b9cde8'); sar, this, free, com, ele, no, kok, pc = c('मैं सर्वम') - .06, c('यही आवाज़') - .06, c('सौ रुपये') - .06, c('और कमाई') - .06, c('इलेवन') - .06, c('मना है') - .08, c('एकदम') - .06, c('अपने कंप्यूटर') - .06; mic('mc', .52, -1.5)
    raju.play([(0, 0, X(x=-.12, y=-1.2, rh='open', lh='hip', look=.35, gaze=(.5, 0), mouth='grin')), (this, .3, X(rh='present', lh='fist', brow=1)), (free, .3, X(lh='up', rh='open', gaze=(0, .7), look=0)), (com, .3, X(lh='hip', rh='fist', mouth='grin')), (ele, .02, X(x=200, keep=True, rh='chin', lh='hip', look=0, gaze=(0, .8), mouth='flat')), (no, .22, X(rh='palm', lh='palm', worry=.6, eye=1.3, mouth='o', gaze=(0, 0))), (kok, .02, X(x=400, keep=True, worry=0, eye=1, rh='open', lh='open', mouth='grin')), (pc, .3, X(rh='point', lh='hip', gaze=(.2, .8)))])
    def f(t):
        i = go(t, D, (-1, 0, 1.78, 6.2, 5.8), (ele, 200, 1.78, 6.0, 5.5), (kok, 400, 1.78, 6.2, 5.9)); raju.pose(t)
        if i == 0:
            step(4, 'AWAAZ', t, free); title('₹100 FREE CREDIT', t, free, com, INK, YEL, .11); title('KAMAI BHI OK!', t, com, 1e9, WHT, GRN, .125); card('sa', 0, .42, 1.02, .48, WHT, pop(t, -.2), 3, .04); T('Sarvam AI', 0, .58, .11, ORG, pop(t, sar - .2), layer=10)
            if t < free: wave(t, .37, h=.085)
            else: row('a', '₹100 credit free (signup par)', .45, t, free, True, .060); row('b', 'Kamai wale video: allowed', .355, t, com, True, .060); row('c', '= kareeb 20 aise Shorts ki awaaz', .26, t, com + .5, None, .050, col=GREY)
            memo('Dec 2026 ke niyam • docs.sarvam.ai', t, free, 1e9, .715)
        elif i == 1:
            title('ELEVENLABS FREE?', t, ele, no, INK, WHT, .105); title('KAMAI MANA HAI!', t, no, 1e9, INK, YEL, .12); card('el', 0, .42, 1.02, .46, WHT, pop(t, ele), 3, .04); T('ElevenLabs Free', 0, .56, .092, INK, pop(t, ele), layer=10); row('a', '10,000 credits har mahine', .44, t, ele + .25, True, .060); row('b', 'Kamai wale video', .345, t, no, False, .066, col=RED); row('c', 'ElevenLabs ka naam dena zaroori', .255, t, no + .35, None, .048, col=GREY); memo('Dec 2026 ke niyam • elevenlabs.io/docs', t, ele, 1e9, .715)
        else: title('EKDUM FREE: KOKORO', t, kok, 1e9, WHT, GRN, .098); card('ko', 0, .42, 1.02, .46, WHT, pop(t, kok), 3, .04); T('Kokoro TTS', 0, .56, .10, GRN, pop(t, kok), layer=10); row('a', 'Open source, 4 Hindi voices', .44, t, kok + .3, True, .060); row('b', 'Apne computer par chalta hai', .345, t, pc, True, .060); row('c', 'Hindi quality: average', .255, t, pc + .5, None, .052, col=GREY); memo('Apache 2.0 • huggingface.co/hexgrad/Kokoro-82M', t, kok, 1e9, .715)
    return f, [(0, 'whoosh'), (sar, 'pop'), (free, 'coin'), (com, 'ding'), (ele, 'whoosh'), (no, 'error'), (kok, 'tada'), (pc, 'ding')]

def s6(c, D):       # voice, lips, captions, a tall picture
    studio(0, '#e6e4fa', '#c9c6e6'); studio(200, '#ffd45e', '#e0a92f'); lips, cap, ren, done = c('आवाज़ से') - .06, c('कैप्शन') - .06, c('और वर्टिकल') - .06, c('बस') - .06
    raju.play([(0, 0, X(x=0, y=-1.2, rh='open', lh='hip', gaze=(0, 0), mouth='smile')), (lips, .3, X(rh='cheek', lh='hip', mouth='o', brow=.8)), (cap, .3, X(rh='down', lh='down', mouth='grin')), (ren, .02, X(x=200, keep=True, rh='present', lh='present')), (done, .25, X(rh='up', lh='up', mouth='grin', eye=1.25, brow=1))])
    def f(t):
        i = go(t, D, (-1, 0, 1.70, 5.6, 5.0), (ren, 200, 1.42, 6.3, 5.9)); raju.pose(t)
        if i == 0:
            step(5, 'JODO + RENDER', t); card('tl', 0, .42, 1.06, .50, NIGHT, pop(t, -.2), 3, .04); x = mix(-.24, .49, cl(t / ren))
            for j, (s, a, col) in enumerate((('Awaaz', 0, GRN), ('Honth', lips, YEL), ('Caption', cap, '#5db7f5'))):
                y = .57 - .15 * j; T(s, -.49, y, .054, WHT, pop(t, a), 'l', 12, f'l{j}')
                if t > a:
                    for q in range(24):
                        v = raju.voice(ren * (q + .5) / 24); x0 = -.24 + .73 * q / 24
                        if (q + .5) / 24 > cl((t - a) / .5) and j: continue
                        if j == 0: bar(f'a{q}', x0, y - .012 - .045 * v, x0 + .020, y + .012 + .045 * v, col, 8)
                        elif j == 1: hud(f'h{q}', 'ball', col, x0 + .010, y, (.011, .006 + .022 * v, .01), 0, 8)
                        elif q % 6 == 0: card(f'k{q}', x0 + .080, y, .165, .070, col, 1, 8, .02, None)
            bar('ph', x, .19, x + .008, .645, RED, 16); hud('pt', 'tri', RED, x + .004, .645, .045, -PI / 2, 17)
        else:
            title('VERTICAL VIDEO', t, ren, done, WHT, BLU, .115); title('SHORT TAIYAAR!', t, done, 1e9, WHT, GRN, .13); s = bounce_up(t, ren); hx, y0, y1 = .43, -.46, .66 
            if s > .02:
                for k, (a, b_, u, v) in enumerate(((-hx - .035, y0, -hx, y1), (hx, y0, hx + .035, y1), (-hx - .035, y1, hx + .035, y1 + .045), (-hx - .035, y0 - .045, hx + .035, y0))): bar(f'fr{k}', a * s, b_ * s, u * s, v * s, INK, 10)
                p = cl((t - ren) / max(.1, D - ren - .4)); bar('pg0', -.40, -.435, .40, -.420, '#ffffff', 11); bar('pg1', -.40, -.435, -.40 + .80 * p, -.420, RED, 13)
                for k in range(3 * (t > ren + .4)): hud(f'ic{k}', 'ball', WHT, .36, .02 - .115 * k, .032, 0, 11); hud(f'id{k}', 'ball', (RED, BLU, GRN)[k], .36, .02 - .115 * k, .018, 0, 13)
                tag('1080 x 1920', 0, .56, .062, WHT, INK, pop(t, ren + .3), 12)
            confetti('cf', (200, .2, 1.4), t, done, 50, 2.0)
    return f, [(0, 'whoosh'), (lips, 'pop'), (cap, 'pop'), (ren, 'card'), (done, 'tada')]

def s7(c, D):       # the bitter truth: broken first tries, and keys in a public place
    studio(0, '#ffb454', '#dd8f2f'); studio(200, '#e23d3d', '#b32a2a'); bad, look, tell, again, key, pub, all_ = c('पहली बार') - .06, c('फ्रेम') - .06, c('गलती') - .06, c('फिर से') - .06, c('और अपनी') - .06, c('ये फ़ोर्क') - .06, c('सब देख') - .06; fix = [again + .15, again + .5, again + .85]
    raju.play([(0, 0, X(x=0, y=-1.2, rh='palm', lh='hip', mouth='flat', lean=.06)), (bad, .15, X(rh=(-.45, .05, .62), lh=(-.60, -.3, .30), lean=.25, side=-.5, twist=.5)), (fix[2] - .1, .3, X(rh='up', lh='up', lean=0, side=0, twist=0, mouth='grin', brow=1)), (key, .02, X(x=200, keep=True, rh='palm', lh='palm', mouth='o', brow=0, worry=.5)), (pub, .3, X(rh='cheek', lh='cheek', worry=1, eye=1.45))])
    for w, x, y in ((A, 198.90, .3), (Bb, 201.10, .3)): w.play([(0, 0, X(x=x + (-1.7 if x < 200 else 1.7), y=y)), (pub, .8, X(x=x)), (all_ + .1, .3, X(rh='point', look=.4 if x < 200 else -.4, gaze=(.5, .8) if x < 200 else (-.5, .8), mouth='grin', eye=1.4))])
    def part(t):
        def g(n):
            if n.startswith(HEAD):
                off = 1 - ss(t, fix[0], fix[0] + .25); d = V((.42 + .06 * math.sin(t * 3), 0, .30 + .08 * math.sin(t * 4))) * off * ss(t, bad, bad + .2)
                return (0 if n.startswith(('eye', 'gl', 'br', 'mo', 'gr', 'mf')) and bad + .1 < t < fix[1] else 1), d
            return 1, (0, 0, 0)
        return g
    def f(t):
        i = go(t, D, (-1, 0, 1.72, 5.8, 5.5), (key, 200, 1.78, 6.4, 6.0)); PART[0] = part(t) if i == 0 else None; raju.pose(t); PART[0] = None
        if i == 0:
            title('KADWA SACH!', t, -.2, bad, WHT, RED, .14); title('PEHLA TRY', t, bad, look, WHT, RED, .14); title('GALTI BATAO', t, look, again, INK, YEL, .125); title('PHIR SE. PHIR SE.', t, again, 1e9, WHT, GRN, .11); burst(t, bad, RED, 0, -.1)
            if t > bad: card('bg', 0, .45, .90, .40, WHT, pop(t, bad + .25), 3, .04)
            for j, (s, a) in enumerate((('Sir ud gaya', bad + .45), ('Chehra gayab', look + .3), ('Haath ulte', tell + .2))): t > a and row(f'g{j}', s, .565 - .115 * j, t, a, t > fix[j], .072, -.36, GRN if t > fix[j] else INK)
        else:
            [w.pose(t) for w in (A, Bb)]; title('API KEY? KABHI NAHI!', t, key, pub, INK, YEL, .098); title('FORK = PUBLIC!', t, pub, 1e9, INK, YEL, .13)
            if win('wk', 'github.com/aap/blender', t, key): T('key.txt', -.46, .54, .058, GREY, 1, 'l', 10); tag('Public', .38, .54, .050, WHT, RED if t > pub else GREY, pulse(t, pub, .4) if t > pub else 1, 10); card('kk', 0, .38, .98, .15, NIGHT, 1, 8, .03, None); mono('API_KEY = "sk_9f..."', -.45, .38, .056, '#ffd36b', 1); s = pop(t, key + .9); s and R.tick('nk', .37, .38, .085, s, 18, False); T('Environment secret mein rakho', 0, .25, .052, GRN, pop(t, key + 1.5), layer=10)
    return f, [(0, 'thud'), (bad, 'boing'), (bad + .45, 'error'), (look, 'paper'), (fix[0], 'pop'), (fix[1], 'pop'), (fix[2], 'tada'), (key, 'whoosh'), (key + .9, 'error'), (pub, 'thud'), (all_, 'sad')]

def s8(c, D):       # everything to copy is in the comment; which character will it be?
    studio(0, '#d9e8fb', '#b9cde8'); studio(200, '#ffd45e', '#e0a92f'); who, wr = c('आप कौन') - .06, c('कमेंट में लिखो') - .06
    raju.play([(0, 0, X(x=0, y=-1.2, rh='point', lh='hip', gaze=(.2, .8), mouth='grin')), (who, .02, X(x=200, y=-1.3, keep=True, rh='open', lh='open', gaze=(0, 0), brow=1)), (wr, .3, X(rh='point', lh='hip', lean=.08, mouth='grin'))])
    for w, x, y, k in ((A, 199.15, -.3, 0), (Bb, 200.85, -.3, .12)): w.play([(0, 0, X(x=x, y=y, crouch=1.3, mouth='grin')), (who + .1 + k, .3, X(crouch=0, rh='up', lh='hip')), (wr + k, .3, X(lh='up', brow=1))])
    def f(t):
        i = go(t, D, (-1, 0, 1.78, 6.2, 5.9), (who, 200, 1.70, 6.8, 6.3)); raju.pose(t)
        if i == 0:
            title('SAB COMMENT MEIN HAI', t, -.2, 1e9, INK, YEL, .092); card('pc', 0, .42, 1.04, .46, WHT, pop(t, -.1), 3, .04); hud('av', 'ball', RED, -.43, .56, .040, 0, 9); T('InfoCapsule4U', -.36, .565, .062, INK, 1, 'l', 10); tag('Pinned', .37, .565, .040, GREY, LG, 1, 9)
            for j, (s, a) in enumerate((('1. Poora prompt', .35), ('2. pip install bpy', .75), ('3. Saare links', 1.15))): T(s, -.45, .455 - .09 * j, .062, BLU if j else INK, pop(t, a), 'l', 10, f'p{j}')
        else: [w.pose(t) for w in (A, Bb)]; title('KAUNSA CHARACTER?', t, who, wr, WHT, LILAC, .10); title('COMMENT KARO!', t, wr, 1e9, WHT, RED, .125); s = pop(t, who + .3); s and tag('Robot? Auto wala? Dadi?', 0, .56, .075, INK, WHT, s * (1 + .03 * math.sin(t * 7)), 8)
    return f, [(0, 'paper'), (.35, 'ticks'), (who, 'whoosh'), (who + .2, 'boing'), (wr, 'ding')]
SCENES = [s1, s2, s3, s4, s5, s6, s7, s8]

def endcard(c, D):
    plaza(0); k, n, inf = c('सब्सक्राइब'), c('अगला वीडियो'), c('तो इन्फ़ो') - .1; tap = k + .4; y = .45
    raju.play([(0, 0, X(x=0, y=-1.2, rh='up', lh='up', mouth='grin', brow=1)), (inf, .3, X(rh='point', lh='hip', gaze=(0, .8), nod=-.1)), (tap, .3, X(rh='up', lh='up', eye=1.15, gaze=(0, 0), nod=0)), (n, .35, X(rh='fist', lh='hip', brow=1.2, lean=.08))])
    def f(t):
        go(t, D, (-1, 0, 1.75, 5.9, 5.5)); raju.pose(t); title('MAZAA AAYA?', t, -.05, n); title('AGLA AUR BHI TAGDA!', t, n, k='n'); s = pop(t, inf)
        if s: card('ch', .02, y, .98, .20, PAPER, s, 10, .06); card('ci', -.37, y, .165, .115, RED, s, 12, .035, None); hud('tr', 'tri', WHT, -.367, y, .058 * s, 0, 14); T('InfoCapsule4U', .085, y, .090, INK, s, layer=13); d = t > tap + .06; tag('SUBSCRIBED' if d else 'SUBSCRIBE', 0, y - .235, .098, WHT, GREY if d else RED, pop(t, inf + .12) * (1 if d else 1 + .05 * abs(math.sin(t * 6))), 12); mouse(t, (tap, .20, y - .28))
        confetti('cf', (0, .2, 1.4), t, tap + .06, 50, 2.0); tag('Awaaz: Sarvam AI (AI se bani awaaz)', 0, .70, .038, WHT, INK, pop(t, .2), 6)
    return f, [(.0, 'pop'), (inf, 'whoosh'), (tap, 'click'), (tap + .1, 'tada')]
tall.endcard = endcard
