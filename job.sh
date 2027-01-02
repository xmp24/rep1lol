#!/bin/bash
# job.sh F0 F1
npm init -y >/dev/null 2>&1; npm i @napi-rs/canvas@1.2.1 >/dev/null 2>&1; which ffmpeg >/dev/null || sudo apt-get install -y -qq ffmpeg >/dev/null 2>&1; F=$(($2-$1))
export ESTRICTO=1; for t in 1 2 3; do node render.mjs $1 $2 s.mp4 && [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 s.mp4)" = "$F" ] && break; done
openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in s.mp4 -out salida/v.bin; rm k.txt
