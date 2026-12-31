import numpy as np,cv2,air
from core import *
yy,xx=np.mgrid[0:H:4,0:W:4].astype(np.float32)
def up(a): return cv2.resize(a.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)
def bump(t,a,b,c,d): return ease(t,a,b)*(1-ease(t,c,d))
def post(t,f):
    k=max(bump(t,8.75,8.85,8.93,9.08),bump(t,10.36,10.46,10.53,10.64))
    if k>0:
        g=f.astype(np.float32); lum=g.max(2,keepdims=True); dark=np.clip(1-lum/135,0,1)
        fl=1+.12*np.sin(t*41)+.08*np.sin(t*67+1); r=np.hypot((xx-960)/1150,(yy-1000)/900); glow=up(np.clip(1.15-r,0,1)**1.4)[...,None]*fl
        tex=cv2.GaussianBlur(lum[...,0],(0,0),2); tex=np.clip((tex-26)/42,0,1.6)[...,None]
        g+=dark*k*glow*(np.array([10,62,190],np.float32)*(.35+tex)+np.array([22,14,34],np.float32)); g+=k*dark*np.array([26,12,24],np.float32)*.6
        f=np.clip(g,0,255).astype(np.uint8); air.embers(f,t,k)
    k=bump(t,36.78,36.95,37.2,37.42)
    if k>0:
        an=np.arctan2(yy-540,xx-960); r=np.hypot(xx-960,yy-540)/1100; a=t*1.6
        ray=.5+.28*np.sin(an*9+a)+.22*np.sin(an*17-a*1.7+1); ray=ray*np.clip(r*1.5,0,1); vg=np.clip(r-.12,0,1)
        g=f.astype(np.float32); d=up(ray*.5+vg*.6)[...,None]; g=g*(1-k*d*np.array([.62,.27,.07],np.float32)); f=np.clip(g,0,255).astype(np.uint8)
    return f
