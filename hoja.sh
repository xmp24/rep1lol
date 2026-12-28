export TEX=/dev/shm/tx RES=1080 SS=1 C=w; rm -f /dev/shm/stn/*; python3 corto.py f "$@" 2>&1 | tail -4; python3 -c "
import cv2,glob,numpy as np;A=[cv2.resize(cv2.imread(f),(400,711),interpolation=3) for f in sorted(glob.glob('/dev/shm/stn/*.jpg'))]
n=(len(A)+1)//2;A+=[A[0]*0]*(2*n-len(A));cv2.imwrite('/tmp/nw.jpg',np.vstack([np.hstack(A[:n]),np.hstack(A[n:])]))"
