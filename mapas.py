# planos de mapa de la balanza con el motor de «Doubled in Size»
from arte import *
import bisect
_v=open('v.py').read()
def saca(a,b):exec(_v[_v.index(a):_v.index(b)],globals())
saca('rng=np.random','NIEB=[');saca('def brillo_(F):','# ---------- subtítulos')
for a,b in(('def chispas(','def polvo('),('def polvo(','def confeti(')):saca(a,b)
TL=json.load(open('tlb.json'));LN={l['id']:l for l in TL['L']};ENV=TL['ENV'];A=lambda i:LN[i]['a'];B=lambda i:LN[i]['b'];WD=lambda i,k:LN[i]['w'][min(k,len(LN[i]['w'])-1)]
WIN=[tuple(w) for w in json.load(open('win.json'))];TODOS=[c for c in sorted(G,key=lambda c:-G[c]['r']) if len(c)==2 and c!='AQ']
def habla(c,t):e=ENV.get(c.lower(),{});f=int(round(t*60));g=lambda k:e.get(str(k),0);return (g(f)*2+g(f-1)+g(f+1))/4
def mira_(c,t):h=sum(map(ord,c));q=t*.8+h*.37;s=math.floor(q);r=lambda n,k:math.sin(n*12.9898+k*78.233+h)*43758.5453%1*2-1;f=eo((q-s)/.12);return .6*(r(s-1,1)*(1-f)+r(s,1)*f),.32*(r(s-1,2)*(1-f)+r(s,2)*f)
def parp(c,t):p=(t+sum(map(ord,c))*.37)%3.3;return math.sin(cl(p/.16)*math.pi) if p<.16 else 0
RE=['feliz','listo','meh','feliz','sorpresa','listo','alucina','duda']
# cámaras por plano: (t0, lon,lat,alt,pitch,heading, dur, deriva/s)
def pista(K,t):
    def base(k):d=max(0,t-k[0]);w=k[7];return np.array([k[1]+w[0]*d,k[2]+w[1]*d,math.log(k[3])+w[2]*d,k[4]+w[3]*d,k[5]+w[4]*d])
    i=max(0,bisect.bisect_right([k[0] for k in K],t)-1);r=base(K[0])
    for k in K[1:i+1]:
        b=base(k);u=s5((t-k[0])/k[6])
        if t>=k[0]+k[6]:r=b;continue
        r=r+(b-r)*u
    return r
def apaga(F,cam,quien,alfa=1.,sin=()):
    F1=F.copy()
    for c in TODOS:
        if c in sin or G[c]['r']<.12:continue
        X=v3(*G[c]['c'])
        if float(X@cam.P)/cam.d<(1/cam.d)-.12-rad(G[c]['r']):continue
        pais(F1,cam,c,dict(h=cam.al*.005,onda=9.,esc=1.,alfa=alfa))
    D_=(cv2.absdiff(F,F1).max(2)>0).astype(np.uint8);g_=cv2.convertScaleAbs(cv2.cvtColor(F1,cv2.COLOR_BGR2GRAY),alpha=.46,beta=16*(1-E.noche));K_=cv2.addWeighted(cv2.merge([cv2.convertScaleAbs(g_,alpha=1.16),g_,cv2.convertScaleAbs(g_,alpha=.95)]),.86,F1,.10,0);
    if E.noche>.3:K_=cv2.max(K_,cv2.convertScaleAbs(F1,alpha=.9))
    cv2.copyTo(K_,D_,F)
def carap(cx,cam,c,t,ex,s,mir=None):b=habla(c,t);cara(cx,cam,c,EX[ex] if isinstance(ex,str) else ex,mir or mira_(c,t),cl(b*1.05),.30+.65*(.5+.5*math.sin(t*9.3)),parp(c,t),s,s.get('alfa',1),1+.03*math.sin(t*2.2+ord(c[0]))+.1*b,1.,0.,(b*.6,b*.6))
def abre(K,t,noche=0.,nub=None,sh=0):
    q=pista(K,t);cam=Cam(q[0],q[1],math.exp(q[2]),q[3],q[4],sh*math.sin(t*83),sh*math.cos(t*71));al=cam.al;k=cl((math.log(al)-math.log(.004))/(math.log(.4)-math.log(.004)));E.ex=(1.6+6*k*k)*(1-ss((al-.5)/.42))/6371000;E.ex=0 if E.ex*6371000<.05 else E.ex;E.hm=4900.;E.rot=t*.0006;E.noche=noche
    E.sol=(v3(q[0]-38+(0 if noche<.02 else 0),q[1]*.4+16) if noche<.02 else -v3(q[0],q[1])).astype(np.float32)
    F=espacio(cam,t);globo(F,cam,(.42*ss((al-.5)/.7) if nub is None else nub)*(1-noche*.8));fronteras(F,cam,.5*(1-.6*noche));return F,cam,al
def cierra(F,S2,t,al):
    F[:]=cv2.add(F,cv2.convertScaleAbs(rayos(t),alpha=.35+.5*ss((al-.6)/.8))) if al>.25 else F;brillo_(F)
    if S2 is not None:mezcla(F,S2)
    return cv2.multiply(F,VIG,scale=1/255)
OR=(90,205,255)
def heroe(c,u,al,t,**k):
    s=dict(h=al*.030*mue(u-.1,2.4,4.2)*(1-.62*ss((u-1.5)/.6)),esc=1.,alfa=1.,u=u,onda=9. if u>.75 else .001+rad(G[c]['r']*2.6)*ss(u/.75)*1.2,mtn=0,halo=(120,225,255,.85*math.exp(-max(0,u-.4)*1.4)+.28));b=habla(c,t);s['h']+=al*.014*b;s['esc']+=.012*b;s.update(k);return s
# ------------------------------------------------ planos
def ola(t,a,b,fin=False):
    u0=t-a
    K=[(a-1,128,24,2.0,0,0,.01,(-21,-.6,-.12,0,0))] if not fin else [(a-1,-60,22,2.0,0,0,.01,(26,0,-.07,0,0))]
    F,cam,al=abre(K,t);O_=v3(20,30) if not fin else v3(-30,20);act=[]
    for i,c in enumerate(TODOS):
        X=v3(*G[c]['c'])
        if float(X@cam.P)/cam.d<(1/cam.d)-.12-rad(G[c]['r']):continue
        d=math.acos(cl(float(X@O_),-1,1));u=u0+.25-d*(.42 if not fin else .12)
        if u<=0:continue
        s=dict(h=al*(.008+.05*max(0,math.sin(min(u,.5)/.5*math.pi))+.012*abs(math.sin(t*4+i*.7))),onda=9.,alfa=ss(u/.18),esc=.3+.7*mue(u,2.2,6) if u<1.2 else 1.,u=u)
        if u<.7:s['halo']=(120,225,255,.8*(1-u/.7))
        act.append((c,s))
    act.sort(key=lambda z:(z[1]['h']>al*.03,-G[z[0]]['r']))
    for c,s in act:pais(F,cam,c,s)
    S,cx=lienzo()
    for c,s in act:
        if G[c]['r']*cam.px*.0175<24*Z or s['u']<.12:continue
        carap(cx,cam,c,t,RE[sum(map(ord,c))%len(RE)] if not fin else ('sorpresa','feliz','alucina','listo')[sum(map(ord,c))%4],{**s,'tcara':.95})
    mezcla(F,S);F=cierra(F,None,t,al)
    if fin:texto(F,u0-.12,'HOW MUCH DOES',W/2/Z,150,120,'blanco');texto(F,u0-.55,'YOUR COUNTRY WEIGH?',W/2/Z,300,150,'oro',None,-.02)
    else:texto(F,u0-.35,'EVERY COUNTRY',W/2/Z,130,130,'blanco',b-a-.4);texto(F,u0-.75,'ON EARTH',W/2/Z,270,150,'oro',b-a-.8,-.02)
    return F
def noche_ca(t,a,b):
    z=WD('c2',7);n=ss((t-a-.25)/.7);F,cam,al=abre([(a-1,-100,55,1.02,14,0,.01,(1.5,0,-.02,0,1)),(z-.1,-88,50.2,.52,30,6,1.6,(1.1,-.05,-.03,0,1.2))],t,n);apaga(F,cam,'CA',1.,('CA',));s=heroe('CA',9,al,t,h=al*.012,halo=OR+(.55+.2*math.sin(t*5),));pais(F,cam,'CA',s)
    S,cx=lienzo();fz=1-ss((t-z-.5)/.35);fz>.02 and carap(cx,cam,'CA',t,'triste' if t>z else 'duda',{**s,'pcara':(-106,61),'tcara':.8,'alfa':fz});mezcla(F,S);S2,c2=lienzo()
    if t>z+.5:
        u=t-z-.5
        for lo,la in((-79.4,43.7),(-73.6,45.5),(-123,49.2),(-114,51),(-97,49.9)):
            p,v=cam.p1(v3(lo,la)*1.01)
            if v:onda(c2,*p,(u*.8)%1.3,70,(1,.85,.35))
    F=cierra(F,S2,t,al);texto(F,t-a-.2,'CANADA AT NIGHT',W/2/Z,120,96,'hielo',z-a-.3);texto(F,t-WD('c2',9),'ALMOST EVERYONE',W/2/Z,120,104,'blanco',b-WD('c2',9)-.05);texto(F,t-WD('c2',9)-.25,'LIVES HERE',W/2/Z,240,130,'oro',b-WD('c2',9)-.3,-.02);return F
def gl(t,a,b):
    g=WD('c10',7);v=b-.42;F,cam,al=abre([(a-1,-34,66,1.05,0,0,.01,(-2,0,-.03,0,0)),(g-.2,-42,62,1.75,0,0,1.1,(1.5,.3,-.02,0,0))],t);apaga(F,cam,'GL',1.,('GL',));u=t-WD('c10',2);k=mue(t-g,1.7,4.5) if t>g else 0
    F_=F
    if u>0:
        e=1+1.55*k;s=heroe('GL',u,al,t);s['esc']=s['esc']*e;s['h']+=al*.05*k;s['canto']=1
        if t>v:q=(t-v)/.42;s['esc']*=1-.45*ss(q);s['h']+=al*.5*q*q;s['grosor']=.05*al
        som_pais(cam,'GL',s,.5);echa_sombra(F,3.);pais(F,cam,'GL',s);S,cx=lienzo();carap(cx,cam,'GL',t,'listo' if t<v else 'alucina',{**s,'tcara':1.5/e**.35},(0,.2));mezcla(F,S)
    F=cierra(F,None,t,al);texto(F,t-WD('c10',3),'THE KING OF',W/2/Z,850,92,'blanco',g-WD('c10',3)-.05);texto(F,t-WD('c10',5),'EVERY FLAT MAP',W/2/Z,965,124,'oro',g-WD('c10',5)-.05,-.02);texto(F,t-g,'GREENLAND',W/2/Z,945,170,'oro',b-g-.1);return F
def ru(t,a,b):
    z=WD('d1',2);F,cam,al=abre([(a-1,60,62,1.6,0,0,.01,(9,.6,-.05,0,0)),(z,98,70,1.28,0,-3,1.3,(1,0,-.05,0,1))],t);apaga(F,cam,'RU',1.,('RU',));u=t-z+.1
    if u>0:s=heroe('RU',u,al,t);s['h']+=al*.03*ss(u);som_pais(cam,'RU',s,.5);echa_sombra(F,3.);pais(F,cam,'RU',s);S,cx=lienzo();carap(cx,cam,'RU',t,'sueno' if t<z+1.1 else 'listo',s);mezcla(F,S)
    F=cierra(F,None,t,al);texto(F,t-WD('d1',5),'17 MILLION KM²',W/2/Z,140,130,'oro',b-WD('d1',5)-.05);return F
IDS=cv2.imread('ids.png',cv2.IMREAD_UNCHANGED);KID=json.load(open('ids.json'));KID=KID if isinstance(KID,list) else list(KID)
def enRU(lo,la):y=np.clip(((90-la)/180*2048).astype(int),0,2047);x=(((lo+180)%360)/360*4096).astype(int)%4096;return IDS[y,x]==KID.index('RU')+1
@functools.lru_cache(1)
def rejilla():
    st=3.6
    for _ in range(40):
        P=[];la=43.
        while la<80:
            h=st*.86/math.cos(rad(la));lo=np.arange(20+(len(P)%2)*h/2,190,h);ok=enRU(lo,np.full(len(lo),la));P+=[(x,la) for x in lo[ok]];la+=st*.93
        if len(P)>=115:break
        st*=.975
    r=np.random.RandomState(8);P=np.array(P);return P[r.permutation(len(P))][:115]
def x115(t,a,b):
    z=WD('d9',3);F,cam,al=abre([(a-1,92,24,.62,14,0,.01,(0,.6,-.02,0,1)),(a+.55,97,71,1.28,0,0,1.0,(.8,0,-.03,0,1))],t);apaga(F,cam,'RU',1.,('RU','BD'));s=heroe('RU',9,al,t,h=al*.010);pais(F,cam,'RU',s);S,cx=lienzo();carap(cx,cam,'RU',t,'sorpresa' if t>z+1 else 'duda',s,(0,.6));mezcla(F,S)
    p=rejilla();t0=a+1.15;t1=B('d9')+.35;o=G['BD']['c'];nb=0;sb=heroe('BD',9,al,t,h=al*.03,halo=OR+(.8,));L_=[]
    for i,(lo,la) in enumerate(p):
        u=t-t0-(t1-t0)*(i/len(p))**.8
        if u<=0:continue
        nb+=1;L_.append(dict(h=.006+.10*al*max(0,1-u/.28),esc=.93*(mue(u,2.2,6) if u<1.2 else 1),onda=9.,alfa=ss(u/.1),Rm=rota(o,(lo,la)),u=u,grosor=.01,borde=1.6))
    for s_ in sorted(L_,key=lambda q:q['h']):pais(F,cam,'BD',s_)
    pais(F,cam,'BD',sb);S,cx=lienzo();carap(cx,cam,'BD',t,'feliz',{**sb,'tcara':1.4});mezcla(F,S);F=cierra(F,None,t,al)
    if nb:pon(F,rot(f'×{nb}',230,'oro'),W/2,185*Z,entra(t-t0)*(1+.05*math.sin(t*22)*(t<t1)),1,-.03);texto(F,t-t0-.3,'BIGGER THAN BANGLADESH',W/2/Z,325,72,'blanco')
    return F
@functools.lru_cache(1)
def gentes():
    r=np.random.RandomState(12);P=np.zeros((0,3))
    while len(P)<6500:la=np.degrees(np.arcsin(r.uniform(math.sin(rad(41)),math.sin(rad(78)),20000)));lo=r.uniform(27,191,20000);k=enRU(lo,la);P=np.vstack([P,v3(lo[k],la[k])])
    return P[:6500],r.random(6500)
def denso(t,a,b):
    F,cam,al=abre([(a-1,86,71,1.34,0,0,.01,(1.6,0,-.018,0,.6)),(a+4.2,102,70,1.2,0,-4,1.6,(1,0,-.02,0,1))],t);apaga(F,cam,'RU',1.,('RU',));s=heroe('RU',9,al,t,h=al*.010);pais(F,cam,'RU',s);S,cx=lienzo();v=ss((t-a-.4)/(B('d14')-.6-a));carap(cx,cam,'RU',t,'duda' if v<.3 else 'sorpresa' if v<.7 else 'miedo',s);mezcla(F,S)
    P,r=gentes();n=int(len(P)*v);p,vi=cam.pr(P[:n]*(1.014+.006*np.abs(np.sin(t*5+r[:n]*9)))[:,None]) if n>1 else (np.zeros((0,2)),np.zeros(0,bool));C_=((60,214,255),(50,170,255),(150,235,255),(60,120,250));q=int(4.6*Z*16)
    for i in np.where(vi)[0]:c=(int(p[i,0]*16),int(p[i,1]*16));cv2.circle(F,c,int(q*1.45),(18,14,40),-1,cv2.LINE_AA,4);cv2.circle(F,c,q,C_[i%4],-1,cv2.LINE_AA,4)
    F=cierra(F,None,t,al);x=22.4*v;z=entra(t-a-.2)
    if t>a+.2:pon(F,rot(f'{x:.1f} BILLION',170,'oro'),W/2,140*Z,z);texto(F,t-a-.5,'PEOPLE, IF RUSSIA WAS PACKED LIKE BANGLADESH',W/2/Z,262,60,'blanco',b-a-.6);texto(F,t-WD('d14',15),'2.7 PLANETS',W/2/Z,960,120,'rojo',b-WD('d14',15)-.05,-.03)
    return F
def nilo(t,a,b):
    z=WD('e6',5);n=ss((t-a-.1)/.6);F,cam,al=abre([(a-1,29.5,26.4,.46,18,0,.01,(.3,0,-.02,0,1)),(a+1.6,31.2,28.6,.235,34,4,1.5,(.05,.05,-.05,0,2))],t,n);apaga(F,cam,'EG',1.,('EG',));s=heroe('EG',9,al,t,h=al*.012,halo=OR+(.6,));pais(F,cam,'EG',s);S,cx=lienzo();carap(cx,cam,'EG',t,'feliz',{**s,'tcara':.62,'pcara':(27.4,26.2)});mezcla(F,S);S2,c2=lienzo();p,v=cam.p1(v3(31.2,30.05)*1.004)
    if t>z:cartel(c2,*p,p[0]+470*Z,p[1]+150*Z,t-z,'THE NILE','almost everyone lives here','EG',b-z-.05)
    F=cierra(F,S2,t,al);texto(F,t-a-.2,'EGYPT AT NIGHT',W/2/Z,130,110,'hielo',z-a-.25);return F
FN=dict(ola=ola,noche_ca=noche_ca,gl=gl,ru=ru,x115=x115,denso=denso,nilo=nilo,fin=lambda t,a,b:ola(t,a,b,True))
def cuadro(t):
    for n,a,b in WIN:
        if a<=t<b+.02:return FN[n](t,a,b)
    raise SystemExit(f'fuera {t}')
if __name__=='__main__':
    import time
    if sys.argv[1]=='f':
        os.makedirs('fr',exist_ok=True)
        for a in sys.argv[2:]:z=time.time();cv2.imwrite(f'fr/a_{float(a):06.2f}.jpg',cuadro(float(a)),[1,93]);print(a,round(time.time()-z,1),flush=True)
    else:
        import subprocess;a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',o],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(cuadro(i/60).tobytes());(i%20==0) and print(i,flush=True)
        p.stdin.close();p.wait()
