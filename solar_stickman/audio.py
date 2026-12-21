# SPDX-License-Identifier: GPL-3.0-or-later
"""python audio.py TIMING.json OUT.wav [--no-music]   - voice-over + synthesised music and effects (numpy, ffmpeg)"""
import json, os, subprocess, sys, wave
import numpy as np
SR = 48000; HERE = os.path.dirname(os.path.abspath(__file__)); T = json.load(open(sys.argv[1])); N = int(T['frames'] / T['fps'] * SR)
rng = np.random.default_rng(3); voice, fx, mus = (np.zeros(N + SR * 4) for _ in range(3))
def add(buf, t, x, g=1): i = int(t * SR); x = x[:len(buf) - i]; buf[i:i + len(x)] += x * g
def tt(d): return np.arange(int(d * SR)) / SR
def smooth(x, k):   # centred moving average
    c = np.concatenate(([0.0], np.cumsum(np.pad(x, (k // 2, k - 1 - k // 2))))); return (c[k:] - c[:-k]) / k

for i, t in enumerate(T['starts']):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{HERE}/{T['voice']}/s{i + 1}.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    add(voice, t, np.frombuffer(raw, np.float32))

def sfx(k, d=1.95):
    if k == 'pop': t = tt(.12); return np.sin(2 * np.pi * (380 * t + 2600 * t * t)) * np.exp(-t * 32) * .5
    if k == 'click': t = tt(.05); return rng.normal(size=len(t)) * np.exp(-t * 130) * .35 + np.sin(2 * np.pi * 1900 * t) * np.exp(-t * 110) * .3
    if k == 'thud': t = tt(.3); return np.sin(2 * np.pi * (95 * t - 70 * t * t)) * np.exp(-t * 15) * .9 + smooth(rng.normal(size=len(t)), 24) * np.exp(-t * 45) * .8
    if k == 'whoosh': t = tt(.55); return smooth(rng.normal(size=len(t)), 14) * np.sin(np.pi * t / .55) ** 2 * .7
    if k == 'ding': t = tt(1.2); return sum(np.sin(2 * np.pi * f * t) * a for f, a in ((1318.5, .25), (1975.5, .18), (2637, .08))) * np.exp(-t * 4.5)
    if k == 'drill':
        t = tt(d); f = 105 + 45 * np.minimum(1, t * 5); p = np.cumsum(f) / SR
        return smooth(((p * 2) % 2 - 1) * .3 + rng.normal(size=len(t)) * .12, 6) * np.minimum(1, t * 20) * np.minimum(1, (d - t) * 12) * (.8 + .2 * np.sin(2 * np.pi * 24 * t))
for t, k, d in T['sfx']: add(fx, t, sfx(k, d), .32 if k != 'drill' else .28)

def pluck(f, d=1.3, bright=.5):   # Karplus-Strong string
    p = int(SR / f); x = smooth(rng.uniform(-1, 1, p), 1 + int(4 * (1 - bright))); out = []
    for _ in range(int(d * SR / p) + 1): out.append(x); x = .996 * (.5 * x + .5 * np.roll(x, 1))
    y = np.concatenate(out)[:int(d * SR)]; return y * np.minimum(1, np.arange(len(y))[::-1] / 2000)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
CH = [(60, 64, 67, 72), (55, 62, 67, 71), (57, 64, 69, 72), (53, 60, 65, 69)]; beat = 60 / 104; PAT = (0, 2, 1, 3, 2, 1, 3, 2)
cache = {}; t = 0; b = 0; end = N / SR - 2.2
while t < end:
    c = CH[(b // 8) % 4]; k = b % 8; n = c[PAT[k]] + (12 if (b // 32) % 2 and k in (3, 6) else 0)
    for m, g, br in [(n, .5, .5)] + ([(c[0] - 12, .7, .1)] if k in (0, 4) else []):
        if m not in cache: cache[m] = pluck(hz(m), 1.3, br)
        add(mus, t, cache[m], g * (1 if k % 2 == 0 else .75))
    t += beat / 2; b += 1
for m in (48, 60, 64, 67, 72): add(mus, end, pluck(hz(m), 2.2), .5)

env = smooth(np.abs(voice), int(.25 * SR)); duck = 1 - .5 * np.clip(env / .03, 0, 1)
rms = lambda x: np.sqrt(np.mean(x[np.abs(x) > 1e-3] ** 2))
mix = voice / rms(voice) * .12 + fx * .55 + mus / rms(mus) * (0 if '--no-music' in sys.argv else .030) * smooth(duck, int(.2 * SR))
mix = mix[:N]; mix[-SR // 2:] *= np.linspace(1, 0, SR // 2); mix = np.tanh(mix * 1.1)
with wave.open(sys.argv[2], 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix / np.abs(mix).max() * .9 * 32767).astype('<i2').tobytes())
