set -e
mkdir -p salida/p salida/js; for k in de sa gb fr es ca ae au it nl ch; do python3 tools/geo.py N2 $k; mkdir -p salida/p/N2_$k; cp sp/public/shorts/N2_$k/parche.jpg salida/p/N2_$k/; cp sp/src/shorts/N2_${k}_geo.json salida/js/; done
python3 tools/registro.py; cd sp && npm ci --no-audit --no-fund --silent && npx remotion browser ensure >/dev/null; node herramientas/fotos2.mjs ../fx N2-us:0,3,6.5,8.8,9.4,12,16,24,30; cd ..; python3 tools/hojas.py fx salida/hoja.jpg
