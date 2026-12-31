"""Camera rig for every scene module (film time T, seconds)."""
import numpy as np,cv2
from scipy.interpolate import PchipInterpolator
from core import *
CALM=2.6
def calm(k,g=None):
    """fewer camera moves: keys that only wobble the frame disappear, real relocations stay (error measured in screen terms)"""
    g=CALM if g is None else g
    if g<=0 or len(k)<4: return k
    k=k.copy(); k[:,5]*=.4; q=k.copy(); q[:,3]=np.log(k[:,3]); m=np.median(k[:,4]); keep={0,len(k)-1}
    def err(i,a,b):
        u=(k[i,0]-k[a,0])/(k[b,0]-k[a,0]); u=u*u*(3-2*u); p=q[a]*(1-u)+q[b]*u; w=np.exp(min(p[3],q[i,3])); d=np.abs(q[i]-p); return max(d[1]/(.17*w),d[2]/(.11*w),d[3]/(.24*g),d[4]/(11*g))
    def cut(a,b):
        if b-a<2: return
        e=[err(i,a,b) for i in range(a+1,b)]; j=int(np.argmax(e))
        if e[j]>1: i=a+1+j; keep.add(i); cut(a,i); cut(i,b)
    cut(0,len(k)-1); return k[sorted(keep)]
class Track:
    """keys (T,cx,cy,w,tilt,roll). Monotone splines, light smoothing, hand-held drift.
    accents: (T_start,dur,dzoom,droll,dtilt,dx_km,dy_km) extra moves that swell and settle on top (dzoom .2 = 20 % closer at the end, stays)."""
    def __init__(s,keys,accents=(),soft=.09,drift=1.):
        k=calm(np.array(keys,float)); drift*=.6; soft=max(soft,.17); s.t0,s.t1=k[0,0],k[-1,0]; q=k[:,1:].copy(); q[:,2]=np.log(q[:,2]); s.f=PchipInterpolator(k[:,0],q,axis=0); s.o=np.linspace(-1,1,9)*soft*1.6; s.g=np.exp(-(s.o/soft)**2); s.g/=s.g.sum(); s.ac=accents; s.dr=drift
    def raw(s,t):
        v=(s.f(np.clip(t+s.o,s.t0,s.t1))*s.g[:,None]).sum(0)
        for a,d,z,r,ti,x,y in s.ac:
            u=clamp((t-a)/d); u=u*u*u*(u*(6*u-15)+10); v=v+np.array([x,y,np.log(max(.05,1-z)),ti,r])*u
        return v
    def at(s,t):
        v=s.raw(t); w=float(np.exp(v[2])); d=s.dr
        return Cam(v[0]+d*w*.005*np.sin(t*1.13+.4),v[1]+d*w*.004*np.sin(t*.87+2),w*(1+.005*d*np.sin(t*.71)),v[3],v[4]+d*.3*np.sin(t*.63+1))
def speed(cam_fn,t,dt=1/60):
    """px per frame seen on the ground: (dx,dy,zoom%) -> used for motion blur and for the whooshes"""
    a,b=cam_fn(t),cam_fn(t+dt); H2=b.P[:,[0,1,3]]@np.linalg.inv(a.P[:,[0,1,3]]); xs=np.float32([[[420,300],[1500,300],[960,540],[420,840],[1500,840]]]); q=cv2.perspectiveTransform(xs,H2)[0]-xs[0]; m=q.mean(0); return float(np.median(np.hypot(*q.T))),float(m[0]),float(m[1])
def mblur(f,cam_fn,t,n=11,thr=12):
    """motion blur for everything painted so far on the ground plane; call before drawing upright stickers"""
    v,_,_=speed(cam_fn,t)
    if v<thr: return f
    k=clamp((v-thr)/14); c=cam_fn(t); Hi=np.linalg.inv(c.P[:,[0,1,3]]); acc=np.zeros_like(f,np.float32)
    for u in np.linspace(-.5,.5,n)*k*.95: cv2.accumulate(cv2.warpPerspective(f,cam_fn(t+u/60).P[:,[0,1,3]]@Hi,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),acc)
    return (acc/n).astype(np.uint8)
def whip(f,p,kind):
    """scene change: p -1..0 leaving, 0..1 arriving. kind left/right/up/down/in"""
    q=abs(p); e=max(0.,1-q)**2.2
    if e<.004: return f
    if kind=='in':
        z=1+1.5*e if p<0 else 1/(1-.0*e)*(1+.55*e); acc=np.zeros_like(f,np.float32)
        for u in np.linspace(0,.16*e+.001,7): cv2.accumulate(cv2.warpAffine(f,cv2.getRotationMatrix2D((960,540),0,z*(1+u)),(W,H),borderMode=cv2.BORDER_REFLECT),acc)
        return (acc/7).astype(np.uint8)
    dx,dy={'left':(-1,0),'right':(1,0),'up':(0,-1),'down':(0,1)}[kind]; s=(1 if p<0 else -1)*e; ox,oy=dx*s*W*.62,dy*s*H*.62
    g=cv2.warpAffine(f,np.float32([[1,0,ox],[0,1,oy]]),(W,H),borderMode=cv2.BORDER_REFLECT); n=int(3+190*e)|1
    return cv2.blur(g,(n,1) if dx else (1,n))
