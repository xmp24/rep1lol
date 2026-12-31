"""Shared base. World = LAEA km (x east, y SOUTH, z up), centre lon -96 lat 50. Screen 1920x1080, 60 fps."""
import numpy as np, cv2, os
ROOT='/home/claude/uscan'; W,H,FPS=1920,1080,60; DUR=64.2; NF=int(DUR*FPS)
R=6371.0; LON0,LAT0=np.radians(-96.0),np.radians(50.0)
def ll2w(lon,lat):
    lo,la=np.radians(lon),np.radians(lat); c=np.cos(la)
    k=np.sqrt(2/np.maximum(1e-9,1+np.sin(LAT0)*np.sin(la)+np.cos(LAT0)*c*np.cos(lo-LON0)))
    return R*k*c*np.sin(lo-LON0), -R*k*(np.cos(LAT0)*np.sin(la)-np.sin(LAT0)*c*np.cos(lo-LON0))
def w2ll(x,y):
    y=-np.asarray(y,float); x=np.asarray(x,float); r=np.maximum(1e-9,np.hypot(x,y)); c=2*np.arcsin(np.minimum(1,r/(2*R)))
    la=np.arcsin(np.cos(c)*np.sin(LAT0)+y*np.sin(c)*np.cos(LAT0)/r)
    lo=LON0+np.arctan2(x*np.sin(c),r*np.cos(LAT0)*np.cos(c)-y*np.sin(LAT0)*np.sin(c))
    return np.degrees(lo),np.degrees(la)
# Plates: rasters over a world rectangle. (x0,y0,x1,y1 km, km per px)
PLATES={'full':(-6000,-4300,6000,4300,1.5),'east':(200,-700,2900,1500,0.375)}
def plate_size(n):
    x0,y0,x1,y1,k=PLATES[n]; return int(round((x1-x0)/k)),int(round((y1-y0)/k))
def w2plate(n,x,y):
    x0,y0,_,_,k=PLATES[n]; return (np.asarray(x)-x0)/k,(np.asarray(y)-y0)/k
F=1.6*W
class Cam:
    """cx,cy look-at km; w = km across the screen at the centre; tilt deg (0 = straight down, looks north when tilted); roll deg."""
    def __init__(s,cx,cy,w,tilt=0,roll=0,f=F):
        t,ro=np.radians(tilt),np.radians(roll); d=f*w/W
        r=np.array([1.,0,0]);u=np.array([0,-np.cos(t),np.sin(t)]);fw=np.array([0,-np.sin(t),-np.cos(t)])
        s.r=r*np.cos(ro)+u*np.sin(ro); s.u=u*np.cos(ro)-r*np.sin(ro); s.fw=fw; s.pos=np.array([cx,cy,0.])-d*fw; s.f=f; s.w=w; s.d=d; s.cx=cx; s.cy=cy
        s.P=np.array([[f,0,W/2],[0,-f,H/2],[0,0,1.]])@np.vstack([s.r,s.u,s.fw])@np.hstack([np.eye(3),-s.pos[:,None]])
    def project(s,x,y,z=0):
        """-> sx, sy, px_per_km"""
        x,y=np.asarray(x,float),np.asarray(y,float); z=np.broadcast_to(np.asarray(z,float),x.shape)
        p=np.tensordot(s.P,np.stack([x,y,z,np.ones_like(x)]),1); return p[0]/p[2],p[1]/p[2],s.f/p[2]
    def Hplate(s,n):
        """homography plate px -> screen px"""
        x0,y0,_,_,k=PLATES[n]; return s.P[:,[0,1,3]]@np.array([[k,0,x0+k/2],[0,k,y0+k/2],[0,0,1.]])
_mip={}
def mip(key,img):
    if key not in _mip:
        m=[img]
        for _ in range(5): m.append(cv2.resize(m[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
        _mip[key]=m
    return _mip[key]
def warp(cam,plate,img,key,border=0):
    """Alias-free perspective sample of a plate raster into the 1920x1080 view."""
    k=PLATES[plate][4]; lv=int(np.clip(np.floor(np.log2(max(1,(cam.w/W)/k*1.15))),0,5)); m=mip(key,img)[lv]
    S=np.diag([img.shape[1]/m.shape[1],img.shape[0]/m.shape[0],1.])
    return cv2.warpPerspective(m,cam.Hplate(plate)@S,(W,H),flags=cv2.INTER_CUBIC if lv==0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT if border==0 else cv2.BORDER_REPLICATE)
def over(dst,rgba,x,y,a=1.):
    """Alpha-composite straight-alpha BGRA uint8 patch at top-left (x,y) onto BGR uint8/float dst, clipped, in place."""
    x,y=int(round(x)),int(round(y)); h,w=rgba.shape[:2]; X0,Y0,X1,Y1=max(0,x),max(0,y),min(dst.shape[1],x+w),min(dst.shape[0],y+h)
    if X1<=X0 or Y1<=Y0 or a<=0: return
    p=rgba[Y0-y:Y1-y,X0-x:X1-x]; al=p[...,3:].astype(np.float32)*(a/255.); d=dst[Y0:Y1,X0:X1]; d[:]=(d*(1-al)+p[...,:3]*al).astype(dst.dtype)
def sprite(dst,rgba,sx,sy,h,rot=0,squash=1.,a=1.,anchor=(.5,.5),flip=False):
    """Draw BGRA sprite with its anchor at (sx,sy), h px tall, rotation deg, squash>1 = taller+thinner. Sub-pixel accurate."""
    ih,iw=rgba.shape[:2]; sc=h/ih; m=max(1,int(np.floor(1/max(sc,1e-3))))
    if m>=2: rgba=cv2.resize(rgba,(max(1,iw//m),max(1,ih//m)),interpolation=cv2.INTER_AREA); sc=h/rgba.shape[0]; ih,iw=rgba.shape[:2]
    kx,ky=sc/np.sqrt(squash)*(-1 if flip else 1),sc*np.sqrt(squash); c,s=np.cos(np.radians(rot)),np.sin(np.radians(rot))
    A=np.array([[c*kx,-s*ky],[s*kx,c*ky]]); o=np.array([sx,sy])-A@np.array([iw*anchor[0],ih*anchor[1]])
    q=(A@np.array([[0,iw,iw,0],[0,0,ih,ih]])).T+o; x0,y0=np.floor(q.min(0)).astype(int)-1; x1,y1=np.ceil(q.max(0)).astype(int)+2
    x0,y0=max(x0,-50),max(y0,-50); x1,y1=min(x1,dst.shape[1]+50),min(y1,dst.shape[0]+50)
    if x1<=x0 or y1<=y0 or a<=0: return
    pm=rgba.astype(np.float32); pm[...,:3]*=pm[...,3:]/255.
    o2=cv2.warpAffine(pm,np.hstack([A,(o-[x0,y0])[:,None]]),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)
    X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(dst.shape[1],x1),min(dst.shape[0],y1)
    if X1<=X0 or Y1<=Y0: return
    p=o2[Y0-y0:Y1-y0,X0-x0:X1-x0]*a; d=dst[Y0:Y1,X0:X1]; d[:]=np.clip(d*(1-p[...,3:]/255.)+p[...,:3],0,255).astype(dst.dtype)
clamp=lambda x,a=0.,b=1.:max(a,min(b,x))
def ease(t,a,b):  # smoothstep 0..1 between times a,b
    x=clamp((t-a)/max(1e-6,b-a)); return x*x*(3-2*x)
def outback(t,a,d=.32,s=1.9):  # pop-in with small overshoot
    x=clamp((t-a)/d); return 0. if t<=a else 1+(s+1)*(x-1)**3+s*(x-1)**2
def spring(t,a,f=3.2,z=5.):
    x=t-a; return 0. if x<=0 else 1-np.exp(-z*x)*np.cos(2*np.pi*f*x)
