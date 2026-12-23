# How Solar Panels Get Installed (stick-figure explainer)

`solar_panels_stickman.mp4`: 1:46, 1920x1080, 24 fps, narrated, with a caption track (also in the `.srt`).

`solar_panels_stickman_hindi.mp4`: 2:43, Hindi narration and labels, no background music (sound effects only),
ending with a request to subscribe to InfoCapsule4U.

`solar_india_shorts_hindi.mp4`: 1:59, 1080x1920 for YouTube Shorts, Hindi, rewritten for India: flat concrete roof,
PM Surya Ghar application, DISCOM approval, earthing and lightning arrester, net meter, subsidy in rupees. Captions are burned in.

`solar_hisaab_hindi.mp4`: 5:01, 1920x1080, Hindi: how many kW a New Delhi home needs, cost, subsidy, and break-even for
100% home use and for half sold to the grid (figures as of December 2026). No background music; caption track included.

**`hisaab_v2/`**: the same subject made again as a story, 4:20, 30 fps, with music, in two versions for an audience test, with and without the stickman.
`hisaab_v2/solar_hisaab_short_hindi.mp4` is the YouTube Short of it (1080x1920, 58 s): 3 kW or 5 kW?
It has its own [README](hisaab_v2/README.md) and [sources](hisaab_v2/SOURCES.md), and corrects some figures of the video above.

`ev_cell_telugu_short.mp4` (1:27) and `ev_cell_hindi_short.mp4` (1:32): 1080x1920 Shorts, how an EV battery cell is made. Captions are burned in.

`ev_pack_telugu.mp4` (4:55) and `ev_pack_hindi.mp4` (5:11): 1920x1080, how a whole EV battery pack is made. Captions are in the `.srt` files.

The animation is authored in Python and baked to normal keyframes, so `solar_panels_stickman.blend`
opens and plays in stock Blender without these scripts.

## Rebuild

With a software (no-GPU) renderer Blender may crash after a few hundred frames; run `render.py` again and it resumes.

Needs Python 3.13, `ffmpeg`, the Inter font (path in `build.py`), and `pip install bpy==5.3.1 numpy`.
On a headless Linux box also install `libegl1 libgl1-mesa-dri`.

    python build.py solar_panels_stickman.blend          # also writes the timing .json
    python render.py solar_panels_stickman.blend frames 1-2545
    python audio.py solar_panels_stickman.json mix.wav
    python captions.py solar_panels_stickman.json solar_panels_stickman.srt
    ffmpeg -framerate 24 -i frames/%05d.jpg -i mix.wav -i solar_panels_stickman.srt \
      -map 0:v -map 1:a -map 2:s -c:v libx264 -crf 18 -pix_fmt yuv420p -af loudnorm=I=-16:TP=-1.5 \
      -ar 48000 -c:a aac -b:a 160k -c:s mov_text -metadata:s:s:0 language=eng -shortest -movflags +faststart \
      solar_panels_stickman.mp4

For the Hindi version, also `pip install uharfbuzz fonttools`, then use the same steps with these changes:

    python build.py solar_panels_stickman_hindi.blend hi
    python render.py solar_panels_stickman_hindi.blend frames_hi 1-3902
    python audio.py solar_panels_stickman_hindi.json mix_hi.wav --no-music
    python captions.py solar_panels_stickman_hindi.json solar_panels_stickman_hindi.srt hi

For the vertical India version (it has its own scenes in `build_india.py`):

    python build_india.py solar_india_shorts_hindi.blend
    python render.py solar_india_shorts_hindi.blend frames_in 1-2850
    python audio.py solar_india_shorts_hindi.json mix_in.wav --no-music

For the long cost video (`hisaab_script.py` holds the words, `build_hisaab.py` the scenes):

    python tts_hisaab.py voice_cache                     # only to change the voice; needs a Sarvam AI key
    python build_hisaab.py solar_hisaab_hindi.blend      # also writes the .json and .srt
    python render.py solar_hisaab_hindi.blend frames_h 1-7236 2x
    python audio.py solar_hisaab_hindi.json mix_h.wav --no-music

For the battery videos in Telugu and Hindi (`cell_*_script.py`/`pack_*_script.py` hold the words and, for Hindi, the labels;
`build_*_te.py` the scenes for both languages; `factory.py` what they share), also `pip install uharfbuzz fonttools skia-pathops`:

    python tts_te.py cell_te_script voice_cell_te cache  # only to change the voice; needs a Sarvam AI key
    python build_cell_te.py cell.blend                   # the Short, 2,089 frames
    python build_pack_te.py pack.blend                   # the long video, 7,070 frames; add e.g. 4,5,6 to build only those scenes
    python build_cell_te.py cell_hi.blend hi             # the Hindi Short, 2,209 frames; also build_pack_te.py pack_hi.blend hi, 7,460 frames
    python render.py cell.blend frames_c 1-2089 2x
    python audio.py cell.json mix_c.wav --no-music

| File | What it does |
| --- | --- |
| `scenes.py` | The scenes (the tenth, the subscribe request, is Hindi only); edit this to change the story |
| `rig.py` | Stick-figure rig (two-bone IK), labels, camera, keyframe baking |
| `build.py` | Scene durations, render settings, saves the `.blend` |
| `build_india.py` | The vertical India version: scenes, captions, timing |
| `hisaab_script.py`, `build_hisaab.py`, `tts_hisaab.py` | The long cost video: words, scenes, voice |
| `factory.py`, `build_cell_te.py`, `build_pack_te.py` | The battery videos: shared parts, Short, long video |
| `lang_hi.py` | Hindi labels, captions and timing |
| `audio.py` | Mixes the voice-over with synthesised music and effects |

## Credits

Voice: ElevenLabs (elevenlabs.io), voices "David - Clear, Friendly Explainer" (English) and "Akash" (Hindi). Generated on the free plan,
which ElevenLabs says is for non-commercial use with attribution:
https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform
`voice_hisaab/`: Sarvam AI (sarvam.ai), model bulbul:v3, voice "shubh"; terms: https://www.sarvam.ai/terms-of-service
`voice_cell_te/`, `voice_pack_te/`, `voice_cell_hi/`, `voice_pack_hi/`: Sarvam AI, model bulbul:v4-flash; the voices are named in the script files; same terms.
One phrase in `voice_pack_hi/s11.mp3` was recorded again by hand, so running `tts_te.py` for that video would undo it.
Music and effects are synthesised by `audio.py`.
Hindi labels use Mukta ExtraBold, under the SIL Open Font License (`fonts/Mukta-OFL.txt`).
Telugu labels use Baloo Tammudu 2 ExtraBold, under the same licence (`fonts/BalooTammudu2-LICENSE.txt`).

## Sources for the cost video

Break-even is simple payback (what you pay divided by yearly saving), for 500 units a month and a 4 kW sanctioned load.
The split of the cost into panels, inverter and so on is an estimate; the total is the Delhi portal's.

- Subsidies, free 3 kW scheme, APPC example: https://solar.delhi.gov.in/public/assets/solar/delhi_solar_energy_policy_2023_second_amendment.pdf
- Worked bills: https://solar.delhi.gov.in/public/assets/solar/for-more-information.pdf
- Cost per kW: https://solar.delhi.gov.in/solar/calculator
- Units per kW, roof area, inverter life: https://www.bsesdelhi.com/documents/55701/1611949183/RTS_FAQ_Sep25.pdf
- Tariff: https://www.derc.gov.in/sites/default/files/Press%20Release%202022%20Eng%2030.09.2021.pdf
- Fuel surcharge: https://www.derc.gov.in/sites/default/files/FPPAS%20FINAL_0.pdf

## Sources for the battery videos

All are simplified: real lines differ by maker and cell type, 400 V and the 216-cell pack are examples, and the "wedding" of car and
battery is a joke.

- Cell steps: https://www.batterydesign.net/manufacture/cell-manufacturing/battery-cell-manufacturing-process/
- Module and pack steps: https://www.batterydesign.net/battery-module-manufacturing-assembly-and-test-process-flow/ and
  https://www.batterydesign.net/battery-pack-assembly-bill-of-process/
- 18 modules of 12 cells, one hour for a 50 kWh pack: https://www.batterydesign.net/battery-assembly-times/
- Production guides for cells and for modules and packs by PEM of RWTH Aachen University and VDMA
