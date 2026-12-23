#!/bin/bash
# hv.sh N [paso] -> hoja del vídeo out/vN.mp4 (o sN) cada <paso> s, en out/hN.jpg ; un hilo, con nice
cd /home/claude/p120; F=out/v$1.mp4; [ -s $F ] || F=out/s$1.mp4
nice -n 15 ffmpeg -v error -y -threads 1 -i $F -vf "fps=1/${2:-1.3},scale=234:-1:flags=area,tile=8x3" -frames:v 1 -q:v 3 out/h$1.jpg
