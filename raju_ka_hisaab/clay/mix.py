# SPDX-License-Identifier: GPL-3.0-or-later
"""python mix.py OUT.wav  - gibberish voice, effects and a small original tune, all but the voice made from numbers."""
import os, sys, subprocess, math, re
HERE = os.path.dirname(os.path.abspath(__file__)); exec(open(f'{HERE}/../../solar_stickman/hisaab_v2/sound.py').read().split('# mood of each scene')[0].replace('from config import *', ''))
src = open(f'{HERE}/skit.py').read(); VOICE = eval(re.search(r'VOICE = (dict\(.*?\));', src)[1] if False else re.search(r'VOICE = (dict\([^)]*\))', src)[1]); END = 46.3; N = int(END * SR); vo, fx, mu = np.zeros(N), np.zeros(N), np.zeros(N)
def load(f, af='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', af, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
def put(b, t, x, g=1.): i = int(t * SR); x = np.asarray(x)[:max(0, len(b) - i)]; b[i:i + len(x)] += x * g
norm = lambda x: x / (np.sqrt(np.mean(x[np.abs(x) > .02 * np.abs(x).max()] ** 2)) + 1e-9)
for n, t in VOICE.items():
    p = dict(outro=1, coo=1.75).get(n, 1.10); f = f'{HERE}/voice/{n}.wav' if n != 'outro' else f'{HERE}/../e02/voice_short/s8.mp3'; x = norm(load(f, f'aresample=48000,asetrate={48000 * p},aresample=48000,atempo={1 / p}' if p != 1 else 'anull')); x = band(x, 90, 1300 if n in ('stuck', 'bill') else 14000); put(vo, t, norm(x), .16 * dict(yell=1.25, coo=.6, stuck=.7, bill=.75).get(n, 1))
X = lambda n: SFX[n][1](); u = lambda x: x / (np.abs(x).max() + 1e-9)
wind = lambda d, lo, hi: noise(d, lo, hi) * (.65 + .35 * np.sin(TAU * .55 * t_(d) + 1)) * np.minimum(1, t_(d) / .3) * np.minimum(1, (d - t_(d)) / .4); beep = tone(1480, .09, 2, ((1, 1), (2, .2)))
for i in range(11): put(fx, .1 + i * .385, swish(.2, 300, 1800), .07)                                                     # fanning
for t in (.5, 1.3, 2.05, 2.9, 3.7, 4.9, 5.6): put(fx, t, glide(900, 1700, .07, 3, .003), .10)                               # drops
put(fx, 4.62, u(X('idea')), .15); put(fx, 5.0, u(X('pop')), .2); put(fx, 6.45, u(X('rise')), .12)
for i in range(2, 9): put(fx, 7.4 + .2 * i, beep, .20); put(fx, 7.4 + .2 * i, click(1500, .02), .15)
put(fx, 9.72, u(X('switch')), .2); put(fx, 9.85, u(glide(120, 260, .5, 1)), .12); put(fx, 9.95, wind(4.4, 250, 2600), .16); put(fx, 14.1, wind(10.0, 300, 1700), .19)
for i in range(54): put(fx, 15.55 + i * .085, click(2300 + 500 * (i % 2), .02), .10 + .05 * (i % 3 == 0))                   # teeth
put(fx, 17.2, swish(1.0, 900, 4000), .07); put(fx, 19.3, swish(.9, 900, 4000), .08)
put(fx, 20.38, u(seq(*[(j * .035, click(3500 - 60 * j, .03), .5 + .5 * rng.random()) for j in range(12)])), .28); put(fx, 20.75, u(X('thud')), .35); put(fx, 20.8, u(seq(*[(j * .05, tone(f, .5, 6, BELL), .5) for j, f in enumerate((2637, 3136, 3951))])), .10)
for t in (21.3, 21.9, 22.5, 23.02): put(fx, t, glide(500, 760, .09, 2), .11)
for t in (23.2, 23.5, 23.83): put(fx, t, seq((0, click(1100, .035), 1), (.08, click(1200, .03), .8)), .32)
put(fx, 24.0, u(glide(180, 980, 2.4, .4, .05, 1.6)), .10); put(fx, 24.0, u(seq(*[(j * .055, click(2100, .018), .6) for j in range(44)])), .16); [put(fx, 24.5 + .17 * i, u(coin(2350 + 130 * i)), .12) for i in range(9)]; put(fx, 25.2, u(seq(*[(j * .2, tone(880 if j % 2 else 700, .18, 1.5, ((1, 1), (2, .4), (3, .2))), 1) for j in range(6)])), .09)
put(fx, 26.52, tone(784, .8, 4, BELL), .16); put(fx, 26.85, tone(622, 1., 4, BELL), .16); put(fx, 27.0, noise(2.4, 1600, 8000) * (.35 + .65 * np.abs(np.sin(TAU * 7 * t_(2.4)))) * np.minimum(1, (2.4 - t_(2.4)) / .4), .13); put(fx, 29.7, u(X('paper')), .16); put(fx, 29.75, noise(.92, 80, 500) * (np.sin(TAU * 17 * t_(.92)) > -.2) * np.linspace(.2, 1, int(.92 * SR)), .22)
put(fx, 30.68, u(X('thud')), .6); put(fx, 30.68, u(seq((0, noise(.5, 1200, 11000) * env(.5, .001, 5), 1), *[(.02 + .045 * j + .03 * rng.random(), tone(1800 + 2600 * rng.random(), .35, 7, BELL), .35) for j in range(16)])), .42)
for i in range(2, 6): put(fx, 33.2 + .2 * i, beep, .20); put(fx, 33.2 + .2 * i, click(1500, .02), .15)
put(fx, 34.35, u(X('ding')), .20); put(fx, 35.45, u(noise(.42, 900, 3800) * np.linspace(.2, 1, int(.42 * SR)) * (.6 + .4 * np.sin(TAU * 26 * t_(.42)))), .14); put(fx, 37.0, u(seq(*[(j * .07, noise(.05, 300, 1500) * env(.05, .003, 4), 1) for j in range(5)])), .15); put(fx, 37.32, u(X('pop')), .2); put(fx, 39.12, u(X('sparkle')), .18); put(fx, 40.62, u(X('tada')), .18)
# the tune: a round, clumsy wind instrument over plucked bass; every shot has its own mood
B = 60 / 126; hz = lambda n: 146.83 * 2 ** (n / 12); reed = lambda f, d: tone(f, d, 1.6, ((1, 1), (2, .45), (3, .55), (4, .15), (5, .22)), .02); JOY = (0, 4, 7, 4, 9, 7, 4, None, 5, 9, 7, 5, 4, 2, 0, None)
def bars(a, b, mel, g=.5, bass=(0, 7), beat=B, oct_=12, dr=.5, pl=.6):
    k = 0; t = a
    while t < b - .1:
        n = mel[k % len(mel)]
        if n is not None and g: put(mu, t, reed(hz(n + oct_), beat * .46), g)
        if k % 2 == 0: put(mu, t, pluck(hz(bass[(k // 2) % len(bass)] - 12), .5, .3), pl); dr and put(mu, t, drum('ge'), dr * .6)
        elif dr: put(mu, t, drum('na'), dr * .4)
        k += 1; t += beat / 2
bars(0, 4.4, (0, None, None, 1, 0, None, None, None, -2, None, None, -1, 0, None, None, None), .35, (0, 0, -2, -2), B * 1.25, 12, 0); bars(4.6, 7.4, (0, None, 3, None, 6, None, 7, 8), .35, (0, 1, 2, 3), B, 12, 0, .4); bars(9.95, 14.1, JOY, .5, (0, 7, 5, 7)); bars(14.3, 20.3, (12, None, 11, None, 12, None, 8, None), .22, (0, 0, -4, -4), B * 1.3, 24, 0, .4)
bars(24.0, 26.4, (0, 1, 3, 4, 6, 7, 9, 10), .4, (0, 6), B * .62, 12, .4); bars(26.9, 30.5, (0, None, None, 3, None, None, 6, None), .3, (0, 1), B, 0, 0, .5); bars(35.4, 40.5, JOY, .36, (0, 7, 5, 7), B * 1.15, 12, .25); bars(40.7, 45.2, JOY, .45, (0, 7, 5, 7)); [put(mu, 45.35, reed(hz(n + 12), .8), .35) for n in (0, 4, 7)]; put(mu, 45.35, drum('ge'), .5)
hop = SR // 100; e = np.sqrt(np.add.reduceat(vo ** 2, np.arange(0, N, hop)) / hop); y = np.empty(len(e)); v = 0.
for i, a in enumerate(np.minimum(1, e / .02)): v += (a - v) * (.3 if a > v else .025); y[i] = v
duck = np.interp(np.arange(N), np.arange(len(y)) * hop, y); mu *= .16 * 10 ** (-15 / 20) / np.sqrt(np.mean(mu[mu != 0] ** 2)) * (1 - .5 * duck); fade = np.minimum(1, (N - np.arange(N)) / (.4 * SR)); x = (vo + fx * .55 * (1 - .3 * duck) + mu) * fade; o = sys.argv[1]
st = np.stack([x + .2 * np.roll(mu, 331), x - .2 * np.roll(mu, 331)], 1); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', o + '.t.wav'], input=st.astype(np.float32).tobytes(), check=True)
def meas(f): e = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr.split('Summary:')[-1]; return float(re.search(r'I:\s+(\S+) LUFS', e)[1]), float(re.search(r'Peak:\s+(\S+) dBFS', e)[1])
g = -14 - meas(o + '.t.wav')[0]
for _ in range(4):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', o + '.t.wav', '-af', f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.82:attack=3:release=60:level=false,aresample=48000', '-c:a', 'pcm_s24le', o], check=True); I, pk = meas(o)
    if abs(I + 14) < .15: break
    g += -14 - I
os.remove(o + '.t.wav'); r = lambda b: 20 * math.log10(np.sqrt(np.mean(b[b != 0] ** 2)) + 1e-9); print(f'{END} s, {I} LUFS, peak {pk}; levels dB: voice {r(vo):.1f}, effects {r(fx * .55):.1f}, music {r(mu):.1f}')
