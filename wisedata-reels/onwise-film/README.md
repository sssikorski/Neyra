# OnWise, the film for the website

One script and one voice, two layouts, 30 fps, light theme, the agents of `../neo` and the interface; no people.

| File | Size | For |
|---|---|---|
| `OnWise_Film_desktop_2560x1440.mp4` | 16:9 | desktop |
| `OnWise_Film_mobile_1320x2868.mp4` | iPhone 18 Pro Max screen | phones |

`embed.html` shows how to put both on the page: the browser takes the vertical one on screens up to 767 px wide.
All companies, people and sums are invented and labelled "Example data". Facts: onwise.ai (home, product, network, security), read on 22 December 2026.

The script and the emotional scale: `emotion.json` (feeling, strength 1–9, pace, pause, delivery).

## Build

```
python ../voice/direct.py onwise-film TAKES 1,2,3 IDS MODEL   # voice takes, from ..
python ../voice/pick.py . TAKES WHISPER BASE
python ../kit/align.py WHISPER vo/take_a.wav script.txt vo/words_a.json
python ../kit/timeline.py && python mk.py                     # edit body.js, not scene.js
SIZE=2560x1440 node ../kit/render.mjs --events
sh render.sh a   # desktop
sh render.sh m   # phone
```
