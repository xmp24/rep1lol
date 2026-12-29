"""profundidad por fotograma a 1/4"""
from sets import *
def prof(W,H,q,ruta):
    dw,dh=W//q,H//q; dg=C.evaluated_depsgraph_get(); m=CAM.evaluated_get(dg).matrix_world; R3=m.to_3x3(); org=m.translation; fx=cd.lens/36*dw; Z=np.full((dh,dw),500.,np.float32)
    for j in range(dh):
        for i in range(dw):
            v_=Vector(((i+.5-dw/2)/fx,-(j+.5-dh/2)/fx,-1)); u=(R3@v_); L_=u.length; h,loc,*_=S.ray_cast(dg,org,u/L_)
            if h: Z[j,i]=(loc-org).length/L_
    np.savez_compressed(ruta,z=Z.astype(np.float16),p=np.array(org),r=np.array(R3),l=cd.lens)
