pip install -q cairocffi cairosvg skia-python scipy fonttools numpy opencv-python-headless shapely >/dev/null 2>&1; sudo apt-get install -y -qq libcairo2 libegl1 libgl1 >/dev/null 2>&1
export TEX=$PWD/tx RES=1440 SS=2 CRF=19; bash baja_tex.sh tx https://github.com/xmp24/rep1lol; ls tx | wc -l; gcc -O3 -march=x86-64-v3 -ffast-math -fopenmp -shared -fPIC -o m.so m.c -lm
