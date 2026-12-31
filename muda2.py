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
_fl=g.flag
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
    b=boca_(l,u); p,vi=cam.p1(v3(*donde(c,t)[0])); dentro=vi and c not in('VA','BE') and 190*Z<p[0]<W-190*Z and 330*Z<p[1]<H-90*Z and cam.al<1.9 and not(p[0]<720*Z and p[1]<430*Z)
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
NOMB=dict(IT='ITALY',NZ='NEW ZEALAND',CU='CUBA',ID='INDONESIA',CL='CHILE',US='UNITED STATES',UY='URUGUAY',PY='PARAGUAY',JP='JAPAN',PH='PHILIPPINES',PE='PERU',NO='NORWAY',RU='RUSSIA',EG='EGYPT',CA='CANADA',PT='PORTUGAL',AU='AUSTRALIA',ES='SPAIN',VA='THE VATICAN',CN='CHINA',FR='FRANCE',IN='INDIA',PK='PAKISTAN',GB='UNITED KINGDOM',BR='BRAZIL',NL='NETHERLANDS',AR='ARGENTINA',MX='MEXICO',DE='GERMANY',PL='POLAND',BE='BELGIUM',KZ='KAZAKHSTAN',KR='SOUTH KOREA',IE='IRELAND',SE='SWEDEN',SA='SAUDI ARABIA',FI='FINLAND',IS='ICELAND',TH='THAILAND',DK='DENMARK',NP='NEPAL',VN='VIETNAM',GR='GREECE',TR='TURKEY',CH='SWITZERLAND',CD='CONGO',MN='MONGOLIA')
CEN.update(CD=(23.5,-3),SA=(45,24),TH=(101.3,15),KR=(127.9,36.4),VN=(106.8,16.2),UY=(-56,-32.9),PT=(-8.1,39.6),ES=(-3.7,40.2),FR=(2.6,46.6),PL=(19.4,52.1),CH=(8.2,46.8),SE=(16,62.5),BE=(4.6,50.6),PE=(-75,-9.5),IN=(79.5,22.5),PK=(69.5,30),GB=(-2.6,54.4),TR=(35,39),BO=(-64.7,-16.5),NP=(84,28.3),NL=(5.4,52.2),EC=(-78.5,-1.5),MN=(103,46.8),FI=(26,64.5),QA=(51.2,25.3),DZ=(3,28),AR=(-65,-37),BR=(-53,-11),MX=(-102,24),DE=(10.3,51.1),MC=(7.42,43.74),DK=(9.6,56),ZA=(24.5,-29),IE=(-8,53.3))
POSC.update(SE=(15,61),VN=(105.6,20.8),TH=(101.6,15.8),NO=(9.5,61.2),CL=(-71,-30),IT=(11.6,44),JP=(138.3,36.4),NZ=(171,-43.6),AR=(-65,-35),GB=(-1.6,52.9),FI=(26,63.5),DK=(9.2,55.9),ID=(113.5,-0.8),CA=(-107,61.5),AU=(134,-25),US=(-99,40)) if 'POSC' in globals() else None; POSC.update(IN=(79.5,20.5),KZ=(54.5,48.6))
RAD=dict(CD=12,SA=11,TH=7.5,KR=2.8,VN=8,SE=7.5,BE=1.9,PH=8.5,NO=9.5,VA=1.3,MC=1.3,IT=6.5,CU=5.8,CL=19,UY=3.6,JP=8.5,PE=9,FR=6,RU=34,IS=3.8,PT=3.4,EG=6.5,GR=5,NZ=7,ES=6.2,IE=2.8,CH=2.2,IN=14,PK=9,FI=5.5,DZ=11,QA=1.4,BO=7.5,GB=5.4,AU=19,TR=8,BR=20,ID=22,KZ=15,NL=2.3,NP=4.2,AR=16,US=23,CA=24,MX=12.5,DE=4.6,PL=4.6,EC=3.8,MN=11,DK=2.6,CN=22,GT=2.4,ZA=8.5)
CAR=dict(SE=.21,TH=.24,VN=.22,PH=.26,SA=.36,IN=.34,US=.40,CA=.34,BR=.42,AU=.46,CL=.17,ID=.24,JP=.26,NO=.19,IT=.30,NZ=.34,GB=.34,CU=.40,RU=.26,MX=.36,AR=.33,CN=.40,GR=.40,DK=.55,NP=.34)
# ---------- ALMAS: los territorios no se mueven; viaja el alma (bandera, cara y nombre) y pinta el sitio nuevo
import arte as _ar
MV=TL['MV'];VU=TL['VU'];TODOS=next(q['todos'] for q in CH if q.get('todos'))
NOM.update({k:v for k,v in NOMB.items()})
EVT={}
for m in MV: EVT.setdefault(m['a'],[]).append((m['t'],m['d'],m['a'],m['b']));EVT.setdefault(m['b'],[]).append((m['t'],m['d'],m['b'],m['a']))
for m in VU: # en X estaba m.b' (vuelve a Y)
    EVT[m['X']].append((m['t'],m['d'],m['a'],m['X']));EVT[m['Y']].append((m['t'],m['d'],m['b'],m['Y']))
FLY=[dict(s=m['a'],de=m['a'],a=m['b'],t=m['t'],d=m['d'],g=1) for m in MV]+[dict(s=m['b'],de=m['b'],a=m['a'],t=m['t'],d=m['d'],g=1) for m in MV]+[dict(s=m['a'],de=m['X'],a=m['Y'],t=m['t'],d=m['d'],g=0) for m in VU]+[dict(s=m['b'],de=m['Y'],a=m['X'],t=m['t'],d=m['d'],g=0) for m in VU]
AT=.80 # momento del aterrizaje dentro del viaje
def terr(X,t):
    """(alma, vacio 0..1, frente 0..1, segundos desde que llego)"""
    r=(X,0.,1.,99.)
    for T,d,o,n in EVT.get(X,()):
        if t<T: break
        u=(t-T)/d
        if u<AT: r=(o,ss(u/.16),1.,99.)
        else: v=t-T-d*AT; r=(n,0.,cl(v/.75),v)
    return r
LOC_={}
def loc(S,t):
    p=S
    for f in FLY:
        if f['s']==S and t>=f['t']+f['d']*AT and f['t']+f['d']*AT>=LOC_.get(S,-1): p=f['a']
    return p
FLY.sort(key=lambda f:f['t'])
def volando(S,t): return any(f['s']==S and f['t']+f['d']*.10<=t<f['t']+f['d']*AT for f in FLY)
CARAEN={(3,'RU'):(80,62),(15,'RU'):(47,60),(3,'KZ'):(66,48),(6,'NO'):(8.8,61),(6,'SE'):(16.2,62.8),(13,'NO'):(8.8,61),(13,'SE'):(16.2,62.8),(8,'CN'):(104,35),(3,'US'):(-95,37),(14,'US'):(-99,38),(2,'US'):(-99,41),(2,'CA'):(-101,56),(12,'BR'):(-58,-10),(8,'AU'):(134,-24)}
def sitio(X,k=None): return CARAEN.get((k,X)) or POSC.get(X) or CEN[X]
@functools.lru_cache(700)
def oscura(S,n,L_):
    f=_fl(S,n)
    if L_>=8: return f
    q=L_/8; f=f.astype(np.float32); gr=f.mean(2,keepdims=True); return np.ascontiguousarray(((f*(1-.22*(1-q))+gr*.22*(1-q))*(.36+.64*q)).clip(0,255).astype(np.uint8))
MODO={}
def flag_(c,n=600):
    m=MODO.get(c)
    if m is None: return _fl(c,n)
    if m[0]=='hueco': return np.full((40,60,3),(74,62,54),np.uint8)
    return oscura(m[0],300 if n<=300 else 600 if n<=600 else 1200,m[1])
g.flag=flag_
_tn=functools.lru_cache(300)(lambda c:_fl(c,300).reshape(-1,3).mean(0)); g.tono=lambda c:_tn(MODO[c][0]) if c in MODO and MODO[c][0]!='hueco' else _tn(c); _ar.tono=lambda c:np.array(np.minimum(255,g.tono(c)*1.42),float)
@functools.lru_cache(200)
def tres(c):
    f=cv2.resize(_fl(c,300),(60,40),interpolation=cv2.INTER_AREA).reshape(-1,3).astype(np.float32); cv2.setRNGSeed(3); _,l,k=cv2.kmeans(f,3,None,(3,20,1.),2,cv2.KMEANS_PP_CENTERS); o=np.argsort(-np.bincount(l.ravel(),minlength=3)); return [tuple(float(v) for v in k[i][::-1]/255) for i in o]
GENTE=[]
for k,r in enumerate(CH):
    q=dict.fromkeys(l['c'] for l in I if l['r']==k and l['c']!='N')
    for z in(r['c'],r['c2']):
        if z and z[0]!='*': q[z]=None
    GENTE.append(list(q))
I_DATO={l['r']:(l['t'],l['t']+l['d'],CH[l['r']]['c']) for l in I if l['a'].startswith('dato')}
MUNDO=[(l['t']-.3,l['t']+l['d']+.35) for l in I if l['a']=='mundo']
def luz(X,S,t,kr):
    """cuanto brilla un territorio: solo quien habla, o el que acaba de mudarse, o los dos que nombra el narrador"""
    a=0.
    for l in I:
        if l['t']-.3>t: break
        if t>l['t']+l['d']+.5: continue
        w=ss((t-l['t']+.18)/.18)*(1-ss((t-l['t']-l['d']-.08)/.3))
        if l['c']==S: a=max(a,w)
        elif l['c']=='N' and l['a'].startswith('sw') and S in l['a'].split()[1:3]: a=max(a,.8*w)
    if I_DATO.get(kr) and S==I_DATO[kr][2]: a=max(a,.85*ss((t-I_DATO[kr][0])/.2)*(1-ss((t-I_DATO[kr][1])/.3)))
    for T,d,o,n in EVT.get(X,()):
        if T-.3<t<T+d*AT+2.2: a=max(a,ss((t-T+.3)/.3)*(1-ss((t-T-d*AT-1.2)/.9)))
    for p,q in MUNDO:
        if S!=X: a=max(a,.72*ss((t-p)/.5)*(1-ss((t-q)/.4)))
    if t>TODOS-.3 and X in EVT: a=max(a,ss((t-TODOS+.3)/.4)*(1-ss((t-TODOS-4.)/1.)))
    return a
# ---------- camara: solo se mueve en los viajes; mientras hablan, quieta (empuje minimo)
CK=[]
QU=(0,0,-.006,0,0)
def pon_cam(t,lo,la,al,pi,he,du=1.1,dr=QU):
    if CK and t-CK[-1][0]<.2: CK.pop()
    CK.append((t,lo,la,cl(al,.10,2.95),pi*(1-ss((al-.75)/.6)),he*(1-ss((al-1.2)/.6)),du,dr))
def encuadre(X0,otros,k):
    """camara que mete a todos los que hablan en el plano, con el protagonista mas al centro"""
    if X0=='VA': return 9.3,41.6,.52
    P=[]
    for X in dict.fromkeys([X0,*otros]):
        lo,la=sitio(X,k); m=RAD.get(X,4)*(.80 if X==X0 else .55)
        if X=='VA': m=1.
        m=min(m,{'CL':8}.get(X,13)) if X==X0 else min(m,7.5); P.append((lo,la,m))
    l0=P[0][0]; dl=[((p[0]-l0+180)%360-180,p[1],p[2]/max(.35,math.cos(rad(p[1]))),p[2]) for p in P]
    x0=min(a-c for a,b,c,d in dl);x1=max(a+c for a,b,c,d in dl);y0=min(b-d for a,b,c,d in dl);y1=max(b+d for a,b,c,d in dl)
    cy=(y0+y1)/2;ax=rad(x1-x0)/2*math.cos(rad(cy));ay=rad(y1-y0)/2;al=max(ax/.47,ay/.27)
    if al>1.: al=1.+(al-1.)*1.15
    return l0+(x0+x1)/2,cy-min(4,deg(al)*.035),cl(al,.17,2.0)
def mid(X,Y,u): return lonlat(slerp(v3(*sitio(X)),v3(*sitio(Y)),u))
def hablan(k,j,t):
    q=[]
    ls=[l for l in I if l['r']==k]
    for l in ls[j:]:
        w=l['a'].split()
        if l is not ls[j] and w and w[0] in('cam','sw','casa','mundo'): break
        if l['c']!='N': q.append(loc(l['c'],l['t']+.05))
    return q
NOCHE=next(i for i,q in enumerate(CH) if q['h']=='THAT NIGHT')
for k,r in enumerate(CH):
    ls=[l for l in I if l['r']==k]
    if r['c'][0]!='*' and not ls[0]['a'].startswith('cam') and k!=NOCHE:
        X=loc(r['c'],r['t0'])
        if k==0: pon_cam(-1,*encuadre('PK',['IN'],0),12,3,.01)
        elif X=='VA': pon_cam(r['t0']-.3,*encuadre('VA',[],k),10,0,1.2)
        else: a,b,al=encuadre(X,[],k); pon_cam(r['t0']-.3,a,b,al*1.12,12,3,1.2)
    for j,l in enumerate(ls):
        w=l['a'].split()
        if w and w[0]=='cam' and k!=NOCHE:
            X=loc(w[1],l['t']+.1); a,b,al=encuadre(X,hablan(k,j,l['t']),k); pon_cam(l['t']-.85,a,b,al,12,-3 if j%2 else 3,.95)
        elif w and w[0]=='sw':
            m=next(m for m in MV if m['a']==w[1] and m['b']==w[2]); T,d=m['t'],m['d']; dd=math.acos(cl(float(v3(*CEN[w[1]])@v3(*CEN[w[2]])),-1,1)); A_,B_=sitio(w[1],k),sitio(w[2],k); dl_=abs((A_[0]-B_[0]+180)%360-180); al=cl(max(rad(dl_+9)/2*math.cos(rad((A_[1]+B_[1])/2))/.46,rad(abs(A_[1]-B_[1])+9)/2/.21),.42,2.3); al=al if al<.8 else cl(.8+(al-.8)*1.35,.8,2.35)
            if deg(dd)<95: a,b=mid(w[1],w[2],.5); pon_cam(T-.42,a,b-deg(al)*.045,al,4,0,.85)
            else: a,b=mid(w[1],w[2],.27); pon_cam(T-.42 if k else T+.22,a,b,2.0,0,0,.8 if k else .9); a,b=mid(w[1],w[2],.74); pon_cam(T+(.26 if k else .34)*d,a,b,2.0,0,0,(.42 if k else .36)*d)
            a,b,al=encuadre(w[2],hablan(k,j+1,T),k); pon_cam(T+.70*d,a,b,al,12,3,1.15)
        elif w and w[0]=='mundo': pon_cam(l['t']-.3,20 if j else -20,25,2.3,0,0,1.5,(12 if j else 9,0,-.004,0,0))
        elif w and w[0]=='casa': pon_cam(l['t']-.3,35,25,2.35,0,0,1.5,(-3.5,0,-.004,0,0))
CK.sort(key=lambda k:k[0]); CT=[k[0] for k in CK]
def fijo(X,otros,k): a,b,al=encuadre(X,otros,k); return np.array([a,b,math.log(al),12*(1-ss((al-.75)/.6)),0.])
for f in FLY: suena('salta',f['t']); suena('golpe',f['t']+f['d']*AT,.5 if f['t']>TODOS-1 else 1.)
def caja(cx,x,y,w,h,r=24,a=.94):
    for g_,k in((18,.10),(10,.14),(4,.18)): rr(cx,x-g_*.3*Z,y+6*Z-g_*.3*Z,w+g_*.6*Z,h+g_*.6*Z,(r+2)*Z); cx.set_source_rgba(0,.01,.06,k); cx.fill()
    rr(cx,x,y,w,h,r*Z); cx.set_source(lg(0,y,0,y+h,(0,.13,.19,.42,a),(1,.045,.07,.20,a))); cx.fill_preserve(); cx.set_source(lg(x,0,x+w,0,(0,1,.80,.26),(.5,1,1,1),(1,1,.80,.26))); cx.set_line_width(3.4*Z); cx.stroke()
def maleta(cx,x,y,s,a=0.,col=(.80,.33,.16)):
    ink=(.10,.05,.07); cx.save(); cx.translate(x,y); cx.rotate(a); cx.scale(s*Z/100,s*Z/100); cx.set_line_join(ca.LINE_JOIN_ROUND)
    cx.new_path(); cx.arc(0,-44,20,math.pi,0); cx.line_to(20,-34); cx.set_line_width(17); cx.set_source_rgb(*ink); cx.stroke(); cx.arc(0,-44,20,math.pi,0); cx.set_line_width(7); cx.set_source_rgb(.55,.36,.22); cx.stroke()
    rr(cx,-62,-36,124,84,15); cx.set_source(lg(0,-36,0,48,(0,*[min(1,v+.14) for v in col]),(1,*[v*.72 for v in col]))); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(7); cx.stroke()
    for q in(-36,36): cx.rectangle(q-7,-34,14,80); cx.set_source_rgb(.95,.78,.36); cx.fill()
    cx.arc(4,16,13,0,7); cx.set_source_rgb(.35,.75,.95); cx.fill_preserve(); cx.set_line_width(3); cx.set_source_rgb(1,1,1); cx.stroke(); cx.restore()
def _vent(h):
    k=next(i for i,q in enumerate(CH) if q['h']==h); L_=[l for l in I if l['r']==k]; a=next(l['t']+l['d']+2.2 for l in L_ if l['a'].startswith('sw')); b=next((l['t']-.3 for l in L_ if l['a'].startswith('cam')),CH[k]['t1']); return a,b
CLIMA=[(*_vent('HOT AND COLD'),'n'),(*_vent('THE SAUNA'),'n'),(*_vent('DESERT FOR ICE'),'l')]
TIEMBLA=[(l['t']-.1,l['t']+l['d']+.2) for l in I if l['tx'] in('Why is the floor moving?!','It is moving again.')]
ARA=next((l['t'],q_['t1']) for l in I if l['a']=='x' for q_ in [CH[l['r']]])
_rc=np.random.RandomState(3); GO_=_rc.random((190,4))
def clima(cx,t):
    for a,b,k in CLIMA:
        al_=ss((t-a)/.5)*(1-ss((t-b)/.4))
        if al_<=0: continue
        for x,y,v,z in GO_:
            if k=='n': X=((x+.03*math.sin(t*1.3+z*9)+t*.02)%1)*W; Y=((y+t*(.12+.12*v))%1)*H; cx.arc(X,Y,(3+7*z)*Z,0,7); cx.set_source_rgba(1,1,1,.85*al_); cx.fill()
            else: X=((x-t*.10)%1.05)*W; Y=((y+t*(1.3+.7*v))%1)*H; cx.move_to(X,Y); cx.line_to(X-7*Z,Y+(34+26*z)*Z); cx.set_line_width((2+2*z)*Z); cx.set_source_rgba(.78,.90,1,.62*al_); cx.stroke()
def arana(cx,x,y,r,t):
    cx.save(); cx.translate(x,y); cx.scale(r,r); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_line_join(ca.LINE_JOIN_ROUND)
    for s0 in(-1,1):
        for i in range(4):
            q=.22*math.sin(t*9+i*1.7+s0); an=-.75+.5*i; cx.move_to(s0*.3,-.05+.1*i); cx.line_to(s0*(1.0+.1*(i%2)),an-.45+q*.5); cx.line_to(s0*(1.55),an+.25+q); cx.set_line_width(.15); cx.set_source_rgb(.10,.05,.08); cx.stroke()
    cx.arc(0,.1,.72,0,7); cx.set_source(rg(-.2,-.2,.1,.8,(0,.42,.24,.40),(1,.17,.08,.18))); cx.fill_preserve(); cx.set_line_width(.08); cx.set_source_rgb(.08,.04,.07); cx.stroke()
    for s0 in(-1,1): cx.arc(s0*.26,-.08,.24,0,7); cx.set_source_rgb(1,1,1); cx.fill_preserve(); cx.set_line_width(.05); cx.set_source_rgb(.08,.04,.07); cx.stroke(); cx.arc(s0*.26+.05*math.sin(t*3),-.05,.11,0,7); cx.set_source_rgb(.05,.02,.05); cx.fill()
    cx.arc(0,.28,.2,.3,math.pi-.3); cx.set_line_width(.07); cx.stroke(); cx.restore()
VAT=np.array([(0,-.10),(.10,-.42),(.34,-.60),(.60,-.52),(.78,-.62),(.98,-.36),(1.0,-.02),(.86,.10),(.62,.06),(.58,.30),(.30,.36),(.20,.62),(-.12,.70),(-.40,.60),(-.52,.38),(-.80,.34),(-1.,.10),(-.92,-.22),(-.60,-.30),(-.42,-.52),(-.16,-.44)])
def lupa(cx,cam,t,S,L_,zz,rp_,cara_,b):
    """el Vaticano no se ve en el mapa: lupa con su silueta de verdad pintada con el alma que tenga dentro"""
    P,vv=cam.p1(v3(*CEN['VA']))
    if not vv or zz<.02: return None
    R=215*Z*zz; X,Y=P[0]-370*Z,P[1]+120*Z; ang=math.atan2(P[1]-Y,P[0]-X)
    cx.move_to(X+R*math.cos(ang+1.2),Y+R*math.sin(ang+1.2)); cx.line_to(*P); cx.line_to(X+R*math.cos(ang-1.2),Y+R*math.sin(ang-1.2)); cx.close_path(); cx.set_source_rgba(1,.92,.62,.34*zz); cx.fill()
    cx.arc(P[0],P[1],9*Z,0,7); cx.set_source_rgb(1,.84,.25); cx.fill_preserve(); cx.set_source_rgb(.1,.06,.05); cx.set_line_width(3.5*Z); cx.stroke()
    cx.arc(X+7*Z,Y+12*Z,R*1.06,0,7); cx.set_source_rgba(0,0,.05,.40); cx.fill(); cx.arc(X,Y,R,0,7); cx.set_source(rg(X,Y,0,R,(0,.80,.72,.58),(1,.56,.48,.38))); cx.fill()
    cx.save(); cx.arc(X,Y,R,0,7); cx.clip(); q=R*.84
    def sil(): cx.new_path(); [cx.line_to(X+a*q,Y+c*q) for a,c in VAT]; cx.close_path()
    cx.translate(0,7*Z); sil(); cx.set_source_rgba(.16,.10,.08,.6); cx.fill(); cx.translate(0,-7*Z); sil(); cx.save(); cx.clip()
    if S:
        f=oscura(S,600,int(round(L_*8))) if L_<.99 else _fl(S,600); h,w=f.shape[:2]; bb=np.dstack([f,np.full((h,w),255,np.uint8)]).copy(); im=ca.ImageSurface.create_for_data(bytearray(bb.tobytes()),ca.FORMAT_ARGB32,w,h); sc=max(2*q/w,1.34*q/h); cx.translate(X-w*sc/2,Y-h*sc/2); cx.scale(sc,sc); cx.set_source_surface(im); cx.paint()
    else: cx.set_source_rgb(.22,.25,.30); cx.paint()
    cx.restore(); sil(); cx.set_line_join(ca.LINE_JOIN_ROUND); cx.set_source_rgb(*((.10,.06,.05) if L_<.5 else (1,.92,.55))); cx.set_line_width(5*Z); cx.stroke(); cx.restore()
    cx.arc(X,Y,R,0,7); cx.set_source_rgb(.10,.06,.08); cx.set_line_width(19*Z); cx.stroke(); cx.arc(X,Y,R,0,7); cx.set_source(lg(X-R,Y-R,X+R,Y+R,(0,1,.93,.60),(.5,.93,.68,.20),(1,.70,.45,.10))); cx.set_line_width(12*Z); cx.stroke()
    if S and cara_: cara_en(cx,S,X,Y+4*Z,rp_*zz,t,gesto(S,t),b)
    return X,Y,R
def cara_en(cx,c,x,y,R,t,ex,b=(0,.5),alfa=1.):
    X=v3(*CEN.get(c,(0,0))); e=np.array([-X[1],X[0],0]); e/=np.linalg.norm(e); n=np.cross(X,e)
    class Q_: P=X*50
    Q_.pr=staticmethod(lambda Y:(np.stack([x+(np.asarray(Y)@e)*1000,y-(np.asarray(Y)@n)*1000],-1),None)); POS[c]=CEN.get(c,(0,0)); cara(cx,Q_,c,ex,mira(c,t),b[0],b[1],parp(c,t),dict(rpx=R),alfa,1+.03*math.sin(t*2.3)+.08*b[0],1.,.06)
def placa(cx,x,y,S,X,a,s=1.):
    """nombre del alma y, si esta fuera de casa, donde vive ahora"""
    if a<=.02: return
    n=NOM.get(S,S); t1=34*Z*s; fu=S!=X; t2=23*Z*s; m='IN '+NOM.get(X,X) if fu else ''; w=max(ancho(n,t1),ancho(m,t2) if fu else 0)+34*Z*s; h=(82 if fu else 50)*Z*s; x=cl(x,w/2+14*Z,W-w/2-14*Z); y=min(y,H-h-14*Z)
    cx.push_group(); rr(cx,x-w/2,y,w,h,14*Z*s); cx.set_source_rgba(.04,.06,.17,.86); cx.fill_preserve(); cx.set_source_rgba(1,.80,.26,.95) if fu else cx.set_source_rgba(1,1,1,.55); cx.set_line_width(2.6*Z); cx.stroke(); traza(cx,n,x-ancho(n,t1)/2,y+37*Z*s,t1); cx.set_source_rgb(1,1,1); cx.fill()
    if fu: traza(cx,m,x-ancho(m,t2)/2,y+68*Z*s,t2); cx.set_source_rgb(1,.80,.26); cx.fill()
    cx.pop_group_to_source(); cx.paint_with_alpha(a)
def bolita(cx,c,x,y,R):
    S=bola(c,256); cx.arc(x,y,R+3.5*Z,0,7); cx.set_source_rgb(1,1,1); cx.fill(); cx.save(); cx.translate(x-R,y-R); cx.scale(2*R/256,2*R/256); cx.set_source_surface(S); cx.get_source().set_filter(ca.FILTER_BEST); cx.paint(); cx.restore()
def rotulo_viaje(cx,m,t):
    """los nombres de los sitios no se mueven; las bolas (almas) cruzan de uno a otro"""
    T,d=m['t'],m['d']; u=(t-T)/d; k=back((t-T+.30)/.3)*(1-ss((t-T-d-.55)/.25))
    if t<T-.3 or k<=.01: return
    a,b=NOM[m['a']],NOM[m['b']]; tam=44*Z; wa,wb=ancho(a,tam),ancho(b,tam); R=44*Z; g=150*Z; w=wa+wb+4*R+g+150*Z; x0=W/2-w/2; y=H-196*Z+(1-k)*290*Z; caja(cx,x0,y-64*Z,w,128*Z,28)
    xa=x0+34*Z+R; xb=x0+w-34*Z-R; q=s5((u-.10)/.70); traza(cx,a,xa+R+20*Z,y+16*Z,tam); cx.set_source_rgb(1,1,1); cx.fill(); traza(cx,b,xb-R-20*Z-wb,y+16*Z,tam); cx.set_source_rgb(1,1,1); cx.fill(); mx=xa+R+20*Z+wa+(xb-R-20*Z-wb-(xa+R+20*Z+wa))/2; cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_line_join(ca.LINE_JOIN_ROUND)
    for s_,yy in((1,-15),(-1,15)):
        L_=48*Z; Y=y+yy*Z; cx.move_to(mx-s_*L_,Y); cx.line_to(mx+s_*L_,Y); cx.move_to(mx+s_*(L_-15*Z),Y-12*Z); cx.line_to(mx+s_*L_,Y); cx.line_to(mx+s_*(L_-15*Z),Y+12*Z); cx.set_source_rgb(1,.80,.26); cx.set_line_width(7.5*Z); cx.stroke()
    ar=ss(math.sin(math.pi*q)*5)*112*Z; bolita(cx,m['a'],xa+(xb-xa)*q,y-ar,R); bolita(cx,m['b'],xb+(xa-xb)*q,y+ar,R)
def alma_pos(f,u,cam,cl_=.0):
    k=cl((u-.10)/(AT-.10)); e=k*k*(3-2*k); A,B=v3(*sitio(f['de'])),v3(*sitio(f['a'])); w=math.acos(cl(float(A@B),-1,1)); X=slerp(A,B,e); d_=np.cross(A,B); n_=np.linalg.norm(d_); d_=d_/n_ if n_>1e-6 else np.array([0,0,1.]); la=rad(5 if w>.5 else 9*w)*math.sin(math.pi*e); X=X*math.cos(la)-d_*math.sin(la); h=(.10+.16*min(1,w))*math.sin(math.pi*e)*min(1.4,cam.al); return X*(1+h),k,e
def alma(cx,cam,f,t,lup):
    u=(t-f['t'])/f['d']
    if not 0<u<AT+.03: return
    c=f['s']; X,k,e=alma_pos(f,u,cam); p,v=cam.p1(X); gr=f['g']; R0=(100 if gr else 62)*Z*min(1.,.62+.38*cam.al)
    def en(u_):
        Y,k_,e_=alma_pos(f,u_,cam); q,v_=cam.p1(Y); q=np.array(q,float)
        if lup:
            if f['de']=='VA': q=q+(np.array(lup[:2])-q)*(1-ss(k_/.45))
            if f['a']=='VA': q=q+(np.array(lup[:2])-q)*ss((k_-.55)/.45)
        return q,v_
    p,v=en(u)
    if not v: return
    z=back(u/.13)*(1-.45*ss((u-AT+.10)/.10)); R=R0*z*(1+.16*math.sin(math.pi*k)); col=tres(c); N_=22; pts=[]
    for i in range(N_+1):
        u_=u-i*.0125
        if u_<.10: break
        q,w_=en(u_)
        if not w_: break
        pts.append(q)
    if len(pts)>2:
        P=np.array(pts); T_=np.gradient(P,axis=0); T_/=np.linalg.norm(T_,axis=1,keepdims=True)+1e-6; Nn=np.stack([-T_[:,1],T_[:,0]],1); an=R*.80*(1-np.linspace(0,1,len(P)))**.8
        for j,cc in enumerate(((1,1,1),*col)):
            a0,a1=((-1.12,1.12) if j==0 else (-1+(j-1)*2/3,-1+j*2/3)); A_=P+Nn*(an*a0)[:,None]; B_=P+Nn*(an*a1)[:,None]; cx.move_to(*A_[0]); [cx.line_to(*q) for q in A_[1:]]; [cx.line_to(*q) for q in B_[::-1]]; cx.close_path(); cx.set_source(lg(P[0][0],P[0][1],P[-1][0],P[-1][1],(0,*cc,.92 if j else .55),(1,*cc,0))); cx.fill()
        r=np.random.RandomState(sum(map(ord,c)))
        for i in range(18): q=P[r.randint(len(P))]+(r.rand(2)-.5)*R*2.2; s=(3+5*r.rand())*Z*(.6+.4*math.sin(t*20+i)); cx.arc(*q,s,0,7); cx.set_source_rgba(1,.97,.75,.85); cx.fill()
    cx.arc(*p,R*1.65,0,7); cx.set_source(rg(p[0],p[1],R*.8,R*1.65,(0,1,.95,.6,.55),(1,1,.9,.5,0))); cx.fill(); bola_cara(cx,c,p[0],p[1],R,t,tuple(EX['susto' if u<.2 else 'alucina']))
    if u<.42 and gr: x=(u*f['d'])/.6; polvo(cx,*en(.1)[0],x,24,4)
def mapa(t,q,kr,r,sh=0.,lado=None):
    cam=Cam(q[0],q[1],math.exp(q[2]),q[3],q[4],sh*math.sin(t*83),sh*math.cos(t*71)); al=cam.al; k=cl((math.log(al)-math.log(.004))/(math.log(.4)-math.log(.004))); E.ex=(1.6+6*k*k)*(1-ss((al-.5)/.42))/6371000; E.ex=0 if E.ex*6371000<.05 else E.ex; E.hm=4900.; E.sol=sol_t(q); E.rot=t*.0006; E.noche=0
    F=espacio(cam,t); globo(F,cam,.16*ss((al-.5)/.7)); l,uu=habla(t); l_ok=l and not l.get('mudo'); MODO.clear(); PZ=[]; pd=cam.P/cam.d; lim=math.acos(min(1,1/cam.d)); ES_={}
    for X in g.G:
        if X in('VA','MC','SM','LI'): continue
        cx_=v3(*g.G[X]['c'])
        if X in RAD and math.acos(cl(float(v3(*CEN[X])@pd),-1,1))-rad(RAD[X]*1.4)>lim: continue
        if X not in RAD and math.acos(cl(float(cx_@pd),-1,1))-rad(14)>lim: continue
        S,vac,fr,v=terr(X,t); L_=luz(X,S,t,kr); hab=l_ok and l['c']==S; s=dict(h=.0003 if al>.9 else 0.,onda=9.,alfa=1.,borde=1.5 if L_<.5 else 2.4,brillo=.12*L_)
        if hab: s['halo']=(120,225,255,.55*L_)
        elif v<1.6: s['halo']=(90,205,255,.8*math.exp(-v*1.5))
        PZ.append((L_,X,S,vac,fr,s)); ES_[X]=(S,vac,fr,L_)
    PZ.sort(key=lambda a:(a[0]>.3,a[0],-RAD.get(a[1],3)))
    for L_,X,S,vac,fr,s in PZ:
        n=int(round(L_*8))
        if vac<1 and fr>=1:
            MODO[X]=(S,n); pais(F,cam,X,s)
            if vac>0: MODO[X]=('hueco',); pais(F,cam,X,{**s,'alfa':vac})
        elif vac>=1: MODO[X]=('hueco',); pais(F,cam,X,s)
        else: MODO[X]=('hueco',); pais(F,cam,X,{**s,'brillo':0,'halo':(90,205,255,.8*math.exp(-v*2.5))}); MODO[X]=(S,n); pais(F,cam,X,{**s,'onda':max(.012,eo(fr)*rad(RAD.get(X,8)*2.1)),'ori':sitio(X,kr),'luz':(150,215,255)})
        MODO.pop(X)
    CS,cx=lienzo(); S2,c2=lienzo(); PL=[]; todos=r['c'][0]=='*' or t>TODOS-1
    for L_,X,S,vac,fr,s in PZ:
        away=S!=X; gente=S in GENTE[kr] or X in GENTE[kr] and away
        if not(gente or away or (todos and X in EVT)): continue
        if vac>.5 or fr<.35: continue
        lo,la=sitio(X,kr); P,vv=cam.p1(v3(lo,la)); 
        if not vv or not(-60*Z<P[0]<W+60*Z and -60*Z<P[1]<H+60*Z): continue
        rn=rad(RAD.get(X,4))*CAR.get(X,.42)*cam.px; ha=l_ok and l['c']==S; b=boca_(l,uu) if ha else (0,.5); rp=cl(rn,(46 if gente and S in GENTE[kr] else 22)*Z,165*Z)
        if not gente and rn<20*Z: continue
        Xn=v3(lo,la); dv=cam.P-Xn; nv_=float(dv@Xn/np.linalg.norm(dv))
        if nv_<(.12 if gente else .34): continue
        rp*=(1+.10*b[0])*(back((fr-.35)/.4) if fr<1 else 1)*(1+.06*L_); MODO[X]=(S,8); al_=ss((fr-.35)/.2)*(1-vac*2 if vac<.5 else 0)
        cara_en(cx,S,P[0],P[1],rp,t,gesto(S,t,'feliz') if L_>.2 else gesto(S,t,'listo'),b,al_*(1. if gente or L_>.3 else .72))
        if S in GENTE[kr] and al<2.1 and al_>.5: 50*Z<P[0]<W-50*Z and 40*Z<P[1]<H-60*Z and PL.append((bool(ha),P[0],P[1]+rp*.98+6*Z,S,X))
    MODO.clear(); lup=None
    if al<1.05 and lado is None: 
        zl=0.
        for i,q_ in enumerate(CH):
            if q_['c']=='VA' : zl=max(zl,ss((t-q_['t0']-.1)/.35)*(1-ss((t-q_['t1']+.35)/.3)))
        ult=I[-1]; zl=max(zl,ss((t-ult['t']+.1)/.4) if ult['c']=='RU' else 0)
        S,vac,fr,v=terr('VA',t); L_=luz('VA',S,t,kr); ha=l_ok and l['c']==S; b=boca_(l,uu) if ha else (0,.5); lup=lupa(c2,cam,t,None if vac>.5 else S,L_,zl,(100+10*b[0])*Z,vac<.5,b)
        if lup and zl>.9 and vac<.1 and v>.3: PL.append((True,lup[0],lup[1]+lup[2]+16*Z,S,'VA'))
    # leyendas de cada alma: primero quien habla, sin pisarse
    PL.sort(key=lambda a:-a[0]); ocup=[]; enviaje=any(f['t']-.2<t<f['t']+f['d']*AT+.5 for f in FLY)
    if not enviaje or True:
        for ha,x,y,S,X in PL:
            v=terr(X,t)[3]; a=ss((v-.6)/.3)*(1-ss((terr(X,t)[1])*3)); w=150*Z
            if any(abs(x-p)<290*Z and abs(y-q)<84*Z for p,q in ocup): continue
            ocup.append((x,y)); placa(c2,x,y,S,X,a*(1. if ha else .82),1. if ha else .84)
    for f in FLY:
        x=t-f['t']-f['d']*AT; y=t-f['t']
        if -.05<y<1.: P_,vv=cam.p1(v3(*sitio(f['de'],kr))); vv and f['g'] and onda3(cx,cam,v3(*sitio(f['de'],kr)),y/.9,max(3,RAD[f['de']]*1.3),(1,.9,.5))
        if 0<x<1.4:
            P_,vv=cam.p1(v3(*sitio(f['a'],kr)))
            if lup and f['a']=='VA': P_=np.array(lup[:2]); vv=True
            elif vv: onda3(cx,cam,v3(*sitio(f['a'],kr)),x/.9,max(3,min(15,RAD[f['a']]*1.2)))
            if vv: chispas(c2,P_[0],P_[1],x/.65,26 if f['g'] else 12,5,tuple(tres(f['s']))+((1,1,1),),360 if f['g'] else 190)
    for f in FLY: alma(c2,cam,f,t,lup)
    mezcla(F,CS); 
    if al>.25: F[:]=cv2.add(F,cv2.convertScaleAbs(rayos(t),alpha=.22+.4*ss((al-.6)/.8)))
    brillo_(F)
    return F,S2,c2,cam
def cuadro(t):
    r=cap_en(t); kr=CH.index(r); sh=0
    for f in FLY:
        x=t-f['t']-f['d']*AT; sh+=(7 if f['g'] else 2.5)*(1-x/.3)**2 if 0<x<.3 else 0
    for a_,b_ in TIEMBLA: sh+=9*ss((t-a_)/.2)*(1-ss((t-b_)/.3))
    qp=0
    if r['h']=='THAT NIGHT':
        casa=next(l for l in I if l['a']=='casa'); qp=ss((t-r['t0']+.05)/.4)*(1-ss((t-casa['t']+.15)/.45))
    if qp>.001:
        # llamada: pantalla partida, camaras quietas
        A=mapa(t,fijo('IN',[],kr)+[0,0,-.003*(t-r['t0']),0,0],kr,r,0,0); mezcla(A[0],A[1]); B=mapa(t,fijo('NZ',[],kr)+[0,0,-.003*(t-r['t0']),0,0],kr,r,0,1); mezcla(B[0],B[1]); h=W//2; F=np.concatenate([A[0][:,W//4:W//4+h],B[0][:,W//4:W//4+h]],1)
        nk=.34; F=cv2.addWeighted(F,1-nk,cv2.merge([np.full((H,W),46,np.uint8),np.full((H,W),18,np.uint8),np.full((H,W),8,np.uint8)]),nk,0); cv2.line(F,(h+int(46*Z),0),(h-int(46*Z),H),(255,255,255),int(16*Z),cv2.LINE_AA); cv2.line(F,(h+int(46*Z),0),(h-int(46*Z),H),(66,204,255),int(8*Z),cv2.LINE_AA)
        if qp<1: N=mapa(t,cam_t(t),kr,r,sh); mezcla(N[0],N[1]); dy=int((1-qp)*H); G_=N[0]; G_[dy:]=F[:H-dy]; F=G_
        S2,c2=lienzo(); cam=None
    else: F,S2,c2,cam=mapa(t,cam_t(t),kr,r,sh)
    clima(c2,t)
    if cam and (ARA[0]-2.6<t<ARA[1]-.2 or any(l_['tx'].startswith('The spider has') and l_['t']-.3<t<l_['t']+l_['d']+.2 for l_ in I)):
        P_,ok=cam.p1(v3(*sitio(loc('GB',t),kr))); rG=rad(RAD['AU'])*cam.px
        if ok: arana(c2,P_[0]+rG*.42,P_[1]-rG*.50,min(120*Z,rG*.26)*back((t-(ARA[0]-2.6))/.3 if t<ARA[1] else 1),t)
    for m in MV:
        if m['t']-.35<t<m['t']+m['d']+.9: rotulo_viaje(c2,m,t)
    # contador
    MOVS=[m['t']+m['d']*AT for m in MV]; n=sum(1 for x in MOVS if t>x); ult=max([x for x in MOVS if t>x],default=-9); tit=next(z for z in I if z['a']=='titulo'); ta=tit['t']+tit['d']*.55; oc=1-ss((t-ta+.3)/.2)*(1-ss((t-tit['t']-tit['d']-.5)/.2))
    if n and t<TODOS+.3 and oc>.02:
        a=back((t-MOVS[0])/.3)*oc; w,h=330*Z,128*Z; x,y=W-w-36*Z,34*Z; c2.save(); c2.translate(x+w,y); c2.scale(a,a); c2.translate(-w,0); caja(c2,0,0,w,h); maleta(c2,72*Z,72*Z,80,0); traza(c2,'SWAPS',155*Z,40*Z,28*Z,tr=1*Z); c2.set_source_rgb(1,1,1); c2.fill(); pu=1+.25*math.exp(-(t-ult)*5); s=str(n); c2.translate(210*Z,86*Z); c2.scale(pu,pu); traza(c2,s,-ancho(s,70*Z)/2,25*Z,70*Z); c2.set_source_rgb(1,.80,.26); c2.fill(); c2.restore()
    mezcla(F,S2); F=cv2.multiply(F,VIG,scale=1/255)
    if kr and r['h']: s=r['h']; texto(F,t-r['t0']-.3,s,W/2/Z,132,min(112,1050/ancho(s,1.)),'oro',2.3,-.015)
    for z in I:
        if abs(z['t']-t)>12: continue
        if z['a']=='titulo': a=z['t']+z['d']*.55; texto(F,t-a,'WHAT IF WE ALL',W/2/Z,170,150,'blanco',z['t']+z['d']+.5-a,0); texto(F,t-a-.3,'SWAP PLACES?',W/2/Z,330,170,'oro',z['t']+z['d']+.2-a,-.02)
        if z['a'].startswith('dato'): s=z['a'][5:]; texto(F,t-z['t']-.1,'TRUE FACT',W/2/Z,130,84,'blanco',z['d']-.1); texto(F,t-z['t']-.35,s,W/2/Z,250,min(116,1080/ancho(s,1.)),'oro',z['d']-.1,-.02)
    return F
if __name__=='__main__':
    if sys.argv[1]=='f':
        import time; os.makedirs('/dev/shm/stm',exist_ok=True)
        for a in sys.argv[2:]: z=time.time(); cv2.imwrite(f'/dev/shm/stm/{float(a):07.2f}.jpg',cuadro(float(a)),[1,90]); print(a,round(time.time()-z,1),flush=True)
    elif sys.argv[1]=='ev': json.dump(dict(EV=EV,CK=[k[0] for k in CK],FIN=FIN),open('ev.json','w')); print({k:len(v) for k,v in EV.items()},len(CK))
    else:
        import subprocess; a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf',os.environ.get('CRF','19'),'-maxrate','4900k','-bufsize','9800k','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(cuadro(i/60).tobytes()); (i%30==0) and print(i,flush=True)
        p.stdin.close(); p.wait()
