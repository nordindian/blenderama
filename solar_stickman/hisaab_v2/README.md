# Raju's solar sum, version 2

The Hindi solar cost video `../solar_hisaab_hindi.mp4`, made again as a story. The first version is untouched.
Everything (pictures, movement, music, effects, subtitles) comes from the Python files here; the voice is Sarvam AI, `bulbul:v3`, "shubh", the same as before.

| Film | |
| --- | --- |
| `solar_hisaab_v2_A_raju.mp4` | Version A, with Raju |
| `solar_hisaab_v2_B_no_raju.mp4` | Version B, the control: same scenes, words, timing, music, effects, camera and numbers, without the character |
| `solar_hisaab_v2_hindi.srt` | Hindi subtitles for both |
| `solar_hisaab_v2_thumbnail.jpg` | Thumbnail, 1280x720 |
| [SOURCES.md](SOURCES.md) | Where every figure comes from, what was corrected, what is uncertain |

## Make it

Python 3.13 and ffmpeg; no Blender installation and no graphics card needed (headless Linux: also `apt install libegl1 libgl1-mesa-dri`).

```bash
pip install bpy==5.3.1 numpy uharfbuzz fonttools skia-pathops pillow
```

```bash
python make.py all --raju both
```

This takes hours on a small machine without a graphics card. Finished scenes are kept in `work/` under a hash of their content: an interrupted render
goes on where it stopped, and after a change only the scenes that look different are drawn again. Single steps:

```bash
python make.py build && python make.py preview --scenes 12 --raju on
```

```bash
python make.py render --scenes 12 --raju off
```

`python make.py --help` lists all steps. The switch between the versions is `SHOW_RAJU` in `config.py` (or the environment variable, or `--raju`).
Both are drawn from the same `.blend`: objects whose name contains `raju.` are left out for version B. Bill, wallet and light bulb stay, so B still makes sense.
With `--raju both`, B is A with the area around Raju and his shadow drawn again without him, which saves about two thirds of the time for B.
The published version B was drawn completely without him (`make.py render --raju off`): an early build of the quick method left a scrap of his shadow behind on the roof in scene 6.
That is fixed, but `--raju on` followed by `--raju off` remains the method with nothing to check.

The voice is only needed again if the words change:

```bash
SARVAM_API_KEY=... python tts.py
```

The key is read from the environment and never stored. Lines that already exist are reused.

## The vertical Short

`solar_hisaab_short_hindi.mp4` (1080x1920, under a minute, captions in the picture) is made by the same code with `SHORT=1`: narration in `short_script.py`,
scenes in `short_story.py`, voice in `voice_short/`. Both homes stand on what they cost, drawn to scale; the amounts come from `finance.py`.

```bash
SHORT=1 python make.py all --raju on
```

## Files

| File | What it holds |
| --- | --- |
| `script.py` | The complete narration and its subtitles, 16 scenes |
| `finance.py` | The model behind every number; `python finance.py` prints and checks it |
| `story.py` | The scenes: acting, camera, labels, sound cues. Edit this to change the film |
| `raju.py` | Raju: planted footsteps, hands, eyes, brows, blinking, lips that follow the voice |
| `world.py` | Reusable set: Indian homes, roofs, panels, street, room, meters, bill, wallet, coins, sky |
| `core.py` | Camera shots, labels, cards, charts, baking |
| `sound.py` | Original music and all effects, made from numbers; mix at -14 LUFS |
| `build.py`, `draw.py`, `make.py` | Scenes to `.blend`, `.blend` to pictures, pictures to films |
| `config.py`, `tts.py`, `voice/` | Settings; voice generation; finished narration with timing |

`../rig.py` (labels, limbs, baking) and `../fonts/Mukta-ExtraBold.ttf` (SIL Open Font License) are shared with the older videos.

## The audience test

- Use the same title, thumbnail, description and length of test for both, and split viewers at random. If one goes up later or to other viewers, the difference
  may come from that and not from Raju. The thumbnail shows Raju: for B, either use it for both or use a neutral one for both.
- Compare the retention curves scene by scene, average view duration and, if you ask, two or three questions about the content.
- With few viewers the difference will mostly be chance.
- Raju fills space on the left. In B it stays empty on purpose: moving the camera or labels would change more than one thing.

## Credits

Voice: Sarvam AI (sarvam.ai), terms: https://www.sarvam.ai/terms-of-service. Music and effects: made by `sound.py`, no samples.
