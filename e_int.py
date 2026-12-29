from util import *
K=sys.argv[1]
if K=='26':   # el salón de Reino Unido
    cuarto(13,9,4.6,'#4f7a6a','#8a5a34',rayas='#5a8a78'); ventana(-3.6,2.5,1.5,2.0); ventana(3.8,2.5,1.5,2.0); cuadro(1.7,2.9,1.0,1.2,col='#a9d4ee'); caja(1.7,3.44,2.55,1.0,.02,.5,mat('#6fae48',.8),None,0); esf(1.95,3.43,3.2,.13,mat('#ffc83a',.6),None,(1,.15,1),24); esf(1.45,3.44,2.80,.28,mat('#4f8f3a',.8),None,(1.2,.1,.8),24); 
    g=vac(0,3.3,0); caja(0,0,.9,2.4,.6,1.8,mat('#d8cfc0',.7,bump=.2),g,.04); caja(0,-.28,.62,1.3,.2,1.15,mat('#1a1418',.9),g,.02); caja(0,-.05,1.86,2.8,.8,.14,mat('#8a5a34',.4,co=.4),g,.03); [llama(esf(-.3+.2*i,-.30,.30+.10*(i%2),.17,mat(['#ff4a00','#ff9a00'][i%2],.6,em=.75),g,(1,.6,1.5),24)) for i in range(4)]; punto(0,2.6,.7,120,(1,.55,.22),.3)
    torno([(2.3,0),(2.3,.03)],mat('#a33a3a',.95,bump=.4,esc=30),None,0,-.2,0,n=60); torno([(1.9,.03),(1.9,.035)],mat('#e0c070',.95,bump=.3,esc=30),None,0,-.2,0,n=60)
    b=mat('#7a2f3a',.55,co=.2,bump=.1,esc=12); G=vac(-1.35,.35,0); caja(0,0,.36,1.9,1.5,.5,b,G,.14); caja(0,.72,1.15,1.95,.45,1.9,b,G,.18); [caja(s*.98,-.05,.72,.36,1.5,.62,b,G,.14) for s in(-1,1)]
    mesa(.65,-.55,.8,.7,.55,'#6a4226'); lampara(3.2,.8,3.0)
    fin_decorado(); reparto(gb=(-1.35,.05,.55),us=(5,-.2)); TZ=grupo(taza3,'#ffffff'); MU=grupo(lambda g:maleta('#e8604c',g)); PU=[esf(0,0,-90,.12,mat('#ffffff',1,em=.2),None,n=12) for _ in range(6)]
    W=[((.2,-7.2,1.9),(.1,.4,1.15),30)]; CAM={'p10':[(0,((-.9,-4.6,1.65),(-1.05,.1,1.35),42))],'p11':((.4,-6.6,1.7),(.2,.2,1.1),34)}
    def FX(c,t,w):
        if c=='us': g=t-T0('p11')+.5; w['x']=-3.1*ss(g/.45); w['salta']+=.6*max(0,math.sin(math.pi*cl(g/.45)))*(g<.45); w['gira']=-.35; w['mira']=(.4*math.sin(t*3),.4)
        if c=='gb': 
            if t<T0('p11')-.4: w['mira']=(.9,.1); w['cab']=0; w['x']=0
            else: w.update(sm=-.6,cej=(1,-.4),ojo=1.25,mira=(.9,.1),x=.02*math.sin(t*38))
    def pinta(t):
        actua(t,K,FX); TZ.location=(-.62+.012*math.sin(t*38),-.62,1.02); TZ.scale=(1.7,)*3; x,y=ACT['us'].xt; MU.location=(x+1.05,y-.1,0) if t>T0('p11')-.5 else (0,0,-90)
    SAC.append((T0('p11')-.05,14))
elif K=='4':   # taller
    cuarto(17,11,5.2,'#e6b98a','#a9713f',luz_=(1,.90,.76)); ventana(-4.6,2.9,2.0,2.4); ventana(4.6,2.9,2.0,2.4)
    q=random.Random(5); E_c=['#e0392b','#2f7fe0','#ffd23f','#2fa05a','#ffffff','#7a5ae0','#ff7a3a','#ff7ad0']
    caja(0,3.35,2.55,4.6,.5,.09,mat('#7a4a2a',.5),None,.02); caja(0,3.35,1.65,4.6,.5,.09,mat('#7a4a2a',.5),None,.02)
    for j,z in enumerate((1.86,2.76)):
        for i in range(11): o=torno([(.19,-.24),(.19,.24)],mat(E_c[(i*3+j)%8],.85,bump=.2,esc=20),None,-2.05+i*.41,3.3,z,n=20); o.rotation_euler=(1.57,0,0)
    for x in(-6.2,6.2): g=vac(x,1.6,0); mesa(0,0,1.8,1.0,.8,'#8a5a34',p=g); m=mat('#22252e',.3,co=.8); caja(-.1,0,.95,1.1,.34,.16,m,g,.05); caja(.32,0,1.22,.26,.30,.5,m,g,.07); caja(-.08,0,1.44,.95,.26,.22,m,g,.09); caja(-.46,0,1.22,.12,.12,.4,m,g,.03); torno([(.16,-.04),(.16,.04)],mat('#c9d0da',.3,me=.8),g,.56,0,1.42,n=24).rotation_euler=(0,1.57,0)
    for i in range(26): x,y=q.uniform(-7,7),q.uniform(-1.2,3); caja(x,y,.015,q.uniform(.2,.5),q.uniform(.1,.3),.02,mat(q.choice(E_c),.9),None,0,rz=q.uniform(0,3))
    lampara(-2.4,.6,4.3); lampara(2.4,.6,4.3); caja(0,2.2,.44,8.8,1.3,.88,mat('#a9713f',.45,co=.3,bump=.1),None,.04)
    fin_decorado(); reparto(fr=(-4.2,.3),it=(-2.5,-.2),de=(-.8,.35),jp=(.8,-.35),br=(2.45,.2),us=(4.3,.35),mx=(-3.4,2.0,.9),ar=(-1.65,2.0,.9),es=(1.65,2.0,.9),ch=(3.35,2.0,.9),co=(0,2.0,.9))
    # telas que sostienen
    TE=[]
    def tela(cols,ver,w=1.15,h=.75):
        g=vac(0,0,-90); n=len(cols)
        for i,c in enumerate(cols): (caja(-w/2+(i+.5)*w/n,0,0,w/n,.04,h,mat(c,.8,bump=.15,esc=25),g,.0) if ver else caja(0,0,h/2-(i+.5)*h/n,w,.04,h/n,mat(c,.8,bump=.15,esc=25),g,0))
        return g
    TF,TI_,TD=tela(['#2347a0','#ffffff','#e0303a'],1),tela(['#2fa05a','#ffffff','#e0303a'],1),tela(['#17171d','#e0303a','#ffc83a'],0); TJ=tela(['#ffffff'],0); o=torno([(.23,-.03),(.23,.0)],mat('#d8263a',.7),TJ,0,0,0,n=40); o.rotation_euler=(1.57,0,0)
    TB=vac(0,0,-90,TJ); TB.location=(0,-.05,0); [caja(0,-.02-.004*k,0,.50-.02*k,.01,.50-.02*k,mat('#ffd23f',.6),TB,0,ry=.785) for k in range(1)]; [esf(.16*math.cos(i),-.05,.16*math.sin(i),.035,mat('#ffffff',.5,em=.4),TB,n=8) for i in range(6)]; caja(0,-.045,-.02,.42,.012,.07,mat('#2fa05a',.6),TB,0,ry=-.2)
    ES=[estrella(.16,mat('#ffd23f',.4,em=.5)) for _ in range(26)]
    # la bandera de todos
    BG=vac(0,0,-90); N1,N2=26,9; me_=[]
    for i in range(N1): 
        for j in range(N2): me_.append(caja(-6.5+i*.5+.25,0,j*.4+.2,.51,.05,.41,mat(q.choice(E_c+['#17171d','#23407a','#f0b030']),.8,bump=.12,esc=22),BG,0))
    esf(-2.2,-.1,1.9,.62,mat('#ffc22e',.5,em=.4),BG,(1,.18,1),30); [caja(-2.2+.86*math.cos(a),-.06,1.9+.86*math.sin(a),.34,.05,.10,mat('#ffc22e',.5,em=.3),BG,.01,ry=-a) for a in [k*math.pi/6 for k in range(12)]]; [esf(-2.2+s*.2,-.2,2.0,.06,mat('#3a2010',.5),BG,(1,.4,1.4),10) for s in(-1,1)]; tubo([(-2.42,-.2,1.75),(-2.2,-.21,1.62),(-1.98,-.2,1.75)],.03,mat('#3a2010',.5),BG)
    g=vac(1.6,-.12,1.9,BG); mm=mat('#8a5a2a',.6); esf(0,0,0,.34,mm,g,(1,.35,1.3),20); esf(.05,-.02,.52,.2,mat('#f4efe0',.6),g,(1,.6,1),16); caja(.24,-.06,.50,.20,.08,.09,mat('#ffb52e',.4),g,.02); [malla([(s*.25,0,.2),(s*1.15,0,.65),(s*1.2,0,.15),(s*.8,0,-.1),(s*.25,0,-.25)],[(0,1,2,3,4) if s>0 else (4,3,2,1,0)],mm,g) for s in(-1,1)]
    MGA=[esf(0,0,-90,.075,mat('#ff7fa6',.7),None,(1.6,1,.7),10) for _ in range(8)]
    DI=rot3('DÍA 2',1.0,'#d8263a')
    W=[((0,-9.0,2.6),(0,.9,1.25),27),((-3.4,-6.4,1.9),(-2.0,.8,1.1),32),((3.2,-6.4,1.9),(2.0,.8,1.1),32)]
    CAM={'d1':((.4,-9.2,2.6),(0,.9,1.4),28),'d2':((-4.6,-4.6,1.5),(-4.2,0,.95),40),'d3':((-2.2,-5.0,1.5),(-2.4,-.3,.95),42),'d4':((-1.2,-4.6,1.55),(-.85,.1,.95),42),'d5':((1.1,-5.0,1.5),(.85,-.5,.95),42),'d6':((1.5,-5.4,1.6),(1.7,-.1,1.0),38),'d7':((.5,-4.6,1.4),(.75,-.4,.9),44),'d8':((4.7,-5.2,1.6),(4.3,.2,1.1),38),'d9':((0,-9.4,2.8),(0,.9,1.4),28),'d10':((-3.4,-5.5,2.0),(-2.6,1.0,1.3),34),'d11':((-1.0,-5.4,2.0),(-1.9,.8,1.6),34),'d12':((1.5,-11.5,3.4),(0,2,2.1),26),'d13':((1.9,-5.0,1.9),(1.6,1.6,1.1),40),'d14':((0,-9.2,3.0),(0,1.0,1.1),29),'d15':((3.6,-4.4,1.5),(3.3,1.4,.8),40),'d16':((-.4,-4.6,1.5),(0,1.6,.8),38),'d17':((-2.2,-5.0,1.5),(-2.4,-.3,.95),42),'d18':((.6,-9.0,2.2),(0,1.0,1.25),29)}
    tb=T0('d9')+.8; tm=T1('d13')+.1
    def FX(c,t,w):
        if t>tb and t<tm: w['salta']+=.12*abs(math.sin(t*6+ACT[c].f*3)); w['sm']=max(w['sm'],.6)
        if c=='jp' and t>T0('d6') and t<T0('d8'): w['cab']=.12*(t>T0('d7'))
        if t>=tm+.3 and c in('fr','it','de','jp','br','us'): w['y']=-1.05 if c!='jp' else -.95
    def pinta(t):
        actua(t,K,FX)
        for g,c,i in((TF,'fr','d2'),(TI_,'it','d3'),(TD,'de','d4'),(TJ,'jp','d5')):
            A=ACT[c]; s_=ss((t-T0(i)+.25)/.35)*(t<tb); x,y=A.xt; g.location=(x+.05,y-1.12,.06+.20*s_+.012*math.sin(t*3+A.f)) if s_>.01 else (0,0,-90); g.rotation_euler=(-.12,.05*math.sin(t*2.6+A.f),.06*math.sin(t*2)); g.scale=(max(.01,.66*s_),)*3
        TB.scale=(max(.01,mue(t-T0('d6')-.6,2.2,7)),)*3
        for i,o in enumerate(ES): u=t-T0('d8')-.4-.05*i; X=4.3+math.sin(i*2.4)*1.6; o.location=(X,-.6-.02*i,max(.06,3.6-3.6*(u*.9)**2)) if 0<u and t<T1('d8')+.6 else (0,0,-90); o.rotation_euler=(0,t*2+i,0)
        if tb<t<tm: u=ss((t-tb)/2.4); BG.location=(0,2.9-1.6*0,-3.7+5.1*u); BG.rotation_euler=(.05*math.sin(t*1.5),0,0); [setattr(o.location,'y',.12*math.sin(t*3+(k//N2)*.5)) for k,o in enumerate(me_)]
        elif t>=tm: BG.location=(0,-1.0,.95); BG.rotation_euler=(-1.52,0,0); BG.scale=(.82,.62,.55); [setattr(o.location,'y',.02*math.sin((k//N2)*.9)) for k,o in enumerate(me_)]
        else: BG.location=(0,0,-90)
        for i,o in enumerate(MGA): o.location=(-.6+.16*i,-.55-.08*(i%3)+.0,1.02+.05*abs(math.sin(t*6+i))) if t>T0('d16')-.2 else (0,0,-90)
        pop(DI,t,T0('d1')+.1,(0,.6,3.35),1.,T1('d1')+.1,(math.pi/2,0,.04*math.sin(t*3)))
    SAC.append((tm+.25,16))
elif K=='5':   # sala de conciertos
    cuarto(18,12,7.5,'#3a1a2c','#8a5a34',zoc='#c99a3a',y0=4.6,luz_=(1,.84,.62),e=430); RJ=mat('#b01c2c',.85,bump=.2,esc=14,var=.08)
    for s in(-1,1): [esf(s*(5.2+.42*k),3.6-.12*(k%2),3.6,1,RJ,None,(.26,.24,4.0),16) for k in range(8)]
    [esf(-7.6+.62*k,3.4,6.7-.35*math.sin(k*1.05)**2,1,RJ,None,(.36,.26,.95),16) for k in range(26)]; [esf(-4.5+.62*k,4.3,3.4,1,mat('#6a1020',.9),None,(.33,.10,3.6),14) for k in range(16)]
    for r,z,y in((0,.95,2.9),(1,1.4,4.0)): caja(0,y,z/2,12,1.2,z,mat('#a9713f',.4,co=.4,bump=.1),None,.03)
    LA=vac(0,.8,5.6); mo=mat('#e0b050',.3,me=.9); [esf(1.3*math.cos(a),1.3*math.sin(a),.2,.09,mat('#ffd98a',.4,em=16),LA,(1,1,1.6),10) for a in [k*.52 for k in range(12)]]; tubo([(1.3*math.cos(a),1.3*math.sin(a),0) for a in [k*2*math.pi/24 for k in range(26)]],.05,mo,LA)
    area(0,-2,7,0,1,0,520,3,(1,.86,.62)); cajon=vac(3.4,-.5,0); caja(0,0,.16,1.2,1.0,.32,mat('#7a2f2a',.5,co=.4),cajon,.03)
    fin_decorado(); reparto(it=(-3.9,.2),es=(-2.0,-.1),fr=(-5.3,1.2),ar=(-.2,.15),jp=(1.5,-.05),de=(-3.0,2.9,.95),gb=(-1.2,2.9,.95),mx=(.6,2.9,.95),cl=(2.4,2.9,.95),co=(4.9,1.0),br=(6.2,.3),ch=(3.4,-.55,.32))
    def tambor(g,c,r=.60,h=.42): torno([(r,0),(r,h)],mat(c,.4,co=.5),g,n=40); [torno([(r+.03,z),(r+.05,z+.04),(r+.03,z+.08)],mo,g,n=40) for z in(0,h-.08)]; torno([(r-.01,h),(.01,h+.01)],mat('#fff6e4',.7),g,n=40)
    TA=[grupo(tambor,c) for c in('#e0392b','#2f7fe0','#ffc83a')]; NO=[]
    for i in range(16): g=vac(0,0,-90); m=mat(['#ffd23f','#ff7ad0','#6ad0ff','#8aff8a'][i%4],.4,co=.4,em=.4); esf(0,0,0,.12,m,g,(1.25,.6,1),14); caja(.12,0,.26,.04,.05,.55,m,g,.01); caja(.20,0,.48,.20,.05,.09,m,g,.02,ry=.4); NO.append(g)
    VI=[malla([(0,0,.16),(.12,0,-.1),(-.12,0,-.1)],[(0,1,2)],mat('#ffe9b0',.1,co=1,em=.6),None,bis=.01) for _ in range(20)]
    BT=vac(0,0,-90); torno([(.02,0),(.012,.7)],mat('#ffffff',.5),BT,n=8)
    W=[((0,-9.6,2.6),(0,1.2,1.5),27),((-3.2,-6.4,1.7),(-2.4,1,1.2),32),((3.4,-6.4,1.7),(2.6,1,1.2),32)]
    CAM={'t1':((-.6,-10.5,3.0),(0,1.4,1.9),27),'t2':('c','fr',dict(off=.3)),'t3':'w1','t6':('c','es',dict(off=-.35)),'t9':((-2.6,-3.6,1.9),(-3.0,2.8,1.35),40),'t10':[(0,'w0'),(.45,((2.6,-5.6,1.3),(3.2,-.2,.95),38))],'t11':((-1.0,-3.4,1.9),(-1.2,2.8,1.3),42),'t12':((4.4,-4.4,1.6),(4.7,.8,1.0),38),'t13':((5.8,-5.0,1.6),(5.7,.4,1.0),36),'t14':'w0','t15':((.8,-3.4,1.9),(.6,2.8,1.35),42),'t16':((2.2,-3.4,1.9),(2.4,2.8,1.35),42),'t17':((1.6,-10.2,3.0),(0,1.2,1.7),27)}
    ca,cb=T1('t10')+.05,T0('t11')
    def FX(c,t,w):
        if ca-.1<t<cb+0: w['op']=.55+.4*math.sin(t*13+ACT[c].f*5); w['cej']=(.4,.2); w['salta']+=.12*abs(math.sin(t*9+ACT[c].f)); w['sm']=.4; w['ojo']=.7
        if t>T0('t14') and c in('co','br','mx'): w['salta']+=.22*max(0,math.sin((t-T0('t14'))*2*math.pi*1.0))**2
        if t>T1('t17')-2.2: w['ojo']=.45; w['sm']=-.3
        if c=='gb' and t>cb-.2: w['ojo']=.9; w['incl']+=.12
        if c=='ch': w['incl']+=.1*math.sin(t*5)
    def pinta(t):
        actua(t,K,FX)
        for i,(g,(c,dx,i0)) in enumerate(zip(TA,(('co',-.2,'t12'),('br',.1,'t13'),('mx',.0,'t14')))): x,y=ACT[c].xt; z=.95 if c=='mx' else 0; pop(g,t,T0(i0)-.15,(ACT[c].x+dx,ACT[c].y-1.15,z),1.)
        for i,g in enumerate(NO):
            u=((t*.5+i*.618)%1); on=ca-.2<t<cb+.2 or T0('t4')<t<T1('t4') or t>T0('t14') and t<T1('t15'); c=list(ACT.values())[i%len(ACT)] if not T0('t4')<t<T1('t4') else ACT['it']; g.location=(c.x+.7*math.sin(i*2+t),c.y+.75,c.z0+1.5+1.9*u) if on else (0,0,-90); g.scale=(max(.01,math.sin(math.pi*u)),)*3; g.rotation_euler=(0,.3*math.sin(t*4+i),0)
        for i,o in enumerate(VI): g=t-(cb-.9); a=i*.7; o.location=(math.sin(a)*2.6*g+0,.8-1.2*g*math.cos(a),4.9+1.6*g-6.5*g*g) if 0<g<1.2 else (0,0,-90); o.rotation_euler=(t*9+i,t*7,i)
        x,y=ACT['ch'].xt; BT.location=(x-.62,y-.55,1.05); BT.rotation_euler=(.4,-.5+.6*math.sin(t*5),0)
    SAC.append((cb-.9,12)); 
elif K in('6','23'):   # aula
    cuarto(16,10,5.0,'#d9e6c8','#b98a56',zoc='#5a8a4a'); 
    caja(0,3.5,2.75,7.2,.12,2.5,mat('#8a5a34',.5),None,.05); caja(0,3.42,2.75,6.9,.05,2.25,mat('#1f5a44',.8,bump=.05,esc=30,var=.06),None,.02); caja(0,3.3,1.5,7.0,.25,.06,mat('#8a5a34',.5),None,.02); ventana(-5.8,2.8,1.8,2.2); ventana(5.8,2.8,1.8,2.2)
    gg=vac(-4.3 if K=='23' else -6.4,2.4,0); mesa(0,0,1.2,.8,.8,'#8a5a34',p=gg); globo_t(0,0,1.45,.48,gg)
    for x,y in((-3.6,-1.2),(-1.2,-1.2),(1.2,-1.2),(3.6,-1.2)): g=vac(x,y,0); caja(0,0,.62,1.35,.72,.07,mat('#d9a566',.45,co=.3,bump=.1),g,.03); caja(0,.30,.36,1.25,.05,.40,mat('#c08a50',.5),g,.01); [caja(a*.58,b*.28,.3,.06,.06,.6,mat('#6a7078',.4,me=.7),g,.01) for a in(-1,1) for b in(-1,1)]
    if K=='6': caja(.2,2.45,.46,10.4,1.7,.92,mat('#a9713f',.45,co=.3,bump=.1),None,.04)
    if K=='23': caja(3.6,2.3,.55,2.0,.8,1.1,mat('#8a5a34',.45,co=.3,bump=.1),None,.04)
    fin_decorado()
    TI=mat('#f4f8f0',.9,em=.25)
    if K=='6':
        reparto(gb=(-4.6,.8),cn=(-2.6,.5),es=(-.6,.7),mx=(1.4,.5),ar=(3.2,.7),cl=(4.9,.4),co=(6.3,1.2),de=(-3.6,2.3,.95),it=(-1.6,2.3,.95),fr=(.4,2.3,.95),br=(2.3,2.3,.95),jp=(4.1,2.3,.95)); Z=[vac(0,0,-90) for _ in range(3)]
        NU=rot3('7164',1.0,'#ffffff'); DI=rot3('DÍA 3',1.0,'#ffd23f'); 
        BU=vac(0,0,-90); coche(0,0,'#ffb52e',0,BU,.6) if 0 else (caja(0,0,.75,2.6,.95,1.0,mat('#ffb52e',.3,co=.8),BU,.14),caja(0,0,.98,2.3,.98,.42,mat('#1f2a38',.1,co=1),BU,.05),[torno([(.24,-.5),(.24,.5)],mat('#1c1c22',.8),BU,s*.8,0,.24,n=22) for s in(-1,1)]); [setattr(o,'rotation_euler',(1.57,0,0)) for o in BU.children if o.location.z<.3]
        PZ=[rot3(s,.46,c,.05) for s,c in(('CAMIÓN','#8aff9a'),('BONDI','#8ad8ff'),('MICRO','#ff9a8a'),('BUSETA','#ffe06a'),('AUTOBÚS','#ffb0f0'))]; EH=[rot3(s,.7,c,.08) for s,c in(('¡EH!','#ffd23f'),('¿EH?','#ffffff'),('¡EHHH!','#8ad8ff'))]
        LG='GUTENMORGENLIEBENACHBARNUNDFREUNDEAUSDERGANZENWELTWIEGEHTESEUCHHEUTE'; LET=[texto3(ch,0,0,-90,.62,mat(['#ffd23f','#ff7a5a','#ffffff'][i%3],.4,em=.3),None,.07) for i,ch in enumerate(LG[:44][::-1])]
        W=[((0,-9.2,2.6),(0,1.2,1.5),28),((-2.6,-6.6,2.0),(-1.6,1.2,1.25),32),((2.8,-6.6,2.0),(2.0,1.2,1.25),32)]
        CAM={'e1':[(0,'w0'),(.5,((0,-7.0,2.5),(0,2.6,2.3),32))],'e3':((-4.2,-4.6,1.6),(-3.8,.8,1.1),36),'e5':((-2.8,-4.9,1.6),(-2.5,.5,1.1),40),'e7':((.3,-6.8,1.9),(.6,.6,1.2),32),'e12':('c','es',dict(off=-.3)),'e13':((1.6,-7.6,2.0),(1.4,.8,1.3),31),'e15':((.6,-8.8,2.2),(.4,1.2,1.6),29),'e19':'w0','e23':((-1.6,-9.0,2.4),(0,1.2,1.4),28)}
        PQ=(('e8',1.4,.5,2.05),('e9',3.2,.7,2.1),('e10',4.9,.4,2.05),('e11',6.3,1.2,2.05),('e12',-.6,.7,2.1))
        def FX(c,t,w):
            if c in('de','it','fr','br','jp') and T0('e7')-.12<t<T0('e14')-.12: w['oculto']=True
            if c in('br','jp') and t>T0('e22')-.12 and t<T0('e23')-.12: w['oculto']=True
            if c=='fr' and en(t,'e17'): w['mira']=(.1,-.9); w['cab']=.1
            if c=='it' and en(t,'e16'): w['incl']+=.2*math.sin(t*9)
        def pinta(t):
            actua(t,K,FX); pop(NU,t,T0('e1')+2.6,(0,3.0,3.45),1.,T0('e2'),(math.pi/2,0,0)); pop(DI,t,T0('e1')+.05,(0,1.2,3.5),.9,T0('e1')+2.2,(math.pi/2,0,.04*math.sin(t*3)))
            u=t-T1('e7')+1.2; X=-9+ (t-T0('e7')-1.2)*4.2; BU.location=(min(X,1.2),-2.5,.03*abs(math.sin(t*14))) if T0('e7')+1<t<T1('e13')+.3 else (0,0,-90); BU.scale=(.8,)*3
            for o,(i,x,y,z) in zip(PZ,PQ): pop(o,t,T0(i)+.05,(x,y-.5,z),1.,T1('e13'),(math.pi/2,.05*math.sin(t*3+x),0))
            for i,o in enumerate(LET):
                g=t-T0('e14')-1.4-.085*i; s_=g*2.6; o.location=(-3.1+s_,1.1,1.75+2.1*ss(s_/1.25)+.18*math.sin(s_*.9)+.05*math.sin(t*6+i)) if 0<g and s_<16 else (0,0,-90); o.rotation_euler=(math.pi/2,-.28*math.cos(s_*.9),0)
            for o,i,(x,y,z) in zip(EH,('e20','e21','e22'),((2.3,1.6,3.30),(4.1,1.5,2.95),(3.2,-.1,2.05))): pop(o,t,T0(i),(x,y,z),.70,T1(i)+.02,(math.pi/2,.1*math.sin(t*5+x),0))
    else:
        reparto(de=(3.6,1.55),cl=(-3.6,-.1),uy=(-1.2,-.1),us=(1.2,-.1),pe_=(0,0,-60)) if 0 else reparto(de=(3.6,1.45),cl=(-3.6,.0),uy=(-1.2,.0,.35),us=(1.2,.0)); PR=vac(0,0,-90); caja(0,0,0,.6,.03,.8,mat('#fffdf4',.8),PR,.01); [caja(0,-.02,.28-.09*i,.44,.01,.02,mat('#2b3a6b',.6),PR,0) for i in range(3)]; A1=texto3('10',.12,-.03,-.22,.30,mat('#d8263a',.6),PR,.006); PU=vac(0,0,-90); torno([(.02,0),(.015,1.5)],mat('#c08a50',.6),PU,n=8)
        TZ=[texto3(s,x,3.36,z,.5,TI,None,.006) for s,x,z in(('1.  UNO',-2.10,3.5),('2.  EL MAR',-1.75,2.85),('3.  ?',-2.42,2.2))]; fin=0
        W=[((0,-8.6,2.4),(.2,1.0,1.4),29)]; CAM={'x1':((-1.0,-8.8,2.6),(.2,1.0,1.5),29),'x2':((3.0,-3.9,1.9),(3.4,1.6,1.25),38),'x4':((3.0,-3.9,1.9),(3.4,1.6,1.25),38),'x6':((3.0,-3.9,1.9),(3.4,1.6,1.25),38),'x7':((3.2,-2.8,1.9),(3.5,1.5,1.3),44),'x3':((-3.2,-5.2,1.6),(-3.5,-.1,.95),42),'x5':((-1.5,-4.2,1.25),(-1.2,-.1,.95),46),'x8':((1.6,-5.4,1.6),(1.3,-.1,1.1),38),'x9':((.6,-8.2,2.2),(.4,1.0,1.4),30),'x10':((2.6,-4.6,2.0),(3.2,1.6,1.3),36),'x11':((-.9,-4.4,1.2),(-1.2,-.1,1.05),44),'x12':((3.2,-3.6,1.9),(3.5,1.6,1.3),42),'x13':((-1.45,-3.6,1.2),(-1.2,-.1,.85),50),'x14':((-1.2,-6.6,1.9),(-.9,.2,1.0),32)}
        def FX(c,t,w):
            if c=='uy' and en(t,'x11'): w['salta']+=.35*abs(math.sin(t*9)); 
            if c=='uy' and t>T0('x13')-.2: w['cab']=.12; w['z']=-.25*ss((t-T0('x13')+.2)/.6)
            if c=='us' and en(t,'x8'): w['salta']+=.4*abs(math.sin((t-T0('x8'))*7))
            if c=='de': w['gira']-=.25; w['mira']=(-.6,.0) if not en(t,'x7') else (-.2,-.9)
        def pinta(t):
            actua(t,K,FX); x,y=ACT['de'].xt; PR.location=(x-1.05,y-.75,1.30) if t>T0('x7')-1.2 and t<T0('x8')-.1 else ((ACT['us'].x+.95,-.75,1.35+.1*math.sin(t*9)) if en(t,'x8','x9') else (0,0,-90)); PR.rotation_euler=(-.2,.05*math.sin(t*3),.2)
            PU.location=(x-.85,y-.5,1.0); PU.rotation_euler=(.25,-.75+.12*math.sin(t*2.2),0)
            for o,i in zip(TZ,('x4','x6','x7')): o.hide_render=not t>T0(i)+.2
import motor as MO_
MO_.ESPEJO=(.18,0,5)
PL=planos(K,CAM,W)
if __name__=='__main__': corre2(PL,pinta,K)
