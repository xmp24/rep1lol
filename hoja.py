"""hoja.py SALIDA t0 t1 paso [cols]"""
import sys,time;from todo import *;import cap
o,t0,t1,p=sys.argv[1],*map(float,sys.argv[2:5]);co=int(sys.argv[5]) if len(sys.argv)>5 else 5
a,S_=lienzo(W,H);c=S_.getCanvas();F=[];t=t0;T0=time.time()
while t<min(t1,cap.TOTAL):
    try:
        c.save();dibuja(c,t);c.restore()
    except Exception as e:
        import traceback;traceback.print_exc();print('t',t);c.restoreToCount(1)
    S_.flushAndSubmit() if hasattr(S_,'flushAndSubmit') else 0
    f=cv2.resize(a[...,:3],(640,360),interpolation=cv2.INTER_AREA).copy();cv2.putText(f,f'{t:.1f}',(4,350),0,.5,(0,255,255),1);F.append(f);t+=p
while len(F)%co:F.append(F[-1]*0)
cv2.imwrite(o,np.vstack([np.hstack(F[i:i+co]) for i in range(0,len(F),co)]),[1,82]);print('total',cap.TOTAL,'s; por cuadro',round((time.time()-T0)/len(F),2))
