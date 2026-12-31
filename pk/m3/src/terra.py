"""Globe + true 3D relief in one raycaster.  cam=Cam(lon,lat,w_km,tilt,head); frame=draw(cam,t,...); cam.proj(lon,lat,alt_km)"""
import numpy as np,cv2,numba as nb,os
D='/home/claude/m3/data/'; W,H=1920,1080; F=1.55*W; R=6371.
REG={'andes':(-84,-56,-30,13.5,3),'euro':(-1,20,42,57,4),'us':(-126,-66,24,51,2),'mid':(-94,-80,37,47.5,4)}
rad=np.radians
def vec(lon,lat):
    lo,la=rad(np.asarray(lon,float)),rad(np.asarray(lat,float)); return np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],-1)
class Cam:
    def __init__(s,lon,lat,w,tilt=0.,head=0.,ex=None):
        s.lon,s.lat,s.w,s.tilt,s.head=lon,lat,w,tilt,head; lo,la=rad(lon),rad(lat); t,h=rad(tilt),rad(head); d=F*w/W/R
        n=vec(lon,lat); e=np.array([-np.sin(lo),np.cos(lo),0]); N=np.array([-np.sin(la)*np.cos(lo),-np.sin(la)*np.sin(lo),np.cos(la)])
        f=N*np.cos(h)+e*np.sin(h); r=e*np.cos(h)-N*np.sin(h)
        b=np.cos(t)*n-np.sin(t)*f; s.pos=n+d*b; s.fw=-b; s.r=r; s.u=np.sin(t)*n+np.cos(t)*f; s.d=d
        s.ex=float(np.clip(np.interp(np.log(w),np.log([120,400,1200,3000,7000]),[1.6,2.6,5.5,9,6]),0,20)) if ex is None else ex   # relief exaggeration
    def proj(s,lon,lat,alt=0.):
        """-> x,y,px_per_km,visible.  alt in true km (exaggerated like the ground)"""
        p=vec(lon,lat)*(1+np.asarray(alt,float)*s.ex/R)[...,None]; q=p-s.pos; z=q@s.fw; x=W/2+F*(q@s.r)/np.maximum(z,1e-6); y=H/2-F*(q@s.u)/np.maximum(z,1e-6)
        hz=(vec(lon,lat)@s.pos)>1.0; return x,y,F/np.maximum(z,1e-6)/R,hz&(z>0)
    def ground(s,lon,lat): return s.proj(lon,lat,hgt(lon,lat))
_c={}
def _mips(a,n):
    m=[a]
    for _ in range(n-1): m.append(np.ascontiguousarray(cv2.resize(m[-1],(max(2,m[-1].shape[1]//2),max(2,m[-1].shape[0]//2)),interpolation=cv2.INTER_AREA)))
    return m
def glob():
    if 'g' not in _c: _c['g']=_mips(np.load(D+'G.npy'),5)
    return _c['g']
def patch(n):
    if n not in _c: _c[n]=(_mips(np.load(D+f'P_{n}_c.npy'),6),np.load(D+f'P_{n}_h.npy'))
    return _c[n]
def hgt(lon,lat,n=None):
    lon,lat=np.asarray(lon,float),np.asarray(lat,float); o=np.zeros(np.broadcast(lon,lat).shape)
    for k in ([n] if n else ('andes','us','euro')):
        a,b,c,d,_=REG[k]; h=patch(k)[1]; i=((lon-a)*60).astype(int); j=((d-lat)*60).astype(int); ok=(i>2)&(i<h.shape[1]-3)&(j>2)&(j<h.shape[0]-3); v=np.where(ok,h[np.clip(j,0,h.shape[0]-1),np.clip(i,0,h.shape[1]-1)],0); o=np.maximum(o,v)
    return o
def clouds():
    if 'cl' not in _c:
        f=D+'clouds.npy'
        if not os.path.exists(f):
            r=np.random.default_rng(7); hh,ww=1024,2048; o=np.zeros((hh,ww),np.float32); a=1.
            for s in (190,90,42,20,9,4):
                n=r.standard_normal((hh//s+3,ww//s+1)).astype(np.float32); n=np.hstack([n,n[:,:3]]); q=cv2.resize(n,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)[s:s+hh,s:s+ww]; q=np.pad(q,((0,hh-q.shape[0]),(0,ww-q.shape[1])),'wrap'); o+=a*(q if s>60 else q+.35*np.abs(q)); a*=.62
            y,x=np.mgrid[0:hh,0:ww].astype(np.float32); wx=cv2.GaussianBlur(r.standard_normal((hh,ww)).astype(np.float32),(0,0),60); wx/=wx.std(); wy=cv2.GaussianBlur(r.standard_normal((hh,ww)).astype(np.float32),(0,0),60); wy/=wy.std(); o=cv2.remap(o,x+wx*46,y+wy*22,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
            o=(o-o.mean())/o.std(); np.save(f,(np.clip((o-.35)/1.5,0,1)**.8*255).astype(np.uint8))
        _c['cl']=np.ascontiguousarray(np.load(f))
    return _c['cl']
@nb.njit(inline='always',fastmath=True)
def _b1(a,u,v):
    h,w=a.shape
    if u<0: u=0.
    if v<0: v=0.
    if u>w-1.01: u=w-1.01
    if v>h-1.01: v=h-1.01
    i=int(u);j=int(v);x=u-i;y=v-j
    return (a[j,i]*(1-x)+a[j,i+1]*x)*(1-y)+(a[j+1,i]*(1-x)+a[j+1,i+1]*x)*y
@nb.njit(inline='always',fastmath=True)
def _b3(a,u,v,k):
    h,w=a.shape[:2]
    if u<0: u=0.
    if v<0: v=0.
    if u>w-1.01: u=w-1.01
    if v>h-1.01: v=h-1.01
    i=int(u);j=int(v);x=u-i;y=v-j
    return (a[j,i,k]*(1-x)+a[j,i+1,k]*x)*(1-y)+(a[j+1,i,k]*(1-x)+a[j+1,i+1,k]*x)*y
@nb.njit(inline='always',fastmath=True)
def _ss(x,a,b):
    t=(x-a)/(b-a); t=0. if t<0 else 1. if t>1 else t; return t*t*(3-2*t)
@nb.njit(parallel=False,fastmath=True,cache=True)
def _ray(out,dep,pos,fw,r,u,f,G,P,hh,pb,use,ex,L,lb,la,lift,CL,ct,ca,step,night,sat):
    H,W=out.shape[:2]; gh,gw=G.shape[:2]; ph,pw=P.shape[:2]; hh_,hw_=hh.shape; lh,lw=L.shape[:2]; ch,cw=CL.shape
    a0,a1,c0,c1=pb; pp=pos@pos; RD=180/np.pi; top=1+(6.6+lift)*ex/6371. if use else 1.0; sx=-.55;sy=.60;sz=.58
    sl=(sx*r[0]+sy*u[0]-sz*fw[0],sx*r[1]+sy*u[1]-sz*fw[1],sx*r[2]+sy*u[2]-sz*fw[2])
    for y in range(H):
        for x in range(W):
            X=(x*step+step*.5-960)/f; Y=(540-y*step-step*.5)/f; d0=fw[0]+r[0]*X+u[0]*Y; d1=fw[1]+r[1]*X+u[1]*Y; d2=fw[2]+r[2]*X+u[2]*Y; n=1/np.sqrt(d0*d0+d1*d1+d2*d2); d0*=n;d1*=n;d2*=n
            b=pos[0]*d0+pos[1]*d1+pos[2]*d2; disc=b*b-(pp-top*top); dm=np.sqrt(max(0.,pp-b*b)); dep[y,x]=1e9
            if disc<0 or -b<0:
                q=(dm-1); g=np.exp(-q/.030) if -b>0 else 0.; g2=np.exp(-q/.10) if -b>0 else 0.
                hs=np.sin(x*12.9898+y*78.233)*43758.5453; hs-=np.floor(hs); st=0.
                if hs>.99935: st=(hs-.99935)/.00065*200*(1-g2)
                out[y,x,0]=min(255,34+190*g+60*g2+st); out[y,x,1]=min(255,16+130*g+30*g2+st); out[y,x,2]=min(255,9+60*g+12*g2+st); continue
            q=np.sqrt(disc); t0=-b-q
            if t0<0: t0=0.
            di=b*b-(pp-1.); t1=-b-np.sqrt(di) if di>0 else -b+q
            ax=pos[0]+d0*t0;ay=pos[1]+d1*t0;az=pos[2]+d2*t0; bx=pos[0]+d0*t1;by=pos[1]+d1*t1;bz=pos[2]+d2*t1
            rb=np.sqrt(bx*bx+by*by+bz*bz); lo1=np.arctan2(by,bx)*RD; la1=np.arcsin(bz/rb)*RD; lon=lo1; lat=la1; tt=t1; wall=0.; hit=di>0
            if use:
                ra=np.sqrt(ax*ax+ay*ay+az*az); lo0=np.arctan2(ay,ax)*RD; la0=np.arcsin(az/ra)*RD; dl=lo1-lo0
                if dl>180: dl-=360
                if dl<-180: dl+=360
                near=not((lo0<a0 and lo1<a0) or (lo0>a1 and lo1>a1) or (la0<c0 and la1<c0) or (la0>c1 and la1>c1))
                if near:
                    ns=int(max(abs(dl),abs(la1-la0))*60*1.15)+2; ns=4 if ns<4 else 110 if ns>110 else ns; pv=0.; hit2=False; pd=1.; ph_=0.
                    for i in range(1,ns+1):
                        s=i/ns; tc=t0+(t1-t0)*s; rr=np.sqrt(pp+2*tc*b+tc*tc)-1; lo=lo0+dl*s; lt=la0+(la1-la0)*s; hv=0.
                        if a0<lo<a1 and c0<lt<c1:
                            e=min(min(lo-a0,a1-lo),min(lt-c0,c1-lt))*.6; e=1. if e>1 else e; hv=_b1(hh,(lo-a0)*60-.5,(c1-lt)*60-.5)*e*ex/6371.
                            if lift>0 and lb[0]<lo<lb[1] and lb[2]<lt<lb[3]:
                                m=_b3(L,(lo-lb[0])/(lb[1]-lb[0])*lw-.5,(lb[3]-lt)/(lb[3]-lb[2])*lh-.5,4)/255.; hv+=lift*_ss(m,.35,.65)*ex/6371.
                        df=rr-hv
                        if df<0:
                            k=pd/(pd-df+1e-12); s=(i-1+k)/ns; lon=lo0+dl*s; lat=la0+(la1-la0)*s; tt=t0+(t1-t0)*s; hit2=True; wall=hv-ph_; break
                        pd=df; ph_=hv
                    hit=hit or hit2
            if not hit:
                out[y,x,0]=214;out[y,x,1]=178;out[y,x,2]=128; continue
            if lon>180: lon-=360
            if lon<-180: lon+=360
            c_0=_b3(G,(lon+180)/360*gw-.5,(90-lat)/180*gh-.5,0); c_1=_b3(G,(lon+180)/360*gw-.5,(90-lat)/180*gh-.5,1); c_2=_b3(G,(lon+180)/360*gw-.5,(90-lat)/180*gh-.5,2)
            shd=1.
            if a0<lon<a1 and c0<lat<c1:
                e=_ss(min(min(lon-a0,a1-lon),min(lat-c0,c1-lat)),.05,1.4); U=(lon-a0)/(a1-a0)*pw-.5; V=(c1-lat)/(c1-c0)*ph-.5
                c_0+=(_b3(P,U,V,0)-c_0)*e; c_1+=(_b3(P,U,V,1)-c_1)*e; c_2+=(_b3(P,U,V,2)-c_2)*e
                if use:
                    uu=(lon-a0)*60-.5; vv=(c1-lat)*60-.5; gx=_b1(hh,uu+1.2,vv)-_b1(hh,uu-1.2,vv); gy=_b1(hh,uu,vv+1.2)-_b1(hh,uu,vv-1.2); sh=(gx+gy)*.42; sh=sh/(1+abs(sh)); shd=1+sh*.42*e
            c_0*=shd*(1.04 if shd<1 else .97); c_1*=shd; c_2*=shd
            if sat!=1: 
                m=(c_0+c_1+c_2)/3; c_0=m+(c_0-m)*sat; c_1=m+(c_1-m)*sat; c_2=m+(c_2-m)*sat
            if lb[0]<lon<lb[1] and lb[2]<lat<lb[3]:
                U=(lon-lb[0])/(lb[1]-lb[0])*lw-.5; V=(lb[3]-lat)/(lb[3]-lb[2])*lh-.5; al=_b3(L,U,V,3)/255.*la
                if al>.003:
                    lum=(c_0*.2+c_1*.6+c_2*.2)/128.; lum=.45+.55*lum
                    c_0+=(_b3(L,U,V,0)*lum-c_0)*al; c_1+=(_b3(L,U,V,1)*lum-c_1)*al; c_2+=(_b3(L,U,V,2)*lum-c_2)*al
                ln=_b3(L,U,V,5)/255.*la
                if ln>.003: c_0+=(250-c_0)*ln; c_1+=(253-c_1)*ln; c_2+=(255-c_2)*ln
                if lift>0:
                    m=_b3(L,U,V,4)
                    if 60<m<205: c_0*=.52;c_1*=.52;c_2*=.52
            hx=pos[0]+d0*tt;hy=pos[1]+d1*tt;hz=pos[2]+d2*tt; ndl=hx*sl[0]+hy*sl[1]+hz*sl[2]; sh=.62+.46*_ss(ndl,-.25,.85); full=_ss(pp,1.5,9.); sh=1+(sh-1)*full; c_0*=sh;c_1*=sh;c_2*=sh
            if ca>0:
                cu=((lon+180)/360*cw+ct*3.)%(cw-1); cv=(90-lat)/180*ch; c=_b1(CL,cu,cv)/255.*ca; s=_b1(CL,(cu+5)%(cw-1),max(0.,cv-4))/255.*ca; k=1-.34*s; c_0*=k;c_1*=k;c_2*=k; w=236.*sh; c_0+=(w+8-c_0)*c;c_1+=(w+3-c_1)*c;c_2+=(w-c_2)*c
            # air: distance haze + bright limb
            fog=1-np.exp(-max(0.,tt-t0*.0-(np.sqrt(pp)-1)*1.25)/( .16 if pp<1.2 else 1.2)); fog*=.86; cosv=-(hx*d0+hy*d1+hz*d2); lim=(1-max(0.,cosv))**3.2; fog=max(fog,lim*.72)
            c_0+=(226-c_0)*fog; c_1+=(190-c_1)*fog; c_2+=(142-c_2)*fog
            if night>0: c_0=c_0*(1-night)+(c_0*.34+26)*night; c_1=c_1*(1-night)+(c_1*.22+12)*night; c_2=c_2*(1-night)+(c_2*.16+6)*night
            out[y,x,0]=min(255.,max(0.,c_0)); out[y,x,1]=min(255.,max(0.,c_1)); out[y,x,2]=min(255.,max(0.,c_2)); dep[y,x]=tt
_E=np.zeros((2,2,6),np.uint8)
def pick(cam):
    best=None
    for n in ('mid','euro','andes','us'):
        a,b,c,d,_=REG[n]; m=min(cam.lon-a,b-cam.lon,cam.lat-c,d-cam.lat)
        if n=='mid' and (cam.w>1100 or cam.w>m*111*2.0): continue
        if m>.4 or (n in('andes','us') and m>-14 and cam.w>1500): return n
    return best
def draw(cam,t=0.,layer=None,la=1.,lift=0.,clouds_=None,step=1,night=0.,sat=1.,reg=None):
    """layer: dict(img=HxWx6 u8 [b,g,r,alpha,mask_for_lift,line], box=(lon0,lon1,lat0,lat1))"""
    n=reg or pick(cam); g=glob(); kmpx=cam.w/W; gi=int(np.clip(np.floor(np.log2(max(1,kmpx/3.7*1.3))),0,4)); G=g[gi]
    if n and cam.w<14000:
        mp,h=patch(n); a,b,c,d,k=REG[n]; P=mp[int(np.clip(np.floor(np.log2(max(1,kmpx/(1.85/k)*.95))),0,5))]; use=cam.w<9000; pb=np.array([a,b,c,d],float)
    else: P=g[-1][:4,:4]; h=np.zeros((4,4),np.float32); use=False; pb=np.array([500,501,500,501.])
    if clouds_ is None: clouds_=float(np.interp(np.log(cam.w),np.log([900,2600,9000]),[0,.30,.62]))
    out=np.empty((H//step,W//step,3),np.uint8); dep=np.empty((H//step,W//step),np.float32); L=layer['img'] if layer else _E; lb=np.array(layer['box'] if layer else (900,901,900,901),float)
    _ray(out,dep,cam.pos,cam.fw,cam.r,cam.u,F,G,P,h,pb,use,cam.ex,L,lb,float(la),float(lift),clouds(),t,clouds_,step,float(night),float(sat)); cam.dep=dep; return out
