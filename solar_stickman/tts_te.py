# SPDX-License-Identifier: GPL-3.0-or-later
"""python tts_te.py SCRIPT_MODULE VOICE_DIR CACHE_DIR   - Telugu or Hindi narration with Sarvam AI (bulbul:v4-flash).
Writes VOICE_DIR/sN.mp3 and timing.json (start of every caption, then the end), and prints what speech-to-text hears.
Set SARVAM_API_KEY, unless a proxy adds the key for you. Lines already in the cache are not paid for again."""
import base64, difflib, hashlib, importlib, json, os, re, subprocess, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 24000; GAP = .16
M = importlib.import_module(sys.argv[1]); OUT = os.path.join(HERE, sys.argv[2]); C = sys.argv[3]; os.makedirs(C, exist_ok=True); os.makedirs(OUT, exist_ok=True)
LANG = getattr(M, 'LANG', 'te-IN')
KEY = os.environ.get('SARVAM_API_KEY')
def decode(f, *a): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, *a, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32)
def say(q):
    who, s, cap = q; v = dict(M.VOICES[who]); up = v.pop('pitch', 1); v = dict(target_language_code=LANG, model='bulbul:v4-flash', speech_sample_rate=SR, **v)
    f = f'{C}/{hashlib.sha1(json.dumps([s, v, getattr(M, "TAKE", {}).get(s, 0)], sort_keys=True).encode()).hexdigest()[:16]}'
    for a in range(5):
        if os.path.exists(f + '.wav'): break
        h = {'Content-Type': 'application/json', **({'api-subscription-key': KEY} if KEY else {})}
        try: open(f + '.wav', 'wb').write(base64.b64decode(json.load(urllib.request.urlopen(urllib.request.Request('https://api.sarvam.ai/text-to-speech', json.dumps(dict(text=s, **v)).encode(), h), timeout=60))['audios'][0]))
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503) or a == 4: raise SystemExit(f'{e.code} {e.read()[:300]}')
            time.sleep(4 * (a + 1))
    if not os.path.exists(f + '.txt'):
        r = subprocess.run(['curl', '-sS', '-m', '60', 'https://api.sarvam.ai/speech-to-text', *(['-H', f'api-subscription-key: {KEY}'] if KEY else []), '-F', f'file=@{f}.wav;type=audio/wav', '-F', 'model=saarika:v2.5', '-F', 'language_code=' + LANG], capture_output=True, text=True).stdout
        try: open(f + '.txt', 'w').write(json.loads(r)['transcript'])
        except (ValueError, KeyError): print('no transcript:', r[:200])
    x = decode(f + '.wav', *(['-af', f'asetrate={round(SR * up)},aresample={SR}'] if up != 1 else [])); on = np.flatnonzero(np.abs(x) > .012); x = x[max(0, on[0] - SR // 40):min(len(x), on[-1] + SR // 12)]
    x = x / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)) * .12
    seg = (cap or s).split('|'); w = np.array([len(c) + 3 * c.count(',') for c in seg], float); at = np.concatenate(([0], np.cumsum(w)[:-1] / w.sum())) * len(x) / SR
    e = np.array([np.sqrt(np.mean(x[i:i + 480] ** 2)) for i in range(0, len(x) - 480, 480)]) < .022; ends = [(i + 1) * 480 / SR for i in range(3, len(e) - 1) if e[i] and not e[i + 1] and e[i - 1] and e[i - 2]]      # where a pause ends
    for i in range(1, len(at)):
        n = [p for p in ends if abs(p - at[i]) < .75 and p > at[i - 1] + .25]
        if n: at[i] = min(n, key=lambda p: abs(p - at[i]))
    return x, at, open(f + '.txt').read() if os.path.exists(f + '.txt') else ''
if __name__ == '__main__':
    with ThreadPoolExecutor(3) as ex: parts = [list(ex.map(say, s)) for s in M.S]
    T = []; k = lambda s: re.sub(r'[^\u0c00-\u0c7f\u0900-\u093b\u093d-\u097f]', '', s)
    for i, p in enumerate(parts):
        P = []; y = []; n = 0
        for j, (x, at, heard) in enumerate(p):
            P += [round(n / SR + a, 3) for a in at]; g = np.zeros(int(SR * getattr(M, 'GAPS', {}).get((i + 1, j + 1), GAP)), np.float32); y += [x, g]; n += len(x) + len(g)
            q = difflib.SequenceMatcher(None, k(M.S[i][j][1]), k(heard)).ratio(); print(f'{i + 1}.{j + 1} {len(x) / SR:.1f}s {q:.2f} {"" if q > .93 else "CHECK said: " + M.S[i][j][1] + " | "}{heard}')
        P.append(round((n - len(g)) / SR, 3)); T.append(P)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '128k', f'{OUT}/s{i + 1}.mp3'], input=np.concatenate(y).tobytes(), check=True)
    json.dump(T, open(f'{OUT}/timing.json', 'w')); print('seconds', round(sum(p[-1] for p in T), 1), 'characters', sum(len(q[1]) for s in M.S for q in s)); print(*T, sep='\n')
