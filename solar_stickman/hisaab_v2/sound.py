# SPDX-License-Identifier: GPL-3.0-or-later
"""python sound.py BUILD_DIR OUT.wav   - narration + original music + sound effects, all made here from numbers (no samples, nothing licensed).
Both audience-test versions use this one mix. Music: tanpura-like drone, plucked strings, soft bass and hand drum in raga Bhupali (Sa Re Ga Pa Dha)."""
import json, math, os, re, subprocess, sys
import numpy as np
from config import *
SR = 48000; rng = np.random.default_rng(7); TAU = 2 * math.pi
t_ = lambda d: np.arange(int(d * SR)) / SR
def env(d, a=.004, k=6.): t = t_(d); return np.minimum(1, t / a) * np.exp(-k * t / d) * np.minimum(1, (d - t) / .01)
def band(x, lo, hi):                            # keep only the frequencies between lo and hi, with soft edges
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR) + 1e-9; return np.fft.irfft(F / np.sqrt(1 + (lo / f) ** 6) / np.sqrt(1 + (f / hi) ** 6), len(x))
def noise(d, lo=200, hi=8000): x = band(rng.standard_normal(int(d * SR)), lo, hi); return x / (np.abs(x).max() + 1e-9)
def tone(f, d, k=6., parts=((1, 1),), a=.004): t = t_(d); return sum(g * np.sin(TAU * f * m * t) for m, g in parts) * env(d, a, k)
def glide(f0, f1, d, k=3., a=.01, p=1.): u = np.linspace(0, 1, int(d * SR)) ** p; return np.sin(TAU * np.cumsum(f0 * (f1 / f0) ** u) / SR) * env(d, a, k)
def seq(*xs):                                   # (start, sound, gain) -> one sound
    out = np.zeros(int(max(s + len(x) / SR for s, x, *_ in xs) * SR) + 1)
    for s, x, *g in xs: i = int(s * SR); out[i:i + len(x)] += x * (g[0] if g else 1)
    return out
BELL = ((1, 1), (2.01, .45), (2.99, .2), (4.2, .1)); click = lambda f=2600, d=.03: noise(d, f * .6, f * 1.6) * env(d, .001, 7)
coin = lambda f=2350: tone(f, .5, 7, ((1, 1), (1.51, .7), (2.62, .4))) * .6
swish = lambda d, lo, hi: noise(d, lo, hi) * np.sin(np.linspace(0, math.pi, int(d * SR))) ** 2
SFX = dict(                                     # name: (loudness, sound)
    paper=(.30, lambda: seq(*[(s, noise(.09, 1800, 9000) * env(.09, .01, 4), g) for s, g in ((0, .7), (.07, 1), (.17, .6), (.24, .8), (.33, .35))])),
    boing=(.26, lambda: (lambda t: np.sin(TAU * np.cumsum(190 * (1 + .5 * np.exp(-3 * t) * np.sin(TAU * 9 * t))) / SR))(t_(.7)) * env(.7, .005, 4)),
    whoosh=(.26, lambda: swish(.42, 300, 3200)), slip=(.28, lambda: seq((0, glide(500, 1500, .24, 1.5), .8), (.26, glide(1300, 260, .5, 2), .8))),
    thud=(.42, lambda: seq((0, glide(130, 48, .28, 5, .002), 1), (0, noise(.08, 100, 900) * env(.08, .001, 6), .5))),
    pop=(.22, lambda: glide(360, 920, .085, 3, .003)), rise=(.22, lambda: seq((0, glide(180, 620, .38, 1.2), .8), (.36, glide(500, 300, .12, 3), .6))),
    calc=(.20, lambda: seq((0, click(2400), 1), (.09, click(2700), .9), (.17, click(2300), .9), (.29, tone(1320, .12, 4), .5))),
    cash=(.24, lambda: seq((0, click(1800, .05), 1), (.07, tone(1975, .7, 6, BELL), .5), (.13, tone(2637, .7, 6, BELL), .5))),
    ding=(.20, lambda: seq((0, tone(1047, .8, 6, BELL), .7), (.10, tone(1568, .9, 6, BELL), .7))),
    switch=(.34, lambda: seq((0, click(1500, .025), 1), (.035, click(900, .03), .8))), click=(.30, lambda: seq((0, click(2200, .02), 1), (.06, click(1500, .02), .7))),
    ticks=(.18, lambda: seq(*[(i * .25, click(3200 if i % 2 else 2500, .02), 1) for i in range(6)])),
    meter=(.18, lambda: seq((0, tone(880, .09, 2), .5), (.12, tone(1175, .14, 3), .5), (0, np.sin(TAU * 100 * t_(.5)) * env(.5, .05, 2), .35))),
    meterrun=(.15, lambda: seq(*[(i * .085, click(2100, .018), .5 + .5 * (i % 4 == 0)) for i in range(13)])),
    ac=(.16, lambda: seq((0, tone(1760, .10, 2), .6), (.12, noise(1.6, 150, 1300) * np.sin(np.linspace(0, math.pi, int(1.6 * SR))), .7))),
    card=(.13, lambda: noise(.07, 1500, 7000) * env(.07, .004, 5)), steps=(.20, lambda: seq(*[(i * .27, noise(.06, 120, 1100) * env(.06, .002, 6), 1 if i % 2 else .8) for i in range(4)])),
    tape=(.20, lambda: seq((0, noise(.55, 2200, 7000) * (np.sin(TAU * 38 * t_(.55)) > 0) * np.linspace(.3, 1, int(.55 * SR)), .7), (.56, click(1600, .04), 1))),
    sparkle=(.14, lambda: seq(*[(i * .055, tone(f, .45, 6, BELL), .6) for i, f in enumerate((1568, 1760, 2093, 2637, 3136))])),
    sad=(.22, lambda: seq(*[(i * .24, tone(f, .34 if i < 2 else .8, 2.5, ((1, 1), (2, .4), (3, .25)), .03), .6) for i, f in enumerate((392, 349, 294))])),
    coin=(.16, lambda: seq((0, coin(), 1), (.07, coin(2790), .8))), stamp=(.40, lambda: seq((0, glide(160, 60, .2, 5, .002), 1), (0, noise(.05, 300, 2500) * env(.05, .001, 5), .7))),
    night=(.09, lambda: seq(*[(i * .42 + j * .035, tone(4300, .03, 2, a=.008), .7) for i in range(4) for j in range(4)])), slide=(.16, lambda: glide(420, 640, .4, .8, .04)),
    stop=(.30, lambda: seq((0, noise(.32, 500, 4200) * np.sin(TAU * np.cumsum(np.linspace(14, 3, int(.32 * SR))) / SR) * np.linspace(1, .2, int(.32 * SR)), .9))),
    idea=(.24, lambda: seq(*[(i * .075, tone(f, .9, 5, BELL), .6) for i, f in enumerate((784, 988, 1175, 1568))])),
    tada=(.24, lambda: seq(*[(s, tone(f, d, 3, ((1, 1), (2, .5), (3, .3), (4, .15)), .015), .35) for s, d, fs in ((0, .16, (523, 659, 784)), (.17, .9, (659, 784, 1047))) for f in fs])),
    wash=(.15, lambda: np.concatenate([swish(.75, 900, 5200) * g for g in (1, .8, 1, .7)])), pen=(.17, lambda: swish(.5, 2400, 7600)))

SA = 146.83; RAGA = (0, 2, 4, 7, 9)             # D, and the steps of Bhupali
deg = lambda n: SA * 2 ** ((RAGA[n % 5] + 12 * (n // 5)) / 12)
def pluck(f, d=1.3, bright=.5):                 # Karplus-Strong string
    n = max(2, int(SR / f)); b = band(np.tile(rng.uniform(-1, 1, n), 3), 60, 1500 + 5000 * bright)[n:2 * n]; out = np.empty(int(d * SR)); k = .996 if f < 300 else .993
    for i in range(0, len(out), n): out[i:i + n] = b[:len(out) - i]; b = k * .5 * (b + np.roll(b, 1))
    return out / (np.abs(out).max() + 1e-9) * np.minimum(1, (d - t_(d)) / .05)
def drum(kind): return seq((0, glide(210, 92, .30, 5, .002), 1), (0, noise(.03, 300, 2000) * env(.03, .001, 6), .2)) if kind == 'ge' else seq((0, tone(415, .16, 7, ((1, 1), (1.6, .5), (2.7, .25)), .001), .7))
# mood of each scene: (drone, strings, bass, drum); numbers carry less music
MOOD = {1: (.7, .7, .5, .5), 2: (.8, 1, .8, .7), 3: (.8, 1, .8, .8), 4: (.9, .8, .7, .6), 5: (.9, .7, .6, .4), 6: (.9, .8, .7, .5), 7: (.9, .35, .35, 0), 8: (.9, .3, .3, 0), 9: (.9, .7, .6, .35), 10: (.9, .45, .4, .2),
        11: (.9, .35, .4, .15), 12: (.9, .4, .35, .2), 13: (.9, .30, .3, 0), 14: (.9, .45, .35, .1), 15: (.9, .9, .8, .7), 16: (.9, 1, .9, .9)}
if SHORT: MOOD = {1: (.7, .7, .5, .5), 2: (.8, 1, .8, .7), 3: (.9, .7, .6, .5), 4: (.9, .7, .6, .5), 5: (.9, .4, .4, .1), 6: (.9, 1, .9, .9)}
def music(total, starts):
    beat = 60 / 92; out = np.zeros(int((total + 4) * SR)); scene = lambda s: int(np.searchsorted(starts, s, 'right')); cache = {}
    def add(s, key, make, g):
        if g <= 0 or s >= total: return
        x = cache.get(key); x = cache.setdefault(key, make()) if x is None else x; i = int(s * SR); out[i:i + len(x)] += (x * g)[:len(out) - i]
    phrases = ((5, None, 7, 6, 5, None, 3, None), (5, 7, 8, None, 7, 6, 5, None), (10, None, 8, 7, 8, None, 7, 5), (6, 5, 3, None, 5, None, None, None), (7, 8, 10, None, 8, 7, 5, None), (5, None, 3, 2, 3, None, 5, None)); order = (0, 1, 2, 3, 0, 4, 5, 3); bass = (0, 0, 3, 0, 4, 2, 3, 0)
    for bar in range(int(total / (4 * beat)) + 1):
        s0 = bar * 4 * beat; m = MOOD[min(len(MOOD), max(1, scene(s0)))]
        for j, n in enumerate((3, 5, 5, 0)): add(s0 + j * beat, ('d', n), lambda n=n: pluck(deg(n) / 2 if n else SA / 2, 3.2, .12), .30 * m[0])
        for j, n in enumerate(phrases[order[bar % 8]]):
            if n is not None: add(s0 + j * beat / 2 + (.012 if j % 2 else 0), ('p', n), lambda n=n: pluck(deg(n), 1.4, .55), (.34 if j % 4 == 0 else .25) * m[1])
        for j in (0, 2.5): add(s0 + j * beat, ('b', bass[bar % 8]), lambda n=bass[bar % 8]: tone(deg(n) / 2, 1.0, 4, ((1, 1), (2, .25)), .01), .34 * m[2])
        for j, kd in ((0, 'ge'), (1, 'na'), (1.5, 'na'), (2, 'ge'), (3, 'na'), (3.5, 'ge')): add(s0 + j * beat, kd, lambda kd=kd: drum(kd), (.42 if kd == 'ge' else .20) * m[3])
    return band(out[:int(round(total * SR))], 60, 7000)
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
def smooth(x, up, down):                        # level follower at 200 Hz: up/down = seconds to rise and fall
    y = np.empty(len(x)); v = 0.
    for i, a in enumerate(x): v += (a - v) * (1 - math.exp(-1 / (200 * (up if a > v else down)))); y[i] = v
    return y
def measure(p):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr.split('Summary:')[-1]
    return float(re.search(r'I:\s+(\S+) LUFS', e)[1]), float(re.search(r'Peak:\s+(\S+) dBFS', e)[1])
def write(p, x): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', p], input=x.astype(np.float32).tobytes(), check=True)
def mix_all(build, out, only=None):
    J = [json.load(open(f'{build}/s{i:02d}.json')) for i in (only or range(1, len(MOOD) + 1))]; starts = np.cumsum([0] + [j['frames'] / j['fps'] for j in J]); total = starts[-1]; n = int(round(total * SR)); vo = np.zeros(n); fx = np.zeros((n, 2))
    for j, s in zip(J, starts):
        v = band(load(f"{VOICE_DIR}/s{j['scene']}.mp3"), 75, 16000); i = int((s + j['lead']) * SR); v = v[:n - i]; vo[i:i + len(v)] += v
        for k, (at, kind) in enumerate(j['sfx']):
            g, make = SFX[kind]; x = make(); x = x / (np.abs(x).max() + 1e-9) * g; i = max(0, int((s + j['lead'] + at) * SR)); x = x[:n - i]; pan = .5 + .18 * math.sin(k * 2.4)
            if len(x): fx[i:i + len(x)] += np.outer(x, (math.sqrt(1 - pan), math.sqrt(pan))) * 1.2
    hop = SR // 200; e = np.sqrt(np.add.reduceat(vo ** 2, np.arange(0, n, hop)) / hop); talk = smooth(np.minimum(1, e / .02), .03, .45); lift = np.interp(np.arange(n), np.arange(len(talk)) * hop, talk)
    gate = smooth(e, .01, .15); lv = np.interp(np.arange(n), np.arange(len(gate)) * hop, gate); ref = np.percentile(gate, 80); vo *= np.minimum(1.25, np.maximum(.7, (ref / np.maximum(lv, ref * .25)) ** .35)); vo *= .16 / np.sqrt(np.mean(vo[lift > .6] ** 2))
    mu = music(total, starts[:-1] if not only else np.array([0])); mu *= .16 / np.sqrt(np.mean(mu ** 2)); duck = 10 ** ((-17 - 6 * lift) / 20)      # 17 dB under the voice in gaps, 23 dB while someone speaks
    calc = np.ones(n); num = {3, 4} if SHORT else {7, 8, 10, 11, 12, 13}
    for j, s in zip(J, starts): calc[int(s * SR):int((s + j['frames'] / j['fps']) * SR)] = .66 if j['scene'] in num else 1
    if not only and not SHORT: a = int(starts[11] * SR); calc[a - int(.1 * SR):a + int(1.45 * SR)] = 0                # silence: 'wait...'
    calc = np.convolve(calc, np.ones(4801) / 4801, 'same') if n > 4801 else calc; fade = np.minimum(1, np.minimum(np.arange(n) / (.4 * SR), (n - np.arange(n)) / (2.5 * SR))); mu *= duck * calc * fade
    room = np.roll(mu, 331) * .25; x = np.stack([mu + room, mu - room], 1) + fx * (1 - .35 * lift)[:, None] + vo[:, None]; tmp = out + '.tmp.wav'; write(tmp, x); I, _ = measure(tmp); g = LUFS - I
    for _ in range(4):                          # loudness, then a limiter that also sees the peaks between samples
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', f'volume={g:.2f}dB,aresample=192000,alimiter=limit={10 ** ((PEAK - .6) / 20):.4f}:attack=3:release=60:level=false,aresample={SR}', '-c:a', 'pcm_s24le', out], check=True); I, pk = measure(out)
        if abs(I - LUFS) < .15: break
        g += LUFS - I
    os.remove(tmp); print(f'{out}: {total:.1f} s, {I:.1f} LUFS, true peak {pk:.1f} dBTP'); return I, pk
if __name__ == '__main__': mix_all(sys.argv[1], sys.argv[2])
