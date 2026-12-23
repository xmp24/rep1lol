#!/bin/bash
# lote.sh: en un solo turno de bin_pesado hace todas las mezclas que faltan (mezcla solo los N dados)
cd /home/claude/p120; for x in "$@"; do n=${x%:*}; python3 tools/mezcla.py $n ${x#*:}; done
