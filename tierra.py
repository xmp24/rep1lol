# WHAT IF EARTH DOUBLED IN SIZE? director sobre el motor de Swapped/Doubled
import g,props as PR
from arte import *
import bisect
from props import *
TL=json.load(open('tl.json')); I=TL['I']; CH=TL['CH']; FIN=TL['FIN']; IT=[l['t'] for l in I]; ID_={l['id']:l for l in I}
T=lambda k:ID_[k]['t']; X_=lambda k:ID_[k]['t']+ID_[k]['d']; R2=math.sqrt(2)
CT0={c['h']:c['t0'] for c in CH}; CT1={c['h']:c['t1'] for c in CH}
EV=[]
def suena(t,n,g=1.): EV.append((round(t,3),n,g))
# ---------- trozos del motor original
_m=open('muda2.py').read()
def saca(a,b): i=_m.index(a); return _m[i:_m.index(b,i)]
EX.update(dormido=(1.,.0,.05,.3,.12),susto=(-.04,.45,.30,-.2,.3)); EX['x']=EX['feliz']; _fl0=g.flag
exec(saca('CEN={c:','EV={}')); exec(saca('def mira(','# ---------- espacio'))
rng=np.random.RandomState(7); ST=rng.normal(size=(3200,3)); ST/=np.linalg.norm(ST,axis=1)[:,None]; SM=rng.random(3200)**3.2
_v=open('v.py').read(); _a=_v.index('yy,xx=np.mgrid'); _b=_v.index('NIEB=['); exec(_v[_a:_b]); _a=_v.index('def brillo_(F):'); _b=_v.index('# ---------- subtítulos'); exec(_v[_a:_b]); exec(_v[_v.index('def nieve('):_v.index('def piramide(')])
for n_,m_ in(('def chispas(','def polvo('),('def polvo(','def confeti('),('def confeti(','CI=[')): exec(_v[_v.index(n_):_v.index(m_)])
def sol_t(cam): lo,la=cam[0]-38,cam[1]*.4+16; return v3(lo,la).astype(np.float32)
POSC={}; exec(saca('NOMB=dict(','# ---------- ALMAS')); exec(saca('def back(u)','def invitado(')); exec(saca('def caja(','def maleta(')); exec(saca('VAT=np.array','def lupa(')); exec(saca('def cara_en(','def placa('))
exec(saca('def bola_cara(','def back('))
NOM=dict(json.load(open('nomv.json'))); NOM={k:v.upper() for k,v in NOM.items()}; NOM.update(NOMB); NOM.update(BD='BANGLADESH',SG='SINGAPORE',MC='MONACO',LK='SRI LANKA',NP='NEPAL',PA='PANAMA',LU='THE MOON')
CEN.update(SG=(103.82,1.36),BD=(90,24),LK=(80.7,7.6),PA=(-80.3,8.5),MY=(102,4))
POSC.update(BD=(89.9,24.1),RU=(96,62),LK=(80.7,7.7),PA=(-81.4,8.4),NL=(5.5,52.15),NP=(83.9,28.4),KZ=(66,48),US=(-98,42.6),CA=(-103,58),EG=(27.6,27.2),SG=(103.82,1.36),AU=(134,-25),IN=(79,22.5),GB=(-1.5,52.9),FR=(2.4,46.9))
RAD.update(BD=3.4,LK=2.1,PA=2.6,SG=.35,MC=.4,NL=1.9,NP=4.,JP=8); CAR.update(BD=.42,LK=.42,PA=.34,NL=.33,FR=.42,DE=.44,IN=.30,US=.30,RU=.24,CL=.115,CA=.24,EG=.40,JP=.22,GB=.34,NP=.24)
PEQ=('VA','MC','SG'); ES=.707107
# ---------- luz de cada pais (apagado / encendido)
@functools.lru_cache(900)
def oscura(S,n,L_):
    f=_fl(S,n)
    if L_>=8: return f
    q=L_/8; f=f.astype(np.float32); gr=f.mean(2,keepdims=True); return np.ascontiguousarray(((f*(1-.22*(1-q))+gr*.22*(1-q))*(.36+.64*q)).clip(0,255).astype(np.uint8))
def _nieve():
    r=np.random.RandomState(5); q=np.zeros((600,900,3),np.float32); q[:]=(250,242,232); n=cv2.resize(r.random((9,13)).astype(np.float32),(900,600),interpolation=cv2.INTER_CUBIC); q-=n[...,None]*np.array([14,30,44]); q=q.clip(0,255).astype(np.uint8)
    for i in range(170): x,y=r.randint(900),r.randint(600); s=r.randint(12,24); cv2.fillPoly(q,[np.array([(x-s,y+s),(x,y-s),(x+s,y+s)])],(70,112,48) if i%3 else (92,140,66),cv2.LINE_AA)
    return q
NV=_nieve()
def _fl(c,n=600):
    if c[0]=='R' and c[1].isdigit(): h=NV; w=min(n,900); return np.ascontiguousarray(cv2.resize(h,(w,w*2//3),interpolation=cv2.INTER_AREA))
    return _fl0(c,n)
MODO={}
def flag_(c,n=600):
    m=MODO.get(c)
    if m is None: return _fl(c,n)
    if m=='hueco': return np.full((40,60,3),(150,84,20),np.uint8)
    return oscura(c,300 if n<=300 else 600 if n<=600 else 1200,m)
g.flag=flag_; import arte as _ar
_tn=functools.lru_cache(300)(lambda c:_fl(c,300).reshape(-1,3).mean(0)); g.tono=_tn; _ar.tono=lambda c:np.array(np.minimum(255,_tn(c)*1.42),float)
# ---------- pedazos de Siberia
def pedazo(k,lo,la,r,seed):
    q=np.random.RandomState(seed); a=np.linspace(0,2*np.pi,260,endpoint=False); f=1+sum(.16/(i**.9)*q.randn()*np.cos(i*a+q.rand()*6.28) for i in range(2,15)); f=f.clip(.6,1.45); X=v3(lo,la); e=np.array([-X[1],X[0],0]); e/=np.linalg.norm(e); n=np.cross(X,e); d=rad(r)*f
    P=np.cos(d)[:,None]*X+np.sin(d)[:,None]*(np.cos(a)[:,None]*e*1.18+np.sin(a)[:,None]*n*.88); P/=np.linalg.norm(P,axis=1,keepdims=True); P=P[::-1].copy(); w=r*1.5; k_=math.cos(rad(la)); G[k]=dict(L=[[([P],X,rad(r*1.6),(lo,la),r*r*4)]]*3,c=(lo,la),r=r,b=(lo-w/k_,la-w,lo+w/k_,la+w))
pedazo('R1',119,61.2,3.9,4); pedazo('R2',129,64,.62,9); pedazo('R3',71,61,.30,12); pedazo('R4',80,63,.13,21)
D1,D2,D3,D4=(89.6,16.6),(105.15,1.95),(8.35,43.22),(11.75,41.45); H1,H2,H3,H4=[tuple(G[k]['c']) for k in('R1','R2','R3','R4')]
TS=X_('vo2')-.05
LEG=dict(R1=[(X_('g10')-.25,2.1,H1,D1),(X_('re5')-.15,.85,D1,(70,58)),(X_('re6')-.15,.85,(70,58),(88.5,12.5)),(T('fi7')-.45,.95,(88.5,12.5),H1)],R2=[(X_('sg4')-.2,1.7,H2,D2),(X_('re7')-.15,.85,D2,(95,55)),(X_('re8')-.25,1.0,(95,55),(108.5,3.)),(T('fi7')-.05,.95,(108.5,3.),H2)],R3=[(X_('va4')-.2,1.6,H3,D3),(T('fi7')+.35,.95,D3,H3)],R4=[(X_('va4')+.05,1.6,H4,D4)])
def pieza_en(k,t):
    """(centro, altura 0..1, en_vuelo, desde_que_aterrizo) o None si aun no se ha cortado"""
    L_=LEG[k]; t0=L_[0][0]
    if t<t0-.7: return None
    if t<t0: return L_[0][2],.0,ss((t-t0+.7)/.6)*.6,False,99
    c=L_[0][2]; v=99
    for a,d,A,B in L_:
        if t>=a+d: c=B; v=t-a-d
        elif t>=a: u=(t-a)/d; e=s5(u); return lonlat(slerp(v3(*A),v3(*B),e)),u,1,True,99
    return c,1.,0,False,v
for k,L_ in LEG.items():
    for j,(a,d,A,B) in enumerate(L_): suena(a-.55,'crack',.8) if j==0 else 0; suena(a,'whoosh',.8); suena(a+d,'land',{'R1':1,'R2':.8}.get(k,.55))
# ---------- quien brilla y cuando
TIT=[(-2,CT1['h']),(CT0['vo'],T('fi0')+1.2),(X_('fi9')+.1,FIN+9)]
MUN=TIT+[(CT0['gr'],X_('gr1')+.2),(T('gr7')-.4,CT1['gr'])]
def en_mundo(t): return max([ss((t-a)/.4)*(1-ss((t-b+.1)/.5)) for a,b in MUN]+[0])
def cap_en(t): return CH[max(0,bisect.bisect_right([c['t0'] for c in CH],t)-1)]
def habla(t):
    i=bisect.bisect_right(IT,t)-1
    if i<0: return None,0
    l=I[i]; u=t-l['t']; return (l,u) if u<l['d'] else (None,0)
def boca_(l,u): e=l['env']; a=int(u*60); f=lambda j:e[min(max(j,0),len(e)-1)]; b=(f(a)+f(a+1)+f(a-1)+f(a+2)+f(a-2))/5; return cl(b*1.1-.08),.30+.65*(.5+.5*math.sin(u*9.3))
QUI={}
for l in I: QUI.setdefault(l['c'],[]).append(l)
EXTRA=dict(in4=['IN'],in2=['IN'],bd2=['BD'],h1=['IN'],uk0=['GB','FR'],jp0=['JP'],jp1=['JP'],us0=['US'],lo0=['ID'],lo2=['PA'],lo4=['CL'],lo6=['CL'],av1=['SG','US'],nl0=['NL'],nl1=['NL'],eg0=['EG'],eg1=['EG'],eg6=['EG'],au0=['AU'],au3=['AU'],ru0=['RU'],ru10=['RU'],in0=['IN'],bd0=['BD'],sg0=['SG'],sg1=['SG'],va0=['VA'],re0=['RU'],no0=['IN'],g10=['BD'],sg4=['SG'],va4=['MC','VA'],fi7=['RU'])
def luz(X,t):
    a=.0; c=cap_en(t)
    if c['c']==X: a=.34
    for l in I:
        if l['t']-.3>t: break
        if t>l['t']+l['d']+.9: continue
        if l['c']==X or X in EXTRA.get(l['id'],()): a=max(a,(1. if l['c']==X else .85)*ss((t-l['t']+.18)/.18)*(1-ss((t-l['t']-l['d']-.35)/.4)))
    return a
def gesto(c,t):
    b='feliz'; h=cap_en(t)['h']
    if h=='h' and t>TG: b='sorpresa' if t<TG+2.4 else 'feliz'
    if h=='gr': b='triste'
    if h=='no': b='triste'
    if h=='re' and c!='RU': b='enfado'
    if h=='vo': b='alucina' if t>TS-2.4 else 'feliz'
    e=e0=b; t0=-9
    for l in QUI.get(c,()):
        if l['t']>t+.08: break
        if t<l['t']+l['d']+2.4: e0,e,t0=e,l['e'],l['t']-.08
    a=np.array(EX[e],float); u=eo((t-t0)/.2); return tuple(a*u+np.array(EX[e0],float)*(1-u))
# ---------- la Tierra crece
TG=T('h0')+.62
def S_(t):
    a=1+(R2-1)*mue(t-TG,1.15,2.6) if t>TG else 1.
    if t>TS: a=R2-(R2-1)*mue(t-TS,1.4,3.4)
    if t<TG and t>TG-.5: a=1-.03*ss((t-TG+.5)/.4)
    if TS-.5<t<TS: a=R2*(1+.03*ss((t-TS+.5)/.4))
    return a
CRE=dict(IN=(T('in2')+.55,CT0['in'],CT1['in']),BD=(T('bd2')-.35,CT0['bd'],T('bd3')),RU=(T('ru0')+1.2,CT0['ru'],T('ru7')),VA=(T('va0')+1.6,CT0['va'],T('va2')-.5),GB=(T('uk0')+3.0,CT0['uk'],CT1['uk']),NL=(T('nl1')+.3,CT0['nl'],CT1['nl']),JP=(T('jp1')+.15,CT0['jp'],CT1['jp']),US=(T('us0')+3.1,CT0['us'],CT1['us']),AU=(T('au0')+3.4,CT0['au'],CT1['au']),EG=(T('eg1')+.1,CT0['eg'],CT1['eg']),ID=(T('lo0')+.9,CT0['lo'],T('lo2')-.6),PA=(T('lo2')+1.6,T('lo2')-.6,T('lo4')-.6),CL=(T('lo6')-.1,T('lo4')-.6,CT1['lo']),SG=(T('av1')+3.6,CT0['av'],T('av4')-.4))
for a,b,c in CRE.values(): suena(a,'grow')
suena(TG,'grow',1.4); suena(TG+.35,'boom',.7); suena(TS,'shrink',1.3); suena(TS+.3,'boom',.7)
def zoomc(t):
    z=1.
    for a,b,c in CRE.values():
        if b-.2<=t<c+.8: f=R2-(R2-1)*mue(t-a,1.3,3.4) if t>a else R2; w=ss((t-b+.2)/.8)*(1-ss((t-c)/.7)) if t<a else 1-ss((t-c)/.7); z*=1+(f-1)*w
    return z
# ---------- camara
CK=[]; QU=(0,0,-.012,0,.5)
def pon_cam(t,lo,la,al,pi=10,he=0,du=1.05,dr=QU):
    if CK and t-CK[-1][0]<.2: CK.pop()
    CK.append((t,lo,la,cl(al,.085,2.95),pi*(1-ss((al-.75)/.6)),he*(1-ss((al-1.2)/.6)),du,dr))
def enc(s,z=1.):
    P=[]
    for i,X in enumerate(s.split()): lo,la=POSC.get(X) or CEN[X]; m=RAD.get(X,4)*(.80 if i==0 else .6); P.append((lo,la,min(m,12)))
    l0=P[0][0]; dl=[((p[0]-l0+180)%360-180,p[1],p[2]/max(.35,math.cos(rad(p[1]))),p[2]) for p in P]; x0=min(a-c for a,b,c,d in dl);x1=max(a+c for a,b,c,d in dl);y0=min(b-d for a,b,c,d in dl);y1=max(b+d for a,b,c,d in dl); cy=(y0+y1)/2;ax=rad(x1-x0)/2*math.cos(rad(cy));ay=rad(y1-y0)/2;al=max(ax/.47,ay/.27)
    if al>1.: al=1.+(al-1.)*1.15
    return l0+(x0+x1)/2,cy-min(4,deg(al)*.035),cl(al*z,.09,2.4)
def C(id,s,z=1.,dt=-.46,he=None,du=.86,pi=10,dr=None,dy=0,dx=0):
    t=T(id)+dt if isinstance(id,str) else id; lo,la,al=enc(s,z) if isinstance(s,str) else s; n=len(CK); pon_cam(t,lo+dx,la+dy,al,pi,he if he is not None else (4 if n%2 else -4),du,dr or (0,0,-.014 if n%2 else .010,0,.7 if n%2 else -.7))
pon_cam(-1,58,20,2.95,0,0,.01,(5,0,0,0,0)); C('h1','IN',1.25,-.35,du=.7); C('h2','RU',.95,-.25,du=.8); C('h3','GB FR',.95,-.3,du=.8); C('h5',(5,24,2.6),dt=-.35,du=1.2,dr=(9,0,0,0,0)); C('h6',(-38,40,1.15),dt=-.35); C('h7',(79,21,.72),dt=-.35,du=1.3); C('h8',(40,20,2.5),dt=-.3,du=1.2,dr=(16,0,0,0,0))
C(CT0['in'],'IN',1.0,du=1.2,dx=4); C('in1','IN',.72); C('in2','IN',1.0,dt=-.2,dx=4); C('in3','DE',2.1,he=0); C('in4','IN',.95,dy=-2); C('in5','NP IN',.78); C('in6','IN LK',.85); C('in7','IN',1.0,dy=-3)
C(CT0['bd'],'BD',1.7,du=1.1,dx=2); C('bd1','BD',1.25); C('bd2','BD',1.6,dt=-.6,dx=2); C('bd3','NL',2.6); C('bd4','BD',1.35); C('bd5',(96,58,1.25))
C(CT0['ru'],(96,58,1.32),du=1.1); C('ru1',(92,60,1.05)); C('ru2',(104,57,.60)); C('ru3','KZ RU',.92); C('ru4',(96,60,.85)); C('ru5',(96,60,1.2)); C('ru6',(75,42,1.7),dt=-.45); C('ru10',(96,52,1.7))
C(CT0['g1'],(106,60,.62),du=1.2); pon_cam(X_('g10')-.05,90,20.2,.62,8,3,2.0); C('g12',(96,40,1.45)); C('g13','BD',2.0,dy=-5.2); C('g14',(96,40,1.45)); C('g15','IN BD',.95,dy=-3)
C(CT0['sg'],(104.2,1.6,.135),du=1.2,pi=5); C('sg2',(103.9,1.45,.11)); C('sg3',(106,.2,.42)); C('sg4',(110,30,1.7),dt=-.4); pon_cam(X_('sg4')+.35,104.5,1.65,.13,5,3,1.5); C('sg6',(104.6,1.7,.15))
C(CT0['va'],(11.6,42.0,.15),du=1.2,pi=5); C('va2',(7.6,43.6,.12)); C('va3',(11.6,42.,.13)); C('va4',(62,54,1.6),dt=-.4); pon_cam(X_('va4')+.45,8.,43.55,.115,5,-3,1.3); C('va6',(11.5,41.8,.13)); C('va7','IT',1.15)
C(CT0['uk'],(1.2,50.9,.155),du=1.2,pi=6); C('uk1','GB',1.1); C('uk2','FR GB',.95); C('uk3','GB',1.0); C('uk4','FR GB',.9); C('uk5','IE GB',1.0); C('uk6','FR GB',.95)
C(CT0['nl'],'NL',1.05,du=1.2); C('nl1','NL',1.0,dt=-.4); C('nl2','NL',1.0); C('nl3','DE NL',1.0); C('nl4','NL',1.15); C('nl5','DE NL',1.0)
C(CT0['jp'],(137.6,35.6,.155),du=1.3); C('jp2','JP',1.0); C('jp3','KR JP',.95); C('jp4','JP',.85); C('jp5','JP',.72)
C(CT0['us'],(-96,38,.86),du=1.3); C('us1','US',.72); C('us2','CA US',.85); C('us3','US',.75); C('us4','US',.85); C('us5','MX US',.85); C('us6','US',.72); C('us7','CA US',.85)
C(CT0['au'],'AU',.95,du=1.4); C('au1','AU',.80); C('au2','AU',1.25); C('au3',(134,-20,2.2),du=1.3); C('au4','AU',1.2,dx=4); C('au5','AU',.85); C('au6','AU',1.05,dx=5); C('au7','AU',.75)
C(CT0['eg'],'EG',1.25,du=1.4); C('eg2','EG',.95); C('eg3',(80,14,1.8)); C('eg4','EG',.8); C('eg5','EG',1.05); C('eg7','EG',.92)
C(CT0['lo'],(117,-3,.62),du=1.3); C('lo1','ID',.85); pon_cam(T('lo2')-.4,-80.2,9.0,.12,6,4,1.4); C('lo3','PA',1.0); C('lo4',(-71,-36,1.25),dt=-.35,du=1.2); C('lo5',(-71,-31,.62)); C('lo6',(-71,-36,1.25),dt=-.6); C('lo7',(-71,-30,.72)); pon_cam(T('lo7')+ID_['lo7']['d']*.52,-71,-49,.62,8,3,1.3)
C(CT0['av'],(104.2,3,.55),du=1.2); C('av1',(104,40,1.9),dt=-.2,du=1.6); pon_cam(T('av1')+2.6,140,84,2.2,0,0,2.2,(-6,0,0,0,0)); C('av2',(-74,64,1.35),dt=-.5,du=1.5); C('av3',(104.0,2.2,.34)); C('av4',(-78,57,.92),dt=-.75); C('av5',(104.0,2.2,.30)); C('av6',(-84,58,.70)); C('av7','US',.9)
C(CT0['gr'],(20,22,2.3),du=1.4,dr=(9,0,0,0,0)); C('gr1',(60,20,2.35),dr=(9,0,0,0,0)); C('gr2','US',.9); C('gr3','FR',1.3); C('gr4','DE',1.6); C('gr5','IN',1.0,dy=-3); C('gr6','AU',.9); C('gr7',(-20,14,2.9),dt=-.4,du=1.2,dr=(-13,0,0,0,0)); C('gr8',(-75,14,2.75),dt=-.2,dr=(-10,0,0,0,0))
C(CT0['re'],(90,46,1.55),du=1.2); C('re1','BD',1.9,dy=-4); C('re2',(7.9,43.5,.13)); C('re3',(104.5,1.7,.15)); C('re4',(96,60,.95)); C('re5',(88,36,1.75)); C('re8',(90,34,1.85))
C(CT0['no'],(79,16,1.5),du=1.8,dr=(1.6,0,-.05,0,0)); C('no1','IN',1.0,dy=-3); C('no2','NP IN',.95); C('no3','FR GB',1.1); C('no4','GB FR',.95); C('no5','IN',.85,dy=-2)
C(CT0['vo'],(60,22,2.6),du=1.5,dr=(10,0,0,0,0)); C('vo1',(11.6,42.0,.14),dt=-.25,du=.8); C('vo2',(30,22,2.35),dt=-.3,du=1.2,dr=(7,0,0,0,0))
C('fi0','GB FR',1.05,dt=-.45); C('fi2','JP',.85,dt=-.4,du=.8); C('fi3',(-71,-36,1.25),dt=-.45,du=.9); C('fi4','CA US',.85,dt=-.4,du=.8); C('fi5','IN LK',.9,dt=-.4,du=.9); C('fi6',(80.6,9.6,.40),dt=-.3,du=.7); C('fi7',(98,56,1.1),dt=-.5); C('fi8',(11.5,41.8,.12),dt=-.4); C('fi9','AU',.95,dt=-.75); C('fi10',(105,16,2.5),dt=-.35,du=1.4,dr=(-14,0,0,0,0))
CK.sort(key=lambda k:k[0]); CT=[k[0] for k in CK]
for k in CK[1:]: suena(k[0],'air',.5)
exec(saca('def cam_t(t):','def cap_en('))
# ---------- ayudas de dibujo
def pt(cam,lo,la): return cam.p1(v3(lo,la))
def ven(t,a,b,i=.3,o=.25): return back((t-a)/i)*(1-ss((t-b)/o)) if a<t<b+o else 0.
def suav(t,a,b,i=.3,o=.3): return ss((t-a)/i)*(1-ss((t-b)/o))
def liso(p,sg):
    """contorno alisado y repartido por igual: se lee como silueta, no como ruido de costa"""
    d=np.linalg.norm(np.diff(np.vstack([p,p[:1]]),axis=0),axis=1); c=np.r_[0,np.cumsum(d)]; n=int(cl(c[-1]/(5*Z),24,1500)); q=np.linspace(0,c[-1],n,endpoint=False); P=np.vstack([p,p[:1]]); r=np.stack([np.interp(q,c,P[:,k]) for k in(0,1)],1); m=max(1,int(sg/5)); k=np.exp(-.5*(np.arange(-3*m,3*m+1)/m)**2); k/=k.sum(); 
    if n<8*m: return r
    return np.stack([np.convolve(np.r_[r[-3*m:,j],r[:,j],r[:3*m,j]],k,'valid') for j in(0,1)],1)
def fantasma(cx,cam,c,a,esc=ES,col=(1,.84,.26)):
    if a<=.02: return
    cen=v3(*G[c]['c']); L_=G[c]['L'][0 if cam.al<.45 else 1]; mx=max(q[4] for q in L_)
    for R,cc,r,ll,ar in L_:
        if ar<mx*.16 or c=='US' and ll[1]>50.5: continue
        X=R[0]; X=cen+(X-cen)*esc; X=X/np.linalg.norm(X,axis=1,keepdims=True); s,v=cam.pr(X)
        if v.mean()<.6: continue
        s=liso(s,26 if c=='US' else 14)
        for w,co in((12,(.05,.04,.10,.8*a)),(6,(*col,a))):
            cx.move_to(*s[0]); [cx.line_to(*p) for p in s[1:]]; cx.close_path(); cx.set_line_width(w*Z); cx.set_source_rgba(*co); cx.set_line_cap(ca.LINE_CAP_BUTT); cx.set_dash([26*Z,15*Z]); cx.stroke(); cx.set_dash([])
def etiqueta(cx,s,x,y,tam=30,a=1.,col=(1,1,1),borde=(1,.80,.26)):
    if a<=.02: return
    w=ancho(s,tam*Z)+34*Z; h=tam*1.55*Z; x=cl(x,w/2+12*Z,W-w/2-12*Z); cx.push_group(); rr(cx,x-w/2,y-h/2,w,h,h*.3); cx.set_source_rgba(.04,.06,.17,.90); cx.fill_preserve(); cx.set_source_rgba(*borde,.95); cx.set_line_width(2.8*Z); cx.stroke(); traza(cx,s,x-w/2+17*Z,y+tam*.35*Z,tam*Z); cx.set_source_rgb(*col); cx.fill(); cx.pop_group_to_source(); cx.paint_with_alpha(cl(a))
def regla(F,cx,cam,t,A,B,k0,k1,tc,a,b,suf=' km',dy=-62,tam=78,al=.0,dx=0):
    z=ven(t,a,b)
    if z<=.02 or not BAJO[0]: return
    P=camino(v3(*A),v3(*B),50); s=np.linspace(0,1,50); P=P*(1+al*4*s*(1-s))[:,None]; q,v=cam.pr(P); u=eo((t-a)/.5); n=max(2,int(50*u)); q=q[:n][v[:n]]
    if len(q)<2: return
    for w,c in((17,(.05,.04,.12,.8)),(9,(1,.84,.26,1)),(3,(1,1,1,.9))): cx.set_line_cap(ca.LINE_CAP_ROUND); linea(cx,q,w*Z,c)
    for p,d in((q[0],q[min(1,len(q)-1)]-q[0]),(q[-1],q[-1]-q[-2])):
        d=d/(np.linalg.norm(d)+1e-6); m=np.array([-d[1],d[0]])*24*Z
        for w,c in((17,(.05,.04,.12,.8)),(9,(1,.84,.26,1))): linea(cx,[p-m,p+m],w*Z,c)
    k=k0+(k1-k0)*eo((t-tc)/1.0) if t>tc else k0; m=q[len(q)//2]; NUME.append((f'{k:,.0f}{suf}',tam*(1+.16*math.exp(-max(0,t-tc-.9)*5)*(t>tc+.9)),cl(m[0]+dx*Z,200*Z,W-200*Z),cl(m[1]+dy*Z,190*Z,H-110*Z),z,'oro' if t>tc else 'blanco'))
NUME=[]; BAJO=[True]; NULO=ca.Context(ca.ImageSurface(ca.FORMAT_ARGB32,1,1))
def panel(cx,c,t,a,b,A,tc,peq=False,sub=None):
    """panel del protagonista: bandera, nombre, superficie que se dobla"""
    z=ven(t,a,b)
    if z<=.03: return
    n=NOM[c]; v=A*(1+eo((t-tc)/.9)) if t>tc else A; s=(f'{v:,.2f}' if peq else f'{v:,.0f}')+' km²'; w=560*Z; h=132*Z; cx.save(); cx.translate(40*Z,36*Z); cx.scale(z,z); caja(cx,0,0,w,h); S=bola(c,144); R=43*Z; cx.arc(68*Z,66*Z,R+3.5*Z,0,7); cx.set_source_rgb(1,1,1); cx.fill(); cx.save(); cx.translate(68*Z-R,66*Z-R); cx.scale(2*R/144,2*R/144); cx.set_source_surface(S); cx.get_source().set_filter(ca.FILTER_BEST); cx.paint(); cx.restore()
    tm=min(48,300/ancho(n,1.)); traza(cx,n,130*Z,58*Z,tm*Z); cx.set_source_rgb(1,1,1); cx.fill(); traza(cx,s,130*Z,104*Z,38*Z); cx.set_source_rgb(1,.80,.26); cx.fill()
    if t>tc: p=back((t-tc)/.35)*(1+.15*math.exp(-(t-tc)*4)); cx.translate(w-62*Z,46*Z); cx.scale(p,p); cx.arc(0,0,38*Z,0,7); cx.set_source_rgb(.93,.22,.24); cx.fill_preserve(); cx.set_source_rgb(1,1,1); cx.set_line_width(4*Z); cx.stroke(); traza(cx,'×2',-ancho('×2',42*Z)/2,15*Z,42*Z); cx.set_source_rgb(1,1,1); cx.fill()
    cx.restore()
_rp=np.random.RandomState(8); PTS=_rp.rand(1400,2)
def km2(cx,t,a,b,n0,n1,tc,col=(1,.80,.26),x=1470,y=300,s=390):
    """un kilometro cuadrado visto desde arriba, con sus habitantes de verdad (un punto por persona)"""
    z=ven(t,a,b)
    if z<=.03: return
    f=eo((t-tc)/1.0) if t>tc else 0; k=int(round(n0+(n1-n0)*f)); cx.save(); cx.translate((x+s/2)*Z,(y+s/2)*Z); cx.scale(z,z); cx.translate(-s/2*Z,-s/2*Z); caja(cx,-18*Z,-74*Z,(s+36)*Z,(s+176)*Z,26); tt='ONE KM²'; traza(cx,tt,(s*Z-ancho(tt,40*Z))/2,-22*Z,40*Z); cx.set_source_rgb(1,1,1); cx.fill(); rr(cx,0,0,s*Z,s*Z,16*Z); cx.set_source(lg(0,0,0,s*Z,(0,.32,.66,.36),(1,.18,.48,.27))); cx.fill_preserve(); cx.set_source_rgba(1,1,1,.5); cx.set_line_width(3*Z); cx.stroke(); r=(4.6 if n0>800 else 6.6 if n0>50 else 20)*Z
    for i in range(int(n0)):
        q=1. if i<n1 else 1-cl((f-(i-n1)/max(1,n0-n1)*.8)/.2)
        if q<=.01: continue
        px,py=(PTS[i]*.92+.04) if n0>50 else ((.28,.3),(.72,.68),(.3,.74),(.74,.28))[i%4]; px=px*s*Z+2*Z*math.sin(t*3+i); py=py*s*Z+2*Z*math.cos(t*2.6+i*1.7); cx.arc(px,py,r*q*1.35,0,7); cx.set_source_rgba(.05,.05,.12,.8); cx.fill(); cx.arc(px,py,r*q,0,7); cx.set_source_rgb(*((col,(1,1,1),(1,.60,.35))[i%3])); cx.fill()
    m=f'{k:,}'; pu=1+.12*math.exp(-max(0,t-tc-.9)*5)*(t>tc+.9); tw=ancho(m,64*Z); traza(cx,m,(s*Z-tw)/2,(s+64)*Z,64*Z*1); cx.set_source_rgb(1,.80,.26); cx.fill(); m='PEOPLE'; traza(cx,m,(s*Z-ancho(m,26*Z))/2,(s+92)*Z,26*Z); cx.set_source_rgb(1,1,1); cx.fill(); cx.restore()
def cuadroinfo(cx,t,a,b,tit,val,sub=None,x=1610,y=170,col=(1,.80,.26),w=460):
    z=ven(t,a,b)
    if z<=.03: return
    h=(176 if sub else 140); cx.save(); cx.translate(x*Z,y*Z); cx.scale(z,z); cx.translate(-w/2*Z,-h/2*Z); caja(cx,0,0,w*Z,h*Z); q=min(30,(w-40)/ancho(tit,1.)); traza(cx,tit,(w*Z-ancho(tit,q*Z))/2,46*Z,q*Z); cx.set_source_rgb(1,1,1); cx.fill(); q=min(70,(w-50)/ancho(val,1.)); traza(cx,val,(w*Z-ancho(val,q*Z))/2,114*Z,q*Z); cx.set_source_rgb(*col); cx.fill()
    if sub: q=min(28,(w-40)/ancho(sub,1.)); traza(cx,sub,(w*Z-ancho(sub,q*Z))/2,154*Z,q*Z); cx.set_source_rgb(.86,.90,1); cx.fill()
    cx.restore()
def lupa(cx,cam,t,zz,cara_,L_=1.):
    P,vv=cam.p1(v3(*CEN['VA']))
    if not vv or zz<.02: return None
    R=215*Z*zz; X,Y=P[0]+380*Z,P[1]-40*Z; ang=math.atan2(P[1]-Y,P[0]-X); cx.move_to(X+R*math.cos(ang+1.2),Y+R*math.sin(ang+1.2)); cx.line_to(*P); cx.line_to(X+R*math.cos(ang-1.2),Y+R*math.sin(ang-1.2)); cx.close_path(); cx.set_source_rgba(1,.92,.62,.34*zz); cx.fill(); cx.arc(P[0],P[1],9*Z,0,7); cx.set_source_rgb(1,.84,.25); cx.fill_preserve(); cx.set_source_rgb(.1,.06,.05); cx.set_line_width(3.5*Z); cx.stroke()
    cx.arc(X+7*Z,Y+12*Z,R*1.06,0,7); cx.set_source_rgba(0,0,.05,.40); cx.fill(); cx.arc(X,Y,R,0,7); cx.set_source(rg(X,Y,0,R,(0,.80,.72,.58),(1,.56,.48,.38))); cx.fill(); cx.save(); cx.arc(X,Y,R,0,7); cx.clip(); tc=CRE['VA'][0]; e=(ES+(1-ES)*mue(t-tc,1.6,4.) if t>tc else ES)*S_(t)/R2 if t>TS else (ES+(1-ES)*mue(t-tc,1.6,4.) if t>tc else ES); q=R*.90*e
    def sil(q=q): cx.new_path(); [cx.line_to(X+a*q,Y+c*q) for a,c in VAT]; cx.close_path()
    cx.translate(0,7*Z); sil(); cx.set_source_rgba(.16,.10,.08,.6); cx.fill(); cx.translate(0,-7*Z); sil(); cx.save(); cx.clip(); f=_fl('VA',600); h,w=f.shape[:2]; bb=np.dstack([f,np.full((h,w),255,np.uint8)]).copy(); im=ca.ImageSurface.create_for_data(bytearray(bb.tobytes()),ca.FORMAT_ARGB32,w,h); sc=max(2*q/w,1.34*q/h); cx.translate(X-w*sc/2,Y-h*sc/2); cx.scale(sc,sc); cx.set_source_surface(im); cx.paint(); cx.restore(); sil(); cx.set_line_join(ca.LINE_JOIN_ROUND); cx.set_source_rgb(1,.92,.55); cx.set_line_width(5*Z); cx.stroke()
    if tc+.2<t<CT1['va']: sil(R*.90*ES); cx.set_dash([14*Z,9*Z]); cx.set_source_rgba(.10,.06,.2,.8); cx.set_line_width(4*Z); cx.stroke(); cx.set_dash([])
    va=LEG['R4'][0][0]+LEG['R4'][0][1]
    if t>va: arbol(cx,X+R*.58,Y+R*.52,R*.74*back((t-va)/.4),True,.05*math.sin(t*2))
    cx.restore(); cx.arc(X,Y,R,0,7); cx.set_source_rgb(.10,.06,.08); cx.set_line_width(19*Z); cx.stroke(); cx.arc(X,Y,R,0,7); cx.set_source(lg(X-R,Y-R,X+R,Y+R,(0,1,.93,.60),(.5,.93,.68,.20),(1,.70,.45,.10))); cx.set_line_width(12*Z); cx.stroke()
    l,u=habla(t); b=boca_(l,u) if l and l['c']=='VA' else (0,.5); cara_en(cx,'VA',X-R*(.12 if t>va else 0),Y-R*.06,(92*(.75+.25*e)+10*b[0])*Z*zz,t,gesto('VA',t),b); return X,Y,R
def bolapin(cx,cam,c,t,a,b,R=92):
    """pais minusculo: chincheta con cara"""
    z=ven(t,a,b); p,v=pt(cam,*CEN[c])
    if z<=.03 or not v: return None
    l,u=habla(t); bo=boca_(l,u) if l and l['c']==c else (0,.5); r=R*Z*z*(1+.07*bo[0]); q=np.array([p[0],p[1]-r-46*Z]); linea(cx,[p,q+[0,r]],9*Z,(.08,.05,.10,1)); linea(cx,[p,q+[0,r]],4*Z,(1,1,1,1)); cx.arc(p[0],p[1],8*Z,0,7); cx.set_source_rgb(1,.84,.25); cx.fill_preserve(); cx.set_source_rgb(.1,.06,.05); cx.set_line_width(3*Z); cx.stroke(); bola_cara(cx,c,q[0],q[1],r,t,gesto(c,t),*bo); return q[0],q[1],r
def esquina(cx,l,u,t):
    """quien habla y no se ve en el mapa: bola en la esquina"""
    c=l['c']; z=back(u/.22)*(1-ss((u-l['d']+.02)/.14)); b=boca_(l,u); R=146*Z*z; X=1650*Z; Y=800*Z+(1-z)*160*Z
    if z<=.03: return
    bola_cara(cx,c,X,Y-8*Z*abs(math.sin(t*7))*b[0],R,t,tuple(EX[l['e']]),b[0],b[1]); etiqueta(cx,NOM.get(c,c),X,1000*Z,36,z)
exec(open('escenas.py').read())
@functools.lru_cache(None)
def _sv(id):
    """¿se verá al que habla cuando la cámara ya se ha parado? Se decide una vez por frase, no por fotograma"""
    l=ID_[id]; X=l['c']; t=l['t']+min(l['d']*.8,.55); h=cap_en(l['t'])['h']
    if X=='VA': return any(a-.3<t<b for a,b in LUPA)
    if X in PEQ: return any(k==X and a-.3<t<b and R>10 for k,a,b,R in PINES)
    if X not in GEN[h] and en_mundo(t)<.3: return False
    q=cam_t(t); cam=Cam(q[0],q[1],math.exp(q[2])*zoomc(t),q[3],q[4]); N_=v3(*(POSC.get(X) or CEN[X])); p,v=cam.p1(N_); dv=cam.P-N_; return bool(v and float(dv@N_/np.linalg.norm(dv))>.2 and 50*Z<p[0]<W-50*Z and 50*Z<p[1]<H-50*Z)
def se_ve(l): return _sv(l['id'])
def cuadro(t):
    c=cap_en(t); h=c['h']; q=cam_t(t); S=S_(t); mu=en_mundo(t); sh=0
    for k,L_ in LEG.items():
        for a,d,_,_ in L_: x=t-a-d; sh+={'R1':9,'R2':6}.get(k,3)*(1-x/.35)**2 if 0<x<.35 else 0
    for x,g_ in((t-TG,12),(t-TS,14),(t-T('gr0')-.5,10)): sh+=g_*(1-x/.8)**2 if 0<x<.8 else 0
    al=math.exp(q[2])*zoomc(t); vis=ss((al-1.2)/.5)
    if t<X_('h0')+.3: al=(1+al)/S-1
    elif TS-.6<t<T('fi0'): al=(1+al)*R2/S-1 if t>TS-.6 else al
    al=min(al,3.5); cam=Cam(q[0],q[1],al,q[3],q[4],sh*math.sin(t*83),sh*math.cos(t*71)); k=cl((math.log(al)-math.log(.004))/(math.log(.4)-math.log(.004))); E.ex=(1.6+6*k*k)*(1-ss((al-.5)/.42))/6371000; E.ex=0 if E.ex*6371000<.05 else E.ex; E.hm=4900.; E.sol=sol_t(q); E.rot=t*.0006; E.noche=0; no=suav(t,CT0['no']+.1,CT1['no']-.1,.8,.8)
    F=espacio(cam,t); globo(F,cam,.16*ss((al-.5)/.7)); l,uu=habla(t); MODO.clear(); PZ=[]; pd=cam.P/cam.d; lim=math.acos(min(1,1/cam.d)); NUME.clear()
    for X in g.G:
        if X in('VA','MC','SM','LI') or X[1].isdigit(): continue
        if math.acos(cl(float(v3(*g.G[X]['c'])@pd),-1,1))-rad(max(14,RAD.get(X,0)*1.5))>lim: continue
        L_=max(luz(X,t),mu*.92*(1-.55*no)); ha=l and l['c']==X; s=dict(h=.0003 if al>.9 else 0.,onda=9.,alfa=1.,borde=1.5 if L_<.5 else 2.4,brillo=.10*L_)
        if mu>.05 and al>1.2: i=ord(X[0])*7+ord(X[1]); s['h']+=.010*mu*abs(math.sin(t*2.4+i))*(.25 if h=='gr' else 1)
        if h=='h' and TG<t<TG+2.2 or h=='vo' and t>TS-.1: i=ord(X[0])*7+ord(X[1]); x=t-(TG if h=='h' else TS); s['h']+=.05*math.exp(-x*1.6)*abs(math.sin(x*5+i*.3))
        if ha and mu<.5: s['halo']=(120,225,255,.55*L_)
        if h in CRE_H and X in CRE_H[h] and 0<t-CRE[X][0]<2: s['halo']=(90,205,255,.9*math.exp(-(t-CRE[X][0])*1.5))
        PZ.append((L_,X,s))
    PZ.sort(key=lambda a:(a[0]>.3,a[0],-RAD.get(a[1],3)))
    for L_,X,s in PZ: MODO[X]=int(round(cl(L_)*8)); pais(F,cam,X,s); MODO.pop(X)
    CS,cx=lienzo(); S2,c2=lienzo()
    # pedazos de Siberia
    PD=[]
    for k in LEG:
        r=pieza_en(k,t)
        if r is None: continue
        ce,u,hh,vu,v=r; casa=LEG[k][0][2]; en_casa=ce==casa and u>=1
        if en_casa: 
            if v<1.6: pais(F,cam,k,dict(h=0,onda=9.,alfa=1-ss((v-.9)/.6),borde=2,brillo=.05))
            continue
        MODO[k]='hueco'; pais(F,cam,k,dict(h=0.,onda=9.,alfa=1.,borde=2.)); MODO.pop(k); rr_=rad(G[k]['r']); z=0
        if vu: z=(.035+.16*min(1,al))*math.sin(math.pi*u)
        elif hh: z=min(.02,.10*al)*hh
        b=rr_*.10+(rr_*.35*math.exp(-v*5)*abs(math.sin(v*14)) if v<1.2 else 0); giro=(10*math.sin(u*9) if vu else 0); s=dict(h=b+z+.0004,grosor=rr_*.16 if not hh else .02*min(1,al),onda=9.,alfa=1.,borde=2.6,brillo=.05,Rm=rota(casa,ce,giro),esc=1+(.25*math.sin(math.pi*u) if vu else 0),halo=(255,235,190,.35 if v>90 else .35+.6*math.exp(-v*2)),canto=1)
        som_pais(cam,k,s,.5); echa_sombra(F,3.); pais(F,cam,k,s); PD.append((k,ce,b+z,rr_*cam.px,v,vu))
    cosas(F,cx,c2,cam,t,h,PD,True)
    # caras
    PL=[]; HAB=l['c'] if l else None; vis_=False
    for L_,X,s in PZ:
        if X in PEQ: continue
        g_=X in GEN[h]; 
        if not g_ and (mu<.3 or G[X]['r']<2.1): continue
        lo,la=POSC.get(X) or CEN[X]; P,vv=cam.p1(v3(lo,la)*(1+s['h']))
        if not vv or not(-60*Z<P[0]<W+60*Z and -60*Z<P[1]<H+60*Z): continue
        Xn=v3(lo,la); dv=cam.P-Xn; nv=float(dv@Xn/np.linalg.norm(dv))
        if nv<(.14 if g_ else .36): continue
        ha=HAB==X; b=boca_(l,uu) if ha else (0,.5); rn=rad(RAD.get(X,G[X]['r']*1.6))*CAR.get(X,.40)*cam.px; rp=cl(rn,((64 if ha else 44) if g_ and mu<.5 else 15)*Z,175*Z)
        if rn<13*Z and not(g_ and mu<.5): continue
        if h=='jp' and X=='JP' and t<T('jp2')-.25: continue
        a=(1. if g_ or mu>.5 else mu)*(1 if ha or mu>.5 else cl((min(P[0],W-P[0],P[1],H-P[1])-.55*rp)/(.4*rp+1))); 
        if a<.03: continue
        dentro=70*Z<P[0]<W-70*Z and 70*Z<P[1]<H-70*Z; vis_|=ha and dentro; rp*=1+.10*b[0]+.05*L_*(mu<.5); cara_en(cx,X,P[0],P[1]+(rp*.10*ss((t-T('gr0'))/.8) if h=='gr' else 0),rp,t,gesto(X,t),b,a)
        if g_ and mu<.6 and dentro: PL.append((ha,P[0],P[1]+rp*.98+24*Z,X,L_))
    for X,a,b,R in PINES:
        r=bolapin(c2,cam,X,t,a,b,R)
        if r and 60*Z<r[0]<W-60*Z and 60*Z<r[1]<H-40*Z: vis_|=HAB==X; PL.append((True,r[0],r[1]+r[2]*1.55+42*Z,X,1.))
    for a,b in LUPA:
        if a-.1<t<b+.4:
            r=lupa(c2,cam,t,ven(t,a,b),True)
            if r and r[2]>150*Z: vis_|=HAB=='VA'; PL.append((True,r[0],r[1]+r[2]+36*Z,'VA',1.))
    PL.sort(key=lambda a:(-a[0],-a[4])); oc=[]
    for ha,x,y,X,L_ in PL:
        if any(abs(x-p)<250*Z and abs(y-r)<64*Z for p,r in oc) or (not ha and L_<.3): continue
        oc.append((x,y)); etiqueta(c2,NOM.get(X,X),x,min(y,H-34*Z),32 if ha else 27,cl(L_*1.4),borde=(1,.80,.26) if ha else (.7,.75,.9))
    for k,L_ in LEG.items():
        for a,d,A,B in L_:
            x=t-a-d
            if 0<x<1.3:
                P_,vv=pt(cam,*B)
                if vv: onda3(cx,cam,v3(*B),x/.9,G[k]['r']*3.2); chispas(c2,P_[0],P_[1],x/.65,30 if k=='R1' else 18,5,((1,1,1),(.75,.9,1),(.35,.7,.45)),300)
    mezcla(F,CS)
    if al>.25: F[:]=cv2.add(F,cv2.convertScaleAbs(rayos(t),alpha=(.22+.4*ss((al-.6)/.8))*(1-.7*no)))
    brillo_(F)
    if no>.01: F[:]=cv2.convertScaleAbs(F,alpha=1-.42*no); F[:]=cv2.add(F,np.full_like(F,(np.array([26,10,2])*no).astype(np.uint8)))
    cosas(F,cx,c2,cam,t,h,PD,False)
    if l and HAB not in('N','LU') and not se_ve(l): esquina(c2,l,uu,t)
    mezcla(F,S2)
    for s_,tm,x,y,z,co in NUME: pon(F,rot(s_,int(tm),co),x,y,z)
    F=cv2.multiply(F,VIG,scale=1/255)
    if c['tit']: s=c['tit']; texto(F,t-c['t0']-.35,s,W/2/Z,(950 if h in('in','bd','ru','sg','va','us','au','eg') else 132),min(104,860/ancho(s,1.)),'oro',2.2,-.012)
    titulos(F,t); return F
if __name__=='__main__':
    if sys.argv[1]=='f':
        import time; os.makedirs('/dev/shm/t2/f',exist_ok=True)
        for a in sys.argv[2:]: z=time.time(); a=T(a[:-2] if a[-2]=='+' else a)+(int(a[-1])*.1*ID_[a[:-2]]['d'] if a[-2:-1]=='+' else 0) if a[0].isalpha() else float(a); cv2.imwrite(f'/dev/shm/t2/f/{a:07.2f}.jpg',cuadro(a),[1,88]); print(round(a,2),round(time.time()-z,1),flush=True)
    elif sys.argv[1]=='ev': json.dump(dict(EV=sorted(EV),FIN=FIN),open('ev.json','w')); print(len(EV))
    else:
        import subprocess; a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; NP=int(os.environ.get('NP','4')); cv2.setNumThreads(1); c=[a+(b-a)*i//NP for i in range(NP+1)]; H_=[]
        def parte(k):
            p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-threads','2','-crf',os.environ.get('CRF','19'),'-maxrate','11M','-bufsize','16M','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',f'p{k}.mp4'],stdin=subprocess.PIPE)
            for i in range(c[k],c[k+1]): p.stdin.write(cuadro(i/60).tobytes()); (i%30==0) and print(i,flush=True)
            p.stdin.close(); return p.wait()
        for k in range(NP):
            q=os.fork()
            if q==0:
                try: z=parte(k)
                except BaseException: import traceback; traceback.print_exc(); z=1
                os._exit(z)
            H_.append(q)
        if any([os.waitpid(q,0)[1] for q in H_]): sys.exit(1)
        open('l.txt','w').write(''.join(f'file p{k}.mp4\n' for k in range(NP))); sys.exit(subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','l.txt','-c','copy',o]).returncode)
