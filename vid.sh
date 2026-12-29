#!/bin/bash
# vid.sh "SCRIPT extra" WxHxSP f0 f1 : trozo ya en códec final (si falla el códec, manda los fotogramas)
sudo apt-get update -qq >/dev/null 2>&1; sudo apt-get install -y -qq ffmpeg >/dev/null 2>&1; which ffmpeg
$PY $1 $2 fr r $3 $4 2>&1 | grep -E "CUADRO|rror|File"
ffmpeg -v error -y -framerate 30 -start_number $3 -i fr/%05d.jpg -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -g 30 -bf 2 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709:out_range=tv v.mp4 && bash cifra.sh v.mp4 || bash cifra.sh fr
