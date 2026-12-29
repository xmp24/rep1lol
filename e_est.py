from util import *
K=sys.argv[1]
if K in('15','16','17','19'):
    cielo('#0a1440','#3a4a9e',.62); sol(.7,-.5,1.6,(.75,.84,1)); area(-7,-9,9,0,1,0,1500,5,(1,.95,.85)); area(7,-9,9,0,1,0,1200,5,(.88,.93,1)); area(0,16,11,0,4,0,1500,7,(.9,.95,1))
    for j in range(12): caja(0,-8.5+j*2.0,-.05,40,2.0,.1,mat('#3f9a3c' if j%2 else '#4fb04a',.95,bump=.7,esc=14,var=.12),None,0)
    BLA=mat('#f6f6f0',.8); o=torno([(2.6,.004),(2.6,.012),(2.7,.012),(2.7,.004)],BLA,None,0,1.2,0,n=80,tapa=False) if K!='17' else None; [caja(s*9.4,2,.006,.12,14,.012,BLA,None,0) for s in(-1,1)]; caja(0,9.0,.006,18.9,.12,.012,BLA,None,0)
    # gradas
    q=random.Random(5); AS=[mat(c,.5,co=.3) for c in('#2f5fd0','#e8eef8','#e0392b')]
    for f in range(7):
        y=11.6+f*1.25; z=.5+f*.78; caja(0,y,z/2-.2,34,1.25,z+.4,mat('#5a6078',.9,bump=.2,esc=8),None,.0)
        for i in range(31): x=-15.4+i*1.03; 
        for a,c in enumerate(AS): v=[];F_=[]
        for i in range(31):
            x=-15.4+i*1.03
            if abs(x)<1.7 and f<3: continue
            caja(x,y-.05,z+.12,.72,.62,.12,AS[(i//4+f//3)%3],None,0); caja(x,y+.28,z+.42,.72,.10,.55,AS[(i//4+f//3)%3],None,0)
    caja(0,11.2,1.35,34,.25,.9,mat('#22305e',.5,co=.4),None,.02); [texto3(s,x,11.05,1.35,.55,mat('#ffd23f',.5,em=.6),None,.01) for s,x in((('VECINOS',-9),('PUERTAS ABIERTAS',9)) if K=='19' else (('UN SOLO PAÍS',-9),('UN SOLO EQUIPO',9)))]
    caja(0,11.0,1.3,3.4,.6,2.7,mat('#22305e',.5),None,.05); caja(0,10.72,1.15,2.5,.12,2.3,mat('#05060c',.9),None,.05)
    for s in(-1,1):
        caja(s*13.5,20,6,.5,.5,13,mat('#8a96a4',.4,me=.6),None,.02); caja(s*13.2,19.4,13,4.4,.4,2.6,mat('#2a3040',.5),None,.05); [caja(s*13.2-1.6+1.07*i,19.1,12.2+.8*j,.82,.1,.62,mat('#fffbe8',.4,em=14),None,.02) for i in range(4) for j in range(3)]
        for f in range(5): caja(s*(13.2+f*1.1),4,.3+f*.35,1.1,16,.7+f*.7,mat('#5a6078',.9),None,0); [caja(s*(13.2+f*1.1),-3.4+1.05*i,.75+f*.70,.5,.7,.12,AS[(i//4+f)%3],None,0) for i in range(14)]
    # portería al fondo
    w=mat('#ffffff',.3,co=.6); PX=3.0; [torno([(.09,0),(.09,2.9)],w,None,s*PX,9.0,0,n=16) for s in(-1,1)]; k=torno([(.09,-PX),(.09,PX)],w,None,0,9.0,2.9,n=16); k.rotation_euler=(0,1.57,0); r_=mat('#e8eef8',.7)
    [tubo([(-PX+.4*i,9.0,2.9),(-PX+.4*i,10.2,1.9),(-PX+.4*i,10.4,0)],.012,r_) for i in range(16)]; [tubo([(-PX,9.0+1.4*j/7+.0,2.9-2.9*(j/7)**1.6),(PX,9.0+1.4*j/7,2.9-2.9*(j/7)**1.6)],.012,r_) for j in range(8)]
    [esf(q.uniform(-60,60),80,q.uniform(20,60),.12,mat('#ffffff',.4,em=9),None,n=6) for _ in range(120)]
    if K=='19': caja(0,1.2,.008,.16,15.4,.014,BLA,None,0)
    if K in('15','16'): caja(0,1.95,.80,13.6,1.2,.16,mat('#e9eef8',.4,co=.4),None,.03); [caja(x,1.95,.36,.14,1.0,.72,mat('#2f5fd0',.5),None,.02) for x in(-6.4,-3.2,0,3.2,6.4)]
    fin_decorado()
    src=open('esp.py').read(); exec(src[src.index('def tierra():'):src.index('MTI,UM=')]); MTI,UM=tierra(); MATP['tie']=MTI
    def balon(g,r=.42):
        esf(0,0,0,r,mat('#ffffff',.3,co=.6),g,n=40); fi=(1+5**.5)/2
        for v in [(0,s,t_*fi) for s in(-1,1) for t_ in(-1,1)]+[(s,t_*fi,0) for s in(-1,1) for t_ in(-1,1)]+[(t_*fi,0,s) for s in(-1,1) for t_ in(-1,1)]: d=Vector(v).normalized(); e=esf(*(d*r*.955),r*.31,mat('#20202a',.4),g,(1,1,.25),14); e.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    BL=grupo(balon); GO=vac(0,0,-90); ro=mat('#ff7fa6',.62,co=.15,bump=.12,esc=26); caja(-.62,0,0,1.9,1.25,.95,ro,GO,.20); caja(1.02,0,0,1.42,1.27,.97,mat('#f7f7f2',.85),GO,.14); caja(.25,0,0,.95,1.30,1.0,mat('#3c74d8',.45,co=.4),GO,.05)
    LAG=[esf(0,0,-90,1,mat('#8fd8ff',.05,co=1,em=.15),None,(.30,.30,.42),20) for _ in range(3)]
    for q_ in ('fr','gb','de','co','cl','ch','jp') if K in('15','16') else (): pass
    HX={'br':(-1.0,.0),'ar':(1.0,-.1),'it':(-3.0,.2),'es':(3.0,.2),'us':(4.9,.3),'mx':(-4.9,.2),'fr':(-2.0,1.8),'gb':(2.0,1.8),'de':(.0,1.9),'co':(-4.0,1.9),'cl':(4.1,1.9)}
if K=='15':
    reparto(**{c:(v if v[1]<1 else (v[0],1.95,.88)) for c,v in HX.items()}); reparto(ch=(6.0,1.95,.88),jp=(-6.0,1.95,.88)); BO=vac(0,0,-90); m=mat('#f4f8ff',.25,co=.6); esf(0,0,.3,.3,m,BO,(1,.8,1.05),14); [malla([(s*.08,0,.52),(s*.20,0,.60),(s*.24,0,.92),(s*.12,0,.92)],[(0,1,2,3)],m,BO,bis=.01) for s in(-1,1)]; NI=[esf(0,0,-90,1,humo(.12),None,n=28) for _ in range(10)]; ACT['tie']=Actor('tie',0,34); TO1=rot3('1 - 0',1.3,'#ffd23f',.14); CO=confeti(70,['#ff4f6a','#ffd23f','#3fd06a','#4aa8ff'],(-6,6),(-1,3))
    W=[((0,-8.6,2.4),(0,1.6,1.7),28)]
    CAM={'j1':((-1.0,-10.4,3.4),(0,3,2.3),28),'j2':('c','br',dict(off=.3)),'j3':('c','ar',dict(off=-.3)),'j4':('c','it',dict(off=.3)),'j5':('c','es',dict(off=-.3)),'j6':('c','us',dict(off=-.3)),'j7':[(0,((0,-9.0,2.6),(0,2,1.8),29)),(.5,((.9,3.7,1.6),(0,9.6,1.7),28))],'j8':('c','br',dict(off=-.25)),'j9':((-1.2,3.8,.9),(.2,9.0,1.5),28),'j10':('c','ar',dict(off=.3)),'j11':((0,-11.5,5.2),(0,4,1.6),29),'j12':('c','mx',dict(off=.3,dist=5.8)),'j13':('c','it',dict(off=-.3)),'j14':((-2.4,-2.8,1.6),(-2.0,1.7,.95),42),'j15':((2.4,-2.8,1.6),(2.0,1.7,.95),42),'j16':[(0,((-.6,-3.6,1.7),(0,6,1.3),32)),(.5,((0,3.8,1.6),(0,9.4,1.3),30))],'j17':('c','br',dict(off=.25,dist=4.6)),'j18':((0,-7.6,1.8),(0,8,3.6),27)}
    def FX(c,t,w):
        if c=='tie': w['z']=-13.5+10.8*ss((t-T0('j18')-2.2)/2.4); w.update(sm=-.9,cej=(.7,-.5),ojo=.5,mira=(0,-.6)); w['oculto']=t<T0('j18'); return
        if t>T0('j9')-.1: w['incl']*=.3; w['salta']*=.2; w['sm']=min(w['sm'],-.3); w['cej']=(.5,-.35)
        if t<T0('j7'): w['sm']=max(w['sm'],.6)
        if en(t,'j7') and t>T0('j7')+2: w['mira']=(cl(-ACT[c].x*.3,-1,1),.2)
        if t>T0('j18')+1: w['ojo']=1.2; w['sm']=-.2; w['cej']=(1,0); w['mira']=(0,1); w['x']+=.02*math.sin(t*37)
    def pinta(t):
        UM.default_value=-1; actua(t,K,FX)
        g=t-T0('j9')+.3; BO.location=(-3.2+1.15*g,6.6+.3*math.sin(g),.15*abs(math.sin(g*2.6))) if t>T0('j7')+3 and t<T0('j16') else (0,0,-90); BO.rotation_euler=(0,g*1.9,.3)
        for i,o in enumerate(NI): u=(t*.16+i/10)%1; o.location=(-2.2+.5*i+.4*math.sin(t+i),10.0-1.6*u,.3+.8*u); o.scale=(.7*math.sin(math.pi*u)+.01,.5*math.sin(math.pi*u)+.01,.35*math.sin(math.pi*u)+.01)
        g=t-T0('j16')-.8; k=cl(g/2.6); BL.location=(0,-.9+10.8*k,.42+.22*abs(math.sin(k*14))*(1-k)) if t>T0('j11') else (0,-.95,.42); BL.rotation_euler=(-k*24,0,.2); pop(TO1,t,T0('j16')+4.2,(0,6.2,3.9),1.,T0('j18'),(math.pi/2,0,0))
        llueve(CO,t,T0('j2'),T0('j7'))
    SAC+=[(T0('j18')+1.2,12),(T0('j18')+2.4,16),(T0('j18')+3.4,12)]
elif K in('16','17'):
    reparto(**{c:(v if v[1]<1 or K=='17' else (v[0],1.95,.88)) for c,v in HX.items()}); reparto(uy=(-.1,-1.5)); ACT['tie']=Actor('tie',0,27); GOt=GO; LIN=[caja(0,-3.6+.30*i,.012,.26,.305,.02,mat('#fbfaf3',.7,var=.05,esc=20),None,0) for i in range(44)]; PO_=[esf(0,0,-90,.09,mat('#ffffff',1,em=.5),None,n=8) for _ in range(16)]; N9=rot3('90',2.6,'#ffffff',.2); N193=rot3('193',2.9,'#ffd23f',.22); LU_=[esf(0,0,-90,.05,mat('#fff3c0',.4,em=12),None,n=18) for _ in range(14)]
    TIE_=((0,-8.2,1.9),(0,14,5.4),27); TIC=((1.0,5.0,3.4),(0,27,9.3),32); TIB=((0,-12.6,3.6),(0,14,5.6),29)
    ESP_={'k1','k2','k3','k5','k7','k9','k11','k12','k18','k19','l1','l5','l6','l7','l11'} # planos que miran al planeta: los países dan la espalda
    if K=='16': CAM={'k1':TIB,'k2':TIE_,'k3':[(0,TIC),(.5,TIB)],'k4':((3.9,-2.8,1.9),(4.1,1.8,1.05),40),'k5':TIC,'k6':((1.6,-2.7,1.9),(2.0,1.7,1.05),40),'k7':((-3.0,5,3.6),(-3.6,27,9.6),36),'k7b':((-.4,-5.0,.95),(-.1,-1.5,.62),44),'k8':('c','ar',dict(off=.3)),'k9':TIC,'k10':('c','br',dict(off=-.25,dist=4.4)),'k11':[(0,TIC),(.45,TIB)],'k12':[(0,TIC),(.5,((-1.8,7,4.6),(0,27,9.8),40))],'k13':((0,-7.4,1.9),(0,1.0,1.1),30),'k14':('c','mx',dict(off=.3)),'k15':('c','it',dict(off=-.3)),'k16':((-3.8,-2.7,1.8),(-4.0,1.8,1.0),40),'k17':((-.3,-2.8,1.9),(0,1.8,1.05),42),'k18':TIC,'k19':[(0,TIB),(.4,((-2.6,6,4.0),(-3.4,24,8.8),36))]}
    else: CAM={'l1':TIC,'l2':[(0,((-3.4,-7.6,4.4),(0,1.6,.6),28)),(.5,((0,-9.0,8.8),(0,2.0,0),30))],'l3':('c','mx',dict(off=.35,dist=5.8)),'l4':((1.4,-5.4,1.6),(1.6,-.1,1.05),38),'l5':TIB,'l6':[(0,TIB),(.35,TIC),(.7,((-2.0,6,4.4),(0,27,9.8),36))],'l7':TIB,'l8':('c','us',dict(off=-.3)),'l9':((-1.5,-5.6,1.7),(0,.6,.35),36),'l10':((-.5,-2.8,1.9),(-.2,1.8,1.0),40),'l11':[(0,TIC),(.5,((0,-6.4,1.4),(0,3,1.6),30))]}
    W=[TIB]
    if K=='17': ACT['mx'].x=ACT['mx'].x+2.6; ACT['mx'].xt=(ACT['mx'].x,.2); ACT['br'].x=-4.8; ACT['ar'].x=1.9; ACT['it'].x=-3.9; ACT['it'].y=1.5; ACT['de'].x=-1.3; ACT['uy'].x=-1.2; ACT['fr'].x=-2.7
    def lid(t): return next((l['id'] for l in reversed(SC[K]['L']) if t>=l['t']-.11),SC[K]['L'][0]['id'])
    def FX(c,t,w):
        i=lid(t); esp=i in ESP_
        if c=='tie':
            w['z']=3.8 if K=='17' else -9.5+13.3*ss((t-SC[K]['t0']+.2)/2.0); w['incl']=.03*math.sin(t*.9); w['salta']=0; w['gira']=.06*math.sin(t*.6)
            tr=K=='16' and t<T0('k18'); 
            if tr: w['cej']=(w['cej'][0]*.5+.35,-.38); w['sm']=min(w['sm'],-.45); w['ojo']=.82; w['mira']=(.15*math.sin(t*.7),-.55)
            else: w['mira']=(.2*math.sin(t*.8),-.45); w['sm']=max(w['sm'],.3)
            if K=='17' and i in('l6','l7'): w['sm']=1.; w['ojo']=1.05; w['mira']=(.5*math.sin(t*2.4),-.2)
            return
        if esp: w['gira']=math.pi+.12*math.sin(t*.8+ACT[c].f); w['cab']=.0
        else: w['mira']=(w['mira'][0]*.6,.55 if K=='16' else .25)
        if c=='uy' and i not in('k7b',): w['y']=2.0 if False else 0; 
        if c=='uy' and i=='k7b': w['salta']+=.1*abs(math.sin(t*6))
        if K=='16' and i in('k13',): w.update(sm=-.35,cej=(.5,-.3)); w['mira']=(.3*math.sin(ACT[c].f*9),-.3)
        if c=='uy' and K=='17' and i=='l10': w['oculto']=True
    a_,b_=(T0('l2')+.2,T1('l2')-.1) if K=='17' else (0,1)
    def pinta(t):
        i=lid(t); 
        if K=='17': p=cl((t-T0('l6')-.4)/(T1('l7')-1.2-T0('l6'))); UM.default_value=1.2 if False else (1.02-1.04*p if t>T0('l6') else 1.2)
        else: UM.default_value=1.2
        actua(t,K,FX); A=ACT['tie']; A.p.cu.rotation_euler=(.15,0,-.55+.06*math.sin(t*.3)+(6.283*ss((t-T0('l7'))/4) if K=='17' else 0))
        zz=A.xt; 
        if K=='16':
            sh=ss((t-T0('k6')+.3)/.6); gi=ss((t-T0('k19')-2.4)/1.0); GO.location=(-4.4,20.9,5.2+2.9*sh+.12*math.sin(t*1.4)) if t>T0('k6')-.4 else (0,0,-90); GO.scale=(1.35,)*3; GO.rotation_euler=(.15,.35+.08*math.sin(t),-.25+math.pi*gi)
            for j,o in enumerate(LAG): u=((t*.33+j/3)%1); X=(-2.0,2.2,-1.6)[j]; o.location=(X+.30*X*u,20.9-.3*u,10.9-4.6*u*u) if t<T0('k14') else (0,0,-90); o.scale=(.30*min(1,u*6),.30*min(1,u*6),.42*min(1,u*6))
        else:
            u=cl((t-a_)/(b_-a_)); yy=-3.6+13.2*u; dib=t>a_
            for k,o in enumerate(LIN): y=-3.6+.30*k; hue=.2<y<1.7; o.location=(0,y,.012) if dib and y<yy and not hue else (0,0,-90)
            if i=='l1': GO.location=(4.2,20.8,8.2+.12*math.sin(t*2)); GO.scale=(1.35,)*3; GO.rotation_euler=(.1,-.45,math.pi+.2)
            elif i=='l2': s=math.sin(t*16); GO.location=(0,min(yy,9.4)+.12*s,1.05); GO.scale=(1.0,)*3; GO.rotation_euler=(0,1.2,-math.pi/2+math.pi+.08*s)
            elif i in('l5','l6','l7'): s=math.sin(t*13); GO.location=(4.6*math.cos(t*2.2),20.0,10.2+2.2*math.sin(t*3.1)); GO.scale=(1.2,)*3; GO.rotation_euler=(.1*s,-.5+.2*s,math.pi)
            else: GO.location=(0,0,-90)
            for k,o in enumerate(PO_): v=(t*1.8+k/16)%1; r=random.Random(k); o.location=(r.uniform(-.6,.6)*(1+v),min(yy,9.4)+r.uniform(-.5,.5)*v,.1+.9*v) if i=='l2' and dib and u<1 else (0,0,-90); o.scale=(.09*(1-v)+.004,)*3
            for k,o in enumerate(LU_): v=(t*.35+k/14)%1; o.location=(.5*math.sin(k*3+t),.95+.6*math.cos(k*2),.05+1.5*v) if i in('l9','l10') else (0,0,-90); o.scale=(.05*math.sin(math.pi*v)+.002,)*3
            pop(N9,t,T0('l7')+.9,(-8.4,18,10.2),1.,T0('l7')+3.0,(math.pi/2,0,0)); pop(N193,t,T0('l7')+T1('l7')-T0('l7')-1.0,(0,16.5,3.9),1.1,T0('l8')-.1,(math.pi/2,0,0))
    SAC+=[(SC[K]['t0']+.3,14),(SC[K]['t0']+1.2,10)] if K=='16' else []
elif K=='19':
    reparto(es=(-3.2,.4),fr=(-5.0,1.4),it=(3.0,.5),br=(-1.4,-.2),ar=(1.6,-.3),us=(5.2,.2),mx=(-6.2,.0),gb=(6.4,1.6),de=(4.4,2.2),co=(-3.4,2.4),jp=(2.6,3.0),ru=(0,8.1,0,0,1.75)); ACT['tie']=Actor('tie',0,30)
    def gente(n,xs,ys,z=0,sd=1,r=.5):
        cs=['pl','kr','se','ca','au','gr','eg','za','pk','pt','ng','ke','vn','id','pe','ec','ve','cu','no','fi','nl','be','at','cz','ma','th','ph','nz','ie','hr','py','bo','cr','pa','gt','jm']; q=random.Random(sd); O=[]
        for i in range(n):
            f=i%7; x=-14.6+(i//7)*1.5+.6*(f%2); y=11.5+f*1.25; z=.5+f*.78+.2
            if (abs(x)<2 and f<3) or f==0: continue
            g=vac(x,y,z); rr=r; c=cs[(i*5)%len(cs)]; esf(0,0,rr,rr,_b(c),g,n=26); [(esf(s*.30*rr,-.90*rr,1.22*rr,1,mat('#ffffff',.25),g,(.21*rr,.11*rr,.28*rr),12),esf(s*.30*rr,-1.0*rr,1.24*rr,1,mat('#141019',.3),g,(.10*rr,.03*rr,.13*rr),10)) for s in(-1,1)]; g['z']=z; g['f']=q.uniform(0,6.28); O.append(g)
        return O
    _bn={}
    def _b(c):
        if c not in _bn: _bn[c]=bandera(f'fl/{c}.png')
        return _bn[c]
    MU=gente(140,0,0); CO=confeti(150,['#ff4f6a','#ffd23f','#3fd06a','#4aa8ff','#ff7ad0','#ffffff'],(-7,7),(-1.5,8)); GOL=rot3('¡GOOOL!',1.9,'#ffd23f',.2)
    W=[((0,-10.4,3.4),(0,4,3.0),28),((-2.8,-6.6,1.9),(-2.2,1.2,1.2),31)]; gx=1.95
    CAM={'m1':((-.8,-11.4,4.0),(0,6,3.6),28),'m2':((0,3.6,3.6),(0,30,9.0),32),'m3':('c','us',dict(off=-.3)),'m4':((.9,3.4,3.6),(0,30,9.2),36),'m5':((-3.0,-5.6,1.8),(-3.2,.6,1.0),32),'m6':('c','fr',dict(off=.3)),'m7':('c','es',dict(off=-.3)),'m8':((2.2,-6.2,1.8),(2.6,.6,1.0),32),'m9':((2.9,-3.6,1.1),(3.0,.5,.65),42),'m10':[(0,((-.2,-6.6,1.9),(0,.2,1.0),32)),(.62,((1.6,-6.4,1.6),(1.0,3.6,1.3),32))],'m11':((.2,1.2,1.7),(0,8,1.65),32),'m12':((.5,1.8,1.6),(.7,8.6,1.6),29),'m13':[(0,((4.1,4.9,1.6),(1.2,9.2,1.4),30)),(.42,((0,-9.6,2.6),(0,3,2.7),28))],'m14':('d','ar','br',38),'m15':('d','ar','br',38),'m16':((0,-3.6,4.4),(0,15,7.0),29),'m17':((0,-10.4,3.4),(0,4,2.6),28),'m18':((0,-13.5,6.4),(0,5,2.4),28)}
    tg=T0('m12')+3.0
    def FX(c,t,w):
        if c=='tie': w['z']=3.5; w['salta']=.5*abs(math.sin(t*4))*(t>tg or en(t,'m2','m4')); w['mira']=(.4*math.sin(t*1.3),-.5); w['sm']=1.0; w['cej']=(.5,-.05); w['incl']=.05*math.sin(t*2); return
        if c=='ru':
            if t>tg: w.update(ojo=1.25,sm=-.2,cej=(1,-.2)); w['mira']=(.9,-.3); w['gira']=.5
            else: w['x']=.12*math.sin(t*2.2); w['salta']*=.3
            return
        ju=t<T0('m16') and not en(t,'m3','m4')
        if ju: w['x']+=.35*math.sin(t*1.5+ACT[c].f*2); w['y']+=.25*math.cos(t*1.2+ACT[c].f); w['salta']+=.14*abs(math.sin(t*6+ACT[c].f*3))
        if c=='it' and t>T0('m8')+1.1 and t<T0('m10'): u=ss((t-T0('m8')-1.1)/.5); w['incl']=1.35*u+(.10*math.sin(t*9)); w['x']=.5*u; w['salta']=.8*4*u*(1-u); w['ojo']=.7; w['gira']=0; w['y']=0
        if c=='es' and t<T0('m8'): w['x']=0; w['y']=0; w['mira']=(.7*math.sin(t*3.1),-.7); w['gira']=.3*math.sin(t*3.1)
        if c in('ar','br') and t>tg: w['x']=(-.45 if c=='ar' else .45); w['y']=.1; w['salta']+=.35*abs(math.sin(t*7+(c=='br')*1.2)); w['sm']=1.1; w['gira']=-.35 if c=='ar' else .35
        if t>tg and c not in('ar','br'): w['salta']+=.3*abs(math.sin(t*6+ACT[c].f*3)); w['sm']=1.05
        if c=='ar' and tg-3.4<t<tg: w['mira']=(0,.0); 
    P=lambda c:ACT[c].xt
    def pinta(t):
        UM.default_value=-1; actua(t,K,FX); ACT['tie'].p.cu.rotation_euler=(.15,0,-.5+(t-SC[K]['t0'])*.006)
        for g in MU: a=.34 if t>tg else .16; g.location.z=g['z']+a*abs(math.sin(t*(6 if t>tg else 4)+g['f']))
        # balón
        ex,ey=P('es'); 
        if t<T0('m5'): b=(0,-1.0,.42+.0)
        elif t<T0('m8')+.6: s=(t-T0('m5'))*1.55; b=(ex+1.1*math.cos(s*2),ey-1.25+.2*math.sin(s*4),.42+.10*abs(math.sin(s*4)))
        elif t<T0('m10')+.5: u=ss((t-T0('m8')-.6)/.6); b=(-2.4+4.2*u,-.9,.42+.9*4*u*(1-u))
        elif t<tg-3.6:
            s=t-T0('m10')-.5; u=ss(s/.5); v=ss((s-1.3)/.5); b=(1.8-3.0*u+2.6*v,-1.15,.42+.7*4*u*(1-u)+.7*4*v*(1-v))
        elif t<tg: u=cl((t-tg+3.6)/2.4); b=(1.4,-1.15+2.6*u,.42+.10*abs(math.sin(u*9)))
        else: u=cl((t-tg)/.55); b=(1.4+(gx+.42-1.4)*u,1.45+8.4*u,.42+1.1*math.sin(math.pi*u*.8)*(1-u)+.35*u*(u<1))
        BL.location=b; BL.rotation_euler=(-t*7,t*2,0)
        if tg-3.6<t<tg: A=ACT['ar']; A.p.g.location.x=1.35; A.p.g.location.y=max(.35,b[1]+1.0-1.9)
        llueve(CO,t,tg+.4); pop(GOL,t,tg+1.0,(0,5.2,4.3),1.,T0('m14')-.1,(math.pi/2,0,.05*math.sin(t*7)))
    SAC+=[(tg+.55,16)]
elif K in('28','29','30'):
    def raya(y,hx,h=.75):
        for i in range(46): x=-9+i*.4; (caja(x,y,.03,.405,.26,.02,mat('#fbfaf3',.7,var=.05,esc=20),None,0) if abs(x-hx)>h else None)
        for s in(-1,1): torno([(.05,0),(.05,.8)],mat('#e0b050',.3,me=.9),None,hx+s*h,y,0,n=14); esf(hx+s*h,y,.86,.10,mat('#ffd23f',.3,me=.8),None,n=16)
if K=='28':
    market(); raya(1.35,0); fin_decorado(); reparto(co=(-1.7,-.3),ch=(1.5,-.4),mx=(-4.0,.3),us=(4.4,.4),br=(3.0,2.6),cl=(-3.2,2.7)); sc=mat('#b08a5a',.95,bump=.6,esc=26,var=.1); SC_=[]
    for i in range(18): g=vac(0,0,-90); torno([(.02,0),(.36,.03),(.42,.25),(.38,.52),(.20,.62),(.24,.74)],sc,g,n=22); caja(0,-.41,.32,.34,.02,.26,mat('#fffdf0',.8),g,.005); [caja(0,-.425,.38-.06*k,.24,.005,.012,mat('#2b3a6b',.7),g,0) for k in range(3)]; SC_.append(g)
    CF=vac(0,0,-90); taza3(CF,'#e8604c'); VA=[esf(0,0,-90,.09,humo(),None,n=24) for _ in range(5)]
    W=[((0,-8.6,2.3),(0,1.0,1.2),29)]; CAM={'w4':[(0,'w0'),(.5,((-2.6,-4.6,1.4),(-3.0,.2,.95),36))],'w5':('c','co',dict(off=.3)),'w6':('c','ch',dict(off=-.35))}
    def pinta(t):
        actua(t,K,None)
        for i,g in enumerate(SC_): u=ss((t-SC[K]['t0']-.13*i)/.9); X=-4.6+.66*(i%5)+(.3 if i//5%2 else 0); Y=1.9-.0*i if 0 else -.4+.0; zz=.58*(i//5); X=-6.5+.62*(i%6); zz=.58*(i//6); g.location=(4.0+(X-4.0)*u,-1.4+.5*u*0,zz+3.2*u*(1-u)) if t>SC[K]['t0']+.13*i else (0,0,-90)
        x,y=ACT['co'].xt; pop(CF,t,T0('w5')+.2,(x+.95,y-.85,.75),2.0); 
        for i,o in enumerate(VA): v=(t*.6+i/5)%1; o.location=(x+.9+.10*math.sin(t*2+i*2),y-.85,1.15+.8*v) if t>T0('w5')+.4 else (0,0,-90); o.scale=(.07+.11*v,)*3
elif K=='29':
    plaza(); raya(1.6,-1.2); fin_decorado(); reparto(jp=(-3.0,.0),es=(2.6,-.1),gb=(4.9,1.0),it=(-.6,2.9),us=(-5.4,.8),de=(.9,2.7)); CM=vac(0,0,-90); caja(0,0,0,.62,.30,.42,mat('#22242c',.4,co=.5),CM,.05); k=torno([(.16,0),(.18,.22),(.15,.24)],mat('#3a3e4a',.3,me=.6),CM,0,-.12,0,n=28); k.rotation_euler=(1.57,0,0); FL=punto(0,0,-90,0,(1,1,1),.3); FO=[]
    for i,c in enumerate(('#ff9a5a','#5ab0ff','#8aff9a','#ffd23f')): g=vac(0,0,-90); caja(0,0,0,.8,.03,.9,mat('#fffdf6',.6),g,.01); caja(0,-.02,.08,.66,.01,.58,mat(c,.6),g,0); [malla([(-.33,-.03,-.2),(.0,-.03,.18),(.33,-.03,-.2)],[(0,1,2)],mat('#3f7a5a',.7),g),torno([(.18,-.2),(.10,.2)],mat('#ffffff',.6),g,0,-.05,.05,n=4),esf(0,-.03,.12,.17,mat('#e0392b',.6),g,(1,.1,1),16),caja(0,-.03,-.02,.4,.01,.34,mat('#7a5ae0',.6),g,0)][i]; FO.append(g)
    PA=vac(0,0,-90); torno([(.6,0),(.85,.05),(.84,.08),(.5,.05),(.02,.05)],mat('#2a2a30',.3,me=.5),PA,n=40); torno([(.72,.05),(.70,.12),(.01,.13)],mat('#ffc23f',.7,bump=.5,esc=18),PA,n=36); [esf(.45*math.cos(i*1.26),.45*math.sin(i*1.26),.17,.10,mat('#ff7a4a',.4,co=.5),PA,(1.6,.7,.7),12) for i in range(5)]
    W=[((0,-8.8,2.3),(-.2,1.2,1.4),29)]; CAM={'w7':[(0,((-2.7,-6.6,1.8),(-2.6,.0,1.5),35)),(.52,((2.9,-6.0,1.8),(2.6,-.4,.78),40))]}
    def FX(c,t,w):
        if c=='es' and t>T0('w7')+3: w['op']=.4*abs(math.sin(t*8)); w['mira']=(-.1,-.7); w['sm']=1.
        if c=='jp': w['sm']=.95; w['salta']+=.08*abs(math.sin(t*5))
    def pinta(t):
        actua(t,K,FX); x,y=ACT['jp'].xt; CM.location=(x+.85,y-.75,.95+.03*math.sin(t*3)); f=(t-T0('w7')-.3)%1.1; FL.location=(x+.8,y-1.4,1.1); FL.data.energy=1900*math.exp(-9*f) if t<T0('w7')+3.4 else 0
        for i,g in enumerate(FO): pop(g,t,T0('w7')+.5+.7*i,(-3.9+.95*i,-.6,2.15+.14*(i%2)),.8,None,(0,(-1)**i*.10,0))
        x,y=ACT['es'].xt; PA.location=(x-.1,y-1.35,.10)
elif K=='30':
    trattoria(); raya(1.7,1.4); mesa(0,-1.0,3.6,1.1,.62,mantel='#fffaf0'); fin_decorado(); caja(0,.45,.30,1.5,1.2,.60,mat('#8a5a34',.5,co=.3),None,.03); ANT.add(C.object.name if 0 else S.objects[-1].name); reparto(it=(0,.45,.60),fr=(-3.4,-.4),de=(3.3,-.3),gb=(-1.9,1.0),mx=(1.9,1.0),in_=(5.0,.8),es=(-5.2,.7),tr=(4.0,2.9)); SP=vac(0,0,-90); torno([(.40,0),(.70,.10),(.68,.13),(.02,.06)],mat('#ffffff',.25,co=.8),SP,n=44); q=random.Random(3); m=mat('#ffd98a',.45,co=.4)
    [tubo([(.42*math.cos(a+k*.9)*q.uniform(.5,1),.42*math.sin(a+k*.9)*q.uniform(.5,1),.12+.05*k+q.uniform(0,.12)) for k in range(5)],.035,m,SP) for a in [i*.42 for i in range(15)]]; [esf(.18*math.cos(i*2.1),.18*math.sin(i*2.1),.42,.12,mat('#8a3a1e',.5,co=.4,bump=.4),SP,n=14) for i in range(3)]; esf(0,0,.36,.26,mat('#d8301e',.3,co=.6,bump=.3,esc=9),SP,(1.2,1.2,.45),18); HU=[esf(0,0,-90,.10,humo(),None,n=24) for _ in range(6)]; PP=vac(0,0,-90); caja(0,0,0,.7,.03,.9,mat('#fffdf4',.8),PP,.01); [caja(0,-.02,.32-.09*i,.52,.01,.02,mat('#2b3a6b',.6),PP,0) for i in range(5)]; [esf(s*.09,-.03,-.24,1,mat('#e0304a',.5),PP,(.12,.02,.12),16) for s in(-1,1)]; malla([(-.19,-.03,-.28),(.19,-.03,-.28),(0,-.03,-.44)],[(0,2,1)],mat('#e0304a',.5),PP)
    W=[((0,-8.8,2.4),(0,1.0,1.4),29)]; CAM={'w8':[(0,'w0'),(.4,('c','it',dict(off=.25)))],'w9':('c','fr',dict(off=.3)),'w10':((3.0,-4.6,1.5),(3.4,-.3,.98),40)}
    def pinta(t):
        actua(t,K,None); SP.location=(1.05,-1.0,.68)
        for i,o in enumerate(HU): v=(t*.5+i/6)%1; o.location=(1.05+.25*math.sin(i*2+t),-1.0,1.3+.9*v); o.scale=(.02+.17*math.sin(math.pi*v),)*3
        x,y=ACT['de'].xt; pop(PP,t,T0('w10')+.1,(x+1.0,y-.7,1.05),1.,None,(-.15,.04*math.sin(t*3),.1))
import motor as MO_
MO_.LEJOS=26. if K in('15','16','17','19') else 14.
PL=planos(K,CAM,W)
if __name__=='__main__': corre2(PL,pinta,K)
