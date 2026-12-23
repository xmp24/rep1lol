#!/bin/bash
# clave.sh N [archivo] -> hoja solo con fotogramas clave (barato) en out/kN.jpg
cd /home/claude/p120; F=${2:-out/v$1.mp4}
ffmpeg -v error -y -skip_frame nokey -i $F -vf "select='isnan(prev_selected_t)+gte(t-prev_selected_t,${3:-0.95})',scale=216:-1,tile=${4:-10x4}" -fps_mode vfr -frames:v 1 -q:v 3 out/k$1.jpg
