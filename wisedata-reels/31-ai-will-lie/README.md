# Reel 31: AI Will Lie to You

9:16, 30 fps, DUR31 s. English. New characters (`../neo`) in the dark theme. Script 31 in `../PLAN-v2.md`.

## Facts

- One agent writes, another reviews, below 85 the work goes back; nothing is sent or paid without approval: wisedata.sg.
- The report and all numbers are examples, labelled "Example data".

## Emotional scale

`emotion.json`; the rule is in `../EMOTION-SCALE.md`. The peak is "And you are."

## Build

Shared tools are in `../kit`, the picture is built with `../neo`. Run from this folder:

```
python ../voice/direct.py . TAKES 1,2,3
python ../voice/pick.py . TAKES WHISPER BASE PICKS31
python ../kit/align.py WHISPER vo/take_a.wav script.txt vo/words_a.json
python ../kit/timeline.py && python ../neo/mk.py
node ../kit/render.mjs --events && node ../kit/render.mjs --layout
node ../kit/render.mjs --part 0/4            # 0..3
sh ../kit/finish.sh OUT.mp4
```
