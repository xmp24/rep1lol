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
import arte as _ar
_LID=[None]; _ar.tono=lambda c:np.array(_LID[0] if _LID[0] is not None else np.minimum(255,g.tono(c)*1.42),float)
# ---------- cada ronda
PRE=[]
for r in CH:
    v=r.get('varios'); r['P']=[(k,tuple(p),0.) for k,p in v.items()] if v else [(r['c'],tuple(r['donde']),float(r['g']))]
    r['P']=[(('IT' if c=='IT' else c),p,a) for c,p,a in r['P']]
    if r['c']=='ES': r['P']=[('ES',CEN['ES'],0.)]
    r['HL']=next((l for l in I if l['r']==CH.index(r) and l['a']=='halla'),None)
    n=len(r['P']); h=r['HL']
    r['RV']=[(h['t']+(.05 if n==1 else h['d']*(.02+.335*i))) for i in range(n)] if h and r['c']!='VA' else []
def centro(c): return CEN[c]
def giro_mat(c,p,a,e=1.):
    o=CEN[c] if c not in('US',) else CEN[c]; return rota(o,p,a)
CENTRO_G={}
# ---------- cámara
CK=[]
def pon_cam(t,lo,la,al,pi,he,du=1.1,dr=(0,0,-.02,0,3)):
    if CK and t-CK[-1][0]<.2: CK.pop()
    CK.append((t,lo,la,cl(al,.10,2.95),pi*(1-ss((al-.75)/.6)),he*(1-ss((al-1.2)/.6)),du,dr))
RAD=dict(VA=1.3,IT=6.5,CU=5.8,CL=19,UY=3.6,JP=8.5,PE=9,NO=9.5,FR=6,RU=34,IS=3.8,MG=8,PT=3.4,EG=6.5,GR=5,NZ=7,ES=6.2,IE=2.8,CH=2.2,KR=2.6,GH=3.6,KH=3,LK=2.4)
def al_de(c,z=1.): return cl(rad(RAD[c])*4.6*z,.17,1.32)
s=1
for r in CH:
    c=r['c']; s=-s; t0=r['t0']; n=len(r['P'])
    if c=='IT': pon_cam(-1,*[r['reg'][0]-3,r['reg'][1]],r['reg'][2],10,-3,.01,(1.,.1,-.012,0,.5))
    elif c[0]=='*': lo,la=(15,40) if c=='*1' else (40,12); pon_cam(t0-.3,lo,la,2.0,0,0,1.2,(3,0,-.02,0,0))
    elif c=='NZ': pon_cam(t0-.3,172.5,-42,al_de('NZ',1.15),14,4*s,1.25,(0,0,-.02,0,-1.*s))
    elif c=='ES': pon_cam(t0-.3,30,30,2.2,0,0,1.3,(-3,0,-.01,0,0))
    elif c=='RU': pon_cam(t0-.3,96,58,1.7,0,0,1.2,(0,0,-.02,0,0)); pon_cam(r['sal']+.35,18,5,2.0,0,0,1.3,(1.5,0,-.012,0,0))
    else: q=CEN[c]; pon_cam(t0-.3,q[0],q[1]-RAD[c]*.06+(1.1 if c=='VA' else 0),al_de(c,1.12),16,5*s,1.25,(0,0,-.02,0,-1.2*s))
    if 'tb' in r and c!='IT':
        g_=r['reg']; T=r['tb']-.1; f=r['fb']; D_=f-T-1.2; am=cl(g_[2]*5.5,2,11); la0=g_[1]
        if c=='NZ': pon_cam(T,-40,12,2.3,0,0,1.6,(9,0,-.004,0,0))
        elif c=='ES': pon_cam(T,-30,28,2.35,0,0,1.5,(6.5,0,-.004,0,0))
        else: pon_cam(T,g_[0]-am*s,la0-am*.15,g_[2]*1.04,8,-3*s,1.5,(2*am*s/D_,.3*am/D_,-.008,0,6*s/D_))
    for i,T in enumerate(r['RV']):
        k,p,a=r['P'][i]
        if c=='NZ': continue
        if c=='RU': pon_cam(T-.05,24,14,1.35,0,0,.9,(0,0,-.012,0,0)); continue
        z={'IE':3.0,'KR':2.6,'CH':3.6,'LK':2.6,'GH':2.4,'KH':2.2}.get(k,1.6) if n>1 else 1.12; pon_cam(T-.12,p[0],p[1]-RAD[k]*.05,al_de(k,z),14,6*s,.85 if n==1 else .75,(0,0,-.022,0,1.2*s))
    if r['HL'] and n==1 and c not in('NZ','RU'):
        p=r['P'][0][1]; j=0
        for l in I:
            if l['r']!=CH.index(r) or l['t']<=r['HL']['t']: continue
            j+=1; b=l['c']; zz=(1.25,.95,1.32,1.02)[j%4]; lo,la=p
            pon_cam(l['t']-.08,lo,la-RAD[c]*.05,al_de(c,zz),14+4*(j%2),(-5 if j%2 else 6)*s,1.0,(0,0,(-.03 if zz>1.1 else .02),0,(1.5 if j%2 else -1.5)))
    if c=='VA': pon_cam(r['tr']-.1,8,30,2.6,0,0,1.6,(-5,0,.0,0,0)); 
CK.sort(key=lambda k:k[0]); CT=[k[0] for k in CK]
# ---------- sonidos
for r in CH:
    if 'sal' in r: suena('salta',r['sal']); 
    if r['c']=='RU': suena('golpe',r['sal']+1.1)
    if 'tk' in r and r['c']!='VA':
        for k in range(int(r['fb']-r['tk'])+1): x=r['fb']-k; suena('tac' if k<=3 and k else 'tic',x-0 if k else x,1)
    for T in r['RV']: suena('halla',T)
    if r['suma']: suena('punto',r['t1']-1.0)
# ---------- pinceles
def silueta(cx,c,x,y,tam,col=None,borde=(1,1,1),gr=4.,ang=0.):
    """país plano en 2D: bandera (col None) o color liso"""
    b=G[c]['b']; k=math.cos(rad(G[c]['c'][1])) if c!='NO' else .5; w0,h0=(b[2]-b[0])*k,(b[3]-b[1]); q=tam/max(w0,h0,1e-6); mx,my=(b[0]+b[2])/2,(b[1]+b[3])/2; cx.save(); cx.translate(x,y); cx.rotate(ang)
    def tr():
        cx.new_path()
        for R_,cc,r_,ll,ar in G[c]['L'][1 if G[c]['r']>.3 else 0]:
            X=R_[0]; lo=np.degrees(np.arctan2(X[:,1],X[:,0])); la=np.degrees(np.arcsin(np.clip(X[:,2],-1,1))); px=((lo-mx+180)%360-180)*k*q; py=-(la-my)*q
            if abs(px).max()>tam*.8 or abs(py).max()>tam*.8: continue
            cx.move_to(px[0],py[0]); [cx.line_to(a,b_) for a,b_ in zip(px[1:],py[1:])]; cx.close_path()
    cx.set_line_join(ca.LINE_JOIN_ROUND); tr(); cx.set_source_rgb(.05,.04,.10); cx.set_line_width(gr*2.6*Z); cx.stroke_preserve(); cx.set_source_rgb(*borde); cx.set_line_width(gr*1.3*Z); cx.stroke()
    tr()
    if col: cx.set_source_rgb(*col); cx.fill()
    else:
        cx.save(); cx.clip(); f=_fl(c,600); fh,fw=f.shape[:2]; im=ca.ImageSurface.create_for_data(bytearray(np.dstack([f,np.full((fh,fw),255,np.uint8)]).tobytes()),ca.FORMAT_ARGB32,fw,fh); m=max(w0*q/fw,h0*q/fh); cx.scale(m,m); cx.set_source_surface(im,-fw/2,-fh/2); cx.paint(); cx.restore()
    cx.restore()
def caja(cx,x,y,w,h,r=24,a=.94):
    for g_,k in((18,.10),(10,.14),(4,.18)): rr(cx,x-g_*.3*Z,y+6*Z-g_*.3*Z,w+g_*.6*Z,h+g_*.6*Z,(r+2)*Z); cx.set_source_rgba(0,.01,.06,k); cx.fill()
    rr(cx,x,y,w,h,r*Z); cx.set_source(lg(0,y,0,y+h,(0,.13,.19,.42,a),(1,.045,.07,.20,a))); cx.fill_preserve(); cx.set_source(lg(x,0,x+w,0,(0,1,.80,.26),(.5,1,1,1),(1,1,.80,.26))); cx.set_line_width(3.4*Z); cx.stroke()
def marcador_(cx,r,t):
    """ENCONTRADOS n/13 (y Nueva Zelanda asomando por detrás)"""
    n=r['n0']+(r['suma'] if r['RV'] and t>r['RV'][-1]+.55 else 0); e=r['e0']
    if r['ex'] or r['c'][0]=='*': e+=sum(t>T+.4 for T in r['RV'])
    w,h=372*Z,132*Z; x,y=W-w-36*Z,34*Z; a=back((t-1.2)/.3); 
    if r is CH[0]: a=back((t-r['RV'][0]-2.5)/.35) if t>r['RV'][0]+2.5 else 0
    if a<=.03: return
    ult=(r['RV'][-1]+.55) if r['RV'] and (r['suma']) else -9; pu=1+.16*math.exp(-max(0,t-ult)*5)*(t>ult); an=0; dy=0
    if r['c']=='NZ':
        T=r['RV'][0]; q=t-T; k=ss((t-r['tb']-.9)/.5); X,Y=x+w*.5,y+h*.5
        if q<0:
            m=6*math.sin(t*1.7)*Z; silueta(cx,'NZ',X-6*Z+m*.3,Y+58*Z*k,330*Z,(.36,.45,.27),(.75,.8,.7),2.5,.5)
            for w_ in (.42,.66,.86):
                T_=r['tk']+(r['fb']-r['tk'])*w_
                if T_<t<T_+.55: b_=math.sin((t-T_)/.55*math.pi); [ (cx.save(),cx.translate(X+(sx_*24-88)*Z,Y+94*Z),cx.scale(1,max(.05,b_)),cx.arc(0,0,15*Z,0,7),cx.set_source_rgb(1,1,1),cx.fill_preserve(),cx.set_source_rgb(.1,.05,.05),cx.set_line_width(3*Z),cx.stroke(),cx.arc(-3*Z,0,6*Z,0,7),cx.fill(),cx.restore()) for sx_ in(-1,1)]
        else:
            v=q; an=.55*(1-math.exp(-v*5)*math.cos(v*12)); dy=0
    cx.save(); cx.translate(x+w,y); cx.rotate(-an*.45); cx.scale(a,a); cx.translate(-w,0); caja(cx,0,0,w,h); traza(cx,'ENCONTRADOS',24*Z,40*Z,29*Z,tr=1*Z); cx.set_source_rgb(1,1,1); cx.fill(); cx.save(); cx.translate(110*Z,88*Z); cx.scale(pu,pu); traza(cx,f'{n}',-ancho(f'{n}',74*Z)/2,26*Z,74*Z); cx.set_source_rgb(1,.80,.26); cx.fill(); cx.restore(); traza(cx,'/13',160*Z,113*Z,50*Z); cx.set_source_rgba(1,1,1,.85); cx.fill()
    if e: s=f'+{e}'; rr(cx,262*Z,64*Z,88*Z,50*Z,16*Z); cx.set_source_rgb(1,.45,.15); cx.fill(); traza(cx,s,306*Z-ancho(s,36*Z)/2,102*Z,36*Z); cx.set_source_rgb(1,1,1); cx.fill()
    cx.restore()
def tarjeta(cx,r,t):
    """BUSCA A: silueta con bandera"""
    if 'tb' not in r: return
    A=r['tb']-.1 if r['c']!='IT' else 99; f=r['fb'] if r['c']!='VA' else r['tr']; u=t-A; z=back(u/.32)*(1-ss((t-f)/.15)) if u>0 else 0
    if z<=.03: return
    P=r['P']; n=len(P); w=(300 if n==1 else 560)*Z; h=296*Z; cx.save(); cx.translate(36*Z,34*Z); cx.scale(z,z); caja(cx,0,0,w,h); traza(cx,'BUSCA A',w/2-ancho('BUSCA A',30*Z,tr=1.5*Z)/2,42*Z,30*Z,tr=1.5*Z); cx.set_source_rgb(1,.80,.26); cx.fill()
    for i,(c,_,_) in enumerate(P):
        X=w*(i+.5)/n
        if c=='VA': bola_cara(cx,'VA',X,142*Z,66*Z,t,tuple(EX['listo']))
        else: silueta(cx,c,X,146*Z,(178 if n==1 else 146)*Z,None,(1,1,1),3.,.05*math.sin(t*2+i))
        s=NOM[c]; q=min(38,(w/Z/n-26)/ancho(s,1.)*1.)*Z; traza(cx,s,X-ancho(s,q)/2,276*Z,q); cx.set_source_rgb(1,1,1); cx.fill()
    cx.restore()
def reloj(cx,F,r,t):
    if 'tk' not in r: return
    a,b=r['tk'],r['fb']; 
    if not a-.3<t<b: return
    q=b-t; k=back((t-a+.3)/.3); X,Y=W/2,H-108*Z; R=72*Z*k; p=cl(q/(b-a)); hot=q<3.02; n=math.ceil(q); fr=n-q; R*=1+(.16 if hot else .05)*math.exp(-fr*7)
    cx.arc(X,Y+5*Z,R+13*Z,0,7); cx.set_source_rgba(0,0,.05,.35); cx.fill(); cx.arc(X,Y,R+8*Z,0,7); cx.set_source_rgb(.06,.09,.24); cx.fill(); cx.set_line_width(13*Z); cx.arc(X,Y,R-2*Z,0,7); cx.set_source_rgba(1,1,1,.16); cx.stroke(); cx.set_line_cap(ca.LINE_CAP_ROUND); cx.arc(X,Y,R-2*Z,-math.pi/2,-math.pi/2+2*math.pi*p); cx.set_source_rgb(*((1,.27,.22) if hot else (1,.80,.26))); cx.stroke(); s=str(max(1,n)); tm=74*Z*k*(1+(.25 if hot else .0)*math.exp(-fr*7)); traza(cx,s,X-ancho(s,tm)/2,Y+tm*.36,tm); cx.set_source_rgb(*((1,.45,.38) if hot else (1,1,1))); cx.fill()
# ---------- piezas
def ojos_t(r,i,t):
    """aperturas de ojos del escondido durante la búsqueda"""
    a,b=r['tk'],r['fb']; o=0
    for k,(w_,d) in enumerate(((.24,.30),(.46,.40),(.64,.45),(.79,.6),(.91,.7))):
        T=a+(b-a)*w_+i*.45
        if T<t<T+d: o=max(o,min(1,math.sin((t-T)/d*math.pi)*1.6))
    return o
def cuadro(t):
    r=cap_en(t); c=r['c']; q=cam_t(t); sh=0; X0=t-(r['sal']+1.1) if c=='RU' else -1; sh=36*(1-X0/.8)**2 if 0<X0<.8 else 0
    for T in r['RV']: x=t-T; sh+=10*(1-x/.35)**2 if 0<x<.35 and c!='NZ' else 0
    cam=Cam(q[0],q[1],math.exp(q[2]),q[3],q[4],sh*math.sin(t*83),sh*math.cos(t*71)); al=cam.al; k=cl((math.log(al)-math.log(.004))/(math.log(.4)-math.log(.004))); E.ex=(1.6+6*k*k)*(1-ss((al-.5)/.42))/6371000; E.ex=0 if E.ex*6371000<.05 else E.ex; E.hm=4900.; E.sol=sol_t(q); E.rot=t*.0006; E.noche=0
    F=espacio(cam,t); globo(F,cam,.30*ss((al-.5)/.7)); salta=[]; caras=[]; PZ=[]; l,uu=habla(t); HE=[k_ for k_,_,_ in r['P']]; ANT=CH[CH.index(r)-1] if r is not CH[0] else None
    # en casa: con bandera, se asusta y sale volando; queda el hueco
    if 'sal' in r and c!='VA':
        T=r['sal']; u=t-r['t0']+.2; v=t-T
        for i,(p,_,_) in enumerate(r['P']):
            vi=v-i*.16
            if vi<1.5:
                MODO[p]=('hueco',)
                if vi>.02: pais(F,cam,p,dict(h=.0004,onda=9.,esc=1.,alfa=.80*(1-ss((vi-1.0)/.5)),borde=1.2))
                MODO.pop(p,None); s_=dict(h=al*.010,onda=.001+rad(RAD[p]*2.4)*ss((u-i*.15)/.7)*1.2 if u-i*.15<.75 else 9.,ori=CEN[p],esc=1.,u=u-i*.15,halo=(120,225,255,.8*math.exp(-max(0,u-.4)*1.6)+.22))
                l_=l and l['c']==p; b_=boca_(l,uu) if l_ else (0,.5); s_['h']+=al*.012*b_[0]
                if -.35<vi<0: k_=ss((vi+.35)/.3); s_['esc']=1-.08*k_; s_['h']=al*.010*(1-k_)+.0005
                if vi>=0: w=cl(vi/.8); 
                if vi>=0: s_['h']=al*(.012+.30*w*w); s_['esc']=1+.10*w; s_['Rm']=rota(CEN[p],(CEN[p][0]+RAD[p]*3.2*w*w*(1 if i%2==0 else -1),cl(CEN[p][1]+RAD[p]*1.8*w*w,-80,80)),-220*w*w); s_['alfa']=1-ss((w-.72)/.28); s_['grosor']=.03*al; s_['alto']=1
                if s_.get('alfa',1)>.02 and u-i*.15>0: PZ.append((p,s_)); caras.append((p,s_,b_,'susto' if vi>-.4 else 'feliz'))
    # escondidos
    vis='tb' in r and t>r['tb']+.35 and c not in('NZ','VA')
    if c=='IT': vis=True
    if c=='RU': vis=t>r['sal']+.9
    if vis:
        for i,(p,o,a) in enumerate(r['P']):
            T=r['RV'][i]; v=t-T; land=(o if c not in('RU',) else None); fu={'EG':.92,'UY':.92,'FR':.9,'CH':.94,'GH':.92,'KH':.9,'IS':.9,'NO':.35}.get(p,0)
            Rm=rota(CEN[p],o,a) if c!='ES' else None; fin_=1-ss((t-r['t1']+.12)/.2)
            if c!='ES' and v<.6:
                MODO[p]=('t',land,fu); s0=dict(h=.00035 if c!='RU' else al*.004,onda=9.,esc=1.,borde=.9,alfa=1.)
                if Rm is not None: s0['Rm']=Rm
                if c=='RU': y=t-r['sal']; s0['h']=al*(.004+.5*max(0,1-(y-.9)/.2)) if y<1.1 else al*.012*mue(y-1.1,1.6,4.); s0['alfa']=ss((y-.9)/.12); s0['h']+=al*.01*abs(math.sin(t*3))*(0 if y>1.5 else 1)
                if c not in('RU',) and .70<(t-r.get('tk',0))/max(1,r['fb']-r.get('tk',0))<.74: s0['Rm']=rota(CEN[p],(o[0]+.10*math.sin(t*55),o[1]),a)
                pais(F,cam,p,s0); MODO.pop(p)
                oj=ojos_t(r,i,t) if c!='RU' else 1-.0*t
                if oj>.02 and v<0: caras.append((p,dict(h=s0['h'],Rm=s0.get('Rm'),u=9,tcara=.62 if c!='RU' else .8,esc=1.),(0,.5) if not(l and l['c']==p) else boca_(l,uu),('duda' if c!='RU' else 'miedo',oj)))
            if v>=0 and fin_>.01:
                s_=dict(h=al*(.010+.05*max(0,math.sin(cl(v/.45)*math.pi))),onda=.001+rad(RAD[p]*2.6)*ss(v/.45)*1.3 if v<.5 else 9.,ori=CEN[p],esc=1+.10*math.exp(-v*5)*math.cos(v*20),alfa=fin_,halo=(90,205,255,.9*math.exp(-v*1.3)+.25),u=v+.45,canto=1)
                if Rm is not None: s_['Rm']=Rm
                l_=l and l['c']==p; b_=boca_(l,uu) if l_ else (0,.5); s_['h']+=al*.012*b_[0]; s_['esc']*=1+.012*b_[0]; PZ.append((p,s_)); caras.append((p,s_,b_,'dormido' if c=='ES' and v<2.2 else 'sorpresa'))
    sin={p for p,_ in PZ}; fronteras(F,cam,.50,())
    for p,s_ in PZ: som_pais(cam,p,s_,.5*s_.get('alfa',1))
    if PZ: echa_sombra(F,3.)
    for p,s_ in PZ: pais(F,cam,p,s_)
    S,cx=lienzo(); S2,c2=lienzo()
    for p,s_,b_,e in caras:
        oj=1.; e0_=e
        if isinstance(e,tuple): e,oj=e
        if s_.get('u',9)<.40: continue
        ee=gesto(p,t,e) if 'halo' in s_ and not(e in('susto','dormido')) else tuple(EX[e]); w=mue(s_.get('u',9)-.40,2.6,6) if s_.get('u',9)<2 and oj==1. else 1.; st={k_:x for k_,x in s_.items() if x is not None and k_ in('h','Rm','esc','tcara')}; st['rpx']=cl(rad(RAD[p])*.42*cam.px,26*Z,165*Z)*(st.pop('tcara',1.)); st['pcara']=CEN[p] if p not in('NO','CL','IT','JP','NZ') else POSC.get(p,CEN[p])
        bl=max(parp(p,t),1-oj) if oj<1 else parp(p,t); _LID[0]=(70,105,112) if isinstance(e0_,tuple) else None; cara(cx,cam,p,ee,mira(p,t),b_[0],b_[1],bl,st,s_.get('alfa',1)*(cl(oj*3) if oj<1 else 1),1+.03*math.sin(t*2.2+ord(p[0]))+.10*b_[0],max(.02,w),0.,(b_[0]*.6,b_[0]*.6)); _LID[0]=None
    # Vaticano en casa: chincheta que se va
    if c=='VA' and t<r['sal']+1.0:
        u=t-r['t0']-.1; v=t-r['sal']; p_,_=cam.p1(v3(*CEN['VA'])); z=back(u/.35) if u>0 else 0; J=0
        if v>0: J=1500*Z*(v/.8)**2; 
        R=(104 if v<-.3 or v>0 else 98)*Z*z; Y=p_[1]-R-46*Z-J; b_=(0,.5)
        if R>3 and v<.9: (linea(c2,[(p_[0],p_[1]),(p_[0],Y+R)],6*Z,(1,1,1,1)) if v<0 else None); bola_cara(c2,'VA',p_[0]+(0 if v<0 else 500*Z*v),Y,R,t,tuple(EX['listo' if v<0 else 'alucina']))
    # el Vaticano, visto una sola vez: ronda de Islandia
    if c=='IS' and r['tk']+4.3<t<r['tk']+6.6:
        u=t-r['tk']-4.3; X=v3(-104,69.6); p_,vv=cam.p1(X); z=ss(u/.3)*(1-ss((u-1.95)/.3))
        if vv and z>.02: R=17*Z; cx.save(); cx.rectangle(p_[0]-60*Z,p_[1]-90*Z,120*Z,90*Z); cx.clip(); bola_cara(cx,'VA',p_[0],p_[1]+R-(R*2.0)*z,R,t,tuple(EX['listo'])); cx.restore()
    for T,(p,o,a) in zip(r['RV'],r['P']):
        v=t-T
        if c=='NZ' or not 0<v<1.5: continue
        P_,_=cam.p1(v3(*o)); onda3(cx,cam,v3(*o),v/.9,RAD[p]*2.4); chispas(c2,*P_,v/.7,46,5,((1,1,1),(1,.9,.5),(1,.75,.2)),520)
    if c=='RU' and 0<X0<1.6: P_,_=cam.p1(v3(20,4)); onda3(cx,cam,v3(20,4),X0/1.,70); polvo(cx,*P_,X0/1.2,80,3)
    if c=='ES' and r['RV'][0]+.3<t<r['RV'][0]+3.2:
        P_,_=cam.p1(v3(1,43))
        for j in range(3): u=(t*.7+j/3)%1; cx.save(); cx.translate(P_[0]+(60*u+20)*Z,P_[1]-190*Z*u); cx.rotate(.2*math.sin(t*2+j)); traza(cx,'Z',0,0,(34+46*u)*Z); cx.set_source_rgba(.05,.05,.2,1-u); cx.set_line_width(8*Z); cx.stroke_preserve(); cx.set_source_rgba(1,1,1,1-u); cx.fill(); cx.restore()
    mezcla(F,S); F[:]=cv2.add(F,cv2.convertScaleAbs(rayos(t),alpha=.35+.5*ss((al-.6)/.8))) if al>.25 else F; brillo_(F)
    if c[0]=='*' and t<r['sal']+.8:
        for i,(p,_,_) in enumerate(r['P']):
            u=t-r['t0']-.9-.32*i; v=t-r['sal']-.12*i; z=back(u/.3) if u>0 else 0
            if z<.05 or v>.6: continue
            X=W/2+(i-1)*430*Z; Y=600*Z-26*Z*abs(math.sin(t*5+i)); 
            if v>0: Y-=1300*Z*(v/.6)**2; X+=(i-1)*300*Z*v
            sz=330*Z*z; silueta(c2,p,X,Y,sz,None,(1,1,1),5,.06*math.sin(t*3+i)+(3*v*v if v>0 else 0)); ojos2d(c2,p,X,Y,sz*.24,t,tuple(EX['susto' if v>-.3 else ('feliz','listo','alucina')[i]]),(0,.5))
    marcador_(c2,r,t); tarjeta(c2,r,t); reloj(c2,F,r,t)
    if c=='NZ' and t>r['RV'][0]:
        v=t-r['RV'][0]; fin_=1-ss((t-r['t1']+.2)/.2); z=mue(v,1.9,5)*fin_; u=ss(v/.6); X=(W-222*Z)*(1-u)+W*.5*u; Y=170*Z*(1-u)+H*.50*u; sz=(330+330*u)*Z*z
        if sz>9: silueta(c2,'NZ',X,Y,sz,None,(1,1,1),5,.03*math.sin(t*3)); l_=l and l['c']=='NZ'; b_=boca_(l,uu) if l_ else (0,.5); ojos2d(c2,'NZ',X-sz*.13,Y+sz*.20,sz*.17,t,gesto('NZ',t,'feliz'),b_)
    invitado(c2,l,uu,t,HE if not('sal' in r and c=='VA') else [],cam)
    if ANT is None and t<.0: pass
    mezcla(F,S2); F=cv2.multiply(F,VIG,scale=1/255)
    # rótulos
    t0=r['t0']
    if c=='IT':
        texto(F,t+.35,'¿VES ALGO RARO?',W/2/Z,120,104,'blanco',r['RV'][0]+.3,0)
        f=next(l for l in I if l['id']=='r00_4'); u=t-f['t']; texto(F,u,'EL ESCONDITE',W/2/Z,190,170,'oro',f['d']+.35,-.02); texto(F,u-.35,'13 PAÍSES · 1 MAPA',W/2/Z,330,84,'blanco',f['d']-.05)
    elif t<r.get('sal',r.get('tb',0))+.1 and c not in('VA',) or c=='VA' and t<r['sal']:
        s_='¡RELÁMPAGO! ×3' if c[0]=='*' else ('¡SE CUELA '+NOM[c]+'!' if r['ex'] else f"{r['n0']+1}. {NOM[c]}" if c!='VA' else '13. EL VATICANO'); texto(F,t-t0-.6,s_,W/2/Z,150,min(130,1250/ancho(s_,1.)),'oro' if not r['ex'] else 'blanco',r.get('sal',r.get('tb',0))-t0-.55,-.02)
    n=len(r['P'])
    for i,T in enumerate(r['RV']):
        p=r['P'][i][0]; d=1.7 if n==1 else min(1.7,(r['RV'][i+1]-T if i+1<n else 1.7)); s_='¡'+NOM[p]+'!'; texto(F,t-T-.05,s_,W/2/Z,150,min(140,960/ancho(s_,1.)),'oro',d,-.03)
    if c=='VA':
        u=t-r['tr']; texto(F,u,'12 / 13',W/2/Z,300,250,'oro',r['tc']-r['tr']-.05,-.03); texto(F,u-1.4,'GANA EL VATICANO',W/2/Z,480,96,'blanco',r['tc']-r['tr']-1.4)
        u=t-r['tc']; texto(F,u-.9,'HA SALIDO EN EL VÍDEO',W/2/Z,300,104,'blanco',None); texto(F,u-3.3,'¿EN QUÉ MINUTO?',W/2/Z,460,160,'oro',None,-.02)
    return F
POSC=dict(NO=(9.5,61.2),CL=(-71,-30),IT=(11.6,44),JP=(138.3,36.4),NZ=(171,-43.6))
def ojos2d(cx,c,x,y,R,t,ex,b):
    class Q_: pass
    Q_.P=v3(*G[c]['c'])*50; X=v3(*(POS.get(c) or G[c]['c'])); e=np.array([-X[1],X[0],0]); e/=np.linalg.norm(e); n=np.cross(X,e); Q_.pr=staticmethod(lambda Y:(np.stack([x+(np.asarray(Y)@e)*1000,y-(np.asarray(Y)@n)*1000],-1),None)); cara(cx,Q_,c,ex,mira(c,t),b[0],b[1],parp(c,t),dict(rpx=R),1.,1+.03*math.sin(t*2.3)+.08*b[0],1.,0.)
if __name__=='__main__':
    if sys.argv[1]=='f':
        import time; os.makedirs('/dev/shm/ste',exist_ok=True)
        for a in sys.argv[2:]: z=time.time(); cv2.imwrite(f'/dev/shm/ste/{float(a):07.2f}.jpg',cuadro(float(a)),[1,90]); print(a,round(time.time()-z,1),flush=True)
    elif sys.argv[1]=='ev': json.dump(dict(EV=EV,CK=[k[0] for k in CK],FIN=FIN),open('ev.json','w')); print({k:len(v) for k,v in EV.items()},len(CK))
    else:
        import subprocess; a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf',os.environ.get('CRF','19'),'-maxrate','4900k','-bufsize','9800k','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(cuadro(i/60).tobytes()); (i%30==0) and print(i,flush=True)
        p.stdin.close(); p.wait()
