# SPDX-License-Identifier: GPL-3.0-or-later
"""EP=2 python check.py BUILD_DIR FILM.mp4   - does the finished film keep its promises? Writes eNN/check.txt; exit code 1 when something is wrong.
Streams and format, length, loudness, black and frozen pictures, subtitles, numbers, and a contact sheet WORK/film_sheet.jpg for the eye."""
import json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from config import *
import facts, script
B, film = sys.argv[1:3]; out, bad = [], 0; J = [json.load(open(f'{B}/s{i:02d}.json')) for i in range(1, 1 + len(json.load(open(f'{VOICE_DIR}/timing.json'))['scenes']))]; n = sum(j['frames'] for j in J)
def say(ok, t): global bad; bad += not ok; out.append(('ok    ' if ok else 'WRONG ') + t)
run = lambda *a: subprocess.run([str(x) for x in a], capture_output=True, text=True)
with ThreadPoolExecutor(3) as ex:
    a = ex.submit(run, 'ffprobe', '-v', 'error', '-count_packets', '-show_entries', 'stream=codec_name,profile,width,height,pix_fmt,r_frame_rate,nb_read_packets,sample_rate,channels:format=duration', '-of', 'json', film)
    b = ex.submit(run, 'ffmpeg', '-v', 'info', '-nostats', '-i', film, '-an', '-vf', 'scale=320:-1,blackdetect=d=0.1:pix_th=0.05,freezedetect=n=0.0001:d=1.2', '-f', 'null', '-'); c = ex.submit(run, 'ffmpeg', '-nostats', '-i', film, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-')
p = json.loads(a.result().stdout); v, s = (next(x for x in p['streams'] if k in x) for k in ('width', 'sample_rate')); d = float(p['format']['duration'])
say((v['codec_name'], v['width'], v['height'], v['pix_fmt'], v['r_frame_rate']) == ('h264', WIDTH, HEIGHT, 'yuv420p', '30/1'), f"picture: {v['codec_name']} {v['profile']} {v['width']}x{v['height']} {v['pix_fmt']} {v['r_frame_rate']}"); say(s['codec_name'] == 'aac' and s['sample_rate'] == '48000', f"sound: {s['codec_name']} {s['sample_rate']} Hz, {s['channels']} channels")
say(int(v['nb_read_packets']) == n, f"{v['nb_read_packets']} pictures, planned {n}"); say(abs(d - n / FPS) < .1, f'length {d:.2f} s, planned {n / FPS:.2f} s')
e = c.result().stderr; I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]); pk = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)[-1]); say(abs(I - LUFS) < .8, f'loudness {I} LUFS'); say(pk <= -.8, f'true peak {pk} dBTP')
e = b.result().stderr; say('black_start' not in e, 'no black pictures'); fr = re.findall(r'freeze_start: ([\d.]+)', e); say(not fr, 'nothing frozen longer than 1.2 s' + (f': {fr}' if fr else ''))
if SHORT: say(d <= 180, f'a Short of at most 3 minutes: {d:.1f} s')
else:
  t = open(f'{EPDIR}/captions_hi.srt', encoding='utf-8').read(); T = [sum(float(x.replace(',', '.')) * k for x, k in zip(z.split(':'), (3600, 60, 1))) for z in re.findall(r'\d\d:\d\d:\d\d,\d{3}', t)]
  say(all(x < y for x, y in zip(T[::2], T[1::2])) and all(x <= y + 1e-3 for x, y in zip(T[1::2], T[2::2])) and T[-1] <= d, f'{len(T) // 2} subtitles in order, the last ends at {T[-1]:.1f} s'); L = [l for q in t.strip().split('\n\n') for l in q.split('\n')[2:]]; say(max(map(len, L)) <= 48, f'longest subtitle line: {max(map(len, L))} letters')
facts.ALL[EP](); say(True, 'numbers agree with the brief (facts.py)'); P = script.load(EP)[1]; W = json.load(open(f'{VOICE_DIR}/timing.json'))['scenes']; say(all(l.get('new') or l['text'][:-1] in {z[:-1] for z in sum(P, [])} for x in W for l in x['lines']) if SHORT else [[l['text'] for l in x['lines']] for x in W] == P, 'every spoken line is a line of the script, or a new hook, call or outro' if SHORT else 'the recorded text is the script, word for word')
low = [(l['text'][:40], l['heard'][:40]) for x in W for l in x['lines'] if not l.get('heard')]; say(not low, 'every line was heard by speech recognition')
F = [round((k + .5) * n / 30) for k in range(30)]; run('ffmpeg', '-v', 'error', '-y', '-i', film, '-vf', "select='" + '+'.join(f'eq(n,{f})' for f in F) + f"',scale={220 if SHORT else 480}:-1,tile={'10x3' if SHORT else '6x5'}", '-frames:v', 1, '-fps_mode', 'vfr', f'{WORK}/film_sheet.jpg')
open(f'{EPDIR}/check{TWIN}.txt', 'w').write(f'E{EP:02d} checked\n' + '\n'.join(out) + '\n'); print('\n'.join(out)); sys.exit(bad > 0)
