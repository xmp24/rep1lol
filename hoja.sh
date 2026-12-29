# hoja.sh C n : n fotogramas repartidos
export TEX=/dev/shm/tx RES=1080 SS=1 C=$1; D=/dev/shm/st_$1; rm -rf $D; TT=$(python3 -c "
import json;F=json.load(open('guion.json'))['$1']['FIN'];n=$2;print(*[round((i+.5)*F/n,2) for i in range(n)])"); sed "s#/dev/shm/stn#$D#g" serie.py > .s_$1.py; python3 .s_$1.py f $TT 2>&1 | grep -v "^[0-9.]* [0-9.]*$" | tail -5; python3 .s_$1.py fx; python3 -c "
import cv2,glob,numpy as np;A=[cv2.resize(cv2.imread(f),(320,569),interpolation=3) for f in sorted(glob.glob('$D/*.jpg'))]
n=8;A+=[A[0]*0]*((-len(A))%n);cv2.imwrite('/tmp/h_$1.jpg',np.vstack([np.hstack(A[i:i+n]) for i in range(0,len(A),n)]))"
