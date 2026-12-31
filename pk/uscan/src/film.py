"""python3 film.py render T0 T1 out.mp4 | still T out.jpg | sheet T0 T1 N out.jpg   (T = film time)"""
import sys,subprocess,fcntl,time,importlib,json,numpy as np,cv2
cv2.setNumThreads(1)
from core import *
import rig
from scipy.interpolate import PchipInterpolator
_q=np.array(json.load(open(ROOT+'/audio/remap3.json'))); _told=PchipInterpolator(_q[:,0],_q[:,1]); _new=PchipInterpolator(_q[:,1],_q[:,0]); DUR2=float(_q[-1,0])
def told(T): return float(np.clip(_told(np.clip(T,0,_q[-1,0])),0,613.88))
def tnew(t): return float(_new(np.clip(t,0,_q[-1,1])))
def render3(T): return render(told(T))
SEG=[(0,'film_p0'),(68.08,'s1'),(139.0,'s2'),(213.0,'s3'),(303.3,'s4'),(385.0,'s5'),(461.72,'s6'),(556.75,'s7')]
TR=['','in','left','up','right','in','left','in']; TW=.3
def seg(T): return max(i for i,(a,_) in enumerate(SEG) if T>=a)
SOFT=(117.93,124.428,423.7)
from functools import lru_cache
@lru_cache(1)
def _hold(t0,i): return importlib.import_module(SEG[i][1]).render(t0-.004)
def soft(T,f,i):
    """material changes that snap in one frame get a .4 s dissolve (the held picture follows the camera)"""
    for t0 in SOFT:
        if t0<=T<t0+.28:
            M=importlib.import_module(SEG[i][1]); a,b=M.cam(t0-.004),M.cam(T); h=_hold(t0,i)
            if a is not None and b is not None: Q=b.P[:,[0,1,3]]@np.linalg.inv(a.P[:,[0,1,3]]); h=cv2.warpPerspective(h,Q,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); m=np.zeros((H,W),np.float32); m[40:-40,40:-40]=1; m=cv2.GaussianBlur(cv2.warpPerspective(m,Q,(W,H)),(0,0),24)
            else: m=np.ones((H,W),np.float32)
            k=(T-t0)/.28; k=k*k*(3-2*k); m=(m*(1-k))[...,None]; return (f*(1-m)+h*m).astype(np.uint8)
    return f
def render(T):
    i=seg(T); f=soft(T,importlib.import_module(SEG[i][1]).render(T),i)
    if i+1<len(SEG) and SEG[i+1][0]-T<TW: f=rig.whip(f,-(SEG[i+1][0]-T)/TW-1e-6,TR[i+1])
    if i and T-SEG[i][0]<TW: f=rig.whip(f,(T-SEG[i][0])/TW+1e-6,TR[i])
    return f
def slot():
    while 1:
        for k in range(2):
            h=open(f'/tmp/render{k}.lock','w')
            try: fcntl.flock(h,fcntl.LOCK_EX|fcntl.LOCK_NB); return h
            except OSError: h.close()
        time.sleep(.4)
if __name__=='__main__':
    c=sys.argv[1]
    if '--nolock' not in sys.argv: _l=slot()
    if c=='still': cv2.imwrite(sys.argv[3],render3(float(sys.argv[2])))
    elif c=='sheet':
        a,b,n=float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); Q=[]
        for t in np.linspace(a,b,n):
            f=cv2.resize(render3(float(t)),(640,360),interpolation=cv2.INTER_AREA); cv2.putText(f,f'{t:.2f}',(6,22),0,.7,(0,0,0),4); cv2.putText(f,f'{t:.2f}',(6,22),0,.7,(0,255,255),2); Q.append(f)
        Q+=[np.zeros_like(Q[0])]*(-n%3); cv2.imwrite(sys.argv[5],np.vstack([np.hstack(Q[i:i+3]) for i in range(0,len(Q),3)]))
    else:
        f0,f1=int(round(float(sys.argv[2])*FPS)),int(round(float(sys.argv[3])*FPS))
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','60','-i','-','-c:v','libx264','-preset','ultrafast','-crf','9','-g','60','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
        for f in range(f0,f1): p.stdin.write(render3(f/FPS).tobytes())
        p.stdin.close(); p.wait()
