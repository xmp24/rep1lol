set -e
cd sp && npm ci --no-audit --no-fund --silent && npx remotion browser ensure >/dev/null && node herramientas/fotos2.mjs ../fx N1-in:12.0,12.6,13.2,14.2,14.5,14.8,15.1,15.6 N2-us:7.0,7.2,8.4,8.8,11.5,11.9,14.2,14.5,16.2,16.5,17.9,18.3,19.9,20.6,28.6,29.2 && cd ..
for n in N1-in N2-us ; do python3 tools/hoja.py fx $n salida/$n.jpg 8 240; done
if [ -n "1" ]; then python3 tools/mezcla.py N1_in 1673; python3 tools/mezcla.py N2_us 1762; mkdir -p salida/mix; cp mix/*.wav salida/mix/; fi
