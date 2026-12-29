#!/bin/bash
# gh.sh foto t1 t2.. | gh.sh video f0 f1   (en GitHub; salida cifrada)
set -o pipefail; mkdir -p salida; for i in 1 2 3; do timeout 240 npm ci --no-audit --no-fund >/dev/null 2>&1 && break; done
timeout 200 npx tsc --noEmit -p . 2>&1 | grep "^src/shorts/Est" | head -12; timeout 240 npx remotion bundle src/index-hw.ts --out-dir=build 2>&1 | tail -4; CH=$(which google-chrome || which chromium)
M=$1; shift
if [ $M = foto ]; then mkdir -p fo; SC=${SC:-.5} CH=$CH timeout 900 node st.mjs evs fo/f "$@"; tar cf s.mp4 fo; N=0
else for t in 1 2 3; do timeout 700 npx remotion render build evs s.mp4 --frames=$1-$(($2-1)) --muted --browser-executable=$CH --concurrency=4 --codec=h264 --crf=16 --jpeg-quality=95 --log=error && [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 s.mp4)" = "$(($2-$1))" ] && break; done; fi
ls -la s.mp4; openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in s.mp4 -out v.bin; split -b 90M v.bin salida/v.bin.; rm k.txt
