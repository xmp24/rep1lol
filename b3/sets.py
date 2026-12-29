from kit import *
def CB(w=(0,-9.2,2.5,0,3,1.9,27),**k):
    d=dict(W=((w[0],w[1],w[2]),(w[3],w[4],w[5]),w[6]),M=((.35,-5.7,1.45),(0,.4,1.08),33),L=((-.75,-4.0,1.18),(-1.45,.2,.98),35),R=((.75,-4.0,1.18),(1.45,.2,.98),35)); d.update(k); return d
Q=random.Random(5)
def river(v=''):
    hf=lambda x,y:.05*ruido(x*2,y*2)+(-.9*ss((y-3.2)/2.2) if y<20 else -.9+2.2*ss((y-26)/14)); terreno(hf,mat('#b98a52',.95,bump=.7,esc=7,var=.16)); suelo(magua('#2f8f9e',.07,1.1),z=-.42,y0=3); luzdia(1.0,-.75,3.6,(1,.86,.62),'#4d9fe0','#ffdca6')
    hierba(5200,(-12,12),(-3,3.4),hf,'#7fae44'); hierba(2600,(-14,14),(25,36),hf,'#6d9c3e',4,(.3,.9))
    for i in range(24): arbol(-34+i*2.9,34+Q.uniform(-3,5),Q.uniform(4,7),Q.choice(['#4c8f3a','#5fa040','#3c7f3a']),None,i,.9)
    baniano(-6.4,2.2,6.5,None,2); palmera(6.2,2.4,6.5,None,3); palmera(8.2,5,8,None,5); sierra(74,13,mat('#8fa3b8',1),18,sd=4)
    # torno de alfarero y vasijas
    cil(1.9,.5,0,.62,.16,mat('#7a5230',.8,bump=.3),None); cil(1.9,.5,.16,.14,.30,mat('#6b4526',.8)); cil(1.9,.5,.46,.58,.10,mat('#8f6238',.7,bump=.2)); vasija(1.9,.5,.56,.7,'#b5633a')
    [vasija(3.1+.75*(i%3),1.0+.7*(i//3),0,Q.uniform(.7,1.1),Q.choice(['#b8653a','#a65530','#c77b48'])) for i in range(6)]
    [roca(Q.uniform(-9,9),Q.uniform(2.5,4.2),-.2,Q.uniform(.12,.4),mat('#9a917f',.9,bump=.4),i,(1,1,.6),sub=2) for i in range(16)]
    return dict(c=CB(L=((-.4,-3.4,.85),(-.9,.2,.75),36)),fly=[((-16,-20,14),(0,20,0),24),((-5,-12,5),(0,4,1),26),((0,-9.2,2.5),(0,3,1.9),27)])
def cave(v=''):
    hf=lambda x,y:.08*ruido(x*2,y*2); R=mat('#a9714a',.95,bump=.9,esc=3,var=.22); terreno(hf,mat('#a8794c',.95,bump=.8,esc=6,var=.2)); luzdia(.95,.9,3.2,(1,.88,.68),'#5aa5dd','#ffe3b6')
    # pared con pinturas: superficie ondulada
    n=60; V=[(-8+16*i/(n-1),3.2+.5*ruido(i*.35,j*.35,1,2)-1.9*ss((j/(n-1)-.62)/.38)**1.4,-.3+5.6*j/(n-1)) for j in range(n) for i in range(n)]; malla(V,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],R,None,True)
    roca(0,2.0,6.4,5.2,R,3,(2.0,.75,.35)); roca(-8.8,1.8,1.8,2.9,R,5,(1,1,1.3)); roca(9.0,2.4,1.6,2.8,R,8,(1,1,1.4)); [roca(Q.uniform(-7,7),Q.uniform(1.4,2.4),.05,Q.uniform(.15,.5),R,i+20,(1,1,.7),sub=2) for i in range(12)]
    from bpy_extras import object_utils
    P=mat('#f6ead6',.9); P2=mat('#8e2a1c',.9)
    def y(x,z): i=(x+8)/16*(n-1); j=(z+.3)/5.6*(n-1); return 3.2+.5*ruido(i*.35,j*.35,1,2)-1.9*ss((j/(n-1)-.62)/.38)**1.4-.05
    def tr(L,r,m): tubo([(a,y(a,b),b) for a,b in L],r,m)
    def animal(x,z,s,m,cu=1,sg=1):
        X=lambda a,b:(x+sg*a*s,z+b*s); tr([X(-.8,0),X(-.3,.14),X(.3,.12),X(.75,.2)],.15*s,m); tr([X(-.75,-.05),X(0,-.12),X(.6,.0)],.13*s,m); tr([X(.7,.18),X(.98,.42),X(1.18,.34)],.075*s,m)
        for a in(-.7,-.5,.42,.62): tr([X(a,0),X(a+.06,-.38),X(a-.02,-.75)],.035*s,m)
        for k in range(cu): tr([X(1.0,.42),X(.92+.1*k,.72),X(1.12+.06*k,.98)],.028*s,m)
    def figu(x,z,s,m,b=1): X=lambda a,c:(x+a*s,z+c*s); tr([X(0,.1),X(0,.65)],.07*s,m); tr([X(0,.88),X(.01,.93)],.11*s,m); tr([X(0,.58),X(.35*b,.75),X(.5*b,1.05)],.035*s,m); tr([X(0,.58),X(-.35*b,.45)],.035*s,m); tr([X(0,.12),X(.2,-.2),X(.12,-.5)],.04*s,m); tr([X(0,.12),X(-.22,-.18),X(-.36,-.45)],.04*s,m)
    animal(-1.6,2.35,.85,P,2); animal(1.3,2.75,1.05,P2,2,-1); animal(3.6,1.9,.7,P,1); animal(-4.2,2.9,.8,P2,2); animal(.2,1.55,.55,P,1,-1)
    [figu(-3.1+i*.5,1.55,.5,P if i%2 else P2,1 if i%2 else -1) for i in range(4)]; [figu(2.3+i*.55,3.25,.5,P,(-1)**i) for i in range(4)]
    antorcha(-2.9,2.0,0,e=70); antorcha(3.2,1.9,0,e=70); hierba(1500,(-8,8),(-4,1),hf,'#a59a4a')
    return dict(c=CB(w=(0,-6.6,1.9,0,3,2.1,27),D=((.3,-1.2,2.1),(.1,3.1,2.3),30),L=((-.9,-3.7,1.15),(-1.35,.4,1.12),32),R=((.9,-3.7,1.15),(1.3,.4,1.15),32)),fly=[((9,-22,9),(0,3,2),26),((3,-13,4),(0,3,2),26),((0,-6.6,1.9),(0,3,2.1),27)])
def indus(v=''):
    B=mladr('#c2683c','#a9552f','#d9b48a',2.6); B2=mladr('#cf7d4c','#b86540','#e2c39c',2.6); suelo(mat('#cba270',.95,bump=.5,esc=6,var=.14)); luzdia(.8,-.7,3.7,(1,.92,.76))
    for s in(-1,1):
        for i in range(7): casa_(s*(5.6+.3*(i%2)),1.2+i*3.9,4.2,3.5,3.0+1.1*(i%3),B if (i+s)%2 else B2,rz=s*math.pi/2*-1,puerta='#4d2f1d',techo=mat('#d3a878',.9))
        # desagüe cubierto
        for i in range(34): caja(s*3.05,-3.2+i*.72,.05,.62,.66,.12,mladr('#b9683f','#a05631','#caa17a',3) if i%5 else mat('#3a251a',.9),None,.02)
    # baño grande al fondo, ciudadela
    caja(0,33,1.4,15,7,2.8,B2,None,.05); caja(0,33.5,4.2,9,4.5,2.8,B,None,.05); escal(0,27,0,4,10,.27,.32,B); [caja(-6+i*2.4,29.6,3.5,.7,.7,1.4,B) for i in range(6)]
    for i in range(4): vasija(-2.4-.4*(i%2),1.8+.5*i,0,.95,Q.choice(['#b8653a','#c77b48']))
    q=vac(2.35,1.9); carro(0,0,.62,q,-.5); [caja(-1.9+.36*(i%4),4.1+.05*(i%2),.12+.2*(i//4),.34,.17,.18,B2 if i%2 else B,None,.02) for i in range(12)]
    [bandereta(s*3.6,6+i*5,3.4,1.2,c) for i,(s,c) in enumerate(((-1,'#2f6fb0'),(1,'#e0a02f'),(-1,'#c4382f'),(1,'#2f8f6b')))]
    for i in range(6): arbol(-20+i*8,42,6,'#5b9a3e',None,i)
    return dict(c=CB(w=(0,-8.6,2.7,0,6,2.0,26),D=((-1.0,-1.8,1.9),(-3.1,2.4,.1),30)),fly=[((-20,-16,19),(0,14,0),24),((-7,-13,9),(0,10,1),25),((0,-8.6,2.7),(0,6,2.0),26)])
def village(v=''):
    hf=lambda x,y:.06*ruido(x,y*1.3)+(1.6*ss((y-22)/18) if y>22 else 0); terreno(hf,mat('#9c8a48',.95,bump=.7,esc=7,var=.2)); luzdia(1.12,.8,3.5,(1,.82,.56),'#5a9fd8','#ffd6a0'); hierba(7000,(-14,14),(-4,10),hf,'#8aa844')
    baniano(0,6.8,8.5,None,4)
    def choza(x,y,s,sd): torno([(1.5*s,0),(1.52*s,.1),(1.45*s,1.5*s)],mat('#b98a5a',.95,bump=.5,esc=9,var=.1),None,x,y,0,30); torno([(2.2*s,1.3*s),(2.1*s,1.42*s),(1.1*s,2.4*s),(.1*s,3.0*s)],mat('#c9a454',.95,bump=1.,esc=22,var=.22),None,x,y,0,44,on=lambda a,j:.05*math.sin(18*a+j+sd)); caja(x-.1*s,y-1.47*s,.6*s,.75*s,.15,1.2*s,mat('#3a2618',.9))
    [choza(*a) for a in((-6.6,3.6,1,1),(6.8,4.4,1.1,2),(-9.5,9,1.1,3),(10.5,10,1,4),(5.2,13,1,5),(-4.6,14.5,1,6))]
    # hoguera
    [caja(.16*math.cos(a),1.9+.16*math.sin(a),.10,.6,.10,.10,mat('#5a3a22',.9,bump=.4),None,.02,rz=a) for a in(0,1.05,2.1)]; [roca(.62*math.cos(a),1.9+.62*math.sin(a),.05,.14,mat('#8b8478',.9),int(a*9),sub=2) for a in [i*.7 for i in range(9)]]
    f=mat('#ff9a2a',.5,em=11); [torno([(.02,0),(.17*k,.12),(.12*k,.34),(.005,.7*k)],f,None,-.12+.12*i,1.9+.05*(i%2),.12,12) for i,k in enumerate((.7,1.1,.8))]; punto(0,1.6,.9,90,(1,.55,.22),.25)
    buey(4.2,2.2,.9,None,2.6); buey(-4.4,1.7,.8,None,.4,'#c9a27a'); [vasija(2.6+.5*i,2.9,0,.8) for i in range(3)]
    for i in range(18): arbol(-40+i*4.6,40+Q.uniform(-4,4),Q.uniform(5,8),Q.choice(['#4c8f3a','#5fa040']),None,i,1.4)
    for r_ in range(5): [torno([(.03,0),(.05,.5),(.10,.7),(.02,.95)],mat('#d9b545',.9),None,8+i*.35,-1+r_*.5,0,6) for i in range(12)]
    return dict(c=CB(w=(0,-8.4,2.3,0,5,2.4,27)),fly=[((14,-20,13),(0,8,1),25),((5,-13,5),(0,6,2),26),((0,-8.4,2.3),(0,5,2.4),27)])
def camp(v=''):
    hf=lambda x,y:.06*ruido(x*1.4,y*1.6)+(-.8*ss((y-13)/3) if y<30 else -.8+1.8*ss((y-34)/9)); terreno(hf,mat('#ad9560',.95,bump=.7,esc=6,var=.18)); suelo(magua('#5d8590',.08,.9,.5),z=-.45,y0=12); luzdia(1.2,-.95,3.2,(1,.72,.48),'#7a93c9','#ffc08a')
    [tienda(*a) for a in((-5.6,3.6,1.55,'#b63a30','#f0e2c4'),(-8.8,7.5,1.7,'#f0e2c4','#2f5f9a'),(-3.0,8.6,1.4,'#f0e2c4','#b63a30'),(-11,2,1.4,'#b63a30','#f0e2c4'))]
    EL=[elefante(5.4,4.6,1.25,None,3.55,True,gala='#7d2f8a'),elefante(9.6,10.5,1.15,None,3.4,True,gala='#2f7f6b')]; E3=[elefante(30,8+3*i,1.25,None,math.pi,True,gala=c) for i,c in enumerate(('#c4382f','#2f6fb0','#e0a02f'))]
    def AE(u,t):
        for i,o in enumerate(E3): o.location=(13-2.1*t+3.2*i,6.5+4*i,.10*abs(math.sin(t*4+i))); o.rotation_euler=(.045*math.sin(t*4+i),.05*math.sin(t*8+i),math.pi+.05*math.sin(t*2+i))
        for o in EL: o.location.z=-30
    for i,(c1,c2) in enumerate((('#b63a30','#e9c25a'),('#2f5f9a','#f2ead6'),('#3a7a4a','#e9c25a'))):   # escudos
        x=-1.75+i*1.3; k=vac(x,2.62,.60); k.rotation_euler=(-.25,0,0); [torno([(r_,-.02-.03*j),(r_,.02+.03*j),(.01,.10+.03*j)],mat(h,.4,co=.4),k,n=40).__setattr__('rotation_euler',(math.pi/2,0,0)) for j,(r_,h) in enumerate(((.58,c2),(.50,c1)))]; [caja(.24*math.cos(a_),-.16,.24*math.sin(a_),.42,.05,.09,mat(c2,.4),k,.02,ry=-a_) for a_ in [m_*math.pi/4 for m_ in range(8)]]
    for i in range(7): cil(-2.6+i*.55,3.05+.1*(i%2),0,.028,3.2,mat('#7a5230',.7),None,8); torno([(.07,0),(.09,.08),(.004,.42)],mat('#c9ced6',.25,me=1),None,-2.6+i*.55,3.05+.1*(i%2),3.2,8)
    antorcha(-3.4,1.6,e=80); antorcha(3.0,2.2,e=60); hierba(2600,(-13,13),(-4,11),hf,'#a39c4c'); sierra(82,20,mat('#8d86a8',1),16,sd=7,nieve=mat('#f3eef4',.9)); [arbol(-38+i*5,42+Q.uniform(-3,3),5,'#6d8f45',None,i,.8) for i in range(16)]
    return dict(c=CB(w=(.4,-9.6,2.4,.6,4,2.2,27),D=((1.4,-3.4,1.4),(5.0,4.4,2.9),30)),an=dict(elef=(105,lambda u:((-3.5+1.4*u,-2.2,1.0),(6-3.5*u,9,3.0),24),AE)),fly=[((-18,-18,12),(2,10,0),25),((-5,-13,5),(1,6,1),26),((.4,-9.6,2.4),(.6,4,2.2),27)])
def pillar(v=''):
    hf=lambda x,y:.05*ruido(x,y)+(2.2*ss((y-26)/16) if y>26 else 0); terreno(hf,mat('#b39458',.95,bump=.6,esc=7,var=.18)); luzdia(1.12,.75,3.5,(1,.80,.55),'#5e93d2','#ffd2a0'); hierba(5200,(-14,14),(-4,12),hf,'#9aa84c')
    P=mat('#d9bd8e',.28,co=.6,var=.06,esc=3); x,y=2.6,4.0; caja(x,y,.15,2.2,2.2,.3,P); caja(x,y,.40,1.7,1.7,.22,P); torno([(.46,.5),(.34,6.6)],P,None,x,y,0,44); torno([(.34,6.6),(.42,6.7),(.62,6.9),(.60,7.15),(.42,7.35),(.40,7.42)],P,None,x,y,0,44,on=lambda a,j:.05*math.cos(18*a) if 1<j<4 else 0); cil(x,y,7.42,.62,.32,P); [esf(x+.62*math.cos(a),y+.62*math.sin(a),7.58,.10,P,None,(1,1,1),12) for a in [i*math.pi/4 for i in range(8)]]
    for a in(-1,1): 
        c=vac(x+a*.24,y-.05,7.74); c.rotation_euler=(0,0,-a*.5-math.pi/2); esf(0,0,.38,.30,P,c,(.9,.8,1.15)); esf(.16,0,.80,.27,P,c,(1,1,1)); torno([(.33,-.18),(.36,0),(.26,.22)],P,c,.02,0,.76,20,on=lambda t,j:.12*math.cos(9*t)); esf(.40,0,.74,.13,P,c,(1,1,.8),14); [cil(.26,b*.16,0,.08,.42,P,c,10) for b in(-1,1)]
    # inscripción
    M=mat('#6b5436',.9); r=random.Random(3)
    for j in range(9):
        for i in range(8): a=-math.pi/2-.62+i*.17; R_=.445-.0*j; z=2.55-j*.17; o=caja(x+R_*math.cos(a),y+R_*math.sin(a),z,r.choice([.03,.05,.07]),.02,r.choice([.03,.09,.10]),M,None,.005,rz=a+math.pi/2); 
    # estupa con barandilla y torii
    S=mladr('#d8b98a','#c9a877','#a58a5e',1.6); cx,cy=-5.2,13; cil(cx,cy,0,5.2,1.3,S,None,64); torno([(4.5*math.cos(u),1.3+4.2*math.sin(u)) for u in [i/18*math.pi/2 for i in range(17)]]+[(.5,5.45)],S,None,cx,cy,0,64); caja(cx,cy,5.75,1.5,1.5,.7,P); cil(cx,cy,6.1,.06,1.7,P,None,10); [torno([(.62-.16*i,6.5+.4*i),(.58-.16*i,6.58+.4*i)],P,None,cx,cy,0,28) for i in range(3)]
    for i in range(44): a=2*math.pi*i/44; b=caja(cx+6.4*math.cos(a),cy+6.4*math.sin(a),.75,.18,.18,1.5,P,None,.02,rz=a); 
    [torno([(6.32,z),(6.32,z+.16),(6.5,z+.16),(6.5,z)],P,None,cx,cy,0,64) for z in(.35,.8,1.3)]
    gx,gy=cx+1.2,cy-7.2; [caja(gx+a*.95,gy,1.9,.34,.34,3.8,P) for a in(-1,1)]; [caja(gx,gy,3.4+.75*k,3.5-.2*k,.26,.26,P,None,.08) for k in range(3)]; [torno([(.02,0),(.30,.1),(.30,.2),(.02,.3)],P,None,gx+a*1.7,gy,3.25+.75*k,20) for a in(-1,1) for k in range(3)]
    baniano(9.5,9,7,None,6); [arbol(-36+i*4.4,36+Q.uniform(-3,4),Q.uniform(4.5,7),Q.choice(['#5c9040','#6fa04a']),None,i,1.6) for i in range(17)]
    return dict(c=CB(w=(0,-9.6,2.2,.2,5,3.1,25),D=((1.5,-1.5,2.0),(2.65,4,2.0),34),T=((.2,-3.6,3.6),(2.6,4,7.6),34)),fly=[((16,-14,15),(-2,10,3),25),((6,-14,6),(0,8,3),25),((0,-9.6,2.2),(.2,5,3.1),25)])
def port(v=''):
    suelo(magua('#1f86a0',.06,.8,.45),z=-.55,y0=-14,y1=130,x0=-90,x1=90); luzdia(.78,-.6,3.8,(1,.93,.78),'#3a9ae6','#e8f4f2'); W_=mat('#a8794a',.8,bump=.35,esc=7,var=.16)
    for i in range(26): caja(-9.75+i*.78,0,-.06,.74,8.6,.14,W_ if i%3 else mat('#94683c',.8,bump=.3,esc=7,var=.14),None,.02)
    [cil(-9+i*3.6,b,-2,.17,2.6,mat('#6b4a2c',.85,bump=.4),None,14) for i in range(6) for b in(-4.1,4.1)]
    if v=='dagama':
        for a in((-9.5,19,1.35,.35),(1.5,27,1.5,.15),(12,22,1.3,.25)): barco(a[0],a[1],a[2],None,a[3],'#6e4526','#f6f1e4',-.55,3,'#c22f2f')
    else:
        barco(-5.6,9.5,1.25,None,.25,'#8a5a30','#f4e6c4',-.55,1,'#b5382c','#e8b93f'); barco(6.8,16,1.5,None,-.2,'#7a4c28','#e9ddc0',-.55,2,'#2f6a9a'); barco(-14,28,1.4,None,.1,'#8a5a30','#f1e7d0',-.55,1,'#d98a2f'); barco(17,34,1.3,None,.3,'#6e4526','#f0e4c8',-.55,1)
    # sacos de pimienta y especias
    C=['#2a221d','#2a221d','#c23a20','#e0a526','#7a8a3a','#8a4a22']; [saco(-4.6+.95*(i%5),2.2+.9*(i//5),0,1.0,'#cdb68a',C[(i*2+i//5)%6],None,i) for i in range(10)]; [saco(3.4+.95*(i%3),2.5+.9*(i//3),0,1.0,'#d6c096',C[(i+2)%6],None,i+20) for i in range(6)]
    [vasija(2.2+.6*i,3.4,0,1.2,'#c98a5a') for i in range(2)]; [caja(-7.4+.9*i,2.6,.4,.8,.8,.8,W_,None,.03) for i in range(2)]
    if v=='dagama':
        q=vac(2.55,.95); caja(0,0,.32,1.5,.8,.64,mat('#7a4a28',.6,co=.3,bump=.2),q); [torno([(.05,0),(.30,.06),(.34,.16),(.31,.16),(.27,.08),(.02,.05)],mat('#c9ced6',.25,me=1),q,-.4+.42*i,0,.64+.02*i,26) for i in range(3)]; torno([(.42,0),(.42,.03),(.20,.05),(.19,.34),(.02,.36)],mat('#7d2230',.8),q,.05,.2,.80,26)
    # costa con palmeras
    hf=lambda x,y:-1.2+2.4*ss((abs(x)-16)/8)+.2*ruido(x*.4,y*.4); 
    for s in(-1,1): terreno(lambda x,y:(-1.4+2.6*ss((s*x-15-.12*y)/7))+.15*ruido(x*.5,y*.5),mat('#dcc48e',.95,bump=.5,esc=6,var=.1),15*s if s>0 else -60,60 if s>0 else -15,-6,95,70); [palmera(s*(22+Q.uniform(-2,14)),4+i*4.2,Q.uniform(6,9.5),None,i+s,.6) for i in range(16)]
    sierra(116,15,mat('#5f9a6a',1),20,sd=9); [nube(-34+i*17,96,24+Q.uniform(-4,6),4,None,i) for i in range(5)]
    [bandereta(-8.6+i*17.4,3.6,0,3.6,c) for i,c in enumerate(('#e08a2f','#c4382f'))]
    return dict(c=CB(w=(0,-9.0,2.7,0,6,2.0,26),D=((1.2,-2.6,1.7),(2.5,1,.8),34) if v=='dagama' else ((-1.2,-1.6,1.9),(-2.6,2.5,.6),32)),fly=[((-24,-10,16),(2,24,0),24),((-8,-13,7),(0,14,1),25),((0,-9.0,2.7),(0,6,2.0),26)])
def stars(v=''):
    noche(.55,'#060b2a','#33408a'); estrellas(420); P=mladr('#a8624a','#96543e','#c79a7a',1.8); T=mat('#c9a27a',.7,bump=.2,esc=5,var=.1); suelo(mat('#5b5a78',.9)); 
    for i in range(14):
        for j in range(9): caja(-9.1+i*1.4,-3.5+j*1.4,-.03,1.36,1.36,.1,mat(Q.choice(['#8b86a0','#7d7894','#9691a8']),.55,co=.15,bump=.1),None,.02)
    # patio con arcadas (vihara) y torre
    for i in range(9): x=-10.4+i*2.6; col_(x,9.4,0,3.2,.24,T); 
    caja(0,9.6,3.45,24,1.4,.5,T); caja(0,12.4,2.6,24,3,5.2,P); [arco(-9.1+i*2.6,10.9,0,2.6,3.2,.3,1.1,2.4,P,None,.1,m2=mat('#ffb85a',.6,em=1.1 if i%3 else .1)) for i in range(8)]
    for k in range(6): s=5.2-.72*k; caja(0,17,5.2+k*1.35,s,s,1.36,P if k%2 else T,None,.06); [caja(a*s*.28,17-s/2-.02,5.3+k*1.35,.45,.1,.7,mat('#ffc56a',.6,em=1.5),None,.03) for a in(-1,0,1)]
    cil(0,17,13.3,.7,.6,T); cupula(0,17,13.8,.6,T)
    # pilar de hierro
    I=mat('#3a3d4a',.38,me=.85,bump=.05); caja(5.2,4.6,.12,1.2,1.2,.24,T); torno([(.30,.2),(.22,4.4),(.30,4.5),(.34,4.8),(.24,5.0),(.32,5.1),(.32,5.3)],I,None,5.2,4.6,0,36)
    # mesa de arena con círculo y ábaco; esfera armilar
    caja(0,1.5,.34,2.3,1.3,.12,mat('#7a5230',.6,co=.3,bump=.2),None); [caja(a,b,.15,.12,.12,.3,mat('#6b4526',.7)) for a in(-1,1) for b in(1.0,2.0)]; caja(0,1.5,.41,2.1,1.1,.04,mat('#e2c58a',.95,bump=.4,esc=30)); torno([(.26,.44),(.32,.47),(.38,.44)],mat('#8a6a3a',.9),None,.45,1.45,0,36); caja(-.5,1.45,.45,.07,.62,.04,mat('#8a6a3a',.9))
    G=mat('#e3b34d',.25,me=1); q=vac(-4.6,3.4,1.75); cil(0,0,-1.75,.10,.9,G,q); 
    for r in((0,0),(1.57,0),(1.57,.8),(.6,.4)): o=torno([(.86,-.03),(.92,-.03),(.92,.03),(.86,.03),(.86,-.03)],G,q,n=54); o.rotation_euler=(r[0],r[1],0)
    esf(0,0,0,.24,mat('#2f7fc0',.4,co=.5),q)
    [antorcha(a,8.3,e=90) for a in(-7.6,7.6)]; punto(-1.4,.0,2.6,70,(1,.72,.42),.3); esf(-30,85,46,5,mat('#f4efd8',1,em=2.4)); area(0,-7,6,0,0,1,170,5,(.66,.74,1)); [baniano(a,15,8,None,i) for i,a in enumerate((-16,16))]
    area(3.4,1.6,4.6,5.2,4.6,3.0,170,1.6,(1,.84,.62))
    return dict(c=CB(w=(0,-9.0,2.3,0,5,3.5,24),D=((.3,-1.5,2.0),(0,1.5,.45),32),S=((0,-3,1.2),(3,30,26),22),P=((3.4,-1.2,1.7),(5.2,4.6,2.9),30)),fly=[((-17,-16,17),(0,12,3),24),((-6,-13,7),(0,8,3),24),((0,-9.0,2.3),(0,5,3.5),24)])
def ellora(v='3'):
    et=int(v or 3); R=mat('#8a6a55',.95,bump=.9,esc=2.2,var=.18); T=mat('#b08a6a',.85,bump=.4,esc=5,var=.12); luzdia(.62,-.8,3.7,(1,.92,.78),'#3d9be8','#f4e6cc'); suelo(mat('#a98a68',.95,bump=.6,esc=6,var=.14),y1=44)
    # montaña con corte en U
    n=150; prof=[0,3.2,7.0,12.2][et]
    def h(x,y):
        b=12.6+2.0*ruido(x*.35,y*.30,1,2)+.4*ruido(x*1.3,y*1.2); f=ss((y-6.2)/1.2); z=b*f
        if et and abs(x)<9.2 and 6<y<34: z=min(z,b-prof if et<3 else 0.0)
        return z-.06
    V=[(-52+104*i/(n-1),4+52*j/(n-1)) for j in range(n) for i in range(n)]; malla([(x,y,h(x,y)) for x,y in V],[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],R,None,True)
    if et:
        q=vac(0,17,0 if et==3 else 0)
        def piso(z0,s,a,m): caja(0,0,z0+a/2,s*1.0,s*1.25,a,m,q,.05); caja(0,0,z0+a,s*1.10,s*1.35,.18,T,q,.05); [caja(k*s*.23,-s*.625-.05,z0+a*.45,.34,.2,a*.55,mat('#5d4536',.95),q,.03) for k in(-1.5,-.5,.5,1.5)]; [cupula(k*s*.46,-s*.58,z0+a+.18,.42,T,q,1.0,1.0,pin=T,n=16) for k in(-1,0,1)]
        P=[(0,8.2,3.4),(3.4,8.2,.5),(3.9,6.6,2.0),(6.1,5.2,1.8),(8.1,3.9,1.6),(9.9,2.7,1.2)]; lim=[0,12.6-3.2,12.6-7.0,0][et]
        for z0,s,a in P:
            if z0+a>lim-.3: piso(max(z0,lim-.4),s,z0+a-max(z0,lim-.4),R if z0<3 else T)
        cupula(0,0,11.1,1.25,T,q,1.02,.95,pin=T)
        if et==3:
            for s in(-1,1): torno([(.55,0),(.5,.6),(.42,.7),(.40,7.6),(.55,7.8),(.55,8.3),(.2,8.9)],T,None,s*6.4,9.8,0,20,on=lambda a,j:.05*math.cos(8*a)); elefante(s*3.3,8.6,1.15,None,-math.pi/2+s*.12); 
            arco(0,7.6,0,5.2,4.6,1.6,1.7,3.2,R,None,.1,m2=mat('#1c1512',.95)); caja(0,7.6,4.8,5.8,2.0,.35,T); [cupula(a,7.4,4.95,.5,T,None,1,1,pin=T,n=16) for a in(-2,0,2)]
        else:
            for i in range(16): x,y=Q.uniform(-8,8),Q.uniform(7,11); roca(x,y,h(x,y)+.2,Q.uniform(.25,.7),R,i,sub=2)
            for i in range(5): x=-6+i*3; z=h(x,8.4); caja(x,8.4,z+.6,.10,.10,1.6,mat('#7a5230',.8)); caja(x+1.6,8.4,z+.6,.10,.10,1.8,mat('#7a5230',.8)); caja(x+.8,8.4,z+1.3,2.4,.5,.08,mat('#8f6238',.8))
    else: 
        [arbol(-20+i*5.2,14+Q.uniform(-2,6),3.6,'#7a9a48',None,i,12.2) for i in range(9)]
    [roca(Q.uniform(-10,10),Q.uniform(2.5,5.6),0,Q.uniform(.15,.6),R,i+40,sub=2) for i in range(18)]; hierba(2600,(-13,13),(-4,5.5),lambda x,y:0,'#9aa050')
    caja(-3.2,1.6,.5,.12,.12,1.0,mat('#7a5230',.8),None,.02,rx=.3); caja(-3.2,1.42,1.0,.55,.22,.22,mat('#9aa0aa',.35,me=.9),None,.03,rx=.3)
    if et<3: return dict(c=CB(w=(0,-13,15.5-1.5*et,0,16,8.6-1.6*et,24),D=((-5.5,-4.5,14),(1,14,9.5-1.6*et),24)),fly=[((-20,-14,22),(0,16,5),24)]*3)
    return dict(c=CB(w=(0,-12.4,3.1,0,8,4.6,23),D=((-5.5,-4.5,3.8),(1,12,6.5),24)),fly=[((-20,-14,22),(0,16,5),24),((-7,-14,11),(0,12,5),24),((0,-12.4,3.1),(0,8,4.6),23)])
def sea(v=''):
    # cubierta en primer plano + flota
    def ola(x,y): return -1.9+.55*math.sin(x*.35+y*.22)+.35*math.sin(x*.8-y*.5+1)+.14*math.sin(x*2.1+y*1.7)
    n=170; V=[(-80+160*i/(n-1),-14+130*(j/(n-1))**1.5) for j in range(n) for i in range(n)]; malla([(x,y,ola(x,y)) for x,y in V],[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],magua('#14688a',.12,1.6,.5),None,True)
    luzdia(1.05,.9,3.4,(1,.84,.62),'#3f86cc','#ffdcae'); W_=mat('#a9743f',.7,bump=.35,esc=7,var=.16); D_=mat('#7a4a26',.7,bump=.3,esc=6,var=.12)
    for i in range(16): caja(-6.0+i*.8,1.2,-.08,.77,8.4,.16,W_ if i%2 else mat('#9c6936',.7,bump=.3,esc=7,var=.14),None,.02)
    for s in(-1,1): caja(s*6.5,1.2,.35,.35,8.8,1.0,D_); [caja(s*6.5,-2.6+i*1.5,1.0,.22,.22,.5,mat('#e3b34d',.3,me=.9)) for i in range(6)]
    caja(0,5.6,.35,13.3,.35,1.0,D_); [cil(-5.6+i*1.4,5.6,.8,.09,.65,D_,None,10) for i in range(9)]; caja(0,5.6,1.5,13.3,.3,.14,D_)
    cil(-3.2,3.6,0,.26,11,D_,None,20,.16); P=[(-3.2+3.0*(b-.5)*2,3.5-1.5*math.sin(math.pi*a)*math.sin(math.pi*(.1+.8*b)),3.4+5.6*a) for a in [i/12 for i in range(13)] for b in [j/12 for j in range(13)]]; o=malla(P,[(a*13+b,a*13+b+1,(a+1)*13+b+1,(a+1)*13+b) for a in range(12) for b in range(12)],mat('#f3e2bd',.9),None,True); o.data.materials.append(mat('#c4382f',.9))
    for i,g in enumerate(o.data.polygons): g.material_index=1 if (i//12)%4<2 and 0 else (1 if ((i//12-6)**2+(i%12-5.5)**2)<9 else 0)
    [tubo([(-3.2,3.6,9.5),(s*6.4,5.4,1.2)],.03,mat('#c9b08a',.9)) for s in(-1,1)]; [torno([(.32,0),(.38,.3),(.38,.6),(.32,.9)],mat('#8f5f34',.75,bump=.3,esc=9),None,3.9+.85*(i%2),3.6-.8*(i//2),0,26) for i in range(4)]; roca(-5.3,.8,.1,.32,mat('#d9c49a',.95),4,(1,1,.4))
    FL=[]
    for a in((-13,20,1.5,.3),(-26,36,1.5,.2),(9,26,1.6,.35),(22,42,1.6,.25),(0,54,1.6,.3),(34,62,1.5,.2),(-40,64,1.5,.3)): FL.append((a,barco(a[0],a[1],a[2],None,a[3],'#8a5a30','#f4e6c4',ola(a[0],a[1])+.2,2 if a[0]%2 else 1,'#c4382f','#e8b93f')))
    def AS(u,t):
        for i,(a,o) in enumerate(FL): x=a[0]+1.5*t-3; o.location=(x,a[1],ola(x,a[1])+.2+.25*math.sin(t*1.6+i)); o.rotation_euler=(.05*math.sin(t*1.3+i),.07*math.sin(t*1.7+i*2),a[3])
    [nube(-40+i*20,100,20+Q.uniform(-5,9),5.5,None,i+3) for i in range(5)]
    return dict(c=CB(w=(0,-8.8,2.8,0,6,2.3,25),D=((3,-2,2.4),(9,26,1.4),40)),an=dict(flota=(120,lambda u:((-16+7*u,-4+3*u,3.4+1.5*u),(4+4*u,30,1.2),26),AS)),fly=[((-34,-6,15),(4,34,0),24),((-12,-13,8),(0,18,0),24),((0,-8.8,2.8),(0,6,2.3),25)])
def tanjore(v=''):
    suelo(mat('#c9a676',.95,bump=.4,esc=6,var=.1)); luzdia(.85,-.85,3.6,(1,.88,.68),'#3f97e6','#ffe6c2'); T=mat('#c79a68',.8,bump=.35,esc=6,var=.10); O=mat('#a87a4e',.85,bump=.3,esc=6,var=.1)
    for i in range(12):
        for j in range(8): caja(-9.6+i*1.75,-3.4+j*1.75,-.03,1.70,1.70,.1,mat(Q.choice(['#d3b081','#c8a373','#dabb90']),.8,bump=.1),None,.02)
    x,y=0,24; caja(x,y,1.2,13,13,2.4,O); caja(x,y,4.4,11,11,4.2,T); [caja(x+a*1.9,y-5.55,4.2,.8,.3,2.6,O) for a in(-2.4,-1.4,-.5,.5,1.4,2.4)]
    s=10.2; z=6.5
    for k in range(13):
        a=1.55-.05*k; caja(x,y,z+a/2,s,s,a,T if k%2 else O,None,.05); m=max(3,int(s/1.5)); [cupula(x-s/2+s*(i+.5)/m,y-s/2+.1,z+a*.75,.36,T,None,1,1,pin=T,n=12) for i in range(m)]; z+=a; s-=.68
    cil(x,y,z,.9,.5,O); torno([(1.35*math.cos(u)*(1+.18*math.sin(2*u)),z+.5+1.5*math.sin(u)) for u in [i/14*math.pi/2 for i in range(14)]],T,None,x,y,0,36,on=lambda a,j:.03*math.cos(16*a)); torno([(.2,z+1.95),(.1,z+2.2),(.28,z+2.5),(.05,z+2.8),(.01,z+3.3)],mat('#e3b34d',.25,me=1),None,x,y,0,18)
    for sx in(-1,1): [col_(sx*12.4,2+i*2.7,0,3.4,.24,T) for i in range(9)]; caja(sx*12.6,13,3.6,1.6,26,.5,O); [palmera(sx*(17+2*(i%2)),6+i*6,9,None,i) for i in range(5)]
    escal(0,14.4,0,5,8,.3,.34,O); buey(-4.8,8.5,1.6,None,-.9,'#6a5a4c'); caja(-4.8,8.5,.2,4.2,3.2,.4,O)
    return dict(c=CB(w=(0,-11.8,2.0,0,10,6.0,20),D=((3,-3,1.4),(0,24,19),24)),fly=[((-22,-10,24),(0,22,12),24),((-7,-14,10),(0,18,9),22),((0,-11.8,2.0),(0,10,6.0),20)])
def mint(v=''):
    M_=mat('#c2613f',.8,bump=.25,esc=6,var=.1); Bl=mat('#f0e4cf',.6,var=.05); suelo(mat('#8a6a55',.9)); luzdia(.8,.7,3.4,(1,.9,.74),'#4a9fe6','#fbe4c4')
    for i in range(14):
        for j in range(8): caja(-9.6+i*1.48,-3.6+j*1.48,-.03,1.45,1.45,.1,mat('#d8bfa0' if (i+j)%2 else '#b9705a',.5,co=.25,bump=.05),None,.02)
    for i in range(5): arco(-9.6+i*4.8,8,0,4.8,5.4,.9,3.0,4.2,M_,None,.45); [caja(-9.6+i*4.8+a*1.95,7.5,2.6,.22,.1,5.0,Bl) for a in(-1,1)]
    caja(0,8,5.6,24.5,1.2,.4,Bl); [caja(-11.6+i*1.1,8,6.1,.6,.5,.7,M_,None,.1) for i in range(22)]; cupula(0,16,5.4,4.2,Bl,None,1.02,.95); caja(0,16,2.7,11,9,5.4,M_)
    minar(-15.5,24,0,19,1.9,M_,None,4,Bl); arbol(11,19,8,'#4d8f3c',None,3)
    # mesa de acuñar y montones de monedas
    caja(0,1.7,.42,3.6,1.1,.10,mat('#6b4526',.5,co=.4,bump=.2),None); [caja(a,1.7,.2,.16,.9,.4,mat('#5a3a22',.7)) for a in(-1.5,1.5)]; cu=mat('#c8713a',.28,me=.95); ag=mat('#d8dce4',.2,me=1)
    r=random.Random(2)
    for k,(x,y,n,m) in enumerate(((-1.2,1.6,7,cu),(-.75,1.85,10,cu),(-.3,1.6,5,cu),(1.1,1.7,3,ag),(3.7,1.9,0,cu))): [torno([(.19,0),(.20,.01),(.20,.04),(.19,.05)],m,None,x+r.uniform(-.02,.02),y+r.uniform(-.02,.02),.47+i*.052,26) for i in range(n)]
    for i in range(420): a=r.uniform(0,6.28); d=r.uniform(0,1.25)**1.0; h=.75*(1-d/1.25)**.9; o=torno([(.15,0),(.16,.02),(.15,.04)],cu,None,4.3+d*math.cos(a),2.9+d*math.sin(a),max(.01,h*r.uniform(.75,1)),14); o.rotation_euler=(r.uniform(-.7,.7),r.uniform(-.7,.7),0)
    [antorcha(a,6.4,e=50) for a in(-7,7)]; q=vac(-5.2,3.6); caja(0,0,.3,2.2,1.6,.6,mat('#8a2b3a',.8),q,.08); caja(0,.75,1.3,2.2,.25,2.0,mat('#e3b34d',.35,me=.7),q,.10); [esf(a*1.0,.75,2.4,.16,mat('#c4283c',.2,co=.8),q) for a in(-1,1)]
    return dict(c=CB(w=(0,-9.0,2.5,0,5,2.5,25),D=((.2,-1.4,1.7),(-.4,1.7,.55),32)),fly=[((16,-16,16),(0,12,2),24),((6,-13,7),(0,8,2),25),((0,-9.0,2.5),(0,5,2.5),25)])
def well(v=''):
    S=mladr('#d9ad6e','#c99a5c','#a87c48',1.5); T=mat('#dcb478',.8,bump=.35,esc=6,var=.1); luzdia(.55,-.35,3.9,(1,.93,.78),'#3b9cee','#f6e6c8')
    # pozo: escalera que baja hacia el fondo (y+), niveles con columnas
    N=34; [caja(0,2.2+i*.62,-.16-i*.32,9.2,.66,.34,S,None,.02) for i in range(N)]; caja(0,0,-.17,40,3.8,.34,S)
    for s in(-1,1):
        caja(s*8.4,13,-5.6,7.4,24,11.3,S); caja(s*4.85,13,.25,.5,23,.6,T)
        for lv in range(5): 
            for i in range(9-lv): y=5+lv*3.6+i*2.2; caja(s*4.68,y,-1.5-lv*2.0,.25,1.2,1.3,T,None,.04); esf(s*4.55,y,-1.5-lv*2.0,.30,mat('#b98a52',.9,bump=.5),None,(.5,.8,1.4),14)
    for k,y in enumerate((8.5,14.2,19.9)):
        z=-(y-2.2)*.516
        for lv in range(k+1): 
            zt=z+lv*2.9; [col_(a,y,zt,2.6,.20,T,None,14) for a in(-3.6,-1.25,1.25,3.6)]; [col_(a,y+1.7,zt,2.6,.20,T,None,14) for a in(-3.6,-1.25,1.25,3.6)]; caja(0,y+.85,zt+2.72,9.0,2.5,.28,S)
    caja(0,25.6,-5.6,24,3,11.3,S); [arco(0,24.0,-10.2+lv*3.2,9,3.1,.4,2.0,2.4,T,None,.3,m2=mat('#3a2618',.9)) for lv in range(3)]; suelo(magua('#1e6a62',.05,2),-5,5,18,26,-9.4)
    caja(0,-12,-.18,120,20.4,.3,mat('#d2b27a',.95,bump=.5,esc=5)); caja(0,60,-.2,120,66,.3,mat('#cfae74',.95,bump=.5,esc=5)); [caja(a,13,-.18,60,28,.3,mat('#cfae74',.95,bump=.5,esc=5)) for a in(-42,42)]; [arbol(-26+i*7.5,33+Q.uniform(-2,6),5,'#6f9a45',None,i) for i in range(8)]; [vasija(-3.4+.6*i,.9,0,.85) for i in range(3)]
    return dict(c=CB(w=(0,-6.0,4.6,0,9,-2.6,23),M=((.3,-7.1,1.6),(0,-1.0,1.05),33),L=((-.75,-5.4,1.18),(-1.45,-1.2,.98),35),R=((.75,-5.4,1.18),(1.45,-1.2,.98),35),D=((0,.8,1.4),(0,17,-6.0),24)),fly=[((0,-16,20),(0,14,-5),24),((0,-10,8),(0,12,-4),24),((0,-1.2,1.4),(0,17,-6.6),22)])
def hampi(v=''):
    G=mat('#b08a68',.85,bump=.4,esc=5,var=.14); G2=mat('#c79f78',.85,bump=.35,esc=5,var=.1); hf=lambda x,y:.04*ruido(x,y)+(3*ss((y-34)/18)*(1+.4*ruido(x*.2,y*.2)) if y>34 else 0); terreno(hf,mat('#c39a68',.95,bump=.6,esc=6,var=.16)); luzdia(1.05,-.8,3.6,(1,.83,.6),'#4b96dc','#ffdcb0')
    for s in(-1,1):
        for i in range(12): y=1.6+i*2.4; col_(s*6.1,y,0,2.9,.20,G2,None,16); col_(s*8.2,y,0,2.9,.20,G2,None,16)
        caja(s*7.2,15,3.1,3.6,29,.35,G); 
        for i in range(6): y=2.2+i*3.2; c=['#c4382f','#2f6fb0','#e0a02f','#2f8f6b','#8a3f9a','#d9652f'][(i+(s>0)*2)%6]; malla([(s*5.9,y-1.2,2.7),(s*5.9,y+1.2,2.7),(s*4.1,y+1.2,2.0),(s*4.1,y-1.2,2.0)],[(0,1,2,3)],mat(c,.9)); caja(s*4.9,y,.45,1.2,2.0,.12,mat('#8a5a30',.7),None); [esf(s*4.9+Q.uniform(-.4,.4),y+Q.uniform(-.8,.8),.58,Q.uniform(.06,.11),mat(Q.choice(['#d8233a','#e8eef8','#2fae6a','#2f66d8','#ffd05a']),.12,co=.9,em=.25),None,(1,1,1),12) for _ in range(16)]
    # gopuram
    q=vac(0,34); arco(0,0,0,9,5.5,5,2.6,4.2,G,q,.1); s=8.6; z=5.5
    for k in range(7): a=1.75-.08*k; caja(0,0,z+a/2,s,4.6-.42*k,a,G2 if k%2 else mat('#e8d6b4',.8),q,.06); m=max(3,int(s/1.3)); [caja(-s/2+s*(i+.5)/m,-(4.6-.42*k)/2-.05,z+a*.5,.5,.25,a*.7,G,q,.08) for i in range(m)]; z+=a; s-=.86
    o=torno([(.9,-1.7),(1.0,-1.6),(1.0,1.6),(.9,1.7)],G2,q,0,0,z+.5,24); o.rotation_euler=(0,math.pi/2,0)
    # carro de piedra
    c=vac(-2.6,9.5); c.rotation_euler=(0,0,-.35); caja(0,0,.9,3.4,2.4,.5,G,c); [rueda(a,b*1.25,.75,.75,G2,c,8,.28) for a in(-1.0,1.0) for b in(-1,1)]; caja(0,0,1.9,2.4,1.9,1.5,G2,c); [col_(a*1.05,b*.85,1.2,1.5,.10,G,c,10) for a in(-1,1) for b in(-1,1)]; [caja(0,0,2.8+.42*k,2.9-.55*k,2.4-.5*k,.36,G if k%2 else G2,c,.1) for k in range(4)]; elefante(2.6,-.6,.42,c,0); elefante(2.6,.6,.42,c,0)
    for i in range(16): roca(-44+i*6,50+Q.uniform(-4,8),1+Q.uniform(0,3),Q.uniform(2,4.5),mat('#b8906c',.95,bump=.5,esc=2,var=.14),i,(1.1,1,.85))
    [palmera(a,30,9,None,i) for i,a in enumerate((-13,-10,11,14))]
    return dict(c=CB(w=(0,-8.8,2.4,0,8,3.4,25),D=((-1.0,2.0,1.7),(-2.6,9.5,1.6),32),J=((2.4,-1.4,1.6),(4.9,2.2,.7),32)),fly=[((-18,-12,20),(0,20,1),24),((-6,-13,8),(0,14,2),25),((0,-8.8,2.4),(0,8,3.4),25)])
def court(v=''):
    R=mat('#b5523a',.7,bump=.2,esc=6,var=.08); B=mat('#f2e6d2',.35,co=.4,var=.03); O=mat('#e3b34d',.28,me=.95); suelo(mat('#8a9a58',.95,bump=.6,esc=5,var=.15),z=-.12); luzdia(.9,-.9,2.6,(1,.88,.7),'#4a9fe6','#fbe4c4')
    for i in range(16):
        for j in range(9): caja(-10+i*1.33,-3.8+j*1.33,-.03,1.30,1.30,.1,B if (i+j)%2 else mat('#3a4a5a',.25,co=.6),None,.01)
    malla([(-2.2,-6,.035),(2.2,-6,.035),(2.2,7,.035),(-2.2,7,.035)],[(0,1,2,3)],mat('#a3233a',.95,bump=.6,esc=60)); [malla([(s*2.2,-6,.04),(s*1.9,-6,.04),(s*1.9,7,.04),(s*2.2,7,.04)],[(0,1,2,3)],O) for s in(-1,1)]
    for i in range(5): arco(-10.4+i*5.2,9.5,0,5.2,6,.9,3.7,4.9,R,None,.35); caja(-10.4+i*5.2,9,5.55,4.4,.1,.3,O)
    for s in(-1,1): [arco(s*10.5,1.5+i*4.6-3,0,4.6,6,.8,3.2,4.7,R,None,.35,math.pi/2) for i in range(3)]; [col_(s*5.6,2.5+i*4,0,5.6,.34,R) for i in range(2)]
    caja(0,9.4,6.3,27,1.6,.6,B); [cupula(-10+i*5,9.5,6.6,1.1,B,n=28) for i in range(5)]
    caja(0,7,.25,5.2,2.6,.5,B); caja(0,7.2,.65,4,1.9,.35,B); caja(0,7.4,1.15,2.2,1.3,.7,mat('#8a1f3a',.7),None,.2); caja(0,8.1,2.4,2.4,.2,2.4,O,None,.12); [esf(a*1.1,8.05,3.7,.18,mat('#1fa36b',.15,co=.9)) for a in(-1,1)]; [cil(a*1.9,7.1,.8,.06,3.4,O,None,12) for a in(-1,1)]; torno([(2.6,4.1),(2.5,4.3),(1.2,5.1),(.1,5.4)],mat('#c22f4a',.7),None,0,7.2,0,30)
    [(cil(a,5.6,0,.05,1.5,O,None,10),torno([(.05,1.5),(.24,1.6),(.26,1.75),(.02,1.72)],O,None,a,5.6,0,16),esf(a,5.6,1.86,.09,mat('#ffb84a',.5,em=16),None,(.7,.7,1.5),10),punto(a,5.5,2.0,40,(1,.7,.4),.1)) for a in(-3.4,3.4)]
    [(caja(a,2.9,.22,.95,.95,.35,mat(c,.9),None,.17)) for a,c in((-3.4,'#2f6fb0'),(-2.3,'#e0a02f'),(3.2,'#2f8f6b'),(4.3,'#8a3f9a'))]; [caja(-4.6+.08*i,3.0,.12+.12*i,.8,.55,.11,mat(['#7a2f2a','#2f4f7a','#3a6a4a'][i%3],.8),None,.02) for i in range(4)]
    area(0,-7,7,0,2,1,320,6,(1,.9,.78))
    return dict(c=CB(w=(0,-9.2,2.5,0,6,2.8,25),D=((0,-1,1.9),(0,7.4,1.9),30)),fly=[((-15,-15,14),(0,8,3),24),((-5,-12.5,6),(0,7,3),25),((0,-9.2,2.5),(0,6,2.8),25)])
def taj(v='3'):
    et=int(v or 3); luzdia(1.2,.95,3.0,(1,.74,.55),'#7f9fd6','#ffc9b0'); M_=mat('#f7efe8',.32,co=.35,var=.02); B=mat('#4a3a3a',.9); hf=lambda x,y:.04*ruido(x,y); terreno(hf,mat('#8f9a55' if et==3 else '#b09468',.95,bump=.5,esc=8,var=.12)); hierba(3500 if et==3 else 900,(-13,13),(-3,12),hf,'#7fae4a')
    if et==3:
        suelo(magua('#4f93a8',.03,2.5,.12),-1.5,1.5,1.8,27,.06); [caja(s*1.68,14.4,.08,.36,25.4,.16,M_,None,.03) for s in(-1,1)]; [torno([(.45,0),(.5,.3),(.32,1.6),(.03,2.9)],mat('#3f7a3a',.9,bump=.8,esc=9,var=.2),None,s*3.1,3.5+i*2.7,0,18) for s in(-1,1) for i in range(9)]
    q=vac(0,40); caja(0,0,1.0,34,30,2.0,M_,q,.05)
    if et>=2:
        c=8.0; H=9.6 if et==3 else 7.0
        arco(0,-8,2,6.4,H,1.6,3.8,7.2 if et==3 else 6.2,M_,q,.35,m2=B); [arco(s*5.0,-7.6,2+k*4.2,3.6,4.2 if k==0 or et==3 else 2.8,1.4,2.0,3.2 if k==0 or et==3 else 2.2,M_,q,.35,m2=B) for s in(-1,1) for k in range(2)]; caja(0,.8,2+H*.44,13.4,14.5,H*.86,M_,q); [caja(s*7.3,-6.2,2+H*.44,2.6,3,H*.86,M_,q,.05,rz=s*math.pi/4) for s in(-1,1)]
        caja(0,-8.86,2+H*.93,6.4,.1,.3,mat('#b98a5a',.6),q)
    if et==3:
        cil(0,0,11.2,4.1,2.6,M_,q,64); cupula(0,0,13.6,4.4,M_,q,1.14,1.18); [(cil(a*4.9,-4.6,11.0,1.25,1.5,M_,q,12),cupula(a*4.9,-4.6,12.5,1.25,M_,q,1.08,1.0,n=28)) for a in(-1,1)]
        for s in(-1,1): [minar(s*15.2,b,2,14.5,.95,M_,q,3,M_) for b in(-13,13)]
    else:
        W_=mat('#a8794a',.85,bump=.3); [caja(x,-9.2,2+3.2*k+1.6,.14,.14,3.4,W_,q) for x in [-9+1.8*i for i in range(11)] for k in range(3 if et==2 else 1)]; [caja(0,-9.2,5+3.2*k,19,.9,.12,W_,q) for k in range(3 if et==2 else 1)]; 
        for i in range(26): caja(-8+Q.uniform(-1.5,1.5)+ (16 if i%2 else 0),4+Q.uniform(0,12),.4+(i%3)*.0,1.5,1.0,.8,M_,None,.03,rz=Q.uniform(0,3))
        elefante(-4.6,7.5,1.0,None,.6); q2=vac(5.0,6.2); carro(0,0,.9,q2,2.7); caja(0,0,1.5,1.4,.9,.7,M_,q2)
        [minar(s*15.2,-13,2,6 if et==2 else 2,.95,M_,q,1,M_) for s in(-1,1)] if et==2 else 0
    [arbol(s*(9+3*(i%2)),6+i*4.4,5,'#4f8a40',None,i) for s in(-1,1) for i in range(6)]
    return dict(c=CB(w=(0,-9.4,2.0,0,14,5.0,23),D=((2.5,-3,1.5),(0,40,10),34)),fly=[((-26,-4,20),(0,38,8),24),((-9,-13,9),(0,28,7),23),((0,-9.4,2.0),(0,14,5.0),23)])
def fort(v=''):
    B=mladr('#5f5650','#6e645c','#4a433e',1.0); G=mat('#6a8a48',.95,bump=.8,esc=5,var=.22); luzdia(.9 if v!='jhansi' else 1.35,-.9,3.5 if v!='jhansi' else 2.8,(1,.9,.74) if v!='jhansi' else (1,.55,.36),'#4a9fe6' if v!='jhansi' else '#4a4a86','#eaf2ea' if v!='jhansi' else '#ff9a66')
    # explanada de la muralla sobre el valle
    caja(0,1,-.17,26,10,.34,mat('#a38d68',.95,bump=.5,esc=5,var=.14)); [caja(-12.4+i*1.35,5.9,.55,.95,.7,1.1,B,None,.12) for i in range(20)]; caja(0,5.9,-3,27,1.0,6,B)
    for s in(-1,1): torno([(3.0,-9),(2.7,0),(2.6,2.6),(2.9,2.8),(2.9,3.2)],B,None,s*12.5,5.4,0,32); [caja(s*12.5+2.6*math.cos(a),5.4+2.6*math.sin(a),3.6,.7,.7,.9,B,None,.1,rz=a) for a in [i*.785 for i in range(8)]]
    # sierras con más murallas
    sierra(24,9,G,12,sd=2,prof=20).location.z=-13; sierra(46,20,mat('#7a9a62',.95,bump=.6,esc=3,var=.14),15,sd=5,prof=26).location.z=-15; sierra(76,30,mat('#93aab0',1),18,sd=8,prof=26).location.z=-14
    for i in range(16): x=-26+i*3.4; z=-13+20*0; 
    q=vac(9,42,1.2); torno([(4.2,-16),(2.8,3.4),(3.1,3.7),(3.1,4.4)],B,q,0,0,0,26); caja(-6,.5,-6.3,10,1.0,17.4,B,q); [caja(-10+i*1.3,.5,2.7,.7,1.0,.8,B,q) for i in range(7)]; torno([(3.6,-16),(2.2,2.6),(2.5,2.9),(2.5,3.5)],B,q,-11.5,0,0,26); bandereta(0,0,3.6,3.4,'#f08a24',q,l=2.2)
    escal(-6.8,1.5,0,2.6,12,.30,.36,B,None,math.pi/2*0); bandereta(6.6,4.6,0,5.2,'#f08a24',l=1.6)
    # cañón
    I=mat('#2f3340',.35,me=.9); c=vac(3.6,4.2); o=torno([(.30,-1.0),(.34,-.9),(.27,.2),(.20,1.5),(.27,1.6),(.27,1.75),(.14,1.75)],I,c,0,0,.95,28); o.rotation_euler=(-math.pi/2+.10,0,0); [rueda(a*.45,0,.55,.55,mat('#6b4526',.7,bump=.2),c,10,.12).__setattr__('rotation_euler',(0,0,math.pi/2)) for a in(-1,1)]; [esf(4.6+.36*(i%3)+.18*(i//3),3.6+.1*(i//3),.17+.28*(i//3),.17,I) for i in range(5)]
    hierba(1500,(-12,12),(-3.4,5),lambda x,y:0,'#8fa050'); [antorcha(a,5.0,e=80 if v=='jhansi' else 25) for a in(-3.6,1.4)]
    [nube(-44+i*22,84,14+Q.uniform(-3,6),4.5,None,i) for i in range(5)]
    return dict(c=CB(w=(0,-9.0,2.9,0,8,2.4,25),D=((1.0,-1.4,1.8),(4.5,30,2.4),28)),fly=[((-24,-6,-3),(2,24,2),24),((-14,-13,6),(0,16,1),24),((0,-9.0,2.9),(0,8,2.4),25)])
def office(v=''):
    n=v=='night'; W_=mat('#5e3a24',.45,co=.4,bump=.2,esc=6,var=.08); P=mat('#e7dcc0' if not n else '#8a92a8',.85); suelo(W_); cielo('#0a1030' if n else '#9fc6ea','#26305e' if n else '#f6efe0',.35 if n else .8); caja(0,6.4,3.2,20,.4,6.6,P); [caja(s*9.4,1,3.2,.4,12,6.6,P) for s in(-1,1)]; caja(0,0,6.6,20,13,.3,mat('#d8cdb4',.9)); [caja(-8+i*3.2,0,6.35,.3,12.6,.4,W_) for i in range(6)]
    for i in range(14): caja(-9.1+i*1.4,1,-.03,1.36,12,.1,mat(Q.choice(['#7a4e30','#6e4428','#845636']),.4,co=.4,bump=.15,esc=7,var=.1),None,.02)
    # ventanas al puerto
    for x in(-5.6,5.6): caja(x,6.15,3.5,2.6,.15,3.6,mat('#7fb8e6' if not n else '#1a2a5e',.3,em=1.6 if not n else .4)); [caja(x+a,6.05,3.5,.1,.12,3.6,W_) for a in(-1.3,0,1.3)]; [caja(x,6.05,1.7+b*1.2,2.7,.12,.1,W_) for b in range(4)]; barco(x,6.0,.30,None,0,'#4a3020','#f4efe0',2.0,2) 
    # escritorio, libros, balanza, globo
    caja(2.0,3.3,1.0,3.8,1.6,.14,W_,None,.04); [caja(2.0+a*1.4,3.3,.5,.9,1.4,1.0,W_) for a in(-1,1)]; caja(1.3,3.0,1.12,.9,.65,.08,mat('#f4ead0',.9)); caja(1.3,3.0,1.17,.02,.65,.03,mat('#8a6a4a',.9)); [caja(3.1,3.4,1.13+.13*i,.75,.55,.12,mat(['#7a2f2a','#2f4f7a','#3a6a4a'][i],.7),None,.02,rz=.1*i) for i in range(3)]
    G=mat('#e3b34d',.25,me=1); cil(2.2,3.5,1.07,.05,1.0,G,None,12); caja(2.2,3.5,2.05,1.1,.05,.05,G); [torno([(.02,0),(.24,.04),(.26,.12)],G,None,2.2+a*.5,3.5,1.5,20) for a in(-1,1)]; [tubo([(2.2+a*.5,3.5,2.05),(2.2+a*.5+b*.2,3.5,1.6)],.01,G) for a in(-1,1) for b in(-1,1)]
    # rollos de tela y cañones
    C=['#c4382f','#2f6fb0','#e0a02f','#2f8f6b','#8a3f9a','#f0e4d0']
    for i in range(18): r_=.24; o=torno([(r_,-.75),(r_,.75)],mat(C[(i*5+i//6)%6],.9,bump=.2,esc=30),None,-7.4+.5*(i%6)+.25*(i//6%2),4.3,.25+.44*(i//6),22); o.rotation_euler=(math.pi/2,0,0)
    if not n:
        I=mat('#2f3340',.35,me=.9); [torno([(.24,-.8),(.28,-.7),(.20,.9),(.25,1.0),(.25,1.12),(.12,1.12)],I,None,-3.4+.8*i,4.7,.8,24).__setattr__('rotation_euler',(math.pi/2-.05,0,.75)) for i in range(3)]; malla([(-4.1,4.0,1.35),(-1.2,4.0,1.3),(-1.0,3.4,.4),(-4.3,3.4,.45)],[(0,1,2,3)],mat('#e9dcc0',.95))
        area(-5,-6,6,0,1,1,300,5,(1,.93,.82)); area(4,-5,5,1,3,1,130,4,(1,.9,.76))
    else:
        area(-4,-6,5,0,1,1,170,5,(.58,.70,1)); esf(1.0,3.6,1.25,.07,mat('#ffb84a',.5,em=22),None,(.7,.7,1.6)); cil(1.0,3.6,1.05,.05,.15,mat('#f4efe0',.6),None,12); punto(1.0,3.0,1.8,130,(1,.62,.32),.12)
    M_=mat('#c8b07c',.9); caja(0,6.15,4.0,3.6,.1,2.4,M_); caja(0,6.12,4.0,3.8,.06,2.6,W_)
    return dict(c=CB(w=(0,-6.6,2.5,0,4,2.3,25),D=((1.6,-.6,2.1),(2.0,3.4,1.3),32)),fly=[((-3,-7,5.6),(2,4,1),24),((-1,-7,3.6),(1,4,1.6),25),((0,-6.6,2.5),(0,4,2.3),25)])
def train(v=''):
    B=mladr('#b0573c','#9c4a32','#d3b293',1.6); P=mat('#d8c4a0',.8,bump=.1); suelo(mat('#9a8464',.95,bump=.8,esc=8,var=.2),z=-.46); luzdia(.75,-.75,3.6,(1,.92,.76)); caja(0,-5.6,-.2,60,15,.4,mat('#c9b48c',.8,bump=.15,esc=5)); caja(0,1.8,.0,60,.35,.06,mat('#f4e9cf',.7))
    [caja(-30+i*.9,4.4,-.36,.34,3.2,.16,mat('#5a4030',.9)) for i in range(70)]; [caja(0,4.4+a,-.22,64,.10,.14,mat('#8a8f98',.3,me=.9)) for a in(-.95,.95)]
    # locomotora
    q=vac(-3.0,4.4,-.15); V_=mat('#1f6a4a',.3,co=.6); N_=mat('#20232c',.35,me=.6); G=mat('#e3b34d',.22,me=1); R=mat('#b8322c',.35,co=.5)
    o=torno([(.02,-2.2),(.86,-2.15),(.86,2.0),(.90,2.05),(.90,2.2),(.3,2.45),(.02,2.5)],V_,q,.6,0,1.85,44); o.rotation_euler=(0,math.pi/2,0); [torno([(.90,-.05),(.90,.05)],G,q,x,0,1.85,44).__setattr__('rotation_euler',(0,math.pi/2,0)) for x in(-1.0,.2,1.4,2.5)]
    torno([(.20,0),(.22,1.0),(.30,1.3),(.44,1.55),(.40,1.6)],N_,q,2.3,0,2.6,28); torno([(.34,0),(.36,.3),(.2,.62),(.02,.7)],G,q,.7,0,2.65,28); torno([(.10,0),(.10,.35),(.2,.5),(.02,.55)],G,q,-.3,0,2.65,18)
    caja(.4,0,.95,5.8,1.5,.26,R,q); caja(3.4,0,.95,.16,2.0,.4,R,q); [torno([(.22,0),(.24,.18)],N_,q,3.48,b*.7,.95,18).__setattr__('rotation_euler',(0,math.pi/2,0)) for b in(-1,1)]; [rueda(x,b*.98,.72 if r>.6 else .5,r,R,q,12,.12,N_) for x,r in((-1.2,.78),(.55,.78),(2.5,.5)) for b in(-1,1)]; [caja(-.3,b*1.10,.72,2.0,.07,.12,mat('#c9ced6',.2,me=1),q) for b in(-1,1)]
    caja(-2.4,0,1.9,1.5,1.9,1.7,V_,q,.05); caja(-2.4,0,3.05,1.9,2.2,.14,N_,q,.05); caja(-2.4,-.98,2.2,.8,.06,.7,mat('#14161e',.4),q); caja(-4.9,0,1.4,2.6,1.9,1.4,V_,q,.05); esf(-4.9,0,2.1,.8,mat('#1a1a1e',.8,bump=1.,esc=8),q,(1.4,1.0,.35)); [rueda(x,b*.98,.5,.5,R,q,10,.12,N_) for x in(-5.6,-4.2) for b in(-1,1)]
    for k in range(4):
        x=-9.6-k*6.4; caja(x,0,1.9,5.6,2.0,1.9,mat('#8a3a2c',.4,co=.4),q,.06); caja(x,0,3.0,6.0,2.3,.18,mat('#e0d2ae',.7),q,.06); [caja(x-2.1+j*1.05,-1.01,2.15,.72,.06,.8,mat('#ffe9b8',.4,em=.25),q,.04) for j in range(5)]; caja(x,-1.02,1.35,5.5,.05,.08,G,q); [rueda(x+a,b*.98,.5,.5,N_,q,10,.12) for a in(-1.8,1.8) for b in(-1,1)]
    Rq=[o for o in q.children if o.type=='EMPTY']
    def AT(u,t): q.location.x=-3.0-30*(1-u)**1.7; [setattr(w,'rotation_euler',(0,(q.location.x)*1.35,0)) for w in Rq]
    # estación
    caja(0,12.2,-.24,90,9.6,.5,P,None,.02); caja(6,13,3.2,40,3,6.4,B); [arco(-12+i*4,11.2,0,4,4.6,.6,2.6,3.8,P,None,.05) for i in range(10)]; caja(4,10.9,4.8,42,1.6,.3,P); [(caja(a,12,8,3.4,3.4,4,B),cupula(a,12,10,1.9,P)) for a in(-4,14)]; torno([(1.0,-.06),(1.0,.06)],mat('#f8f2e0',.5),None,-4,10.25,8.6,36).rotation_euler=(math.pi/2,0,0)
    [(cil(a,1.4,0,.07,3.4,N_,None,12),torno([(.12,3.4),(.24,3.5),(.26,3.9),(.1,4.05)],mat('#ffe9b0',.4,em=3),None,a,1.4,0,6)) for a in(-7,7)]; [bandereta(-9+i*3.6,9.9,4.9,1.4,c,l=.7) for i,c in enumerate(['#c4382f','#f4efe0','#2f6fb0']*4)]
    [caja(4.4+.7*i,.9,.3+.55*(i//3),.6,.45,.5,mat(['#7a4a28','#8a2b2a','#2f4f6a'][i%3],.7,bump=.1),None,.05) for i in range(3)]; [arbol(-26+i*7,22,6,'#5a9a40',None,i) for i in range(8)]
    return dict(c=CB(w=(.8,-9.4,2.5,-.6,4,2.0,25),D=((3.4,-2.6,1.6),(-1.6,4.4,1.9),28)),an=dict(llega=(150,lambda u:((4.5-3.2*u,-7.6+.6*u,1.5+.5*u),(-1.5-1.5*u,4.4,1.8),25),AT)),fly=[((22,-14,13),(-6,8,0),24),((9,-13,6),(-3,6,1),25),((.8,-9.4,2.5),(-.6,4,2.0),25)])
def cinema(v=''):
    N_=mat('#2a1a2a',.9); suelo(mat('#4a2030',.9)); cielo('#120a18','#1e1226',.4); caja(0,9,4,24,.4,9,N_); [caja(s*9,3,4,.4,13,9,N_) for s in(-1,1)]; R=mat('#a3233a',.85,bump=.15); O=mat('#e3b34d',.3,me=.9)
    caja(0,8.6,3.9,9.4,.2,5.6,mat('#fff8e6',.9,em=1.15)); [caja(0,8.5,3.9+a*2.95,10,.3,.35,O) for a in(-1,1)]; [caja(a*4.9,8.5,3.9,.35,.3,6.2,O) for a in(-1,1)]
    for s in(-1,1): [torno([(.30,1.0),(.27,4),(.32,7.6)],R,None,s*(5.6+.52*i),8.2+.12*(i%2),0,14) for i in range(6)]
    for i in range(24): torno([(.02,0),(.5,.35),(.02,.7)],R,None,-6+i*.52,8.1,7.0,12).scale=(1,.4,1)
    for r_ in range(2):
        for i in range(9): x=-6.4+i*1.6; caja(x,3.6+r_*1.7,.45,1.2,.9,.3,R,None,.12); caja(x,4.0+r_*1.7,1.0,1.2,.28,1.1,R,None,.12); [caja(x+a*.68,3.6+r_*1.7,.6,.14,.9,.2,mat('#5a3420',.5,co=.3),None,.04) for a in(-1,1)]
    # proyector y rollos
    I=mat('#33363f',.35,me=.85); q=vac(3.6,1.2); [caja(.5*math.cos(a),.5*math.sin(a),.55,.07,.07,1.2,mat('#6b4526',.6),q,.02,rx=-.35*math.sin(a),ry=.35*math.cos(a)) for a in(.5,2.6,4.7)]; caja(0,0,1.45,.62,.95,.7,mat('#6b4526',.45,co=.4,bump=.15),q,.04); o=torno([(.10,0),(.13,.3),(.16,.42)],O,q,0,.45,1.5,20); o.rotation_euler=(-math.pi/2,0,0); [rueda(.38,b,2.05,.40,I,q,6,.08).__setattr__('rotation_euler',(0,0,math.pi/2)) for b in(-.25,.45)]
    esf(3.6,1.9,1.5,.08,mat('#fff2c8',.5,em=20)); area(0,8.2,4,0,0,.6,520,6,(1,.95,.84)); area(-3,-6,5,0,0,1,360,4,(1,.76,.56)); [(esf(s*8.6,2+i*3,4.6,.22,mat('#ffcf7a',.5,em=6)),punto(s*8.2,2+i*3,4.6,26,(1,.7,.4),.2)) for s in(-1,1) for i in range(3)]
    return dict(c=CB(w=(0,-8.6,2.7,0,5,2.8,25)),fly=[((6,-9,7),(0,8,3),24),((2,-9,4),(0,7,3),25),((0,-8.6,2.7),(0,5,2.8),25)])
def beach(v=''):
    def hf(x,y): return .10*ruido(x*1.1,y*1.4)*ss((9-y)/6)+(-.10-1.2*ss((y-7)/12) if y>5 else 0)
    terreno(hf,mat('#d9bf92',.95,bump=.5,esc=14,var=.08),-60,60,-12,30,150); suelo(magua('#4a7f9a',.08,1.0,.4),-120,120,6.4,150,-.16); luzdia(1.33,.35,3.0,(1,.74,.52),'#6f93cc','#ffcfa6')
    r=random.Random(4); S_=mat('#f6f3ee',.55,co=.3,bump=.6,esc=30)
    for _ in range(26): x,y=r.uniform(-9,9),r.uniform(2.2,6); roca(x,y,hf(x,y),r.uniform(.15,.7),S_,int(x*9+99),(1.3,1,.16),sub=2)
    roca(0,2.4,.02,1.0,S_,7,(1.5,1,.22)); [esf(r.uniform(-1.3,1.3),2.4+r.uniform(-.7,.7),.16+r.uniform(0,.12),r.uniform(.03,.07),mat('#ffffff',.3,co=.6),None,(1,1,1),8) for _ in range(80)]
    # bastón, gafas, sandalias
    W_=mat('#8a5a30',.6,co=.2,bump=.2); caja(2.75,1.75,.95,.06,.06,2.0,W_,None,.02,ry=.16); G=mat('#2f2a28',.35,me=.7); [torno([(.15,-.012),(.17,-.012),(.17,.012),(.15,.012),(.15,-.012)],G,None,-2.05+a*.19,1.55,.22,30).__setattr__('rotation_euler',(1.25,0,0)) for a in(-1,1)]; tubo([(-2.05-.03,1.52,.24),(-2.05,1.5,.27),(-2.05+.03,1.52,.24)],.012,G)
    [(caja(-2.9+.42*i,1.9,.10,.24,.66,.06,W_,None,.03),tubo([(-3.0+.42*i,1.95,.12),(-2.9+.42*i,2.02,.24),(-2.8+.42*i,1.95,.12)],.02,W_)) for i in range(2)]
    # huellas desde la izquierda
    for i in range(34): x=-1.2-i*.42; y=.9-.06*i+(.16 if i%2 else -.16); e=esf(x,y,hf(x,y)+.005,.13,mat('#b99b6c',.98),None,(1.5,.75,.12),12)
    [barco(a,b,.9,None,c,'#6e4526','#f1e4c8',-.4) for a,b,c in((-14,34,.3),(18,46,-.2))]; esf(8,140,13,7,mat('#ffdca0',1,em=3.0)); [palmera(-19-i*3,9-2*i,8.5,None,i,0) for i in range(4)]; [nube(-50+i*25,120,22+r.uniform(-4,6),5,None,i) for i in range(5)]
    return dict(c=CB(w=(0,-8.6,2.0,0,6,1.7,26),D=((0,-.7,1.5),(0,2.4,.15),34),F=((-4.5,-3.4,1.4),(-8,.4,.2),30)),fly=[((-30,-8,12),(-8,8,0),24),((-12,-11,5),(-2,6,1),25),((0,-8.6,2.0),(0,6,1.7),26)])
def desk(v=''):
    W_=mat('#4a2e1e',.35,co=.5,bump=.2,esc=5,var=.08); suelo(mat('#2a1c18',.8)); cielo('#05070f','#0c1020',.25); caja(0,6,3,20,.3,7,mat('#39443f',.9)); caja(0,2.6,.62,8.6,4.4,.16,W_,None,.05); [caja(a,b,.28,.35,.35,.6,W_) for a in(-3.9,3.9) for b in(.9,4.3)]
    # mapa de papel: silueta en relieve muy leve
    P=mat('#e6d6b0',.95,bump=.15,esc=8,var=.05); malla([(-2.6,.75,.71),(2.6,.75,.71),(2.6,4.5,.71),(-2.6,4.5,.71)],[(0,1,2,3)],P)
    import json; g=json.load(open('silueta.json')); k=json.load(open('silueta.json')) and .00102
    for r_ in g['ind']: malla([(a*k,2.62-b*k,.722) for a,b in r_],[tuple(range(len(r_)))],mat('#c8a468',.95),None)
    [tubo([(a*k,2.62-b*k,.727) for a,b in r_],.010,mat('#6b4a2c',.9)) for r_ in g['ind']]; 
    # lápiz, regla, lámpara, tazas, montones de papeles
    o=torno([(.055,0),(.055,1.35),(.012,1.62)],mat('#e0a02f',.5,co=.4),None,1.45,1.35,.80,6,False); o.rotation_euler=(math.pi/2-.05,0,-.75); o=caja(-1.55,1.75,.75,2.2,.26,.05,mat('#d9b46a',.5,co=.3),None,.01,rz=.95)
    L=mat('#2f5a44',.35,co=.5); cil(3.2,3.6,.70,.34,.08,mat('#e3b34d',.3,me=1)); cil(3.2,3.6,.76,.05,1.3,mat('#e3b34d',.3,me=1),None,12); torno([(.62,1.95),(.55,2.2),(.25,2.45),(.05,2.5)],L,None,3.2,3.6,0,30); esf(3.2,3.6,2.05,.14,mat('#ffe2a0',.5,em=18)); punto(3.0,3.3,1.85,130,(1,.74,.44),.18); area(.5,1.6,6.2,0,2.6,.7,150,1.6,(1,.82,.58))
    [caja(-3.4+.03*i,3.4,.73+.05*i,.95,1.25,.045,mat(Q.choice(['#efe4c8','#e4d8b8']),.95),None,.005,rz=Q.uniform(-.15,.15)) for i in range(9)]; torno([(.12,0),(.16,.04),(.17,.26),(.15,.26),(.13,.06)],mat('#f4f0e8',.3,co=.6),None,-2.9,1.4,.72,26); area(-3,-6,4.5,0,1,.8,130,4,(.62,.72,1))
    torno([(.8,-.05),(.86,0),(.8,.05)],mat('#e3b34d',.3,me=.9),None,-4.8,5.8,4.4,40).rotation_euler=(math.pi/2,0,0); torno([(.78,-.02),(.78,.02)],mat('#f4ecd8',.7),None,-4.8,5.78,4.4,40).rotation_euler=(math.pi/2,0,0); [caja(-4.8+.0*i,5.7,4.4+l/2-.05,.05,.03,l,mat('#20232c',.5),None,.01) for i,l in((0,.55),(1,.68))]
    return dict(c=CB(w=(0,-6.4,2.9,0,3,1.2,28),D=((.1,-.9,3.7),(.1,2.5,.7),34),L=((-.9,-3.4,1.9),(-1.2,1.2,1.35),35),R=((.9,-3.4,1.9),(1.2,1.2,1.35),35)),fly=[((0,2.0,6.2),(0,2.61,.7),24),((.2,-2,4.6),(0,2.6,.7),28),((0,-6.4,2.9),(0,3,1.2),28)])
def station(v=''):
    P=mat('#8a8474',.85,bump=.2,esc=5); suelo(mat('#4a4238',.95,bump=.6,esc=7),z=-.46); caja(0,-5.4,-.2,60,15.8,.4,P); noche(.8,'#0a1024','#3a3a5a',(.8,.7)); I=mat('#2a2f38',.4,me=.7); [caja(0,5+a,-.25,64,.10,.14,mat('#8a8f98',.35,me=.9)) for a in(-.95,.95)]; [caja(-30+i*.9,5,-.36,.34,3.0,.14,mat('#4a3628',.9)) for i in range(70)]
    [(caja(-14+i*7,2.0,2.6,.22,.22,5.2,I),caja(-14+i*7,1.0,5.1,.16,5.2,.2,I)) for i in range(5)]; caja(0,.4,5.35,44,6.6,.16,mat('#5a4a40',.8,bump=.2)); [(cil(a,2,3.6,.03,1.0,I,None,8),torno([(.34,3.35),(.10,3.65),(.05,3.7)],I,None,a,2,0,22),esf(a,2,3.38,.12,mat('#ffd08a',.5,em=16)),punto(a,1.4,3.0,260,(1,.74,.46),.25)) for a in(-8,-1,6)]
    # hatillos, baúles, maletas vacías, una lámpara
    r=random.Random(8); C=['#8a5a3a','#6a4a5a','#4a5a6a','#7a6a4a','#8a3f38','#4f6a4f']
    for i in range(30):
        x,y=r.uniform(-8.5,8.5),r.uniform(1.4,3.4); 
        if abs(x)<1.0 and y<2: continue
        if i%3==0: caja(x,y,.28,r.uniform(.7,1.1),.5,.5,mat(C[i%6],.75,bump=.15),None,.05,rz=r.uniform(-.5,.5)); 
        elif i%3==1: s_=r.uniform(.6,.95); roca(x,y,.25*s_,.42*s_,mat(C[(i+2)%6],.95,bump=.3,esc=12),i,(1,1,.8)); esf(x,y,.62*s_,.12*s_,mat(C[(i+2)%6],.95))
        else: vasija(x,y,0,.6,'#a86a44')
    caja(-7,8.5,1.7,22,2.2,2.2,mat('#4a2a26',.5,co=.2)); caja(-7,8.5,2.9,22.4,2.5,.2,mat('#6a6458',.8)); [caja(-16.6+j*1.6,7.36,2.0,1.0,.06,.9,mat('#ffcf8a',.5,em=.5 if j%3 else .05),None,.04) for j in range(13)]; [caja(12,16,3,18,2,6,mat('#2f2c3a',.9))]; estrellas(140); area(0,-7,5,0,0,1,330,5,(.62,.72,1))
    return dict(c=CB(w=(0,-9.0,2.2,0,4,1.9,26),D=((-2.5,-2.4,1.2),(-3.6,2.2,.4),34)),fly=[((-20,-9,7),(-2,4,1),24),((-9,-10,4),(-1,4,1),25),((0,-9.0,2.2),(0,4,1.9),26)])
def vote(v=''):
    B=mladr('#d2b48a','#c4a478','#a98a60',1.4); suelo(mat('#c9a878',.95,bump=.6,esc=6,var=.14)); luzdia(.75,-.7,3.7,(1,.93,.78)); hf=lambda x,y:0; hierba(1800,(-14,14),(4.2,14),hf,'#8fae4c')
    q=vac(0,9.5); caja(0,0,2.2,17,5,4.4,mat('#f0dcae',.85,bump=.1),q); caja(0,-1.2,4.6,18.4,8.6,.24,mat('#b5563a',.85,bump=.5,esc=14),q,.05,rx=.12); [cil(-8+i*3.2,-4.4,0,.14,4.0,mat('#e9f0f0',.6),q,16) for i in range(6)]; [caja(-5.4+i*5.4,-2.55,1.6,1.4,.1,2.8,mat('#2f6f8a',.6),q) for i in range(3)]; [caja(-2.7+i*5.4,-2.55,2.4,1.5,.1,1.3,mat('#7fb0c4',.3,co=.5),q) for i in range(2)]
    # mesa con urnas de colores y símbolos
    caja(0,2.4,.78,7.4,1.3,.12,mat('#8a5a30',.6,co=.3,bump=.2),None); [caja(a,2.4,.38,.14,1.0,.76,mat('#6b4526',.7)) for a in(-3.4,0,3.4)]; O=mat('#e8d9a8',.6); Z=mat('#2a2320',.6)
    for i,(c,s) in enumerate((('#2f7a4a','lamp'),('#b8432f','ox'),('#2f5f9a','ele'),('#c98a24','tree'),('#7a3f8a','sun'))):
        x=-2.9+i*1.45; caja(x,2.4,1.36,1.0,.8,1.0,mat(c,.45,co=.3,me=.2),None,.05); caja(x,2.25,1.88,.42,.05,.03,Z,None,.005); caja(x,1.97,1.36,.72,.03,.72,mat('#fbf3df',.8),None,.02); y=1.94; w=lambda L,r=.035:tubo([(x+a,y,1.36+b) for a,b in L],r,Z); e=lambda a,b,r,sx=1,sz=1:esf(x+a,y,1.36+b,r,Z,None,(sx,.25,sz),16)
        if s=='lamp': e(0,-.08,.17,1.3,.6); w([(-.22,-.05),(0,-.16),(.24,.0)]); esf(x+.2,y,1.36+.16,.07,mat('#e06a1f',.6),None,(.7,.3,1.6),12); w([(0,-.16),(0,-.27)]); w([(-.1,-.28),(.1,-.28)])
        if s=='ox': [ (e(-.02+k*.10,-.02-k*.05,.14,1.5,.8),e(.20+k*.10,.10-k*.05,.075),w([(.2+k*.1,.16-k*.05),(.18+k*.1,.26-k*.05)],.02),w([(-.16+k*.1,-.08),(-.16+k*.1,-.28)],.026),w([(.10+k*.1,-.08),(.10+k*.1,-.28)],.026)) for k in(0,1)]
        if s=='ele': e(-.05,.02,.2,1.15,.85); e(.19,.08,.11); w([(.27,.06),(.31,-.1),(.27,-.24)],.032); [w([(a,-.05),(a,-.28)],.045) for a in(-.18,.06)]; e(.12,.08,.09,.7,1.1)
        if s=='tree': w([(0,-.28),(0,.05)],.04); [e(a,b,.14) for a,b in((-.12,.06),(.12,.06),(0,.18))]
        if s=='sun': e(0,0,.14); [w([(.18*math.cos(a),.18*math.sin(a)),(.28*math.cos(a),.28*math.sin(a))],.02) for a in [k*.785 for k in range(8)]]
    for i in range(26): u=i/25; tubo; caja(-8+16*u,3.6,4.2-.7*4*u*(1-u),.32,.02,.34,mat(['#ff9933','#ffffff','#2f8f4e'][i%3],.9),None,.01)
    tubo([(-8+16*i/20,3.6,4.38-.7*4*(i/20)*(1-i/20)) for i in range(21)],.015,mat('#5a4a3a',.9)); [cil(a,3.6,0,.08,4.5,mat('#8a5a30',.7),None,12) for a in(-8,8)]; baniano(-12.5,12,8,None,3); arbol(13,14,7,'#4f9a3e',None,4); [palmera(16+i*4,20,9,None,i) for i in range(3)]
    return dict(c=CB(w=(0,-8.8,2.6,0,5,2.2,26),D=((0,-1.0,1.8),(0,2.4,1.38),26)),fly=[((-18,-16,14),(0,8,1),24),((-6,-13,6),(0,6,1.5),25),((0,-8.8,2.6),(0,5,2.2),26)])
def rocket(v=''):
    hf=lambda x,y:.05*ruido(x,y*1.2)-(1.0*ss((y-30)/8) if y>30 else 0); terreno(hf,mat('#e2cb98',.95,bump=.5,esc=8,var=.10)); suelo(magua('#2a93b0',.07,.9,.4),-150,150,32,170,-.5); luzdia(.8,-.75,3.8,(1,.93,.78),'#3a9ae8','#eaf6f4')
    W_=mat('#f6f0e2',.6,bump=.08); T_=mat('#b5563a',.85,bump=.5,esc=14)
    AN={}
    # iglesia de pueblo
    q=vac(-8.5,12); caja(0,2,2.4,5.4,8,4.8,W_,q); malla([(-3.0,-2.3,4.7),(3.0,-2.3,4.7),(0,-2.3,7.0),(-3.0,6.3,4.7),(3.0,6.3,4.7),(0,6.3,7.0)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],T_,q); caja(0,-2.1,3.6,3.6,.7,7.2,W_,q); caja(0,-2.1,8,2.0,.7,1.8,W_,q); malla([(-1.1,-2.5,8.9),(1.1,-2.5,8.9),(1.1,-1.7,8.9),(-1.1,-1.7,8.9),(0,-2.1,10.2)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],T_,q); caja(0,-2.5,1.4,1.3,.1,2.6,mat('#5a3a22',.8),q); esf(0,-2.5,5.2,.5,mat('#7fb8d0',.3,co=.5),q,(1,.2,1))
    # lanzador con cohete
    I=mat('#c4382f',.5,me=.3); L=vac(5.6,9.5); caja(0,0,.15,4,4,.3,mat('#a8a8a4',.9,bump=.2),L); 
    for z in range(9): [caja(a*.55,b*.55,.8+z*.95,.09,.09,.95,I,L) for a in(-1,1) for b in(.4,1.6)]; [caja(0,b*.55,1.25+z*.95,1.5,.06,.06,I,L,.01,ry=(.7 if (z+int(b))%2 else -.7)) for b in(.4,1.6)]; [caja(0,b*.55,.8+z*.95+.45,1.15,.06,.06,I,L) for b in(.4,1.6)]
    C=vac(0,-.35,.4,L); torno([(.32,.3),(.32,3.4),(.24,3.8),(.24,7.2),(.20,7.9),(.02,9.0)],mat('#f8f6f0',.3,co=.5),C,n=32); [torno([(.33,z),(.33,z+.35)],mat(c,.4),C,n=32) for z,c in((1.0,'#ff9933'),(1.75,'#2f8f4e'))]; [caja(.52*math.cos(a),.52*math.sin(a),.75,.6,.05,.9,mat('#c4382f',.5),C,.02,rz=a) for a in [i*math.pi/2 for i in range(4)]]
    FG=[torno([(.05,0),(.30*k,-.5*k),(.16*k,-1.5*k),(.01,-2.6*k)][::-1],mat(c,.5,em=e),C,0,0,.35,20) for k,c,e in((1.25,'#ff8a1e',9),(.8,'#ffe08a',16))]; HU=[esf(0,0,-9,1,mat('#f4f0ea',1,em=.10,bump=.3,esc=2),None,(1,1,.85),18) for _ in range(46)]; rr=random.Random(4); HP=[(rr.uniform(0,6.28),rr.uniform(.6,1.4),rr.uniform(.6,1.5),rr.uniform(0,1)) for _ in HU]; PF=punto(5.6,9.15,1,0,(1,.7,.35),.5)
    [setattr(f_,'hide_render',True) for f_ in FG]
    def AR(u,t):
        w=max(0,t-.9); h=.4+1.1*w*w*w+.3*w; C.location.z=h; k=t>.35; [(setattr(f_,'hide_render',not k),setattr(f_,'scale',(1,1,1+.25*math.sin(t*61+i*2)))) for i,f_ in enumerate(FG)]; PF.location.z=max(.8,h-.6); PF.data.energy=2600*k
        for o,(a,b,c,d) in zip(HU,HP):
            v=max(0,t-.35-d*2.4); g=min(1,v*2.2); r_=(.7+1.9*(1-math.exp(-v*1.1)))*b; o.location=(5.6+r_*math.cos(a)*1.5,9.15+r_*math.sin(a),.35+.55*v*c) if v>0 else (0,0,-9); o.scale=[max(.001,g*(.45+.42*v)*c)]*3
    # carro de bueyes con satélite
    if v=='cart': 
        k=vac(-.4,4.2); carro(0,0,1.15,k,0,False); [buey(3.0,b,1.0,k,0,c) for b,c in((-.55,'#f0e9de'),(.65,'#e4d6c2'))]; caja(0,0,2.0,1.7,1.7,1.7,mat('#e3b34d',.28,me=.85,bump=.5,esc=6),k,.05); [caja(s*2.0,0,2.3,1.9,.06,1.1,mat('#23407a',.2,co=.7),k,.02) for s in(-1,1)]; torno([(.05,0),(.5,.25),(.62,.45),(.55,.42),(.02,.1)],mat('#f4f4f4',.4),k,0,0,2.9,28)
    # bicicleta con morro de cohete
    else:
        k=vac(1.9,1.7); k.rotation_euler=(0,0,-.12); k.scale=(1.05,)*3; N_=mat('#22252e',.4,me=.6); A_=mat('#2f6fb0',.35,co=.5); [rueda(a,0,.52,.52,mat('#c9ced6',.25,me=1),k,14,.03,N_) for a in(-.85,.85)]; [tubo([p,o],.035,A_,k) for p,o in(((-.85,0,.52),(-.25,0,1.15)),((-.25,0,1.15),(.55,0,1.15)),((.55,0,1.15),(0,0,.5)),((0,0,.5),(-.25,0,1.25)),((-.85,0,.52),(0,0,.5)),((.85,0,.52),(.52,0,1.35)))]; caja(-.27,0,1.32,.36,.2,.10,N_,k,.05); tubo([(.40,-.32,1.42),(.55,0,1.42),(.40,.32,1.42)],.03,N_,k); caja(-.95,0,1.12,.75,.5,.05,N_,k); o=torno([(.30,0),(.30,.35),(.20,.75),(.02,1.15)],mat('#f4f2ec',.3,co=.5),k,-1.35,0,1.45,26); o.rotation_euler=(0,math.pi/2,0); torno([(.305,.08),(.305,.2)],mat('#c4382f',.4),k,-1.35,0,1.45,26).rotation_euler=(0,math.pi/2,0)
    [palmera(Q.choice([-1,1])*Q.uniform(12,26),14+i*1.6,Q.uniform(7,11),None,i) for i in range(15)]; [nube(-40+i*20,120,24+Q.uniform(-5,6),5,None,i) for i in range(5)]; hierba(1500,(-13,13),(-3.5,9),hf,'#9ab050'); [barco(a,60,1.2,None,.2,'#8a5a30','#f4e6c4',-.5) for a in(-9,24)]
    return dict(c=CB(w=(0,-9.2,2.6,0,7,3.0,24),D=((3.2,-2,1.6),(5.6,9.3,4.6),24)),an=dict(lanza=(120,lambda u:((1.4,-6.6,1.5),(5.0-.2*u,9.2,2.6+7.5*max(0,u-.32)**1.6),23),AR)),fly=[((-22,-10,17),(2,14,2),24),((-8,-13,8),(1,10,3),24),((0,-9.2,2.6),(0,7,3.0),24)])
def stadium(v=''):
    hf=lambda x,y:0; suelo(mat('#5fb044',.95,bump=.4,esc=9,var=.12)); luzdia(.7,-.6,3.7,(1,.95,.84),'#3f9ae8','#e8f4fa'); [malla([(-60,-10+i*5,.01),(60,-10+i*5,.01),(60,-7.5+i*5,.01),(-60,-7.5+i*5,.01)],[(0,1,2,3)],mat('#6cbf4e',.95,bump=.4,esc=9,var=.12)) for i in range(13)]; malla([(-1.7,-4,.02),(1.7,-4,.02),(1.7,17,.02),(-1.7,17,.02)],[(0,1,2,3)],mat('#d8c08a',.95,bump=.3,esc=10,var=.08)); hierba(4500,(-11,11),(-4,8),hf,'#57a53d',4,(.04,.09))
    M=mat('#e8c98a',.5,co=.3); [cil(a,14,0,.05,1.25,M,None,10) for a in(-.22,0,.22)]; [caja(a,14,1.27,.2,.06,.05,M) for a in(-.11,.11)]
    # bate gigante apoyado
    b=vac(2.9,2.2); b.rotation_euler=(-.18,.10,.2); caja(0,0,1.1,.62,.2,2.1,mat('#e9cf98',.45,co=.4,bump=.1,esc=7),b,.08); cil(0,0,2.1,.09,1.0,mat('#2f5f9a',.7,bump=.4,esc=30),b,16); [cil(0,0,1.6+.1*k,.0,.0,M,b,4) for k in range(0)]
    # gradas
    C=['#e04a3a','#f0c040','#3a7fd0','#f4f4f0','#3aa05a','#e8863a','#7a4fb0','#f2a0b4']; r=random.Random(3); P={c:([],[]) for c in C}
    for f in range(12):
        R_=38+f*1.5; z=1.6+f*1.05; torno([(R_,0),(R_,z),(R_+1.6,z),(R_+1.6,0),(R_,0)],mat('#c9ccd2',.9),None,0,4,0,96); 
        for i in range(150):
            a=math.pi*(i+.5*(f%2))/150; 
            if r.random()<.10: continue
            esf((R_+.7)*math.cos(a),4+(R_+.7)*math.sin(a),z+.45,.42,mat(r.choice(C),.7),None,(1,1,1.1),8)
    torno([(56.5,16),(57,16.4),(46,19),(45.8,18.6),(56.5,16)],mat('#f4f4f2',.6),None,0,4,0,96); [(cil(57*math.cos(a),4+57*math.sin(a),0,.5,30,mat('#d8dce2',.5),None,12),caja(56*math.cos(a),4+56*math.sin(a),31,5,.6,3.4,mat('#fffbe8',.5,em=2.2),None,.1,rz=a+math.pi/2)) for a in(.62,1.2,1.94,2.52)]
    [nube(-60+i*30,110,40+Q.uniform(-5,6),6,None,i) for i in range(5)]
    return dict(c=CB(w=(0,-8.8,2.3,0,8,3.2,25),B=((0,-6,1.0),(0,14,8.0),24)),fly=[((-20,-6,24),(0,16,2),24),((-7,-13,9),(0,12,3),24),((0,-8.8,2.3),(0,8,3.2),25)])
def moon(v=''):
    r=random.Random(9); K=[(r.uniform(-34,34),r.uniform(-6,60),r.uniform(.6,4.5)) for _ in range(70)]
    def hf(x,y):
        z=.18*ruido(x*.5,y*.5)+.05*ruido(x*2.3,y*2.1,1,3)
        for a,b,c in K:
            if abs(a)<6 and b<6: c=min(c,.9)
            d=math.hypot(x-a,y-b)/c
            if d<1.5: z+=c*.16*((d*d-1) if d<1 else .55*math.exp(-(d-1)**2*18)*1.0-.0)
        return z+(4*ss((y-55)/25)*(1+.5*ruido(x*.15,y*.1)) if y>55 else 0)
    terreno(hf,mat('#a9a7a6',.98,bump=.7,esc=9,var=.10),-55,55,-12,95,230); cielo('#010208','#04060f',.15); sol(1.30,-1.05,4.6,(1,.95,.86),.01); area(3,-8,6,0,0,1,60,5,(.6,.75,1)); estrellas(420); [roca(r.uniform(-14,14),r.uniform(3,22),.0,r.uniform(.1,.55),mat('#8f8d8c',.98,bump=.6),i,sub=2) for i in range(34)]
    # Tierra
    m=D.materials.new('T'); m.use_nodes=True; n=m.node_tree; b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED'); im=n.nodes.new('ShaderNodeTexImage'); im.image=D.images.load(os.path.abspath('tierra.jpg')); n.links.new(im.outputs[0],b.inputs['Base Color']); n.links.new(im.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.55; e=esf(-22,88,33,6.5,m,None,(1,1,1),64); e.rotation_euler=(.35,0,math.radians(-168))
    # módulo de aterrizaje
    G=mat('#e8b545',.25,me=.9,bump=.6,esc=5); N_=mat('#c9ced6',.3,me=.8); q=vac(3.6,5.0,hf(3.6,5)+.1); caja(0,0,1.75,2.3,2.0,1.4,G,q,.12); caja(0,0,2.5,2.0,1.7,.12,N_,q); caja(0,-1.05,1.9,1.7,.06,.9,mat('#1f3f86',.2,co=.7),q,.02); [caja(a*1.18,0,1.9,.06,1.5,.9,mat('#1f3f86',.2,co=.7),q,.02) for a in(-1,1)]
    for a in(-1,1):
        for c in(-1,1): tubo([(a*.9,c*.8,1.2),(a*1.6,c*1.4,.12)],.06,N_,q); cil(a*1.6,c*1.4,.0,.28,.10,G,q,20)
    [torno([(.18,0),(.10,.35)],mat('#33363f',.4,me=.7),q,a*.5,0,.72,18) for a in(-1,1)]; malla([(-.42,-1.2,1.1),(.42,-1.2,1.1),(.5,-3.3,.02),(-.5,-3.3,.02)],[(0,1,2,3)],N_,q); torno([(.03,0),(.35,.12),(.4,.3),(.03,.06)],N_,q,.6,.3,2.6,22)
    zq=q.location.z; TF=[torno([(.01,-1.5),(.20,-.8),(.10,0)],mat('#ffd9a0',.5,em=10),q,a*.5,0,.72,16) for a in(-1,1)]; [setattr(f_,'hide_render',True) for f_ in TF]; PV=[esf(0,0,-9,1,mat('#bdbbb8',1),None,(1.2,1.2,.35),14) for _ in range(0)]; pr=random.Random(2); PP=[(pr.uniform(0,6.28),pr.uniform(.5,1.5)) for _ in PV]; PT=punto(3.6,5,1,0,(1,.85,.6),.4)
    def AM(u,t):
        h=6.4*(1-min(1,u/.80))**1.9; q.location.z=zq+h; q.rotation_euler=(.05*math.sin(t*1.7)*(h>.05),.05*math.sin(t*1.3)*(h>.05),0); on=h>.12; [(setattr(f_,'hide_render',not on),setattr(f_,'scale',(1,1,1+.3*math.sin(t*57+i)))) for i,f_ in enumerate(TF)]; PT.location=(3.6,5,zq+h+.2); PT.data.energy=700*on
        for o,(a,b) in zip(PV,PP):
            w=max(0,t-2.2); r_=(.8+2.6*(1-math.exp(-w*.9)))*b; g=ss(w/.6)*(1-ss((t-4.6)/1.2)); o.location=(3.6+r_*math.cos(a),5+r_*math.sin(a),zq+.12) if w>0 and g>.02 else (0,0,-9); o.scale=[max(.001,.55*g*b)*k for k in(1.4,1.4,.4)]
    return dict(an=dict(aluniza=(165,lambda u:((-1.6+1.2*u,-6.4+1.2*u,1.7),(3.0,5,3.6-1.7*ss(u/.8)),26),AM)),c=CB(w=(0,-9.0,2.4,0,6,2.7,25),D=((1.2,-2.4,1.4),(3.6,5,1.9),30)),fly=[((-10,-16,15),(3,10,0),24),((-4,-13,6),(2,8,1),25),((0,-9.0,2.4),(0,6,2.7),25)])
def today(v=''):
    N_=v=='noche'; suelo(mat('#6a6a70',.55 if N_ else .9,bump=.15,esc=8)); (noche(.55,'#0a1034','#3a2f7a',(1.3,.6)) if N_ else luzdia(.85,-.75,3.6,(1,.9,.72),'#3f9ae8','#ffe6c4')); r=random.Random(12); C=['#f2c14e','#e8785a','#6fb8c9','#f0e0c0','#9ac07a','#d98ab0','#7a9ad0','#f29a4a']
    [caja(0,-3+i*2.6,.01,.22,1.3,.03,mat('#f6f3e6',.8),None,0) for i in range(20)]; [caja(s*4.6,18,.08,1.6,56,.22,mat('#c9bfae',.9,bump=.1)) for s in(-1,1)]
    def edif(x,y,w,d,f,c,s):
        q=vac(x,y); caja(0,0,f*1.0+.2,d,w,f*2.0+.4,mat(c,.8,bump=.06,var=.04),q,.05); W2=mat('#ffd27a',.4,em=2.4) if N_ else mat('#38506a',.2,co=.6)
        for k in range(f):
            for j in range(int(w/1.5)): yy=-w/2+1.5*(j+.5); caja(-s*(d/2+.01),yy,.2+k*2+1.2,.08,.8,1.0,(W2 if not N_ or r.random()<.62 else mat('#2a2f4a',.3)) if k else mat(r.choice(['#5a3a22','#2f6f8a','#8a2f2a']),.7),q,.02)
            if k and r.random()<.7: caja(-s*(d/2+.4),0,k*2+.35,.8,w*.75,.12,mat('#e8e0d0',.8),q); caja(-s*(d/2+.78),0,k*2+.75,.06,w*.75,.7,mat(r.choice(C),.7),q)
        malla([(-s*(d/2),-w*.46,2.15),(-s*(d/2),w*.46,2.15),(-s*(d/2+1.15),w*.46,1.8),(-s*(d/2+1.15),-w*.46,1.8)],[(0,1,2,3)],mat(r.choice(['#e04a3a','#2f8f6b','#2f6fb0','#f0a030']),.9),q); cil(0,0,f*2+.4,.5,.9,mat('#22252e',.7),q,18)
    for s in(-1,1):
        y=1.5
        for i in range(9): w=r.choice([4.2,5,5.6]); edif(s*7.6,y+w/2,w,4.2,r.choice([2,3,3,4,5]),r.choice(C),s); y+=w+.25
    for i in range(24): x=-46+i*4; h=r.uniform(16,38); y_=66+r.uniform(-3,9); [caja(x+a*.85,y_-1.75,2+b*2.2,.55,.1,.9,mat('#ffcf80',.4,em=1.8),None,0) for a in(-1,0,1) for b in range(int(h/2.2)-1) if N_ and r.random()<.55]; caja(x,y_,h/2,3.4,3.4,h,mat(r.choice(['#a8c4d8','#8fb0cc','#c4d4e0']),.25,co=.5),None,.1)
    WF=mat('#ffd27a',.4,em=2.2) if N_ else mat('#38506a',.2,co=.6)
    for s in(-1,1):   # primera fachada, la que se ve de frente
        for k in range(1,5):
            for j in range(3): x_=s*(6.3+j*1.35); q_=caja(x_,1.44,k*2+1.0,.78,.10,1.0,WF if not N_ or (j+k)%3 else mat('#2a2f4a',.3),None,.02); caja(x_,1.40,k*2+.42,1.0,.22,.10,mat('#f2ead8',.8),None,.02); caja(x_,1.42,k*2+1.0,.06,.12,1.0,mat('#f2ead8',.8),None,0)
        caja(s*7.6,1.40,1.05,3.2,.12,1.7,mat('#2f8f6b' if s<0 else '#b5452f',.8),None,.03); malla([(s*7.6-1.8,1.45,2.2),(s*7.6+1.8,1.45,2.2),(s*7.6+1.8,.35,1.8),(s*7.6-1.8,.35,1.8)],[(0,1,2,3)],mat('#f0a030' if s<0 else '#2f6fb0',.9))
    for s in(-1,1):   # manzanas de fondo
        for i in range(5):
            for j in range(12):
                x=s*(13.6+i*6.1+r.uniform(-.4,.4)); y=-9+j*6.0+r.uniform(-.4,.4); f=r.choice([2,3,3,4,5,6,7]); w=r.uniform(4.0,4.9); d=r.uniform(4.0,4.8); h=f*2+.4; caja(x,y,h/2,w,d,h,mat(r.choice(C),.8,var=.04),None,.05); caja(x,y,h+.12,w+.2,d+.2,.22,mat('#e8e0d0',.85),None,.03)
                for k in range(f):
                    for u in(-1,0,1):
                        if N_ and r.random()<.45: continue
                        caja(x+u*w*.3,y-d/2-.02,k*2+1.2,.8,.06,1.0,WF,None,0); caja(x-s*(w/2+.02),y+u*d*.3,k*2+1.2,.06,.8,1.0,WF,None,0)
                if r.random()<.6: cil(x+r.uniform(-1,1),y+r.uniform(-1,1),h+.2,.5,.9,mat(r.choice(['#22252e','#e8e8ea','#2f6fb0']),.7),None,14)
                if r.random()<.35: caja(x+.8,y-.6,h+.55,1.5,1.0,.08,mat('#1f3a6a',.15,co=1),None,.02).rotation_euler=(.35,0,0)
        [caja(s*11.0,24,.03,1.3,80,.04,mat('#55565e',.9),None,0)]; [arbol(s*11.0,-7+i*5.2,r.uniform(2.6,3.4),r.choice(['#4f9a3e','#3f8a3a']),None,i+40) for i in range(11)]
    # rickshaws
    def tuk(x,y,rz):
        q=vac(x,y); q.rotation_euler=(0,0,rz); V_=mat('#2f8f4e',.35,co=.5); Y_=mat('#f4c430',.35,co=.5); caja(0,0,.75,1.5,2.2,.8,V_,q,.15); caja(0,.25,1.9,1.45,1.7,.16,Y_,q,.10); [caja(a*.68,b,1.4,.08,.08,1.0,Y_,q) for a in(-1,1) for b in(-.6,1.0)]; caja(0,-.75,1.45,1.3,.06,.8,mat('#9fd0e6',.1,co=.8),q,.03).rotation_euler=(-.2,0,0); esf(0,-1.15,.8,.15,mat('#fff6d8',.3,em=2),q); [rueda(a,b,.32,.32,mat('#22252e',.6),q,6,.14).__setattr__('rotation_euler',(0,0,math.pi/2)) for a,b in((-.7,.7),(.7,.7),(0,-.95))]
    tuk(-2.4,7.5,.1); tuk(2.3,12,-.05+math.pi); tuk(-2.1,18,0)
    for k in range(5):
        y=4+k*7; tubo([(-5.4+10.8*i/20,y,5.6-1.0*4*(i/20)*(1-i/20)) for i in range(21)],.02,mat('#33363f',.8)); [malla([(-5.1+i*.68,y,5.56-1.0*4*((i+.4)/15)*(1-(i+.4)/15)),(-4.65+i*.68,y,5.56-1.0*4*((i+1)/15)*(1-(i+1)/15)),(-4.88+i*.68,y,5.0-1.0*4*((i+.7)/15)*(1-(i+.7)/15))],[(0,1,2)],mat(['#ff9933','#ffffff','#138a3e','#3a7fd0','#f0c040'][i%5],.9)) for i in range(15)]
    [arbol(s*4.6,4+i*9,3.6,'#4f9a3e',None,i) for i in range(4) for s in(-1,1)]; [carro(s*4.3,2.4,.55,None,1.5+s*.3) for s in(-1,1)]; [esf(-6+i*3+r.uniform(-1,1),30+r.uniform(-8,10),14+r.uniform(-3,8),.8,mat(r.choice(C),.5,em=.1),None,(1,.1,1.2),4) for i in range(6 if not N_ else 0)]
    if N_:
        [esf(-5.4+10.8*(i+.5)/26,2.0+k*4.5,5.35-1.1*4*((i+.5)/26)*(1-(i+.5)/26),.085,mat(['#ffb52e','#ff5a7a','#5ad0ff','#7dff8a','#ffe48a'][(i+k)%5],.4,em=9),None,n=10) for k in range(6) for i in range(26)]
        [tubo([(-5.4+10.8*i/20,2.0+k*4.5,5.42-1.1*4*(i/20)*(1-i/20)) for i in range(21)],.015,mat('#22252e',.8)) for k in range(6)]
        D_=mat('#b5633a',.7); F_=mat('#ffb02e',.4,em=14)
        def diya(x,y): torno([(.05,0),(.15,.05),(.17,.10),(.13,.09),(.03,.04)],D_,None,x,y,.0,18); torno([(.02,0),(.045,.05),(.03,.11),(.003,.19)],F_,None,x,y,.09,10)
        [diya(1.75*math.cos(a)*q,1.4+1.05*math.sin(a)*q) for q,n in((1.0,18),(1.45,26)) for a in [2*math.pi*i/n for i in range(n)]]; [diya(s*3.75,-1.5+i*.75) for i in range(16) for s in(-1,1)]
        for k,(r1,n,c) in enumerate(((1.30,16,'#ff5a9a'),(1.02,12,'#ffd23a'),(.74,10,'#2fd0c0'),(.46,8,'#ff8a2e'),(.2,6,'#ffffff'))):
            for i in range(n): a=2*math.pi*(i+.5*(k%2))/n; esf(r1*math.cos(a),1.4+r1*.62*math.sin(a),.012,.62*r1*math.pi/n*1.5,mat(c,.8,em=.35),None,(1,.62,.05),14)
        [punto(s*3.2,y,2.6,190,(1,.66,.34),.5) for s in(-1,1) for y in(0,5,11,18)]; punto(0,-1.2,2.8,150,(1,.78,.55),.8); punto(0,1.4,.7,45,(1,.6,.25),.3)
        q=random.Random(21)
        for bx,bz,by,R_,c in((-9,27,72,5.2,'#ff6a8a'),(5,34,80,6.2,'#ffd25a'),(16,25,74,4.6,'#6ad6ff'),(-20,33,82,5.0,'#a07aff'),(-2,22,70,3.2,'#7dff9a')):
            m_=mat(c,.4,em=7)
            for i in range(64):
                a=q.uniform(0,6.283); w=math.acos(q.uniform(-1,1)); dx,dz=math.sin(w)*math.cos(a),math.cos(w); 
                for g_ in(.55,.7,.84,.95,1.03): esf(bx+R_*g_*dx,by,bz+R_*g_*dz-.5*g_*g_,.05+.10*g_,m_,None,n=6)
    return dict(c=CB(w=(0,-8.8,2.4,0,9,2.6,25)),fly=[((-3,-20,26),(0,26,2),24),((-3,-14,10),(0,16,2),25),((0,-8.8,2.4),(0,9,2.6),25)])

def metro(v=''):
    r=random.Random(8); suelo(mat('#c9c2b4',.85,bump=.10,esc=6,var=.05)); luzdia(.80,-.7,3.7,(1,.93,.78),'#3a94e6','#ffeccf')
    [caja(-14+i*2.0,y,.012,1.94,1.94,.02,mat(['#d8d0c0','#cfc6b4','#e2dac8'][(i+int(y))%3],.8),None,0) for i in range(15) for y in [-7+2*j for j in range(9)]]
    caja(0,17,.02,90,7.5,.04,mat('#55565e',.9,bump=.15,esc=8),None,0); [caja(-40+i*4,17,.05,1.8,.2,.03,mat('#f6f3e6',.8),None,0) for i in range(21)]
    # viaducto
    H_=mat('#d9d6cd',.75,bump=.08); [ (cil(-36+i*9,12,0,.75,5.2,H_,None,28), malla([(-37.6+i*9,10.6,5.1),(-34.4+i*9,10.6,5.1),(-34.4+i*9,13.4,5.1),(-37.6+i*9,13.4,5.1),(-36.7+i*9,11.3,4.2),(-35.3+i*9,11.3,4.2),(-35.3+i*9,12.7,4.2),(-36.7+i*9,12.7,4.2)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],H_)) for i in range(9)]
    caja(0,12,5.45,90,3.4,.7,H_,None,.05); [caja(0,12+s*1.65,6.05,90,.14,.6,mat('#c9c5ba',.8),None,.03) for s in(-1,1)]; caja(0,10.27,5.45,90,.04,.18,mat('#e0452f',.6),None,0)
    # tren
    T=vac(0,12,5.85); B_=mat('#e9ecf0',.22,me=.35,co=.6); V_=mat('#16202e',.08,co=1); R_=mat('#d8322e',.35,co=.6)
    for k in range(6):
        q=vac(-19.5+k*7.9,0,0,T); caja(0,0,1.35,7.6,2.3,2.2,B_,q,.22); caja(0,-1.16,1.65,7.0,.05,.75,V_,q,.02); caja(0,-1.165,.95,7.6,.05,.20,R_,q,.01); caja(0,-1.165,2.2,7.6,.05,.10,mat('#ff9933',.4),q,.01)
        [caja(a,-1.18,1.35,1.05,.05,1.6,mat('#cfd5dc',.3,me=.5),q,.02) for a in(-2.1,0,2.1)]; [caja(a+b*.26,-1.21,1.65,.40,.03,.7,V_,q,.02) for a in(-2.1,0,2.1) for b in(-1,1)]; caja(0,0,2.55,6.6,1.6,.2,mat('#aeb4bd',.5),q,.05)
    c=vac(23.72,0,0,T); malla([(0,-1.12,.3),(0,1.12,.3),(0,1.12,2.4),(0,-1.12,2.4),(1.5,-.8,.35),(1.5,.8,.35),(.7,.8,2.3),(.7,-.8,2.3)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],B_,c,bis=.08); malla([(1.28,-.70,1.15),(1.28,.70,1.15),(.86,.70,2.1),(.86,-.70,2.1)],[(0,1,2,3)],V_,c).location=(.06,0,0); [esf(1.45,s*.55,.72,.12,mat('#fff6d8',.3,em=9),c,n=12) for s in(-1,1)]
    # torres de cristal
    for i in range(26):
        x=-46+i*3.7+r.uniform(-.8,.8); y=r.choice([24,30,38,48])+r.uniform(-2,2); h=r.uniform(12,30)*(1+.012*y); w=r.uniform(3.0,4.6); g=mat(r.choice(['#7fb4d6','#9cc6dc','#5f96c0','#b8d4e2','#d9c39a','#e0a878']),.12,co=.8,me=.25); caja(x,y,h/2,w,w,h,g,None,.08)
        [caja(x,y-w/2-.02,1.2+k*1.5,w*.94,.06,.18,mat('#eef2f4',.6),None,0) for k in range(int(h/1.5))]; [caja(x+a*w*.31,y-w/2-.03,h/2,.10,.06,h*.98,mat('#eef2f4',.6),None,0) for a in(-1,0,1)]; caja(x,y,h+.4,w*.5,w*.5,.8,mat('#c9ccd2',.7))
        if r.random()<.3: cil(x,y,h+.8,.06,3.5,mat('#c4382f',.5),None,8)
    # plaza: árboles, farolas, parterres, coches
    [arbol(x,y,r.uniform(3.2,4.4),r.choice(['#4c9a3a','#5fae40','#3f8a3a']),None,i) for i,(x,y) in enumerate([(-9.5,7.5),(-6.2,8.6),(6.4,8.4),(9.8,7.4),(13.5,8.2),(-13.6,8.4)])]; [ (caja(x,8.4,.25,4.6,1.4,.5,mat('#b9a98c',.8),None,.06),flores(Q,(x-2.1,x+2.1),(7.9,8.9),0)) for x in(-7.8,8.0)]
    for x in(-4.6,4.6,-11.2,11.2): cil(x,5.6,0,.07,3.6,mat('#2f3a46',.5,me=.5),None,12); esf(x,5.6,3.7,.22,mat('#fff3cf',.4,em=1.2),None,n=18)
    def coche(x,y,c,d): q=vac(x,y); q.rotation_euler=(0,0,0 if d>0 else math.pi); caja(0,0,.62,3.0,1.45,.62,mat(c,.25,co=.9),q,.18); caja(-.15,0,1.12,1.6,1.25,.55,V_,q,.16); caja(-.15,0,1.42,1.3,1.15,.08,mat(c,.25,co=.9),q,.04); [cil(a,b*.70-.06,.32,.32,.12,mat('#1b1d24',.7),q,18).__setattr__('rotation_euler',(math.pi/2,0,0)) for a in(-.95,.95) for b in(-1,1)]; esf(1.48,.45,.65,.10,mat('#fff6d8',.3,em=3),q,n=10); esf(1.48,-.45,.65,.10,mat('#fff6d8',.3,em=3),q,n=10); return q
    K=[(coche(x,15.6 if d>0 else 18.4,c,d),x,d) for x,c,d in((-16,'#e8e8ea',1),(-7,'#d8322e',1),(3,'#2f6fb0',1),(12,'#f4c430',-1),(1,'#2f8f4e',-1),(-11,'#e8e8ea',-1))]
    [nube(-60+i*24,150,48+r.uniform(-6,8),7,None,i) for i in range(6)]
    def PA(u,t): T.location.x=-30+30*u*1.35; [setattr(k.location,'x',x+d*4.2*t) for k,x,d in K]
    T.location.x=-4
    return dict(c=CB(w=(0,-9.0,1.7,0,8,4.2,25)),an=dict(pasa=(90,lambda u:((-.9+1.5*u,-9.0,1.5),(-.35+1.1*u,8,4.3),25),PA)))
TODOS=['river','cave','indus','village','camp','pillar','port','stars','ellora:0','ellora:1','ellora:2','ellora:3','sea','tanjore','mint','well','hampi','port:dagama','court','taj:1','taj:2','taj:3','fort','fort:jhansi','office','office:night','train','cinema','beach','desk','station','vote','rocket','rocket:cart','stadium','moon','today','today:noche','metro']
def monta(n): a,_,v=n.partition(':'); return globals()[a](v)
