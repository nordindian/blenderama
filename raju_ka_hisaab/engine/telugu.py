# SPDX-License-Identifier: GPL-3.0-or-later
"""LNG=te: a Telugu Short from the scenes of the Hindi one. The scenes (eNN/short.py) stay as they are; eNN/te/voice.py holds what is said, how it is written, and the Telugu for every sign and every cue.
SHORT = scenes of lines, a line = [(what is said, how it is written), ...], one pair per caption; CUES = Hindi cue -> Telugu cue, '6:...' only in scene 6; TEXT = Hindi sign -> Telugu sign."""
import re
OUTRO = [('నచ్చిందా?', 'నచ్చిందా?'), ('అయితే ఇన్ఫో క్యాప్సూల్ ఫర్ యూ ని', 'అయితే InfoCapsule4U ని'), ('ఇప్పుడే సబ్‌స్క్రైబ్ చేయండి!', 'ఇప్పుడే\nసబ్‌స్క్రైబ్ చేయండి!'), ('నెక్స్ట్ లెక్క', 'నెక్స్ట్ లెక్క'), ('ఇంకా అదిరిపోతుంది!', 'ఇంకా అదిరిపోతుంది!')]
CUES = {'सब्सक्राइब': 'సబ్‌స్క్రైబ్', 'अगला हिसाब': 'నెక్స్ట్ లెక్క', 'इन्फ़ो': 'ఇన్ఫో'}
TEXT = {'सब्सक्राइब': 'సబ్‌స్క్రైబ్', 'सब्सक्राइब किया': 'సబ్‌స్క్రైబ్ చేశారు', 'मज़ा आया?': 'నచ్చిందా?', 'अगला हिसाब और भी तगड़ा!': 'నెక్స్ట్ లెక్క అదిరిపోతుంది!', 'आवाज़: Sarvam AI  •  उदाहरण के आँकड़े': 'వాయిస్: Sarvam AI  •  ఉదాహరణ లెక్కలు', 'यूनिट (kWh)': 'యూనిట్లు (kWh)', 'बिजली मीटर': 'కరెంట్ మీటర్'}
join = lambda line: ' '.join(a for a, _ in line)
def prepare(X):
    """voice.py with captions -> the plain lines for the recording, and PAGES for the picture."""
    L = [l for s in X.SHORT for l in s] + [OUTRO]; X.PAGES = {join(l): l for l in L}; X.SHORT = [[join(l) for l in s] for s in X.SHORT]; X.CUES = {**CUES, **X.CUES}; X.TEXT = {**TEXT, **X.TEXT}
def pages(X, text):
    out, o = [], 0
    for a, b in X.PAGES[text]: out.append((o, b)); o += len(a) + 1
    return out
def cue(X, scene, p): return X.CUES.get(f'{scene}:{p}') or X.CUES.get(p) or p
def sign(X, s):
    """A sign in Telugu; its figures must be those of the Hindi sign."""
    t = X.TEXT.get(s)
    if t is None:
        t = s
        for a, b in X.PARTS.items(): t = t.replace(a, b)
    assert not re.search('[\u0900-\u097f]', t), f'no Telugu for {s!r}'
    f = lambda z: sorted(re.findall(r'\d[\d,.]*', z)); assert f(s) == f(t), f'other figures: {s!r} {t!r}'; return t
