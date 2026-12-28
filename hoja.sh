C=$1; export C; rm -rf /dev/shm/pz_$C; T=$(python3 -c "
import re,sys;s=open('clips.py').read();i=s.index(\"C=='$C'\");F=float(re.search(r'FIN=([\d.]+)',s[i:]).group(1));n=$2;print(0,*[round((i+.5)*F/(n-1),2) for i in range(n-1)])"); python3 clips.py f $T 2>&1 | tail -8; echo; python3 clips.py info; python3 -c "
import cv2,glob,numpy as np;A=[cv2.resize(cv2.imread(f),(270,480),interpolation=3) for f in sorted(glob.glob('/dev/shm/pz_$C/*.jpg'))]
n=8;A+=[A[0]*0]*((-len(A))%n);cv2.imwrite('/tmp/pz_$C.jpg',np.vstack([np.hstack(A[i:i+n]) for i in range(0,len(A),n)]))"
