#!/bin/bash
# job.sh F0 F1
npm init -y >/dev/null 2>&1; npm i @napi-rs/canvas@1.2.1 >/dev/null 2>&1; which ffmpeg >/dev/null || (sudo apt-get update -qq; sudo apt-get install -y -qq ffmpeg) >/dev/null 2>&1; F=$(($2-$1))
A=$1;B=$2;M1=$((A+F/3));M2=$((A+2*F/3))
par(){ for t in 1 2 3; do node --max-old-space-size=4500 render.mjs $1 $2 $3 && [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $3)" = "$(($2-$1))" ] && break; done; }
par $A $M1 p1.mp4 & par $M1 $M2 p2.mp4 & par $M2 $B p3.mp4 & wait
printf "file 'p1.mp4'\nfile 'p2.mp4'\nfile 'p3.mp4'\n" > l.txt; ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy s.mp4
openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in s.mp4 -out salida/v.bin; rm k.txt
