import sys
K=sys.argv[1]; NOCHE=K=='25'
if not NOCHE: sys.argv.append('dia')
import fron as F
if 'dia' in sys.argv: sys.argv.remove('dia')
from motor import *
YL=F.YL
for o in (F.ME,F.SE,F.PL) if not NOCHE else (): lejos(o)
for o in (F.PS if not NOCHE else []): lejos(o)
for p,m in F.FI: p.fuera(); lejos(m)
F.CO_.fuera(); F.AR.fuera(); F.BR.fuera(); lejos(F.MA); lejos(F.GO)
def silla(x,y,rz=0):
    g=vac(x,y,0); g.rotation_euler=(0,0,rz); ma=F.ma; caja(0,0,.40,.95,.80,.08,ma,g,.03); caja(0,.38,.80,.95,.07,.80,ma,g,.04); [caja(a*.40,b*.33,.19,.08,.08,.40,ma,g,.01) for a in(-1,1) for b in(-1,1)]; return g
def migas(vis,cerca_=None):
    for i,(o,x,y,a,h) in enumerate(F.MI): o.location=(x,y,.03) if vis else (0,0,-90); o.rotation_euler=(0,0,a)
def linea(vis,hueco=None):
    for o,x in F.LI: o.location.z=.012 if vis and not (hueco and hueco[0]<x<hueco[1]) else -.5
def balon(g):
    b=mat('#ffffff',.3,co=.6); n=mat('#20202a',.4); esf(0,0,0,.34,b,g,n=40); fi=(1+5**.5)/2
    for v in [(0,s,t*fi) for s in(-1,1) for t in(-1,1)]+[(s,t*fi,0) for s in(-1,1) for t in(-1,1)]+[(t*fi,0,s) for s in(-1,1) for t in(-1,1)]: d=Vector(v).normalized(); e=esf(*(d*.325),.105,n,g,(1,1,.25),14); e.rotation_euler=d.to_track_quat('Z','Y').to_euler()
linea(K in('1','20','25','18','31'),(-1.4,.1) if K in('20','18','31') else None); migas(K in('2','27')); 
if K=='25': F.BA.location=(2.35,YL-.55,1.13)
elif K in('1','20','18','31'): F.BA.location=(2.35,YL-.55,1.13); F.BA.rotation_euler=(0,1.30,0)
else: F.BA.location=(-4.1,2.6,-.02); F.BA.rotation_euler=(0,.05,2.6)
if K=='1':
    F.SI.location=(1.75,.22,0); fin_decorado(); BL=grupo(balon); reparto(ar=(-1.15,1.55),br=(1.75,.10,.44))
    W=[((-.2,-6.4,1.7),(.2,.6,1.0),33)]
    CAM={'z1':((.1,-5.6,1.5),(.25,.7,1.0),33),'z2':('c','br',dict(off=-.3)),'z3':((-.9,-4.2,1.35),(-.55,1.4,.95),36),'z4':('c','br',dict(off=.35,dist=4.6)),'z5':('d','ar','br',38)}
    def FX(c,t,w):
        if c=='ar': w['gira']=.55 if t>T0('z2')-.2 or t<T1('z1') else w['gira']; w['mira']=(.8,-.2 if en(t,'z1') else .0)
        if c=='br': w['gira']=-.45; w['mira']=(-.8,.05 if not en(t,'z4') else -.7)
        if c=='ar' and en(t,'z5'): w['cab']=.12; w['mira']=(.5,-.9)
    def pinta(t): actua(t,K,FX); BL.location=(.35,YL-.02,.34+.10*abs(math.sin(t*5))*(t<T0('z2'))); BL.rotation_euler=(t*.4,.3*math.sin(t*2),0)
elif K=='25':
    fin_decorado()
    def hij(o): ANT.discard(o.name); [hij(c) for c in o.children]
    hij(F.BR.g); W=[((-3.1,-6.1,1.25),(-1.9,.4,1.05),27)]; CAM={'z6':[(0,((.9,-5.4,1.5),(1.6,-1.0,1.0),36)),(.55,((-1.0,-7.2,2.3),(.2,.6,1.0),28))]}
    ZZ=[rot3('z',.42-.06*i,'#ffffff',.03) for i in range(3)]
    def pinta(t):
        F.BR.pon((2.15,-1.42),t,z0=.44,op=.20+.16*math.sin(t*3.2),w=.16,ojo=.05,sm=.1,cej=(-.6,0),incl=.12,cab=.10,gira=-.15)
        for i,o in enumerate(ZZ): u=(t*.45+i/3)%1; o.location=(2.55+.5*u+.12*math.sin(t*2+i),-1.6,1.9+1.1*u); o.scale=(max(.01,math.sin(math.pi*u)),)*3; o.rotation_euler=(math.pi/2,.2*math.sin(t+i),0)
elif K in('2','27'):
    q=random.Random(4)
    if K=='2':
        for i in range(330):
            r=q.random()**.7*1.75; a=q.uniform(0,6.283); z=1.75*(1-r/1.75)**.9*q.uniform(.25,1.); caja(-3.0+r*math.cos(a),1.9+r*math.sin(a)*.8,z+.04,.40,.55,.05,mat(q.choice(['#7a1f2b','#23407a','#2c6b45','#2a2a33','#a3282d','#3b7fb0','#c99a2e']),.55,co=.2),None,.01,rz=q.uniform(0,3.1),rx=q.uniform(-.5,.5),ry=q.uniform(-.5,.5))
        ME2=vac(1.5,-.55,0); mesa(1.45,-.75,2.2,.8,.66,'#a9632f'); caja(1.7,.35,.20,.8,.8,.40,mat('#8a5a34',.5),None,.03)
        fin_decorado(); GR=vac(0,0,-90); w=mat('#23407a',.6,co=.2); malla([(0,0,.05),(-.34,0,.22),(-.62,-.04,.52),(.0,.10,.10),(0,-.10,.10)],[(0,1,3),(0,4,1),(1,2,3),(1,4,2)],w,GR); malla([(0,0,.05),(.42,.0,.18),(.62,0,.05),(.0,.10,.10),(0,-.10,.10)],[(0,3,1),(0,1,4),(1,3,2),(1,2,4)],w,GR); AL=[malla([(-.12,0,.12),(.16,0,.12),(.05,s*.62,.30)],[(0,1,2) if s>0 else (0,2,1)],mat('#3b5fa8',.6),GR) for s in(-1,1)]
        LIB=[caja(0,0,0,.52,.40,.055,mat(k,.55,co=.2),None,.01) for k in ['#7a1f2b','#23407a','#2c6b45','#c99a2e','#a3282d']*3]
        MU=grupo(lambda g:[maleta('#e8604c',g)]); VI=[caja(0,0,0,.40,.55,.05,mat(k,.55,co=.2),None,.01) for k in ['#7a1f2b','#23407a','#2c6b45','#c99a2e']*5]
        reparto(de=(-.9,-.5),jp=(1.7,.35,.40),us=(4.0,-.9),br=(3.2,.9)); 
        W=[((-1.2,-6.6,2.0),(-2.2,1.6,.95),30),((0,-7.6,2.0),(.3,.2,1.0),30)]
        CAM={'p5':[(0,((-.4,-6.4,1.7),(-2.0,1.6,1.0),32)),(.52,((-3.4,-3.4,1.2),(-3.5,1.6,.9),32))],'p6':('c','de',dict(off=-.3)),'p7':((1.2,-4.6,1.5),(1.35,-.1,1.05),42),'p8':((3.5,-6.0,1.5),(3.7,-.9,1.0),40),'p9':[(0,((.6,-7.4,2.0),(.6,.4,1.0),30)),(.5,((-.2,-6.2,1.0),(-.2,.6,1.1),30))]}
        def FX(c,t,w):
            if c=='us':
                a=T0('p8'); w['x']=5*(1-ss((t-a+.9)/.8)) if t<T0('p9') else 0
                if t>=T0('p9')-.1: u=t-T0('p9'); n=u/1.15; i=int(n); f=n-i; w['x']=(-10.5+12.5*f if i%2==0 else 2-12.5*f)-A0; w['y']=[-1.7,5.6,-1.9,5.8,-1.8][i%5]; w['salta']=.35*abs(math.sin(u*9)); w['gira']=.9 if i%2==0 else -.9; w['op']=.7; w['sm']=1.1; w['incl']=.2*(1 if i%2==0 else -1)
            if t>=T0('p9')-.1 and c in('de','jp','br'): w['mira']=(math.sin((t-T0('p9'))*5),0); w['sm']=-.1; w['cej']=(.9,0); w['ojo']=1.15
            if c=='de' and en(t,'p6'): w['gira']=.15
            if c=='jp' and en(t,'p7'): w['mira']=(-.3,-.7); w['cab']=.08
        A0=4.0
        def pinta(t):
            actua(t,K,FX)
            for i,o in enumerate(LIB):
                x,y=ACT['de'].xt; g=t-T0('p6')+.3
                o.location=(.32,-1.25,.03+.06*i); o.rotation_euler=(0,0,.05*math.sin(i*2.3))
            for i,o in enumerate(VI):
                u=((t-SC[K]['t0']-.1*i)%2.0 if t-SC[K]['t0']>.1*i and t<T0('p6')-.12 else -1); x0=6+2*math.sin(i); o.location=(x0+(-9.0+math.sin(i*2.1)-6+x0*0)*0+(-3.0+.9*math.sin(i*2.1)-x0)*cl(u),1.4+.6*math.cos(i),2.0+3.0*4*u*(1-u)*.4+(-1.0)*cl(u)) if 0<u<1 else (0,0,-90); o.rotation_euler=(t*7+i,t*5,i)
            g=t-T0('p7'); GR.location=(.78+.05*math.sin(t*2),-.75,1.02+.10*math.sin(t*3)+.4*max(0,g-1.4)) if -.4<g<T1('p7')-T0('p7')+.6 else (0,0,-90); GR.rotation_euler=(.1,.0,.3); GR.scale=(.95,)*3
            for s,o in zip((-1,1),AL): o.rotation_euler=(s*.55*math.sin(t*11),0,0)
            x,y=ACT['us'].xt; MU.location=(x+(-.95 if t<T0('p9') or int((t-T0('p9'))/1.15)%2==0 else .95),y-.1,.05+.1*abs(math.sin(t*9))) if t>T0('p8')-1 else (0,0,-90)
        SAC+=[]
    else:
        fin_decorado(); MI2=[esf(0,0,-90,.1,F.mr[i%3],None,(1,1,1),44) for i in range(14)]; reparto(mx=(-1.5,-.2),ar=(1.1,-.3),br=(1.6,.6),co=(-3.7,1.2),es=(-.2,2.5),it=(-5.4,2.2))
        ES=vac(0,0,-90); torno([(.03,0),(.03,1.7)],mat('#b9773f',.6),ES,n=10); caja(0,0,.0,.62,.16,.14,mat('#7a5532',.7),ES,.03); [caja(-.27+.06*i,0,-.18,.04,.13,.30,mat('#e8c25a',.9),ES,.01) for i in range(10)]
        TO=[torno([(.001,0),(.42,.0),(.42,.035),(.001,.035)],mat('#f0d08a',.8,bump=.3,esc=14,var=.15),None,0,0,-90,n=30) for _ in range(9)]
        W=[((0,-8.2,2.2),(-.1,.6,1.1),29),((.6,-5.6,1.5),(.6,.2,.9),34)]
        CAM={'p12':[(0,((-.4,-9.4,3.6),(-.2,3,.9),26)),(.45,'w0')],'p13':('d','mx','ar',40),'p14':('c','ar',dict(off=-.3)),'p15':('c','mx',dict(off=.3)),'p16':('c','ar',dict(off=.3,dist=4.4)),'p17':[(0,((1.2,-4.8,1.5),(1.3,.4,.85),36)),(.5,((-.55,-1.9,.95),(-.45,.55,.06),40))],'p18':('c','br',dict(off=-.3)),'p19':[(0,((.3,-1.7,.55),(.2,.7,.05),46))]}
        def FX(c,t,w):
            b=t>T0('p17')-.15
            if c!='br' and b: w['oculto']=True
            if c=='br':
                if not b: w['x']=4; w['y']=1.0
                else: w['x']=-.25+.25*math.sin(t*4); w['y']=-.2; w['cab']=.18; w['mira']=(-.4,-.9); w['gira']=-.2
                if t>T0('p18')-.1: w['x']=-.25; w['cej']=(.5,-.2); w['mira']=(-.5,-.4 if en(t,'p18') else -.9)
        def pinta(t):
            actua(t,K,FX); b=t>T0('p17')-.15; x,y=ACT['br'].xt; h=math.sin(t*4+.4)*(t<T0('p18')); ES.location=(x-.95+.25*h,y-.75,.34) if b and t<T0('p19')-.105 else (0,0,-90); ES.rotation_euler=(-.12,.30*h+.12,0)
            for i,o in enumerate(TO): u=t-T0('p15')-.12*i; X,Y=ACT['mx'].xt; o.location=(X+.95,Y-.5,.02+.04*i+max(0,2.5*(1-u/.35))) if 0<u and not b else (0,0,-90)
            if b:
                for i,o in enumerate(MI2): o.location=(-.9+.13*i,.45+.12*((i*5)%4-1.5),.05+(.22*abs(math.sin((t-T0('p19'))*5+i*.9))*(t>=T0('p19')-.105)*(i%3==0) or .14*abs(math.sin(t*7+i))*(i==5))); o.scale=(.115,.07,.065)
elif K in('18','31'):
    ma=F.ma; mesa(1.95,-.75,1.5,.8,.66,'#a9632f'); [torno([(.05,0),(.05,.9)],mat('#e0b050',.3,me=.9),None,x,YL,0,n=14) for x in(-1.5,.2)]; [esf(x,YL,.95,.10,mat('#ffd23f',.3,me=.8),None,n=16) for x in(-1.5,.2)]
    fin_decorado(); MI2=[esf(0,0,-90,.1,F.mr[i%3],None,(1,1,1),36) for i in range(14)]; reparto(br=(1.9,.35,.10),cl=((.35,-1.3) if K=='18' else (-6.4,1.3)),co=(-3.9,2.2),mx=(-2.6,-.4),ar=(-4.6,-.2),it=(-5.8,2.4),fr=(5.6,2.6),jp=(4.6,-.3)); SE2=vac(0,0,-90); torno([(.20,0),(.20,.07),(.15,.10),(.06,.16),(.055,.34),(.11,.42),(.10,.52),(.02,.56)],mat('#8a2f2a',.35,co=.6),SE2,n=32); VI=vac(0,0,-90); torno([(.13,0),(.14,.42),(.05,.62),(.05,.84)],mat('#5a1a2a',.1,co=1),VI,n=24); caja(0,-.135,.22,.18,.02,.20,mat('#fff6e4',.7),VI,.01); RA=vac(0,0,-90); caja(0,0,.32,.95,.32,.62,mat('#e0392b',.35,co=.5),RA,.08); [torno([(.19,-.02),(.19,.02)],mat('#22242c',.6),RA,s*.24,-.17,.30,n=24).__setattr__('rotation_euler',(1.57,0,0)) for s in(-1,1)]; tubo([(-.35,0,.62),(-.35,0,.80),(.35,0,.80),(.35,0,.62)],.03,mat('#22242c',.5),RA)
    NO=[]
    for i in range(6): g=vac(0,0,-90); m=mat(['#ffd23f','#ff7ad0','#6ad0ff'][i%3],.4,em=.4); esf(0,0,0,.12,m,g,(1.25,.6,1),14); caja(.12,0,.26,.04,.05,.55,m,g,.01); NO.append(g)
    BL=grupo(balon); W=[((-.2,-8.4,2.4),(.2,.9,1.1),29)]
    CAM={'w1':((-.6,-8.6,2.6),(-.3,1.0,1.05),29),'w2':((-1.1,-4.6,1.6),(-.7,1.6,.95),38),'w3':((1.5,-5.2,1.6),(1.6,.2,1.05),36),'w11':[(0,((-.7,-8.6,2.2),(-.5,1.0,1.0),30)),(.5,((-.65,-3.0,.95),(-.65,.6,.45),40))],'w12':((-.6,-8.8,2.6),(-.3,1.0,1.1),30)}
    def FX(c,t,w):
        if K=='18' and t>T0('w1') and c in('co','mx','it','ar'):
            i='co mx it ar'.split().index(c); u=t-T0('w1')-1.5*i+.2; d=1 if c in('mx','ar') else -1; p=cl(u/1.45)*(t<T0('w3')+9); A=ACT[c]; e=ss(p); w['x']+=(-.65-A.x)*math.sin(math.pi*min(1,e*1.0)) ; w['y']+=d*4.0*e; w['salta']+=.22*abs(math.sin(u*8))*(0<u<1.45)
        if c=='br' and en(t,'w3'): w['mira']=(-.5,.1)
    def pinta(t):
        actua(t,K,FX); 
        if K=='18':
            x,y=ACT['cl'].xt; VI.location=(x-.95,y-.55,.55+.05*math.sin(t*4)) if t<T1('w2')+.1 else (1.33,-.55,.70); g=t-T0('w3')-1.35; z=1.45-.75*cl(g/.12) if g>0 else 1.45+.05*math.sin(t*3); SE2.location=(2.52,-.95,z if g<.5 else .70+.6*ss((g-.5)/.3)); RA.location=(3.15,-.6,.02+.04*abs(math.sin(t*9))); 
            for i,o in enumerate(NO): u=(t*.5+i/6)%1; o.location=(3.15+.7*math.sin(i*2),-.7,.9+1.4*u); o.scale=(max(.01,math.sin(math.pi*u)),)*3
        else:
            for i,o in enumerate(MI2[:10]): u=((t*.22+i*.17)%1); o.location=(-.65+.5*math.sin(i*3+t),YL+.3*math.cos(i*2),.1+1.6*u); o.scale=(.045,.03,.03)
            g=t-T0('w12')-.8; BL.location=(-5+4.4*ss(g/1.6),-1.6,.34+1.2*abs(math.cos(g*5))*math.exp(-1.1*g)) if g>0 else (0,0,-90); BL.rotation_euler=(0,g*6*math.exp(-.6*max(0,g)),0)
elif K=='20':
    S1=silla(1.75,.22); fin_decorado(); S2=silla(0,0); BL=grupo(balon); reparto(ar=(-1.15,1.55),br=(1.75,.10,.44))
    W=[((-.2,-6.4,1.7),(.2,.6,1.0),33)]
    CAM={'o1':((.1,-5.6,1.5),(.25,.7,1.0),33),'o2':('c','br',dict(off=-.3)),'o3':('c','ar',dict(off=.3)),'o4':('c','br',dict(off=.35,dist=4.6)),'o5':((.3,-5.4,1.4),(.6,.6,1.0),36),'o6':((-.2,-8.6,2.6),(.3,1.2,1.1),30)}
    def FX(c,t,w):
        if c=='ar': 
            u=ss((t-T0('o5')+.1)/1.3); w['x']=1.05*u; w['y']=-1.40*u; w['z']=.44*ss((u-.8)/.2); w['salta']+=.18*abs(math.sin(u*9.4))*(u<1); w['gira']=.55; w['mira']=(.8,0); w['sm']=max(w['sm'],.7)
        if c=='br': w['gira']=-.45; w['mira']=(-.8,.05)
        if t>T1('o5'): w['gira']*=.35; w['mira']=(w['mira'][0]*.5,.3); w['sm']=1.; w['cej']=(.4,-.05); w['ojo']=.8
    def pinta(t):
        actua(t,K,FX); BL.location=(.75,-.75,.34+.10*abs(math.sin(t*5))*(t<T0('o2'))); BL.rotation_euler=(t*.4,.3*math.sin(t*2),0)
        x,y=ACT['ar'].xt; u=ss((t-T0('o5')+.1)/1.0); S2.location=(-3.0+2.9*u,1.7-1.5*u,0.02+.25*math.sin(math.pi*u)) ; S2.location=S2.location if t>T0('o3') else (0,0,-90)
PL=planos(K,CAM,W)
if __name__=='__main__': corre2(PL,pinta,K)
