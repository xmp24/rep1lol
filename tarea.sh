sudo apt-get update -qq >/dev/null; sudo apt-get install -y -qq ffmpeg >/dev/null 2>&1; pip install -q faster-whisper; mkdir -p salida/{marcas,mix,wav,js,p}
(for x in N1:mx N1:gt N1:hn N1:sv; do [ -s sp/src/shorts/${x/:/_}_geo.json ] || python3 tools/geo.py ${x/:/ }; done) & G=$!
[ -n "N1ES1:es" ] && python3 tools/alinea.py N1ES1:es
for k in N1_mx N1_gt N1_hn N1_sv ; do python3 tools/voz.py $k 30 | grep -E 'tempo|⚠'; F=$(python3 tools/frames.py $k); python3 tools/mezcla.py $k $F | tail -1; mkdir -p salida/wav/$k; cp sp/public/shorts/$k/l*.wav salida/wav/$k/; cp sp/src/shorts/${k}_dur.json sp/src/shorts/${k}_pal.json salida/js/; done; wait $G
for k in N1_mx N1_gt N1_hn N1_sv ; do mkdir -p salida/p/$k; cp sp/public/shorts/$k/*.jpg salida/p/$k/; cp sp/src/shorts/${k}_geo.json salida/js/; done; cp plan/marcas/*.json salida/marcas/; cp mix/*.wav salida/mix/
python3 tools/registro.py; cd sp && npm ci --no-audit --no-fund --silent && npx remotion browser ensure >/dev/null; A=$(python3 ../tools/momentos.py N1_mx N1_gt N1_hn N1_sv ); node herramientas/fotos2.mjs ../fx $A; cd ..; python3 tools/hojas.py fx salida/hoja.jpg
