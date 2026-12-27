from g import *
import bisect,random
VO=json.load(open('vo.json')); ORD=list(VO)
# ---------- tiempos
T=dict(a1=.12,a2=2.8,a3=5.6,b1=11.15,b2=14.2,c1=17.85,c2=22.0,c3=24.8,d1=27.5,d2=32.35,e1=37.3,e2=39.0,f1=43.6,f2=46.42,f3=49.1,f4=49.8,g1=52.6,g2=55.05,h1=59.0)
ROT=8.55; REV=8.8; FIN=62.4; SALTO=(46.35,47.95)
# cámara: t, lon,lat,alt,pitch,heading, dur, hump, deriva(lon,lat,alt% por s)
CK=[(REV-.3,40,8,5.2,0,0,.01,0,(0,0,0)),(REV,-58,20,2.05,0,0,2.0,0,(-3,0,0)),(10.75,-105,41,.46,54,-10,1.25,0,(1.0,.05,-.012)),(13.85,-99,57,.80,30,4,1.15,.1,(-.8,.1,-.012)),
(16.5,6.6,45.3,.205,47,-4,1.65,1.1,(.18,.02,-.02)),(21.75,9.6,44.2,.185,42,8,.8,.05,(-.1,.05,-.012)),(24.55,8.3,46.5,.11,50,18,.75,.05,(-.05,0,-.02)),(26.3,-55,-9,.85,22,0,1.45,.7,(-.6,.1,-.014)),(31.2,29.2,26.2,.40,38,-8,1.35,.55,(.3,.1,-.014)),
(36.05,137.5,36.5,.45,34,10,1.4,.55,(.2,0,-.03)),(38.45,100,60,1.15,16,0,1.1,.15,(-1.2,0,-.012)),(42.1,-99,49,.98,34,0,1.65,.55,(0,.05,-.008)),(48.55,-98,48,.86,30,0,.6,0,(0,.1,-.01)),
(51.35,158,-30,.92,22,0,1.5,.6,(1.2,-.6,-.02)),(54.45,172.6,-41.2,.30,38,-10,.85,0,(.2,0,-.03)),(56.95,-25,20,2.0,0,0,2.2,.75,(11,0,0))]
def cam_t(t):
    def base(i,t): k=CK[i]; d=max(0,t-k[0]); w=k[8]; return np.array([k[1]+w[0]*d,k[2]+w[1]*d,math.log(k[3])+w[2]*d,k[4],k[5]],float)
    i=max(0,bisect.bisect_right([k[0] for k in CK],t)-1); a=base(i,t)
    if i==0: return a
    def val(i,t):
        a=base(i,t); k=CK[i]
        if i==0 or t>=k[0]+k[6]: return a
        b=val(i-1,t); u=s5((t-k[0])/k[6]); dl=(a[0]-b[0]+180)%360-180; b=b.copy(); a0=b[0]; b[0]=a[0]-dl; r=b+(a-b)*u; r[2]+=k[7]*math.sin(math.pi*u); 
        return r
    return val(i,t)
FLG=dict(US=10.0,CA=13.7,FR=17.45,IT=21.55,CH=24.4,BR=27.1,EG=32.0,JP=36.95,RU=38.7,AU=52.3,NZ=54.6)
TODOS=57.0
def onda(c,t):
    if c in FLG:
        if t<FLG[c]: return None
        return 9. if t>FLG[c]+1.6 else (t-FLG[c])*(.16 if c in('IT','CH','JP','FR','NZ','EG') else .75)+.001
    lo,la=G[c]['c']; t0=TODOS+math.degrees(math.acos(cl(float(v3(lo,la)@v3(-98,39)),-1,1)))/180*1.5
    if t<t0: return None
    return 9. if t>t0+.8 else (t-t0)*.8+.001
SOLK=[(0,-40,18),(17,20,20),(26,-30,10),(32,40,10),(36,162,4),(38.7,196,-18),(42,-90,24),(51,165,-20),(57,-15,14)]
def sol_t(t):
    if t>56.9: a=cam_t(t); q=ss((t-56.9)/.5); return v3(165*(1-q)+(a[0]%360-28)*q if a[0]%360>100 else a[0]-28,-20+36*q)
    i=max(0,bisect.bisect_right([k[0] for k in SOLK],t)-1); a=np.array(SOLK[i][1:],float)
    if i: b=np.array(SOLK[i-1][1:],float); u=ss((t-SOLK[i][0])/1.5); d=(a[0]-b[0]+180)%360-180; a=np.array([a[0]-d*(1-u),b[1]+(a[1]-b[1])*u])
    return v3(*a)
def habla(c,t):
    for i in ORD:
        v=VO[i]
        if v['c']==c and T[i]<=t<T[i]+v['d']: return i,t-T[i]
    return None,0
def boca(c,t):
    i,u=habla(c,t)
    if not i: return 0,.5
    e=VO[i]['env']; q=u*60; a=int(q); f=lambda j:e[min(max(j,0),len(e)-1)]; b=(f(a)+f(a+1)+f(a-1))/3; k=max(0,bisect.bisect_right(VO[i]['w'],u)-1); w=VO[i]['s'].split()[k].lower()
    n=sum(x in 'aeiou' for x in w); an=.9 if any(x in w for x in('ee','i','e')) else .45; an=.12 if any(x in w for x in('oo','ow','you','woah','who','oh')) else an; return cl(b*1.05-.06),an
# expresiones por país: lista (t,exp)
EXK=dict(US=[(0,'duda'),(2.75,'enfado'),(5.6,'duda'),(9,'sorpresa'),(11.1,'alucina'),(13.6,'feliz'),(42,'listo'),(43.5,'feliz'),(46.2,'alucina'),(47.9,'miedo'),(49,'triste'),(49.75,'miedo'),(51.3,'feliz'),(57,'listo')],FR=[(0,'meh'),(2.7,'listo'),(5.6,'feliz'),(17,'alucina'),(19.2,'listo'),(21.9,'sorpresa'),(23,'enfado'),(26.3,'meh'),(57,'listo')],BR=[(0,'feliz'),(5.5,'sorpresa'),(27,'alucina'),(29,'feliz')],CA=[(0,'duda'),(16.4,'feliz'),(43,'meh'),(44.5,'duda'),(46,'miedo'),(47.95,'sorpresa'),(48.6,'triste'),(49.7,'enfado'),(51.4,'feliz')],IT=[(0,'enfado'),(26.4,'feliz')],CH=[(0,'meh')],EG=[(0,'meh'),(33.3,'triste'),(36.5,'meh')],JP=[(0,'alucina'),(38.6,'feliz')],RU=[(0,'sueno'),(39.0,'enfado'),(40,'sueno'),(45,'meh')],NZ=[(0,'triste'),(54.9,'alucina'),(57.5,'feliz')],AU=[(0,'duda'),(54,'sorpresa'),(57,'feliz')])
RE=['feliz','listo','meh','feliz','sorpresa','listo','alucina','sueno','duda']
def expr(c,t):
    K=EXK.get(c)
    if not K: return EX[RE[sum(map(ord,c))%len(RE)]]
    i=max(0,bisect.bisect_right([k[0] for k in K],t)-1); a=np.array(EX[K[i][1]])
    if i: u=eo((t-K[i][0])/.22); a=np.array(EX[K[i-1][1]])*(1-u)+a*u
    return tuple(a)
MIR=[(2.7,5.6,{'US':'FR','BR':'FR'}),(5.6,8.6,{'US':'BR','FR':'BR'}),(14.1,16.4,{'US':'CA'}),(17.8,21.9,{'IT':'FR','CH':'FR'}),(21.9,24.7,{'FR':'IT','CH':'IT'}),(24.7,26.4,{'FR':'CH','IT':'CH'}),(43,46.3,{'US':'CA','CA':'US'}),(46.3,51.4,{'US':'CA','CA':'US'}),(52,54.4,{'NZ':'AU','AU':'NZ'}),(54.5,57.3,{'AU':'NZ'})]
def mira(c,t):
    h=sum(map(ord,c)); a=(.55*math.sin(t*.9+h),.25*math.sin(t*.63+h*2))
    for x,y,d in MIR:
        if x<=t<y and c in d: g,q=G[c]['c'],G[d[c]]['c']; v=np.array([(q[0]-g[0]+180)%360-180,-(q[1]-g[1])]); v=v/np.linalg.norm(v)*.95; u=eo((t-x)/.2); return tuple(np.array(a)*(1-u)+v*u)
    return a
def parp(c,t):
    p=(t+sum(map(ord,c))*.37)%3.1; return math.sin(cl(p/.16)*math.pi) if p<.16 else 0
def mov(c,t):
    """alza/escala al hablar y salto de USA"""
    s=dict(h=0.,esc=1.,dla=0.,dlo=0.); al=math.exp(cam_t(t)[2]); i,u=habla(c,t)
    if t>FLG.get(c,99): q=t-FLG[c]; s['h']+=al*.022*(mue(q-.15,2.4,4.5))*(1 if c not in('CH',) else 1)*(1-ss((t-FLG[c]-1.6)/.6)*.72) if q<9 else al*.006
    if i: b=boca(c,t)[0]; s['h']+=al*.012*b; s['esc']=1+.012*b
    if c=='US':
        a,b=SALTO
        if a-.42<t<a: s['esc']*=1-.05*ss((t-a+.42)/.3); s['h']*=1-ss((t-a+.42)/.3)
        if a<=t<b: q=(t-a)/(b-a); s['h']=.012+.62*4*q*(1-q)*.42; s['dla']=6.5*ss(q); s['esc']=1+.10*math.sin(math.pi*q)
        if b<=t<b+.85: q=(t-b)/.85; s['dla']=6.5*(1-s5((q-.35)/.65)); s['h']=.012+.05*math.sin(math.pi*cl((q-.35)/.65)); s['esc']=1-.10*math.exp(-q*7)*math.cos(q*22)
    if c=='CA':
        q=t-SALTO[1]
        if 0<q<1.6: s['esc']*=1-.10*math.exp(-q*3.2)*math.cos(q*20)
    if t>58.2: q=(t*2.1+sum(map(ord,c))*.13)%1; s['h']+=.012*abs(math.sin(q*math.pi))*ss((t-58.2)/.6)
    return s
rng=np.random.RandomState(7); ST=rng.normal(size=(2600,3)); ST/=np.linalg.norm(ST,axis=1)[:,None]; SM=rng.random(2600)**3
PV=np.stack([rng.random(46)*W,rng.random(46)*H,rng.random(46)*5+2,rng.random(46)*6.28],1)
yy,xx=np.mgrid[0:H:8,0:W:8].astype(np.float32); VIG=1-.42*np.clip((np.hypot((xx-W/2)/W,(yy-H/2)/H)-.36)/.42,0,1)**1.5; VIG=cv2.resize((VIG*255).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR); VIG=cv2.merge([VIG]*3)
@functools.lru_cache(3)
def fondo():
    a=np.zeros((H//8,W//8,3),np.float32); a[:]=(34,14,10); g=np.exp(-np.hypot((xx-120)/900,(yy+40)/620)**1.6)[...,None]; a+=g*np.array([48,74,120],np.float32); g=np.exp(-np.hypot((xx-W)/1100,(yy-H*.8)/800)**2)[...,None]; a+=g*np.array([44,10,16],np.float32); a+=rng.random(a.shape[:2])[...,None]*0; return cv2.resize(a.clip(0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_CUBIC)
def espacio(cam,t):
    F=fondo().copy(); q=ST; z=q@cam.f; ok=z>.2; s=np.stack([q@cam.r/np.maximum(z,.1)*FOCO*.8+W/2,-(q@cam.u)/np.maximum(z,.1)*FOCO*.8+H/2],1)
    for i in np.where(ok&(s[:,0]>0)&(s[:,0]<W)&(s[:,1]>0)&(s[:,1]<H))[0]: b=int(70+185*SM[i]*(.75+.25*math.sin(t*3+i))); cv2.circle(F,(int(s[i,0]*16),int(s[i,1]*16)),int((.7+1.3*SM[i])*16),(b,b,b*.95),-1,cv2.LINE_AA,4)
    return F
# ---------- mapa antiguo
VJ=cv2.imread('viejo.png') if os.path.exists('viejo.png') else None; VP=json.load(open('viejo.json')) if os.path.exists('viejo.json') else {}
GR=rng.random((0,2)); 
def trozos():
    r=np.random.RandomState(3); p=[(0,0),(W,0),(0,H),(W,H)]+[(x,y) for x in np.linspace(0,W,8)[1:-1] for y in(0,H)]+[(x,y) for y in np.linspace(0,H,5)[1:-1] for x in(0,W)]; c=(900,430)
    for rr in(70,170,300,470,700): p+=[(c[0]+rr*math.cos(a+r.random()*.35)*1.25,c[1]+rr*math.sin(a+r.random()*.35)*.85) for a in np.linspace(0,6.28,7+rr//60)[:-1]]
    p=np.array([(x,y) for x,y in p if 0<=x<=W and 0<=y<=H],np.float32); s=cv2.Subdiv2D((0,0,W+1,H+1)); [s.insert((float(x),float(y))) for x,y in p]; t=s.getTriangleList().reshape(-1,3,2); return [q for q in t if (q>=0).all() and (q[:,0]<=W).all() and (q[:,1]<=H).all()],c
TR,TC=trozos()
def viejo(t):
    F=VJ.copy(); S=ca.ImageSurface.create_for_data(memoryview(bytearray(W*H*4)),ca.FORMAT_ARGB32,W,H) if 0 else None; sf_=ca.ImageSurface(ca.FORMAT_ARGB32,W,H); cx=ca.Context(sf_)
    for c in('US','FR','BR'):
        x,y,r=VP[c]; hb,u=habla(c,t); y-=abs(math.sin(u*9))*r*.18 if hb else 0; m=mira(c,t)
        for s in(-1,1): cx.arc(x+s*r*.52,y,r*.5,0,7); cx.set_source_rgb(1,1,1); cx.fill_preserve(); cx.set_source_rgb(0,0,0); cx.set_line_width(r*.09); cx.stroke(); cx.arc(x+s*r*.52+m[0]*r*.2,y+m[1]*r*.2,r*.21,0,7); cx.fill()
    mezcla(F,sf_)
    # grietas
    n=[(2.62,.25),(5.35,.5),(7.6,.8),(8.3,1.0)]; g=max([v*eo((t-a)/.12) if t>a else 0 for a,v in n]); 
    if g>0:
        R=g*1150
        for q in TR:
            for a,b in((0,1),(1,2),(2,0)):
                p0,p1=q[a],q[b]; d=min(np.hypot(*(p0-TC)),np.hypot(*(p1-TC)))
                if d<R*.75 and (int(p0[0]+p1[0]*3+p0[1])%5<(1+4*g)): cv2.line(F,tuple(int(v*16) for v in p0+[2,3]),tuple(int(v*16) for v in p1+[2,3]),(250,240,225),2,cv2.LINE_AA,4); cv2.line(F,tuple(int(v*16) for v in p0),tuple(int(v*16) for v in p1),(52,30,18),3,cv2.LINE_AA,4)
    z=1.0+.05*ss(t/8.5); sx=sy=0
    for a,v in n:
        if 0<t-a<.35: k=(1-(t-a)/.35)*14*v; sx=k*math.sin(t*90); sy=k*math.cos(t*77)
    foc={'US':(0,2.75),'FR':(2.75,5.5),'BR':(5.5,8.4)}; X,Y=W/2,H/2; Z=1.
    for c,(a,b) in foc.items():
        u=ss((t-a)/.45 if a else 1)*(1-ss((t-b)/.45)); X+=(VP[c][0]-X)*u*.42; Y+=(VP[c][1]-Y)*u*.42; Z+=.16*u
    A=np.float32([[Z,0,W/2-X*Z+sx],[0,Z,H/2-Y*Z+sy]]); A[0,2]=cl(A[0,2],W-W*Z,0); A[1,2]=cl(A[1,2],H-H*Z,0); return cv2.warpAffine(F,A,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
@functools.lru_cache(1)
def ult(): return viejo(ROT)
def rompe(F,t):
    u=t-ROT; I=ult()
    if u>1.35: return
    for i,q in enumerate(TR):
        c=q.mean(0); d=c-TC; dd=np.hypot(*d); a=max(0,u-dd/6500); sp=(1500+900*((i*37)%10)/10); v=d/(dd+60); z=1+a*(1.6+1.7*((i*13)%7)/7); p=(q-c)*z; r=a*(3+((i*29)%9))*(1 if i%2 else -1); sq=math.cos(a*(5+i%4)); R=np.array([[math.cos(r),-math.sin(r)],[math.sin(r),math.cos(r)]]); p=(p@R.T)*[sq,1]; o=c+v*sp*a*(.5+a)+np.array([0,900*a*a]); al=1-cl((u-.85)/.45)
        p=(p+o).astype(np.float32); x0,y0=np.floor(p.min(0)).astype(int); x1,y1=np.ceil(p.max(0)).astype(int); x0,y0=max(0,x0),max(0,y0); x1,y1=min(W,x1),min(H,y1)
        if x1-x0<2 or y1-y0<2 or al<=0: continue
        M_=cv2.getAffineTransform(q.astype(np.float32),p-[x0,y0].__class__([x0,y0]) if 0 else (p-np.float32([x0,y0]))); s=cv2.warpAffine(I,M_,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); m=np.zeros((y1-y0,x1-x0),np.uint8); poly(m,[p-np.float32([x0,y0])],int(255*al)); br=.72+.5*abs(sq); s=cv2.convertScaleAbs(s,alpha=br); m3=cv2.merge([m]*3); D=F[y0:y1,x0:x1]; D[:]=cv2.add(cv2.multiply(D,255-m3,scale=1/255),cv2.multiply(s,m3,scale=1/255))
        cv2.polylines(D,[np.round((p-np.float32([x0,y0]))*16).astype(np.int32)],True,(255,250,240),1,cv2.LINE_AA,4) if al>.6 else None
def mezcla(F,s,x0=0,y0=0):
    s.flush(); b=np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_stride()//4,4); a=b[:,:,3]
    ys=np.where(a.any(1))[0]
    if not len(ys): return
    y,z=ys[0],ys[-1]+1; A=cv2.merge([255-a[y:z]]*3); F[y:z]=cv2.add(cv2.multiply(F[y:z],A,scale=1/255),b[y:z,:,:3])
from PIL import Image,ImageDraw,ImageFont
@functools.lru_cache(400)
def pal(w,tam=82):
    f=ImageFont.truetype('assets/lilita.ttf',tam); b=f.getbbox(w,stroke_width=9); im=Image.new('RGBA',(b[2]-b[0]+8,tam+44),(0,0,0,0)); d=ImageDraw.Draw(im); d.text((4-b[0],15),w,font=f,fill=(12,12,24,255),stroke_width=9,stroke_fill=(12,12,24,255)); d.text((4-b[0],10),w,font=f,fill='white',stroke_width=6,stroke_fill=(18,18,34,255)); a=np.array(im); return a,f.getlength(w)
def pon(F,a,cx,cy,z=1.,al=1.):
    if z<=.02: return
    h,w=a.shape[:2]; h2,w2=max(1,int(h*z)),max(1,int(w*z)); b=cv2.resize(a,(w2,h2),interpolation=cv2.INTER_AREA if z<1 else cv2.INTER_LINEAR) if z!=1 else a; x=int(cx-w2/2); y=int(cy-h2/2); X0,Y0=max(0,x),max(0,y); X1,Y1=min(W,x+w2),min(H,y+h2)
    if X1<=X0 or Y1<=Y0: return
    b=b[Y0-y:Y1-y,X0-x:X1-x]; m=cv2.convertScaleAbs(cv2.merge([b[:,:,3]]*3),alpha=al); D=F[Y0:Y1,X0:X1]; D[:]=cv2.add(cv2.multiply(D,255-m,scale=1/255),cv2.multiply(b[:,:,2::-1].copy(),m,scale=1/255))
def subt(F,t):
    for i in ORD:
        v=VO[i]
        if T[i]<=t<min([T[i]+v['d']+.18]+[T[j]-.05 for j in ORD if T[j]>T[i]]):
            w=v['s'].split(); g=[pal(x) for x in w]; sp=22; tot=sum(q[1] for q in g)+sp*(len(w)-1); x=W/2-tot/2; al=1-cl((t-T[i]-v['d']-.06)/.12)
            for q,tw in zip(g,v['w']):
                u=t-T[i]-tw+.05
                if u>0: pon(F,q[0],x+q[1]/2,962-10*math.exp(-u*14)*math.cos(u*30)*0-14*(1-eo(u/.14)),.72+.28*mue(u,3,14) if u<.5 else 1.,al)
                x+=q[1]+sp
def anillo(cx,cam,lo,la,u,mx,col=(1,1,1)):
    if not 0<u<1: return
    X=v3(lo,la); e=np.cross([0,0,1],X); e/=np.linalg.norm(e); n=np.cross(X,e)
    for j in range(3):
        r=rad(mx)*eo(u-j*.12)
        if r<=0: continue
        a=np.linspace(0,2*np.pi,90); P=np.cos(r)*X+np.sin(r)*(np.cos(a)[:,None]*e+np.sin(a)[:,None]*n); s,v=cam.pr(P*1.004); cx.move_to(*s[0]); [cx.line_to(*q) for q in s[1:]]; cx.close_path(); cx.set_source_rgba(*col,(1-u)*(.9-.25*j)); cx.set_line_width(13*(1-u)+2); cx.stroke()
def polvo(cx,cam,lo,la,u,n=34,sd=1):
    if not 0<u<1: return
    r=np.random.RandomState(sd); p,_=cam.pr(v3(lo,la)[None]*1.01); 
    for i in range(n): a=r.random()*6.28; d=(90+330*r.random())*eo(u); q=(14+34*r.random())*(1-u*.6); cx.arc(p[0][0]+math.cos(a)*d,p[0][1]+math.sin(a)*d*.6-60*u,q,0,7); cx.set_source_rgba(.93,.90,.84,.55*(1-u)*min(1,u*9)); cx.fill()
def confeti(cx,cam,lo,la,u,sd=2):
    if not 0<u<2.2: return
    r=np.random.RandomState(sd); p,_=cam.pr(v3(lo,la)[None]*1.01); C_=[(1,.84,.2),(.36,.89,.5),(.9,.22,.27),(.35,.65,1),(1,1,1)]
    for i in range(120): a=r.random()*6.28; v=300+760*r.random(); x=p[0][0]+math.cos(a)*v*(1-math.exp(-2.4*u))/2; y=p[0][1]+math.sin(a)*v*(1-math.exp(-2.4*u))/2-160*u+330*u*u*.5; cx.save(); cx.translate(x,y); cx.rotate(a+u*(4+6*r.random())); cx.scale(1,abs(math.cos(u*9+i))+.15); cx.rectangle(-8,-5,16,10); cx.set_source_rgba(*C_[i%5],cl((2.2-u)*1.6)); cx.fill(); cx.restore()
def cuadro(t):
    if t<ROT: F=viejo(t); subt(F,t); return F
    q=cam_t(t); sh=0
    for a,k in((SALTO[1],30),(ROT,18),(54.75,8)):
        if 0<t-a<.6: sh+=k*(1-(t-a)/.6)**2
    cam=Cam(*q[:2],math.exp(q[2]),q[3],q[4],sh*math.sin(t*83),sh*math.cos(t*71)); so=sol_t(t); al=cam.al; ex=.0125*(1-ss((al-.32)/.5))+.012*ss((t-11)/.8)*(1-ss((t-13.7)/.8)); nub=.62*ss((al-.10)/.5); rot=t*.00055
    F=espacio(cam,t); globo(F,cam,so,rot,nub,1.,0.,ex,None,(0,0,W,H),LLB,SHB)
    act=[]
    for c in G:
        w=onda(c,t)
        if w is None: continue
        s=mov(c,t); s['onda']=w; act.append((c,s))
    act.sort(key=lambda z:z[1]['h']); sf_=ca.ImageSurface(ca.FORMAT_ARGB32,W,H); cx=ca.Context(sf_); us=46.3<t<48.85; alto=[a for a in act if a[0]=='US' and us]; bajo=[a for a in act if a not in alto]
    for c,s in alto: s['sin']=50; s['grosor']=.03; bajo.append(('US',dict(h=.004,onda=9.,solo=50,esc=1.,dla=0.,dlo=0.,mudo=1)))
    def caras(L_,cx):
        for c,s in L_:
            if s.get('mudo'): continue
            tw=FLG.get(c); u=t-(tw if tw else TODOS+.5+math.degrees(math.acos(cl(float(v3(*G[c]['c'])@v3(-98,39)),-1,1)))/180*1.5)-(.45 if tw else 0)
            if u<=0: continue
            b,an=boca(c,t); z=mue(u,2.6,6) if u<1.5 else 1.
            if t<11.1 and c=='US': pass
            ap=1+.05*math.sin(t*2.2+sum(map(ord,c)))*.6; ap*=1+.10*b
            if c=='CA' and 0<t-SALTO[1]<1.2: k=t-SALTO[1]; ap*=1-.42*math.exp(-k*4)*abs(math.cos(k*16))
            cara(cx,cam,c,expr(c,t),mira(c,t),b,an,parp(c,t),s['h'],s['esc'],s['dlo'],s['dla'],1,ap,ex,max(.02,z))
    for c,s in bajo: pais(F,cam,c,so,rot,nub,ex,s)
    caras(bajo,cx); anillo(cx,cam,-98,57,(t-SALTO[1])/.9,34); polvo(cx,cam,-98,54,(t-SALTO[1])/1.1); mezcla(F,sf_)
    if alto:
        for c,s in alto: pais(F,cam,c,so,rot,nub,ex,s)
        s2=ca.ImageSurface(ca.FORMAT_ARGB32,W,H); c2=ca.Context(s2); caras(alto,c2); mezcla(F,s2)
    s3=ca.ImageSurface(ca.FORMAT_ARGB32,W,H); c3=ca.Context(s3)
    if 38.9<t<42.3:
        p,_=cam.pr(v3(*G['RU']['c'])[None]*1.05); c3.select_font_face('sans',0,1)
        for i in range(4):
            u=((t-38.9)*.45+i*.25)%1; k=48+80*u; x=p[0][0]+150+150*u+22*math.sin(u*9+i); y=p[0][1]-90-230*u; a=min(1,u*6)*(1-u)*ss((t-39.6)/.3); zz=pal('Z',82); 
            if a>.02: pon(F,zz[0],x,y,k/90,a)
    confeti(c3,cam,*G['NZ']['c'],t-54.95); anillo(c3,cam,*G['NZ']['c'],(t-54.62)/.9,9)
    for x,y,r,f in PV: X=(x+t*9*r/3+30*math.sin(t*.4+f))%W; Y=(y-t*5*r/3)%H; c3.arc(X,Y,r,0,7); c3.set_source_rgba(1,.93,.85,.10+.07*math.sin(t*1.3+f)); c3.fill()
    mezcla(F,s3); F=cv2.multiply(F,VIG,scale=1/255)
    if t<ROT+1.36: rompe(F,t)
    if 0<t-ROT<.22: F=cv2.addWeighted(F,1-.75*(1-(t-ROT)/.22),np.full_like(F,255),.75*(1-(t-ROT)/.22),0)
    subt(F,t); return F
if __name__=='__main__':
    if sys.argv[1]=='f':
        for a in sys.argv[2:]: cv2.imwrite(f'/dev/shm/globs/{float(a):06.2f}.jpg',cv2.resize(cuadro(float(a)),(960,540),interpolation=cv2.INTER_AREA))
    else:
        import subprocess; a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-g','60',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(cuadro(i/60).tobytes())
        p.stdin.close(); p.wait()
