import sys
SC=sys.argv.pop(1)
from vivo import *
BY={l['id']:l for l in LN}; A=lambda k,d=0: BY[k]['a']+d; Z=lambda k,d=0: BY[k]['b']+d
q=random.Random(8); T=0
def quien(t): return next((l for l in LN if l['a']-.1<=t<l['b']+.1),None)
def mira_a(x,xs,f=.35): return cl((xs-x)*f,-1,1)
ma=mat('#a9632f',.5,co=.3,bump=.2,esc=8); W_=mat('#f6efe0',.55,co=.2); RJ=mat('#d8343c',.5,co=.3); mo=mat('#e0b050',.3,me=.9); loza=mat('#ffffff',.2,co=.8)
def gorro_lana(col,bor='#ffffff'):
    def f(p): v=vac(0,0,.10,p); torno([(.90,.42),(.94,.52),(.90,.66)],mat(bor,.9,bump=.6,esc=30),v,n=48); torno([(.86,.60),(.74,.88),(.48,1.08),(.02,1.16)],mat(col,.9,bump=.5,esc=26),v,n=48); esf(0,0,1.24,.17,mat(bor,.95,bump=.8,esc=20),v); v.rotation_euler=(-.10,0,0); return v
    return f
def chef(p): v=vac(0,.02,.02,p); torno([(.64,.70),(.66,1.12),(.62,1.14)],W_,v,n=40); [esf(.42*math.cos(a),.42*math.sin(a),1.28,.36,W_,v,n=20) for a in [k*1.2566 for k in range(5)]]; esf(0,0,1.40,.42,W_,v,n=20); return v
def sombrero_au(p): v=vac(0,.02,.04,p); m=mat('#9a6a3a',.7,bump=.2,esc=14); torno([(1.12,.66),(1.16,.70),(1.08,.72),(.62,.74),(.56,1.06),(.50,1.12),(.02,1.10)],m,v,n=56); torno([(.63,.75),(.60,.88)],mat('#4a2f1a',.6),v,n=56); return v
def corazon(col='#ff5a7a',p=None):
    g=vac(0,0,0,p); m=mat(col,.35,co=.6,em=.25); [esf(s*.055,0,.03,.085,m,g,(1,.6,1),18) for s in(-1,1)]; o=caja(0,0,-.035,.150,.09,.150,m,g,.02); o.rotation_euler=(0,math.pi/4,0); return g
def esconde(o): o.location=(0,0,-40)
H=range
if SC=='bus':
    m_=mat('#eef4ff',.8,bump=.35,esc=2.2,var=.05); n=70; v=[]
    hg=lambda x,y:.10*math.sin(x*.5+1)*math.cos(y*.4)*ss((y-3)/3)+1.6*ss((y-9)/14)*(1+.5*math.sin(x*.2))
    for j in H(n):
        for i in H(n): x,y=-32+64*i/(n-1),-9+50*j/(n-1); v.append((x,y,hg(x,y)))
    malla(v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in H(n-1) for i in H(n-1)],m_,None,True,sub=1)
    caja(0,3.6,.02,64,2.6,.08,mat('#59607a',.7,bump=.3,esc=30,var=.12),None,.02); [caja(-24+i*3,3.6,.065,1.3,.12,.01,mat('#ffd23f',.7),None,0) for i in H(17)]
    nv=mat('#ffffff',.85,bump=.3,esc=12)
    for i in H(34): x=q.uniform(-20,20); y=q.uniform(6.5,20); pino(x,y,q.uniform(3.2,6.2),mat(q.choice(['#2f6b4a','#2a5f55','#3a7a4c']),.9,bump=.4),None,nv,i,z=hg(x,y)-.1)
    # marquesina
    MQ=vac(0,1.25,0); [caja(s*2.5,0,1.35,.10,.10,2.7,mat('#2f77c9',.4,co=.4),MQ,.02) for s in(-1,1)]; caja(0,.0,2.75,5.5,1.5,.14,mat('#2f77c9',.4,co=.4),MQ,.04); caja(0,0,2.90,5.6,1.6,.18,nv,MQ,.08); caja(0,.62,1.45,5.0,.05,2.0,mat('#a9d6f2',.15,co=.9),MQ,0); caja(0,.35,.5,3.6,.45,.10,ma,MQ,.03)
    PS=vac(3.65,.4,0); caja(0,0,1.3,.09,.09,2.6,mat('#555b6b',.4,me=.7),PS,.01); caja(0,-.03,2.75,.85,.10,.85,mat('#ffd23f',.45,co=.4),PS,.08); texto3('BUS',0,-.09,2.77,.38,mat('#17171f',.5),PS,.012)
    cielo('#7fa9e6','#ffe3cf',.75); sol(.95,-.8,2.3,(1,.86,.72)); area(-4,-7,5,0,0,1,300,5,(.95,.96,1)); area(6,-5,4,0,0,1,130,4,(1,.85,.75))
    FI=Pais('fi',.74,gorro_lana('#2b5fb3')); F2=[Pais('fi',.66,gorro_lana('#c8323c')),Pais('fi',.66,gorro_lana('#3b8f6a'))]; ES=Pais('es',.80); FR=Pais('fr',.76,boina); IT=Pais('it',.76)
    COR=[corazon() for _ in H(6)]
    BU=vac(); c1=mat('#e8a02c',.35,co=.7); caja(0,0,1.45,5.4,1.7,2.2,c1,BU,.18); caja(0,-.02,1.95,4.9,1.72,.75,mat('#2a3a55',.15,co=.9),BU,.05); caja(0,-.03,.95,5.42,1.72,.14,W_,BU,.02)
    for s in(-1.6,1.7): o=torno([(.44,-.15),(.46,-.10),(.46,.10),(.44,.15)],mat('#1c1c24',.7),BU,s,-.78,.45,n=28); o.rotation_euler=(math.pi/2,0,0); o=torno([(.2,-.17),(.2,.17)],mat('#c9ced8',.3,me=.8),BU,s,-.80,.45,n=20); o.rotation_euler=(math.pi/2,0,0)
    NI=[(esf(0,0,-9,q.uniform(.012,.03),mat('#ffffff',1,em=.5),None,n=6),q.uniform(-6,6),q.uniform(-4.5,5),q.random()*6,q.uniform(.5,1.0)) for _ in H(230)]
    t0=A('e1'); tE,tF,tG,tH,tI,tJ=[A(k) for k in('e2','e3','e4','e5','e6','e7')]; bes=[tG+.9+.62*k for k in H(4)]
    def pinta(t):
        for o,x,y,f,ve in NI: o.location=(x+.3*math.sin(t*.8+f),y,5.2-((t*ve+f)%5.4))
        ll=ss((t-(tE-.75))/.75); xE=9-7.75*ll; hE=.42*abs(math.sin(math.pi*2*(t-tE+.75)/.75)) if t<tE else .10*abs(math.sin((t-tE)*6))*(t<Z('e2')); des=ss((t-tE+.1)/.35); q_=quien(t); 
        apr=.10*ss((t-tG+.2)/.4)+.05*ss((t-tH)/.3)
        # los otros dos, lejos
        for k,(p,x) in enumerate(zip(F2,(-4.3,4.55))): p.pon((x,-.2),t,fase=2+k*2,op=0,sm=.02,cej=(.1,0),ojo=.8,gira=-.2 if k==0 else .25,mira=(-.6 if k==0 else .6,0) if t<tE else (.9 if k==0 else -.9,.1))
        fj=t<tE-.3
        bz=[max(0,1-abs(t-b)/.16) for b in bes]; ld=sum(b*(1 if k%2 else -1) for k,b in enumerate(bz))
        FI.pon((0,-.45),t,fase=1,incl=.05*ld+(.0 if t<tI else .02*math.sin(t*30)),apl=apr,sm=.05 if fj else -.55,cej=(.05,0) if fj else (.8,-.35),ojo=.82 if fj else (1.22 if t<tI else 1.1),mira=(-.5,0) if fj else (.9,.1) if t<tG else (-.6*(1 if int(t*1.4)%2 else -1),.2) if t<tJ else (.3,.0),gira=-.1 if fj else .18*(t<tG),op=None if q_ and q_['c']=='fi' else 0,w=.24)
        ES.pon((xE,-.55),t,salta=hE,sm=1,cej=(.8,.0),gira=-.42,mira=(-.8,.05),incl=-.16*des+.04*math.sin(t*5),ojo=1.05) if t<tJ else ES.pon((1.6+(t-tJ)*2.6,-.6),t,salta=.3*abs(math.sin(t*7)),sm=1,gira=.7,cej=(.6,0),op=0)
        if t>tG-.7:
            u=ss((t-tG+.7)/.7); xF=-9+7.75*u; B=sum(bz)
            if t<tJ: FR.pon((xF+.10*B,-.62),t,fase=3,salta=.25*abs(math.sin(math.pi*2*u))*(u<1),sm=.9,cej=(.6,.12),ojo=.8 if B<.2 else .1,gira=.42,mira=(.8,.05),incl=.12+.14*B,op=None if B<.3 else 0)
            else: FR.pon((-1.3-(t-tJ)*2.2,-.62),t,salta=.2*abs(math.sin(t*6)),gira=-.7,sm=.9,op=0)
        else: FR.fuera()
        for k,b in enumerate(bes):
            u=(t-b)/1.3; o=COR[k]
            if 0<u<1: o.location=(-.45+.25*math.sin(k*2+u*3),-1.25,1.25+1.0*u); o.scale=(max(.01,1.6*mue(u*1.3,1.5,6)*(1-ss((u-.7)/.3))),)*3; o.rotation_euler=(0,.3*math.sin(u*6+k),0)
            else: esconde(o)
        for o in COR[4:]: esconde(o)
        if t>tH-.45: u=ss((t-tH+.45)/.45); IT.pon((-.0+.0,.55),t,z0=.35+5*(1-u) if t<tJ else .0,salta=.16*abs(math.sin(t*8))*(t>tH),sm=1,cej=(.8,.05),gira=.25*math.sin(t*3),fase=4) if t<tJ else IT.pon((1.0+(t-tJ)*3.2,.45),t,salta=.3*abs(math.sin(t*6+1)),sm=1,gira=.7,op=0)
        else: IT.fuera()
        if t>tJ-.2: x=-13+ (t-tJ+.2)*5.2; BU.location=(x,3.4,.06+.02*math.sin(t*25))
        else: BU.location=(-40,3.4,0)
        if t<tE-.75: u=(t-t0)/(tE-t0); camara((-5.0+4.4*u,-7.6+.6*u,1.75),(-3.0+3.0*u,.2,1.15),29,t)
        elif t<tF-.05: u=(t-tE+.75)/2; camara((.6-.2*u,-6.2+.4*u,1.45),(.55,-.3,.95),30,t,vib(t,[(tE,.05)]))
        elif t<tG-.55: u=(t-tF)/1.2; camara((-.25,-3.7+.35*u,1.0),(.10,-.4,.82),38,t)
        elif t<tI-.05: u=(t-tG+.55)/6; camara((0,-5.6+.5*u,1.35),(0,-.3,.98),31,t,vib(t,[(tH,.05)]))
        elif t<tJ-.05: u=(t-tI)/2.2; camara((.0,-3.9+.5*u,1.05),(0,-.4,.85),36,t)
        else: u=(t-tJ)/5; camara((-.3,-7.2-.5*u,1.6),(0,.4,1.15),29,t)
if SC=='pot':
    for i in H(-9,10):
        for j in H(-5,8): caja(i*1.0,j*1.0,-.05,.99,.99,.1,mat('#f1e2c4' if (i+j)%2 else '#c9704a',.25,co=.7,var=.05,esc=3),None,.008)
    caja(0,4.6,3,22,.2,7,mat('#f6d9a0',.8,bump=.08,esc=20),None,.02); 
    for i in H(-10,11):
        for j in H(4): caja(i*.72+(.36 if j%2 else 0),4.47,1.55+j*.38,.70,.06,.36,mat(q.choice(['#ffffff','#fdf6e8','#e8f1f7']),.18,co=.9),None,.02)
    VE=vac(-4.2,4.45,3.6); caja(0,0,0,2.4,.12,2.2,W_,VE,.05); caja(0,-.03,0,2.1,.12,1.9,mat('#9fd8ff',.4,em=1.6),VE,0); caja(0,-.08,0,.08,.10,1.9,W_,VE,.01); caja(0,-.08,0,2.1,.10,.08,W_,VE,.01)
    ES_=vac(2.9,4.3,3.5); caja(0,0,0,3.6,.5,.12,ma,ES_,.03); [torno([(.18,.06),(.20,.10),(.20,.50),(.15,.56)],mat(c,.3,co=.7),ES_,-1.4+.55*k,0,0,n=24) for k,c in enumerate(['#d8343c','#3a8f4c','#ffd23f','#4aa8c9','#e8804c','#f4efe4'])]
    # isla de cocina
    caja(0,.35,.45,5.6,1.7,.9,mat('#3f7f8c',.5,co=.3),None,.05); caja(0,.35,.95,5.9,1.95,.12,mat('#e9dcc4',.25,co=.7,var=.08,esc=5),None,.04); [caja(-1.9+i*1.27,-.52,.48,1.1,.05,.66,mat('#4b93a1',.5,co=.3),None,.03) for i in H(4)]; [esf(-1.9+i*1.27,-.58,.62,.05,mo,None,n=12) for i in H(4)]
    ZE=1.01; torno([(.62,ZE),(.62,ZE+.05)],mat('#1c1c24',.4),None,0,.35,0,n=48); fg=mat('#ff5a10',.5,em=1.6); [esf(.55*math.cos(a),.35+.55*math.sin(a),ZE+.06,.035,fg,None,(1,1,1.7),8) for a in [k*2*math.pi/22 for k in H(22)]]
    ac=mat('#cdd3dc',.22,me=.95); OL=vac(0,.35,ZE+.08); torno([(.52,0),(.56,.04),(.56,.62),(.60,.64),(.60,.67),(.53,.67),(.53,.10)],ac,OL,n=64); torno([(.52,.50),(.02,.50)],mat('#bfe0ea',.08,co=1,bump=.25,esc=12),OL,n=48,tapa=False); [tubo([(s*.56,-.12,.50),(s*.72,-.12,.50),(s*.72,.12,.50),(s*.56,.12,.50)],.03,ac,OL) for s in(-1,1)]
    for x,c in((-2.3,'#d8343c'),(-2.0,'#d8343c'),(2.2,'#3a8f4c')): esf(x,-.1+.2*(x>0),ZE+.17,.17,mat(c,.3,co=.8),None,(1,1,.9),24)
    torno([(.10,ZE),(.12,ZE+.05),(.12,ZE+.42),(.045,ZE+.58),(.045,ZE+.72)],mat('#6f8f2a',.1,co=1),None,2.6,.5,0,n=24)
    pa=mat('#f2cf6b',.5,co=.2); MA=[]
    HZ=[vac(),vac()]; N_=26
    for h,s in zip(HZ,(-1,1)):
        for i in H(N_): a=i*2.399; r=.012+.095*(i/N_)**.5; o=torno([(.011,0),(.011,.80)],pa,h,0,r*math.cos(a),r*math.sin(a),n=6,liso=False); o.rotation_euler=(0,s*math.pi/2,0)
    AS=[(esf(0,0,-9,q.uniform(.012,.028),pa,None,(2.2,.6,.6),8),q.uniform(-1.6,1.6),q.uniform(.8,2.4),q.uniform(-1,1)) for _ in H(40)]
    VP=[esf(0,0,-9,.12,mat('#ffffff',1,em=.35),None,n=12) for _ in H(0)]
    BU_=[esf(0,0,-9,q.uniform(.03,.06),mat('#e6f6fb',.1,co=1),None,n=12) for _ in H(14)]
    CI=esf(0,0,-9,.02,pa,None); FID=torno([(.012,-.4),(.012,.4)],pa,None,0,0,-9,n=8); LG=[esf(0,0,-9,.05,mat('#7cc8ff',.08,co=1),None,(1,1,1.5),14) for _ in H(8)]
    cielo('#ffe9c8','#ffd9a8',.55); area(-4,-6,6.5,0,0,1.3,520,5,(1,.93,.82)); area(5,-4,5,0,0,1,220,4,(.85,.92,1)); area(-3.6,3.6,4,0,0,1,160,2,(1,.95,.85)); punto(0,-.1,1.35,14,(1,.6,.25),.3)
    DE=Pais('de',.82,gafas); IT=Pais('it',.82,chef); tA,tB,tC,tD,tE,tF,tG=[A(k) for k in('f1','f2','f3','f4','f5','f6','f7')]; tS=tD+.10; tK=tE-.05
    def pinta(t):
        # haz de espaguetis
        up=ZE+1.10+.02*math.sin(t*2.3); 
        if t<tS:
            lx=-.0; z=up+.0; y=-.12+.45*ss((t-tB)/.6)
            if t<tB: z=ZE+.95; y=-.25
            tem=.015*math.sin(t*38)*ss((t-tC)/2); 
            for h in HZ: h.location=(0,y,z+tem); h.rotation_euler=(0,0,.08*math.sin(t*1.5))
        else:
            g=(t-tS)*(.28 if t<tK else 1)+(0 if t<tK else (tK-tS)*.28); fa=ss((t-tF+.25)/.5)
            for h,s in zip(HZ,(-1,1)):
                an=.75*(1-math.exp(-g*2.6)); x=s*(.10+.28*(1-math.exp(-g*2))); z=up+.25*math.exp(-g*1.5)*math.sin(min(3.1,g*4))
                h.location=(x*(1-fa)+s*.06*fa,.33,z*(1-fa)+(ZE+.22)*fa); h.rotation_euler=(0,s*(an*(1-fa)-1.28*fa),0)
        for o,vx,vz,vy in AS:
            g=(t-tS)*(.28 if t<tK else 1)+(0 if t<tK else (tK-tS)*.28)
            if 0<g<1.6: o.location=(vx*g,-.1+vy*g*.4,ZE+1.15+vz*g-2.6*g*g); o.rotation_euler=(g*9,g*7,vx)
            else: esconde(o)
        for i,o in enumerate(BU_): f=(t*1.1+i*.37)%1; o.location=(.40*math.cos(i*2.4)*(i/14)**.5,.35+.40*math.sin(i*2.4)*(i/14)**.5,ZE+.56+.05*f); o.scale=(f*(1 if f<.9 else .01)*.05*1.0+.004,)*3
        l=quien(t); hb=l['c'] if l else ''
        gt=t>tS; DE.pon((-1.72+.10*ss((t-tC)/.5),-.55+.15),t,z0=.62,fase=1,salta=.0,gira=.42,mira=(.7,.0) if not (tB<t<tC) else (.6,-.35),sm=.45 if t<tC else .15 if t<tF else .85,cej=(.1,.05) if t<tC else (.5,0),ojo=.95,incl=.05*math.sin(t*1.6),op=None if hb=='de' else 0,cab=.05)
        tr=.02*math.sin(t*44)*(tC<t<tS); x=1.80
        if t<tE-.05: IT.pon((x-.12*ss((t-tC)/3)+tr,-.40),t,z0=.62,fase=3,gira=-.42,mira=(-.8,0),sm=.6 if t<tB+1.2 else -.6,cej=(.3,0) if t<tB+1.2 else (1,-.4),ojo=1. if t<tB+1.2 else 1.25,op=None if hb=='it' else .3*(tS<t),incl=-.06)
        elif t<tG-.15: g=t-tE; IT.pon((x+.05*math.sin(t*50)*math.exp(-g*.5),-.45),t,z0=.62+.12*abs(math.sin(g*5)),fase=3,gira=-.12,mira=(0,.8),sm=-.7,cej=(1,-.55),ojo=1.28,op=max(.75,env('it',t)) if t<Z('f5') else .2,cab=-.28,w=.36)
        else: IT.pon((x-.05,-.75),t,z0=.60,fase=3,gira=-.10,mira=(-.2,-.75),sm=-.85,cej=(.2,-.6),ojo=.86,cab=.20,incl=.05*math.sin(t*2.2))
        if t>tG-.15: FID.location=(x-.05,-1.75,ZE+.10+.02*math.sin(t*3)); FID.rotation_euler=(0,1.25,0)
        else: esconde(FID)
        for i,o in enumerate(LG):
            f=((t-tE)*1.1+i/8)%1; s=1 if i%2 else -1
            if t>tE+.2: o.location=(x+s*(.34+.15*f*(t<tG)),-1.18-.10*f,z_:=.62+.95-.75*f) if t<tG-.15 else (x-.05+s*(.33+.05*f),-1.50,1.30-.52*f)
            else: esconde(o)
        sac=vib(t,[(tS,.05),(tE,.06),(tE+.4,.05)])
        if t<tB-.05: u=(t-tA)/3; camara((-.6+.5*u,-7.0+.5*u,2.7),(0,.1,1.45),30,t)
        elif t<tC-.05: u=(t-tB)/3; camara((-.35,-5.2+.35*u,2.15),(-.55,-.1,1.55),31,t)
        elif t<tS-.0: u=ss((t-tC)/(tS-tC)); camara((.45,-4.9+1.55*u,1.95),(.95-.75*u,-.1,1.60+.10*u),33+4*u,t)
        elif t<tK: u=(t-tS)/max(.3,tK-tS); camara((.0+.15*u,-2.9+.1*u,2.15),(0,.3,2.08),36,t,sac)
        elif t<tF-.2: u=(t-tE)/1.5; camara((1.3,-4.3+.9*u,1.55),(1.72,-.4,1.52),33,t,sac)
        elif t<tG-.15: u=(t-tF)/1.5; camara((-.3,-4.7+.2*u,2.3),(-.5,-.1,1.55),31,t)
        else: u=(t-tG)/2.4; camara((1.6,-4.6+.5*u,1.6),(1.72,-.7,1.28),35,t)
if SC=='pig':
    mt=mat('#5b6b86',.4,me=.7,bump=.1,esc=20,var=.08); 
    for i in H(-9,10):
        for j in H(-6,9): caja(i*1.2,j*1.2,-.05,1.18,1.18,.1,mat('#3a4763' if (i+j)%2 else '#46557a',.22,co=.8,var=.04,esc=3),None,.01)
    caja(0,6.2,3.4,26,.3,8,mt,None,.02); [caja(-11+i*2.2,6.0,3.4,.16,.2,8,mat('#8c9bb8',.3,me=.8),None,.03) for i in H(11)]
    # puerta de caja fuerte
    PU=vac(4.9,5.7,2.3); o=torno([(1.75,-.12),(1.8,0),(1.7,.18),(.2,.22)],mat('#c2ccdc',.25,me=.9),PU,n=64); o.rotation_euler=(math.pi/2,0,0); o=torno([(1.95,-.2),(2.05,-.1),(1.95,.05)],mo,PU,n=64); o.rotation_euler=(math.pi/2,0,0); RU=vac(0,-.32,0,PU); [caja(0,0,0,1.5,.08,.10,mo,RU,.03,ry=a) for a in(0,math.pi/3,2*math.pi/3)]; [esf(1.35*math.cos(a),-.22,1.35*math.sin(a),.09,mo,PU,n=12) for a in [k*math.pi/6 for k in H(12)]]
    caja(0,-.2,.55,3.6,1.1,.10,ma,None,.04); [caja(a*1.55,-.2+b*.4,.26,.12,.12,.52,ma,None,.02) for a in(-1,1) for b in(-1,1)]
    ME=vac(); 
    me_=D.meshes; mn=mat('#ffc83a',.25,me=.85,bump=.1,esc=30)
    def moneda(p=None): o=torno([(.11,-.018),(.12,-.012),(.12,.012),(.11,.018)],mn,p,n=20); return o
    MS=[]
    for k in H(5): 
        for j in H(2+k%3): o=moneda(); o.location=(-1.35+.30*(k%3),-.35+.26*(k//3),.62+.038*j); MS.append(o)
    PM=[moneda() for _ in H(3)]
    # hucha
    oro=mat('#ff9fb4',.28,co=.9,var=.03); CE=vac(); esf(0,0,1.15,1.18,oro,CE,(1.12,1.0,.95),64); esf(0,-1.12,1.12,.34,mat('#ff7f9c',.3,co=.8),CE,(1.1,.45,.85),32); [esf(s*.13,-1.30,1.12,.065,mat('#a83a58',.5),CE,(.8,.5,1.2),14) for s in(-1,1)]
    OJ=[]; NEG_=NEG(); bl=mat('#ffffff',.2,co=.6)
    for s in(-1,1): esf(s*.42,-.98,1.55,.17,bl,CE,(1,.5,1.15),24); esf(s*.40,-1.06,1.55,.085,NEG_,CE,(1,.5,1.1),16); esf(s*.62,-.35,2.15,.28,oro,CE,(.75,.35,1.1),20); [torno([(.22,0),(.24,.05),(.26,.5)],oro,CE,s*.58,yy,0,n=24) for yy in(-.45,.5)]
    caja(0,.0,2.265,.55,.10,.05,mat('#5a1a2a',.8),CE,.01); tubo([(1.25,.35,1.35),(1.5,.4,1.5),(1.42,.4,1.75),(1.62,.4,1.8)],.05,oro,CE)
    CH=vac(0,0,2.18,CE); torno([(.20,0),(.18,.03)],mo,CH,n=20)
    BN=vac(0,-1.0,.72,CE); 
    LL=[(moneda(),q.uniform(0,6.28),q.uniform(1.0,3.6),q.uniform(2.5,5.5),q.uniform(0,.9),q.uniform(3,14)) for _ in H(150)]
    POL=[esf(0,0,-9,.18,mat('#d9d2c6',1,em=.1),None,n=12) for _ in H(14)]
    cielo('#2a3a66','#5a6fa8',.7); area(-4,-6,6.5,0,0,1.2,560,4,(1,.92,.8)); area(5,-5,5,0,0,1,260,4,(.75,.85,1)); area(0,2,7,0,1,0,300,3,(1,.86,.6))
    NO=Pais('no',.78,gorro_lana('#c8323c')); PT=Pais('pt',.76); CHZ=Pais('ch',.78); hA,hB,hC,hD,hE,hF,hG,hH,hI,hJ=[A('h%d'%k) for k in H(1,11)]; tC=Z('h3')+.12; tR=hE+.35
    def pinta(t):
        l=quien(t); hb=l['c'] if l else ''
        for k,o in enumerate(PM):
            u=(t-hB-.35-.28*k)/.45; o.location=(-1.75+1.1*cl(u),-.75+.35*cl(u),.95+.9*u*(1-u)*(0<u<1)-(.33*cl(u))+.04*k*0+.62*0) if u>0 else (0,0,-9); 
            if u>=1: o.location=(-.45+.02*k,-.42,.62+.038*k)
            o.rotation_euler=(8*min(1,max(0,u)),0,0)
        # hucha: cae, se encoge al repartir
        zc=6.5*max(0,1-(t-tC)/.32)**1 if t>tC-.35 else 40; g=t-tC-.32
        s=1.18*(1-.10*math.exp(-5*max(0,g))*math.cos(g*22)*(g>0)); en=ss((t-hG)/.5); s=s*(1-.80*en); jp=.16*abs(math.sin((t-tR)*9))*(tR<t<hG+.6)
        CE.location=(.45*en,2.0-2.35*en,zc+jp+.60*en); CE.scale=(s*(1+.06*(jp>0)*math.sin(t*18)),s,s); CE.rotation_euler=(0,.05*math.sin((t-tR)*18)*(tR<t<hG),.10*math.sin(t*1.2))
        for i,o in enumerate(POL): a=i*.449*1.0*2; u=g/.8; o.location=(1.6*math.cos(a)*(1+1.2*eo(u)),1.7+1.1*math.sin(a)*(1+1.0*eo(u)),.18+.3*u) if 0<u<1 else (0,0,-9); o.scale=(.18*(1-u) if 0<u<1 else .01,)*3
        for o,a,r,vz,d,w in LL:
            u=(t-tR-d*(hG-tR)); 
            if u<=0: esconde(o); continue
            tf=(vz+math.sqrt(vz*vz+4*4.9*2.6))/9.8; uu=min(u,tf); o.location=(r*math.cos(a)*uu/tf*1.4,2.0+r*math.sin(a)*uu/tf-.6*uu/tf,max(.03,2.65+vz*uu-4.9*uu*uu)); o.rotation_euler=(w*uu,w*.7*uu,a) if u<tf else (0,0,a)
        RU.rotation_euler=(0,2.2*ss((t-hJ+.2)/1.4),0)
        # personajes
        f=t>hI-.05
        PT.pon((-2.05,-.95),t,fase=2,sm=.35 if t<hC else .0 if t<hE else .9,cej=(.3,-.3) if t<hC else (.9,.0),ojo=1.0 if t<tC else 1.15,gira=.40 if t<hI else .15,mira=(.5,-.1) if t<tC else (.6,.5) if t<hI else (0,.1),salta=(.55*abs(math.sin((t-hI)*7))) if hI-.05<t<hJ else .03*abs(math.sin(t*4)),op=None if hb=='pt' else 0,incl=.05*math.sin(t*2.5))
        ca=ss((t-hH-1.0)/.45); tem=.018*math.sin(t*46)*(hF-.2<t<hH+1)
        NO.pon((2.0+tem,-.95),t,fase=1,sm=.5 if t<hE else -.6,cej=(.3,.0) if t<hE else (.9,-.45),ojo=1.0 if t<hE else 1.22 if t<hH else .55,gira=-.36 if t<hF-.2 else -.12,mira=(-.6,.1 if t<tC else .4) if t<hF-.2 else (0,.1),incl=1.35*ca,op=None if hb=='no' else 0,tl=0)
        if t>hJ-.12: NO.fuera()
        if t>hJ-.6: CHZ.pon((3.7,1.2),t,fase=4,sm=.1,cej=(-.2,.1),ojo=.7,gira=-.3+.5*math.sin((t-hJ)*1.6)*(t>Z('h10')-.4),mira=(.9*math.sin(t*2.2),0),op=None if hb=='ch' else 0)
        else: CHZ.pon((3.75,1.0),t,fase=4,sm=.2,cej=(.4,-.1),ojo=.9 if t<tC else 1.1,gira=-.35,mira=(-.6,.2),op=0)
        sac=vib(t,[(tC+.32,.16),(tC+.55,.07)])
        if t<hB-.1: u=(t-hA)/4; camara((-1.0+.8*u,-7.6+.5*u,2.5),(0,0,1.25),28,t)
        elif t<hC-.1: u=(t-hB)/2; camara((-1.3,-4.7+.3*u,1.35),(-1.35,-.6,.95),34,t)
        elif t<tC-.22: u=(t-hC)/2; camara((1.6,-4.6+.3*u,1.25),(1.75,-.8,.95),35,t)
        elif t<hF-.12: u=ss((t-tC+.2)/6); camara((-.4+.8*u,-8.2+.7*u,1.9),(0,.6,1.75),27,t,sac)
        elif t<hG-.05: u=(t-hF)/2; camara((1.8,-4.0+.4*u,1.2),(1.95,-.9,.92),37,t)
        elif t<hH-.05: u=(t-hG)/2; camara((.45,-3.7+.5*u,1.45),(.42,-.3,.80),35,t)
        elif t<hI-.1: u=(t-hH)/2; camara((1.7,-5.0+.2*u,1.3),(1.95,-.8,.80),32,t)
        elif t<hJ-.1: u=(t-hI)/2; camara((-1.6,-5.0+.4*u,1.3),(-1.75,-.5,1.10),31,t)
        else: u=(t-hJ)/3; camara((3.3,-3.4+.5*u,1.5),(4.0,2.0,1.30),29,t)
if SC=='stage':
    caja(0,0,-.05,30,30,.1,mat('#14102e',.2,co=.8),None,0); torno([(4.0,0),(4.1,.06),(4.1,.34),(4.0,.38)],mat('#2a1f66',.25,co=.9),None,0,1.6,0,n=80); torno([(4.13,.16),(4.13,.24)],mat('#ff5ad0',.4,em=5),None,0,1.6,0,n=80); torno([(3.0,.381),(3.05,.384)],mat('#4ad0ff',.4,em=2.5),None,0,1.6,0,n=80); torno([(2.2,.381),(2.24,.384)],mat('#ffd23f',.4,em=2),None,0,1.6,0,n=80)
    for i in H(15):
        x=-9.1+i*1.3; h=6.4-.35*abs(i-7); [caja(x,6.8+.05*abs(i-7),.55+j*.55,.95,.12,.42,mat(['#5a3df0','#a03df0','#f03dc0','#3d8df0'][(i+j)%4],.4,em=1.1+.5*((i*3+j*5)%4==0)),None,.05) for j in H(int(h/.55))]
    [tubo([(x0,5.8,0),(x0*.9,5.6,5),(x0*.4,5.4,6.6),(0,5.4,6.9)],.08,mat('#c9ced8',.3,me=.9),None) for x0 in(-7,7)]
    HAZ=[]
    for i in H(6):
        g=vac(-5.5+i*2.2,5.2,7.2); 
        m=D.materials.new('h'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); ou=nt.nodes.new('ShaderNodeOutputMaterial'); mx=nt.nodes.new('ShaderNodeMixShader'); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); em=nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=(*lin(['#ff5ad0','#4ad0ff','#ffd23f','#7a5aff','#ff8a4a','#4affa0'][i]),1); em.inputs[1].default_value=1.6; mx.inputs[0].default_value=.10; nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(em.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],ou.inputs[0])
        torno([(.10,0),(1.05,-8.5)],m,g,n=32,tapa=False); esf(0,0,0,.16,mat('#ffffff',.4,em=6),g); HAZ.append(g)
    MC=vac(-1.35,-.15,.38); torno([(.30,0),(.28,.03),(.03,.05),(.03,1.15)],mat('#30303c',.3,me=.8),MC,n=28); esf(0,-.03,1.24,.12,mat('#50505e',.5,me=.5,bump=.6,esc=60),MC,(1,1,1.2)); 
    PA=vac(3.35,2.6,.38); caja(0,0,2.1,3.5,.16,2.5,mat('#171040',.3,co=.8),PA,.10); caja(0,.02,2.1,3.7,.12,2.7,mat('#ffd23f',.4,em=1.6),PA,.12); tx=mat('#ffffff',.5,em=2.2); T1=texto3('EUROPE',0,-.12,2.75,.62,tx,PA,.02); N0=texto3('0',0,-.12,1.82,1.35,mat('#ff5a7a',.5,em=3),PA,.03); [caja(s*1.2,0,.45,.12,.12,.9,mat('#30303c',.3,me=.8),PA,.02) for s in(-1,1)]
    T2=vac(); texto3('AUSTRALIA',0,-.12,2.75,.52,tx,T2,.02); N12=texto3('12',0,-.12,1.82,1.35,mat('#ffd23f',.5,em=3),T2,.03)
    TR=vac(); cr=mat('#d5efff',.05,co=1,me=.35); torno([(.20,0),(.20,.05),(.05,.08),(.05,.18),(.10,.24),(.13,.50),(.11,.62),(.02,.64)],cr,TR,n=32); 
    PB=[]
    for i in H(16): c=['pl','nl','ie','gr','be','li','is','no'][i%8]; g=vac(-5.6+i*.75,-2.9-.35*(i%2),0); o=esf(0,0,.34,.36,bandera(f'fl/{c}.png'),g,n=32); PB.append((g,i))
    CF=[(caja(0,0,-9,.09,.012,.05,mat(q.choice(CO),.5,em=.3),None,0),q.uniform(-4.5,4.5),q.uniform(-2.5,3.5),q.uniform(0,5),q.uniform(1.0,1.9),q.uniform(3,9)) for _ in H(220)]
    cielo('#0b0a26','#241a5a',.8); area(-3,-6,6,0,0,1,560,4,(1,.88,.95)); area(4,-6,5,1,0,1,300,3,(.75,.85,1)); punto(0,4.5,3,260,(.8,.4,1),1); punto(-6,1,3,160,(1,.35,.8),1); punto(6,1,3,160,(.3,.75,1),1)
    BG=Pais('bg',.80); SE=Pais('se',.76); AU=Pais('au',.80,sombrero_au); kA,kB,kC,kD,kE,kF,kG,kH=[A('k%d'%k) for k in H(1,9)]; tV=Z('k7')-1.0
    def pinta(t):
        l=quien(t); hb=l['c'] if l else ''
        for i,g in enumerate(HAZ): f=1.0 if t<kD or t>tV else .3; g.rotation_euler=(.35+.10*math.sin(t*1.1+i),(.42*math.sin(t*1.5+i*1.1))*f,0)
        for g,i in PB: g.location.z=.16*abs(math.sin(t*4.2+i*1.3))*(t<kD-.1 or t>tV)+0.0
        sol_=t<kB-.05; 
        wv=ss((t-tV)/.5); BG.pon((-.55+.25*math.sin(t*2.1)*(t<kC)-1.35*wv,.55+.3*wv),t,z0=.38,fase=1,salta=.14*abs(math.sin(t*5))*sol_,sm=.95 if sol_ else -.35 if t<kF else .1,cej=(.7,0) if sol_ else (.1,.35) if t<kD else (.4,-.3),ojo=1.05 if sol_ else .92,gira=-.30 if sol_ else .10 if t<kD else .5,mira=(-.3,0) if sol_ else (0,0) if t<kD else (.7,.2),op=(.25+.6*abs(math.sin(t*7+math.sin(t*3)))) if sol_ else None if hb=='bg' else 0,incl=.08*math.sin(t*2.6))
        SE.pon((1.15+.75*wv,.15+.3*wv),t,z0=.38,fase=3,sm=.7 if t<kD else -.5,cej=(.4,0) if t<kD else (.8,-.35),ojo=1. if t<kD else 1.12,gira=.05 if t<kD else .32,mira=(0,0) if t<kD else (.6,.3) if t<kF else (-.5,.1),op=None if hb=='se' else 0,incl=.04*math.sin(t*2))
        ps=mue(t-kE+.05,2.2,6); N0.scale=(max(.01,ps),)*3
        v=t>tV; PA.location=(3.35,2.6,.38); T2.location=(3.35,2.6,.38) if v else (0,0,-30); N0.location.z=1.82 if not v else -30; T1.location.z=2.75 if not v else -30; N12.scale=(max(.01,mue(t-tV-.1,2.2,6)),)*3
        if t>kF-.7:
            u=ss((t-kF+.7)/.7); X=-7+4.9*u if t<kG else -2.1+2.0*ss((t-tV)/.6); win=t>tV
            AU.pon((X,-.25),t,z0=.38*ss((X+4.6)/.8),fase=5,salta=.30*abs(math.sin(math.pi*2*u))*(u<1)+(.35*abs(math.sin((t-tV)*6)) if win else 0),sm=.8,cej=(.6,-.1) if not win else (1,0),ojo=1.05 if not win else 1.15,gira=.35 if not win else 0,mira=(.6,.1) if not win else (0,.2),op=None if hb=='au' else (.5 if win and t<kH else 0),incl=.06*math.sin(t*3)); hh=.35*abs(math.sin((t-tV)*6)) if win else 0
            TR.location=(X+.92,-.55,1.05+hh+1.6*(1-ss((t-tV-.2)/.4))) if win and t>tV+.2 else (0,0,-9); TR.scale=(1.25,)*3
        else: AU.fuera(); esconde(TR)
        for o,x,y,d,ve,w in CF:
            u=(t-tV-d*.25); o.location=(x+.25*math.sin(u*2+d),y,.05+max(0,6.4-u*ve)) if v and u>0 else (0,0,-9); o.rotation_euler=(u*w,u*w*.6,d)
        sac=vib(t,[(kE,.05),(tV+.1,.06)])
        if t<kB-.1: u=(t-kA)/5; camara((-3.0+3.4*u,-8.6+1.2*u,2.7-.5*u),(.6,1.2,2.0),25+2*u,t)
        elif t<kC-.05: u=(t-kB)/1.6; camara((-.55,-3.7+.3*u,1.55),(-.55,.5,1.28),36,t)
        elif t<kD-.05: u=(t-kC)/4; camara((.3-.4*u,-5.6+.3*u,1.9),(.3,.6,1.45),31,t)
        elif t<kF-.65: u=(t-kD)/3; camara((1.5,-5.2+.4*u,1.8),(2.0,1.0,1.85),30,t,sac)
        elif t<kG-.05: u=(t-kF)/2; camara((-1.6,-5.2+.3*u,1.6),(-1.5,.0,1.22),31,t)
        elif t<tV-.03: u=(t-kG)/5; camara((-.2,-7.2+.5*u,2.1),(.4,.8,1.7),27,t)
        else: u=(t-tV)/4; camara((-.9+.3*u,-5.4+.5*u,1.55),(.35,.4,1.62),29,t,sac)
if __name__=='__main__': corre(pinta)
