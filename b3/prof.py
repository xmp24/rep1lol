"""profundidad por fotograma: rejilla 1/(2q) y se afina solo donde hay bordes"""
from sets import *
import time
def prof(W,H,q,ruta):
    t0=time.time(); dw,dh=W//q,H//q; dg=C.evaluated_depsgraph_get(); m=CAM.evaluated_get(dg).matrix_world; R3=m.to_3x3(); org=m.translation; fx=cd.lens/36*dw; rc=S.ray_cast
    def lanza(i,j):
        u=(R3@Vector(((i+.5-dw/2)/fx,-(j+.5-dh/2)/fx,-1))); L_=u.length; h,loc,*_=rc(dg,org,u/L_); return (loc-org).length/L_ if h else 500.
    if q>=4: Z=np.array([[lanza(i,j) for i in range(dw)] for j in range(dh)],np.float32)
    else:
        cw,ch=dw//2,dh//2; G=np.array([[lanza(2*i+.5,2*j+.5) for i in range(cw)] for j in range(ch)],np.float32); I=1/G; P=np.pad(I,1,mode='edge')
        # plano local en 1/z: si la curvatura es alta, es borde
        cu=np.maximum(np.abs(P[1:-1,2:]+P[1:-1,:-2]-2*I),np.abs(P[2:,1:-1]+P[:-2,1:-1]-2*I))/I; b=cu>.012; bp=np.pad(b,1); b=b|bp[1:-1,2:]|bp[1:-1,:-2]|bp[2:,1:-1]|bp[:-2,1:-1]
        gx=(P[1:-1,2:]-P[1:-1,:-2])/2; gy=(P[2:,1:-1]-P[:-2,1:-1])/2; Z=np.empty((dh,dw),np.float32)
        for a in(0,1):
            for c_ in(0,1): Z[a::2,c_::2]=1/np.maximum(1e-4,np.where(b,I,I+(c_-.5)/2*2*gx/2+(a-.5)/2*2*gy/2))
        for j,i in zip(*np.nonzero(b)):
            for a in(0,1):
                for c_ in(0,1): Z[2*j+a,2*i+c_]=lanza(2*i+c_,2*j+a)
        print('  prof',round(float(b.mean()),2),round(time.time()-t0,1),flush=True)
    np.savez_compressed(ruta,z=Z.astype(np.float16),p=np.array(org),r=np.array(R3),l=cd.lens)
