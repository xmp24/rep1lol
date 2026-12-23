sudo apt-get update -qq >/dev/null; sudo apt-get install -y -qq ffmpeg >/dev/null 2>&1; mkdir -p salida/{js,marcas,mix,p,wav}
(cd sp && npm ci --no-audit --no-fund --silent && npx remotion browser ensure >/dev/null) & 
if [[ 'mapas voces' == *mapas* ]]; then (python3 tools/geo_m.py M_es; python3 tools/geo_m.py M_ar) & fi
if [[ 'mapas voces' == *voces* ]]; then pip install -q faster-whisper; python3 tools/alinea.py M_es_b:es M_ar_b:es M_arg:es; for k in M_es_b M_ar_b M_arg; do python3 tools/voz.py $k $([ $k = M_es_b ] && echo 27 || echo 60) | grep -E 'tempo|⚠'; done; fi; wait
python3 tools/junta_voz.py M_es M_ar; for k in M_es M_ar; do F=$(python3 tools/frames.py $k); echo $k $F; python3 tools/mezcla.py $k $F | tail -1; mkdir -p salida/p/$k salida/wav/$k; cp sp/public/shorts/$k/*.jpg salida/p/$k/; cp sp/public/shorts/$k/l*.wav salida/wav/$k/; done
for k in M_es_b M_ar_b M_arg; do mkdir -p salida/wav/$k; cp sp/public/shorts/$k/*.wav salida/wav/$k/; done
cp sp/src/shorts/M_*_{geo,dur,pal}.json salida/js/; cp plan/marcas/M_* salida/marcas/; cp mix/M_e?.wav mix/M_a?.wav salida/mix/
python3 tools/registro.py; cd sp; node herramientas/fotos2.mjs ../fx $(python3 ../tools/momentos.py M_es M_ar); cd ..; python3 tools/hojas.py fx salida/hoja.jpg; python3 tools/hoja2.py fx salida
