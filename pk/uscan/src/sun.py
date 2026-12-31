"""Layer 3 SUN: low NW sun over the relief (azimuth 315, altitude 35).
shade(plate) -> uint8 HxW read-only memmap, 128 = 1.0 = flat ground / water. Use: cv2.multiply(img, cv2.merge([s]*3), scale=1/128)
light(plate) -> uint8 HxWx3 BGR multiplier, 128 = 1.0: same light, ridges a touch warm, shadows a touch cool. cv2.multiply(img, light, scale=1/128)
slab_shadow(frame,cam,name,h_km,a) soft long shadow of a raised country on the ground (call BEFORE clay.slab(..., shadow=0)).
Rebuild:  python3 src/sun.py [--force] [full|east]
"""
import numpy as np, cv2, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import ROOT,PLATES,W,H
import numba as nb
C=ROOT+'/work/cache'; HKM=6.5; AZ,ALT=315.,35.; VER=4
_c={}
def _get(kind,plate):
    if (kind,plate) not in _c:
        f=f'{C}/sun_{kind}_{plate}.npy'; src=f'{C}/clay_{plate}.npy'
        if not os.path.exists(f) or (os.path.exists(src) and os.path.getmtime(src)>os.path.getmtime(f)): _build(plate)
        _c[kind,plate]=np.load(f,mmap_mode='r')
    return _c[kind,plate]
def shade(plate): return np.asarray(_get('shade',plate))
def light(plate): return np.asarray(_get('light',plate))

def _fill(h,w):
    """pull-push: continue the land heights smoothly over water, so no slope or shadow sees the shoreline"""
    if min(h.shape)<4: return np.where(w>1e-4,h/np.maximum(w,1e-4),0),None
    sz=(h.shape[1],h.shape[0]); q=((sz[0]+1)//2,(sz[1]+1)//2)
    a=cv2.resize(h,q,interpolation=cv2.INTER_AREA); b=cv2.resize(w,q,interpolation=cv2.INTER_AREA); s=np.maximum(1,b*2.5); 
    lo,_=_fill(a/np.maximum(b,1e-4)*np.minimum(1,b*2.5)*(b>1e-4),np.minimum(1,b*2.5))
    up=cv2.GaussianBlur(cv2.resize(lo,sz,interpolation=cv2.INTER_LINEAR),(0,0),1.); return h+(1-w)*up,None
@nb.njit(parallel=True,fastmath=True)
def _cast(z,k,ta0,ta1,smax,ux,uy):
    """horizon towards the sun -> 0 lit .. 1 in shadow, wide penumbra (sun disc enlarged)"""
    h,w=z.shape; o=np.empty((h,w),np.float32)
    for r in nb.prange(h):
        for c in range(w):
            z0=z[r,c]; m=-1.; s=1.2
            while s<smax:
                x=c+ux*s; y=r+uy*s
                if x<0 or y<0 or x>=w-1 or y>=h-1: break
                i=int(x); j=int(y); a=x-i; b=y-j
                v=(z[j,i]*(1-a)+z[j,i+1]*a)*(1-b)+(z[j+1,i]*(1-a)+z[j+1,i+1]*a)*b
                t=(v-z0)/(s*k)
                if t>m: m=t
                s=s*1.09+.45
            q=(m-ta0)/(ta1-ta0); q=0. if q<0 else 1. if q>1 else q; o[r,c]=q*q*(3-2*q)
    return o
@nb.njit(parallel=True,fastmath=True)
def _lit(z,k,L,Wt,ex):
    h,w=z.shape; o=np.empty((h,w),np.float32); sg=np.empty((h,w),np.float32); f0=0.
    for n in range(len(L)): f0+=Wt[n]*L[n,2]
    for r in nb.prange(h):
        r0=max(0,r-1); r1=min(h-1,r+1)
        for c in range(w):
            c0=max(0,c-1); c1=min(w-1,c+1)
            # Sobel-like slope: calmer than a plain difference
            gx=((z[r,c1]-z[r,c0])*2+z[r0,c1]-z[r0,c0]+z[r1,c1]-z[r1,c0])/(4*k*max(1,c1-c0)); gy=((z[r1,c]-z[r0,c])*2+z[r1,c0]-z[r0,c0]+z[r1,c1]-z[r0,c1])/(4*k*max(1,r1-r0))
            s=np.sqrt(gx*gx+gy*gy)+1e-7; t=ex*s; t=1.25*t/(t+.62)*(t/(t+.10))     # calm plains, no blow-out on cliffs
            gx*=t/s; gy*=t/s; n=1/np.sqrt(1+gx*gx+gy*gy); q=0.
            for m in range(len(L)): q+=Wt[m]*max(0.,(L[m,2]-gx*L[m,0]-gy*L[m,1])*n)
            o[r,c]=q/f0; sg[r,c]=t
    return o,sg
def _build(plate):
    from clay import height; from shapes import mask
    k=PLATES[plate][4]; z=height(plate)*HKM; lm=mask(plate,'land'); lk=mask(plate,'lakes')
    G=lambda a,s:cv2.GaussianBlur(a,(0,0),s) if s<9 else cv2.GaussianBlur(cv2.resize(cv2.GaussianBlur(cv2.resize(a,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA),(0,0),s/8),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR),(0,0),6)   # last blur: no 8 px lattice
    m=cv2.subtract(lm,lk); w=(cv2.erode(m,np.ones((3,3),np.uint8),iterations=2 if k<1 else 1)>250).astype(np.float32); z*=w; z,_=_fill(z,w); del w
    if k<1:                                                     # plains: remove the 3.7 km source lattice and zero-height creases, keep hills crisp
        b=G(z,6.5); gy,gx=np.gradient(G(z,14.),k); r=np.hypot(gx,gy); del gx,gy; r+=1.1*np.sqrt(np.maximum(G((z-b)**2,16.),0)); r=np.clip((r-.012)/.042,0,1)*np.clip((b-.05)/.07,0,1); r=G(r*r*(3-2*r),3.); z=b+(G(z,.6)-b)*r; del b,r
    d=lambda az,al:(np.sin(np.radians(az))*np.cos(np.radians(al)),-np.cos(np.radians(az))*np.cos(np.radians(al)),np.sin(np.radians(al)))
    L=np.array([d(AZ,ALT),d(AZ-52,42),d(AZ+52,42),d(0,89)]); Wt=np.array([.74,.12,.10,.10]); EX=dict(full=9.,east=6.5)[plate]
    q,t=_lit(z,k,L,Wt,EX)
    b=G(z,11./k); qb,_=_lit(b,k,L,Wt,EX*2.6); q*=.58+.42*qb; del b,qb          # whole ranges read as one lit body, not only small ridges
    ux,uy=np.sin(np.radians(AZ)),-np.cos(np.radians(AZ)); zx=dict(full=9.,east=6.5)[plate]
    cs=_cast(z*np.float32(zx),k,np.tan(np.radians(ALT-10)),np.tan(np.radians(ALT+9)),70. if k>1 else 110.,ux,uy); cs=G(cs,1.1 if k>1 else 1.8)
    # valleys darker, crests lighter, three sizes
    ao=np.zeros_like(z)
    for s,a in((3.2,.5),(9.,.75),(30.,.6)): px=s/k*1.; b=G(z,px); b-=z; b*=zx/s*a; ao+=np.tanh(b*1.1); del b
    ao*=np.clip(t*2.6,0,1)
    cr=np.clip(-ao,0,1); v=q*(1-.50*cs)*(1-.26*np.clip(ao,0,1.4))*(1+.13*cr); del q
    v=np.where(v>1,1+np.tanh((v-1)*1.35)*.50,v); v=np.where(v<.6,.30+.30*np.exp((v-.6)/.30),v)     # soft toe: shadows never go black
    M=m.astype(np.float32)/255; sea=1-.16*cs                              # mountains drop a faint shadow on water
    v=v*M+sea*(1-M); np.save(f'{C}/sun_shade_{plate}.npy',np.clip(v*128+.5,0,255).astype(np.uint8))
    o=np.lib.format.open_memmap(f'{C}/sun_light_{plate}.npy','w+',np.uint8,(*v.shape,3))
    hi=np.clip((v-1.02)/.5,0,1)*M; lo=np.clip((.95-v)/.6,0,1)
    for c,(a,b) in enumerate(((-.13,.17),(.005,.015),(.055,-.09))): o[...,c]=np.clip(v*(1+a*hi+b*lo)*128+.5,0,255)
    o.flush(); print('sun',plate,'land mean',round(float(v[M>.9].mean()),3),flush=True)
def slab_shadow(frame,cam,name,h_km,a=.5):
    """soft shadow of a country lifted h_km, thrown to the lower right; darker and sharper near the foot"""
    if h_km<=0 or a<=0: return frame
    from shapes import poly
    rs=poly(name,3. if cam.w>2200 else .7,1200.); q=4; m=10; acc=np.zeros((H//q,W//q),np.float32); L=h_km/np.tan(np.radians(ALT)); u=np.array([-np.sin(np.radians(AZ)),np.cos(np.radians(AZ))]); px=cam.f/cam.d*L/q
    for near,wt in((.35,.45),(1.,.55)):
        g=np.zeros((H//q,W//q),np.uint8)
        for i in range(m+1):
            p=[r+u*L*near*i/m for r in rs]; s=[np.stack(cam.project(r[:,0],r[:,1])[:2],1)/q for r in p]
            cv2.fillPoly(g,[np.round(np.clip(r,-3000,3000)*16).astype(np.int32) for r in s],255,cv2.LINE_AA,4)
        acc+=wt*cv2.GaussianBlur(g,(0,0),max(.8,min(14,px*near*.16))).astype(np.float32)/255
    acc=cv2.resize(acc,(W,H),interpolation=cv2.INTER_LINEAR)*a; frame[:]=cv2.multiply(frame,cv2.merge([1-acc*.86,1-acc*.95,1-acc]),dtype=cv2.CV_8U); return frame
if __name__=='__main__':
    for p in [a for a in sys.argv[1:] if a in PLATES] or list(PLATES):
        if '--force' in sys.argv: _build(p)
        l=light(p)
        from shapes import mask
        def show(a,b,c,d):
            q=l[a:b,c:d].astype(np.float32)/128; M=(cv2.subtract(mask(p,'land')[a:b,c:d],mask(p,'lakes')[a:b,c:d]).astype(np.float32))[...,None]/255
            return np.clip(q*(np.array([88,150,165],np.float32)*M+np.array([150,100,40],np.float32)*(1-M)),0,255).astype(np.uint8)
        im=show(0,l.shape[0],0,l.shape[1]); cv2.imwrite(f'{ROOT}/work/sun_{p}.jpg',cv2.resize(im,(1600,int(1600*im.shape[0]/im.shape[1])),interpolation=cv2.INTER_AREA),[1,93])
        for n,(x,y) in dict(full=dict(rockies=(2500,2700),lakes=(4500,2900)),east=dict(ny=(2700,2300),dc=(1900,3700)))[p].items(): cv2.imwrite(f'{ROOT}/work/sun_{p}_{n}.jpg',im[y:y+900,x:x+1400],[1,93])
