#!/bin/bash
# tr.sh ESCENA WxHxS f t1 t2…  -> tar de fotogramas | r f0 f1 -> trozo mp4 ya en códec final
set -e; S=$1; R=$2; M=$3; shift 3; date +%T
PYTHONPATH=. $PY $S $R fr $M "$@" 2>&1 | grep -E "CUADRO|rror|File"; date +%T
if [ $M = f ]; then tar cf s.bin fr; else n=$(($2-$1)); [ $(ls fr | wc -l) = $n ]; ffmpeg -v error -y -framerate 30 -start_number $1 -i fr/%05d.jpg -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -g 60 -bf 2 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -video_track_timescale 30000 s.mp4; mv s.mp4 s.bin; fi
openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in s.bin -out v.bin; split -b 80m v.bin salida/v.bin.; rm k.txt
