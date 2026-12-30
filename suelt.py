import sys;from todo import *;import cap
a,S_=lienzo(W,H);c=S_.getCanvas();F=[]
for t in map(float,sys.argv[2:]):
    c.save();dibuja(c,t);c.restore();S_.flushAndSubmit() if hasattr(S_,'flushAndSubmit') else 0;f=cv2.resize(a[...,:3],(960,540),interpolation=cv2.INTER_AREA).copy();cv2.putText(f,f'{t:.1f}',(4,530),0,.6,(0,255,255),1);F.append(f)
while len(F)%4:F.append(F[-1]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(F[i:i+4]) for i in range(0,len(F),4)]),[1,84])
