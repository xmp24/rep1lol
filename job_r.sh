sudo apt-get install -y -qq ffmpeg >/dev/null 2>&1 || (sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg >/dev/null 2>&1)
NF=$(node -p 'Math.round(JSON.parse(require("fs").readFileSync("linea.json")).dur*60)'); T=$((N*3))
for j in 0 1 2; do k=$((I+j*N)); a=$((NF*k/T)); b=$((NF*(k+1)/T)); n=$(printf %02d $k)
( for t in 1 2; do node render.mjs $a $b salida/q$n.mp4 salida/h$n.mp4 && break; done; c=$(ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv=p=0 salida/h$n.mp4); echo "$n $a $b $c" ) & done; wait
