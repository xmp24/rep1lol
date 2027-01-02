which ffmpeg >/dev/null || (sudo apt-get update -qq; sudo apt-get install -y -qq ffmpeg) >/dev/null 2>&1
V=(de fr it pl mc1 mc2 aow1 aow2); id=${V[$I]}
for j in 0 1 2; do node render.mjs $id $((675*j/3)) $((675*(j+1)/3)) p$j.mp4 & done; wait
printf "file p0.mp4\nfile p1.mp4\nfile p2.mp4\n" > l.txt; ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy salida/$id.mp4
[ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 salida/$id.mp4)" = 675 ] || echo "MAL $id"
ffmpeg -v error -y -i salida/$id.mp4 -vf "fps=4,scale=216:-1,tile=9x5" -frames:v 1 salida/h_$id.jpg
ffmpeg -v error -y -i salida/$id.mp4 -vf "select='eq(n,0)+eq(n,1)+eq(n,673)+eq(n,674)',scale=480:-1,tile=4x1" -fps_mode vfr -frames:v 1 salida/b_$id.jpg
node hoja.mjs salida/SOL_$id.jpg 1080 $id@sol
