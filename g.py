# mapa plano (el de «si un estado de México es más grande que tu país…»): proyección equivalente de Lambert, relieve, mar azul, banderas al 88 %
import os,json,pickle,math,sys,functools,numpy as np,cv2,cairocffi as ca
W,H=(2560,1440) if os.environ.get('RES')=='1440' else (1920,1080); Z=H/1080; FPS=60; FOCO=1568.*Z; rad,deg=math.radians,math.degrees; O=(29/255,20/255,16/255); AMA=(1,216/255,74/255); CREMA=(1,248/255,230/255)
def altura(lo,la): return np.zeros(np.size(lo))
def altX(X): return np.zeros(len(X))
def v3(lo,la): lo,la=np.radians(lo),np.radians(la); return np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],-1)
def lonlat(X): return deg(math.atan2(X[1],X[0])),deg(math.asin(max(-1,min(1,X[2]/np.linalg.norm(X)))))
cl=lambda x,a=0,b=1:min(b,max(a,x)); ss=lambda x:(lambda x:x*x*(3-2*x))(cl(x)); s5=lambda x:(lambda x:x**3*(x*(6*x-15)+10))(cl(x)); eo=lambda x:1-(1-cl(x))**3; ei=lambda x:cl(x)**3
def back(u): u=cl(u); c=1.7; return 1+(c+1)*(u-1)**3+c*(u-1)**2
def mue(x,f=2.2,k=5): return 0 if x<=0 else 1-math.exp(-k*x)*math.cos(2*math.pi*f*x)
def marco(lo,la): t=v3(lo,la); e=np.array([-math.sin(rad(lo)),math.cos(rad(lo)),0]); return np.stack([e,np.cross(t,e),t],1)
def rota(c0,c1,giro=0): a=rad(giro); R=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]); return marco(*c1)@R@marco(*c0).T
def slerp(A,B,u): w=math.acos(cl(float(A@B),-1,1)); return A if w<1e-6 else (np.sin((1-np.asarray(u))*w)[...,None]*A+np.sin(np.asarray(u)*w)[...,None]*B)/math.sin(w)
class Cam:
    def __init__(s,lo,la,al,pi=0,he=0,ox=0,oy=0,ro=0,base=0.): F=marco(lo,la); s.e,s.n,s.P=F[:,0],F[:,1],F[:,2]; s.al=al; s.px=FOCO/al; s.d=1.; s.ox,s.oy=W/2+ox*Z,H/2+oy*Z; s.lo,s.la=lo,la
    def pr(s,X):
        X=np.asarray(X,float); X=X/np.linalg.norm(X,axis=-1,keepdims=True); c=X@s.P; f=s.px*np.sqrt(2/np.maximum(1e-3,1+c)); return np.stack([(X@s.e)*f+s.ox,-(X@s.n)*f+s.oy],-1),c>-.03
    def p1(s,X): a,v=s.pr(np.asarray(X)[None]); return a[0],bool(v[0])
class Esc: pass
E=Esc(); E.ex=0
G=pickle.load(open('geo_lat.pkl','rb'))['G']; REL=cv2.imread('assets/relieve.jpg')
@functools.lru_cache(600)
def flag(c,w=600): i=cv2.imread(f'assets/fl/{c.lower()}.png')[:,:,:3]; w=min(w,i.shape[1]); return np.ascontiguousarray(cv2.resize(i,(w,int(round(i.shape[0]*w/i.shape[1]))),interpolation=cv2.INTER_AREA))
def sup(a): # BGR o BGRA -> superficie
    if a.shape[2]==3: a=cv2.cvtColor(a,cv2.COLOR_BGR2BGRA)
    return ca.ImageSurface.create_for_data(bytearray(a.tobytes()),ca.FORMAT_ARGB32,a.shape[1],a.shape[0])
@functools.lru_cache(160)
def flagS(c,w): return sup(flag(c,w))
@functools.lru_cache(300)
def tono(c): return flag(c,300).reshape(-1,3).mean(0)
def sombra(*a): pass
def echa_sombra(*a): pass
def lienzo(): s=ca.ImageSurface(ca.FORMAT_ARGB32,W,H); return s,ca.Context(s)
def mezcla(F,s,suma=False):
    s.flush(); b=np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_stride()//4,4); a=b[:,:,3]; ys=np.where(a.any(1))[0]
    if not len(ys): return
    y,z=ys[0],ys[-1]+1; xs=np.where(a[y:z].any(0))[0]; x,q=xs[0],xs[-1]+1; D=F[y:z,x:q]; B=b[y:z,x:q,:3]; D[:]=cv2.add(cv2.multiply(D,cv2.merge([255-a[y:z,x:q]]*3),scale=1/255),B.copy())
def lod(cam): return 0 if cam.al<.45 else 1 if cam.al<1.35 else 2
def camino_(cx,cam,c,st=None,dx=0,dy=0,mn=1.2):
    """traza los polígonos visibles; devuelve cajas [(caja,area)]"""
    g=G[c]; l=lod(cam); Rm=st.get('Rm') if st else None; e=st.get('esc',1.) if st else 1.; B=[]; cen=v3(*g['c']); amax=g['L'][l][0][4]
    if e!=1: pc,_=cam.p1(Rm@cen if Rm is not None else cen)
    for R,cc,r,ll_,ar in g['L'][l]:
        cc=Rm@cc if Rm is not None else cc
        if float(cc@cam.P)<math.cos(min(3.1,1.5+r)): continue
        for k,X in enumerate(R):
            s,v=cam.pr(X@Rm.T if Rm is not None else X)
            if k==0:
                a=s.min(0); b=s.max(0)
                if b[0]<-80 or a[0]>W+80 or b[1]<-80 or a[1]>H+80 or (b-a).max()<mn: break
            if e!=1: s=pc+(s-pc)*e
            s=s+[dx,dy]
            if k==0: B.append((s[:,0].min(),s[:,1].min(),s[:,0].max(),s[:,1].max(),ar/amax))
            cx.move_to(*s[0]); [cx.line_to(*q) for q in s[1:].tolist()]; cx.close_path()
    return B
def pon_bandera(cx,c,x0,y0,x1,y1,al=1.):
    w,h=x1-x0,y1-y0; f=flag(c,300); q=f.shape[1]/f.shape[0]; B=max(w,h*q)*1.01; t=300 if B<260 else 600 if B<620 else 1200 if B<1500 else 2400; S=flagS(c,t); k=B/S.get_width(); cx.save(); cx.translate((x0+x1)/2-B/2,(y0+y1)/2-B/q/2); cx.scale(k,k); cx.set_source_surface(S); cx.get_source().set_filter(ca.FILTER_GOOD); cx.paint_with_alpha(al); cx.restore()
def fondo(cam,t,otros=.88,LAT=()):
    """mar + tierra + países que no juegan -> superficie"""
    S,cx=lienzo(); k=cam.px; RD=math.sqrt(2)*k*.999; g=ca.RadialGradient(W/2,H/2,300*Z,W/2,H/2,1200*Z); g.add_color_stop_rgb(0,.125,.216,.435); g.add_color_stop_rgb(1,.039,.067,.188); cx.set_source(g); cx.paint()
    gl=ss((k**-1*H*6371-7000)/5000); X,Y=cam.ox,cam.oy
    if RD<1250*Z:
        for i in range(150): a,b=math.sin(i*127.1)*43758.5453,math.sin(i*311.7)*12543.123; cx.arc(((a-math.floor(a))*W*1.2-t*4)%W,(b-math.floor(b))*H,(.8+(i%4)*.7)*Z,0,7); cx.set_source_rgba(1,1,1,.35+.6*abs(math.sin(t*1.2+i))); cx.fill()
        g=ca.RadialGradient(X,Y,RD*.97,X,Y,RD*1.13); g.add_color_stop_rgba(0,.55,.84,1,.9); g.add_color_stop_rgba(1,.35,.63,1,0); cx.arc(X,Y,RD*1.13,0,7); cx.set_source(g); cx.fill()
    # relieve por píxel a media resolución
    q=2; w,h=W//q,H//q; x=((np.arange(w,dtype=np.float32)+.5)*q-X)/k; y=-((np.arange(h,dtype=np.float32)+.5)*q-Y)/k; x,y=np.meshgrid(x,y); r2=np.minimum(x*x+y*y,2.02); cc=1-r2/2; kf=np.sqrt(np.maximum(0,1-r2/4)); sb,cb=math.sin(rad(cam.la)),math.cos(rad(cam.la)); Zz=y*cb*kf+cc*sb; Xx=cc*cb-y*sb*kf; Yy=x*kf; lat=np.arcsin(np.clip(Zz,-1,1)); lon=np.arctan2(Yy,Xx)+rad(cam.lo); rh,rw=REL.shape[:2]; R=cv2.remap(REL,(((lon/(2*np.pi)+.5)%1)*rw-.5).astype(np.float32),((.5-lat/np.pi)*rh-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); R=cv2.resize(R,(W,H),interpolation=cv2.INTER_CUBIC); mar=cv2.addWeighted(R,.38,np.full_like(R,(190,120,28)),.62,0)
    cx.save(); cx.arc(X,Y,min(RD,9e4),0,7); cx.clip(); cx.set_source_surface(sup(mar)); cx.paint()
    v=H/k*6371; st=1 if v<900 else 2.5 if v<2600 else 6
    if v<9500:
        cx.set_line_width(3*Z); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_source_rgba(1,1,1,.16)
        for i in range(-10,11):
            for j in range(-7,8):
                LA=round(cam.la/st+j)*st; LO=round(cam.lo/st+i)*st+(st/2 if round(cam.la/st+j)&1 else 0)
                if abs(LA)>82: continue
                p,vv=cam.p1(v3(LO,LA))
                if not vv or not(-40<p[0]<W+40 and -40<p[1]<H+40): continue
                a=(13+5*math.sin(t*1.6+i*2+j))*Z; cx.move_to(p[0]-a,p[1]); cx.curve_to(p[0]-a*.6,p[1]-5*Z,p[0]-a*.3,p[1]-5*Z,p[0],p[1]); cx.curve_to(p[0]+a*.3,p[1]-5*Z,p[0]+a*.6,p[1]-5*Z,p[0]+a,p[1])
        cx.stroke()
    V=[c for c in G if len(c)==2 and c[1].isalpha() and float(v3(*G[c]['c'])@cam.P)>-.35]; cx.set_line_join(ca.LINE_JOIN_ROUND); Bs={}; cx.new_path(); PT={}
    for c in V: cx.new_path(); B=camino_(cx,cam,c); Bs[c]=B; PT[c]=cx.copy_path() if B else None
    V=[c for c in V if Bs[c]]; cx.new_path(); [cx.append_path(PT[c]) for c in V]; cx.set_source_rgba(.745,.94,1,.5); cx.set_line_width(9*Z); cx.stroke_preserve(); cx.save(); cx.clip(); cx.set_source_surface(sup(R)); cx.paint(); cx.restore()
    for c in V:
        if c in LAT: continue
        cuerpo_(cx,c,Bs[c],PT[c],otros,k)
    cx.restore(); return S,Bs,PT
def cuerpo_(cx,c,B,path,al,k,oro=0.,reb=None,gir=None,pg=None):
    """bandera recortada y contorno"""
    if not B: return
    bl=len(c)==2 and c not in('H1',) and not c[1].isdigit() and c!='Z'
    cx.save(); cx.new_path(); cx.append_path(path); cx.clip()
    if reb: cx.arc(*reb,0,7); cx.clip()
    if bl:
        for x0,y0,x1,y1,a in sorted(B,key=lambda b:b[4]):
            if x1-x0<4 and y1-y0<4: continue
            w,h=x1-x0,y1-y0; cx.save(); cx.rectangle(x0-1,y0-1,w+2,h+2); cx.clip(); (pon_bandera(cx,c,x0,y0,x1,y1,al) if a>.08 else pon_bandera(cx,c,x0-w/2,y0-h/2,x1+w/2,y1+h/2,al)); cx.restore()
    elif gir: cx.translate(*gir[0]); cx.rotate(gir[1]); pon_bandera(cx,c,*gir[2],al)
    else: Q=[b for b in B if b[4]>.004] or B; pon_bandera(cx,c,min(b[0] for b in Q),min(b[1] for b in Q),max(b[2] for b in Q),max(b[3] for b in Q),al)
    cx.restore(); cx.save()
    if reb: cx.arc(*reb,0,7); cx.clip()
    cx.new_path(); cx.append_path(path); cx.set_line_join(ca.LINE_JOIN_ROUND)
    if oro>.05: (cx.new_path(),cx.append_path(pg)) if pg is not None else None; cx.set_source_rgba(*O,oro); cx.set_line_width(17*Z); cx.stroke_preserve(); cx.set_source_rgba(*AMA,oro); cx.set_line_width(9*Z); cx.stroke_preserve(); cx.new_path(); cx.append_path(path)
    cx.set_source_rgba(*O,.85*(1-oro)); cx.set_line_width((3.4 if k>560*Z else 2.2)*Z); cx.stroke_preserve(); cx.set_source_rgba(1,1,1,.75*(1-oro)); cx.set_line_width(1.2*Z); cx.stroke(); cx.restore()
def pais(cx,cam,c,st):
    """país (o país fusionado) con estado: h altura, Rm giro, esc, halo, onda+ori"""
    L_=max(0,(st.get('h',0)-cam.al*.0085))*cam.px; L_=min(L_,150*Z); st['_L']=L_; cx.new_path(); B=camino_(cx,cam,c,st,0,-L_)
    if not B: return
    path=cx.copy_path(); cx.new_path(); al=st.get('alfa',1.)
    if L_>3*Z and st.get('onda',9)>8:
        cx.save(); cx.translate(10*Z+L_*.42,14*Z+L_*1.25); cx.append_path(path); cx.set_source_rgba(.023,.07,.18,.34*al); cx.fill(); cx.restore()
    gir=None; Rm=st.get('Rm')
    if Rm is not None and len(G[c]['L'][2])>0:
        ce=v3(*G[c]['c']); no=v3(G[c]['c'][0],G[c]['c'][1]+2); a,_=cam.p1(Rm@ce); b_,_=cam.p1(Rm@no); an=math.atan2(b_[0]-a[0],-(b_[1]-a[1]))
        if abs(an)>.2: X=np.concatenate([cam.pr(R[0]@Rm.T)[0] for R,cc,r,ll_,ar in G[c]['L'][2] if ar>.004*G[c]['L'][2][0][4]])-a; ca_,sa_=math.cos(-an),math.sin(-an); x=X[:,0]*ca_-X[:,1]*sa_; y=X[:,0]*sa_+X[:,1]*ca_; gir=((a[0],a[1]-L_),an,(x.min(),y.min(),x.max(),y.max()))
    reb=None
    if st.get('onda',9.)<8: p,_=cam.p1(v3(*st['ori'])); reb=(p[0],p[1]-L_,max(1,st['onda']*cam.px))
    ha=st.get('halo'); pg=None
    if ha: cx.new_path(); camino_(cx,cam,c,st,0,-L_,46*Z); pg=cx.copy_path(); cx.new_path()
    cuerpo_(cx,c,B,path,(st.get('op') or (.94 if L_>3 else .88))*al,cam.px,cl(ha[3]*1.6) if ha else 0,reb,gir,pg)
    if reb: cx.arc(*reb,0,7); cx.save(); cx.new_path(); cx.append_path(path); cx.clip(); cx.arc(*reb,0,7); cx.set_source_rgba(1,1,1,.8); cx.set_line_width(16*Z); cx.stroke(); cx.restore()
def som_pais(*a,**k): pass
def fronteras(*a,**k): pass
