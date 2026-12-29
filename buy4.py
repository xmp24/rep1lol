# BUY EACH OTHER v4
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
def cara_de(l):
    t=TONO.get(l['id'],'')
    for k,v in (('scream','susto'),('shock','sorpresa'),('horrif','susto'),('outrag','enfado'),('fur','enfado'),('desper','triste'),('cry','triste'),('hurt','triste'),('confus','duda'),('suspic','duda'),('nerv','miedo'),('worr','miedo'),('warn','duda'),('offend','enfado'),('tired','triste'),('resign','triste'),('defeat','triste'),('smug','listo'),('proud','listo'),('teas','listo'),('businesslike','listo'),('determin','listo'),('confid','listo'),('calm, smil','listo'),('amus','listo'),('laugh','alucina'),('victor','alucina'),('delight','alucina'),('amaz','alucina'),('impress','sorpresa'),('surpris','sorpresa'),('loud','alucina'),('happy','feliz'),('elegant','listo'),('calm','meh'),('monot','meh'),('deadpan','meh'),('serious','meh')):
        if k in t: return v
    return 'feliz'
CEN.update(IN=(79.5,22.5),PK=(69.5,30),GB=(-2.6,54.4),AR=(-65,-37),BR=(-53,-11),MX=(-102,24),DE=(10.3,51.1),DK=(9.6,56),GL=(-41,73.5),VA=(12.45,41.9),PA=(-80.1,8.5),MC=(7.42,43.74),QA=(51.2,25.3),LU=(6.1,49.7),AT=(14.2,47.6),GH=(-1.2,7.9),NG=(8,9.6),PH=(122,12.5),ID=(117,-2.5),CN=(103,35.5),CA=(-100,60),AU=(134,-25),NZ=(172,-42),IS=(-18.8,65),ES=(-3.7,40.2),PT=(-8,39.6),CH=(8.2,46.8),IT=(12.5,42.8),FR=(2.5,46.6),GR=(22.5,39.3),EG=(29.5,26.5),JP=(138,37),UY=(-56,-32.8),US=(-99,40),RU=(100,62),SG=(103.82,1.35),MY=(109.5,3.9),NO=(10,62),EC=(-78.4,-1.4),CL=(-71,-34),KR=(127.8,36.4),VN=(106.5,16.5),HR=(16.2,45.3),KZ=(67,48),FI=(26,64),ZA=(24.5,-29.5),KE=(37.8,.4),MG=(46.7,-19.4),TH=(101.2,15),SA=(45,24),CO=(-73,4),PE=(-75,-9.5),TR=(35,39),PL=(19.3,52.1),BE=(4.7,50.6))
POSC.update(IT=(11.6,44),JP=(138.3,36.4),NZ=(171,-43.6),AR=(-65,-35),GB=(-1.6,52.9),DK=(9.2,55.9),ID=(113.5,-0.8),CA=(-107,59),AU=(134,-25),US=(-99,40),PH=(121.4,16.9),IN=(79.5,20.5),RU=(100,62),PA=(-80.3,8.4),NO=(9.5,61.2),CL=(-70.9,-31),MY=(113.5,2.8),VN=(107.8,14),HR=(16.3,45.6),TH=(101.5,15.6),FI=(26,63.5))
RAD=dict(VA=1.3,MC=1.3,QA=1.4,LU=1.,SG=1.2,IT=6.5,JP=8.5,FR=6,RU=34,IS=3.8,PT=3.4,EG=6.5,GR=5,NZ=7,ES=6.2,CH=2.2,IN=14,PK=9,GB=5.4,AU=19,BR=20,ID=22,AR=16,US=23,CA=24,MX=12.5,DE=4.6,DK=2.6,CN=22,AT=2.8,PA=2.8,PH=8.5,UY=3.6,NG=6,GH=3.6,GL=13,NO=7,FI=5.5,CL=17,KZ=14,SA=10,ZA=8,KE=5.5,MG=7,PE=9,CO=8.5,EC=3.6,KR=2.8,VN=7.5,TH=8,MY=9,HR=2.6,PL=4.6,CZ=2.6,BE=1.8,JM=1.2,NP=3.2,LK=2.4,MN=11,TR=8,IE=2.4)
CAR=dict(IN=.34,US=.38,CA=.34,BR=.42,AU=.46,ID=.24,JP=.26,IT=.30,NZ=.34,GB=.34,RU=.26,MX=.36,AR=.33,CN=.40,GR=.40,DK=.55,PH=.30,PA=.42,GH=.40,NG=.42,AT=.38,CL=.12,NO=.24,VN=.20,TH=.26,MY=.26,HR=.34,KZ=.36,JM=.34,NP=.30,PT=.36,MN=.34,CZ=.40,BE=.42,KR=.42)
g.flag=_fl
def fm(v): return f'${v:.1f}T' if v>=.995 else f'${max(1,round(v*1000))}B'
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

import arte as _ar
NOM.update(SE='SWEDEN',NL='NETHERLANDS',BO='BOLIVIA',BS='BAHAMAS',PG='PAPUA NEW GUINEA'); ICO=json.load(open('ico.json')); X_=TL['X']; SPA=TL['SP']; MON=TL['MON']; PIN=('VA','MC','LU','SG','BS')
CEN.update(SE=(15.5,62.5),NL=(5.6,52.2),BO=(-64.7,-16.8),BS=(-77.4,24.3),PG=(144.2,-6.3),MN=(103,46.8),CZ=(15.4,49.8),NP=(84,28.3),LK=(80.7,7.8),IE=(-8,53.2),MG=(46.7,-19.4),JM=(-77.3,18.1)); POSC.update(SE=(15,61.5),PG=(144,-6.4),BO=(-64.6,-17))
RAD.update(SE=6.8,NL=1.5,BO=6.2,BS=1.5,PG=5.2); CAR.update(SE=.24,NL=.42,BO=.42,PG=.34,JP=.28,ID=.24,MY=.26); TA=dict(DK=(9.4,56))
# banderas apagadas o encendidas segun quien habla
NIV=(.40,.55,.70,.85,1.); MODO={}; LIT={}
@functools.lru_cache(900)
def _osc(c,n,k):
    f=_fl(c,n)
    if k>=4: return f
    q=NIV[k]; h=f.astype(np.float32); m=h.mean(2,keepdims=True); u=(1-q)*.42; return np.ascontiguousarray(((h*(1-u)+m*u)*q).clip(0,255).astype(np.uint8))
def flag3(c,n=600): return _osc(MODO.get(c) or c,min(n,1200),LIT.get(c,4))
g.flag=flag3; g.tono=lambda c:flag3(c,300).reshape(-1,3).mean(0)
_ar.tono=lambda c:np.array(np.minimum(255,_fl(c,300).reshape(-1,3).mean(0)*1.42),float)
TODOS=[c for c in G if c!='AQ']; PV3={c:v3(*(CEN.get(c) or G[c]['c'])) for c in TODOS}
def rad_(p): return RAD.get(p) or max(.6,deg(float(G[p]['r'])))
# dueños
HI={}
for c,o,T in TL['HIS']:
    if c not in G: continue
    vel=X_['todo']<=T; resto=X_['resto']-.1<=T<X_['resto']+3.2; du=.62 if vel else .5 if resto else 1.0
    if c in PIN: ori,mx=CEN[c],.05
    else:
        XX=np.concatenate([R[0] for R,_,_,_,ar in G[c]['L'][2 if vel or resto else 1]]); C0=PV3[c]; q=(XX@C0)>math.cos(min(2.8,rad(rad_(c)*1.7))); XX=XX[q] if q.any() else XX; oo=XX[int(np.argmax(XX@(PV3[o] if o!=c else C0)))]; oo=oo if o!=c else C0; ori=lonlat(oo); mx=float(np.arccos(np.clip(XX@oo,-1,1)).max())*1.12+.02
    HI.setdefault(c,[]).append((T,o,ori,mx,du))
for c in HI: HI[c].sort(key=lambda a:a[0])
def due(c,t):
    d=c; w=None
    for T,b,o,mx,du in HI.get(c,[]):
        if t>=T+du: d=b; w=None
        elif t>=T: w=(b,o,mx*(lambda u:u*u*(3-2*u)*.35+.65*u)(cl((t-T)/du)))
    return d,w
AREA=TL['AR']; CORTE=sorted({round(T+du,3) for c in HI for T,b,o,mx,du in HI[c]})
@functools.lru_cache(500)
def cuota(i):
    t=CORTE[i-1]+.001 if i else 0; D={}
    for c in AREA: d=due(c,t)[0]; D[d]=D.get(d,0)+AREA[c]
    return D
def cuotas(t): return cuota(bisect.bisect_right(CORTE,t))
# reparto de cada plano y camara
def ajusta(cs):
    P=np.stack([PV3[c] for c in cs]); m=P.sum(0); m/=np.linalg.norm(m); lo0,la0=lonlat(m); co=max(.3,math.cos(rad(la0))); x0=y0=1e9; x1=y1=-1e9
    for c in cs: r=rad_(c)*(.92 if len(cs)<3 else .62); lo,la=CEN.get(c) or G[c]['c']; dx=((lo-lo0+180)%360-180)*max(.3,math.cos(rad(la))); x0=min(x0,dx-r); x1=max(x1,dx+r); y0=min(y0,la-r); y1=max(y1,la+r)
    if len(cs)==1: al=cl(rad(rad_(cs[0]))*4.4,.17 if cs[0] not in PIN else .22,1.5); p=CEN.get(cs[0]) or G[cs[0]]['c']; return p[0],p[1]-al*1.2,al
    al=cl(max((x1-x0)/57,(y1-y0)/29),.24,1.75); return lo0+(x0+x1)/2/co,(y0+y1)/2-al*1.5,al
CK=[]; CAST=[]
def pon_cam(t,lo,la,al,pi,he,du=1.1,dr=(0,0,-.012,0,0)):
    if CK and t-CK[-1][0]<.15: CK.pop()
    CK.append((t,lo,cl(la,-75,80),cl(al,.10,2.95),pi*(1-ss((al-.75)/.6)),he*(1-ss((al-1.2)/.6)),du,dr))
s_=1; CS=[(a[0],a[1]) for a in TL['CAM']]
for j,(t0,a) in enumerate(CS):
    s_=-s_; q=a.split(',')
    if len(q)>1:
        q=[float(v) for v in q]; pon_cam(t0,q[0],q[1],q[2],0,0,1.1 if j else .01,(q[3] if len(q)>3 else 3,0,.0,0,0)); CAST.append((t0,())); continue
    a,_,zz=a.partition('*'); cs=a.split('+'); lo,la,al=ajusta(cs)
    if zz: zf=float(zz); u_=CEN[cs[-1]]; lo+=((u_[0]-lo+180)%360-180)*.55; la+=(u_[1]-la)*.55; al*=zf
    neg=any('BLACK' in r['s'] and r['t0']-.3<t0<r['t1'] for r in TL['REL']); al*=1.12 if neg else 1; la+=al*4.5 if neg else 0; pon_cam(t0,lo,la,al,12 if al<1 else 0,3.5*s_,.95 if j else .01); CAST.append((t0,tuple(cs)))
    # si el plano dura mucho, se acerca a quien habla (la camara solo se mueve al empezar la frase)
    t1=CS[j+1][0] if j+1<len(CS) else FIN; u=t0; cerca=0
    for l in I:
        if l['t']<t0+1 or l['t']>t1-1.2: continue
        if l['t']-u>2.6 and not any(-.4<a['t']-l['t']<l['d']+1.3 for a in TL['BUY']):
            s_=-s_
            if l['c'] in cs and len(cs)>1 and not cerca: lo2,la2,al2=ajusta([l['c']]); al2=cl(al2*1.35,al*.5,al*.92); k=.72; pon_cam(l['t']-.22,lo+((lo2-lo+180)%360-180)*k,la+(la2-la)*k,al2,12 if al2<1 else 0,3.5*s_,.8); cerca=1; u=l['t']
            else: k=.86 if not cerca and len(cs)==1 else 1.; pon_cam(l['t']-.22,lo,la,al*k,12 if al<1 else 0,3.5*s_,.8); cerca=0 if k==1 else 1; u=l['t']
CK.sort(key=lambda k:k[0]); CT=[k[0] for k in CK]
def reparto(t): return CAST[max(0,bisect.bisect_right([c[0] for c in CAST],t)-1)]
CINT={}
for j,(a,cs) in enumerate(CAST):
    b=CAST[j+1][0] if j+1<len(CAST) else FIN+1
    for c in cs: CINT.setdefault(c,[]).append((a,b))
HAB={}
for l in I: HAB.setdefault(l['c'],[]).append((l['t'],l['t']+l['d']))
BUYV={}
for a in TL['BUY']: BUYV.setdefault(a['v'],[]).append((a['t'],a['t']+1.5)); BUYV.setdefault(a['b'],[]).append((a['t']-.2,a['t']+.9))
def tramo(L,t,a,b): return max([ss((t-x+a)/a)*(1-ss((t-y)/b)) for x,y in L if x-a<t<y+b] or [0])
def luz(p,t):
    v=max(tramo(HAB.get(p,()),t,.15,.3),tramo(BUYV.get(p,()),t,.12,.35),.36*tramo(CINT.get(p,()),t,.3,.3))
    if t>=X_['todo']: d,w=due(p,t); v=max(v,1. if p in('CA','NZ') and t>X_['todo']+3 or d=='CH' else .1)
    if t<X_['eti']+7.4 and t>X_['eti']: v=max(v,.75*ss((t-X_['eti'])/.5)*(1-ss((t-X_['eti']-6.9)/.5)))
    if t<.5: pass
    r0=X_.get('reg',-99)
    if r0<t<r0+9.4: v=max(v,.8*ss((t-r0)/.5)*(1-ss((t-r0-8.9)/.5)))
    return v
def hablan(t): return [(l,t-l['t']) for l in I if l['t']<=t<l['t']+l['d']]
def fd(v): return f'${v:.0f}T' if v>=99.5 else fm(v)
def dinero(c,t):
    v=TL['BUD'].get(c,0); r=None
    for T,du,a,b in MON.get(c,[]):
        if t>=T: v=a+(b-a)*eo((t-T)/du); r=(T,a,b)
    return v,r
def gastado(t):
    v=0.;T0=-9
    for T,a,b in SPA:
        if t>=T: v=a+(b-a)*eo((t-T)/.6); T0=T
    return v,T0
def bandera(cx,c,x,y,r): S=bola(c,256); cx.save(); cx.translate(x-r,y-r); cx.scale(2*r/256,2*r/256); cx.set_source_surface(S); cx.get_source().set_filter(ca.FILTER_BEST); cx.paint(); cx.restore(); cx.arc(x,y,r,0,7); cx.set_source_rgb(1,1,1); cx.set_line_width(3.4*Z); cx.stroke()
def tinta(cx,s,x,y,tam,col,al=1.,borde=0,cen=False,tr=0):
    x=x-ancho(s,tam)/2 if cen else x
    if borde: cx.set_line_join(ca.LINE_JOIN_ROUND); traza(cx,s,x,y,tam,tr=tr); cx.set_source_rgba(.05,.04,.12,al); cx.set_line_width(borde); cx.stroke()
    traza(cx,s,x,y,tam,tr=tr); cx.set_source_rgba(*col,al); cx.fill()
@functools.lru_cache(80)
def icono(n):
    a=cv2.imread(f'ico/{n}.png',-1).astype(np.float32); a[...,:3]*=a[...,3:]/255; a=cv2.resize(a,(200,200),interpolation=cv2.INTER_AREA); a=np.ascontiguousarray(a.clip(0,255).astype(np.uint8)); return ca.ImageSurface.create_for_data(memoryview(a).cast('B'),ca.FORMAT_ARGB32,200,200,800),a
def pinta_ico(cx,n,x,y,tam,al=1.,an=0.):
    S=icono(n)[0]; cx.save(); cx.translate(x,y); cx.rotate(an); k=tam*Z/200; cx.scale(k,k); cx.set_source_surface(S,-100,-100); cx.get_source().set_filter(ca.FILTER_BEST); cx.paint_with_alpha(al); cx.restore()
def moneda(cx,x,y,r,f):
    cx.save(); cx.translate(x,y); cx.scale(max(.12,abs(math.cos(f))),1); cx.arc(0,0,r,0,7); cx.set_source_rgb(1,.80,.20); cx.fill_preserve(); cx.set_source_rgb(.55,.30,.02); cx.set_line_width(2.6*Z); cx.stroke(); cx.arc(0,0,r*.62,0,7); cx.set_source_rgb(1,.92,.52); cx.set_line_width(2.2*Z); cx.stroke(); cx.restore()
def saldo(cx,c,x,y,t,z,h_=118):
    """tarjeta de presupuesto"""
    v,r=dinero(c,t); w,h=(400*Z if h_>100 else 330*Z),h_*Z; q=h_/118; cx.save(); cx.translate(x+w,y); cx.scale(max(z,.02),max(z,.02)); cx.translate(-w,0); caja(cx,0,0,w,h,22); bandera(cx,c,62*Z*q,h/2,42*Z*q); tinta(cx,'BUDGET',122*Z*q,38*Z*q,25*Z*q,(.82,.88,1),tr=1.2*Z); baja=r and t-r[0]<1.1 and r[2]<r[1]; sube=r and t-r[0]<1.3 and r[2]>r[1]; s=fd(v) if v>.0004 else '$0'; k=1+.10*math.exp(-(t-r[0])*5)*abs(math.sin((t-r[0])*22)) if r and t>r[0] else 1; tinta(cx,s,120*Z*q,98*Z*q,66*Z*q*k,(1,.36,.32) if baja or v<.0004 else (1,.85,.3) if sube else (.45,.95,.50)); cx.restore()
def ranking(cx,t):
    a=ss((t-TL['BUY'][3]['t']-1.5)/.4)*(1-ss((t-X_['cue'])/.3))*(1-max([ss((t-r['t0'])/.3)*(1-ss((t-r['t1'])/.3)) for r in TL['REL'] if 'BLACK' in r['s']]+[0]))
    if a<=.01: return
    D=cuotas(t); C_=[c for c in D if c in('US','CN') or any(b['b']==c and b['t']+1<t for b in TL['BUY'])]; C_=sorted(C_,key=lambda c:-D[c])[:3]; k=bisect.bisect_right(CORTE,t); u=t-(CORTE[k-1] if k else -9); x,y,w=30*Z,30*Z,372*Z; cx.push_group(); caja(cx,x,y,w,226*Z,22); tinta(cx,'WORLD OWNED',x+24*Z,y+42*Z,29*Z,(1,.84,.32),tr=1.*Z); mx=max(D[C_[0]],1)
    for i,c in enumerate(C_): Y=y+(84+54*i)*Z; bandera(cx,c,x+44*Z,Y,20*Z); rr(cx,x+78*Z,Y-12*Z,max(26*Z,D[c]/mx*170*Z),24*Z,9*Z); cx.set_source(lg(x+78*Z,0,x+250*Z,0,(0,.25,.62,1),(1,.45,.95,.60))) if i else cx.set_source(lg(x+78*Z,0,x+250*Z,0,(0,1,.62,.15),(1,1,.88,.35))); cx.fill(); tinta(cx,f'{D[c]:.0f}%' if D[c]>=1 else '<1%',x+268*Z,Y+13*Z,38*Z,(1,1,1))
    cx.pop_group_to_source(); cx.paint_with_alpha(a)
def titular(cx,t):
    for T,s in TL['HEAD']:
        u=t-T; d=3.1
        if not 0<u<d: continue
        z=eo(u/.28)*(1-ss((u-d+.25)/.25)); tam=min(52,860/ancho(s,1.)); w=(ancho(s,tam)+250)*Z; x=960*Z-w/2; y=(948+(1-z)*170)*Z; h=86*Z; rr(cx,x+5*Z,y+8*Z,w,h,14*Z); cx.set_source_rgba(0,0,.05,.4); cx.fill(); rr(cx,x,y,w,h,14*Z); cx.set_source_rgb(.98,.98,1); cx.fill(); cx.save(); rr(cx,x,y,w,h,14*Z); cx.clip(); cx.rectangle(x,y,200*Z,h); cx.set_source_rgb(.86,.10,.14); cx.fill(); cx.restore(); tinta(cx,'NEWS',x+100*Z,y+59*Z,47*Z,(1,1,1),1,0,True); tinta(cx,s,x+224*Z,y+61*Z,tam*Z,(.07,.08,.22))
def subasta(cx,t):
    for S in TL['SUB']:
        a=eo((t-S['t0'])/.25)*(1-ss((t-S['t1']-.5)/.25))
        if a<=.01: continue
        P=[p for p in S['p'] if p[0]<=t]; w,h=760*Z,176*Z; x,y=W/2-w/2,30*Z-(1-a)*220*Z; caja(cx,x,y,w,h,26); tinta(cx,'AUCTION: '+NOM[S['v']],x+34*Z,y+56*Z,40*Z,(1,.84,.32)); r=cl(1-(t-S['t0'])/(S['t1']-S['t0'])); R=58*Z; X,Y=x+w-88*Z,y+h/2; cx.arc(X,Y,R,0,7); cx.set_source_rgba(1,1,1,.14); cx.set_line_width(13*Z); cx.stroke(); cx.arc(X,Y,R,-math.pi/2,-math.pi/2+2*math.pi*r); cx.set_source_rgb(*((1,.30,.25) if r<.35 else (.45,.95,.5))); cx.set_line_width(13*Z); cx.stroke(); n=str(max(0,math.ceil(r*10-.001))); tinta(cx,n,X,Y+22*Z,62*Z*(1+.12*max(0,1-((r*10)%1 if r<1 else 1)*3)),(1,1,1),1,0,True)
        if P: p=P[-1]; u=t-p[0]; k=1+.35*math.exp(-u*7); bandera(cx,p[1],x+72*Z,y+116*Z,38*Z*k); tinta(cx,fm(p[2]),x+130*Z,y+142*Z,80*Z*k,(.45,.95,.5))
        else: tinta(cx,'NO BIDS YET',x+36*Z,y+136*Z,58*Z,(.8,.86,1))
def reloj(F,t):
    for r in TL['REL']:
        u=t-r['t0']; d=r['t1']-r['t0']
        if not 0<u<d+.4: continue
        if 'BLACK' in r['s']:
            texto(F,u,r['s'],W/2/Z,78,92,'rojo',d); n=max(0,math.ceil((d-u)/d*20)); texto(F,u,f'0:{n:02d}',W/2/Z,184,88 if n>5 else 100,'blanco' if n>5 else 'rojo',d)
        else: texto(F,u,r['s'],W/2/Z,190,190,'rojo',max(2.6,d),-.03)
def en_carro(t): return ('US','MX') if any(a<=t<b for a,b,_ in TL['CART']) else ()
def carro(cx,t,hb):
    """el carro de la compra cruza el mapa: uno empuja y el otro va dentro"""
    for a,b,k in TL['CART']:
        if not a<=t<b: continue
        u=t-a; d=b-a; emp,den=('US','MX') if k=='carro' else ('MX','US'); tr=d-1.0  # tr: se rompe la rueda
        x=(-420+1000*eo(u/.7)+ (520/(d-1.2))*max(0,min(u,d-.55)-.5))*Z+2100*Z*cl((u-d+.55)/.55)**2; roto=cl((u-tr)/.16); R=150*Z; bot=5*Z*abs(math.sin(u*17)); y=690*Z-bot; inc=.035*math.sin(u*13)+.13*roto*(1-.0*u)
        def B(c): return boca_(*hb[c]) if c in hb else (0.,.5)
        def G_(c): return tuple(EX['susto' if c==den and k=='carro' else 'alucina']) if c not in hb else gesto(c,t)
        cx.save(); cx.scale(1,.16); cx.arc(x+20*Z,(925*Z)/.16,430*Z,0,7); cx.restore(); cx.set_source_rgba(0,0,.05,.42); cx.fill()
        be=B(emp); bd=B(den)
        cx.save(); cx.translate(x,y+190*Z); cx.rotate(inc); cx.translate(-x,-y-190*Z)
        bola_cara(cx,den,x+150*Z,y-95*Z-10*Z*abs(math.sin(u*8))*(.3+bd[0]),R*1.08,t,G_(den),bd[0],bd[1])
        # cesta de alambre
        P=[(x-80*Z,y-60*Z),(x+400*Z,y-30*Z),(x+345*Z,y+135*Z),(x-30*Z,y+135*Z)]
        for w_,co in((17*Z,(.07,.05,.10,1)),(9*Z,(.90,.93,.98,1))):
            cx.set_line_join(ca.LINE_JOIN_ROUND); cx.set_line_cap(ca.LINE_CAP_ROUND)
            L_=[(P[0],P[1]),(P[1],P[2]),(P[2],P[3]),(P[3],P[0])]
            for q in(.33,.66): L_.append(((P[0][0]+(P[3][0]-P[0][0])*q,P[0][1]+(P[3][1]-P[0][1])*q),(P[1][0]+(P[2][0]-P[1][0])*q,P[1][1]+(P[2][1]-P[1][1])*q)))
            for q in(1/7,2/7,3/7,4/7,5/7,6/7): L_.append(((P[0][0]+(P[1][0]-P[0][0])*q,P[0][1]+(P[1][1]-P[0][1])*q),(P[3][0]+(P[2][0]-P[3][0])*q,P[3][1])))
            for n_,(p_,q_) in enumerate(L_): cx.move_to(*p_); cx.line_to(*q_); cx.set_line_width(w_ if n_<4 else w_*.62); cx.set_source_rgba(*co); cx.stroke()
            for p_,q_ in(((x-80*Z,y-60*Z),(x-150*Z,y-92*Z)),((x-30*Z,y+135*Z),(x-52*Z,y+190*Z)),((x-52*Z,y+190*Z),(x+345*Z,y+190*Z)),((x+320*Z,y+135*Z),(x+345*Z,y+190*Z))): cx.move_to(*p_); cx.line_to(*q_); cx.set_line_width(w_*1.1); cx.set_source_rgba(*co); cx.stroke()
        for w_,co in((34*Z,(.07,.05,.10,1)),(23*Z,(.90,.14,.16,1))): cx.move_to(x-128*Z,y-86*Z); cx.line_to(x-182*Z,y-98*Z); cx.set_line_width(w_); cx.set_source_rgba(*co); cx.stroke()
        def rueda(X,Y,f):
            cx.arc(X,Y,31*Z,0,7); cx.set_source_rgb(.07,.05,.10); cx.fill(); cx.arc(X,Y,17*Z,0,7); cx.set_source_rgb(.75,.79,.86); cx.fill()
            for q in range(3): cx.move_to(X,Y); cx.line_to(X+17*Z*math.cos(f+q*2.09),Y+17*Z*math.sin(f+q*2.09)); cx.set_line_width(4*Z); cx.set_source_rgb(.2,.2,.28); cx.stroke()
        rueda(x-20*Z,y+216*Z,x/(31*Z)); 
        if roto<=0: rueda(x+325*Z,y+216*Z+6*Z*math.sin(u*31),x/(31*Z))
        bola_cara(cx,emp,x-290*Z,y-10*Z-12*Z*abs(math.sin(u*9)),R*1.12,t,G_(emp),be[0],be[1]); cx.restore()
        if roto>0: v=u-tr; X=x*0+(970+520*v)*Z; Y=906*Z-190*Z*abs(math.sin(min(v*4.2,math.pi)))*(1 if v<.75 else .3); rueda(X,Y,v*16)
def cuadro(t):
    q=cam_t(t); sh=0; HA=hablan(t); hb={l['c']:(l,u) for l,u in HA}; cs=reparto(t)[1]
    for a in TL['BUY']: x=t-a['t']-1.0; sh+=8*(1-x/.28)**2 if 0<x<.28 and not X_['resto']<t<X_['resto']+3 else 0
    for x0,n in((X_['todo']+.05,18),*[(r['t0'],16) for r in TL['REL'] if 'x2' in r['s']],*[(s[0],12) for s in TL['SELLO']]): x=t-x0; sh+=n*(1-x/.6)**2 if 0<x<.6 else 0
    cam=Cam(q[0],q[1],math.exp(q[2]),q[3],q[4],sh*math.sin(t*83),sh*math.cos(t*71)); al=cam.al; k=cl((math.log(al)-math.log(.004))/(math.log(.4)-math.log(.004))); E.ex=(1.6+6*k*k)*(1-ss((al-.5)/.42))/6371000; E.ex=0 if E.ex*6371000<.05 else E.ex; E.hm=4900.; E.sol=sol_t(q); E.rot=t*.0006; E.noche=0
    F=espacio(cam,t); globo(F,cam,.25*ss((al-.5)/.7)); PZ=[]; lim_h=(1/cam.d)-.15
    for p in TODOS:
        if p in PIN: continue
        rp_=rad_(p)
        if float(PV3[p]@cam.P)/cam.d<lim_h-rad(rp_) or rad(rp_)*cam.px<3*Z: continue
        v=luz(p,t); enc=p in cs or p in hb or v>.9 and rad(rp_)*cam.px>30*Z; s=dict(h=al*(.0035+.0055*min(1,v*1.6 if enc else 0)),onda=9.,esc=1.,alfa=1.,u=9.)
        if enc and al<2: s['canto']=1
        else: s['grosor']=al*.0035
        if p=='US': s['sin']=50.5
        if p=='NO': s['sin']=72.5
        if p in hb: b=boca_(*hb[p]); s['h']+=al*(.010+.012*b[0]); s['esc']*=1+.012*b[0]; s['halo']=(120,225,255,.45)
        for a in BUYV.get(p,()):
            x=t-a[0]-1.0
            if a[1]-a[0]>1.3 and 0<x<1 and p in cs: s['halo']=(90,215,255,.9*math.exp(-x*2.2)); s['h']+=al*.03*math.exp(-x*3.5)*abs(math.sin(x*9)); s['esc']*=1+.05*math.exp(-x*5)
        d,w=due(p,t); PZ.append((p,s,d,w,int(round(cl(v)*4)),enc))
    PZ.sort(key=lambda a:(a[5],-rad_(a[0]))); LIT.clear(); MODO.clear()
    for p,s,d,w,n,enc in PZ:
        if enc and al<2: som_pais(cam,p,s,.5)
    echa_sombra(F,3.)
    for p,s,d,w,n,enc in PZ:
        MODO[p]=d if d!=p else None; LIT[p]=n; pais(F,cam,p,s)
        if w: MODO[p]=w[0]; LIT[p]=4; s2=dict(s); s2.pop('halo',0); s2.pop('canto',0); s2.update(grosor=0.,ori=tuple(w[1]),onda=w[2],luz=(120,225,255) if w[0]==p else (150,225,255)); pais(F,cam,p,s2)
    MODO.clear(); LIT.clear(); S,cx=lienzo(); S2,c2=lienzo(); vis={}; ST_={p:s for p,s,*_ in PZ}
    quien=[p for p in dict.fromkeys(list(cs)+[c for c in CINT if tramo(CINT[c],t,.25,.25)>0]+[c for c in hb if c!='N']) if p in ST_]
    if t>X_['resto']: quien=[p for p in quien if p in hb or p in cs]
    quien.sort(key=lambda p:rad_(p))
    enc_=en_carro(t)
    quien=[p for p in quien if p not in enc_]
    for p in quien[::-1]:
        s=ST_[p]; a=max(tramo(CINT.get(p,()),t,.22,.2),tramo(HAB.get(p,()),t,.12,.2)); ha=p in hb; b=boca_(*hb[p]) if ha else (0,.5); ex=gesto(p,t,'feliz'); st={k_:s[k_] for k_ in('h','esc') if k_ in s}; rp=cl(rad(RAD.get(p,rad_(p)))*CAR.get(p,.40)*cam.px,30*Z,190*Z); st['rpx']=rp; pc=POSC.get(p,CEN[p]); st['pcara']=pc; mi=mira(p,t); P_,vv=cam.p1(v3(*pc))
        o=[c for c in hb if c not in('N',p) and c in CEN]
        if o and not ha: bq=cam.p1(v3(*POSC.get(o[0],CEN[o[0]])))[0]; d_=np.array(bq)-np.array(P_); d_=d_/(np.linalg.norm(d_)+1e-6); mi=(float(d_[0])*.9,float(d_[1])*.6)
        if not vv or a<.03: continue
        if 50*Z<P_[0]<W-50*Z and 50*Z<P_[1]<H-50*Z: vis[p]=(P_[0],P_[1],rp)
        cara(cx,cam,p,ex,mi,b[0],b[1],parp(p,t),st,a,1+.03*math.sin(t*2.2+ord(p[0]))+.12*b[0],1.,0.,(b[0]*.6,b[0]*.6))
    for p in PIN:
        a=max(tramo(CINT.get(p,()),t,.25,.15),tramo(HAB.get(p,()),t,.2,.15)); P_,vv=cam.p1(v3(*CEN[p]))
        if a<.03 or not vv or not(60*Z<P_[0]<W-60*Z and 120*Z<P_[1]<H+60*Z) or al>1.5: continue
        b=boca_(*hb[p]) if p in hb else (0,.5); R=(112 if p!='VA' else 92)*Z*back(a)*(1+.05*b[0]); X0=P_[0]-(225*Z if p=='VA' else 0); Y=P_[1]-(R+40*Z if p!='VA' else 20*Z)-10*Z*abs(math.sin(t*8))*(b[0]>.1)
        if R<4: continue
        Y1=Y+(R*.9 if p!='VA' else 0); linea(c2,[(P_[0],P_[1]),(X0,Y1)],8*Z,(.08,.05,.1,1)); linea(c2,[(P_[0],P_[1]),(X0,Y1)],4*Z,(1,1,1,1)); d,w=due(p,t); bola2(c2,p,d,w,X0,Y,R,t,gesto(p,t,'feliz'),*b); vis[p]=(X0,Y,R)
    mezcla(F,S); F[:]=cv2.add(F,cv2.convertScaleAbs(rayos(t),alpha=.35+.5*ss((al-.6)/.8))) if al>.25 else F; brillo_(F)
    # etiquetas de precio al explicar las reglas
    ue=t-X_['eti']
    if 0<ue<7.4:
        for i,(c,v) in enumerate(sorted(TL['BUD'].items(),key=lambda a:-a[1])[:34]):
            P_,vv=cam.p1(v3(*POSC.get(c,CEN[c]))); u=ue-.25-.045*i
            if not vv or u<0 or c in PIN or c=='CH': continue
            z=back(u/.3)*(1-ss((ue-7.0)/.3)); s=fm(v); tm=(46 if v>10 else 36 if v>1.5 else 27)*Z*max(z,.01); w=ancho(s,tm)+tm*.7; rr(c2,P_[0]-w/2,P_[1]-tm*.75,w,tm*1.4,tm*.4); c2.set_source_rgba(.04,.30,.14,.93); c2.fill_preserve(); c2.set_source_rgb(.55,1,.6); c2.set_line_width(2.6*Z); c2.stroke(); tinta(c2,s,P_[0]-w/2+tm*.35,P_[1]+tm*.30,tm,(1,1,1))
    # nombre, icono y esquina
    n_=0; t0c=reparto(t)[0]
    for c,(l,u) in hb.items():
        if c=='N' or c in enc_: continue
        ic=ICO.get(l['id']); prim=not any(k['c']==c and t0c-.3<=k['t']<l['t'] for k in I)
        if c not in vis: esquina(c2,l,u,t) if n_==0 else None; n_+=1; px,py,R=250*Z,770*Z,165*Z
        else:
            px,py,R=vis[c]
            if prim: z=back(u/.2)*(1-ss((u-max(1.1,l['d']-.1))/.15)); s=NOM.get(c,c); tm=34*Z*max(z,.01); w=ancho(s,tm)+34*Z; Y=min(py+R*1.35+14*Z,H-150*Z) if c not in PIN else py-R-52*Z; tapa=any(a['v'] in cs+(c,) and a['t']+.8<l['t']+l['d'] and a['t']+2.5>l['t'] for a in TL['BUY']) or any(k!=c and abs(v_[0]-px)<w/2+v_[2]*1.1 and -v_[2]*1.1-48*Z<v_[1]-Y<v_[2]*1.1+48*Z for k,v_ in vis.items()); Y=max(8*Z,py-R*1.35-62*Z) if tapa and c not in PIN else Y; rr(c2,px-w/2,Y,w,48*Z*max(z,.01),15*Z); c2.set_source_rgba(.05,.08,.22,.92*cl(z)); c2.fill_preserve(); c2.set_source_rgba(1,.80,.26,cl(z)); c2.set_line_width(2.6*Z); c2.stroke(); tinta(c2,s,px-w/2+17*Z,Y+36*Z,tm,(1,1,1),cl(z))
        if ic and u>.18: v=u-.18; z=back(v/.25)*(1-ss((u-l['d']+.1)/.12)); IX=px+(R*1.05+70*Z)*(1 if px<W-330*Z else -1); IY=max(300*Z if IX>W-470*Z or IX<430*Z else 110*Z,py-R*.75-24*Z)-9*Z*abs(math.sin(v*6)); pinta_ico(c2,ic,IX,IY,132*max(z,.02),cl(z*2),.10*math.sin(v*5)) if z>.03 else None
    # rebajas y sellos
    for T,c,s,*fi in TL['REB']:
        fin=fi[0] if fi else min([b['t'] for b in TL['BUY'] if b['v']==c and b['t']>T]+[1e9]); u=t-T
        if u>0 and t<fin+.15:
            P_,vv=cam.p1(v3(*POSC.get(c,CEN[c]))); rp=rad(rad_(c))*cam.px
            if vv and -200*Z<P_[0]<W+200*Z:
                z=back(u/.3)*(1-ss((t-fin)/.15))*(1+.04*math.sin(t*6)); R=cl(rp*.42,72*Z,120*Z)*max(z,.02); x,y=P_[0]+cl(rp*.9,150*Z,330*Z)*(-1 if c=='AR' else 1),P_[1]-cl(rp*.55,80*Z,200*Z); x,y=cl(x,R,W-R),cl(y,300*Z if x>W-450*Z else R+20*Z,H-R); c2.save(); c2.translate(x,y); c2.rotate(-.14+.05*math.sin(t*4)); [c2.line_to(math.cos(i*math.pi/14)*R*(1.12 if i%2 else .94),math.sin(i*math.pi/14)*R*(1.12 if i%2 else .94)) for i in range(28)]; c2.close_path(); c2.set_source_rgb(.90,.10,.14); c2.fill_preserve(); c2.set_source_rgb(1,.9,.3); c2.set_line_width(5*Z); c2.stroke(); tinta(c2,'FOR SALE' if fi else 'SALE',0,-R*.22,R*(.30 if fi else .42),(1,.9,.3),1,0,True); tinta(c2,s,0,R*.42,R*(.50 if fi else .62),(1,1,1),1,0,True); c2.restore()
    for T,c,s in TL['SELLO']: P_,vv=cam.p1(v3(*CEN[c])); sello(c2,t-T,s,cl(P_[0]/Z,640,1280),cl(P_[1]/Z+60,300,820),110,(.84,.10,.13),-.10,2.4)
    if t<X_['resto']-.2:
        for a in TL['BUY']:
            u=t-a['t']-.95
            if not 0<u<1.45: continue
            P_,vv=cam.p1(v3(*POSC.get(a['v'],CEN[a['v']])))
            if not vv or not(0<P_[0]<W and 0<P_[1]<H): P_=(W/2,H*.6)
            va=vis.get(a['v'],(P_[0],P_[1],60*Z)); varios=len([b for b in TL['BUY'] if abs(b['t']-a['t'])<1.6])>1; sx_,sy_=dict(CA=(1500,430),BE=(1420,420)).get(a['v'],(cl(va[0]/Z,380,1500),cl((va[1]+va[2]*1.25)/Z+(104 if a['v'] in hb else 70),330,870))); sx_,sy_=(560,560) if a['v']=='LU' else (sx_,sy_); sello(c2,u,'SOLD! '+fm(a['p']),sx_,sy_,58 if varios else 80,(.10,.56,.26),-.05,1.4); chispas(c2,P_[0],P_[1],u/.8,28,5,((1,.86,.3),(1,1,1),(1,.7,.2)),380)
    # contador del dinero, monedas que vuelan
    gv,gT=gastado(t); ap=ss((t-TL['BUY'][0]['t']+.2)/.3)*(1-ss((t-X_['tch']-.1)/.4)); H0=[h for h in TL['HUD'] if h[0]<=t]; h0=H0[-1] if H0 else (0,[]); lis=h0[1]; hs=118 if len(lis)<3 else 92
    uc=eo((t-X_['cue'])/.7) if t>X_['cue'] else 0; cxw=(1880-190)*(1-uc)+960*uc; cyw=996*(1-uc)+215*uc
    if 0:
        k=(1+.10*math.exp(-(t-gT)*6))*(1+1.05*uc); s=fm(gv) if gv>.0004 else '$0'; c2.save(); c2.push_group(); c2.translate(cxw*Z,cyw*Z); c2.scale(k,k); caja(c2,-190*Z,-52*Z,380*Z,104*Z,24); pinta_ico(c2,'money-bag',-134*Z,-2*Z,84); tinta(c2,'SPENT TODAY',-80*Z,-18*Z,24*Z,(.82,.88,1),tr=1*Z); tinta(c2,s,-82*Z,36*Z,58*Z,(1,.85,.3)); c2.pop_group_to_source(); c2.paint_with_alpha(ap); c2.restore()
    for a in TL['BUY']:
        u=t-a['t']
        if 0<u<1.3 and lis and not X_['resto']-.2<t<X_['resto']+4:
            PV_,vv_=cam.p1(v3(*POSC.get(a['v'],CEN[a['v']]))); PV_=PV_ if vv_ and 0<PV_[0]<W and 0<PV_[1]<H else (W/2,H*.55)
            for i in range(11):
                v=(u-i*.045)/.72
                if not 0<v<1: continue
                w=s5(v); x=1690*Z*(1-w)+PV_[0]*w+90*Z*math.sin(math.pi*w)*math.sin(i*2.4); y=110*Z*(1-w)+PV_[1]*w-(120+50*(i%3))*Z*math.sin(math.pi*w); moneda(c2,x,y,(17+5*(i%3))*Z,t*13+i)
    for i,c in enumerate(lis): z=back((t-h0[0]-.06*i)/.25); saldo(c2,c,W-((400 if hs>100 else 330)+30)*Z,(30+i*(hs+12))*Z,t,z,hs) if z>.03 else None
    if len(lis)>=1:
        for c in lis:
            v,r=dinero(c,t)
            if 0 and r and 0<t-r[0]<1.5 and r[1]-r[2]>.0004 and len(lis)<3 and not X_['resto']<t: u=t-r[0]; s='-'+fd(r[1]-r[2]); al_=cl(u/.1)*(1-ss((u-1.1)/.4)); i=lis.index(c); tinta(c2,s,W-460*Z-ancho(s,56*Z),(110+i*130+16*u)*Z,56*Z,(1,.42,.36),al_,10*Z)
    carro(c2,t,hb); mezcla(F,S2); F=cv2.multiply(F,VIG,scale=1/255)
    ut=t-X_['todo']; pc=f'SWITZERLAND OWNS {round(100-AREA["CA"]-AREA["NZ"])}%'
    texto(F,ut-1.6,pc,W/2/Z,110,112,'oro',4.2)
    if t>X_['fin']: texto(F,t-X_['fin']-.2,'WHICH COUNTRY WOULD',W/2/Z,120,104,'blanco',99); texto(F,t-X_['fin']-.45,'YOU BUY FIRST?',W/2/Z,258,146,'oro',99,-.012)
    return F
def esquina(cx,l,u,t):
    c=l['c']; z=back(u/.22)*(1-ss((u-l['d']+.12)/.12))
    if z<=.03: return
    b=boca_(l,u); R=165*Z*z; X,Y=250*Z,770*Z+(1-z)*160*Z; bola_cara(cx,c,X,Y-8*Z*abs(math.sin(t*7))*b[0],R,t,tuple(EX[cara_de(l)]),b[0],b[1]); s=NOM.get(c,c); tam=40*Z; w=ancho(s,tam)+44*Z; rr(cx,X-w/2,956*Z,w,56*Z,18*Z); cx.set_source_rgba(.05,.08,.22,.92*z); cx.fill_preserve(); cx.set_source_rgba(1,.80,.26,z); cx.set_line_width(3*Z); cx.stroke(); traza(cx,s,X-w/2+22*Z,998*Z,tam); cx.set_source_rgba(1,1,1,z); cx.fill()
if __name__=='__main__':
    for a in sys.argv[1:]: cv2.imwrite(f'_t{float(a):07.2f}.jpg',cuadro(float(a)))
