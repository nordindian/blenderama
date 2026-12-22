# SPDX-License-Identifier: GPL-3.0-or-later
"""Settings for the whole production. Both audience-test versions come from the same scenes, timing, sound and .blend files."""
import os
SHOW_RAJU = os.environ.get('SHOW_RAJU', 'True').lower() not in ('0', 'false', 'no')     # True: version A, False: version B (make.py --raju on|off)
FPS = 30
WIDTH, HEIGHT = 1920, 1080
LEAD, TAIL, HOLD = .12, .30, 4.0                # silence before and after the speech of a scene; how long the last picture stays
LUFS, PEAK = -14, -1.0
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.environ.get('HISAAB_WORK', os.path.join(HERE, 'work'))       # caches and intermediate files, not in git
# colours with a meaning: green = saving, red = expense, yellow = important, blue = electricity
GRN, RED, YEL, BLU = '#1fa35c', '#e03131', '#ffc21a', '#2470e0'
INK, WHT, GREY, LG, PAPER = '#1d2433', '#ffffff', '#5b6678', '#e8edf3', '#fffdf6'
