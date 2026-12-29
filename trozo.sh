#!/bin/bash
# trozo.sh f0 f1 (en GitHub): 2560x1440
set -e; npm ci --silent >/dev/null 2>&1; which ffmpeg >/dev/null || { sudo apt-get update -qq; sudo apt-get install -y -qq ffmpeg; } >/dev/null 2>&1
export K2=1 CRF=20 PR=slow; for t in 1 2 3; do node --expose-gc play.mjs render $1 $2 v.mp4 && [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 v.mp4)" = "$(($2-$1))" ] && break; done
bash cifra.sh v.mp4
