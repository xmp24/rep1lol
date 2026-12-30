"""cap.py: línea de tiempo del documental (sobre plantilla_mapa/motor.py)"""
import sys,os
for p in('/home/claude/plantilla_mapa',os.path.join(os.path.dirname(os.path.abspath(__file__)),'plantilla')):
    if os.path.exists(p+'/motor.py'):sys.path.insert(0,p);break
from motor import *
from motor import _paises
W,H=2560,1440;FPS=60
T=0.;EV=[];SUB=[];CK=[];YK=[(0.,2026.99)];SFX=[];MUS=[];CAPI=[];GL=[];BW=[];TER=[];PARO=0.
AZ,AM,RO,VI,ORO,VE,GR='#2563ff','#ffab2e','#e5383b','#7a5cff','#f5c518','#1fae5a','#8b93a1'
def sfx(n,t,g=1.):SFX.append([round(t,3),n,g])
def ev(z,t0,d,f,**k):EV.append(dict(z=z,a=t0,b=t0+d,f=f,**k))
AUTO=[]
def auto(t0,d,mk,z='l'):
    """acontecimiento que dura hasta el siguiente movimiento grande de cámara (mínimo d)"""
    e=dict(z=z,a=t0,b=t0+d,f=None);e['f']=lambda c,v,t,u,e=e:mk(c,v,t,e['b']-e['a']);EV.append(e);AUTO.append(e)
# --- cámara: cam(lon,lat,ancho,tilt,rot,dur) empieza en T+dt
def cam(lo,la,w,ti=0,ro=0,d=2.,dt=0.,m=None):
    t=T+dt
    if CK:
        p=CK[-1];t=max(t,p[0]+.02);q=t-p[0];CK.append([t,p[1],p[2],p[3]*(1-min(.13,.010*q)),p[4],p[5]+min(1.4,q*.1)*(1 if len(CK)%4<2 else -1),'l'])
        if abs(math.log(w/p[3]))>.5 or math.hypot(lo-p[1],la-p[2])>w*.35:
            for e in AUTO:
                if e['a']<t-.2:e['b']=max(e['a']+1.,t+d*.45)
            AUTO[:]=[e for e in AUTO if e['a']>=t-.2]
        if abs(math.log(w/p[3]))>1.1 or math.hypot(lo-p[1],la-p[2])>max(w,p[3])*.6:sfx('whoosh',t+d*.15,.55)
    CK.append([t+(d if CK else 0),lo,la,w,ti,ro]+([m] if m else []))
def corte(lo,la,w,ti=0,ro=0):
    """corte directo de cámara"""
    if CK:p=CK[-1];CK.append([T-.001,p[1],p[2],p[3]*(1-min(.12,.010*(T-p[0]))),p[4],p[5],'l'])
    CK.append([T,lo,la,w,ti,ro])
def anio(y,d=0.,dt=0.):
    """el contador va a y en d segundos"""
    t=T+dt;y0=YK[-1][1];t=max(t,YK[-1][0]);YK.append((t,y0));YK.append((t+max(d,.01),y))
    if d>.6:
        n=int(min(16,abs(y-y0)));[sfx('tick',t+d*(i+1)/(n+1),.28) for i in range(n)]
def ter(a,d=.6,dt=0.):
    """intensidad de los colores de los estados 0..1"""
    t=T+dt;TER.append((t,TER[-1][1] if TER else 1.));TER.append((t+d,a))
def bw(s,b,d=.8,dt=0.,cal=0.):
    """filtro de suelo: saturación, brillo"""
    t=T+dt;p=BW[-1][1:] if BW else (1.,1.,0.);BW.append((t,*p));BW.append((t+d,s,b,cal))
def interp(K,t,d0):
    if not K or t<=K[0][0]:return K[0][1:] if K and False else d0
    for a,b in zip(K,K[1:]):
        if a[0]<=t<b[0]:
            f=ss((t-a[0])/max(1e-6,b[0]-a[0]));return tuple(lerp(x,y,f) for x,y in zip(a[1:],b[1:]))
    return K[-1][1:]
def an(t):
    for a,b in zip(YK,YK[1:]):
        if a[0]<=t<b[0]:
            f=(t-a[0])/max(1e-6,b[0]-a[0]);return lerp(a[1],b[1],eio(f) if b[0]-a[0]>1.2 else f)
    return YK[-1][1]
# --- frases
def P(s,d=None,x=0.,y=None,tam=None):
    """frase del guion como subtítulo; avanza T. *clave* en amarillo"""
    global T
    n=len(s.replace('*','').split());d=d or max(1.45,n/2.62+.38);L=[]
    q=s
    while len(q.replace('*',''))>58:
        m=len(q)//2;c=[i for i in range(12,len(q)-10) if q[i]==' ' and q[:i].count('*')%2==0]
        if not c:break
        nq=math.ceil(len(q)/54);ob=len(q)/nq
        i=min(c,key=lambda i:abs(i-ob)-(11 if q[i-1] in ',.;:?!' else 0));L.append(q[:i]);q=q[i+1:]
    L.append(q);N=sum(len(z) for z in L);t=T
    for z in L:
        e=d*len(z)/N;SUB.append((t,e,z,y,tam));t+=e
    T+=d+x;return d
def esp(d):
    global T;T+=d
def titulo(y,s,d=2.3,pre=.35,color=ORO):
    """tarjeta de parada: año gigante + título"""
    global T
    CAPI.append((T,f'{y}: {s}'));t0=T;limpia(T,.2)
    def f(c,v,t,u):
        k=env(t,0,d,.35,.35);k2=env(t-.18,0,d-.18,.35,.3);degr=pt('#030b16',.62*k);c.drawRect(skia.Rect.MakeXYWH(0,H*.34,W*eo(t/.4),H*.32),degr)
        c.drawRect(skia.Rect.MakeXYWH(0,H*.34,W*eo(t/.5),5),pt(color,k));c.drawRect(skia.Rect.MakeXYWH(W*(1-eo(t/.5)),H*.66-5,W,5),pt(color,k))
        texto(c,y,W/2-(1-eo(t/.45))*500,H*.515,'A',230,color,k,extr=9,extc='#5b4300');texto(c,s.upper(),W/2+(1-eo((t-.15)/.45))*500,H*.62,'M9',84,'#ffffff',k2)
    ev('s',T,d,f,hud=1);sfx('impacto',T+.05,.55);sfx('whoosh',T,.6);T+=d-pre
# --- acontecimientos (dt desde T actual)
def pin(lo,la,s,sub=None,ic=None,d=4.,dt=0.,color=ORO,dx=0,dy=-120,tam=44):
    t=T+dt;auto(t,d,lambda c,v,t,d:chincheta(c,v,lo,la,s,cl(t/.45),color,sub,dx,dy,tam,env(t,0,d,0,.3),ic));sfx('pop',t,.6)
def pu(lo,la,d=4.,dt=0.,color=ORO,r=70):auto(T+dt,d,lambda c,v,t,d:pulso(c,v,lo,la,t,color,r,3,env(t,0,d)))
def rot(lo,la,s,tam=2.,d=5.,dt=0.,color='#ffffff',ro=0,esp_=.12):auto(T+dt,d,lambda c,v,t,d:rotulo(c,v,lo,la,s,tam,color,env(t,0,d,0,.35),esp_,ro,f=cl(t/.7)))
def via(pts,ic='caravel',d=4.,dt=0.,color='#ffffff',tam=110,mira=1,queda=1.5,estela=None,bob=4,snd=None):
    L=ruta(pts,60) if len(pts)>2 else ruta(pts,40)
    ev('l',T+dt,d+queda,lambda c,v,t,u:vehiculo(c,v,L,eio(t/d),ic,tam,color,env(t,0,d+queda),estela or color,t,mira,bob))
    if snd:sfx(snd,T+dt,.5)
def lin(pts,d=2.,dt=0.,color=ORO,w=6,queda=3.,guion=None,curva=True):
    L=ruta(pts,60) if curva and len(pts)>2 else np.array(pts,float);ev('m',T+dt,d+queda,lambda c,v,t,u:frontera(c,v,L,eio(t/d),color,w,.7,env(t,0,d+queda),guion,t*14 if guion else 0))
def arc(a,b,d=1.2,dt=0.,color=ORO,w=5,queda=2.,alto=.2,ic=None,boom=0,tam=70,mira=1):
    def f(c,v,t,u):
        q=arco(v,a,b,alto);g=eio(t/d);al=env(t,0,d+queda);linea(c,q,g,color,w,.7,al,ini=max(0,(t-d)/queda) if queda else 0)
        if ic and g<1:
            z=en_ruta(q,g);r=en_ruta(q,min(1,g+.03))-z;imagen(c,icono(ic,'#ffffff'),z[0],z[1],tam,al,flip=(r[0]*mira<0),sombra=4)
        if boom:x,y=v.xy(*b);explosion(c,x,y,t-d,boom,int(abs(b[0]*10)))
    ev('l',T+dt,d+max(queda,1.3 if boom else 0),f)
    if boom:sfx('boom',T+dt+d,.6)
def flu(pts,d=4.,dt=0.,color=ORO,n=70,vel=.16,anc=.5,r=5,entra=1.5):
    L=ruta(pts,60) if len(pts)>2 else ruta(pts,40);se=int(abs(pts[0][0]*7+pts[-1][1]*3))%999;ev('l',T+dt,d,lambda c,v,t,u:particulas(c,v,L,t+3,n,vel,color,r,env(t,0,d,.2,.5),anc,se,t/entra))
def boom(lo,la,r=110,dt=0.,g=.8):
    s=int(abs(lo*100))%99;ev('l',T+dt,1.3,lambda c,v,t,u:explosion(c,*v.xy(lo,la),t,r,s));sfx('boom',T+dt,g)
def fue(lo,la,d=4.,dt=0.,r=42,hu=True):
    def f(c,v,t,u):
        x,y=v.xy(lo,la);a=env(t,0,d,.4,.6)
        if hu:humo(c,x,y-r,t,r*.9,6,'#2c2a2a',.6*a)
        fuego(c,x,y,t,r*a+.01,a)
    ev('l',T+dt,d,f);sfx('fuego',T+dt,.4)
def cuen(a,b,s,d=4.,dt=0.,sube=1.6,x=.5,y=.30,tam=190,color=ORO,pre='',suf='',mil=True,ic=None,dec=0):
    """contador grande con etiqueta debajo"""
    def f(c,v,t,u):
        al=env(t,0,d,.25,.3);n=lerp(a,b,eio(t/sube));z=f'{n:,.{dec}f}' if mil else f'{n:.{dec}f}';X,Y_=W*x,H*y;g=eb(t/.4)
        w=max(ancho(pre+z+suf,'A',tam),ancho(s,'M8',tam*.27));p=skia.Paint();c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(X-w/2-60,Y_-tam*1.08,w+120,tam*1.68),30,30),pt('#04101e',.66*al,blur=16))
        c.save();c.translate(X,Y_);c.scale(g,g);texto(c,pre+z+suf,0,0,'A',tam,color,al,extr=6,extc='#3b2c00');texto(c,s,0,tam*.38,'M8',tam*.25,'#ffffff',al);c.restore()
        if ic:imagen(c,icono(ic,'#ffffff'),X-w/2-60-tam*.45,Y_-tam*.35,tam*.8*g,al,sombra=6)
    ev('s',T+dt,d,f);sfx('pop',T+dt,.5);[sfx('tick',T+dt+sube*i/9,.25) for i in range(1,9)] if a!=b else 0
def gor(s,d=2.4,dt=0.,x=.5,y=.32,tam=170,color='#ffffff',rot_=0,snd='impacto'):
    """palabra enorme que cae como un sello"""
    def f(c,v,t,u):
        al=env(t,0,d,0,.25);g=1+2.2*(1-eo(t/.22));sh=(1-cl((t-.2)/.25))*9*math.sin(t*90) if t>.2 else 0
        c.save();c.translate(W*x+sh,H*y);c.rotate(rot_);c.scale(g,g);texto(c,s,0,0,'A',tam,color,al*cl(t/.14),extr=8,extc='#10203a',borde='#06111d',bw=tam*.1);c.restore()
    ev('s',T+dt,d,f);sfx(snd,T+dt+.12,.6)
def ico(n,d=3.,dt=0.,x=.5,y=.35,tam=260,color='#ffffff',rot_=0,mov=None,s=None):
    """icono grande en pantalla"""
    def f(c,v,t,u):
        al=env(t,0,d,.2,.3);g=eb(t/.4);xx,yy=(W*x,H*y) if not mov else (W*lerp(x,mov[0],eio(t/d)),H*lerp(y,mov[1],eio(t/d)))
        c.drawCircle(xx,yy,tam*.75*g,pt('#04101e',.5*al,blur=30));imagen(c,icono(n,color,512),xx,yy+math.sin(t*2.5)*8,tam*g,al,rot_+math.sin(t*1.8)*2.5,sombra=10)
        if s:texto(c,s,xx,yy+tam*.72,'M9',tam*.19,'#ffffff',al,borde='#06111d')
    ev('s',T+dt,d,f);sfx('pop',T+dt,.5)
def gente(n,k,d=4.,dt=0.,t1=1.2,dur=1.4,ic='person',x=.5,y=.28,cols=20,tam=62,c1='#ffffff',c2='#e5383b',cae=True,s=None):
    """n figuras; k cambian (caen o se tiñen) entre t1 y t1+dur"""
    o=np.random.default_rng(n*7+k).permutation(n);r=np.empty(n,int);r[o]=np.arange(n);fil=math.ceil(n/cols)
    def f(c,v,t,u):
        al=env(t,0,d,.25,.3);w=cols*tam;X=W*x-w/2+tam/2;Y_=H*y-fil*tam*.6
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(X-tam*1.1,Y_-tam*1.1,w+tam*1.2,fil*tam*1.18+tam*(1.9 if s else 1.1)),26,26),pt('#04101e',.68*al,blur=8))
        for i in range(n):
            g=eb(cl((t-i*.5/n)/.3));q=cl((t-t1-(r[i]/max(1,k))*dur)/.45) if r[i]<k else 0
            if g>0:imagen(c,icono(ic,mez(c1,c2,eo(q*2))),X+i%cols*tam,Y_+i//cols*tam*1.18+(q*q*tam*.35 if cae else 0),tam*.95*g,al*(1-.72*q if cae else 1),q*80 if cae else 0)
        if s:texto(c,s,W*x,Y_+fil*tam*1.18+tam*.25,'M9',46,'#ffffff',al,sombra=False)
    ev('s',T+dt,d,f);sfx('pop',T+dt,.5)
def cale(mes,dia,an_='',d=3.,dt=0.,x=.84,y=.40,w=330):ev('s',T+dt,d,lambda c,v,t,u:(c.save(),calendario(c,W*x,H*y+(1-env(t,0,d,.35,.3))*-60,w,cl(t/.4)*(1 if t<d-.3 else cl((d-t)/.3)),mes,dia,an_),c.restore()));sfx('pagina',T+dt,.6)
def tin(G,color,d=6.,dt=0.,a=.5,de=None,crece=1.2,glow=.8,borde='#ffffff',ab=.9):
    """tiñe un territorio extra; de=(lon,lat) desde donde se inunda"""
    ev('t',T+dt,d,lambda c,v,t,u:tenir(c,v,G,color,a*env(t,0,d,0 if de else .4,.5),glow*(.55+.45*math.sin(t*3)),ab*env(t,0,d,.3,.5),(de[0],de[1],eio(t/crece)) if de else None,borde))
def tenir(c,v,G,color,a,glow=0,ab=.9,crece=None,borde='#ffffff'):
    if isinstance(v,Globo):
        p=v.senda(G)
        if not p.isEmpty():c.drawPath(p,pt(color,.35*a/.5,bm=BM.kOverlay));c.drawPath(p,pt(color,a));c.drawPath(p,pt('#000000',.4*ab,w=4.5));c.drawPath(p,pt(borde,ab,w=2.2))
    else:relleno(c,v,G,color,a,glow=glow,ab=ab,crece=crece,borde=borde)
def luz(G,d=3.,dt=0.,a=.55):ev('f',T+dt,d,lambda c,v,t,u:foco(c,v,G,a*env(t,0,d,.4,.4)) if not isinstance(v,Globo) else None)
def ola(lo,la,r,d=3.,dt=0.,color='#ff4433',sube=1.,a=.25,w=6,fijo=True):ev('m',T+dt,d,lambda c,v,t,u:onda(c,v,lo,la,r*eo(t/sube),color,a*env(t,0,d),.9*env(t,0,d),w))
def mancha(lo,la,r,d=3.,dt=0.,color='#c4162b',sube=2.4,a=.5):
    def f(c,v,t,u):
        x,y=v.xy(lo,la);k=v.esc(lo,la)*r*eo(t/sube);al=a*env(t,0,d,.5,1.)
        for i in range(6):q=i*1.047+lo;c.drawOval(skia.Rect.MakeXYWH(x+math.cos(q)*k*.45-k*.55,y+math.sin(q)*k*.32-k*.42,k*1.1,k*.84),pt(color,al*.36,blur=max(1,k*.16)))
    ev('m',T+dt,d,f)
def nub(d,a=.4,dt=0.,vel=.25):ev('n',T+dt,d,lambda c,v,t,u:nubes(c,v,t,a*env(t,0,d,.8,.8),vel) if not isinstance(v,Globo) else None)
def osc(a,d,dt=0.,i=.6,o=.6,color='#030912'):ev('o',T+dt,d,lambda c,v,t,u:oscuro(c,W,H,a*env(t,0,d,i,o),color))
def fla(dt=0.,color='#ffffff',d=.4,a=.9):ev('s',T+dt,d,lambda c,v,t,u:destello(c,W,H,t,d,color,a))
def noc(d,a=1.,dt=0.,i=.8,o=.8,luces=1.,ap=None):
    """noche con luces; ap=(t0,t1): las luces se apagan entre esos segundos"""
    ev('N',T+dt,d,lambda c,v,t,u:noche(c,v,a*env(t,0,d,i,o),luces*(1-(ss((t-ap[0])/(ap[1]-ap[0])) if ap else 0))) if not isinstance(v,Globo) else None)
def pun(Pts,d=5.,dt=0.,color='#ffd98a',r=6,sube=1.5,sale=.5):ev('m',T+dt,d,lambda c,v,t,u:puntos(c,v,Pts,t/sube,color,r,env(t,0,d,0,sale),t))
def dis(a,b,s,d=3.,dt=0.):ev('l',T+dt,d,lambda c,v,t,u:distancia(c,v,a,b,s,t/.8*env(t,0,d,0,.3)));sfx('whoosh',T+dt,.4)
def mano(lo,la,rx,ry,d=2.6,dt=0.,color='#ffe14d'):
    def f(c,v,t,u):x,y=v.xy(lo,la);e=v.esc(lo,la);circulo_mano(c,x,y,rx*e,ry*e,t/.6,color,10,env(t,0,d,0,.3))
    ev('l',T+dt,d,f);sfx('lapiz',T+dt,.5)
def temb(d,a=14,dt=0.):ev('T',T+dt,d,lambda t,u:a*(1-u))
def limpia(t,cola=.06):
    for e in AUTO:
        if e['a']<t-.2:e['b']=max(e['a']+1.,t+cola)
    AUTO[:]=[e for e in AUTO if e['a']>=t-.2]
def globo(d,K,dt=0.,ent=.5):
    """planeta durante d s. K: [[t_rel,lon,lat,R],...]"""
    t0=T+dt;limpia(t0);GL.append((t0,t0+d,ent,K));sfx('whoosh',t0,.6)
def musica(n,dt=0.,g=1.,off=0.):MUS.append([round(T+dt,3),n,g,off])
# --- dibujo de un fotograma
def pista_estados(tmax):
    """intervalos en que cada entidad histórica está en pantalla"""
    import motor;motor.historia(18000101);R=[]
    for x in motor._h:
        if 'G' not in x:x['G']=Geo(x['g'],x['n'])
    ts=np.arange(0,tmax+.05,1/20);ys=np.array([an(t) for t in ts]);f=[]
    for y in ys:
        a=int(y);q=(y-a)*12;m=int(q);f.append(a*10000+(m+1)*100+int((q-m)*28)+1)
    f=np.array(f)
    for x in motor._h:
        if x['n']=='Deseret':continue
        on=(f>=x['a'])&(f<=x['b'])&(f<=19600101) | ((f>19600101)&(x['b']>=20000101))
        i=np.flatnonzero(np.diff(np.r_[0,on.astype(int),0]))
        for a,b in zip(i[::2],i[1::2]):R.append((ts[a],ts[min(b,len(ts)-1)],x))
    return R
_R=None;_M=None;IN={}
POB=[(1607,104),(1608.9,300),(1609.95,300),(1610,60),(1610.4,60),(1610.6,350),(1620,2302),(1630,4646),(1640,26634),(1650,50368),(1660,75058),(1670,111935),(1680,151507),(1690,210372),(1700,250888),(1710,331711),(1720,466185),(1730,629445),(1740,905563),(1750,1170760),(1760,1593625),(1770,2148076),(1780,2780369),(1790,3929214),(1800,5308483),(1810,7239881),(1820,9638453),(1830,12866020),(1840,17069453),(1850,23191876),(1860,31443321),(1870,38558371),(1880,50189209),(1890,62979766),(1900,76212168),(1910,92228496),(1920,106021537),(1930,123202624),(1940,132164569),(1950,151325798),(1960,179323175),(1970,203302031),(1980,226542199),(1990,248709873),(2000,281421906),(2010,308745538),(2020,331449281),(2025.5,341800000),(2027,341800000)]
def color_ent(x):return AZ if x['tipo'] in('State','District of Columbia') else '#1f9e8f' if x['n']=='Texas Republic' else GR if x['n']=='Vermont Republic' else AM
def hud(c,t):
    y=an(t);a=1.
    for e in EV:
        if e.get('hud') and e['a']<=t<e['b']:a=min(a,1-env(t,e['a'],e['b'],.3,.3))
    for q in OCU:
        if q[0]<=t<q[1]:a=min(a,1-env(t,q[0],q[1],0 if q[0]<.1 else .4,.4))
    if a<=0.01:return
    degrada(c,W,H,0,230,'#02080f',.62*a,True)
    s=f'{int(-y):,} BC' if y<0 else None
    if s:texto(c,s,64,172,'A',140,'#ffffff',a,'l',extr=5,extc='#0b1c30')
    else:
        r=max([0]+[1-abs(t-k[0])/.0001 for k in[]]);mv=abs(an(t+.02)-y)/.02;odometro(c,64,172,y if mv>2 else math.floor(y+1e-6),140,'#ffffff',a=a)
    n=sum(1 for p in _R if p[0]<=t<p[1] and p[2]['tipo']=='State') if y>=1783 or y>=1776.5 else 0
    if 1776.5<=y<1788.5:n=13
    if y>=1959.65:n=50
    X=W-64
    if y>=1607:
        p=np.interp(y,*zip(*POB));z=f'{p/1e6:.1f} M' if p>=1e6 else f'{int(round(p,-2 if p>5000 else 0)):,}'
        w=max(ancho(z,'A',104),ancho('POPULATION','M8',28));texto(c,z,X,124,'A',104,'#ffffff',a,'r',extr=4,extc='#0b1c30');texto(c,'POPULATION' if y>=1790 else 'COLONISTS (EST.)' if y<1776 else 'POPULATION (EST.)',X,170,'M8',28,ORO,a,'r')
    if y>=1776.5:
        g=0
        for p in _R:
            if p[2]['tipo']=='State' and 0<=t-p[0]<.5 and p[0]>0:g=max(g,1-(t-p[0])/.5)
        x0=X-430;texto(c,str(n),x0,124,'A',104*(1+.25*g),mez('#ffffff',ORO,g),a,'r',extr=4,extc='#0b1c30');texto(c,'STATES',x0,170,'M8',28,ORO,a,'r')
    f=cl(t/TOTAL);c.drawRect(skia.Rect.MakeXYWH(0,H-9,W,9),pt('#000000',.45));c.drawRect(skia.Rect.MakeXYWH(0,H-9,W*f,9),pt(ORO,.95))
    for q,_ in CAPI:c.drawRect(skia.Rect.MakeXYWH(W*q/TOTAL-1.5,H-9,3,9),pt('#04101e',.9))
OCU=[];TOTAL=1.
def sin_hud(d,dt=0.):OCU.append((T+dt,T+dt+d))
def cierra():
    global _R,_M,TOTAL
    TOTAL=T;_R=pista_estados(T);EV.sort(key=lambda e:(e['a']));_M=Mapa(W,H)
def dibuja(c,t,filtro_=None):
    A=[e for e in EV if e['a']<=t<e['b']];y=an(t);k=camara(CK,t);sh=sum(e['f'](t-e['a'],(t-e['a'])/(e['b']-e['a'])) for e in A if e['z']=='T');dx,dy=(sh*math.sin(t*71),sh*math.cos(t*83)) if sh else (0,0)
    k[0]+=math.sin(t*.23)*k[2]*.004;k[1]+=math.sin(t*.31+1)*k[2]*.002
    g=None;ga=0
    for a,b,en,K in GL:
        if a<=t<b:ga=env(t,a,b,en,en);q=interp([(a+z[0],*z[1:]) for z in K],t,tuple(K[0][1:]));g=Globo(W,H,*q,dx,dy)
    v=Vista(W,H,*k,dx,dy);vs=[v] if ga<.999 else []
    if g:vs.append(g)
    for i,v in enumerate(vs):
        capa=isinstance(v,Globo) and len(vs)>1
        if capa:c.saveLayerAlpha(None,int(ga*255))
        s,b,cal=interp(BW,t,(1.,1.,0.))
        if isinstance(v,Globo):v.fondo(c,t)
        else:_M.fondo(c,v,filtro(s,b,cal) if (s,b,cal)!=(1.,1.,0.) else None)
        ta=interp(TER,t,(1.,))[0]
        if y>=1776 and ta>0.01:
            ww=60 if isinstance(v,Globo) else v.w;al=(.10+.36*ss((ww-3)/14))*ta
            if isinstance(v,Globo):
                for p in _R:
                    if p[0]<=t<p[1]:tenir(c,v,p[2]['G'],color_ent(p[2]),al*1.1,0,.55*ta)
            else:
                for f in(0,1):
                    for p in _R:
                        if p[0]<=t<p[1] and (p[2]['tipo']=='State')==bool(f):
                            e=t-p[0];n=cl(1-e/1.1) if p[0]>.1 else 0;G=p[2]['G'];relleno(c,v,G,mez(color_ent(p[2]),'#ffffff',n*.6),al+n*.25*ta,glow=n*1.2,ab=(.75+n*.25)*ta,bw=2+n*3,crece=(*G.c,eo(e/.8)) if e<.8 and p[0]>.1 else None)
        for z in 'tfNomln' if not any(e['z']=='L' and env(t,e['a'],e['b'],.6,.6)>=.999 for e in A) else '':
            for e in A:
                if e['z']==z:
                    if z=='l' and isinstance(v,Globo) is False and capa:pass
                    e['f'](c,v,t-e['a'],(t-e['a'])/(e['b']-e['a']))
        if capa:c.restore()
    for e in A:
        if e['z']=='L':e['f'](c,vs[0],t-e['a'],(t-e['a'])/(e['b']-e['a']))
    vineta(c,W,H,.5);degrada(c,W,H,H*.74,H,'#02080f',.72)
    hud(c,t)
    for e in A:
        if e['z']=='s':e['f'](c,v,t-e['a'],(t-e['a'])/(e['b']-e['a']))
    for a,d,s,yy,tm in SUB:
        if a<=t<a+d:subtitulo(c,W,H,s,t-a,d,yy and yy*H,tm)
def velocidad(t):
    """desplazamiento de cámara en px por fotograma"""
    a,b=camara(CK,t-.5/FPS),camara(CK,t+.5/FPS);s=W/a[2];return (b[0]-a[0])*s,(Y(b[1])-Y(a[1]))*s
