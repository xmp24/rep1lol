#!/bin/bash
# trozo2.sh COMP A B : render de Remotion [A,B) del paquete ya compilado
npm ci --no-audit --no-fund >/dev/null 2>&1; npx remotion browser ensure >/dev/null 2>&1; F=$(($3-$2))
for t in 1 2 3; do npx remotion render bag $1 s.mp4 --frames=$2-$(($3-1)) --muted --concurrency=4 --crf=15 --x264-preset=medium --jpeg-quality=95 --log=error && [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 s.mp4 || npx remotion ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 s.mp4)" = "$F" ] && break; done
openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in s.mp4 -out salida/v.bin; rm k.txt
