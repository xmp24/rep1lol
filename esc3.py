from esc2 import *
import esc
ev=lambda *a:esc.ev(*a); evs=lambda n:esc.evs(n)
def monton(x,y,R,h,p=None,sd=1,n=240):
    """montaña de monedas"""
    q=random.Random(sd); g=vac(x,y,0,p); O=mat('#f2b632',.25,me=.95,bump=.5,esc=40,var=.1); torno([(R,0),(R*.8,h*.22),(R*.45,h*.62),(R*.12,h*.95),(.02,h)],O,g,n=50,on=lambda a,j:.05*math.sin(5*a+j)+.04*math.sin(11*a))
    v,f=[],[]
    for i in range(n):
        u=q.random()**.6; a=q.uniform(0,6.283); r=R*u; z=h*max(0,1-u)**1.0*1.02; c=(r*math.cos(a),r*math.sin(a),z+.03); tx,ty=q.uniform(-.8,.8),q.uniform(-.8,.8); k=len(v); N=10
        for s in(0,.035):
            for j in range(N): b=j*6.283/N; X,Y=.13*math.cos(b),.13*math.sin(b); v.append((c[0]+X,c[1]+Y,c[2]+s+X*tx+Y*ty))
        f+=[tuple(k+N+j for j in range(N)),tuple(k+j for j in range(N))[::-1]]+[(k+j,k+(j+1)%N,k+N+(j+1)%N,k+N+j) for j in range(N)]
    malla(v,f,mat('#ffc93a',.2,me=.95),g); return g
# ================================================================= CÁMARA ACORAZADA
def S_boveda():
    import __main__ as M
    with suelo(): caja(0,2,-.1,20,16,.2,mat('#6a7282',.14,co=.9,me=.3),None,.02)
    P=mat('#5a6478',.35,me=.6,bump=.05,esc=4); caja(0,7,3.6,20,.3,7.2,P); [caja(s*8.4,1,3.6,.3,13,7.2,P) for s in(-1,1)]; G=mat('#8d97aa',.3,me=.8)
    for i in range(12):
        for j in range(5): 
            if abs(-7.4+i*1.35)>2.6: caja(-7.4+i*1.35,6.8,.7+1.2*j,1.2,.10,1.05,G,None,.04); torno([(.12,-.03),(.12,.05)],mat('#d9a441',.25,me=.9),None,-7.4+i*1.35,6.7,.7+1.2*j,n=16).rotation_euler=(1.57,0,0)
    d=vac(0,6.75,2.9); torno([(2.35,-.05),(2.35,.25),(2.15,.35)],mat('#aeb7c6',.22,me=.9),d,n=80).rotation_euler=(1.57,0,0); torno([(1.75,.3),(1.75,.42),(1.6,.48)],mat('#c9d0da',.2,me=.9),d,n=80).rotation_euler=(1.57,0,0)
    [torno([(.16,.3),(.16,.46)],mat('#d9a441',.25,me=.9),d,1.98*math.cos(i*.524),0,1.98*math.sin(i*.524),n=14).__setattr__('rotation_euler',(1.57,0,0)) for i in range(12)]; [caja(0,-.62,0,1.7,.10,.12,mat('#d9a441',.25,me=.9),d,.04,ry=i*1.047) for i in range(3)]
    monton(-5.9,4.2,1.8,1.5,None,3); monton(6.6,1.0,1.1,.8,None,4,120)
    cielo('#1a2030','#2a3348',.5); area(0,-9,6,0,1,1.2,980,6,(1,.95,.88)); punto(-4,1,5.2,240,(1,.88,.6),.3); punto(4.5,1.5,5.4,260,(1,.88,.6),.3)
    with vivo():
        MO=monton(3.4,4.0,2.6,2.7,None,7,420); LS=[(tubo([(-8.2,0,0),(8.2,0,0)],.012,mat('#ff2338',.4,em=22)),y,z,a) for y,z,a in((-.9,.55,.03),(-.6,1.15,-.05),(-1.3,1.75,.06),(-.8,2.35,-.03),(-1.1,2.95,.05),(-1.0,3.6,-.04))]
        CU=vac(0,0,-60); tubo([(0,0,0),(0,0,9)],.022,mat('#23262e',.6),CU); MN=torno([(.16,-.02),(.16,.02)],mat('#ffc93a',.2,me=.95),None,0,0,-60,n=24); AL=[esf(s*3.3,6.7,5.6,.24,mat('#ff2a2a',.3,em=6),None,n=16) for s in(-1,1)]; LR=punto(0,1,5.5,0,(1,.12,.10),.4)
        LX=vac(4.75,-1.55,0); O=mat('#f2b632',.25,me=.9); caja(0,.12,.22,.70,.5,.44,O,LX,.05); caja(0,.36,.75,.70,.12,1.1,O,LX,.06); [esf(s*.32,.36,1.34,.09,O,LX,n=12) for s in(-1,1)]; caja(0,-.05,.46,.58,.4,.06,mat('#a02040',.8),LX,.03); TI=tiza(); LP=vac(0,0,-60); caja(0,0,0,.05,.05,.52,mat('#ffd23f',.5),LP,.01)
        CJ=[torno([(.13,-.017),(.13,.017)],mat('#ffc93a',.2,me=.95),None,0,0,-60,n=16) for _ in range(26)]
    with capa('bola'): bolas(['LU']); BO['LU'].scale=(.27,)*3
    cara=__import__('__main__').CA
    with vivo(): KL=cara.Cara(BO['LU'],'LU')
    with vivo(): g=vac(0,0,0,BO['LU']); torno([(.33,-.03),(.40,-.02),(.40,.03),(.33,.03)],O,g,.34,-1.02,.17,n=30,tap=False).rotation_euler=(1.57,0,0); tubo([(.70,-.95,.1),(.86,-.72,-.4),(.6,-.8,-.75)],.02,O,g); torno([(.62,.74),(.66,.80),(.66,1.02),(.62,1.0)],O,g,n=30); [torno([(.09,1.0),(.0,1.24)],O,g,.63*math.cos(i*1.047),.63*math.sin(i*1.047),0,n=8) for i in range(6)]
    tl,tm,ta,tc,tx=ev('lasers'),ev('moneda'),ev('alarma'),ev('crece'),ev('luxe'); tk=next((m[0] for m in esc.S0['M'] if m[1]=='vuela'),1e9)+.8
    def pose(c,t,o):
        if c=='US':
            if t<tl: o[0][2]+=2.2; o[0][0]+=.12*math.sin(t*1.8); o[2][1]+=.10*math.sin(t*1.8+1)
            elif t<ta:
                u=ss((t-tl)/3.6); k=t-tl; o[0][2]+=2.2-1.95*u; o[0][0]+=.55*math.sin(k*1.9)*(1-u*.6); r=.9; f=.72+.10*math.sin(k*3.7); o[1]=[r/f**.5*(1 if math.sin(k*2.1)>0 else .9),r/f**.5,r*f] if k<3.6 else o[1]; o[2][1]=.55*math.sin(k*2.1)*(1-u)
            elif t>tk and o[0][1]>1.5: pass
        return o
    def anima(t):
        U=M.BO['US'].location; u=ss((t-tc)/4.5); MO.scale=(.35+.65*u,)*3; 
        for i,(o,y,z,a) in enumerate(LS): on=t<ta+.1; o.location=(0,y,z+.10*math.sin(t*1.1+i)) if on else (0,0,-60); o.rotation_euler=(0,a+.05*math.sin(t*.8+i*2),.10*math.sin(t*.6+i))
        CU.location=(U.x,U.y,U.z+.86) if t<ta and not M.BO['US'].get('ho') else (0,0,-60)
        v=t-tm; MN.location=(1.6+.5*max(0,v),-.4,max(.04,1.9*(1-(v/.55)**2)) if v<.55 else .04+.35*abs(math.sin((v-.55)*9))*math.exp(-4*(v-.55))) if 0<v<ta-tm+30 else (0,0,-60); MN.rotation_euler=(1.4*math.exp(-1.5*max(0,v-.55)) if v>0 else 0,v*7*math.exp(-1.2*max(0,v)),0)
        al=ta<t<ta+2.6; LR.data.energy=(700 if al and math.sin(t*9)>0 else 0); [setattr(a,'scale',(.24*(1+.35*abs(math.sin(t*9)) if al else 1),)*3) for a in AL]
        vis=t>tx-.3; LX.location=(4.75,-1.55,0 if vis else -60); o=BO['LU']; o.location=(4.75,-1.60,.49+.27) if vis else (0,0,-60); o.hide_render=not vis; [setattr(h,'hide_render',not vis) for h in o.children_recursive]; o.rotation_euler=(0,.06*math.sin(t*2),-.35*ss((t-tx-.5)/.4)); KL.pon(cara.EX['listo'],(-.6,.4),(0,0),parpa(t))
        for i,c in enumerate(CJ): q=random.Random(i); w=(t*.9+q.random())%1; on=tc-.2<t<tc+5; c.location=(3.4+q.uniform(-1.6,1.6)*(.3+w),4+q.uniform(-1.6,.6)*w,6.5-5.2*w*w) if on else (0,0,-60); c.rotation_euler=(t*7+i,t*5+i,0)
        s=M.BO['CH'].location; LP.location=(s.x-.80,s.y-.45,s.z+.02+.04*math.sin(t*9)) if not M.BO['CH'].get('ho') else (0,0,-60); LP.rotation_euler=(.2,.5+.15*math.sin(t*8),0); con_tiza(M.BO,TI,t)
    CC=__import__('__main__').CA; parpa=lambda t:CC.parpa(t,3)
    def acc():
        with vivo(): g=vac(0,0,0,M.BO['US']); torno([(.93,-.12),(.97,-.05),(.97,.05),(.93,.12)],mat('#15151d',.8),g,n=44).location=(0,0,-.55); esf(0,.02,.72,.72,mat('#1b1c26',.9,bump=.4,esc=20),g,(1,1,.42),24)
    return dict(w=((0,-9.8,2.4),(0,2,1.8),32),cams=dict(lasers=((-3.6,-6.2,1.9),(-.8,-1,1.9),34),monton=((-.6,-5.4,1.6),(2.6,3.2,1.6),30)),estado=lambda t:int(ta<t<ta+2.6 and math.sin(t*9)>0),anima=anima,pose=pose,acc=lambda:(acc(),None)[1],sol=(.2,.4),alt=.05,lado=.42,espejo=(.34,0,3))
# ================================================================= JARDÍN JAPONÉS
def S_jardin():
    import __main__ as M; cielo('#7fb4e8','#ffd9c4',.95); sol(1.0,-.85,3.3,(1,.84,.68),.06); area(2,-12,5,0,0,1.5,430,6,(.85,.88,1))
    with suelo(): ter(lambda x,y:.02*rui(x,y,.8)+(2.2*ss((y-13)/20) if y>13 else 0),'#a9c26a',x=(-40,40),y=(-9,70),n=(90,60),bump=.6,esc=9,var=.12)
    with suelo(): [esf(-4.5+i*.95+.1*math.sin(i*3),-2.2+.25*math.sin(i*1.3),-.02,.40,mat('#9a968e',.85,bump=.5,esc=6),None,(1,.8,.16),16) for i in range(11)]
    monte(0,90,44,24,'#7d8fb8','#ffffff',2,150,1.25); agua('#4a9ab8',.02,(5.4,10.5),.05,.2,1.5,(-12,12))
    for i in range(9): u=-1+i/4; caja(-3.2+2.0*u,7.6,.35+.85*(1-u*u),.56,2.2,.10,mat('#d0402f',.45,co=.4),None,.03,ry=.75*u)
    for s in(-1,1): tubo([(-3.2+2.2*u,7.6+s*1.05,.95+.85*(1-u*u)) for u in[-1+i/4 for i in range(9)]],.06,mat('#d0402f',.45,co=.4)); [caja(-3.2+2.0*u,7.6+s*1.05,.65+.85*(1-u*u),.09,.09,.65,mat('#d0402f',.45,co=.4),None,.01) for u in(-.9,-.45,0,.45,.9)]
    t_=vac(5.0,10.2,0); R=mat('#d0402f',.45,co=.4); [torno([(.20,0),(.16,4.2)],R,t_,s*1.5,0,0,n=16) for s in(-1,1)]; caja(0,0,3.4,3.7,.2,.24,R,t_,.03); caja(0,0,4.25,4.7,.34,.26,mat('#2a2630',.5),t_,.05); caja(0,0,4.05,4.4,.28,.2,R,t_,.03)
    def cerezo(x,y,h,sd):
        q=random.Random(sd); tubo([(x,y,0),(x+.15,y,h*.3),(x-.1,y,h*.55)],.14*h/4,mat('#5a3a30',.9,bump=.6)); [tubo([(x-.05,y,h*.4),(x+math.cos(a)*h*.18,y+math.sin(a)*.3,h*.62),(x+math.cos(a)*h*.30,y+math.sin(a)*.5,h*.80)],.06*h/4,mat('#5a3a30',.9)) for a in(.2,1.2,2.2,3.0)]; m=[mat(c,.9,bump=.7,esc=12,var=.12) for c in('#ffb7cf','#ffcfe0','#ff9fc0')]
        [esf(x+q.uniform(-.36,.36)*h,y+q.uniform(-.25,.25)*h,h*q.uniform(.62,.98),h*q.uniform(.12,.20),m[i%3],None,(1,1,.8),18) for i in range(16)]
    cerezo(-6.6,3.6,5.2,1); cerezo(6.8,4.4,5.6,2); cerezo(-1.6,12.2,5.0,3); cerezo(9.6,10,5.2,4); cerezo(-9.8,9,5.4,5)
    for x,y in((-4.2,3.2),(4.3,3.0)): g=vac(x,y,0); S_=mat('#a8a49a',.9,bump=.5,esc=8); torno([(.34,0),(.30,.12),(.14,.18),(.12,.85),(.32,.95),(.32,1.02)],S_,g,n=24); caja(0,0,1.22,.42,.42,.36,mat('#ffdf9a',.5,em=2.5),g,.02); torno([(.52,1.40),(.30,1.56),(.08,1.72),(.05,1.84)],S_,g,n=8,liso=False)
    with vivo():
        ME=vac(0,-1.1,0); caja(0,0,.42,1.9,.8,.08,mat('#7a3a26',.3,co=.7),ME,.03); [caja(a*.8,b*.3,.2,.09,.09,.4,mat('#5a2a1c',.5),ME,.01) for a in(-1,1) for b in(-1,1)]; BW=vac(.52,-.05,.46,ME); torno([(.12,0),(.14,.04),(.27,.20),(.30,.30),(.28,.30),(.13,.08)],mat('#2f5a8a',.2,co=.8),BW,n=34); torno([(.27,.24),(.01,.25)],mat('#e8b05a',.2,co=.8),BW,n=30); [esf(.10*math.cos(i*2.1),.10*math.sin(i*2.1),.26,.045,mat(['#58b05a','#fff4e2','#ff7a5a'][i],.5),BW,(1,1,.5),10) for i in range(3)]
        PA=vac(-.45,0,.46,ME); torno([(.36,0),(.40,.04),(.36,.05)],mat('#ffffff',.2,co=.8),PA,n=34); [torno([(.29,.05+.075*k),(.31,.085+.075*k),(.29,.12+.075*k)],mat(['#e0a860','#d8984e'][k%2],.7),PA,.015*math.sin(k*2),.01*math.cos(k*3),0,n=30) for k in range(12)]; caja(.02,0,1.0,.14,.14,.06,mat('#ffe27a',.4),PA,.02); tubo([(0,0,1.0),(.02,0,1.25)],.012,mat('#ff5a7a',.4),PA); BE=esf(.02,0,1.30,.06,mat('#fff0a0',.4,em=20),PA,n=10); CHI=Part(16,mat('#ffe27a',.4,em=12),'o')
        SO=vac(0,0,-60); b2=torno([(.12,0),(.14,.04),(.27,.20),(.30,.30),(.28,.30),(.13,.08)],mat('#2f5a8a',.2,co=.8),SO,n=34); torno([(.27,.24),(.01,.25)],mat('#e8b05a',.2,co=.8),SO,n=30); VP=[esf(0,0,-60,.08,mat('#ffffff',1,em=.35),None,n=10) for _ in range(5)]
        PT=Part(60,mat('#ffc3d8',.8,em=.1),'q'); VA=Vaca(60,0,0,0,1.0); VJ=[vac(0,0,-60) for _ in range(3)]; TI=tiza(); MET=vac(6.4,1.2,0); [torno([(.05,0),(.05,2.1)],mat('#d0402f',.5),MET,0,s*1.1,0,n=10) for s in(-1,1)]; caja(0,0,2.2,.08,2.5,.5,mat('#ffffff',.6),MET,.03); BS=vac(0,0,-60); tubo([(0,0,0),(0,0,.95),(.10,0,1.05),(.2,0,.95)],.035,mat('#7a5532',.6),BS)
    with capa('bola'): bolas(['J1','J2'])
    CC=__import__('__main__').CA
    with vivo(): KJ={c:CC.Cara(BO[c],c) for c in('J1','J2')}
    with vivo():
        for c in('J1','J2'):
            g=vac(0,0,0,BO[c]); w=mat('#ffffff',.95,bump=.8,esc=24); [esf(k*.36,-.90,.55,.16,w,g,(1.5,.6,.55),14) for k in(-1,1)]; [esf(k*.17,-.98,-.12,.14,w,g,(1.4,.5,.6),14) for k in(-1,1)]
            if c=='J1': [esf(.12*(i-1),-.86,-.62-.10*(i==1),.17,w,g,(.8,.6,1.4),12) for i in range(3)]
    fg=next(a for a,z in esc.S0['C'] if a>esc.ev('gimnasia')+.3)-.01
    tg,tm,ta,tc,tv,ts=ev('gimnasia'),ev('mesa'),ev('abuelo'),ev('corre'),ev('vaca3'),ev('sopa')
    def pose(c,t,o):
        s=math.sin((t-tg)*2.4)*(tg-.6<t<tg+3.4)
        if s and c in('JP','US'): o[2][1]+=.42*(s if c=='JP' else math.sin((t-tg)*2.4-1.3)*1.2); o[0][0]+=.14*s
        if c=='US' and tc<=t: 
            q=t-tc
            if q<2.0: o[0]=[-3.0+2.4*eo(q/2),.6,o[0][2]+.25*abs(math.sin(q*9))]; o[2][1]+=.2
            elif t<ev('vaca3')+2.2: o[0]=[-.75,.3,o[0][2]-.10]; o[2][0]=-.62; o[1]=[o[1][0]*1.05,o[1][1]*1.05,o[1][2]*.92]
        return o
    def viejo(c,x,y,r,t,ry=0,rz=0,vis=True):
        o=BO[c]; o.location=(x,y,r) if vis else (0,0,-60); k=1+.02*math.sin(t*2.4+len(c)); o.scale=(r,r,r*k); o.rotation_euler=(0,ry,rz); o.hide_render=not vis; [setattr(h,'hide_render',not vis) for h in o.children_recursive]; KJ[c].pon(CC.EX['feliz'],(-.5 if x>-1 else .4,.1),(0,0),.55)
    def anima(t):
        s=math.sin((t-tg)*2.4-.4)
        if tg-.6<t<fg: viejo('J1',-3.6,1.9,.66,t,.42*s); viejo('J2',3.6,1.9,.66,t,.42*s)
        elif ta<=t<tc: u=eo((t-ta)/1.1); viejo('J1',6-3.2*u,-.35,.66,t,0,-.3); viejo('J2',0,0,.6,t,vis=False)
        elif tc<=t<tc+2.0: q=t-tc; viejo('J1',-2.6+9.6*ss(q/.75) if q<.9 else 7.1,1.5,.66,t,.25*(q<.8)); viejo('J2',0,0,.6,t,vis=False)
        elif tc+2.0<=t<tv: viejo('J1',7.1-3.9,1.5,.66,t,0,-.35); viejo('J2',0,0,.6,t,vis=False)
        elif tv<=t<tv+2.4: q=t-tv; viejo('J2',-7+6.4*q,1.6+.0,.62,t,.3); BO['J2'].location.z=.62+.25*abs(math.sin(t*11)); viejo('J1',0,0,.6,t,vis=False)
        else: viejo('J1',0,0,.6,t,vis=False); viejo('J2',0,0,.6,t,vis=False)
        o=BO['J1']; BS.location=(o.location.x-.72,o.location.y-.35,0) if ta<=t<tc else (0,0,-60)
        VA.pon(t,-9.2+6.4*(t-tv),2.5,0,0,True,1.4) if tv<=t<tv+2.4 else VA.pon(t,60,0,0,0)
        ME.location=(0,-1.1,0 if tm-.6<t<ta-.05 else -60); BE.scale=(.06*(1+.4*math.sin(t*31)),)*3
        on=tm-.6<t<ta-.05; CHI.pon(lambda i:((-.43+.35*math.sin(i*2.4+t*9)*((t*2+i*.13)%1),-1.1+.2*math.cos(i*3),1.76+.5*((t*2+i*.13)%1)*math.cos(i*1.7)),.018,0,1.) if on else None)
        a,b=M.BO['JP'].location,M.BO['US'].location; w=ss((t-ts-.15)/.7); SO.location=(a.x-.7+(b.x+.62-a.x+.7)*w,-1.0,.42+.35*math.sin(w*3.14)) if t>ts else (0,0,-60)
        for i,v in enumerate(VP): q=(t*.6+i*.2)%1; v.location=(SO.location.x+.06*math.sin(t*3+i*2),SO.location.y,SO.location.z+.35+.8*q); v.scale=(.03+.05*q,)*3
        MET.location=(4.6,1.2,0 if tc-.1<t<tc+2 else -60)
        PT.pon(lambda i:(((i*1.7+t*(.5+.1*(i%4))+.4*math.sin(t+i))%18-9,-3+(i*.83)%9,5-((t*(.5+.05*(i%5))+i*.31)%5)),.055,t*2+i,t*1.7+i)); con_tiza(M.BO,TI,t)
    return dict(w=((0,-9.6,2.1),(0,2,1.6),32),cams=dict(carrera=((1.4,-8.6,1.7),(1.6,1.2,1.35),30),vaca3=((0,-8.4,1.9),(0,1.6,1.4),32)),anima=anima,pose=pose,sol=(1.0,.7))
# ================================================================= ARENA DE NOCHE
def S_noche():
    import __main__ as M; A=arena(noche=True,taza_=False,podio=False)
    for x in(-4.6,4.6): torno([(.14,0),(.12,2.2)],mat('#8a5a34',.8,bump=.4),None,x+0*3,3.4,0,n=14)
    with vivo():
        FO=[]
        for x,z,c in((-5.2,5.4,(1,.86,.6)),(5.2,5.4,(1,.86,.6)),(0,6.2,(1,.93,.8))): l=area(x,2.5,z,x*.15,-.8,.4,0,1.2,c); b=esf(x,3.4,z+.2,.30,mat('#fff0c8',.4,em=.01),None,n=16); FO.append(l)
        bb=[esf(x,3.2,z+.2,.34,mat('#fff0c8',.4,em=30),None,n=16) for x,z in((-5.2,5.4),(5.2,5.4),(0,6.2))]
        HA=vac(0,.0,-60); [torno([(.08,0),(.08,2.3)],mat('#8a5a34',.8),HA,1.4+s*1.45,.35,0,n=12) for s in(-1,1)]; N=14; v=[];f=[]
        for j in range(5):
            for i in range(N+1): u=i/N; w=-1+j/2; v.append((-.0+2.8*u,.35+.62*w,1.35-.85*math.sin(math.pi*u)+.25*w*w))
        for j in range(4):
            for i in range(N): f.append((j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i))
        malla(v,f,mat('#e0483a',.9,bump=.6,esc=30),HA,True); TX=tiza()
    L=[ev('luz1'),ev('luz2'),ev('luz3')]; te,tc,th=ev('empuja'),ev('corre2'),ev('hamaca')
    def pose(c,t,o):
        if c=='ES' and th<=t: r=.85; o=[[1.4,.32,.52+r*.95],[r]*3,[0,.18+.05*math.sin(t*1.3),-.2]]
        if c in('US','CN') and tc<=t<th-.05: o[0][2]+=.16*abs(math.sin(t*(11 if c=='US' else 5))); o[2][1]+=.20; o[0][0]+=.12*math.sin(t*3+(c=='CN'))
        return o
    def anima(t):
        A['pon'](t); con_tiza(M.BO,A['ti'],t); TX.location=(0,0,-60)
        for i in range(3): k=0 if t<L[i] else 1 if t-L[i]>.22 or int((t-L[i])*40)%2 else .3; FO[i].data.energy=620*k; bb[i].location.z=((5.6,5.6,6.4)[i]) if k>.2 else -60
        HA.location=(0,-.03,0 if th-.02<t<th+8 and not (BO['ES'].get('ho')) else -60)
    return dict(estado=lambda t:tuple(0 if t<a else 1 if t-a>.22 or int((t-a)*40)%2 else .3 for a in L),espejo=(.12,.03,6),w=((0,-9.8,2.6),(0,2.4,2.0),32),cams=dict(empuja=((1.2,-6.4,1.7),(1.6,-.4,1.35),34),corre2=((-1.5,-6.4,1.2),(-1.55,-1.6,1.05),40),hamaca=((0,-5.6,1.6),(0,0,1.15),36),grupo=((0,-6.0,1.5),(0,-.2,1.05),36)),anima=anima,pose=pose,sol=(.5,.6))
# ================================================================= GIMNASIO
def S_gimnasio():
    import __main__ as M; m1,m2=mat('#d9a566',.22,co=.8,bump=.06,esc=5,var=.06),mat('#cf9958',.22,co=.8,bump=.06,esc=5,var=.06)
    with suelo(): [caja(-9.8+i*.7,2,-.05,.69,18,.1,(m1,m2)[i%2],None,.004) for i in range(29)]
    [caja(0,y,.004,18,.07,.008,mat('#ffffff',.5),None,0) for y in(-2.6,4.6)]; torno([(2.0,.002),(2.0,.01),(1.92,.01),(1.92,.002)],mat('#d5303a',.5),None,0,1,0,n=70,tap=False)
    P=mat('#e8ddca',.9,bump=.1,esc=20,var=.03); caja(0,9.6,4,21,.3,8,P); [caja(s*9.9,2,4,.3,18,8,P) for s in(-1,1)]; caja(0,9.4,1.0,20,.1,2.0,mat('#2456b8',.6),None,.02)
    for k in range(3): 
        with suelo(): caja(0,5.6+k*1.0,.45+.55*k,15,1.0,.9+1.1*k,mat(['#c9c2b6','#bdb5a8','#b0a798'][k],.7),None,.03)
    for i in range(6): caja(-7.5+i*3,9.35,6.0,1.9,.08,1.3,mat('#dff0ff',.3,em=1.2),None,.02)
    for i in range(12): malla([(-8.8+i*1.6-.5,9.2,4.9),(-8.8+i*1.6+.5,9.2,4.9),(-8.8+i*1.6,9.2,3.9)],[(0,2,1)],mat(CB[i%5],.8))
    [caja(s*7.8,-1.5,.12,2.6,1.7,.24,mat('#2456b8',.8,bump=.2),None,.08) for s in(1,)]
    cielo('#30343e','#4a4f5c',.6)
    with vivo():
        LL=[area(x,-6 if i==0 else 1,7.6,0,1.5,.6,0,4,(1,.96,.90)) for i,x in enumerate((0,-5,5))]; LS=area(0,-1.2,7.4,0,-.4,.6,0,.8,(1,.94,.82))
        PE=vac(0,0,-60); torno([(.05,-1.9),(.05,1.9)],mat('#c9d0da',.2,me=.9),PE,n=12).rotation_euler=(0,1.57,0); [torno([(.62-.1*j,-.09),(.62-.1*j,.09)],mat(['#d5303a','#2456b8'][j],.4,co=.5),PE,s*(1.35+.2*j),0,0,n=34).__setattr__('rotation_euler',(0,1.57,0)) for s in(-1,1) for j in(0,1)]
        PO=vac(0,0,-60); caja(0,0,1.0,1.7,.7,.5,mat('#8a4a2a',.6,co=.3),PO,.16); [tubo([(a*.6,b*.2,.8),(a*.8,b*.42,0)],.05,mat('#c9d0da',.3,me=.8),PO) for a in(-1,1) for b in(-1,1)]
        PU=vac(-8.0,4.7,0); caja(0,0,1.6,.16,2.6,3.2,mat('#d5303a',.5,co=.4),PU,.04) if 0 else None; DO=[vac(5.0+s*1.05,5.02,0) for s in(-1,1)]; [caja(-s*.52,-.02,1.25,1.02,.10,2.5,mat('#d5303a',.5,co=.4),d,.04) for d,s in zip(DO,(-1,1))]
        MD=[]; O=mat('#ffc93a',.2,me=.95); AG_=mat('#dfe4ea',.2,me=.95); BZ=mat('#d08a4a',.25,me=.9)
        for i in range(210): MD.append(torno([(.20,-.028),(.23,-.02),(.23,.02),(.20,.028),(.17,.018)],(O,O,AG_,BZ)[i%4],None,0,0,-60,n=18))
        TI=tiza(); LZ=Confeti(20)
    H_={}
    def acc():
        with vivo():
            H_['c']=cinta(M.BO['US'],.52); g=vac(0,0,0,M.BO['NO']); m=mat('#e0483a',.35,co=.6); [caja(s*.42,-.1,-1.0,.20,3.0,.05,m,g,.02) for s in(-1,1)]; [tubo([(s*.42,-1.6,-1.0),(s*.42,-1.85,-.92),(s*.42,-1.95,-.76)],.05,m,g) for s in(-1,1)]; [tubo([(s*1.12,-.1,.1),(s*1.2,.25,-1.05)],.03,mat('#23262e',.5),g) for s in(-1,1)]; gorro(M.BO['NO'],'#2456b8')
    tl,tp,tq,tm,ta=ev('luces'),ev('pesas'),ev('potro'),ev('medallas'),ev('avalancha'); q=random.Random(8)
    RM=[(q.gauss(1.2,2.3),q.uniform(-1.9,3.2),q.uniform(0,1.6),q.uniform(0,6.28),q.uniform(-.5,.5)) for _ in MD]
    def pose(c,t,o):
        g=0
        if c in('RU','CA') and o[0][1]>4: o[0][1]=5.7; o[0][2]+=.92
        if tp<=t<ta:
            if c=='US' and t<tq: u=t-tp; o[0]=[-1.0,-.2,.9*(1-.10*abs(math.sin(u*5)))]; o[1]=[.9*1.05,.9*1.05,.9*(1-.10*abs(math.sin(u*5)))]
            if c=='NO' and t<tq: w=((t-tp)%1.3)/1.3; d=1 if int((t-tp)/1.3)%2 else -1; o[0]=[d*(-6+12*w),.5 if d>0 else -1.7,o[0][2]+.02]; o[2]=[0,d*.18,d*.25]
            if c=='US' and tq<=t<tq+2.5: w=((t-tq)%1.25)/1.25; o[0]=[-3.8+7.2*w,.1,.9+4*1.75*w*(1-w)]; o[2][1]=6.283*ss(w)
            if c=='NO' and tq<=t<tq+2.5: w=((t-tq+.1)%1.25)/1.25; o[0]=[4.5-9*w,.1 if 0 else -.1,.52]; o[1]=[.95,.8,.50]; o[2]=[0,-.1,-.2]
        if c=='NO' and t>ta+2: a=t*1.6; o[0][0]=1.9+.9*math.sin(a); o[0][1]=.4+.5*math.cos(a); o[0][2]+=.35+.12*math.sin(a*2); o[2][1]=.22*math.cos(a)
        if c=='US' and t>ta+2: o[0][2]+=.18
        return o
    def anima(t):
        on=float(t>=tl+.05); LS.data.energy=420*(1-on)+120*on; LL[0].data.energy=720*on; LL[1].data.energy=LL[2].data.energy=300*on; 
        if H_: H_['c'].location=(0,0,.52); H_['c'].scale=(.02,.02,.02) if t<tl+3.6 else (1,1,1)
        u=t-tp; PE.location=(-1.0,-.45,2.05+.35*abs(math.sin(u*5))-.0) if 0<=u and t<tq else (0,0,-60); PE.rotation_euler=(0,.08*math.sin(t*6),0); PO.location=(0,.1,0) if tq<=t<tq+2.5 else (0,0,-60)
        for d,s in zip(DO,(-1,1)): d.rotation_euler=(0,0,s*1.9*ss((t-ta+.1)/.35))
        for i,m in enumerate(MD):
            x,y,d,a,b=RM[i]
            if i==0 and tm<=t<ta: w=(t-tm)/1.6; m.location=(5.0-3.4*w,4.6-3.0*w,.24); m.rotation_euler=(1.57,-t*9,.7); continue
            v=(t-ta-d*.9)/1.0
            if v<0: m.location=(0,0,-60); continue
            h=max(.03,.75*math.exp(-((x-1.4)/2.0)**2-((y-1.0)/1.7)**2)*(i/210)+.04*(i%4)); w=min(1,v); m.location=(5.0+(x-5.0)*eo(w),4.7+(y-4.7)*eo(w),h+1.9*(1-w)*(.3+w)*1.4); m.rotation_euler=(a*2*(1-w)+b,b+4*(1-w),a)
        LZ.pon(t,ta+3.2 if t>ta else 1e9); con_tiza(M.BO,TI,t)
    return dict(estado=lambda t:int(t>=tl+.05),w=((0,-9.8,2.4),(0,2,1.7),32),cams=dict(oscuro=((0,-5.0,1.5),(0,-.4,1.0),40),pruebas=((0,-9.0,2.0),(0,0,1.6),34),puerta=((1.0,-7.0,2.1),(3.4,4,1.2),32),grada=((-1.2,-1.6,2.6),(-1.2,5.6,2.0),36)),anima=anima,pose=pose,acc=lambda:(acc(),None)[1],sol=(.15,.45),alt=.05,espejo=(.22,0,5))
