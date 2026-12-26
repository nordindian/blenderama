#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""The one command of the series. It can be stopped at any time and started again: finished work is found by its hash and kept.

  python engine/run.py final   --ep 2-10             everything: check, voice, build, sound, render, film, captions, thumbnail, validation
  python engine/run.py preview --ep 2 [--scenes 3,4]  quick film, 640x360, 10 pictures a second
  python engine/run.py STEP    --ep 2 [--scenes 3]    one step: script facts voice build sound render film srt thumb check status
  options: --raju on|off|both (off/both: the private comparison cut without Raju), --cap N (most new voice characters per episode), --jobs N, --redo-film

Progress is written to status.json and STATUS.md after every step. Caches: RAJU_WORK (default raju_ka_hisaab/work, not in git)."""
import argparse, glob, hashlib, json, os, re, shutil, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('step', choices='final preview script facts voice build sound render film srt thumb check status'.split()); ap.add_argument('--ep', default=''); ap.add_argument('--scenes'); ap.add_argument('--raju', choices=('on', 'off', 'both'), default='on'); ap.add_argument('--cap', type=int, default=3500); ap.add_argument('--jobs', type=int, default=min(4, os.cpu_count())); ap.add_argument('--redo-film', action='store_true')
from config import *
import script
PY = sys.executable; SF = f'{SERIES}/status.json'; lock = threading.Lock()
STEPS = ('voice', 'build', 'sound', 'render', 'film', 'srt', 'thumb', 'check')
def status(ep=None, step=None, **kw):
    with lock:
        s = json.load(open(SF)) if os.path.exists(SF) else {}
        if ep: s.setdefault(str(ep), {}).setdefault(step, {}).update(kw, at=time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())); open(SF + '.part', 'w').write(json.dumps(s, indent=1, sort_keys=True, ensure_ascii=False)); os.replace(SF + '.part', SF)
        rows = ['# राजू का हिसाब: production status', '', 'Written by `engine/run.py` after every step. A tick means: made and checked for the present inputs.', '', '| Episode | ' + ' | '.join(STEPS) + ' | length | size |', '|' + '---|' * (len(STEPS) + 3)]
        for n, q in [(n, q) for n in range(2, 11) for q in ('', 'te') if not q or f'{n}te' in s]:
            e = s.get(f'{n}{q}', {}); t = json.load(open(f'{SERIES}/e{n:02d}/script.json'))['title'] if os.path.exists(f'{SERIES}/e{n:02d}/script.json') else ''; mark = lambda k: ('✓' if e[k].get('ok') else e[k].get('note', '…')) if k in e else ''
            f = e.get('film', {}); rows.append(f"| E{n:02d} {'తెలుగు: ' * bool(q)}{t} | " + ' | '.join(mark(k) for k in STEPS) + f" | {f.get('length', '')} | {f.get('size', '')} |")
        open(f'{SERIES}/STATUS.md', 'w').write('\n'.join(rows) + '\n')
sh = lambda *a, **k: subprocess.run([str(x) for x in a], check=True, **k)
def probe(p, *a): return subprocess.run(['ffprobe', '-v', 'error', *a, '-of', 'json', p], capture_output=True, text=True).stdout
def frames_in(p): j = json.loads(probe(p, '-select_streams', 'v', '-count_packets', '-show_entries', 'stream=nb_read_packets') or '{}'); return int(j.get('streams', [{}])[0].get('nb_read_packets', 0)) if j.get('streams') else 0
class Episode:
    def __init__(s, n, a): s.n, s.a = n, a; s.id = f'{n}{LNG if SUB else str()}'; s.dir = f'{SERIES}/e{n:02d}{SUB}'; s.short = os.environ.get('SHORT', str(int(n >= 5))) == '1'; s.work = f'{CACHE}/e{n:02d}' + ('/short' if s.short else '') + SUB.replace('/', '_'); s.vo = 'voice_short' if s.short else 'voice'; s.size = '1080:1920' if s.short else '1920:1080'; s.ns = len(script.extra(n).SHORT) + 1 if s.short else 7; s.B = f'{s.work}/build'; s.env = {**os.environ, 'EP': str(n), 'SHORT': str(int(s.short)), 'RAJU_WORK': CACHE}; os.makedirs(s.work, exist_ok=True); s.sc = [int(x) for x in a.scenes.split(',')] if a.scenes else list(range(1, s.ns + 1))
    def py(s, f, *a): sh(PY, f'{HERE}/{f}', *a, env=s.env)
    def info(s, i): return json.load(open(f'{s.B}/s{i:02d}.json'))
    def film_path(s, w): return f"{s.dir}/raju_e{s.n:02d}_{'short_' if s.short else ''}{LANG}.mp4" if w == 'A' else f'{s.work}/raju_e{s.n:02d}_PRIVATE_no_raju.mp4'      # the comparison cut stays out of the repository
    def seg(s, i, w): return f"{s.work}/scenes/{w}/s{i:02d}-{s.info(i)['print']}.mp4"
    def voice(s): s.py('cut.py' if s.short else 'tts.py', '--cap', s.a.cap); T = json.load(open(f'{s.dir}/{s.vo}/timing.json')); status(s.id, 'voice', ok=True, characters=sum(len(l['text']) for x in T['scenes'] for l in x['lines']), seconds=round(sum(x['end'] for x in T['scenes']), 1))
    def build(s): s.py('build.py', s.B, *([s.a.scenes] if s.a.scenes else [])); status(s.id, 'build', ok=True)
    def sound(s): s.py('mix.py', s.B, f'{s.work}/mix.wav'); status(s.id, 'sound', ok=True)
    def draw(s, i, who, d, fr, scale):
        for k in range(4):              # Blender sometimes crashes: try again, finished frames are skipped
            r = subprocess.run([PY, f'{HV2}/draw.py', f'{s.B}/s{i:02d}.blend', d, fr, {'A': 'on', 'B': 'off', 'AB': 'both'}[who], str(scale)], capture_output=True, text=True)
            if r.returncode == 0: return
        raise SystemExit(f'E{s.n:02d} scene {i} frames {fr}: {r.stderr[-1500:]}')
    def encode(s, fs, out, small):
        d = os.path.dirname(fs[0]); tmp = out + '.part.mp4'
        for k, f in enumerate(fs):
            if not os.path.exists(f'{d}/n{k:05d}.jpg'): os.link(f, f'{d}/n{k:05d}.jpg')
        sh('ffmpeg', '-v', 'error', '-y', '-framerate', FPS / (3 if small else 1), '-i', f'{d}/n%05d.jpg', '-vf', f"scale={('360:640' if s.short else '640:360') if small else s.size}:flags=bicubic:in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p", '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', 26 if small else 12, '-g', FPS * 2, tmp)
        assert frames_in(tmp) == len(fs), out; os.replace(tmp, out)
    def scenes(s, whos, small=False):
        place = lambda i, w: f'{s.work}/preview/{w}_s{i:02d}.mp4' if small else s.seg(i, w); todo = []
        for i in s.sc:
            want = ''.join(w for w in whos if small or not os.path.exists(place(i, w))); n = s.info(i)['frames']
            if not want: continue
            step, size = (3, 180) if small else (1, 60); todo.append((i, want, f"{s.work}/frames/{'p' if small else ''}{want}{i:02d}-{s.info(i)['print']}", range(1, n + 1, step), [f'{a}-{min(n, a + size - 1)}/{step}' for a in range(1, n + 1, size)]))
        left = {t[0]: len(t[4]) for t in todo}; lk = threading.Lock(); t0 = time.time(); total = s.ns * len(whos); done = [sum(os.path.exists(place(i, w)) for i in range(1, s.ns + 1) for w in whos)]
        def work(job):
            (i, want, d, nums, _), fr = job; s.draw(i, want, d, fr, 68 if small else 150)
            with lk: left[i] -= 1; last = left[i] == 0
            if not last: return
            for w in want: os.makedirs(os.path.dirname(place(i, w)), exist_ok=True); s.encode([f"{d}/{w + '/' if len(want) > 1 else ''}{k:05d}.jpg" for k in nums], place(i, w), small)
            shutil.rmtree(d); print(f'E{s.n:02d} {want} s{i:02d}: drawn, {(time.time() - t0) / 60:.1f} min since start', flush=True)
            if not small: done[0] += len(want); status(s.id, 'render', ok=done[0] >= total, note=f'{done[0]}/{total}')
        with ThreadPoolExecutor(s.a.jobs) as ex: list(ex.map(work, [(t, fr) for t in todo for fr in t[4]]))
        if not small: ok = all(os.path.exists(place(i, w)) for i in range(1, s.ns + 1) for w in whos); status(s.id, 'render', ok=ok, note='' if ok else f'{done[0]}/{total}')
    def join(s, parts, wav, out, args, T):
        lst = f'{s.work}/{os.path.basename(out)}.txt'; open(lst, 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts)); tmp = f'{s.work}/{os.path.basename(out)}.part.mp4'
        sh('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', 0, '-i', lst, '-i', s.aac(wav), '-map', '0:v', '-map', '1:a', *args, '-c:a', 'copy', '-t', f'{T:.3f}', '-movflags', '+faststart', tmp); os.remove(lst); shutil.move(tmp, out)
    def length(s, sc=None): return sum(s.info(i)['frames'] for i in sc or range(1, s.ns + 1)) / FPS
    def preview(s):
        if not s.a.scenes or not os.path.exists(f'{s.work}/mix.wav'): s.sound()
        assert s.sc == list(range(s.sc[0], s.sc[-1] + 1)); s.scenes('A', True); wav = f'{s.work}/part.wav'; sh('ffmpeg', '-v', 'error', '-y', '-ss', s.length(range(1, s.sc[0])), '-i', f'{s.work}/mix.wav', wav); s.join([f'{s.work}/preview/A_s{i:02d}.mp4' for i in s.sc], wav, f'{s.work}/preview.mp4', ['-c:v', 'copy'], s.length(s.sc)); print(f'{s.work}/preview.mp4')
    def aac(s, wav):
        """The sound as AAC. Encoding can lift single peaks by more than 1 dB, so it is measured afterwards and limited a little lower until it fits."""
        out = wav[:-4] + '.m4a'
        for lim in (None, .75, .68, .60, .52):
            sh('ffmpeg', '-v', 'error', '-y', '-i', wav, *(['-af', f'alimiter=limit={lim}:level=0'] if lim else []), '-c:a', 'aac', '-b:a', '192k', '-ar', 48000, out); e = subprocess.run(['ffmpeg', '-nostats', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; pk = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)[-1]); print(f'E{s.n:02d}: AAC, limiter {lim}, true peak {pk} dBTP', flush=True)
            if pk <= -1.0: return out
        raise SystemExit(f'E{s.n:02d}: the encoded sound still peaks at {pk} dBTP')
    def film(s, whos):
        for w in whos:
            parts = [s.seg(i, w) for i in range(1, s.ns + 1)]; out = s.film_path(w); key = hashlib.sha1((''.join(map(os.path.basename, parts)) + hashlib.sha1(open(f'{s.work}/mix.wav', 'rb').read()).hexdigest()).encode()).hexdigest()[:16]; old = json.load(open(SF)).get(s.id, {}).get('film' if w == 'A' else 'film_no_raju', {}) if os.path.exists(SF) else {}
            if old.get('key') == key and os.path.exists(out) and not s.a.redo_film: print(f'E{s.n:02d} {w}: film kept'); continue
            s.join(parts, f'{s.work}/mix.wav', out, ['-c:v', 'libx264', '-preset', 'slow', '-crf', 23, '-maxrate', '6M', '-bufsize', '12M', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-g', FPS * 2, '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709'], s.length())
            T = s.length(); status(s.id, 'film' if w == 'A' else 'film_no_raju', ok=True, key=key, length=f'{int(T // 60)}:{T % 60:04.1f}', size=f'{os.path.getsize(out) / 1e6:.0f} MB'); print(out, f'{os.path.getsize(out) / 1e6:.0f} MB', flush=True)
    def srt(s): s.short or s.py('captions.py', s.B); os.path.exists(f'{s.dir}/meta.json') and s.py('meta.py', s.B); status(s.id, 'srt', ok=True)
    def thumb(s):
        if s.short: return status(s.id, 'thumb', ok=True)              # a Short has its captions in the picture and takes its cover from the film
        d = f'{s.work}/thumb'; shutil.rmtree(d, True); s.draw(s.ns + 1, 'A', d, '1-1', 200); sh('ffmpeg', '-v', 'error', '-y', '-i', f'{d}/00001.jpg', '-vf', 'scale=1280:720:flags=lanczos', '-q:v', 2, f'{s.dir}/thumbnail.jpg'); status(s.id, 'thumb', ok=True)
    def check(s): r = subprocess.run([PY, f'{HERE}/check.py', s.B, s.film_path('A')], env=s.env).returncode; status(s.id, 'check', ok=r == 0, note='' if r == 0 else 'see check.txt'); return r
if __name__ == '__main__':
    a = ap.parse_args()
    if a.step == 'script': sh(PY, f'{HERE}/script.py'); status(); sys.exit()
    sh(PY, f'{HERE}/facts.py')
    if a.step in ('facts', 'status'): status(); sys.exit()
    x, _, y = (a.ep or sys.exit('--ep 2 or --ep 2-10')).partition('-'); whos = {'on': 'A', 'off': 'B', 'both': 'AB'}[a.raju]
    for n in range(int(x), int(y or x) + 1):
        e = Episode(n, a)
        if a.step == 'final' and not os.path.exists(f"{SERIES}/e{n:02d}/{'short' if e.short else 'story'}.py"): print(f'E{n:02d}: no scenes written yet'); continue
        if a.step == 'final': e.voice(); e.build(); e.sound(); e.scenes(whos); e.film(whos); e.srt(); e.thumb(); e.check()
        elif a.step == 'render': e.scenes(whos)
        elif a.step == 'film': e.film(whos)
        else: getattr(e, a.step)()
