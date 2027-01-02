#!/bin/bash
# LA GUERRA DE SUSCRIPTORES, dia N.  1) poner las cifras nuevas en subs.json  2) bash /home/claude/shm/dia.sh N
set -e; cd /home/claude/shm; N=${1:?uso: dia.sh N}; O=/mnt/user-data/outputs/243_serie_suscriptores; mkdir -p /dev/shm/shm/au $O
python3 serie_audio.py $N; python3 audio.py serie es | grep LUFS; rm -rf /dev/shm/shm/dia; LIM=1500 python3 /home/claude/nube.py /home/claude/shm /dev/shm/shm/dia 'export VID="serie"; bash trozo.sh' 1
for s in "" _sinmusica; do ffmpeg -v error -y -i /dev/shm/shm/dia/serie.mp4 -i /dev/shm/shm/au/serie_es$s.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $O/guerra_suscriptores_dia$N$s.mp4; done; ls -la $O
