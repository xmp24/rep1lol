#!/bin/bash
# trozo.sh f0 f1 : 1440p60 (s.mp4) + copia 1080p60 (v.mp4)
set -e; N=$(($2-$1)); C(){ ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $1; }
date; for t in 1 2 3; do python3 tierra.py r $1 $2 s.mp4 && [ "$(C s.mp4)" = "$N" ] && break; done; [ "$(C s.mp4)" = "$N" ]; date
ffmpeg -v error -y -i s.mp4 -vf scale=1920:1080:flags=lanczos -c:v libx264 -preset slow -crf 22 -maxrate 5400k -bufsize 9M -g 60 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 v.mp4; [ "$(C v.mp4)" = "$N" ]
ls -la s.mp4 v.mp4; tar cf t.tar s.mp4 v.mp4; openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in t.tar -out salida/v.bin; rm k.txt
