# Reel 28: Don’t Buy AI

9:16, 30 fps, LEN28 s. English. The first reel in the light style (`../neo`). Script 28 in `../PLAN-v2.md`.

## Facts

- The steps follow wisedata.sg/how-we-measure: a written baseline, one workflow, like-for-like tasks, people review the result, then expand, change or stop.
- The price of a pilot is not mentioned: only the diagnosis is called free.
- 14 h, 3 h, 3 people and 5 mistakes are examples, labelled "Example data"; Wise Data publishes no customer results yet.

## Emotional scale

`emotion.json`; the rule is in `../EMOTION-SCALE.md`. The peak is "And you show them one page."

## Build

Shared tools are in `../kit`, the picture is built with `../neo`. `body-dark.js` is the unused first version in the dark style. Run from this folder:

```
python ../voice/direct.py . TAKES 1,2,3,4
python ../voice/pick.py . TAKES WHISPER BASE PICKS28
python ../kit/align.py WHISPER vo/take_a.wav script.txt vo/words_a.json
python ../kit/timeline.py && python ../neo/mk.py
node ../kit/render.mjs --events && node ../kit/render.mjs --layout
node ../kit/render.mjs --part 0/4            # 0..3
sh ../kit/finish.sh OUT.mp4
```
