# LOS PAÍSES JUEGAN AL ESCONDITE: globo de satélite sin banderas; los países se camuflan con terreno
import g
from arte import *
import bisect
TL=json.load(open('tl.json')); I=TL['I']; CH=TL['CH']; FIN=TL['FIN']; VO=json.load(open('vo_es.json')); IT=[l['t'] for l in I]
import json as _j; NOM=_j.load(open('nomen.json'))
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
# ---------- BUY EACH OTHER v2: presupuesto, compra al instante y la bandera se extiende
import arte as _ar
_ar.tono=lambda c:np.array(np.minimum(255,_fl(c,300).reshape(-1,3).mean(0)*1.42),float)
A,TU,TODO,K=TL['A'],TL['TU'],TL['TODO'],TL['K']; CO=[a for a in A if a['tipo']=='compra']; PIN=('VA','MC','LU','SG')
def flag2(c,n=600):
    m=MODO.get(c); return _fl(m,n) if m else _fl(c,n)
g.flag=flag2; g.tono=lambda c:_fl(MODO.get(c) or c,300).reshape(-1,3).mean(0)
def cara_de(l):
    t=TONO.get(l['id'],'')
    for k,v in (('scream','susto'),('shock','sorpresa'),('horrif','susto'),('outrag','enfado'),('fur','enfado'),('desper','triste'),('cry','triste'),('hurt','triste'),('confus','duda'),('suspic','duda'),('nerv','miedo'),('worr','miedo'),('warn','duda'),('offend','enfado'),('tired','triste'),('resign','triste'),('defeat','triste'),('smug','listo'),('proud','listo'),('teas','listo'),('businesslike','listo'),('determin','listo'),('confid','listo'),('calm, smil','listo'),('amus','listo'),('laugh','alucina'),('victor','alucina'),('delight','alucina'),('amaz','alucina'),('impress','sorpresa'),('surpris','sorpresa'),('loud','alucina'),('happy','feliz'),('elegant','listo'),('calm','meh'),('monot','meh'),('deadpan','meh'),('serious','meh')):
        if k in t: return v
    return 'feliz'
CEN.update(IN=(79.5,22.5),PK=(69.5,30),GB=(-2.6,54.4),AR=(-65,-37),BR=(-53,-11),MX=(-102,24),DE=(10.3,51.1),DK=(9.6,56),GL=(-41,73.5),VA=(12.45,41.9),PA=(-80.1,8.5),MC=(7.42,43.74),QA=(51.2,25.3),LU=(6.1,49.7),AT=(14.2,47.6),GH=(-1.2,7.9),NG=(8,9.6),PH=(122,12.5),ID=(117,-2.5),CN=(103,35.5),CA=(-100,60),AU=(134,-25),NZ=(172,-42),IS=(-18.8,65),ES=(-3.7,40.2),PT=(-8,39.6),CH=(8.2,46.8),IT=(12.5,42.8),FR=(2.5,46.6),GR=(22.5,39.3),EG=(29.5,26.5),JP=(138,37),UY=(-56,-32.8),US=(-99,40),RU=(100,62),SG=(103.82,1.35),MY=(109.5,3.9),NO=(10,62),EC=(-78.4,-1.4),CL=(-71,-34),KR=(127.8,36.4),VN=(106.5,16.5),HR=(16.2,45.3),KZ=(67,48),FI=(26,64),ZA=(24.5,-29.5),KE=(37.8,.4),MG=(46.7,-19.4),TH=(101.2,15),SA=(45,24),CO=(-73,4),PE=(-75,-9.5),TR=(35,39),PL=(19.3,52.1),BE=(4.7,50.6))
POSC.update(IT=(11.6,44),JP=(138.3,36.4),NZ=(171,-43.6),AR=(-65,-35),GB=(-1.6,52.9),DK=(9.2,55.9),ID=(113.5,-0.8),CA=(-107,59),AU=(134,-25),US=(-99,40),PH=(121.4,16.9),IN=(79.5,20.5),RU=(100,62),PA=(-80.3,8.4),NO=(9.5,61.2),CL=(-70.9,-31),MY=(113.5,2.8),VN=(107.8,14),HR=(16.3,45.6),TH=(101.5,15.6),FI=(26,63.5))
RAD=dict(VA=1.3,MC=1.3,QA=1.4,LU=1.,SG=1.2,IT=6.5,JP=8.5,FR=6,RU=34,IS=3.8,PT=3.4,EG=6.5,GR=5,NZ=7,ES=6.2,CH=2.2,IN=14,PK=9,GB=5.4,AU=19,BR=20,ID=22,AR=16,US=23,CA=24,MX=12.5,DE=4.6,DK=2.6,CN=22,AT=2.8,PA=2.8,PH=8.5,UY=3.6,NG=6,GH=3.6,GL=13,NO=7,FI=5.5,CL=17,KZ=14,SA=10,ZA=8,KE=5.5,MG=7,PE=9,CO=8.5,EC=3.6,KR=2.8,VN=7.5,TH=8,MY=9,HR=2.6,PL=4.6,CZ=2.6,BE=1.8,JM=1.2,NP=3.2,LK=2.4,MN=11,TR=8,IE=2.4)
CAR=dict(IN=.34,US=.38,CA=.34,BR=.42,AU=.46,ID=.24,JP=.26,IT=.30,NZ=.34,GB=.34,RU=.26,MX=.36,AR=.33,CN=.40,GR=.40,DK=.55,PH=.30,PA=.42,GH=.40,NG=.42,AT=.38,CL=.12,NO=.24,VN=.20,TH=.26,MY=.26,HR=.34,KZ=.36,JM=.34,NP=.30,PT=.36,MN=.34,CZ=.40,BE=.42,KR=.42)
PRT=dict(US='sin',NO='sin')
def fm(v): return f'${v:.1f}T' if v>=.995 else f'${max(1,round(v*1000))}B'
# dueño de cada país con el tiempo
HI={}
for a in CO:
    B=np.array(v3(*CEN[a['b']]))
    for n,c in enumerate(a['g']+(['GL'] if 'DK' in a['g'] else [])):
        if c in PIN: ori,mx=CEN[c],.05
        else:
            X=np.concatenate([R[0] for R,_,_,_,ar in G[c]['L'][1]]); C0=v3(*CEN[c]); X=X[(X@C0)>math.cos(rad(RAD.get(c,8)*1.6))] if ((X@C0)>math.cos(rad(RAD.get(c,8)*1.6))).any() else X; o=X[int(np.argmax(X@B))]; ori=lonlat(o) ; mx=float(np.arccos(np.clip(X@o,-1,1)).max())*1.12+.02
        HI.setdefault(c,[]).append((a['t']+.32+min(1.,.25*n),a['b'],ori,mx))
def due(c,t):
    """(dueño ya asentado, onda en curso o None)"""
    d=c; w=None
    for T,b,o,mx in HI.get(c,[]):
        if t>=T+1.05: d=b; w=None
        elif t>=T: w=(b,o,mx*(lambda u:u*u*(3-2*u)*.35+.65*u)(cl((t-T)/1.05)))
    return d,w
VISTO={}
for r_ in TL['CH']:
    if r_['b']: VISTO[r_['b']]=min(VISTO.get(r_['b'],1e9),r_['t0']+.15)
for a in A:
    ti=I[a['i']]['t']+.25; VISTO[a['v']]=min(VISTO.get(a['v'],1e9),ti)
VISTO['GL']=VISTO['DK']; VISTO['CH']=[l for l in I if l['r']==K][4]['t']+1.5
def sep(a,b): return deg(math.acos(cl(float(v3(*CEN[a])@v3(*CEN[b])),-1,1)))
def solo(c,z=1.): p=POSC.get(c,CEN[c]) if c in('US','CA') else CEN[c]; return (p[0]+RAD.get(c,5)*.08,p[1]-RAD.get(c,5)*.08,cl(rad(RAD.get(c,5))*4.6*z,.17 if c not in PIN else .24,1.55))
def junto(a,b):
    if sep(a,b)>26: return None
    P,Q_=CEN[a],CEN[b]; ra,rb=RAD.get(a,5),RAD.get(b,5); la=(P[1]+Q_[1])/2; co=max(.25,math.cos(rad(la))); x0,x1=min(P[0]-ra*.8/co,Q_[0]-rb*.8/co),max(P[0]+ra*.8/co,Q_[0]+rb*.8/co); y0,y1=min(P[1]-ra*.8,Q_[1]-rb*.8),max(P[1]+ra*.8,Q_[1]+rb*.8); al=cl(max((x1-x0)*co/56,(y1-y0)/31),.24,1.7)
    return None if rad(min(ra,rb))*1568/al<62 else ((x0+x1)/2,(y0+y1)/2-.02*al*57*.3,al)
CK=[]
def pon_cam(t,lo,la,al,pi,he,du=1.1,dr=(0,0,-.02,0,3)):
    if CK and t-CK[-1][0]<.2: CK.pop()
    CK.append((t,lo,la,cl(al,.10,2.95),pi*(1-ss((al-.75)/.6)),he*(1-ss((al-1.2)/.6)),du,dr))
s_=1; pon_cam(-1,-60,22,2.3,0,0,.01,(11,0,-.012,0,0)); ult=None
def ve(t,x,z=1.,du=1.0):
    global s_; s_=-s_; lo,la,al=x; al*=z; pon_cam(t,lo,la,al,13 if al<1 else 0,4.5*s_,du,(0,0,-.024,0,-1.3*s_))
for r_ in TL['CH'][1:K]:
    r,b=r_['r'],r_['b']; AA=[a for a in A if a['r']==r]; n=TU[r-1].get('n'); a0=AA[0]; j=junto(b,a0['v']) if a0['tipo']=='compra' else None
    if n is not None: ve(r_['t0']-.1,solo(b,1.12),1.,1.15); ult=b
    for k,a in enumerate(AA):
        li,lj=I[a['i']],I[a['j']]; jn=junto(b,a['v'])
        if jn: ve(li['t']-.3,jn,1.04,.95); ult=(b,a['v'])
        else:
            if k==0 and ult!=b and li['d']>1.2: ve(li['t']-.35,solo(b),1.,.95)
            if k==0 and li['d']>1.2: ve(a['t']-.15,solo(a['v'],1.08),1.,.90)
            else: ve(li['t']-.25,solo(a['v'],1.12),1.,.95)
            ult=a['v']
        if jn is None or rad(RAD.get(a['v'],5))*1568/jn[2]>150: continue
        ve(lj['t']-.1,solo(a['v'],1.35),1.,.9); ult=a['v']
F1=[l for l in I if l['r']==K]; q0=TL['CH'][K]['t0']
pon_cam(q0-.1,-175,38,2.35,0,0,1.3,(-2,0,-.01,0,0)); ve(F1[1]['t']-.2,solo('US')); ve(F1[2]['t']-.3,solo('CN')); ve(F1[3]['t']-.25,solo('US',.9)); ve(F1[4]['t']-.2,(20,38,1.9)); ve(F1[4]['t']+F1[4]['d']*.45,solo('CH',1.15),1.,1.3); pon_cam(TODO+.05,8.2,40,2.3,0,0,2.2,(17,-1.0,.004,0,0))
G2=[l for l in I if l['r']==K+1]; 
CK.sort(key=lambda k:k[0]); CT=[k[0] for k in CK]
def caja(cx,x,y,w,h,r=24,a=.94):
    for g_,k in((18,.10),(10,.14),(4,.18)): rr(cx,x-g_*.3*Z,y+6*Z-g_*.3*Z,w+g_*.6*Z,h+g_*.6*Z,(r+2)*Z); cx.set_source_rgba(0,.01,.06,k); cx.fill()
    rr(cx,x,y,w,h,r*Z); cx.set_source(lg(0,y,0,y+h,(0,.13,.19,.42,a),(1,.045,.07,.20,a))); cx.fill_preserve(); cx.set_source(lg(x,0,x+w,0,(0,1,.80,.26),(.5,1,1,1),(1,1,.80,.26))); cx.set_line_width(3.4*Z); cx.stroke()
def sello(cx,u,s,x,y,tm,col,a=-.06,d=1.7):
    if u<0 or u>d: return
    z=(2.4-1.4*eo(u/.16)); al=cl(u/.06)*(1-ss((u-d+.2)/.2)); tm=min(tm,1240/ancho(s,1.)); w=ancho(s,tm*Z)+72*Z; h=tm*1.46*Z; cx.save(); cx.translate(x*Z,y*Z); cx.rotate(a); cx.scale(z,z); cx.push_group(); rr(cx,-w/2+7*Z,-h/2+11*Z,w,h,18*Z); cx.set_source_rgba(0,0,.05,.4); cx.fill(); rr(cx,-w/2,-h/2,w,h,18*Z); cx.set_source_rgb(1,.98,.92); cx.fill_preserve(); cx.set_source_rgb(*col); cx.set_line_width(11*Z); cx.stroke(); rr(cx,-w/2+15*Z,-h/2+15*Z,w-30*Z,h-30*Z,10*Z); cx.set_line_width(4*Z); cx.stroke(); traza(cx,s,-ancho(s,tm*Z)/2,tm*.36*Z,tm*Z); cx.set_source_rgb(*col); cx.fill(); cx.pop_group_to_source(); cx.paint_with_alpha(al); cx.restore()
def bola2(cx,c,due_,onda,x,y,R,t,ex,b,an):
    bola_cara(cx,due_ if onda is None or 1 else c,x,y,R,t,ex,b,an) if due_==c and onda is None else None
    if due_==c and onda is None: return
    S=bola(due_,256); cx.save(); cx.arc(x,y,R+4.5*Z,0,7); cx.set_source_rgb(1,1,1); cx.fill(); cx.translate(x-R,y-R); cx.scale(2*R/256,2*R/256); cx.set_source_surface(S); cx.paint(); cx.restore()
    if onda: S=bola(onda[0],256); cx.save(); cx.arc(x-R*.7,y+R*.7,2.3*R*cl(onda[2]/.05),0,7); cx.clip(); cx.arc(x,y,R,0,7); cx.clip(); cx.translate(x-R,y-R); cx.scale(2*R/256,2*R/256); cx.set_source_surface(S); cx.paint(); cx.restore()
    cx.arc(x,y,R,0,7); cx.set_source_rgb(.07,.05,.10); cx.set_line_width(4.5*Z); cx.stroke()
    g_=G[c]; X=v3(*(POS.get(c) or g_['c'])); e=np.array([-X[1],X[0],0]); e/=np.linalg.norm(e); n=np.cross(X,e)
    class Q_: P=X*50
    Q_.pr=staticmethod(lambda Y:(np.stack([x+(np.asarray(Y)@e)*1000,y-(np.asarray(Y)@n)*1000],-1),None)); cara(cx,Q_,c,ex,mira(c,t),b,an,parp(c,t),dict(rpx=R*.62),1.,1+.03*math.sin(t*2.3)+.08*b,1.,.06)
TODOS=[c for c in G if c!='AQ']
def cuadro(t):
    r=cap_en(t); kr=r['r']; q=cam_t(t); sh=0
    for a in CO: x=t-a['t']-1.35; sh+=10*(1-x/.3)**2 if 0<x<.3 else 0
    x=t-TODO-.1; sh+=20*(1-x/.8)**2 if 0<x<.8 else 0
    cam=Cam(q[0],q[1],math.exp(q[2]),q[3],q[4],sh*math.sin(t*83),sh*math.cos(t*71)); al=cam.al; k=cl((math.log(al)-math.log(.004))/(math.log(.4)-math.log(.004))); E.ex=(1.6+6*k*k)*(1-ss((al-.5)/.42))/6371000; E.ex=0 if E.ex*6371000<.05 else E.ex; E.hm=4900.; E.sol=sol_t(q); E.rot=t*.0006; E.noche=0
    F=espacio(cam,t); globo(F,cam,.25*ss((al-.5)/.7)); l,uu=habla(t); l_ok=l is not None; fronteras(F,cam,.50); AA=[a for a in A if a['r']==kr]; act=next((a for a in AA[::-1] if t>=I[a['i']]['t']-.2),None); foco=set()
    if r['b']: foco.add(r['b'])
    if act: foco|={act['v']}
    if l_ok and l['c']!='N': foco.add(l['c'])
    if kr==K: foco|={'US','CN'}|({'CH'} if t>VISTO['CH'] else set())
    PZ=[]; caras=[]; todo=t>TODO; fin=t>TODO+4.6; lim_h=(1/cam.d)-.15
    for p in(TODOS if todo else VISTO):
        if p in PIN: continue
        a=1. if todo and t>TODO+5 else ss((t-VISTO.get(p,1e9))/.35)
        if a<=0 and not todo: continue
        o=CEN[p]; X=v3(*o); rp_=RAD.get(p) or max(1.,deg(float(G[p]['r']))*1.)
        if float(X@cam.P)/cam.d<lim_h-rad(rp_): continue
        if rad(rp_)*cam.px<3*Z: continue
        s=dict(h=al*(.009 if p in foco else .0035),onda=9.,esc=1.,alfa=a,u=9.); hab=l_ok and l['c']==p
        if p in foco: s['canto']=1
        else: s['grosor']=al*.0035
        if p=='US': s['sin']=50.5
        if p=='NO': s['sin']=72.5
        b=boca_(l,uu) if hab else (0,.5)
        if hab: s['h']+=al*(.010+.012*b[0]); s['esc']*=1+.012*b[0]; s['halo']=(120,225,255,.45)
        for c_ in CO:
            x=t-c_['t']-1.35
            if c_['v']==p and 0<x<1: s['halo']=(90,215,255,.9*math.exp(-x*2.2)); s['h']+=al*.03*math.exp(-x*3.5)*abs(math.sin(x*9)); s['esc']*=1+.05*math.exp(-x*5)
        d,w=due(p,t); PZ.append((p,s,d,w,a))
        if p in foco and rad(rp_)*cam.px>30*Z and p!='GL' and not(todo and t<TODO+1.2): caras.append((p,s,b))
    PZ.sort(key=lambda a:(a[0] in foco,-RAD.get(a[0],3)))
    for p,s,d,w,a in PZ:
        if p in foco: som_pais(cam,p,s,.5*a)
    if PZ: echa_sombra(F,3.)
    wt=cl((t-TODO)/4.4)*3.25 if todo else 0
    for p,s,d,w,a in PZ:
        if a>0 and not(todo and t>TODO+5): MODO[p]=d if d!=p else None; pais(F,cam,p,s)
        if w and not todo:
            MODO[p]=w[0]; s2=dict(s); s2.pop('halo',0); s2.pop('canto',0); s2.update(grosor=0.,ori=tuple(w[1]),onda=w[2],luz=(150,225,255),alfa=a); pais(F,cam,p,s2)
        if todo: MODO[p]='CH'; s2=dict(s); s2.pop('canto',0); s2.update(grosor=0.,ori=CEN['CH'],onda=wt if t<TODO+5 else 9.,luz=(200,240,255),alfa=1.); pais(F,cam,p,s2)
    MODO.clear(); S,cx=lienzo(); S2,c2=lienzo(); caras.sort(key=lambda a:RAD.get(a[0],5)); vis=set()
    for p,s,b in caras[::-1]:
        oy=[z for z in I if z['c']==p and z['r']==kr and z['t']<=t+.1]; vend=[z for z in AA if z['v']==p]; ex=gesto(p,t,'feliz') if oy else tuple(EX['sorpresa']) if vend and vend[0]['t']-.1<t else tuple(EX['listo']) if p==r['b'] else tuple(EX['feliz'])
        st={k_:s[k_] for k_ in('h','Rm','esc') if k_ in s}; rp=cl(rad(RAD.get(p,4))*CAR.get(p,.40)*cam.px,24*Z,185*Z); st['rpx']=rp; st['pcara']=POSC.get(p,CEN[p]); mi=mira(p,t)
        if l_ok and l['c'] not in('N',p): a_,bq=cam.p1(v3(*st['pcara'])),cam.p1(v3(*POSC.get(l['c'],CEN[l['c']]))); d_=np.array(bq[0])-np.array(a_[0]); d_=d_/(np.linalg.norm(d_)+1e-6); mi=(float(d_[0])*.9,float(d_[1])*.6)
        P_,vv=cam.p1(v3(*st['pcara']))
        if vv and 60*Z<P_[0]<W-60*Z and 60*Z<P_[1]<H-60*Z: vis.add(p)
        cara(cx,cam,p,ex,mi,b[0],b[1],parp(p,t),st,s['alfa'],1+.03*math.sin(t*2.2+ord(p[0]))+.10*b[0],1.,0.,(b[0]*.6,b[0]*.6))
    for p in PIN:
        if p not in foco: continue
        t0=VISTO[p]; P_,vv=cam.p1(v3(*CEN[p])); a=back((t-t0)/.35)*(1-ss((t-r['t1']+.12)/.2)) if t>t0 else 0; b=boca_(l,uu) if l_ok and l['c']==p else (0,.5); R=(112 if p!='VA' else 92)*Z*a*(1+.05*b[0])
        if vv and R>4: X0=P_[0]-(225*Z if p=='VA' else 0); Y=P_[1]-(R+40*Z if p!='VA' else 20*Z)-10*Z*abs(math.sin(t*8))*(b[0]>.1); linea(c2,[(P_[0],P_[1]),(X0,Y+(R*.9 if p!='VA' else 0))],8*Z,(.08,.05,.1,1)); linea(c2,[(P_[0],P_[1]),(X0,Y+(R*.9 if p!='VA' else 0))],4*Z,(1,1,1,1)); d,w=due(p,t); bola2(c2,p,d,w,X0,Y,R,t,gesto(p,t,'feliz' if t<TODO else 'feliz'),*b); vis.add(p) if 0<P_[0]<W and 0<P_[1]<H else None
    mezcla(F,S); F[:]=cv2.add(F,cv2.convertScaleAbs(rayos(t),alpha=.35+.5*ss((al-.6)/.8))) if al>.25 else F; brillo_(F)
    if l_ok and l['c']!='N' and l['c'] not in vis: esquina(c2,l,uu,t)
    # precio y sello
    for a in CO:
        u=t-a['t']-1.35
        if a['r']==kr and 0<u<1.5: sello(c2,u,'SOLD! '+fm(a['p']),960,905,96,(.10,.56,.26),-.05,1.45)
        if a['r']==kr and 0<u<.9: P_,vv=cam.p1(v3(*CEN[a['v']])); chispas(c2,*P_,u/.8,34,5,((1,.86,.3),(1,1,1),(1,.7,.2)),420) if vv else None
    # presupuesto
    if r['b'] and (n0:=TU[kr-1]):
        b=r['b']; v=n0['ini']; ul=None
        for a in AA:
            if a['tipo']=='compra' and t>=a['t']: u=eo((t-a['t']-.1)/1.0); v=a['a']+(a['d']-a['a'])*u; ul=a
        a_=back((t-r['t0']-.25)/.3) if n0.get('n') is not None else 1.; a_*=1; w,h=430*Z,150*Z; x,y=W-w-34*Z,32*Z; rojo=ul and t-ul['t']<1.1; c2.save(); c2.translate(x+w,y); c2.scale(a_,a_) if a_>.02 else c2.scale(.02,.02); c2.translate(-w,0); caja(c2,0,0,w,h); S=bola(b,256); c2.save(); c2.translate(20*Z,22*Z); c2.scale(106*Z/256,106*Z/256); c2.set_source_surface(S); c2.paint(); c2.restore(); c2.arc(73*Z,75*Z,53*Z,0,7); c2.set_source_rgb(1,1,1); c2.set_line_width(4*Z); c2.stroke(); traza(c2,'BUDGET',146*Z,46*Z,30*Z,tr=1.5*Z); c2.set_source_rgb(1,1,1); c2.fill(); traza(c2,fm(v) if v>.0004 else '$0',144*Z,120*Z,76*Z); c2.set_source_rgb(*((1,.36,.32) if rojo else (.45,.95,.50))); c2.fill(); c2.restore()
        if ul and 0<t-ul['t']<1.6: u=t-ul['t']; s='-'+fm(ul['p']); al_=cl(u/.1)*(1-ss((u-1.2)/.4)); traza(c2,s,x+w-ancho(s,64*Z)-20*Z,y+h+(70+18*u)*Z,64*Z); c2.set_source_rgba(.12,.02,.02,al_); c2.set_line_width(12*Z); c2.stroke_preserve(); c2.set_source_rgba(1,.36,.32,al_); c2.fill()
    mezcla(F,S2); F=cv2.multiply(F,VIG,scale=1/255)
    if r['b'] and TU[kr-1].get('n') is not None: s=NOM.get(r['b'],r['b']); n_=I[TU[kr-1]['n']]; texto(F,t-r['t0']-.35,s,W/2/Z-60,128,min(124,1050/ancho(s,1.)),'oro',max(1.5,n_['d']-.1),-.015)
    if kr==0:
        a=I[1]['t']+.1; d=I[2]['t']-a-.05; texto(F,t-a,'WHAT IF COUNTRIES',W/2/Z,170,110,'blanco',d); texto(F,t-a-.3,'COULD BUY EACH OTHER?',W/2/Z,312,140,'oro',d-.3,-.012); a=I[0]['t']+1.9; texto(F,t-a,'EVERY COUNTRY GETS A BUDGET',W/2/Z,930,92,'verde',I[1]['t']-a); a=I[2]['t']+.4; texto(F,t-a,'BUY ONE, KEEP EVERYTHING IT OWNS',W/2/Z,930,84,'oro',2.2)
    if kr==K+1:
        texto(F,t-G2[0]['t']-.3,'SWITZERLAND OWNS 100%',W/2/Z,150,116,'oro',G2[1]['t']-G2[0]['t']-.4); a=G2[3]['t']; texto(F,t-a,'WHICH COUNTRY WOULD',W/2/Z,170,110,'blanco',9); texto(F,t-a-.25,'YOU BUY FIRST?',W/2/Z,312,150,'oro',9,-.012)
    return F
def esquina(cx,l,u,t):
    c=l['c']; z=back(u/.22)*(1-ss((u-l['d']+.12)/.12))
    if z<=.03: return
    b=boca_(l,u); R=165*Z*z; X,Y=250*Z,770*Z+(1-z)*160*Z; bola_cara(cx,c,X,Y-8*Z*abs(math.sin(t*7))*b[0],R,t,tuple(EX[cara_de(l)]),b[0],b[1]); s=NOM.get(c,c); tam=40*Z; w=ancho(s,tam)+44*Z; rr(cx,X-w/2,956*Z,w,56*Z,18*Z); cx.set_source_rgba(.05,.08,.22,.92*z); cx.fill_preserve(); cx.set_source_rgba(1,.80,.26,z); cx.set_line_width(3*Z); cx.stroke(); traza(cx,s,X-w/2+22*Z,998*Z,tam); cx.set_source_rgba(1,1,1,z); cx.fill()
if __name__=='__main__':
    for a in sys.argv[1:]: cv2.imwrite(f'_t{float(a):07.2f}.jpg',cuadro(float(a)))
