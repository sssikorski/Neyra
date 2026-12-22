# Reel 26: The Nicer Chair (Wise Office)

9:16, 30 fps, 49 s. English. Script 26 in `../PLAN-v2.md`.

**Big Dream:** a real holiday, and a business that does not hang on one person. The owner on holiday is still working, only from a nicer chair.

The cast of Reel 25 (`human()`, `robot()`, taken from `../25-same-ai/body.js` by `mk.py`) plus the owner's daughter (`girl()`). The sea at sunset is the one warm place in the dark house style: warm light means the dream.

## Facts

- Agents prepare, a reviewer checks, and a person approves every payment and every send to someone new: wisedata.sg.
- Routines that run while everyone is away need the company's own node: wisedata.sg. The script says "hardware you own", and the picture shows it.
- Encrypted files: wisedata.sg.
- "Three decisions and two minutes" is an example, not a measured result. Names and prices are examples, labelled "Example data".
- No statistic is used: the figure on owners who never switch off on holiday could not be traced to its original survey.

## Emotional scale

`emotion.json`; the rule is in `../EMOTION-SCALE.md`. The peak is "And you say no.": the beat has already stopped, the music holds, and the answer comes in silence.

## Build

```
python ../voice/direct.py . TAKES 1,2,3,4    # several directed takes of every line
python ../voice/pick.py . TAKES WHISPER BASE # picks the best takes, writes vo/take_a.wav (final: no=7 job=3 three=7)
python align.py WHISPER vo/take_a.wav script.txt vo/words_a.json
python timeline.py && python mk.py           # body.js + cast + drawing kit -> scene.js
node render.mjs --events && node render.mjs --layout
node render.mjs --part 0/4                   # 0..3, then join
python music.py a && sh mix.sh a OUT.mp4
```
