# SPDX-License-Identifier: GPL-3.0-or-later
"""EP=2 python tts.py [--estimate] [--cap N]   - narration with Sarvam AI (bulbul:v3, voice "shubh", as in the solar film).
Writes eNN/voice/sN.mp3 and timing.json. Every finished line is kept twice: in CACHE/tts, and inside the committed sN.mp3, from which it is cut again if the cache is gone.
So nothing is paid for twice, and camera edits never touch the voice. New characters above the cap (default 3500 per episode) stop the run before anything is sent.
The key comes from SARVAM_API_KEY or is added by a proxy; it is never stored or shown."""
import argparse, base64, difflib, hashlib, json, os, re, subprocess, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from config import *
import script
SR = 24000; C = f'{CACHE}/tts'; os.makedirs(C, exist_ok=True); os.makedirs(VOICE_DIR, exist_ok=True); TF = f'{VOICE_DIR}/timing.json'; X = script.extra(EP); _, S = script.load(EP)
VOICE = dict(target_language_code=f'{LNG}-IN', model='bulbul:v3', speaker='shubh', pace=.98, temperature=.75, speech_sample_rate=SR); LIVE = dict(pace=1.0, temperature=.9)
def key(s): return hashlib.sha1(json.dumps([spoken(s), {**VOICE, **(LIVE if lively(s) else {})}, X.TAKES.get(s, 0)], sort_keys=True).encode()).hexdigest()[:16]
def lively(s): return s == script.OUTRO or any(s.startswith(k) for k in X.LIVELY)
def spoken(s):
    for a, b in X.SAY.items(): s = s.replace(a, b)
    return s
def pcm(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32)
def head(): return {'Content-Type': 'application/json', **({'api-subscription-key': os.environ['SARVAM_API_KEY']} if os.environ.get('SARVAM_API_KEY') else {})}
OLD = {}
if os.path.exists(TF):
    for i, s in enumerate(json.load(open(TF))['scenes']):
        for l in s['lines']: OLD[l['key']] = (i + 1, l['start'], l['end'])
def fetch(s):
    """A finished line from the cache, from the committed voice, or from Sarvam."""
    k = key(s); f = f'{C}/{k}.wav'
    if os.path.exists(f): return f
    if k in OLD:
        i, a, b = OLD[k]; x = pcm(f'{VOICE_DIR}/s{i}.mp3')[int(a * SR):int(b * SR)]; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', f], input=x.tobytes(), check=True); return f
    for a in range(6):
        try: b = base64.b64decode(json.load(urllib.request.urlopen(urllib.request.Request('https://api.sarvam.ai/text-to-speech', json.dumps(dict(text=spoken(s), **VOICE) | (LIVE if lively(s) else {})).encode(), head()), timeout=90))['audios'][0]); break
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503) or a == 5: raise SystemExit(f'Sarvam {e.code}: {e.read()[:300]}')
        except OSError as e:
            if a == 5: raise SystemExit(f'Sarvam not reached: {e}')
        time.sleep(3 * (a + 1))
    open(f + '.part', 'wb').write(b); os.replace(f + '.part', f); open(f'{C}/sent.log', 'a').write(f'{time.strftime("%F %T")} E{EP:02d} {len(spoken(s))}\n'); return f
def clean(f):
    x = pcm(f); on = np.flatnonzero(np.abs(x) > .012); x = x[max(0, on[0] - SR // 40):min(len(x), on[-1] + SR // 12)].copy(); x *= .1 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)); k = SR // 200; x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k); return x
def heard(f):
    if not os.path.exists(f + '.txt'):
        k = ['-H', 'api-subscription-key: ' + os.environ['SARVAM_API_KEY']] if os.environ.get('SARVAM_API_KEY') else []
        for a in range(5):
            r = subprocess.run(['curl', '-sS', '-m', '50', 'https://api.sarvam.ai/speech-to-text', *k, '-F', f'file=@{f};type=audio/wav', '-F', 'model=saarika:v2.5', '-F', f'language_code={LNG}-IN'], capture_output=True, text=True).stdout
            try: h = json.loads(r)['transcript']; break
            except (ValueError, KeyError, TypeError): h = None; time.sleep(4 * (a + 1))      # rate limit: wait, and never keep an empty answer
        if h is None: return '? ' + r[:100]
        open(f + '.txt', 'w').write(h)
    return open(f + '.txt').read()
def gap(s): return X.PAUSE.get(s[-24:], next((v for k, v in X.PAUSE.items() if s.endswith(k)), .30 if s[-1] in '।!' else .38))
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--estimate', action='store_true'); ap.add_argument('--cap', type=int, default=3500); a = ap.parse_args()
    allx = [l for s in S for l in s]; new = {l for l in allx if not os.path.exists(f'{C}/{key(l)}.wav') and key(l) not in OLD}; n = sum(len(spoken(l)) for l in new); print(f'E{EP:02d}: {len(allx)} lines, {len(new)} new, {n} characters to send (cap {a.cap})')
    if a.estimate: sys.exit()
    if n > a.cap: sys.exit('above the cap: nothing sent')
    for k in X.PAUSE: assert any(l.endswith(k) for l in allx), f'PAUSE: no line ends with {k}'
    for k in X.LIVELY: assert any(l.startswith(k) for l in allx), f'LIVELY: no line starts with {k}'
    with ThreadPoolExecutor(3) as ex: F = list(ex.map(fetch, allx)); H = [heard(f) for f in F]
    k = lambda s: re.sub(r'[^\u0900-\u093b\u093d-\u097f]', '', s); T = []; it = iter(zip(F, H))
    for i, s in enumerate(S):
        L = []; y = []; m = 0
        for l in s:
            f, h = next(it); x = clean(f); g = np.zeros(int(SR * gap(l)), np.float32); q = difflib.SequenceMatcher(None, k(l), k(h)).ratio(); L.append(dict(key=key(l), start=round(m / SR, 3), end=round((m + len(x)) / SR, 3), text=l, heard=round(q, 2))); y += [x, g]; m += len(x) + len(g)
            if q < .9: print(f'{i + 1}.{len(L)} {q:.2f}  SAID {l}\n            HEARD {h}')
        T.append(dict(lines=L, end=round(m / SR - min(.3, gap(s[-1])), 3)))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '128k', f'{VOICE_DIR}/s{i + 1}.mp3'], input=np.concatenate(y).tobytes(), check=True)
    json.dump(dict(voice=VOICE, scenes=T), open(TF, 'w'), ensure_ascii=False, indent=0); print('seconds', round(sum(t['end'] for t in T), 1), [t['end'] for t in T])
