sudo apt-get install -y -qq ffmpeg >/dev/null 2>&1; export ESTRICTO=1 CRF=${CRF:-19}; TOT=$1; A=$((TOT*I/N)); B=$((TOT*(I+1)/N)); K=3
for k in 0 1 2; do a=$((A+(B-A)*k/K)); b=$((A+(B-A)*(k+1)/K)); ( for t in 1 2 3; do node render.mjs $a $b s$k.mp4 && [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 s$k.mp4)" = "$((b-a))" ] && break; done ) & done; wait
n=$(printf %02d $I); printf "file s0.mp4\nfile s1.mp4\nfile s2.mp4\n" > j.txt; ffmpeg -v error -y -f concat -i j.txt -c copy -movflags +faststart salida/a$n.mp4
ffmpeg -v error -y -i salida/a$n.mp4 -vf scale=1920:1080:flags=lanczos -c:v libx264 -preset medium -tune animation -crf 21 -maxrate 4300k -bufsize 8600k -g 120 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 salida/b$n.mp4
c=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 salida/a$n.mp4); [ "$c" = "$((B-A))" ] || echo "MAL $n $c de $((B-A))"
