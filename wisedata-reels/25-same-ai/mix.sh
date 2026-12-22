#!/bin/sh
# usage: sh mix.sh a OUT.mp4
# The voice keeps its own dynamics: light compression, then one fixed gain for the whole reel (no automatic levelling), then a limiter.
F="[1:a]highpass=f=70,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=4500:t=q:w=1.2:g=1.5,acompressor=threshold=-16dB:ratio=1.6:attack=20:release=200,volume=4dB[v];[2:a]volume=-6dB[m];[v][m]amix=inputs=2:normalize=0"
I=$(ffmpeg -hide_banner -i out/video_$1.mp4 -i out/vo_$1.wav -i out/music_$1.wav -filter_complex "$F,ebur128[a]" -map "[a]" -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}')
G=$(awk "BEGIN{print -13.7 - ($I)}"); echo "measured $I LUFS, gain $G dB"
ffmpeg -v error -y -i out/video_$1.mp4 -i out/vo_$1.wav -i out/music_$1.wav -filter_complex "$F,volume=${G}dB,aresample=192000,alimiter=limit=0.80:attack=4:release=80:level=disabled,aresample=48000,alimiter=limit=.79:level=false[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -ar 48000 -b:a 192k -movflags +faststart -shortest "$2"
