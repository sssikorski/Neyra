#!/bin/sh
# sh render.sh a|m : 60 fps, four parts, join, mix, checks. out/vo_a.wav is silence: this film has no voice.
set -e
[ "$1" = m ] && Z=1320x2868 N=OnWise_Agent_mobile_1320x2868_60fps || Z=2560x1440 N=OnWise_Agent_desktop_2560x1440_60fps
mkdir -p out/$1; for i in 0 1 2 3; do FPS=60 SIZE=$Z OUT=out/$1 node ../kit/render.mjs --variant $1 --part $i/4 > out/$1/r$i.log 2>&1 & done; wait
[ -f out/music_a.wav ] && [ out/music_a.wav -nt events_a.json ] || python3 ../kit/music.py a
printf "file 'part_%s.mp4'\n" 0 1 2 3 > out/$1/l.lst; ffmpeg -v error -y -f concat -i out/$1/l.lst -c copy out/video_a.mp4; sh ../kit/mix.sh a $N.mp4
ffmpeg -hide_banner -i $N.mp4 -vf "scale=320:-2,blackdetect=d=.1:pix_th=.03" -af ebur128=peak=true -f null - 2>&1 | tr '\r' '\n' > out/$1/q.txt
grep -oE 'black_start: ?[0-9.]+' out/$1/q.txt || echo "no black"; tail -n 14 out/$1/q.txt | grep -E 'I:|Peak:'; ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,duration,nb_frames -of csv=p=0 $N.mp4; ls -la $N.mp4
