#!/bin/bash
# trozo.sh f0 f1
set -e
(which ffmpeg >/dev/null && dpkg -s libcairo2 >/dev/null) 2>/dev/null || { sudo apt-get update -qq; sudo apt-get install -y -qq ffmpeg libcairo2 libegl1 libgl1; } >/dev/null 2>&1
pip install -q --break-system-packages skia-python opencv-python-headless numpy shapely cairosvg 2>&1 | tail -1
N=$(nproc); A=$1; B=$2; P=""; for i in $(seq 0 $((N-1))); do a=$((A+(B-A)*i/N)); b=$((A+(B-A)*(i+1)/N)); python3 rend.py $a $b s$i.mp4 & P="$P $!"; echo "file s$i.mp4" >> l.txt; done
for p in $P; do wait $p; done
ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy v.mp4; n=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 v.mp4); echo "cuadros $n de $((B-A))"; [ "$n" = "$((B-A))" ]
bash cifra.sh v.mp4
