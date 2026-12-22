# Reel 27: The Free Bank

9:16, 30 fps, 50.8 s. English. Script 27 in `../PLAN-v2.md`.

## Facts

- Late payment: Coface APAC Payment Survey 2026, 152 companies in Singapore, average delay 66.3 days (fieldwork March and April 2026). The source line is on screen.
- Finance is an agent department on onwise.ai; agents prepare, a person approves every payment: onwise.ai, wisedata.sg.
- How a reminder reaches a client outside OnWise is not claimed. The picture only shows "Sent".
- "So are you" is a picture of the goal, not a promised result.

## Emotional scale

`emotion.json`; the rule is in `../EMOTION-SCALE.md`. The peak is "and for once, so are you."

## Build

Shared tools are in `../kit`. Run from this folder:

```
python ../voice/direct.py . TAKES 1,2,3,4
python ../voice/pick.py . TAKES WHISPER BASE 
python ../kit/align.py WHISPER vo/take_a.wav script.txt vo/words_a.json
python ../kit/timeline.py && python ../kit/mk.py
node ../kit/render.mjs --events && node ../kit/render.mjs --layout
node ../kit/render.mjs --part 0/4            # 0..3
sh ../kit/finish.sh OUT.mp4
```
