# Reel 34: Gone by Friday

9:16, 30 fps, 45.6 s. English. The light style (`../neo`). Script 34 in `../PLAN-v2.md`.

## Facts

- The deal card with price, dates and deposit, both sides agreeing, the contract in the chat, signing with Face ID: onwise.ai.
- Chat, deal and document are called "encrypted", with no post-quantum claim.
- Tidal Foods and the amount are examples, labelled "Example data".

## Emotional scale

`emotion.json`; the rule is in `../EMOTION-SCALE.md`. The peak is "and the deal is closed."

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
