# prueba_c.sh t… : cuadros sueltos cifrados
$PY cierre.py 960x540x10 fr f "$@" 2>&1 | grep -E "CUADRO|rror|File"; tar cf v.tar fr; openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in v.tar -out salida/v.bin; rm k.txt
