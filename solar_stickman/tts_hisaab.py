# SPDX-License-Identifier: GPL-3.0-or-later
"""python tts_hisaab.py CACHE_DIR   - Hindi narration with Sarvam AI (bulbul:v3); writes voice_hisaab/sN.mp3 and timing.json.
Set SARVAM_API_KEY, unless a proxy adds the key for you. Phrases already in the cache are not generated (or paid for) again."""
import base64, hashlib, json, os, subprocess, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from hisaab_script import S
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 24000; GAP = .34; VOICE = dict(target_language_code='hi-IN', model='bulbul:v3', speaker='shubh', pace=.93, speech_sample_rate=SR)
C = sys.argv[1]; os.makedirs(C, exist_ok=True)
def say(s):
    f = f'{C}/{hashlib.sha1(json.dumps([s, VOICE], sort_keys=True).encode()).hexdigest()[:16]}.wav'
    for a in range(5):
        if os.path.exists(f): break
        h = {'Content-Type': 'application/json'}
        if os.environ.get('SARVAM_API_KEY'): h['api-subscription-key'] = os.environ['SARVAM_API_KEY']
        try: open(f, 'wb').write(base64.b64decode(json.load(urllib.request.urlopen(urllib.request.Request('https://api.sarvam.ai/text-to-speech', json.dumps(dict(text=s, **VOICE)).encode(), h), timeout=60))['audios'][0]))
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503) or a == 4: raise SystemExit(f'{e.code} {e.read()[:300]}')
            time.sleep(4 * (a + 1))
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32)
    on = np.flatnonzero(np.abs(x) > .012); a, b = max(0, on[0] - SR // 25), min(len(x), on[-1] + SR // 10); return x[a:b], f      # trim silence
if __name__ == '__main__':
    with ThreadPoolExecutor(3) as ex: parts = [list(ex.map(say, [a for a, _ in s])) for s in S]
    T = []; idx = []
    for i, p in enumerate(parts):
        P = []; y = []; n = 0
        for (x, f), (a, _) in zip(p, S[i]): P.append(round(n / SR, 3)); g = np.zeros(int(SR * (GAP if a[-1] in '।?!' else .16)), np.float32); y += [x, g]; n += len(x) + len(g); idx.append((i + 1, a, f))
        P.append(round((n - len(g)) / SR, 3)); T.append(P)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '128k', f'{HERE}/voice_hisaab/s{i + 1}.mp3'], input=np.concatenate(y).tobytes(), check=True)
    json.dump(T, open(f'{HERE}/voice_hisaab/timing.json', 'w')); json.dump(idx, open(f'{C}/index.json', 'w'), ensure_ascii=False)
    print('seconds', round(sum(p[-1] for p in T), 1), [p[-1] for p in T], 'characters', sum(len(a) for s in S for a, _ in s))
