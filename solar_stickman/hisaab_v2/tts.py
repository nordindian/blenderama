# SPDX-License-Identifier: GPL-3.0-or-later
"""python tts.py   - narration with Sarvam AI (bulbul:v3, voice "shubh", as in the first video). Writes voice/sN.mp3 and voice/timing.json.
Lines that exist in the first video are cut out of ../voice_hisaab. New lines are cached in WORK/tts, so nothing is paid for twice.
The key is read from the environment variable SARVAM_API_KEY (or added by a proxy); it is never stored."""
import base64, difflib, hashlib, json, os, re, subprocess, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from config import HERE, SHORT, VOICE_DIR, WORK
if SHORT: from short_script import S
else: from script import S
sys.path.insert(1, os.path.dirname(HERE))
import hisaab_script as old
SR = 24000; C = os.path.join(WORK, 'tts'); os.makedirs(C, exist_ok=True); os.makedirs(VOICE_DIR, exist_ok=True)
VOICE = dict(target_language_code='hi-IN', model='bulbul:v3', speaker='shubh', pace=.95, speech_sample_rate=SR)
OLD_T = json.load(open(f'{HERE}/../voice_hisaab/timing.json')); OLD = {a: (i, j) for i, s in enumerate(old.S) for j, (a, _) in enumerate(s)}; CUT = f'{HERE}/../voice_hisaab', .12
if SHORT:                                       # the Short reuses lines of the long video
    import script; OLD_T = json.load(open(f'{HERE}/voice/timing.json')); OLD = {l[0]: (i, j) for i, s in enumerate(script.S) for j, l in enumerate(s)}; CUT = f'{HERE}/voice', .10
TAKES = {'बारह से भाग दिया, तो औसत निकला, महीने की पाँच सौ यूनिट।': 1, 'क्या ये खर्च करना समझदारी है?': 1}                                      # {spoken line: n} asks for another take of a line that came out badly
def pcm(f, *a): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, *a, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32)
def head(): return {'Content-Type': 'application/json', **({'api-subscription-key': os.environ['SARVAM_API_KEY']} if os.environ.get('SARVAM_API_KEY') else {})}
def say(line):
    s, _, opt = (*line, {})[:3]; f = None
    if s in OLD:
        i, j = OLD[s]; P = OLD_T[i]; x = pcm(f'{CUT[0]}/s{i + 1}.mp3'); x = x[int(P[j] * SR):int((P[j + 1] - (CUT[1] if j + 2 < len(P) else 0)) * SR)]
    else:
        v = {**VOICE, **opt}; f = f'{C}/{hashlib.sha1(json.dumps([s, v, TAKES.get(s, 0)], sort_keys=True).encode()).hexdigest()[:16]}.wav'
        for a in range(5):
            if os.path.exists(f): break
            try: open(f, 'wb').write(base64.b64decode(json.load(urllib.request.urlopen(urllib.request.Request('https://api.sarvam.ai/text-to-speech', json.dumps(dict(text=s, **v)).encode(), head()), timeout=60))['audios'][0]))
            except urllib.error.HTTPError as e:
                if e.code not in (429, 500, 502, 503) or a == 4: raise SystemExit(f'{e.code} {e.read()[:300]}')
                time.sleep(3 * (a + 1))
        x = pcm(f)
    on = np.flatnonzero(np.abs(x) > .012); x = x[max(0, on[0] - SR // 40):min(len(x), on[-1] + SR // 12)].copy(); x *= .1 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)); k = SR // 200; x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k)
    return x, f
def heard(f):
    if not f: return None
    if not os.path.exists(f + '.txt'):
        k = ['-H', 'api-subscription-key: ' + os.environ['SARVAM_API_KEY']] if os.environ.get('SARVAM_API_KEY') else []
        r = subprocess.run(['curl', '-sS', '-m', '50', 'https://api.sarvam.ai/speech-to-text', *k, '-F', f'file=@{f};type=audio/wav', '-F', 'model=saarika:v2.5', '-F', 'language_code=hi-IN'], capture_output=True, text=True).stdout
        try: open(f + '.txt', 'w').write(json.loads(r)['transcript'])
        except (ValueError, KeyError): return '? ' + r[:100]
    return open(f + '.txt').read()
def gap(s): return .10 if s.endswith(',') else .42 if s.endswith('...') else .26
if __name__ == '__main__':
    with ThreadPoolExecutor(3) as ex: parts = [list(ex.map(say, s)) for s in S]; H = list(ex.map(heard, [f for p in parts for _, f in p]))
    k = lambda s: re.sub(r'[^\u0900-\u093b\u093d-\u097f]', '', s); T = []; n_old = n_new = 0; h = iter(H)
    for i, p in enumerate(parts):
        P = []; y = []; n = 0
        for (x, f), l in zip(p, S[i]):
            t = next(h); g = np.zeros(int(SR * gap(l[0])), np.float32); P.append(round(n / SR, 3)); y += [x, g]; n += len(x) + len(g); n_old += f is None; n_new += f is not None
            q = difflib.SequenceMatcher(None, k(l[0]), k(t)).ratio() if t else 1; print(f'{i + 1}.{len(P)} {len(x) / SR:4.1f}s', 'reused' if not f else f'{q:.2f}' + (f'  SAID {l[0]} | HEARD {t}' if q < .93 else ''))
        P.append(round((n - len(g)) / SR, 3)); T.append(P)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '160k', f'{VOICE_DIR}/s{i + 1}.mp3'], input=np.concatenate(y).tobytes(), check=True)
    json.dump(T, open(f'{VOICE_DIR}/timing.json', 'w')); print('seconds', round(sum(p[-1] for p in T), 1), [p[-1] for p in T], 'reused', n_old, 'new', n_new, 'new characters', sum(len(l[0]) for s in S for l in s if l[0] not in OLD))
