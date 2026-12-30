from n6 import *
ZOOM[0]=1.10
U=J('tam'); B=U['B']; EV=U['ev']; q=random.Random(21)
G_={w:[t for t,a,_ in EV if a==w] for w in('ja','ng','br','id','za','mx')}
def golpe(L,t,al=1.):
    """baqueta: 0 tocando el parche, 1 arriba; baja justo a tiempo"""
    i,d=ult(L,t); nx=L[i+1]-t if i+1<len(L) else 9; dd=(L[i+1]-L[i]) if 0<=i and i+1<len(L) else 1
    amp=min(1,.45+dd*.9)*al; sub=1-math.exp(-d*11) if i>=0 else 1; baj=cl(nx/.075) if i+1<len(L) else 1
    return amp*min(sub,baj**.7)
cielo('#0c1c4a','#1f5a6a',.42)
# suelo de selva
n=70; v=[]; hg=lambda x,y:.10*math.sin(x*1.1)*math.cos(y*.9)+(1.6*ss((y-7)/12) if y>7 else 0)
for j in range(n):
    for i in range(n): x,y=-24+48*i/(n-1),-18+47*j/(n-1); v.append((x,y,hg(x,y)-.05))
malla(v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],mat('#2f6f3e',.95,bump=1.,esc=8,var=.25),None,True)
torno([(6.0,-.2),(5.9,.02),(5.6,.06),(.02,.07)],mat('#8a6a48',.9,bump=.7,esc=5,var=.15),None,0,.6,0,n=60)
for i in range(30): a=i*2*math.pi/30; esf(5.95*math.cos(a),.6+5.95*math.sin(a),.12,.30+.08*(i%3),mat('#7d8794',.8,bump=.6,esc=7,var=.12),None,(1.2,1,.75),14)
def hoja(L,an,p,m):
    P=[];F=[]
    for k in range(9): u=k/8; w=an*math.sin(math.pi*(u*.92+.06))**.8; z=.62*L*u-.75*L*u*u; y=L*u; P+=[(-w,y,z-.18*w),(0,y,z),(w,y,z-.18*w)]
    for k in range(8): a=k*3; F+=[(a,a+1,a+4,a+3),(a+1,a+2,a+5,a+4)]
    return malla(P,F,m,p,True)
HJ=[mat(c,.55,co=.25,var=.12,esc=3) for c in('#1f7a45','#2c9150','#176a4c','#3aa35a')]; VI=[]
def palmera(x,y,h,sd):
    r=random.Random(sd); lx=r.uniform(-.8,.8); g=vac(x,y,hg(x,y)); tubo([(0,0,0),(lx*.3,0,h*.35),(lx*.7,0,h*.7),(lx,0,h)],.16,mat('#6d5138',.9,bump=.8,esc=9),g); c=vac(lx,0,h,g)
    for k in range(11): e=vac(0,0,0,c); hoja(r.uniform(2.,2.7),.27,e,HJ[k%4]); e.rotation_euler=(r.uniform(-.1,.35),0,k*.571+r.uniform(-.2,.2))
    VI.append((c,r.uniform(0,6)))
for i,(x,y,h) in enumerate([(-6.8,5,6.5),(6.9,5.5,7.2),(-4.6,8.5,8.2),(4.9,9,7.6),(-9,8,8),(9.2,9,8.6),(-1.9,12,8.6),(2.4,12.5,9.4),(-7,-2.5,6.4),(7.3,-2.2,6.8),(-11,3,7),(11.4,3.5,7.4)]): palmera(x,y,h,i)
for i in range(46):
    a=q.uniform(0,6.28); R=q.uniform(6.8,10.5); x,y=R*math.cos(a),.6+R*math.sin(a)
    if y<-3.2 and abs(x)<5: continue
    g=vac(x,y,hg(x,y)); [setattr(hoja(q.uniform(.9,1.6),.30,vv:=vac(0,0,0,g),HJ[(i+k)%4]),'name','h') or setattr(vv,'rotation_euler',(q.uniform(.1,.6),0,k*.9+q.uniform(-.2,.2))) for k in range(7)]
LU=esf(-1.6,48,25,7.5,mat('#eaf4ff',.9,em=.75,bump=.6,esc=.4,var=.30),None,n=64)
[esf(q.uniform(-34,34),55,q.uniform(6,60),q.uniform(.06,.15),emi('#dff0ff',5),None,n=6) for _ in range(130)]
for i in range(9): x=-34+i*8.5; torno([(9,0),(5.5,5),(2.2,q.uniform(8,11)),(.1,12)],mat('#123b52',1),None,x,38,-2,n=26,on=lambda a,j:.08*math.sin(a*5+j))
# antorchas
AN=[];FM,fb_=emimat('#ff5206',1.05); FM2,fb2=emimat('#ffab1c',1.15); fb_.inputs['Base Color'].default_value=fb2.inputs['Base Color'].default_value=(0,0,0,1); fb_.inputs['Roughness'].default_value=fb2.inputs['Roughness'].default_value=1.
for x,y in((-4.9,2.2),(4.9,2.2),(-3.0,4.9),(3.0,4.9)): 
    tubo([(x,y,0),(x,y,2.4)],.07,mat('#5a3d26',.9,bump=.6),None); torno([(.10,2.3),(.24,2.5),(.27,2.72)],mat('#2b2320',.5,me=.6),None,x,y,0,n=16); f=torno([(.16,0),(.24,.18),(.17,.48),(.05,.80),(.01,.95)],FM,None,x,y,2.68,n=16); f2=torno([(.09,0),(.14,.14),(.08,.34),(.01,.52)],FM2,None,x,y-.12,2.70,n=12); AN.append((f,f2,punto(x,y-.3,3.2,150,(1,.62,.28),.25)))
wood=mat('#8a4b25',.45,co=.4,bump=.2,esc=7); rj=mat('#c22f36',.4,co=.5); par=mat('#f3e3c4',.6,bump=.1,esc=12); mo=mat('#e0b050',.28,me=.95); neg=mat('#1c1a20',.5)
def baq(p,L=.95,cab=.085,col=None):
    g=vac(0,0,0,p); tubo([(0,0,0),(0,L*.5,0),(0,L,0)],.030,mat('#d8a868',.5,co=.3),g); esf(0,L,0,cab,col or mat('#fff3dd',.7),g,n=16); return g
ESC=.80
# --- instrumentos: P=(x,y) del país, el tambor va delante
r=.66
def tam_ja(g):   # taiko grande vertical de frente en su soporte
    k=vac(0,0,.92,g); torno([(.60,-.55),(.78,-.25),(.82,0),(.78,.25),(.60,.55)],rj,k,n=48); 
    for s in(-1,1): torno([(.63,s*.55-.03),(.65,s*.55),(.02,s*.56)],par,k,n=48); [esf(.62*math.cos(a),.62*math.sin(a),s*.50,.035,mo,k,n=8) for a in [i*2*math.pi/20 for i in range(20)]]
    for s in(-1,1): caja(s*.74,0,-.52,.12,.9,.85,neg,k,.03)
    return k
def tam_ng(g):
    K=[]
    for s in(-1,1): k=vac(s*.40,0,0,g); torno([(.20,0),(.24,.1),(.36,.75),(.36,1.12)],(wood,mat('#2e8b57',.4,co=.5))[s>0],k,n=36); torno([(.365,1.10),(.375,1.14),(.34,1.18),(.02,1.185)],par,k,n=36); torno([(.385,1.02),(.385,1.08)],mo,k,n=36,tapa=False); K.append(k)
    return K
def tam_br(g): k=vac(0,0,0,g); torno([(.70,.12),(.72,.16),(.72,1.02),(.70,1.06)],mat('#f4f4f0',.25,co=.8),k,n=48); torno([(.74,.10),(.745,.22)],mat('#1f9d4d',.35,co=.6),k,n=48,tapa=False); torno([(.74,.98),(.745,1.10)],mat('#1f9d4d',.35,co=.6),k,n=48,tapa=False); torno([(.70,1.05),(.02,1.07)],par,k,n=48); [caja(.735*math.cos(a),.735*math.sin(a),.6,.03,.03,.9,mat('#ffd23f',.4),k,.005) for a in [i*math.pi/8 for i in range(16)]]; return k
def tam_id(g):
    caja(0,0,.42,1.9,.62,.55,rj,g,.08); caja(0,0,.72,2.0,.70,.10,mo,g,.03); K=[]
    for j in range(7): k=vac(-.78+.26*j,0,.86,g); caja(0,0,0,.21,.66-.045*j,.06,mo,k,.02); K.append(k)
    return K
def tam_za(g): k=vac(0,0,0,g); torno([(.22,0),(.20,.35),(.42,.85),(.44,1.05)],mat('#5a3420',.5,co=.3,bump=.3),k,n=36,on=lambda a,j:.02*math.sin(a*12)); torno([(.45,1.03),(.42,1.10),(.02,1.11)],par,k,n=36); return k
def tam_mx(g): return None
IN=dict(ja=('jp',(0,1.0),tam_ja),ng=('ng',(-1.75,-.1),tam_ng),br=('br',(1.75,-.1),tam_br),id=('id',(2.2,2.6),tam_id),za=('za',(-2.2,2.6),tam_za),mx=('mx',(0,3.0),tam_mx))
def paja(p): v=vac(0,0,.08,p); m=mat('#e8c877',.8,bump=.4,esc=26); torno([(1.55,.62),(1.62,.60),(.80,.80),(.62,1.0),(.42,1.45),(.02,1.55)],m,v,n=56,on=lambda a,j:.03*math.sin(a*3) if j<2 else 0); torno([(.83,.80),(.66,.98)],rj,v,n=48,tapa=False); return v
def cinta(p): v=vac(0,0,0,p); torno([(.905,.50),(.86,.60),(.80,.66)],mat('#ffffff',.6),v,n=56,tapa=False); esf(0,-.86,.55,.10,mat('#d8343c',.5),v,(1,.4,1),16); v.rotation_euler=(-.05,0,0); return v
D_={}
for w,(c,(x,y),f) in IN.items():
    zz=.07+(.55 if w in('id','za') else .95 if w=='mx' else .25 if w=='ja' else 0)
    if zz>.1: torno([(1.45,-.6),(1.40,zz-.10),(1.28,zz)],mat('#7d8794',.8,bump=.6,esc=5,var=.12),None,x,y-.35,0,n=30)
    zt_={'ja':1.02,'ng':.86,'br':.80,'id':.66,'za':.82,'mx':.0}[w]; torno([(.62,-.6),(.60,zz+zt_-.04),(.55,zz+zt_)],mat('#6d4a2e',.85,bump=.7,esc=7,var=.15),None,x,y,0,n=26) if zt_ else 0
    P=pais(c,r,{'ja':cinta,'mx':paja}.get(w)); g=vac(x,y-1.10,zz); K=f(g) or None; b1,b2=(baq(None),baq(None)) if w not in('ng','mx') else (None,None)
    if w=='mx':
        b1,b2=[vac(0,0,-60) for _ in(0,1)]
        for m_ in(b1,b2): esf(0,0,.30,.20,mat('#ff5a3c',.35,co=.7),m_,(1,1,1.15),24); torno([(.205,.27),(.212,.30),(.205,.33)],mat('#ffd23f',.4),m_,n=30,tapa=False); tubo([(0,0,.12),(0,0,-.28)],.035,wood,m_)
    if w=='ng': b1,b2=[esf(0,0,-60,.13,mat('#0f8f4d',.4,co=.4),None,(1,1.1,.6),18) for _ in(0,1)]
    D_[w]=(P,x,y,zz,zt_,K,b1,b2); g.scale=(ESC,)*3
# ondas de golpe
ON={}
for w,c in zip(IN,('#ff5a4d','#4dff9a','#ffe14a','#ffb84a','#ff8bd0','#7ad7ff')): ON[w]=[]; 
for w,c in zip(IN,('#ff5a4d','#4dff9a','#ffe14a','#ffb84a','#ff8bd0','#7ad7ff')):
    for k in range(2): m,b=emimat(c,4.); ON[w].append((torno([(.988,-.008),(1.012,-.008),(1.012,.008),(.988,.008)],m,None,n=56,tapa=False),b))
HO=vac(0,-3.3,.05); [setattr(tubo([(0,0,0),(.0,.62,.16),(0,1.15,.30)],.11,mat('#4a2f1d',.9,bump=.8,esc=9),v_),'name','l') or setattr(v_,'rotation_euler',(0,0,k*1.2566)) or setattr(v_,'location',(.55*math.sin(k*1.2566),-.55*math.cos(k*1.2566),0)) for k in range(5) for v_ in [vac(0,0,0,HO)]]
[esf(.95*math.cos(a),.95*math.sin(a),.02,.19,mat('#6d7681',.8,bump=.6,esc=7),HO,(1.1,1,.8),14) for a in [k*.571 for k in range(11)]]
LL_=[]
for k in range(7): a=k*2.4; R_=.10+.05*k; f=torno([(.13,0),(.24,.16),(.19,.42),(.08,.72),(.01,.92)],(FM,FM,FM2)[k%3],HO,R_*math.cos(a),R_*math.sin(a)-(.12 if k%3==2 else 0),.12,n=16); LL_.append((f,k))
HL=punto(0,-3.3,1.1,200,(1,.55,.22),.4)
BRA=[(esf(0,0,-900,.03,emi('#ff9a2e',9),None,n=6),q.uniform(-.5,.5),q.uniform(-.4,.4),q.random(),q.uniform(1.4,2.8)) for _ in range(26)]
# luciérnagas, ojos en la selva, volcán final
LUC=[(esf(0,0,-60,.035,emi('#d8ff7a',12),None,n=6),q.uniform(-6,6),q.uniform(-2,7),q.uniform(.6,5.5),q.uniform(0,6)) for _ in range(46)]
OJ=[]
for i in range(16):
    x=q.uniform(-6.6,6.6); y=7.5+q.uniform(0,2); z=hg(x,y)+q.uniform(.7,3.2); g=vac(x,y,z); m=emi('#fff27a',5)
    for s in(-1,1): esf(s*.17,0,0,.12,m,g,(1,.6,1.15),14); esf(s*.17,-.07,0,.05,neg,g,(1,.6,1.3),10)
    OJ.append((g,q.uniform(0,6)))
VC=['fr','it','de','es','us','gb','kr','in','ar','ca','tr','gr','se','au','pe','eg']; PUB=[]
for i,c in enumerate(VC): a=math.pi*(-.02+1.04*i/15); PUB.append((pais(c,.52),5.2*math.cos(a),1.9+3.6*math.sin(a),i))
CF=Conf(170,CO6,6,.12); CHI=Conf(120,['#ffb52e','#ff7a2e','#ffe07a'],8,.06)
KY=area(-3.2,-6.5,5.5,0,0,1.,430,4.5,(1,.86,.70)); RIM=area(2,9,9,0,1,1,900,6,(.45,.65,1)); FO=area(0,-4,6,0,0,1,0,1.5,(1,.95,.85)); RAY=area(0,-6,14,0,2,0,0,10,(.75,.85,1))
PRE=[(0,'ja'),(4,'ng'),(8,'br'),(12,'id')]
def pinta(t):
    b=t/B; duel=40<=b<56; tur='ja' if int((b-40)//2)%2==0 else 'br'; coro=b>=56
    act={'ja':0,'ng':4,'br':8,'id':12,'za':32,'mx':16}
    for w,(P,x,y,zz,za_,K,b1,b2) in D_.items():
        L=G_[w]; i,d=ult(L,t); on=b>=act[w]-.6; toca=d<.6; k=golpe(L,t); p=math.exp(-10*d); alt=i%2
        dx=0; hop=0
        if w=='ja': up=k; hop=.55*up*(1 if (not duel and L[min(i+1,len(L)-1)]-t<.9) else .35)
        kw=dict(mira=(0,-.45),sm=.9,cej=(.35,-.10),op=.35+.4*p if toca else .1,ojo=1.02,incl=.10*math.sin(math.pi*b*.5+x)+(.07 if alt else -.07)*k)
        if not on: kw=dict(mira=(cl(-x*.4),.0) if w!='ja' else (0,.1),sm=.5,cej=(.3,0),op=0,ojo=1.0,incl=.02*math.sin(t*2+x))
        elif not toca and not duel: f=[a for a,ww in PRE if a<=b]; nx={'ja':(0,1.),'ng':(-1.75,0),'br':(1.75,0),'id':(2.2,2.6)}[dict(PRE)[f[-1]]] if b<16 else (0,0); kw.update(mira=(cl((nx[0]-x)*.5),-.1),op=0)
        if duel:
            if w in('ja','br'):
                me=w==tur if b<52 else True; kw=dict(gira=(.55 if w=='ja' else -.75) if not me else 0,mira=((.7 if w=='ja' else -.8),-.05) if not me else (0,-.4),sm=.7 if me else -.1,cej=(-.05,-.55) if me else (.7 if b>=44 else .2,-.15),op=.7*p+.2 if me else (.5 if b>=48 and not me else 0),ojo=.92 if me else 1.0+.05*max(0,b-42),incl=(.08 if alt else -.08)*k)
                if b>=52: kw.update(cej=(.6,-.5),op=.9,ojo=1.15,sm=.2)
            else: kw=dict(mira=(cl(((0 if tur=='ja' else 1.75)-x)*.6),-.1 if y<1 else -.4),gira=cl(((0 if tur=='ja' else 1.75)-x)*.3,-.6,.6),sm=.4,op=.45,cej=(.9,0),ojo=1.18,incl=0)
        if b>=68: kw=dict(mira=(0,0),sm=1,op=.95,cej=(.9,0),ojo=1.15); hop=.9*abs(math.sin(math.pi*(b-68)))*(b>68.1)*(b<71)
        elif coro: kw.update(op=.75,sm=1.,mira=(0,-.1)); hop=max(hop,.20*abs(math.sin(math.pi*b)))
        P.pon((x+dx,y),t,z0=zz+za_,salta=hop,apl=.10*p*toca,fase=x,**kw)
        # tambor que rebota
        if K and w!='id':
            for j,k_ in enumerate(K if isinstance(K,list) else [K]):
                pp=p if not isinstance(K,list) or j==alt else 0; k_.scale=(1+.07*pp,1+.07*pp,1-.12*pp*math.cos(d*30))
        zt=zz+ESC*{'ja':1.49,'ng':1.20,'br':1.09,'id':.93,'za':1.13,'mx':0}[w]; yt=y-1.10; pz=P.g.location.z
        jn=(int(abs(math.sin((i+1)*2.3))*6.99) if w=='id' else 0); ji=(int(abs(math.sin(i*2.3))*6.99) if w=='id' else 0)
        if w=='id':
            for j,kk in enumerate(K): kk.location.z=.86-.05*(p*math.cos(d*34) if j==ji and i>=0 else 0)
        for h,bq in enumerate((b1,b2)):
            mine=(i+1)%2==h; kk=k if mine else max(.45,1-math.exp(-d*9)) if i%2==h else .7
            if w=='mx': s=(1 if h else -1); bq.location=(x+s*.98,y-.25,pz-.05+.22*(1-k if mine else .2)+.1*math.sin(math.pi*b*2+h*3)); bq.rotation_euler=(.5*k*(1 if mine else -.4),s*.35,0); continue
            s=(1 if h else -1)
            if w=='ng': bq.location=(x+s*.40*ESC,yt+.02,zt+.06+.62*kk); bq.rotation_euler=(-.5*kk,0,0); continue
            hx=x+s*.42; tx=x+s*.16
            if w=='id': tj=jn if mine else ji; tx=x+ESC*(-.78+.26*tj); hx=tx+s*.25
            L_=.95; ang=.10+1.15*kk; bq.location=(hx,yt+L_*math.cos(.10)*.92,zt+.12+.10*kk); an_=math.atan2(tx-hx,-(yt-bq.location.y)*1.) 
            dirv=Vector(((tx-hx),-.88,-.10)).normalized(); bq.rotation_mode='QUATERNION'; q0=dirv.to_track_quat('Y','Z'); bq.rotation_quaternion=q0@Euler((ang-.02,0,0)).to_quaternion()
        for kO,(o,m) in enumerate(ON[w]):
            ii=i-kO; g_=t-L[ii] if ii>=0 else 9
            if g_<.42 and w!='mx': u=g_/.42; R=.45+.75*eo(u); o.location=(x+(0 if w not in('ng','id') else (.4*(1 if ii%2 else -1) if w=='ng' else -.78+.26*int(abs(math.sin(ii*2.3))*6.99))),yt,zt+.05+.55*u); o.scale=(R*(.6 if w in('ng','id') else 1),)*2+(1.5,); bri(m,5*(1-u)**2)
            else: lejos(o)
    pj=pul(G_['ja'],t,8); al=pul([x*B for x in(56,68)],t,4)
    for k,(f,f2,l) in enumerate(AN): s=1+.12*math.sin(t*13+k*2)+.08*math.sin(t*23+k)+.55*pj; f.scale=(1+.15*pj,1+.15*pj,s); f2.scale=(1,1,s*1.05); f.rotation_euler=(.06*math.sin(t*7+k),.08*math.sin(t*5+k),0); l.data.energy=(150+60*math.sin(t*17+k*3)*.4+190*pj)*(1 if b>=.0 else 1)*(.35 if duel and b<52 else 1)
    KY.data.energy=(640 if not duel else 260)+150*pj; FO.data.energy=(520 if duel and b<52 else 0); xx=(0,1.0) if tur=='ja' else (1.75,-.1); FO.location=(xx[0],xx[1]-4.2,5.6); FO.rotation_euler=(Vector((xx[0],xx[1]-.6,1))-FO.location).to_track_quat('-Z','Y').to_euler()
    RAY.data.energy=2200*al if al>.02 else 0
    HL.data.energy=(190+60*math.sin(t*15)+330*pj)*(.55 if duel else 1)
    for f,k in LL_: f.scale=(1+.10*pj,1+.10*pj,(1.05-.07*k)*(1+.16*math.sin(t*12+k*2)+.10*math.sin(t*21+k*3)+.75*pj)); f.rotation_euler=(.10*math.sin(t*6+k),.12*math.sin(t*5+k*2),0)
    for o,x,y,f,v_ in BRA: u=(t*.55*v_/2+f)%1; o.location=(x+.35*math.sin(u*6+f*9),-3.3+y,.6+3.2*u); o.scale=(.030*(1-u)+.002,)*3
    for c,f in VI: c.rotation_euler=(.03*math.sin(t*1.3+f)+.02*pj,.04*math.sin(t*1.1+f),0)
    for o,x,y,z,f in LUC: o.location=(x+.6*math.sin(t*.7+f),y+.5*math.cos(t*.6+f*2),z+.35*math.sin(t*1.2+f*3)); s=max(.05,math.sin(t*2.3+f*5))*.035*1.3; o.scale=(s,)*3
    for g,f in OJ:
        ci=1 if (t*.8+f)%2.6>.12 else .1; vis=cl((b-8-f*2)/1.) if b<56 else 0; g.scale=(max(.001,vis),)*2+(max(.001,vis*ci),)
    for P,x,y,k in PUB:
        if b<56: P.fuera(); continue
        u=cl((b-56-.06*k)/.9); h=abs(math.sin(math.pi*b)) if (k%2==int(b)%2 or b>=68) else .1; P.pon((x,y+.8),t,z0=.07+hg(x,y)*0+(-1.5*(1-u)),salta=2.2*math.sin(math.pi*u) if u<1 else .5*h,apl=.1*(1-h),sm=1,op=.75*h+.1,cej=(.8,0),ojo=1.1,fase=k,incl=.15*math.sin(math.pi*b+k),gira=-x*.10)
    CF.pon(t,68*B,(0,1,2.),1.,3.4,suelo=.08); CHI.pon(t,56*B,(0,1.4,2.2),.9,3.0,suelo=.08,dur=2.5)
    sac=.030*pj+vib(t,[(56*B,.20),(68*B,.22)]); v=lambda a,z:(b-a)/(z-a)
    if b<4: u=v(0,4); camara((-1.0+1.0*u,-7.6+.5*u,2.9),(0,.6,1.75),52,t,sac)
    elif b<8: u=v(4,8); camara((-1.2-.5*u,-6.8,2.5),(-1.75,-.6,1.20),52,t)
    elif b<12: u=v(8,12); camara((1.2+.5*u,-6.8,2.5),(1.75,-.6,1.15),52,t)
    elif b<16: u=v(12,16); camara((2.0+.5*u,-3.6,3.4),(2.2,2.,1.65),50,t)
    elif b<20: u=v(16,20); camara((0,-12.4+.8*u,4.4),(0,.8,1.45),52,t,sac)
    elif b<24: u=v(20,24); camara((-4.0+1.6*u,-8.0,3.2),(-.8,.4,1.45),50,t,sac)
    elif b<28: u=v(24,28); camara((-1.2+2.4*ss(u),-5.2,4.4),(-.2+.9*u,2.2,1.9),46,t,sac)
    elif b<32: u=v(28,32); camara((4.2-1.8*u,-8.0,2.8),(.8,.4,1.45),50,t,sac)
    elif b<36: u=v(32,36); camara((-3.0+.6*u,-3.8,3.6),(-2.2,2.,1.6),50,t)
    elif b<40: u=v(36,40); camara((2.8*math.sin(u*1.2-.6),-12.0,5.6-1.4*u),(0,1,1.45),52,t,sac)
    elif b<52:
        u=((b-40)%2)/2; c_=max(0,int((b-40)//4))*.45
        if tur=='ja': camara((-.55,-6.6+c_*.8+.2*u,2.7),(0,.5,1.70),54+3*c_,t,sac)
        else: camara((2.5,-7.2+c_*.8+.2*u,2.4),(1.75,-.6,1.20),54+3*c_,t,.03*pul(G_['br'],t,8))
    elif b<56: u=v(52,56); camara((.9,-9.4+1.9*u*u,2.8),(.87,.1,1.4),50,t,.03*math.sin(t*46)*u)
    elif b<60: u=v(56,60); camara((-2.5+2*u,-13.6,3.4),(0,1.,1.75),62,t,sac)
    elif b<64: u=v(60,64); camara((2.2-1.8*u,-9.4,3.4),(.3,.6,1.5),50,t,sac)
    else: u=v(64,72); camara((0,-12.4-1.6*ss(u),3.8+.8*ss(u)),(0,1.0,1.55),60,t,sac)
if __name__=='__main__': corre(pinta)
