# LOS PAÍSES JUEGAN AL ESCONDITE: globo de satélite sin banderas; los países se camuflan con terreno
import g
from arte import *
import bisect
TL=json.load(open('tl.json')); I=TL['I']; CH=TL['CH']; FIN=TL['FIN']; VO=json.load(open('vo_es.json')); IT=[l['t'] for l in I]
NOM=dict(IT='ITALIA',NZ='NUEVA ZELANDA',CU='CUBA',ID='INDONESIA',CL='CHILE',US='ESTADOS UNIDOS',UY='URUGUAY',JP='JAPÓN',PH='FILIPINAS',PE='PERÚ',NO='NORUEGA',RU='RUSIA',EG='EGIPTO',IS='ISLANDIA',CA='CANADÁ',PT='PORTUGAL',KZ='KAZAJISTÁN',AU='AUSTRALIA',ES='ESPAÑA',VA='EL VATICANO',CN='CHINA',FR='FRANCIA',MG='MADAGASCAR',GR='GRECIA',IE='IRLANDA',CH='SUIZA',KR='COREA DEL SUR',GH='GHANA',KH='CAMBOYA',LK='SRI LANKA')
CEN={c:tuple(g.G[c]['c']) for c in g.G}; CEN.update(CL=(-71,-37),NO=(15,64.5),US=(-99,40),CA=(-98,60),RU=(96,62),EG=(29.5,26.5),ID=(117.5,-2.2),JP=(137.8,37.4),IT=(12.5,42.8),CU=(-79.5,21.8),CN=(103,35.5),AU=(134,-25.5),NZ=(172.5,-41.3),PH=(122,12.5),GR=(22.5,39.2),IS=(-18.6,65),KZ=(67,48),VA=(12.45,41.9))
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
    b=boca_(l,u); p,vi=cam.p1(v3(*G[c]['c'])); dentro=vi and c!='VA' and 190*Z<p[0]<W-190*Z and 330*Z<p[1]<H-90*Z and cam.al<1.9 and not(p[0]<720*Z and p[1]<430*Z)
    if c in vistos and vi and G[c]['r']*.0175*cam.px>900*Z: return
    if dentro: R=(104 if cam.al<1.2 else 92)*Z*z; X,Y=p[0],p[1]-R-34*Z; linea(cx,[(p[0],p[1]),(X,Y+R*.9)],9*Z,(.08,.05,.10,z)); linea(cx,[(p[0],p[1]),(X,Y+R*.9)],4*Z,(1,1,1,z)); cx.arc(p[0],p[1],8*Z,0,7); cx.set_source_rgba(1,.84,.25,z); cx.fill_preserve(); cx.set_source_rgba(.1,.06,.05,z); cx.set_line_width(3*Z); cx.stroke()
    else: R=150*Z*z; X,Y=1610*Z,800*Z+(1-z)*160*Z
    bola_cara(cx,c,X,Y-8*Z*abs(math.sin(t*7))*b[0],R,t,tuple(EX[cara_de(l)]),b[0],b[1])
    if dentro: return
    s=NOM.get(c,c); tam=40*Z; w=ancho(s,tam)+44*Z; rr(cx,1610*Z-w/2,968*Z,w,56*Z,18*Z); cx.set_source_rgba(.05,.08,.22,.92*z); cx.fill_preserve(); cx.set_source_rgba(1,.80,.26,z); cx.set_line_width(3*Z); cx.stroke(); traza(cx,s,1610*Z-w/2+22*Z,1010*Z,tam); cx.set_source_rgba(1,1,1,z); cx.fill()
TONO={}
TONO={l['id']:l['to'] for l in I}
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
POSC={}
# ---------- BUY EACH OTHER: los países negocian con su propia forma y su boca
import arte as _ar
_ar.tono=lambda c:np.array(np.minimum(255,g.tono(c)*1.42),float)
ICO,PRE=TL['ICO'],TL['PRE']
MO=dict(happy='feliz',smug='listo',shock='sorpresa',proud='listo',angry='enfado',furious='enfado',cry='triste',sad='triste',calm='meh',laugh='alucina',scared='miedo',normal='duda')
def cara_de(l): return MO.get(TONO.get(l['id'],''),'feliz')
CEN.update(IN=(79.5,22.5),PK=(69.5,30),GB=(-2.6,54.4),AR=(-65,-37),BR=(-53,-11),MX=(-102,24),DE=(10.3,51.1),DK=(9.6,56),GL=(-41,73.5),VA=(12.45,41.9),PA=(-80.1,8.5),MC=(7.42,43.74),TV=(179.2,-8.5),QA=(51.2,25.3),LU=(6.1,49.7),AT=(14.2,47.6),GH=(-1.2,7.9),NG=(8,9.6),SN=(-14.5,14.5),PH=(122,12.5),ID=(117,-2.5),CN=(103,35.5),CA=(-100,60),AU=(134,-25),NZ=(172,-42),IS=(-18.8,65),ES=(-3.7,40.2),PT=(-8,39.6),CH=(8.2,46.8),IT=(12.5,42.8),FR=(2.5,46.6),GR=(22.5,39.3),EG=(29.5,26.5),JP=(138,37),UY=(-56,-32.8),US=(-99,40),RU=(100,62))
POSC.update(IT=(11.6,44),JP=(138.3,36.4),NZ=(171,-43.6),AR=(-65,-35),GB=(-1.6,52.9),DK=(9.2,55.9),ID=(113.5,-0.8),CA=(-107,59),AU=(134,-25),US=(-99,40),PH=(121.4,16.9),IN=(79.5,20.5),RU=(100,62),SN=(-14.6,14.6),PA=(-80.3,8.4))
RAD=dict(VA=1.3,MC=1.3,TV=1.3,QA=1.4,LU=1.,IT=6.5,JP=8.5,FR=6,RU=34,IS=3.8,PT=3.4,EG=6.5,GR=5,NZ=7,ES=6.2,CH=2.2,IN=14,PK=9,GB=5.4,AU=19,BR=20,ID=22,AR=16,US=23,CA=24,MX=12.5,DE=4.6,DK=2.6,CN=22,AT=2.8,PA=2.8,PH=8.5,UY=3.6,NG=6,GH=3.6,SN=3.2)
CAR=dict(IN=.34,US=.38,CA=.34,BR=.42,AU=.46,ID=.24,JP=.26,IT=.30,NZ=.34,GB=.34,RU=.26,MX=.36,AR=.33,CN=.40,GR=.40,DK=.55,PH=.30,PA=.42,SN=.42,GH=.40,NG=.42,AT=.40)
PIN={'m05':{'VA':(12.45,41.9)},'m19':{'VA':(12.45,41.9)},'m13':{'MC':(7.42,43.74),'QA':(2.0,43.2),'LU':(6.1,49.7)},'m22':{'TV':(179.2,-8.5)}}
OV={'m02':{'US':(-152,65.2),'RU':(148,65)}}
BA=dict(m01=(-98,49,1.62),m02=(-179,60,1.12),m03=(-101,31.5,1.02),m04=(-80.1,8.3,.27),m05=(11.8,46.4,.55),m06=(.6,50.0,.56),m07=(30,26.8,.58),m08=(16.5,45.2,.60),m09=(126,15,1.62),m10=(75,25.5,.88),m11=(-58,-23.5,1.62),m12=(152,-32.5,1.32),m13=(5.6,47.0,.37),m14=(-28,67,.74),m15=(8.0,47.0,.50),m16=(-3.2,11.5,.62),m17=(13.8,47.6,.30),m18=(-5.2,40.2,.46),m19=(11.8,46.4,.55),m20=(-97,40,1.95),m22=(179.0,-9.2,.42))
SOLO=dict(ID=(114,-3,1.05),PH=(122,12.8,.62),NZ=(172,-42,.60),DK=(9.8,56,.30),US=(-98,39,1.45),CN=(103,35,1.45),PA=(-80.1,8.3,.27),AU=(134,-26,1.35),AT=(13.8,47.6,.30),IN=(79.5,22,1.0),BR=(-53,-12,1.35),AR=(-64,-37,1.05),FR=(2.5,46.6,.42),GB=(-2,53.6,.42),DE=(10.3,51,.36),JP=(138,37.2,.50),TV=(179.0,-9.2,.42),UY=(-56,-33,.4))
PARES={'m01':('US','CA'),'m02':('RU','US'),'m03':('US','MX'),'m04':('CN','PA'),'m05':('DE','VA'),'m06':('GB','FR'),'m07':('EG','GB'),'m08':('GR','DE'),'m09':('JP','ID'),'m10':('IN','PK'),'m11':('BR','AR'),'m12':('AU','NZ'),'m14':('IS','GL'),'m15':('FR','CH'),'m16':('NG','GH'),'m18':('ES','PT'),'m20':('US','MX')}
CK=[]
def pon_cam(t,lo,la,al,pi,he,du=1.1,dr=(0,0,-.02,0,3)):
    if CK and t-CK[-1][0]<.2: CK.pop()
    CK.append((t,lo,la,cl(al,.10,2.95),pi*(1-ss((al-.75)/.6)),he*(1-ss((al-1.2)/.6)),du,dr))
def dentro(m,c):
    if m in('m09','m12'): return False
    if c in PIN.get(m,{}): return True
    if m not in BA: return False
    lo,la,al=BA[m]; p=OV.get(m,{}).get(c) or POSC.get(c,CEN[c]); dx=((p[0]-lo+180)%360-180)*math.cos(rad(la)); dy=p[1]-la; return abs(dx)<31*al and abs(dy)<17.5*al and al<4.6*rad(RAD[c])*5
s_=1
for k,r in enumerate(CH):
    s_=-s_; m=r['m']; ls=[l for l in I if l['r']==k]
    if m=='m00': pon_cam(-1,-95,28,2.35,0,0,.01,(14.5,0,-.012,0,0)); continue
    if m=='m21': pon_cam(r['t0']-.2,79.5,18,1.55,0,0,1.2,(0,0,-.03,0,0))
    else: lo,la,al=BA[m]; pon_cam(r['t0']-.25,lo,la,al*1.10,12 if al<1 else 0,5*s_,1.25,(0,0,-.022,0,-1.2*s_))
    ult_=None if m=='m21' else 'base'; j=0
    for l in ls:
        if l['c'] in('N','JD'): continue
        j+=1; x=dentro(m,l['c']); des=('base' if x else l['c'])
        if des!=ult_:
            lo,la,al=BA[m] if x else SOLO[l['c']]; pon_cam(l['t']-.28,lo,la,al*(1.0 if x else 1.02),12 if al<1 else 0,4*s_,.85,(0,0,-.022,0,1.2*s_)); ult_=des; s_=-s_
        elif l['t']-CK[-1][0]>3.0:
            K_=CK[-1]; d=l['t']-K_[0]
            if x and l['c'] not in PIN.get(m,{}): p=OV.get(m,{}).get(l['c']) or POSC.get(l['c'],CEN[l['c']]); b=BA[m]; q=.30; pon_cam(l['t']-.1,b[0]+((p[0]-b[0]+180)%360-180)*q,b[1]+(p[1]-b[1])*q,b[2]*(.86 if j%2 else 1.02),K_[4] or (10 if b[2]<.9 else 0),-K_[5],1.0,(0,0,-.018,0,-K_[7][4]))
            else: pon_cam(l['t']-.1,K_[1],K_[2],K_[3]*(.92 if j%2 else 1.08),K_[4],-K_[5],1.0,(0,0,-.015,0,-K_[7][4]))
CK.sort(key=lambda k:k[0]); CT=[k[0] for k in CK]
for r in CH:
    if r.get('tf'): suena('mazo',r['tf']); 
    if r['cart']: suena('titulo',r['t0']+.35)
for z in PRE: suena('caja',z['t'])
for z in ICO: suena('ico',z['t'])
IM={}
def ico(n):
    if n not in IM:
        a=cv2.imread(f'ico/{n}.png',-1).astype(np.float32); a[...,:3]*=a[...,3:]/255; a=np.ascontiguousarray(a.clip(0,255).astype(np.uint8)); IM[n]=(ca.ImageSurface.create_for_data(memoryview(a).cast('B'),ca.FORMAT_ARGB32,a.shape[1],a.shape[0],a.shape[1]*4),a)
    return IM[n][0]
_si={}
def sitio(z,m,pin,ov):
    k=(z['n'],z['t'])
    if k not in _si:
        q=cam_t(min(z['t']+1.2,z['f'])); c=Cam(q[0],q[1],math.exp(q[2]),q[3],q[4]); L=[]
        for l in I:
            if l['r']==z['r'] and l['c'] not in('N','JD'): p=pin.get(l['c']) or ov.get(l['c']) or POSC.get(l['c'],CEN[l['c']]); a,v=c.p1(v3(*p)); L.append(np.array(a)) if v else None
        B=[np.array(x)*Z for x in((1570,390),(350,390),(1570,760),(350,760),(960,300))]; _si[k]=max(B[:4],key=lambda b:min([float(np.linalg.norm(b-a)) for a in L]+[9e3])+(60*Z if b[0]>W/2 else 0))
    return _si[k]
def pinta_ico(cx,n,x,y,s,a=0.,al=1.):
    if s<4: return
    S=ico(n); w=S.get_width(); cx.save(); cx.translate(x,y); cx.rotate(a); cx.scale(s/w,s/w)
    for dx,dy,k in((8,14,.28),): cx.set_source_rgba(0,0,.05,k*al); cx.mask_surface(S,-w/2+dx,-w/2+dy)
    cx.set_source_surface(S,-w/2,-w/2); cx.get_source().set_filter(ca.FILTER_BEST); cx.paint_with_alpha(al); cx.restore()
def caja(cx,x,y,w,h,r=24,a=.94):
    for g_,k in((18,.10),(10,.14),(4,.18)): rr(cx,x-g_*.3*Z,y+6*Z-g_*.3*Z,w+g_*.6*Z,h+g_*.6*Z,(r+2)*Z); cx.set_source_rgba(0,.01,.06,k); cx.fill()
    rr(cx,x,y,w,h,r*Z); cx.set_source(lg(0,y,0,y+h,(0,.13,.19,.42,a),(1,.045,.07,.20,a))); cx.fill_preserve(); cx.set_source(lg(x,0,x+w,0,(0,1,.80,.26),(.5,1,1,1),(1,1,.80,.26))); cx.set_line_width(3.4*Z); cx.stroke()
def tag(cx,x,y,s,tx,a=0.,al=1.,col=((1,.86,.36),(.96,.62,.14))):
    """etiqueta de precio colgada de (x,y)"""
    s*=Z; f=s*.40; w=ancho(tx,f)+s*.5; h=s*.62; cx.save(); cx.translate(x,y); cx.rotate(a); cx.push_group(); cx.move_to(0,0); cx.line_to(0,s*.30); cx.set_line_width(s*.05); cx.set_source_rgb(1,1,1); cx.stroke(); y0=s*.24
    def p(o=0): cx.move_to(-w/2,y0+h*.35+o); cx.line_to(-w/2+h*.35,y0+o); cx.line_to(w/2-h*.35,y0+o); cx.line_to(w/2,y0+h*.35+o); cx.line_to(w/2,y0+h+o); cx.line_to(-w/2,y0+h+o); cx.close_path()
    p(s*.07); cx.set_source_rgba(0,0,.05,.4); cx.fill(); p(); cx.set_source(lg(0,y0,0,y0+h,(0,*col[0]),(1,*col[1]))); cx.fill_preserve(); cx.set_source_rgb(.24,.10,.05); cx.set_line_width(s*.045); cx.stroke(); cx.arc(0,y0+h*.14,s*.045,0,7); cx.set_source_rgb(.24,.10,.05); cx.fill(); traza(cx,tx,-ancho(tx,f)/2,y0+h*.80,f); cx.set_source_rgb(.36,.08,.05); cx.fill(); cx.pop_group_to_source(); cx.paint_with_alpha(al); cx.restore()
def sello(cx,u,s,x,y,tm,col,a=-.06,d=1.7):
    if u<0 or u>d: return
    z=(2.4-1.4*eo(u/.16)); al=cl(u/.06)*(1-ss((u-d+.2)/.2)); tm=min(tm,1240/ancho(s,1.)); w=ancho(s,tm*Z)+72*Z; h=tm*1.46*Z; cx.save(); cx.translate(x*Z,y*Z); cx.rotate(a); cx.scale(z,z); cx.push_group(); rr(cx,-w/2+7*Z,-h/2+11*Z,w,h,18*Z); cx.set_source_rgba(0,0,.05,.4); cx.fill(); rr(cx,-w/2,-h/2,w,h,18*Z); cx.set_source_rgb(1,.98,.92); cx.fill_preserve(); cx.set_source_rgb(*col); cx.set_line_width(11*Z); cx.stroke(); rr(cx,-w/2+15*Z,-h/2+15*Z,w-30*Z,h-30*Z,10*Z); cx.set_line_width(4*Z); cx.stroke(); traza(cx,s,-ancho(s,tm*Z)/2,tm*.36*Z,tm*Z); cx.set_source_rgb(*col); cx.fill(); cx.pop_group_to_source(); cx.paint_with_alpha(al); cx.restore()
def mazo(cx,x,y,s,a,al=1.):
    ink=(.16,.07,.04); cx.save(); cx.translate(x,y); cx.rotate(a); cx.scale(s*Z/100,s*Z/100); cx.push_group(); rr(cx,-150,-9,118,18,8); cx.set_source(lg(0,-9,0,9,(0,.80,.50,.26),(1,.52,.28,.12))); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(6); cx.stroke()
    rr(cx,-36,-52,58,104,12); cx.set_source(lg(-36,0,22,0,(0,.86,.55,.30),(.5,.70,.40,.18),(1,.46,.24,.10))); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.stroke()
    for q in(-52,36): rr(cx,-41,q,68,16,6); cx.set_source_rgb(.96,.76,.30); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.stroke()
    cx.pop_group_to_source(); cx.paint_with_alpha(al); cx.restore()
ETI=[('US','$99'),('CA','$49'),('MX','$25'),('BR','2 FOR 1'),('AR','$ASK'),('CU','$9'),('PE','$30'),('CO','$19'),('CL','LONG'),('GB','$75'),('FR','$80'),('ES','SALE'),('IT','$60'),('DE','$90'),('SE','$70'),('PL','$22'),('TR','$35'),('EG','OLD'),('NG','$18'),('ZA','$27'),('DZ','$20'),('ET','$12'),('KE','$15'),('SA','$88'),('IR','$33'),('KZ','BIG'),('IN','$45'),('CN','$95'),('RU','XXL'),('JP','$85'),('ID','17,000!'),('AU','$65'),('MN','$8'),('TH','$24')]
ETP={c:tuple(CEN.get(c) or G[c]['c']) for c,_ in ETI}
def cuadro(t):
    r=cap_en(t); kr=CH.index(r); m=r['m']; q=cam_t(t); sh=0
    for z in CH: x=t-z.get('tf',1e9)-.10; sh+=11*(1-x/.35)**2 if 0<x<.35 else 0
    cam=Cam(q[0],q[1],math.exp(q[2]),q[3],q[4],sh*math.sin(t*83),sh*math.cos(t*71)); al=cam.al; k=cl((math.log(al)-math.log(.004))/(math.log(.4)-math.log(.004))); E.ex=(1.6+6*k*k)*(1-ss((al-.5)/.42))/6371000; E.ex=0 if E.ex*6371000<.05 else E.ex; E.hm=4900.; E.sol=sol_t(q); E.rot=t*.0006; E.noche=0
    F=espacio(cam,t); globo(F,cam,.30*ss((al-.5)/.7)); l,uu=habla(t); l_ok=l is not None; fronteras(F,cam,.50); col={}; pin=PIN.get(m,{}); ov=OV.get(m,{})
    for j_ in(kr-1,kr):
        if j_<0: continue
        for z in I:
            if z['r']!=j_ or z['c'] in('N','JD') or z['c'] in PIN.get(CH[j_]['m'],{}): continue
            R_=CH[j_]; ini=R_['t0']+.05 if R_['m']!='m21' else z['t']-.3; col[z['c']]=max(col.get(z['c'],0),ss((t-ini)/.35)*(1-ss((t-R_['t1']-.0)/.35)))
    if m=='m14': col['GL']=max(col.get('GL',0),ss((t-r['t0'])/.35)*(1-ss((t-r['t1'])/.35)))
    if m=='m17': pass
    PZ=[]; caras=[]; pr=PARES.get(m,())
    for p,a in col.items():
        if a<=.01: continue
        o=CEN[p]; s=dict(h=al*.009,onda=9.,esc=1.,alfa=a,u=9.,canto=1); hab=l_ok and l['c']==p; b=boca_(l,uu) if hab else (0,.5)
        if p=='US': s['sin']=50.5 if m!='m02' else 0; s.pop('sin') if not s['sin'] else None
        if hab: s['h']+=al*(.010+.012*b[0]); s['esc']*=1+.012*b[0]; s['halo']=(120,225,255,.45)
        x=t-r.get('tf',1e9)
        if 0<x<1.2 and p in pr: s['halo']=(90,215,255,.9*math.exp(-x*1.8)); s['h']+=al*.03*math.exp(-x*3)*abs(math.sin(x*9))
        X=v3(*(ov.get(p) or o))
        if float(X@cam.P)/cam.d<(1/cam.d)-.15-rad(RAD.get(p,8)): continue
        PZ.append((p,s)); caras.append((p,s,b)) if rad(RAD.get(p,8))*cam.px>30*Z and p!='GL' else None
    PZ.sort(key=lambda a:-RAD.get(a[0],8))
    for p,s in PZ: som_pais(cam,p,s,.5*s['alfa'])
    if PZ: echa_sombra(F,3.)
    for p,s in PZ: pais(F,cam,p,s)
    S,cx=lienzo(); S2,c2=lienzo()
    # flecha del comprador al vendedor en cuanto se anuncia el trato
    n1=next((z for z in I if z['r']==kr and z['c']=='N'),None)
    if pr and n1 and m not in('m04','m17'):
        A,B=(ov.get(pr[0]) or CEN[pr[0]]),(ov.get(pr[1]) or CEN[pr[1]]) if pr[1]!='VA' else (12.45,41.9); u=(t-n1['t']-.55)/.75; sal=ss((t-n1['t']-n1['d']+.25)/.45)
        if 0<u and sal<1:
            A_,B_=v3(*A),v3(*B); L_=math.acos(cl(float(A_@B_),-1,1)); flecha(cx,cam,slerp(A_,B_,.12),slerp(A_,B_,.88),eo(u),t,((1,.86,.36),(1,.72,.18),(1,.86,.36)),alto=.16*L_+.01,an=min(.030,L_*.10)*min(1,al*1.4+.2),sal=sal)
    caras.sort(key=lambda a:RAD[a[0]])
    for p,s,b in caras[::-1]:
        ex=gesto(p,t,'feliz'); oy=[z for z in I if z['c']==p and z['r']==kr and z['t']<=t+.1]
        if not oy: ex=tuple(EX['feliz'])
        st={k_:s[k_] for k_ in('h','Rm','esc') if k_ in s}; rp=cl(rad(RAD[p])*CAR.get(p,.42)*cam.px,24*Z,185*Z); st['rpx']=rp; st['pcara']=ov.get(p) or POSC.get(p,CEN[p]); oth=l and l['c'] not in('N',p); mi=mira(p,t)
        if oth and l['c'] in CEN: a,bq=cam.p1(v3(*st['pcara'])),cam.p1(v3(*(ov.get(l['c']) or pin.get(l['c']) or POSC.get(l['c'],CEN[l['c']])))); d=np.array(bq[0])-np.array(a[0]); d=d/(np.linalg.norm(d)+1e-6); mi=(float(d[0])*.9,float(d[1])*.6)
        cara(cx,cam,p,ex,mi,b[0],b[1],parp(p,t),st,s['alfa'],1+.03*math.sin(t*2.2+ord(p[0]))+.10*b[0],1.,0.,(b[0]*.6,b[0]*.6))
    for p,o in pin.items():
        P_,vv=cam.p1(v3(*o)); a=back((t-r['t0']-.35)/.35)*(1-ss((t-r['t1']+.12)/.2)) if t>r['t0']+.35 else 0; b=boca_(l,uu) if l_ok and l['c']==p else (0,.5); R=(112 if m in('m13','m22') else 84)*Z*a*(1+.05*b[0])
        if vv and R>4: X0=P_[0]-(225*Z if p=='VA' else 0); Y=P_[1]-(R+40*Z if p!='VA' else 20*Z)-10*Z*abs(math.sin(t*8))*(b[0]>.1); linea(c2,[(P_[0],P_[1]),(X0,Y+(R*.9 if p!='VA' else 0))],8*Z,(.08,.05,.1,1)); linea(c2,[(P_[0],P_[1]),(X0,Y+(R*.9 if p!='VA' else 0))],4*Z,(1,1,1,1)); bola_cara(c2,p,X0,Y,R,t,gesto(p,t,'feliz'),*b)
    if m=='m00': # todo el planeta etiquetado
        for i,(p,tx) in enumerate(ETI):
            u=t-2.0-i*.062; X=v3(*ETP[p]); P_,vv=cam.p1(X); nv=float(X@cam.P)/cam.d
            if u>0 and vv and nv>.42: z=back(u/.3)*(1-ss((t-r['t1']+.1)/.3)); tag(c2,P_[0],P_[1]-20*Z,104*z,tx,.16*math.sin(t*3+i)*math.exp(-u*.6)+.03*math.sin(t*2+i),1.) if z>.05 else None
    mezcla(F,S); F[:]=cv2.add(F,cv2.convertScaleAbs(rayos(t),alpha=.35+.5*ss((al-.6)/.8))) if al>.25 else F; brillo_(F)
    for z in ICO:
        if z['t']<t<z['f']+.3: u=t-z['t']; a=back(u/.32)*(1-ss((t-z['f'])/.28)); X,Y=sitio(z,m,pin,ov); caja(c2,X-128*Z*a,Y-128*Z*a,256*Z*a,256*Z*a,34*a+1) if a>.05 else None; pinta_ico(c2,z['n'],X,Y+6*Z*math.sin(t*3),196*Z*a,.07*math.sin(t*4))
    # contador de tratos
    if r['h'].startswith('DEAL'):
        n=int(r['h'].split()[1]); u=t-r['t0']-.15; pu=1+.25*math.exp(-max(0,u)*5)*(u>0); a=back((t-CH[1]['t0']-.1)/.3); n=n if u>0 else n-1
        if n>0: w,h=250*Z,116*Z; x,y=W-w-36*Z,34*Z; c2.save(); c2.translate(x+w,y); c2.scale(a,a); c2.translate(-w,0); caja(c2,0,0,w,h); traza(c2,'DEAL',30*Z,72*Z,40*Z,tr=1.5*Z); c2.set_source_rgb(1,1,1); c2.fill(); s=str(n); c2.translate(185*Z,58*Z); c2.scale(pu,pu); traza(c2,s,-ancho(s,72*Z)/2,26*Z,72*Z); c2.set_source_rgb(1,.80,.26); c2.fill(); c2.restore()
    for z in CH:
        u=t-z.get('tf',1e9)
        if -.18<u<1.7: a=-1.15+1.35*ss((u+.18)/.18) if u<0 else .20-.12*math.exp(-u*6)*math.cos(u*24); al_=cl((u+.18)/.08)*(1-ss((u-1.45)/.2)); mazo(c2,W/2+470*Z if 0 else W/2,(720-0)*Z,190,a*.0+a,al_); ok=any(w in z['fin'] for w in('SOLD','BOUGHT','PAID','TACO','ACCEPTED','BEST','AGREED')); sello(c2,u,z['fin'],960,880,104,(.10,.56,.26) if ok else (.86,.10,.12))
        if 0<u<.9 and any(w in z['fin'] for w in('SOLD','PAID','TACO','BEST')): chispas(c2,W/2,880*Z,u/.8,44,5,((1,.86,.3),(1,1,1),(1,.7,.2)),700)
    mezcla(F,S2); F=cv2.multiply(F,VIG,scale=1/255)
    if r['cart']: s=r['cart']; texto(F,t-r['t0']-.35,s,W/2/Z,122,min(118,1180/ancho(s,1.)),'oro',2.6,-.015)
    if m=='m00': a=I[0]['t']+.25; texto(F,t-a,'WHAT IF COUNTRIES',W/2/Z,150,112,'blanco',2.9); texto(F,t-a-.35,'COULD BUY EACH OTHER?',W/2/Z,290,140,'oro',2.55,-.012)
    if m in('m21','m22'): texto(F,t-r['t0']-.35,'THE STRIKE' if m=='m21' else 'LAST DEAL',W/2/Z,130,130,'oro',2.2,-.015)
    for z in PRE:
        u=t-z['t']; d=z['f']-z['t']
        if 0<u<d: s=z['s']; texto(F,u,s,W/2/Z,(935 if m not in('m05','m19') else 250),min(150,1100/ancho(s,1.)),'verde' if '$' in s else 'oro',d,-.02)
    return F
if __name__=='__main__':
    if sys.argv[1]=='f':
        import time; os.makedirs('/dev/shm/stn',exist_ok=True)
        for a in sys.argv[2:]: z=time.time(); cv2.imwrite(f'/dev/shm/stn/{float(a):07.2f}.jpg',cuadro(float(a)),[1,90]); print(a,round(time.time()-z,1),flush=True)
    elif sys.argv[1]=='ev': json.dump(dict(EV=EV,CK=[k[0] for k in CK],FIN=FIN),open('ev.json','w')); print({k:len(v) for k,v in EV.items()},len(CK))
    else:
        import subprocess; a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf',os.environ.get('CRF','19'),'-maxrate','4900k','-bufsize','9800k','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(cuadro(i/60).tobytes()); (i%30==0) and print(i,flush=True)
        p.stdin.close(); p.wait()
