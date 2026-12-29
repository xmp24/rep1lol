#!/bin/bash
# trozo.sh f0 f1 (en GitHub): 3 procesos por máquina
P=3; t0=$(date +%s); rm -f p*.mp4; for i in 0 1 2; do A=$(($1+($2-$1)*i/P)); Z=$(($1+($2-$1)*(i+1)/P)); ( for t in 1 2 3; do node play.mjs render $A $Z p$i.mp4 >p$i.log 2>&1 && [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 p$i.mp4)" = "$(($Z-$A))" ] && break; done; tail -n 2 p$i.log ) & done; wait
for i in 0 1 2; do echo "file p$i.mp4"; done > l.txt; ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy s.mp4; echo "render $(($(date +%s)-t0)) s"
[ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 s.mp4)" = "$(($2-$1))" ] || { echo FALTAN; cat p*.log | tail -c 2000; exit 1; }
for p in 1 2; do ffmpeg -v error -y -i s.mp4 -c:v libx264 -preset medium -b:v 3000k -maxrate 9M -bufsize 18M -pass $p -g 120 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an -movflags +faststart s2.mp4; done
ls -la s.mp4 s2.mp4; tar cf s.tar s.mp4 s2.mp4; openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in s.tar -out v.bin; split -b 90M v.bin salida/v.bin.; rm k.txt; echo "todo $(($(date +%s)-t0)) s"
