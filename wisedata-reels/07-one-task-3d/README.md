# Reel 07 — One Task. Five Steps. (3D house style)

Wise Office multi-agent run: one task → a plan of up to six steps → agents two at a time →
reviewer (below 85/100 is redone) → private model on encrypted devices → nothing sent until your yes.

This is the upgraded version of the dark premium house style (Reels 01–06): a real three.js
WebGL scene (camera moves, depth, fog, HDR bloom) under the same 2D overlay (top cards, captions,
result, brand). Same approved script and voiceover as `../07-one-task` (style B, rejected).

## Build
```
python3 voiceover.py && python3 timeline.py && python3 music.py
node render.mjs --layout        # layout check
node render.mjs                 # -> out/video_silent.mp4 (~0.22 s/frame)
# mix: see ../06-we-set-it-up/README.md (alimiter 0.80)
```
three.js r170 is vendored in `../vendor/three` (MIT).

## Claims
- Encrypted on your own devices: AES-256-GCM. No post-quantum claim in this reel.
- Reviewer threshold 85/100, up to six steps, two agents at a time: Wise Office behaviour.
