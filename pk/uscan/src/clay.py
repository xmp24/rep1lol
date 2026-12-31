"""Layer 2 CLAY: neutral relief heights + extruded country slabs.
height(plate) -> float32 0..1 (sea = 0, 1.0 = HKM km of real height, x east / y south); height_u16(plate) = read-only memmap /65535 (use it in strips).
relief_slope(plate,rows) -> physical dz/dx, dz/dy (km/km) of a row strip.
slab(frame,cam,name,h_km,top,side_bgr,...) draws a country as a block, in place.
Rebuild:  python3 src/clay.py [--force] [full|east]
"""
import numpy as np, cv2, json, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import ROOT,PLATES,W,H,plate_size,w2ll
C=ROOT+'/work/cache'; HKM=6.5; SEA8=23.; MPL=8.85/231     # km per 8-bit level of the bump map
_c={}
def height_u16(plate):
    if plate not in _c:
        f=f'{C}/clay_{plate}.npy'
        if not os.path.exists(f): _build(plate)
        _c[plate]=np.load(f,mmap_mode='r')
    return _c[plate]
def height(plate):
    a=height_u16(plate); o=np.empty(a.shape,np.float32)
    for y in range(0,a.shape[0],512): o[y:y+512]=a[y:y+512]*np.float32(1/65535.)
    return o
def relief_slope(plate,y0,y1):
    a=height_u16(plate); k=PLATES[plate][4]; Y0,Y1=max(0,y0-1),min(a.shape[0],y1+1)
    gy,gx=np.gradient(a[Y0:Y1].astype(np.float32)*(HKM/65535/k)); s=slice(y0-Y0,y0-Y0+(min(y1,a.shape[0])-y0)); return gx[s],gy[s]

# ---------------------------------------------------------------- build: true heights + shape-from-shading
NR=3000  # equirect rows used (lat 90 .. -10), 30 px per degree
def _equirect():
    """Heights in km on the 10800x3000 equirect grid. The shaded relief is a directional derivative of the terrain (light NW, checked: r=0.82
    against the bump map), so solve  min |dH/dl - B|^2 + lam |H - H0|^2  in Fourier space: slow part from the bump map, ridges from the shading."""
    f=C+'/clay_eq.npy'
    if os.path.exists(f): return np.load(f)
    import scipy.fft as F
    G=lambda a,s:cv2.GaussianBlur(a,(0,0),s,borderType=cv2.BORDER_REFLECT)
    m=np.zeros((NR,10800),np.uint8)
    for q in json.load(open(ROOT+'/data/ne_10m_land.json'))['features']:
        g=q['geometry']
        for p in ([g['coordinates']] if g['type']=='Polygon' else g['coordinates']):
            cv2.fillPoly(m,[np.round(((np.array(r)[:,:2]*[1,-1]+[180,90])*30-.5)*16).astype(np.int32) for r in p],255,shift=4)
    s=cv2.imread(ROOT+'/data/shadedrelief.jpg')[:NR]; L=np.log(np.maximum(8,cv2.cvtColor(s,cv2.COLOR_BGR2GRAY)).astype(np.float32)); del s
    M=G((cv2.erode(m,np.ones((3,3),np.uint8))>250).astype(np.float32),.7)            # no coast halo
    B=M*(L-G(L*M,7)/(G(M,7)+1e-3)); del L
    B=np.clip(B,-.45,.45)/.031
    d=cv2.imread(ROOT+'/data/elev_bump_4k.jpg',0).astype(np.float32)-SEA8
    big=lambda a:cv2.resize(a,(10800,5400),interpolation=cv2.INTER_CUBIC)[:NR]
    rug=G(np.abs(B),9)/(G(M,9)+.02); mt=np.clip((rug-.5)/1.6,0,1); mt=mt*mt*(3-2*mt)   # 0 plains .. 1 mountains
    H0=big(G(d,.6)); H0+= (big(G(d,3.))-H0)*(1-mt)                                       # no 8-bit steps on the plains
    ky=F.fftfreq(NR*1,1.)[:,None].astype(np.float32); kx=F.rfftfreq(10800,1.)[None].astype(np.float32)
    k=np.hypot(kx,ky); D=1j*2*np.pi*(kx+ky)*np.float32(.7071); D2=np.abs(D)**2
    FB=F.rfft2(B,workers=2); FH=F.rfft2(H0,workers=2)
    def solve(l0,l1):
        lam=l0+(l1-l0)*np.clip((k-.12)/.12,0,1)**2; Q=(np.conj(D)*FB+lam*FH)/(D2+lam); Q*=np.exp(-(k/.47)**8); return F.irfft2(Q,s=(NR,10800),workers=2)
    Hm=solve(.55,.35); Hp=solve(.07,1.1); h=Hp+(Hm-Hp)*mt; h+=mt*.55*(h-G(h,1.6))
    h=np.maximum(h,0)*MPL*(cv2.dilate(m,np.ones((3,3),np.uint8))>0)
    # extend land heights a little over the sea so sampling at the coast never dips
    w=(m>128).astype(np.float32); e=G(h*w,2.5)/(G(w,2.5)+1e-3); h=np.where(m>128,h,e).astype(np.float32)
    np.save(f,h); np.save(C+'/clay_eqrug.npy',mt.astype(np.float16)); return h

import numba as nb
@nb.njit(inline='always',fastmath=True)
def _hash(i,j,s):
    h=nb.uint32(i*374761393+j*668265263+s*1274126177); h=nb.uint32((h^(h>>nb.uint32(13)))*nb.uint32(1274126177)); return nb.uint32(h^(h>>nb.uint32(16)))
@nb.njit(inline='always',fastmath=True)
def _grad(x,y,s):
    """gradient noise: value, d/dx, d/dy"""
    i=int(np.floor(x)); j=int(np.floor(y)); u=x-i; v=y-j
    a=u*u*u*(u*(u*6-15)+10); b=v*v*v*(v*(v*6-15)+10); da=30*u*u*(u*(u-2)+1); db=30*v*v*(v*(v-2)+1)
    q=0.; gx=0.; gy=0.
    for n in range(2):
        for m in range(2):
            t=(_hash(i+m,j+n,s)&1023)*0.006135923; cx=np.cos(t); cy=np.sin(t); w=cx*(u-m)+cy*(v-n)
            A=a if m else 1-a; Bb=b if n else 1-b; dA=da if m else -da; dB=db if n else -db
            q+=A*Bb*w; gx+=dA*Bb*w+A*Bb*cx; gy+=A*dB*w+A*Bb*cy
    return q,gx,gy
@nb.njit(parallel=True,fastmath=True)
def _detail(h,gx,gy,rug,lake,X0,Y0,k,lmin,out):
    """Adds drainage: gullies that run down the local slope and branch octave by octave (procedural erosion), + faint plains texture.
    h km; gx,gy = physical slope of h; everything in world km so both plates carry the same pattern."""
    hh,ww=h.shape
    for r in nb.prange(hh):
        y=Y0+(r+.5)*k
        for c in range(ww):
            x=X0+(c+.5)*k; z=h[r,c]
            if z<0: out[r,c]=0; continue
            sx=gx[r,c]; sy=gy[r,c]; ru=rug[r,c]; dry=1-lake[r,c]
            # soft swells: give flat land a direction to drain to
            l=46.; am=.0011+.0016*ru; add=0.
            for o in range(4):
                if l<lmin: break
                q,a,b=_grad(x/l+7.3*o,y/l-3.1*o,11+o); w=1-abs(q)*1.6; g=-1.6*(1 if q>0 else -1)
                if o<1: w=q; g=1.
                add+=am*l*.5*w; sx+=am*.5*g*a; sy+=am*.5*g*b; l*=.47; am*=.95
            l=13.; amp=.62; keep=1.
            for o in range(5):
                if l<lmin: break
                s=np.sqrt(sx*sx+sy*sy)+1e-7; ux=-sy/s; uy=sx/s
                px=x/l*.75; py=y/l*.75; i=int(np.floor(px)); j=int(np.floor(py)); cs=0.; sn=0.; wt=0.
                for n in range(-1,2):
                    for m in range(-1,2):
                        hs=_hash(i+m,j+n,40+o); dx=px-(i+m+.15+.7*(hs&1023)/1023.); dy=py-(j+n+.15+.7*((hs>>nb.uint32(10))&1023)/1023.)
                        w=1-(dx*dx+dy*dy)/1.72
                        if w<=0: continue
                        w=w*w*w; ph=8.3776*(dx*ux+dy*uy); cs+=w*np.cos(ph); sn+=w*np.sin(ph); wt+=w
                mg=np.sqrt(cs*cs+sn*sn)+1e-6; st=min(1.,mg/(wt*.45+1e-6)); ch=np.sqrt(max(0.,.5+.5*cs/mg)); sh=np.sqrt(max(0.,.5-.5*cs/mg)+.035)
                # ridge profile: sharp crest, rounded gully
                v=.5*(1-2*sh)+.5*cs/mg; dv=-(.25/sh+.5)*sn/mg
                sl=s*s/(s+.016)/(1+s*1.2); A=amp*sl*st*keep*(.55+.45*ru)
                add+=A*l*.1592*v; sx+=A*dv*ux; sy+=A*dv*uy
                keep*=.72+.28*min(1.,s*9); l*=.5; amp*=.82
            out[r,c]=z+add*dry

@nb.njit(parallel=True,fastmath=True)
def _warp(X,Y,k):
    """small world-space wobble: breaks the soft round look of the 3.7 km source cells into crooked ridges"""
    a=np.empty((len(Y),len(X)),np.float32); b=np.empty_like(a)
    for r in nb.prange(len(Y)):
        for c in range(len(X)):
            l=17.; am=.115; u=0.; v=0.
            for o in range(4):
                if l<k*3: break
                u+=am*l*_grad(X[c]/l,Y[r]/l,70+o)[0]; v+=am*l*_grad(X[c]/l+31.7,Y[r]/l-12.3,80+o)[0]; l*=.5
            a[r,c]=u; b[r,c]=v
    return a,b
def _build(plate):
    from shapes import mask
    os.makedirs(C,exist_ok=True); eq=_equirect(); rg=np.load(C+'/clay_eqrug.npy').astype(np.float32)
    P=8; eq=np.pad(eq,((0,0),(P,P)),'wrap'); rg=np.pad(rg,((0,0),(P,P)),'wrap')
    x0,y0,_,_,k=PLATES[plate]; w,h=plate_size(plate); out=np.lib.format.open_memmap(f'{C}/clay_{plate}.tmp.npy','w+',np.uint16,(h,w)); lm,lk=mask(plate,'land'),mask(plate,'lakes')
    X=x0+(np.arange(w)+.5)*k; B=256; pad=6
    for a in range(0,h,B):
        n=min(B,h-a); Y=y0+(np.arange(a-pad,a+n+pad)+.5)*k; xx,yy=np.meshgrid(X,Y); wx,wy=_warp(X,Y,float(k)); lo,la=w2ll(xx+wx,yy+wy)
        u=(((lo+180)%360)*30-.5+P).astype(np.float32); v=((90-la)*30-.5).astype(np.float32)
        z=cv2.remap(eq,u,v,cv2.INTER_LANCZOS4 if k>1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); r=cv2.remap(rg,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        if k<1: z=cv2.GaussianBlur(z,(0,0),1.6)      # 3.7 km source cells: no lattice in the slopes
        gy,gx=np.gradient(z,k); s=slice(pad,pad+n); L=lk[a:a+n].astype(np.float32)/255; M=lm[a:a+n].astype(np.float32)/255
        z=np.where((M>0)|(L>0),z[s],-1).astype(np.float32); o=np.empty_like(z)
        _detail(z,gx[s].astype(np.float32),gy[s].astype(np.float32),r[s],L,float(x0),float(y0+a*k),float(k),k*2.8,o)
        o=np.maximum(o,0)+.035; o=o*np.minimum(1,M+L)-.012*L; out[a:a+n]=np.clip(o/HKM*65535+.5,0,65535)
    if plate=='full' and os.path.exists(C+'/clay_tex.npy'): os.remove(C+'/clay_tex.npy')
    out.flush(); del out; os.replace(f'{C}/clay_{plate}.tmp.npy',f'{C}/clay_{plate}.npy'); print('clay',plate,flush=True)

# ---------------------------------------------------------------- slabs
LAKE_MIN,ISLE_MIN=6000.,1200.
_s={}
def _rings(name,tol):
    """points, next index, smoothed outward normal; small islands stay flat on the map, only big lakes are holes"""
    q=(name,tol)
    if q not in _s:
        from shapes import poly
        rs=[]
        for r in poly(name,tol,ISLE_MIN):
            x,y=r[:,0].astype(float),r[:,1].astype(float); A=.5*np.sum(x*np.roll(y,-1)-np.roll(x,-1)*y)
            if A>0 or A<-LAKE_MIN: rs.append(r.astype(np.float64))
        n=np.cumsum([0]+[len(r) for r in rs]); p=np.concatenate(rs); nx=np.arange(len(p))+1; nx[n[1:]-1]=n[:-1]; N=[]
        for r in rs:
            m=min(3,(len(r)-1)//2) or 1; d=np.roll(r,-m,0)-np.roll(r,m,0); d/=np.hypot(*d.T)[:,None]+1e-9; N.append(np.stack([d[:,1],-d[:,0]],1))
        _s[q]=(p,n,nx.astype(np.int64),np.concatenate(N))
    return _s[q]
def _project(cam,p,z):
    q=cam.P@np.stack([p[:,0],p[:,1],np.full(len(p),float(z)),np.ones(len(p))]); return q[0]/q[2],q[1]/q[2],q[2]
@nb.njit(fastmath=True,cache=True)
def _walls(img,zb,x0,y0,d0,x1,y1,d1,nxt,lum,side,lo):
    """z-buffered vertical walls into a BGRA buffer. 0 = ground, 1 = top edge. Only camera-facing quads."""
    HH,WW=zb.shape; tx=np.empty(3); ty=np.empty(3); td=np.empty(3); tv=np.empty(3); tl=np.empty(3)
    for i in range(len(x0)):
        j=nxt[i]
        if (x0[j]-x0[i])*(y1[i]-y0[i])-(y0[j]-y0[i])*(x1[i]-x0[i])<0 and (x1[j]-x1[i])*(y1[j]-y0[j])-(y1[j]-y1[i])*(x1[j]-x0[j])<0: continue
        for t in range(2):
            tx[0],ty[0],td[0],tv[0],tl[0]=x0[i],y0[i],d0[i],0.,lum[i]
            if t==0:
                tx[1],ty[1],td[1],tv[1],tl[1]=x0[j],y0[j],d0[j],0.,lum[j]; tx[2],ty[2],td[2],tv[2],tl[2]=x1[j],y1[j],d1[j],1.,lum[j]
            else:
                tx[1],ty[1],td[1],tv[1],tl[1]=x1[j],y1[j],d1[j],1.,lum[j]; tx[2],ty[2],td[2],tv[2],tl[2]=x1[i],y1[i],d1[i],1.,lum[i]
            A=(tx[1]-tx[0])*(ty[2]-ty[0])-(tx[2]-tx[0])*(ty[1]-ty[0])
            if abs(A)<1e-9: continue
            Y0=max(0,int(np.floor(ty.min()))); Y1=min(HH-1,int(np.ceil(ty.max()))); X0=max(0,int(np.floor(tx.min()))); X1=min(WW-1,int(np.ceil(tx.max())))
            for y in range(Y0,Y1+1):
                # barycentrics are linear in x: b=b0+bx*x, c=c0+cx*x -> exact pixel span of the row
                bx=(ty[2]-ty[0])/A; b0=(-tx[0]*(ty[2]-ty[0])-(tx[2]-tx[0])*(y-ty[0]))/A; cx=-(ty[1]-ty[0])/A; c0=((tx[1]-tx[0])*(y-ty[0])+tx[0]*(ty[1]-ty[0]))/A
                lo_=float(X0); hi_=float(X1); ok=True
                for n in range(3):
                    m0=b0 if n==0 else c0 if n==1 else 1-b0-c0; m1=bx if n==0 else cx if n==1 else -bx-cx; m0+=.002
                    if m1>1e-12: lo_=max(lo_,-m0/m1)
                    elif m1<-1e-12: hi_=min(hi_,-m0/m1)
                    elif m0<0: ok=False
                if not ok: continue
                for x in range(int(np.ceil(lo_)),int(np.floor(hi_))+1):
                    if zb[y,x]<0: continue
                    b=b0+bx*x; c=c0+cx*x; a=1-b-c; d=a*td[0]+b*td[1]+c*td[2]
                    if d>=zb[y,x]: continue
                    zb[y,x]=d; v=a*tv[0]+b*tv[1]+c*tv[2]; g=v*v*(3-2*v); s=lo+(1-lo)*(.35*v+.65*g)
                    q=v*6.; q-=np.floor(q); s*=(a*tl[0]+b*tl[1]+c*tl[2])*(1-.07*(q<.16)); 
                    if v>.93: s*=1.12
                    for n in range(3): img[y,x,n]=min(255.,side[n]*s)
                    img[y,x,3]=255
@nb.njit(cache=True)
def _hide(zb,m):
    for y in range(zb.shape[0]):
        for x in range(m.shape[1]):
            if m[y>>1,x]==255: zb[y,2*x]=-1; zb[y,2*x+1]=-1      # under the top face: never visible
class _Lift:
    """camera whose Hplate maps the plane z = h, so core.warp() can sample a plate for the raised top face"""
    def __init__(s,cam,h): s.w=cam.w; s.P=cam.P; s.h=h
    def Hplate(s,n):
        x0,y0,_,_,k=PLATES[n]; Q=np.stack([s.P[:,0],s.P[:,1],s.P[:,3]+s.h*s.P[:,2]],1); return Q@np.array([[k,0,x0+k/2],[0,k,y0+k/2],[0,0,1.]])
def warp_top(cam,plate,img,key,h_km):
    """like core.warp but on the raised plane z = h_km: use its result as slab(top=...)"""
    from core import warp
    return warp(_Lift(cam,h_km),plate,img,key)
def _tex():
    if 'tex' not in _s:
        f=C+'/clay_tex.npy'
        if not os.path.exists(f): a=preview_clay('full'); np.save(f,a)
        _s['tex']=np.load(f)
    return _s['tex']
def slab_shapes(cam,name,h_km):
    """-> (top_mask uint8 1080p antialiased, top rings, ground rings) in screen px, for anyone who needs to clip or cast from the slab"""
    p,n,_,_=_rings(name,_tol(cam)); o=[]
    for z in (h_km,0.):
        x,y,_=_project(cam,p,z); q=np.stack([x,y],1); o.append([q[a:b] for a,b in zip(n[:-1],n[1:])])
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[_fx(r) for r in o[0]],255,cv2.LINE_AA,4); return m,o[0],o[1]
_tol=lambda cam:.7 if cam.w<2200 else 3. if cam.w<9000 else 8.
_fx=lambda r:np.round(np.clip(r,-8000,8000)*16).astype(np.int32)
_wb={}
def slab(frame,cam,name,h_km,top,side_bgr,rim=(255,255,255),a=1.0,relief=.55,rim_px=None,shadow=.55):
    """Country as an extruded block, drawn in place on the 1920x1080 BGR frame. top: BGR tuple (gets the clay relief, strength `relief`) or a 1080p BGR image
    already warped with warp_top(). rim=None: no line. shadow: contact shadow strength (0 = leave it to SUN)."""
    if a<=0 or h_km<0: return frame
    base=frame.copy() if a<1 else None; p,n,nxt,N=_rings(name,_tol(cam)); x1,y1,d1=_project(cam,p,h_km); x0,y0,d0=_project(cam,p,0.); cut=list(zip(n[:-1],n[1:]))
    split=lambda x,y:[np.stack([x[i:j],y[i:j]],1) for i,j in cut]
    R=split(x1,y1); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[_fx(r) for r in R],255,cv2.LINE_AA,4)
    if shadow>0 and h_km>0:                                      # soft contact shadow, lower right
        g=np.zeros((H//4,W//4),np.uint8); ns=8
        for i in range(ns,-1,-1):
            f=i/ns; sx,sy,_=_project(cam,p+np.array([.55,.42])*h_km*f,0.); cv2.fillPoly(g,[_fx(r/4-.375) for r in split(sx,sy)],int(255*(1-.5*f)),cv2.LINE_8,4)
        pk=cam.f/cam.d*h_km; g=cv2.GaussianBlur(g,(0,0),1.2+min(9,pk*.035)); g=cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR)
        g=cv2.convertScaleAbs(g,alpha=-shadow*min(1,pk/14),beta=255); cv2.multiply(frame,cv2.cvtColor(g,cv2.COLOR_GRAY2BGR),frame,1/255.)
    if h_km>0:
        S=2
        if 'i' not in _wb: _wb['i']=np.zeros((H*S,W*S,4),np.uint8); _wb['z']=np.zeros((H*S,W*S),np.float32)
        X0,X1=np.clip([min(x0.min(),x1.min())-2,max(x0.max(),x1.max())+3],0,W).astype(int); Y0,Y1=np.clip([min(y0.min(),y1.min())-2,max(y0.max(),y1.max())+3],0,H).astype(int)
        if X1>X0 and Y1>Y0:
            I=_wb['i'][:(Y1-Y0)*S,:(X1-X0)*S]; Z=_wb['z'][:(Y1-Y0)*S,:(X1-X0)*S]; I[:]=0; Z[:]=1e9; _hide(Z,m[Y0:Y1,X0:X1])
            lum=np.clip(.84-.30*N[:,0]-.10*N[:,1],.45,1.2); t=lambda x,o:(x-o+.5)*S-.5
            _walls(I,Z,t(x0,X0),t(y0,Y0),d0,t(x1,X0),t(y1,Y0),d1,nxt,lum,np.asarray(side_bgr[:3],np.float64),.30)
            I=cv2.resize(I,(X1-X0,Y1-Y0),interpolation=cv2.INTER_AREA); d=frame[Y0:Y1,X0:X1]   # premultiplied after the area resize
            k=cv2.cvtColor(255-I[...,3],cv2.COLOR_GRAY2BGR); d[:]=cv2.add(cv2.multiply(d,k,scale=1/255.),I[...,:3])
    if isinstance(top,np.ndarray) and top.ndim==3: T=top
    else:
        T=np.empty_like(frame); T[:]=tuple(int(c) for c in top[:3])
        if relief>0:
            g=_warp_tex(cam,h_km); lut=np.clip(1+relief*(np.arange(256)-163)/163.,.25,1.45)
            hi=np.stack([np.clip(np.where(lut<1,c*lut,c+(255-c)*(lut-1)*.9),0,255) for c in top[:3]],1).astype(np.uint8); T=cv2.LUT(cv2.cvtColor(g,cv2.COLOR_GRAY2BGR),hi[None])
    M=cv2.cvtColor(m,cv2.COLOR_GRAY2BGR); cv2.add(cv2.multiply(frame,255-M,scale=1/255.),cv2.multiply(T,M,scale=1/255.),frame)
    if rim is not None:
        w=float(rim_px or np.clip(2.6+(5000-cam.w)/2500,2.2,4.0)); w0=int(w); er=lambda n:cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*n+1,2*n+1)),borderValue=255)
        e=cv2.addWeighted(er(w0),1-(w-w0),er(w0+1),w-w0,0); L=cv2.cvtColor(cv2.subtract(m,e),cv2.COLOR_GRAY2BGR)      # inner stroke: narrow fjords stay open
        cv2.add(cv2.multiply(frame,255-L,scale=1/255.),cv2.multiply(L,tuple(float(c) for c in rim)+(0.,),scale=1/255.),frame)
    if a<1: cv2.addWeighted(frame,a,base,1-a,0,frame)
    return frame
def _warp_tex(cam,h):
    from core import mip
    k=PLATES['full'][4]; lv=int(np.clip(np.floor(np.log2(max(1,cam.w/W/k*1.15))),0,5)); t=_tex(); m=mip('clay_tex',t)[lv]; S=np.diag([t.shape[1]/m.shape[1],t.shape[0]/m.shape[0],1.])
    return cv2.warpPerspective(m,_Lift(cam,h).Hplate('full')@S,(W,H),flags=cv2.INTER_LINEAR,borderValue=163)

# ---------------------------------------------------------------- preview
def preview_clay(plate,rows=None,cols=None,ex=None):
    """neutral grey relief (uint8 HxW), light from NW; plate or a crop of it"""
    a=height_u16(plate); h,w=a.shape; y0,y1=rows or (0,h); c0,c1=cols or (0,w); ex=ex or 7.; o=np.empty((y1-y0,c1-c0),np.uint8); l=np.array([-.62,-.62,.48]); l/=np.linalg.norm(l)
    for y in range(y0,y1,512):
        e=min(y1,y+512); gx,gy=relief_slope(plate,y,e); gx,gy=gx[:,c0:c1]*ex,gy[:,c0:c1]*ex
        s=np.hypot(gx,gy)+1e-6; f=s**-.25*.75; gx,gy=gx*f,gy*f
        q=(-gx*l[0]-gy*l[1]+l[2])/np.sqrt(1+gx*gx+gy*gy); q=np.clip(q,0,1)*.95+.05
        o[y-y0:e-y0]=np.where(a[y:e,c0:c1]>0,np.clip(q**.9*300,0,255),70)
    return o
if __name__=='__main__':
    for p in [a for a in sys.argv[1:] if a in PLATES] or list(PLATES):
        if '--force' in sys.argv or not os.path.exists(f'{C}/clay_{p}.npy'): _build(p)
        im=preview_clay(p); cv2.imwrite(f'{ROOT}/work/clay_{p}.jpg',cv2.resize(im,(1600,int(1600*im.shape[0]/im.shape[1])),interpolation=cv2.INTER_AREA),[1,93])
