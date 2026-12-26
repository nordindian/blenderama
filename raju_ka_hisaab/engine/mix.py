# SPDX-License-Identifier: GPL-3.0-or-later
"""EP=2 python mix.py BUILD_DIR OUT.wav   - the sound studio of the solar film (narration, original music, effects) with the moods of this episode.
MOOD in eNN/story.py: {scene: (drone, strings, bass, drum)}; fewer and softer notes where there are numbers."""
import ast, sys
from config import *
import sound
def moods():
    for n in ast.parse(open(STORY, encoding='utf-8').read()).body:
        if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'MOOD': return ast.literal_eval(n.value)
    return {}
sound.SHORT = True                              # (no planned silence, scenes 3 and 4 with calmer music)
sound.MOOD = {**{1: (.7, .8, .6, .6), 2: (.9, .5, .4, .2), 3: (.9, .4, .4, .15), 4: (.9, .4, .4, .15), 5: (.9, .45, .4, .2), 6: (.9, .6, .5, .3), 7: (.9, 1, .9, .9)}, **moods()}
if SHORT: import json; m = sound.MOOD; k = len(json.load(open(f'{VOICE_DIR}/timing.json'))['scenes']); sound.MOOD = {**{i: m[i] for i in range(1, k)}, k: m[7]}
sound.SFX.update(tick=(.16, lambda: sound.click(3000, .02)), error=(.24, lambda: sound.seq((0, sound.tone(233, .22, 2, ((1, 1), (2, .5), (3, .4))), .6), (.2, sound.tone(196, .4, 3, ((1, 1), (2, .5), (3, .4))), .6))), motor=(.14, lambda: sound.swish(1.6, 90, 700)), beep=(.16, lambda: sound.seq((0, sound.tone(1400, .08, 1.5), .6), (.14, sound.tone(1400, .08, 1.5), .6))), bell=(.18, lambda: sound.tone(880, 1.4, 5, sound.BELL)), pour=(.16, lambda: sound.swish(1.2, 700, 3600)), zap=(.14, lambda: sound.seq(*[(i * .05, sound.click(1800 + 300 * (i % 3), .03), .8) for i in range(6)])))
if __name__ == '__main__': sound.mix_all(sys.argv[1], sys.argv[2])
