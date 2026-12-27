#!/bin/bash
set -e; $PY cierre.py 1920x1080x16 fr r $1 $2 2>&1 | grep -E "CUADRO|rror" ; [ $(ls fr | wc -l) = $(($2-$1)) ]
tar cf v.tar fr; openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in v.tar -out salida/v.bin; rm k.txt
