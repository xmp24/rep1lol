# director de «What if your country doubled in size?»: globo 2K, una sola bandera que crece, saltos, vecinos por los aires
from arte import *
import bisect
from guion import AR as AREA, NOM
LG=os.environ.get('LG','en'); TL=json.load(open('tl.json')); I=TL['I']; CH=TL['CH']; FIN=TL['FIN']; VO=json.load(open(f'vo_{LG}.json')); IT=[l['t'] for l in I]
EV={}      # sonidos para la mezcla
def suena(n,t,g=1.): EV.setdefault(n,[]).append((round(t,3),g))
R2=math.sqrt(2); TIERRA=148.94e6
RO=dict(FR=5.2,ES=5.2,CA=24,RU=32,MC=1.35,VA=1.35,BR=20,DE=4.4,GB=5.4,IN=15,US=23,ID=22,AU=19,JP=9.5)
CEN=dict(FR=(2.6,46.6),ES=(-3.6,40.2),CA=(-98,60),RU=(96,62),MC=(7.42,43.74),VA=(12.45,41.9),BR=(-53,-11),DE=(10.3,51.1),GB=(-2.6,54.4),IN=(79.5,22.5),US=(-99,40),ID=(117.5,-2.2),AU=(134,-25.5),JP=(137.8,37.4))
PEQ=('MC','VA')
# ---------- rejilla de crecida (una bandera que inunda la tierra por distancia)
LAND=cv2.imread('tierra.png',0); IDS=cv2.imread('ids.png',cv2.IMREAD_UNCHANGED); KID=json.load(open('ids.json')); KID=KID if isinstance(KID,list) else list(KID)
DW,DH=2048,1024; I2=IDS[1::2,1::2]; L2=cv2.resize(LAND,(DW,DH),interpolation=cv2.INTER_AREA)>110; L2|=I2>0
_la=np.radians(90-(np.arange(DH)+.5)*180/DH); _lo=np.radians(-180+(np.arange(DW)+.5)*360/DW); XG=np.stack([np.cos(_la)[:,None]*np.cos(_lo),np.cos(_la)[:,None]*np.sin(_lo),np.repeat(np.sin(_la)[:,None],DW,1)],-1).astype(np.float32); A2=np.broadcast_to((6371.0088**2*(2*np.pi/DW)*(np.pi/DH)*np.cos(_la))[:,None],(DH,DW))
CON=dict(EU='FR ES PT AD MC IT VA SM MT CH LI AT DE LU BE NL GB IE DK NO SE FI EE LV LT PL CZ SK HU SI HR BA RS ME XK AL MK GR BG RO MD UA BY IS RU',NA='US CA MX GT BZ SV HN NI CR PA CU JM HT DO BS GL',SA='CO VE GY SR GF EC PE BR BO PY CL AR UY',AS='IN PK NP BT BD LK MM TH LA KH VN MY SG ID BN PH CN MN KP KR JP TW KZ KG TJ UZ TM AF IR IQ SY LB IL PS JO SA YE OM AE QA BH KW TR GE AM AZ CY TL MV RU')
CONT=dict(MC='EU',VA='EU'); [CONT.__setitem__(l['h'],l[k].split(':')[2]) for l in I for k in('a','b') if k in l and str(l[k]).startswith('llena') and l[k].split(':')[2]!='*']
@functools.lru_cache(4)
def campo(c):
    f=f'/dev/shm/campo_{c}.npz'
    if os.path.exists(f):
        try: z=np.load(f); return z['d'],z['s'],z['a']
        except Exception: pass
    from scipy.spatial import cKDTree
    g=v3(*CEN[c]).astype(np.float32)
    if c in PEQ: d=np.arccos(np.clip(XG@g,-1,1))*6371
    else:
        k=KID.index(c)+1; m=I2==k; m&=(XG@g)>math.cos(rad(RO[c]*(1.5 if c in('FR','ES','DE','GB') else 3.2))); b=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8))>0); q,_=cKDTree(XG[b]).query(XG.reshape(-1,3),workers=-1); d=(2*np.arcsin(np.minimum(1,q/2))*6371).reshape(DH,DW); d[m]=0
    d=d.astype(np.float32)
    if c in CONT:
        z=CON[CONT[c]].split(); m=np.isin(I2,[KID.index(k)+1 for k in z if k in KID]); lo=np.degrees(_lo)[None]
        if CONT[c]=='EU': m&=~((I2==KID.index('RU')+1)&((lo>60)|(lo<-100)))
        if CONT[c]=='AS': m&=~((I2==KID.index('RU')+1)&((lo<60)&(lo>-100)))
        if CONT[c]=='EU': m&=(np.degrees(_la)[:,None]>34)&(lo>-26)
        m=cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))>0; M=d[m&L2].max(); d=np.where(m,d,d+M+200)
    o=np.argsort(d[L2]); s=d[L2][o]; a=np.cumsum(A2[L2][o]); a*=TIERRA/a[-1]; n=np.linspace(0,len(s)-1,6000).astype(int); d,s,a=np.ascontiguousarray(d.astype(np.float32)),s[n].astype(np.float32),a[n].astype(np.float64); np.savez(f,d=d,s=s,a=a); return d,s,a
def radio(c,m):
    d,s,a=campo(c); A=AREA[c]*m
    if A>=TIERRA*.985: return float(s[-1])+600
    if c in PEQ: return max(float(np.interp(A,a,s)),math.sqrt(A/math.pi)) if A>3e4 else math.sqrt(A/math.pi)
    return float(np.interp(max(A,AREA[c]*1.02),a,s))
BM=np.zeros((H,W),np.uint8)
def mancha(F,c,Dk,semi,alfa=1.,todo=False):
    d=np.zeros((DH,DW),np.float32) if todo else campo(c)[0]; f=flag(c,1200 if semi>.5 else 600); lo,la=CEN[c]; pk=6371*max(.0004,1./1568)  # suavidad ~ px
    L.mancha(f4(LLB),u8(LAND),LAND.shape[1],LAND.shape[0],f4(d),DW,DH,cf(1e5 if todo else Dk),cf(max(1.5,Dk*.004)),cf(0 if todo else min(140.,Dk*.10)),u8(f),f.shape[1],f.shape[0],cf(rad(lo)),cf(rad(la)),cf(semi),cf(alfa),f4(SHB),W,H,u8(F),u8(BM))
def canto(F,t):
    """borde dorado de la mancha"""
    m=cv2.threshold(BM,110,255,cv2.THRESH_BINARY)[1]
    if not m.any(): return
    c,_=cv2.findContours(m,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE); c=[q for q in c if len(q)>26]; cv2.polylines(F,c,True,(18,12,10),max(1,int(4*Z)),cv2.LINE_AA); cv2.polylines(F,c,True,(235,245,255),max(1,int(1.6*Z)),cv2.LINE_AA)
# ---------- historia de cada capítulo
def it(id): return next(l for l in I if l['id']==id)
class Cap: pass
CP={}
for k,h in enumerate(CH):
    c=h['h']
    if c in('*','X','**'): continue
    C_=Cap(); C_.c=c; C_.t0,C_.t1=h['t0'],h['t1']; C_.L=[l for l in I if l['h']==c]; C_.alza=None; C_.salto=None; C_.modo=None; C_.fill=[]; C_.v=[]; C_.prev=CH[k-1]['h'] if k else None; m0=1.
    for l in C_.L:
        if 'v' in l: C_.v+=l['v'].split()
        for q,o in(('a',l.get('o',.55)),('b',l.get('o2',.6))):
            if q not in l: continue
            z=l[q].split(':'); T=l['t']+l['d']*o; fin=l['t']+l['d']+l.get('tras',.12)
            if z[0]=='alza': C_.alza=l['t']+.25; suena('alza',C_.alza)
            if z[0]=='salta': C_.salto=T+(.18 if l['d']<1.2 else 0); C_.modo=z[1]; m0=2.; suena('salto',C_.salto,{'mini':.5}.get(z[1],1)); suena('cae',C_.salto+.85,{'mini':.4}.get(z[1],1))
            if z[0]=='llena':
                m1=float(z[1]); m1=TIERRA/AREA[c]*1.02 if z[2]=='*' else m1; T=l['t']+l['d']*(l.get('o',.10) if q=='a' else o); fin_=l['t']+l['d']*l['o2']-.1 if q=='a' and 'b' in l else fin; C_.fill.append((T,max(T+1.0,fin_-.15),m0,m1,z[2])); m0=m1; suena('llena',T,max(.8,fin_-T))
            if z[0]=='dobla':
                n=int(z[1]); m1=2.**n; C_.fill.append((l['t']+.35 if c!='VA' or n>4 else l['t']+1.6,fin-.1,m0,m1,'*' if n>=26 else 'd')); m0=m1; suena('llena',l['t']+.35,fin-l['t']-.4)
    C_.fini=C_.fill[-1][1] if C_.fill else 1e9; CP[c]=C_
CI=[c['t0'] for c in CH]
def cap_en(t): return CH[max(0,bisect.bisect_right(CI,t)-1)]['h']
AIRE=.85
def mult(C_,t):
    m=1.
    if C_.salto and t>C_.salto: m=1+ss((t-C_.salto)/AIRE)
    for a,b,x,y,_ in C_.fill:
        if t>=a: u=s5((t-a)/(b-a)); m=math.exp(math.log(x)*(1-u)+math.log(y)*u)
    return m
# ---------- cámara: t lon lat alt pitch heading | dur | deriva/s
CK=[]
def pon_cam(t,lo,la,al,pi,he,du=1.1,dr=(0,0,-.02,0,3)):
    if CK and t-CK[-1][0]<.25: CK.pop()
    CK.append((t,lo,la,cl(al,.12,2.95),pi*(1-ss((al-.75)/.6)),he*(1-ss((al-1.2)/.6)),du,dr))
CENC=dict(EU=(17,54,1.02),NA=(-97,44,1.62),SA=(-60,-17,1.55),AS=(92,36,1.85))
def camaras():
    pon_cam(TL['I'][0]['t']-1.2,20,18,2.75,0,0,.01,(-16,0,-.012,0,0));
    for l in I:
        if l['h']=='*' and l['id']=='h2': pon_cam(l['t']-.2,-60,22,1.75,0,0,1.6,(17,-.8,-.01,0,0))
        if l['h']=='*' and l['id']=='h3': pon_cam(l['t']-.2,30,34,2.35,0,0,1.5,(-13,0,.0,0,0))
    s=1
    for h in CH:
        if h['h'] not in CP: continue
        C_=CP[h['h']]; c=C_.c; lo,la=CEN[c]; r=rad(RO[c])*4.03; r=min(r,1.55); s=-s; he=14*s; pon_cam(C_.t0-.25,lo,la-RO[c]*.10,r*1.12,40,he,1.35,(0,0,-.022,0,-3.2*s)); ult=C_.t0
        for l in C_.L:
            t=l['t']; f=next((z for z in C_.fill if t<=z[0]<=t+l['d']+l.get('tras',0)),None)
            if l.get('a','').startswith('salta'): pon_cam(C_.salto-.55,lo,la,r*(1.62 if c not in PEQ else 1.1),30,-he*.3,.75,(0,0,.0,0,2*s))
            elif f and c=='VA' and f[3]<2e6: pon_cam(t-.1,lo,la,.30 if f[3]<2000 else .34,36,he*.6,.9,(0,0,-.01,0,4*s))
            elif f:
                for z in C_.fill:
                    if not t<=z[0]<=t+l['d']+l.get('tras',0): continue
                    if z[4]=='*': dv=-1 if s>0 else 1; pon_cam(z[0]-.1,lo-dv*30,la*.6,2.62,0,0,1.7,(dv*15,(-la*.035),-.004,0,0))
                    elif z[4]=='d' or AREA[c]*z[3]<3e6: rr_=radio(c,z[3])/6371; pon_cam(z[0]-.1,lo,la,cl(rr_*4.6,.34,1.6),24,he*.4,1.3,(0,0,-.012,0,3*s))
                    else: q=CENC[z[4]]; pon_cam(z[0]-.1,q[0],q[1],q[2],10,0,1.6,(.6*s,0,-.014,0,1.2*s))
            elif l.get('p')=='x2': pon_cam(t-.15,lo,la,r*1.5,14,-he*.6,1.0,(0,0,-.03,0,-3*s))
            elif l.get('p')=='gira': pon_cam(t-.15,lo,la-RO[c]*.05,r*(1.25 if C_.salto and t>C_.salto else .92),44,he+30*s,1.1,(0,0,-.02,0,5*s))
    for h in CH:
        if h['h']=='X':
            t=h['t0']; g=lambda i:it(i)['t']; pon_cam(t-.2,-40,24,2.6,0,0,1.6,(15,0,-.02,0,0)); pon_cam(g('w2')-.1,6,38,1.55,6,0,1.4,(3,.5,-.02,0,1)); T=g('w2')+it('w2')['d']
            for i,(k,lo,la,al) in enumerate((('x1',4,47,.62),('x2',-2,53,.66),('x3',104,34,1.15),('x4',-101,26,1.0),('x5',11,50,.70),('y1',7.6,44.4,.42))): pon_cam(g(k)-.22,lo,la,al,30,(-12 if i%2 else 12),.75,(0,0,-.05,0,5 if i%2 else -5))
            pon_cam(g('w4')-.2,-30,14,2.5,0,0,1.5,(20,0,-.01,0,0)); pon_cam(g('x6')-.2,-99,40,1.05,26,8,.9,(0,0,-.04,0,-4)); pon_cam(g('y2')-.2,79,22,.95,28,-10,1.0,(0,0,-.03,0,4)); pon_cam(g('w6')-.1,70,20,2.2,0,0,1.6,(-14,0,.02,0,0))
        if h['h']=='**': pon_cam(h['t0']-.1,-30,20,2.75,0,0,1.6,(18,0,-.01,0,0))
    CK.sort(key=lambda k:k[0]); N=[]
    for i,k in enumerate(CK):  # nada quieto más de ~4 s
        N.append(k); d=(CK[i+1][0] if i+1<len(CK) else FIN)-k[0]
        if d>5.2 and k[3]<1.4:
            n=int(d//3.9)
            for j in range(1,n+1):
                if d*j/(n+1)+1.<d: N.append((k[0]+d*j/(n+1),k[1],k[2],k[3]*(.84 if j%2 else 1.06),k[4]*(1.1 if j%2 else .8),k[5]+(26 if j%2 else -20),1.3,(k[7][0],k[7][1],-.02,0,-k[7][4])))
    CK[:]=N
camaras(); CT=[k[0] for k in CK]
def cam_t(t):
    def base(i): k=CK[i]; d=max(0,t-k[0]); w=k[7]; return np.array([k[1]+w[0]*d,k[2]+w[1]*d,math.log(k[3])+w[2]*d,k[4]+w[3]*d,k[5]+w[4]*d],float)
    def val(i,n=0):
        a=base(i); k=CK[i]
        if i==0 or t>=k[0]+k[6] or n>3: return a
        b=val(i-1,n+1); u=s5((t-k[0])/k[6]); dl=(a[0]-b[0]+180)%360-180; dh=(a[4]-b[4]+180)%360-180; b=b.copy(); b[0]=a[0]-dl; b[4]=a[4]-dh; r=b+(a-b)*u; dd=math.acos(cl(float(v3(a[0],a[1])@v3(b[0],b[1])),-1,1)); hu=cl(math.log(max(1,(dd*1.0+.02)/max(math.exp(a[2]),math.exp(b[2])))),0,1.6); r[2]+=hu*math.sin(math.pi*u); return r
    r=val(max(0,bisect.bisect_right(CT,t)-1)); r[2]=min(r[2],math.log(2.95)); return r
# ---------- voces y gestos
def habla(t):
    i=bisect.bisect_right(IT,t)-1
    if i<0: return None,0
    l=I[i]; u=t-l['t']; return (l,u) if u<l['d'] else (None,0)
def boca_(l,u):
    e=VO[l['id']]['env']; a=int(u*60); f=lambda j:e[min(max(j,0),len(e)-1)]; b=(f(a)+f(a+1)+f(a-1)+f(a+2)+f(a-2))/5; return cl(b*1.1-.08),.30+.65*(.5+.5*math.sin(u*9.3))
def gesto(c,t):
    """expresión con mezcla de .2 s"""
    K=[(-9,'feliz')]
    for l in I:
        if l['t']>t+.1: break
        if l['c']==c and 'x' in l: K+=[(l['t']-.08,l['x']),(l['t']+l['d']+1.2,'listo')]
    C_=CP.get(cap_en(t))
    if C_ and C_.c==c:
        if C_.salto: K+=[(C_.salto-.45,'sorpresa'),(C_.salto,'alucina'),(C_.salto+AIRE,'miedo'),(C_.salto+AIRE+.5,'feliz')]
        for f in C_.fill: K.append((f[0],'alucina')); K.append((f[1]+.2,'listo'))
    K=sorted([k for k in K if k[0]<=t],key=lambda z:z[0]); a=np.array(EX[K[-1][1]],float)
    if len(K)>1: u=eo((t-K[-1][0])/.2); a=np.array(EX[K[-2][1]])*(1-u)+a*u
    return tuple(a)
def mira(c,t): h=sum(map(ord,c)); q=t*.8+h*.37; s=math.floor(q); r=lambda n,k:math.sin(n*12.9898+k*78.233+h)*43758.5453%1*2-1; f=eo((q-s)/.12); return .6*(r(s-1,1)*(1-f)+r(s,1)*f),.32*(r(s-1,2)*(1-f)+r(s,2)*f)
def parp(c,t): p=(t+sum(map(ord,c))*.37)%3.3; return math.sin(cl(p/.16)*math.pi) if p<.16 else 0
# ---------- espacio y ambiente (del motor de la demo)
rng=np.random.RandomState(7); ST=rng.normal(size=(3200,3)); ST/=np.linalg.norm(ST,axis=1)[:,None]; SM=rng.random(3200)**3.2; PV=np.stack([rng.random(40)*W,rng.random(40)*H,rng.random(40)*4+1.4,rng.random(40)*6.28],1)
_v=open('v.py').read(); _a=_v.index('yy,xx=np.mgrid'); _b=_v.index('NIEB=['); exec(_v[_a:_b]); _a=_v.index('def brillo_(F):'); _b=_v.index('# ---------- subtítulos'); exec(_v[_a:_b])
for n_,m_ in(('def chispas(','def polvo('),('def polvo(','def confeti('),('def confeti(','CI=[')): exec(_v[_v.index(n_):_v.index(m_)])
def lat_(t): return SK_(t)
SOL=[(-150,8),(-60,26)]
def sol_t(cam): # siempre de día donde mira la cámara
    lo,la=cam[0]-38,cam[1]*.4+16; return v3(lo,la).astype(np.float32)
# ---------- bola con cara
def bola_cara(cx,c,x,y,R,t,ex,b=0.,an=.5,alfa=1.,borde=(1,1,1)):
    S=bola(c,256); cx.save(); cx.arc(x+5*Z,y+R*.22,R*1.03,0,7); cx.set_source_rgba(0,0,.05,.35*alfa); cx.fill(); cx.arc(x,y,R+4.5*Z,0,7); cx.set_source_rgba(*borde,alfa); cx.fill(); cx.translate(x-R,y-R); cx.scale(2*R/256,2*R/256); cx.set_source_surface(S); cx.get_source().set_filter(ca.FILTER_BEST); cx.paint_with_alpha(alfa); cx.restore(); cx.arc(x,y,R,0,7); cx.set_source_rgba(.07,.05,.10,alfa); cx.set_line_width(4.5*Z); cx.stroke()
    g=G[c]; X=v3(*(POS.get(c) or g['c'])); e=np.array([-X[1],X[0],0]); e/=np.linalg.norm(e); n=np.cross(X,e)
    class Q_: P=X*50
    Q_.pr=staticmethod(lambda Y:(np.stack([x+(np.asarray(Y)@e)*1000,y-(np.asarray(Y)@n)*1000],-1),None)); cara(cx,Q_,c,ex,mira(c,t),b,an,parp(c,t),dict(rpx=R*.62),alfa,1+.03*math.sin(t*2.3)+.08*b,1.,.06)
# ---------- panel del país
def panel(cx,C_,t):
    u=t-C_.t0-.15; a=back(u/.3)*(1-ss((t-C_.t1+.25)/.2)) if u>0 else 0
    if a<=.03: return
    c=C_.c; m=mult(C_,t); A=min(TIERRA,AREA[c]*m); nm=NOM[c]; tm=min(50,360/ancho(nm,1.)); w=560*Z; h=176*Z; x,y=40*Z,36*Z; cx.save(); cx.translate(x,y); cx.scale(a,a)
    for g,k in((22,.10),(13,.14),(6,.18)): rr(cx,-g*.3*Z,6*Z-g*.3*Z,w+g*.6*Z,h+g*.6*Z,26*Z); cx.set_source_rgba(0,.01,.06,k); cx.fill()
    rr(cx,0,0,w,h,24*Z); cx.set_source(lg(0,0,0,h,(0,.13,.19,.42,.94),(1,.045,.07,.20,.94))); cx.fill_preserve(); cx.set_source(lg(0,0,w,0,(0,1,.80,.26),(.5,1,1,1),(1,1,.80,.26))); cx.set_line_width(3.4*Z); cx.stroke()
    S=bola(c,144); R=43*Z; cx.arc(66*Z,62*Z,R+3.5*Z,0,7); cx.set_source_rgb(1,1,1); cx.fill(); cx.save(); cx.translate(66*Z-R,62*Z-R); cx.scale(2*R/144,2*R/144); cx.set_source_surface(S); cx.get_source().set_filter(ca.FILTER_BEST); cx.paint(); cx.restore()
    traza(cx,nm,128*Z,56*Z,tm*Z); cx.set_source_rgb(1,1,1); cx.fill(); s=f'{A:,.0f} km²' if A>=10 else f'{A:.2f} km²'; traza(cx,s,128*Z,99*Z,35*Z); cx.set_source_rgb(1,.80,.26); cx.fill()
    p=A/TIERRA; rr(cx,24*Z,122*Z,w-150*Z,28*Z,14*Z); cx.set_source_rgba(1,1,1,.16); cx.fill(); B=(w-150*Z)*p
    if B>4*Z: cx.save(); rr(cx,24*Z,122*Z,w-150*Z,28*Z,14*Z); cx.clip(); cx.rectangle(24*Z,122*Z,B,28*Z); cx.set_source(lg(24*Z,0,24*Z+w-150*Z,0,(0,.36,.89,.55),(.6,1,.84,.25),(1,1,.36,.26))); cx.fill(); cx.restore()
    s=f'{p*100:.0f}%' if p>=.0995 else f'{p*100:.1f}%' if p>=.001 else '0%'; traza(cx,s,w-112*Z,147*Z,33*Z); cx.set_source_rgb(1,1,1); cx.fill(); cx.restore()
    traza(cx,'OF ALL LAND',x+26*Z,y+h+30*Z,22*Z,tr=1.5*Z); cx.set_source_rgba(0,0,.05,.55); cx.set_line_width(5*Z); cx.stroke_preserve(); cx.set_source_rgba(1,1,1,.92*cl(a)); cx.fill()
def back(u): u=cl(u); c=1.7; return 1+(c+1)*(u-1)**3+c*(u-1)**2
def mil(m): return f'{m:,.0f}' if m>=30 else f'{m:.1f}' if m<20 and abs(m-round(m))>.06 else f'{m:.0f}'
# ---------- un país protagonista
def heroe(C_,t,al):
    """estado de la pieza (None si ya es mancha)"""
    c=C_.c; s=dict(h=al*.010,esc=1.,onda=9.,alfa=1.,u=t-C_.t0,mtn=0); u=t-C_.t0
    if c=='US': s['sin']=50.5
    if u<.75: s['onda']=.001+rad(RO[c]*2.4)*ss(u/.75)*1.2; s['ori']=CEN[c]
    s['halo']=(120,225,255,.85*math.exp(-max(0,u-.4)*1.6)+.22)
    if C_.alza and t>C_.alza:
        q=t-C_.alza; f=(C_.salto or 1e9)-.75; k=mue(q,1.4,3.2)*(1-ss((q-2.7)/.5))*(1-ss((t-f)/.3)); s['h']+=al*.115*max(0,k); s['canto']=1; s['alz']=k
    if C_.salto:
        T=C_.salto; q=t-T; md=C_.modo; H_=al*.15
        if -.42<q<0: k=ss((q+.42)/.34); s['esc']*=1-.07*k; s['h']=al*.010*(1-k)+.0005; s['tembla']=k
        if 0<=q<AIRE:
            v=q/AIRE; s['h']=al*.012+H_*4*v*(1-v); e=ss(cl(v*1.25)); s['esc']=(1+(R2-1)*(e if md!='cuadrado' else math.floor(e*4.99)/4*.999))*(1+.05*math.sin(math.pi*v)); s['alto']=1; s['grosor']=.03*al; g=0; dx=0
            if md=='molinete': g=360*s5(v)
            if md in('salto','islas'): g=14*math.sin(math.pi*v)
            if md=='globo': s['esc']*=1+.05*math.sin(v*31); g=8*math.sin(v*13)
            if md=='samba': g=16*math.sin(v*19)*(1-v*.4)
            if md=='cuadrado': g=0
            o=G[c]['c']; s['Rm']=rota(o,(o[0]+dx,o[1]-RO[c]*.10*math.sin(math.pi*v)),g)
        if q>=AIRE: v=q-AIRE; s['esc']=R2*(1+.06*math.exp(-v*6)*math.cos(v*24)); s['h']=al*.014*mue(v,2.2,5)+al*.004; s['halo']=(90,205,255,.95*math.exp(-v*1.2)+.20)
        if md=='samba' and -1.5<q<-.42: k=(q+1.5); s['h']+=al*.05*abs(math.sin(k*8.7)); o=G[c]['c']; s['Rm']=rota(o,o,9*math.sin(k*8.7))
    l,uu=habla(t)
    if l and l['c']==c: b=boca_(l,uu)[0]; s['h']+=al*.012*b; s['esc']*=1+.012*b
    if s.get('esc')==1.: s['esc']=1.
    return s
def tam_disco(c,m): return math.sqrt(AREA[c]*m/math.pi)
def cuadro(t):
    ch=cap_en(t); C_=CP.get(ch); q=cam_t(t); sh=0
    for c,k in CP.items():
        if k.salto: x=t-k.salto-AIRE; sh+=26*(1-x/.55)**2*(.45 if c in PEQ else 1) if 0<x<.55 else 0
    if ch=='X': x=t-BUM; sh+=34*(1-x/.8)**2 if 0<x<.8 else 0
    cam=Cam(q[0],q[1],math.exp(q[2]),q[3],q[4],sh*math.sin(t*83),sh*math.cos(t*71)); al=cam.al; k=cl((math.log(al)-math.log(.004))/(math.log(.4)-math.log(.004))); E.ex=(1.6+6*k*k)*(1-ss((al-.5)/.42))/6371000; E.ex=0 if E.ex*6371000<.05 else E.ex; E.hm=4900.; E.sol=sol_t(q); E.rot=t*.0006; E.noche=0
    F=espacio(cam,t); globo(F,cam,.42*ss((al-.5)/.7)); fronteras(F,cam,.50)
    if ch in('*','X','**'): return general(F,cam,t,ch,q)
    c=C_.c; act=[]; l,uu=habla(t); m=mult(C_,t); inun=bool(C_.fill) and t>=C_.fill[0][0]; caras=[]
    # la bandera anterior se deshace mientras viajamos
    if C_.prev in CP and t<C_.t0+.55: mancha(F,C_.prev,0,2.3,1-ss((t-C_.t0+.05)/.55),True)
    # vecinos
    ve=[v for v in dict.fromkeys(C_.v) if v in G and v!=c]; V=[]
    if C_.salto:
        T=C_.salto+AIRE; o=v3(*G[c]['c'])
        for i,v in enumerate(ve):
            g=G[v]['c']; z=t-T-.02*i; s=dict(h=al*.006,onda=9.,alfa=ss((t-C_.t0-.5-.12*i)/.3),esc=1.,u=t-C_.t0-.5,halo=None)
            if s['alfa']<=0: continue
            gr=G[v]['r']>RO[c]*.55   # los grandes solo se asustan
            if z>0 and not gr:
                if z>1.5: continue
                w=z/1.5; d=np.array([(g[0]-CEN[c][0])*math.cos(rad(g[1])),g[1]-CEN[c][1]]); d=d/(np.linalg.norm(d)+1e-6); r_=RO[c]*2.2*eo(w); s['Rm']=rota(g,(g[0]+d[0]*r_/max(.35,math.cos(rad(g[1]))),cl(g[1]+d[1]*r_,-80,80)),(420 if i%2 else -420)*w); s['h']=al*(.02+.30*4*w*(1-w)*.8); s['alfa']=1-ss((w-.75)/.25); s['alto']=1; s['esc']=1+.5*math.sin(math.pi*w); s['grosor']=.02*al
            if z>0 and gr and inun: continue
            V.append((v,s))
    if not inun:
        s=heroe(C_,t,al)
        if s.get('tembla'): s['Rm']=rota(G[c]['c'],(G[c]['c'][0]+.04*RO[c]*math.sin(t*70)*s['tembla'],G[c]['c'][1]))
    S,cx=lienzo(); S2,c2=lienzo(); cen,vis=cam.p1(v3(*CEN[c])*(1+E.ex*float(altura(*CEN[c])[0])))
    ex=gesto(c,t); bo=boca_(l,uu) if l and l['c']==c else (0,.5)
    if inun or c in PEQ:
        Dk=radio(c,m); rp=Dk/6371*cam.px; fin=AREA[c]*m>=TIERRA*.98
        if c in PEQ and rp<70*Z:   # aún cabe en una bola: chincheta gigante con cara
            u=t-C_.t0-.2; z=back(u/.35)*(1-.0*u) if u>0 else 0; R=(122+22*ss(math.log2(max(1,m))/20))*Z*z; J=0
            for a,b,x,y,_ in C_.fill:
                if a<t<b: n=math.log2(m)%1; R*=1+.16*math.exp(-n*5)*(1 if y<1e9 else 0)
            if C_.salto: g=t-C_.salto; J=170*Z*4*(g/AIRE)*(1-g/AIRE) if 0<g<AIRE else 0; R*=(1+.10*ss(g/AIRE)) if g>0 else 1-.12*ss((g+.4)/.3)*(g>-.4)
            if R>3:
                cx.arc(*cen,max(5*Z,rp),0,7); cx.set_source_rgba(1,.84,.25,.9); cx.fill_preserve(); cx.set_source_rgb(.1,.06,.05); cx.set_line_width(3*Z); cx.stroke(); y=cen[1]-R-64*Z-J; linea(c2,[(cen[0],cen[1]),(cen[0],y+R)],7*Z,(.1,.06,.05,1)); linea(c2,[(cen[0],cen[1]),(cen[0],y+R)],3.4*Z,(1,1,1,1)); bola_cara(c2,c,cen[0],y,R,t,ex,*bo)
        else:
            r_=math.acos(cl(1-AREA[c]*m/(2*math.pi*6371**2),-1,1)); semi=cl(max(r_*1.45,Dk/6371*.92 if Dk<9000 else 0,rad(RO[c])*1.2),.004,2.35); semi=2.35-(2.35-semi)*(1-ss((math.log(m)-math.log(TIERRA/AREA[c]*.25))/1.3)); mancha(F,c,Dk,semi,1.,fin and t>C_.fini+.3); canto(F,t)
            fr_=AREA[c]*m/TIERRA; pa=ss((rp-150*Z)/(380*Z)) if C_.fill and next((z[4] for z in reversed(C_.fill) if t>=z[0]),'')!='*' else max(ss((fr_-.30)/.25),1.-ss((t-C_.fill[-1][0])/.8) if len(C_.fill)>1 and c not in PEQ else 0); X=cam.T; lo,la=lonlat(X*(pa)+v3(*CEN[c])*(1-pa)); caras.append((c,dict(pcara=(lo,la),rpx=cl(rp*.55,46*Z,185*Z),u=9,h=.004),bo))
    else:
        for v,s_ in V:
            if not s_.get('alto'): som_pais(cam,v,s_,.4)
        som_pais(cam,c,s,.5); echa_sombra(F,3.)
        for v,s_ in V:
            if not s_.get('alto'): pais(F,cam,v,{k_:x for k_,x in s_.items() if x is not None})
        pais(F,cam,c,s)
        for v,s_ in V:
            if s_.get('alto'): pais(F,cam,v,{k_:x for k_,x in s_.items() if x is not None})
        caras+=[(v,s_,(0,.5)) for v,s_ in V if G[v]['r']>.9 and not(C_.salto and t>C_.salto+AIRE-.1 and not s_.get('alto') and math.acos(cl(float(v3(*G[v]['c'])@v3(*CEN[c])),-1,1))<rad(RO[c])*.95)]+[(c,s,bo)]
    for v,s_,b in caras:
        if s_.get('u',9)<.42: continue
        e=ex if v==c else EX['miedo'] if C_.salto and t>C_.salto-.5 else EX['duda']; w=mue(s_.get('u',9)-.42,2.6,6) if s_.get('u',9)<2 else 1; st={k_:x for k_,x in s_.items() if x is not None}
        if v!=c: st['tcara']=.95
        cara(cx,cam,v,e,mira(v,t),b[0],b[1],parp(v,t),st,s_.get('alfa',1),1+.03*math.sin(t*2.2+ord(v[0]))+.10*b[0],max(.02,w),0.,(b[0]*.6,b[0]*.6))
    # golpe al caer
    if C_.salto and c not in PEQ:
        z=t-C_.salto-AIRE
        if 0<z<1.6: onda3(cx,cam,v3(*CEN[c]),z/.95,RO[c]*2.6); polvo(cx,*cen,z/1.15,60,3); chispas(c2,*cen,z/.65,46,5,((1,1,1),(1,.9,.5),(1,.75,.2)),560)
    mezcla(F,S); F[:]=cv2.add(F,cv2.convertScaleAbs(rayos(t),alpha=.35+.5*ss((al-.6)/.8))) if al>.25 else F; brillo_(F)
    panel(c2,C_,t); invitado(c2,l,uu,t,c,cam); mezcla(F,S2); F=cv2.multiply(F,VIG,scale=1/255)
    # números grandes
    if C_.alza and C_.alza+.25<t<(C_.salto or 1e9)-.45: u=t-C_.alza-.25; p,_=cam.p1(v3(*G[c]['c'])*(1+heroe(C_,t,al)['h'])); numero(F,u,AREA[c],W/2/Z,930,124,'oro',suf=' km²',dur=.9,d=2.75)
    if C_.salto: u=t-C_.salto-AIRE; texto(F,u,'×2',1560,250,270,'oro',1.8,-.06); texto(F,u-.22,f'{AREA[c]*2:,.0f} km²' if AREA[c]>10 else f'{AREA[c]*2:.2f} km²',W/2/Z,945,104,'blanco',1.6)
    for i,(a,b,x,y,zc) in enumerate(C_.fill):
        nx=C_.fill[i+1][0] if i+1<len(C_.fill) else 1e9
        if a<=t<min(b+1.4,nx):
            u=t-a; s_=f'×{mil(m)}' if m<1e6 else f'×{m/1e6:.1f} MILLION'; z=entra(u,min(b+1.4,nx)-a); zz=z*(1+.03*math.sin(t*22)*(t<b)); gr=m>=1e6; pon(F,rot(s_.replace(' MILLION',''),150 if len(s_)<7 or gr else 118,'oro'),1640*Z,(270 if gr else 310)*Z,zz); gr and pon(F,rot('MILLION',104,'oro'),1640*Z,392*Z,zz)
            if zc=='*' and t>b-.1: texto(F,t-b+.1,'THE WHOLE WORLD!',1190,96,78,'blanco',1.45,-.03)
            if c=='VA': texto(F,u-.1,f'{math.log2(max(1,m)):.0f} DOUBLING'+('S' if round(math.log2(max(1,m)))!=1 else ''),1640,(480 if m>=1e6 else 420),58,'blanco',min(b+1.4,nx)-a-.1)
    return F
def invitado(cx,l,u,t,hero,cam):
    """quien habla sin ser el protagonista: bola en la esquina"""
    if not l or l['c'] in('N',hero): return
    c=l['c']; z=back(u/.22)*(1-ss((u-l['d']+.12)/.12));
    if z<=.03: return
    b=boca_(l,u); R=150*Z*z; bola_cara(cx,c,1610*Z,800*Z+ (1-z)*160*Z-10*Z*abs(math.sin(t*7))*b[0],R,t,tuple(EX[l.get('x','feliz')]),b[0],b[1])
    s=NOM.get(c,dict(CN='CHINA',MX='MEXICO').get(c,c)); tam=40*Z; w=ancho(s,tam)+44*Z; rr(cx,1610*Z-w/2,968*Z,w,56*Z,18*Z); cx.set_source_rgba(.05,.08,.22,.92*z); cx.fill_preserve(); cx.set_source_rgba(1,.80,.26,z); cx.set_line_width(3*Z); cx.stroke(); traza(cx,s,1610*Z-w/2+22*Z,1010*Z,tam); cx.set_source_rgba(1,1,1,z); cx.fill()
HER=[h['h'] for h in CH if h['h'] in CP]; BUM=(it('w2')['t']+it('w2')['d']+.12) if any(l['id']=='w2' for l in I) else 1e9; suena('cae',BUM,1.5)
TODOS=sorted([c for c in G if len(c)==2 and c!='AQ'],key=lambda c:-G[c]['r'])
def general(F,cam,t,ch,q):
    """gancho, final con todos a la vez y pregunta"""
    al=cam.al; act=[]; t0=next(h['t0'] for h in CH if h['h']==ch); l,uu=habla(t); O_=v3(-20,30)
    if ch=='*' and False: pass
    if ch=='X' and t<t0+.6: mancha(F,HER[-1],0,2.3,1-ss((t-t0)/.55),True)
    for i,c in enumerate(TODOS):
        X=v3(*G[c]['c']);
        if float(X@cam.P)/cam.d<(1/cam.d)-.12-rad(G[c]['r']): continue
        d=math.acos(cl(float(X@O_),-1,1)); u=t-t0+(.9 if ch=='*' else -.35)-d*.22; s=dict(h=al*.006,onda=9.,alfa=ss(u/.3),esc=1.,u=u)
        if s['alfa']<=0: continue
        if u<.6: s['halo']=(120,225,255,.6*(1-u/.6))
        if ch=='*':
            tw=it('h2')['t']; w=t-tw-d*.55; s['h']+=al*.055*max(0,math.sin(w*4.2))*(1 if 0<w<2.2 else 0); s['esc']=1+.10*max(0,math.sin(w*4.2))*(1 if 0<w<2.2 else 0)
        if ch=='X':
            w=t-BUM-.05*(i%5)*.4
            if -.5<w<0: s['esc']=1-.06*ss((w+.5)/.4)
            if w>=0: s['esc']=1+(R2-1)*mue(w,1.7,4.); s['h']+=al*(.05*math.exp(-w*2.2)*abs(math.sin(w*6))+.010*((i*7)%5)/5+.004*abs(math.sin(t*3+i)))
        if ch=='**': s['h']+=al*.012*abs(math.sin(t*4+i*.7))
        l_=l and l['c']==c
        if l_: b=boca_(l,uu)[0]; s['h']+=al*.02*b; s['halo']=(90,205,255,.8)
        act.append((c,s))
    act.sort(key=lambda a:(a[1]['h']>.05,-G[a[0]]['r']))
    for c,s in act: pais(F,cam,c,s)
    S,cx=lienzo(); S2,c2=lienzo()
    for c,s in act:
        if G[c]['r']*cam.px*.0175<26*Z or s['u']<.3: continue
        b=boca_(l,uu) if l and l['c']==c else (0,.5); e=gesto(c,t) if ch!='X' or (l and l['c']==c) else tuple(EX['miedo' if t>BUM and sum(map(ord,c))%3 else 'sorpresa' if t>BUM else 'duda']); cara(cx,cam,c,e,mira(c,t),b[0],b[1],parp(c,t),{**s,'tcara':.95},1,1+.03*math.sin(t*2.2+ord(c[0]))+.1*b[0],1.,0.,(b[0]*.6,b[0]*.6))
    if ch=='X' and 0<t-BUM<1.3: X,_=cam.p1(v3(q[0],q[1])); onda3(cx,cam,v3(q[0],q[1]),(t-BUM)/1.,70); polvo(cx,*X,(t-BUM)/1.2,80,9); chispas(c2,*X,(t-BUM)/.7,70,5,((1,1,1),(1,.9,.5),(1,.75,.2)),900)
    mezcla(F,S); F[:]=cv2.add(F,cv2.convertScaleAbs(rayos(t),alpha=.6)); brillo_(F)
    if ch=='*':
        a=it('h3');
        for i,c in enumerate(HER):
            u=t-a['t']-.25-i*.13; z=back(u/.25)*(1-ss((t-a['t']-a['d']-.25)/.2)) if u>0 else 0
            if z>.03: x=(W/2/Z+(i-(len(HER)-1)/2)*130)*Z; bola_cara(c2,c,x,(905-26*abs(math.sin(t*5+i*.8))*math.exp(-u*.35))*Z,56*Z*z,t,tuple(EX[('feliz','listo','alucina','duda','sorpresa')[i%5]]))
    if ch=='X' and l and l['c'] in('MC','GB'): invitado(c2,l,uu,t,'-',cam)
    mezcla(F,S2); F=cv2.multiply(F,VIG,scale=1/255)
    if ch=='*':
        a=it('h1')['t']; f=it('h3')['t']-a; texto(F,t-a-.05,'WHAT IF YOUR COUNTRY',W/2/Z,130,96,'blanco',f,0); texto(F,t-a-.45,'DOUBLED IN SIZE?',W/2/Z,262,150,'oro',f-.4,-.02)
        b=it('h2')['t']
    if ch=='X':
        a=it('w1')['t']; texto(F,t-a-1.3,'EVERY COUNTRY ×2',W/2/Z,170,130,'oro',it('w1')['d']-1.1,-.02); w=it('w2');
        for i,s in enumerate('321'): texto(F,t-w['t']-w['d']*i/3,s,W/2/Z,430,330,'oro',w['d']/3+.05)
        texto(F,t-BUM,'×2',W/2/Z,300,320,'oro',.95,-.08)
    if ch=='**': a=it('o1')['t']; texto(F,t-a,'WHICH COUNTRY',W/2/Z,170,110,'blanco',None,0); texto(F,t-a-.2,'SHOULD WE DO NEXT?',W/2/Z,310,130,'oro',None,-.02)
    return F
if __name__=='__main__':
    if sys.argv[1]=='f':
        import time; os.makedirs('/dev/shm/st',exist_ok=True)
        for a in sys.argv[2:]: z=time.time(); cv2.imwrite(f'/dev/shm/st/{float(a):07.2f}.jpg',cuadro(float(a)),[1,92]); print(a,round(time.time()-z,1),flush=True)
    elif sys.argv[1]=='ev': json.dump(dict(EV=EV,CK=[k[0] for k in CK],FIN=FIN,I=[(l['id'],l['c'],l['t'],l['d']) for l in I]),open('ev.json','w')); print({k:len(v) for k,v in EV.items()},len(CK))
    else:
        import subprocess; a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf',os.environ.get('CRF','20'),'-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(cuadro(i/60).tobytes()); (i%30==0) and print(i,flush=True)
        p.stdin.close(); p.wait()
