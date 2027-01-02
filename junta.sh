#!/bin/bash
# junta.sh TAG salida.mp4
P=/dev/shm/eua/$1; ls $P/*.mp4 | sed "s/.*/file '&'/" > $P/l.txt; ffmpeg -v error -y -f concat -safe 0 -i $P/l.txt -i /home/claude/usa2/mezcla.m4a -map 0:v -map 1:a -c copy -movflags +faststart "$2"; ffprobe -v error -show_entries stream=codec_type,duration,nb_frames -of csv=p=0 "$2"; ls -la "$2"
