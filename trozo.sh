#!/bin/bash
# trozo.sh f0 f1  (en GitHub)
set -e; for t in 1 2 3; do node --expose-gc play.mjs render $1 $2 s.mp4 && [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 s.mp4)" = "$(($2-$1))" ] && break; done
for p in 1 2; do ffmpeg -v error -y -i s.mp4 -vf scale=1920:1080:flags=lanczos -c:v libx264 -preset slow -b:v 3550k -maxrate 9M -bufsize 18M -pass $p -g 120 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an -movflags +faststart s2.mp4; done
ls -la s.mp4 s2.mp4; tar cf s.tar s.mp4 s2.mp4; openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in s.tar -out v.bin; split -b 90M v.bin salida/v.bin.; rm k.txt
