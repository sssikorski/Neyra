# Reel 32: The Most Expensive Hour

9:16, 30 fps, DUR32 s. English. The light style (`../neo`). Script 32 in `../PLAN-v2.md`.

## Facts

- Call notes, steps with a person and a date, and the human yes: onwise.ai.
- Calls and messages are called "encrypted", with no post-quantum claim.
- The meeting, people and dates are examples, labelled "Example data".

## Emotional scale

`emotion.json`; the rule is in `../EMOTION-SCALE.md`. The peak is "and it's done."

## Build

Shared tools are in `../kit`, the picture is built with `../neo`. Run from this folder:

```
python ../voice/direct.py . TAKES 1,2,3
python ../voice/pick.py . TAKES WHISPER BASE PICKS32
python ../kit/align.py WHISPER vo/take_a.wav script.txt vo/words_a.json
python ../kit/timeline.py && python ../neo/mk.py
node ../kit/render.mjs --events && node ../kit/render.mjs --layout
node ../kit/render.mjs --part 0/4            # 0..3
sh ../kit/finish.sh OUT.mp4
```
