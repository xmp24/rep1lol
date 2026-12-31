"""FlagChar: a cloth flag that acts. Everything is a pure function of time when `mood` is a schedule [(t0,mood),...]."""
import numpy as np, cv2, os
from artkit import *
import numba as nb
@nb.njit(cache=True,fastmath=True,nogil=True)
def _cloth(C,W_,sd,g,tx,ty):
    """shade the warped cloth with the fold map (grid step g) and lay thickness + cloth over premultiplied canvas C (views of the same size)"""
    h,w=W_.shape[:2]; kf=np.array([1.0,1.08,1.12],np.float32)
    for y in range(h):
        gy=y//g; fy=(y-gy*g)/g; yb=y-ty
        for x in range(w):
            a=W_[y,x,3]; ab=W_[yb,x-tx,3] if yb>=0 and x>=tx else 0
            if a==0 and ab==0: continue
            if ab and a<255:
                i=255-ab
                for c in range(3): C[y,x,c]=(C[y,x,c]*i)//255+int(W_[yb,x-tx,c]*.42)
                C[y,x,3]=(C[y,x,3]*i)//255+ab
            if a:
                gx=x//g; fx=(x-gx*g)/g; s=(sd[gy,gx]*(1-fx)+sd[gy,gx+1]*fx)*(1-fy)+(sd[gy+1,gx]*(1-fx)+sd[gy+1,gx+1]*fx)*fy; hi=max(0.,s-.16)*170*a/255; i=255-a
                for c in range(3): C[y,x,c]=min(255,(C[y,x,c]*i)//255+int(max(0.,min(float(a),W_[y,x,c]*(1+s*kf[c])+hi))+.5))
                C[y,x,3]=min(255,(C[y,x,3]*i)//255+a)
@nb.njit(cache=True,fastmath=True,nogil=True)
def _comp(d,o,S,p,a):
    h,w=o.shape
    for y in range(h):
        for x in range(w):
            oo=o[y,x]; s=S[y,x]
            if oo==0 and s==0: continue
            k=(1-s*(.42/255)*a)*(1-oo*a/255); wb=max(0.,(oo-p[y,x,3])*a)
            for c in range(3): d[y,x,c]=int(min(255.,d[y,x,c]*k+wb*(.985 if c<2 else 1.)+p[y,x,c]*a+.5))
@nb.njit(cache=True,fastmath=True,nogil=True)
def _eye(n,ex,ey,lkx,lky,pup,lid,lt,bk,low,LC):
    """one eye (sclera, iris, lids, lashes, socket shade) -> premultiplied BGRA uint8 (2n+1 square)"""
    N=2*n+1; o=np.zeros((N,N,4),np.uint8); px=ex*.9; I=.56*(.86+.14*pup); c=np.zeros(3); INK=np.array([30.,18.,22.]); s01=lambda v:min(1.,max(0.,v))
    for j in range(N):
        Y=(j-n)/ey
        for i in range(N):
            X=(i-n)/ex; r=np.sqrt(X*X+Y*Y); q=min(.36,max(0.,1.36-r))/.36
            if q<=0: continue
            E_=s01((1-r)*px+.5); In=s01((.925-r)*px+.5); ao=.42*q*q*(1-E_)
            if E_>0:
                k=1-.24*s01(-Y-.25)-.10*s01(r-.55); c[0],c[1],c[2]=244*k,248*k,255*k
                ix,iy=X-lkx*.36,(Y-lky*.36)*ey/ex; ir=np.sqrt(ix*ix+iy*iy); ia=s01((I-ir)*px+.5)
                if ia>0:
                    g=s01((iy/I+1)/2); d=1-.55*s01((ir-I*.80)/(I*.2)); pa=s01((I*.62*pup-ir)*px+.5)
                    for b,(u,v,w) in enumerate(((40.,120.,18.),(34.,78.,10.),(48.,60.,14.))): z=(u*(1-g)+v*g)*d; z=z*(1-pa)+w*pa; c[b]=c[b]*(1-ia)+z*ia
                    for hx_,hy_,hr in((-.19,-.23,.17),(.2,.2,.075)):
                        ha=s01((hr-np.sqrt((ix-hx_)**2+(iy-hy_)**2))*px+.5)
                        for b in range(3): c[b]=c[b]*(1-ha)+255*ha
                yl=-1+2*lid+X*lt*ex/ey*(1-bk)-.16*(1-X*X)*(1-2*lid); la=s01((yl-Y)*ey+.5); sh=1-.38*s01(1-(Y-yl)/.24)*(1-la); lk=1.06+.30*max(-1.,min(1.,-(Y+.35))); ln=s01(.055*ey-abs(yl-Y)*ey+.5) if lid>-.05 else 0.
                yb=1-2*low+1.2*low*X*X; lb=s01((Y-yb)*ey+.5) if low>.02 else 0.; l2=s01(.035*ey-abs(yb-Y)*ey+.5) if low>.02 else 0.
                for b in range(3):
                    z=c[b]*sh; z=z*(1-la)+LC[b]*lk*la; z=z*(1-ln)+INK[b]*ln; z=z*(1-lb)+LC[b]*.92*lb; z=z*(1-l2)+INK[b]*l2; c[b]=z*In+(36.,22.,26.)[b]*(1-In)
            for b in range(3): o[j,i,b]=int(max(0.,min(255.,c[b]*E_+(30.,16.,18.)[b]*ao)))
            o[j,i,3]=int((E_+ao)*255)
    return o
ASP=1.42
LEAF="m4890 4430-45-863a95 95 0 0 1 111-98l859 151-116-320a65 65 0 0 1 20-73l941-762-212-99a65 65 0 0 1-34-79l186-572-542 115a65 65 0 0 1-73-38l-105-247-423 454a65 65 0 0 1-111-57l204-1052-327 189a65 65 0 0 1-91-27l-332-652-332 652a65 65 0 0 1-91 27l-327-189 204 1052a65 65 0 0 1-111 57l-423-454-105 247a65 65 0 0 1-73 38l-542-115 186 572a65 65 0 0 1-34 79l-212 99 941 762a65 65 0 0 1 20 73l-116 320 859-151a95 95 0 0 1 111 98l-45 863z"
def star(x,y,r,c='#fdfbf3'):
    return P('M'+' L'.join(f'{x+(r if i%2==0 else r*.4)*np.sin(i*np.pi/5):.1f},{y-(r if i%2==0 else r*.4)*np.cos(i*np.pi/5):.1f}' for i in range(10))+'Z',c)
def flag_svg(c,W=1420,H=1000):
    if c.startswith('usa'):
        n=15 if c=='usa1812' else 13; R,B='#c4202e','#22336f'; s=f'<rect width="{W}" height="{H}" fill="#f8f3e8"/>'+''.join(f'<rect y="{i*H/n:.2f}" width="{W}" height="{H/n+.6:.2f}" fill="{R}"/>' for i in range(0,n,2)); ch=(8 if n==15 else 7)*H/n; cw=W*.42; s+=f'<rect width="{cw}" height="{ch}" fill="{B}"/>'
        if n==15:
            for r in range(5):
                for k in range(3): s+=star(cw*(.17+.27*k+(.12 if r%2 else 0)),ch*(.12+.19*r),40)
        else:
            for r in range(9):
                for k in range(6-(r%2)): s+=star(cw*((1+2*k+(r%2))/12),ch*(r+1)/10,23)
        return s
    if c=='canada': return f'<rect width="{W}" height="{H}" fill="#fbf7ef"/><rect width="{W*.21}" height="{H}" fill="#d8202a"/><rect x="{W*.79}" width="{W*.21}" height="{H}" fill="#d8202a"/><g transform="translate({W/2} {H*.505}) scale(.2) translate(-4800 -2430)">'+P(LEAF,'#d8202a')+'</g>'
    return f'<svg width="{W}" height="{H}" viewBox="0 0 60 30" preserveAspectRatio="none"><clipPath id="t"><path d="M30,15 h30 v15 z v15 h-30 z h-30 v-15 z v-15 h30 z"/></clipPath><path d="M0,0 v30 h60 v-30 z" fill="#1c2f6e"/><path d="M0,0 L60,30 M60,0 L0,30" stroke="#f7f2e8" stroke-width="6"/><path d="M0,0 L60,30 M60,0 L0,30" clip-path="url(#t)" stroke="#c81d2c" stroke-width="4"/><path d="M30,0 v30 M0,15 h60" stroke="#f7f2e8" stroke-width="10"/><path d="M30,0 v30 M0,15 h60" stroke="#c81d2c" stroke-width="6"/></svg>'
PADX,PADY=60,170   # texture padding (icicles hang in the bottom pad); texture H=1000
def _tex(c):
    """float-ready BGRA textures (normal, frosted), size (1420+2*PADX)x(1000+2*PADY)"""
    fn=[f'{A}/flag_{c}_{k}.png' for k in 'nf']
    if all(map(os.path.exists,fn)): return [cv2.imread(f,-1) for f in fn]
    W,H=1420,1000; im=raster(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">{flag_svg(c)}</svg>')[...,:3].astype(np.float32)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); we=1+.03*np.sin(xx*np.pi/2.5)*np.sin(yy*np.pi/2.5)+.022*noise(H,W,((2,.4),(5,.3),(60,.8)),5)
    im*=we[...,None]; ed=np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy)); im*=(1-.30*np.exp(-ed/14)-.10*np.exp(-ed/70))[...,None]
    st=(np.abs(ed-24)<2.6)&(((xx+yy)%26)<16); im[st]=im[st]*.45+np.array([215,235,245])*.55; im+= (26*np.exp(-((ed-34)/5)**2))[...,None]
    if c=='usa1812': im=im*np.array([.90,.965,1.0],np.float32)
    r=52; q=np.hypot(np.maximum(r-np.minimum(xx,W-1-xx),0),np.maximum(r-np.minimum(yy,H-1-yy),0)); a=np.clip(r-q+.5,0,1)
    n=cv2.copyMakeBorder(np.dstack([np.clip(im,0,255),a*255]).astype(np.uint8),PADY,PADY,PADX,PADX,cv2.BORDER_CONSTANT,value=(0,0,0,0)); f=n.astype(np.float32)
    hh,ww=n.shape[:2]; D=cv2.distanceTransform((n[...,3]>127).astype(np.uint8),cv2.DIST_L2,5); N=noise(hh,ww,((26,.45),(60,1),(120,.8)),9); fr=np.clip((74+30*N-D)/62,0,1)**.8*(n[...,3]/255.); sp=noise(hh,ww,((2,.6),(4,1)),11)
    ice=np.dstack([np.full_like(fr,255),246+4*sp,226+9*sp]); f[...,:3]=f[...,:3]*np.array([1.06,.96,.84],np.float32)*(1-.92*fr[...,None])+ice*(.92*fr[...,None]); pass
    R=np.random.default_rng(6); ic='' ; g,u=grad([(0,'#f3fcff'),(.5,'#a9defa'),(1,'#5aa9dd')],0,0,.8,1)
    x=90.
    while x<W-60:
        w_=R.uniform(24,46); l=R.uniform(45,150); ic+=P(f'M{PADX+x-w_},{PADY+H-26} Q{PADX+x},{PADY+H-34} {PADX+x+w_},{PADY+H-26} Q{PADX+x+w_*.4},{PADY+H+l*.3} {PADX+x+3},{PADY+H+l} L{PADX+x-3},{PADY+H+l} Q{PADX+x-w_*.4},{PADY+H+l*.3} {PADX+x-w_},{PADY+H-26}Z',u,'#3f86b8',4)+L(f'M{PADX+x-w_*.4},{PADY+H-8} Q{PADX+x-w_*.2},{PADY+H+l*.3} {PADX+x-2},{PADY+H+l*.7}','#fff',5,'opacity=".8"'); x+=w_*R.uniform(1.5,2.6)
    I=paint([(g+ic,dict(bevel=9,k=.5))],ww,hh).astype(np.float32); ia=I[...,3:]/255; al=np.maximum(f[...,3:],I[...,3:]); f[...,:3]=f[...,:3]*(1-ia)+I[...,:3]*ia; f[...,3:]=al; f=np.clip(f,0,255).astype(np.uint8)
    # bleed colour outwards so that interpolation at the edge never picks up black
    for z in(n,f):
        m=(z[...,3]<250).astype(np.uint8); k=cv2.blur((z[...,:3]*(1-m)[...,None]).astype(np.float32),(41,41)); kw=cv2.blur((1-m).astype(np.float32),(41,41)); fill=k/np.maximum(kw,1e-3)[...,None]; s=(z[...,3]<2)&(kw>0); z[...,:3][s]=np.clip(fill[s],0,255)
    cv2.imwrite(fn[0],n); cv2.imwrite(fn[1],f); return [n,f]
def hands_art(kind):
    """220x220, wrist at (110,196), pointing up. right hand (thumb on the left)."""
    g,u=grad([(0,'#ffffff'),(.55,'#f7f4f0'),(1,'#cfc9d6')],0,0,.7,1); o='#3a3344'; sw=6; cu=g+P('M74,176 Q110,188 146,176 L150,200 Q110,214 70,200Z',u,o,sw)
    F=lambda x0,y0,x1,y1,r:L(f'M{x0},{y0} L{x1},{y1}',o,2*r+sw*2-2)+L(f'M{x0},{y0} L{x1},{y1}','#fbf9f5',2*r)
    if kind=='open': l=[(F(84,136,42,104,14),{}),(F(92,110,82,42,14.5)+F(114,106,118,30,15)+F(136,116,156,52,14),{}),(cu+P('M72,120 Q76,92 112,92 Q150,94 150,126 Q152,176 134,184 Q106,192 84,180 Q66,160 72,120Z',u,o,sw)+P('M80,128 Q84,98 112,98 Q142,100 144,126 Z','#fbf9f5'),{})]
    elif kind=='point': l=[(F(104,116,96,22,15.5),{}),(cu+P('M68,130 Q68,100 104,100 Q152,96 156,130 Q158,176 134,184 Q106,192 84,180 Q64,164 68,130Z',u,o,sw),{}),(L('M112,112 q20,-4 22,10 q0,12 -16,14 M118,136 q20,-4 22,8 q0,12 -18,14',o,5)+F(86,150,116,136,12),{})]
    elif kind=='hold': l=[(cu+P('M66,126 Q70,92 106,92 Q150,92 152,130 Q152,176 134,184 Q106,192 84,180 Q62,160 66,126Z',u,o,sw),{}),(F(134,112,100,88,13)+F(140,136,100,116,13)+F(86,144,84,100,13),{})]
    else: l=[(cu+P('M62,130 Q64,92 108,92 Q154,92 156,130 Q158,176 134,184 Q106,192 84,180 Q60,166 62,130Z',u,o,sw),{}),(L('M88,96 v26 M112,94 v28 M134,98 v24',o,5)+F(72,140,112,146,13),{})]
    return paint([(a,{**dict(bevel=13,k=.3,sh=.25),**b}) for a,b in l],220,220,tex=.008)
B0=dict(lid=.1,low=.0,lt=0.,by=0.,ba=0.,bs=0.,pup=1.,es=1.,mw=.13,mc=.45,mo=0.,ms=0.,rot=0.,bob=1.,amp=1.,lx=0.,ly=0.,cold=0.,leg=0.,chat=0.,drop=0.,quill=0.,L=(-.86,.40),R=(.86,.40),Lr=-150.,Rr=150.,Lt='fist',Rt='fist',bend=1.)
M={ 'confident':dict(lid=.26,lt=7,ba=11,bs=.045,by=.005,mw=.15,mc=.5,ms=.5,L=(-.60,.36),R=(.60,.36),Lr=70,Rr=-70),
 'writing':dict(lid=.36,by=.01,bs=.03,ba=4,mw=.10,mc=.3,ms=.6,lx=.35,ly=.75,rot=3,L=(-.46,.62),R=(.46,.56),Lr=-170,Rr=-40,Lt='open',Rt='hold',quill=1.,bob=.35),
 'marching':dict(lid=.2,lt=11,ba=15,by=-.01,mw=.13,mc=.25,mo=.05,leg=1.,L=(-.93,.36),R=(.93,.36),bob=0.),
 'bored':dict(lid=.55,low=.10,by=-.012,bs=.05,mw=.105,mc=-.12,ms=-.4,lx=.5,ly=.1,rot=-2.5,L=(-.80,.47),R=(.44,.42),Lr=-165,Rr=-75,Rt='open',bob=.4,amp=.7),
 'shocked':dict(lid=-.2,by=.085,ba=-7,pup=.6,es=1.17,mw=.07,mc=0,mo=.17,L=(-.60,.10),R=(.60,.10),Lr=18,Rr=-18,Lt='open',Rt='open',amp=1.5),
 'proud':dict(lid=.44,by=.035,ba=-3,mw=.175,mc=.75,mo=.03,rot=-4,ly=-.25,L=(-.60,.36),R=(.16,.40),Lr=70,Rr=-80,Rt='open'),
 'sad':dict(lid=.34,lt=-15,ba=-19,by=.02,pup=1.12,mw=.10,mc=-.6,ly=.4,rot=2,L=(-.66,.55),R=(.66,.55),Lr=-172,Rr=172,bob=.35,amp=.55,drop=1.),
 'cold':dict(lid=.18,lt=-9,ba=-14,by=.02,pup=.85,mw=.125,mc=-.15,mo=.05,chat=1.,cold=1.,L=(.27,.36),R=(-.27,.42),Lr=68,Rr=-68,Lt='open',Rt='open',bob=.0,amp=.6),
 'curious':dict(lid=.0,by=.03,bs=.06,pup=1.12,mw=.06,mc=.1,mo=.035,rot=5,lx=.3,ly=-.35,L=(-.60,.36),R=(.20,.42),Lr=70,Rr=-28,Rt='point'),
 'wave':dict(lid=.08,by=.03,mw=.17,mc=.8,mo=.05,L=(-.60,.36),R=(.98,-.22),Lr=70,Rr=0,Rt='open'),
 'point':dict(lid=.2,ba=8,by=.01,mw=.14,mc=.5,mo=.03,L=(-.60,.36),R=(1.06,.02),Lr=70,Rr=80,Rt='point',lx=.5)}
M={k:{**B0,**v} for k,v in M.items()}
#            speed kwave amp  bounceHz bounce sway swayHz jitter lid colour
PERS={'usa':(9.,1.25,.040,2.1,.050,1.6,1.05,'#2c3d80'),'usa1812':(9.,1.25,.040,2.1,.050,1.6,1.05,'#33437c'),'canada':(4.6,.95,.036,.55,.018,4.2,.42,'#b51a24'),'britain':(3.0,1.7,.014,.32,.007,.7,.22,'#1d2f6c')}
QT=np.array([-0.13856658,0.15928361])  # nib - hand offset in h
SEED={'usa':1,'usa1812':2,'canada':3,'britain':4}
def _bgr(c): return tuple(float(x) for x in hx(c)[::-1])
_hc={}
def _hand(kind,s):
    k=(kind,s)
    if k not in _hc:
        fn=f'{A}/hand_{kind}.png'
        if not os.path.exists(fn): cv2.imwrite(fn,hands_art(kind))
        im=cv2.imread(fn,-1); im=cv2.resize(im,(s,s),interpolation=cv2.INTER_AREA).astype(np.float32); im[...,:3]*=im[...,3:]/255; _hc[k]=im.astype(np.uint8)
    return _hc[k]
def _paste(C,pm,A_):
    """premultiplied patch through affine A_ (2x3, patch px -> canvas px) over premultiplied canvas, uint8"""
    h,w=pm.shape[:2]; q=A_[:,:2]@np.array([[0,w,w,0],[0,0,h,h]],float)+A_[:,2:]; x0,y0=np.maximum(np.floor(q.min(1)).astype(int)-1,0); x1,y1=np.ceil(q.max(1)).astype(int)+2; x1,y1=min(x1,C.shape[1]),min(y1,C.shape[0])
    if x1<=x0 or y1<=y0: return
    B=A_.copy(); B[:,2]-=(x0,y0); s=cv2.warpAffine(pm,B,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR); d=C[y0:y1,x0:x1]; ia=cv2.merge([255-s[...,3]]*4); C[y0:y1,x0:x1]=cv2.add(cv2.multiply(d,ia,scale=1/255.),s)
def _poly(C,pts,col): cv2.fillPoly(C,[np.round(np.asarray(pts)*64).astype(np.int32)],(*col[:3],255.),cv2.LINE_AA,6)
def _strip(pts,w0,w1=None):
    """constant/tapered width band polygon around a polyline"""
    p=np.asarray(pts,float); d=np.gradient(p,axis=0); d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-9; n=np.stack([-d[:,1],d[:,0]],1); w=(np.linspace(w0,w1 if w1 is not None else w0,len(p)) if np.isscalar(w0) else w0)[:,None]/2; return np.vstack([p+n*w,(p-n*w)[::-1]])
class FlagChar:
    """country: usa1812 | usa | canada | britain. h_px in draw() = height of the cloth (the whole sticker with hands is ~1.35x wider/taller)."""
    def __init__(s,country): s.c=country; s.T=_tex(country); s.p=PERS[country]; s.cache={}; s.lid=_bgr(s.p[7]); s.hist=[]; s.sd=SEED[country]; s.r=np.random.default_rng(s.sd); s.bl=np.cumsum(s.r.uniform(2.,3.9,60))-1.2
    def _texs(s,h):
        if h not in s.cache:
            k=h/1000.; sz=(int(round(s.T[0].shape[1]*k)),int(round(s.T[0].shape[0]*k))); o=[]
            for z in s.T:
                q=cv2.resize(z,sz,interpolation=cv2.INTER_AREA); a=q[...,3:].astype(np.float32)/255; q=q.astype(np.float32); q[...,:3]*=a; o.append(q.round().astype(np.uint8))
            if len(s.cache)>12: s.cache.clear()
            s.cache[h]=o
        return s.cache[h]
    def pose(s,t,mood):
        """blended parameters at time t"""
        if isinstance(mood,str):
            if not s.hist or s.hist[-1][1]!=mood: s.hist=[x for x in s.hist if x[0]<t][-3:]+[(t if s.hist else -9,mood)]
            sc=s.hist
        else: sc=mood
        past=[x for x in sc if x[0]<=t] or [sc[0]]; cur=M[past[-1][1]]; q=dict(cur); q['age']=t-past[-1][0]; q['name']=past[-1][1]
        if len(past)>1:
            x=min(1.,(t-past[-1][0])/.34); y=1+2.1*(x-1)**3+1.1*(x-1)**2; y0=1-(1-x)**3; pr=M[past[-2][1]]
            for k,v in cur.items():
                if isinstance(v,str): q[k]=v if x>.35 else pr[k]
                elif isinstance(v,tuple): q[k]=tuple(a+(b-a)*y for a,b in zip(pr[k],v))
                else: q[k]=pr[k]+(v-pr[k])*(y0 if k in('cold','lid','leg','quill','mo','drop','chat') else y)
        return q
    def render(s,h,t,mood,look=(0,0),talk=False,hands=None,fx=0.,fy=0.):
        """premultiplied BGRA (no outline) at final scale; returns (img, (ox,oy) origin of the cloth centre, points)"""
        q=s.pose(t,mood); SS=1.5 if h<150 else 1.25 if h<220 else 1.0; H=h*SS; spd,kw,am,bh,ba_,sw,sh,_=s.p; am*=q['amp']; ex=[v[:2] for v in (hands or {}).values()]; qq=q['quill']>.3; ex+=[(s.qa[0]-QT[0],s.qa[1]-QT[1])] if qq and getattr(s,'qa',None) is not None else []; hw2=max([1.375]+[abs(v[0])+(.75 if qq else .3) for v in ex]); ctop=max([.80]+[(.85 if qq else .35)-v[1] for v in ex]); cbot=max([1.06+.42*q['leg']]+[v[1]+.35 for v in ex]); CW,CH=int(2*hw2*h)+4,int((ctop+cbot)*h)+4; cw,ch=int(CW*SS),int(CH*SS); C=np.zeros((ch,cw,4),np.uint8)
        # --- body motion
        w=2*np.pi*bh; br=.012*np.sin(2*np.pi*.3*t+s.sd); rot=q['rot']+sw*np.sin(2*np.pi*sh*t+s.sd); by=0.; sq=1+br
        if s.c.startswith('usa'): b=abs(np.sin(w*t/2)); by-=ba_*b*q['bob']; sq+=(.05*b-.02)*q['bob']
        elif s.c=='canada': by-=ba_*np.sin(w*t)*q['bob']
        else: by-=ba_*np.sin(w*t)*q['bob']; rot+=1.6*np.clip(np.sin(2*np.pi*.17*t)*6-5,0,1)
        mf=2.15 if s.c.startswith('usa') else 1.7; mp=2*np.pi*mf/2*t
        if q['leg']>.01: by-=q['leg']*(.055*abs(np.sin(mp))+.0); rot+=q['leg']*3.6*np.sin(mp); sq+=q['leg']*.03*(abs(np.sin(mp))-.5)
        shx=0.
        if q['chat']>.01: shx=q['chat']*.0085*np.sin(2*np.pi*13*t); rot+=q['chat']*.8*np.sin(2*np.pi*11*t+1); sq*=1-.03*q['chat']
        if q['name']=='shocked': e=np.exp(-q['age']*6); by-=.12*np.sin(min(1,q['age']/.28)*np.pi); sq+=.10*e*np.cos(q['age']*26); shx+=.004*np.sin(t*70)
        if q['name']=='sad': by+=.02; sq*=.965
        if q['name']=='bored': sq*=1-.025*(.5+.5*np.sin(2*np.pi*.35*t)); 
        cx,cy=(CW//2+fx)*SS,(int(ctop*h)+fy)*SS; a=np.radians(rot); S0=np.array([[1/np.sqrt(sq),0],[0,np.sqrt(sq)]]); R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])@S0*H; o=np.array([cx+shx*H,cy+by*H]); Ri=np.linalg.inv(R)
        def disp(x,y):
            u=x/ASP; p=2*np.pi*(kw*u+.20*y)-spd*t; amp=am*(.42+1.5*np.abs(u)**1.5*1.6); return .34*amp*np.cos(p*.9+y*2.4),amp*np.sin(p)+.28*amp*np.sin(2.3*p+y*3+1),p
        def fw(x,y): dx,dy,_=disp(x,y); return R@np.array([x+dx,y+dy])+o
        # --- legs (behind the cloth)
        ink=(58.,42.,48.)
        if q['leg']>.02:
            for i,sd in enumerate((-1,1)):
                ph=mp+(np.pi if i else 0); up=max(0,np.sin(ph)); hp=fw(sd*.24,.44); gy=cy+(.5+.36*q['leg'])*H; ft=np.array([cx+(sd*.24+.10*np.cos(ph))*H,gy-.13*up*H]); kn=(hp+ft)/2+np.array([(.03+.10*up)*H,0]); tt=np.linspace(0,1,14)[:,None]; c_=(1-tt)**2*hp+2*tt*(1-tt)*kn+tt**2*ft
                _poly(C,_strip(c_,.066*H),ink); _poly(C,_strip(c_-[.008*H,0],.026*H),(120.,98.,106.)); r=18*up; ca,sa=np.cos(np.radians(r)),np.sin(np.radians(r)); bt=np.array([(-.055,-.05),(.045,-.05),(.055,-.005),(.12,.012),(.142,.045),(.13,.066),(-.06,.066),(-.07,.03)])*H; e=np.linspace(0,1,8,endpoint=False)[:,None]; bt=np.vstack([bt[j]*(1-e)+bt[(j+1)%8]*e for j in range(8)]); bt=np.stack([sum(np.roll(bt[:,k],m) for m in(-2,-1,0,1,2))/5 for k in(0,1)],1)@np.array([[ca,sa],[-sa,ca]])
                _poly(C,bt+ft,(26.,20.,24.)); _poly(C,bt*[.8,.62]+ft+[-.006*H,-.008*H],(74.,52.,58.)); _poly(C,bt*[.5,.2]+ft+[.0,-.022*H],(130.,104.,112.))
        # --- cloth
        tx=s._texs(int(round(H))); lv=round(np.clip(q['cold'],0,1)*12)/12; T=tx[0] if lv==0 else tx[1] if lv==1 else cv2.addWeighted(tx[0],1-lv,tx[1],lv,0)
        rx,ry=.90,.72+.0*lv; X0,Y0=max(0,int(o[0]-rx*H)),max(0,int(o[1]-ry*H)); X1,Y1=min(cw,int(o[0]+rx*H)),min(ch,int(o[1]+ry*H)); g=8; gx,gy=np.arange(X0,X1+g,g,dtype=np.float32),np.arange(Y0,Y1+g,g,dtype=np.float32); GX,GY=np.meshgrid(gx,gy)
        lx,ly=Ri[0,0]*(GX-o[0])+Ri[0,1]*(GY-o[1]),Ri[1,0]*(GX-o[0])+Ri[1,1]*(GY-o[1]); dx,dy,p=disp(np.clip(lx,-.75,.75),np.clip(ly,-.55,.7)); k=int(round(H))/1000.; mx=(lx-dx+ASP/2)*H+PADX*k; my=(ly-dy+.5)*H+PADY*k
        f=(.35+1.3*np.abs(lx/ASP)**1.2*1.6)*min(1.6,am/.03)**.6; sd=.20*f*np.cos(p+.5)+.10*f*np.cos(2.3*p+ly*3+1.6)+.05*np.cos(5*p*.7+ly*7)-.10*(ly)-.05*lx; hw,hh_=X1-X0,Y1-Y0
        MM=np.float32([[g,0,0],[0,g,0]]); upm=lambda z:cv2.warpAffine(z.astype(np.float32),MM,(hw,hh_),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        W_=cv2.remap(T,upm(mx),upm(my),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); _cloth(C[Y0:Y1,X0:X1],W_,np.pad(sd,((0,1),(0,1)),mode='edge').astype(np.float32),g,int(round(.012*H)),int(round(.022*H)))
        # --- face
        lkx=np.clip(q['lx']*(1 if look==(0,0) or look is None else 0)+(look[0] if look else 0),-1,1); lky=np.clip(q['ly']*(1 if look==(0,0) or look is None else 0)+(look[1] if look else 0),-1,1)
        if q['name'] in('confident','proud','bored','curious') : lkx+=.18*np.sign(np.sin(t*1.1+s.sd))*min(1,abs(np.sin(t*1.1+s.sd))*6)
        if q['name']=='writing': lkx+=.25*np.sin(t*5)
        i=np.searchsorted(s.bl,t%s.bl[-1]); bt=min(abs(t%s.bl[-1]-s.bl[j]) for j in(max(0,i-1),min(i,len(s.bl)-1))); bk_=np.clip(1.25-bt/.085,0,1); fc=np.array([.02*lkx,-.085+.015*lky]); er=np.array([.112,.148])*q['es']*H
        RU=R/H; ang=RU@np.linalg.inv(S0)
        for sdn in(-1,1):
            c_=fw(fc[0]+sdn*.128*q['es'],fc[1]); n=int(max(er)*1.42)+2; lid=q['lid']+(1.06-q['lid'])*bk_; lw=q['low']+(.06*max(0,q['mc'])*1.4 if q['lid']<.5 else 0); pm=_eye(n,float(er[0]),float(er[1]),float(lkx),float(lky),float(q['pup']),float(lid),float(np.tan(np.radians(q['lt']))*(-sdn)),float(bk_),float(lw),np.array(s.lid))
            A2=np.hstack([ang,(c_-ang@np.array([n,n]))[:,None]]); _paste(C,pm,A2)
            # brow
            bx=np.linspace(-1,1,13); yb0=fc[1]-.148*q['es']-.050-q['by']-(q['bs'] if sdn>0 else 0)-.022*bk_*-1; th_=np.radians(q['ba'])*sdn; pts=[]
            for x_ in bx: X_=x_*.098; pts.append(fw(fc[0]+sdn*.133*q['es']+X_*np.cos(th_)+0,yb0-.022*(1-x_*x_)-X_*np.sin(th_)))
            wd=np.interp(bx*sdn,[-1,-.6,.2,1],[.030,.046,.040,.012])*H; _poly(C,_strip(np.array(pts)+[0,.006*H],wd+.016*H),(30.,18.,22.)); _poly(C,_strip(pts,wd),(52.,34.,44.)); _poly(C,_strip(np.array(pts)-[0,.008*H],wd*.3),(104.,78.,92.))
        # mouth
        mo,mw=q['mo'],q['mw']
        if talk: v=abs(np.sin(t*17.3))*.55+abs(np.sin(t*11.1+1))*.45; mo=.018+.105*v*(.72 if s.c=='britain' else 1); mw=mw*(1.05-.28*v)
        if q['name']=='marching': mo=.02+.07*max(0,np.sin(mp*2))
        if q['chat']>.5: mo=.05
        x=np.linspace(-1,1,25); ym=.198+(.042 if s.c=='britain' else 0); sm=q['ms']*.045*x; cv=q['mc']*.075; ul=ym-cv*(1-0*x)*(-(x**2)+.5)*-1*-1+sm*-1; ul=ym+cv*(.5-x*x)*1.0-sm; bot=ul+mo*np.sqrt(np.maximum(0,1-x*x))*(1.15); top=ul-mo*np.sqrt(np.maximum(0,1-x*x))*(.55 if q['mc']<.2 else .12)
        def FW(xs,ys): return np.array([fw(a_,b_) for a_,b_ in zip(xs*mw+fc[0]*.6,ys)])
        t0_,b0_=FW(x,top),FW(x,bot); ln=(30.,16.,26.)
        if mo>.008:
            _poly(C,_strip(np.vstack([t0_,b0_[::-1],t0_[:1]]),.026*H),ln); _poly(C,np.vstack([t0_,b0_[::-1]]),(34.,18.,92.))
            if q['chat']>.5:
                j=.006*np.sin(2*np.pi*13*t); md=(top+bot)/2+j; _poly(C,np.vstack([FW(x,top+.006),FW(x,md-.004)[::-1]]),(240.,250.,252.)); _poly(C,np.vstack([FW(x,md+.004),FW(x,bot-.006)[::-1]]),(222.,236.,240.))
                for k_ in np.linspace(-.7,.7,6): j_=np.interp(k_,x,top),np.interp(k_,x,bot); _poly(C,_strip([fw(k_*mw,j_[0]),fw(k_*mw,(j_[0]+j_[1])/2),fw(k_*mw,j_[1])],.006*H),(150.,150.,160.))
            else:
                tg=np.maximum(bot-.055*np.sqrt(np.maximum(0,1-(x/.72)**2))*min(1,mo/.09),top+.3*(bot-top)); mk=np.abs(x)<.72
                if mk.sum()>3: _poly(C,np.vstack([FW(x[mk],tg[mk]),FW(x[mk],bot[mk]-.004)[::-1]]),(118.,104.,232.))
                tt=np.minimum(top+.030,top+.42*(bot-top)); mk=np.abs(x)<.86; _poly(C,np.vstack([FW(x[mk],top[mk]+.002),FW(x[mk],tt[mk])[::-1]]),(240.,250.,253.))
        else: _poly(C,_strip(FW(x,ul),np.interp(np.abs(x),[0,.8,1],[.030,.026,.018])*H),ln)
        for e in(0,-1):
            if q['mc']>.2: p_=fw(x[e]*mw*1.03+fc[0]*.6,ul[e]-.004); cv2.circle(C,tuple(np.round(p_*64).astype(int)),int(.0145*H*64),(*ln,255.),-1,cv2.LINE_AA,6)
        if s.c=='britain': # a neat little moustache
            for sdn in(-1,1):
                tt=np.linspace(0,1,14); X_=sdn*(.004+.115*tt); Y_=.112+.030*np.sin(tt*np.pi)-.050*tt**3+.004*np.sin(t*2.2); w_=(.012+.050*np.sin(np.pi*np.clip(tt*1.05,0,1))**.8*(1-tt*.55))*H; pp=np.array([fw(a_+fc[0]*.8,b_) for a_,b_ in zip(X_,Y_)]); _poly(C,_strip(pp,w_+.014*H),(24.,14.,18.)); _poly(C,_strip(pp,w_),(46.,66.,104.)); _poly(C,_strip(pp-[0,.006*H],w_*.3),(96.,130.,176.))
        if q['drop']>.3: # tear
            z=(t*.8)%1; p_=fw(fc[0]+.21,fc[1]+.08+.26*z*z); r_=.026*H*min(1,z*5)*min(1,(1-z)*5); tp=np.linspace(0,2*np.pi,20); sh_=np.stack([np.sin(tp)*np.sin(tp/2)**1.3,-np.cos(tp)*1.25],1)
            if r_>1: _poly(C,sh_*(r_+.008*H)+p_,(150.,90.,40.)); _poly(C,sh_*r_+p_,(250.,205.,130.)); cv2.circle(C,tuple(np.round((p_+[-r_*.25,r_*.35])*64).astype(int)),int(r_*.25*64),(255,255,255,255),-1,cv2.LINE_AA,6)
        # --- arms + hands
        hd={'L':[*q['L'],q['Lr'],q['Lt']],'R':[*q['R'],q['Rr'],q['Rt']]}
        nm=q['name']; ff=1. if s.c!='britain' else .4
        if nm=='marching':
            for k,sg in(('L',1),('R',-1)): z=np.sin(mp)*sg; hd[k][0]+=.05*z; hd[k][1]+=-.11*z; hd[k][2]=(-1 if k=='L' else 1)*(142-46*z)
        elif nm=='wave': z=np.sin(2*np.pi*2.2*t*(.6 if s.c!='usa' else 1)); hd['R'][2]+=22*z; hd['R'][0]+=.05*z
        elif nm=='writing': z=t*2*np.pi; hd['R'][0]+=.022*np.sin(z*5.1)+.06*((t*.7)%1)-.03; hd['R'][1]+=.014*np.sin(z*7.3+1); hd['R'][2]+=5*np.sin(z*5.1)
        elif nm=='bored': hd['R'][2]+=9*max(0,np.sin(t*9))*(np.sin(t*1.3)>0)
        elif nm=='curious': hd['R'][1]+=.012*np.sin(t*7)
        elif nm=='cold': hd['L'][1]+=.03*np.sin(t*11); hd['R'][1]-=.03*np.sin(t*11)
        elif nm=='point': hd['R'][0]+=.04*max(0,np.sin(t*2*np.pi*1.6))
        elif nm not in('shocked',): hd['L'][1]+=.008*np.sin(t*3.1)*ff; hd['R'][1]+=.008*np.sin(t*3.4+1)*ff
        if hands:
            for k,v in hands.items():
                v=list(v)+hd[k][len(v):]; hd[k]=v
        if getattr(s,'qa',None) is not None and q['quill']>.3:
            v=(np.array([cx,cy])+(np.array(s.qa)-QT)*H-o)@np.linalg.inv(R).T; hd['R'][0]=q['R'][0]*(1-q['quill'])+v[0]*q['quill']; hd['R'][1]=q['R'][1]*(1-q['quill'])+v[1]*q['quill']
        ptsout={}; hs=int(round(.38*H)); 
        for k,sg in(('L',-1),('R',1)):
            x_,y_,r_,ty=hd[k][:4]; hp=np.array([x_,y_]); sp=fw(sg*.685,.13); hw_=R@hp+o; ra=np.radians(r_); wr=hw_+np.array([-np.sin(ra),np.cos(ra)])*.095*H; dv=wr-sp; ds=np.hypot(*dv)+1e-6; LL=max((.56-.12*q['leg'])*H,ds*1.03); nn=np.array([-dv[1],dv[0]])/ds; nn=nn if nn[0]*sg>0 or (abs(nn[0])<.25 and nn[1]>0) else -nn; ct=(sp+wr)/2+nn*np.sqrt(max(0,LL*LL-ds*ds))*.95; tt=np.linspace(0,1,18)[:,None]; c_=(1-tt)**2*sp+2*tt*(1-tt)*ct+tt**2*wr
            _poly(C,_strip(c_,.052*H,.046*H),ink); _poly(C,_strip(c_-[.006*H,.008*H],.018*H,.014*H),(132.,108.,118.))
            ca,sa=np.cos(ra),np.sin(ra); fl=-1 if k=='L' else 1; mir=ty in('fist','open','hold','point')
            Am=np.array([[ca*fl,-sa],[sa*fl,ca]]); A2=np.hstack([Am,(hw_-Am@np.array([hs*.5,hs*.60]))[:,None]])
            if q['quill']>.3 and k=='R':
                from people import img; key=('quillpm',int(H))
                if key not in _hc:
                    z=img('quill'); z=cv2.resize(z,(int(.86*.857*H),int(.86*H)),interpolation=cv2.INTER_AREA).astype(np.float32); z[...,:3]*=z[...,3:]/255; _hc[key]=z.astype(np.uint8)
                Q=_hc[key]; qa=np.radians(-8+3*np.sin(2*np.pi*5.1*t)); QR=np.array([[np.cos(qa),-np.sin(qa)],[np.sin(qa),np.cos(qa)]]); gp=np.array([.31*Q.shape[1],.73*Q.shape[0]]); QA=np.hstack([QR,(hw_+np.array([-.02,-.05])*H-QR@gp)[:,None]]); _paste(C,Q,QA); tip=QA@np.array([.111*Q.shape[1],.952*Q.shape[0],1]); ptsout['quill_tip']=tip
            _paste(C,_hand(ty,hs),A2); ptsout['hand'+k]=hw_
        out=cv2.resize(C,(CW,CH),interpolation=cv2.INTER_AREA) if SS!=1 else C
        return out,(CW//2,int(ctop*h)),{k:(v/SS) for k,v in ptsout.items()}
    def draw(s,frame,sx,sy,h_px,t,mood='confident',look=(0,0),talk=False,hands=None,a=1.,scale=1.,outline=True,quill_at=None):
        """cloth centre at (sx,sy). returns screen points {'handL','handR','quill_tip'}. scale: extra pop scale (use outback).
        quill_at=(x,y): with mood 'writing', puts the nib on that screen point (use draw_letter's return value); letter should lie right/below, within ~1.1 h."""
        h=h_px*scale
        if h<12 or a<=0: return {}
        h=float(h)
        if quill_at is not None: s.qa=((quill_at[0]-sx)/h,(quill_at[1]-sy)/h)
        else: s.qa=None
        x0,y0=np.floor(sx),np.floor(sy); hi=int(np.ceil(h)); C,(ox,oy),pts=s.render(h if abs(scale-1)>1e-3 else round(h),t,mood,look,talk,hands,sx-x0,sy-y0)
        blit(frame,C,int(x0)-ox,int(y0)-oy,h*.0165 if outline else 0,h*.05,a); return {k:(v[0]+x0-ox,v[1]+y0-oy) for k,v in pts.items()}
def blit(dst,pm,x,y,r=4.,sh=10.,a=1.):
    """die-cut outline + warm inner edge + soft shadow for a premultiplied sprite, composited onto dst (BGR)"""
    h,w=pm.shape[:2]; X0,Y0,X1,Y1=max(0,x),max(0,y),min(dst.shape[1],x+w),min(dst.shape[0],y+h)
    if X1<=X0 or Y1<=Y0: return
    al=pm[...,3]
    if r>0:
        al0=al; k=2*int(np.ceil(r))+1; yy,xx=np.mgrid[-(k//2):k//2+1,-(k//2):k//2+1]; K=((xx*xx+yy*yy)<=r*r+.4).astype(np.uint8); o=cv2.max(cv2.GaussianBlur(cv2.dilate(al,K),(3,3),.7),al)
    else: o=al
    q=cv2.resize(o,(max(1,w//4),max(1,h//4)),interpolation=cv2.INTER_AREA); q=cv2.GaussianBlur(q,(0,0),max(.6,sh*.30/1.2)); M_=np.float32([[4,0,sh*.45],[0,4,sh*.95]]); S=cv2.warpAffine(q,M_,(w,h),flags=cv2.INTER_LINEAR)
    s_=(slice(Y0-y,Y1-y),slice(X0-x,X1-x)); d=dst[Y0:Y1,X0:X1]; o,al,S,c=o[s_],al[s_],S[s_],pm[s_][...,:3]
    if d.dtype==np.uint8: _comp(d,np.ascontiguousarray(o),np.ascontiguousarray(S),pm[s_],float(a)); return
    of=o.astype(np.float32)[...,None]*(a/255); sf=S.astype(np.float32)[...,None]*(.42*a/255); d[:]=d*(1-sf)*(1-of)+255*(of-al[...,None]*(a/255.))+c*a
