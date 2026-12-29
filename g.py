import os; os.environ.setdefault('OPENCV_IO_MAX_IMAGE_PIXELS',str(2**40))
import ctypes as C,numpy as np,cv2,json,pickle,math,sys,functools
import cairocffi as ca
W,H={'1440':(2560,1440),'1080':(1920,1080),'720':(1280,720)}[os.environ.get('RES','1440')]; Z=H/1080; FPS=60; FOCO=1568.*Z; SS=int(os.environ.get('SS','4')); rad,deg=math.radians,math.degrees
fp=C.POINTER(C.c_float); up=C.POINTER(C.c_uint8); dp=C.POINTER(C.c_double); cf=C.c_float
class Det(C.Structure): _fields_=[('p',up*4),('w',C.c_int*4),('h',C.c_int*4),('a',fp),('aw',C.c_int),('ah',C.c_int),('b',cf*4),('k',cf),('on',C.c_int)]
class Mun(C.Structure): _fields_=[('b',up*6),('w',C.c_int*6),('h',C.c_int*6),('nl',C.c_int),('noc',up),('nw',C.c_int),('nh',C.c_int),('nub',up),('cw',C.c_int),('ch',C.c_int),('alt',fp),('aw',C.c_int),('ah',C.c_int),('d',Det*10),('nd',C.c_int)]
L=C.CDLL('./m.so'); u8=lambda a:a.ctypes.data_as(up); f4=lambda a:a.ctypes.data_as(fp); f8=lambda a:a.ctypes.data_as(dp); K=[]
TX=os.environ.get('TEX','/dev/shm/tx'); LOC=os.environ.get('LOC')
def mini(d): return np.ascontiguousarray(cv2.resize(d,(d.shape[1]//2,d.shape[0]//2),interpolation=cv2.INTER_AREA))
def alt16(f): return cv2.imread(f,cv2.IMREAD_UNCHANGED).astype(np.float32)-12000
def carga():
    m=Mun(); n=6
    if LOC:
        if not os.path.exists(f'{TX}/l0.npy'):
            B=np.zeros((10240,20480,3),np.uint8)
            for j,k in enumerate('WE'): i=cv2.imread(f'{TX}/base{k}.jpg'); B[:,j*10240:(j+1)*10240]=cv2.resize(i,(10240,10240),interpolation=cv2.INTER_AREA); del i
            hornea(B)
            for q in range(5): np.save(f'{TX}/l{q}.npy',B); B=mini(B)
        N=[np.load(f'{TX}/l{q}.npy',mmap_mode='r') for q in range(5)]
    else:
        B=np.empty((20480,40960,3),np.uint8)
        for j,k in enumerate('WE'): i=cv2.imread(f'{TX}/base{k}.jpg'); B[:,j*20480:(j+1)*20480]=i; del i
        hornea(B); N=[B]
        for q in range(5): N.append(mini(N[-1]))
    for q,b in enumerate(N): K.append(b); m.b[q]=u8(b); m.w[q],m.h[q]=b.shape[1],b.shape[0]
    m.nl=len(N); a=np.ascontiguousarray(np.hstack([alt16(f'{TX}/altW.png'),alt16(f'{TX}/altE.png')])); K.append(a); m.alt,m.aw,m.ah=f4(a),a.shape[1],a.shape[0]
    n=cv2.imread('noche.jpg',0); K.append(n); m.noc,m.nw,m.nh=u8(n),n.shape[1],n.shape[0]; n=cv2.imread('nubes.jpg',0); K.append(n); m.nub,m.cw,m.ch=u8(n),n.shape[1],n.shape[0]
    j=0
    for k in():
        if not os.path.exists(f'{TX}/{k}.jpg'): continue
        d=m.d[j]; i=cv2.imread(f'{TX}/{k}.jpg'); b=json.load(open(f'{TX}/{k}.json')); d.k=i.shape[1]/rad(b[1]-b[0])
        for q in range(4): i=np.ascontiguousarray(i); K.append(i); d.p[q]=u8(i); d.w[q],d.h[q]=i.shape[1],i.shape[0]; i=mini(i)
        a=np.ascontiguousarray(alt16(f'{TX}/{k}_a.png')); K.append(a); d.a=f4(a); d.aw,d.ah=a.shape[1],a.shape[0]
        for q in range(4): d.b[q]=b[q]
        d.on=1; DE.append((k,b)); j+=1
    m.nd=j; return m
DE=[]; G=pickle.load(open('geo2.pkl','rb')); 
def _un(c,x0,y0,x1,y1): G[c]['b']=(x0,y0,x1,y1)
for _q in (('ID',95,-11,141,6),('JP',129.5,31,146,45.6),('PH',117,5,127,19),('NZ',166,-47.4,178.7,-34.3),('GB',-7.9,49.9,1.8,59),('IT',6.6,36.6,18.6,47.1),('MY',99.6,.8,119.3,7.4),('GR',19.6,34.8,28.3,41.8),('DK',8,54.5,12.8,57.8),('PG',140.8,-11,156,-1)): _un(*_q)
def hornea(B):
    '''pinta cada país con su bandera sobre la textura del mundo (con el relieve de fondo)'''
    H_,W_=B.shape[:2]
    for c,g in G.items():
        if c=='AQ' or not os.path.exists(f'assets/fl/{c.lower()}.png'): continue
        b=g['b']; k=math.cos(rad(g['c'][1])); f=flag(c,2400 if g['r']>8 else 1200); fh,fw=f.shape[:2]; q=max((b[2]-b[0])*k/fw,(b[3]-b[1])/fh)*(.93 if c=='FR' else 1); mx,my=(b[0]+b[2])/2,(b[1]+b[3])/2
        for R,cc,r,ll,ar in g['L'][0]:
            P=[]
            for X in R:
                lo=np.degrees(np.arctan2(X[:,1],X[:,0])); la=np.degrees(np.arcsin(np.clip(X[:,2],-1,1)))
                if not P: l0=lo[0]
                lo=l0+(lo-l0+180)%360-180; P.append(np.stack([(lo+180)/360*W_-.5,(90-la)/180*H_-.5],1))
            x0,x1=int(max(0,P[0][:,0].min()-1)),int(min(W_,P[0][:,0].max()+3)); y0,y1=int(max(0,P[0][:,1].min()-1)),int(min(H_,P[0][:,1].max()+3))
            if x1<=x0 or y1<=y0: continue
            for ya in range(y0,y1,512):
                yb=min(y1,ya+512); m=np.zeros((yb-ya,x1-x0),np.uint8); cv2.fillPoly(m,[np.round((p-[x0,ya])*16).astype(np.int32) for p in P],255,cv2.LINE_AA,4)
                xs=np.where(m.any(0))[0]
                if not len(xs): continue
                a,z=xs[0],xs[-1]+1; m=m[:,a:z]; lon=(np.arange(x0+a,x0+z)+.5)/W_*360-180; lat=90-(np.arange(ya,yb)+.5)/H_*180
                dl=(lon-mx+180)%360-180; U=np.clip(.5+dl*k/(fw*q),.001,.999)*fw-.5; V=np.clip(.5-(lat-my)/(fh*q),.001,.999)*fh-.5; u,v=np.meshgrid(U.astype(np.float32),V.astype(np.float32)); C_=cv2.remap(f,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
                D=B[ya:yb,x0+a:x0+z]; L_=cv2.cvtColor(D,cv2.COLOR_BGR2GRAY); L_=cv2.convertScaleAbs(L_,alpha=.36,beta=189); C_=cv2.multiply(C_,cv2.merge([L_]*3),scale=1/255); im=255-m; D[:]=cv2.add(cv2.multiply(C_,cv2.merge([m]*3),scale=1/255),cv2.multiply(D,cv2.merge([im]*3),scale=1/255))

def altura(lo,la): lo=np.atleast_1d(np.radians(lo)).astype(np.float32); la=np.atleast_1d(np.radians(la)).astype(np.float32); o=np.zeros(len(lo),np.float32); L.altv(C.byref(M),f4(lo),f4(la),len(lo),f4(o)); return np.maximum(o,0)
def altX(X): X=np.asarray(X,np.float32); lo=np.arctan2(X[:,1],X[:,0]).astype(np.float32); la=np.arcsin(np.clip(X[:,2],-1,1)).astype(np.float32); o=np.zeros(len(lo),np.float32); L.altv(C.byref(M),f4(np.ascontiguousarray(lo)),f4(np.ascontiguousarray(la)),len(lo),f4(o)); return np.maximum(o,0)
def v3(lo,la): lo,la=np.radians(lo),np.radians(la); return np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],-1)
def lonlat(X): return deg(math.atan2(X[1],X[0])),deg(math.asin(max(-1,min(1,X[2]/np.linalg.norm(X)))))
cl=lambda x,a=0,b=1:min(b,max(a,x)); ss=lambda x:(lambda x:x*x*(3-2*x))(cl(x)); s5=lambda x:(lambda x:x**3*(x*(6*x-15)+10))(cl(x)); eo=lambda x:1-(1-cl(x))**3; ei=lambda x:cl(x)**3
def mue(x,f=2.2,k=5): return 0 if x<=0 else 1-math.exp(-k*x)*math.cos(2*math.pi*f*x)
def marco(lo,la): t=v3(lo,la); e=np.array([-math.sin(rad(lo)),math.cos(rad(lo)),0]); return np.stack([e,np.cross(t,e),t],1)
def rota(c0,c1,giro=0): a=rad(giro); R=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]); return marco(*c1)@R@marco(*c0).T
def slerp(A,B,u): w=math.acos(cl(float(A@B),-1,1)); return A if w<1e-6 else (np.sin((1-np.asarray(u))*w)[...,None]*A+np.sin(np.asarray(u)*w)[...,None]*B)/math.sin(w)
class Cam:
    def __init__(s,lo,la,al,pi=0,he=0,ox=0,oy=0,ro=0,base=0.):
        F=marco(lo,la); t,e,n=F[:,2],F[:,0],F[:,1]; h=n*math.cos(rad(he))+e*math.sin(rad(he)); r=e*math.cos(rad(he))-n*math.sin(rad(he)); p=rad(pi)
        s.f=-(t*math.cos(p))+h*math.sin(p); s.P=t*(1+base)+al*(t*math.cos(p)-h*math.sin(p)); s.u=np.cross(r,s.f); s.r=r
        if ro: a=rad(ro); s.r,s.u=s.r*math.cos(a)+s.u*math.sin(a),s.u*math.cos(a)-s.r*math.sin(a)
        s.ox,s.oy=W/2+ox*Z,H/2+oy*Z; s.d=np.linalg.norm(s.P); s.arr=np.concatenate([s.P,s.r,s.u,s.f]).astype(np.float64); s.al=al; s.T=t; s.px=FOCO/max(al,1e-6)
    def pr(s,X):
        X=np.asarray(X,float); n=np.linalg.norm(X,axis=-1,keepdims=True); N=X/n; c=(N@s.P)/s.d; lim=1/s.d if s.d>1 else 0
        if (n>1.02).any(): hh=n[...,0]; lim2=np.where(hh>1.0001,lim-np.sqrt(np.maximum(0,1-lim*lim))*np.sqrt(np.maximum(0,1-1/hh**2)),lim); 
        else: lim2=lim
        vis=c>lim2-.0008
        if not vis.all():
            pd=s.P/s.d; T=N-(N@pd)[...,None]*pd; T/=np.linalg.norm(T,axis=-1,keepdims=True)+1e-9; Y=(pd*lim+T*math.sqrt(1-lim*lim))*n; X=np.where(vis[...,None],X,Y)
        q=X-s.P; z=np.maximum(q@s.f,1e-4*max(s.al,.01)); return np.stack([(q@s.r)/z*FOCO+s.ox,-(q@s.u)/z*FOCO+s.oy],-1),vis
    def p1(s,X): a,v=s.pr(np.asarray(X)[None]); return a[0],bool(v[0])
LLB=np.zeros((H,W,2),np.float32); SHB=np.zeros((H,W,3),np.float32); 
class Esc: pass
E=Esc(); E.ex=0; E.hm=8849.; E.noche=0; E.sol=np.array([1,0,0],np.float32); E.rot=0
def globo(F,cam,nubes): L.globo(C.byref(M),f8(cam.arr),cf(FOCO),cf(cam.ox),cf(cam.oy),cf(E.ex),cf(E.hm),f4(E.sol),cf(E.rot),cf(nubes),cf(E.noche),SS,W,H,u8(F),f4(LLB),f4(SHB))
@functools.lru_cache(400)
def flag(c,w=600):
    i=cv2.imread(f'assets/fl/{c.lower()}.png')[:,:,:3];
    if c=='FR': m=(i[:,:,2]<90)&(i[:,:,0]>i[:,:,2]+30); i=i.copy(); i[m]=(205,92,38)  # AZUL más vivo
    w=min(w,i.shape[1]); return np.ascontiguousarray(cv2.resize(i,(w,int(round(i.shape[0]*w/i.shape[1]))),interpolation=cv2.INTER_AREA))
@functools.lru_cache(300)
def tono(c): return flag(c,300).reshape(-1,3).mean(0)
M=carga()
Q=16
def fija(a): return np.round(a*Q).clip(-4e7,4e7).astype(np.int32)
def poly(m,rs,val=255): cv2.fillPoly(m,[fija(r) for r in rs],val,cv2.LINE_AA,4)
SOM=np.zeros((H//4,W//4),np.uint8)   # sombra acumulada del fotograma
def sombra(p,a=.55): poly(SOM,[np.asarray(p)/4],int(255*a))
def echa_sombra(F,sg=3.2):
    if not SOM.any(): return
    s=cv2.resize(cv2.GaussianBlur(SOM,(0,0),sg*Z),(W,H),interpolation=cv2.INTER_LINEAR); F[:]=cv2.multiply(F,cv2.merge([255-s]*3),scale=1/255); SOM[:]=0
def lod(cam): return 0 if cam.al<.62 else 1 if cam.al<2.6 else 2
def fronteras(F,cam,a=.6,salta=()):
    """líneas finas de todos los países sobre el satélite"""
    a*=ss((cam.al-.012)/.04)
    if a<=.01: return
    T=F.copy(); l=lod(cam); pd=cam.P/cam.d; lim=1/cam.d if cam.d>1 else 0; w=max(1,int(round((1.6 if cam.al<1.2 else 1)*Z))); P=[]
    for k,g in G.items():
        if k in salta: continue
        for R,c,r,_,_ in g['L'][l]:
            if math.acos(cl(float(c@pd),-1,1))-r>math.acos(lim)+.01: continue
            for X in R:
                s,v=cam.pr(X*(1+E.ex*altX(X))[:,None] if E.ex>0 and cam.al<.62 else X)
                if s[:,0].max()<0 or s[:,0].min()>W or s[:,1].max()<0 or s[:,1].min()>H: continue
                i=fija(s)
                if v.all(): P.append((i,True))
                else: ok=v&np.roll(v,-1); d=np.where(ok)[0]; j=(d+1)%len(i); P+= [(q,False) for q in np.stack([i[d],i[j]],1)] if len(d) else []
    cv2.polylines(T,[p for p,z in P if z],True,(26,20,12),w,cv2.LINE_AA,4); cv2.polylines(T,[p for p,z in P if not z],False,(26,20,12),w,cv2.LINE_AA,4); F[:]=cv2.addWeighted(T,a,F,1-a,0)
def pais(F,cam,c,st):
    """st: onda(9=todo) ori h grosor esc Rm alfa borde halo(b,g,r,fuerza) solo/sin(lat) brillo mtn canto"""
    g=G[c]; h=st.get('h',0.); A=st.get('alfa',1.); wr=st.get('onda',9.); e=st.get('esc',1.); Rm=st.get('Rm'); mueve=Rm is not None or e!=1; ex=0 if (Rm is not None or h>.03) else E.ex; cen=v3(*g['c']); l=lod(cam)
    if A<=0 or wr<=0: return
    pol=[]
    for R,cc,r,ll,ar in g['L'][l]:
        if 'sin' in st and ll[1]>st['sin']: continue
        if 'solo' in st and ll[1]<=st['solo']: continue
        if ar<st.get('amin',0): continue
        o=[]; vi=False
        for X in R:
            if e!=1: X=cen+(X-cen)*e; X=X/np.linalg.norm(X,axis=1,keepdims=True)
            if Rm is not None: X=X@Rm.T
            z=1+h+(ex*altX(X) if ex>0 and cam.al<.9 else 0); Y=X*(z[:,None] if np.ndim(z) else z); s,v=cam.pr(Y); vi|=bool(v.any()); o.append((X,z,s,v))
        if not vi or (r<.06 and h>.03 and float(np.asarray(cc)@cen)<.80): continue
        s=o[0][2]
        if (np.ptp(s,0)<1.2).all() or s[:,0].max()<-60 or s[:,0].min()>W+60 or s[:,1].max()<-60 or s[:,1].min()>H+60: continue
        pol.append(o)
    if not pol: return
    h0=max(0,h-st.get('grosor',9)); hw=(h-h0)*cam.px
    al=np.concatenate([o[0][2] for o in pol]); x0=int(cl(al[:,0].min()-4,0,W-2))//2*2; x1=int(cl(al[:,0].max()+6,2,W)); y0=int(cl(al[:,1].min()-4,0,H-2))//2*2; y1=int(cl(al[:,1].max()+6,2,H))
    if x1-x0<3 or y1-y0<3: return
    # canto lateral con degradado y luz
    if hw>1.2:
        n=int(min(70,max(3,hw/1.6))); dk=tono(c); dk=dk*.42+np.array([30,16,10]); 
        for o in pol:
            X,z,s,v=o[0]
            if v.mean()<.6: continue
            for i in range(n):
                q=i/n; zz=(1+(z-1)*((h0/h if h else 0)+(1-(h0/h if h else 0))*q)) if np.ndim(z) else 1+h0+(h-h0)*q
                p,_=cam.pr(X*(zz[:,None] if np.ndim(zz) else zz)); col=dk*(.35+.85*q)*(1.35 if i>=n-2 else 1); poly(F,[p],tuple(float(x) for x in col.clip(0,255)))
            if hw>14*Z and st.get('canto'): p0,_=cam.pr(X*(1+h0)); cv2.polylines(F,[fija(p0)],True,(16,9,7),max(1,int(2*Z)),cv2.LINE_AA,4)
    w,hh=x1-x0,y1-y0; m=np.zeros((hh,w),np.uint8); of=np.array([x0,y0])
    for o in pol: poly(m,[r[2]-of for r in o])
    big=max(w,hh)>70*Z; bw=(w+1)//2; bis=None
    if big: bis=cv2.resize(m,(bw,(hh+1)//2),interpolation=cv2.INTER_AREA); bis=np.ascontiguousarray(cv2.GaussianBlur(bis,(0,0),cl(max(w,hh)*.0065,2.2,6.5*Z))) 
    hal=st.get('halo')
    if hal and hal[3]>.01: # resplandor exterior
        P=int(46*Z); X0,Y0,X1,Y1=max(0,x0-P),max(0,y0-P),min(W,x1+P),min(H,y1+P); s4=np.zeros(((Y1-Y0)//4+1,(X1-X0)//4+1),np.uint8)
        for o in pol: q=fija((o[0][2]-[X0,Y0])/4); cv2.fillPoly(s4,[q],255,cv2.LINE_AA,4); cv2.polylines(s4,[q],True,255,max(1,int(2*Z)),cv2.LINE_AA,4)
        b=cv2.max(cv2.GaussianBlur(s4,(0,0),2.4*Z),cv2.convertScaleAbs(cv2.GaussianBlur(s4,(0,0),7*Z),alpha=.8)); b=cv2.resize(b,(X1-X0,Y1-Y0),interpolation=cv2.INTER_LINEAR); D=F[Y0:Y1,X0:X1]; D[:]=cv2.add(D,cv2.merge([cv2.convertScaleAbs(b,alpha=hal[3]*hal[k]/255*.95) for k in range(3)]))
    pl_=st.get('piel'); gp=G[pl_] if pl_ else g; b=gp['b']; k=math.cos(rad(gp['c'][1])); bwd,bhd=(b[2]-b[0])*k,(b[3]-b[1]); pw=rad(max(bwd,bhd))*cam.px*e*1.3; f=flag(pl_ or c,300 if pw<240 else 600 if pw<560 else 1200 if pw<1300 else 2400); fh,fw=f.shape[:2]; q=max(bwd/fw,bhd/fh)*(.93 if (pl_ or c)=='FR' else 1); mx,my=(b[0]+b[2])/2,(b[1]+b[3])/2; R_=np.ascontiguousarray((Rm if Rm is not None and not pl_ else np.eye(3)).astype(np.float32)); lu=np.array(st.get('luz',(150,215,255)),np.float32); o3=v3(*st.get('ori',g['c'])).astype(np.float32); cn=cen.astype(np.float32)
    L.pieza(C.byref(M),f8(cam.arr),cf(FOCO),cf(cam.ox),cf(cam.oy),cf(h),cf(ex if cam.al<.9 else 0),cf(E.hm),f4(E.sol),cf(E.noche),W,x0,y0,x1,y1,u8(m),u8(bis) if big and not pl_ else None,bw,u8(f),fw,fh,f4(R_),f4(cn),cf(1. if pl_ else e),cf(rad(mx)),cf(rad(my)),cf(k/rad(fw*q)),cf(1/rad(fh*q)),cf(A),f4(o3),cf(wr),cf(st.get('mtn',0)),cf(st.get('brillo',0)),f4(lu),u8(F))
    # borde
    if (wr>8 or st.get('borde_ya')) and not pl_:
        th=st.get('borde',(2.6 if cam.al<1.3 else 1.7 if cam.al<2.2 else 1.2)); col=(24,14,12)
        if hal: a=cl(hal[3]); col=tuple(col[i]*(1-a)+min(255,hal[i]*.75+70)*a for i in range(3)); th+=1.2*a
        T=F if A>.99 else F.copy(); th=max(1,int(round(th*Z)))
        for o in pol:
            for X,z,s,v in o:
                i=fija(s)
                if v.all(): cv2.polylines(T,[i],True,col,th,cv2.LINE_AA,4)
                else:
                    d=np.where(v&np.roll(v,-1))[0]; j=(d+1)%len(i)
                    if len(d): cv2.polylines(T,list(np.stack([i[d],i[j]],1)),False,col,th,cv2.LINE_AA,4)
        if T is not F: F[:]=cv2.addWeighted(T,A,F,1-A,0)
def som_pais(cam,c,st,a=.5):
    h=st.get('h',0); e=st.get('esc',1.); cen=v3(*G[c]['c'])
    if h*cam.px<2: return
    for R,cc,r,ll,ar in G[c]['L'][2][:12]:
        if 'sin' in st and ll[1]>st['sin']: continue
        X=R[0]
        if e!=1: X=cen+(X-cen)*e; X=X/np.linalg.norm(X,axis=1,keepdims=True)
        if st.get('Rm') is not None: X=X@st['Rm'].T
        s,v=cam.pr(X)
        if v.mean()>.6: d=min(h*cam.px*.35,70*Z); sombra(s+[d,d*1.1],a)
def lienzo(): s=ca.ImageSurface(ca.FORMAT_ARGB32,W,H); return s,ca.Context(s)
def mezcla(F,s,suma=False):
    s.flush(); b=np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_stride()//4,4); a=b[:,:,3]; ys=np.where(a.any(1))[0]
    if not len(ys): return
    y,z=ys[0],ys[-1]+1; xs=np.where(a[y:z].any(0))[0]; x,q=xs[0],xs[-1]+1; D=F[y:z,x:q]; B=b[y:z,x:q,:3]
    D[:]=cv2.add(D,B.copy()) if suma else cv2.add(cv2.multiply(D,cv2.merge([255-a[y:z,x:q]]*3),scale=1/255),B.copy())
