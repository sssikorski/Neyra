# Reel 29: Ten Years in Their Head

9:16, 30 fps, about 52 s. English. **Draft on hold:** script and dark-style picture exist, no voice and no video yet; waits for the decision on the light style. Script 29 in `../PLAN-v2.md`.

## Facts

- "Files and Company Brain items are encrypted" and "OnWise answers from your chats, calendar and Company Brain, and shows where the answer came from": onwise.ai.
- It keeps what is in the company's files, chats and meetings; it does not read a person's mind. The reel shows deals, decisions and reasons being saved, not copied from a head.
- Clients, dates and habits are examples, labelled "Example data".

## Emotional scale

`emotion.json`; the rule is in `../EMOTION-SCALE.md`. The peak is "and you mean it."

## Build

Shared tools are in `../kit`. Run from this folder:

```
python ../voice/direct.py . TAKES 1,2,3,4
python ../voice/pick.py . TAKES WHISPER BASE PICKS29
python ../kit/align.py WHISPER vo/take_a.wav script.txt vo/words_a.json
python ../kit/timeline.py && python ../kit/mk.py
node ../kit/render.mjs --events && node ../kit/render.mjs --layout
node ../kit/render.mjs --part 0/4            # 0..3
sh ../kit/finish.sh OUT.mp4
```
