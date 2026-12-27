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
_g={}; exec(open('guion.py').read().split("if __name__")[0],_g); TONO={l['id']:l['t'] for l in _g['L']+_g['L2']}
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
# ---------- MUDANZA: los países se cambian de sitio; el mapa recuerda dónde está cada uno
import arte as _ar
_LID=[None]; _ar.tono=lambda c:np.array(np.minimum(255,g.tono(c)*1.42),float)
MV=TL['MV']; NOM.update(IN='INDIA',PK='PAKISTÁN',FI='FINLANDIA',DZ='ARGELIA',QA='CATAR',BO='BOLIVIA',GB='REINO UNIDO',IE='IRLANDA',TR='TURQUÍA',BR='BRASIL',NL='PAÍSES BAJOS',NP='NEPAL',AR='ARGENTINA',MX='MÉXICO',DE='ALEMANIA',PL='POLONIA',EC='ECUADOR',MN='MONGOLIA',MC='MÓNACO',DK='DINAMARCA',GT='GUATEMALA',ZA='SUDÁFRICA')
CEN.update(IN=(79.5,22.5),PK=(69.5,30),GB=(-2.6,54.4),TR=(35,39),BO=(-64.7,-16.5),NP=(84,28.3),NL=(5.4,52.2),EC=(-78.5,-1.5),MN=(103,46.8),FI=(26,64.5),QA=(51.2,25.3),DZ=(3,28),AR=(-65,-37),BR=(-53,-11),MX=(-102,24),DE=(10.3,51.1),MC=(7.42,43.74),DK=(9.6,56),ZA=(24.5,-29),IE=(-8,53.3))
POSC.update(NO=(9.5,61.2),CL=(-71,-30),IT=(11.6,44),JP=(138.3,36.4),NZ=(171,-43.6),AR=(-65,-35),GB=(-1.6,52.9),FI=(26,63.5),DK=(9.2,55.9),ID=(113.5,-0.8),CA=(-107,61.5),AU=(134,-25),US=(-99,40)) if 'POSC' in globals() else None; POSC.update(IN=(79.5,20.5),KZ=(54.5,48.6))
RAD=dict(VA=1.3,MC=1.3,IT=6.5,CU=5.8,CL=19,UY=3.6,JP=8.5,PE=9,FR=6,RU=34,IS=3.8,PT=3.4,EG=6.5,GR=5,NZ=7,ES=6.2,IE=2.8,CH=2.2,IN=14,PK=9,FI=5.5,DZ=11,QA=1.4,BO=7.5,GB=5.4,AU=19,TR=8,BR=20,ID=22,KZ=15,NL=2.3,NP=4.2,AR=16,US=23,CA=24,MX=12.5,DE=4.6,PL=4.6,EC=3.8,MN=11,DK=2.6,CN=22,GT=2.4,ZA=8.5)
CAR=dict(IN=.34,US=.40,CA=.34,BR=.42,AU=.46,CL=.17,ID=.24,JP=.26,NO=.3,IT=.30,NZ=.34,GB=.34,CU=.40,RU=.26,MX=.36,AR=.33,CN=.40,GR=.40,DK=.55,NP=.34)
def al_de(c,z=1.): return cl(rad(RAD[c])*4.6*z,.17,1.55)
def ang_de(m): return (m['p'][2] if m['p'] else 0.)
# trayectorias: por país, lista de (t,dur,desde,hasta)
TR_={}
def estado(c): L_=TR_.get(c); return (L_[-1][3],L_[-1][5]) if L_ else (CEN[c],0.)
for m in MV: a,ga=estado(m['c']); TR_.setdefault(m['c'],[]).append((m['t'],m['d'],a,tuple(m['p'][:2]) if m['p'] else CEN[m['c']],ga,ang_de(m)))
R_T=next(r for r in CH if r.get('todos'))
for i,c in enumerate([c for c in TR_ if c not in('BO','PK')]): a,ga=estado(c); TR_[c].append((R_T['todos']+.10*(i%11),1.7+.05*(i%4),a,CEN[c],ga,0.))
def donde(c,t):
    """(lon,lat,giro,en_vuelo 0..1 o None, desde_que_aterrizó)"""
    p=(CEN[c],0.,None,9.); 
    for T,d,a,b,ga,gb in TR_.get(c,[]):
        if t<T: break
        u=(t-T)/d
        if u<1: k=s5(u); x=lonlat(slerp(v3(*a),v3(*b),k)); p=(x,ga+(gb-ga)*k+7*math.sin(u*9)*math.sin(math.pi*u),u,0.)
        else: p=(b,gb,None,t-T-d)
    return p
def fuera(c,t): return any(t>=q[0] for q in TR_.get(c,[])) and (donde(c,t)[2] is not None or math.dist(donde(c,t)[0],CEN[c])>.05)
# ---------- cámara
CK=[]
def pon_cam(t,lo,la,al,pi,he,du=1.1,dr=(0,0,-.02,0,3)):
    if CK and t-CK[-1][0]<.2: CK.pop()
    CK.append((t,lo,la,cl(al,.10,2.95),pi*(1-ss((al-.75)/.6)),he*(1-ss((al-1.2)/.6)),du,dr))
s_=1
for k,r in enumerate(CH):
    s_=-s_; c=r['c']; ls=[l for l in I if l['r']==k]
    if c[0]!='*' and not ls[0]['a'].startswith('cam'):
        q=donde(c,r['t0'])[0]; 
        if k==0: pon_cam(-1,74.5,26.5,.95,14,4,.01,(0,0,-.03,0,-1.))
        else: pon_cam(r['t0']-.3,q[0],q[1]-RAD[c]*.05,al_de(c,1.15) if c not in('VA','MC') else .24,14,5*s_,1.25,(0,0,-.025,0,-1.3*s_))
        if c=='GR': pon_cam(r['t0']-.3,28.5,39,.62,14,4*s_,1.25,(0,0,-.03,0,-1.))
    for j,l in enumerate(ls):
        w=l['a'].split()
        if w and w[0]=='cam':
            lo,la,al=map(float,w[1:4]); pon_cam(l['t']-.35,lo,la,al,12 if al<1 else 0,(4 if j%2 else -4)*s_,1.15,(0,0,-.020,0,(1.3 if j%2 else -1.3)))
        elif w and w[0] in('mv','casa'):
            m=next(m for m in MV if abs(m['t']-(l['t']+l['d']-.1))<.02); p=m['p'] or CEN[m['c']]; pon_cam(m['t']-.02,p[0],p[1]-RAD[m['c']]*.05,al_de(m['c'],1.22),12,4*s_,1.75,(0,0,-.02,0,1.2*s_))
        elif w and w[0]=='todos': pon_cam(l['t']-.3,15,22,2.35,0,0,1.5,(-9,0,-.004,0,0))
        elif w and w[0]=='salto' and w[1]=='MC': pon_cam(l['t']+l['d']-.1,103,46.8,.75,12,4,1.3,(0,0,-.02,0,1.))
        elif j and l['c']!='N' and CK and l['t']-CK[-1][0]>2.6: # empujón suave para que nada se quede quieto
            K_=CK[-1]; d=l['t']-K_[0]; z=(.86,1.12)[j%2]; pon_cam(l['t']-.1,K_[1]+K_[7][0]*d,K_[2],K_[3]*z,K_[4] or (12 if K_[3]<.9 else 0),-K_[5],1.0,(K_[7][0],0,-.02 if z>1 else .015,0,-K_[7][4]))
    for T,n in r.get('prueba',[]): p={1:(20,6),2:(-60,-14),0:(96,58)}[n]; pon_cam(T,p[0],p[1],1.75,0,0,1.1,(1,0,-.01,0,0))
CK.sort(key=lambda k:k[0]); CT=[k[0] for k in CK]
# ---------- sonidos
for c,q in TR_.items():
    for T,d,*_ in q: suena('salta',T); suena('golpe',T+d*.97,.5 if T>R_T['todos']-1 else 1.)
for r in CH:
    if 'salto' in r: suena('salta',r['salto'][1]); suena('golpe',r['salto'][1]+.85,.5)
    for T,n in r.get('prueba',[]): suena('salta',T); suena('golpe',T+.8,.7)
for l in I:
    if l['a']=='titulo' : suena('halla',l['t']+l['d']*.62)
    if l['a'].startswith('dato'): suena('halla',l['t']+.1)
    if l['a']=='leyenda': suena('golpe',l['t']+l['d']*.62,1.)
def caja(cx,x,y,w,h,r=24,a=.94):
    for g_,k in((18,.10),(10,.14),(4,.18)): rr(cx,x-g_*.3*Z,y+6*Z-g_*.3*Z,w+g_*.6*Z,h+g_*.6*Z,(r+2)*Z); cx.set_source_rgba(0,.01,.06,k); cx.fill()
    rr(cx,x,y,w,h,r*Z); cx.set_source(lg(0,y,0,y+h,(0,.13,.19,.42,a),(1,.045,.07,.20,a))); cx.fill_preserve(); cx.set_source(lg(x,0,x+w,0,(0,1,.80,.26),(.5,1,1,1),(1,1,.80,.26))); cx.set_line_width(3.4*Z); cx.stroke()
def maleta(cx,x,y,s,a=0.,col=(.80,.33,.16)):
    ink=(.10,.05,.07); cx.save(); cx.translate(x,y); cx.rotate(a); cx.scale(s*Z/100,s*Z/100); cx.set_line_join(ca.LINE_JOIN_ROUND)
    cx.new_path(); cx.arc(0,-44,20,math.pi,0); cx.line_to(20,-34); cx.set_line_width(17); cx.set_source_rgb(*ink); cx.stroke(); cx.arc(0,-44,20,math.pi,0); cx.set_line_width(7); cx.set_source_rgb(.55,.36,.22); cx.stroke()
    rr(cx,-62,-36,124,84,15); cx.set_source(lg(0,-36,0,48,(0,*[min(1,v+.14) for v in col]),(1,*[v*.72 for v in col]))); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(7); cx.stroke()
    for q in(-36,36): cx.rectangle(q-7,-34,14,80); cx.set_source_rgb(.95,.78,.36); cx.fill()
    cx.arc(4,16,13,0,7); cx.set_source_rgb(.35,.75,.95); cx.fill_preserve(); cx.set_line_width(3); cx.set_source_rgb(1,1,1); cx.stroke(); cx.restore()
def grande(c,cam,t): return rad(RAD[c])*cam.px
MOVS=sorted(q[0]+q[1] for c,L_ in TR_.items() for q in L_ if q[0]<R_T['todos']-1)+[]
def cuadro(t):
    r=cap_en(t); kr=CH.index(r); c=r['c']; q=cam_t(t); sh=0
    for p,L_ in TR_.items():
        for T,d,a,b,_,_ in L_: x=t-T-d*.97; sh+=(9 if T>R_T['todos']-1 else 17)*(1-x/.4)**2 if 0<x<.4 and math.acos(cl(float(v3(*b)@v3(q[0],q[1])),-1,1))<.9 else 0
    cam=Cam(q[0],q[1],math.exp(q[2]),q[3],q[4],sh*math.sin(t*83),sh*math.cos(t*71)); al=cam.al; k=cl((math.log(al)-math.log(.004))/(math.log(.4)-math.log(.004))); E.ex=(1.6+6*k*k)*(1-ss((al-.5)/.42))/6371000; E.ex=0 if E.ex*6371000<.05 else E.ex; E.hm=4900.; E.sol=sol_t(q); E.rot=t*.0006; E.noche=0
    F=espacio(cam,t); globo(F,cam,.30*ss((al-.5)/.7)); l,uu=habla(t); l_ok=l and not l.get('mudo')
    fronteras(F,cam,.50); PZ=[]; caras=[]
    # quién está coloreado: mudados siempre, protagonistas de la escena y quien habla
    col={}
    for p in TR_:
        if fuera(p,t): col[p]=1.
        elif donde(p,t)[3]<2.2 and donde(p,t)[3]>0: col[p]=1-ss((donde(p,t)[3]-1.6)/.6)
    for p in(c,r['c2']):
        if p and p[0]!='*' and p not in('MC','VA'): col[p]=max(col.get(p,0),ss((t-r['t0']+.05)/.35)*(1-ss((t-r['t1']+.1)/.25)))
    for z in I:
        if z['t']>t+.3: break
        if z['c'] not in('N','VA','MC') and z['t']+z['d']+2.0>t: col[z['c']]=max(col.get(z['c'],0),ss((t-z['t']+.22)/.22)*(1-ss((t-z['t']-z['d']-1.3)/.5)))
    # huecos
    for p in TR_:
        if fuera(p,t): MODO[p]=('hueco',); pais(F,cam,p,dict(h=.0003,onda=9.,esc=1.,alfa=.78,borde=1.)); MODO.pop(p)
    prb=[z for z in r.get('prueba',[]) if t>=z[0]]
    for p,a in col.items():
        if a<=.01: continue
        o,gi,u,v=donde(p,t); s=dict(h=al*.007,onda=9.,esc=1.,alfa=a,u=9.,canto=1)
        if p=='RU' and prb:
            T,n=prb[-1]; P_={1:(20,6),2:(-60,-14),0:CEN['RU']}; o0=CEN['RU'] if len(prb)==1 else P_[prb[-2][1]]; w=cl((t-T)/.8); o=lonlat(slerp(v3(*o0),v3(*P_[n]),s5(w))); s['h']+=al*.12*4*w*(1-w)*.5
        hs=habla(t); hab=l_ok and l['c']==p; b=boca_(l,uu) if hab else (0,.5)
        if u is not None: s['h']=al*(.012+.17*4*u*(1-u)); s['alto']=1; s['grosor']=.03*al; s['esc']=1+.10*math.sin(math.pi*u)
        elif v<1.2 and p in TR_ and v>0: s['h']=al*(.007+.020*mue(v,2.2,5)*math.exp(-v*4)); s['esc']=1+.07*math.exp(-v*6)*math.cos(v*24); s['halo']=(90,205,255,.8*math.exp(-v*1.6))
        if hab: s['h']+=al*.012*b[0]; s['esc']*=1+.012*b[0]; s['halo']=(120,225,255,.45)
        tb=next((T for T,*_ in TR_.get(p,[]) if 0<T-t<.4),None)
        if tb: s['esc']*=1-.07*ss((t-tb+.4)/.35); gi+=1.6*math.sin(t*60)
        if o!=CEN[p] or gi or u is not None: s['Rm']=rota(CEN[p],o,gi)
        X=v3(*o)
        if float(X@cam.P)/cam.d<(1/cam.d)-.15-rad(RAD[p]): continue
        PZ.append((p,s)); 
        if grande(p,cam,t)>34*Z: caras.append((p,s,b,o,u,v))
    PZ.sort(key=lambda a:(a[1].get('alto',0),-RAD[a[0]])); lim=[p for p,s in PZ if s['alfa']>.5]
    for p,s in PZ: som_pais(cam,p,s,.5*s['alfa'])
    if PZ: echa_sombra(F,3.)
    for p,s in PZ: pais(F,cam,p,s)
    S,cx=lienzo(); S2,c2=lienzo(); vistos=[]
    caras.sort(key=lambda a:(a[4] is not None,-RAD[a[0]]))
    for p,s,b,o,u,v in caras:
        base='feliz'
        if u is not None: base='alucina'
        if any(0<T-t<.5 for T,*_ in TR_.get(p,[])): base='susto'
        e=tuple(EX[base]) if u is not None else gesto(p,t,base); st={k_:s[k_] for k_ in('h','Rm','esc') if k_ in s}; rp=cl(rad(RAD[p])*CAR.get(p,.42)*cam.px,24*Z,160*Z); st['rpx']=rp; st['pcara']=POSC.get(p,CEN[p])
        P_=cara(cx,cam,p,e,mira(p,t),b[0],b[1],parp(p,t),st,s['alfa'],1+.03*math.sin(t*2.2+ord(p[0]))+.10*b[0],1.,0.,(b[0]*.6,b[0]*.6))
        if P_ and 20*Z<P_[0][0]<W-20*Z and 20*Z<P_[0][1]<H-20*Z and rp>30*Z: vistos.append(p)
        if P_ and (u is not None or (kr==0 and p=='PK' and t<MV[0]['t'])): x,y=P_[0]; ms=max(70,rp/Z*1.15); sg=-1 if kr==0 and u is None else 1; maleta(cx,x+rp*1.65*sg,y+rp*.95+(5*Z*math.sin(t*9) if u is None else 0),ms,.25*math.sin(t*8) if u is not None else .06*math.sin(t*5))
    for p,L_ in TR_.items():
        for T,d,a,bb,_,_ in L_:
            x=t-T-d*.97
            if 0<x<1.5:
                P_,vv=cam.p1(v3(*bb))
                if vv: onda3(cx,cam,v3(*bb),x/.9,RAD[p]*2.2); polvo(cx,*P_,x/1.15,40,3); chispas(c2,*P_,x/.65,26,5,((1,1,1),(.6,.9,1),(1,.9,.5)),380) if T<R_T['todos']-1 else None
    # los diminutos: chinchetas
    def chin(p,o,al_,J=0.,ex='listo',b=(0,.5)):
        P_,vv=cam.p1(v3(*o)); R=100*Z*al_*(1+.05*b[0])
        if not vv or R<4: return
        Y=P_[1]-R-44*Z-J; linea(c2,[(P_[0],P_[1]),(P_[0],Y+R)],8*Z,(.08,.05,.1,1)) if J<5 else None; linea(c2,[(P_[0],P_[1]),(P_[0],Y+R)],4*Z,(1,1,1,1)) if J<5 else None; bola_cara(c2,p,P_[0],Y,R,t,ex if isinstance(ex,tuple) else tuple(EX[ex]),*b)
    for p in('VA','MC'):
        if p not in(c,r['c2']): continue
        T=r['salto'][1]; w=cl((t-T)/.85); b=boca_(l,uu) if l_ok and l['c']==p else (0,.5); ent=back((t-(r['t0']+.2 if p=='VA' else T-.3))/.35) if t>(r['t0']+.2 if p=='VA' else T-.3) else 0; sal=1-ss((t-r['t1']+.12)/.2)
        o0,o1=((12.45,41.9),(12.75,42.02)) if p=='VA' else ((98,40),(103,46.6)); o=(o0[0]+(o1[0]-o0[0])*w,o0[1]+(o1[1]-o0[1])*w); chin(p,o,ent*sal,(150 if p=='VA' else 420)*Z*4*w*(1-w),gesto(p,t,'listo'),b); 
        if ent>.5: vistos.append(p)
    mezcla(F,S); F[:]=cv2.add(F,cv2.convertScaleAbs(rayos(t),alpha=.35+.5*ss((al-.6)/.8))) if al>.25 else F; brillo_(F)
    # contador
    n=sum(1 for x in MOVS if t>x)-(0 if t<R_T['todos'] else 0); ult=max([x for x in MOVS if t>x],default=-9)
    if n and t<R_T['todos']+.3:
        a=back((t-MOVS[0])/.3); w,h=330*Z,128*Z; x,y=W-w-36*Z,34*Z; c2.save(); c2.translate(x+w,y); c2.scale(a,a); c2.translate(-w,0); caja(c2,0,0,w,h); maleta(c2,72*Z,72*Z,80,0); traza(c2,'MUDANZAS',132*Z,40*Z,28*Z,tr=1*Z); c2.set_source_rgb(1,1,1); c2.fill(); pu=1+.25*math.exp(-(t-ult)*5); s=str(n); c2.translate(210*Z,86*Z); c2.scale(pu,pu); traza(c2,s,-ancho(s,70*Z)/2,25*Z,70*Z); c2.set_source_rgb(1,.80,.26); c2.fill(); c2.restore()
    for z in I: # leyenda que tapa a Nueva Zelanda
        if z['a']=='leyenda' and z['r']==kr and t>z['t']+z['d']*.62-.25:
            u=t-z['t']-z['d']*.62+.25; k_=1-ss((t-r['t1']+.15)/.2)
            if k_<=0: continue
            Y=H*.5-250*Z-900*Z*(1-cl(u/.25))**2+14*Z*math.exp(-max(0,u-.25)*6)*math.sin(u*30); x=W/2-330*Z; c2.push_group(); rr(c2,x,Y,660*Z,470*Z,14*Z); c2.set_source_rgb(.97,.95,.88); c2.fill_preserve(); c2.set_source_rgb(.12,.10,.16); c2.set_line_width(7*Z); c2.stroke(); traza(c2,'LEYENDA',W/2-ancho('LEYENDA',66*Z)/2,Y+84*Z,66*Z); c2.set_source_rgb(.12,.10,.16); c2.fill()
            for i,(tx,cc) in enumerate((('Mar',(.10,.45,.90)),('Tierra',(.30,.52,.20)),('Desierto',(.88,.72,.42)),('Hielo',(.92,.96,1.)))): yy=Y+(140+78*i)*Z; rr(c2,x+70*Z,yy,96*Z,54*Z,8*Z); c2.set_source_rgb(*cc); c2.fill_preserve(); c2.set_source_rgb(.12,.10,.16); c2.set_line_width(4*Z); c2.stroke(); traza(c2,tx,x+200*Z,yy+44*Z,48*Z); c2.set_source_rgb(.12,.10,.16); c2.fill()
            c2.pop_group_to_source(); c2.paint_with_alpha(k_)
    if l_ok: invitado(c2,l,uu,t,vistos,cam)
    mezcla(F,S2)
    if r['c']=='PK': # noche en la llamada
        nk=ss((t-r['t0'])/.8)*(1-ss((t-TR_['PK'][1][0])/1.2)); F=cv2.addWeighted(F,1-.42*nk,cv2.merge([np.full((H,W),46,np.uint8),np.full((H,W),18,np.uint8),np.full((H,W),8,np.uint8)]),.42*nk,0) if nk>.01 else F
    F=cv2.multiply(F,VIG,scale=1/255)
    if kr and r['h'] and c[0]!='*' or r['h'] in('CAOS','TODOS A CASA'): s=r['h']; texto(F,t-r['t0']-.35,s,W/2/Z,132,min(112,1150/ancho(s,1.)),'oro',2.6,-.015)
    for z in I:
        if abs(z['t']-t)>12: continue
        if z['a']=='titulo': a=z['t']+z['d']*.55; texto(F,t-a,'¿Y SI ME MUDO',W/2/Z,170,150,'blanco',z['t']+z['d']+.5-a,0); texto(F,t-a-.3,'YO TAMBIÉN?',W/2/Z,330,170,'oro',z['t']+z['d']+.2-a,-.02)
        if z['a'].startswith('dato'): s=z['a'][5:]; texto(F,t-z['t']-.1,'DATO REAL',W/2/Z,130,84,'blanco',z['d']-.1); texto(F,t-z['t']-.35,s,W/2/Z,250,128,'oro',z['d']-.35,-.02)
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
