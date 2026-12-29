# bandera de México a la medida de cada estado: las tres franjas se ven y el escudo queda fuera de la cara
import cv2,numpy as np,pickle,math
G=pickle.load(open('geo2.pkl','rb')); f=cv2.imread('assets/fl/mx.png')[:,:,:3]; h,w=f.shape[:2]; gr=f[h//8,w//8].tolist(); re=f[h//8,-w//8].tolist(); s=int(h*.50); es=f[(h-s)//2:(h+s)//2,(w-s)//2:(w+s)//2]
# posición (lon,lat) del escudo y diámetro en km ; límites de la franja blanca (fracción)
P=dict(M_COA=(-101.35,25.35,150,.30,.72),M_SIN=(-108.35,25.75,95,.30,.70),M_YUC=(-89.9,20.75,70,.20,.80),M_DUR=(-104.75,26.15,125,.30,.70),M_CHH=(-105.75,27.05,150,.30,.70))
for k,(lo,la,d,a,b) in P.items():
    B=G[k]['b']; c=math.cos(math.radians(G[k]['c'][1])); H=1400; W=int(H*(B[2]-B[0])*c/(B[3]-B[1])); 
    if W>1600: H=int(H*1600/W); W=1600
    I=np.full((H,W,3),(246,250,252),np.uint8); I[:,:int(W*a)]=gr; I[:,int(W*b):]=re
    q=int(d/111.2/(B[3]-B[1])*H); x=int((lo-B[0])/(B[2]-B[0])*W-q/2); y=int((B[3]-la)/(B[3]-B[1])*H-q/2); x=max(0,min(W-q,x)); y=max(0,min(H-q,y)); E=cv2.resize(es,(q,q),interpolation=cv2.INTER_AREA); m=cv2.GaussianBlur((E.min(2)<225).astype(np.float32),(0,0),1.2)[...,None]; I[y:y+q,x:x+q]=(I[y:y+q,x:x+q]*(1-m)+E*m).astype(np.uint8)
    cv2.imwrite(f'assets/fl/{k.lower()}.png',I); print(k,W,H,q,x,y)
