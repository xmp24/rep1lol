#!/bin/bash
# vid.sh "SCRIPT" WxHxSP f0 f1 [brillo 0-1]
sudo apt-get update -qq >/dev/null 2>&1; sudo apt-get install -y -qq ffmpeg >/dev/null 2>&1; which ffmpeg
$PY $1 $2 fr r $3 $4 2>&1 | grep -E "CUADRO|rror|File|line"
G=${5:-0}
ffmpeg -v error -y -framerate ${FPS:-60} -start_number $3 -i fr/%05d.jpg -filter_complex "[0]pad=1120:1920:0:0,fillborders=right=40:mode=smear,format=gbrp,split[a][b];[b]curves=all='0/0 0.55/0 0.85/0.6 1/1',gblur=sigma=26[c];[a][c]blend=all_mode=screen:all_opacity=$G,crop=1080:1920:0:0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset slow -crf 15 -pix_fmt yuv420p -g 60 -bf 2 -color_primaries bt709 -color_trc bt709 -colorspace bt709 v.mp4 && bash cifra.sh v.mp4 || bash cifra.sh fr
