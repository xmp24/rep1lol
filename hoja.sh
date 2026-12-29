#!/bin/bash
# hoja.sh salida t1 t2 ... 
o=$1;shift;D=$(mktemp -d /dev/shm/eur/hXXXX);nice -n 3 node --expose-gc play.mjs foto $D "$@" 2>&1 | grep -v " ms$";python3 - $D $o <<'P'
import sys,glob,cv2,numpy as np
F=sorted(glob.glob(sys.argv[1]+'/*.jpg'));I=[]
for f in F: i=cv2.resize(cv2.imread(f),(760,428),interpolation=3);cv2.putText(i,f[-10:-4],(8,420),0,.5,(255,255,255),1);I.append(i)
while len(I)%3:I.append(I[0]*0)
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[i:i+3]) for i in range(0,len(I),3)]),[1,82])
P
rm -rf $D
