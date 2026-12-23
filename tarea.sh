sudo apt-get update -qq >/dev/null; sudo apt-get install -y -qq ffmpeg >/dev/null 2>&1; pip install -q faster-whisper; mkdir -p salida/{marcas,mix,wav,js}
python3 tools/alinea.py N2_us
for x in N2_us; do k=${x%%:*}; python3 tools/voz.py $k 30.8 && F=$(python3 tools/frames.py $k) && python3 tools/mezcla.py $k $F; mkdir -p salida/wav/$k; cp sp/public/shorts/$k/l*.wav salida/wav/$k/; cp sp/src/shorts/${k}_dur.json sp/src/shorts/${k}_pal.json salida/js/; done
cp plan/marcas/*.json salida/marcas/; cp mix/*.wav salida/mix/; 
