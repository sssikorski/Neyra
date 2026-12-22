# Reel 22 — Your Whole Company, in One Chat (OnWise, all in one)

`WiseData_Reel22_AllInOne_1080x1920.mp4`: 9:16, 1080×1920, 30 fps, 54 s. Script 22 from `../PLAN-v2.md`.

One line, "Find us a buyer in Jakarta", sets the whole company to work: the CEO agent, the departments, the network, the call, the contract, the negotiation and the signature. The OnWise interface is redrawn as vectors. All companies, people and sums are invented and labelled "Example data".

## Voice

The narrator of Reel 10, continued by Qwen3-TTS Base (Apache 2.0) from `../10-contract/vo/take.wav`, which is itself synthetic. `vo/take.wav` is the approved take; running the model again gives a different one.

## Build

```
python voiceover.py 1 vo/take.wav   # only for a new take
python align.py                     # vo/words.json
python timeline.py                  # timeline.json, out/vo_track.wav
python mk.py                        # body.js + the 09-onwise-ui drawing kit -> scene.js
node render.mjs --events            # events.json
python music.py                     # out/music_sfx.wav
node render.mjs --layout            # text collisions and overflow
for i in 0 1 2 3; do node render.mjs --part $i/4 & done; wait
printf "file part_%s.mp4\n" 0 1 2 3 > out/l.txt
ffmpeg -y -f concat -i out/l.txt -c copy out/video_silent.mp4
sh mix.sh WiseData_Reel22_AllInOne_1080x1920.mp4
```

Edit `body.js`, not `scene.js`.
