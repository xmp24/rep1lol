#!/bin/bash
set -e; s0=$SECONDS; for t in 1 2; do python3 borr.py $1 $2 $3 s.mp4 && break; done; ls -la s.mp4; echo total $((SECONDS-s0))
openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in s.mp4 -out v.bin; split -b 90M v.bin salida/v.bin.; rm k.txt
