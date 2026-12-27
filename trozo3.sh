#!/bin/bash
# trozo3.sh SCRIPT "extra" F0 F1
set -e; PYTHONPATH=. $PY $1 $2 1920x1080x12 fr r $3 $4 2>&1 | grep -E "CUADRO|rror|File" ; [ $(ls fr | wc -l) = $(($4-$3)) ]
tar cf v.tar fr; openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in v.tar -out salida/v.bin; rm k.txt
