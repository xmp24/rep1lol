"""prueba.py salida.jpg cols t1 t2 ..."""
import sys,time,traceback
from mapa import *
A=np.zeros((PH,PW,4),np.uint8);S=skia.Surface(A,colorType=skia.kBGRA_8888_ColorType)
def marco_(t):
    with S as c:
        c.save();c.scale(Z,Z)
        try:cuadro(c,t)
        except Exception:print(t);traceback.print_exc(limit=-4);sys.argv[1]=="r" and sys.exit(3)
        c.restore()
    return A[...,:3]
if __name__=='__main__':
    o,n=sys.argv[1],int(sys.argv[2]);L=[]
    for t in map(float,sys.argv[3:]):
        z=time.time();b=cv2.resize(marco_(t),(1920//n,1080//n),interpolation=cv2.INTER_AREA);cv2.putText(b,f'{t:.1f}',(6,b.shape[0]-8),0,.6,(0,0,0),4);cv2.putText(b,f'{t:.1f}',(6,b.shape[0]-8),0,.6,(0,255,255),1);L.append(b);print(t,round(time.time()-z,1),flush=True)
    while len(L)%n:L.append(L[0]*0)
    cv2.imwrite(o,np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]),[1,88])
