set -e
cd sp && npm ci --no-audit --no-fund --silent && npx remotion browser ensure >/dev/null && node herramientas/fotos2.mjs ../fx N2-nl:8.9,9.3,9.59,9.9,10.3,10.6 N2-sa:9.5,10.2 N2-es:9.3,10.2 N2-ch:9.8,10.4 N2-au:10.2 N2-it:9.9 N2-ae:10.2,25.5 N2-gb:9.9 N2-ca:10.2 && cd ..
for n in N2-nl N2-sa N2-es N2-ch N2-au N2-it N2-ae N2-gb N2-ca ; do python3 tools/hoja.py fx $n salida/$n.jpg 6 240; done
if [ -n "" ]; then python3 tools/mezcla.py N1_in 1673; python3 tools/mezcla.py N2_us 1762; mkdir -p salida/mix; cp mix/*.wav salida/mix/; fi
