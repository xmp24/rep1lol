set -e
cd sp && npm ci --no-audit --no-fund --silent && npx remotion browser ensure >/dev/null && node herramientas/fotos2.mjs ../fx N2-nl:0.5,8.3,8.9,9.15,9.3,9.59,9.9,10.3,10.6,10.8,10.95,11.1 && cd ..
for n in N2-nl ; do python3 tools/hoja.py fx $n salida/$n.jpg 12 200; done
if [ -n "" ]; then python3 tools/mezcla.py N1_in 1673; python3 tools/mezcla.py N2_us 1762; mkdir -p salida/mix; cp mix/*.wav salida/mix/; fi
