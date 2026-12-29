#!/bin/bash
# trozo.sh script f0 f1
set -e; mkdir -p g;  nproc
for t in 1 2 3; do timeout 330 python3 $1 r $2 $3 s.mp4 && [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 s.mp4)" = "$(($3-$2))" ] && break; done
ls -la s.mp4; openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in s.mp4 -out v.bin; split -b 90M v.bin salida/v.bin.; rm k.txt
