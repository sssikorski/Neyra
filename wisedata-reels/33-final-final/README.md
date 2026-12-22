# Reel 33: The Most Dangerous File

9:16, 30 fps, 50.2 s. English. The dark style (`../neo`). Script 33 in `../PLAN-v2.md`.

## Facts

- File versions, search over company material, access by permission, encryption on the device before a file moves: the Ghostdrive pages on wisedata.sg.
- "Hybrid post-quantum" is said only about the key of a shared file.
- The contract and the file names are examples, labelled "Example data".

## Emotional scale

`emotion.json`; the rule is in `../EMOTION-SCALE.md`. The peak is "The right one."

## Build

Shared tools are in `../kit`, the picture is built with `../neo`. Run from this folder:

```
python ../voice/direct.py . TAKES 1,2,3
python ../voice/pick.py . TAKES WHISPER BASE
python ../kit/align.py WHISPER vo/take_a.wav script.txt vo/words_a.json
python ../kit/timeline.py && python ../neo/mk.py
node ../kit/render.mjs --events && node ../kit/render.mjs --layout
node ../kit/render.mjs --part 0/4            # 0..3
sh ../kit/finish.sh OUT.mp4
```
