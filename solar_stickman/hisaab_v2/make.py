# SPDX-License-Identifier: GPL-3.0-or-later
"""python make.py STEP [--raju on|off|both] [--scenes 3,5] [--jobs 4]
  build     scenes -> WORK/build/sNN.blend and .json (all, or --scenes)
  preview   quick film, 640x360, 10 pictures/s                 -> WORK/preview_{A,B}.mp4 (one scene: preview_A_s05.mp4)
  render    full size, scene by scene; finished scenes are kept -> WORK/scenes/{A,B}/sNN-<hash>.mp4
  sound     narration + music + effects                         -> WORK/mix.wav
  film      join scenes and sound                               -> solar_hisaab_v2_{A_raju,B_no_raju}.mp4
  srt       subtitles                                           -> solar_hisaab_v2_hindi.srt
  thumb     thumbnail 1280x720                                  -> solar_hisaab_v2_thumbnail.jpg
  all       everything above except preview
Which version is made without --raju: SHOW_RAJU in config.py. An interrupted render goes on where it stopped."""
import argparse, glob, json, os, re, shutil, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
from config import *
B = f'{WORK}/build'; N = 16; PY = sys.executable
FILM = {'A': f'{HERE}/solar_hisaab_v2_A_raju.mp4', 'B': f'{HERE}/solar_hisaab_v2_B_no_raju.mp4'}
info = lambda i: json.load(open(f'{B}/s{i:02d}.json'))
sh = lambda *a: subprocess.run([str(x) for x in a], check=True)
def frames_in(p): return int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout.strip().strip(',') or 0)
def draw(i, who, d, frames, scale):             # Blender sometimes crashes: try again, finished frames are skipped
    for k in range(4):
        r = subprocess.run([PY, f'{HERE}/draw.py', f'{B}/s{i:02d}.blend', d, frames, 'on' if who == 'A' else 'off', str(scale)], capture_output=True, text=True)
        if r.returncode == 0: return
    sys.exit(f'scene {i} frames {frames}: {r.stderr[-1500:]}')
def segment(i, who): return f"{WORK}/scenes/{who}/s{i:02d}-{info(i)['print']}.mp4"
def make_scenes(whos, scenes, jobs, small=False):
    todo = []
    for who in whos:
        for i in scenes:
            out = f'{WORK}/preview/{who}_s{i:02d}.mp4' if small else segment(i, who); n = info(i)['frames']
            if not small and os.path.exists(out): print(f'{who} s{i:02d}: kept', flush=True); continue
            os.makedirs(os.path.dirname(out), exist_ok=True); d = f"{WORK}/frames/{'p' if small else ''}{who}{i:02d}-{info(i)['print']}"; step = 3 if small else 1; size = 180 if small else 60
            todo.append((i, who, out, d, n, step, [f'{a}-{min(n, a + size - 1)}/{step}' for a in range(1, n + 1, size)]))
    left = {(t[0], t[1]): len(t[6]) for t in todo}; lock = threading.Lock(); t0 = time.time()
    def work(job):
        t, fr = job; i, who, out, d, n, step, _ = t; draw(i, who, d, fr, 68 if small else 200)
        with lock: left[(i, who)] -= 1; last = left[(i, who)] == 0
        if not last: return
        fs = [f'{d}/{k:05d}.jpg' for k in range(1, n + 1, step)]; assert all(map(os.path.exists, fs)), f'{d}: frames missing'; tmp = out + '.part.mp4'
        for k, f in enumerate(fs): os.replace(f, f'{d}/n{k:05d}.jpg')
        sh('ffmpeg', '-v', 'error', '-y', '-framerate', FPS / step, '-i', f'{d}/n%05d.jpg', '-vf', f"scale={'640:360' if small else f'{WIDTH}:{HEIGHT}'}:flags=area:in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p", '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', 26 if small else 12, '-g', FPS * 2, tmp)
        assert frames_in(tmp) == len(fs), out; os.replace(tmp, out); shutil.rmtree(d); print(f'{who} s{i:02d}: done after {(time.time() - t0) / 60:.1f} min', flush=True)
    with ThreadPoolExecutor(jobs) as ex: list(ex.map(work, [(t, fr) for t in todo for fr in t[6]]))
def join(parts, wav, out, args):
    lst = f'{out}.txt'; open(lst, 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts)); T = sum(info(int(re.search(r's(\d\d)[-.]', os.path.basename(p)[-24:])[1]))['frames'] for p in parts) / FPS
    sh('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', 0, '-i', lst, '-i', wav, '-map', '0:v', '-map', '1:a', *args, '-c:a', 'aac', '-b:a', '192k', '-ar', 48000, '-t', f'{T:.3f}', '-movflags', '+faststart', out); os.remove(lst)
def srt():
    out, s0, k = [], 0, 0; ts = lambda s: (lambda m: f'{m // 3600000:02d}:{m // 60000 % 60:02d}:{m // 1000 % 60:02d},{m % 1000:03d}')(int(round(s * 1000)))
    for i in range(1, N + 1):
        j = info(i)
        for a, b, text in j['subs']:
            w = text.split(); n = max(1, -(-len(text) // 76)); parts, cur = [], ''; aim = len(text) / n          # at most two lines of about 38 characters
            for x in w:
                if cur and len(cur) + len(x) / 2 > aim and len(parts) < n - 1: parts.append(cur); cur = x
                else: cur = (cur + ' ' + x).strip()
            parts.append(cur); tot = sum(map(len, parts)); a += s0 + j['lead']; b += s0 + j['lead']; at = a
            for p in parts:
                e = at + (b - a) * len(p) / tot; k += 1
                if len(p) > 40: q = p.split(); c = min(range(1, len(q)), key=lambda c: abs(len(' '.join(q[:c])) - len(p) / 2)); p = ' '.join(q[:c]) + '\n' + ' '.join(q[c:])
                out.append(f'{k}\n{ts(at)} --> {ts(e)}\n{p}\n'); at = e
        s0 += j['frames'] / FPS
    open(f'{HERE}/solar_hisaab_v2_hindi.srt', 'w', encoding='utf-8').write('\n'.join(out)); print(k, 'subtitles')
if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('step', choices='build preview render sound film srt thumb all'.split()); ap.add_argument('--raju', choices=('on', 'off', 'both')); ap.add_argument('--scenes'); ap.add_argument('--jobs', type=int, default=4)
    a = ap.parse_args(); whos = {'on': 'A', 'off': 'B', 'both': 'AB'}[a.raju or ('on' if SHOW_RAJU else 'off')]; scenes = [int(x) for x in a.scenes.split(',')] if a.scenes else list(range(1, N + 1)); os.makedirs(WORK, exist_ok=True); do = lambda s: a.step in (s, 'all')
    if do('build'): sh(PY, f'{HERE}/build.py', B, *([a.scenes] if a.scenes else []))
    if do('sound') or (a.step == 'preview' and not os.path.exists(f'{WORK}/mix.wav')): sh(PY, f'{HERE}/sound.py', B, f'{WORK}/mix.wav')
    if a.step == 'preview':
        make_scenes(whos, scenes, a.jobs, True); s0 = sum(info(i)['frames'] for i in range(1, scenes[0])) / FPS; assert scenes == list(range(scenes[0], scenes[-1] + 1)), 'a preview needs neighbouring scenes'; wav = f'{WORK}/part.wav'; sh('ffmpeg', '-v', 'error', '-y', '-ss', s0, '-i', f'{WORK}/mix.wav', wav)
        for w in whos: join([f'{WORK}/preview/{w}_s{i:02d}.mp4' for i in scenes], wav, f'{WORK}/preview_{w}' + ('' if len(scenes) == N else f'_s{scenes[0]:02d}') + '.mp4', ['-c:v', 'copy'])
    if do('render'): make_scenes(whos, scenes, a.jobs)
    if do('film'):
        for w in whos: join([segment(i, w) for i in range(1, N + 1)], f'{WORK}/mix.wav', FILM[w], ['-c:v', 'libx264', '-preset', 'slow', '-crf', 18, '-maxrate', '6M', '-bufsize', '12M', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-g', FPS * 2, '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709']); print(FILM[w], f'{os.path.getsize(FILM[w]) / 1e6:.0f} MB')
    if do('srt'): srt()
    if do('thumb'): d = f'{WORK}/thumb'; shutil.rmtree(d, True); draw(N + 1, 'A', d, '1-1', 200); sh('ffmpeg', '-v', 'error', '-y', '-i', f'{d}/00001.jpg', '-vf', 'scale=1280:720:flags=lanczos', '-q:v', 2, f'{HERE}/solar_hisaab_v2_thumbnail.jpg')
