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

def bigote(p):
    m=mat('#3a2012',.6,bump=.4,esc=40); g=vac(0,0,0,p)
    for s in(-1,1): tubo([(s*.02,-1.03,-.19),(s*.16,-1.06,-.22),(s*.33,-1.01,-.27),(s*.46,-.95,-.20),(s*.50,-.93,-.08)],.052,m,g); esf(s*.16,-1.04,-.215,.092,m,g,(1.5,.6,.75),20); esf(s*.33,-.99,-.25,.066,m,g,(1.4,.6,.75),16)
    return g
def oveja(gorra_=True):
    g=vac(0,0,-60); w=mat('#fbf7ee',.95,bump=.9,esc=16); n=mat('#2b2530',.6,co=.2); r=random.Random(3)
    esf(0,0,.62,.46,w,g,(1.0,1.15,.86),28)
    for i in H(46): a=i*2.399; z=1-2*(i+.5)/46; q_=math.sqrt(1-z*z); esf(.42*q_*math.cos(a),.50*q_*math.sin(a),.62+.36*z,.15+.03*r.random(),w,g,(1,1,1),14)
    PA=[torno([(.055,0),(.06,.05),(.05,.36)],n,g,x,y,0,n=14) for x in(-.22,.22) for y in(-.26,.28)]
    c=vac(0,-.50,.86,g); esf(0,0,0,.27,n,c,(.86,1.05,1.0),28); [esf(s*.30,.05,.07,.11,n,c,(1.3,.5,.6),16) for s in(-1,1)]; [esf(math.cos(a)*.13,.02,.22+math.sin(a)*.05,.10,w,c,(1,1,1),12) for a in(0,1.2,2.1,3.1,4.4)]
    for s in(-1,1): esf(s*.105,-.235,.055,.088,mat('#ffffff',.2,co=.6),c,(1,.55,1.15),18); esf(s*.095,-.285,.045,.040,NEG(),c,(1,.5,1.1),12)
    bo=esf(0,-.272,-.13,.055,mat('#c84a5c',.5),c,(1.3,.35,.5),14)
    if gorra_:
        k=vac(0,.03,.17,c); k.scale=(.30,)*3; v=gorra('#3f5a34')(k); v.location=(0,0,-.55)
        for i in H(3): esf(-.30+.0*i,-.44,.80-.09*i,.030,mo,g,n=8)
    return g,c,bo
def torre(h=2.,m=None,p=None):
    m=m or mat('#8a5f3c',.45,me=.5,co=.2); g=vac(0,0,0,p); w=lambda z:.36*h*(1-z)**2.3*.72+.012*h; Z_=[i/12 for i in H(13)]
    for sx in(-1,1):
        for sy in(-1,1): tubo([(sx*w(z)*.8,sy*w(z)*.8,z*h) for z in Z_],.026*h*.8,m,g)
    for i in H(11):
        a,b=i/12,(i+1)/12
        for s in(-1,1):
            tubo([(-w(a)*.8,s*w(a)*.8,a*h),(w(b)*.8,s*w(b)*.8,b*h)],.009*h,m,g); tubo([(w(a)*.8,s*w(a)*.8,a*h),(-w(b)*.8,s*w(b)*.8,b*h)],.009*h,m,g)
    for z,k in((.20,1.25),(.42,1.35),(.88,2.2)): caja(0,0,z*h,w(z)*1.6*k,w(z)*1.6*k,.030*h,m,g,.005)
    tubo([(0,0,.98*h),(0,0,1.10*h)],.010*h,m,g); return g
def salon(reloj=False):
    for i in H(-9,10):
        for j in H(-6,8): caja(i*1.1,j*1.1,-.05,1.09,1.09,.1,mat('#efe4d2' if (i+j)%2 else '#7d3140',.16,co=.9,var=.06,esc=3),None,.008)
    pw=mat('#33508f',.75,bump=.08,esc=16,var=.04); caja(0,6.4,4,26,.3,9,pw,None,.02); caja(0,6.2,.5,26,.12,1.0,mat('#f2ead9',.4,co=.4),None,.02); caja(0,6.16,1.04,26,.16,.10,mo,None,.02)
    for x in(-7.4,-4.4,4.4,7.4):
        caja(x,6.18,3.7,1.9,.12,4.2,mat('#f2ead9',.4,co=.4),None,.05); caja(x,6.10,3.7,1.55,.08,3.8,mat('#bfe4ff',.4,em=1.5) if not reloj else mat('#1c2c66',.3,em=.8),None,0); caja(x,6.04,3.7,.07,.08,3.8,W_,None,0); [caja(x,6.04,3.7+k,1.55,.08,.07,W_,None,0) for k in(-1.2,0,1.2)]
        for s in(-1,1): torno([(.30,0),(.24,.9),(.26,2.6),(.34,4.6)],mat('#b3263a',.8,bump=.3,esc=10),None,x+s*1.1,5.9,1.3,n=18,on=lambda a,j:.12*math.sin(a*7))
    for x in(-5.9,-2.6,2.6,5.9): torno([(.42,0),(.42,.25),(.28,.35),(.26,5.6),(.42,5.9),(.42,6.2)],mat('#f6f0e4',.25,co=.6,var=.05,esc=4),None,x,5.5,0,n=36)
    # estrellas doradas en arco
    for k in H(12):
        a=k*math.pi/6; z0=5.0 if not reloj else 4.35; R_=1.55 if not reloj else 2.05; o=[(0,0)]; P=[((.21 if i%2==0 else .09)*math.sin(i*math.pi/5),(.21 if i%2==0 else .09)*math.cos(i*math.pi/5)) for i in H(10)]
        malla([(x,-.05,z) for x,z in P]+[(x,.05,z) for x,z in P],[tuple(H(10)),tuple(H(19,9,-1))]+[(i,(i+1)%10,(i+1)%10+10,i+10) for i in H(10)],mo).location=(R_*math.cos(a),6.05,z0+R_*math.sin(a))
    torno([(2.35,0),(2.4,.05),(2.4,.13),(2.3,.16)],mo,None,0,.7,0,n=72); torno([(2.25,.10),(2.25,.19)],mat('#b3263a',.85,bump=.3,esc=30),None,0,.7,0,n=72)
    caja(0,-4,.012,2.2,9,.02,mat('#b3263a',.9,bump=.3,esc=30),None,.005); [caja(s*1.06,-4,.016,.08,9,.02,mo,None,.004) for s in(-1,1)]
if SC=='hall':
    salon()
    cielo('#cfe4ff','#ffe9cf',.7); area(-4,-6,6.5,0,0,1.2,560,5,(1,.94,.85)); area(5,-5,5,0,0,1,240,4,(.85,.92,1)); area(0,4.5,6.5,0,1,1,260,3,(1,.9,.7))
    tp=mat('#c22f46',.7,bump=.25,esc=18)
    TH=vac(0,.55,.19); PZ=[]
    def pz(f,x,y,z,v): g=vac(x,y,z,TH); f(g); PZ.append((g,(x,y,z),v)); return g
    def respaldo(g):
        caja(0,0,.0,1.30,.16,2.1,mo,g,.07); caja(0,-.07,-.05,1.05,.08,1.75,tp,g,.05); caja(0,.09,-.05,1.05,.05,1.75,tp,g,.05); [esf(s*.58,0,1.12,.13,mo,g,n=18) for s in(-1,1)]; esf(0,0,1.22,.20,mo,g,(1,.6,1),20); esf(0,-.10,1.22,.085,mat('#3a6ff0',.1,co=1,em=.3),g,n=14)
        for i in H(3):
            for j in H(4): esf(-.33+.33*i,.125,-.65+.42*j,.035,mo,g,n=10)
    pz(respaldo,0,.52,1.72,(.2,2.2,4.8)); pz(lambda g:(caja(0,0,0,1.40,1.15,.20,mo,g,.06),caja(0,-.03,.14,1.22,1.0,.14,tp,g,.06)),0,0,.62,(0,-.4,1.3))
    for s in(-1,1):
        pz(lambda g:(caja(0,0,0,.18,1.05,.12,mo,g,.05),caja(0,-.40,-.22,.12,.12,.40,mo,g,.04),esf(0,-.52,.04,.10,mo,g,n=16)),s*.70,0,1.10,(s*3.4,-.8,4.0))
        for y in(-.44,.44): pz(lambda g:torno([(.09,-.26),(.06,-.10),(.10,.10),(.07,.26)],mo,g,n=18),s*.56,y,.27,(s*2.6,-1.5 if y<0 else 1.8,2.8+y))
    # patatas de Bélgica
    CU=vac(); torno([(.12,0),(.20,.34)],mat('#d8343c',.5,co=.3),CU,n=22); fr_=mat('#f4c542',.45,co=.2); FRI=[]
    for i in H(16): a=i*2.399; r=.14*(i/16)**.5; o=caja(r*math.cos(a),r*math.sin(a),.36+.05*(i%3),.034,.034,.30,fr_,CU,.006); o.rotation_euler=(.25*math.sin(a),.25*math.cos(a),a)
    VF=[(caja(0,0,-9,.04,.04,.30,fr_,None,.006),q.uniform(-2.4,2.4),q.uniform(-1.8,.8),q.uniform(3,5.6),q.uniform(5,14)) for _ in H(40)]
    AST=[(caja(0,0,-9,q.uniform(.05,.14),.05,q.uniform(.05,.2),mo,None,.01),q.uniform(-4,4),q.uniform(-3,1),q.uniform(2.5,5.6),q.uniform(6,16)) for _ in H(34)]
    POL=[esf(0,0,-9,.2,mat('#e6dccb',1,em=.15),None,n=12) for _ in H(22)]
    # plan de 400 páginas
    PL=vac(); pap=mat('#ffffff',.7); caja(0,0,.22,.62,.46,.44,pap,PL,.01); [caja(0,-.235,.04+.036*i,.62,.012,.012,mat('#c9ced8',.7),PL,0) for i in H(11)]; caja(0,0,.45,.66,.50,.03,mat('#2f77c9',.5,co=.3),PL,.01); caja(0,0,-.0,.66,.50,.03,mat('#2f77c9',.5,co=.3),PL,.01); texto3('PLAN',0,0,.475,.20,W_,PL,.006,rx=0); texto3('400 PAGES',0,-.255,.22,.105,mat('#c22f46',.5),PL,.004)
    HO=[(caja(0,0,-9,.42,.32,.006,pap,None,0),q.uniform(-3.4,3.4),q.uniform(-2.4,1.2),q.uniform(3.2,6.6),q.uniform(2,6),q.uniform(0,6)) for _ in H(46)]
    FR=Pais('fr',.74,boina); IT=Pais('it',.74); DE=Pais('de',.76,gafas); BE=Pais('be',.58); ES=Pais('es',.70); GB=Pais('gb',.70)
    tq,tf,ti,td,tb,tg,tk,tz=[A(k) for k in('q1','c1','c2','q2','c3','q3','q4','q5')]; tr=tb-.30; tC=tk+.10; END=Z('q5')+.5
    def pinta(t):
        l=quien(t); hb=l['c'] if l else ''; op=lambda c:None if hb==c else 0
        gt=ss((t-tr)/.55); an=math.pi*(1-gt); tir=ss((t-tg-.25)/.3)*(t<tC); g=t-tC
        TH.location=(.10*math.sin(t*31)*tir,.55-.15*gt,.19); TH.rotation_euler=(0,.10*math.sin(t*17)*tir,an if t<tC else 0)
        for o,(x,y,z),(vx,vy,vz) in PZ:
            if g<=0: o.location=(x,y,z); o.rotation_euler=(0,0,0)
            else:
                tf_=(vz+math.sqrt(vz*vz+19.6*(z+.0)))/9.8; u=min(g,tf_); o.location=(x+vx*u*.8,y+vy*u*.8,max(.12-.19,z+vz*u-4.9*u*u)); w=min(g,tf_); o.rotation_euler=(vy*1.3*w,vx*1.1*w,vz*.4*w)
        for L_,n_ in((VF,0),(AST,1)):
            for o,vx,vy,vz,w in L_:
                if g<=0: esconde(o); continue
                tf_=(vz+math.sqrt(vz*vz+19.6*1.2))/9.8; u=min(g,tf_); o.location=(vx*u,.4+vy*u,max(.03,1.2+vz*u-4.9*u*u)); o.rotation_euler=(w*u,w*.6*u,w*.3*u)
        for i,o in enumerate(POL): a=i*2*math.pi/11; u=g/1.3; o.location=(1.0*math.cos(a)*(1+1.7*eo(u)),.5+.9*math.sin(a)*(1+1.2*eo(u)),.25+(i%3)*.35+.7*u) if 0<u<1 else (0,0,-9); o.scale=(.17*(1-u)**1.5*(1+.6*(i%3==0)) if 0<u<1 else .01,)*3
        # personajes
        ju=max(0,1-g/.55)*(g>0); vu=(.9*math.sin(math.pi*min(1,g/.6))*(0<g<.6))
        eF=ss((t-tf+.55)/.5); xF=-7+5.05*eF
        tirF=tir*.55; FR.pon((xF+tirF+.35*0-1.0*ss(g/.5)*(g>0),-.55-.2*tir),t,fase=1,salta=.30*abs(math.sin(math.pi*2*eF))*(eF<1)+(.35*abs(math.sin((t-tg)*9))*(tg<t<tg+.7))+vu,gira=.25 if t<tb-.3 else .55,mira=(.4,0) if t<ti-.2 else (.8,.1) if t<tC else (0,.6),sm=.8 if t<ti-.2 else -.6 if t<tC else -.2,cej=(.5,0) if t<ti-.2 else (0,.42) if t<tC else (1,-.3),op=op('fr') if t<tC else .35*(g<.5),incl=.05*math.sin(t*2)+(-.22*tir+.06*math.sin(t*23)*tir),ojo=.9 if t<ti-.2 else 1. if t<tC else 1.2)
        eI=ss((t-ti+.35)/.32); IT.pon((1.95-tir*.5+1.0*ss(g/.5)*(g>0),-.60-.2*tir),t,z0=4.6*(1-eI) if t<ti else 0,fase=3,salta=.18*abs(math.sin(t*7.5))*(ti<t<Z('c2'))+vu,gira=-.25 if t<tb-.3 else -.55,mira=(-.7,0) if t<tC else (0,.6),sm=.3 if t<tb else -.6,cej=(.2,.35) if t<tC else (1,-.3),op=op('it') if t<tC else .5*(g<.5),incl=(.22*tir+.06*math.sin(t*27)*tir)+.10*math.sin(t*8)*(ti<t<Z('c2')),ojo=1.05 if t<tC else 1.22) if t>ti-.4 else IT.fuera()
        eD=ss((t-td+.5)/.45); xD=.0; DE.pon((xD+ (2.75 if t>tb-.35 else 0),(-2.1 if t<tb-.35 else -1.0) if 1 else 0),t,z0=-1.7*(1-eD) if t<td+.2 else 0,fase=5,salta=.0+vu*.8,gira=0 if t<tb-.35 else -.6,mira=(0,-.1) if t<tb-.35 else (-.7,.1),sm=.2 if t<tC else -.3,cej=(.2,.05) if t<tC else (.9,-.2),op=op('de') if t<tC else 0,ojo=.9 if t<tC else 1.15) if t>td-.5 else DE.fuera()
        PL.location=(.02,-2.95,.02+3.2*(1-ss((t-td-.9)/.18))) if td+.5<t<tb-.35 else (2.75,-1.75,.0) if tb-.35<=t<tC else (0,0,-30)
        for ih,(o,vx,vy,vz,w,f) in enumerate(HO):
            if g<=0: esconde(o); continue
            z=.4+vz*min(g,.55)-4.9*min(g,.55)**2-(.85+.25*math.sin(f))*max(0,g-.55); o.location=(2.2+vx*eo(g/1.6)+.25*math.sin(g*3+f),-1.0+vy*eo(g/1.6),max(.02+.0025*ih,z)); o.rotation_euler=(.6*math.sin(g*w+f)*(z>.16),.6*math.cos(g*w*.8+f)*(z>.16),f+g)
        # Bélgica
        if t>tr-.05 and t<tC:
            bx=TH.location.x+.0; BE.pon((bx-.52*math.sin(an)*0,TH.location.y-.02),t,z0=.19+.84,fase=2,gira=an if an<2 else 3.1,mira=(0,.0) if t<tg else (.6*math.sin(t*9),.1),sm=.9 if t<tg+.25 else -.4,cej=(.3,0) if t<tg+.2 else (.9,-.35),op=op('be') if hb=='be' else .28*abs(math.sin(t*9))*(t<tg),ojo=.85 if t<tg else 1.2,incl=.10*math.sin(t*17)*tir)
        elif g>0: BE.pon((0,.45),t,z0=.19+max(0,.84+1.6*g-7*g*g),fase=2,gira=0,mira=(0,.0),sm=.1,cej=(.7,0),op=.30*abs(math.sin(t*7))*(g>1.6),ojo=1.1)
        else: BE.fuera()
        CU.location=(.62,-.12,.19+.98) if tr<t<tC else (.62,-.35,.19) if g>.9 else (0,0,-30); CU.scale=(1.15,)*3
        # curiosos al fondo
        for p,x,f_ in((ES,-3.9,1),(GB,3.95,4)): p.pon((x,1.6),t,fase=f_,sm=.2 if t<tC else -.2,cej=(.4,0),gira=.4 if x<0 else -.4,mira=(.7 if x<0 else -.7,0),op=0,ojo=1. if t<tC else 1.25)
        sac=vib(t,[(tC,.12),(tC+.5,.05),(ti,.05),(td+1.08,.05)])
        if t<tf-.12: u=(t-tq)/max(1,tf-tq); camara((-1.6+1.4*u,-7.6+1.9*u,3.2-.9*u),(0,.6,1.55),27+3*u,t)
        elif t<ti-.12: u=(t-tf)/2; camara((-1.1,-4.9+.4*u,1.45),(-1.45,-.4,1.05),31,t)
        elif t<td-.12: u=(t-ti)/3; camara((1.1,-5.0+.5*u,1.25),(1.45,-.4,1.02),31,t,sac)
        elif t<tb-.35: u=(t-td)/3; camara((.0,-6.9+.4*u,1.75),(0,-1.7,.85),33,t,sac)
        elif t<tg-.08: u=ss((t-tr)/2.4); camara((.25,-4.7+1.5*u,1.75),(.05,.4,1.62),33,t)
        elif t<tC: u=(t-tg)/max(.5,tC-tg); camara((.4-.5*u,-6.4+.7*u,1.7),(0,-.1,1.15),30+2*u,t,.02*math.sin(t*40)*tir)
        elif t<tz-.05: u=g/1.0; camara((0,-6.6-.3*u,1.9),(0,0,1.25),28,t,sac)
        else: u=(t-tz)/4; camara((-.6+.8*u,-6.6+.9*u,2.0),(0,-.1,.85),29,t,sac)
if SC=='vault':
    mt=mat('#5b6b86',.4,me=.7,bump=.1,esc=20,var=.08)
    for i in H(-9,10):
        for j in H(-6,9): caja(i*1.2,j*1.2,-.05,1.18,1.18,.1,mat('#3a4763' if (i+j)%2 else '#46557a',.22,co=.8,var=.04,esc=3),None,.01)
    caja(0,6.2,3.4,26,.3,8,mt,None,.02); [caja(-11+i*2.2,6.0,3.4,.16,.2,8,mat('#8c9bb8',.3,me=.8),None,.03) for i in H(11)]
    PU=vac(5.1,5.7,2.3); o=torno([(1.75,-.12),(1.8,0),(1.7,.18),(.2,.22)],mat('#c2ccdc',.25,me=.9),PU,n=64); o.rotation_euler=(math.pi/2,0,0); o=torno([(1.95,-.2),(2.05,-.1),(1.95,.05)],mo,PU,n=64); o.rotation_euler=(math.pi/2,0,0); RU=vac(0,-.32,0,PU); [caja(0,0,0,1.5,.08,.10,mo,RU,.03,ry=a) for a in(0,math.pi/3,2*math.pi/3)]
    mn=mat('#ffc83a',.25,me=.85,bump=.1,esc=30)
    for i in H(260): a=q.uniform(0,6.28); r=2.2*q.random()**.5; o=torno([(.11,-.018),(.12,-.012),(.12,.012),(.11,.018)],mn,None,-1.2+r*math.cos(a),1.3+.7*r*math.sin(a),.03+.55*max(0,1-r/2.0)*q.random()**.5,n=14); o.rotation_euler=(q.uniform(-.5,.5),q.uniform(-.5,.5),a)
    torno([(.62,0),(.62,.10),(.50,.16),(.48,.70),(.60,.78),(.60,.86)],mat('#f2ead9',.3,co=.6),None,-1.2,.0,0,n=40)
    pk=mat('#ff9fb4',.28,co=.9); CE=vac(-1.2,0,.86); CE.scale=(.42,)*3; esf(0,0,1.0,1.0,pk,CE,(1.12,1.,.95),40); esf(0,-.96,.97,.30,mat('#ff7f9c',.3,co=.8),CE,(1.1,.45,.85),20); [esf(s*.11,-1.10,.97,.055,mat('#a83a58',.5),CE,(.8,.5,1.2),10) for s in(-1,1)]
    for s in(-1,1): esf(s*.38,-.84,1.33,.15,mat('#ffffff',.2,co=.6),CE,(1,.5,1.15),16); esf(s*.36,-.92,1.33,.075,NEG(),CE,(1,.5,1.1),12); esf(s*.55,-.3,1.85,.25,pk,CE,(.75,.35,1.1),14); [torno([(.20,0),(.22,.05),(.24,.45)],pk,CE,s*.5,y,-.1,n=14) for y in(-.4,.45)]
    OV,OC,OB=oveja()
    US=Pais('us',.78); BG=bigote(US.h); ET=vac(0,-1.0,-.62,US.h); et=mat('#fff6dc',.7); o=caja(0,0,0,.86,.03,.26,et,ET,.02); texto3('EAST PORTUGAL',0,-.03,0,.115,mat('#c22f46',.5),ET,.004); ET.rotation_euler=(.60,0,.0)
    MA=vac(); ml=maleta('#2f77c9',MA); ml.scale=(1.35,)*3; TO=torre(1.75,None,MA); TO.location=(0,0,.80)
    FR=Pais('fr',.74,boina); ES=Pais('es',.76); IT=Pais('it',.74); DE=Pais('de',.76,gafas); GB=Pais('gb',.74); SM=Pais('sm',.46); PT=Pais('pt',.70); GR=Pais('gr',.70); NO=Pais('no',.74,gorro_lana('#c8323c')); PLL=Pais('pl',.70)
    w0=cielo('#0d1536','#1c2a5c',.55); LU=area(-4,-6,6.5,0,0,1.2,1,4,(1,.92,.8)); L2=area(5,-5,5,0,0,1,1,4,(.75,.85,1)); L3=area(0,2,7,0,1,0,1,3,(1,.86,.6)); LNO=area(4.6,-2.5,5.2,-1,0,.6,150,1.6,(.55,.72,1)); FO=punto(-1.2,-1.1,2.8,22,(1,.8,.5),.3)
    t1,t2,t4,t5,t6,t7,t8,t9,tx,ty=[A(k) for k in('r1','r2','r4','r5','r6','r7','r8','r9','r10','r11')]; tb=Z('r2')+.45; tl=t5-.55; tm=Z('r8')-.30
    CO_=[(FR,-2.6,.6,1),(DE,-3.9,1.5,2),(IT,-2.9,2.6,3),(GB,3.0,2.5,4),(GR,4.1,1.4,5),(PT,-4.8,.2,6),(NO,.6,3.0,7),(PLL,4.9,2.9,8)]
    def pinta(t):
        l=quien(t); hb=l['c'] if l else ''; op=lambda c:None if hb==c else 0; lu=ss((t-tl)/.10)*(1 if t>tl+.22 or int(t*30)%4<2 else .35)
        w0.inputs[1].default_value=.60+.45*lu; LU.data.energy=170+720*lu; L2.data.energy=60+330*lu; L3.data.energy=60+340*lu; LNO.data.energy=420*(1-lu)+30
        # ladrón
        u=cl((t-t1+.2)/(t2-t1+.4)); xU=5.6-5.4*u; paso=abs(math.sin(t*5.2))
        if t<t2-.05: P=(xU,-.65)
        else: P=(.20-.12*ss((t-t2)/1.5),-.62)
        ate=t>tb-.05
        aso=ss((t-t9)/.4); P=(P[0]+1.3*aso*0,P[1]); enc=ss((t-ty)/1.6)
        sus=.55*math.sin(math.pi*cl((t-tb-.08)/.35))+.40*math.sin(math.pi*cl((t-tl-.05)/.35))
        US.pon(P,t,fase=1,salta=.12*paso*(t<t2)+sus,gira=(-.55 if t<tb else .25 if t<tl else 0) if t<t9 else 0,mira=(-.8,.1) if t<tb-.05 else (.2,-.6) if t<tl else (.5*math.sin(t*6),.1) if t<t6 else (0,0) if t<Z('r6') else (.7*math.sin(t*5),.1),sm=.75 if t<tb else -.35 if t<t6 else .55 if t<Z('r6') else -.65,cej=(.2,.15) if t<tb else (.95,-.4),ojo=.8 if t<tb else 1.22,op=op('us') if hb=='us' else (.35 if tm+.1<t<tm+.6 else 0),incl=-.10*(t<t2)+.03*math.sin(t*34)*(t>tl),apl=.16*enc)
        BG.location=(0,0,0); BG.rotation_euler=(0,0,0); BG.hide_render=False
        g=t-tm
        if g>0: BG.rotation_euler=(0,.9*cl(g/.35)+.3*math.sin(g*20)*math.exp(-g*4),0); f=max(0,g-.35); BG.location=(0,-.10*min(1,g*4)-.25*min(f,.5),max(-1.9,-4.2*f*f))
        for o in(ET,)+tuple(ET.children): o.hide_render=t>tm+.1
        MA.location=(P[0]+1.02,P[1]+.25,.05*paso*(t<t2)); MA.rotation_euler=(0,.05*math.sin(t*5)*(t<t2),0)
        # oveja
        be=(tb-.02<t<tb+.75); OV.location=(-1.85,-1.85,0) if tb-.6<t<tl else (3.75,-1.25,0) if t>=tl else (0,0,-60); OV.rotation_euler=(0,0,.95 if t<tl else -.75); OC.rotation_euler=(-.25*be+.06*math.sin(t*2),0,.12*math.sin(t*1.7)); OB.scale=(.055*1.3,.055*.35,.055*(.5+1.1*be*abs(math.sin((t-tb)*14))))
        # los demás
        for p,x,y,f in CO_:
            if t<tl: p.fuera(); continue
            en=ss((t-ty-.2)/2.6); X_=x*(1-.34*en); Y_=y-1.0*en*(y>0); eno=t>t8+.2; ch=t9-.05<t<Z('r9')+.25
            hbl=hb==p.c
            p.pon((X_,Y_),t,fase=f,salta=.26*abs(math.sin((t-t9)*8+f))*ch,gira=.45 if x<0 else -.45,mira=(.7 if x<0 else -.7,0),sm=-.5 if t>t9 or hbl else -.1,cej=((.9,-.1) if t<t9 else (0,.5)) if not(hbl and p is FR) else (.3,.45),ojo=1.18 if t<t9+.3 else 1.,op=None if hbl else (.75*abs(math.sin(t*11+f)) if ch else 0))
        if t>t7-.45: e=ss((t-t7+.45)/.35); ES.pon((2.35-.2*ss((t-ty)/2),-.1-.4*ss((t-ty)/2)),t,z0=-1.6*(1-e),fase=9,salta=.22*abs(math.sin((t-t7)*9))*(t<Z('r7'))+.26*abs(math.sin((t-t9)*8))*(t9<t<Z('r9')+.2),gira=-.55,mira=(-.8,0),sm=-.7,cej=(0,.5),ojo=1.05,op=None if hb=='es' else (.7*abs(math.sin(t*12)) if t9<t<Z('r9') else 0))
        else: ES.fuera()
        if t>t8-.5: e=ss((t-t8+.5)/.5); SM.pon((-1.35+.25*e,-1.75-.2*e),t,fase=4,salta=.12*abs(math.sin(math.pi*2*e))*(e<1),gira=.55 if t<tx-.05 else 0,mira=(.8,.3) if t<tx-.05 else (0,0),sm=-.1 if t<tx else -.55,cej=(.1,.35) if t<tx-.05 else (.3,-.45),ojo=.95 if t<tx else .72,op=op('sm'))
        else: SM.fuera()
        sac=vib(t,[(tl,.05),(t9,.10),(tb+.4,.03)])
        if t<t2-.1: v=(t-t1)/3; camara((-.4+.5*v,-6.9+.6*v,2.1),(.9-1.0*ss(v),0,1.05),28,t)
        elif t<tb-.02: v=(t-t2)/3; camara((-.65,-4.3+.4*v,1.45),(-.25,-.2,1.05),33,t)
        elif t<t4-.05: v=(t-tb)/1.2; camara((-.7,-6.0+.2*v,1.15),(-.7,-1.0,.85),34,t,sac)
        elif t<tl: v=(t-t4)/3; camara((-.95,-5.3,1.05),(-.75,-1.0,.85),34,t)
        elif t<t5-.05: camara((0,-8.4,2.3),(0,.5,1.35),27,t,sac)
        elif t<t6-.05: v=(t-t5)/2; camara((-2.1+.1*v,-3.4+.3*v,1.25),(-2.55,.6,.90),33,t)
        elif t<t7-.1: v=(t-t6)/3; camara((.35,-4.1+.4*v,1.25),(.45,-.5,1.05),33,t)
        elif t<t8-.35: v=(t-t7)/2; camara((1.5,-4.6+.3*v,1.3),(1.75,-.2,.95),33,t)
        elif t<t9-.12: v=(t-t8)/3; camara((-.55,-5.0+.35*v,1.0),(-.35,-1.0,.72),34,t)
        elif t<tx-.05: v=(t-t9)/1.5; camara((.1,-8.8+.5*v,2.1),(.1,.3,1.15),27,t,sac)
        elif t<ty-.05: v=(t-tx)/2; camara((-1.1,-3.9+.3*v,.75),(-1.1,-1.9,.45),36,t)
        else: v=(t-ty)/5; camara((.1,-9.0+1.5*ss(v),3.6-1.2*v),(.1,-.2,.95),29+2*v,t)
if SC=='hush':
    salon(True)
    cielo('#1b2a66','#5a4a7a',.65); area(-4,-6,6.5,0,0,1.2,520,5,(1,.90,.78)); area(5,-5,5,0,0,1,220,4,(.78,.86,1)); area(0,4.2,6.8,0,2,3,240,3,(1,.88,.6))
    RE=vac(0,5.95,4.35); bl=mat('#fffaf0',.35,co=.5,em=.35)
    def disco(r0,r1,g,m,y): o=torno([(.001,-g),(r1,-g),(r1,g),(.001,g)],m,RE,0,y,0,n=72); o.rotation_euler=(math.pi/2,0,0); return o
    disco(0,1.62,.12,mo,0); disco(0,1.46,.06,bl,-.12)
    for k in H(12): a=k*math.pi/6; caja(1.24*math.sin(a),-.20,1.24*math.cos(a),.10 if k%3 else .16,.03,.26,NEG(),RE,.01,ry=a)
    MH=vac(0,-.24,0,RE); caja(0,0,.36,.13,.04,.82,NEG(),MH,.02); MM=vac(0,-.27,0,RE); caja(0,0,.52,.10,.04,1.14,NEG(),MM,.02); MS_=vac(0,-.30,0,RE); caja(0,0,.52,.04,.03,1.36,mat('#e8323c',.4,em=.8),MS_,.01); disco(0,.12,.05,mo,-.32)
    IT=Pais('it',.74); FR=Pais('fr',.72,boina); DE=Pais('de',.76,gafas); ES=Pais('es',.74); GB=Pais('gb',.72); GR=Pais('gr',.70); TR_=Pais('tr',.70) if os.path.exists('fl/tr.png') else Pais('pl',.7); NO=Pais('no',.72,gorro_lana('#c8323c')); PT=Pais('pt',.68); PLL=Pais('pl',.68); NL=Pais('nl',.68); SM=Pais('sm',.46); US=Pais('us',.80); OV,OC,OB=oveja()
    MA=vac(4.05,-.25,0); ml=maleta('#2f77c9',MA); ml.scale=(1.35,)*3; TO=torre(1.75,None,MA); TO.location=(0,0,.80)
    t1,t2,t3,t5=[A(k) for k in('u1','u2','u3','u5')]; s0=Z('u3')+.05; tM=t5-.30; D_=tM-s0; tb=tM-1.75
    CF=[(caja(0,0,-9,.09,.012,.05,mat(q.choice(CO),.5,em=.3),None,0),q.uniform(-5,5),q.uniform(-2.5,3.5),q.uniform(0,2.2),q.uniform(1.4,2.4),q.uniform(3,9)) for _ in H(200)]
    PO=[(IT,-1.15,-.75,1),(FR,-2.55,-.35,2),(DE,1.25,-.70,3),(ES,2.60,-.25,4),(GB,-3.55,1.0,5),(GR,-1.55,1.05,6),(TR_,.0,1.15,7),(NO,1.55,1.10,8),(PT,3.35,1.25,9),(PLL,-2.6,2.4,10),(NL,2.5,2.5,11)]
    def pinta(t):
        l=quien(t); hb=l['c'] if l else ''; sl=t>s0-.0 and t<tM; pr=cl((t-t3)/(tM-t3)); fi=t>tM
        seg=max(0,min(10,tM-t))if t>t1 else 10; ang=-seg*6*math.pi/180; MS_.rotation_euler=(0,-math.floor(seg)*6*math.pi/180-0*(0),0); MM.rotation_euler=(0,-(seg/60)*6*math.pi/180-.0,0); MH.rotation_euler=(0,-.01*(seg>0),0)
        ca=t1-.05
        for p,x,y,f in PO:
            pel=t<ca; hbl=hb==p.c
            baa=tb-.05<t<tb+1.1
            infla=1+.17*pr*(t>t3+.6)*(not fi)+.02*math.sin(t*26+f)*pr*(not fi); mx,mz=(.8 if x<0 else -.8,.1)
            if pel: kw=dict(salta=.22*abs(math.sin(t*8+f)),gira=.5 if x<0 else -.5,mira=(mx,0),sm=-.5,cej=(0,.5),op=.8*abs(math.sin(t*10+f*2)),incl=.12*math.sin(t*9+f),ojo=1.)
            elif t<t3+.5: kw=dict(gira=.35 if x<0 else -.35,mira=((-x*.25 if t<t2+4 else 0),-.35),sm=-.1,cej=(.9,-.1),op=0,ojo=1.2)
            elif not fi: kw=dict(gira=.0 if not baa else (.5 if x<2 else 0),mira=((.45*math.sin(t*2.3+f),.3 if int(t*.9+f)%2 else 0) if not baa else (cl((1.9-x)*.4,-1,1),-.5)),sm=-.35,cej=(.6,-.35 if not baa else .0),op=0,ojo=1.12+.12*pr+.1*baa,w=.20,incl=.03*math.sin(t*(20+f)+f)*pr)
            else:
                g=t-tM; kw=dict(salta=(1.9 if p is IT else .5)*abs(math.sin((g)*4.2+(0 if p is IT else f)))*(g>.18)*(math.exp(-.25*g)),gira=.2*math.sin(t*3+f),mira=(0,.1),sm=1,cej=(.9,0),op=.85*abs(math.sin(t*9+f)) if not hbl else None,incl=.12*math.sin(t*7+f),ojo=1.1)
            p.pon((x,y),t,fase=f,**kw); s_=p.g.scale; 
            if t>=t3+.5 and not fi: p.g.scale=(s_[0]*infla,s_[1]*infla,s_[2]*(1+.5*(infla-1)))
        SM.pon((0,-2.05),t,z0=.0,fase=3,salta=.55*math.sin(math.pi*cl((t-t1+.1)/.45)),gira=0,mira=(0,0) if t<t3 else (.5*math.sin(t*1.3),.2),sm=-.4 if t<t2 else .0 if not fi else 1,cej=(0,.45) if t<t3 else (.4,0),ojo=1. if t<t2 else .9,op=None if hb=='sm' else 0) if t>t1-.25 else SM.fuera()
        US.pon((4.75 if t<tM else 4.75+0,-1.05),t,fase=5,gira=-.55,mira=(-.8,0) if not sl else (-.8,.35*math.sin(t*2)),sm=.95 if t<t2+1 or (sl and pr<.85) else -.6,cej=(.4,.10) if t<tM-1.8 else (.95,-.4),ojo=.85 if t<tM-1.2 else 1.22,op=0,incl=.04*math.sin(t*3))
        be=tb<t<tb+.55; OV.location=(1.9,-1.95,0) if t>s0+.52*D_ else (0,0,-60); OV.rotation_euler=(0,0,-.35); OC.rotation_euler=(-.25*be+.05*math.sin(t*2),0,.10*math.sin(t*1.7)); OB.scale=(.055*1.3,.055*.35,.055*(.5+1.1*be*abs(math.sin((t-tb)*14))))
        for o,x,y,d,ve,w in CF: u=t-tM-.1-d*.5; o.location=(x+.25*math.sin(u*2+d),y,.05+max(0,5.6-u*ve)) if fi and u>0 else (0,0,-9); o.rotation_euler=(u*w,u*w*.6,d)
        sac=vib(t,[(t1,.10),(tM,.10),(tM+.3,.08)])
        q1=s0+.18*D_; q2=s0+.36*D_; q3=s0+.52*D_; q4=s0+.66*D_
        if t<t1-.12: camara((.55,-9.2,2.7),(.55,.6,1.2),27.5,t,.03*math.sin(t*30))
        elif t<t2-.05: v=(t-t1)/1.2; camara((0,-5.6+.3*v,1.05),(0,-1.2,.80),31,t,sac)
        elif t<t3-.05: v=(t-t2)/3; camara((-.2,-4.3+.4*v,.80),(0,-2.05,.52),36,t)
        elif t<s0-.4: v=(t-t3)/5; camara((-3.2+6.4*ss(v),-5.6,1.5),(-2.6+5.2*ss(v),.4,1.0),33,t)
        elif t<q1: v=(t-s0)/2; camara((.5,-9.0+.3*v,2.3),(.5,1.6,2.05),27,t)
        elif t<q2: v=(t-q1)/1.5; camara((-1.15,-3.6+.35*v,1.05),(-1.15,-.75,.85),36,t)
        elif t<q3: v=(t-q2)/1.5; camara((.55,-3.5+.3*v,1.10),(1.15,-.7,.90),37,t)
        elif t<q4: v=(t-q3)/1.5; camara((-2.75+.1*v,-3.5+.3*v,1.10),(-2.55,-.35,.85),36,t)
        elif t<tb-.03: v=(t-q4)/1.; camara((0,.8,4.0),(0,5.9,4.35),30+4*v,t)
        elif t<tb+.75: v=(t-tb)/.8; camara((1.5,-4.4+.2*v,1.0),(1.9,-2.0,.78),36,t)
        elif t<tM: camara((0,-6.4,1.7),(0,.0,1.05),33,t)
        else: v=(t-tM)/3; camara((-.5+.5*v,-7.0+.3*v,1.8),(-.3,.3,1.55),29,t,sac)
if __name__=='__main__': corre(pinta)
