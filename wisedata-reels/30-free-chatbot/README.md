# Reel 30: The Free Chatbot

9:16, 30 fps, DUR30 s. English. New characters (`../neo`) in the dark theme. Script 30 in `../PLAN-v2.md`.

## Facts

- 66% and 34%: PagerDuty Shadow AI Survey 2026, 1,250 office professionals in AU, JP, UK and US (https://www.pagerduty.com/blog/ai/shadow-ai-workplace-survey-2026/). Singapore is not in the survey; the source is on screen.
- "Hybrid post-quantum" is said only about shared files.
- The free chatbot is a plain grey window, no real product is shown or named.

## Emotional scale

`emotion.json`; the rule is in `../EMOTION-SCALE.md`. The peak is "And you say, nowhere. It stays right here."

## Build

Shared tools are in `../kit`, the picture is built with `../neo`. Run from this folder:

```
python ../voice/direct.py . TAKES 1,2,3
python ../voice/pick.py . TAKES WHISPER BASE PICKS30
python ../kit/align.py WHISPER vo/take_a.wav script.txt vo/words_a.json
python ../kit/timeline.py && python ../neo/mk.py
node ../kit/render.mjs --events && node ../kit/render.mjs --layout
node ../kit/render.mjs --part 0/4            # 0..3
sh ../kit/finish.sh OUT.mp4
```
