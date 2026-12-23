sudo apt-get update -qq >/dev/null; sudo apt-get install -y -qq ffmpeg >/dev/null 2>&1; pip install -q faster-whisper; mkdir -p salida/{marcas,mix}
python3 tools/alinea.py N1_fr_dub:fr
for x in N1_fr_dub:fr; do k=${x%%:*}; b=${k%_dub}; python3 tools/voz.py $k | grep -E 'doblaje|⚠'; python3 tools/mezcla.py $k $(python3 tools/frames.py $b) | tail -1; done; cp plan/marcas/*_dub.json salida/marcas/; cp mix/*_dub.wav salida/mix/
