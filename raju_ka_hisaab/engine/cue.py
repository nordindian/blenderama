# SPDX-License-Identifier: GPL-3.0-or-later
"""When is a word spoken? c('चौबीस') gives the second at which the phrase starts, c.end('चौबीस') the second at which it ends.
Every recorded line has a known start and end. Inside it, commas and full stops are matched with the real pauses of the recording; between two pauses time follows the letters."""
import json, re, subprocess
import numpy as np
from config import *
import script
HOP = 200
def level(f):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '12000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32); n = 12000 // HOP; x = x[:len(x) // n * n].reshape(-1, n); return np.sqrt((x ** 2).mean(1))
STOP = ',।?!' + '.' * (LNG == 'te'); X = script.extra(EP)
def weight(s):
    if LNG == 'te': return sum(.35 if c in ' ' else 0 if c in ',.?!\u200c' else .45 if '\u0c3e' <= c <= '\u0c56' or '\u0c00' <= c <= '\u0c04' else 1 for c in s) + 1e-6
    return sum(.35 if c in ' ' else .45 if '\u093c' <= c <= '\u094d' or c in 'ंँः' else 0 if c in ',।?!' else 1 for c in s) + 1e-6
class Cue:
    def __init__(s, i, ep=EP):
        s.scene = i + 1; d = json.load(open(f'{VOICE_DIR}/timing.json'))['scenes'][i]; s.lines = d['lines']; s.stop = d['end']; e = level(f'{VOICE_DIR}/s{i + 1}.mp3'); s.text = ''; s.map = []
        for l in s.lines:
            a, b = l['start'], l['end']; q = [x for x in re.split(f'(?<=[{STOP}])\\s*', l['text']) if x]; w = np.array([weight(x) for x in q]); quiet = e[int(a * HOP):int(b * HOP)] < .012; gaps = []; k = 0
            while k < len(quiet):
                m = k
                while m < len(quiet) and quiet[m]: m += 1
                if m - k >= .09 * HOP: gaps.append((a + k / HOP, a + m / HOP))
                k = max(m, k + 1)
            T = [a]; silent = sum(y - x for x, y in gaps); rate = max(.01, (b - a - silent * .8)) / w.sum(); spans = []; at = a
            for j, x in enumerate(q):               # the end of part j: the pause nearest to where the letters put it
                want = at + w[j] * rate; g = min((g for g in gaps if g[0] > at + .12 and abs(g[0] - want) < .7), key=lambda g: abs(g[0] - want) - .6 * (g[1] - g[0]), default=None) if j < len(q) - 1 else (b, b)
                g = g or (want, want); spans.append((x, at, g[0])); at = g[1]
            for x, u, v in spans:
                t = weight(x); c = 0
                for ch in x + ' ': s.map.append(u + (v - u) * min(1, c / t)); s.text += ch; c += weight(ch) - 1e-6
        s.map.append(s.stop)
    def _find(s, p, n):
        if LNG == 'te': import telugu; p = telugu.cue(X, s.scene, p)
        k = -1
        for _ in range(n + 1):
            k = s.text.find(p, k + 1); assert k >= 0, f'not spoken: {p}'
        return k
    def __call__(s, p, n=0): return s.map[s._find(p, n)]
    def end(s, p, n=0):
        if LNG == 'te': import telugu; p = telugu.cue(X, s.scene, p)
        return s.map[s._find(p, n) + len(p)]
    def words(s, i): return s.lines[i]['start'], s.lines[i]['end'], s.lines[i]['text']
