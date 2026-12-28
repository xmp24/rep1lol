# LOS PAÍSES JUEGAN AL ESCONDITE: globo de satélite sin banderas; los países se camuflan con terreno
import g
from arte import *
import bisect
TL=json.load(open('tl.json')); I=TL['I']; CH=TL['CH']; FIN=TL['FIN']; VO=json.load(open('vo_es.json')); IT=[l['t'] for l in I]
NOM=dict(IT='ITALY',NZ='NEW ZEALAND',CU='CUBA',US='UNITED STATES',UY='URUGUAY',JP='JAPAN',PE='PERU',NO='NORWAY',RU='RUSSIA',EG='EGYPT',IS='ICELAND',CA='CANADA',PT='PORTUGAL',AU='AUSTRALIA',ES='SPAIN',VA='THE VATICAN',CN='CHINA',FR='FRANCE',GR='GREECE',CH='SWITZERLAND',GB='UNITED KINGDOM',DE='GERMANY',BR='BRAZIL',AR='ARGENTINA',MX='MEXICO',SE='SWEDEN',DK='DENMARK',FI='FINLAND',NL='NETHERLANDS',AE='UAE',TR='TURKEY',CY='CYPRUS',BE='BELGIUM',CO='COLOMBIA',IN='INDIA',PK='PAKISTAN',AT='AUSTRIA')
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
# ---------- ROBAR: cada país puede robar una cosa
import arte as _ar
_ar.tono=lambda c:np.array(np.minimum(255,g.tono(c)*1.42),float)
RB,TD,DA=TL['RB'],TL['TD'],TL['DA']
def cara_de(l):
    t=TONO.get(l['id'],'')
    for k,v in (('sleep','dormido'),('waking','duda'),('fur','enfado'),('outrag','enfado'),('scream','susto'),('panick','susto'),('shock','sorpresa'),('horrif','miedo'),('scared','miedo'),('devast','triste'),('cry','triste'),('beg','triste'),('plead','triste'),('frustr','triste'),('confus','duda'),('suspi','duda'),('smug','listo'),('sneak','listo'),('whisp','duda'),('dead','meh'),('calm','meh'),('innocent','feliz'),('laugh','alucina'),('proud','listo'),('happy','feliz'),('gentle','feliz')):
        if k in t: return v
    return 'feliz'
CEN.update(AT=(14.2,47.5),IN=(79.5,22.5),PK=(69.5,30),GB=(-2.6,54.4),AR=(-65,-37),BR=(-53,-11),MX=(-102,24),DE=(10.3,51.1),DK=(9.6,56),VA=(12.45,41.9),SE=(15.5,62),NO=(9.5,61.2),FI=(26,64),NL=(5.4,52.2),AE=(54.3,23.8),TR=(35,39),CY=(33.2,35),CU=(-79,21.8),PE=(-75,-9.5),BE=(4.6,50.6),AU=(134,-25),NZ=(172,-42),IS=(-18.8,65),ES=(-3.7,40.2),PT=(-8,39.6),CH=(8.2,46.8),IT=(12.5,42.8),FR=(2.5,46.6),GR=(22.5,39.3),EG=(29.5,26.5),JP=(138,37),UY=(-56,-32.8),US=(-99,40),RU=(100,62),CO=(-73,4),CA=(-100,60),CN=(103,35.5))
POSC.update(IT=(11.6,44),JP=(138.3,36.4),NZ=(171,-43.6),AR=(-65,-35),GB=(-1.6,52.9),FI=(26,63.5),DK=(9.2,55.9),CA=(-107,59),AU=(134,-25),US=(-99,40),SE=(15,61),IN=(79.5,20.5),RU=(100,62),NO=(9.5,61.2))
RAD=dict(AT=3.0,VA=1.3,CY=1.6,IT=6.5,JP=8.5,FR=6,RU=34,IS=3.8,PT=3.4,EG=6.5,GR=5,NZ=7,ES=6.2,CH=2.2,IN=14,PK=9,GB=5.4,AU=19,BR=20,AR=16,US=23,CA=24,MX=12.5,DE=4.6,DK=2.6,CN=22,UY=3.6,SE=7.5,NO=6.5,FI=5.5,NL=2.3,AE=3.2,TR=8,CU=5.8,PE=9,BE=1.9,CO=8.5)
CAR=dict(AT=.34,IN=.34,US=.38,CA=.34,BR=.42,AU=.46,JP=.26,IT=.30,NZ=.34,GB=.34,RU=.26,MX=.36,AR=.33,CN=.40,GR=.40,DK=.55,NO=.26,SE=.26,CU=.32,AE=.40)
ANC=dict(AT=(17.2,46.0),US=(-96,33),MX=(-98,18.5),AR=(-62,-44),BR=(-45,-17),FR=(5,44.6),IT=(16,40),GB=(1.5,51.2),EG=(33.4,23),UY=(-54,-35),SE=(17,58),DK=(12,54.6),FI=(29,61.5),NO=(6,58.6),ES=(0,38),DE=(13.6,49.4),CH=(10.4,46.0),NL=(3.6,51.5),VA=(13.2,41.0),CA=(-88,51),AU=(147,-34),AE=(56.6,22),TR=(41,37),GR=(25,36.6),NZ=(176,-39.4),CU=(-75.5,20),IN=(86,18),PK=(65,26.5),CO=(-70,1),IS=(-14,63.6),PE=(-72,-15.5),CN=(116,27),RU=(130,56))
def sep(a,b): return deg(math.acos(cl(float(v3(*CEN[a])@v3(*CEN[b])),-1,1)))
def solo(c,z=1.): p=POSC.get(c,CEN[c]) if c in('US','CA') else CEN[c]; return (p[0]+RAD[c]*.10,p[1]-RAD[c]*.10,cl(rad(RAD[c])*4.5*z,.19,1.6) if c not in('VA','CY') else .26)
BA={}
for k,r in enumerate(CH):
    a,b=r['c'],r['c2']
    if a[0]=='*' or not b or sep(a,b)>27: continue
    A,B=CEN[a],CEN[b]; la=(A[1]+B[1])/2; co=math.cos(rad(la)); x0,x1=min(A[0]-RAD[a]*.8/co,B[0]-RAD[b]*.8/co),max(A[0]+RAD[a]*.8/co,B[0]+RAD[b]*.8/co); y0,y1=min(A[1]-RAD[a]*.8,B[1]-RAD[b]*.8),max(A[1]+RAD[a]*.8,B[1]+RAD[b]*.8); BA[k]=((x0+x1)/2,(y0+y1)/2,cl(max((x1-x0)*co/58,(y1-y0)/33),.26,1.75))
for k,r in enumerate(CH):
    if r['h']=='THE CHAOS' or r['h']=='THE BANK' or r['h']=='EVERYTHING BACK': BA.pop(k,None)
def dentro(k,c):
    if k not in BA: return False
    lo,la,al=BA[k]; p=POSC.get(c,CEN[c]); dx=((p[0]-lo+180)%360-180)*math.cos(rad(la)); dy=p[1]-la; return abs(dx)<31*al and abs(dy)<17.5*al and rad(RAD[c])*1568/al>46
CK=[]
def pon_cam(t,lo,la,al,pi,he,du=1.1,dr=(0,0,-.02,0,3)):
    if CK and t-CK[-1][0]<.2: CK.pop()
    CK.append((t,lo,la,cl(al,.10,2.95),pi*(1-ss((al-.75)/.6)),he*(1-ss((al-1.2)/.6)),du,dr))
s_=1
for k,r in enumerate(CH):
    s_=-s_; ls=[l for l in I if l['r']==k]; a=r['c']
    if ls[0]['a'].startswith('cam'): ult_=None
    elif k in BA: lo,la,al=BA[k]; pon_cam(r['t0']-.3 if k else -1,lo,la,al*1.08,12 if al<1 else 0,5*s_,1.25 if k else .01,(0,0,-.020,0,-1.2*s_)); ult_='base'
    else: lo,la,al=solo(a,1.25) if a in RAD else (0,20,2.2); pon_cam(r['t0']-.3 if k else -1,lo,la,al,12 if al<1 else 0,5*s_,1.25 if k else .01,(0,0,-.024,0,-1.2*s_)); ult_=a
    EV_=[('l',l['t'],l) for l in ls]+[('r',z['t'],z) for z in RB if z['r']==k]+[('t',z['t'],z) for z in TD if z['r']==k]; j=0
    for ti,T,z in sorted(EV_,key=lambda q:q[1]):
        j+=1
        if ti=='r':
            if k not in BA: lo,la,al=solo(z['a'],1.15); pon_cam(T+.05,lo,la,al,12 if al<1 else 0,4*s_,1.45,(0,0,-.022,0,1.2*s_)); ult_=z['a']; s_=-s_
            continue
        if ti=='t': p=CEN[z['a']]; pon_cam(T-.1,p[0]*.55 if abs(p[0])<120 else p[0],p[1]*.4+8,2.25,0,0,1.0,(4,0,-.004,0,0)); ult_='glob'; continue
        c=z['c']; w=z['a'].split()
        if w and w[0]=='cam': lo,la,al=map(float,w[1:4]); pon_cam(T-.3,lo,la,al,12 if al<1 else 0,4*s_,1.0,(0,0,-.020,0,1.2*s_)); ult_=c; s_=-s_; continue
        if c in('N','NV') or c not in RAD: 
            if T-CK[-1][0]>3.2 and k: K_=CK[-1]; pon_cam(T-.1,K_[1],K_[2],K_[3]*(1.08 if j%2 else .92),K_[4],-K_[5],1.1,(0,0,-.015,0,-K_[7][4]))
            continue
        des='base' if dentro(k,c) else c
        if des!=ult_: lo,la,al=BA[k] if des=='base' else solo(c); pon_cam(T-.28,lo,la,al,12 if al<1 else 0,4*s_,.85,(0,0,-.022,0,1.2*s_)); ult_=des; s_=-s_
        elif T-CK[-1][0]>2.8:
            K_=CK[-1]; p=POSC.get(c,CEN[c]); q=.28 if des=='base' else .0; b=(K_[1],K_[2]); pon_cam(T-.1,b[0]+((p[0]-b[0]+180)%360-180)*q,b[1]+(p[1]-b[1])*q,K_[3]*(.88 if j%2 else 1.10),K_[4],-K_[5],1.0,(0,0,-.018,0,-K_[7][4]))
CK.sort(key=lambda k:k[0]); CT=[k[0] for k in CK]
for z in RB: suena('roba',z['t']); suena('llega',z['t']+z['d']*.95)
for z in TD: suena('todos',z['t'])
for z in DA: suena('dato',z['t'])
for r in CH:
    if 'cae' in r: suena('cae',r['cae']+.55)
    if 'tt' in r: suena('titulo',r['tt'])
IM={}
def ico(n):
    if n not in IM:
        a=cv2.imread(f'ico/{n}.png',-1).astype(np.float32); a[...,:3]*=a[...,3:]/255; a=np.ascontiguousarray(a.clip(0,255).astype(np.uint8)); IM[n]=(ca.ImageSurface.create_for_data(memoryview(a).cast('B'),ca.FORMAT_ARGB32,a.shape[1],a.shape[0],a.shape[1]*4),a)
    return IM[n][0]
def pinta_ico(cx,n,x,y,s,a=0.,al=1.):
    if s<4: return
    S=ico(n); w=S.get_width(); cx.save(); cx.translate(x,y); cx.rotate(a); cx.scale(s/w,s/w)
    for dx,dy,k in((8,14,.28),): cx.set_source_rgba(0,0,.05,k*al); cx.mask_surface(S,-w/2+dx,-w/2+dy)
    cx.set_source_surface(S,-w/2,-w/2); cx.get_source().set_filter(ca.FILTER_BEST); cx.paint_with_alpha(al); cx.restore()
def caja(cx,x,y,w,h,r=24,a=.94):
    for g_,k in((18,.10),(10,.14),(4,.18)): rr(cx,x-g_*.3*Z,y+6*Z-g_*.3*Z,w+g_*.6*Z,h+g_*.6*Z,(r+2)*Z); cx.set_source_rgba(0,.01,.06,k); cx.fill()
    rr(cx,x,y,w,h,r*Z); cx.set_source(lg(0,y,0,y+h,(0,.13,.19,.42,a),(1,.045,.07,.20,a))); cx.fill_preserve(); cx.set_source(lg(x,0,x+w,0,(0,1,.80,.26),(.5,1,1,1),(1,1,.80,.26))); cx.set_line_width(3.4*Z); cx.stroke()
def sello(cx,u,s,x,y,tm,col,a=-.06,d=1.7):
    if u<0 or u>d: return
    z=(2.4-1.4*eo(u/.16)); al=cl(u/.06)*(1-ss((u-d+.2)/.2)); tm=min(tm,1240/ancho(s,1.)); w=ancho(s,tm*Z)+72*Z; h=tm*1.46*Z; cx.save(); cx.translate(x*Z,y*Z); cx.rotate(a); cx.scale(z,z); cx.push_group(); rr(cx,-w/2+7*Z,-h/2+11*Z,w,h,18*Z); cx.set_source_rgba(0,0,.05,.4); cx.fill(); rr(cx,-w/2,-h/2,w,h,18*Z); cx.set_source_rgb(1,.98,.92); cx.fill_preserve(); cx.set_source_rgb(*col); cx.set_line_width(11*Z); cx.stroke(); rr(cx,-w/2+15*Z,-h/2+15*Z,w-30*Z,h-30*Z,10*Z); cx.set_line_width(4*Z); cx.stroke(); traza(cx,s,-ancho(s,tm*Z)/2,tm*.36*Z,tm*Z); cx.set_source_rgb(*col); cx.fill(); cx.pop_group_to_source(); cx.paint_with_alpha(al); cx.restore()

def tiene(c,t):
    """último robo consumado por c y víctima actual"""
    return [z for z in RB if z['a']==c and z['t']+z['d']*.95<=t],[z for z in RB if z['de']==c and z['t']<=t]
def arco(cam,A,B,u,h):
    a,b=v3(*A),v3(*B); L_=math.acos(cl(float(a@b),-1,1)); X=slerp(a,b,s5(u)); X=X*(1+h*max(.08,L_)*4*u*(1-u)+.012); return cam.p1(X),cam.p1(slerp(a,b,s5(u)))
def cosa(c2,n,P,s,u,t): 
    for q in(0,): halo_(c2,P,s*.75)
    pinta_ico(c2,n,P[0],P[1],s,.22*math.sin(u*14))
def halo_(cx,P,r): cx.arc(P[0],P[1],r,0,7); cx.set_source(rg(P[0],P[1],0,r,(0,1,.93,.6,.55),(.6,1,.8,.3,.22),(1,1,.7,.2,0))); cx.fill()
def cuadro(t):
    r=cap_en(t); kr=CH.index(r); q=cam_t(t); sh=0
    for z in RB: x=t-z['t']-z['d']; sh+=8*(1-x/.3)**2 if 0<x<.3 else 0
    if 'cae' in r: x=t-r['cae']-.55; sh+=16*(1-x/.4)**2 if 0<x<.4 else 0
    cam=Cam(q[0],q[1],math.exp(q[2]),q[3],q[4],sh*math.sin(t*83),sh*math.cos(t*71)); al=cam.al; k=cl((math.log(al)-math.log(.004))/(math.log(.4)-math.log(.004))); E.ex=(1.6+6*k*k)*(1-ss((al-.5)/.42))/6371000; E.ex=0 if E.ex*6371000<.05 else E.ex; E.hm=4900.; E.sol=sol_t(q); E.rot=t*.0006; E.noche=0
    F=espacio(cam,t); globo(F,cam,.30*ss((al-.5)/.7)); l,uu=habla(t); l_ok=l and not l.get('mudo'); fronteras(F,cam,.50); col={}
    for j_ in(kr-1,kr):
        if j_<0: continue
        R_=CH[j_]; ps={R_['c'],R_['c2']}
        for z in I:
            if z['r']==j_ and z['c'] in RAD and z['c']!='VA':
                ini=z['t']-.3 if z['c'] not in ps else R_['t0']+.05; col[z['c']]=max(col.get(z['c'],0),ss((t-ini)/.35)*(1-ss((t-R_['t1'])/.35)))
        for p in ps:
            if p in RAD and p!='VA': col[p]=max(col.get(p,0),ss((t-R_['t0']-.05)/.35)*(1-ss((t-R_['t1'])/.35)))
    PZ=[]; caras=[]
    for p,a in col.items():
        if a<=.01: continue
        o=CEN[p]; s=dict(h=al*.009,onda=9.,esc=1.,alfa=a,u=9.,canto=1); hab=l_ok and (l['c']==p or (p=='NZ' and l['c']=='NV')); b=boca_(l,uu) if hab else (0,.5)
        if p=='US': s['sin']=50.5
        if hab: s['h']+=al*(.010+.012*b[0]); s['esc']*=1+.012*b[0]; s['halo']=(120,225,255,.45)
        for z in RB:
            x=t-z['t']-z['d']*.95
            if z['a']==p and 0<x<1.2: s['halo']=(90,215,255,.9*math.exp(-x*1.8)); s['h']+=al*.03*math.exp(-x*3)*abs(math.sin(x*9)); s['esc']*=1+.05*math.exp(-x*5)
            x=t-z['t']
            if z['de']==p and -.05<x<1.2: s['halo']=(70,70,255,.9*math.exp(-max(0,x)*1.8)); s['Rm']=rota(o,(o[0]+.12*math.exp(-max(0,x)*3)*math.sin(t*60)*RAD[p]*.12,o[1]))
        if 'cae' in r and p=='FR': x=cl((t-r['cae'])/.55); s['Rm']=rota(o,o,82*x*x)
        X=v3(*o)
        if float(X@cam.P)/cam.d<(1/cam.d)-.15-rad(RAD[p]): continue
        PZ.append((p,s)); caras.append((p,s,b)) if rad(RAD[p])*cam.px>30*Z else None
    PZ.sort(key=lambda a:-RAD[a[0]])
    for p,s in PZ: som_pais(cam,p,s,.5*s['alfa'])
    if PZ: echa_sombra(F,3.)
    for p,s in PZ: pais(F,cam,p,s)
    S,cx=lienzo(); S2,c2=lienzo(); caras.sort(key=lambda a:RAD[a[0]])
    for p,s,b in caras[::-1]:
        oy=[z for z in I if z['c']==p and z['r']==kr and z['t']<=t+.1]; ro=[z for z in RB if z['a']==p and z['r']==kr]; vi=[z for z in RB if z['de']==p and z['r']==kr and t>z['t']+.15]
        ex=gesto(p,t,'feliz') if oy else tuple(EX['sorpresa']) if vi else tuple(EX['listo']) if ro else tuple(EX['feliz'])
        if 'cae' in r and p=='FR' and t>r['cae']+.3: ex=tuple(EX['dormido'])
        st={k_:s[k_] for k_ in('h','Rm','esc') if k_ in s}; rp=cl(rad(RAD[p])*CAR.get(p,.42)*cam.px,24*Z,185*Z); st['rpx']=rp; st['pcara']=POSC.get(p,CEN[p]); mi=mira(p,t)
        if l and l['c'] in CEN and l['c']!=p: a,bq=cam.p1(v3(*st['pcara'])),cam.p1(v3(*POSC.get(l['c'],CEN[l['c']]))); d=np.array(bq[0])-np.array(a[0]); d=d/(np.linalg.norm(d)+1e-6); mi=(float(d[0])*.9,float(d[1])*.6)
        # antifaz del ladrón
        z=next((z for z in ro if z['t']-1.6<t<z['t']+z['d']+1.5),None)
        if z and p!='VA' and 'Rm' not in st:
            P_,vv=cam.p1(v3(*st['pcara'])*(1+s['h'])); a=back((t-z['t']+1.6)/.25)*(1-ss((t-z['t']-z['d']-1.2)/.3))*s['alfa']
            if vv and a>.05: cx.save(); cx.translate(P_[0],P_[1]-.27*rp*1.1); cx.scale(1,a if a<1 else 1); w=.92*rp*1.1; h_=.44*rp*1.1; cx.move_to(-w,-.05*h_); cx.curve_to(-w*.8,-h_*1.15,-w*.25,-h_*.95,0,-h_*.72); cx.curve_to(w*.25,-h_*.95,w*.8,-h_*1.15,w,-.05*h_); cx.curve_to(w*.95,h_*1.1,w*.3,h_*1.15,0,h_*.55); cx.curve_to(-w*.3,h_*1.15,-w*.95,h_*1.1,-w,-.05*h_); cx.close_path(); cx.set_source_rgba(.07,.06,.11,min(1,a)*.96); cx.fill_preserve(); cx.set_source_rgba(.32,.30,.42,min(1,a)); cx.set_line_width(max(2*Z,.035*rp)); cx.stroke(); cx.restore()
        cara(cx,cam,p,ex,mi,b[0],b[1],parp(p,t),st,s['alfa'],1+.03*math.sin(t*2.2+ord(p[0]))+.10*b[0],1.,0.,(b[0]*.6,b[0]*.6))
        if p=='NZ' and l and l['c']=='NV': pass
    if 'VA' in(r['c'],r['c2']):
        P_,vv=cam.p1(v3(*CEN['VA'])); a=back((t-r['t0']-.35)/.35)*(1-ss((t-r['t1']+.12)/.2)) if t>r['t0']+.35 else 0; b=boca_(l,uu) if l_ok and l['c']=='VA' else (0,.5); R=96*Z*a*(1+.05*b[0])
        if vv and R>4: X0,Y=P_[0]-240*Z,P_[1]-10*Z; linea(c2,[(P_[0],P_[1]),(X0,Y)],8*Z,(.08,.05,.1,1)); linea(c2,[(P_[0],P_[1]),(X0,Y)],4*Z,(1,1,1,1)); bola_cara(c2,'VA',X0,Y,R,t,gesto('VA',t,'feliz'),*b)
    # objetos: en su dueño, volando y en manos del ladrón
    tam_=lambda c:cl(rad(RAD.get(c,5))*cam.px*.62,86*Z,190*Z)
    for z in RB:
        if z['r']!=kr: continue
        u=(t-z['t'])/z['d']; ant=[y for y in RB if y['r']==kr and y['n']==z['n'] and y['t']<z['t']]; sig=[y for y in RB if y['r']==kr and y['n']==z['n'] and y['t']>z['t']]
        if u<0:
            if ant: continue
            a=back((t-r['t0']-.5)/.35); P_,vv=cam.p1(v3(*ANC.get(z['de'],CEN[z['de']]))*(1+.012))
            if vv and a>.05 and t>r['t0']+.5: cosa(c2,z['n'],(P_[0],P_[1]-6*Z*abs(math.sin(t*3))),tam_(z['de'])*a,0,t)
        elif u<1:
            (P_,vv),(Q_,_)=arco(cam,ANC.get(z['de'],CEN[z['de']]),ANC.get(z['a'],CEN[z['a']]) if z['a']!='VA' else (9.6,41.4),u,.16)
            for j in range(9): # estela
                (Pj,vj),_=arco(cam,ANC.get(z['de'],CEN[z['de']]),ANC.get(z['a'],CEN[z['a']]) if z['a']!='VA' else (9.6,41.4),max(0,u-.035*(j+1)),.16)
                if vj and vv: c2.arc(Pj[0],Pj[1],(15-1.4*j)*Z,0,7); c2.set_source_rgba(1,.88,.45,.5*(1-j/9)); c2.fill()
            if vv: c2.save(); c2.translate(Q_[0],Q_[1]); c2.scale(1,.45); c2.arc(0,0,tam_(z['de'])*.32,0,7); c2.restore(); c2.set_source_rgba(0,0,.05,.32); c2.fill(); cosa(c2,z['n'],P_,(tam_(z['de'])*(1-u)+tam_(z['a'])*u)*(1+.35*math.sin(math.pi*u)),u,t)
        elif not sig or t<sig[0]['t']:
            P_,vv=cam.p1(v3(*(ANC.get(z['a'],CEN[z['a']]) if z['a']!='VA' else (9.6,41.4)))*(1+.012)); x=t-z['t']-z['d']; a=(1+.25*math.exp(-x*5)*math.cos(x*20))*(1-ss((t-r['t1']+.1)/.25))
            if vv and a>.05: cosa(c2,z['n'],(P_[0]-(330*Z if z['a']=='VA' else 0)*0,P_[1]-5*Z*abs(math.sin(t*3))),tam_(z['a'])*a,0,t)
            if x<.7 and vv: onda3(cx,cam,v3(*ANC.get(z['a'],CEN[z['a']])),x/.9,RAD[z['a']]*1.5); chispas(c2,*P_,x/.7,24,5,((1,1,1),(1,.9,.4),(1,.7,.3)),340)
    if r['h'] in('THE CHAOS','THE BANK'):
        z=next(z for z in I if z['r']==kr); LI=['potato','tomato','scroll','sun','hollow-red-circle'] if r['h']=='THE CHAOS' else ['money-bag']
        for i,n in enumerate(LI):
            u=t-z['t']-.10-(z['d']/len(LI))*i*.92 if len(LI)>1 else t-z['t']-z['d']*.35; f=1-ss((t-z['t']-z['d']-.15)/.2); a=back(u/.28)*f if u>0 else 0
            if a<.05: continue
            X=W/2+(i-(len(LI)-1)/2)*270*Z; Y=H*.50; tm=(210 if len(LI)>1 else 340)*Z*a; halo_(c2,(X,Y),tm*.75); pinta_ico(c2,n,X,Y,tm,.10*math.sin(t*14)*(len(LI)==1)); e=cl((u-.22)/.18)
            if e>0:
                for k_ in(1,-1): linea(c2,[(X-.42*tm,Y-.42*tm*k_),(X-.42*tm+.84*tm*e,Y-.42*tm*k_+.84*tm*e*k_)],26*Z*a,(.25,.02,.04,1)); linea(c2,[(X-.42*tm,Y-.42*tm*k_),(X-.42*tm+.84*tm*e,Y-.42*tm*k_+.84*tm*e*k_)],17*Z*a,(.95,.16,.18,1))
    for z in TD:
        if z['r']!=kr or not(0<t-z['t']<2.9): continue
        DS=[c for c in RAD if c!=z['a'] and c not in('VA','CY')]
        for i,c in enumerate(DS):
            u=(t-z['t']-.035*i)/1.55; n=z['n'][i%len(z['n'])]
            if not 0<u<1: continue
            A,B=CEN[c],CEN[z['a']]; A,B=(B,A) if z.get('inv') else (A,B); (P_,vv),_=arco(cam,A,B,u,.20); nv=float(slerp(v3(*A),v3(*B),s5(u))@cam.P)/cam.d
            if vv and nv>.25: s=92*Z*(.6+.6*math.sin(math.pi*u)); halo_(c2,P_,s*.6); pinta_ico(c2,n,P_[0],P_[1],s,u*7*(1 if i%2 else -1))
    if r['h']=='' and kr==len(CH)-1:
        P_,vv=cam.p1(v3(176.5,-38)*(1.012)); a=back((t-r['t0']-.35)/.3) if t>r['t0']+.35 else 0
        if vv and a>.05: cosa(c2,'microphone',P_,210*Z*a,0,t)
    mezcla(F,S); F[:]=cv2.add(F,cv2.convertScaleAbs(rayos(t),alpha=.35+.5*ss((al-.6)/.8))) if al>.25 else F; brillo_(F)
    MT=[z['t']+z['d'] for z in RB]+[z['t']+.8 for z in TD if not z.get('inv')]; MT.sort(); n=sum(1 for x in MT if t>x); fz=next((r_['t0'] for r_ in CH if r_['h']=='EVERYTHING BACK'),1e9)
    if n and t<fz: a=back((t-MT[0])/.3); w,h=300*Z,120*Z; x,y=W-w-36*Z,34*Z; c2.save(); c2.translate(x+w,y); c2.scale(a,a); c2.translate(-w,0); caja(c2,0,0,w,h); pinta_ico(c2,'money-bag',66*Z,60*Z,84*Z); traza(c2,'STOLEN',120*Z,42*Z,28*Z,tr=1*Z); c2.set_source_rgb(1,1,1); c2.fill(); ult=max(x_ for x_ in MT if t>x_); pu=1+.25*math.exp(-(t-ult)*5); s=str(n); c2.translate(190*Z,82*Z); c2.scale(pu,pu); traza(c2,s,-ancho(s,64*Z)/2,23*Z,64*Z); c2.set_source_rgb(1,.80,.26); c2.fill(); c2.restore()
    for z in RB:
        if z['r']==kr and not(r['h'] in('THE BAKLAVA',)): sello(c2,t-z['t']-z['d']*.9,'STOLEN!',330,250,84,(.86,.10,.12),-.10,1.15)
    mezcla(F,S2); F=cv2.multiply(F,VIG,scale=1/255)
    if r['h'] and r['h'] not in('THE CHAOS','THE BANK','EVERYTHING BACK'): s=r['h']; texto(F,t-r['t0']-.35,s,W/2/Z,122,min(124,1100/ancho(s,1.)),'oro',2.1,-.015)
    for z in DA:
        u=t-z['t']; d=z['f']-z['t']+.5
        if 0<u<d: s=z['s']; texto(F,u,'TRUE FACT',W/2/Z,880,56,'blanco',d); texto(F,u-.12,s,W/2/Z,978,min(100,1100/ancho(s,1.)),'oro',d-.12,-.012)
    if 'tt' in r: a=r['tt']; d=r['t1']-a-.05; texto(F,t-a,'WHAT IF EVERY COUNTRY',W/2/Z-60,170,90,'blanco',d); texto(F,t-a-.3,'COULD STEAL ONE THING?',W/2/Z,310,128,'oro',d-.3,-.02)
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
