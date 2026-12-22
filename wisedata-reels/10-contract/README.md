# Reel 10 — The Contract That Renewed Itself (Wise Office)

`WiseData_Reel10_Contract_1080x1920.mp4`: 9:16, 1080×1920, 30 fps, 53.5 s. Script 10 from `../PLAN-v2.md`.

The Wise Office interface is redrawn as vectors in the house style. All companies, sums and dates on screen are invented and labelled "Example data".

## Voice

New voice from this reel on: Qwen3-TTS VoiceDesign (Apache 2.0), recorded as one continuous take. The voice is generated from a written description and copies no real person. `vo/take.wav` is the approved take: running the model again gives a different one. Captions and screen events follow word times measured from the recording, and the mix has no echo and only light compression.

## Build

```
python voiceover.py man 1     # only for a new take
python align.py               # vo/take.wav -> vo/words.json
python timeline.py            # timeline.json, out/vo_track.wav
python mk.py                  # body.js + the 09-onwise-ui drawing kit -> scene.js
node render.mjs --events      # events.json
python music.py               # out/music_sfx.wav
node render.mjs --layout      # text collisions and overflow
for i in 0 1 2 3; do node render.mjs --part $i/4 & done; wait
printf "file part_%s.mp4\n" 0 1 2 3 > out/l.txt
ffmpeg -y -f concat -i out/l.txt -c copy out/video_silent.mp4
sh mix.sh WiseData_Reel10_Contract_1080x1920.mp4
```

Edit `body.js`, not `scene.js`.
