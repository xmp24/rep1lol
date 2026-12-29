from esc3 import *
import esc
ev=lambda *a:esc.ev(*a); evs=lambda n:esc.evs(n)
# ================================================================= YELLOWSTONE
def S_canon():
    import __main__ as M; cielo('#4f9be0','#ffe0b8',1.0); sol(1.0,-.8,3.6,(1,.87,.68),.05); area(2,-12,6,0,0,1.5,430,6,(.80,.88,1))
    with suelo(): ter(lambda x,y:.05*rui(x,y,.7)-(9*ss((y-10)/5)*(1-ss((y-46)/8)) if y>10 else 0)+(2.0*ss((abs(x)-9)/12) if abs(x)>9 and y<12 else 0),'#9aa650',x=(-60,60),y=(-9,110),n=(110,100),bump=.7,esc=8,var=.2)
    q=random.Random(2)
    for i in range(9): C_=['#d08a50','#c06a3e','#e0b070']; x=-44+i*11; g=vac(x,52+q.uniform(-4,6),-4); [torno([(R*.98,z),(R,z+h*.5),(R*.94,z+h)],mat(C_[k%3],.95,bump=1.,esc=3,var=.2),g,n=26,on=lambda a,j,i=i:.10*math.sin(3*a+i)+.05*math.sin(8*a+i*2)) for k,(R,z,h) in enumerate(((7,0,5),(6.4,5,4),(5.9,9,4),(5.0,13,3)))]
    for i in range(22): x=q.choice((-1,1))*q.uniform(7,17); pino(x,q.uniform(4,13),q.uniform(3.6,7),mat('#2f6a4a',.9,var=.15,esc=5),None,None,i,5,2.0*ss((abs(x)-9)/12) if abs(x)>9 else 0)
    # bisontes al fondo
    for i,(x,y) in enumerate(((-4.6,8.2),(4.8,7.6),(6.6,8.8))):
        g=vac(x,y,.0); g.rotation_euler=(0,0,q.uniform(-.4,.4)); m=mat('#5a3a26',.95,bump=1.,esc=9,var=.2); esf(0,0,.95,.66,m,g,(1.45,.8,.95),22); esf(.55,0,1.22,.58,mat('#3f281a',.95,bump=1.2,esc=12),g,(1,.85,1.0),20); esf(1.15,-.05,.95,.34,mat('#3f281a',.95,bump=1.2,esc=12),g,(1,.85,1.1),16); [torno([(.09,0),(.10,.7)],m,g,a,b,0,n=10) for a in(-.6,.55) for b in(-.28,.28)]; [torno([(.05,0),(.0,.24)],mat('#e8dcc0',.5),g,1.10,s*.26,1.22,n=8) for s in(-1,1)]; ojo(g,1.25,-.32,1.06,.06)
    torno([(1.7,0),(1.3,.22),(.75,.34),(.6,.26)],mat('#d8cbb0',.9,bump=.7,esc=6,var=.12),None,0,2.6,0,n=44); torno([(.62,.25),(.62,.27)],mat('#5ab8d0',.05,co=.6),None,0,2.6,0,n=36)
    SG=vac(-3.7,.5,0); W=mat('#7a4a28',.75,bump=.5,esc=6,var=.15)
    [caja(s*1.05,.05,.85,.16,.16,1.9,W,SG,.03) for s in(-1,1)]; caja(0,0,1.25,2.5,.14,1.15,W,SG,.05); Y_=mat('#ffe9b8',.6,em=.12); texto3('YELLOWSTONE',0,-.09,1.45,.33,Y_,SG,.02); texto3('1872',0,-.09,.98,.46,Y_,SG,.02)
    with vivo():
        MS=[]; 
        for i in range(34): MS.append((esf(-3.7+q.uniform(-1.15,1.15),.37,1.25+q.uniform(-.5,.5),q.uniform(.16,.26),mat(q.choice(['#5a8a3a','#6a9a44','#4a7a34']),.95,bump=1.,esc=20),None,(1.2,.35,.9),12),q.uniform(0,1)))
        VA=[(esf(0,0,-60,1,mat('#ffffff',1,em=.3),None,n=14),i) for i in range(16)]; CH=[(esf(0,0,-60,1,mat('#dff2fb',.25,co=.6,em=.12),None,n=16),i) for i in range(34)]; TI=tiza(); GO=Part(60,mat('#dff4ff',.1,co=1),'o'); H_={}
    tl,tg,tk=ev('limpia'),ev('geiser'),ev('koala')
    def acc():
        with vivo(): H_['k']=koala(M.BO['US'])
    def pose(c,t,o):
        if c=='US' and t<tg: o[0][0]=-1.6-.45*(1-ss((t-tl+.3)/.3)); o[2][1]-=.10 if t<tl else 0; 
        if c in('US','AU') and t>=tk-.03: 
            w=1.; o[0][2]=o[0][2]*(1-w)+(.9)*w; o[0][0]+=(-.6 if c=='US' else .7)*w; o[0][1]+=(.3-2.6)*w
        return o
    def anima(t):
        if H_: u=t-tk; ve(H_['k'],u>-.35 and not M.BO['US'].get('ho')); H_['k'].location=(.04,.02,.98+3.5*max(0,-u/.35)**1.0 if u<0 else .98); H_['k'].scale=(1,1,1+.03*math.sin(t*2)) if u>.2 else (1.1,1.1,.8)
        for i,(o,d) in enumerate(MS):
            u=t-tl-d*.8; b=(o.get('x0'),o.get('z0')); 
            if b[0] is None: o['x0'],o['z0']=o.location.x,o.location.z; b=(o.location.x,o.location.z)
            o.location=(b[0]+(u*.8*(d-.5) if u>0 else 0),.37-(.5*u if u>0 else 0),b[1]-4*max(0,u)**2 if u<1.2 else -60)
        er=ss((t-tg)/.35)*(1-ss((t-tk)/.4))
        for i,(o,k) in enumerate(VA): v=(t*.35+k/16)%1; s=(.12+.42*v)*min(1,(1-v)*3); o.location=(.5*math.sin(k*2+t*.4)*v,2.6,.3+2.6*v); o.scale=(s,)*3
        for o,k in CH:
            v=(t*1.7+k/34)%1; 
            if er<.03: o.location=(0,0,-60); continue
            s=(.30+.42*v)*(.5+.5*er); o.location=(.20*math.sin(k*2.3+t*3)*(1+v),2.6+.2*math.cos(k*1.7),.3+6.0*v*er); o.scale=(s,s,s*1.3)
        GO.pon(lambda i:((lambda u:(1.6*math.cos(i*2.4)*u*1.3,2.6+1.0*math.sin(i*2.4)*u,6*er+2.2*u-6*u*u) if True else 0)((t*.9+i*.017*7)%1),.07,0,1.2) if er>.4 else None); con_tiza(M.BO,TI,t)
    return dict(w=((0,-9.8,2.3),(0,2,1.75),32),cams=dict(geiser=((0,-9.5,2.4),(0,2.6,4.2),28)),anima=anima,pose=pose,acc=lambda:(acc(),None)[1],sol=(1.0,.7))
# ================================================================= LUNA
def S_luna():
    import __main__ as M; cielo('#02030a','#04050e',.35); sol(1.05,-.95,4.6,(1,.98,.94),.01); area(3,-11,5,0,0,1.2,330,6,(.72,.82,1))
    q=random.Random(6); CR=[(q.uniform(-26,26),q.uniform(7,60),q.uniform(1.2,5)) for _ in range(26)]+[(-4.6,3.8,1.2),(5.4,4.2,1.5)]
    def h(x,y):
        z=.05*rui(x,y,.8)+(1.6*rui(x,y,.10) if y>14 else 0)*ss((y-14)/14)
        for a,b,r in CR:
            d=hy(x-a,y-b)/r
            if d<1.5: z+=r*.20*(-(1-d*d) if d<.86 else .55*math.exp(-((d-1.02)/.16)**2)-.26*0)
        return z
    with suelo(): ter(h,'#9c9da4',x=(-60,60),y=(-9,90),n=(170,150),bump=.6,esc=9,var=.12,ro=.98)
    for i in range(26): piedra(q.uniform(-14,14),q.uniform(3,18),q.uniform(.12,.45),'#85868e',i)
    for i in range(240): a=q.uniform(-1.3,1.3); e=q.uniform(.0,1.2); esf(120*math.sin(a)*math.cos(e),120*math.cos(a)*math.cos(e),4+110*math.sin(e),q.uniform(.12,.34),mat('#ffffff',.5,em=9),n=6)
    # la Tierra
    ET=vac(9,60,21); esf(0,0,0,6.2,mat('#1f66c8',.35,co=.5),ET,n=64); 
    for i in range(18): a,b=q.uniform(-1.5,1.5),q.uniform(-1.2,1.2); esf(6.0*math.cos(b)*math.sin(a),-6.0*math.cos(b)*math.cos(a),6.0*math.sin(b),q.uniform(.7,1.7),mat(q.choice(['#4a9a4c','#7aa84a','#c2a86a']),.8),ET,(1.2,.28,.9),18)
    for i in range(16): a,b=q.uniform(-1.5,1.5),q.uniform(-1.3,1.3); esf(6.25*math.cos(b)*math.sin(a),-6.25*math.cos(b)*math.cos(a),6.25*math.sin(b),q.uniform(.5,1.3),mat('#ffffff',.9),ET,(2.2,.2,.5),14)
    esf(0,.6,0,6.7,mat('#6fb4ff',1,em=.35),ET,n=48) if 0 else None
    # módulo de India
    L_=vac(4.9,2.6,h(4.9,2.6)); O=mat('#f2b632',.3,me=.8,bump=.6,esc=14); caja(0,0,1.25,1.5,1.3,.9,O,L_,.08); caja(0,0,1.80,1.1,1.0,.22,mat('#dfe5ea',.3,me=.6),L_,.04); [(tubo([(a*.6,b*.55,1.0),(a*1.25,b*1.1,.12)],.05,mat('#c9d0da',.3,me=.8),L_),torno([(.24,.02),(.24,.10)],mat('#c9d0da',.3,me=.8),L_,a*1.28,b*1.12,0,n=18)) for a in(-1,1) for b in(-1,1)]; caja(-1.35,0,1.45,.95,.06,.75,mat('#1a2a5a',.15,co=1),L_,.01); caja(1.35,0,1.45,.95,.06,.75,mat('#1a2a5a',.15,co=1),L_,.01); m=bandera('fl/in.png') if 0 else None
    # huellas
    BT=mat('#77787f',.99)
    with capa('set'):
        for i in range(30):
            s=1 if i%2 else -1; y=-1.8+i*.62; x=-.5+.35*math.sin(i*.25)+s*.20-(i*.03); z=h(x,y); g=vac(x,y,z+.012); g.rotation_euler=(0,0,-.06); torno([(.12,0),(.12,.006)],BT,g,0,.12,0,n=16).scale=(1,1.35,1); torno([(.10,0),(.10,.006)],BT,g,0,-.12,0,n=16); [caja(0,-.02+.09*k,.010,.17,.02,.006,mat('#5e5f66',1),g,0) for k in range(-1,4)]
    with vivo(): VA=Vaca(60,0,0,0,1.0,casco=True); TI=tiza(); PO=Polvo('#b0b1b8',14); FL=vac(0,0,-60)
    tv=ev('vaca4'); H_={}; ti=next((m[0] for m in esc.S0['M'] if m[1]=='cae'),0)
    def acc():
        with vivo(): [casco(M.BO[c]) for c in('US','IN','TV')]; k=koala(M.BO['US']); k.location=(.04,.02,1.17); esf(0,-.05,.18,.62,vidrio(),k,n=28)
    def pose(c,t,o):
        if c=='US':                                                     # baja a cámara lenta
            u=(t-ti)/2.4
            if u<1.: o[0][2]=5.2*(1-u)**1.25+h(o[0][0],o[0][1])+.9; o[2][1]=.35*math.sin(t*1.8)*(1-u)
        o[0][2]+=.10*abs(math.sin(t*1.25+(c=='IN')))*(1 if c!='TV' else 0)+.10; return o
    def anima(t):
        PO.pon(t,[(ti+2.35,-1.6,0,.05,1.2)]); u=t-tv
        if u>-.2: f=(u*.55)%1; VA.pon(t,-7.5+2.5*u,3.0,h(-7.5+2.5*u,3.0)+1.7*4*f*(1-f),(0,.25*math.cos(f*3.14),0),True,.35)
        else: VA.pon(t,60,0,0,0)
        con_tiza(M.BO,TI,t,False,1 if t>=827.06 else -1); ET.rotation_euler=(0,0,.1)
    def tierra(t): return None
    return dict(w=((0,-9.6,2.0),(0.3,2,1.95),31),suelo=lambda x,y:h(x,y),cams=dict(huellas=((-.9,-5.6,1.5),(-1.1,3.0,.35),30),tierra=((-1.2,-6.6,1.2),(2.4,10,4.6),30),vaca4=((.2,-9.4,1.9),(-1.6,3,1.9),30)),anima=anima,pose=pose,acc=lambda:(acc(),None)[1],sol=(1.1,.8))
# ================================================================= CÁPSULA
def S_capsula():
    import __main__ as M; cielo('#0a0e1c','#141a2c',.5); area(0,-7,4,0,0,1.2,420,5,(1,.95,.88)); punto(-3,.6,3.2,110,(1,.8,.5),.2); punto(3,.6,3.2,110,(.6,.85,1),.2); area(1.5,4.4,2.4,0,-2,1,170,2,(.5,.75,1))
    G=mat('#c8cdd6',.45,me=.2,bump=.08,esc=6); D_=mat('#8b93a2',.4,me=.6); 
    v=[];f=[]; N=30
    for j,y in enumerate((-4,0,2.6,4.2)):
        R=[4.9,4.9,4.6,3.6][j]
        for i in range(N): a=i*6.283/N; v.append((R*math.cos(a)*1.05,y,1.7+R*.72*math.sin(a)))
    for j in range(3):
        for i in range(N): f.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    malla(v,f,G,None,True); [torno([(4.86*k,-.06),(4.95*k,-.06),(4.95*k,.06),(4.86*k,.06)],D_,None,0,y,1.7,n=60,tap=False).__setattr__('rotation_euler',(1.57,0,0)) for k,y in((.98,.6),(.95,2.4))]
    # pared del fondo con ventanilla redonda
    WX,WZ,WR=.0,2.05,1.35; o1=[(WX+WR*math.cos(a),4.2,WZ+WR*math.sin(a)) for a in[i*6.283/40 for i in range(40)]]; o2=[(4.6*math.cos(a),4.2,1.7+3.4*math.sin(a)) for a in[i*6.283/40 for i in range(40)]]; malla(o1+o2,[(i,(i+1)%40,40+(i+1)%40,40+i)[::-1] for i in range(40)],mat('#b4bac6',.5,me=.2))
    torno([(WR-.02,-.10),(WR+.22,-.10),(WR+.22,.12),(WR-.02,.12)],D_,None,WX,4.15,WZ,n=60,tap=False).rotation_euler=(1.57,0,0); [esf(WX+(WR+.10)*math.cos(i*.524),4.02,WZ+(WR+.10)*math.sin(i*.524),.05,mat('#e8ecf2',.2,me=.9),n=8) for i in range(12)]
    q=random.Random(5); [esf(q.uniform(-14,14),30,q.uniform(-8,14),q.uniform(.03,.08),mat('#ffffff',.5,em=12),n=6) for _ in range(130)]
    for s in(-1,1):
        p=vac(s*3.3,2.4,.9); p.rotation_euler=(-.3,0,-s*.55); caja(0,0,0,1.9,.3,1.5,mat('#3a4152',.5,co=.3),p,.06); [torno([(.07,-.03),(.07,.05)],mat(CB[(i+j)%5],.3,em=2.2 if (i*j)%2 else .3),p,-.7+.35*i,-.17,-.5+.33*j,n=12).__setattr__('rotation_euler',(1.57,0,0)) for i in range(5) for j in range(4)]
    with suelo(): caja(0,.6,-.9,8.4,7,.2,mat('#7c8494',.5,me=.4,bump=.2,esc=9),None,.02)
    with vivo():
        ET=vac(0,22,1.6); esf(0,0,0,3.2,mat('#1f66c8',.35,co=.5,em=.25),ET,n=56)
        for i in range(16): a,b=q.uniform(-1.5,1.5),q.uniform(-1.2,1.2); esf(3.1*math.cos(b)*math.sin(a),-3.1*math.cos(b)*math.cos(a),3.1*math.sin(b),q.uniform(.4,.9),mat(q.choice(['#4a9a4c','#7aa84a','#c2a86a']),.8,em=.2),ET,(1.2,.28,.9),16)
        for i in range(14): a,b=q.uniform(-1.5,1.5),q.uniform(-1.3,1.3); esf(3.23*math.cos(b)*math.sin(a),-3.23*math.cos(b)*math.cos(a),3.23*math.sin(b),q.uniform(.25,.65),mat('#ffffff',.9,em=.25),ET,(2.2,.2,.5),12)
        PT=[esf(0,0,0,.05,mat('#ffe27a',.4,em=14),ET,n=8) for _ in range(9)]; AN=torno([(.42,-.02),(.48,-.02),(.48,.02),(.42,.02)],mat('#ffe27a',.4,em=9),ET,n=36,tap=False)
        for i,p in enumerate(PT): p.location=(.9+.10*(i-4)*.9,-3.12+.03*abs(i-4)*.2,-.25+.09*math.sin(i*1.4)+.05*(i-4))
        AN.location=(.9,-3.1,-.25); AN.rotation_euler=(1.57,0,0); SM=vac(0,0,-60); torno([(.30,0),(.34,.04),(.30,.06)],mat('#c9d0da',.2,me=.8),SM,n=26); [malla([(x-.17,-.10,.06),(x+.17,-.10,.06),(x,.12,.06),(x,-.02,.36)],[(0,1,3),(1,2,3),(2,0,3),(2,1,0)],mat('#d8984a',.6,bump=.4,esc=20),SM,bis=.03) for x in(-.13,.14)]; TI=tiza()
        VA=Vaca(-3.6,1.7,-.8,.35,.62,casco=True); FU=Part(40,mat('#ff9a3a',.4,em=10),'q'); IT=[vac(0,0,-60) for _ in range(4)]; [caja(0,0,0,.34,.05,.44,mat('#f4f1e6',.8),IT[0],.01),torno([(.05,-.2),(.05,.2)],mat('#2456b8',.4),IT[1],n=10),caja(0,0,0,.22,.22,.22,mat('#e0483a',.4,co=.5),IT[2],.04),esf(0,0,0,.12,mat('#58b05a',.4,co=.5),IT[3],n=14)]
    ts,tt=ev('samosa'),ev('tiembla')
    def acc():
        with vivo(): k=koala(M.BO['US'])
    def pose(c,t,o):
        s=ss((t-tt)/1.0); o[0][0]+=.05*s*math.sin(t*47+len(c)); o[0][2]+=.05*s*math.sin(t*41); o[1][0]*=1+.05*s; o[1][2]*=1-.10*s; o[0][2]-=.35*s; return o
    def anima(t):
        k=1+.55*ss((t-esc.T0)/38)+1.2*ss((t-tt)/3); ET.scale=(k,)*3; on=evwin(t); AN.scale=(1+.15*math.sin(t*4),)*3; AN.location.y=-3.1 if on else -.0; [setattr(p,'scale',(.05*(1+.4*math.sin(t*5+i)) if on else .001,)*3) for i,p in enumerate(PT)]
        s=ss((t-tt)/1.); VA.pon(t,-3.55+.05*s*math.sin(t*43),1.7,-.55+.16*math.sin(t*1.1),(.10*math.sin(t*.8),.12*math.sin(t*.9),.35)); o=M.BO['IN'].location; u=t-ts; SM.location=(o.x-.95,o.y-.55,o.z-.1+.12*math.sin(t*1.7)+(-.8*(1-ss(u/.4)))) if u>0 and not M.BO['IN'].get('ho') else (0,0,-60)
        for i,g in enumerate(IT): g.location=(-2.4+1.6*i+.3*math.sin(t*.5+i),1.6+.3*i%2,3.0+.35*math.sin(t*.7+i*2)-1.4*s*(i%2)); g.rotation_euler=(t*.5+i,t*.4,t*.3+i)
        FU.pon(lambda i:((1.5*math.cos(i*2.4)*(.3+.7*((t*2.2+i*.37)%1)),4.5,2.05+1.5*math.sin(i*2.4)*(.3+.7*((t*2.2+i*.37)%1))),.10,i+t*3,1.) if s>.3 else None); con_tiza(M.BO,TI,t)
    tV=next((a for a,z in esc.S0['C'] if z[0]=='ventana'),1e9)
    def evwin(t): return t>tV+.25
    return dict(w=((0,-7.6,1.9),(0,1,1.75),34),suelo=lambda x,y:-.8,cams=dict(ventana=((-.75,-3.2,2.15),(.25,4,1.95),44)),anima=anima,pose=pose,acc=lambda:(acc(),None)[1],sol=(0,.3),alt=.03)
# ================================================================= FINAL
def S_final():
    import __main__ as M; A=arena(noche=True,taza_=False); area(0,-12,7,0,0,1.2,1300,7,(1,.94,.86)); PU=esc.Publico()
    with vivo():
        TZ=taza(); AM,HO,PA=amigo(TZ); JA=vac(0,0,-60); torno([(.24,0),(.30,.12),(.30,.55),(.22,.70),(.24,.78),(.21,.78),(.20,.68),(.27,.5),(.01,.10)],mat('#d5303a',.25,co=.8),JA,n=32); tubo([(.28,0,.6),(.50,0,.55),(.48,0,.2),(.28,0,.16)],.04,mat('#d5303a',.25,co=.8),JA); CO_=[esf(0,0,-60,.05,mat('#5a3018',.2,co=.8),None,n=10) for _ in range(14)]; CC_=torno([(.415,.0),(.01,.01)],mat('#5a3018',.2,co=.8),TZ,n=40); VP=[esf(0,0,-60,.08,mat('#ffffff',1,em=.35),None,n=22) for _ in range(5)]
        CF=Confeti(70); FU=[Part(46,mat(c,.4,em=16),'o') for c in('#ffd23f','#ff5a6e','#7fd4ff','#9aff8a')]; TX=vac(0,0,-60); torno([(.012,-.21),(.045,-.15),(.05,-.13),(.05,.17),(.043,.19)],mat('#ffffff',.95),TX,n=20); TX.rotation_euler=(.6,.7,0)
    tf,tt,tc,tr,ta,tw=ev('fiesta'),ev('taza'),ev('cacao'),ev('regala'),ev('arregla'),ev('palabra'); LG={}; tl,tl2=ev('lagus'),ev('lagus2')
    def acc():
        with vivo(): k=koala(M.BO['US']); LG['US']=Lagrima(M.BO['US'],1); LG['b']=Lagrima(M.BO['US'],-1); LG['TV']=Lagrima(M.BO['TV'],1)
    def pose(c,t,o):
        if c in PUBL: return PU.pose(c,t)
        s_=sum(map(ord,c))
        for a,d in((tf,5.0),(tr,9.0)):
            if a-.05<t<a+d and c not in('US','TV'): o[0][2]+=.34*abs(math.sin(t*6+s_))*(1 if c!='FI' else .15)
        if c=='TV' and t>tr+.35: x,y=.62,-3.1; k=ss((t-tr-.35)/.35); o[0]=[o[0][0]*(1-k)+x*k,o[0][1]*(1-k)+y*k,o[0][2]*(1-k)+(.30+.42)*k+.5*4*k*(1-k)]
        return o
    def fuego(j,i,t):
        for n in range(14):
            Tf=tf+.55*n+.14*j if n<6 else tr+.45*(n-6)+.16*j; u=t-Tf; q=random.Random(n*9+j); x,y,z=q.uniform(-7,7),11,q.uniform(8,12)
            if 0<u<1.4: q=random.Random(j*77+i+n); a=q.uniform(0,6.283); c=q.uniform(-1,1); s=math.sqrt(1-c*c); R=3.2*(1-math.exp(-3.4*u))*q.uniform(.85,1.05); return (x+R*s*math.cos(a),y+R*s*math.sin(a)*.6,z+R*c-1.1*u*u),.11*(1-ss((u-.6)/.8)),0,1.4
        return None
    def anima(t):
        A['pon'](t); con_tiza(M.BO,A['ti'],t,t>tr+.3)
        k=ss((t-tt)/.5); TZ.location=(.62,-3.1,.03+2.2*(1-k)**2 if t>tt else -60) if t<tr else (.62,-3.1,.03+.25*math.sin(3.14*cl((t-tr)/.35))); TZ['ex']=.5*(1-k); ll=ss((t-tc-.4)/1.3); CC_.location=(0,0,.20+.66*ll) if t<tr+.2 and t>tc else (0,0,-60)
        v=t>tt and t<1e8; HO.hide_render=not(t<ta+.5); PA.hide_render=t<ta+.5; q=mue(t-ta-.5,1.8,6) if t>ta+.5 else 0; PA.scale=(.098*q,.034*q,.085*q)
        for o in AM: o.hide_render=t<tw+.25
        d=t-ta; e=t-tw; TX.location=(.20+.05*math.sin(t*22),-3.70,.70+.03*math.sin(t*17)) if 0<d<1.1 else (.27+.75*cl(e/1.0),-3.72,.45-.2*cl(e/1.)+.04*math.sin(t*25)) if 0<e<1.05 else (0,0,-60)
        j=ss((t-tc)/.35)*(1-ss((t-tc-1.7)/.3)); JA.location=(-.23,-3.1,1.72+(1-j)*2.4) if tc-.1<t<tc+2.1 else (0,0,-60); JA.rotation_euler=(0,1.25*ss((t-tc-.25)/.3)*(1-ss((t-tc-1.6)/.2)),0)
        for i,o in enumerate(CO_): v=(t*2.4+i/14)%1; o.location=(.34+.30*v,-3.1,1.98-1.25*v*v) if tc+.4<t<tc+1.65 else (0,0,-60)
        for i,v in enumerate(VP): q=(t*.6+i*.2)%1; v.location=(TZ.location.x+.10*math.sin(t*2+i*2),-3.1,1.15+.9*q) if tc+1.2<t<tr+.2 else (0,0,-60); v.scale=(.04+.07*q,)*3
        CF.pon(t,tf if t>tf-.1 and t<tr else tr if t>=tr else 1e9,9,10,(-4,5)); [p.pon(lambda i:fuego(j_,i,t)) for j_,p in enumerate(FU)]
        if LG: LG['US'].pon(t,tl,16.); LG['b'].pon(t,tl2); LG['TV'].pon(t,tl2+.6)
    def solo(t): u=ss((t-esc.T0)/4.6); return (1.2-1.4*u,-14.5+7.2*u,7.2-5.6*u),(-.6-.3*u,1.5-3.3*u,1.2-.25*u),30+6*u
    def ovac(t): u=ss((t-tr)/4.0); return (-1.5+3.0*u,-8.2-2.2*u,1.7+1.6*u),(0,1.2,1.7+.7*u),30
    return dict(espejo=(.12,.03,6),w=((0,-10.4,3.0),(0,2.0,2.1),30),cams=dict(solo=solo,ovac=ovac,grupo2=((0,-8.6,2.2),(0,1.4,1.5),36)),anima=anima,pose=pose,acc=lambda:(acc(),None)[1],extra=PUBL,rad={c:.62 for c in PUBL},gestos=lambda c:PU.gestos(c) if c in PUBL else [],coro=PU.coro,sol=(.5,.6))
# ================================================================= LA ISLA
def S_isla():
    import __main__ as M; cielo('#5a7fd8','#ffb37a',1.0); sol(1.28,2.75,3.4,(1,.68,.42),.04); area(-3,-12,5,0,0,1.4,620,7,(1,.86,.74)); ar='#f0d6a4'
    with suelo(): ter(lambda x,y:.10*rui(x,y,.6)+.10-(.9*ss((hy(x*.62,y*1.0-.5)-4.0)/3.0)),ar,x=(-14,14),y=(-9,10),n=(110,80),bump=.45,esc=11,var=.07,ro=.92)
    agua('#2f9fb8',-.28,(-20,260),.05,.40,1.0,(-160,160)); esf(9,200,14,9,mat('#ffe0a0',.5,em=5),n=40)
    for i in range(5): caja(9+Q.uniform(-2,2),20+i*16,-.215,2.4+i*1.7,.8+.3*i,.02,mat('#ffd9a0',.3,em=1.8),None,.01)
    palmera(-3.6,1.6,5.4,4); palmera(3.9,1.4,4.8,9); palmera(4.8,2.4,5.8,12); 
    for x,y,s in((-40,130,10),(26,150,7),(52,140,9)): esf(x,y,-1,s,mat('#4a7a6a',1),None,(1.8,.6,.14),20)
    for i in range(6): nube(-50+i*20,150,26+Q.uniform(-4,6),5,None,i)
    cb=vac(-3.2,3.0,.05); [torno([(.05,-.0),(.05,1.5)],mat('#8a5a34',.8),cb,a*.8,b*.6,0,n=8) for a in(-1,1) for b in(-1,1)]; torno([(1.55,1.35),(1.0,1.9),(.1,2.5),(.02,2.5)],mat('#c9a45a',.95,bump=1.,esc=20,var=.15),cb,n=30)
    casc=[esf(Q.uniform(-4,4),Q.uniform(-2.6,-1.6),.10,.10,mat(Q.choice(['#ffb7a0','#ffffff','#ffd9b0']),.4,co=.5),None,(1,.7,.5),10) for _ in range(9)]
    with vivo():
        TZ=taza(None,1.52,-.5,.08); CC_=torno([(.415,.86),(.01,.87)],mat('#5a3018',.2,co=.8),TZ,n=40); AM=amigo(TZ); ve2(AM[1],False); T2=[vac(0,0,-60) for _ in range(2)]
        for g,c in zip(T2,('#d5303a','#4a9ac8')): torno([(.13,0),(.16,.28),(.155,.30),(.14,.28),(.12,.03)],mat(c,.2,co=.8),g,n=28); torno([(.142,.24),(.01,.245)],mat('#5a3018',.2,co=.8),g,n=24); tubo([(.15,0,.24),(.26,0,.22),(.26,0,.09),(.14,0,.06)],.022,mat(c,.2,co=.8),g)
        VP=[esf(0,0,-60,.08,mat('#ffffff',1,em=.35),None,n=22) for _ in range(6)]; GA=Ganso(-2.9,-.35,.10,.4,1.05); VA=Vaca(6.4,2.6,.0,-.5,.85,gafas=True); OL=[torno([(1,0),(1.03,.02),(1.0,.03)],mat('#ffffff',.6),None,0,.5,-.27,n=80) for _ in range(3)]; ES=Part(40,mat('#ffe9b0',.4,em=8),'o')
    tb=ev('bebe')
    def acc():
        with vivo(): koala(M.BO['US'])
    def pose(c,t,o): return o
    def anima(t):
        for i,v in enumerate(VP): q=(t*.5+i/6)%1; v.location=(1.52+.12*math.sin(t*1.5+i*2),-.5,1.15+.9*q); v.scale=(.05+.10*q,)*3
        for i,(g,c) in enumerate(zip(T2,('US','TV'))):
            o=M.BO[c].location; u=1.; s=.5+.5*math.sin((t-tb)*1.7+i); r=(.9,.42)[i]; g.location=(o.x+(.62 if i==0 else -.52)*(1-.25*s*u),o.y-(r*.95+.05),o.z-.80*r+.20*r*s*u+(1-u)*-.4) if t>tb-.02 and not M.BO[c].get('ho') else (0,0,-60); g.rotation_euler=(-.5*s*u,0,3.14 if i else 0)
        GA.pon(t,evs('honk')); VA.pon(t,6.4,2.6,.05,-.5)
        for i,o in enumerate(OL): v=(t*.22+i/3)%1; k=6.9-.7*v; o.scale=(k*1.0/.62*.64,k*.66,1); o.location.z=-.27+.01*v; o.location.y=.4; o.hide_render=v>.93
        ES.pon(lambda i:((9+math.sin(i*5.1)*(2+i*.2),18+i*2.6,-.20),.10*abs(math.sin(t*2.4+i*1.7)),0,.5)); 
    return dict(w=((0,-9.0,2.1),(.2,2,1.65),32),suelo=lambda x,y:.10,cams=dict(mar=((.4,-5.2,1.5),(2.2,12,1.3),28),goose=((-2.5,-4.6,1.5),(-2.8,-.35,1.15),40),fin=((0,-6.6,1.5),(-.2,0,1.1),36)),anima=anima,pose=pose,acc=lambda:(acc(),None)[1],sol=(.0,-.6))
# ================================================================= INTRO NUEVA
def S_intro():
    import __main__ as M; A=arena(); H=1.10; PU=esc.Publico(); TA=ev('aplasta'); TR=ev('robo_taza')
    with vivo(): FU=[Part(46,mat(c,.4,em=14),'o') for c in('#ffd23f','#ff5a6e','#7fd4ff')]; CF=Confeti(60); PO=Polvo()
    def pose(c,t,o):
        if c in PUBL: return PU.pose(c,t,1. if TA<t<TA+1.1 else 0)
        if c=='RU':
            k=.30*(1-ss((t-3.3)/.12)); o[0][2]+=H+.02+k
        if c=='US':
            if t<TA: o[0][2]+=H+.02
            elif t<3.3: w=1+.10*math.sin((t-TA)*26)*math.exp(-3*(t-TA)); o=[[0,1.5,H+.17],[1.32*w,1.32*w,.17/w],[0,0,0]]
            elif t<3.8: o[0][2]+=H*(1-(t-3.3)/.5)
        if c in('CN','FI','ES','GB') and TA<t<TA+.5: o[0][2]+=salto(t,TA,.45,.42)
        return o
    def fuego(j,i,t):
        Tf,x,y,z=[(-.55,-4.4,10,8.2),(-.25,4.8,10,9.0),(.35,-1.6,11,10.0)][j]; u=t-Tf
        if not 0<u<1.5: return None
        q=random.Random(j*77+i); a=q.uniform(0,6.283); c=q.uniform(-1,1); s=math.sqrt(1-c*c); R=3.4*(1-math.exp(-3.4*u))*q.uniform(.85,1.05); return (x+R*s*math.cos(a),y+R*s*math.sin(a)*.6,z+R*c-1.1*u*u),.11*(1-ss((u-.7)/.8)),0,1.4
    def anima(t):
        A['pon'](t); con_tiza(M.BO,A['ti'],t); PO.pon(t,[(TA,0,1.5,H,1.8),(TA+.02,0,.2,.05,1.5)]); [p.pon(lambda i:fuego(j,i,t)) for j,p in enumerate(FU)]; CF.pon(t if t<8 else 0,-.6)
        tz=A['tz']; u=cl((t-TR)/.55); x,y,z=(M.BO['GB'].location if t>4 else (-3.4,-.4,.8)); zt=z+.80*.97
        if t<TR: tz.location=(-2.75,1.55,.98+(salto(t,TA,.5,.4) if t<3 else 0))
        elif t<8.2: tz.location=(-2.75+(x+2.75)*u,1.55+(y-1.55)*u,.98+(zt-.98)*u+4*1.0*u*(1-u))
        else: tz.location=(-2.75,1.55,.98)
    L_=lambda a,b,u:tuple(p+(q-p)*u for p,q in zip(a,b)); K={}
    def cam(n,a,b,p0,p1,o0,o1,l0,l1,f=ss):
        def g(t): u=f((t-a)/(b-a)); return L_(p0,p1,u),L_(o0,o1,u),l0+(l1-l0)*u
        K[n]=g
    lin=cl
    cam('cima',0,1.5,(1.5,-4.7,1.1),(.25,-3.1,1.55),(0,1.5,1.85),(0,1.5,2.25),30,30)
    cam('choque',1.5,2.35,(.9,-4.6,1.9),(1.7,-8.6,2.6),(0,1.5,2.2),(0,1.5,2.35),32,31,eo)
    cam('rusa',2.35,3.3,(-1.9,-4.6,.75),(-1.1,-4.0,.95),(0,1.5,2.45),(0,1.5,2.5),30,31,lin)
    cam('salto',3.3,4.62,(-.2,-7.4,1.7),(-1.2,-6.6,1.5),(-.3,.6,1.9),(-1.5,-1.0,1.15),36,36,eo)
    cam('gb',4.62,6.52,(-1.9,-6.0,1.7),(-2.7,-4.7,1.35),(-3.1,-.4,1.05),(-3.25,-.4,1.1),36,38,lin)
    cam('taza',6.52,8.27,(-4.6,-5.6,1.5),(-2.9,-4.9,2.0),(-3.2,-.2,1.25),(-3.4,-.4,1.38),35,36,lin)
    def orb(t): a=-.55+.42*(t-16.27); return (4.9*math.sin(a),-1.6-4.9*math.cos(a),1.15),(0,-1.6,1.0),40
    K['orb']=orb
    cam('todos',17.72,19.0,(-1.6,-10.8,3.2),(.8,-8.6,2.4),(0,1.2,1.9),(0,1.0,1.9),32,32,lin)
    cam('tv',19.0,20.42,(3.0,-7.4,1.1),(2.5,-6.2,.75),(1.5,-2.6,.85),(1.75,-3,.62),40,42,eo)
    cam('tv2',20.42,21.62,(1.2,-5.6,.55),(1.55,-5.1,.55),(1.9,-3,.44),(1.9,-3,.44),44,46,lin)
    cam('bajo',21.62,22.6,(-1.9,-5.6,.55),(-1.5,-5.1,.55),(.45,-1.9,.95),(.40,-1.9,.95),34,35,lin)
    cam('rusa2',22.6,24.03,(-3.0,-4.2,1.2),(-2.5,-3.2,1.35),(0,1.5,2.5),(0,1.5,2.65),31,33,lin)
    RR_=[]
    def ex(F,t):
        if not RR_: RR_.extend((M.letrero('12 TESTS · FIRST TO 7',120,(255,206,58)),M.letrero('LOSE =',150,(255,255,255),(190,24,40)),M.letrero('NO MUG!',150,(255,255,255),(190,24,40))))
        for I,a,b,x,y in((RR_[0],5.20,6.42,960,135),(RR_[1],6.52,8.27,340,130),(RR_[2],6.62,8.27,360,285)):
            if a<t<b: M.pega(F,I,x,y,M.mue(t-a,2.4,8),-2)
    return dict(espejo=(.11,.03,6),w=((0,-8.8,3.1),(0,4,2.35),30),cams=K,anima=anima,pose=pose,extra=PUBL,rad={c:.62 for c in PUBL},gestos=lambda c:PU.gestos(c) if c in PUBL else [],coro=PU.coro,extra2d=ex,sol=(.9,.6))
