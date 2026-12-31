import numpy as np,cv2,json,sys,shapely as S
from shapely.geometry import shape
sys.path.insert(0,'src'); import terra as T
P=[p for q in json.load(open('/home/claude/uscan/data/ne_10m_admin_0_countries.json'))['features'] for p in S.get_parts(shape(q['geometry']))]
def land(h,w,b):
    m=np.zeros((h,w),np.uint8); kx,ky=w/(b[1]-b[0]),h/(b[3]-b[2]); f=lambda r:np.round(np.stack([(np.array(r.coords)[:,0]-b[0])*kx,(b[3]-np.array(r.coords)[:,1])*ky],1)*8).astype(np.int32)
    for p in P:
        z=p.bounds
        if z[2]<b[0] or z[0]>b[1] or z[3]<b[2] or z[1]>b[3]: continue
        cv2.fillPoly(m,[f(p.exterior)]+[f(r) for r in p.interiors],255,cv2.LINE_AA,3)
    return m
for n,b in [('G',(-180,180,-90,90))]+[('P_%s_c'%k,v[:4]) for k,v in T.REG.items()]:
    a=np.load(f'data/{n}.npy'); m=land(*a.shape[:2],b)
    for i in range(0,a.shape[0],500):
        q=a[i:i+500].astype(np.float32); s=1-m[i:i+500].astype(np.float32)/255; pale=np.clip((q[...,2]-95)/110,0,1)*s*(q[...,1]>150); L=q.mean(2,keepdims=True)/225; c=np.array([238,196,120],np.float32)*L; k=(pale*.9)[...,None]; a[i:i+500]=np.clip(q*(1-k)+c*k,0,255)
    np.save(f'data/{n}.npy',a)
import os
if not os.path.exists('data/clouds.orig.npy'): os.rename('data/clouds.npy','data/clouds.orig.npy')
c=np.load('data/clouds.orig.npy').astype(np.float32)/255; r=np.random.default_rng(3); h,w=c.shape; d=np.zeros_like(c)
for s,A in((34,1),(16,.7),(7,.5),(3,.3)): n=r.standard_normal((h//s+3,w//s+1)).astype(np.float32); n=np.hstack([n,n[:,:3]]); d+=A*cv2.resize(n,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)[:h,:w]
d=np.clip(.5+d/d.std()*.27,0,1); soft=cv2.GaussianBlur(c,(0,0),5); o=np.clip(soft*1.15*d**1.15+c*.18*d,0,1); k=np.linspace(0,1,60)[None]; o[:,-60:]=o[:,-60:]*(1-k)+o[:,:1]*k; np.save('data/clouds.npy',(o*235).astype(np.uint8))
