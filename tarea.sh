set -e
cd sp && npm ci --no-audit --no-fund --silent && npx remotion browser ensure >/dev/null && node herramientas/fotos2.mjs ../fx N1-in:0,1.2,5.6,7.8,9.6,10.4,14.8,16.6,17.6,19.2,20.2,21.4,22.2,24.4,26.2,27.4 N2-us:0,2.4,6.4,7.0,7.3,7.8,8.4,10.8,11.7,12.0,12.4,13.8,14.4,14.8,16.4,17.6,19.4,21.6,22.4,23.6,24.4,25.2,26.4,28.2,29.0 && cd ..
for n in N1-in N2-us ; do python3 tools/hoja.py fx $n salida/$n.jpg 8 240; done
