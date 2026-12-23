# Photorealistic test for Raju E02 (still pictures only)

Everything is modelled, shaded and lit in `room.py`; no photos and no downloaded models. The bill and the remote's display are drawn by `tex.js` (Playwright), the sky is the city HDRI that comes with Blender. The bill is an invented example.

    python room.py OUT.png 1080 1920 80 hero     # or: close, toy

Measured on 4 CPU cores without a GPU: 380 s for a 1080x1920 picture with 80 samples, 60 s for 720x1280 with 24 samples, including building the scene.
