"""regional HD patches: python3 src/bake.py  -> data/P_<name>_c.npy (BGR u8), _h.npy (float32 km), data/G.npy global"""
import numpy as np,cv2,json
D='/home/claude/m3/data/'; U='/home/claude/uscan/data/'
REG={'andes':(-84,-56,-30,13.5,3),'euro':(-1,20,42,57,4),'us':(-126,-66,24,51,2),'mid':(-94,-80,37,47.5,4)}
hyp=np.load(D+'hyp.npy',mmap_mode='r'); ne2=np.load(D+'ne2.npy',mmap_mode='r'); gray=np.load(D+'gray.npy',mmap_mode='r')
bump=cv2.imread(U+'elev_bump_4k.jpg',0).astype(np.float32)
def look(h,n):
    """blend of both maps with stronger colour: vivid sea, greens and warm highlands"""
    h=h.astype(np.float32)/255; n=n.astype(np.float32)/255; sea=np.clip((h[...,0]-h[...,2])*6-.55,0,1)*np.clip((n.min(-1)-.93)*20,0,1); sea=cv2.GaussianBlur(sea,(0,0),.8)[...,None]
    l=h*.52+n*.48; m=l.mean(-1,keepdims=True); l=m+(l-m)*1.75; l=np.clip((l-.5)*1.32+.40,0,1); l=l**1.12
    s=h; m=s.mean(-1,keepdims=True); s=m+(s-m)*1.35; s=np.clip((s-.62)*1.5+.52,0,1)*np.array([.98,.90,.74],np.float32)
    o=l*(1-sea)+s*sea; return (np.clip(o,0,1)*255).astype(np.uint8)
def height(a,b,c,d):
    """km. true coarse heights + ridges recovered from the shaded relief (linear shape from shading, light from the NW)"""
    x0,x1,y0,y1=[int(round(v)) for v in((a+180)*60,(b+180)*60,(90-d)*60,(90-c)*60)]; g=gray[y0:y1,x0:x1].astype(np.float32)/255; H,W=g.shape
    xs=(np.arange(W)+.5+x0)/21600*bump.shape[1]-.5; ys=(np.arange(H)+.5+y0)/10800*bump.shape[0]-.5; z=cv2.remap(cv2.GaussianBlur(bump,(0,0),.8),*[q.astype(np.float32) for q in np.meshgrid(xs,ys)],cv2.INTER_CUBIC)
    flat=np.median(g); s=g-flat; p=cv2.copyMakeBorder(s,64,64,64,64,cv2.BORDER_REFLECT); fy=np.fft.fftfreq(p.shape[0])[:,None]; fx=np.fft.rfftfreq(p.shape[1])[None]
    L=2j*np.pi*(fx*.707+fy*.707); F=np.fft.rfft2(p); k2=fx**2+fy**2; Z=F*np.conj(L)/(np.abs(L)**2+.004+.9*k2*.02)*(1-np.exp(-k2/(.012**2))); d_=np.fft.irfft2(Z,p.shape)[64:-64,64:-64]
    return z,d_.astype(np.float32),(x0,y0)
def noise(H,W,sc,seed):
    r=np.random.default_rng(seed); o=np.zeros((H,W),np.float32); a=1.
    for s in sc: n=r.standard_normal((int(H/s)+3,int(W/s)+3)).astype(np.float32); n=1-2*np.abs(np.tanh(cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC))); o+=a*n; a*=.6
    return o
if __name__=='__main__':
    g=look(np.asarray(cv2.resize(np.asarray(hyp),(10800,5400),interpolation=cv2.INTER_AREA)),cv2.resize(np.asarray(ne2),(10800,5400),interpolation=cv2.INTER_AREA)); np.save(D+'G.npy',g); cv2.imwrite('work/G.jpg',cv2.resize(g,(2400,1200),interpolation=3)); print('G')
    for n,(a,b,c,d,k) in REG.items():
        z,dt,(x0,y0)=height(a,b,c,d); H,W=z.shape; s=(slice(y0,y0+H),slice(x0,x0+W)); col=look(np.asarray(hyp[s]),np.asarray(ne2[s]))
        rug=cv2.GaussianBlur(np.abs(dt),(0,0),6); rug=np.clip(rug/ (np.percentile(rug,97)+1e-6),0,1)
        zk=np.maximum(0,z/255*8.2-.82); h=zk+dt/ (np.std(dt[rug>.5])+1e-6)*.42*rug          # km
        land=1-np.clip((col[...,0].astype(np.float32)-col[...,2]-22)/18,0,1); h*=cv2.GaussianBlur(land,(0,0),1.2); h=np.maximum(h,0)
        C=cv2.resize(col,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC).astype(np.float32); bl=cv2.GaussianBlur(C,(0,0),k*.9); C=C+(C-bl)*.9
        R=cv2.resize(rug,(W*k,H*k)); N=noise(H*k,W*k,(k*5,k*2.4,k*1.2),3); gx=cv2.Sobel(N,cv2.CV_32F,1,0,ksize=3)+cv2.Sobel(N,cv2.CV_32F,0,1,ksize=3); L=cv2.resize(land,(W*k,H*k)); C*=(1+np.clip(gx*.045,-.2,.2)*(.12+.75*R)*L)[...,None]; C=np.clip(C,0,255).astype(np.uint8)
        np.save(D+f'P_{n}_c.npy',C); np.save(D+f'P_{n}_h.npy',h.astype(np.float32)); print(n,C.shape,'max km',h.max(),flush=True)
        px=lambda lo,la:float(zk[int((d-la)*60),int((lo-a)*60)]) if a<lo<b and c<la<d else None
        print({q:px(*v) for q,v in dict(elalto=(-68.2,-16.5),altip=(-67.5,-18.5),bogota=(-74.1,4.6),amazon=(-65,-5),blanc=(6.9,45.8),milan=(9.2,45.4),munich=(11.6,48.1),denver=(-105,39.7),chicago=(-88,41.8)).items() if px(*v) is not None})
