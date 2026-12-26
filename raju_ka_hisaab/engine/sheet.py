# SPDX-License-Identifier: GPL-3.0-or-later
"""EP=2 python sheet.py SCENE [COUNT or 10,20,30] [COLUMNS]   - a contact sheet of a built scene -> WORK/sheet_sNN.jpg, to look at before rendering."""
import json, os, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from config import *
i = int(sys.argv[1]); a = sys.argv[2] if len(sys.argv) > 2 else '16'; cols = int(sys.argv[3]) if len(sys.argv) > 3 else 4; n = json.load(open(f'{WORK}/build/s{i:02d}.json'))['frames']
F = [int(x) for x in a.split(',')] if ',' in a else [1 + round((n - 1) * (k + .5) / int(a)) for k in range(int(a))]; d = f'{WORK}/sheet{i}'; shutil.rmtree(d, True)
J = min(4, len(F)) if len(sys.argv) < 5 else int(sys.argv[4])
def go(q): return subprocess.run([sys.executable, f'{HV2}/draw.py', f'{WORK}/build/s{i:02d}.blend', d, ','.join(map(str, q)), 'on', '34'], capture_output=True, text=True).returncode if q else 0
with ThreadPoolExecutor(J) as ex: assert not any(ex.map(go, [F[k::J] for k in range(J)]))
L = f'{d}/l.txt'; open(L, 'w').write(''.join(f"file '{d}/{f:05d}.jpg'\n" for f in F)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', L, '-vf', f'scale={260 if SHORT else 640}:-1,tile={cols}x{-(-len(F) // cols)}', '-frames:v', '1', f'{WORK}/sheet_s{i:02d}.jpg'], check=True)
