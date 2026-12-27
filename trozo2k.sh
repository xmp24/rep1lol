#!/bin/bash
# trozo2k.sh SCRIPT F0 F1 (30 fps, 2560x1440)
set -e; export PASO=2; $PY $1 2560x1440x14 fr r $2 $3 2>&1 | grep -E "CUADRO|rror" ; [ $(ls fr | wc -l) = $(( ($3-$2+1)/2 )) ]
tar cf v.tar fr; openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in v.tar -out salida/v.bin; rm k.txt
