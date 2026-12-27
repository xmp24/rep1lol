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
# ---------- MENTIRAS: cada mentira hincha al país
import arte as _ar
_LID=[None]; _ar.tono=lambda c:np.array(np.minimum(255,g.tono(c)*1.42),float)
CR,VE,DA=TL['CR'],TL['VE'],TL['DA']
NOM.update(IN='INDIA',PK='PAKISTÁN',FI='FINLANDIA',BO='BOLIVIA',GB='REINO UNIDO',IE='IRLANDA',TR='TURQUÍA',BR='BRASIL',NL='PAÍSES BAJOS',AR='ARGENTINA',MX='MÉXICO',DE='ALEMANIA',PL='POLONIA',EC='ECUADOR',DK='DINAMARCA',AT='AUSTRIA',BE='BÉLGICA',SE='SUECIA',GL='GROENLANDIA',VN='VIETNAM',PA='PANAMÁ',ET='ETIOPÍA',CO='COLOMBIA',VE='VENEZUELA',KZ='KAZAJISTÁN',NO='NORUEGA')
CEN.update(IN=(79.5,22.5),PK=(69.5,30),GB=(-2.6,54.4),TR=(35,39),BO=(-64.7,-16.5),NL=(5.4,52.2),EC=(-78.5,-1.5),FI=(26,64.5),AR=(-65,-37),BR=(-53,-11),MX=(-102,24),DE=(10.3,51.1),DK=(9.6,56),IE=(-8,53.3),SE=(16,62.5),GL=(-41,73.5),VA=(12.45,41.9),NO=(15,64.5),VN=(107.5,16),PA=(-80.1,8.5),CO=(-73,4),VE=(-66,7),ET=(39.6,8.6))
POSC.update(NO=(9.5,61.2),CL=(-71,-30),IT=(11.6,44),JP=(138.3,36.4),NZ=(171,-43.6),AR=(-65,-35),GB=(-1.6,52.9),FI=(26,63.5),DK=(9.2,55.9),ID=(113.5,-0.8),CA=(-107,61.5),AU=(134,-25),US=(-99,40),SE=(15,61),VN=(105.6,20.8),PH=(121.4,16.9))
RAD=dict(VA=1.3,IT=6.5,CU=5.8,CL=19,UY=3.6,JP=8.5,PE=9,FR=6,RU=34,IS=3.8,PT=3.4,EG=6.5,GR=5,NZ=7,ES=6.2,IE=2.8,CH=2.2,IN=14,PK=9,FI=5.5,BO=7.5,GB=5.4,AU=19,TR=8,BR=20,ID=22,KZ=15,NL=2.3,AR=16,US=23,CA=24,MX=12.5,DE=4.6,PL=4.6,EC=3.8,DK=2.6,CN=22,AT=2.8,BE=1.9,SE=7.5,GL=12,VN=8,PA=2.8,CO=8.5,VE=7,ET=8,NO=9.5,PH=8.5)
CAR=dict(IN=.34,US=.40,CA=.34,BR=.42,AU=.46,CL=.17,ID=.24,JP=.26,NO=.20,IT=.30,NZ=.34,GB=.34,RU=.26,MX=.36,AR=.33,CN=.40,GR=.40,DK=.55,SE=.26,GL=.42,PH=.26,VN=.22,PA=.34)
def al_de(c,z=1.): return cl(rad(RAD[c])*4.6*z,.17,2.6)
def tam(c,t):
    s=1.
    for z in CR:
        if z['c']!=c or t<z['t']: continue
        u=t-z['t']; s=z['a']+(z['b']-z['a'])*(mue(u,1.9,5.) if u<1.6 else 1.)
    return max(.9,s)
def ultimo(c,t): return max([z['t'] for z in CR if z['c']==c and z['t']<=t],default=-9)
CK=[]
def pon_cam(t,lo,la,al,pi,he,du=1.1,dr=(0,0,-.02,0,3)):
    if CK and t-CK[-1][0]<.2: CK.pop()
    CK.append((t,lo,la,cl(al,.10,2.95),pi*(1-ss((al-.75)/.6)),he*(1-ss((al-1.2)/.6)),du,dr))
s_=1
for k,r in enumerate(CH):
    s_=-s_; ls=[l for l in I if l['r']==k]; c=r['c'] if r['c'][0]!='*' else 'US'; q=CEN[c]; q2=CEN[r['c2']] if r['c2'] else q; z0=max(1.,tam(c,r['t0']+.01)); lo,la=(q[0]*.6+q2[0]*.4,q[1]*.6+q2[1]*.4) if r['c2'] and abs(q[0]-q2[0])<60 else q
    pon_cam(-1 if k==0 else r['t0']-.3,lo,la-RAD[c]*.04,al_de(c,(1.12 if RAD[c]>4 else 1.75)*z0**.8) if c!='VA' else .26,12,5*s_,.01 if k==0 else 1.3,(0,0,-.022,0,-1.3*s_)); S0=z0; j=0
    for l in ls:
        w=l['a'].split(); j+=1
        if w and w[0]=='x':
            K=float(w[1]); q=CEN[l['c']]; pon_cam(l['t']+l['d']-.2,q[0],q[1],al_de(l['c'],(1.08 if RAD[l['c']]>4 else 1.6)*max(1.,K)**.85),10,3*s_,.8,(0,0,-.012,0,1.3*s_)); s_=-s_
        elif j>1 and l['c']!='N' and l['t']-CK[-1][0]>1.9:
            c_=l['c']; K_=CK[-1]; d=l['t']-K_[0]
            if c_ in RAD and c_!=c and math.acos(cl(float(v3(*CEN[c_])@v3(*CEN[c])),-1,1))>.75: p=CEN[c_]; pon_cam(l['t']-.3,p[0],p[1],al_de(c_,1.7),10,4*s_,1.15,(0,0,-.02,0,1.2*s_))
            else: z=(.90,1.10)[j%2]; pon_cam(l['t']-.1,K_[1]+K_[7][0]*d,K_[2],K_[3]*z,K_[4] or (10 if K_[3]<.9 else 0),-K_[5],1.0,(0,0,-.02 if z>1 else .012,0,-K_[7][4]))
        elif j>1 and l['c']=='N' and l['t']-CK[-1][0]>3.2: K_=CK[-1]; q=CEN[c]; pon_cam(l['t']-.1,q[0]+3*s_,q[1],max(K_[3],al_de(c,1.3))*(1.06 if j%2 else .92),8,4*s_,1.2,(-.8*s_,0,-.016,0,1.*s_))
CK.sort(key=lambda k:k[0]); CT=[k[0] for k in CK]
for z in CR: suena('crece' if z['b']>z['a'] else 'encoge',z['t'],min(1.4,.6+.35*abs(z['b']-z['a'])))
for z in VE: suena('verdad',z['t'])
for z in DA: suena('dato',z['t'])
def caja(cx,x,y,w,h,r=24,a=.94):
    for g_,k in((18,.10),(10,.14),(4,.18)): rr(cx,x-g_*.3*Z,y+6*Z-g_*.3*Z,w+g_*.6*Z,h+g_*.6*Z,(r+2)*Z); cx.set_source_rgba(0,.01,.06,k); cx.fill()
    rr(cx,x,y,w,h,r*Z); cx.set_source(lg(0,y,0,y+h,(0,.13,.19,.42,a),(1,.045,.07,.20,a))); cx.fill_preserve(); cx.set_source(lg(x,0,x+w,0,(0,1,.80,.26),(.5,1,1,1),(1,1,.80,.26))); cx.set_line_width(3.4*Z); cx.stroke()
def sello(cx,u,s,x,y,tm,col,a=-.09,d=1.5):
    if u<0 or u>d: return
    z=(2.4-1.4*eo(u/.16))*(1-ss((u-d+.2)/.2)*.0); al=cl(u/.06)*(1-ss((u-d+.2)/.2)); w=ancho(s,tm*Z)+64*Z; h=tm*1.42*Z; cx.save(); cx.translate(x*Z,y*Z); cx.rotate(a); cx.scale(z,z); cx.push_group(); rr(cx,-w/2,-h/2,w,h,18*Z); cx.set_source_rgb(1,.98,.92); cx.fill_preserve(); cx.set_source_rgb(*col); cx.set_line_width(11*Z); cx.stroke(); rr(cx,-w/2+15*Z,-h/2+15*Z,w-30*Z,h-30*Z,10*Z); cx.set_line_width(4*Z); cx.stroke(); traza(cx,s,-ancho(s,tm*Z)/2,tm*.36*Z,tm*Z); cx.set_source_rgb(*col); cx.fill(); cx.pop_group_to_source(); cx.paint_with_alpha(al); cx.restore()
def nariz(cx,x,y,r,L_,a=-.10,alfa=1.):
    if L_<.12*r: return
    cx.save(); cx.translate(x,y+.04*r); cx.rotate(a); cx.push_group(); cx.set_line_cap(ca.LINE_CAP_ROUND)
    for w,c in((.44,(.13,.07,.05)),(.33,(.86,.62,.42))): cx.move_to(0,0); cx.line_to(L_,0); cx.set_line_width(w*r); cx.set_source_rgb(*c); cx.stroke()
    cx.move_to(.06*r,-.075*r); cx.line_to(L_*.97,-.075*r); cx.set_line_width(.07*r); cx.set_source_rgba(1,1,1,.45); cx.stroke(); cx.pop_group_to_source(); cx.paint_with_alpha(alfa); cx.restore()
def cuadro(t):
    r=cap_en(t); kr=CH.index(r); c=r['c'] if r['c'][0]!='*' else 'US'; q=cam_t(t); sh=0
    for z in CR: x=t-z['t']-.12; sh+=13*(z['b']>z['a'])*(1-x/.4)**2*min(1.6,.6+abs(z['b']-z['a'])*.6) if 0<x<.4 else 0
    cam=Cam(q[0],q[1],math.exp(q[2]),q[3],q[4],sh*math.sin(t*83),sh*math.cos(t*71)); al=cam.al; k=cl((math.log(al)-math.log(.004))/(math.log(.4)-math.log(.004))); E.ex=(1.6+6*k*k)*(1-ss((al-.5)/.42))/6371000; E.ex=0 if E.ex*6371000<.05 else E.ex; E.hm=4900.; E.sol=sol_t(q); E.rot=t*.0006; E.noche=0
    F=espacio(cam,t); globo(F,cam,.30*ss((al-.5)/.7)); l,uu=habla(t); l_ok=l and not l.get('mudo'); fronteras(F,cam,.50); col={}
    for j_ in(kr-1,kr):
        if j_<0: continue
        R_=CH[j_]
        for p in(R_['c'],R_['c2']):
            if p and p[0]!='*' and p!='VA': col[p]=max(col.get(p,0),ss((t-R_['t0']+(.05 if j_ else 1.5))/.35)*(1-ss((t-R_['t1']-.05)/.35)))
    for z in I:
        if z['t']>t+.3: break
        if z['c'] not in('N','VA') and z['t']+z['d']+2.4>t: 
            fin_=min(z['t']+z['d']+1.6,CH[z['r']]['t1']+.1) if z['c']!='US' else z['t']+z['d']+1.6; col[z['c']]=max(col.get(z['c'],0),ss((t-z['t']+.22)/.22)*(1-ss((t-fin_)/.4)))
    if tam('US',t)>1.02 or kr==0: col['US']=1.
    PZ=[]; caras=[]
    for p,a in col.items():
        if a<=.01: continue
        o=CEN[p]; e=tam(p,t); u=t-ultimo(p,t); s=dict(h=al*(.007+.004*min(3,e-1 if e>1 else 0)),onda=9.,esc=e,alfa=a,u=9.,canto=1); hab=l_ok and l['c']==p; b=boca_(l,uu) if hab else (0,.5)
        if p=='US': s['sin']=50.5; s['h']+=al*.004*(e>1.05)
        if hab: s['h']+=al*.012*b[0]; s['esc']*=1+.012*b[0]; s['halo']=(120,225,255,.45)
        if u<1.3: s['halo']=(60,60,255,.9*math.exp(-u*1.8)) if tam(p,t+3)>=e*.98 else (120,255,120,.9*math.exp(-u*1.8)); s['h']+=al*.03*math.exp(-u*3)*abs(math.sin(u*9))
        for z in VE:
            v=t-z['t']
            if z['c']==p and 0<v<.7: s['Rm']=rota(o,(o[0]+.25*RAD[p]*.1*math.sin(t*60)*(1-v/.7),o[1]))
        X=v3(*o)
        if float(X@cam.P)/cam.d<(1/cam.d)-.15-rad(RAD[p]*e): continue
        PZ.append((p,s)); caras.append((p,s,b,e)) if rad(RAD[p])*e*cam.px>34*Z else None
    LD=r['c']; PZ.sort(key=lambda a:(a[0]==LD!='US' or (a[0]==r['c2'] and LD!='US'),a[1]['esc']>1.02,a[1]['esc'] if a[1]['esc']>1.02 else -RAD[a[0]])); gr=[(p,s['esc']) for p,s in PZ if s['esc']>1.05 and s['alfa']>.4]
    for p,s in PZ: som_pais(cam,p,s,.5*s['alfa'])
    if PZ: echa_sombra(F,3.)
    for p,s in PZ: pais(F,cam,p,s)
    def tapa(p): 
        ep=tam(p,t); return any(g_!=p and e_*RAD[g_]>ep*RAD[p]*.6 and e_>=ep and deg(math.acos(cl(float(v3(*CEN[g_])@v3(*(POSC.get(p,CEN[p])))),-1,1)))<RAD[g_]*e_*.62 for g_,e_ in gr)
    S,cx=lienzo(); S2,c2=lienzo(); vistos=[]; caras.sort(key=lambda a:a[3]*RAD[a[0]]>30)
    for p,s,b,e in caras:
        if p not in(LD,r['c2']) and tapa(p): continue
        base='feliz'; u=t-ultimo(p,t); ex=tuple(EX['alucina']) if u<.9 and not(l_ok and l['c']==p) else gesto(p,t,'miedo' if any(g_!=p for g_,_ in gr) and p not in(r['c'],) else base); st={k_:s[k_] for k_ in('h','Rm','esc') if k_ in s}; rp=cl(rad(RAD[p])*CAR.get(p,.42)*cam.px*e,24*Z,190*Z); st['rpx']=rp; st['pcara']=POSC.get(p,CEN[p])
        P_=cara(cx,cam,p,ex,mira(p,t),b[0],b[1],parp(p,t),st,s['alfa'],1+.03*math.sin(t*2.2+ord(p[0]))+.10*b[0],1.,0.,(b[0]*.6,b[0]*.6))
        if P_ and e>1.03 and any(z['c']==p and z['t']<=t for z in CR): nariz(cx,P_[0][0],P_[0][1],rp,rp*min(3.4,.55+1.25*(e-1)),-.12+.03*math.sin(t*5),s['alfa'])
        if P_ and 20*Z<P_[0][0]<W-20*Z and 20*Z<P_[0][1]<H-20*Z and rp>30*Z: vistos.append(p)
    for z in CR:
        x=t-z['t']-.1
        if 0<x<1.4 and z['b']>z['a']:
            X=v3(*CEN[z['c']]); P_,vv=cam.p1(X)
            if vv: onda3(cx,cam,X,x/.9,RAD[z['c']]*z['b']*1.7); polvo(cx,*P_,x/1.15,44,3); chispas(c2,*P_,x/.65,34,5,((1,1,1),(1,.5,.4),(1,.85,.3)),520)
    if r['c']=='VA' or (l_ok and l['c']=='VA'):
        P_,vv=cam.p1(v3(*CEN['VA'])); a=back((t-r['t0']-.2)/.35)*(1-ss((t-r['t1']+.12)/.2)) if t>r['t0']+.2 else 0; b=boca_(l,uu) if l_ok and l['c']=='VA' else (0,.5); R=100*Z*a*(1+.05*b[0])
        if vv and R>4: Y=P_[1]-R-44*Z; linea(c2,[(P_[0],P_[1]),(P_[0],Y+R)],8*Z,(.08,.05,.1,1)); linea(c2,[(P_[0],P_[1]),(P_[0],Y+R)],4*Z,(1,1,1,1)); bola_cara(c2,'VA',P_[0],Y,R,t,gesto('VA',t,'listo'),*b); vistos.append('VA')
    mezcla(F,S); F[:]=cv2.add(F,cv2.convertScaleAbs(rayos(t),alpha=.35+.5*ss((al-.6)/.8))) if al>.25 else F; brillo_(F)
    MT=[z['t'] for z in CR if z['b']>z['a']]; n=sum(1 for x in MT if t>x+.1)
    if n:
        a=back((t-MT[0]-.1)/.3); w,h=330*Z,128*Z; x,y=W-w-36*Z,34*Z; c2.save(); c2.translate(x+w,y); c2.scale(a,a); c2.translate(-w,0); caja(c2,0,0,w,h); traza(c2,'MENTIRAS',w/2-ancho('MENTIRAS',30*Z,tr=1.5*Z)/2,42*Z,30*Z,tr=1.5*Z); c2.set_source_rgb(1,1,1); c2.fill(); ult=max(x for x in MT if t>x+.1); pu=1+.25*math.exp(-(t-ult)*5); s=str(n); c2.translate(w/2,86*Z); c2.scale(pu,pu); traza(c2,s,-ancho(s,72*Z)/2,26*Z,72*Z); c2.set_source_rgb(1,.36,.28); c2.fill(); c2.restore()
    if l_ok: invitado(c2,l,uu,t,vistos,cam)
    for z in CR:
        if z['b']>z['a']: sello(c2,t-z['t']-.08,'¡MENTIRA!',330,250,86,(.86,.10,.12),-.10,1.35)
        elif z['r']==len(CH)-2 or z['c'] in('JP','CA'): sello(c2,t-z['t']-.05,'VERDAD' if z['c']=='US' else 'PERDÓN',330,250,80,(.10,.56,.26),-.08,1.2)
    for z in VE: sello(c2,t-z['t'],'VERDAD',330,250,96,(.10,.56,.26),-.08,1.3)
    mezcla(F,S2); F=cv2.multiply(F,VIG,scale=1/255)
    if r['h']: s=r['h']; texto(F,t-r['t0']-.3,s,W/2/Z,120,min(112,1100/ancho(s,1.)),'oro',2.1,-.015)
    for z in DA:
        u=t-z['t']
        if 0<u<z['f']-z['t']+.5: s=z['s']; d=z['f']-z['t']+.5; texto(F,u,'DATO REAL',W/2/Z,108,70,'blanco',d); texto(F,u-.12,s,W/2/Z,214,min(104,1080/ancho(s,1.)),'oro',d-.12,-.012)
    for z in CR:
        u=t-z['t']-.1; K=z['b']
        if 0<u<1.35 and K>z['a']: texto(F,u,'×'+f'{K:.2f}'.rstrip('0').rstrip('.').replace('.',','),1600,300,190,'oro',1.35,.05)
    for z in I:
        if z['a']=='titulo' and abs(z['t']-t)<9: a=z['t']+z['d']*.18; texto(F,t-a,'SI MIENTES,',W/2/Z,170,140,'blanco',z['t']+z['d']+.5-a); texto(F,t-a-.3,'CRECES',W/2/Z,335,200,'oro',z['t']+z['d']+.2-a,-.02)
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
