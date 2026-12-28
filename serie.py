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
def lz(): S,cx=lienzo(); return S,cx
def fin_(F,S): mezcla(F,S); brillo_(F); return F
SFX=[]
def fx(n,t,g): SFX.append((n,round(t,3),g))
# ================= 1 PATATA CALIENTE
if SCN=='po':
    HO=[(0,'US'),(1,'US'),(2,'MX'),(3,'BR'),(4,'FR'),(5,'DE'),(6,'RU'),(7,'CN'),(8,'IN'),(9,'IE')]
    K_(-1,-98,40,1.25,0,0,.01,(0,0,-.10,0,1)); cam_a(T[1]-.1,'US',du=.3)
    for i,c in HO[2:]: cam_a(T[i]-.40,c,du=.44); fx('Swoosh_0%d.wav'%(i%5+1),T[i]-.38,.24); fx('TOONBoing_BounceCartoony_0%d.wav'%(i%4+1),T[i]-.03,.13)
    cam_a(T[11]-.1,'IE',al=.125); fx('k_powerUp2.wav',T[10]-.05,.12); fx('k_pepSound3.wav',T['11f']+.05,.2)
    def cuadro_s(t):
        F,cam=base(t,cam_t(t)); l,uu=habla(t); S,cx=lz(); k=max(i for i,(n,c) in enumerate(HO) if n==0 or T[n]-.02<=t); c=HO[k][1]; sig=HO[k+1] if k+1<len(HO) else None; vu=sig and T[sig[0]]-.36 if sig else 99; u=cl((t-vu)/.36); q=quien(t); fin=t>T[9]+.35; ex=q['e'] if q['c']==c else ('susto' if t<T[9] else 'feliz')
        if c=='RU': ex='meh'
        PZ=[(c,st_(c,cam,T[HO[k][0]]-.1 if k else -1,t,Rm=rota(CEN[c],CEN[c],(4*math.sin(t*34) if c not in('RU','IE') else 0))),ex,(.0,-.75) if u>0 else (0,.75) if not(q['c']==c and l) else (0,.2))]
        if sig and u>0: PZ.append((sig[1],st_(sig[1],cam,vu,t),'sorpresa',(0,-.6)))
        pon_paises(F,cam,PZ,t,l,uu); px,py=P2(cam,c); D_=(0,290)
        if u>0: x,y=vuelo_p(cam,c,sig[1],u,330); y+=D_[1]
        else: x,y=px,py+D_[1]+(-34*abs(math.sin(t*13)) if c not in('RU','IE') else 0)
        bo=3 if t<T[9]+1.0 else 2
        if not(t>T[11]-.1 and False):
            if not fin:
                for i in range(7): u_=(t*1.5+i/7)%1; cx.arc(x+70*math.sin(i*2.4+t*3)*(1-u_*.3),y-60-190*u_,(30-20*u_),0,7); cx.set_source_rgba(1,.45+.4*(1-u_),.12,.55*(1-u_)); cx.fill()
                halo_(cx,(x,y),190+18*math.sin(t*20))
            pinta_ico(cx,'potato',x,y,(250 if not fin else 285),(t*9 if u>0 else .12*math.sin(t*30)*(not fin)))
            if not fin:
                for i in range(3): X=x-60+60*i; uu_=(t*1.1+i*.33)%1; Y=y-90-120*uu_; cx.move_to(X,Y+50); cx.curve_to(X-24,Y+28,X+24,Y+12,X,Y-12); cx.set_source_rgba(1,1,1,.7*math.sin(math.pi*uu_)); cx.set_line_width(11); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.stroke()
        if t>T[11]+.45: z=back((t-T[11]-.45)/.25); pinta_ico(cx,'butter',x+60,y-85-260*(1-z),190*cl(z),.1)
        if t<T[9]+.2:
            v=max(0,12*(1-(t-T[1])/(T[9]+.2-T[1]))) if t>T[1] else 12; rj=v<4 and int(t*7)%2; caja_(cx,330,215,420,150,34,(.55,.05,.05) if rj else (.07,.06,.16)); pinta_ico(cx,'fire',420,288,110,.08*math.sin(t*12)); letra(cx,f'{v:.1f}',590,325,104,(1,.45,.2) if v<4 else (1,.86,.2))
        fin_(F,S)
        if t<T[1]-.1: titulo(F,[('DO NOT HOLD','blanco'),('THE POTATO','oro')],470,t,0,T[1]-.15,120)
        if t>T[10]: texto(F,t-T[10],'IRELAND WINS!',540,330,118,'oro',9,-.03)
        return F
# ================= 2 TELÉFONO ROTO
elif SCN=='te':
    HO=[(1,'US'),(2,'GB'),(3,'FR'),(4,'IT'),(5,'IN'),(6,'JP')]
    K_(-1,-98,40,1.6,0,0,.01,(0,0,-.10,0,1)); [cam_a(T[i]-.30,c,du=.40) for i,c in HO]; cam_a(T[7]-.1,'US',al=1.5,du=.55); cam_a(T[8]-.05,'US',du=.3); cam_a(T[9]-.34,'FR',du=.42)
    for i,c in HO: fx('WhooshSmall_0%d.wav'%(i%3+1),T[i]-.3,.16)
    fx('k_pepSound1.wav',T[3]+.8,.2); fx('k_chipsCollide1.wav',T[4]+.5,.16); fx('TOONBoing_BounceCartoony_04.wav',T[6]+.15,.26); fx('TOONBoing_BounceCartoony_02.wav',T[6]+.75,.22); fx('Swoosh_01.wav',T[7]-.12,.2); fx('k_pepSound4.wav',T[9]+.6,.14)
    def cuadro_s(t):
        q=quien(t); c={0:'US',7:'US'}.get(q['id'],q['c']); q_=list(cam_t(t)); sh=vibra(t,[(T[6]+.15,30),(T[6]+.75,24)]) if t<T[7] else 0; F,cam=base(t,[*q_,sh,sh*.8]); l,uu=habla(t); S,cx=lz(); PZ=[]
        n=[i for i,(k,_) in enumerate(HO) if T[k]-.3<=t]; n=n[-1] if n else 0
        if t<T[7]-.1:
            for j in(n-1,n,n+1):
                if 0<=j<len(HO) and (j<=n or t>T[str(HO[j-1][0])+'f']): cc=HO[j][1]; PZ.append((cc,st_(cc,cam,T[HO[j][0]]-.3 if j else -1,t),(q['e'] if q['c']==cc else 'sorpresa' if j>n else 'meh'),(.7,0) if j==n and l else (-.6,0) if j>n else mira(cc,t)))
        else: PZ=[(c,st_(c,cam,-1,t),q['e'] if t>=T[8] else 'sorpresa',mira(c,t))]
        pon_paises(F,cam,PZ,t,l,uu); px,py=P2(cam,c)
        if 1<=q['id']<=5 and l and l['c']==c: # susurro: ondas
            for i in range(3): u_=(uu*1.6+i/3)%1; cx.arc(px+120,py+60,60+230*u_,-.7,.7); cx.set_source_rgba(1,1,1,.8*(1-u_)); cx.set_line_width(13*(1-u_)+3); cx.stroke()
        if q['id']==3 and t>T[3]+.55: z=back((t-T[3]-.55)/.25); pinta_ico(cx,'frog',px+200,py+300,230*cl(z),.1*math.sin(t*8)); pinta_ico(cx,'fire',px+215,py+165,120*cl(z),.12*math.sin(t*14))
        if q['id']==4 and t>T[4]+.3: z=back((t-T[4]-.3)/.25); g_=26*abs(math.sin(t*11)); pinta_ico(cx,'frog',px-190,py+330-g_,280*cl(z),-.08); pinta_ico(cx,'boxing-glove',px-330+60*math.sin(t*16),py+350-g_,150*cl(z),.3); pinta_ico(cx,'boxing-glove',px-60-60*math.sin(t*16),py+350-g_,150*cl(z),-.3)
        if q['id']==5:
            for i in range(9): z=back((t-T[5]-.1-.07*i)/.25); a0=i*.7+.2; X=px+math.cos(a0)*(330+30*(i%3)); Y=py+120+math.sin(a0)*430-46*abs(math.sin(t*8+i)); pinta_ico(cx,'frog',X,Y,(150+34*(i%3))*cl(z),.08*math.sin(t*6+i))
        if q['id']==6 and t>T[6]+.02:
            u=(t-T[6]-.02)/.16; y=1500-1700*(1-ei(u)) if u<1 else 1500-150*abs(math.sin(min(math.pi,(t-T[6]-.18)/.57*math.pi)))*(t<T[6]+.75); cx.save(); cx.translate(560,1760); cx.scale(1,.18); cx.arc(0,0,430*cl(u),0,7); cx.restore(); cx.set_source_rgba(0,0,.05,.45); cx.fill(); k_=.12*vibra(t,[(T[6]+.18,1),(T[6]+.75,1)]); pinta_ico(cx,'frog',560,y,860,.03*math.sin(t*5)+k_*.3)
        if q['id']==9: z=back((t-T[9]-.45)/.3); pinta_ico(cx,'frog',px+190,py+310,170*cl(z)*(1-ss((t-T['9f']-.05)/.4)),0)
        fin_(F,S); titulo(F,[('THE WHISPER','blanco'),('GAME','oro')],300,t,0,T[1]-.2,128) if t<T[1] else None
        M_=[(1,'“YOUR FLAG”'),(2,'“YOUR BAG”'),(3,'“LIGHTS A FROG”'),(4,'“FIGHTS A FROG”'),(5,'“FROGS WANT A FIGHT”'),(6,'GIANT FROG!!!')]
        for i,s in M_:
            if T[i]-.05<=t<T[i+1]-.12: texto(F,t-T[i],s,540,360,min(108,108*850/ancho(s,108)),'rojo' if i==6 else 'oro' if i>2 else 'blanco',T[i+1]-.12-T[i],-.03*(-1)**i)
        return F
# ================= 3 BOSTEZO
elif SCN=='bo':
    HO=[(1,'ES'),(2,'FR'),(3,'DE')]; ORD=['ES','FR','DE','PT','IT','GB','PL','SE','NO','FI','UA','TR','EG','DZ','SD','CD','ZA','IR','SA','KZ','PK','IN','MN','CN','TH','ID','AU','RU']; TB={}; cen=v3(5,48)
    for c in ORD: TB[c]=T[4]+.15+1.5*math.acos(cl(float(cen@v3(*CEN[c])),-1,1))/1.6
    TB.update(ES=T[1]+.2,FR=T[2]+.5,DE=T[3]+.4,RU=T[5]+.2); K_(-1,0,45,1.3,0,0,.01,(0,0,-.12,0,1)); [cam_a(T[i]-.12,c,du=.34) for i,c in HO]; K_(T[4]-.1,30,40,1.75,0,0,.5,(9,0,0,0,0)); cam_a(T[5]-.15,'RU',du=.5); K_(T[6]-.1,120,38,1.2,0,0,.5,(4,0,-.1,0,0)); cam_a(T[7]-.1,'JP',du=.4); cam_a(T[8]-.05,'JP',al=.62,du=.35); cam_a(T[9]-.08,'JP',al=.33,du=.25); K_(T[10]-.12,60,30,2.0,0,0,.7,(9,0,0,0,0))
    for i in(1,2,3,5,9): fx('k_pepSound5.wav',T[i],.10)
    fx('Swoosh_02.wav',T[4]-.05,.2); fx('MAGSpel_MagicSpell_01.wav',T[4]+.1,.10); fx('k_twoTone1.wav',T[6]+.1,.12); fx('k_jingles_PIZZA00.wav',T[9]+.5,.14)
    def cuadro_s(t):
        F,cam=base(t,cam_t(t)); l,uu=habla(t); S,cx=lz(); q=quien(t); PZ=[]
        for c in ORD:
            d_=t-TB[c]
            if c not in('ES','FR','DE','RU') and t<T[4]-.1: continue
            if d_<-.6 and c in('ES','FR','DE') and t<T[4] and q['c']!=c and q['id']!=0: continue
            PZ.append((c,dict(esc=1+.05*math.sin(math.pi*cl(d_/.9)) if 0<d_<.9 else 1),'sueno' if d_>0 else 'miedo' if t>T[4] else 'feliz',mira(c,t)))
        jp=t>T[9]+.35
        if t>T[5]: 
            tm=(T[7]<t<T[9]); PZ.append(('JP',dict(Rm=rota(CEN['JP'],CEN['JP'],2.2*math.sin(t*50)*tm)),'sueno' if jp else 'alucina' if t>T[8] else 'susto',(0,0)))
        PZ=[p for p in PZ if (v3(*CEN[p[0]])@cam.T)>.35]; F=velo(F,.0+.50*ss((t-T[1])/(T[9]-T[1]))*(1 if t>T[1] else 0)*(1-.0),(60,18,10)); pon_paises(F,cam,PZ,t,l,uu)
        for c,s_,ex,_ in PZ:
            if ex=='sueno' and (t-TB.get(c,T[9]))>.5 and not(l and l['c']==c): x,y=P2(cam,c); zetas(cx,x+40,y-50,t+len(c)*.3+CEN[c][0]*.01,1 if cam.al>1 else 3,50 if cam.al>1 else 96)
        if T[7]<t<T[9]+.3: x,y=P2(cam,'JP'); [pinta_ico(cx,'sweat-droplets',x+sg*200,y-150-20*math.sin(t*9),130,(0 if sg>0 else math.pi/2)) for sg in(1,)]
        n=195 if t<T[1]+.3 else 194 if t<T[2]+.6 else 193 if t<T[3]+.5 else 192 if t<T[4]+.1 else max(2,int(192-190*ss((t-T[4]-.1)/1.7))) if t<T[5]+.5 else 1 if t<T[9]+.5 else 0; rj=n<=1
        caja_(cx,290,190,500,190,36,(.45,.05,.08) if rj else (.07,.06,.20)); letra(cx,'STILL AWAKE',540,255,54,(1,.86,.35),.16); letra(cx,str(n),540,358,110,(1,.4,.3) if rj else (.5,1,.6),.15); fin_(F,S)
        if t<T[1]-.1: titulo(F,[('DO NOT','blanco'),('YAWN','oro')],530,t,0,T[1]-.15,150)
        if t>T[10]+.5: titulo(F,[('DID YOU','blanco'),('YAWN?','oro')],1100,t,T[10]+.5,99,150)
        return F
# ================= 4 DUELO DE MIRADAS
elif SCN=='mi':
    TP=T[6]-.30; ABIERTO['US']=lambda t:(math.sin(cl((t-TP)/.22)*math.pi) if TP<t<TP+.22 else 0)+(.5*abs(math.sin(t*22)) if T[5]<t<TP else 0); ABIERTO['CA']=lambda t:0
    POSC.update(US=(-99,39.5),CA=(-103,58)); K_(-1,-98,50,2.1,0,0,.01,(0,0,-.05,0,.5)); K_(T[1]-.1,-99,41,1.15,0,3,.3,(0,0,-.05,0,0)); K_(T[2]-.08,-98,50,1.95,0,0,.3,(0,0,-.05,0,0)); K_(T[3]-.08,-99,40,.80,0,-3,.28,(0,0,-.08,0,0)); K_(T[4]-.08,-102,58,1.15,0,0,.3,(0,0,-.12,0,0)); K_(T[5]-.08,-99,40,.68,0,3,.25,(0,0,-.10,0,0)); K_(T[6]-.02,-98,50,1.95,0,0,.3,(0,0,-.05,0,0)); K_(T[7]-.08,-102,58,1.0,0,0,.35,(0,0,-.12,0,0)); K_(T[8]-.06,-99,41,1.0,0,0,.3,(0,0,-.05,0,0)); K_(T[9]-.08,-98,50,1.95,0,0,.35,(0,0,-.05,0,0))
    for i in(1,2,3,4,5,8,9): fx('WhooshSmall_0%d.wav'%(i%3+1),T[i]-.1,.14)
    fx('UIAlert_CasualPopsError_01.wav',TP+.05,.3); fx('k_powerUp2.wav',T[6]+.9,.13); [fx('UIClick_CasualPopsBack_01.wav',x,.16) for x in np.arange(T[2],TP,.5)]
    def cuadro_s(t):
        te=ss((t-T[2])/(TP-T[2]))*(t<TP+.1); sh=te*4*math.sin(t*57); F,cam=base(t,[*cam_t(t),sh,sh*.6]); l,uu=habla(t); S,cx=lz(); q=quien(t); fin=t>TP
        ex='feliz' if t<T[1] else 'listo' if t<T[3]-.1 else (-.12,.35+.15*te,.45,-.5,.2) if t<TP else 'triste' if t<T[7] else 'alucina'
        PZ=[('CA',dict(Rm=rota(CEN['CA'],CEN['CA'],0)),(-.04,.34,.05,.15,.0) if t<T[6]+.6 or t>T[7]-.2 else (-.04,.34,.05,.15,.0),(0,0)),('US',dict(Rm=rota(CEN['US'],CEN['US'],1.6*te*math.sin(t*46))),ex,(0,-.15) if not T[8]-.1<t else (0,-.8))]
        pon_paises(F,cam,PZ,t,l,uu); F=foco(F,540,960,760-150*te,.55*te); ux,uy=P2(cam,'US'); cx_,cy_=P2(cam,'CA')
        if te>.25 and t<TP: # ojos rojos: venas y lágrimas
            s_=cl(rad(RAD['US'])*CAR['US']*cam.px,30,185)
            for sg in(-1,1):
                for i in range(7): a0=i*.9+sg; r0=s_*.30; x0,y0=ux+sg*s_*.40,uy-s_*.27; cx.move_to(x0+math.cos(a0)*r0,y0+math.sin(a0)*r0*1.2); cx.curve_to(x0+math.cos(a0+.2)*r0*.8,y0+math.sin(a0+.2)*r0,x0+math.cos(a0-.2)*r0*.7,y0+math.sin(a0-.2)*r0*.8,x0+math.cos(a0)*r0*.52,y0+math.sin(a0)*r0*.62); cx.set_source_rgba(.92,.10,.10,.85*te); cx.set_line_width(max(2,s_*.022)); cx.stroke()
                u_=(t*1.4+.5*(sg>0))%1; cx.arc(ux+sg*s_*.55,uy+s_*(.15+1.3*u_),s_*.09,0,7); cx.set_source_rgba(.55,.85,1,.9*(1-u_)*te); cx.fill()
        if t>T[7]-.05: zetas(cx,cx_+150,cy_-90,t,4,110)
        if T[1]<t<TP+.5 or t<T[1]: 
            v=0 if t<T[2]-.6 else min(99,5*(1+(t-T[2])/(T[4]-T[2]))) if t>T[2] else 5*ss((t-T[2]+.6)/.6); caja_(cx,340,195,400,150,34,(.07,.06,.16)); letra(cx,f'{int(v):02d}.{int(v*10%10)}s',540,305,104,(1,.86,.2))
        fin_(F,S)
        if t<T[1]-.1: titulo(F,[('DO NOT','blanco'),('BLINK','oro')],500,t,0,T[1]-.15,160)
        if TP+.05<t<T[7]-.1: texto(F,t-TP-.05,'BLINKED!',540,1240,130,'rojo',9,-.06); texto(F,t-T[6]-.85,'CANADA WINS',540,470,118,'oro',9,.03)
        if t>T[9]+1.0: titulo(F,[('DID YOU','blanco'),('BLINK?','oro')],420,t,T[9]+1.0,99,140)
        return F
# ================= 5 QUIÉN SE COMIÓ EL QUESO
elif SCN=='qu':
    SU=[(2,'IT'),(3,'DE'),(4,'GB'),(5,'CH')]
    cam_a(-1,'FR',du=.01); K_(T[1]-.1,6,49,.85,0,0,.4,(0,0,-.04,0,0)); [cam_a(T[i]-.12,c,du=.32) for i,c in SU]; cam_a(T[7]-.08,'CH',al=.105,du=.3); cam_a(T[8]-.05,'FR',al=.46,du=.45); cam_a(T[9]-.08,'FR',al=.22,du=.45); cam_a(T[10]-.05,'FR',al=.30,du=.3)
    fx('UIAlert_CasualPopsError_01.wav',.02,.2); [fx('WhooshSmall_0%d.wav'%(i%3+1),T[i]-.12,.16) for i in(1,2,3,4,5,8)]; [fx('UIClick_CasualPopsConfirm_01.wav',T[i]+.02,.2) for i,_ in SU]; fx('k_twoTone1.wav',T[6],.14); fx('Swoosh_01.wav',T[9]-.1,.2); fx('k_jingles_PIZZA00.wav',T[10]+.1,.13)
    def migas(cx,x,y,s,n=16,al=1.):
        r=np.random.RandomState(5)
        for i in range(n): a=r.uniform(-.2,math.pi+.2); d=r.uniform(.55,1.0); cx.arc(x+math.cos(a)*s*.62*d,y+s*.42+math.sin(a)*s*.30*d,s*r.uniform(.022,.055),0,7); cx.set_source_rgba(1,.80,.22,al); cx.fill_preserve(); cx.set_source_rgba(.62,.38,.05,al); cx.set_line_width(max(1.5,s*.012)); cx.stroke()
    def cuadro_s(t):
        F,cam=base(t,cam_t(t)); l,uu=habla(t); S,cx=lz(); q=quien(t); i=q['id']; c={1:None,6:'CH',8:'FR'}.get(i,q['c']); ex=q['e']
        if i==6: ex='miedo'
        if i==8: ex='triste' if t<T[8]+.9 else 'susto'
        if c is None: PZ=[(k,st_(k,cam,T[1]+.12*j,t),'miedo' if k!='FR' else 'enfado',mira(k,t)) for j,k in enumerate(('FR','IT','DE','GB','CH'))]
        else: PZ=[(c,st_(c,cam,T[i]-.12 if i else -1,t,Rm=rota(CEN[c],CEN[c],2*math.sin(t*44)*(ex=='miedo' and c=='CH'))),ex,(0,0) if i in(9,10) else mira(c,t))]
        pon_paises(F,cam,PZ,t,l,uu); F=foco(F,*( (540,960) if c is None else P2(cam,c)),560 if c!='FR' or i>=8 else 760,.62 if 2<=i<=7 or i==9 else 0)
        if c in('FR',None): x,y=P2(cam,'FR'); s_=cl(rad(RAD['FR'])*CAR.get('FR',.42)*cam.px,30,185); migas(cx,x,y,s_,18 if c else 7)
        if i==0: x,y=P2(cam,'FR'); pinta_ico(cx,'plato',x,y+335,330,.05*math.sin(t*30)); [(cx.arc(x-40+(k_*37)%95,y+320+(k_*23)%44,6+k_%4,0,7),cx.set_source_rgb(1,.8,.22),cx.fill()) for k_ in range(9)]; [ (cx.arc(x-95+190*ss(cl((t-.3)/.5))-80*(1-k_)+0,y+300+38*k_,0,0,7)) for k_ in()]
        if 2<=i<=5:
            z=back((t-T[i]+.05)/.25); k_=i-1; caja_(cx,250,200,580,150,34); letra(cx,f'SUSPECT #{k_}',540,302,92,(1,.86,.2),.18,0,cl(z)); x,y=P2(cam,c); it={2:'pizza',3:'laptop',4:'teacup-without-handle',5:None}[i]
            if it: pinta_ico(cx,it,x+(150 if i==4 else 0),y+(230 if i==4 else 330),270*cl(z),.06*math.sin(t*7))
        if i in(5,6,7): x,y=P2(cam,'CH'); pinta_ico(cx,'cheese-wedge',x,y+320,(300 if i!=6 else 300+130*ss((t-T[6]-.5)/.5)),.05*math.sin(t*6)); 
        if i==6 and t>T[6]+.7: x,y=P2(cam,'CH'); pinta_ico(cx,'magnifying-glass-tilted-left',x+90*math.sin(t*2.6),y+330,430*cl(back((t-T[6]-.7)/.25)),0)
        fin_(F,S)
        if i==0: titulo(F,[('WHO ATE','blanco'),('THE CHEESE?','oro')],330,t,0,T[1]-.15,130)
        if i==1: texto(F,t-T[1],'4 SUSPECTS',540,360,130,'oro',T[2]-T[1]-.15)
        if t>T[10]+.15: texto(F,t-T[10]-.15,'GUILTY!',540,400,190,'rojo',9,-.08)
        return F
# ================= 6 PAÍS AL REVÉS
elif SCN=='re':
    N1=['ES','FR','DE','IT','GB','PL','NO','SE','UA','TR','GR']; N2=['IN','CN','PK','TH','ID','MN','KZ','SA','IR','MM','PH']; N3=['AU','ID','PH','PG','CL','JP','US','MX','PE','NZ']
    N1=[c for c in N1 if c in g.G]; N2=[c for c in N2 if c in g.G]; N3=[c for c in N3 if c in g.G]; CEN.setdefault('PG',(144,-6.5)); R1,R2,R3=T[1]-.10,T[3]-.10,T[6]-.10
    K_(-1,12,49,1.02,0,0,.01,(0,0,-.02,0,0)); cam_a(R1,'IT',du=.35); K_(T[2]-.1,87,26,1.75,0,0,.5,(0,0,-.02,0,0)); cam_a(R2,'IN',al=.85,du=.35); K_(T[4]-.1,165,-14,2.05,0,0,.6,(0,0,-.03,0,0)); K_(T[5]-.05,166,-22,1.7,0,0,.5,(0,0,-.03,0,0)); K_(R3,171,-40,.62,0,0,.35,(0,0,-.05,0,0)); cam_a(T[7]-.05,'NZ',al=.75,du=.4); cam_a(T[8]-.05,'NZ',al=.44,du=.3)
    for a,b in((T['0f'],R1),(T['2f'],R2)): [fx('UIClick_CasualPopsBack_01.wav',x,.2) for x in np.arange(a,b-.1,.45)]
    [fx('k_powerUp2.wav',x,.13) for x in(R1,R2)]; fx('UIAlert_CasualPopsError_01.wav',R3,.3); [fx('k_twoTone1.wav',T[5]+x,.14) for x in(0,.95,1.9)]; [fx('Swoosh_02.wav',T[i]-.1,.2) for i in(2,4)]
    def cuadro_s(t):
        F,cam=base(t,cam_t(t)); l,uu=habla(t); S,cx=lz(); n=1 if t<T[2]-.1 else 2 if t<T[4]-.1 else 3; L_=list({1:N1,2:N2+(N1 if t<T[2]+.35 else []),3:N3+(N2 if t<T[4]+.35 else [])}[n]); mal={1:'IT',2:'IN',3:None}[n]; R_={1:R1,2:R2,3:R3}[n]; PZ=[]; MODO.pop('NZ',None)
        for c in L_:
            if (v3(*CEN[c])@cam.T)<.30: continue
            s_={}; ex='feliz'
            if c=='IT' and n==2: ex='alucina'
            if c==mal: g_=180 if t<R_+.95 else 180*(1-mue(t-R_-.95,1.6,6)); s_['Rm']=rota(CEN[c],CEN[c],g_); ex='alucina' if t>R_ else 'feliz'
            if c=='NZ':
                if t<R3+.05: MODO['NZ']=('sat',(176,-33),1.); s_=dict(sincara=1,h=0,canto=0,onda=9.,alfa=1); ex='meh'
                else: a_=back((t-R3-.05)/.3); s_=dict(h=cam.al*.05*a_,esc=1+.12*a_*math.exp(-3*(t-R3))); ex='enfado'
            PZ.append((c,s_,ex,mira(c,t)))
        pon_paises(F,cam,PZ,t,l,uu)
        if mal and R_-.05<t<R_+.9: x,y=P2(cam,mal); z=eo((t-R_+.05)/.3); cx.arc(x,y,330*(2-z),0,7); cx.set_source_rgba(1,.25,.2,z); cx.set_line_width(20); cx.stroke()
        if n==3 and t>R3: x,y=P2(cam,'NZ'); chispas(cx,x,y,cl((t-R3)/.7),34,3,((1,.3,.2),(1,.85,.3),(1,1,1)),460)
        a0={1:T[0]+1.2,2:T[2]+.9,3:T[4]+1.2}[n]; b0={1:R1,2:R2,3:T[5]}[n]
        caja_(cx,300,185,480,140,34); letra(cx,f'LEVEL {n}',540,280,96,((.5,1,.6),(1,.86,.2),(1,.4,.3))[n-1],.18)
        if a0<t<b0+.05: v=1-(t-a0)/(b0-a0); caja_(cx,190,360,700,44,20); cx.rectangle(198,368,684*cl(v),28); cx.set_source_rgb(*((1,.35,.25) if v<.3 else (1,.86,.2))); cx.fill()
        fin_(F,S)
        if n==3 and T[5]<=t<R3: k_=min(2,int((t-T[5])/((T['5f']-T[5])/3))); texto(F,(t-T[5])%((T['5f']-T[5])/3) if k_<2 else t-T[5]-2*(T['5f']-T[5])/3,str(3-k_),540,1180,300,'rojo',.8)
        if t<R1-.2: texto(F,t+.6,'FIND THE ERROR',540,1290,104,'oro',R1+.3)
        if n==2 and t<R2-.1: texto(F,t-T[2],'WHICH ONE?',540,1290,110,'oro',R2-T[2]-.15)
        if n==3 and T[4]+.3<t<T[5]-.1: texto(F,t-T[4]-.3,'ONLY 1% SEE IT',540,1290,104,'rojo',T[5]-T[4]-.45)
        if n==3 and R3+.1<t: texto(F,t-R3-.1,'NEW ZEALAND',540,430,112,'oro',9,-.03)
        return F
# ================= 7 EL DEDO
elif SCN=='de':
    PK=[(T[1]-.12,'US',(-81.6,28.2)),(T[3]-.12,'IT',(16.4,39.3)),(T[5]-.12,'CL',(-70.6,-33)),(T[6]+1.02,'AU',(134,-24))]; TR=T[9]
    cam_a(-1,'US',al=1.35,du=.01); cam_a(T[1]-.05,'US',du=.3); cam_a(T[2]-.08,'IT',du=.42); cam_a(T[4]-.08,'CL',du=.45); cam_a(T[6]-.08,'AU',du=.45); cam_a(T[8]-.06,'RU',du=.5); K_(T[9]-.08,96,58,1.15,0,0,.35,(0,0,-.12,0,0)); cam_a(T[10]-.03,'RU',al=1.9,du=.3)
    for i,(a,c,_) in enumerate(PK): fx('k_pepSound%d.wav'%(i+1),a,.3); fx('TOONBoing_BounceCartoony_0%d.wav'%(i+1),a+.02,.2); fx('WhooshSmall_01.wav',a-.25,.15)
    fx('Swoosh_03.wav',T[3]+.35,.2); fx('Swoosh_05.wav',T[10]-.02,.3); fx('k_phaserUp4.wav',T[7]-.35,.0)
    def cuadro_s(t):
        q=quien(t); sh=vibra(t,[(a,16) for a,_,_ in PK]); F,cam=base(t,[*cam_t(t),0,sh]); l,uu=habla(t); S,cx=lz(); c='US' if t<T[2]-.08 else 'IT' if t<T[4]-.08 else 'CL' if t<T[6]-.08 else 'AU' if t<T[8]-.06 else 'RU'; pk=next((p for p in PK if p[1]==c),None); a=pk[0] if pk else 99; d_=t-a; ex=q['e'] if q['c']==c else ('susto' if 0<d_ else 'duda' if d_>-.5 else 'feliz'); s_={}
        if c=='RU': ex='enfado' if t>T[8]+.9 else 'dormido'
        if d_>0: s_['esc']=1-.10*math.exp(-5*d_)*math.cos(d_*26)
        if c=='CL' and d_>0: s_['Rm']=rota(CEN[c],(CEN[c][0]+1.6*math.sin(d_*21)*math.exp(-.7*d_),CEN[c][1]),7*math.sin(d_*24)*math.exp(-.7*d_))
        if c=='IT' and d_>.42: s_['sur']=38.35
        if c=='IT' and d_>.25: s_['Rm']=rota(CEN[c],CEN[c],-16*math.sin(math.pi*cl((d_-.25)/.45)))
        pon_paises(F,cam,[(c,st_(c,cam,T[{'US':0,'IT':2,'CL':4,'AU':6,'RU':8}[c]]-.1 if c!='US' else -1,t,**s_),ex,mira(c,t))],t,l,uu)
        if pk: p,_=cam.p1(v3(*pk[2])); fxx,fy=float(p[0]),float(p[1])
        else: fxx,fy=P2(cam,'RU'); fy-=60
        if c!='RU': y=fy-(560*(1-ei(cl((d_+.28)/.28))) if d_<0 else 0 if d_<.18 else (470*eo((d_-.18)/.35) if c!='AU' else 300*eo((d_-.18)/.3)))
        else: y=fy-330-190*(1-ss((t-T[8])/.6))+(-14*math.sin(t*50)*(t>T[8]+.5))-900*eo((t-T[10]+.03)/.35)*(t>T[10]-.03)-60*ss((t-T[9])/.4)
        if c=='US' and t<.0: y=0
        an=0; tam=560
        if c=='AU' and d_>.18: fxx+=22*math.sin(t*46)*math.exp(-.5*d_)
        if y>-420: pinta_ico(cx,'backhand-index-pointing-down',fxx-tam*.127,y-tam*.434,tam,an)
        if c=='AU' and d_>.05: pinta_ico(cx,'spider',fxx+10+4*math.sin(t*30),y-150-70*eo(d_/.4),330*cl(back(d_/.25)),.25*math.sin(t*9)); [ (cx.arc(fxx,y-40,30+18*k_,0,7),cx.set_source_rgba(1,.15,.1,.18),cx.fill()) for k_ in range(3)]
        if c=='IT' and d_>.42: # Sicilia sale volando
            u=cl((d_-.42)/1.5); X=fxx-90-560*u; Y=fy+90-700*u*(1.4-u); cx.save(); cx.translate(X,Y); cx.rotate(-9*u-.2); k_=1+.9*u; cx.scale(k_,k_); cx.move_to(-85,-32); cx.line_to(-30,-46); cx.line_to(88,-52); cx.line_to(66,10); cx.line_to(70,52); cx.line_to(-20,18); cx.line_to(-80,2); cx.close_path(); cx.restore(); cx.set_source_rgb(.93,.92,.88); cx.fill_preserve(); cx.set_line_join(ca.LINE_JOIN_ROUND); cx.set_source_rgb(.06,.05,.09); cx.set_line_width(8); cx.stroke(); [(cx.arc(X+sg*24*k_,Y-8,17*k_,0,7),cx.set_source_rgb(1,1,1),cx.fill_preserve(),cx.set_source_rgb(.1,.06,.05),cx.set_line_width(5),cx.stroke(),cx.arc(X+sg*24*k_+3,Y-10,7*k_,0,7),cx.fill()) for sg in(-1,1)]; cx.arc(X,Y+24*k_,9*k_,0,7); cx.set_source_rgb(.35,.05,.05); cx.fill()
        if pk and 0<d_<.5: [ (cx.arc(fxx,fy,60+330*eo(d_/.5)*k_,0,7),cx.set_source_rgba(1,1,1,.8*(1-d_/.5)),cx.set_line_width(16*(1-d_/.5)+1),cx.stroke()) for k_ in(1,.6)]
        F=foco(F,540,960,640,.6*ss((t-T[8]-.6)/.6)*(t<T[10])) if c=='RU' else F; fin_(F,S)
        if t<T[1]-.35: titulo(F,[('NEVER POKE','blanco'),('A COUNTRY','oro')],1190,t,0,T[1]-.35,118)
        if pk and 0<d_<.9: texto(F,d_,{'US':'POKE!','IT':'POKE!','CL':'POKE!','AU':'OUCH!'}[c],540,330,170,'rojo' if c=='AU' else 'oro',.9,-.07)
        return F
# ================= 8 SIN WIFI
elif SCN=='wi':
    HO=[(1,'US'),(2,'KR'),(3,'FR'),(4,'IN'),(5,'FI')]; K_(-1,44,30,1.6,0,0,.01,(-15,0,0,0,0)); [cam_a(T[i]-.14,c,du=.40) for i,c in HO]; K_(T[6]-.1,14,46,1.3,0,0,.45,(0,0,-.35,0,0)); K_(T[7]-.35,12.45,41.7,.16,10,0,.40,(0,0,-.05,0,1)); K_(T[9]-.08,12.45,41.8,.13,10,0,.3,(0,0,-.05,0,-1))
    fx('UIAlert_CasualPopsError_01.wav',.05,.3); fx('k_twoTone1.wav',.5,.12); [fx('WhooshSmall_0%d.wav'%(i%3+1),T[i]-.14,.16) for i,_ in HO]; fx('Swoosh_01.wav',T[7]-.35,.25); fx('MAGSpel_MagicSpell_02.wav',T[5]+.1,.08); fx('k_pepSound3.wav',T['9f']+.1,.18)
    def wifi(cx,x,y,s,t,on=0.):
        for i,r in enumerate((.30,.62,.94)): cx.arc(x,y+s*.45,s*r,-math.pi*.75,-math.pi*.25); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_source_rgb(.05,.04,.09); cx.set_line_width(s*.24); cx.stroke_preserve(); cx.set_source_rgb(*((.8,.84,.92) if not on else (.4,1,.5))); cx.set_line_width(s*.14); cx.stroke()
        cx.arc(x,y+s*.45,s*.13,0,7); cx.set_source_rgb(.05,.04,.09); cx.set_line_width(s*.10); cx.stroke_preserve(); cx.set_source_rgb(.8,.84,.92); cx.fill()
        z=.8+.2*(int(t*3)%2); cx.move_to(x-s*.66,y+s*.62); cx.line_to(x+s*.66,y-s*.62); cx.set_source_rgb(.05,.04,.09); cx.set_line_width(s*.26); cx.stroke_preserve(); cx.set_source_rgb(1*z,.16*z,.14*z); cx.set_line_width(s*.15); cx.stroke()
    def cuadro_s(t):
        F,cam=base(t,cam_t(t)); l,uu=habla(t); S,cx=lz(); q=quien(t); i=q['id']
        if i in(0,6):
            L_=[c for c in('US','CA','MX','BR','AR','FR','ES','DE','IT','GB','SE','PL','UA','TR','EG','DZ','ZA','SA','IN','RU','CN','JP','AU','KZ') if c in g.G and (v3(*CEN[c])@cam.T)>.35]; pon_paises(F,cam,[(c,dict(Rm=rota(CEN[c],CEN[c],3*math.sin(t*30+len(c)+CEN[c][0]))),'susto' if (ord(c[0])+ord(c[1]))%2 else 'alucina',mira(c,t)) for c in L_],t,l,uu)
        elif i<6:
            c=q['c']; ex=q['e']; pon_paises(F,cam,([(I[i-1]['c'],{},'triste',(0,0))] if i>1 and t<T[i]+.2 else [])+[(c,st_(c,cam,T[i]-.14,t,Rm=rota(CEN[c],CEN[c],3*math.sin(t*40)*(i in(1,)))),ex,mira(c,t) if i!=3 else (.8*math.sin(t*9),0))],t,l,uu); x,y=P2(cam,c); z=cl(back((t-T[i]-.05)/.25)); y0=y+285
            it={1:'television',2:'video-game',3:'fork-and-knife',4:'headphone',5:'hot-beverage'}[i]; pinta_ico(cx,it,x,y0,320*z,.05*math.sin(t*8))
            if i==1: # nieve en la tele
                r=np.random.RandomState(int(t*30)); [ (cx.rectangle(x-112*z+r.uniform(0,200)*z,y0-50*z+r.uniform(0,130)*z,16,10),cx.set_source_rgba(*([r.uniform(.2,1)]*3),.85),cx.fill()) for _ in range(70)]
            if i==5:
                for k_ in range(34): X=(k_*173)%1080+30*math.sin(t*1.2+k_); Y=(k_*271+t*150*(1+k_%3*.3))%1920; pinta_ico(cx,'snowflake',X,Y,36+16*(k_%3),t+k_,.75)
        else:
            x,y=P2(cam,'VA'); y+=0; H_=l and l['c']=='VA'; bo=boca_(l,uu) if H_ else (0,.5); a_=cl(back((t-T[7]+.25)/.3)); pinta_ico(cx,'broom',x+235,y+130,430*a_,.25+.22*math.sin(t*9)*(i==7)); bola_cara(cx,'VA',x,y,235*a_*(1+.04*bo[0]),t,tuple(EX['miedo' if i<9 else 'listo']),*bo); pinta_ico(cx,'electric-plug',x-235,y+240+10*math.sin(t*5),300*a_,-.4)
        X_,Y_,s_=(540,330,130+10*math.sin(t*9)) if i==0 or True else (0,0,0); wifi(cx,X_,Y_,s_,t); fin_(F,S)
        if i==0: titulo(F,[('NO WIFI','rojo')],620,t,0,T[1]-.15,190)
        if i==5: texto(F,t-T[5],'FINLAND IS HAPPY',540,560,96,'oro',T[6]-T[5]-.15)
        if i==7: texto(F,t-T[7]-.7,'FOUND HIM',540,560,120,'oro',T[8]-T[7]-.8,-.04)
        return F
CK.sort(key=lambda k:k[0]); CT=[k[0] for k in CK]
def cuadro(t):
    QT.clear(); F=cuadro_s(t); F=cv2.multiply(F,VIG,scale=1/255)
    for a,k in QT: _texto(F,*a,**k)
    sub(F,t); return F
if __name__=='__main__':
    if sys.argv[1]=='f':
        import time; os.makedirs('/dev/shm/stn',exist_ok=True)
        for a in sys.argv[2:]: z=time.time(); cv2.imwrite(f'/dev/shm/stn/{float(a):07.2f}.jpg',cuadro(float(a)),[1,90]); print(a,round(time.time()-z,1),flush=True)
    elif sys.argv[1]=='fx': json.dump(dict(fx=[x for x in SFX if x[2]>0],FIN=FIN),open(f'fx_{SCN}.json','w'))
    else:
        import subprocess; a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf',os.environ.get('CRF','19'),'-maxrate','4900k','-bufsize','9800k','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(cuadro(i/60).tobytes()); (i%30==0) and print(i,flush=True)
        p.stdin.close(); p.wait()
