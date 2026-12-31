pip install -q cairocffi scipy fonttools numpy opencv-python-headless >/dev/null 2>&1; sudo apt-get install -y -qq libcairo2 >/dev/null 2>&1
export TEX=$PWD/tx RES=1440 SS=2 CRF=19 OMP_NUM_THREADS=1 NP=4; bash baja_tex.sh tx https://github.com/xmp24/rep1lol; ls tx | wc -l; gcc -O3 -march=x86-64-v3 -ffast-math -fopenmp -shared -fPIC -o m.so m.c -lm; free -g | sed -n 2p; nproc
