#!/bin/bash
# hojas.sh NOMBRE args de hoja.mjs...   -> /dev/shm/esp/NOMBRE.jpg (en la nube)
n=$1; shift
python3 /home/claude/nube.py /home/claude/esp /dev/shm/esp/$n "ANCHO=${ANCHO:-560} COLS=${COLS:-4} node hoja.mjs salida/$n.jpg $*" && tail -5 /dev/shm/esp/$n/log0.txt
