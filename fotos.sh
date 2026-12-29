# fotos.sh prefijo n columnas ancho : espera y monta hoja
rm -f fo/*.jpg; mkdir -p fo; for i in $(seq 0 $(($2-1))); do for k in $(seq 40); do LOGN=${LOGN:-3} bash trae.sh $1$i /dev/shm/evs_f.tar && break; sleep 12; done; tar xf /dev/shm/evs_f.tar -C . && rm -f /dev/shm/evs_f.tar; done
python3 - $3 $4 <<'P'
import cv2,glob,sys,numpy as np
n,w=int(sys.argv[1]),int(sys.argv[2]); f=sorted(glob.glob('fo/f_*.jpg'),key=lambda x:float(x.split('_')[-1][:-4])); A=[cv2.putText(cv2.resize(cv2.imread(x),(w,w*16//9),interpolation=3),x.split('_')[-1][:-4],(6,w*16//9-8),0,.7,(0,255,255),2) for x in f]; print(len(A)); A+=[A[0]*0]*((-len(A))%n); cv2.imwrite('/tmp/evs.jpg',np.vstack([np.hstack(A[i:i+n]) for i in range(0,len(A),n)]),[1,86])
P
