#!/bin/sh
# After the four parts are rendered: music, join, mix, checks. Run from a reel's folder: sh ../kit/finish.sh OUT.mp4
set -e
python3 ../kit/music.py a; printf "file 'part_%s.mp4'\n" 0 1 2 3 > out/l.lst; ffmpeg -v error -y -f concat -i out/l.lst -c copy out/video_a.mp4; sh ../kit/mix.sh a "$1"
ffmpeg -hide_banner -i "$1" -vf "scale=270:-2,blackdetect=d=.1:pix_th=.03,freezedetect=n=-55dB:d=1" -af ebur128=peak=true -f null - 2>&1 | tr '\r' '\n' > out/q.txt
grep -oE '(black|freeze)_start: ?[0-9.]+' out/q.txt || echo "no black, no freeze"; tail -n 14 out/q.txt | grep -E 'I:|Peak:'; ffprobe -v error -show_entries stream=codec_type,duration,nb_frames -of csv=p=0 "$1"
