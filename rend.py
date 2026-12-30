import sys,time;from todo import *;import cap
cv2.setNumThreads(1)
f0,f1,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];a,S_=lienzo(W,H);c=S_.getCanvas();T0=time.time()
with Video(o,W,H,FPS,crf=20,preset='medium') as V:
    for f in range(f0,f1):
        t=f/FPS;c.save();dibuja(c,t)
        c.restore()
        if hasattr(S_,'flushAndSubmit'):S_.flushAndSubmit()
        V.pon(a)
print(f0,f1,round((time.time()-T0)/(f1-f0),3),'s/cuadro',flush=True)
