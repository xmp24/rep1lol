for i in $(seq 0 $(($1-1))); do echo "file '$PWD/tz/$i.mp4'"; done > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -i mezcla.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart $2; ffprobe -v error -count_packets -show_entries stream=nb_read_packets,width,height,r_frame_rate,duration,pix_fmt -of csv=p=0 $2; ls -la $2
