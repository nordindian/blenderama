# How Solar Panels Get Installed (stick-figure explainer)

`solar_panels_stickman.mp4`: 1:46, 1920x1080, 24 fps, narrated, with a caption track (also in the `.srt`).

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

| File | What it does |
| --- | --- |
| `scenes.py` | The nine scenes; edit this to change the story |
| `rig.py` | Stick-figure rig (two-bone IK), labels, camera, keyframe baking |
| `build.py` | Scene durations, render settings, saves the `.blend` |
| `audio.py` | Mixes the voice-over with synthesised music and effects |

## Credits

Voice: ElevenLabs (elevenlabs.io), voice "David - Clear, Friendly Explainer". Generated on the free plan,
which ElevenLabs says is for non-commercial use with attribution:
https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform
Music and effects are synthesised by `audio.py`.
