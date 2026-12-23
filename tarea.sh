set -e
python3 tools/geo.py N1 in & python3 tools/geo.py N2 us & wait
mkdir -p salida/p; cp -r sp/public/shorts/N1_in sp/public/shorts/N2_us salida/p/; rm -f salida/p/*/*.wav; cp sp/src/shorts/*_geo.json salida/
