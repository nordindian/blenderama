# SPDX-License-Identifier: GPL-3.0-or-later
"""Settings of the series. The character, sets and sound of the solar film (../../solar_stickman/hisaab_v2) are used as they are: its modules import this file instead of their own."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SERIES = os.path.dirname(HERE); SOLAR = os.path.join(os.path.dirname(SERIES), 'solar_stickman'); HV2 = os.path.join(SOLAR, 'hisaab_v2')
for p in (HV2, SOLAR):
    if p not in sys.path: sys.path.append(p)
EP = int(os.environ.get('EP', '2')); LNG = os.environ.get('LNG', 'hi'); SUB = '' if LNG == 'hi' else '/' + LNG; EPDIR = f'{SERIES}/e{EP:02d}{SUB}'; LANG = dict(hi='hindi', te='telugu')[LNG]; CACHE = os.environ.get('RAJU_WORK', f'{SERIES}/work'); SHORT = os.environ.get('SHORT', str(int(EP >= 5))) == '1'                    # from episode 5 on: a vertical YouTube Short of at most 3 minutes (eNN/short.py)
WORK = f'{CACHE}/e{EP:02d}' + ('/short' if SHORT else '') + SUB.replace('/', '_'); VOICE_DIR = f'{EPDIR}/voice' + ('_short' if SHORT else '')
FPS = 30; WIDTH, HEIGHT = (1080, 1920) if SHORT else (1920, 1080)
LEAD, TAIL = (.10, .25) if SHORT else (.15, .45); STORY = f'{SERIES}/e{EP:02d}/' + ('short.py' if SHORT else 'story.py')
TWIN = '_short' if SHORT and os.path.exists(f'{EPDIR}/raju_e{EP:02d}_hindi.mp4') else ''          # the Short of an episode that also has a long film: its texts get their own files
LUFS, PEAK = -14, -1.0
GRN, RED, YEL, BLU, ORG = '#1fa35c', '#e03131', '#ffc21a', '#2470e0', '#f0812b'          # green = saving, red = expense, yellow = important, blue = electricity
INK, WHT, GREY, LG, PAPER = '#1d2433', '#ffffff', '#5b6678', '#e8edf3', '#fffdf6'
