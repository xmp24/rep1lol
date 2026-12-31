"""3D GLOBE in the look of the relief map (BGR uint8, 1920x1080). Code against these signatures:

  cam = GCam(lon, lat, dist, tilt=0, roll=0)     looks at (lon,lat), which is ALWAYS the screen centre, north up.
        dist 1.0 = whole globe, 85 % of the frame height; 0.5 = half the camera height...; 0.065 = 1500 km across the screen.
        tilt deg: camera leans back to the south and looks north (0 = straight down). Horizon shows for tilt ~45-65 when dist < .2;
        for the whole globe keep tilt < 15.   cam.w = km across the screen at the centre;  dist_for(km) -> dist for that width.
  frame = draw(cam, style='today', borders=True)      style 'today' | 'sepia'. UNGRADED: finish the frame with colour.grade(frame,style) as on the map.
  sx, sy, visible, px_per_km = project(cam, lon, lat, alt=0)      alt in km; scalars or arrays; visible False behind the globe.
  tint(frame, cam, names, bgr, a=1., rim=1., rim_bgr=(255,255,255), relief=.55)     in place + returned. names: one name or a list:
        'USA','CAN','GBR','FRA', ISO3 codes, or English names ('Germany','Egypt'), any case; also 'uk','usa','canada','britain'.
        Colours: colour.USA, colour.CANADA or any BGR. a=0 with rim=1 -> only the glowing outline. Call straight after draw(), before arcs.
  arc(frame, cam, (lon,lat), (lon,lat), grow=1., color=(40,200,255), width=7, t=0., lift=.22, a=1.)     flying arc: soft ground shadow,
        glow, light pulses that travel with t (seconds), bright head while grow < 1. lift = top height / ground distance.
  arc_point((lon,lat), (lon,lat), s, lift=.22) -> lon, lat, alt_km     point at 0..1 of that arc (planes, coins: feed to project()).
  path(frame, cam, [(lon,lat),...], grow=1., color=(255,255,255), width=5, dash=0, t=0., a=1.)      ground line, dash = km (0 = solid).
  tr = GTrack(keys, soft=.09, drift=1.); tr.at(T) -> GCam      keys = [(T,lon,lat,dist,tilt,roll),...], smooth spline, zoom in log scale,
        longitudes take the short way round, slight hand-held drift.
Textures are baked once:  python3 src/globe.py [--force]   (work/cache/globe_*.npy)
"""
import numpy as np, cv2, os, sys, json, math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numba as nb
from core import ROOT,W,H,F,R,PLATES,LON0,LAT0,clamp
C=ROOT+'/work/cache'; TW,TH=16200,8100; NM=6
D1=1/math.sin(math.atan(.425*H/F))-1          # camera height (earth radii) at dist 1
rad=np.radians
def dist_for(km): return km*F/W/R/D1
def _v(lon,lat):
    lo,la=rad(lon),rad(lat); return np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],-1)
class GCam:
    def __init__(s,lon,lat,dist,tilt=0,roll=0):
        s.lon,s.lat,s.dist,s.tilt,s.roll=lon,lat,dist,tilt,roll; lo,la=rad(lon),rad(lat); t,ro=rad(tilt),rad(roll); d=D1*dist; s.d=d; s.w=d*R*W/F; s.f=F
        n=_v(lon,lat); e=np.array([-np.sin(lo),np.cos(lo),0]); N=np.array([-np.sin(la)*np.cos(lo),-np.sin(la)*np.sin(lo),np.cos(la)])
        b=np.cos(t)*n-np.sin(t)*N; u=np.sin(t)*n+np.cos(t)*N; s.pos=n+d*b; s.fw=-b; s.r=e*np.cos(ro)+u*np.sin(ro); s.u=u*np.cos(ro)-e*np.sin(ro); s.aux=None; s.style='today'
        s.B=np.stack([s.r,s.u,s.fw]); l=-.50*s.r+.52*s.u-.70*s.fw; s.sun=l/np.linalg.norm(l)
    def scr(s,p):
        q=(np.asarray(p)-s.pos)@s.B.T; z=np.where(np.abs(q[...,2])<1e-6,1e-6,q[...,2]); return W/2+F*q[...,0]/z,H/2-F*q[...,1]/z,q[...,2]
def _vis(cam,p):
    d=p-cam.pos; t=-(d@cam.pos)/np.sum(d*d,-1); q=cam.pos+np.clip(t,0,1)[...,None]*d; return ~((t>0)&(t<1)&(np.sum(q*q,-1)<.9995))
def project(cam,lon,lat,alt=0.):
    p=_v(np.asarray(lon,float),np.asarray(lat,float))*(1+np.asarray(alt,float)/R)[...,None]; x,y,z=cam.scr(p); v=(z>0)&_vis(cam,p); k=F/np.maximum(z,1e-6)/R
    return (float(x),float(y),bool(v),float(k)) if x.ndim==0 else (x,y,v,k)

# ================================================================ vectors
_c={}
def _vec():
    """country rings (unit vectors) at two detail levels + shared border lines"""
    if 'v' in _c: return _c['v']
    f=C+'/globe_vec3.npz'
    if not os.path.exists(f):
        from collections import Counter
        J=json.load(open(ROOT+'/data/ne_10m_admin_0_countries.json'))['features']; names=[];rings=[];seen=Counter();raw=[]
        for i,q in enumerate(J):
            p=q['properties']; names.append('|'.join(str(p.get(k,'')).lower() for k in('ADM0_A3','ISO_A3','ISO_A3_EH','NAME','ADMIN','NAME_LONG'))); g=q['geometry']
            for poly in(g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]):
                for r in poly:
                    a=np.array(r,float)[:,:2]; raw.append((i,a)); k=np.round(a,4)
                    for u,v in zip(map(tuple,k[:-1]),map(tuple,k[1:])): seen[(u,v) if u<v else (v,u)]+=1
        ln=[];done=set()
        for i,a in raw:
            k=[tuple(q) for q in np.round(a,4)]; cur=[]
            for u,v in zip(k[:-1],k[1:]):
                e=(u,v) if u<v else (v,u)
                if seen[e]>1 and e not in done and u!=v: done.add(e); cur=cur or [u]; cur.append(v)
                elif cur: ln.append(np.array(cur)); cur=[]
            if cur: ln.append(np.array(cur))
        D={'names':np.array(names)}
        for q in json.load(open(ROOT+'/data/ne_10m_lakes.json'))['features']:
            if q['properties'].get('scalerank')==0 and q['geometry']:
                g=q['geometry']; raw+=[(-1,np.array(poly[0],float)[:,:2]) for poly in(g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']])]
        def dens(a):                                    # long straight edges follow the parallels
            k=np.maximum(1,np.ceil(np.abs(np.diff(a,axis=0)).max(1)/.5)).astype(int); return np.concatenate([a[i]+(a[i+1]-a[i])*np.linspace(0,1,n,endpoint=False)[:,None] for i,n in enumerate(k)]+[a[-1:]])
        for lv,tol in((0,.006),(1,.05)):
            simp=lambda a:dens(cv2.approxPolyDP(a.astype(np.float32)[:,None],tol,False)[:,0].astype(float))
            A=[(i,simp(a)) for i,a in raw if lv==0 or np.ptp(a,0).max()>.25]; A=[(i,a) for i,a in A if len(a)>3]; B=[simp(a) for a in ln]
            D[f'r{lv}']=np.concatenate([a for _,a in A]); D[f'ri{lv}']=np.array([i for i,_ in A]); D[f'rn{lv}']=np.cumsum([0]+[len(a) for _,a in A]); D[f'b{lv}']=np.concatenate(B); D[f'bn{lv}']=np.cumsum([0]+[len(a) for a in B])
        np.savez(f,**D)
    z=dict(np.load(f)); 
    for k in('r0','r1','b0','b1'): z[k+'v']=_v(z[k][:,0],z[k][:,1])
    _c['v']=z; return z
_AL={'uk':'gbr','britain':'gbr','america':'usa','united states':'usa','holland':'nld','ussr':'rus','south korea':'kor','north korea':'prk'}
def _ids(names):
    key=tuple([names] if isinstance(names,str) else names)
    if key not in _c:
        N=[n.split('|') for n in _vec()['names']]; o=[]
        for q in key:
            q=_AL.get(q.lower(),q.lower()); m=[i for i,n in enumerate(N) if q in n]
            if not m: raise KeyError(f'globe: unknown country {q!r}')
            o+=m
        _c[key]=o
    return _c[key]
def _runs(cam,P,ok):
    """visible runs of a 3D polyline -> fixed point int arrays"""
    x,y,z=cam.scr(P); ok=ok&(z>.01)&(np.abs(x-960)<4000)&(np.abs(y-540)<4000); q=np.round(np.stack([x,y],-1)*16-8); q[~ok]=0; q=q.astype(np.int32); e=np.flatnonzero(np.diff(np.r_[0,ok.astype(np.int8),0])); return [q[a:b] for a,b in zip(e[::2],e[1::2]) if b-a>1]
def _borders(fr,cam,style):
    z=_vec(); lv=0 if cam.dist<.4 else 1; P=z[f'b{lv}v']; ok=P@cam.pos>1.0; n=z[f'bn{lv}']
    if style=='sepia': ll=z[f'b{lv}']; ok=ok&~((ll[:,0]<-50)&(ll[:,1]>12))          # the 1812 plate brings its own
    x,y,zz=cam.scr(P); ok&=(zz>.01)&(x>-300)&(x<W+300)&(y>-300)&(y<H+300); q=np.zeros((len(x),2)); q[ok]=np.stack([x[ok],y[ok]],-1)*16-8; q=np.round(q).astype(np.int32)
    s=ok[:-1]&ok[1:]; s[n[1:-1]-1]=False; e=np.flatnonzero(np.diff(np.r_[0,s.astype(np.int8),0])); L=[q[a:b+1] for a,b in zip(e[::2],e[1::2])]
    if not L: return
    m=np.zeros((H,W),np.uint8); cv2.polylines(m,L,False,255,1 if cam.dist>.45 else 2 if cam.dist>.12 else 3,cv2.LINE_AA,4)
    m=cv2.multiply(m,cam.aux[2],scale=1/255.); g=_blur(m,3.,2); lw=cam.aux[1]; dk,wh=((30,30,10),(255,255,255)) if style=='today' else ((20,46,70),(232,250,255)); _comp(fr,g,.55,dk,lw); _comp(fr,m,.62 if cam.dist>.45 else .9,wh,lw)
def _blur(m,s,q=4):
    z=cv2.resize(m,(W//q,H//q),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(z,(0,0),s/q),(W,H),interpolation=cv2.INTER_LINEAR)
@nb.njit(parallel=True,fastmath=True,cache=True)
def _comp(fr,m,a,c,lw):
    """blend colour c through mask m; lw = light plane (dims it on the night side)"""
    for y in nb.prange(fr.shape[0]):
        for x in range(fr.shape[1]):
            if m[y,x]:
                e=m[y,x]*a/255.; e=1. if e>1 else e; l=lw[y,x]/200.; l=1. if l>1 else l
                for j in range(3): fr[y,x,j]=np.uint8(fr[y,x,j]*(1-e)+c[j]*l*e+.5)
_FULL=np.full((H,W),255,np.uint8)

# ================================================================ texture bake
_P2="""-74 -1 lush|-65 -6 lush|-58 -10 lush|-52 -4 lush|-47 -8 lush sage|-40 -8 sage crop|-45 -15 crop sage|-52 -17 crop lush|-50 -24 lush decid|-56 -28 lush crop|-60 -24 sage lush|-61 -33 crop prairie|-66 -36 prairie sage|-68 -43 sage|-70 -50 sage tundra|-73 -42 boreal lush|-73 -50 boreal ice|-71 -35 crop sage|-70 -25 desert red|-69 -18 desert sage|-76 -12 desert sage|-74 -9 lush|-72 -14 sage decid|-65 -14 lush|-55 -62 ice
-5 36 sage crop|-4 40 sage prairie|-8 42.5 decid|2 47 decid crop|-1.5 53 decid|-7 53 lush decid|-4 57 decid tundra|10 51 decid|14 48 decid|20 52 crop decid|12 43 decid crop|16 39 sage crop|22 39 sage decid|20 45 decid crop|26 45 crop|32 49 crop prairie|30 54 decid boreal|38 55 decid boreal|45 50 prairie crop|10 61 boreal tundra|16 63 boreal|19 68 tundra boreal|26 63 boreal|40 63 boreal|-19 65 tundra ice|15 78 ice|58 75 ice tundra|100 79 ice
33 39 sage prairie|42 39 sage|36 33 sage desert|45 42 decid sage|44 33 desert crop|46 24 desert|52 20 desert|45 15 desert sage|55 30 desert|58 35 desert sage|65 33 desert red|68 27 desert|60 42 desert|68 48 prairie sage|75 50 prairie|70 40 desert sage|60 57 boreal decid|70 63 boreal|85 62 boreal|100 60 boreal|115 58 boreal|130 60 boreal|140 55 boreal|150 63 boreal tundra|165 66 tundra|160 56 boreal tundra|75 71 tundra|100 73 tundra|125 71 tundra|145 70 tundra|85 53 boreal prairie|105 52 boreal prairie
75 31 crop sage|73 26 desert crop|76 21 crop sage|78 16 crop sage|76 10 lush|80 26 crop|87 24 crop lush|92 25 lush|86 28 lush decid|88 33 sage tundra|82 34 tundra desert|95 33 tundra sage|83 39 desert|93 41 desert|104 42 desert|105 47 prairie|116 46 prairie|125 46 crop decid|128 52 boreal|117 37 crop|108 36 sage crop|104 31 decid lush|112 29 lush decid|110 24 lush|102 25 lush decid|97 20 lush|101 16 crop lush|105 13 lush|106 20 lush|102 4 lush|121 15 lush|125 8 lush|127 37 decid|138 36 decid lush|143 43 boreal decid|102 0 lush|110 -7 lush|114 0 lush|121 -2 lush|138 -4 lush|145 -6 lush
-7 33 sage crop|2 35 sage decid|-5 28 desert|0 24 desert|10 27 desert|20 26 desert red|30 25 desert|31 30 crop desert|-12 20 desert|15 19 desert|30 18 desert|36 18 desert red|-12 14 sage crop|5 13.5 sage prairie|20 12 sage prairie|32 11 sage crop|-10 8 lush|0 8 lush crop|8 7 lush|20 6 lush|30 6 lush crop|39 9 decid crop|45 7 desert sage|40 2 sage desert|35 -2 crop sage|12 0 lush|22 -1 lush|28 0 lush|17 -8 lush crop|25 -10 crop lush|34 -8 crop sage|38 -14 lush crop|30 -18 crop sage|20 -16 sage crop|15 -22 desert red|22 -24 red desert|28 -26 prairie sage|31 -29 crop lush|20 -32 sage desert|25 -33 sage decid|49 -17 lush|45 -21 sage red
116 -32 crop sage|121 -29 red desert|128 -28 red desert|135 -25 red|117 -23 red|125 -17 sage red|133 -14 lush sage|142 -13 lush sage|145 -20 sage crop|140 -27 red desert|148 -25 sage crop|152 -28 lush decid|148 -33 crop sage|149 -37 decid|140 -35 sage crop|146.5 -42 boreal|175 -39 lush decid|170 -44 decid tundra|165 -21 lush|178 -18 lush|-155 20 lush|-77 -75 ice|0 -75 ice|45 -72 ice|90 -70 ice|135 -70 ice|180 -80 ice|-120 -77 ice|-60 -68 ice|0 -88 ice"""
@nb.njit(inline='always')
def _h3(i,j,k,s):
    n=(i*374761393+j*668265263+k*1274126177+s*974711)&0xffffffff; n=((n^(n>>13))*1274126177)&0xffffffff; return ((n^(n>>16))&0xffff)/32767.5-1.
@nb.njit(inline='always',fastmath=True)
def _n3(x,y,z,s):
    i=int(math.floor(x));j=int(math.floor(y));k=int(math.floor(z));a=x-i;b=y-j;c=z-k;a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c)
    f=lambda jj,kk:_h3(i,jj,kk,s)*(1-a)+_h3(i+1,jj,kk,s)*a
    return (f(j,k)*(1-b)+f(j+1,k)*b)*(1-c)+(f(j,k+1)*(1-b)+f(j+1,k+1)*b)*c
@nb.njit(inline='always',fastmath=True)
def _bl(f,u,v,n):
    h,w=f.shape[:2]; v=min(max(v,0.),h-1.001); i=int(math.floor(u)); a=u-i; i%=w; i2=(i+1)%w; j=int(v); b=v-j
    return (f[j,i,n]*(1-a)+f[j,i2,n]*a)*(1-b)+(f[j+1,i,n]*(1-a)+f[j+1,i2,n]*a)*b
@nb.njit(inline='always',fastmath=True)
def _ss(x,a,b):
    t=(x-a)/(b-a); t=0. if t<0 else 1. if t>1 else t; return t*t*(3-2*t)
@nb.njit(parallel=True,fastmath=True)
def _paint(y0,o1,o2,land,lake,SH,E,G,B,T,S,DR,SR,PT,PS,PSH,px0,py0,pk):
    nb_=T.shape[0]; ph,pw=PSH.shape; sl0=math.sin(LAT0); cl0=math.cos(LAT0)
    for r in nb.prange(o1.shape[0]):
        w=np.empty(nb_); la=math.pi*(.5-(y0+r+.5)/TH); sl=math.sin(la); cl=math.cos(la); lad=abs(la*57.29578)
        a1=np.empty(3); a2=np.empty(3); s1=np.empty(3); s2=np.empty(3)
        snow=np.interp(lad,np.array([0.,20,33,38,44,49,55,60,64,68,74,80]),np.array([5.2,5.3,4.9,4.3,2.75,2.5,2.3,1.95,1.75,1.3,.8,.35]))
        for c in range(TW):
            lo=2*math.pi*((c+.5)/TW-.5); X=cl*math.cos(lo); Y=cl*math.sin(lo); Z=sl; fu=(c+.5)/TW; fv=(y0+r+.5)/TH
            # the finished North America plate
            k=math.sqrt(2/max(1e-6,1+sl0*sl+cl0*cl*math.cos(lo-LON0))); wx=R*k*cl*math.sin(lo-LON0); wy=-R*k*(cl0*sl-sl0*cl*math.cos(lo-LON0))
            u=(wx-px0)/pk-.5; v=(wy-py0)/pk-.5; ed=min(min(u,pw-1-u),min(v,ph-1-v))*pk; pw_=_ss(ed,60.,900.) if ed>60 else 0.
            m=land[r,c]/255.; lk=lake[r,c]/255.; m=m*(1-lk); sh=1.
            for j in range(3): a1[j]=0.;a2[j]=0.;s1[j]=0.;s2[j]=0.
            if pw_<1:
                n1=_n3(X*42,Y*42,Z*42,1)*.6+_n3(X*95,Y*95,Z*95,2)*.4; n2=_n3(X*230,Y*230,Z*230,3)*.6+_n3(X*520,Y*520,Z*520,4)*.5; n3=_n3(X*1100,Y*1100,Z*1100,5)
                if m>0:
                    sh=_bl(SH,fu*SH.shape[1]-.5,fv*SH.shape[0]-.5,0)/128.; e=_bl(E,fu*E.shape[1]-.5,fv*E.shape[0]-.5,0); t=0.
                    bu=fu*B.shape[1]-.5+n1*3.2+n2*.8; bv=fv*B.shape[0]-.5+_n3(X*42,Y*42,Z*42,11)*3.+n3*.4
                    for i in range(nb_): w[i]=_bl(B,bu,bv,i)
                    dry=w[4]+w[5]+w[9]; up=_ss(e+.35*n1,1.1,2.1)*_ss(lad,24.,33.)*dry*.55
                    for i in range(nb_): w[i]*=1-up
                    w[1]+=up
                    for i in range(nb_): q=max(0.,w[i]*(1+.8*_n3(X*70+i*9,Y*70,Z*70,20+i)+.4*_n3(X*240+i*9,Y*240,Z*240,40+i)))**2.1; w[i]=q; t+=q
                    t+=1e-9; tone=min(1.,max(0.,.5+.55*n1+.45*n2+.2*n3)); ic=w[7]/t; q=e+.35*n2+.2*n3+(sh-1)*.5-snow; rk=_ss(q,-.8,-.05)*(1-ic)*_ss(e,.4,1.)*.7; sw=_ss(q,.0,.5)*_ss(e,.4,1.)
                    for j in range(3):
                        p=0.;s=0.
                        for i in range(nb_): p+=w[i]*(T[i,0,j]*(1-tone)+T[i,1,j]*tone); s+=w[i]*(S[i,0,j]*(1-tone)+S[i,1,j]*tone)
                        p/=t; s/=t; p+=((150.,136.,116.)[j]-p)*rk; s+=((176.,158.,118.)[j]-s)*rk; p+=((240.,246.,252.)[j]-p)*sw; s+=((232.,222.,196.)[j]-s)*sw
                        g=1+.06*n2+.05*n3; a1[j]=p*g*(1+(sh-1)*(1.,1.,.92)[j]); a2[j]=s*(1+.04*n2)*(1+(sh-1)*.85)
                if m<1:
                    gu=fu*G.shape[1]-.5; gv=fv*G.shape[0]-.5; g1=_bl(G,gu,gv,0); g2=_bl(G,gu,gv,1); d=_bl(G,gu,gv,2)
                    hz=n1*.6+n2*.4; dd=d*(1+.07*hz)-.55*g1-.2*g2*(1-d*.5); gl=min(1.,.95*_ss(g1,.02,.62))
                    if lk>0: dd=dd*(1-lk)+.45*lk; gl=gl*(1-lk)+.05*lk
                    dd=min(1.,max(0.,dd)); p=dd*(DR.shape[0]-1.001); i=int(p); f=p-i; li=1+.05*n2+.03*n3
                    for j in range(3):
                        q=(DR[i,j]*(1-f)+DR[i+1,j]*f)*li; s1[j]=q+((150.,232.,232.)[j]-q)*gl*.8
                        q=(SR[i,j]*(1-f)+SR[i+1,j]*f)*(1+.02*n2); s2[j]=q+((246.,236.,208.)[j]-q)*gl*.88
                cf=(1-abs(2*m-1))*(1-lk)*.45
                for j in range(3):
                    p=a1[j]*m+s1[j]*(1-m); a1[j]=p+((226.,248.,244.)[j]-p)*cf; p=a2[j]*m+s2[j]*(1-m); a2[j]=p+((92.,74.,48.)[j]-p)*cf
                sh=1+(sh-1)*m
            if pw_>0:
                i=int(u);jj=int(v);a=u-i;b=v-jj; q00=(1-a)*(1-b);q10=a*(1-b);q01=(1-a)*b;q11=a*b
                for j in range(3):
                    p=PT[jj,i,2-j]*q00+PT[jj,i+1,2-j]*q10+PT[jj+1,i,2-j]*q01+PT[jj+1,i+1,2-j]*q11; a1[j]+=(p-a1[j])*pw_
                    p=PS[jj,i,2-j]*q00+PS[jj,i+1,2-j]*q10+PS[jj+1,i,2-j]*q01+PS[jj+1,i+1,2-j]*q11; a2[j]+=(p-a2[j])*pw_
                p=(PSH[jj,i]*q00+PSH[jj,i+1]*q10+PSH[jj+1,i]*q01+PSH[jj+1,i+1]*q11)/128.; sh+=(p-sh)*pw_
            dz=((r*7919+c*104729)%64)/64.
            for j in range(3): o1[r,c,2-j]=np.uint8(min(255.,max(0.,a1[j]+dz))); o2[r,c,2-j]=np.uint8(min(255.,max(0.,a2[j]+dz)))
            q=np.uint8(min(255.,max(0.,sh*128+.5))); o1[r,c,3]=q; o2[r,c,3]=q
def _bake():
    import colour; from sun import shade
    os.makedirs(C,exist_ok=True); X=lambda a:np.stack([(a[:,0]+180)/360*TW-.5,(90-a[:,1])/180*TH-.5],-1)
    def ras(fn,ok=lambda p:True):
        m=np.zeros((TH,TW),np.uint8)
        for q in json.load(open(ROOT+'/data/'+fn))['features']:
            g=q['geometry']
            if g is None or not ok(q['properties']): continue
            for poly in(g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]): cv2.fillPoly(m,[np.round(X(np.array(r,float)[:,:2])*16).astype(np.int32) for r in poly],255,cv2.LINE_AA,4)
        return m
    land=ras('ne_10m_land.json'); lake=ras('ne_10m_lakes.json',lambda p:(p.get('scalerank') or 0)<=3)
    src=cv2.imread(ROOT+'/data/shadedrelief.jpg'); L=cv2.cvtColor(src,cv2.COLOR_BGR2GRAY).astype(np.float32); M=cv2.resize(land,(10800,5400),interpolation=cv2.INTER_AREA).astype(np.float32)/255; M[M<.98]=0
    def bl(a,s): z=cv2.resize(a,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(z,(0,0),s/4),(10800,5400),interpolation=cv2.INTER_LINEAR)
    d=L/(bl(L*M,13)/(bl(M,13)+1e-3)+1e-3)-1; d*=M; L=None; d=d*3.1; d=d/(1+.75*np.abs(d)); SH=np.clip(128*(1+d),20,250).astype(np.uint8)[...,None]; d=None
    E=5.2*(np.maximum(0,(cv2.GaussianBlur(cv2.imread(ROOT+'/data/elev_bump_4k.jpg',0).astype(np.float32),(0,0),.8)-25)/190)**.72)[...,None]
    fw,fh=2700,1350; sm=lambda a,s:cv2.GaussianBlur(np.pad(a,((0,0),(60,60)),'wrap'),(0,0),s,borderType=cv2.BORDER_REPLICATE)[:,60:-60]
    l=cv2.resize(land,(fw,fh),interpolation=cv2.INTER_AREA).astype(np.float32)/255; s=cv2.resize(src[...,2],(fw,fh),interpolation=cv2.INTER_AREA).astype(np.float32); src=None
    sw=(l<.02).astype(np.float32); d=np.clip((222-s)/(222-122),0,1)*sw; d=(sm(d,1.3)+.02*sm(d,18))/(sm(sw,1.3)+.02*sm(sw,18)+1e-4); G=np.stack([sm(l,1.9),sm(l,6.),d],-1).astype(np.float32)
    BN=colour.BN; bw,bh=900,450; lo,la=np.meshgrid((np.arange(bw)+.5)*.4-180,90-(np.arange(bh)+.5)*.4); V=_v(lo,la).astype(np.float32); B=np.zeros((bh,bw,len(BN)),np.float32); den=np.zeros((bh,bw),np.float32)
    # my list for the rest of the world, the map's own list for North America
    P=[q.split() for q in _P2.replace('\n','|').split('|')]+[q for q in (p.split() for p in colour._P.replace('\n','|').split('|')) if float(q[0])<-15 and float(q[1])>-2]
    for q in P:
        wt=1/((1-V@_v(float(q[0]),float(q[1])).astype(np.float32))*2*R*R/1e4+.9)**2.3; den+=wt; B[...,BN.index(q[2])]+=wt*(.6 if len(q)>3 else 1)
        if len(q)>3: B[...,BN.index(q[3])]+=wt*.4
    B/=den[...,None]; pal=lambda D:np.array([D[b] for b in BN],np.float64); out=[np.lib.format.open_memmap(f'{C}/globe_{s}_0.tmp.npy','w+',np.uint8,(TH,TW,4)) for s in('today','sepia')]
    PT,PS,PSH=[np.ascontiguousarray(q) for q in(colour.plate('full','today'),colour.plate('full','sepia'),shade('full'))]; x0,y0,_,_,k=PLATES['full']
    for a in range(0,TH,300):
        o=[np.empty((300,TW,4),np.uint8) for _ in out]; _paint(a,o[0],o[1],land[a:a+300],lake[a:a+300],SH,E,G,B,pal(colour.BIO),pal(colour.SEP),colour.SEA,colour.SEAS,PT,PS,PSH,float(x0),float(y0),float(k))
        for q,v in zip(out,o): q[a:a+300]=v
    for st,q in zip(('today','sepia'),out):
        q.flush(); m=np.asarray(q)
        for i in range(1,NM): m=cv2.resize(m,(m.shape[1]//2,m.shape[0]//2),interpolation=cv2.INTER_AREA); np.save(f'{C}/globe_{st}_{i}.npy',m)
        os.replace(f'{C}/globe_{st}_0.tmp.npy',f'{C}/globe_{st}_0.npy')
def _tex(style):
    if ('t',style) not in _c:
        if not os.path.exists(f'{C}/globe_{style}_0.npy'):
            import fcntl
            with open('/tmp/globe_bake.lock','w') as h:
                fcntl.flock(h,fcntl.LOCK_EX)
                if not os.path.exists(f'{C}/globe_{style}_0.npy'): _bake()
        _c['t',style]=tuple(np.asarray(np.load(f'{C}/globe_{style}_{i}.npy',mmap_mode='r')) for i in range(NM))
    return _c['t',style]

# ================================================================ render
@nb.njit(inline='always',fastmath=True)
def _tap(t,fu,fv,o,k):
    h,w=t.shape[:2]; u=fu*w-.5; v=min(max(fv*h-.5,0.),h-1.001); i=int(math.floor(u)); a=u-i; i=i%w; i2=i+1 if i+1<w else 0; j=int(v); b=v-j
    q0=(1-a)*(1-b)*k;q1=a*(1-b)*k;q2=(1-a)*b*k;q3=a*b*k
    for c in range(4): o[c]+=t[j,i,c]*q0+t[j,i2,c]*q1+t[j+1,i,c]*q2+t[j+1,i2,c]*q3
@nb.njit(parallel=True,fastmath=True,cache=True)
def _shade(T,C0,r,u,fw,sun,f,HZ,NIGHT,SK0,SK1,Hs,fr,sh,lw,hz):
    cc=C0[0]**2+C0[1]**2+C0[2]**2; lt0=math.log2(math.pi/T[0].shape[0]); n_=len(T)
    for y in nb.prange(H):
        o=np.empty(4)
        for x in range(W):
            a=(x+.5-W/2)/f; b=-(y+.5-H/2)/f; dx=fw[0]+a*r[0]+b*u[0]; dy=fw[1]+a*r[1]+b*u[1]; dz=fw[2]+a*r[2]+b*u[2]; il=1/math.sqrt(dx*dx+dy*dy+dz*dz); dx*=il;dy*=il;dz*=il
            B=C0[0]*dx+C0[1]*dy+C0[2]*dz; q=cc-B*B; rr=math.sqrt(max(q,0.)); cov=0.
            if B<0: cov=(1-rr)/(-B/f)+.5; cov=0. if cov<0 else 1. if cov>1 else cov
            s0=s1=s2=0.
            if cov<1:
                g=(y/H); vx=(x-960.)/1100.; vy=(y-540.)/900.; vg=max(0.,1-.42*(vx*vx+vy*vy)); s0=SK0[0]*vg+SK1[0]*(1-vg); s1=SK0[1]*vg+SK1[1]*(1-vg); s2=SK0[2]*vg+SK1[2]*(1-vg)
                if B<0:
                    hh=max(0.,rr-1); nl=((C0[0]-B*dx)*sun[0]+(C0[1]-B*dy)*sun[1]+(C0[2]-B*dz)*sun[2])/rr; e=.16+.84*_ss(nl,-.55,.55); g=e*(.80*math.exp(-hh/Hs)+.26*math.exp(-hh/(Hs*4.5))); g=min(1.,g)
                    s0+=(HZ[0]-s0)*g; s1+=(HZ[1]-s1)*g; s2+=(HZ[2]-s2)*g*g**.35
            if cov>0:
                t=-B-math.sqrt(max(0.,1-q)); nx=C0[0]+t*dx; ny=C0[1]+t*dy; nz=C0[2]+t*dz; mu=max(.02,-(nx*dx+ny*dy+nz*dz)); nz=min(1.,max(-1.,nz)); cl=math.sqrt(max(1e-4,1-nz*nz))
                fu=math.atan2(ny,nx)/(2*math.pi)+.5; fv=.5-math.asin(nz)/math.pi; l=math.log2(t*il/f)-lt0-.5*math.log2(mu*max(cl,.05))-.25; l=min(max(l,0.),n_-1.001); i=int(l); k=min(1.,max(0.,(l-i-.3)/.4))
                o[0]=0.;o[1]=0.;o[2]=0.;o[3]=0.
                if k<1: _tap(T[i],fu,fv,o,1-k)
                if k>0: _tap(T[i+1],fu,fv,o,k)
                nl=nx*sun[0]+ny*sun[1]+nz*sun[2]; e=_ss(nl,-.22,.72); g=(1-mu); g=g*g*math.sqrt(g)*.80*(.22+.78*e)
                v0=(NIGHT[0]+(1.05-NIGHT[0])*e)*o[0]; v1=(NIGHT[1]+(1.05-NIGHT[1])*e)*o[1]; v2=(NIGHT[2]+(1.05-NIGHT[2])*e)*o[2]
                v0+=(HZ[0]-v0)*g; v1+=(HZ[1]-v1)*g; v2+=(HZ[2]-v2)*g; s0+=(v0-s0)*cov; s1+=(v1-s1)*cov; s2+=(v2-s2)*cov
                sh[y,x]=np.uint8(min(255.,o[3])); lw[y,x]=np.uint8(200*(NIGHT[1]+(1.05-NIGHT[1])*e)); hz[y,x]=np.uint8(255*(1-g)*cov)
            else: sh[y,x]=128; lw[y,x]=0; hz[y,x]=0
            d=((x*7919+y*104729)%61)/61.
            fr[y,x,0]=np.uint8(min(255.,s0+d)); fr[y,x,1]=np.uint8(min(255.,s1+d)); fr[y,x,2]=np.uint8(min(255.,s2+d))
@nb.njit(fastmath=True,cache=True)
def _splat(fr,X,Y,S,A,CL):
    for n in range(len(X)):
        s=S[n]; q=int(3*s+1); i0=int(X[n]); j0=int(Y[n])
        for y in range(max(0,j0-q),min(H,j0+q+2)):
            for x in range(max(0,i0-q),min(W,i0+q+2)):
                g=A[n]*math.exp(-((x-X[n])**2+(y-Y[n])**2)/(2*s*s))
                for c in range(3): fr[y,x,c]=np.uint8(min(255.,fr[y,x,c]+g*CL[n,c]))
def _stars(fr,cam,style):
    if 'st' not in _c:
        g=np.random.default_rng(5); n=16000; v=g.normal(size=(n,3)); v/=np.linalg.norm(v,axis=1)[:,None]; m=g.random(n)**7; _c['st']=(v,.65+1.0*m,60+190*m+50*g.random(n),np.array([[255,235,215],[255,255,255],[205,230,255]],float)[g.integers(0,3,n)]/255)
    v,S,A,CL=_c['st']; k=GCam(cam.lon*.35,cam.lat*.35,1,0,cam.roll); q=v@k.B.T; ok=q[:,2]>.5; z=q[ok,2]; x,y=W/2+F*q[ok,0]/z,H/2-F*q[ok,1]/z-cam.tilt*14      # slow parallax
    i=np.flatnonzero(ok); j=(x>2)&(x<W-3)&(y>2)&(y<H-3); x,y,i=x[j],y[j],i[j]
    d=cam.fw+np.outer((x-W/2)/F,cam.r)-np.outer((y-H/2)/F,cam.u); d/=np.linalg.norm(d,axis=1)[:,None]; b=d@cam.pos; rr=np.sqrt(np.maximum(0,cam.pos@cam.pos-b*b)); o=np.clip((rr-1.012)/.06,0,1); o[b>0]=1; j=o>.02
    _splat(fr,x[j],y[j],S[i][j],(A[i]*o)[j]*(1 if style=='today' else .7),CL[i][j])
_LOOK={'today':((255.,196.,112.),(.36,.25,.20),(58.,25.,11.),(30.,11.,5.)),'sepia':((196.,226.,246.),(.30,.33,.38),(40.,46.,58.),(18.,22.,30.))}
def draw(cam,style='today',borders=True):
    T=_tex(style); hzc,ni,s0,s1=[np.array(q) for q in _LOOK[style]]; fr=np.empty((H,W,3),np.uint8); a=[np.empty((H,W),np.uint8) for _ in range(3)]; Hs=.006+.017*min(1.,cam.dist/.5)
    _shade(T,cam.pos,cam.r,cam.u,cam.fw,cam.sun,F,hzc,ni,s0,s1,Hs,fr,*a); cam.aux=a; cam.style=style
    if a[2].min()==0: _stars(fr,cam,style)
    if borders: _borders(fr,cam,style)
    return fr

# ================================================================ overlays
def _clip(P,cam):
    """ring: beyond the horizon -> slid onto the limb; behind the camera -> cut at the near plane. -> fixed point px"""
    D=np.linalg.norm(cam.pos); c=cam.pos/D; h=1/D; q=P@c; hid=q<h
    if hid.all(): return None
    if hid.any(): e=P[hid]-q[hid][:,None]*c; e/=np.linalg.norm(e,axis=1)[:,None]+1e-12; P=P.copy(); P[hid]=e*math.sqrt(1-h*h)+h*c
    v=(P-cam.pos)@cam.B.T; ne=.02
    if (v[:,2]<ne).any():
        if (v[:,2]<ne).all(): return None
        w=np.roll(v,-1,0); a,b=v[:,2]>=ne,w[:,2]>=ne; t=(ne-v[:,2])/np.where(a==b,1,w[:,2]-v[:,2]); x=v+t[:,None]*(w-v); o=np.empty((2*len(v),3)); o[::2]=v; o[1::2]=x; k=np.empty(2*len(v),bool); k[::2]=a; k[1::2]=a!=b; v=o[k]
    x,y=W/2+F*v[:,0]/v[:,2],H/2-F*v[:,1]/v[:,2]
    if x.max()<0 or x.min()>W or y.max()<0 or y.min()>H: return None
    return np.round(np.stack([x,y],-1)*16-8).astype(np.int32)
def country_mask(cam,names):
    z=_vec(); lv=0 if cam.dist<.4 else 1; n=z[f'rn{lv}']; V=z[f'r{lv}v']; m=np.zeros((H,W),np.uint8)
    ids=_ids(names); get=lambda k:[q for q in(_clip(V[n[i]:n[i+1]],cam) for i in np.flatnonzero(np.isin(z[f'ri{lv}'],k))) if q is not None]; L=get(ids)
    if L:
        cv2.fillPoly(m,L,255,cv2.LINE_AA,4)
        if any(z['names'][i][:3] in('rus','fji','ata') for i in ids): m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))      # heals the 180 deg cut
        K=get([-1])
        if K: cv2.fillPoly(m,K,0,cv2.LINE_AA,4)                                          # great lakes stay open
    return m
@nb.njit(parallel=True,fastmath=True,cache=True)
def _tint(fr,m,ol,gl,sh,lw,hz,lut,a,HZ,rc,NI):
    for y in nb.prange(H):
        for x in range(W):
            if m[y,x]==0 and gl[y,x]==0 or hz[y,x]==0: continue
            e=m[y,x]*a/255.; k=hz[y,x]/255.; l=lw[y,x]/200.; q=min(1.,ol[y,x]/255.*.95+gl[y,x]/255.); q*=min(1.,k*1.6)
            for j in range(3): v=lut[sh[y,x],j]*l*k+HZ[j]*(1-k); p=fr[y,x,j]*(1-e)+v*e; fr[y,x,j]=np.uint8(min(255.,p*(1-q)+rc[j]*(.35+.65*min(1.,l))*q))
def tint(frame,cam,names,bgr,a=1.,rim=1.,rim_bgr=(255,255,255),relief=.55):
    if a<=0 and rim<=0: return frame
    if cam.aux is None: draw(cam,cam.style,False)
    from colour import _ramp
    m=country_mask(cam,names)
    if not m.any(): return frame
    ol=gl=np.zeros_like(m)
    if rim>0:
        ol=cv2.subtract(m,cv2.erode(m,np.ones((3,3),np.uint8),iterations=1 if cam.dist>.45 else 2,borderValue=255)); e=cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8))
        gl=cv2.convertScaleAbs(cv2.addWeighted(_blur(e,5.),.45,_blur(e,20.),.75,0),alpha=rim*(.55+.45*min(1.,cam.dist*2))*1.); ol=cv2.convertScaleAbs(ol,alpha=rim)
    hzc,ni=_LOOK[cam.style][:2]; _tint(frame,m,ol,gl,cam.aux[0],cam.aux[1],cam.aux[2],_ramp(bgr,relief),float(clamp(a)),np.array(hzc),np.array(rim_bgr,float),np.array(ni)); return frame
def _slerp(A,B,s):
    a,b=_v(*A),_v(*B); w=math.acos(max(-1,min(1,a@b))); s=np.asarray(s,float)
    if w<1e-6: return a+0*s[...,None],w
    return (np.sin((1-s)*w)[...,None]*a+np.sin(s*w)[...,None]*b)/math.sin(w),w
def arc_point(A,B,s,lift=.22):
    p,w=_slerp(A,B,s); return float(np.degrees(np.arctan2(p[1],p[0]))),float(np.degrees(np.arcsin(p[2]))),float(4*s*(1-s)*lift*w*R)
def _lay(cam,P,width):
    m=np.zeros((H,W),np.uint8); L=_runs(cam,P,_vis(cam,P*1.0005)); 
    if L: cv2.polylines(m,L,False,255,max(1,int(round(width))),cv2.LINE_AA,4)
    return m
def _dot(m,x,y,r):
    if -200<x<W+200 and -200<y<H+200: cv2.circle(m,(int(round(x*16-8)),int(round(y*16-8))),int(max(1,r)*16),255,-1,cv2.LINE_AA,4)
def arc(frame,cam,A,B,grow=1.,color=(40,200,255),width=7,t=0.,lift=.22,a=1.):
    grow=clamp(grow)
    if grow<=0 or a<=0: return frame
    n=140; s=np.linspace(0,grow,n); p,w=_slerp(A,B,s); P=p*(1+4*s*(1-s)*lift*w)[:,None]
    sd=_lay(cam,p*1.0003,width*1.1); _comp(frame,_blur(sd,5.,2),.62*a,(26.,10.,4.),_FULL)
    m=_lay(cam,P,width)
    if not m.any(): return frame
    g=_blur(m,12.); col=tuple(float(c) for c in color); hot=tuple(c+(255-c)*.78 for c in col); _comp(frame,g,.85*a,col,_FULL); _comp(frame,m,a,col,_FULL)
    q=_lay(cam,P,max(1,width*.34)); _comp(frame,q,.85*a,hot,_FULL)                     # hot core
    h=np.zeros((H,W),np.uint8)                                                          # travelling pulses + head
    for u in(np.arange(3)/3+t*.45)%1.:
        if u<grow and .03<u<.97:
            z=np.linspace(max(0,u-.045),u,8); r,_=_slerp(A,B,z); cv2.max(h,_lay(cam,r*(1+4*z*(1-z)*lift*w)[:,None],width*.95),h)
    if grow<1:
        e=P[-1]; x,y,z=cam.scr(e)
        if z>0 and _vis(cam,e[None])[0]: _dot(h,x,y,width*1.15)
    if h.any(): _comp(frame,_blur(h,9.),.9*a,hot,_FULL); _comp(frame,h,a,(255.,255.,255.),_FULL)
    return frame
def path(frame,cam,pts,grow=1.,color=(255,255,255),width=5,dash=0,t=0.,a=1.):
    if grow<=0 or a<=0 or len(pts)<2: return frame
    Q=[];S=[];s0=0.
    for A,B in zip(pts[:-1],pts[1:]):
        w=float(np.arccos(np.clip(_v(*A)@_v(*B),-1,1)))*R; n=max(2,int(w/12)+2); u=np.linspace(0,1,n); Q.append(_slerp(A,B,u)[0]); S.append(s0+u*w); s0+=w
    Q=np.concatenate(Q)*1.0008; S=np.concatenate(S); k=max(2,int(np.searchsorted(S,s0*clamp(grow),'right'))); Q,S=Q[:k],S[:k]
    if dash:
        z=np.arange(0,S[-1],min(dash/6,12)); Q=np.stack([np.interp(z,S,Q[:,i]) for i in range(3)],-1); on=((z-t*dash*1.6)%(dash*1.7))<dash
        m=np.zeros((H,W),np.uint8); L=_runs(cam,Q,_vis(cam,Q*1.0005)&on)
        if L: cv2.polylines(m,L,False,255,max(1,int(width)),cv2.LINE_AA,4)
    else: m=_lay(cam,Q,width)
    if not m.any(): return frame
    col=tuple(float(c) for c in color); _comp(frame,_blur(m,4.,2),.6*a,(24.,10.,4.),_FULL); _comp(frame,_blur(m,11.),.5*a,col,_FULL); _comp(frame,m,a,col,_FULL); return frame
class GTrack:
    def __init__(s,keys,soft=.09,drift=1.):
        from scipy.interpolate import PchipInterpolator
        k=np.array(keys,float); s.t0,s.t1=k[0,0],k[-1,0]; q=k[:,1:].copy(); q[:,0]=np.degrees(np.unwrap(np.radians(q[:,0]))); q[:,2]=np.log(q[:,2]); s.f=PchipInterpolator(k[:,0],q,axis=0)
        s.o=np.linspace(-1,1,9)*soft*1.6; s.g=np.exp(-(s.o/soft)**2); s.g/=s.g.sum(); s.dr=drift
    def at(s,t):
        v=(s.f(np.clip(t+s.o,s.t0,s.t1))*s.g[:,None]).sum(0); d=s.dr; D=float(np.exp(v[2])); return GCam(v[0]+d*D*.9*np.sin(t*1.13+.4),v[1]+d*D*.6*np.sin(t*.87+2),D*(1+.005*d*np.sin(t*.71)),v[3],v[4]+d*.3*np.sin(t*.63+1))
if __name__=='__main__':
    if '--force' in sys.argv or not os.path.exists(f'{C}/globe_sepia_0.npy'): _bake()
    _vec()
