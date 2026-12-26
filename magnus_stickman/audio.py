# SPDX-License-Identifier: GPL-3.0-or-later
"""python audio.py TIMING.json OUT.wav   - voices plus synthesised sound effects, no music"""
import json, os, subprocess, sys, wave
import numpy as np
SR = 48000; HERE = os.path.dirname(os.path.abspath(__file__)); T = json.load(open(sys.argv[1])); N = int(T['len'] * SR)
rng = np.random.default_rng(5); voice, fx = np.zeros(N + SR * 4), np.zeros(N + SR * 4)
tt = lambda d: np.arange(int(d * SR)) / SR
def add(buf, t, x): i = int(t * SR); buf[i:i + len(x)] += x[:len(buf) - i]
def smooth(x, k): return np.convolve(x, np.ones(k) / k, 'same')
rms = lambda x: np.sqrt(np.mean(x[np.abs(x) > .01] ** 2))
for i, t in enumerate(T['voice']):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f"{HERE}/{T['files'][i] if 'files' in T else f'voice/v{i + 1}.mp3'}", '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(float); add(voice, t, x / rms(x) * .12)      # three speakers, one level
def sfx(k):
    if k == 'pop': t = tt(.12); return np.sin(2 * np.pi * (380 * t + 2600 * t * t)) * np.exp(-t * 32) * .16
    if k == 'whoosh': t = tt(.45); return smooth(rng.normal(size=len(t)), 14) * np.sin(np.pi * t / .45) ** 2 * .14
    if k == 'buzz': t = tt(.38); return np.sign(np.sin(2 * np.pi * 130 * t)) * np.minimum(1, (.38 - t) * 30) * .05
    if k == 'tap': t = tt(.09); return (np.sin(2 * np.pi * 1500 * t) + .6 * np.sin(2 * np.pi * 2350 * t)) * np.exp(-t * 60) * .10
    if k in ('thud', 'stamp'): t = tt(.35); return np.sin(2 * np.pi * (110 * t - 80 * t * t)) * np.exp(-t * 14) * .34 + smooth(rng.normal(size=len(t)), 24) * np.exp(-t * 45) * .3
    if k == 'ding': t = tt(1.2); return sum(np.sin(2 * np.pi * f * t) * a for f, a in ((1318.5, .25), (1975.5, .18), (2637, .08))) * np.exp(-t * 4.5) * .25
    if k == 'crickets':
        t = tt(2.05); chirp = ((t % .62) < .30) * np.clip(np.sin(2 * np.pi * 21 * t), 0, 1); return np.sin(2 * np.pi * 4300 * t) * smooth(chirp, 200) * .045
for t, k in T['sfx']: add(fx, t, sfx(k))
mix = np.tanh((voice + fx)[:N] * 1.4); mix[-SR // 4:] *= np.linspace(1, 0, SR // 4)
with wave.open(sys.argv[2], 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix / np.abs(mix).max() * .9 * 32767).astype('<i2').tobytes())
