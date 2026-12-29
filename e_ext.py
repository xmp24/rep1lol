from util import *
K=sys.argv[1]
_BN={}
def _ban(c):
    if c not in _BN: _BN[c]=bandera(f'fl/{c}.png')
    return _BN[c]
def gente(n,xs,ys,z=0,sd=1,r=.55,cs=None):
    """público sencillo: bolas con bandera y ojos"""
    q=random.Random(sd); cs=cs or ['pl','kr','se','ca','au','gr','eg','za','pk','pt','ng','ke','vn','id','pe','ec','ve','cu','no','fi','nl','be','at','cz','ma','th','ph','nz','ie','hr','py','bo','cr','pa','gt','jm']; O=[]
    for i in range(n):
        g=vac(q.uniform(*xs),q.uniform(*ys),z); rr=r*q.uniform(.85,1.1); c=cs[i%len(cs)]; esf(0,0,rr,rr,_ban(c),g,n=36)
        for s in(-1,1): esf(s*.30*rr,-.88*rr,1.22*rr,1,mat('#141019',.35),g,(.23*rr,.10*rr,.30*rr),18); esf(s*.30*rr,-.90*rr,1.22*rr,1,mat('#ffffff',.25,co=.5),g,(.20*rr,.11*rr,.27*rr),18); esf(s*.30*rr,-1.0*rr,1.24*rr,1,mat('#141019',.3),g,(.10*rr,.03*rr,.13*rr),12)
        tubo([(-.24*rr,-.95*rr,.80*rr),(0,-1.0*rr,.70*rr),(.24*rr,-.95*rr,.80*rr)],.035*rr,mat('#141019',.4),g); g['f']=q.uniform(0,6.28); O.append(g)
    return O
def bailan(O,t,a=.18,v=5.):
    for g in O: g.location.z=(g['z0'] if 'z0' in g else 0)+a*abs(math.sin(t*v+g['f'])); g.rotation_euler=(0,.08*math.sin(t*v*.5+g['f']),0)
if K=='7':
    luz((.8,-.6),3.6,(1,.92,.76),'#4f9fe0','#ffe9cc'); jardin(False,5,'#6fae48'); q=random.Random(6)
    casa(-6.6,8.2,6.4,3.4,4.4,'#f6e6cf',(3,2),'#c0603a',balcon=False,marco='#3f8fa0'); casa(6.8,9.4,5.6,3.2,3.8,'#e8c9a0',(3,1),'#c0603a',marco='#3f8fa0')
    torno([(.9,0),(1.0,1.2),(.7,2.0),(.05,2.6)],mat('#f4efe4',.6),None,-1.5,22,3.6,n=40)
    for i,x in enumerate((-9.5,-3.0,3.6,10)): arbol(x,6.0+.6*(i%2),3.8,'#5f9a4a',None,i+3)
    for x in(-5.6,5.4): g=vac(x,3.4,0); torno([(.22,0),(.34,.3),(.28,.55)],mat('#3f8fa0',.4,co=.5),g,n=24); [esf(.2*math.cos(k*1.3),.2*math.sin(k*1.3),.75+.1*(k%2),.16,mat(['#ff4f7a','#ffd23f','#ff7ad0'][k%3],.7),g,n=12) for k in range(6)]
    flores(q,(-8,-3.6),(2.3,6),60); flores(q,(3.6,8),(2.3,6),60); al=mat('#b0303a',.95,bump=.3,esc=26,var=.08); caja(0,.2,.10,6.4,4.0,.04,al,None,.01); [caja(x,.2,.125,.12,3.7,.012,mat('#f0d08a',.9),None,0) for x in(-3.0,3.0)]; [caja(0,y,.125,6.0,.12,.012,mat('#f0d08a',.9),None,0) for y in(-1.6,2.0)]
    MB=vac(0,1.1,.1); torno([(1.0,.62),(1.06,.66),(1.0,.70)],mat('#c99a3a',.3,me=.8,bump=.1),MB,n=60); [caja(.6*math.cos(a),.6*math.sin(a),.31,.08,.08,.62,mat('#6a4226',.5),MB,.01) for a in(.8,2.4,3.9,5.5)]; nubes(80,17,6,3.6)
    fin_decorado(); reparto(fr=(-3.9,-.3,.08),us=(-2.0,-.2,.12),mx=(.1,-.6,.12),de=(2.0,-.3,.12),tr=(.85,2.6,.1),gb=(3.7,-.4,.08),ar=(5.4,.2,.08),it=(-5.6,.6,.08),es=(4.6,1.9,.08),br=(-3.4,1.9,.08)); G=vac(0,0,-90); gl=globo_t(0,0,1.55,.72,G); torno([(.40,.0),(.30,.10),(.08,.14),(.06,.80)],mat('#c99a3a',.3,me=.8),G,n=36)
    MU=gente(16,(-8.5,8.5),(4.0,6.2),0,3); MA=[grupo(lambda g,c=c:maleta(c,g)) for c in('#e8604c','#2f77c9','#ffc83a','#7b4fc9','#2fa090')]
    def torre(g,tp):
        if tp=='p': m=mat('#8a7a6a',.5,me=.4); [tubo([(a*.16,b*.16,0),(a*.07,b*.07,.35),(a*.02,b*.02,.85),(0,0,1.15)],.022,m,g) for a in(-1,1) for b in(-1,1)]; [caja(0,0,z,w,w,.03,m,g,0) for z,w in((.32,.22),(.62,.12))]
        if tp=='n': m=mat('#8fb8d8',.2,co=.8); [caja(0,0,z,w,w,h,m,g,.01) for z,w,h in((.3,.34,.6),(.72,.24,.3),(.95,.14,.2))]; caja(0,0,1.2,.03,.03,.35,mat('#c9d0da',.3,me=.8),g,0)
        if tp=='m': torno([(.24,0),(.20,.08),(.08,.12),(.07,.85),(.13,.88),(.13,.92)],mat('#e8dcc0',.6),g,n=20); esf(0,0,1.04,.09,mat('#ffc83a',.2,me=1),g,n=14); [malla([(s*.05,0,1.02),(s*.24,0,1.14),(s*.10,0,.96)],[(0,1,2)],mat('#ffc83a',.2,me=1),g,bis=.01) for s in(-1,1)]
    TO=[grupo(torre,k) for k in 'pnm']; RG=vac(0,0,-90); caja(0,0,0,2.2,.05,.26,mat('#ffd98a',.4,co=.5),RG,.01); [caja(-1.0+.1*i,-.03,.08 if i%5 else .05,.012,.01,.08 if i%5 else .14,mat('#3a2a1a',.6),RG,0) for i in range(21)]; CH=vac(0,0,0,gl); a_=math.radians(35-90); LA_=math.radians(39); u_=(35+180)/360; mv=min(range(len(gl.data.loops)),key=lambda i:abs(gl.data.uv_layers.active.data[i].uv[0]-u_)+abs(gl.data.uv_layers.active.data[i].uv[1]-(39+90)/180)); d_=gl.data.vertices[gl.data.loops[mv].vertex_index].co.normalized(); CH.location=d_*.70; CH.rotation_euler=d_.to_track_quat('Z','Y').to_euler(); GIRO=-math.pi/2-math.atan2(d_.y,d_.x)+.12; CHk=torno([(.012,.0),(.05,.13),(.012,.15)],mat('#e0261a',.3,co=.7),CH,n=20); esf(0,0,.20,.075,mat('#e0261a',.3,co=.7),CH,n=20)
    TZ=[grupo(taza3,c) for c in ['#e0392b','#2f77c9','#ffffff','#ffc83a']*3]; TT=vac(0,0,-90); torno([(.22,0),(.40,.12),(.42,.34),(.24,.52),(.10,.56)],mat('#c9d0da',.2,me=.9),TT,n=32); esf(0,0,.62,.07,mat('#c99a3a',.3,me=.8),TT,n=12); tubo([(.38,0,.2),(.56,0,.3),(.64,0,.5)],.05,mat('#c9d0da',.2,me=.9),TT)
    TF=vac(0,0,-90); caja(0,0,0,.42,.07,.78,mat('#22242c',.3,co=.8),TF,.05); caja(0,-.04,.02,.36,.01,.64,mat('#101018',.2,co=1),TF,.02); caja(0,-.048,.02,.32,.006,.20,mat('#8a8f9a',.4),TF,.02); BAT=caja(-.10,-.055,.02,.08,.01,.14,mat('#ff3b3b',.4,em=5),TF,.01); CO=confeti(70,['#ff4f6a','#ffd23f','#3fd06a','#4aa8ff','#ff7ad0'])
    W=[((0,-9.2,2.6),(0,1.2,1.35),29),((-2.8,-6.6,1.9),(-2.0,1,1.15),32),((2.8,-6.6,1.9),(2.0,1,1.15),32)]; fi=T0('f6')-.3
    CAM={'f1':('c','fr',dict(off=.35)),'f2':('c','us',dict(off=.3)),'f3':('c','mx',dict(off=.3)),'f4':((1.6,-5.2,1.8),(1.3,.4,1.25),36),'f5':[(0,((.6,-6.2,2.7),(.2,1.0,1.75),36)),(.55,((.1,-1.5,2.75),(0,1.1,2.35),40))],'f6':((.1,-3.2,1.7),(0,2.4,1.15),36),'f7':((0,-10.4,3.6),(0,2.6,1.3),28),'f8':((-.5,-2.6,1.6),(-.1,2.4,1.0),40),'f9':('c','gb',dict(off=-.35)),'f10':'w0','f11':('c','mx',dict(off=.3)),'f12':('c','ar',dict(off=-.4,dist=4.6)),'f13':[(0,((.6,-7.6,2.2),(0,1,1.2),31)),(.45,((3.0,-4.0,1.5),(2.4,-.4,1.05),40))]}
    def FX(c,t,w):
        if t>fi-.02 and c!='tr' and ACT[c].y<1: w['x']+={'mx':-1.35,'us':-1.2,'fr':-1.0,'it':-.9}.get(c,1.25)
        if c=='tr': w['oculto']=t<fi; w['z']=-1.2*(1-ss((t-fi)/.5)); w['ojo']*=.55+.45*ss((t-fi-1.2)/.5) if t<T0('f7') else 1
        if c in('fr','us','mx') and t<T0('f4'): w['mira']=(cl(-ACT[c].x,-.6,.6),.1)
        if T0('f10')<t<T0('f13'): w['sm']=max(w['sm'],.9); w['salta']+=.10*abs(math.sin(t*5+ACT[c].f*2))
        if t>T1('f13')-1.4: w['cej']=(.6,-.2); w['sm']=-.1
    def pinta(t):
        actua(t,K,FX); bailan(MU,t,.12 if t<T0('f10') else .24)
        if t<T0('f7')-.4: 
            for g in MU: g.location.z=-20
        ga=t<fi; G.location=(0,1.1,.80) if ga else (0,0,-90); gl.rotation_mode='ZXY'; gl.rotation_euler=(.55,0,GIRO-(1-ss((t-T0('f5')+.3)/1.2))*(1.6+(T0('f5')-t)*.22 if t<T0('f5')+1 else 0))
        for i,(g,l) in enumerate(zip(TO,('f1','f2','f3'))): k=mue(t-T0(l)-.25,2.2,7) if t>T0(l)+.25 else 0; f_=ss((t-T0('f4')-.4-.2*i)/.3); g.location=((-.36+.36*i),.85,2.98-.10*abs(i-1)) if k>0 and ga and f_<.99 else (0,0,-90); g.scale=(max(.01,.72*k),)*3; g.rotation_euler=(0,(i-1)*.32+1.7*f_*(1 if i else -1),0)
        RG.location=(1.15,.15,1.85+.05*math.sin(t*3)) if T0('f4')-.1<t<T0('f5')+1.5 else (0,0,-90); RG.rotation_euler=(0,-.12+.1*math.sin(t*2),.2)
        k=mue(t-T0('f5')-4.2,2.2,7) if t>T0('f5')+4.2 else 0; CH.scale=(max(.001,k),)*3
        for i,g in enumerate(TZ): k=t-T0('f8')-.15*i; g.location=(-.75+.30*(i%6),.78+.42*(i//6),.80+max(0,1.5*(1-k/.25))) if k>0 else (0,0,-90); g.scale=(1.1,)*3
        TT.location=(2.25,1.9,1.0+.05*math.sin(t*2)) if t>T0('f8') else (0,0,-90); TT.rotation_euler=(0,.35+.2*math.sin(t*2),0)
        for i,g in enumerate(MA): k=t-T0('f7')-.3-.15*i; g.location=(-4.6+2.3*i,-1.55-.1*(i%2),.1+max(0,2.5*(1-k/.3))) if k>0 and (t<T0('f9') or i in(0,4)) else (0,0,-90)
        llueve(CO,t,T0('f10'),T0('f12')); TF.location=(2.05,-1.5,.80+.03*math.sin(t*3)) if t>T0('f13')+.4 else (0,0,-90); TF.rotation_euler=(-.15,.06*math.sin(t*2),.1); BAT.scale=(1,1,.01 if math.sin(t*9)<-.2 else 1)
elif K=='21':
    beach(); 
    AN=vac(60,0,.12); caja(0,6,-.1,40,40,.2,mat('#eef6ff',.5,bump=.4,esc=3,co=.3),AN,.05); [torno([(3.2+i%3,0),(1.8,1.8+i%2),(.2,3.4+i%3)],mat('#cfe6fa',.35,co=.5,bump=.3,esc=2),AN,-11+4.4*i,9+(i%3)*2,0,n=7,liso=False) for i in range(6)]
    TV=vac(61.9,-.4,.12); caja(0,0,.75,1.15,.6,.85,mat('#8a5a34',.5,co=.3),TV,.06); caja(-.10,-.30,.78,.72,.04,.58,mat('#8ad8ff',.3,em=3),TV,.05); [tubo([(0,0,1.18),(s*.4,0,1.75)],.02,mat('#c9d0da',.3,me=.8),TV) for s in(-1,1)]; caja(0,0,.16,1.2,.7,.3,mat('#5a3a26',.6),TV,.02); TV.rotation_euler=(0,0,-.75)
    NIE=vac(130,0,.12); caja(0,10,-.1,60,60,.2,mat('#f0f6ff',.6,bump=.3,esc=3),NIE,.02); [pino(-10+2.6*i,8+2.5*(i%3),4+i%3,mat('#2f6a4a',.9,bump=.6),NIE,mat('#f6faff',.7),i) for i in range(9)]; casa(-2.6,3.2,3.2,2.4,2.2,'#8a5a34',(2,1),'#f0f6ff',NIE); cartel_('VACÍO',2.2,1.2,1.5,.62,'#b5322c',p=NIE); caja(2.2,1.3,.7,.12,.12,1.5,mat('#7a5532',.7),NIE,.01)
    fin_decorado(); reparto(gb=(-3.9,.1),de=(-1.9,-.2),ru=(.5,.2),br=(3.85,-.7),es=(-.95,-1.1),fr=(.95,-1.1),jp=(2.35,-1.25),mx=(5.5,.1),cn=(-5.7,.6),us=(7.1,.8))
    MU=gente(64,(-9.5,9.5),(1.2,7.2),0,7,.62); MU2=gente(34,(-7.5,7.5),(-1.3,1.2),1.0,9,.52); XY2=[(g.location.x,g.location.y) for g in MU2]
    TO=vac(0,0,-90); caja(0,0,.03,1.0,2.0,.04,mat('#17171d',.9,bump=.3,esc=24),TO,.02); caja(.0,0,.034,.34,2.0,.04,mat('#e0303a',.9),TO,.02); caja(.34,0,.036,.34,2.0,.04,mat('#ffc83a',.9),TO,.02)
    GF=[]
    for c in('gb','ru','br'): A=ACT[c]; g=vac(0,0,0,A.p.h); m=mat('#141019',.1,co=1); [esf(s*.30,-.98,.24,1,m,g,(.30,.10,.22),24) for s in(-1,1)]; caja(0,-1.05,.28,.2,.04,.05,m,g,.01); GF.append((c,g))
    SO=vac(0,0,-90); torno([(.03,-.3),(.03,1.8)],mat('#f4efe4',.5),SO,n=10); torno([(1.25,1.55),(.75,1.95),(.03,2.12)],mat('#ff4f5a',.7),SO,n=10,liso=False); PEL=vac(0,0,-90); esf(0,0,0,.42,mat('#ffffff',.4,co=.5),PEL,n=30); esf(0,0,0,.424,mat('#e0392b',.4,co=.5),PEL,(.35,1,1),24)
    CA=[esf(0,0,-90,.05,mat('#8fd8ff',.1,co=1),None,(1,1,1.5),8) for _ in range(10)]; NV=[esf(0,0,-90,.055,mat('#ffffff',.6,em=.4),None,n=6) for _ in range(40)]
    PG=vac(60,0,.12); ne=mat('#1c2030',.4,co=.4); bl=mat('#ffffff',.5); esf(0,0,.85,1,ne,PG,(.52,.46,.85),36); esf(0,-.16,.78,1,bl,PG,(.40,.36,.68),30); esf(0,0,1.62,.40,ne,PG,n=30); [esf(s*.15,-.33,1.66,1,bl,PG,(.13,.08,.16),18) for s in(-1,1)]; OP=[esf(s*.15,-.41,1.66,1,ne,PG,(.06,.03,.08),12) for s in(-1,1)]; k=torno([(.09,0),(.01,.24)],mat('#ff9a2a',.4),PG,0,-.36,1.50,n=16); k.rotation_euler=(1.6,0,0); AL=[vac(s*.50,0,1.15,PG) for s in(-1,1)]; [esf(0,0,-.32,1,ne,g,(.09,.22,.42),18) for g in AL]; [esf(s*.2,-.2,.05,1,mat('#ff9a2a',.5),PG,(.18,.28,.06),14) for s in(-1,1)]
    W=[((0,-10.0,3.0),(0,1.2,1.2),29),((0,-12.5,6.2),(0,2.6,1.0),30)]
    yv=T0('y11'); yv2=yv+(T1('y11')-yv)*.52; lleno=T0('y5')+1.6
    CAM={'y1':((-1.5,-10.5,2.6),(-.5,3,1.6),29),'y2':('c','gb',dict(off=.35)),'y3':((-1.6,-6.2,1.8),(-1.6,-.4,.95),36),'y4':('c','ru',dict(off=.3)),'y5':[(0,'w0'),(.5,'w1')],'y6':('c','br',dict(off=-.35)),'y7':((0,-14.5,7.6),(0,2.8,.9),30),'y8':((-.7,-4.6,1.2),(-.75,-1.1,.85),46),'y9':((.7,-4.6,1.2),(.75,-1.1,.85),46),'y10':((2.1,-4.7,1.2),(2.3,-1.3,.8),46),'y11':[(0,((130.4,-7.6,2.0),(130.0,3.2,1.5),32)),(.52,((60.6,-6.4,1.7),(60.8,.2,1.05),36))],'y12':((0,-9.6,2.6),(0,1.0,1.1),29),'y13':('c','ru',dict(off=.3)),'y14':('c','gb',dict(off=.3)),'y15':('c','cn',dict(off=.4)),'y16':('c','mx',dict(off=-.3)),'y17':((0,-10.6,3.0),(0,1.4,1.2),29)}
    PSO=max(.32,(T1('y17')+.3-T0('y17')-1.0-1.2)/9); ORD_=['us','cn','ru','gb','de','fr','jp','br','es','mx']; SOLO=dict(gb='y2',de='y3',ru='y4',br='y6')
    def FX(c,t,w):
        solo=SOLO.get(c,'y5'); a=T0(solo)-(.35 if c in SOLO else -.6)
        if c=='mx' and t<T0('y2')-.12:
            w['x']=-ACT[c].x-7.5+3.3*(t-T0('y1')); w['y']=-.6; w['salta']=.35*abs(math.sin(t*8)); w['gira']=.8; w['sm']=1.1; w['op']=.6; w['mira']=(.8,.3); w['oculto']=False; return
        if t<a: w['oculto']=True
        w['x']+=(-7 if ACT[c].x<0 else 7)*(1-ss((t-a)/.5)); w['salta']+=.3*abs(math.sin((t-a)*9))*(t-a<.6)
        if lleno<t<yv: w['x']+=.05*math.sin(t*14+ACT[c].f*5); w['incl']*=.4
        if c in('es','fr') and en(t,'y8','y9'): w['mira']=(.9 if c=='es' else -.9,.1)
        if c=='jp' and en(t,'y10'): w['mira']=(.9*math.sin(t*2),.5)
        if t>T0('y12')-.12 and c=='ru': w['y']-=3.15; w['x']-=.5
        if t>T0('y17')+1.0: i=ORD_.index(c); u=t-T0('y17')-1.0-PSO*i; w['x']+=(11 if ACT[c].x>0 else -11)*ss(u/1.4); w['salta']+=.25*abs(math.sin(u*8))*(0<u<1.4); w['gira']=(.9 if ACT[c].x>0 else -.9)*ss(u/.3)
        for q,g in GF:
            if q==c: k=ss((t-T0(solo)-.1)/.2)*(t<T0('y12')); g.scale=(max(.001,k),)*3; g.location=(0,0,.75*(1-k))
    def pinta(t):
        actua(t,K,FX)
        for i,g in enumerate(MU): f_=lleno-1.4+.03*i; g.location.z=(.07*abs(math.sin(t*6+g['f']))+7*max(0,1-(t-f_)/.35)) if f_<t<T0('y12')-.05 else -20
        for i,g in enumerate(MU2): f_=T0('y6')+.8+.05*i; x,y=XY2[i]; tapa=abs(x)<3.4 and y<.4; g.location.z=(1.55+.06*abs(math.sin(t*6+g['f']))+6*max(0,1-(t-f_)/.35)) if f_<t<yv and not tapa else -20
        TO.location=(-1.9,-1.75,0) if T0('y3')-.2<t<T0('y5') else (0,0,-90); TO.rotation_euler=(0,0,.12)
        SO.location=(.05,-1.45,0) if T0('y7')<t<yv else (0,0,-90); SO.rotation_euler=(0,.30+.05*math.sin(t*3),0)
        g=t-T0('y5'); PEL.location=(6*math.sin(g*1.1),1.0,3.4+1.2*math.sin(g*2.2)) if 0<g and t<yv else ((-5.6+3.3*(t-T0('y1')),-.9,.45+1.7*abs(math.sin(t*3.2))) if t<T0('y2')-.12 else (0,0,-90)); PEL.rotation_euler=(t*3,t*2,0)
        for i,o in enumerate(CA): u=(t*.9+i/10)%1; x,y=ACT['ru'].xt; o.location=(x+(.7+.3*u)*math.cos(i*2.1),y-.7,1.9-1.5*u) if en(t,'y4') else (0,0,-90)
        PG.rotation_euler=(0,.05*math.sin(t*2.2),-.25+.05*math.sin(t*1.3))
        for i,a in enumerate(AL): a.rotation_euler=(0,(-1)**i*.25*(1+math.sin(t*3)),0)
        b=1-.93*max(0,1-abs((t%2.1)-.1)/.1)
        for o in OP: o.scale=(.06,.03,.08*b)
        for i,o in enumerate(NV): u=(t*.22+i*.137)%1; X=130 if t<yv2 else 60; o.location=(X+9*math.sin(i*2.7)+.5*math.sin(t+i),-3+8*((i*.37)%1),6.5*(1-u)) if yv-.2<t<T0('y12') else (0,0,-90)
elif K=='10':
    market(); [(caja(x,1.9,.44,1.5,1.4,.88,mat('#a9713f',.6,co=.2,bump=.2,esc=9),None,.04),[caja(x,1.19,.2+.24*k,1.42,.03,.16,mat('#c08a50',.6),None,.01) for k in range(3)]) for x in(-3.0,0,2.6)]; fin_decorado(); reparto(us=(-3.9,.1),de=(-1.9,-.2),gb=(.1,.1),jp=(1.9,-.3),in_=(3.7,.1),ch=(5.3,-.4),co=(-5.6,.6),cl=(6.9,.9),mx=(-3.0,1.9,.9),es=(2.6,1.9,.9),br=(.0,1.9,.9))
    BI=vac(0,0,-90); caja(0,0,0,1.5,.04,.72,mat('#6fae7a',.7),BI,.02); caja(0,-.025,0,1.36,.01,.60,mat('#dff0d8',.8),BI,.01); torno([(.22,-.03),(.22,-.02)],mat('#6fae7a',.7),BI,n=30).rotation_euler=(1.57,0,0); texto3('$',0,-.045,0,.34,mat('#ffffff',.6),BI,.006)
    def moneda(g,s,c='#ffc83a',r=.42): k=torno([(r,-.05),(r+.03,-.03),(r+.03,.03),(r,.05)],mat(c,.25,me=.9),g,n=48); k.rotation_euler=(1.57,0,0); texto3(s,0,-.055,0,.52*r/.42,mat('#8a5a10',.5) if c=='#ffc83a' else mat('#5a6068',.5),g,.015)
    EU=grupo(moneda,'€','#c9d0da'); LIB=grupo(moneda,'£'); YE=[grupo(moneda,'¥','#ffc83a',.26) for _ in range(14)]; MU=[]
    for i in range(3): g=vac(0,0,-90); r=.40; k=torno([(r,-.05),(r+.03,-.03),(r+.03,.03),(r,.05)],mat('#ffc83a',.22,me=.95),g,n=48); k.rotation_euler=(1.57,0,0); globo_t(0,-.05,0,.28,g).scale=(1,.35,1); MU.append(g)
    CAF=vac(0,0,-90); taza3(CAF,'#ffffff'); PAN=vac(0,0,-90); esf(0,0,.16,.3,mat('#d9964a',.7,bump=.3,esc=14,var=.15),PAN,(1.5,.8,.7),24); [caja(-.22+.2*i,-.0,.35,.05,.34,.03,mat('#f0c080',.8),PAN,.01,rz=.4) for i in range(3)]
    SC_=[]; sc=mat('#b08a5a',.95,bump=.6,esc=26,var=.1)
    for i in range(40): g=vac(0,0,-90); torno([(.02,0),(.36,.03),(.42,.25),(.38,.52),(.20,.62),(.24,.74)],sc,g,n=22); esf(0,-.40,.30,.09,mat('#5a3018',.5),g,(1,.35,1.4),12); SC_.append(g)
    PR_=['1','4','0,5','12','7','2','30','9','1,5','6']; ET=[etiqueta(PR_[i],1.05,None,['#ffd23f','#8ad8ff','#8aff9a','#ff9a8a'][i%4]) for i in range(10)]
    W=[((0,-9.4,2.5),(0,1.4,1.35),29),((-2.8,-6.8,1.9),(-2.4,1,1.2),32),((3.4,-6.8,1.9),(3.0,1,1.2),32)]
    CAM={'r1':((-.8,-10.2,3.0),(0,2.2,1.7),29),'r2':('c','us',dict(off=.3)),'r3':('c','de',dict(off=.3)),'r4':('c','gb',dict(off=-.3)),'r5':((1.7,-5.6,1.4),(2.3,-.3,.95),38),'r6':[(0,((0,-6.4,1.8),(0,-.6,1.35),34)),(.45,((0,-5.6,1.6),(0,-1.6,1.25),34))],'r7':('c','in',dict(off=-.3)),'r8':('c','ch',dict(off=-.4,dist=5.6)),'r9':((3.6,-6.4,1.8),(4.3,.1,1.05),34),'r10':[(0,((4.0,-7.6,2.0),(4.2,.3,1.3),32)),(.62,((4.4,-7.4,2.2),(4.6,.4,1.6),31))],'r11':((-5.2,-5.6,1.6),(-5.3,.4,.95),40),'r12':((5.2,-5.0,1.3),(5.2,-.4,.95),40),'r13':'w0','r14':('c','cl',dict(off=-.4)),'r15':((4.6,-7.0,1.8),(5.2,.4,1.1),34),'r16':((-2.6,-3.6,1.9),(-2.9,1.8,1.15),36)}
    def FX(c,t,w):
        if c=='cl' and t>T0('r15')+2.2: w['op']=0; w['sm']=0; w['mira']=(-.7,.2); w['ojo']=1.1
        if c in('ch','in','es') and T0('r15')+1.5<t<T1('r15')+.3: w['mira']=(.9,.1); w['op']=.35; w['w']=.10; w['sm']=0; w['cej']=(.5,.2)
        if c=='co' and T0('r11')-.3<t<T0('r13'): w['cej']=(.6,-.5)
    def pinta(t):
        actua(t,K,FX)
        for g,c,i,s in((BI,'us','r2',.9),(EU,'de','r3',1.),(LIB,'gb','r4',1.)): x,y=ACT[c].xt; pop(g,t,T0(i)+.1,(x+.98,y-1.1,.47+.06*math.sin(t*3)),s,T0('r6')-.1,(-.1,.05*math.sin(t*3),.35*math.sin(t*2)))
        x,y=ACT['jp'].xt
        for i,g in enumerate(YE): k=t-T0('r5')-.2-.10*i; g.location=(x+.85+.36*(i%3)-.1*(i//3),y-.75,.28+.30*(i//3)+max(0,1.8*(1-k/.25))) if k>0 and t<T0('r6')-.1 else (0,0,-90); g.rotation_euler=(0,0,.2*math.sin(t*2+i))
        for i,g in enumerate(MU): pop(g,t,[T0('r6')+2.0,T0('r6')+3.2,T0('r6')+4.6][i],((-1.25,0,1.25)[i],-1.9,1.75),1.05,T0('r7')-.1,(0,0,.5*math.sin(t*2+i)))
        pop(CAF,t,T0('r6')+3.3,(-.05,-1.95,.72),2.0,T0('r7')-.1); pop(PAN,t,T0('r6')+4.7,(1.25,-1.95,.72),1.1,T0('r7')-.1)
        x,y=ACT['ch'].xt; b=T0('r10')+.3
        for i,g in enumerate(SC_):
            k=t-b-.075*i; c_=i%8; f=i//8; X=x-1.3+.62*c_+(.3 if f%2 else 0); Y=y+2.75+.12*(i%2); s=cl(k/.5); g.location=(-9+(X+9)*s,Y,.60*f+4.4*s*(1-s)) if 0<k and t<T0('r16') else (0,0,-90); g.rotation_euler=(0,.3*(1-s),i*0)
        for i,o in enumerate(ET): pop(o,t,T0('r13')+1.2+.14*i,(-6.2+1.4*i,-1.0-.5*(i%2),2.75+.45*(i%3)),1.,T0('r14')-.1,(0,.12*math.sin(t*3+i),0))
elif K=='24':
    sit.VAR='n'; plaza(); area(-4,-9,6.5,0,0,1,900,6,(1,.88,.70)); area(5,-8,5.5,0,0,1,650,5,(.80,.86,1)); esf(-13,60,24,3.0,mat('#fff3cf',1,em=1.8),None,n=40); fin_decorado(); reparto(ch=(-3.6,-1.0),mx=(-1.6,-.6),br=(.2,-.9),de=(2.0,-.6),co=(3.8,-.8),it=(5.4,-.2),fr=(-5.6,-.4),es=(1.1,1.0),us=(3.0,1.1),ar=(-2.5,1.1),jp=(-.6,1.0),in_=(4.9,1.2))
    CA=vac(0,0,-90); [caja(s*1.05,.05,-2.0,.10,.10,4.2,mat('#7a4a2a',.5),CA,.01) for s in(-1,1)]; caja(0,0,0,2.5,.10,2.4,mat('#fffdf6',.7),CA,.04); caja(0,-.03,.98,2.5,.10,.5,mat('#d8263a',.5,co=.4),CA,.04); texto3('ENERO',0,-.10,.97,.34,mat('#ffffff',.5),CA,.01); DI_=[]
    for i in range(28): x=-1.02+.34*(i%7); z=.52-.36*(i//7); caja(x,-.06,z,.30,.02,.30,mat('#f0ead8',.8),CA,.01); DI_.append(esf(x,-.09,z,.115,mat(['#ff4f6a','#ffb52e','#3fd06a','#4aa8ff','#ff7ad0'][i%5],.4,em=.3),CA,(1,.4,1),12))
    FU=[[esf(0,0,-90,.075,mat(c,.4,em=14),None,n=6) for _ in range(30)] for c in ['#ff5a6a','#ffd23f','#6affa0','#6ac8ff','#ff8ae0','#ffffff','#ffa040']]; FA=[]
    for i in range(12): g=vac(0,0,-90); c=['#ff4f5a','#ffb52e','#ff7ad0','#6ad0ff'][i%4]; esf(0,0,0,.24,mat(c,.6,em=2.6),g,(1,1,.9),18); torno([(.10,.20),(.10,.25)],mat('#3a2a20',.5),g,n=14); torno([(.10,-.25),(.10,-.20)],mat('#3a2a20',.5),g,n=14); FA.append(g)
    PI=vac(0,0,-90); caja(0,0,0,.95,.42,.42,mat('#ff4f8a',.9,bump=.6,esc=16),PI,.05); caja(-.42,0,.42,.26,.34,.62,mat('#ffc83a',.9,bump=.6,esc=16),PI,.05); caja(-.62,0,.62,.34,.30,.24,mat('#3fd06a',.9,bump=.6,esc=16),PI,.04); [caja(a,b,-.38,.14,.12,.40,mat(['#4aa8ff','#3fd06a'][j%2],.9,bump=.6,esc=16),PI,.02) for j,(a,b) in enumerate(((-.36,-.12),(-.36,.12),(.36,-.12),(.36,.12)))]; caja(0,0,2.4,.02,.02,4.4,mat('#3a2a20',.7),PI,0)
    CO=confeti(110,['#ff4f6a','#ffd23f','#3fd06a','#4aa8ff','#ff7ad0','#ffffff'],(-6.5,6.5),(-2.2,2.5)); BG=vac(0,0,-90); caja(0,0,0,1.7,.06,.6,mat('#fffaf0',.7),BG,.03); texto3('HUELGA',0,-.05,0,.36,mat('#d8263a',.6),BG,.008); caja(0,.03,-.8,.06,.06,1.2,mat('#8a5a34',.6),BG,.01)
    PE=vac(0,0,-90); caja(0,0,.0,1.6,.05,.75,mat('#fff6e4',.7),PE,.03); texto3('CERRADO',0,-.04,.13,.28,mat('#c0202e',.6),PE,.006); texto3('ESTOY DE FIESTA',0,-.04,-.17,.155,mat('#5a3a26',.6),PE,.004); ZZ=[rot3('z',.40,'#ffffff',.03) for _ in range(6)]
    W=[((0,-9.8,2.8),(0,1.0,1.9),28),((0,-11.6,3.6),(0,3,2.9),28)]; f0,f1=T0('q8')-.1,T0('q13')-.1; dq=T1('q12')-3.4
    CAM={'q1':((-2.8,-7.6,2.3),(-3.0,.4,2.25),32),'q2':('c','ch',dict(off=.35,dist=5.8)),'q3':('c','mx',dict(off=.3)),'q4':((-3.2,-6.4,1.9),(-3.2,0,1.95),33),'q5':('c','br',dict(off=-.3)),'q6':('c','de',dict(off=-.3)),'q7':('c','ch',dict(off=.3,dist=4.0)),'q8':'w1','q9':((3.4,-7.2,1.8),(3.6,-.6,1.4),34),'q10':((4.4,-6.2,1.9),(5.1,-.2,1.3),36),'q11':((2.0,-8.0,2.2),(1.6,.2,1.5),31),'q12':[(0,'w0'),(.30,((-2.2,-7.0,2.0),(-1.8,.6,1.9),31)),(.55,((1.6,-5.6,1.8),(1.9,.4,1.3),34))],'q13':((-4.6,-6.6,1.9),(-4.8,-.3,1.35),35),'q14':('c','mx',dict(off=.3)),'q15':((0,-9.4,2.4),(0,.6,1.2),29)}
    def FX(c,t,w):
        if f0<t<dq: w['salta']+=.26*abs(math.sin(t*6.5+ACT[c].f*3)); w['sm']=1.05; w['cej']=(.4,-.05); w['op']=w['op'] if w['op'] is None else .45+.4*math.sin(t*8+ACT[c].f*4); w['x']+=.35*math.sin(t*1.6+ACT[c].f); w['gira']+=.4*math.cos(t*1.6+ACT[c].f)
        if (t>dq and c not in('fr','mx')) or t>T0('q15'): w.update(ojo=.32,sm=-.35,cej=(.2,-.3)); w['cab']=.12; w['salta']=0; w['incl']=.18*math.sin(ACT[c].f*7)
        if c in('mx','br','it','co','es') and T0('q1')<t<T0('q7'): w['sm']=max(.8,w['sm'])
    def pinta(t):
        actua(t,K,FX); CA.location=(-2.7,2.3,3.55+.02*math.sin(t*2)) if t<f0 else (0,0,-90); CA.rotation_euler=(0,.008*math.sin(t*1.7),0); CA.scale=(.86,)*3
        for i,o in enumerate(DI_): k=mue(t-T0('q1')-1.6-.05*i,2.4,8) if t>T0('q1')+1.6+.05*i else 0; o.scale=tuple(a*max(.01,k*.115) for a in(1,.4,1))
        for k,L in enumerate(FU):
            p=2.1; v=t-f0-.33*k; u=v%p; n=int(v//p) if v>0 else -1; r=random.Random(k*31+n); X,Z=r.uniform(-7,7),r.uniform(6.0,9.0)
            for i,o in enumerate(L):
                if n<0 or t>dq+.6: lejos(o); continue
                if u<.5: o.location=(X,7.4,1+(Z-1)*u/.5) if i<3 else (0,0,-90); o.scale=(.075,)*3; continue
                a=i*2.39996; h=1-2*(i+.5)/30; s=math.sqrt(1-h*h); v2=u-.5; R_2=2.0*(1-math.exp(-2.6*v2)); o.location=(X+R_2*s*math.cos(a),7.4+R_2*s*math.sin(a)*.3,Z+R_2*h-.55*v2*v2); o.scale=(.075*max(.05,1-v2/1.55),)*3
        for i,g in enumerate(FA): u=t-f0-.25*i; g.location=(-6.5+1.18*i+.3*math.sin(t+i),2.2+.5*(i%3),1.6+.62*u) if 0<u<12 else (0,0,-90)
        PI.location=(-4.2,.2,3.1) if f0<t<T0('q13')-.1 else (0,0,-90); PI.rotation_euler=(0,.45*math.sin(t*2.8),.3)
        llueve(CO,t,f0,dq); x,y=ACT['fr'].xt; BG.location=(x+1.15,y+.35,2.05+.10*abs(math.sin(t*4))) if en(t,'q13') else (0,0,-90)
        PE.location=(2.0,-2.0,.86) if T0('q12')+(T1('q12')-T0('q12'))*.5<t<T0('q13')-.1 else (0,0,-90); PE.rotation_euler=(-.05,.04*math.sin(t*2),0); PE.scale=(1.2,)*3
        for i,o in enumerate(ZZ): c=['de','us','br','es','jp','it'][i]; v=(t*.4+i*.21)%1; x,y=ACT[c].xt; o.location=(x+.6+.3*v,y-.4,1.7+1.0*v) if t>T0('q15')-.5 else (0,0,-90); o.scale=(max(.01,math.sin(math.pi*v)),)*3; o.rotation_euler=(math.pi/2,0,0)
    SAC+=[(f0+.05,9)]
elif K=='13':
    cuarto(20,11,6.6,'#dfe8f0','#c3ccd6',zoc='#2f77c9',mad=False,y0=4.4,luz_=(1,.95,.88)); [ventana(-7.6+5.05*i,3.2,3.9,4.2,y=4.35,col='#8ac8f8',e=1.6,marco='#8a96a4') for i in range(4)]
    PN=vac(1.2,2.7,0); caja(0,0,3.3,5.4,.25,2.6,mat('#171b28',.4,co=.4),PN,.08); [caja(s*2.2,0,5.6,.08,.08,2.2,mat('#8a96a4',.4,me=.7),PN,0) for s in(-1,1)]; texto3('SALIDAS',-1.3,-.15,4.28,.42,mat('#ffd23f',.4,em=1.6),PN,.01)
    for i in range(4): caja(0,-.13,3.72-.52*i,5.1,.02,.44,mat('#242a3c',.5),PN,.01); texto3(str(i+1),-2.3,-.16,3.72-.52*i,.36,mat('#8ad8ff',.4,em=1.2),PN,.01)
    TI=vac(6.4,2.2,0); caja(0,0,.6,2.6,.9,1.2,mat('#e8604c',.5,co=.3),TI,.05); caja(0,.4,2.0,2.6,.10,1.7,mat('#fff6e4',.6),TI,.03); caja(0,-.1,3.0,3.0,1.3,.12,mat('#e8604c',.6),TI,.03); caja(0,-.76,3.05,3.0,.06,.46,mat('#e8604c',.6),TI,.02); texto3('RECUERDOS',0,-.80,3.05,.30,mat('#ffffff',.6),TI,.01)
    for i in range(15): x,z=-.95+.48*(i%5),1.55+.45*(i//5); caja(x,.32,z,.40,.05,.32,mat(['#8ad8ff','#8aff9a','#ffd23f','#ff9a8a'][i%4],.5),TI,.03); texto3('AQUÍ',x,.28,z,.13,mat('#23304a',.6),TI,.004)
    fin_decorado(); FIL=[(texto3(a,.2,-.16,3.72-.52*i,.36,mat('#ffffff',.4,em=1.0),PN,.01),texto3(b,.2,-.16,3.72-.52*i,.36,mat('#ffe06a',.4,em=1.6),PN,.01)) for i,(a,b) in enumerate(zip(('PARÍS','TOKIO','LIMA','ROMA'),('CASA','CASA','CASA VÍA CASA','CASA')))]
    reparto(es=(-4.4,.1),jp=(-2.5,-.4),fr=(-.7,.0),us=(4.6,.2),co=(1.2,-.3),ar=(2.8,-.2),it=(-6.2,.6),gb=(-3.4,1.5),mx=(.4,1.4),br=(6.4,.5))
    MA=[(grupo(lambda g,c=c:maleta(c,g)),c2) for c,c2 in(('#e8604c','es'),('#2f77c9','fr'),('#ffc83a','us'),('#7b4fc9','ar'),('#2fa090','it'),('#ff7ad0','br'),('#5fae3c','mx'))]; CM=vac(0,0,-90); caja(0,0,0,.62,.30,.42,mat('#22242c',.4,co=.5),CM,.05); k=torno([(.16,0),(.18,.22),(.15,.24)],mat('#3a3e4a',.3,me=.6),CM,0,-.12,0,n=28); k.rotation_euler=(1.57,0,0); caja(.16,-.05,.27,.16,.14,.12,mat('#e8eef8',.3,em=.5),CM,.02); FL=punto(0,0,-90,0,(1,1,1),.3)
    IM=vac(0,0,-90); caja(0,0,0,1.7,.10,1.15,mat('#8ad8ff',.4,co=.6),IM,.08); globo_t(-.48,-.08,.02,.30,IM).scale=(1,.3,1); texto3('RECUERDO',.30,-.07,.20,.20,mat('#23304a',.5),IM,.008); texto3('DE AQUÍ',.30,-.07,-.10,.22,mat('#d8263a',.5),IM,.008)
    AV=vac(0,0,-90); b=mat('#f6f7fa',.3,co=.7); torno([(.02,-1.55),(.30,-.9),(.44,0),(.42,.7),(.25,1.1),(.02,1.25)],b,AV,n=30).rotation_euler=(0,1.57,0); caja(-1.3,0,.42,.45,.07,.7,mat('#e0392b',.4),AV,.03); caja(.1,-.1,-.12,.7,.5,.08,b,AV,.03)
    W=[((0,-9.6,2.6),(0,1.6,1.9),28),((.6,-7.0,2.2),(.9,2.0,2.4),30)]
    CAM={'u1':((-1.0,-10.2,3.0),(0,1.8,2.1),28),'u2':('c','es',dict(off=.35)),'u3':((-2.8,-6.4,1.8),(-2.6,.4,1.1),33),'u4':('c','jp',dict(off=.35)),'u5':('c','fr',dict(off=-.3)),'u6':((.4,-6.2,2.4),(1.2,2.4,3.1),31),'u7':('c','us',dict(off=-.3)),'u8':((4.0,-6.6,1.9),(4.4,.0,1.75),34),'u9':('c','co',dict(off=.3)),'u10':((0,-8.4,2.0),(0,.6,1.2),30),'u11':('c','ar',dict(off=-.3)),'u12':((0,-9.8,2.8),(0,1.4,1.7),28)}
    def FX(c,t,w):
        if en(t,'u10'): w.update(sm=-.3,cej=(.4,-.3)); w['mira']=(w['mira'][0]*.5,-.4); w['salta']*=.2
        if t>T0('u12')+1.2: u=t-T0('u12')-1.2-.4*ACT[c].f*.5; w['x']+=13*ss(u/1.9); w['gira']=.9*ss(u/.3); w['salta']+=.3*abs(math.sin(u*9))*(u>0)
        if en(t,'u6'): w['mira']=(cl((1.2-ACT[c].x)*.3,-1,1),1); w['cab']=-.15
    def pinta(t):
        actua(t,K,FX)
        for g,c in MA: x,y=ACT[c].xt; g.location=(x-1.0,y-.15,.06*abs(math.sin(t*9))*(t>T0('u12')+1.2))
        x,y=ACT['jp'].xt; CM.location=(x+.80,y-.75,.95+.03*math.sin(t*3)) if t<T0('u12') else (0,0,-90); f=t-T0('u4')-1.5; FL.location=(x+.8,y-1.4,1.1); FL.data.energy=750*math.exp(-9*f) if 0<f<.6 else 0
        for i,(a,b_) in enumerate(FIL): k=t-T0('u6')-.6-.9*i; s=1 if k<0 else 1-cl(k/.12); a.scale=(1,max(.001,s),1); b_.scale=(1,max(.001,cl((k-.12)/.12)),1); a.hide_render=s<.03; b_.hide_render=k<.13
        pop(IM,t,T0('u8')+1.6,(4.6,.15,2.72),1.0,T1('u8')+.1,(-.05,.05*math.sin(t*3),.12*math.sin(t*2)))
        u=((t-SC[K]['t0'])*.10)%1; AV.location=(-12+26*u,4.0,2.2+2.6*u); AV.scale=(.9,)*3; AV.rotation_euler=(0,-.12,0)
elif K=='14':
    luz((.7,-.55),3.8,(1,.92,.74),'#3f9af0','#ffeccc'); llano('#6fae48',9,5,3,bump=.9,esc=6,var=.18); q=random.Random(7); [monte(x,y,r,h,'#6d7fa8','#f4f7ff',i,60) for i,(x,y,r,h) in enumerate(((-22,62,17,15),(-2,72,14,18),(20,60,19,14)))]
    caja(0,2.6,.02,90,6.6,.1,mat('#4b4a52',.9,bump=.3,esc=12,var=.1),None,0); [caja(-30+i*2.6,2.6,.075,1.3,.14,.012,mat('#ffd23f',.8),None,0) for i in range(24)]; [caja(0,y,.075,90,.12,.012,mat('#f4efe4',.8),None,0) for y in(-.5,5.7)]
    for i in range(26): x=q.uniform(-24,24); y=q.uniform(8,24); arbol(x,y,q.uniform(2.4,4.4),q.choice(['#3f8f3a','#4fa23c','#6aa83a']),None,i,0)
    flores(q,(-9,9),(6.2,8),80); nubes(85,19,6,4)
    SM=vac(7.0,6.4,0); caja(0,0,1.6,.14,.14,3.2,mat('#3a3e4a',.5),SM,.01); caja(0,-.02,3.5,.6,.35,1.5,mat('#22242c',.5),SM,.06)
    fin_decorado(); LUZ=[esf(0,-.22,3.95-.45*i,.17,mat(c,.4,em=5),SM,(1,.5,1),18) for i,c in enumerate(('#ff3b3b','#ffc83a','#3fd06a'))]
    CO=['#2f7fe0','#e0392b','#ffc83a','#2fa05a','#7a5ae0','#ff7a3a','#f4f6fa','#ff7ad0','#2fb0a0','#8a5a34']
    reparto(gb=(-1.9,.6,.95,.25),jp=(-5.4,.6,.95,.25),us=(1.9,.6,.95,-.25),it=(5.4,.6,.95,-.25),fr=(1.9,4.3,.95,-.25),ar=(-1.9,4.3,.95,.25),br=(5.4,4.3,.95,-.25),de=(-5.4,4.3,.95,.25),ch=(8.9,.6,.95,-.2),mx=(-8.9,.6,.95,.2),es=(8.9,4.3,.95,-.2),co=(-8.9,4.3,.95,.2))
    AU={c:vac(0,0,-90) for c in ACT}
    for i,(c,g) in enumerate(AU.items()):
        s=1 if ACT[c].x<0 else -1; k=vac(0,0,0,g); k.rotation_euler=(0,0,0 if s>0 else math.pi); m=mat(CO[i%10],.22,co=.9); caja(0,0,.62,3.1,1.7,.66,m,k,.2); caja(-.5,0,1.0,1.5,1.5,.35,mat('#2a2230',.7),k,.12); caja(1.02,0,1.15,.07,1.35,.50,mat('#bfe6ff',.05,co=1),k,.02,ry=-.35)
        for a in(-1,1):
            for b in(-1,1): w=torno([(.33,-.11),(.37,-.09),(.37,.09),(.33,.11)],mat('#1c1c22',.8),k,a*1.0,b*.80,.37,n=20); w.rotation_euler=(1.57,0,0); w=torno([(.19,-.125),(.19,.125)],mat('#c9d0da',.3,me=.8),k,a*1.0,b*.80,.37,n=14); w.rotation_euler=(1.57,0,0)
        [esf(1.55,b*.5,.7,.15,mat('#fff6d8',.3,em=2),k,(.5,1,1),12) for b in(-1,1)]
    LEJ=[]
    for i in range(60): g=vac(0,0,-90); coche(0,0,CO[i%10],0,g); g.scale=(.9,)*3; LEJ.append(g)
    FL=[vac(0,0,-90) for _ in range(2)]; [(caja(0,0,0,1.5,.12,.44,mat(c,.5,em=.4),g,.03),malla([(.65,-.07,.5),(1.35,-.07,0),(.65,-.07,-.5),(.65,.07,.5),(1.35,.07,0),(.65,.07,-.5)],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],mat(c,.5,em=.4),g)) for g,c in zip(FL,('#ffd23f','#8ad8ff'))]
    AN=rot3('1967',1.5,'#ffd23f',.16); SEN=[]
    for i in range(16): g=vac(0,0,-90); caja(0,0,0,.05,.05,1.2,mat('#8a96a4',.4,me=.7),g,0); k=torno([(.42,-.02),(.42,.02)],mat(['#2f5fd0','#e0392b','#ffd23f'][i%3],.5),g,0,-.03,.85,n=[30,30,4][i%3],liso=False); k.rotation_euler=(1.57,0,0); caja(0,-.07,.85,.40,.02,.10,mat('#ffffff',.6),g,.01); SEN.append(g)
    BOC=[rot3(s,.75,c,.08) for s,c in(('¡PIIII!','#ffd23f'),('¡MOOC!','#ff7a5a'),('¡TUUU!','#8ad8ff'),('¡PIP PIP!','#ffffff'))]; PAN=vac(0,0,-90); torno([(.02,-.75),(.16,-.6),(.19,0),(.16,.6),(.02,.75)],mat('#d9964a',.7,bump=.3,esc=12,var=.15),PAN,n=20).rotation_euler=(0,1.57,0)
    GU=vac(0,0,-90); m=mat('#c9803a',.35,co=.7); esf(0,0,0,.42,m,GU,(1,.28,1),30); esf(.45,0,0,.32,m,GU,(1,.35,1),30); esf(.1,-.11,0,.13,mat('#2a1a10',.8),GU,(1,.2,1),18); caja(1.15,0,0,1.2,.08,.13,mat('#6a4226',.5),GU,.02); caja(1.85,0,0,.3,.09,.22,mat('#6a4226',.5),GU,.03); [caja(.75,-.10,-.04+.027*i,2.0,.008,.008,mat('#ffffff',.3,me=.6),GU,0) for i in range(4)]
    BL=vac(0,0,-90); esf(0,0,0,.40,mat('#ffffff',.3,co=.6),BL,n=40); fi=(1+5**.5)/2
    for v in [(0,s,t_*fi) for s in(-1,1) for t_ in(-1,1)]+[(s,t_*fi,0) for s in(-1,1) for t_ in(-1,1)]+[(t_*fi,0,s) for s in(-1,1) for t_ in(-1,1)]: d=Vector(v).normalized(); e=esf(*(d*.382),.125,mat('#20202a',.4),BL,(1,1,.25),14); e.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    NO=[]
    for i in range(6): g=vac(0,0,-90); m=mat(['#ffd23f','#ff7ad0','#6ad0ff'][i%3],.4,em=.4); esf(0,0,0,.13,m,g,(1.25,.6,1),14); caja(.13,0,.28,.04,.05,.6,m,g,.01); NO.append(g)
    W=[((0,-9.6,3.0),(0,2.0,1.2),29)]; sw=T0('i6'); se2=T0('i7')
    CAM={'i12':((0,.1,2.15),(-1.75,4.2,1.85),34),'i1':((0,-10.0,3.2),(0,2.4,1.4),29),'i2':((-1.0,-4.4,1.9),(-1.6,.5,1.55),40),'i3':((-4.6,-4.4,1.9),(-5.1,.5,1.55),40),'i4':((1.0,-4.6,1.9),(1.6,.5,1.6),40),'i5':'w0','i6':((0,-15,8.0),(0,4,.6),32),'i7':((0,-9.0,2.4),(0,2,2.0),30),'i8':((4.6,-4.6,1.9),(5.2,.5,1.55),40),'i9':((.0,-9.4,2.6),(0,2.2,1.5),29),'i10':((4.6,-1.2,2.0),(5.2,4.2,1.55),40),'i11':((0,-10.4,3.4),(0,2.4,1.4),29),'i12':((0,.1,2.15),(-1.75,4.2,1.85),34),'i13':((1.0,-.8,2.1),(1.7,4.2,1.6),38),'i14':[(0,((8.0,-4.6,1.9),(8.7,.5,1.45),40)),(.55,((0,-26,24),(0,16,0),32))],'i15':[(0,((0,-9.2,2.8),(0,2.2,1.5),29)),(.6,((-.6,-6.4,2.0),(-.4,1.6,1.6),34))]}
    sue=lambda t:sw-.1<=t<se2-.1
    def FX(c,t,w):
        A=ACT[c]; w['salta']*=.35
        if sue(t): w['oculto']=True; return
        h=T0('i12')-.3<t<T0('i15'); w['x']+=.05*math.sin(t*15+A.f*4)*h
        if h and c not in('ar','fr'): w['cej']=(-.3,.4); w['sm']=-.5; w['ojo']=.9
        if t>T0('i15')+.5: w['sm']=.9; w['cej']=(.3,0)
        if c=='it' and en(t,'i8'): w['mira']=(-.8*math.sin(t*4),.5)
    def pinta(t):
        actua(t,K,FX)
        for c,g in AU.items(): x,y=ACT[c].xt; g.location=(ACT[c].x+(.35 if ACT[c].x<0 else -.35),y,.06+.02*abs(math.sin(t*22+ACT[c].f))) if not sue(t) else (0,0,-90)
        for i,g in enumerate(LEJ):
            if sue(t):
                if i>=22: lejos(g); continue
                f=i%2; k=ss((t-(sw+5.0))/1.4); s_=t-sw; e=s_*5-5.5*(.5+.5*math.tanh((s_-5.6)/.6)); x=((i//2)*5.2+e+f*2.0)%57-28; x=x if f else -x; a_,b_=(1.0,4.2) if f else (4.2,1.0); g.location=(x,a_+(b_-a_)*k,.07); g.rotation_euler=(0,0,(0 if f else math.pi)+.35*math.sin(math.pi*k))
            elif t>T0('i14'): a=i*.42; r=3.6+i*.36; X,Y=r*math.cos(a),16+r*math.sin(a)*.8; g.location=(X,Y,.3) if Y>7.6 else (0,0,-90); g.rotation_euler=(0,0,a+math.pi/2+.12)
            else: lejos(g)
        for j,g in enumerate(FL): a=T0('i1')+2.2+.5*j if t<T0('i2') else T0('i9')+(2.0 if j else .8); pop(g,t,a,(2.6*(1 if j==0 else -1),1.2,3.2+.10*math.sin(t*4+j)),1.1,(T0('i2') if t<T0('i2') else T0('i10'))-.1,(0,0 if j==0 else math.pi,0))
        pop(AN,t,sw+.9,(0,5.6,4.6),1.6,se2-.3,(math.pi/2-.35,0,0))
        for i,g in enumerate(SEN): k=t-se2-.2-.10*i; g.location=(-6.8+.9*i,-1.3-.45*(i%3),.6+max(0,3*(1-k/.25))) if k>0 and t<T0('i8')-.12 else (0,0,-90); g.rotation_euler=(0,.05*math.sin(t*3+i),0)
        for i,o in enumerate(BOC): p=1.5; u=((t+i*.38)%p)/p; r=random.Random(int((t+i*.38)//p)*7+i); o.location=(-7.2+4.8*i+r.uniform(-.6,.6),(-.6,3.2)[i%2],3.15+.7*u) if T0('i11')+1.5<t<T0('i15')-.1 else (0,0,-90); o.scale=(max(.01,math.sin(math.pi*u)**.5),)*3; o.rotation_euler=(math.pi/2,.15*math.sin(t*20),0)
        for i,o in enumerate(LUZ): z=.17 if (int(t*3)%3==i if T0('i11')<t<T0('i15') else i==2) else .06; o.scale=(z,z*.5,z)
        g=t-T0('i15'); PAN.location=(-3.7,-.6,2.75+.12*math.sin(t*3)) if g>1.6 else (0,0,-90); PAN.rotation_euler=(0,.4+.1*math.sin(t*2),0); GU.location=(1.5,-.4,3.25+.08*math.sin(t*4)) if g>3.0 else (0,0,-90); GU.rotation_euler=(-.1,-.35+.1*math.sin(t*4),0)
        for i,o in enumerate(NO): u=(t*.5+i/6)%1; o.location=(1.4+1.2*math.sin(i*2),-1.3,3.2+1.3*u) if g>3.2 else (0,0,-90); o.scale=(max(.01,math.sin(math.pi*u)),)*3
        k=g-5.0; BL.location=(-.7,-1.6,.42+abs(3.0*math.exp(-.7*max(0,k))*math.cos(k*3.4))) if k>0 else (0,0,-90); BL.rotation_euler=(t*2,t,0)
import motor as MO_
MO_.ESPEJO=(.30,0,4) if K=='13' else None
if K=='14': MO_.LEJOS=18.
PL=planos(K,CAM,W)
if __name__=='__main__': corre2(PL,pinta,K)
