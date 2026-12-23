# Spring style: the house style of OnWise reels

First made as the film `../onwise-agent`; this kit brings it to 9:16 reels with a voice. White, 1080x1920, 60 fps, motion blur.

- **The words are the stage.** `TEXT` in a reel's `body.js` holds the script cut into phrases; every word rises when it is said. There are no captions besides them. The build stops if a phrase differs from the recorded words.
- **One or two things under the words, and they turn into each other** (`morph`): a call becomes notes, notes become steps, steps become a tick. No scene cuts.
- **Everything moves on springs** (`spr`, `tr`), nothing starts or stops with a jerk.
- **The agent** falls in when OnWise is first named, then travels through the whole reel. Always black, always one shape; only place, size, turn, eyes and symbols change.
- **People** appear only where the story needs them, never on the last screen.
- **Last screen:** OnWise, one agent, the line that is said, onwise.ai.

## Build (from a reel's folder)

```
python ../kit/align.py WHISPER vo/take_a.wav script.txt vo/words_a.json && python ../kit/timeline.py
python ../spring/mk.py && node ../kit/render.mjs --events && node ../kit/render.mjs --layout
FPS=60 node ../kit/render.mjs --part 0/4            # 0..3
sh ../kit/finish.sh OUT.mp4
```

## Dark theme

Reels for Wise Data, Wise Office and Ghostdrive put `//THEME night` at the top of `body.js`. `night.js` then translates every colour, gives agents and people a rim of light and ends on the Wise Data logo and wisedata.sg. The scenes are written the same way as for the light theme. First used in `../35-already-written`.
