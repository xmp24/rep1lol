# LOS PAÍSES JUEGAN AL ESCONDITE: globo de satélite sin banderas; los países se camuflan con terreno
import g
from arte import *
import bisect
TL=json.load(open('tl.json')); I=TL['I']; CH=TL['CH']; FIN=TL['FIN']; VO=json.load(open('vo_es.json')); IT=[l['t'] for l in I]
NOM=dict(CU='CUBA',ID='INDONESIA',IT='ITALY',CL='CHILE',FR='FRANCE',US='USA',JP='JAPAN',NZ='NEW ZEALAND',PT='PORTUGAL',ES='SPAIN',PL='POLAND',CA='CANADA',IN='INDIA',AU='AUSTRALIA',UY='URUGUAY',CN='CHINA',GB='UNITED KINGDOM',MX='MEXICO',RU='RUSSIA',DE='GERMANY',PE='PERU',PK='PAKISTAN',AR='ARGENTINA',KR='SOUTH KOREA',BR='BRAZIL',NL='NETHERLANDS',CH='SWITZERLAND',TR='TURKEY',VA='THE VATICAN')
CEN={c:tuple(g.G[c]['c']) for c in g.G}; CEN.update(IN=(79.5,22.5),PK=(69.5,30),GB=(-2.6,54.4),BR=(-53,-11),MX=(-102,24),DE=(10.3,51.1),AR=(-65,-37),NL=(5.4,52.2),PL=(19.3,52.1),CL=(-71,-37),NO=(15,64.5),US=(-99,40),CA=(-98,60),RU=(96,62),EG=(29.5,26.5),ID=(117.5,-2.2),JP=(137.8,37.4),IT=(12.5,42.8),CU=(-79.5,21.8),CN=(103,35.5),AU=(134,-25.5),NZ=(172.5,-41.3),PH=(122,12.5),GR=(22.5,39.2),IS=(-18.6,65),KZ=(67,48),VA=(12.45,41.9))
EV={}
def suena(n,t,g=1.): EV.setdefault(n,[]).append((round(t,3),g))
EX.update(dormido=(1.,.0,.05,.3,.12),susto=(-.04,.45,.30,-.2,.3))
# ---------- camuflaje: textura de satélite propia, teñida con el color del sitio
MODO={}; _fl=g.flag
g.tono=functools.lru_cache(300)(lambda c:_fl(c,300).reshape(-1,3).mean(0))
KT=next(k for k in g.K if k.ndim==3 and k.shape[1]<=20480)
def muestra(lo,la): h,w=KT.shape[:2]; return cv2.remap(np.asarray(KT),((lo+180)%360/360*w).astype(np.float32),((90-la)/180*h).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def _tex(c,n,des,fu):
    f=_fl(c,n); fh,fw=f.shape[:2]; b=G[c]['b']; k=math.cos(rad(G[c]['c'][1])); q=max((b[2]-b[0])*k/fw,(b[3]-b[1])/fh)*(.93 if c=='FR' else 1); mx,my=(b[0]+b[2])/2,(b[1]+b[3])/2; u,v=np.meshgrid((np.arange(fw)+.5)/fw-.5,(np.arange(fh)+.5)/fh-.5); T=muestra(mx+u*fw*q/k,np.clip(my-v*fh*q,-89.9,89.9))
    if des and fu:
        r=min(3.5,max(1.2,G[c]['r'])); lo,la=np.meshgrid(np.linspace(-r,r,64),np.linspace(-r,r,64)); D=muestra(des[0]+lo/max(.2,math.cos(rad(des[1]))),des[1]-la).reshape(-1,3).astype(np.float32); m=T.reshape(-1,3).astype(np.float32); a=m[(m[:,0]<m[:,2]+12)] if c not in('IS','NO') else m; a=a if len(a)>500 else m
        T=np.clip((T-a.mean(0))*(D.std(0)/(a.std(0)+4)).clip(.4,1.3)+D.mean(0),0,255)*fu+T*(1-fu); T=T.astype(np.uint8)
    return np.ascontiguousarray(T)
_tex=functools.lru_cache(60)(_tex)
def flag_(c,n=600):
    m=MODO.get(c)
    if m is None: return _fl(c,n)
    if m[0]=='hueco': return np.full((40,60,3),(46,34,26),np.uint8)
    return _tex(c,min(n,1200),*m[1:])
g.flag=flag_
def cam_t(t):
    def base(i): k=CK[i]; d=max(0,t-k[0]); w=k[7]; return np.array([k[1]+w[0]*d,k[2]+w[1]*d,math.log(k[3])+w[2]*d,k[4]+w[3]*d,k[5]+w[4]*d],float)
    def val(i,n=0):
        a=base(i); k=CK[i]
        if i==0 or t>=k[0]+k[6] or n>3: return a
        b=val(i-1,n+1); u=s5((t-k[0])/k[6]); dl=(a[0]-b[0]+180)%360-180; dh=(a[4]-b[4]+180)%360-180; b=b.copy(); b[0]=a[0]-dl; b[4]=a[4]-dh; r=b+(a-b)*u; dd=math.acos(cl(float(v3(a[0],a[1])@v3(b[0],b[1])),-1,1)); hu=cl(math.log(max(1,(dd*1.0+.02)/max(math.exp(a[2]),math.exp(b[2])))),0,1.6); r[2]+=hu*math.sin(math.pi*u); return r
    r=val(max(0,bisect.bisect_right(CT,t)-1)); r[2]=min(r[2],math.log(2.95)); return r
def cap_en(t): return CH[max(0,bisect.bisect_right([c['t0'] for c in CH],t)-1)]
def habla(t):
    i=bisect.bisect_right(IT,t)-1
    if i<0: return None,0
    l=I[i]; u=t-l['t']; return (l,u) if u<l['d'] else (None,0)
def boca_(l,u):
    e=VO[l['id']]['env']; a=int(u*60); f=lambda j:e[min(max(j,0),len(e)-1)]; b=(f(a)+f(a+1)+f(a-1)+f(a+2)+f(a-2))/5; return cl(b*1.1-.08),.30+.65*(.5+.5*math.sin(u*9.3))
def mira(c,t): h=sum(map(ord,c)); q=t*.8+h*.37; s=math.floor(q); r=lambda n,k:math.sin(n*12.9898+k*78.233+h)*43758.5453%1*2-1; f=eo((q-s)/.12); return .6*(r(s-1,1)*(1-f)+r(s,1)*f),.32*(r(s-1,2)*(1-f)+r(s,2)*f)
def parp(c,t): p=(t+sum(map(ord,c))*.37)%3.3; return math.sin(cl(p/.16)*math.pi) if p<.16 else 0
# ---------- espacio y ambiente (del motor de la demo)
rng=np.random.RandomState(7); ST=rng.normal(size=(3200,3)); ST/=np.linalg.norm(ST,axis=1)[:,None]; SM=rng.random(3200)**3.2; PV=np.stack([rng.random(40)*W,rng.random(40)*H,rng.random(40)*4+1.4,rng.random(40)*6.28],1)
_v=open('v.py').read(); _a=_v.index('yy,xx=np.mgrid'); _b=_v.index('NIEB=['); exec(_v[_a:_b]); _a=_v.index('def brillo_(F):'); _b=_v.index('# ---------- subtítulos'); exec(_v[_a:_b])
for n_,m_ in(('def chispas(','def polvo('),('def polvo(','def confeti('),('def confeti(','CI=[')): exec(_v[_v.index(n_):_v.index(m_)])
def sol_t(cam): # siempre de día donde mira la cámara
    lo,la=cam[0]-38,cam[1]*.4+16; return v3(lo,la).astype(np.float32)
# ---------- bola con cara
def bola_cara(cx,c,x,y,R,t,ex,b=0.,an=.5,alfa=1.,borde=(1,1,1)):
    S=bola(c,256); cx.save(); cx.arc(x+5*Z,y+R*.22,R*1.03,0,7); cx.set_source_rgba(0,0,.05,.35*alfa); cx.fill(); cx.arc(x,y,R+4.5*Z,0,7); cx.set_source_rgba(*borde,alfa); cx.fill(); cx.translate(x-R,y-R); cx.scale(2*R/256,2*R/256); cx.set_source_surface(S); cx.get_source().set_filter(ca.FILTER_BEST); cx.paint_with_alpha(alfa); cx.restore(); cx.arc(x,y,R,0,7); cx.set_source_rgba(.07,.05,.10,alfa); cx.set_line_width(4.5*Z); cx.stroke()
    g=G[c]; X=v3(*(POS.get(c) or g['c'])); e=np.array([-X[1],X[0],0]); e/=np.linalg.norm(e); n=np.cross(X,e)
    class Q_: P=X*50
    Q_.pr=staticmethod(lambda Y:(np.stack([x+(np.asarray(Y)@e)*1000,y-(np.asarray(Y)@n)*1000],-1),None)); cara(cx,Q_,c,ex,mira(c,t),b,an,parp(c,t),dict(rpx=R*.62),alfa,1+.03*math.sin(t*2.3)+.08*b,1.,.06)
def back(u): u=cl(u); c=1.7; return 1+(c+1)*(u-1)**3+c*(u-1)**2
def invitado(cx,l,u,t,hero,cam,vistos=()):
    """quien habla sin ser el protagonista: en su sitio del mapa; si no se ve, bola en la esquina"""
    if not l or l['c']=='N' or l['c'] in hero: return
    c=l['c']; z=back(u/.22)*(1-ss((u-l['d']+.12)/.12));
    if z<=.03: return
    b=boca_(l,u); p,vi=cam.p1(v3(*G[c]['c'])); dentro=False and vi and c!='VA' and 190*Z<p[0]<W-190*Z and 330*Z<p[1]<H-90*Z and cam.al<1.9 and not(p[0]<720*Z and p[1]<430*Z)
    
    if dentro: R=(104 if cam.al<1.2 else 92)*Z*z; X,Y=p[0],p[1]-R-34*Z; linea(cx,[(p[0],p[1]),(X,Y+R*.9)],9*Z,(.08,.05,.10,z)); linea(cx,[(p[0],p[1]),(X,Y+R*.9)],4*Z,(1,1,1,z)); cx.arc(p[0],p[1],8*Z,0,7); cx.set_source_rgba(1,.84,.25,z); cx.fill_preserve(); cx.set_source_rgba(.1,.06,.05,z); cx.set_line_width(3*Z); cx.stroke()
    else: R=150*Z*z; X,Y=1610*Z,800*Z+(1-z)*160*Z
    bola_cara(cx,c,X,Y-8*Z*abs(math.sin(t*7))*b[0],R,t,tuple(EX[cara_de(l)]),b[0],b[1])
    if dentro: return
    s=NOM.get(c,c); tam=40*Z; w=ancho(s,tam)+44*Z; rr(cx,1610*Z-w/2,968*Z,w,56*Z,18*Z); cx.set_source_rgba(.05,.08,.22,.92*z); cx.fill_preserve(); cx.set_source_rgba(1,.80,.26,z); cx.set_line_width(3*Z); cx.stroke(); traza(cx,s,1610*Z-w/2+22*Z,1010*Z,tam); cx.set_source_rgba(1,1,1,z); cx.fill()
TONO={}
_g={}; exec(open('guion.py').read().split("if __name__")[0],_g); TONO={l['id']:l['t'] for l in _g['L']}
def cara_de(l):
    t=TONO.get(l['id'],'')
    for k,v in (('sleep','dormido'),('annoy','enfado'),('sad','triste'),('worr','miedo'),('nerv','miedo'),('surpr','sorpresa'),('conf','duda'),('susp','duda'),('smug','listo'),('teas','listo'),('proud','listo'),('whisp','duda'),('apolog','triste'),('laugh','alucina'),('happy','alucina'),('cheer','feliz')):
        if k in t: return v
    return 'feliz'
def gesto(c,t,base='feliz'):
    e=base; e0=base; t0=-9
    for l in I:
        if l['t']>t+.08: break
        if l['c']==c: e0,e,t0=e,cara_de(l),l['t']-.08
    a=np.array(EX[e],float); u=eo((t-t0)/.2); return tuple(a*u+np.array(EX[e0],float)*(1-u))
import arte as _ar
_LID=[None]; _ar.tono=lambda c:np.array(_LID[0] if _LID[0] is not None else np.minimum(255,g.tono(c)*1.42),float)

# ---------- rondas
RAD=dict(VA=1.3,IT=6.5,CU=5.8,CL=19,UY=3.6,JP=8.5,PE=9,FR=6,RU=34,PT=3.4,NZ=7,ES=6.2,CH=2.2,KR=2.6,IN=14,PK=9,GB=5.4,AU=19,BR=20,ID=22,NL=2.3,AR=16,US=23,CA=24,MX=12.5,DE=4.6,PL=4.6,CN=22)
CAR=dict(IN=.34,US=.40,CA=.34,BR=.42,AU=.46,CL=.17,ID=.24,JP=.26,IT=.30,NZ=.34,GB=.34,CU=.40,RU=.26,MX=.36,AR=.33,CN=.40)
POSC=dict(CL=(-71,-30),IT=(11.6,44),JP=(138.3,36.4),NZ=(171,-43.6),AR=(-65,-35),GB=(-1.6,52.9),ID=(113.5,-0.8),CA=(-107,61.5),AU=(134,-25),US=(-99,40),IN=(79.5,20.5))
def al_de(c,z=1.): return cl(rad(RAD[c])*4.6*z,.14,1.30 if c in('RU','ID','CA') else 1.12)
CK=[]
def pon_cam(t,lo,la,al,pi,he,du=1.1,dr=(0,0,-.02,0,3)):
    if CK and t-CK[-1][0]<.2: CK.pop()
    CK.append((t,lo,la,cl(al,.10,2.95),pi*(1-ss((al-.75)/.6)),he*(1-ss((al-1.2)/.6)),du,dr))
s_=1
for r in CH:
    s_=-s_; c=r['c']; lo,la=r['donde']; k=r['n']
    if c=='VA': pon_cam(r['t0'],10,34,2.0,0,0,.8,(0,0,0,0,0)); pon_cam(r['fb']-.1,12,40,2.5,0,0,1.6,(-4,0,0,0,0)); continue
    if c=='NZ': pon_cam(r['t0'],150,-12,2.1,0,0,.8,(0,0,0,0,0)); pon_cam(r['fb']-.1,172,-30,1.7,0,0,.8,(1,0,0,0,0)); continue
    pon_cam(r['t0'] if k else -1,lo,la,r['a0'],0,0,.80 if k else .01,(0,0,0,0,0))
    ls=[l for l in I if l['r']==k and l['t']>=r['fb']]
    if c=='RU': pon_cam(r['fb']-.05,20,14,1.9,0,0,.7,(0,0,-.01,0,0)); continue
    for j,l in enumerate(ls):
        zz=(1.12,.92,1.28,1.0)[j%4]; pon_cam(l['t']-.08,lo,la,al_de(c,zz),12,(5 if j%2 else -5)*s_,.55 if j==0 else 1.0,(0,0,-.03 if j%2==0 else .02,0,(1.4 if j%2 else -1.4)))
CK.sort(key=lambda k:k[0]); CT=[k[0] for k in CK]
_cam0=cam_t
def cam_t(t):
    """durante la búsqueda: de lejos a cerca sin parar; al principio el país no está en el centro"""
    q=_cam0(t); r=cap_en(t)
    if r['c'] in('NZ','VA'):
        u=cl((t-r['tb'])/(r['fb']-r['tb'])); w=ss((t-r['t0'])/.8)*(1-s5((t-r['fb'])/(1.9 if r['c']=='VA' else 1.0))); q=q.copy(); q[0]+=(-190 if r['c']=='VA' else 60)*s5(u)*w; q[1]+=(-14*math.sin(math.pi*u) if r['c']=='VA' else 6*math.sin(u*9))*w; q[2]+=math.log(1-.45*math.sin(math.pi*u))
        return q
    u=cl((t-r['tb']+.5)/(r['fb']-r['tb']+.5)); 
    if t>=r['fb']+.6: return q
    e=.55*u+.45*u*u; k=1-ss((t-r['fb']+.05)/.55); L0,L1=math.log(r['a0']),math.log(r['a1']); z=(L1-L0)*e
    a=math.exp(L0+z); f=deg(a)*.23*(1-ss((u-.15)/.80)); n=r['n']; dx=(1 if n%2 else -1)*f/max(.35,math.cos(rad(r['donde'][1]))); dy=((n%3)-1)*f*.42
    q=q.copy(); A=ss((t-r['t0'])/.8) if n else 1.
    if t<r['fb']-.05: q[2]+=z*A; q[0]+=dx*A; q[1]=cl(q[1]+dy*A,-80,80); q[3]=q[3]+13*ss((u-.5)/.5); 
    else: q[2]=q[2]*(1-k)+L1*k; q[3]=q[3]+13*k
    return q
for r in CH: suena('halla',r['fb']); suena('aire',r['t0']); [suena('tac' if j<=3 else 'tic',r['fb']-j) for j in range(1,int(r['fb']-r['tb'])+1)]
# ---------- pinceles
def silueta(cx,c,x,y,tam,col=None,borde=(1,1,1),gr=4.,ang=0.):
    """país plano en 2D: bandera (col None) o color liso"""
    b=G[c]['b']; k=math.cos(rad(G[c]['c'][1])) if c!='NO' else .5; w0,h0=(b[2]-b[0])*k,(b[3]-b[1]); q=tam/max(w0,h0,1e-6); mx,my=(b[0]+b[2])/2,(b[1]+b[3])/2; cx.save(); cx.translate(x,y); cx.rotate(ang)
    def tr():
        cx.new_path()
        for R_,cc,r_,ll,ar in G[c]['L'][1 if G[c]['r']>.3 else 0]:
            X=R_[0]; lo=np.degrees(np.arctan2(X[:,1],X[:,0])); la=np.degrees(np.arcsin(np.clip(X[:,2],-1,1))); px=((lo-mx+180)%360-180)*k*q; py=-(la-my)*q
            if abs(px).max()>tam*.8 or abs(py).max()>tam*.8: continue
            cx.move_to(px[0],py[0]); [cx.line_to(a,b_) for a,b_ in zip(px[1:],py[1:])]; cx.close_path()
    cx.set_line_join(ca.LINE_JOIN_ROUND); tr(); cx.set_source_rgb(.05,.04,.10); cx.set_line_width(gr*2.6*Z); cx.stroke_preserve(); cx.set_source_rgb(*borde); cx.set_line_width(gr*1.3*Z); cx.stroke()
    tr()
    if col: cx.set_source_rgb(*col); cx.fill()
    else:
        cx.save(); cx.clip(); f=_fl(c,600); fh,fw=f.shape[:2]; im=ca.ImageSurface.create_for_data(bytearray(np.dstack([f,np.full((fh,fw),255,np.uint8)]).tobytes()),ca.FORMAT_ARGB32,fw,fh); m=max(w0*q/fw,h0*q/fh); cx.scale(m,m); cx.set_source_surface(im,-fw/2,-fh/2); cx.paint(); cx.restore()
    cx.restore()
def caja(cx,x,y,w,h,r=24,a=.94):
    for g_,k in((18,.10),(10,.14),(4,.18)): rr(cx,x-g_*.3*Z,y+6*Z-g_*.3*Z,w+g_*.6*Z,h+g_*.6*Z,(r+2)*Z); cx.set_source_rgba(0,.01,.06,k); cx.fill()
    rr(cx,x,y,w,h,r*Z); cx.set_source(lg(0,y,0,y+h,(0,.13,.19,.42,a),(1,.045,.07,.20,a))); cx.fill_preserve(); cx.set_source(lg(x,0,x+w,0,(0,1,.80,.26),(.5,1,1,1),(1,1,.80,.26))); cx.set_line_width(3.4*Z); cx.stroke()

def marcador_(cx,r,t):
    """FOUND n/27 (y Nueva Zelanda escondida detrás)"""
    n=r['n']+(1 if t>r['fb']+.35 and r['c']!='VA' else 0); w,h=330*Z,132*Z; x,y=W-w-36*Z,34*Z; a=1.; ult=r['fb']+.35 if t>r['fb']+.35 and r['c']!='VA' else -9; pu=1+.22*math.exp(-max(0,t-ult)*5); an=0
    if r['c']=='NZ':
        q=t-r['fb']; k=ss((t-r['tb']-.4)/.5); X,Y=x+w*.5,y+h*.5
        if q<0:
            silueta(cx,'NZ',X-6*Z+2*Z*math.sin(t*1.7),Y+58*Z*k,330*Z,None,(1,1,1),2.5,.5)
            for w_ in (.35,.58,.72,.86):
                T_=r['tb']+(r['fb']-r['tb'])*w_
                if T_<t<T_+.55:
                    b_=math.sin((t-T_)/.55*math.pi)
                    for sx_ in(-1,1): cx.save(); cx.translate(X+(sx_*24-88)*Z,Y+94*Z); cx.scale(1,max(.05,b_)); cx.arc(0,0,15*Z,0,7); cx.set_source_rgb(1,1,1); cx.fill_preserve(); cx.set_source_rgb(.1,.05,.05); cx.set_line_width(3*Z); cx.stroke(); cx.arc(-3*Z,0,6*Z,0,7); cx.fill(); cx.restore()
        else: an=.55*(1-math.exp(-q*5)*math.cos(q*12))
    cx.save(); cx.translate(x+w,y); cx.rotate(-an*.45); cx.translate(-w,0); caja(cx,0,0,w,h); s='FOUND'; traza(cx,s,w/2-ancho(s,30*Z,tr=1.5*Z)/2,40*Z,30*Z,tr=1.5*Z); cx.set_source_rgb(1,1,1); cx.fill(); cx.save(); cx.translate(112*Z,88*Z); cx.scale(pu,pu); s=str(n); traza(cx,s,-ancho(s,74*Z)/2,26*Z,74*Z); cx.set_source_rgb(1,.80,.26); cx.fill(); cx.restore(); traza(cx,f'/{len(CH)}',172*Z,113*Z,50*Z); cx.set_source_rgba(1,1,1,.85); cx.fill(); cx.restore()
def tarjeta(cx,r,t):
    u=t-(r['t0']+.18 if r['n'] else -1); z=back(u/.30)*(1-ss((t-r['fb'])/.15)) if u>0 else 0
    if z<=.03: return
    c=r['c']; w,h=310*Z,300*Z; cx.save(); cx.translate(36*Z,34*Z); cx.scale(z,z); caja(cx,0,0,w,h); s='FIND'; traza(cx,s,w/2-ancho(s,38*Z,tr=2*Z)/2,48*Z,38*Z,tr=2*Z); cx.set_source_rgb(1,.80,.26); cx.fill()
    if c=='VA': bola_cara(cx,'VA',w/2,148*Z,68*Z,t,tuple(EX['listo']))
    else: silueta(cx,c,w/2,150*Z,176*Z,None,(1,1,1),3.,.05*math.sin(t*2))
    s=NOM[c]; q=min(40,(w/Z-26)/ancho(s,1.))*Z; traza(cx,s,w/2-ancho(s,q)/2,280*Z,q); cx.set_source_rgb(1,1,1); cx.fill(); cx.restore()
def reloj(cx,r,t):
    a,b=r['tb'],r['fb']
    if not a-.2<t<b: return
    q=b-t; k=back((t-a+.2)/.3); X,Y=W/2,H-108*Z; R=72*Z*k; p=cl(q/(b-a)); hot=q<3.02; n=math.ceil(min(q,b-a)-1e-6); fr=n-q; R*=1+(.16 if hot else .05)*math.exp(-max(0,fr)*7)
    cx.arc(X,Y+5*Z,R+13*Z,0,7); cx.set_source_rgba(0,0,.05,.35); cx.fill(); cx.arc(X,Y,R+8*Z,0,7); cx.set_source_rgb(.06,.09,.24); cx.fill(); cx.set_line_width(13*Z); cx.arc(X,Y,R-2*Z,0,7); cx.set_source_rgba(1,1,1,.16); cx.stroke(); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.arc(X,Y,R-2*Z,-math.pi/2,-math.pi/2+2*math.pi*p); cx.set_source_rgb(*((1,.27,.22) if hot else (1,.80,.26))); cx.stroke(); s=str(max(1,n)); tm=74*Z*k*(1+(.25 if hot else .0)*math.exp(-max(0,fr)*7)); traza(cx,s,X-ancho(s,tm)/2,Y+tm*.36,tm); cx.set_source_rgb(*((1,.45,.38) if hot else (1,1,1))); cx.fill()
def ojos_t(r,t):
    a,b=r['tb'],r['fb']; o=0
    for w_,d in ((.34,.30),(.50,.38),(.63,.42),(.75,.5),(.86,.5),(.945,.55)):
        T=a+(b-a)*w_
        if T<t<T+d: o=max(o,min(1,math.sin((t-T)/d*math.pi)*1.6))
    return o
FACES=[k for k in G if G[k]['r']>1.2 and k!='AQ']
def dist(a,b): return deg(math.acos(cl(float(v3(*a)@v3(*b)),-1,1)))
def trazo(cx,cam,c,Rm,h,a,col=(.08,.04,.05),gr=2.2):
    """contorno del escondido"""
    if a<=.01: return
    cx.save(); cx.set_line_join(ca.LINE_JOIN_ROUND)
    for R_,cc,r_,ll,ar in G[c]['L'][lod(cam)]:
        X=R_[0]@Rm.T; p,v=cam.pr(X*(1+h))
        if v.mean()<.98 or np.ptp(p,0).max()<3: continue
        cx.move_to(*p[0]); [cx.line_to(*q) for q in p[1:]]; cx.close_path()
    cx.set_source_rgba(*col,.22*a); cx.set_line_width(gr*3.4*Z); cx.stroke_preserve(); cx.set_source_rgba(*col,.85*a); cx.set_line_width(gr*Z); cx.stroke(); cx.restore()
def cuadro(t):
    r=cap_en(t); c=r['c']; hh_=r['h']; q=cam_t(t); T=r['fb']; v=t-T; x=v; sh=12*(1-x/.35)**2 if 0<x<.35 else 0
    cam=Cam(q[0],q[1],math.exp(q[2]),q[3],q[4],sh*math.sin(t*83),sh*math.cos(t*71)); al=cam.al; E.ex=0; E.hm=4900.; E.sol=sol_t(q); E.rot=t*.0006; E.noche=0
    F=espacio(cam,t); globo(F,cam,0); l,uu=habla(t); fuera_=c in('NZ','VA'); u=cl((t-r['tb'])/(T-r['tb'])); fin_=1-ss((t-r['t1']+.12)/.2); hf=.0004
    # hueco en su casa
    if c!='VA' and t>r['t0']+.35:
        MODO[c]=('hueco',); pais(F,cam,c,dict(h=.0003,onda=9.,esc=1.,alfa=.86*ss((t-r['t0']-.35)/.25)*(fin_ if v>0 else 1),borde=1.)); MODO.pop(c)
    Rm=rota(CEN[c],r['donde'],r['g']) if not fuera_ else None
    if not fuera_:
        pais(F,cam,hh_,dict(h=hf,onda=9.,esc=1.,borde=1.))
    fronteras(F,cam,.55,())
    S,cx=lienzo(); S2,c2=lienzo()
    # caras de los demás países (también miran, también despistan)
    n=0
    for k in sorted(FACES,key=lambda k:-G[k]['r']):
        rp=rad(G[k]['r'])*CAR.get(k,.42)*1.25*cam.px
        if rp<15*Z or n>16: 
            if n>16: break
            continue
        if k==c: continue
        o=POSC.get(k) or tuple(G[k]['c']); P_,vv=cam.p1(v3(*o))
        if not vv or not(-40*Z<P_[0]<W+40*Z and -40*Z<P_[1]<H+40*Z) or (float(v3(*o)@cam.P)-1)/cam.al<.35: continue
        if not fuera_ and dist(o,r['donde'])<RAD[c]*.62+math.degrees(min(rp,95*Z)/cam.px)*1.25: continue
        if c=='NZ' and P_[0]>W-420*Z and P_[1]<230*Z: continue
        rp=min(rp,95*Z); base=('feliz','listo','duda','feliz','meh')[sum(map(ord,k))%5]; cara(cx,cam,k,tuple(EX[base]) if v<0 or v>1.2 else tuple(EX['sorpresa']),mira(k,t),0,.5,parp(k,t),dict(rpx=rp,pcara=o),1.,1+.03*math.sin(t*2.2+ord(k[0])),1.,0.); n+=1
    PZ=[]
    if not fuera_:
        if v<.5:
            s0=dict(h=hf*1.6,onda=9.,esc=1.,piel=hh_,Rm=Rm,alfa=1. if v<0 else 1.); pais(F,cam,c,s0)
            a_=ss((u-.10)/.85); a_=.05+.95*a_**1.5
            tem=(.70<u<.73) or (.90<u<.93)
            if tem: Rm=rota(CEN[c],(r['donde'][0]+.006*deg(al)*math.sin(t*55),r['donde'][1]),r['g'])
            trazo(cx,cam,c,Rm,hf*1.6,a_*(1-ss(v/.3)),gr=1.4+1.6*a_)
            oj=ojos_t(r,t)
            if oj>.02 and v<0:
                _LID[0]=None; hb=l and l['c']==c; b_=boca_(l,uu) if hb else (0,.5); cara(cx,cam,c,tuple(EX['duda']),mira(c,t),*b_,max(0,1-oj),dict(h=hf*1.6,Rm=Rm,rpx=cl(rad(RAD[c])*CAR.get(c,.42)*cam.px*.62,13*Z,95*Z),pcara=POSC.get(c,CEN[c])),cl(oj*3))
        if v>=0 and fin_>.01:
            hb=l and l['c']==c; b_=boca_(l,uu) if hb else (0,.5); s1=dict(h=al*(.010+.05*max(0,math.sin(cl(v/.45)*math.pi))+.012*b_[0]),onda=.001+rad(RAD[c]*2.6)*ss(v/.40)*1.3 if v<.45 else 9.,ori=CEN[c],esc=(1+.10*math.exp(-v*5)*math.cos(v*20))*(1+.012*b_[0]),alfa=fin_,halo=(90,205,255,.9*math.exp(-v*1.3)+.28),Rm=Rm,canto=1); som_pais(cam,c,s1,.5*fin_); echa_sombra(F,3.); pais(F,cam,c,s1)
            if v>.28: st={k_:s1[k_] for k_ in('h','Rm','esc')}; st['rpx']=cl(rad(RAD[c])*CAR.get(c,.42)*cam.px,24*Z,160*Z); st['pcara']=POSC.get(c,CEN[c]); cara(c2,cam,c,gesto(c,t,'sorpresa' if v<1.6 else 'feliz'),mira(c,t),b_[0],b_[1],parp(c,t),st,fin_,1+.03*math.sin(t*2.2)+.10*b_[0],max(.02,mue(v-.28,2.6,6) if v<2 else 1.),0.,(b_[0]*.6,b_[0]*.6))
            if v<1.4: P_,_=cam.p1(v3(*r['donde'])); onda3(cx,cam,v3(*r['donde']),v/.9,min(70,RAD[c]*2.4)); chispas(c2,*P_,v/.7,46,5,((1,1,1),(1,.9,.5),(1,.75,.2)),520)
    # el Vaticano, visto UNA vez (ronda de Indonesia en Rusia)
    if r['n']==VAR and r['tb']+4.2<t<r['tb']+6.6:
        z_=t-r['tb']-4.2; P_,vv=cam.p1(v3(*VAP)); z=ss(z_/.3)*(1-ss((z_-2.05)/.3)); R=19*Z
        if vv and z>.02: cx.save(); cx.rectangle(P_[0]-60*Z,P_[1]-90*Z,120*Z,90*Z); cx.clip(); bola_cara(cx,'VA',P_[0],P_[1]+R-R*2.*z,R,t,tuple(EX['listo'])); cx.restore()
    mezcla(F,S); F[:]=cv2.add(F,cv2.convertScaleAbs(rayos(t),alpha=.35+.5*ss((al-.6)/.8))) if al>.25 else F; brillo_(F)
    marcador_(c2,r,t); tarjeta(c2,r,t); reloj(c2,r,t)
    if c=='NZ' and v>0:
        z=mue(v,1.9,5)*fin_; w_=ss(v/.6); X=(W-222*Z)*(1-w_)+W*.5*w_; Y=170*Z*(1-w_)+H*.50*w_; sz=(330+330*w_)*Z*z
        if sz>9: c2.save(); c2.translate(X,Y); c2.scale(sz,sz); c2.arc(0,0,.75,0,7); c2.set_source(rg(0,0,0,.75,(0,.55,.9,1,.75),(.5,.3,.7,1,.35),(1,.2,.5,1,0))); c2.fill(); c2.restore(); silueta(c2,'NZ',X,Y,sz,None,(1,1,1),5,.03*math.sin(t*3)); b_=boca_(l,uu) if l and l['c']=='NZ' else (0,.5); ojos2d(c2,'NZ',X-sz*.13,Y+sz*.20,sz*.17,t,gesto('NZ',t,'feliz'),b_)
    if l and l['c']!='N' and not(c=='VA' and v<0) and not(l['c']==c and (v>0 or c not in('VA',))): invitado(c2,l,uu,t,[],cam)
    mezcla(F,S2); F=cv2.multiply(F,VIG,scale=1/255)
    if r['n']==0: texto(F,t+.2,'HIDE AND SEEK',W/2/Z,130,150,'oro',2.6,-.02); texto(F,t-.15,'27 COUNTRIES · 10 SECONDS EACH',W/2/Z,250,66,'blanco',2.2)
    if c=='VA':
        j=next(l for l in I if l['r']==r['n'] and l['j']==4); m=next(l for l in I if l['r']==r['n'] and l['j']==5); w_=t-T; texto(F,w_-.1,'26 / 27',W/2/Z,300,230,'oro',j['t']-T-.1,-.03); texto(F,w_-1.0,'THE VATICAN WINS',W/2/Z,480,100,'blanco',j['t']-T-1.0); texto(F,t-m['t'],'YOU SAW HIM ONCE',W/2/Z,300,112,'blanco',None); texto(F,t-m['t']-2.3,'WHICH MINUTE?',W/2/Z,460,170,'oro',None,-.02)
    elif v>0: s=NOM[c]+'!'; texto(F,v-.03,s,W/2/Z,140,min(140,900/ancho(s,1.)),'oro',1.6,-.03)
    return F
VAR=14; VAP=(118,47)
def ojos2d(cx,c,x,y,R,t,ex,b):
    class Q_: pass
    Q_.P=v3(*G[c]['c'])*50; X=v3(*(POS.get(c) or G[c]['c'])); e=np.array([-X[1],X[0],0]); e/=np.linalg.norm(e); n=np.cross(X,e); Q_.pr=staticmethod(lambda Y:(np.stack([x+(np.asarray(Y)@e)*1000,y-(np.asarray(Y)@n)*1000],-1),None)); cara(cx,Q_,c,ex,mira(c,t),b[0],b[1],parp(c,t),dict(rpx=R),1.,1+.03*math.sin(t*2.3)+.08*b[0],1.,0.)
if __name__=='__main__':
    if sys.argv[1]=='f':
        import time; os.makedirs('/dev/shm/hi',exist_ok=True)
        for a in sys.argv[2:]: z=time.time(); cv2.imwrite(f'/dev/shm/hi/{float(a):07.2f}.jpg',cuadro(float(a)),[1,90]); print(a,round(time.time()-z,1),flush=True)
    elif sys.argv[1]=='ev': json.dump(dict(EV=EV,CK=[k[0] for k in CK],FIN=FIN),open('ev.json','w')); print({k:len(v) for k,v in EV.items()},len(CK))
    else:
        import subprocess; a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf',os.environ.get('CRF','19'),'-maxrate','4900k','-bufsize','9800k','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(cuadro(i/60).tobytes()); (i%30==0) and print(i,flush=True)
        p.stdin.close(); p.wait()
