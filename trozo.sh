# trozo.sh : maquina $I de $N -> 3 procesos, salida/pIII_j.mp4
sudo apt-get install -y -qq ffmpeg >/dev/null 2>&1 || (sudo apt-get update -qq; sudo apt-get install -y -qq ffmpeg) >/dev/null 2>&1
T=$(node -e "console.log(Math.round(JSON.parse(require('fs').readFileSync('linea.json')).dur*60))"); M=$((N*3)); export ESTRICTO=1
for j in 0 1 2;do k=$((I*3+j)); a=$((T*k/M)); b=$((T*(k+1)/M)); ( for t in 1 2;do node --max-old-space-size=4500 render.mjs $a $b salida/$(printf %03d $k).mp4 && break;done ) & done; wait
for j in 0 1 2;do k=$((I*3+j)); f=salida/$(printf %03d $k).mp4; n=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $f); [ "$n" = $((T*(k+1)/M-T*k/M)) ] || echo "MAL $k $n";done
