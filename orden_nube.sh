which ffmpeg >/dev/null || sudo apt-get install -y -qq ffmpeg >/dev/null 2>&1; export ESTRICTO=1; a=$((9600+640*I)); node render.mjs $a $((a+640)) salida/$(printf %05d $a).mp4
