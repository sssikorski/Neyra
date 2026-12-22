# Reel 23: Two Salaries for Nothing (Wise Office)

9:16, 30 fps, 55.8 s (A), 51.6 s (B), 53.3 s (C). English. Script 23 in `../PLAN-v2.md`.

Three openings, one body. Post all three and keep the one people watch past second 3:

- **A** "If you have twenty people in your office, you may be paying two full salaries for nothing."
- **B** "Give us the one task your team hates."
- **C** "The most expensive thing in your office is the hour everyone loses."

## Facts on screen

- 66 minutes a day and 1,000 people asked: Notion survey of full-time office workers in Singapore, their own estimates. The source line is on screen.
- 110 hours a week is our arithmetic: 66 min × 5 days × 20 people. Two 44-hour weeks are 88 hours.
- 90 pages to 2, the score of 85 and the before/after report come from wisedata.sg. The 78 and 92 scores and all documents are examples and are labelled "Example data".
- The before/after cards say "Your number": we do not promise a result we have not measured.

## Build

```
python voiceover.py 1 script.txt vo/take_a.wav      # same for hook_b.txt, hook_c.txt
python align.py WHISPER vo/take_a.wav script.txt vo/words_a.json
python timeline.py                                  # one clock for all three versions
python mk.py                                        # body.js + drawing kit -> scene.js
node render.mjs --events --variant a                # a, b, c
node render.mjs --layout --variant a --part 0/4
node render.mjs --variant a --range 0-450 --out x.mp4
python music.py a && sh mix.sh a OUT.mp4
```

After the second line the frames are identical, so B and C reuse the body rendered for A.
