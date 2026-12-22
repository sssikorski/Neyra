# Reel 25: You Both Bought the Same AI (Wise Office)

9:16, 30 fps, 59.5 s. English. Script 25 in `../PLAN-v2.md`.

**Big Dream:** become the company competitors cannot copy. Everyone can buy the same AI; what a company has learned is the part nobody can buy.

First reel with a cast: the founder, the competitor, the newest hire and the agent, drawn from shapes in `body.js` (`human()`, `robot()`). Second version of the cast: slim figures in plain suits with one line of light, and agents of dark glass with a lit edge and floating hands. The first, cartoon-like cast was replaced after review; so was the abstract cursor idea in `../25-style-test`.

## Facts

- 56% of CEOs saw neither higher revenue nor lower costs from AI: PwC, 29th Global CEO Survey, January 2026, 4,454 CEOs. The source line is on screen.
- "What the office learns becomes knowledge you can read and correct, so the next task starts from it": wisedata.sg.
- Encrypted files and models on the customer's own hardware: wisedata.sg. True while no outside model is connected.
- The company brain is named Company Brain on onwise.ai.
- "Next year" is a picture of the goal, not a measured result. Names and prices are examples, labelled "Example data".
- No competitor is named. "Still works like it's day one" is about AI without company knowledge, not about one product.

## Emotional scale

`emotion.json` holds what the viewer should feel on each line, how strong, and how the narrator says it. The rule for all reels is in `../EMOTION-SCALE.md`.

## Build

```
python ../voice/direct.py . TAKES 1,2,3      # several directed takes of every line, from emotion.json
python ../voice/pick.py . TAKES WHISPER BASE # picks the best takes, writes vo/take_a.wav (final: day1=3 hook=1)
python align.py WHISPER vo/take_a.wav script.txt vo/words_a.json
python timeline.py && python mk.py          # body.js + drawing kit -> scene.js
node render.mjs --events && node render.mjs --layout
node render.mjs --part 0/4                  # 0..3, then join
python music.py a && sh mix.sh a OUT.mp4
```
