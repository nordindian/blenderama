# SPDX-License-Identifier: GPL-3.0-or-later
"""Settings of the series. The character, sets and sound of the solar film (../../solar_stickman/hisaab_v2) are used as they are: its modules import this file instead of their own."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SERIES = os.path.dirname(HERE); SOLAR = os.path.join(os.path.dirname(SERIES), 'solar_stickman'); HV2 = os.path.join(SOLAR, 'hisaab_v2')
for p in (HV2, SOLAR):
    if p not in sys.path: sys.path.append(p)
EP = int(os.environ.get('EP', '2')); EPDIR = f'{SERIES}/e{EP:02d}'; CACHE = os.environ.get('RAJU_WORK', f'{SERIES}/work'); WORK = f'{CACHE}/e{EP:02d}'; VOICE_DIR = f'{EPDIR}/voice'
FPS, WIDTH, HEIGHT, SHORT = 30, 1920, 1080, False
LEAD, TAIL = .15, .45
LUFS, PEAK = -14, -1.0
GRN, RED, YEL, BLU, ORG = '#1fa35c', '#e03131', '#ffc21a', '#2470e0', '#f0812b'          # green = saving, red = expense, yellow = important, blue = electricity
INK, WHT, GREY, LG, PAPER = '#1d2433', '#ffffff', '#5b6678', '#e8edf3', '#fffdf6'
