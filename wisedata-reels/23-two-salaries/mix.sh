#!/bin/sh
# usage: sh mix.sh a|b|c OUT.mp4
# voice kept natural: gentle compression, no echo
ffmpeg -v error -y -i out/video_$1.mp4 -i out/vo_$1.wav -i out/music_$1.wav -filter_complex "[1:a]highpass=f=70,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=4500:t=q:w=1.2:g=1.5,acompressor=threshold=-22dB:ratio=2:attack=15:release=180:makeup=1.5,volume=4dB[v];[2:a]volume=-6dB[m];[v][m]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.80:level=disabled,aresample=48000,alimiter=limit=.78:level=false[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -ar 48000 -b:a 192k -movflags +faststart -shortest "$2"
