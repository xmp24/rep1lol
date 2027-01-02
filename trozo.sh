# una maquina por video, 4 procesos; I = indice en la lista VID
sudo apt-get install -y -qq ffmpeg >/dev/null 2>&1 || (sudo apt-get update -qq; sudo apt-get install -y -qq ffmpeg) >/dev/null 2>&1
L=($VID); v=${L[$I]}; [ "$v" = serie ] && m=serie || m=mundial; T=$(node -e "console.log(Math.round(JSON.parse(require('fs').readFileSync('lineas/$v.json')).dur*60))")
for j in 0 1 2 3;do node --max-old-space-size=3500 render.mjs $m $v $((T*j/4)) $((T*(j+1)/4)) p$j.mp4 & done; wait
for j in 0 1 2 3;do echo "file p$j.mp4";done > l.txt; ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy -movflags +faststart salida/$v.mp4; n=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 salida/$v.mp4|tr -d ,); [ "$n" = "$T" ] && echo "$v ok $n" || echo "$v MAL $n $T"
