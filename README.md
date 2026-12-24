# InfoCapsule4U animation

Characters, scenes and voice timing for the InfoCapsule4U YouTube channel. This branch holds only the animation; it shares no history with the Blender source on `main`.

| Path | What it is |
| --- | --- |
| `engine/lib.js` | Cast and props: heads, limbs, rider and scooter, e-rickshaw with driver and passenger, hooded stranger, phone, hands, streets, rooms. Solar cast: Raju, the angry bill, sun, wallet, houses, panels, net meter |
| `engine/core.js` | Timing helpers, word-by-word captions, final grade |
| `engine/tts.py` | Voice (Sarvam AI), checked by transcribing it back, and word timing |
| `engine/render.js` | Frames in headless Chromium, encoded with ffmpeg |
| `episodes/<name>/` | `script.json` (words), `scenes.js` (pictures), `timing.json`, `voice/` |
| `STYLE.md` | House style |

Episodes: `ev_kill_switch_v1` (first Short, needs its own `script.json` format), `ev_kill_switch_v2` (Short, 1080x1920), `solar_hisaab` (long video, 1920x1080). `UPLOAD.md` in an episode has its title, description and sources.

    SARVAM_API_KEY=... python3 engine/tts.py <episode>            # only when the words change
    node engine/render.js <episode> stills 1.5,7 work/still       # look at single frames
    node engine/render.js <episode> video                         # writes work/<episode>.mp4

Needs Node with Playwright (Chromium), Python 3 with numpy, and ffmpeg. The API key is read from the environment and never stored.
Font: Baloo 2, SIL Open Font License (`fonts/Baloo2-OFL.txt`).
