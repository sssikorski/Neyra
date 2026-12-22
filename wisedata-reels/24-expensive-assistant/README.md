# Reel 24: The Most Expensive Assistant (OnWise)

9:16, 30 fps, 56.8 s. English. Script 24 in `../PLAN-v2.md`.

**What the client buys:** a company that keeps moving when the owner puts the phone down. OnWise is how they get it.

One story: the owner asks the owner for two weeks off. Early on the request is stamped "Declined"; on the end card the same form comes back "Approved".

When the voice says "the day you stop", the picture and the music stop too.

## Facts

- An AI lead for each department, overnight work, a decision list with money and risk first, Approve and Challenge: onwise.ai, product page.
- Paying and signing always wait for a person: onwise.ai, home page.
- Free diagnosis in two minutes: wisedata.sg, home page.
- Work that runs while everyone is away needs the company's own node (wisedata.sg).
- 47 messages, 3 decisions, S$14,000 and all company names are examples, labelled "Example data".

## Build

```
python voiceover.py 1 PART.txt PART.wav     # lines 1-5 and 6-12 were recorded apart, then joined into vo/take_a.wav
python align.py WHISPER vo/take_a.wav script.txt vo/words_a.json
python timeline.py && python mk.py          # body.js + drawing kit -> scene.js
node render.mjs --events && node render.mjs --layout
node render.mjs --part 0/4                  # 0..3, then join
python music.py a && sh mix.sh a OUT.mp4
```
