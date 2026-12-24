# Raju and the AC – a clay skit without words (YouTube Short, 9:16, 46 s)

Everything is made in Python: Raju, the room, the pigeon and the electricity meter are 3D clay models drawn by Blender's Cycles, 12 pictures a second like a stop-motion film. The style is inspired by classic clay animation for children; the characters, set, sounds and jokes are our own.

| File | What it does |
|---|---|
| `Raju_AC_clay_short.mp4` | the finished film, 1080×1920 |
| `puppet.py` | the Raju puppet: poses, faces, mouths, hands |
| `stage.py` | room, AC, door, bill, meter, remote, ice, snow, pigeon |
| `skit.py` | timeline and cameras: `python skit.py OUT 720 1280 8 all` (or `0/4` … `3/4` in parallel) |
| `voice.py`, `voice/` | the gibberish lines (Sarvam AI voice) |
| `mix.py` | effects and an original tune made from numbers, plus the mix: `python mix.py mix.wav` |
| `cards.js` | the bill, the end board and the subscribe pop-up |
| `final.sh` | puts pictures and sound together |

The voice is AI-made. The 24 °C advice: https://pib.gov.in/PressReleasePage.aspx?PRID=1537124
