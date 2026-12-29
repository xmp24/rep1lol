from util import *
K=sys.argv[1]
if K=='3':
    import asa as A
    for c,(p,*_) in A.SITIO.items(): p.fuera()
    A.CH_.fuera(); lejos(A.CRO); lejos(A.LB); lejos(A.LP)
    P0={c:(x,y) for c,(p,x,y,_,k) in A.SITIO.items()}
    fin_decorado(); reparto(**{c:(x,y,.50,-x*.10) for c,(x,y) in P0.items()}); reparto(ch=(2.05,-1.75),cn=(-3.4,-1.6),in_=(-5.0,-.9))
    LB=grupo(libreta); CA=vac(0,0,-90); torno([(.10,0),(.16,.05),(.17,.16),(.06,.22),(.01,.24)],mat('#e0b050',.25,me=1),CA,n=28); torno([(.03,.22),(.03,.46)],mat('#7a4a2a',.5),CA,n=12)
    CR=vac(0,0,-90); mo=mat('#ffc83a',.25,me=.9); torno([(.52,0),(.54,.10),(.52,.20)],mo,CR,n=40); [esf(.53*math.cos(a),.53*math.sin(a),.34,.07,mo,CR,n=10) for a in [i*math.pi/4 for i in range(8)]]; [malla([(.53*math.cos(a-.3),.53*math.sin(a-.3),.18),(.53*math.cos(a+.3),.53*math.sin(a+.3),.18),(.53*math.cos(a),.53*math.sin(a),.34)],[(0,1,2)],mo,CR,bis=.01) for a in [i*math.pi/4 for i in range(8)]]
    RO=grupo(lambda g:[caja(0,0,0,.5,.03,1.4,mat('#fff6e4',.8),g,.01)]+[caja(0,-.02,.55-.09*i,.38,.01,.02,mat('#3a2a20',.6),g,0) for i in range(12)]); 
    GR=vac(0,0,-90); esf(0,0,.12,.10,mat('#5f9a34',.4,co=.5),GR,(1.7,.8,.8),28); [esf(.10+s*.06,-.07,.20,.045,mat('#ffffff',.3,co=.6),GR,n=20) for s in(-1,1)]; [esf(.10+s*.06,-.11,.20,.02,mat('#141019',.3),GR,n=12) for s in(-1,1)]; [tubo([(.10+s*.04,-.02,.22),(.14+s*.10,-.02,.34),(.10+s*.20,-.02,.38)],.007,mat('#3a5a20',.5),GR) for s in(-1,1)]; [tubo([(-.10,s*.05,.10),(-.17,s*.10,.24),(-.22,s*.12,.02)],.014,mat('#3a5a20',.5),GR) for s in(-1,1)]; 0
    PAN=[rot3(s,.42,c,.05) for s,c in(('¡SIESTA!','#ffd23f'),('¡CARNAVAL!','#8aff9a'),('PUNTUALIDAD','#ffffff'),('TACOS','#ff9a5a'))]; UNO=[rot3('1',.8,'#ffd23f',.09) for _ in range(9)]
    UR=vac(0,0,-90); caja(0,0,.42,.9,.7,.84,mat('#2f77c9',.45,co=.4),UR,.05); caja(0,-.02,.86,.5,.1,.03,mat('#101018',.6),UR,0); texto3('VOTO',0,-.37,.45,.24,mat('#ffffff',.6),UR,.01); PV=[caja(0,0,-90,.26,.02,.18,mat('#ffffff',.7),None,.005) for _ in range(12)]
    TA=[]
    for i in range(5):
        g=vac(0,0,-90); N=12; m=mat('#ffc452',.6,bump=.3,esc=20); v=[]; [v.extend([(-.12,.24*math.cos(a),.24*math.sin(a)),(0,.24*math.cos(a)*.98,-.03),(.12,.24*math.cos(a),.24*math.sin(a))]) for a in [math.pi*k/(N-1) for k in range(N)]]; malla(v,[(3*k,3*k+1,3*k+4,3*k+3) for k in range(N-1)]+[(3*k+1,3*k+2,3*k+5,3*k+4) for k in range(N-1)],m,g,True); q=random.Random(i); [esf(q.uniform(-.05,.05),q.uniform(-.17,.17),.10+q.uniform(0,.13),.055,mat(['#5fae3c','#e0392b','#7a3b1e'][j%3],.6),g,n=8) for j in range(11)]; TA.append(g)
    IC=vac(0,0,-90); [caja(-.6+.3*i,0,.0,.24,.05,.02,mat('#ffffff',.5),IC,0) for i in range(5)]
    PC=[rot3(s,.75,c,.09) for s,c in(('2800 M','#ffd23f'),('1 de cada 3','#8ad8ff'))]
    W=[((0,-6.9,2.6),(0,1.5,1.4),25),((-1.2,-6.4,2.2),(-.6,1.6,1.4),28),((1.4,-6.4,2.0),(1.0,1.2,1.3),28)]
    ce=lambda c,**k:('c',c,dict(dist=3.6,lens=40,**k))
    CAM={'c1':((-2.5,-2.9,2.1),(-3.6,.8,1.5),36),'c2':ce('us',off=.2),'c3':ce('gb',off=-.4),'c4':ce('mx',off=.2),'c5':ce('it',off=.7),'c5b':ce('it',off=.7),'c5c':ce('es',off=-.7),'c5d':ce('br',off=-.2),'c5e':((3.0,-1.3,2.1),(3.7,1.0,1.55),34),'c5f':[(0,'w0'),(.2,((-.9,-3.2,1.35),(-1.0,-1.0,1.05),40))],'c5g':ce('mx',off=-.2),'c5h':'w0','c6':[(0,((2.2,-5.6,1.3),(1.9,-1.7,.75),36)),(.5,'w1')],'c7':((-3.0,-5.6,1.35),(-3.45,-1.7,1.0),40),'c8':((-4.4,-5.2,1.35),(-4.9,-1.0,.95),40),'c9':((-3.6,-6.6,1.7),(-3.9,-1.2,1.25),34),'c10':((-2.0,-2.6,2.0),(-2.9,2.0,1.5),36),'c11':((3.0,-1.3,2.1),(3.7,1.0,1.55),34),'c12':((-1.9,-2.2,2.0),(-2.9,2.0,1.45),42),'c13':[(0,'w0'),(.45,((.3,-6.3,1.7),(.2,1.6,1.5),27))],'c14':((1.7,-4.8,1.1),(1.95,-1.75,.72),44),'c15':ce('es',off=-.7),'c16':'w1','c17':((0,-7.2,3.4),(0,1.6,1.3),25)}
    def FX(c,t,w):
        if c=='ch' and t<T0('c6')-.2 and not en(t,'c5f'): w['x']=.4
        if (c in('cn','in') and t<T0('c6')-.12) or (c=='ch' and t<T0('c5f')-.12) or (c in('cn','in','ch') and (T0('c10')-.12<t<T0('c13')-.12 or T0('c15')-.12<t<T0('c16')-.12)): w['oculto']=True
        if T0('c5b')-.1<t<T1('c5h') and ACT[c].z0 and c!='de' and not en(t,'c5e','c5f'): w['salta']+=.08*abs(math.sin(t*6+ACT[c].f*3)); w['sm']=max(w['sm'],.6)
        if c=='fr' and en(t,'c10','c12'): w['z']=.55
        if c=='es' and (en(t,'c5c') or en(t,'c15')): w['z']=.50
        if en(t,'c5f') and c!='ch': w.update(sm=-.1,ojo=.7,op=0,salta=0,incl=0)
        if c=='us' and en(t,'c2'): w['z']=.35*ss((t-T0('c2'))/.4)
        if en(t,'c13') and ACT[c].z0: w['op']=.5*max(0,math.sin(t*9+ACT[c].f*4)); w['cej']=(.1,.3)
    def pinta(t):
        actua(t,K,FX); x,y=ACT['ch'].xt; LB.location=(x-.85,y-.42,.62+.02*math.sin(t*2)) if ACT['ch'].p.g.location.z>-10 else (0,0,-90); LB.rotation_euler=(-.25,.06,.25); 
        g=t-T0('c6'); CA.location=(x+.80,y-.45,1.0+.12*abs(math.sin(g*8))) if -.3<g<3.4 else (0,0,-90); CA.rotation_euler=(math.pi+.0,.5*math.sin(g*16),0)
        x,y=ACT['gb'].xt; CR.location=(x+.0,y-.15,3.05+.06*math.sin(t*3)) if en(t,'c3') else (0,0,-90); CR.rotation_euler=(.15,.1*math.sin(t*3),t)
        x,y=ACT['ar'].xt; RO.location=(x+.15,y-1.25,1.55-.25*ss((t-T0('c1')-1.4)/.8)) if en(t,'c1') else (0,0,-90); RO.rotation_euler=(-.2,.04*math.sin(t*3),-.1); RO.scale=(.8,.8,.35+.65*ss((t-T0('c1')-1.2)/.9))
        for o,(i,c) in zip(PAN,(('c5b','it'),('c5d','br'),('c5e','de'),('c5g','mx'))): x,y=ACT[c].xt; pop(o,t,T0(i)+.25,(x,y-.2,2.62+.45*(c=='br')),.85,T1(i)+.1,(math.pi/2,.06*math.sin(t*5),-x*.05))
        g=t-T0('c5f')-.3; GR.location=(-2.0+1.0*cl(g/1.6),-.95,.935+.22*abs(math.sin(g*6))*(g<1.6)) if 0<g<2.6 else (0,0,-90); GR.scale=(1.5,)*3
        for i,o in enumerate(TA): x,y=ACT['mx'].xt; pop(o,t,T0('c5g')+.5+.12*i,(-.8+.4*i,-.35+.08*(i%2),1.16),.9,T0('c7'))
        g=t-T0('c6')-1.6; UR.location=(.2,-2.1,0) if T0('c6')+1.4<t<T0('c7') or en(t,'c13') else (0,0,-90); UR.scale=(.9,)*3
        for i,o in enumerate(PV): u=((t*.9+i/12)%1); a=i*2.4; o.location=(.2+2.2*math.cos(a)*(1-u),-2.1+.6*math.sin(a)*(1-u),.8+1.8*math.sin(math.pi*(.15+.85*u))) if UR.location.z>-1 else (0,0,-90); o.rotation_euler=(t*5+i,t*3,i)
        pop(PC[0],t,T0('c9')+2.2,(-3.9,-1.9,2.30),.8,T0('c10'),(math.pi/2,0,0)); pop(PC[1],t,T0('c9')+4.6,(-3.9,-2.0,1.95),.62,T0('c10'),(math.pi/2,0,0))
        for i,o in enumerate(UNO): c=list(P0)[i]; x,y=P0[c]; pop(o,t,T0('c13')+2.6+.12*i,(x,y-.3,2.75),.8,T1('c13')+.1,(math.pi/2,.08*math.sin(t*4+i),0))
elif K=='8':   # pasillo eléctrico
    cuarto(17,10,5.4,'#c7d3dc','#6f7f8c',zoc='#ffb52e',mad=False,luz_=(1,.96,.88)); q=random.Random(4); bl=mat('#fbfaf5',.35,co=.5); ne=mat('#17171f',.5)
    HO=[('r',2),('f3',3),('r',3),('f',2),('c',3),('c',2),('v',3),('c',2),('t',3),('r',3),('l',3),('f',3),('c',3),('t',3),('c',2)]
    for i,(tp,n) in enumerate(HO): x=-6.3+(i%5)*3.15; z=1.35+(i//5)*1.2; caja(x,3.55,z,.95,.12,.95,bl,None,.09); [((torno([(.06,-.03),(.06,.03)],ne,None,x+dx,3.47,z+dz,n=16).__setattr__('rotation_euler',(1.57,0,0))) if tp in 'cr' else caja(x+dx,3.48,z+dz,.05 if tp!='l' else .16,.03,.18 if tp!='l' else .05,ne,None,.01,ry=(.5 if dx<0 else -.5) if tp=='v' and dz>-.05 else 0)) for dx,dz in ((-.17,.08),(.17,.08),(0,-.17))[:n]]
    for s in(-1,1): tubo([(s*7.8,3.4,5.2),(s*7.6,3.35,3),(s*7.7,3.3,.6)],.06,mat('#e0392b',.5),None)
    caja(-.4,2.4,.44,11.2,1.5,.88,mat('#8f9ba6',.5,co=.3),None,.04); TT=vac(2.0,.6,0); mesa(0,0,2.0,1.0,.75,'#8a5a34',p=TT)
    fin_decorado(); reparto(co=(-4.4,-.1),gb=(-2.6,.1),ch=(-6.0,.9),it=(-.7,1.2),br=(.4,-.2),es=(4.0,.0),us=(5.9,.5),cn=(-4.75,2.4,.88),cl=(1.62,2.4,.88),jp=(3.9,2.3,.88))
    CG=vac(0,0,-90); caja(0,0,0,.5,.34,.42,bl,CG,.08); [caja(dx,-.24,dz,.06,.16,.10,mat('#d8b04a',.3,me=.9),CG,.01) for dx,dz in((-.11,-.06),(.11,-.06),(0,.10))]; tubo([(0,.1,-.2),(.2,.1,-.6),(.6,.1,-.5),(.8,.1,-.9)],.035,ne,CG)
    TS=vac(0,0,-90); caja(0,0,.32,.95,.55,.6,mat('#c9d0da',.2,me=.8),TS,.12); [caja(0,b,.62,.7,.10,.02,ne,TS,0) for b in(-.12,.12)]; esf(.5,0,.35,.06,ne,TS,(1,1,1),10); AD=[]; 
    for i in range(9): g=vac(0,0,-90); caja(0,0,0,.44-.012*i,.36,.24,mat(['#ffffff','#e0392b','#ffd23f','#2f7fe0','#2a2a33'][i%5],.35,co=.5),g,.05); AD.append(g)
    PT=vac(0,0,-90); caja(0,0,0,.42,.10,.42,mat('#d9964a',.7,bump=.3,esc=14),PT,.05); caja(0,-.05,0,.32,.02,.32,mat('#ffe0a0',.7),PT,.02)
    Q15=rot3('15',1.5,'#ffd23f',.16); CHI=[esf(0,0,-90,.05,mat(['#fff3a0','#8ad8ff'][i%2],.4,em=20),None,n=6) for i in range(40)]; VE=vac(0,0,-90); torno([(.07,0),(.07,.42)],mat('#fff6e4',.6),VE,n=16); esf(0,0,.52,.06,mat('#ffb040',.4,em=6),VE,(1,1,1.8),24); LV=punto(0,-.3,.75,0,(1,.62,.28),.12,VE); FO=punto(4.0,-1.4,1.9,0,(.7,.85,1),.2)
    LUC=[(o,o.data.energy) for o in S.objects if o.type=='LIGHT' and o not in(LV,FO)]; BGN=S.world.node_tree.nodes['Background'] if 'Background' in S.world.node_tree.nodes else next(n for n in S.world.node_tree.nodes if n.type=='BACKGROUND'); F0=BGN.inputs[1].default_value
    ap=T1('g10')+.25
    W=[((0,-9.0,2.6),(0,1.4,1.6),28),((-2.4,-6.8,2.0),(-2.0,1.0,1.3),31),((2.8,-6.6,1.9),(2.4,1.0,1.3),32)]
    CAM={'g1':('d','co','gb',38),'g2':('c','gb',dict(off=-.3)),'g3':((-2.4,-3.6,1.5),(-1.9,-.3,1.15),42),'g4':((0,-7.4,2.7),(0,3,2.5),28),'g5':((-5.6,-3.9,1.4),(-5.9,.8,.8),40),'g6':((-.4,-3.8,1.5),(-.7,1.1,.95),42),'g7':('c','br',dict(off=.3)),'g8':((2.6,-6.2,1.7),(2.3,.4,1.7),34),'g9':('d','es','br',34,6.2),'g10':[(0,((2.6,-6.2,1.7),(2.3,.4,1.7),34)),(.55,'w0')],'g11':((5.6,-4.0,1.5),(5.85,.3,1.05),42),'g12':((-.2,-9.0,2.4),(.2,1.2,1.3),28),'g13':((-4.6,-2.4,2.4),(-4.75,2.3,1.85),40),'g14':((1.5,-2.0,2.5),(1.6,2.2,1.85),40),'g15':((3.7,-2.4,2.1),(3.9,2.2,1.65),40),'g16':((0,-8.4,2.6),(0,1.2,1.3),28)}
    def FX(c,t,w):
        if t>ap: w['ojo']=max(1.0,w['ojo']); 
        if c in('cn','jp','cl') and t<ap: w['mira']=(0,.3)
        if c=='br' and en(t,'g7'): w['incl']=.05; w['x']=-.2
        if ap-.1<t<ap+.6: w['salta']+=.25*abs(math.sin((t-ap)*8)); w['ojo']=1.3
    def pinta(t):
        actua(t,K,FX); osc=t>ap
        for l,e in LUC: l.data.energy=e*(1. if not osc else .035)
        BGN.inputs[1].default_value=F0*(1 if not osc else .26); FO.data.energy=0
        x,y=ACT['gb'].xt; u=ss((t-T0('g2'))/.5); CG.location=(x+.95,y-.6-.4*u*0,.95+.05*math.sin(t*3)) if T0('g2')-.1<t<T0('g4') else (0,0,-90); CG.rotation_euler=(.1,.05*math.sin(t*4),.45*math.sin(t*1.3)); CG.scale=(1.25,)*3
        pop(Q15,t,T0('g4')+.9,(0,1.6,4.35),1.,T0('g5'),(math.pi/2,0,.04*math.sin(t*3)))
        b=T0('g8')-.3; TS.location=(1.45,.55,.80) if t>b else (0,0,-90); 
        for i,g in enumerate(AD): u=(t-b-.5-.28*i)/.25; g.location=(2.55+.03*math.sin(i*1.7)+.05*math.sin(t*2.4)*(i/8)**1.5,.55,.95+.25*i+2.2*(1-cl(u))) if u>0 and t<ap+99 else (0,0,-90); g.rotation_euler=(0,.05*math.sin(t*2.4)*i/8,0)
        g=t-T0('g10')-.2; PT.location=(1.45,.55,1.45+2.0*g-2.6*g*g) if g>0 and 2.0*g-2.6*g*g>-.1 else ((1.45,.55,1.52) if g>0 and not en(t,'g14') else (0,0,-90)); PT.rotation_euler=(0,g*5 if 0<g<.8 else 0,0)
        for i,o in enumerate(CHI): g=t-(T0('g10')+1.6)-.02*i; a=i*2.4; v=1.2+.5*math.sin(i*5); u=g%.55; o.location=(2.55+v*u*math.cos(a)*1.6,.45-.4*u,1.0+.2*(i%9)+v*u*(1+math.sin(a))-3*u*u) if 0<g and t<ap+.25 else (0,0,-90)
        c='us' if t<T0('g12') else None; x,y=ACT['us'].xt; VE.location=(4.9,-1.0,.0) if t>T0('g11')-.3 else (0,0,-90); VE.scale=(1.9,)*3; LV.data.energy=(330+60*math.sin(t*17)+40*math.sin(t*29))*(t>T0('g11')-.3); FO.location=(-1.5,-5.5,3.5); FO.data.energy=540 if osc else 0
    SAC.append((ap,18))
elif K=='9':   # torre del reloj
    cuarto(16,10,8.6,'#8a6a52','#7a5236',zoc='#5a3a26',luz_=(1,.86,.66),e=560); o_=mat('#e0a83a',.3,me=.9); o2=mat('#b8703a',.35,me=.9)
    caja(0,3.4,4.2,6.6,.12,6.6,mat('#cfe8ff',.4,em=1.1),None,.0) if 0 else torno([(3.05,-.10),(3.05,.0)],mat('#fff3d6',.5,em=.75),None,0,3.45,4.3,n=96).__setattr__('rotation_euler',(1.57,0,0)); k=torno([(3.05,-.12),(3.35,-.16),(3.45,.0),(3.35,.12),(3.05,.12)],o_,None,0,3.42,4.3,n=96,tapa=False); k.rotation_euler=(1.57,0,0)
    for i in range(12): a=i*math.pi/6; texto3(str(12 if i==0 else i),2.45*math.sin(a),3.30,4.3+2.45*math.cos(a),.62,mat('#3a2418',.6),None,.03)
    def engr(x,y,z,r,n,m):
        g=vac(x,y,z); k=torno([(r*.55,-.10),(r,-.10),(r,.10),(r*.55,.10)],m,g,n=n*4,liso=False); k.rotation_euler=(1.57,0,0); [caja((r+.08)*math.cos(a),0,(r+.08)*math.sin(a),.20,.2,.16*r/.8,m,g,.02,ry=-a) for a in [i*2*math.pi/n for i in range(n)]]; [caja(0,0,0,.12,.14,r*1.3,m,g,.01,ry=b) for b in(0,1.05,2.1)]; return g
    lampara(-5.2,.4,4.4); lampara(5.2,.4,4.4); fin_decorado()
    EN=[engr(-5.4,3.0,3.4,1.3,18,o2),engr(-6.6,3.1,5.4,.9,12,o_),engr(5.5,3.0,5.0,1.4,18,o_),engr(6.7,3.1,3.0,.8,11,o2),engr(4.3,3.0,1.5,.7,10,o2),engr(-4.2,3.0,1.4,.6,9,o_)]; RA=(1,-1.44,-1,1.75,2,-2.1)
    reparto(in_=(-4.2,.2),cn=(-2.2,-.1),gb=(.2,-.3),jp=(2.4,.1),mx=(4.2,-.1),es=(5.9,.5),de=(-.9,1.6),fr=(1.4,1.7),us=(-3.2,1.7),br=(3.3,1.8)); ACT['uy']=Actor('uy',-6.0,.6)
    AH,AM=vac(0,3.22,4.3),vac(0,3.16,4.3); m=mat('#2a1a14',.4,co=.4); caja(0,0,.72,.17,.05,1.6,m,AH,.03); caja(0,0,1.1,.11,.05,2.3,m,AM,.03); torno([(.2,-.05),(.2,.05)],o_,AM,n=24).rotation_euler=(1.57,0,0)
    CP=vac(0,1.0,7.2); torno([(1.0,-.05),(.86,.12),(.62,.55),(.46,.95),(.16,1.12),(.01,1.14)],o_,CP,n=48); esf(0,0,-.02,.18,o2,CP,n=16)
    N38=rot3('38',1.5,'#ffd23f',.16); SO=vac(0,0,-90); esf(0,0,0,.55,mat('#ffc22e',.4,em=2.2),SO,n=30); [caja(.82*math.cos(a),0,.82*math.sin(a),.34,.08,.12,mat('#ffc22e',.4,em=1.6),SO,.02,ry=-a) for a in [k*math.pi/6 for k in range(12)]]
    CU=vac(0,0,-90); torno([(.10,0),(.30,.08),(.42,.30),(.40,.32),(.02,.22)],mat('#e8604c',.3,co=.7),CU,n=32); torno([(.36,.25),(.01,.26)],mat('#e0a040',.3,co=.4),CU,n=32); VP=[esf(0,0,-90,.09,humo(),None,n=24) for _ in range(5)]; ZZ=[rot3('z',.42-.06*i,'#ffffff',.03) for i in range(6)]
    PA=vac(0,0,-90); torno([(.6,0),(.85,.05),(.84,.08),(.5,.05),(.01,.05)],mat('#2a2a30',.3,me=.5),PA,n=40); torno([(.72,.05),(.70,.12),(.01,.13)],mat('#ffc23f',.7,bump=.5,esc=18),PA,n=36); [esf(.45*math.cos(i*1.26),.45*math.sin(i*1.26),.17,.10,mat('#ff7a4a',.4,co=.5),PA,(1.6,.7,.7),12) for i in range(5)]
    W=[((0,-10.2,2.8),(0,1.6,2.9),27),((-2.6,-7.0,1.9),(-2.2,1,1.4),32),((3.0,-7.0,1.9),(2.8,1,1.4),32)]
    CAM={'h1':((0,-9.6,3.0),(0,2.4,3.2),27),'h2':('c','in',dict(off=.3)),'h3':('c','cn',dict(off=.3)),'h4':((-1.6,-6.0,1.8),(-1.4,1.6,2.2),32),'h5':('c','gb',dict(off=-.3)),'h6':[(0,((0,-8.6,3.4),(0,2.6,3.9),28)),(.55,((0,-9.4,2.6),(0,1.4,3.4),29))],'h7':('c','jp',dict(off=.35)),'h8':('c','mx',dict(off=-.35)),'h9':('c','es',dict(off=-.4)),'h10':((4.4,-5.4,1.8),(5.2,.4,1.1),36),'h11':((0,-9.8,2.6),(0,1.4,2.4),27)}
    cam_=T0('h6')+3.0
    def FX(c,t,w):
        if c in('jp','mx') and t>cam_: w['ojo']=.30 if c=='jp' else .42; w['cab']=.08
        if t>T0('h11') and c in('jp','mx','de','br','us'): w['ojo']=.10; w['op']=.16+.12*math.sin(t*3+ACT[c].f); w['w']=.16; w['cab']=.10
        if c=='es' and t>T0('h10'): w['op']=.4*abs(math.sin(t*8)); w['sm']=.9; w['ojo']=.7; w['mira']=(-.2,-.6)
    def pinta(t):
        actua(t,K,FX)
        for g,r in zip(EN,RA): g.rotation_euler=(0,t*.55*r,0)
        if t<T0('h5'): h=9.8+1.7*math.sin(t*1.1)+(t-T0('h1'))*.35
        elif t<cam_: h=12*ss((t-T0('h5')-.6)/2.0)+0*(1-1)+7.0*(1-ss((t-T0('h5')-.6)/2.0))
        else: h=12+(t-cam_)*.05
        AH.rotation_euler=(0,h*math.pi/6,0); AM.rotation_euler=(0,h*2*math.pi,0)
        g=t-cam_; CP.rotation_euler=(0,.45*math.sin(g*7)*math.exp(-.25*max(0,g)) if g>0 else 0,0)
        pop(N38,t,T0('h1')+1.6,(0,1.2,2.6),1.,T1('h1')+.1,(math.pi/2,0,.04*math.sin(t*3)))
        u=(t-T0('h4'))/(T1('h4')-T0('h4')); SO.location=(-4.4+5.4*ss(u),1.0,2.6+1.5*math.sin(math.pi*(.10+.45*cl(u)))) if T0('h4')-.2<t<T0('h5')-.1 else (0,0,-90); SO.rotation_euler=(0,t*.6,0)
        x,y=ACT['jp'].xt; CU.location=(x-.78,y-.95,.02) if cam_<t<T0('h9') else (0,0,-90)
        for i,o in enumerate(VP): v=(t*.6+i/5)%1; o.location=(x-.78+.10*math.sin(t*2+i*2),y-.95,.40+.8*v) if CU.location.z>-1 else (0,0,-90); o.scale=(.07+.11*v,)*3
        for i,o in enumerate(ZZ):
            c='mx' if i<3 else 'jp'; v=(t*.4+i/3)%1; x,y=ACT[c].xt; on=t>T0('h11') or (c=='mx' and T0('h8')-.6<t<T0('h9')); o.location=(x+.7+.4*v,y-.4,1.5+1.1*v) if on else (0,0,-90); o.scale=(max(.01,math.sin(math.pi*v)),)*3; o.rotation_euler=(math.pi/2,.2*math.sin(t+i),0)
        x,y=ACT['es'].xt; pop(PA,t,T0('h9')+1.3,(x-.15,y-1.35,.10),.95)
    SAC+=[(cam_+.45*i,7) for i in range(4)]
elif K=='11':   # cocina
    cuarto(16,10,5.2,'#f3d9b0','#c0563f',zoc='#2fa090',mad=False,luz_=(1,.90,.74)); q=random.Random(7)
    for i in range(20): caja(-7.4+i*.78,3.5,1.55+.0,.74,.04,.74,mat(['#2fa090','#fff6e4'][i%2],.2,co=.7),None,.02); caja(-7.4+i*.78,3.5,2.3,.74,.04,.74,mat(['#fff6e4','#2fa090'][i%2],.2,co=.7),None,.02)
    for s in(-1,1): caja(s*5.4,3.0,.55,4.6,1.0,1.1,mat('#8a5a34',.5,co=.3,bump=.1),None,.04); caja(s*5.4,2.95,1.14,4.8,1.15,.10,mat('#f4efe4',.25,co=.7),None,.03); caja(s*5.4,3.25,3.7,4.4,.6,.10,mat('#8a5a34',.5),None,.02); [torno([(.16,0),(.2,.05),(.18,.36),(.10,.42),(.11,.48)],mat(q.choice(['#e0a03a','#c0392b','#5f9a44','#f4efe4','#7a5ae0']),.2,co=.7),None,s*5.4-1.8+.6*j,3.2,3.75,n=20) for j in range(7)]
    for j in range(6): z=3.55; caja(-1.6+.64*j,2.9,4.15,.03,.03,.5,mat('#7a7f88',.3,me=.8),None,0); torno([(.02,.0),(.28,.02),(.30,.10),(.27,.05)],mat('#b8703a',.3,me=.9),None,-1.6+.64*j,2.86,3.72,n=24).rotation_euler=(1.57,0,0)
    caja(0,2.9,4.42,4.4,.05,.05,mat('#7a7f88',.3,me=.8),None,0); lampara(-3.4,.6,4.1); lampara(3.4,.6,4.1)
    [caja(s*5.4,1.95,.44,4.4,1.3,.88,mat('#a9713f',.5,co=.3,bump=.1),None,.04) for s in(-1,1)]
    OL=vac(0,1.2,0); torno([(1.9,.25),(2.35,.32),(2.5,.7),(2.5,1.55),(2.62,1.62),(2.55,1.70),(2.38,1.62)],mat('#8a9098',.25,me=.85),OL,n=84); torno([(2.4,1.50),(.01,1.52)],mat('#c8562a',.3,co=.5,bump=.35,esc=4,var=.2),OL,n=72); [tubo([(s*2.5,-.35,1.25),(s*3.0,-.3,1.3),(s*3.0,.3,1.3),(s*2.5,.35,1.25)],.09,mat('#2a2a30',.4),OL) for s in(-1,1)]; [llama(esf(1.9*math.cos(a),1.9*math.sin(a),.16,.24,mat(['#ff4a00','#ff9a00'][i%2],.6,em=.75),OL,(1,1,1.4),20)) for i,a in enumerate([k*.42 for k in range(15)])]; punto(0,-1.2,.35,140,(1,.5,.2),.4)
    fin_decorado(); reparto(it=(-3.7,-.3),br=(-1.85,-1.35),es=(3.7,-.2),mx=(1.75,-1.4),gb=(.0,-1.75),in_=(5.3,.4),us=(-5.4,.3),fr=(-4.4,1.9,.9),ar=(4.5,1.9,.9),cl=(6.4,1.9,.9),ch=(-6.5,1.9,.9),jp=(3.0,2.9,.35))
    def pina(g): torno([(.12,0),(.30,.12),(.34,.35),(.30,.60),(.14,.74)],mat('#f0b030',.6,bump=.9,esc=12,var=.2),g,n=20); [malla([(0,0,.70),(.10*math.cos(a)-.05*math.sin(a),.10*math.sin(a)+.05*math.cos(a),.9),(.34*math.cos(a),.34*math.sin(a),1.15),(.10*math.cos(a)+.05*math.sin(a),.10*math.sin(a)-.05*math.cos(a),.9)],[(0,1,2,3)],mat('#3f9a3c',.6),g) for a in [k*.785 for k in range(8)]]
    PI=grupo(pina); CE=vac(0,0,-90); esf(0,0,.3,.34,mat('#c08050',.35,co=.6,bump=.15,esc=5),CE,(1,1,.95),26); torno([(.10,.55),(.03,.78)],mat('#c08050',.5),CE,n=12); CI=vac(0,0,-90); [esf(0,0,-90,.1,mat('#fff'+'fff',.4),None,n=8) for _ in range(0)]
    CHL=[grupo(lambda g:[tubo([(0,0,.0),(.06,0,-.22),(.02,0,-.45),(-.10,0,-.62)],.075,mat('#e0261a',.2,co=.9),g),tubo([(0,0,.0),(-.02,0,.14)],.03,mat('#3f8a3a',.6),g)]) for _ in range(9)]
    QU=[]; 
    for i in range(6): g=vac(0,0,-90); malla([(-.36,-.18,0),(.36,-.18,0),(0,.42,0),(-.36,-.18,.26),(.36,-.18,.26),(0,.42,.26)],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],mat('#ffc83a',.4,co=.3),g,bis=.03); [esf(-.1+.2*j,-.18,.10+.06*j,.05,mat('#e0a020',.6),g,(1,.4,1),10) for j in range(2)]; QU.append(g)
    CUC=vac(0,0,-90); caja(0,0,1.4,.13,.13,3.0,mat('#a9713f',.6,bump=.2),CUC,.04); esf(0,0,-.1,.36,mat('#a9713f',.6,bump=.2),CUC,(1,.5,1.2),18); VA=[esf(0,0,-90,.22,humo(.26),None,n=28) for _ in range(12)]; FU=[llama(esf(0,0,-90,.16,mat(['#ff4a01','#ff9a01'][i%2],.6,em=.75),None,(1,1,1.4),20)) for i in range(8)]
    ESP=Actor('es',3.7,-.2); ESP.p.c='esx'; TET=vac(0,0,-90); torno([(.20,0),(.36,.12),(.38,.32),(.22,.50),(.10,.54)],mat('#ffffff',.2,co=.8),TET,n=30); esf(0,0,.60,.07,mat('#2347a0',.3,co=.7),TET,n=12); tubo([(.34,0,.20),(.52,0,.28),(.60,0,.48)],.05,mat('#ffffff',.2,co=.8),TET); tubo([(-.34,0,.36),(-.56,0,.36),(-.54,0,.12),(-.34,0,.14)],.035,mat('#ffffff',.2,co=.8),TET); torno([(.385,.22),(.385,.27)],mat('#2347a0',.3),TET,n=30)
    MG=vac(0,0,-90); esf(0,0,.12,.13,mat('#ff7fa6',.6),MG,(1.5,1,.8),16); CS=vac(0,0,-90,MG); CS.location=(0,0,0); torno([(.02,.0),(.22,.03),(.26,.12)],mat('#c9d0da',.25,me=.9),CS,n=24); tubo([(.24,0,.10),(.6,0,.2),(1.0,0,.22)],.035,mat('#c9d0da',.25,me=.9),CS)
    W=[((0,-10.0,3.2),(0,1.0,1.6),28),((-3.0,-7.0,2.4),(-2.2,.6,1.4),32),((3.2,-7.0,2.4),(2.4,.6,1.4),32)]
    CAM={'s1':((.4,-10.4,3.8),(0,1.2,1.6),28),'s2':('c','it',dict(off=.3)),'s3':((-1.4,-5.8,1.9),(-1.6,-1.0,1.15),36),'s4':('c','it',dict(off=-.2,dist=4.2)),'s5':((4.1,-4.8,1.5),(3.9,-.2,1.0),38),'s6':((4.6,-5.6,1.6),(4.5,-.1,1.0),36),'s7':((1.4,-6.0,1.7),(1.5,-1.2,1.1),38),'s8':('c','gb',dict(off=.25,dist=4.4)),'s9':('c','in',dict(off=-.4)),'s10':('c','gb',dict(off=-.25,dist=4.0)),'s11':((-4.4,-5.6,1.8),(-4.6,.4,1.2),36),'s12':((-4.3,-3.8,1.8),(-4.6,1.6,1.0),40),'s13':[(0,'w0'),(.62,((0,-7.4,2.2),(0,.3,1.2),32))],'s14':((4.4,-3.6,1.8),(4.7,1.6,1.05),40),'s15':((6.0,-3.8,1.7),(6.3,1.2,1.0),42),'s16':('c','mx',dict(off=.3)),'s17':'w0','s18':((-5.9,-2.6,2.1),(-6.3,1.8,1.6),42)}
    fuego=T0('s8')-.3
    def FX(c,t,w):
        if c=='in' and T0('s5')-.1<t<T0('s7')-.1: w['oculto']=True
        if c=='gb' and t>fuego and t<T1('s10')+.2: w.update(sm=-.7,cej=(.9,-.5),ojo=1.15); w['x']+=.025*math.sin(t*45); w['op']=.65 if t<fuego+1.2 else w['op']
        if c=='gb' and en(t,'s10'): w['incl']=.35*ss((t-T0('s10')-1.2)/.6); w['ojo']=.6
        if T1('s13')-1.6<t<T0('s14'): w.update(sm=0,op=.0,ojo=.95,incl=0,salta=0,mira=(0,0),cej=(.1,0))
        if c=='es' and en(t,'s5','s6'): w['gira']=.35; w['mira']=(.7,0)
        if t>T0('s17') : w['sm']=max(.8,w['sm']); w['salta']+=.08*abs(math.sin(t*6+ACT[c].f*2))
        if c=='it' and en(t,'s4'): w['op']=.95 if t<T0('s4')+.7 else None; w['salta']+=.3*abs(math.sin((t-T0('s4'))*7))
    def pinta(t):
        actua(t,K,FX); g=t-T0('s3')+1.1; PI.location=(-1.8+.6*cl(g/.9),-1.3+2.0*cl(g/.9),1.6+2.6*g-2.6*g*g) if 0<g<1.15 else (0,0,-90); PI.rotation_euler=(g*6,g*3,0)
        CE.location=(4.72,-1.0,.02+.05*abs(math.sin(t*3))) if T0('s5')-.2<t<T0('s7')-.1 else (0,0,-90); CE.scale=(1.2,)*3
        if en(t,'s6'): ESP.p.pon((5.80,-.25),t,fase=2,gira=-.5,mira=(-.9,0),sm=-.6,cej=(-.4,.5),op=.6*abs(math.sin(t*9)),salta=.10*abs(math.sin(t*7)))
        else: ESP.p.fuera()
        for i,o in enumerate(CHL): g=t-T0('s7')-.4-.12*i; o.location=(1.4+.3*math.sin(i*2.2)-.4*cl(g),-1.3+1.7*cl(g/.7),2.0+1.8*g-3.4*g*g) if 0<g<1.0 else (0,0,-90); o.rotation_euler=(g*7+i,g*4,i)
        for i,o in enumerate(FU): u=(t*2.2+i/8)%1; x,y=ACT['gb'].xt; o.location=(x-.10-1.5*u,y-1.0-.25*u+.05*math.sin(i*2),.52+.10*math.sin(i*2.4)*(1+u)+.10*u) if fuego<t<fuego+1.5 else (0,0,-90); o.scale=(.05+.10*u,.05+.10*u,.07+.13*u)
        for i,o in enumerate(QU): g=t-T0('s11')-.1-.16*i; o.location=(-5.2+ (3.6+.25*i)*cl(g/.9),.2+.9*cl(g/.9),1.6+3.2*g-3.3*g*g) if 0<g<1.05 else (0,0,-90); o.rotation_euler=(g*6,g*5,i)
        a=t*1.9; CUC.location=(.95*math.cos(a),1.2+.7*math.sin(a),1.7); CUC.rotation_euler=(.22*math.sin(a),-.22*math.cos(a),0)
        for i,o in enumerate(VA): u=(t*.28+i/12)%1; o.location=(1.7*math.sin(i*2.4)+.25*math.sin(t+i),1.2+.9*math.cos(i*2.4),1.7+2.7*u); o.scale=(max(.01,(.26+.50*u)*math.sin(math.pi*u)),)*3
        x,y=ACT['gb'].xt; TET.location=(x-.98,y-.75,.75+.08*math.sin(t*2)) if en(t,'s10') else (0,0,-90)
        x,y=ACT['ch'].xt; g=t-T0('s18')-1.6; MG.location=(x-1.0,y-.75,1.35) if t>T0('s18')-.3 else (0,0,-90); [setattr(c.location,'z',.12+(.5*abs(math.sin(g*7))*math.exp(-.5*g) if g>0 else 0)) for c in MG.children if c.type=='MESH' and c.location.z>.05 or c.name.startswith('e')]
    SAC+=[(T0('s4')+.05,14),(T1('s3')+.0,5)]
elif K=='12':   # despacho de detective
    cuarto(14,9,4.8,'#3c4a44','#5a3a26',zoc='#2a1c14',luz_=(1,.72,.42),e=150); [setattr(l.data,'energy',l.data.energy*1.0) for l in S.objects if l.type=='LIGHT']; S.world.node_tree.nodes; 
    ventana(-4.4,2.7,1.8,2.2,col='#5a7ab8',e=1.1,marco='#2a1c14'); [caja(-4.4,3.36,1.75+.17*i,1.8,.05,.05,mat('#c9b890',.7),None,0,rx=.6) for i in range(13)]
    caja(2.6,3.48,2.8,5.0,.08,2.5,mat('#b98a56',.95,bump=.4,esc=30),None,.03); caja(2.6,3.44,2.8,5.2,.04,2.7,mat('#5a3a26',.5),None,.02) if 0 else None
    q=random.Random(3); PP=[]
    for i,c in enumerate(['br','co','ch','ru','cn','in','us','it']): x=.7+(i%4)*1.25; z=3.45-(i//4)*1.25; caja(x,3.40,z,.78,.03,.9,mat('#fff8ea',.7),None,.01,ry=.08*math.sin(i*3)); o=esf(x,3.36,z+.06,.29,bandera(f'fl/{c}.png'),None,(1,.12,1),30); esf(x,3.36,z+.42,.05,mat('#e0261a',.3,co=.6),None,n=10); PP.append((x,3.30,z+.42))
    for a,b in((0,5),(1,6),(2,5),(3,2),(7,4),(0,1),(6,3),(4,1)): tubo([PP[a],PP[b]],.013,mat('#e0261a',.7),None)
    G=vac(-.2,.35,0); mesa(0,0,3.0,1.2,.86,'#5a3622',p=G); caja(0,-.55,.42,2.8,.06,.8,mat('#5a3622',.45,co=.3,bump=.1),G,.03); torno([(.16,0),(.16,.04),(.03,.06),(.03,.55)],mat('#c99a3a',.3,me=.8),G,1.1,.1,.90,n=20); o=torno([(.12,.16),(.36,-.05),(.33,-.05),(.09,.13)],mat('#2f7a5a',.3,co=.8),G,1.1,0,1.55,n=32); punto(.9,.15,1.95,150,(1,.74,.40),.12); esf(1.1,0,1.52,.09,mat('#ffe0a0',.4,em=22),G,n=12); caja(-1.0,.1,.94,.55,.4,.10,mat('#fff6e4',.8),G,.01,rz=.2)
    lampara(0,-.9,4.1,r=.5,e=330); caja(3.2,2.0,.27,2.6,1.9,.54,mat('#5a3622',.5,co=.3),None,.04); silla_(4.9,1.6,.4); caja(-5.6,2.7,1.2,1.2,.9,2.4,mat('#4a5a52',.4,me=.4),None,.04); [caja(-5.6,2.22,.55+.75*i,1.0,.05,.62,mat('#5f7268',.4,me=.4),None,.02) for i in range(3)]
    fin_decorado(); reparto(gb=(-.2,1.45,.60),br=(-1.55,-.9),co=(-4.75,-.1),us=(2.15,-.5),de=(3.85,.0),fr=(5.45,-.3),it=(-6.2,.3),ch=(.25,-1.35),mx=(-3.2,-.6),ru=(3.2,1.8,.55))
    sd=ACT['gb'].p; [setattr(o,'hide_render',True) for o in sd.gorro.children]; so=vac(0,0,.0,sd.h); m=mat('#a98a5a',.9,bump=.4,esc=26); torno([(.80,.58),(.86,.70),(.72,1.0),(.35,1.16),(.02,1.18)],m,so,n=44); [esf(0,s*.78,.62,1,m,so,(.50,.42,.05),24) for s in(-1,1)]; esf(0,0,1.19,.09,mat('#7a5a34',.8),so,n=10); so.rotation_euler=(-.10,0,0)
    LU=vac(0,0,-90); k=torno([(.36,-.03),(.40,-.03),(.40,.03),(.36,.03)],mat('#c99a3a',.3,me=.9),LU,n=48,tapa=False); k.rotation_euler=(1.57,0,0); k=torno([(.35,-.01),(.35,.01)],mat('#dff0ff',.05,co=1),LU,n=36); k.rotation_euler=(1.57,0,0); LU.children[1].active_material=LU.children[1].active_material.copy(); LU.children[1].active_material.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.22; caja(.42,0,-.42,.09,.09,.5,mat('#5a3622',.5),LU,.03,ry=-.78)
    LB=grupo(libreta,1.5); LP=grupo(lapiz,2.2); MI=[esf(0,0,-90,.09,mat('#ff7fa6',.7),None,(1.7,1,.7),12) for _ in range(12)]; HU=vac(0,0,-90); esf(0,0,.10,.30,mat('#ff7fa6',.7,bump=.1),HU,(1.8,1,.45),20)
    LI=vac(0,0,-90); caja(0,0,0,3.6,.05,2.5,mat('#fffdf0',.8),LI,.03); [caja(0,-.03,.79-.36*i,3.3,.005,.012,mat('#9ab8e0',.8),LI,0) for i in range(6)]; [texto3(s,0,-.035,.95-.36*i,.205,mat('#23307a',.7),LI,.003) for i,s in enumerate(('COSAS QUE ECHO DE MENOS','1. Que Italia me explique la pasta','2. Que Francia no me deje','    explicársela yo','3. Los acentos','4. Que me pregunten: ¿Suiza o Suecia?'))]
    W=[((0,-8.4,2.2),(0,.6,1.35),28),((-2.6,-6.2,1.7),(-2.4,.4,1.15),32),((3.0,-6.4,1.7),(3.0,.6,1.2),32)]
    CAM={'v1':((-.7,-3.2,1.9),(-.35,1.1,1.45),36),'v2':((.4,-6.6,2.2),(0,1.2,1.5),32),'v3':('c','br',dict(off=.3)),'v4':('c','co',dict(off=.3)),'v5':[(0,((2.4,-3.2,2.3),(2.6,3.4,2.7),30)),(.5,'w0')],'v6':('c','us',dict(off=-.3)),'v7':('c','de',dict(off=-.3)),'v8':('c','fr',dict(off=-.4)),'v9':('c','it',dict(off=.4)),'v10':[(0,((-.4,-2.6,1.9),(-.2,1.3,1.5),38)),(.55,((.2,-5.4,1.2),(.05,-1.0,.85),40))],'v11':('c','br',dict(off=.2,dist=4.4)),'v12':('c','ch',dict(off=.3,dist=4.4)),'v13':[(0,'w0'),(.55,((0,-6.4,1.7),(0,-2.4,1.62),32))],'v14':((0,-6.2,1.7),(0,-2.4,1.62),32),'v15':('c','it',dict(off=.3)),'v16':'w0','v17':('c','de',dict(off=.3)),'v18':((-.4,-2.9,1.9),(-.2,1.3,1.5),38),'v19':((3.0,-3.8,1.8),(3.2,1.7,1.35),38),'v20':((1.2,-7.8,1.9),(1.6,.9,1.35),30)}
    def FX(c,t,w):
        if c=='ru': w['oculto']=t<T0('v17'); w['z']=.55*ss((t-T0('v19')+.3)/.3)*(t<T0('v20'))
        if c=='ch':
            w['x']=5.2 if t<T0('v10')+1.5 and 0 else 0
            if t>T0('v10')+2 and t<T0('v13'): w.update(sm=-.7,cej=(1,-.5),ojo=1.25); w['x']+=.02*math.sin(t*40)
            if T0('v13')<t<T0('v18'): w.update(sm=-.6,cej=(.5,-.5)); w['mira']=(0,-.8); w['cab']=.1
        if c not in('ch','gb') and T0('v10')+2<t<T0('v13'): w['mira']=(cl(-ACT[c].x*.5,-1,1),0); w['gira']=cl(-ACT[c].x*.10,-.4,.4); w['ojo']=1.1
        if c!='ru' and t>T0('v18')+3.5: w['mira']=(cl((3.2-ACT[c].x)*.5,-1,1),.2)
        if T0('v16')<t<T1('v16'): w['mira']=(.8*math.sin(ACT[c].f*7),-.6); w['cej']=(.5,-.35); w['sm']=-.3
    def pinta(t):
        actua(t,K,FX); x,y=ACT['gb'].xt; LU.location=(x-.62,y-1.0,1.62+.05*math.sin(t*2)) if t<T0('v5') or T0('v17')<t<T0('v19') else (0,0,-90); LU.rotation_euler=(0,.1*math.sin(t*1.5),0)
        for i,o in enumerate(MI): o.location=(-.75+.11*i,.10+.09*((i*5)%3),.98) if t<T0('v17') else (0,0,-90)
        HU.location=(-.45,-.05,.90) if t>=T0('v17') else (0,0,-90); x,y=ACT['ch'].xt; ab=t>T0('v13')+1.2
        LB.location=(x-.85,y-.45,.72) if not ab else (0,0,-90); LB.rotation_euler=(-.2,.05,.2); LP.location=(x+.80,y-.5,.45+.05*math.sin(t*3)) if t<T0('v18') else (0,0,-90); LP.rotation_euler=(.1,.15+.05*math.sin(t*3),0)
        g=T0('v13')+1.6; u=ss((t-g)/.5); LI.location=(0,-2.4,1.62-3.2*(1-u)) if g<t<T0('v15')-.1 else (0,0,-90); LI.rotation_euler=(-.05,.012*math.sin(t*1.3),0); LI.scale=(.92,)*3
elif K=='22':   # plató del noticiero
    studio(); DK=vac(0,.35,0); caja(0,0,.52,4.4,1.0,1.04,mat('#e9ecff',.25,co=.7),DK,.10); caja(0,-.52,.52,3.9,.03,.7,mat('#2f5fd0',.4,em=.5),DK,.05); texto3('NOTICIERO DE TODO',0,-.56,.52,.36,mat('#ffffff',.5,em=.8),DK,.012); caja(0,0,1.07,4.6,1.15,.08,mat('#ffc83a',.35,co=.5),DK,.03)
    MP=vac(5.0,2.6,0); caja(0,0,2.3,3.8,.12,2.5,mat('#12183a',.4),MP,.08); o=D.materials.new('mp'); o.use_nodes=True; n=o.node_tree; b=next(q for q in n.nodes if q.type=='BSDF_PRINCIPLED'); im=n.nodes.new('ShaderNodeTexImage'); im.image=D.images.load(os.path.abspath('fl/_gb.png')); n.links.new(im.outputs[0],b.inputs['Base Color']); n.links.new(im.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.55; me=D.meshes.new('m'); me.from_pydata([(-1.8,-.07,1.4),(1.8,-.07,1.4),(1.8,-.07,3.2),(-1.8,-.07,3.2)],[],[(0,1,2,3)]); u=me.uv_layers.new(); [setattr(u.data[i],'uv',c) for i,c in enumerate(((0,.08),(1,.08),(1,.95),(0,.95)))]; me.materials.append(o); link(D.objects.new('m',me),MP)
    fin_decorado(); reparto(es=(0,1.25,.95),gb=(3.0,.9),ru=(-4.6,.9)); ACT['in']=Actor('in',-1.9,-.9); ACT['br']=Actor('br',0,-1.1); ACT['cl']=Actor('cl',1.9,-.9)
    CB=vac(0,0,ACT['es'].r*0,ACT['es'].p.g); caja(0,-.98,-.72,.10,.05,.34,mat('#c0202e',.6),CB,.02); malla([(0,-1.0,-.52),(-.26,-.98,-.42),(-.26,-.98,-.62)],[(0,1,2)],mat('#c0202e',.6),CB,bis=.01); malla([(0,-1.0,-.52),(.26,-.98,-.62),(.26,-.98,-.42)],[(0,1,2)],mat('#c0202e',.6),CB,bis=.01)
    TL=vac(0,0,-90); caja(0,0,0,3.4,.1,2.0,mat('#12183a',.4),TL,.08); caja(0,-.06,0,3.2,.02,1.8,mat('#ffe9c0',.4,em=.4),TL,.03); SI=esf(0,-.10,.12,.58,mat('#17171f',.8),TL,(1,.12,1),30); texto3('?',0,-.20,.12,.85,mat('#ffffff',.5,em=.6),TL,.01); texto3('SE BUSCA',0,-.09,-.68,.34,mat('#c0202e',.6),TL,.01)
    GA=vac(0,0,-90); og=mat('#ff9a3a',.8,bump=.3,esc=30); esf(0,0,.30,.30,og,GA,(1.4,.8,.9),20); esf(.38,-.02,.55,.22,og,GA,n=20); [malla([(.38+s*.18,0,.66),(.38+s*.05,0,.74),(.38+s*.17,0,.92)],[(0,1,2)],og,GA,bis=.02) for s in(-1,1)]; [esf(.38+s*.08,-.20,.58,.035,mat('#141019',.3),GA,n=8) for s in(-1,1)]; [torno([(.06,0),(.06,.2)],og,GA,dx,dy,0,n=10) for dx in(-.25,.22) for dy in(-.12,.12)]; COLA=tubo([(-.38,0,.35),(-.6,0,.5),(-.55,0,.8),(-.7,0,.95)],.05,og,GA)
    IC=[]
    def nb(g,col='#e8eef8'): [esf(-.22+.22*i,0,.05*(i%2),.17,mat(col,.9,em=.3),g,n=14) for i in range(3)]
    def f_sol(g): esf(0,0,0,.24,mat('#ffc22e',.4,em=2),g,n=20); [caja(.38*math.cos(a),0,.38*math.sin(a),.16,.05,.06,mat('#ffc22e',.4,em=1.5),g,.01,ry=-a) for a in [k*math.pi/4 for k in range(8)]]
    def f_llu(g): nb(g); [caja(-.2+.2*i,0,-.28,.03,.03,.16,mat('#5ab0ff',.3,em=1),g,.01) for i in range(3)]
    def f_nie(g): nb(g); [esf(-.2+.2*i,0,-.28-.06*(i%2),.05,mat('#ffffff',.5,em=1),g,n=8) for i in range(3)]
    def f_hur(g): [tubo([((.05+.05*k)*math.cos(k*.7+b),0,(.05+.05*k)*math.sin(k*.7+b)) for k in range(8)],.04,mat('#b8c8e8',.5,em=.6),g) for b in(0,3.14)]
    IC=[grupo(f_sol),grupo(f_llu),grupo(f_nie),grupo(f_hur),rot3('40°',.5,'#ff7a5a',.04),rot3('-20°',.5,'#8ad8ff',.04)]; POS=((3.9,3.0),(5.0,3.05),(6.1,3.0),(4.0,1.95),(5.05,1.95),(6.1,1.95))
    PG=vac(0,0,-90); torno([(.02,1.45),(.55,1.22),(.95,.88)],mat('#e0392b',.6),PG,n=8,liso=False); caja(0,0,.75,.05,.05,1.5,mat('#2a2230',.5),PG,.01)
    W=[((-.6,-9.4,2.6),(.2,1.0,1.6),30)]
    CAM={'n1':((-.8,-10.0,3.2),(.2,1.2,1.8),30),'n2':((.3,-5.4,1.9),(0,1.0,1.45),36),'n3':((-.9,-6.4,2.0),(-.8,1.2,1.75),34),'n4':('c','ru',dict(off=.3)),'n5':((.2,-4.6,1.8),(0,1.1,1.5),40),'n6':((-.1,-3.8,1.75),(0,1.1,1.5),46),'n7':((.6,-6.4,1.7),(.5,.9,1.35),34),'n8':((-1.7,-5.4,1.2),(-1.9,-.9,.95),42),'n9':((.2,-5.6,1.2),(0,-1.1,.95),42),'n10':((2.1,-5.4,1.2),(1.9,-.9,.95),42),'n11':((.3,-5.2,1.8),(0,1.0,1.45),36),'n12':((3.6,-6.0,1.9),(4.1,1.8,1.7),34),'n13':((-.1,-3.8,1.75),(0,1.1,1.5),46),'n14':((2.7,-3.6,1.4),(3.0,.9,.98),44),'n15':((3.4,-7.4,2.2),(3.6,1.6,1.8),32),'n16':((2.9,-6.8,1.9),(3.1,.8,1.6),36)}
    def FX(c,t,w):
        if c in('in','br','cl'): 
            i={'in':'n8','br':'n9','cl':'n10'}[c]; w['oculto']=not(T0(i)-.4<t<T1('n10')+.4); w['z']=-1.8*(1-ss((t-T0(i)+.35)/.3)); w['salta']+=.1*abs(math.sin(t*6))
        if c=='ru': w['oculto']=not(T0('n4')-.3<t<T1('n4')+.3)
        if c=='es': w['salta']=0; w['incl']*=.5
        if c=='es' and en(t,'n6'): w['mira']=(-.8 if t<T0('n6')+1 else .7,-.4)
        if c=='gb' and t<T0('n11')-.2: w['x']=5
    def pinta(t):
        actua(t,K,FX); pop(TL,t,T0('n3')-.05,(-2.6,1.9,3.0),1.,T0('n5')-.1,(-.05,0,.02*math.sin(t)))
        g=t-T0('n7'); GA.location=(-3.2+1.55*(g-.4),-.35+.35,1.11+.05*abs(math.sin(t*9))) if g>.9 and t<T0('n8')+0 and -3.2+1.55*(g-.4)<2.2 else (0,0,-90); GA.scale=(1.15,)*3
        for i,(o,p) in enumerate(zip(IC,POS)): pop(o,t,T0('n12')+.1+i*(T1('n12')-T0('n12'))/6.2,(p[0],2.42,p[1]),.95,None,(math.pi/2 if i>3 else 0,.1*math.sin(t*3+i),0))
        x,y=ACT['gb'].xt; PG.location=(x-.05,y,1.75) if t>T0('n16')+.3 else (0,0,-90); PG.scale=(1.15,)*3
import motor as MO_
MO_.ESPEJO={'3':(.30,0,4),'8':(.30,0,4),'11':(.26,0,4),'9':(.16,0,5),'12':(.12,0,5)}.get(K)
if K=='8': MO_.ESTADO=lambda t:int(t>ap)
PL=planos(K,CAM,W)
if __name__=='__main__': corre2(PL,pinta,K)
