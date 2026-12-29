# LOS PAÍSES JUEGAN AL ESCONDITE: globo de satélite sin banderas; los países se camuflan con terreno
import g
from arte import *
import bisect
from linea import I,T,V,FIN,IT,VO,CH,C as linea_C; TL=dict(FIN=FIN)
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
SINESC=[0]
def flag_(c,n=600):
    if c=='M_CHH' and SINESC[0]: return _fl('M_CHX',n)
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
    e=VO[l['id']]['env']; a=int(u*60); f=lambda j:e[min(max(j,0),len(e)-1)]; b=(f(a)+f(a+1)+f(a-1)+f(a+2)+f(a-2))/5; return cl(b*(1.75 if linea_C=='bo' and l['c']!='N' else 1.1)-.08),.30+.65*(.5+.5*math.sin(u*9.3))
def mira(c,t): h=sum(map(ord,c)); q=t*.8+h*.37; s=math.floor(q); r=lambda n,k:math.sin(n*12.9898+k*78.233+h)*43758.5453%1*2-1; f=eo((q-s)/.12); return .6*(r(s-1,1)*(1-f)+r(s,1)*f),.32*(r(s-1,2)*(1-f)+r(s,2)*f)
ABIERTO={}
def parp(c,t):
    if c in ABIERTO: return ABIERTO[c](t)
    return parp0(c,t)
def parp0(c,t): p=(t+sum(map(ord,c))*.37)%3.3; return math.sin(cl(p/.16)*math.pi) if p<.16 else 0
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
TONO={}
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
# ---------- SHORTS EN INGLÉS
import arte as _ar
_ar.tono=lambda c:np.array(np.minimum(255,g.tono(c)*1.42),float)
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

CEN.update(AT=(14.2,47.5),IN=(79.5,22.5),PK=(69.5,30),GB=(-2.6,54.4),AR=(-65,-37),BR=(-53,-11),MX=(-102,24),DE=(10.3,51.1),DK=(9.6,56),VA=(12.45,41.9),SE=(15.5,62),NO=(9.5,61.2),FI=(26,64),NL=(5.4,52.2),AE=(54.3,23.8),TR=(35,39),CY=(33.2,35),CU=(-79,21.8),PE=(-75,-9.5),BE=(4.6,50.6),AU=(134,-25),NZ=(172,-42),IS=(-18.8,65),ES=(-3.7,40.2),PT=(-8,39.6),CH=(8.2,46.8),IT=(12.5,42.8),FR=(2.5,46.6),GR=(22.5,39.3),EG=(29.5,26.5),JP=(138,37),UY=(-56,-32.8),US=(-99,40),RU=(100,62),CO=(-73,4),CA=(-100,60),CN=(103,35.5))
POSC.update(IT=(11.6,44),JP=(138.3,36.4),NZ=(171,-43.6),AR=(-65,-35),GB=(-1.6,52.9),FI=(26,63.5),DK=(9.2,55.9),CA=(-107,59),AU=(134,-25),US=(-99,40),SE=(15,61),IN=(79.5,20.5),RU=(100,62),NO=(9.5,61.2))
RAD=dict(AT=3.0,VA=1.3,CY=1.6,IT=6.5,JP=8.5,FR=6,RU=34,IS=3.8,PT=3.4,EG=6.5,GR=5,NZ=7,ES=6.2,CH=2.2,IN=14,PK=9,GB=5.4,AU=19,BR=20,AR=16,US=23,CA=24,MX=12.5,DE=4.6,DK=2.6,CN=22,UY=3.6,SE=7.5,NO=6.5,FI=5.5,NL=2.3,AE=3.2,TR=8,CU=5.8,PE=9,BE=1.9,CO=8.5)
CAR=dict(AT=.34,IN=.34,US=.38,CA=.34,BR=.42,AU=.46,JP=.26,IT=.30,NZ=.34,GB=.34,RU=.26,MX=.36,AR=.33,CN=.40,GR=.40,DK=.55,NO=.26,SE=.26,CU=.32,AE=.40)
ANC=dict(AT=(17.2,46.0),US=(-96,33),MX=(-98,18.5),AR=(-62,-44),BR=(-45,-17),FR=(5,44.6),IT=(16,40),GB=(1.5,51.2),EG=(33.4,23),UY=(-54,-35),SE=(17,58),DK=(12,54.6),FI=(29,61.5),NO=(6,58.6),ES=(0,38),DE=(13.6,49.4),CH=(10.4,46.0),NL=(3.6,51.5),VA=(13.2,41.0),CA=(-88,51),AU=(147,-34),AE=(56.6,22),TR=(41,37),GR=(25,36.6),NZ=(176,-39.4),CU=(-75.5,20),IN=(86,18),PK=(65,26.5),CO=(-70,1),IS=(-14,63.6),PE=(-72,-15.5),CN=(116,27),RU=(130,56))
CEN.update(UA=(31.4,48.9),DK=(9.6,56),SE=(15.5,62),NO=(10,62),PL=(19.3,52),IE=(-8,53.3),NL=(5.4,52.2),BE=(4.6,50.6),PT=(-8,39.6)); RAD.update(UA=7.5,PL=4.6,IE=2.7); CAR.update(UA=.42,PL=.50,IE=.55,DK=.60); POSC.update(US=(-98,39.5),SE=(15,61),PL=(19.3,52),IE=(-7.9,53.2),UA=(31.4,48.9))
for _c in g.G: RAD.setdefault(_c,max(1.5,float(g.G[_c]['r'])))
RAD.update(TH=6,ID=16,PH=7,SG=2); CAR.update(ID=.22,TH=.36,PH=.4)
def halo_(cx,P,r): cx.arc(P[0],P[1],r,0,7); cx.set_source(rg(P[0],P[1],0,r,(0,1,.93,.6,.55),(.6,1,.8,.3,.22),(1,1,.7,.2,0))); cx.fill()
def cara_de(l): return l['e']
def arco_(a,b,u): X=slerp(v3(*a),v3(*b),u); return deg(math.atan2(X[1],X[0])),deg(math.asin(cl(float(X[2]),-1,1)))
def base(t,q,nub=.30):
    cam=Cam(q[0],q[1],math.exp(q[2]),q[3],q[4],q[5] if len(q)>5 else 0,q[6] if len(q)>6 else 0); al=cam.al; k=cl((math.log(al)-math.log(.004))/(math.log(.4)-math.log(.004))); E.ex=(1.6+6*k*k)*(1-ss((al-.5)/.42))/6371000; E.ex=0 if E.ex*6371000<.05 else E.ex; E.hm=4900.; E.sol=sol_t(q); E.rot=t*.0006; E.noche=0; F=espacio(cam,t); globo(F,cam,nub*ss((al-.5)/.7)); fronteras(F,cam,.50); return F,cam
def pon_paises(F,cam,PZ,t,l,uu):
    """PZ: [(c,st,expresión,mirada)]: país extruido con su cara"""
    S,cx=lienzo(); N_=[]
    for c,s,ex,mi in PZ:
        hab=l and l['c']==c; b=boca_(l,uu) if hab else (0,.5); s=dict(dict(h=cam.al*.010,onda=9.,esc=1.,alfa=1,u=9.,canto=1),**s)
        if c=='US': s['sin']=50.5
        if hab: s['h']+=cam.al*(.010+.012*b[0]); s.setdefault('halo',(120,225,255,.45)); ex=l['e']
        N_.append((c,s,ex,mi,b))
    for c,s,*_ in N_: som_pais(cam,c,s,.5*s['alfa'])
    echa_sombra(F,3.)
    for c,s,*_ in N_: pais(F,cam,c,s)
    for c,s,ex,mi,b in N_:
        if s.get('sincara'): continue
        st={k_:s[k_] for k_ in('h','Rm','esc') if k_ in s}; rp=s.get('rp') or cl(rad(RAD[c])*s['esc']*CAR.get(c,.42)*cam.px,30,185); st['rpx']=rp; st['pcara']=s.get('pc') or POSC.get(c,CEN[c]); st['tcara']=3
        cara(cx,cam,c,tuple(EX[ex]) if isinstance(ex,str) else ex,mi,b[0],b[1],parp(c,t),st,s['alfa'],1+.03*math.sin(t*2.2+ord(c[0]))+.10*b[0],1.,0.,(b[0]*.6,b[0]*.6))
    mezcla(F,S)
def sub(F,t):
    l=next((z for z in I[::-1] if z['t']-.02<=t<z['t']+z['d']+.10),None)
    if not l: return
    w=l['tx'].split(); L_=[len(x)+1.5+(3 if x[-1] in '.!?…,' else 0) for x in w]; tot=sum(L_); u=cl((t-l['t'])/l['d'],0,.999)*tot; a=0
    for k,x in enumerate(L_):
        if a+x>u: break
        a+=x
    G_=[]; cur=[]
    for i,x in enumerate(w):
        if cur and sum(ancho(w[j].upper(),88)+22 for j in cur+[i])>900: G_.append(cur); cur=[]
        cur.append(i)
    G_.append(cur); g_=next(q for q in G_ if k in q); tam=88; esp=22; wt=sum(ancho(w[j].upper(),tam) for j in g_)+esp*(len(g_)-1); x=(W-wt)/2; S,cx=lienzo(); cx.set_line_join(ca.LINE_JOIN_ROUND)
    for j in g_:
        s=w[j].upper(); an=ancho(s,tam); z=1+.14*(j==k)*math.exp(-7*max(0,(u-a)/tot*l['d'])); cx.save(); cx.translate(x+an/2,1480); cx.scale(z,z); traza(cx,s,-an/2,0,tam); cx.set_source_rgb(.05,.04,.09); cx.set_line_width(24); cx.stroke(); traza(cx,s,-an/2,0,tam); cx.set_source_rgb(*((1,.86,.18) if j==k else (1,1,1))); cx.fill(); cx.restore(); x+=an+esp
    mezcla(F,S)
def titulo(F,L_,y,t,t0,t1,tam=104):
    for i,(s,c) in enumerate(L_): e=.6 if t0<=0 else 0; texto(F,t-t0+e-.07*i,s,540,y+i*tam*1.08,min(tam,tam*960/ancho(s,tam)),c,t1-t0+e)
def vibra(t,L_): return sum(k*math.exp(-7*(t-b))*math.sin((t-b)*70) for b,k in L_ if 0<t-b<1)
def rayo_viento(cx,P,Q,u,n,sd,ancho_=1.):
    """nube del estornudo: gotas y rizos que salen de P hacia Q"""
    if not 0<u<1: return
    r=np.random.RandomState(sd); D_=np.array(Q)-np.array(P); L__=np.linalg.norm(D_); d=D_/L__; m=np.array([-d[1],d[0]])
    for i in range(n):
        v=r.uniform(.45,1.25); a=r.uniform(-1,1)*.42*ancho_; s=eo(u*1.15)*v; X=np.array(P)+d*L__*s+m*L__*s*a; q=r.uniform(8,26)*(1-u)**.7*ancho_
        cx.arc(X[0],X[1],q,0,7); cx.set_source_rgba(*((.80,.95,1) if i%3 else (1,1,1)),.9*(1-u)); cx.fill()
    for i in range(7): a=(i-3)*.13*ancho_; s0,s1=eo(u)*.35,eo(u)*1.05; A,B=[np.array(P)+d*L__*s+m*L__*s*a for s in(s0,s1)]; cx.move_to(*A); cx.line_to(*B); cx.set_source_rgba(1,1,1,.75*(1-u)); cx.set_line_width(10*(1-u)*ancho_+2); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.stroke()
def bola_pin(cx,c,cam,R,t,ex,b,lado=(-1,-.55)):
    p,v=cam.p1(v3(*CEN[c])); X,Y=p[0]+lado[0]*190,p[1]+lado[1]*220
    if v and R>5: linea(cx,[(p[0],p[1]),(X,Y)],10,(.08,.05,.1,1)); linea(cx,[(p[0],p[1]),(X,Y)],5,(1,1,1,1)); cx.arc(p[0],p[1],11,0,7); cx.set_source_rgb(1,.84,.25); cx.fill_preserve(); cx.set_source_rgb(.1,.06,.05); cx.set_line_width(3); cx.stroke(); bola_cara(cx,c,X,Y,R,t,tuple(EX[ex]),*b)
    return X,Y
CK=[]
def K_(t,lo,la,al,pi=0,he=0,du=.5,dr=(0,0,-.03,0,0)): CK.append((t,lo,la,al,pi,he,du,dr))
ini=lambda c,m=640,dy=0:(CEN[c][0],CEN[c][1]+dy,2*rad(RAD[c])*1568/m)
def K_(t,lo,la,al,pi=0,he=0,du=.5,dr=(0,0,-.03,0,0)): CK.append((t,lo,la,al,pi,he,du,dr))

SCN=linea_C
CEN['SG']=(103.82,1.36); CAR.update(CL=.55); RAD.update(FR=6,KR=2.6,CL=9,PT=3.4,IE=2.9,CH=2.0)
AL=dict(FR=.40,DE=.32,GB=.42,IT=.44,US=1.15,RU=1.75,MX=.85,BR=1.05,CN=1.0,IN=.70,IE=.17,JP=.42,CA=1.5,ES=.42,PT=.24,CH=.14,NZ=.52,AU=1.05,CL=1.15,KR=.22,FI=.46,VA=.12)
def cam_a(t,c,al=None,dx=0,dy=0,du=.34,dr=None):
    k=len(CK); a=al or AL[c]; K_(t,CEN[c][0]+dx,CEN[c][1]+dy,a,10 if a<.9 else 0,3*(-1)**k,du,dr or (0,0,-.05,0,-1.4*(-1)**k))
QT=[]
_texto=texto
def texto(F,*a,**k): QT.append((a,k))
def quien(t): return [l for l in I if l['t']-.12<=t][-1] if t>=I[0]['t']-.12 else I[0]
def desde(i,t): return t-T[i]
def P2(cam,c): p,_=cam.p1(v3(*POSC.get(c,CEN[c]))); return float(p[0]),float(p[1])
def caja_(cx,x,y,w,h,r=30,co=(.07,.06,.16),a=.92):
    for q,k in((7,(.03,.02,.06)),(0,co)): cx.new_sub_path(); cx.arc(x+w-r+q,y+r-q,r,-math.pi/2,0); cx.arc(x+w-r+q,y+h-r+q,r,0,math.pi/2); cx.arc(x+r-q,y+h-r+q,r,math.pi/2,math.pi); cx.arc(x+r-q,y+r-q,r,math.pi,1.5*math.pi); cx.close_path(); cx.set_source_rgba(*k,a); cx.fill()
def letra(cx,s,x,y,tam,col=(1,1,1),b=.2,ang=0,z=1.):
    if z<=.02: return
    an=ancho(s,tam); cx.save(); cx.translate(x,y); cx.rotate(ang); cx.scale(z,z); cx.set_line_join(ca.LINE_JOIN_ROUND); traza(cx,s,-an/2,0,tam); cx.set_source_rgb(.05,.04,.09); cx.set_line_width(tam*b); cx.stroke(); traza(cx,s,-an/2,0,tam); cx.set_source_rgb(*col); cx.fill(); cx.restore()
def velo(F,a,col=(30,10,8)): # oscurece
    return F if a<=.01 else cv2.addWeighted(F,1-a,np.full_like(F,col),a,0)
def foco(F,x,y,R,a):
    if a<=.02: return F
    m=np.zeros((H//4,W//4),np.uint8); cv2.circle(m,(int(x*W/1080/4),int(y*W/1080/4)),int(R*W/1080/4),255,-1,cv2.LINE_AA); m=cv2.GaussianBlur(m,(0,0),14); m=cv2.resize(m,(W,H)); k=cv2.addWeighted(m,a,np.full_like(m,255),1-a,0); return cv2.multiply(F,cv2.merge([k]*3),scale=1/255)
def zetas(cx,x,y,t,n=3,tam=70,al=1.):
    for i in range(n): u=(t*.55+i/n)%1; cx.push_group(); letra(cx,'Z',x+60*u+26*math.sin(t*2+i),y-230*u,tam*(.5+.7*u),(.75,.88,1)); cx.pop_group_to_source(); cx.paint_with_alpha(al*math.sin(math.pi*u))
def st_(c,cam,t0,t,**k): a=back((t-t0+.05)/.28); return dict(dict(alfa=cl(a),h=cam.al*.010*max(.2,a)),**k)
def vuelo_p(cam,a,b,u,alt): # punto que vuela entre dos países en pantalla
    lo,la=arco_(CEN[a],CEN[b],ss(u)); p,_=cam.p1(v3(lo,la)); return p[0],p[1]-alt*4*u*(1-u)
def arco_(a,b,u): X=slerp(v3(*a),v3(*b),u); return deg(math.atan2(X[1],X[0])),deg(math.asin(cl(float(X[2]),-1,1)))
Z2=W/1080
UI=[]
def lz(): S,cx=lienzo(); return S,cx
def fin_(F,S): mezcla(F,S); brillo_(F); return F
SFX=[]
def fx(n,t,g): SFX.append((n,round(t,3),g))

# ================= UN ESTADO DE MÉXICO CONTRA TU PAÍS
KM=6371.; PK=json.load(open('pack.json')); INF=json.load(open('datos.json'))
def off(c0,x,y): # punto a x km al este e y km al norte de c0 (lon,lat), proyección equivalente
    F_=marco(*c0); r=math.hypot(x,y)/KM; 
    if r<1e-9: return c0
    w=2*math.asin(r/2); d=np.array([x,y])/math.hypot(x,y); X=F_[:,2]*math.cos(w)+(F_[:,0]*d[0]+F_[:,1]*d[1])*math.sin(w); return lonlat(X)
CC={k:tuple(map(float,g.G[k]['c'])) for k in('M_COA','M_SIN','M_YUC','M_DUR','M_CHH','GR','CR','CH','CU','BE','SV')}
CC.update(GR=(22.9,38.9),CU=(-79.3,21.7),CR=(-84.1,9.85),CH=(8.2,46.8),BE=(4.6,50.6),SV=(-88.9,13.75))
# cara: posición (lon,lat) dentro de la figura y radio en km
CA_={'M_COA':((-102.1,27.5),112),'M_SIN':((-107.25,24.75),82),'M_YUC':((-88.95,20.75),68),'M_DUR':((-104.8,24.9),98),'M_CHH':((-106.2,28.6),135),'GR':((21.95,39.35),88),'CR':((-84.0,10.0),52),'CH':((8.25,46.82),62),'CU':((-78.5,21.45),58),'BE':((4.75,50.6),56),'SV':((-88.85,13.75),46)}
AZ=dict(oro=(70,195,255)); T_=T
S1=.30; S2=T['2f']+1.0; S3=T['5f']+1.0; S4=T['7f']+1.0
# duelo: estado, país, golpe, entra, se aparta, sale, (dx,dy) km del estado apartado, al lejos, al cerca
DU=[dict(e='M_COA',p='GR',s=S1,i=-9,q=T[1]+.02,f=T[2]-.12,d=(-215,640),a=.345,b=.285,cy=290),
    dict(e='M_SIN',p='CR',s=S2,i=T[2]-.10,q=T[4]-.12,f=T[5]-.12,d=(60,500),a=.275,b=.225,cy=215),
    dict(e='M_YUC',p='CH',s=S3,i=T[5]-.10,q=T[6]-.10,f=T[7]-.12,d=(0,270),a=.142,b=.118,cy=110),
    dict(e='M_DUR',p='CU',s=S4,i=T[7]-.10,q=T[8]-.10,f=T[10]-.12,d=(-40,455),a=.292,b=.255,cy=200)]
def ext(c):
    F_=marco(*CC[c]); P=[]
    for R_,cc,r,ll,ar in g.G[c]['L'][1]:
        if ar<.03: continue
        d=R_[0]@F_[:,2]; f=np.sqrt(2/(1+d)); P.append(np.stack([R_[0]@F_[:,0]*f,R_[0]@F_[:,1]*f],1)*KM)
    P=np.concatenate(P); return P[:,0].min(),P[:,0].max(),P[:,1].min(),P[:,1].max()
Y0_,Y1_=405,1135 # franja libre entre el rótulo y las barras
for D,sep in zip(DU,(-150,-150,22,-55)): # sep: hueco en km (negativo = encajan en diagonal)
    Y0_=430 if D is DU[0] else 405; e_,p_=ext(D['e']),ext(D['p']); dy=p_[3]-e_[2]+sep; dx=D['d'][0]; al_=max((dy+e_[3]-p_[2])/(Y1_-Y0_),(max(p_[1],dx+e_[1])-min(p_[0],dx+e_[0]))/940)*1568/KM*1.03; D['d']=(dx,dy); D['a']=al_
    D['cy']=(dy+e_[3]+p_[2])/2-((960-(Y0_+Y1_)/2)*al_*KM/1568); t_=max(e_[3],p_[3]); b_=min(e_[2],p_[2]); D['b']=min(al_*.88,max(al_*.78,(t_-b_)/(Y1_-Y0_-60),(max(p_[1],e_[1])-min(p_[0],e_[0]))/1000)*1568/KM*1.04); D['cb']=(t_+b_)/2-((960-(Y0_+Y1_)/2)*D['b']*KM/1568); D['cx']=(max(p_[1],dx+e_[1])+min(p_[0],dx+e_[0]))/2; D['cxb']=(max(p_[1],e_[1])+min(p_[0],e_[0]))/2; print(D['e'],round(D['a'],3),round(D['b'],3),round(dy),file=sys.stderr)
NOMB=dict(M_COA='COAHUILA',M_SIN='SINALOA',M_YUC='YUCATÁN',M_DUR='DURANGO',M_CHH='CHIHUAHUA',GR='GRECIA',CR='COSTA RICA',CH='SUIZA',CU='CUBA',BE='BÉLGICA',SV='EL SALVADOR')
def camd(t,D,cerca,du,dr=(0,0,0,0,0),x=0): lo,la=off(CC[D['p']],D['cxb' if cerca else 'cx'],D['cb' if cerca else 'cy']); K_(t,lo,la,D['b' if cerca else 'a'],0,0,du,dr)
camd(-2,DU[0],False,.01,(0,0,-.02,0,0)); 
for n,D in enumerate(DU):
    if n: camd(D['i']-.32,D,False,.62,(0,0,-.022,0,.5*(-1)**n))
    camd(D['s']-.16,D,True,.40,(0,0,-.05,0,.8*(-1)**n)); camd(D['q'],D,False,.42,(0,0,-.018,0,-.7*(-1)**n))
C0=CC['M_CHH']; TF=T[10]-.42; LL=[T[11],T[12],T[13],T[14]]; A5=.268
K_(TF,*off(C0,0,-160),A5,0,0,.62,(0,0,-.03,0,.5)); K_(T[11]-.35,*off(C0,0,-172),.252,0,0,.6,(0,0,-.012,0,-.5)); K_(T[15]-.1,*off(C0,0,-172),.245,0,0,.5,(0,0,-.02,0,.6))
TL_=T[16]+.02; camd(TL_,DU[0],False,.85,(0,0,-.02,0,0))
for n,D in enumerate(DU):
    if n: fx('Swoosh_0%d.wav'%(n+1),D['i']-.30,.20); [fx('k_pepSound%d.wav'%(1 if j<2 else 3),D['s']-.99+.33*j,.13) for j in range(3)]
    fx('impact_big',D['s'],.46); fx('TOONBoing_BounceCartoony_0%d.wav'%(n%4+1),D['s']+.05,.09); fx('WhooshSmall_0%d.wav'%(n%3+1),D['q'],.17)
    if n: fx('k_handleCoins.wav',D['s']+.12,.06)
fx('Swoosh_06.wav',TF,.20); [ (fx('WhooshSmall_0%d.wav'%(i%3+1),x-.2,.15),fx('TOONBoing_BounceCartoony_0%d.wav'%(i%4+1),x+.16,.12)) for i,x in enumerate(LL)]; fx('k_jingles_NES07.wav',T[15]-.18,.07); fx('Swoosh_01.wav',TL_,.18)
def esp(cam,h,h0): return (cam.al-h)/(cam.al-h0) # compensa que lo que está más alto se vea más grande: la escala queda igual
def contorno(F,cam,c,h,a,col=(255,255,255)):
    if a<=.02: return
    Tt=F.copy()
    for R,cc,r,ll,ar in g.G[c]['L'][0]:
        if ar<.03: continue
        s,v=cam.pr(R[0]*(1+h)); cv2.polylines(Tt,[fija(s)],True,(20,12,8),9,cv2.LINE_AA,4); cv2.polylines(Tt,[fija(s)],True,col,5,cv2.LINE_AA,4)
    F[:]=cv2.addWeighted(Tt,a,F,1-a,0)
def figura(cam,c,cen,giro=0,h=.010,alza=0,alfa=1.,ex='feliz',mi=(0,0),cara_=1.,pc=None,rk=None,halo=None,z=1.,borde=None):
    return dict(c=c,Rm=rota(CC[c],cen,giro),h=h*cam.al+alza*cam.al,alfa=alfa,ex=ex,mi=mi,cara=cara_,pc=pc,rk=rk,halo=halo,z=z,borde=borde)
def pinta(F,cam,Q_,t,l,uu,entre=None):
    """figuras rígidas a tamaño real: giran sobre la esfera, nunca se deforman; la cara siempre derecha"""
    S,cx=lienzo(); h0=.010*cam.al
    for q in Q_:
        c=q['c']; hab=l and l['c']==c; b=boca_(l,uu) if hab else (0,.5); q['b']=b; q['ex']=l['e'] if hab else q['ex']; h=q['h']+cam.al*.004*b[0]; e=esp(cam,h,h0)*q['z']; es=c[:2]=='M_'
        st=dict(amin=.012 if c in('GR','CR') else 0,h=h,onda=9.,esc=e,alfa=q['alfa'],Rm=q['Rm'],canto=1,grosor=cam.al*(.016 if es else .012),borde=5 if es else 1.6 if c=='GR' else 3.2); a_=.5+.35*b[0]
        st['halo']=(*( (60,190,255) if es else (255,225,150)),(.55 if es else .0)+(.35*a_ if hab else 0)); 
        if st['halo'][3]<.02: st.pop('halo')
        q['st']=st
    for k,q in enumerate(Q_):
        som_pais_(cam,q,.42*min(1,q['alfa']*1.2)); echa_sombra(F,3.+min(9,(q['h']-h0)/cam.al*150)); pais(F,cam,q['c'],q['st'])
        if entre and entre[0]==k: contorno(F,cam_rm(cam,q),*entre[1:])
    for q in Q_:
        if q['cara']<=.02: continue
        c=q['c']; b=q['b']; p0,rk=CA_[c]; p0=q['pc'] or p0; rk=q['rk'] or rk; X=v3(*p0); X=q['Rm']@X; rp=cl(rk*cam.px/KM,54 if c[:2]=='M_' or len(Q_)!=2 or Q_[0]['c']=='M_CHH' else 92,170)*(.6+.4*q['cara']); cara(cx,cam,c,tuple(EX[q['ex']]),q['mi'],b[0],b[1],parp(c,t),dict(h=q['h']+cam.al*.004*b[0],rpx=rp,pcara=lonlat(X),tcara=3),q['cara'],1+.025*math.sin(t*2.2+ord(c[-1]))+.09*b[0],1.,0.,(b[0]*.6,b[0]*.6))
    mezcla(F,S)
def som_pais_(cam,q,a):
    d=min((q['h'])*cam.px*.30+5,90)
    for R,cc,r,ll,ar in g.G[q['c']]['L'][1][:14]:
        X=R[0]@q['Rm'].T; s,v=cam.pr(X)
        if v.mean()>.6: sombra(s+[d,d*1.15],a)
class cam_rm:
    def __init__(s,cam,q): s.cam=cam; s.R=q['Rm']; s.al=cam.al
    def pr(s,X): return s.cam.pr(X)
def marcador_(cx,t):
    e=sum(t>=x for x in(S1+.5,S2+.45,S4+.45,T[15]-.15)); p=int(t>=S3+.45); u=min([1]+[ (t-x)/.35 for x in(S1+.5,S2+.45,S4+.45,T[15]-.15,S3+.45) if t>=x])
    if t>TL_: a=1-ss((t-TL_)/.5)
    else: a=ss((t-T[2]+.35)/.35)
    if a<=.02: return
    cx.save(); cx.translate(0,-170*(1-a)); caja_(cx,110,96,860,104,34); z=1+.35*math.sin(math.pi*cl(u)); ult='e' if not(S3+.45<=t<S4+.45) else 'p'
    letra(cx,'ESTADOS',290,166,54,(1,.80,.30)); letra(cx,'PAÍSES',800,166,54,(.62,.88,1)); letra(cx,str(e),480,174,84,(1,.80,.30),z=z if ult=='e' else 1); letra(cx,'-',540,166,70); letra(cx,str(p),600,174,84,(.62,.88,1),z=z if ult=='p' else 1); cx.restore()
def miles(v): return f'{int(round(v)):,}'.replace(',','.')
def barras(*a): UI.append(lambda cx:barras_(cx,*a[1:]))
def marcador(cx,t): UI.append(lambda cx:marcador_(cx,t))
def barras_(cx,t,t0,ts,t1,n1,v1,n2,v2,vm=None,u2=None):
    """dos barras con superficie oficial; antes del golpe, interrogación"""
    a=back((t-t0)/.35)*(1-ss((t-t1+.22)/.2)); u=eo((t-ts-.12)/.75); vm=vm or max(v1,v2)
    if a<=.02: return
    for i,(n,v,c1,c2) in enumerate(((n1,v1,(1,.72,.16),(.93,.46,.05)),(n2,v2,(.36,.74,1),(.10,.42,.86)))):
        y=1176+i*98; w=900; x=90-(1-cl(a))*1000*(1 if i==0 else -1); uu=u if not(i and u2 is not None) else 1; caja_(cx,x,y,w,82,26,a=.90); f=max(.0,uu*v/vm)*(w-16)
        if f>30: rr(cx,x+8,y+8,f,66,19); cx.set_source(lg(0,y,0,y+82,(0,*c1),(1,*c2))); cx.fill(); rr(cx,x+14,y+12,max(8,f-12),20,10); cx.set_source_rgba(1,1,1,.20); cx.fill()
        tam=50; cx.set_line_join(ca.LINE_JOIN_ROUND)
        for s,X in((n,x+30),((miles(v*uu)+' km²') if (t>=ts+.12 and u2 is None) or (u2 is not None and v>1.5) else '¿?',None)):
            X=X if X is not None else x+w-30-ancho(s,tam); traza(cx,s,X,y+59,tam); cx.set_source_rgb(.05,.04,.09); cx.set_line_width(11); cx.stroke(); traza(cx,s,X,y+59,tam); cx.set_source_rgb(1,1,1); cx.fill()
def onda(cx,x,y,u,col=(1,1,1),R=620):
    for d in(0,.10):
        v=(u-d)/.55
        if 0<v<1: cx.arc(x,y,120+R*eo(v),0,7); cx.set_source_rgba(*col,.75*(1-v)); cx.set_line_width(30*(1-v)+2); cx.stroke()
def reloj(cx,x,y,R,u): # segundo para adivinar
    a=back(u/.12)*(1-ss((u-.93)/.07)); 
    if a<=.02: return
    cx.save(); cx.translate(x,y); cx.scale(a,a); cx.arc(0,0,R+10,0,7); cx.set_source_rgba(.05,.04,.12,.92); cx.fill(); cx.arc(0,0,R-8,-math.pi/2,-math.pi/2+6.283*(1-u)); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_source_rgb(1,.82,.2) if u<.66 else cx.set_source_rgb(1,.35,.25); cx.set_line_width(14); cx.stroke(); letra(cx,'?',0,R*.42,R*1.25); cx.restore()
def duelo(t,D,n,fin=False):
    q_=list(cam_t(t)); sh=vibra(t,[(D['s'],15)]) if not fin else 0; F,cam=base(t,[*q_,sh,sh*.6]); l,uu=habla(t); E_,P_=D['e'],D['p']; gana=INF[E_]>INF[P_]; k0=CC[P_]; ya=t>=D['s'] and not fin
    # estado: flota -> cae -> encima -> se aparta
    flo=10*math.sin(t*2.1+n); dx,dy=D['d']; ent=back((t-D['i'])/.45) if n else 1; u=ei((t-D['s']+.20)/.20) if not fin else 0; v=s5((t-D['q'])/.34) if not fin else 0; k=(u if not ya else 1-v); k=k if not fin else 0
    sal=0; X=dx*(1-k); Y=dy*(1-k)+(flo*.6)*(1-k)+(1-ent)*D['a']*KM*.9; giro=(4*math.sin(t*1.7+n))*(1-k); alz=.045*(1-k)+.0035*k
    if ya and v>0: alz+=.05*math.sin(math.pi*v)
    lo=off(k0,X,Y); ce=(1-ss((k-.45)/.35)) if u<1 or ya else 1; ce=cl(ce) if k>0 else 1.
    exE='listo' if ya and gana else 'triste' if ya else 'listo' if n and D['s']-1.05<t else 'feliz'; exP=('miedo' if u>0 else 'duda') if not ya else ('triste' if gana else 'listo'); temb=6*math.exp(-6*max(0,t-D['s']))*math.sin(t*50) if ya else 0
    ap=ss((t-(D['i']-.05))/.3) if n else 1
    Pq=figura(cam,P_,k0,giro=temb*.4+(1.4*math.sin(t*1.9+n) if 1 else 0)*(1-k),h=.010,alfa=ap,ex=exP,mi=(.1*math.sin(t*1.3),-.75) if not ya or v<.5 else (.15*math.sin(t),-.35),cara_=ce*ap)
    Eq=figura(cam,E_,lo,giro,h=.010,alza=alz,alfa=1-.17*k,ex=exE,mi=(.1*math.sin(t*1.1),.75*(1-k)) if not ya or v>.5 else (0,.1))
    pinta(F,cam,[Pq,Eq],t,l,uu); 
    if k>.5: contorno(F,cam_g(cam,Pq),P_,.0145*cam.al,(k-.5)*1.9)
    if k>.5: # la cara del estado, siempre por encima del contorno
        S,cx=lienzo(); q=Eq; b=q['b']; p0,rk=CA_[E_]; Z_=q['Rm']@v3(*p0); cara(cx,cam,E_,tuple(EX[q['ex']]),q['mi'],b[0],b[1],parp(E_,t),dict(h=q['h']+cam.al*.004*b[0],rpx=cl(rk*cam.px/KM,54,170),pcara=lonlat(Z_),tcara=3),1.,1+.025*math.sin(t*2.2+ord(E_[-1]))+.09*b[0],1.,0.,(b[0]*.6,b[0]*.6)); mezcla(F,S)
    S,cx=lz(); p,_=cam.p1(v3(*k0))
    if ya: onda(cx,p[0],p[1],t-D['s'],(1,.95,.7))
    if n and not fin: 
        barras(cx,t,D['i']+.55 if n!=1 else T[2]+.8,D['s'],D['f'],NOMB[E_],INF[E_],NOMB[P_],INF[P_])
        if D['s']-1.0<=t<D['s']: a_,_=cam.p1(v3(*lo)); reloj(cx,925,690,62,t-D['s']+1.0)
    elif not fin: barras(cx,t,S1+.12,S1,D['f'],NOMB[E_],INF[E_],NOMB[P_],INF[P_])
    marcador(cx,t); fin_(F,S)
    if n and D['s']-1.0<=t<D['s']: texto(F,t-D['s']+1.0,'¿QUIÉN GANA?',540,288,96,'blanco',1.02)
    if n and ya: texto(F,t-D['s']-.14,'¡GANA '+NOMB[E_ if gana else P_]+'!',540,288,min(100,100*840/ancho('¡GANA '+NOMB[E_ if gana else P_]+'!',100)),'oro' if gana else 'hielo',D['f']-D['s']-.14)
    return F
class cam_g: # contorno del país con su giro
    def __init__(s,cam,q): s.c=cam; s.R=q['Rm']
    def pr(s,X): return s.c.pr(X@s.R.T)
def final(t):
    F,cam=base(t,[*cam_t(t),*( [vibra(t,[(x+.16,7) for x in LL])]*2)]); l,uu=habla(t); n_in=[ (t-x+.22)/.38 for x in LL]; hay=ss((t-LL[0]+.4)/.35); p0=CA_['M_CHH'][0]; lib=off(C0,PK['v'][12]*100,PK['v'][13]*100); pc=(p0[0]+(lib[0]-p0[0])*hay,p0[1]+(lib[1]-p0[1])*hay); rk=135+(56-135)*hay
    SINESC[0]=n_in[1]>.93
    ch=figura(cam,'M_CHH',C0,0,h=.010+.004*math.sin(t*2)*(1-hay),ex='listo' if t>T[15]-.2 else 'feliz' if hay<.5 else 'alucina',mi=(.1*math.sin(t*1.4),0) if hay<.5 else (-.5,.35),pc=pc,rk=rk); ch['alfa']=ss((t-TF-.18)/.25) if t<TF+.6 else 1
    Q_=[ch]; de=((-820,420),(860,60),(880,380),(-840,40))
    for i,c in enumerate(PK['K_ord']):
        u=n_in[i]
        if u<=0: continue
        j=PK['K'].index(c); w=s5(cl(u)); x,y=PK['v'][3*j]*100,PK['v'][3*j+1]*100; g_=PK['v'][3*j+2]*50; X=de[i][0]*(1-w)+x*w; Y=de[i][1]*(1-w)+y*w; tm=5*math.exp(-6*max(0,(u-1)*.38))*math.sin(t*40) if u>1 else 0
        Q_.append(figura(cam,c,off(C0,X,Y),g_*w+tm*.3,h=.013,alza=.05*(1-w)+.03*math.sin(math.pi*w),ex='susto' if u<1.4 else ('alucina' if c in('CR','SV') else 'duda'),mi=mira(c,t) if u>1.3 else (0,0)))
    pinta(F,cam,Q_,t,l,uu); S,cx=lz(); ac=0; 
    for i,c in enumerate(PK['K_ord']): ac+=INF[c]*eo((n_in[i]-.8)/1.0)
    barras(cx,t,T[10]+.75,T[10]+.8,TL_,'CHIHUAHUA',INF['M_CHH'],('4 PAÍSES' if n_in[0]<=.6 else '1 PAÍS' if n_in[1]<=.6 else f'{sum(u>.6 for u in n_in)} PAÍSES'),max(ac,1),INF['M_CHH'],1)
    marcador(cx,t); fin_(F,S)
    if t<LL[0]-.2: texto(F,t-T[10]-.9,'1 ESTADO VS 4 PAÍSES',540,288,78,'oro',LL[0]-.2-T[10]-.9)
    for i,c in enumerate(PK['K_ord']):
        fi=LL[i+1] if i<3 else T[15]-.05; texto(F,t-LL[i]+.05,NOMB[c],540,288,104,'hielo',fi-LL[i]+.03)
    if t>=T[15]: texto(F,t-T[15],'¡CABEN LOS 4!',540,288,112,'oro',TL_-T[15])
    return F
def cuadro_s(t):
    if t>=TL_+.36:
        F=duelo(t-FIN,DU[0],0,True) if False else duelo_fin(t); return F
    if t>=TF+.18: return final(t)
    D=[D for D in DU if t>=D['i']-.12 or D is DU[0]][-1]; F=duelo(t,D,DU.index(D))
    if t<T[1]-.05: texto(F,t+.6,'¿MÁS GRANDE',540,205,104,'blanco',T[1]+.5); texto(F,t+.55,'QUE TU PAÍS?',540,318,104,'oro',T[1]+.45)
    return F
def duelo_fin(t): # vuelve al arranque: mismo encuadre que t=0
    F=duelo(t,DU[0],0,True); texto(F,t-TL_-.5,'¿MÁS GRANDE',540,205,104,'blanco',9); texto(F,t-TL_-.58,'QUE TU PAÍS?',540,318,104,'oro',9); return F
CK.sort(key=lambda k:k[0]); CT=[k[0] for k in CK]
def cuadro(t):
    QT.clear(); UI.clear(); F=cuadro_s(t); F=cv2.multiply(F,VIG,scale=1/255); S,cx=lienzo(); [f(cx) for f in UI]; mezcla(F,S)
    for a,k in QT: _texto(F,*a,**k)
    sub(F,t); return F
if __name__=='__main__':
    if sys.argv[1]=='f':
        import time; os.makedirs('/dev/shm/stn',exist_ok=True)
        for a in sys.argv[2:]: z=time.time(); cv2.imwrite(f'/dev/shm/stn/{float(a):07.2f}.jpg',cuadro(float(a)),[1,90]); print(a,round(time.time()-z,1),flush=True)
    elif sys.argv[1]=='fx': json.dump(dict(fx=[x for x in SFX if x[2]>0],FIN=FIN),open(f'fx_{SCN}.json','w'))
    else:
        import subprocess; a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf',os.environ.get('CRF','17'),'-maxrate','14000k','-bufsize','28000k','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(cuadro(i/60).tobytes()); (i%30==0) and print(i,flush=True)
        p.stdin.close(); p.wait()
