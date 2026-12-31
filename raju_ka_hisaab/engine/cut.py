# SPDX-License-Identifier: GPL-3.0-or-later
"""EP=5 python cut.py [--estimate] [--cap N]   - the voice of a vertical Short -> eNN/voice_short/sN.mp3 and timing.json.
SHORT in eNN/voice.py lists what is said, scene by scene: '3.1' = scene 3, line 1 (from 0) of the script, '3.1!' the same said as an exclamation; anything else is a new line.
The voice of the Shorts is livelier than that of the long films (SHORT_VOICE in eNN/voice.py), and a little faster, with real pauses between the sentences (SHORT_PAUSE in eNN/voice.py makes single ones longer); every line is recorded once more, finished lines are kept as in tts.py.
SHORT_CUT in eNN/voice.py: keep = longest pause inside a line, gap = pause after a line, tempo = faster afterwards, live = how much faster the lively lines are."""
import argparse, json, sys
from config import *
import script, telugu, tts
from tts import np, SR, subprocess
CUT = dict(keep=.32, gap=.50, tempo=1.06, live=.05); OUTRO = telugu.join(telugu.OUTRO) if LNG == 'te' else 'मज़ा आया? तो इन्फ़ो कैप्सूल फ़ॉर यू को अभी सब्सक्राइब करो! अगला हिसाब और भी तगड़ा है!'
def tight(x, keep, tempo, floor=.010):
    """Pauses inside a sentence are cut down to `keep` seconds."""
    h = SR // 100; e = np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1)); out = []; i = a = 0; m = int(keep * 100)
    while i < len(e):
        j = i
        while j < len(e) and e[j] < floor: j += 1
        if j - i > m: p = x[a:(i + m // 2) * h].copy(); q = (j - (m - m // 2)) * h; f = SR // 250; p[-f:] *= np.linspace(1, 0, f); out.append(p); a = q; x = x.copy(); x[a:a + f] *= np.linspace(0, 1, f)
        i = max(j, i + 1)
    y = np.concatenate(out + [x[a:]])
    if tempo == 1: return y.astype(np.float32)
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'atempo={tempo}', '-f', 'f32le', '-'], input=y.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32)
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--estimate', action='store_true'); ap.add_argument('--cap', type=int, default=1600); a = ap.parse_args(); assert SHORT
    X = tts.X; OUTRO = X.SHORT_OUTRO or OUTRO; CUT.update(X.SHORT_CUT); GAP = CUT['gap']; P = script.load(EP)[1]; ref = lambda r: r[0].isdigit(); tts.VOICE.update(dict(speaker='mohit', pace=1.12, temperature=1.0), **X.SHORT_VOICE); tts.LIVE.update(pace=tts.VOICE['pace'] + CUT['live'], temperature=1.0); X.TAKES = {**X.TAKES, **X.SHORT_TAKES}
    def words(r):
        if not ref(r): return r
        i, j = r.rstrip('!').split('.'); t = P[int(i) - 1][int(j)]; return t[:-1] + '!' if r[-1] == '!' else t
    S = [[(words(r), not ref(r)) for r in s] for s in X.SHORT + [[OUTRO]]]; X.LIVELY = tuple(t for s in (S if LNG == 'hi' else (S[0], S[-1])) for t, n in s if n); new = {t for s in S for t, _ in s if not os.path.exists(f'{tts.C}/{tts.key(t)}.wav') and tts.key(t) not in tts.OLD}; n = sum(len(tts.spoken(r)) for r in new)
    print(f'E{EP:02d} Short: {sum(map(len, S))} lines, {len(new)} new, {n} characters to send (cap {a.cap})')
    if a.estimate: sys.exit()
    if n > a.cap: sys.exit('above the cap: nothing sent')
    with tts.ThreadPoolExecutor(3) as ex: list(ex.map(tts.fetch, sorted(new)))
    T = []
    for i, s in enumerate(S):
        L, y, m = [], [], 0
        for r, fresh in s:
            f = tts.fetch(r); x = tight(tts.clean(f), CUT['keep'], CUT['tempo']); c = lambda s: tts.re.sub(r'[^\u0900-\u093b\u093d-\u097f\u0c00-\u0c7f]', '', s); g = tts.heard(f); h = round(tts.difflib.SequenceMatcher(None, c(r), c(g)).ratio(), 2)
            if h < .9 or fresh: print(f'{i + 1}.{len(L)} {h:.2f}  SAID {r}\n         HEARD {g}')
            L.append(dict(key=tts.key(r), start=round(m / SR, 3), end=round((m + len(x)) / SR, 3), text=r, heard=h, new=fresh)); g_ = next((v for k, v in X.SHORT_PAUSE.items() if r.endswith(k)), GAP); z = np.zeros(int(SR * g_), np.float32); y += [x, z]; m += len(x) + len(z)
        T.append(dict(lines=L, end=round(m / SR - (.25 if g_ == GAP else 0), 3)))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '128k', f'{VOICE_DIR}/s{i + 1}.mp3'], input=np.concatenate(y).tobytes(), check=True)
    json.dump(dict(voice=tts.VOICE, scenes=T), open(f'{VOICE_DIR}/timing.json', 'w'), ensure_ascii=False, indent=0); tot = sum(t['end'] + LEAD + TAIL for t in T) + 1.0 - TAIL; print(f'E{EP:02d} about {tot:.1f} s', [t['end'] for t in T])
