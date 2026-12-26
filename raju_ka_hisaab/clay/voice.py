# SPDX-License-Identifier: GPL-3.0-or-later
"""python voice.py [--estimate]  - Raju's gibberish, said by the series voice (Sarvam AI), one wav a line in voice/. Nothing is sent twice; the key comes from SARVAM_API_KEY or a proxy and is never shown."""
import base64, json, os, subprocess, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); D = HERE + '/voice'; CAP = 400
LINES = dict(hot='उफ़्फ़! बा बा बा बा! गरमू गरमू गरमू!', oho='ओहो? टीकू टीकू? आहा!', beep='टिक टिक टिक टिक! ही ही ही!', joy='आहाहाहा! फुर्रर्र! ठंडू ठंडू ठंडू!', cold='ब्रर्रर्र! टु टु टु टु! कड़ कड़ कड़!', coo='गुटर गूँ! गुटर गूँ?', stuck='म्म्म्म! म्म्म्म?', bill='ऐं? टीकू टीकू? बा बा?', yell='आआआआआ! बिलू बिलू बिलू!', phew='आहहह! मज़ू मज़ू!', wink='टिंगू!')
def fetch(k):
    f = f'{D}/{k}.wav'
    if not os.path.exists(f):
        h = {'Content-Type': 'application/json', **({'api-subscription-key': os.environ['SARVAM_API_KEY']} if os.environ.get('SARVAM_API_KEY') else {})}; q = dict(text=LINES[k], target_language_code='hi-IN', model='bulbul:v3', speaker='mohit', pace=1.05, temperature=1.0, speech_sample_rate=24000)
        for a in range(4):
            try: b = base64.b64decode(json.load(urllib.request.urlopen(urllib.request.Request('https://api.sarvam.ai/text-to-speech', json.dumps(q).encode(), h), timeout=60))['audios'][0]); break
            except OSError as e:
                if a == 3: raise SystemExit(f'Sarvam: {e}')
                time.sleep(3 * a + 2)
        open(f, 'wb').write(b)
    return k, float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
if __name__ == '__main__':
    os.makedirs(D, exist_ok=True); n = sum(len(t) for k, t in LINES.items() if not os.path.exists(f'{D}/{k}.wav')); print(n, 'characters to send, cap', CAP)
    if '--estimate' in sys.argv or n > CAP: sys.exit()
    with ThreadPoolExecutor(3) as ex: print(list(ex.map(fetch, LINES)))
