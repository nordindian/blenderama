# SPDX-License-Identifier: GPL-3.0-or-later
"""EP=2 python meta.py BUILD_DIR   - eNN/youtube.md (title, description, chapters with real times, hashtags, pinned question) and eNN/SOURCES.md from eNN/meta.json."""
import json, math, sys
from config import *
M = json.load(open(f'{EPDIR}/meta.json', encoding='utf-8')); t, C = 0., []
if SHORT: M['chapters'] = []; M.update({k[6:]: v for k, v in M.items() if k.startswith('short_')})
for i, name in enumerate(M['chapters']): C.append([math.ceil(t) if t else 0, name]); t += json.load(open(f'{sys.argv[1]}/s{i + 1:02d}.json'))['frames'] / FPS
for k in range(1, len(C)): C[k][0] = max(C[k][0], C[k - 1][0] + 10)                  # YouTube wants chapters of at least ten seconds, the first at 0:00
assert (SHORT or len(C) >= 3) and len(M['tags']) == 3 and len(M['title']) <= 100 and len(M['description']) == 2
src = '\n'.join(f"- {s['name']}: {s['url']}" for s in M['sources']); srcs = f"{'స్రోతాలు' if LNG == 'te' else 'स्रोत'}:\n{src}\n\n" if src else ''
WHAT = f'Upload `raju_e{EP:02d}_short_{LANG}.mp4` as a Short; the captions are in the picture.' if SHORT else f'Upload `raju_e{EP:02d}_hindi.mp4`, `thumbnail.jpg` and `captions_hi.srt` by hand.'
VOICE = 'వాయిస్: Sarvam AI (AI తో చేసిన వాయిస్)' if LNG == 'te' else 'आवाज़: Sarvam AI (AI से बनी आवाज़)'
open(f'{EPDIR}/youtube{TWIN}.md', 'w', encoding='utf-8').write(f"# E{EP:02d}: YouTube text\n\nNot published by this project. {WHAT}\n\n## Title\n\n{M['title']}\n\n## Description\n\n{M['description'][0]}\n\n{M['description'][1]}\n\n" + '\n'.join(f'{a // 60}:{a % 60:02d} {b}' for a, b in C) + f"\n\n{srcs}{VOICE}\n\n{' '.join(M['tags'])}\n\n## Pinned question\n\n{M['pin']}\n")
open(f'{EPDIR}/SOURCES{TWIN}.md', 'w', encoding='utf-8').write(f'# E{EP:02d}: sources and assumptions\n\n' + '\n\n'.join(f"**{s['name']}**\n{s['url']}\n- Used for: {s['use']}\n- Checked: {s['checked']}" for s in M['sources']) + '\n\n## Example figures (assumptions, not measurements)\n\n' + '\n'.join('- ' + x for x in M['assumptions']) + '\n'); print(f'E{EP:02d}: youtube{TWIN}.md, SOURCES{TWIN}.md')
