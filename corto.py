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
SCN=linea_C
if SCN=='w':
    CEN['SG']=(103.82,1.36); W_=[('w1','w2','IN','','IN','DIA'),('w3','w4','JP','JA','PAN',''),('w5','w6','TR','TUR','KEY',''),('w7','w8','TH','T','HAIL','AND'),('w9','w10','SG','','SING','APORE'),('w11','w12','CN','','CHIN','A'),('w13','w14','ID','IN','DONE','SIA')]
    K_(-1,122,16,1.45,0,0,.01,(-11,0,-.06,0,0))
    AL_=dict(IN=.62,JP=.36,TR=.30,TH=.36,SG=.16,CN=.92,ID=.80)
    for a,b,c,*_ in W_: K_(T[a]-.12,CEN[c][0],CEN[c][1],AL_[c],10 if AL_[c]<.9 else 0,3*(-1)**len(CK),.32,(0,0,-.055,0,-1.5*(-1)**len(CK)))
    K_(T['w15']-.10,118,-2,1.0,0,0,.3,(0,0,-.03,0,0))
    for a,b,c,p,h,s in W_: suena('ws',T[a]-.12); suena('pop',T[a]+V[a]['d']*(.62 if c!='US' else .70)); suena('obj',T[a]+V[a]['d']*.62+.08)
    COM=['MX','CA','GB','FR','BR','IT','DE','JP']; [0 for i in range(0)]
elif SCN=='z':
    PEAK=dict(z0=T['z0']+.42,z2=T['z2']+1.02,z5=T['z5']+.62,z12=T['z12']+.10)
    K_(-1,12.6,42.6,.40,14,0,.01); K_(T['z2']-.12,-5.2,54.0,.36,10,4,.45); K_(PEAK['z2']+.05,-28,54.5,.60,0,-3,.6,(-6,0,.02,0,0)); K_(T['z5']-.12,10.6,53.4,.40,10,4,.45); K_(PEAK['z5']+.05,4,61,.75,0,0,.6,(-2,2,0,0,0)); K_(T['z7']-.10,44,55,1.42,0,0,.55,(0,0,-.03,0,0)); K_(T['z8'],48,57,1.02,0,0,1.2,(0,0,-.05,0,0)); K_(T['z9']-.05,8,50,.72,0,0,.28); K_(T['z10']-.08,62,59,.90,0,0,.35); K_(T['z11']-.08,-2,42,.45,8,0,.32); K_(T['z12']-.10,44,55,1.30,0,0,.25); K_(PEAK['z12']+.18,-40,50,1.75,0,0,.55,(-10,0,0,0,0)); K_(T['z13']-.25,-98,39,1.0,0,0,.42); K_(T['z14']-.05,-97.5,38,.55,0,0,.35)
    for k in PEAK: suena('achis'+('G' if k=='z12' else 'P' if k=='z0' else ''),PEAK[k])
    for k in('z2','z5','z7','z9','z10','z11','z13','z14'): suena('ws',T[k]-.12)
    suena('caeUS',T['z13']-.05)
elif SCN=='s':
    Q0=(-32,42); A_=dict(US=200,FR=60,GB=130,IT=345,RU=275); ESC=dict(RU=.30,US=.38,FR=1.30,GB=1.35,IT=1.12); RP=dict(RU=62,US=72,FR=78,GB=66,IT=62)
    K_(-1,-32,41,1.0,0,0,.01,(0,0,-.012,0,0)); K_(T['s2']-.1,-32,43.5,.92,0,0,.35); K_(T['s3']-.08,-32,42,1.0,0,0,.3); K_(T['s4'],-32,41,1.0,0,0,.4); K_(T['s6']-.12,-32,42,.86,0,0,.35); K_(T['s8'],-32,41,1.0,0,0,.4); K_(T['s10']-.12,-32,42,1.0,0,0,.35); K_(T['s11']-.18,-32,42,.50,0,0,.35); K_(T['s12']-.08,-32,42,.95,0,0,.3); K_(T['s13']-.05,-32,42,.48,0,0,.3); K_(T['s14']-.06,-32,41,1.0,0,0,.35)
    G0,S1,G1,S2,G2,S3=T['s0']+2.9,T['s1']+.05,T['s4f'],T['s5']+.05,T['s9']+1.2,T['s10']-.15
    for k in('s2','s3','s6','s10','s11','s12','s13'): suena('ws',T[k]-.1)
    for k,(a,n) in enumerate(((.35,5),(T['s8']+.5,0))): [suena('silla',a+.10*i) for i in range(n)]
    suena('stop',S1); suena('stop',S2); suena('fuera',T['s4']+.1); suena('fuera',T['s8']+.12); suena('fuera',T['s8']+.25); suena('bote',T['s10f']-.05); suena('gana',T['s13']+.05); suena('sienta',S1+.3); suena('sienta',S2+.3)
CK.sort(key=lambda k:k[0]); CT=[k[0] for k in CK]
def nombre(F,u,rev,p,h,s,c):
    """nombre arriba con la palabra escondida que salta"""
    N=p+h+s; tam=min(150,150*930/ancho(N,150)); y=430; x=540-ancho(N,tam)/2; z=entra(u+.12); r=ss((rev)/.16); xs=[]
    wp,wh,ws_=ancho(p,tam),ancho(h,tam),ancho(s,tam)
    if r<=.04: pon(F,rot(N,tam,'blanco'),540,y,z,1); return
    for q,w0,o,col in((p,wp,0,'blanco'),(s,ws_,wp+wh,'blanco'),(h,wh,wp,'blanco')):
        if not q.strip(): continue
        X=x+o+w0/2; k=1.
        if q==h and o==wp: col='oro' if r>.5 else 'blanco'; k=1+r*(.30+.28*math.exp(-6*max(0,rev))*math.cos(rev*20)); dy=-26*r-14*r*abs(math.sin(rev*6))
        else: k=1-.10*r; dy=26*r; X+=(-1 if o==0 else 1)*wh*.17*r
        pon(F,rot(q.strip(),tam,col),X,y+dy,z*k,1-.35*r*(col=='blanco' and not(q==h and o==wp)))
def cuadro_w(t):
    q=list(cam_t(t)); l,uu=habla(t); k=max([i for i,w in enumerate(W_) if T[w[0]]-.12<=t] or [-1]); sh=0
    if k>=0: a,b,c,p,h,s=W_[k]; rv=t-T[a]-V[a]['d']*(.62 if c!='ID' else .72); sh=vibra(rv,[(.08,26 if c=='TH' else 12)])
    F,cam=base(t,[*q,sh,sh*.6]); S2,c2=lienzo()
    if k<0:
        PZ=[]
        for i,(c0,te) in enumerate((('IN',0),('ID',.05),('CN',.15),('JP',.2),('TH',.25),('TR',.1),('AU',.3),('PH',.3))): a_=back((t+.35-te)/.3); PZ.append((c0,dict(alfa=cl(a_)),'duda',(.9*math.sin(t*5+i),.1)))
        pon_paises(F,cam,PZ,t,l,uu); titulo(F,[('THERE IS A WORD','blanco'),('HIDDEN IN YOUR','blanco'),("COUNTRY'S NAME",'oro')],300,t,0,T['w1']-.15,104); return F
    a_=back((t-T[a]+.12)/.30); ex='feliz'
    if rv>0: ex=dict(IN='feliz',JP='listo',TR='alucina',TH='susto',SG='feliz',CN='meh',ID='enfado')[c]
    st=dict(alfa=cl(a_),esc=1.,h=cam.al*.010*max(.2,a_)); mi=mira(c,t); o=back((rv-.08)/.25) if rv>.08 else 0; bai=0
    if c=='IN' and rv>0: bai=math.sin(rv*11); st['Rm']=rota(CEN[c],(CEN[c][0]+.8*bai,CEN[c][1]+.5*abs(math.cos(rv*11))),6*bai)
    if c=='CN' and rv>.1: mi=(0,.9 if math.sin(rv*9)>0 else -.2)
    if c=='SG':
        P_,_=cam.p1(v3(*CEN[c])); px,py=P_; H=l and l['c']=='SG'; bo=boca_(l,uu) if H else (0,.5); R=250*cl(a_)*(1+.05*bo[0]); py-=30*abs(math.sin(t*7))*(rv>0); c2.save(); c2.translate(px,py+R*.98); c2.scale(1,.2); c2.arc(0,0,R*.8,0,7); c2.restore(); c2.set_source_rgba(0,0,.05,.35); c2.fill(); bola_cara(c2,'SG',px+(18*math.sin(t*7) if rv>0 else 0),py,R,t,tuple(EX['feliz']),*bo)
    else:
        pon_paises(F,cam,[(c,st,ex,mi)],t,l,uu); P_,_=cam.p1(v3(*POSC.get(c,CEN[c]))); px,py=P_
    if o>0:
        if c=='IN':
            pinta_ico(c2,'mirror-ball',860,640-420*(1-cl(rv/.3)),250*o,.05*math.sin(rv*4)); pinta_ico(c2,'party-popper',170,1330,270*o,-.15*bai); c2.save(); c2.translate(910,1330); c2.scale(-1,1); pinta_ico(c2,'party-popper',0,0,270*o,-.15*bai); c2.restore()
            CC=((1,.35,.45),(1,.85,.25),(.35,.8,1),(.5,1,.5),(.9,.5,1))
            for i in range(46): y_=620+((rv*.42+i*.0717)%1)*900; c2.save(); c2.translate((i*173)%1080+40*math.sin(t*3+i),y_); c2.rotate(t*4+i); c2.rectangle(-11,-6,22,12); c2.restore(); c2.set_source_rgba(*CC[i%5],.95*o); c2.fill()
        if c=='JP':
            pinta_ico(c2,'cooking',px-200,py+250-50*abs(math.sin(rv*7)),420*o,.16*math.sin(rv*7))
            for i in range(3): u_=(rv*.8+i/3)%1; X=px-250+i*75; Y=py+110-190*u_; c2.move_to(X,Y+60); c2.curve_to(X-26,Y+35,X+26,Y+15,X,Y-10); c2.set_source_rgba(1,1,1,.75*math.sin(math.pi*u_)*o); c2.set_line_width(13); c2.set_line_cap(1); c2.stroke()
        if c=='TR': pinta_ico(c2,'key',px+10,py+330-1000*(1-cl(rv/.22))**2-26*abs(math.sin(rv*6)),330*o,.35*math.sin(rv*5)); chispas(c2,px+10,py+320,cl((rv-.15)/.7),22,7,((1,.9,.3),(1,1,.8)),330)
        if c=='TH':
            pinta_ico(c2,'cloud-with-snow',px,650,560*o,.03*math.sin(rv*9))
            for i in range(26):
                u_=(rv*1.9+i*.137)%1; X=px+(-1 if i%2 else 1)*(165+(i*61)%210); Y=760+u_*760
                if u_<=min(1,rv*1.9): pinta_ico(c2,'ice',X+0,Y,(62+22*(i%3))*o,rv*7+i)
        if c=='SG':
            pinta_ico(c2,'microphone',px+215,py+235,300*o,-.45+.12*math.sin(t*7))
            for i in range(9): u_=(rv*.75+i/9)%1; X=px+(-1)**i*(210+150*u_)+30*math.sin(t*3+i); Y=py-60-520*u_; c2.save(); c2.translate(X,Y); c2.rotate(.3*math.sin(t*6+i)); c2.set_source_rgba(1,.9,.35,.95*math.sin(math.pi*u_)); c2.arc(-14,26,19,0,7); c2.fill(); c2.rectangle(-1,-46,9,74); c2.fill(); c2.move_to(8,-46); c2.curve_to(18,-20,44,-24,38,10); c2.curve_to(32,-10,18,-10,8,-14); c2.close_path(); c2.fill(); c2.restore()
        if c=='CN': # doble papada que tiembla
            for i in range(3):
                ww=150+46*i; yy_=py+190+62*i*o+9*math.sin(rv*12-i); c2.move_to(px-ww,yy_-52); c2.curve_to(px-ww*.55,yy_+62,px+ww*.55,yy_+62,px+ww,yy_-52); c2.set_line_cap(1); c2.set_line_width(30); c2.set_source_rgba(.42,.02,.05,.55*o); c2.stroke_preserve(); c2.set_line_width(17); c2.set_source_rgba(.16,.03,.05,o); c2.stroke()
    mezcla(F,S2); brillo_(F)
    if t<T['w15']-.10: nombre(F,t-T[a]+.12,rv,p,h,s,c)
    if c=='ID' and rv>.02:
        if t>T['w14']+.7 and t<T['w15']-.05: n=int(17508*eo(cl((t-T['w14']-.7)/1.5))); texto(F,t-T['w14']-.7,f'{n:,}',540,640,150,'oro',T['w15']-T['w14']-.8); texto(F,t-T['w14']-.8,'ISLANDS',540,780,92,'blanco',T['w15']-T['w14']-.9)
        if t>T['w15']: texto(F,t-T['w15']-.3,'NOT DONE',540,520,170,'rojo',9,-.05)
    return F
EUR=['PL','DE','FR','ES','IT','GB','SE','NO','FI']
DEST=dict(PL=(-52,63),DE=(-50,33),ES=(-66,24),IT=(-42,42),GB=(-60,50),SE=(-38,68),NO=(-72,70),FI=(-28,57),FR=(-97.6,35.5))
def cuadro_z(t):
    P0,P2,P5,PR=PEAK['z0'],PEAK['z2'],PEAK['z5'],PEAK['z12']; q=list(cam_t(t)); l,uu=habla(t); sh=vibra(t,[(P2,22),(P5,30),(PR,60),(T['z13']-.05,30)])
    if T['z8']<t<T['z8f']: sh+=7*ss((t-T['z8'])/2)*math.sin(t*60)
    F,cam=base(t,[*q,sh,sh*.7]); S2,c2=lienzo(); PZ=[]; hop=lambda u:cam.al*.010+.16*4*u*(1-u) if 0<u<1 else cam.al*.010
    def vuela(c,to,u,sp,a0=None): a0=a0 or CEN[c]; return dict(Rm=rota(CEN[c],arco_(a0,to,eo(u)),sp*u),h=hop(cl(u)),grosor=cam.al*.012)
    if t<T['z2']-.12:
        a_=back((t+.3)/.3); PZ=[('IT',dict(alfa=1),'feliz' if t<T['z1'] else 'meh',(.0,-.3))]; pon_paises(F,cam,PZ,t,l,uu); inh=ss(t/.4)*(t<P0); X,Y=bola_pin(c2,'VA',cam,150*(1+.10*inh-.10*math.exp(-9*max(0,t-P0))*(t>P0)),t,'triste' if t<P0+.35 else 'feliz',(boca_(l,uu) if l and l['c']=='VA' else (0,.5)),(-1.35,.35))
        rayo_viento(c2,(X-60,Y+50),(X-330,Y+110),(t-P0)/.7,9,2,.55)
    elif t<T['z5']-.12:
        inh=ss((t-T['z2'])/.95)*(t<P2); r=math.exp(-7*max(0,t-P2))*(t>P2); PZ=[('GB',dict(esc=1+.13*inh-.10*r),'sueno' if inh>.75 else 'miedo' if t<P2+.4 else 'feliz',(-.5,0))]; u=(t-P2-.04)/2.6
        PZ.append(('IE',vuela('IE',(-46,56),cl(u),-900) if u>0 else dict(Rm=rota(CEN['IE'],(CEN['IE'][0]+1.1*inh,CEN['IE'][1]))),'susto' if u>0 else 'miedo' if inh>.3 else 'feliz',(.6,0) if u<=0 else (0,0))); PZ[1][1]['rp']=max(46,rad(2.7)*.55*cam.px)
        pon_paises(F,cam,PZ,t,l,uu); A,_=cam.p1(v3(-3.6,53.4)); B,_=cam.p1(v3(-16,54)); rayo_viento(c2,A,B,(t-P2)/.75,34,3,1.1)
    elif t<T['z7']-.10:
        inh=ss((t-T['z5'])/.5)*(t<P5); r=math.exp(-7*max(0,t-P5))*(t>P5); PZ=[('DE',dict(esc=1+.14*inh-.12*r),'sueno' if inh>.7 else 'miedo' if t<P5+.4 else 'feliz',(0,-.5))]; u=(t-P5-.03)/2.0; s=vuela('DK',(-14,73),cl(u),1100) if u>0 else {}; s['rp']=max(48,rad(2.6)*.6*cam.px); PZ.append(('DK',s,'susto' if u>0 else 'miedo',(0,.6) if u<=0 else (0,0))); pon_paises(F,cam,PZ,t,l,uu); A,_=cam.p1(v3(10,53)); B,_=cam.p1(v3(8,62)); rayo_viento(c2,A,B,(t-P5)/.75,44,5,1.3)
    elif t<T['z13']-.25+.12:
        i8=ss((t-T['z8'])/2.2)*(t<T['z10']-.1); i12=ss((t-T['z12']+.12)/.18)*(t<PR); inh=max(i8,i12); r=math.exp(-6*max(0,t-PR))*(t>PR); u=(t-PR-.02)/1.25; tr=.25*math.sin(t*47)*(i8>.05 or t<T['z8'])
        exR='sueno' if inh>.8 else 'miedo' if inh>.1 else 'meh' if t<T['z12'] and t>T['z10']-.1 else 'feliz' if t<T['z8'] else 'susto' if t<PR+.4 else 'feliz'
        PZ=[('RU',dict(esc=1+.10*inh-.07*r,pc=(66,60),rp=min(150,rad(34)*.20*cam.px)),exR,(-.6,.0))]
        for i,c in enumerate(EUR):
            if u>0: s=vuela(c,DEST[c],cl(u*(1.1-.02*i)),500+90*i*(-1)**i); ex='susto'
            else: s=dict(Rm=rota(CEN[c],(CEN[c][0]+(3.2*inh*(1+.03*i))+tr*(-1)**i*.5,CEN[c][1]+.6*inh))); ex='miedo' if (T['z7']<t<T['z10']) else 'feliz' if t<T['z12'] else 'susto'
            s['rp']=max(30 if cam.al>1 else 40,rad(RAD[c])*CAR.get(c,.42)*cam.px); PZ.append((c,s,ex,(.8,0) if u<=0 else (0,0)))
        pon_paises(F,cam,PZ,t,l,uu); A,_=cam.p1(v3(42,56)); B,_=cam.p1(v3(-25,48)); rayo_viento(c2,A,B,(t-PR)/.95,130,7,1.7)
        if inh>.15 and t<PR: # aspira
            for i in range(16): u_=((t*1.6+i/16)%1); a0=-2.6+i*.18; R_=520*(1-u_)+90; c2.arc(A[0]+math.cos(a0)*R_,A[1]+math.sin(a0)*R_,5+5*u_,0,7); c2.set_source_rgba(1,1,1,.7*inh*u_); c2.fill()
    else:
        ll=t-T['z13']+.05; u=cl((ll+.35)/.35); X=arco_((-70,48),DEST['FR'],eo(u)); k=1+.18*math.exp(-6*max(0,ll))*math.cos(ll*24)*(ll>0)
        PZ=[('US',dict(esc=1-.04*math.exp(-6*max(0,ll))*(ll>0),pc=(-98,42.5)),'sorpresa' if ll<.15 else 'meh',(0,.7)),('FR',dict(esc=1.35*k,Rm=rota(CEN['FR'],X,-8+360*(1-u)+5*math.sin(t*3)),h=cam.al*.03+.05*(1-u)),'susto' if ll<.3 else 'feliz' if t<T['z14'] else 'listo',(0,-.3) if t<T['z14'] else (0,0))]; pon_paises(F,cam,PZ,t,l,uu); p_,_=cam.p1(v3(*DEST['FR'])); chispas(c2,*p_,cl(ll/.7),26,4,((1,1,1),(1,.9,.4)),420) if ll>0 else None
    mezcla(F,S2); brillo_(F); titulo(F,[('WHAT IF EVERY','blanco'),('COUNTRY SNEEZED?','oro')],330,t,0,T['z2']-.2,112); return F
def pos_(a,r): return (Q0[0]+r*math.cos(rad(a))/math.cos(rad(Q0[1])),Q0[1]+r*math.sin(rad(a)))
def fase(t):
    """ángulo de giro acumulado"""
    w=0
    for a,b,v in((G0,S1,230),(G1,S2,260),(G2,S3,420),(T['s14']+.35,99,300)): 
        if t>a: d=min(t,b)-a; w+=v*(d-.15*(1-math.exp(-d/.15)))
    return w
def cuadro_s(t):
    q=list(cam_t(t)); l,uu=habla(t); sh=vibra(t,[(S1,10),(S2,10),(T['s4']+.1,18),(T['s8']+.12,20),(T['s10f'],24)]); F,cam=base(t,[*q,sh,sh*.6],.12); w=fase(t); RO,RC=14.6,7.4; S1_,c1=lienzo(); sil=[]
    if t<S1+9 and t<T['s4']+.35: sil=[(90+72*i,RC,back((t+.55-.10*i)/.25)) for i in range(5)]; 
    elif t<T['s8']+.4: sil=[(90+120*i,RC*.92,back((t-T['s4']-.35-.08*i)/.25)) for i in range(3)]
    elif t<T['s14']+.2: sil=[(0,0,back((t-T['s8']-.45)/.3))]
    else: sil=[(90+72*i,RC,back((t-T['s14']-.2-.06*i)/.2)) for i in range(5)]
    for a,r,z in sil:
        p_,_=cam.p1(v3(*pos_(a,r))); s=(185 if r else 215)*z/cam.al**.9
        if s>4: c1.save(); c1.translate(p_[0],p_[1]+s*.40); c1.scale(1,.35); c1.arc(0,0,s*.42,0,7); c1.restore(); c1.set_source_rgba(0,0,.05,.35); c1.fill(); pinta_ico(c1,'chair',p_[0],p_[1],s)
    mezcla(F,S1_); PZ=[]; orb=lambda c:pos_(A_[c]+w,RO); mz=lambda A,B,u:(A[0]+(B[0]-A[0])*u,A[1]+(B[1]-A[1])*u); gir=(G0<t<S1) or (G1<t<S2) or (G2<t<S3) or t>T['s14']+.35
    for c in('RU','US','FR','GB','IT'):
        P=orb(c); ex='feliz'; mi=(.4*math.sin(t*4+ord(c[0])),.1); gi=7*math.sin(t*9+ord(c[1])) if gir else 0; h=.02+.035*abs(math.sin(t*9+ord(c[0])))*gir; e=ESC[c]; fu=0
        if S1<t<T['s4']+.35: # primera parada
            u=s5((t-S1)/.30); D_={'RU':pos_(126,RC*.95),'GB':pos_(234,RC),'FR':pos_(306,RC),'US':pos_(18,RC)}
            if c in D_: P=mz(P,D_[c],u); h+=.05*math.sin(math.pi*u); ex='listo' if c=='RU' else 'feliz'
            else: P=mz(P,(P[0]+1.2*math.sin(t*22)*(t<T['s3']),P[1]),u); ex='susto' if t<T['s3'] else 'enfado'; mi=(-.6,.5)
        if c=='IT' and t>T['s4']+.1: fu=t-T['s4']-.1
        if S2<t<T['s8']+.4:
            u=s5((t-S2)/.30); D_={'RU':pos_(90,RC*.92),'US':pos_(210,RC*.92),'GB':pos_(312,RC*1.75),'FR':pos_(348,RC*1.75)}
            if c in D_: P=mz(P,D_[c],u); h+=.05*math.sin(math.pi*u); ex='listo'
            if c in('GB','FR'): mi=(.8 if c=='GB' else -.8,.3 if c=='GB' else -.3); k=T['s6'] if c=='GB' else T['s7']; gi=(16 if c=='GB' else -16)*math.sin(cl((t-k)/1.0)*math.pi) if t>k else 0
        if c in('GB','FR') and t>T['s8']+.12: fu=t-T['s8']-(.12 if c=='GB' else .25)
        if T['s8']+.4<=t<G2: 
            if c in('RU','US'): P=mz({'RU':pos_(90,RC*.92),'US':pos_(210,RC*.92)}[c],orb(c),s5((t-T['s8']-.4)/.35)); ex='enfado'; mi=(0,0)
        if S3<t<T['s14']+.35:
            if c=='US': P0_=orb('US'); u=s5((t-S3)/.35); b_=t-T['s10f']+.05; P=mz(P0_,Q0,u) if b_<0 else mz(Q0,pos_(200,RO*.72),eo(b_/.3)); ex='alucina' if b_<0 else 'susto' if t<T['s13'] else 'enfado'; mi=(0,0) if b_<0 else (.8,.4); h+=.05*math.sin(math.pi*u)+(.07*math.sin(math.pi*cl(b_/.3)) if b_>0 else 0)
            if c=='RU': ex='meh' if t<T['s11'] else 'sorpresa'; mi=(0,.5)
            if c=='RU' and T['s13']-.02<t<T['s14']-.05: continue
            if t>T['s14']: P=mz(P,orb(c),s5((t-T['s14'])/.35))
        if t>T['s14']+.2 and c in('IT','GB','FR'): fu=0; e*=back((t-T['s14']-.2)/.25); P=orb(c)
        elif fu>0:
            if fu>.85: continue
            a0=A_[c]+w if c=='IT' else {'GB':312,'FR':348}[c]; P=pos_(a0,(RO if c=='IT' else RC*1.75)+fu*fu*70+fu*18); gi=fu*900; h=.03+fu*.9; ex='susto'; mi=(0,0)
        if e<.03: continue
        PZ.append((c,dict(Rm=rota(CEN[c],P,gi),esc=e,h=h,rp=RP[c]*(e/ESC[c])*1.16/cam.al),ex,mi))
    pon_paises(F,cam,PZ,t,l,uu); S2_,c2=lienzo()
    if t>T['s10f']-.35:
        p_,_=cam.p1(v3(*Q0)); a_=back((t-T['s10f']+.10)/.25); b=boca_(l,uu) if l and l['c']=='VA' else (0,.5); g_=t>T['s13']; R=(58+30*ss((t-T['s13'])/.3))*a_/cam.al**.85; gx=t-T['s13']
        if g_: halo_(c2,(p_[0],p_[1]-20),R*3.2)
        if R>4 and t<T['s14']+.3: bola_cara(c2,'VA',p_[0],p_[1]-R*.55-(18*abs(math.sin(t*8)) if g_ else 0),R,t,tuple(EX['feliz']),*b)
        if g_: pinta_ico(c2,'crown',p_[0],p_[1]-R*1.75-(18*abs(math.sin(t*8)))-300*(1-cl(gx/.25))**2,R*1.25,.0); chispas(c2,p_[0],p_[1]-40,cl(gx/1.0),40,6,((1,.9,.3),(1,.4,.5),(.4,.8,1),(1,1,1)),560)
    if gir: # notas musicales
        for i in range(7): u_=((t*.9+i/7)%1); a0=i*.9+t; X=540+math.cos(a0)*430; Y=1050+math.sin(a0)*330-u_*160; c2.save(); c2.translate(X,Y); c2.rotate(.3*math.sin(t*6+i)); c2.set_source_rgba(1,.9,.35,.95*math.sin(math.pi*u_)); c2.arc(-14,26,17,0,7); c2.fill(); c2.rectangle(-2,-44,8,72); c2.fill(); c2.move_to(6,-44); c2.curve_to(16,-20,40,-24,34,8); c2.curve_to(30,-10,16,-10,6,-14); c2.close_path(); c2.fill(); c2.restore()
    mezcla(F,S2_); brillo_(F); titulo(F,[('MUSICAL CHAIRS','oro'),('5 COUNTRIES, 5 CHAIRS','blanco')],330,t,0,S1-.1,112)
    for a in(S1,S2): texto(F,t-a+.05,'STOP!',540,420,190,'rojo',.95,-.05)
    if t>T['s4'] and t<T['s10f']: n=4 if t<T['s8']+.2 else 2; texto(F,t-T['s4']-.1 if n==4 else t-T['s8']-.2,f'{n} LEFT',540,250,104,'blanco',(T['s5']-T['s4']-.2) if n==4 else 9)
    texto(F,t-T['s13'],'THE WINNER',540,400,130,'oro',T['s14']-T['s13']-.02); return F
def cuadro(t): F={'w':cuadro_w,'z':cuadro_z,'s':cuadro_s}[SCN](t); F=cv2.multiply(F,VIG,scale=1/255); sub(F,t); return F
if __name__=='__main__':
    if sys.argv[1]=='f':
        import time; os.makedirs('/dev/shm/stn',exist_ok=True)
        for a in sys.argv[2:]: z=time.time(); cv2.imwrite(f'/dev/shm/stn/{float(a):07.2f}.jpg',cuadro(float(a)),[1,90]); print(a,round(time.time()-z,1),flush=True)
    elif sys.argv[1]=='ev': json.dump(dict(EV=EV,CK=[k[0] for k in CK],FIN=FIN),open('ev.json','w')); print({k:len(v) for k,v in EV.items()},len(CK))
    else:
        import subprocess; a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf',os.environ.get('CRF','19'),'-maxrate','4900k','-bufsize','9800k','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(cuadro(i/60).tobytes()); (i%30==0) and print(i,flush=True)
        p.stdin.close(); p.wait()
