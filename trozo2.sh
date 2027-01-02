# trozo.sh : maquina $I de $N -> 3 procesos, salida/pIII_j.mp4
L=(4 9 10 11 14 15 16); I=${L[$I]}; N=20
sudo apt-get install -y -qq ffmpeg >/dev/null 2>&1 || (sudo apt-get update -qq; sudo apt-get install -y -qq ffmpeg) >/dev/null 2>&1
T=$(node -e "console.log(Math.round(JSON.parse(require('fs').readFileSync('linea.json')).dur*60))"); M=$((N*3)); export ESTRICTO=1
for j in 0 1 2;do k=$((I*3+j)); a=$((T*k/M)); b=$((T*(k+1)/M)); ( for t in 1 2;do node --max-old-space-size=4500 render.mjs $a $b salida/$(printf %03d $k).mp4 && break;done ) & done; wait
for j in 0 1 2;do k=$((I*3+j)); f=salida/$(printf %03d $k).mp4; n=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $f); [ "$n" = $((T*(k+1)/M-T*k/M)) ] || echo "MAL $k $n";done
for j in 0 1 2;do k=$(printf %03d $((I*3+j))); ffmpeg -v error -y -i salida/$k.mp4 -vf scale=1920:1080:flags=lanczos -c:v libx264 -preset medium -tune animation -crf 21 -maxrate 7M -bufsize 14M -g 120 -colorspace bt709 -color_primaries bt709 -color_trc bt709 salida/h$k.mp4; done
