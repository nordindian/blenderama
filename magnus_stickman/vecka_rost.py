# SPDX-License-Identifier: GPL-3.0-or-later
"""python vecka_rost.py DIR   - cuts the whole-week recordings DIR/<voice>.mp3 into lines voice_vecka/<day><part>.mp3 with word times in voice_vecka/words.json.
DIR/<voice>.json holds the word times from ElevenLabs; if they are missing they are found from the pauses (align)."""
import json, os, re, subprocess, sys
import numpy as np
from vecka_manus import RÖST, VOICE_ID, lines
SR = 24000; HERE = os.path.dirname(os.path.abspath(__file__)); OUT = f'{HERE}/voice_vecka'
def load(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
def env(x):
    h = SR // 100; n = len(x) // h; e = np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)); return 20 * np.log10(e + 1e-6)
def runs(quiet):
    d = np.flatnonzero(np.diff(np.r_[0, quiet.astype(int), 0])); return [(a / 100, b / 100) for a, b in zip(d[::2], d[1::2])]
def size(w): return .06 + .062 * len(re.sub(r'\W', '', w)) + (.9 if w.strip('.') == 'SCB' else 0) * .7
def align(x, L):
    """Sentences are matched to the stretches between pauses, words are spread inside a sentence and moved to the pauses near them."""
    e = env(x); quiet = e < np.percentile(e, 95) - 32; q = runs(quiet); T = len(e) / 100
    q = [(a, b) for a, b in q if b - a >= .06]
    if q[0][0] > .02: q = [(0, .0)] + q
    if q[-1][1] < T - .02: q += [(T, T)]
    S = [];                                                       # (line, words, last of its line)
    for k, t in L:
        s = [y.split() for y in re.findall(r'[^.!?:]+[.!?:]', t)]; S += [(k, w, i == len(s) - 1) for i, w in enumerate(s)]
    est = np.array([sum(map(size, w)) for _, w, _ in S]); est *= (T - sum(b - a for a, b in q if b - a > .18)) / est.sum()
    n, m = len(S), len(q); C = np.full((n + 1, m), 1e9); P = np.zeros((n + 1, m), int); C[0, 0] = 0
    for i in range(1, n + 1):
        for j in range(i, m):
            gap = q[j][1] - q[j][0]; want = .30 if i < n and S[i - 1][2] else .15; pen = 0 if j == m - 1 else 6 * max(0, want - gap) - .6 * min(gap, .6)
            for p in range(max(i - 1, j - 25), j):
                if C[i - 1, p] < 1e8:
                    d = q[j][0] - q[p][1]; c = C[i - 1, p] + (d - est[i - 1]) ** 2 / (.12 * est[i - 1] + .03) + pen
                    if c < C[i, j]: C[i, j], P[i, j] = c, p
    j = m - 1; at = []
    for i in range(n, 0, -1): p = P[i, j]; at.append((q[p][1], q[j][0])); j = p
    out = {}
    for (k, w, _), (a, b) in zip(S, at[::-1]):
        z = np.array([size(y) for y in w]); z *= (b - a) / z.sum(); c = a + np.r_[0, np.cumsum(z)]; inner = [(u + v) / 2 for u, v in q if u > a + .05 and v < b - .05]
        for i in range(1, len(w)):
            if inner: u = min(inner, key=lambda u: abs(u - c[i])); c[i] = u if abs(u - c[i]) < .14 else c[i]
        out.setdefault(k, []).extend([y, round(float(c[i]), 3), round(float(c[i + 1]), 3)] for i, y in enumerate(w))
    return out
def given(W, L):
    out = {}; i = 0
    for k, t in L:
        w = t.split(); assert [y[0] for y in W[i:i + len(w)]] == w, (k, w, W[i:i + len(w)]); out[k] = W[i:i + len(w)]; i += len(w)
    return out
if __name__ == '__main__':
    J = json.load(open(f'{OUT}/words.json')) if os.path.exists(f'{OUT}/words.json') else {}
    for v in VOICE_ID:
        f = f'{sys.argv[1]}/{v}.mp3'
        if not os.path.exists(f): print('NOT RECORDED:', v); continue
        x = load(f); W = json.load(open(f[:-3] + 'json'))['words']; L = lines(v); A = align(x, L); on = {k: A[k][0][1] for k in A}
        if W:
            G = given(W, L); d = np.array([a[1] - g[1] for k in G for a, g in zip(A[k], G[k])]); s = np.array([A[k][0][1] - G[k][0][1] for k in G]); print(v, 'pause method against the given times: words median', round(float(np.median(abs(d))), 3), 'max', round(float(abs(d).max()), 2), '| line starts max', round(float(abs(s).max()), 2)); A = G
        ks = [k for k, _ in L]; e = env(x)
        for i, k in enumerate(ks):
            w = A[k]; a = max(0, min(w[0][1], on[k]) - .06, (A[ks[i - 1]][-1][2] + .02) if i else 0); b = min(len(x) / SR, w[-1][2] + .22, A[ks[i + 1]][0][1] - .03 if i + 1 < len(ks) else 1e9)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-to', str(b), '-i', f, '-af', f'afade=t=in:d=0.015,afade=t=out:st={b - a - .05:.3f}:d=0.05', '-b:a', '160k', f'{OUT}/{k}.mp3'], check=True)
            J[k] = dict(voice=v, dur=round(b - a, 3), words=[[y, round(p - a, 3), round(r - a, 3)] for y, p, r in w])
        print(v, len(ks), 'lines', {k: J[k]['dur'] for k in ks})
    # three lines every film shares, cut out of the earlier film "svaghet"
    V = json.load(open(f'{HERE}/voice_svaghet/words.json'))
    for k, src, i, j in (('sa', '07_steg', 0, 4), ('var', '10_magnus', -3, None), ('folj', '11_folj', 0, 8)):
        w = V[src]['words'][i:j]; a = max(0, w[0][1] - .05); b = w[-1][2] + .10
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-to', str(b), '-i', f'{HERE}/voice_svaghet/{src}.mp3', '-af', f'afade=t=out:st={b - a - .05:.3f}:d=0.05', '-b:a', '160k', f'{OUT}/{k}.mp3'], check=True); J[k] = dict(voice=V[src]['voice'], dur=round(b - a, 3), words=[[y, round(p - a, 3), round(r - a, 3)] for y, p, r in w]); print(k, [y[0] for y in w])
    json.dump(J, open(f'{OUT}/words.json', 'w'), ensure_ascii=False, indent=0)
