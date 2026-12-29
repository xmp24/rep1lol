from esc import *
import esc
ev=lambda *a:esc.ev(*a); evs=lambda n:esc.evs(n)
class _S:
    def __getitem__(s,k): return esc.S0[k]
S0=_S()
def corbata(p): g=vac(0,0,-.22,p); g.scale=(1,.92,.70); m=mat('#c0243a',.5,co=.3); malla([(-.10,-1.0,-.52),(.10,-1.0,-.52),(.15,-.90,-.86),(0,-.80,-.98),(-.15,-.90,-.86),(-.10,-1.04,-.50),(.10,-1.04,-.50),(.15,-.95,-.86),(0,-.86,-1.0),(-.15,-.95,-.86)],[(0,1,2,3,4),(9,8,7,6,5),(0,5,6,1),(1,6,7,2),(2,7,8,3),(3,8,9,4),(4,9,5,0)],m,g); esf(0,-.96,-.48,.10,m,g,(1.2,.7,.8),12); return g
# ================================================================= PLAYA
def S_playa():
    import __main__ as M; luz((.75,-.7),3.9,(1,.94,.80),'#2f93e6','#d8f2fb',1.0); ar='#eed39b'
    with suelo(): ter(lambda x,y:.05*rui(x,y,.8)-(.55*ss((y-4.5)/5) if y>4.5 else 0),ar,x=(-40,40),y=(-9,16),n=(110,50),bump=.45,esc=11,var=.07,ro=.92)
    agua('#1f9fc4',-.22,(7,160),.07,.45,1.2)
    for i in range(3): caja(0,7.3+i*2.4,-.16,60,.14,.05,mat('#ffffff',.7),None,.02)
    monte(-46,100,34,17,'#6f9a6a',None,2,50); monte(40,112,44,22,'#7ba474',None,7,50); nubes(100,26,8,6)
    palmera(.55,1.3,4.6,3); palmera(3.55,1.3,5.0,8); palmera(-7.2,3.2,5.6,5); palmera(8.0,3.0,5.2,6)
    tubo([(.62,1.25,1.75),(1.1,.85,1.0),(2.05,.62,.55),(3.0,.85,1.0),(3.48,1.25,1.8)],.03,mat('#f4efe4',.8))
    N=16; v=[];f=[]
    for j in range(7):
        for i in range(N+1): u=i/N; x=1.0+2.1*u; w=-1+2*j/6; v.append((x,.62+.62*w,1.05-.62*math.sin(math.pi*u)+.30*w*w))
    for j in range(6):
        for i in range(N): f.append((j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i))
    with suelo(): o=malla(v,f,mat('#e0483a',.9,bump=.6,esc=30),None,True); o.data.materials.append(mat('#ffe9c4',.9,bump=.6,esc=30)); [setattr(p,'material_index',(k%N)//2%2) for k,p in enumerate(o.data.polygons)]; so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.04
    for x,y,c in((-4.6,2.6,'#ffc83a'),(5.6,2.2,'#2f7fe0')):
        torno([(.045,0),(.045,2.7)],mat('#fffaf0',.4),None,x,y,0,n=10)
        for k in range(10): a,b=k*.6283,(k+1)*.6283; malla([(x,y,2.95),(x+1.5*math.cos(a),y+1.5*math.sin(a),2.42),(x+1.5*math.cos(b),y+1.5*math.sin(b),2.42)],[(0,1,2)],mat(c if k%2 else '#fffaf0',.8))
    caja(-4.6,2.0,.05,1.2,2.4,.05,mat('#36b56a',.95,bump=.4,esc=20),None,.02)
    with suelo(): caja(-.1,-1.4,.22,.9,1.5,.12,mat('#fff4dc',.6),None,.04)
    [caja(-.1+a*.38,-1.4+b*.62,.10,.06,.06,.24,mat('#c9a06a',.6),None,.01) for a in(-1,1) for b in(-1,1)]
    with vivo():
        CR=vac(-6,-1.4,.0); r=mat('#e8452a',.35,co=.7); esf(0,0,.20,.26,r,CR,(1.25,.9,.6),22); [ojo(CR,k*.10,-.12,.46,.065) for k in(-1,1)]; [torno([(.02,.28),(.02,.42)],r,CR,k*.10,-.10,0,n=8) for k in(-1,1)]; PZ=[vac(k*.36,-.12,.30,CR) for k in(-1,1)]; [esf(k*.10,-.04,.06,.13,r,PZ[(k+1)//2],(1,.7,.8),14) for k in(-1,1)]; PT=[(caja(k*(.30+.03*j),-.02+.14*(j-1),.09,.20,.035,.035,r,CR,.01),k,j) for k in(-1,1) for j in range(3)]
        TF=[]
        for i in range(4): g=vac(-60,0,0); caja(0,0,.0,.24,.04,.46,mat('#1a1c26',.2,co=1),g,.03); caja(0,-.022,.0,.20,.01,.38,mat(['#4ab8ff','#ff7a5a','#7fe08a','#ffd23f'][i],.3,em=1.4),g,.01); TF.append(g)
        TI=tiza(); ZZ=[texto3('z',0,0,-60,.34+.10*i,mat('#ffffff',.5,em=.6),None,.02) for i in range(3)]; H_=[]
    tc,ts,te=ev('cangrejo'),ev('suena'),ev('entierra')
    def pose(c,t,o):
        if c=='ES': r=.85; o=[[2.05,.55+.02*math.sin(t*1.2),.62+r*.92+.02*math.sin(t*1.7)],[r,r,r*(1+.02*math.sin(t*1.7))],[.10*math.sin(t*1.2),.20+.05*math.sin(t*1.2),o[2][2]]]
        return o
    def acc():
        with vivo(): corbata(M.BO['US']); g=vac(0,0,.30,M.BO['ES']); torno([(1.15,.32),(1.2,.36),(1.08,.27),(.95,.20),(.82,.17),(.78,.24)]+[(.76*(1-(k/9)**3.2)+.004,.30+.72*math.sin(k/9*1.571)**.9) for k in range(1,10)],mat('#e8c86a',.9,bump=.8,esc=26,var=.12),g,n=50); torno([(.81,.20),(.76,.38)],mat('#2456b8',.6),g,n=50)
    def anima(t):
        u=(t-tc)/3.2; CR.location=(-3.2+6.5*u,-1.45-.35,.02+.03*abs(math.sin(t*16))) if 0<u<1.2 else (-60,0,0); 
        if 0<u<1.2 : CR.location.z=.28 if -.58<CR.location.x<.38 else CR.location.z; CR.location.y=-1.4
        for g,k in zip(PZ,(-1,1)): g.rotation_euler=(0,k*.5*math.sin(t*7),0)
        for o,k,j in PT: o.rotation_euler=(0,k*(.35+.35*math.sin(t*18+j*2)),0)
        U=M.BO['US']; x,y,z=U.location
        for i,g in enumerate(TF):
            if U.get('ho'): g.location=(-60,0,0); continue
            a=t*(.9)+i*1.57; tq=te+.25+.42*i; sd=(-1,1)[i%2]; P=(x+sd*(1.24+.14*math.sin(a*1.3)+.20*(i//2)),y-.35+.35*math.sin(a),(.75 if i<2 else 1.55)+.20*math.sin(t*2+i)); s=.06*math.sin(t*55) if ts-.1<t<ts+.9 and i==0 else 0
            if t<tq: g.location=(P[0]+s,P[1],P[2]); g.rotation_euler=(0,.25*math.sin(t*3+i)+s*3,.3*math.cos(a))
            else: w=cl((t-tq)/.5); X=.35+.32*i; g.location=(P[0]*(1-w)+X*w if w<1 else X,-.95,(P[2]*(1-w)+.25*w+1.0*w*(1-w)) if w<1 else .25-.62*ss((t-tq-.5)/.5)); g.rotation_euler=(0,6.28*w,0)
        e=M.BO['ES'].location; al=any(a<=t<a+d for a,d,w,*_ in S0['L'] if w=='ES')
        for i,o in enumerate(ZZ): v=(t*.35+i/3)%1; o.location=(e[0]+.75+.7*v,e[1]-.3,e[2]+.7+1.3*v) if not al else (0,0,-60); k=math.sin(v*3.14); o.scale=(k,k,k); o.rotation_euler=(1.57,.3*math.sin(t*2+i),0)
        con_tiza(M.BO,TI,t)
    return dict(w=((0,-10.2,2.4),(0,1.5,1.55),32),anima=anima,pose=pose,acc=lambda:(acc(),None)[1],sol=(.7,.6))
# ================================================================= SAUNA + LAGO HELADO
def tablas(x0,x1,z,y,paso,m,vert=False):
    n=int((x1-x0)/paso)
    for i in range(n): caja(x0+(i+.5)*paso,y,z/2,paso*.96,.10,z,m[i%2],None,.02)
def S_sauna():
    import __main__ as M; A,B=mat('#c98a4e',.55,bump=.3,esc=5,var=.12),mat('#b87840',.55,bump=.3,esc=5,var=.12)
    with suelo(): [caja(-6+i*.6,1,-.05,.57,12,.1,(A,B)[i%2],None,.015) for i in range(21)]
    tablas(-6,6,4.6,3.4,.5,(B,A)); [caja(s*5.6,1-3+i*.5,2.3,.1,.48,4.6,(A,B)[i%2],None,.02) for s in(-1,1) for i in range(12)]
    [caja(0,2.55-.0*j,.95+.75*j-.35*0,10.8,1.1-.45*j,.10,A,None,.03) for j in range(1)]; [caja(0,3.0,1.55,10.8,.6,.10,B,None,.03)]
    caja(3.2,3.3,2.9,1.7,.14,1.2,mat('#e8f4ff',.3,em=1.3),None,.02); [caja(3.2+a,3.22,2.9+b,w,.08,h,B,None,.02) for a,b,w,h in((0,0,.08,1.2),(0,0,1.7,.08),(0,.64,1.9,.12),(0,-.64,1.9,.12),(.9,0,.12,1.3),(-.9,0,.12,1.3))]
    st=vac(-4.2,1.6,0); caja(0,0,.6,1.5,1.2,1.2,mat('#34363e',.5,me=.5),st,.06); caja(0,-.62,.55,.9,.04,.5,mat('#ff7a2a',.5,em=7),st,.02); [esf(Q.uniform(-.55,.55),Q.uniform(-.4,.4),1.25+Q.uniform(0,.2),Q.uniform(.15,.24),mat('#6e6a66',.95,bump=.8,esc=6,var=.2),st,(1,1,.8),14) for _ in range(16)]; torno([(.16,1.2),(.16,4.6)],mat('#34363e',.5,me=.5),st,0,.35,0,n=16)
    bu=vac(-2.75,1.9,0); torno([(.30,0),(.38,.55),(.36,.56),(.29,.06)],A,bu,n=22); [torno([(.33+.02*k,.12+.28*k),(.335+.02*k,.18+.28*k)],mat('#8a8f98',.3,me=.8),bu,n=22) for k in(0,1)]
    for x in(-1.2,.6): caja(x,3.3,3.0,.05,.06,.9,mat('#8a5a30',.6),None,.01); caja(x,3.24,2.5,.5,.04,.9,mat('#ffffff',.95,bump=.4,esc=30),None,.03)
    cielo('#3a2a20','#5a4030',.45); area(0,-9,5,0,0,1.2,860,6,(1,.90,.78)); punto(-4.2,.4,1.2,120,(1,.5,.2),.4); punto(1.5,.2,4.1,190,(1,.80,.52),.25)
    with vivo():
        VA=[(esf(0,0,-60,1,mat('#ffffff',1,em=.5),None,n=14),Q.uniform(0,1),Q.uniform(-.6,.6)) for _ in range(12)]; GL=[globo(None,CB[i%5],0,0,-60) for i in range(6)]; TI=tiza()
        CA_=vac(-1.4,2.6,-60); caja(0,0,0,2.6,.12,.8,mat('#2456b8',.4,co=.4),CA_,.05); texto3('HAPPY',0,-.09,0,.62,mat('#ffd23f',.4,em=5),CA_,.03); [esf(-1.25+.25*i,-.08,s*.36,.05,mat('#fff0c0',.4,em=6),CA_,n=8) for i in range(11) for s in(-1,1)]; PF=[Part(12,mat(c,.5),'q') for c in CB[:3]]
    tg,tp=ev('globos'),ev('pum')
    def anima(t):
        for i,(o,f,x) in enumerate(VA): v=(t*.22+f)%1; o.location=(-4.2+x+.9*v*math.sin(t*.5+i)+1.6*v*v*(i%3),1.4+.4*math.sin(i),1.5+3.0*v); k=.12+.30*v; s=k*min(1,(1-v)*3); o.scale=(s,s,s*.8)
        U=M.BO['US']; x,y,z=U.location
        for i,g in enumerate(GL):
            tq=tp+.16*i; vis=t<tq and not U.get('ho'); a=(i-2.5)*.42; g.location=(x+a+.10*math.sin(t*1.4+i),y+.75+.12*(i%2),z+1.75+.28*(i%3)+.07*math.sin(t*2+i*2)) if vis else (0,0,-60); g.rotation_euler=(0,.12*math.sin(t*1.6+i),0)
        def pf(j):
            def f(i):
                e=(i+j*12)//6; u=t-(tp+.16*e); 
                if not(0<u<.7) or e>5: return None
                a=(i%6)*1.05; return (x+(e-2.5)*.42+1.6*u*math.cos(a),y+.6,z+1.9+.28*(e%3)+1.6*u*math.sin(a)-2.5*u*u),.09,a+u*9,u*8
            return f
        [p.pon(pf(j)) for j,p in enumerate(PF)]
        CA_.location=(-1.9,2.1,3.35+.05*math.sin(t*2)) if tg<t<tp+1.2 else (-1.9,2.1,3.35-9*max(0,t-tp-1.2)**2) if tp+1.2<=t<tp+2.2 else (0,0,-60); CA_.rotation_euler=(0,.05*math.sin(t*1.5) if t<tp else .5*ss((t-tp)/.4),0)
        con_tiza(M.BO,TI,t)
    return dict(w=((.2,-9.0,2.2),(0,1,1.7),34),anima=anima,sol=(.15,.4),alt=.05,lado=.42)
def S_hielo():
    import __main__ as M; luz((1.15,-.9),3.0,(1,.86,.72),'#7fb2e6','#ffe3cf',.95)
    for i in range(1): torno([(40,-.12),(40,-.10)],mat('#dfeefa',.25,co=.5,bump=.15,esc=2),None,0,20,0,n=60)
    H=[(40*math.cos(a),20+40*math.sin(a),0) for a in[i*math.pi/24 for i in range(48)]]; h=[(1.25*math.cos(a)*(1+.08*math.sin(5*a)),.3+1.05*math.sin(a)*(1+.07*math.cos(4*a)),0) for a in[i*math.pi/24 for i in range(48)]]
    with suelo(): malla(H+h+[(x,y,-.45) for x,y,_ in h],[(i,(i+1)%48,48+(i+1)%48,48+i) for i in range(48)]+[(48+i,48+(i+1)%48,96+(i+1)%48,96+i) for i in range(48)],mat('#e6f2fb',.30,co=.5,bump=.12,esc=2,var=.04))
    caja(0,.3,-.35,2.7,2.3,.08,mat('#0e4a6e',.05,bump=.4,esc=3,co=.6),None,0)
    P=mat('#2f6a4a',.9,var=.15,esc=5); W=mat('#ffffff',.8)
    for i in range(26): a=math.radians(8+164*i/25); R=Q.uniform(17,25); pino(R*math.cos(a),4+R*math.sin(a),Q.uniform(3.4,6.4),P,None,W,i,5)
    c=vac(-5.6,7.2,0); [caja(0,0,.25+.42*i,4.4,3.4,.40,mat('#8a4a2e',.8,bump=.4,esc=5,var=.1),c,.16) for i in range(6)]; malla([(-2.6,-2.1,2.6),(2.6,-2.1,2.6),(2.6,2.1,2.6),(-2.6,2.1,2.6),(-2.6,0,4.2),(2.6,0,4.2)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],W,c); caja(0,-1.75,1.0,.95,.1,1.8,mat('#5a3420',.7),c,.02); caja(1.4,-1.75,1.5,.8,.1,.7,mat('#ffca70',.4,em=5),c,.02); torno([(.22,2.6),(.22,4.9)],mat('#7c8490',.9),c,-1.4,.3,0,n=12)
    [esf(Q.uniform(-15,15),Q.uniform(4,14),-.1,Q.uniform(.5,1.6),W,None,(1.4,1,.45),18) for _ in range(18)]
    with vivo(): NV=Nieve(90,.8,-.4); GO=Part(60,mat('#bfe6ff',.1,co=1),'o'); HU=[(esf(0,0,-60,1,mat('#ffffff',1,em=.4),None,n=12),i) for i in range(5)]; TI=tiza(); BI=[esf(0,0,-60,.09,mat('#cfefff',.1,co=1),None,n=10) for _ in range(9)]
    ts,te=ev('splash'),ev('sale'); H_={}
    def pose(c,t,o):
        if c=='US' and t>=te+.6: x,y=o[0][:2]; o[0]=[x,y-.0,o[0][2]-.26]                      # asoma del agua
        return o
    def acc():
        import cara
        with vivo(): 
            g=vac(0,0,0,M.BO['US']); H_['h']=g; [torno([(.06,0),(.0,-.26-.10*(i%3))],mat('#dff4ff',.05,co=1),g,.9*math.cos(a)*.72,-.62-.2*abs(math.sin(i)),-.40-.12*(i%2),n=8) for i,a in enumerate([.3+.4*i for i in range(7)])]
    def anima(t):
        NV.pon(t); con_tiza(M.BO,TI,t); 
        if H_: ve(H_['h'],t>te and not M.BO['US'].get('ho'))
        def f(i):
            for tb in(ts,te):
                u=t-tb; q=random.Random(i+int(tb*7)); a=q.uniform(0,6.283)
                if 0<u<1.1: v=q.uniform(1,3.2); z=q.uniform(4,8)*u-7*u*u-.2; return ((1.1*math.cos(a)*(.5+u*v*.6),.3+.9*math.sin(a)*(.5+u*v*.5),z),q.uniform(.05,.12),0,1.2) if z>-.3 else None
            return None
        GO.pon(f)
        o=M.BO['FI'].location
        for h,i in HU: v=(t*.5+i/5)%1; h.location=(o[0]-1.0+.14*math.sin(i*2+t),o[1]-.7,o[2]+.1+.9*v); s=(.05+.12*v)*min(1,(1-v)*3); h.scale=(s,)*3
        for i,b in enumerate(BI): v=(t*1.3+i/9)%1; b.location=(.7*math.cos(i*2.4),.3+.5*math.sin(i*1.9),-.30+.03*v) if ts+.3<t<te+.3 else (0,0,-60); b.scale=(.09*math.sin(v*3.14),)*3
    return dict(w=((.3,-9.4,2.6),(.3,1.2,1.25),32),anima=anima,pose=pose,acc=lambda:(acc(),None)[1],sol=(1.3,.9),espejo=(.16,0,5))
# ================================================================= TORNADOS
class Torn:
    def __init__(s,h,r,col='#8d949c',n=20,sd=1):
        s.g=vac(0,0,-60); s.R=[]; q=random.Random(sd); s.h=h
        for i in range(n):
            u=i/(n-1); R=r*(.10+.90*u**1.5); m=mat([col,'#a4aab0','#787f88'][i%3],.95,bump=.6,esc=5,var=.15); o=torno([(R*.80,-h/n*.55),(R*1.02,-h/n*.35),(R*1.08,h/n*.25),(R*.86,h/n*.62)],m,s.g,0,0,h*u+.1,n=30,on=lambda a,j,i=i:.07*math.sin(3*a+i)+.04*math.sin(7*a+i*2)); s.R.append((o,u,i))
        s.D=[(caja(0,0,0,q.uniform(.10,.26)*r/1.6,.05,q.uniform(.10,.4)*r/1.6,mat(q.choice(['#8a5a34','#6b4a32','#5fae3c','#c8a060']),.8),s.g,.01),q.uniform(0,6.28),q.uniform(.1,.95),q.uniform(1.1,1.5)) for _ in range(12)]; s.r=r
    def pon(s,t,x,y,z=0,e=1.,vel=1.):
        s.g.location=(x,y,z); s.g.scale=(e,)*3
        for o,u,i in s.R: o.location.x=s.r*.34*math.sin(t*2.2*vel+u*4.4)*u; o.location.y=s.r*.26*math.cos(t*1.9*vel+u*4.0)*u; o.rotation_euler=(.05*math.sin(t*3+i),.05*math.cos(t*2.6+i),t*9*vel+i*.7)
        for o,a,u,k in s.D: R=s.r*(.12+.9*u**1.5)*k; o.location=(R*math.cos(a+t*5.5*vel),R*math.sin(a+t*5.5*vel),s.h*u); o.rotation_euler=(t*5+a,t*4,t*3)
def S_llano():
    import __main__ as M; cielo('#4f6b62','#c3cf9a',.75); sol(.95,-1.0,2.1,(1,.95,.72),.12); area(2,-12,6,0,0,1.5,560,7,(.86,.95,.88))
    with suelo(): ter(lambda x,y:.04*rui(x,y,.6)+(1.6*ss((y-26)/40)*(1+.6*rui(x,y,.06)) if y>26 else 0),'#a9b352',x=(-80,80),y=(-9,150),n=(120,90),bump=.8,esc=8,var=.22)
    for i in range(12): esf(-60+i*11,95+Q.uniform(-10,10),30+Q.uniform(-3,3),Q.uniform(9,14),mat('#59645f',1),None,(1.6,.8,.45),18)
    caja(0,9.5,.03,160,2.2,.05,mat('#c2a46a',.95,bump=.5,esc=6),None,0)
    for i in range(24): caja(-23+2*i,5.6,.55,.14,.12,1.1,mat('#f4efe4',.7),None,.02)
    [caja(0,5.55,z,46,.05,.14,mat('#f4efe4',.7),None,.01) for z in(.45,.9)]
    with vivo():
        GR=vac(-6.2,12.5,0); caja(0,0,1.7,5.0,4.2,3.4,mat('#b8302a',.75,bump=.3,esc=5,var=.08),GR,.04); malla([(-2.8,-2.4,3.3),(2.8,-2.4,3.3),(2.8,2.4,3.3),(-2.8,2.4,3.3),(-2.0,-2.4,4.6),(2.0,-2.4,4.6),(2.0,2.4,4.6),(-2.0,2.4,4.6),(0,-2.4,5.3),(0,2.4,5.3)],[(0,1,5,8,4),(3,7,9,6,2),(0,4,7,3),(4,8,9,7),(8,5,6,9),(5,1,2,6),(3,2,1,0)],mat('#7c8490',.6),GR); caja(0,-2.15,1.25,2.0,.08,2.5,mat('#f4efe4',.7),GR,.02); [caja(0,-2.2,1.25,.12,.06,3.0,mat('#b8302a',.7),GR,.01,ry=k*.67) for k in(-1,1)]; caja(0,-2.44,4.0,.9,.08,.9,mat('#f4efe4',.7),GR,.02)
        MO=vac(6.4,13,0); [tubo([(a*1.0,b*1.0,0),(a*.25,b*.25,6.2)],.06,mat('#8a8f98',.4,me=.7),MO) for a in(-1,1) for b in(-1,1)]; AS=vac(0,-.35,6.4,MO); [caja(.85*math.cos(i*.785),0,.85*math.sin(i*.785),1.4,.04,.30,mat('#e8e4da',.5,me=.3),AS,.01,ry=-i*.785) for i in range(8)]
        T_=[Torn(8.5,2.4,sd=i) for i in range(3)]; mn=Torn(1.35,.42,'#c4cad0',12,9); [ojo(mn.g,k*.15,-.34,.95,.10) for k in(-1,1)]; VA=Vaca(60,0,0,0,1.0); TI=tiza(); PJ=Part(70,mat('#8f9a52',.8),'q'); PO=[torno([(.10,0),(.10,2.6)],mat('#8a5a34',.8,bump=.4),None,x,.2,0,n=12) for x in(-2.55,2.35)]
    tm,tg,tv,ta=ev('mini'),ev('grandes'),ev('volar'),ev('aspira'); PP=[(-13,30),(2,38),(15,31)]
    def anima(t):
        u=ss((t-tm+.3)/1.2); mn.pon(t,-7+3.4*u+.25*math.sin(t*1.3),.9+.2*math.cos(t),0,1 if tm-.3<t<tg+1.5 else .001)
        for i,T in enumerate(T_): v=ss((t-tg+.2-.25*i)/1.6); w=ss((t-tv)/6); x,y=PP[i]; T.pon(t+i,x+(1-v)*(-9 if x<0 else 9)+1.5*math.sin(t*.6+i),y-(y-15-2*i)*w,-9*(1-v),1.0,.8) if t>tg-.3 else T.pon(t,0,0,-80)
        k=max(0,t-tv); GR.location=(-6.2+2.4*k+1.2*math.sin(k*2),12.5+.8*k,1.6*k*k*.8+.05*math.sin(t*30)*(t>tg)); GR.rotation_euler=(.35*k*math.sin(k),.25*k,1.1*k)
        k2=max(0,t-tv-.5); MO.location=(6.4-1.6*k2,13+.8*k2,1.5*k2*k2); MO.rotation_euler=(.3*k2,-.4*k2,.9*k2); AS.rotation_euler=(0,t*(1.5+14*ss((t-tg)/2)),0)
        k3=t-tv-.9; 
        if k3>0: VA.pon(t,5.6-2.6*k3,6.0,1.5+1.2*k3+.4*math.sin(t*2),(.25*math.sin(t*2),.35*math.sin(t*1.7),.5*math.sin(t*.9)),True,.6)
        else: VA.pon(t,60,0,0,0)
        vi=ss((t-tg)/1.5); PJ.pon(lambda i:((((i*3.7+t*(9+i%5))%26)-13,-3+(i*1.9)%11,.3+(i*.77)%4+.3*math.sin(t*5+i)),.10+.05*(i%3),t*7+i,t*5+i) if vi>.1 and i<70*vi else None)
        con_tiza(M.BO,TI,t)
    def pose(c,t,o):
        k=ss((t-tg)/1.2)*(t<ta+.1); o[2][1]+=.30*k+.06*k*math.sin(t*11); o[0][0]+=.05*k*math.sin(t*13); return o
    return dict(w=((0,-10.2,2.0),(0,4,2.35),30),cams=dict(granero=((2,-7,2.2),(-2.5,12.5,4.6),32),vacav=((3.4,-3.4,2.0),(3.0,6,3.0),36)),anima=anima,pose=pose,sol=(.8,.5))
def S_dentro():
    import __main__ as M; cielo('#8fa39a','#cfd8c4',.8); area(0,-6,9,0,1,0,900,8,(.95,1,.92)); area(-7,-6,2,0,0,1,240,5,(1,.9,.75)); sol(.3,.2,1.6,(1,1,.95),.2)
    with vivo():
        PR=[]; q=random.Random(4)
        for i in range(35):
            z=-34+i*1.35; m=mat(['#7e8a88','#93a09c','#6c7876'][i%3],.95,bump=1.2,esc=1.3,var=.22); o=torno([(12.6,-.75),(12.0,-.35),(12.4,.1),(11.9,.45),(12.6,.78)],m,None,0,1.5,z,n=60,on=lambda a,j,i=i:.05*math.sin(4*a+i)+.03*math.sin(9*a+2*i),tap=False); o['nosom']=1; PR.append((o,i))
        FL=[]
        c=vac(); caja(0,0,.8,2.2,1.8,1.6,mat('#f4e4c0',.7),c,.04); malla([(-1.3,-1.1,1.6),(1.3,-1.1,1.6),(1.3,1.1,1.6),(-1.3,1.1,1.6),(-1.3,0,2.6),(1.3,0,2.6)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(3,2,1,0)],mat('#4a7ab8',.7),c); caja(0,-.92,.55,.5,.06,1.1,mat('#8a3a2a',.6),c,.02); [caja(s*.7,-.92,1.0,.4,.06,.45,mat('#ffca70',.4,em=1.5),c,.01) for s in(-1,1)]; FL.append((c,-5.0,5.2,2.6,.5))
        b=vac(); torno([(.07,0),(.07,1.2)],mat('#8a5a34',.8),b,n=10); caja(0,0,1.35,.42,.72,.40,mat('#2456b8',.4,co=.5),b,.08); caja(.25,-.1,1.55,.04,.05,.34,mat('#e0303c',.5),b,.01); FL.append((b,3.9,2.0,2.4,.9))
        s_=vac(); caja(0,0,.42,1.3,.9,.34,mat('#c0504a',.9),s_,.12); caja(0,.38,.85,1.3,.24,.75,mat('#c0504a',.9),s_,.10); [caja(k*.62,0,.55,.24,.9,.55,mat('#a83e3a',.9),s_,.10) for k in(-1,1)]; FL.append((s_,4.8,4.6,.4,.7))
        d=vac(); torno([(.50,-.12),(.62,-.08),(.62,.08),(.50,.12)],mat('#1c1c22',.8),d,n=26); torno([(.32,-.10),(.32,.10)],mat('#c9d0da',.3,me=.8),d,n=20); FL.append((d,-3.4,2.4,-.1,1.4)); 
        for i in range(8): o=vac(); caja(0,0,0,q.uniform(.5,1.2),.06,.18,mat('#a8784a',.8,bump=.3,esc=6),o,.01); FL.append((o,q.uniform(-6,6),q.uniform(1,6),q.uniform(-1,5),q.uniform(.8,1.8)))
        VA=Vaca(60,0,0,0,1.0,gafas=True); PE=caja(.62,-.62,.10,.9,.04,.70,mat('#f2efe6',.9),VA.k,.01,rx=.25); texto3('MOO NEWS',.62,-.72,.32,.16,mat('#1b1822',.8),VA.k,.004).data.bevel_depth=0; [caja(.62,-.70+.02*i,.12-.12*i,.7,.02,.03,mat('#6a6a70',.8),VA.k,0) for i in range(3)]
        PC=vac(0,0,-60); torno([(.30,0),(.34,.03),(.30,.07)],mat('#c9d0da',.2,me=.8),PC,n=30); [torno([(.26,.07+.06*k),(.27,.10+.06*k),(.25,.12+.06*k)],mat('#e0a860',.7),PC,n=30) for k in range(3)]; esf(.02,0,.30,.07,mat('#ffe27a',.4),PC,(1.2,1.2,.6),10); TI=tiza()
    tv,tp=ev('vaca2'),ev('para')
    def anima(t):
        g=t if t<tp else tp+.35*(1-math.exp(-(t-tp)*3)); ca=max(0,t-ev('caen')-.15)
        for o,i in PR: o.rotation_euler=(0,0,g*(1.5+.12*(i%4)))
        for i,(o,x,y,z,v) in enumerate(FL): o.location=(x+.35*math.sin(g*.7*v+i),y+.3*math.cos(g*.6*v+i),z+.30*math.sin(g*1.1*v+i*2)-14*ca*ca); o.rotation_euler=(.25*math.sin(g*.6+i),.35*math.sin(g*.8*v+i),.6*math.sin(g*.4+i)+(g*.8 if i>3 else 0))
        u=(t-tv)/2.6; VA.pon(t,5.6-6.6*ss(u*.9),1.9,1.0+.18*math.sin(t*1.4)-14*ca*ca,(.10*math.sin(t),.12*math.sin(t*1.2),-.35)) if t>tv-.1 else VA.pon(t,60,0,0,0)
        o=M.BO['CA']; PC.location=(o.location.x-.95,o.location.y-.45,o.location.z-.25-14*ca*ca) if not o.get('ho') else (0,0,-60); con_tiza(M.BO,TI,t)
    zc=lambda t:-9*max(0,t-ev('caen')-.1)**1.4
    def pose(c,t,o):
        u=t-ev('caen')-.1
        if u>0: o[0][:2]=dict(US=[-1.7,0],CA=[1.6,.2],TV=[.1,-1.6])[c]; o[0][2]=(.42 if c=='TV' else .88)+.72+zc(t)+.25*math.sin(u*5+len(c)+ord(c[0])); o[2][1]=.45*math.sin(u*8+ord(c[0])); o[2][0]=.1
        return o
    def cae_(t): z=zc(t); return (0,-8.0,z+1.9),(0,1,z+1.6),34
    return dict(pose=pose,w=((0,-8.6,1.7),(0,2,1.75),32),cams=dict(caida=cae_,vaca2=((-.6,-6.4,2.0),(1.2,2,2.0),34)),anima=anima,sol=(0,0))
# ================================================================= ARENA SIN TAZA
def S_robo():
    import __main__ as M; A=arena(taza_=False)
    with vivo():
        GA=Ganso(-1.2,2.4,0,-.15,1.15) if 0 else Ganso(-4.35,1.75,0,.35,1.2); PO=Polvo(); s=tubo([(.42*math.cos(a),.42*math.sin(a)*.98,0) for a in[i*.42 for i in range(16)]],.02,mat('#8a5a34',.4)); s.location=(-2.75,1.55,.99); LZ=punto(-2.75,.2,4.0,0,(1,.9,.7)); TI=tiza()
    def anima(t): A['pon'](t); GA.pon(t,[a for a in evs('honk')],evs('ganso3')); con_tiza(M.BO,A['ti'],t); PO.pon(t,[(T0_()+.45,0,-.3,.05,1.)]); TI.location=(0,0,-60)
    T0_=lambda:esc.T0
    return dict(w=((0,-9.6,2.7),(0,2.2,1.9),31),anima=anima,sol=(.9,.6))
# ================================================================= MERCADO
def loro(c1,c2): 
    g=vac(); a,b=mat(c1,.6,var=.1),mat(c2,.6); esf(0,0,.32,.20,a,g,(.85,.85,1.35),18); h=vac(0,-.03,.60,g); esf(0,0,.06,.17,a,h,(1,1,.95),16); esf(0,-.16,.02,.075,mat('#2a2630',.4,co=.5),h,(.7,1.1,1.15),12); [ojo(h,k*.09,-.11,.10,.045) for k in(-1,1)]; [esf(k*.17,.03,.32,.15,b,g,(.35,.9,1.35),12) for k in(-1,1)]; malla([(-.07,.10,.12),(.07,.10,.12),(.05,.20,-.35),(-.05,.20,-.35)],[(0,1,2,3)],b,g); return g,h
def platano(p,x=0,y=0,z=0,s=1.): g=vac(x,y,z,p); tubo([(-.22*s,0,.10*s),(-.08*s,0,-.03*s),(.08*s,0,-.03*s),(.22*s,0,.10*s)],.055*s,mat('#ffd52e',.5,co=.3),g); esf(.235*s,0,.12*s,.03*s,mat('#5a4020',.8),g,n=6); return g
def S_mercado():
    import __main__ as M; luz((.7,-.65),3.6,(1,.94,.80),'#4aa3e0','#e2f4d8',.95)
    with suelo(): ter(lambda x,y:.03*rui(x,y,.9)+(2.5*ss((y-10)/18) if y>10 else 0),'#b98a58',x=(-30,30),y=(-9,40),n=(90,60),bump=.5,esc=7,var=.12)
    for i in range(16): a=-15+i*2; hojas(a,Q.uniform(8,11),.2,Q.uniform(2.0,3.2),9,i); 
    for i in range(9): palmera(-16+i*4,Q.uniform(9,14),Q.uniform(5,8),i)
    for i in range(7): arbol(-18+i*6,18+Q.uniform(-2,2),Q.uniform(7,10),Q.choice(['#2f8a3a','#3f9a3c','#257a3c']),None,i,1)
    def puesto(x,y,c,fr,w=2.6):
        g=vac(x,y,0); [torno([(.06,0),(.06,2.9 if b>0 else 2.4)],mat('#9a7a4a',.8,bump=.4),g,a*w/2,b*.7,0,n=8) for a in(-1,1) for b in(-1,1)]; caja(0,-.2,.45,w,1.2,.9,mat('#a8743e',.8,bump=.4,esc=5,var=.15),g,.03)
        for i in range(8): k=-w/2-.1+(i+.5)*(w+.2)/8; malla([(k-(w+.2)/16,.8,2.95),(k+(w+.2)/16,.8,2.95),(k+(w+.2)/16,-1.0,2.3),(k-(w+.2)/16,-1.0,2.3)],[(0,1,2,3)],mat(c if i%2 else '#fff4e2',.85),g)
        for i in range(26): esf(Q.uniform(-w/2+.2,w/2-.2),Q.uniform(-.65,.25),.98+Q.uniform(0,.22),.13,mat(fr[i%len(fr)],.35,co=.5),g,n=12)
    puesto(-6.2,3.4,'#e0483a',['#e0483a','#ff9a2a']); puesto(6.6,3.4,'#2f8ad0',['#8a3ab0','#58b05a','#ffd23f']); puesto(-2.6,5.2,'#ffc83a',['#6aa83a','#d8e04a']); puesto(3.0,5.4,'#58b05a',['#ff7a5a','#ffb52e'])
    bomb([(-9,3,3.4),(-3,2.6,3.9),(3,2.6,3.9),(9,3,3.4)],10,('#ffd98a','#ff8a5a','#7fe0a0'),.09,.6)
    [piedra(x,y,r,'#8a7a68',i) for i,(x,y,r) in enumerate(((-7,-1,.3),(7.4,.4,.35),(-5,.8,.2)))]
    with suelo(): pass
    with vivo():
        LO=[]; COL=[('#e8353d','#2f7fe0'),('#36b56a','#ffd23f'),('#ffc83a','#2f7fe0'),('#2f9ae0','#ffb52e'),('#ff7a3a','#36b56a'),('#8a4ad0','#ffd23f'),('#e8353d','#ffd23f')]
        tubo([(-4.4,1.6,2.55),(-1,1.75,2.40),(2.6,1.7,2.45),(5.4,1.6,2.6)],.07,mat('#7a5532',.9,bump=.6,esc=8))
        for i in range(7): g,h=loro(*COL[i]); g.location=(-3.6+i*1.32,1.65,2.46-.02*abs(i-3)); g.scale=(1.35,)*3; LO.append((g,h,i))
        PL=[platano(None,0,0,-60,1.25) for _ in range(46)]; TI=tiza(); H_=vac(0,0,-60)
    tl,tb=ev('loros'),ev('bananas'); rg=[(random.Random(i).gauss(0,.62),random.Random(i+99).uniform(-.75,.55),random.Random(i+7).uniform(0,1.1),random.Random(i+3).uniform(0,6.28)) for i in range(46)]
    def anima(t):
        for g,h,i in LO: a=(t-tl)*3.1-i*.55; act=t>tl and (int((t-tl)*4.2)%7==i or (int((t-tl)*6.5)%7==(i*3)%7 and t>tl+2)); h.rotation_euler=(.25*act*math.sin(t*20),.12*math.sin(t*1.3+i),.5*math.sin(t*.9+i*1.7)); g.location.z=2.46-.02*abs(i-3)+.10*act*abs(math.sin(t*13)); g.rotation_euler=(0,.08*math.sin(t*1.7+i),0)
        U=M.BO['US'].location
        for i,p in enumerate(PL):
            x,y,d,a=rg[i]; u=t-tb-d*.9
            if u<0: p.location=(0,0,-60); continue
            zf=max(.08,1.35*math.exp(-(x/.62)**2)*math.exp(-((y+.1)/.6)**2)*(i/46)+.10); z=max(zf,7-9*u*u); p.location=(-1.4+x*1.25,-.55+y*.8,z); p.rotation_euler=(a if z>zf else a*.3,a*2 if z>zf else .4*math.sin(a),a)
        con_tiza(M.BO,TI,t)
    def pose(c,t,o):
        if c=='PG': k=t*3.4; o[0][0]+=.12*math.sin(k); o[0][2]+=.13*abs(math.sin(k)); o[2][1]+=.10*math.sin(k)
        if c=='US' and t>tb+.5: o[0][2]-=.10
        return o
    def acc():
        with vivo():
            g=vac(0,.1,.72,M.BO['PG'])
            for i in range(11): a=math.pi*(.08+.84*i/10); m=mat(['#e8353d','#ffc83a','#36b56a','#2f9ae0','#ff7ad0'][i%5],.7); esf(.62*math.cos(a),0,.62*math.sin(a)+.02,.16,m,g,(.55,.25,2.0),12).rotation_euler=(0,math.pi/2-a,0)
            torno([(.72,-.04),(.74,.04),(.70,.12)],mat('#7a4a22',.8,bump=.4),g,n=40)
    return dict(w=((0,-9.4,2.2),(0,2,1.75),32),cams=dict(loros=((-.4,-4.6,2.3),(-.2,1.7,2.35),34)),anima=anima,pose=pose,acc=lambda:(acc(),None)[1],sol=(.6,.5))
# ================================================================= EL ARBUSTO
def S_arbusto():
    import __main__ as M; cielo('#16286a','#466aa8',.95); sol(.7,.7,1.5,(.6,.72,1),.1); area(-5,-10,6,0,0,1,620,6,(.80,.86,1)); 
    with suelo(): ter(lambda x,y:.03*rui(x,y,.8)+(1.5*ss((y-12)/22)*(1+.5*rui(x,y,.1)) if y>12 else 0),'#4f8a52',x=(-40,40),y=(-9,70),n=(90,70),bump=.8,esc=8,var=.2)
    for i in range(20): arbol(-26+i*2.8,12+Q.uniform(-2,5),Q.uniform(4,6.5),Q.choice(['#2f6a4a','#35754a','#2a5f4a']),None,i,.2)
    casa(-7.5,9,4.5,4,3.4,'#c8788a',(3,2),'#5a3a5a'); util.VAR='n'; casa(7.4,9.4,4.8,4,3.6,'#d8b070',(3,2),'#4a4a6a'); farola(2.6,4.6,3.6); farola(-3.6,5.2,3.6); util.VAR='d'
    for i in range(60): esf(Q.uniform(-60,60),80,Q.uniform(12,46),Q.uniform(.08,.18),mat('#fff6d8',.5,em=9),n=6)
    esf(14,76,30,3.0,mat('#fff3cf',.6,em=2.6),n=32); caja(2.6,3.9,.45,2.2,.5,.10,mat('#8a5a34',.6),None,.03); [caja(2.6+k*.9,3.9,.22,.1,.4,.44,mat('#23262e',.5),None,.01) for k in(-1,1)]
    with vivo():
        BU=vac(-.1,-.75,0); q=random.Random(3); G=[mat(c,.9,bump=.9,esc=9,var=.22) for c in('#3f8a45','#4a9a4c','#357a3f')]
        for i in range(34): a=-1.95+3.9*i/33; y=q.uniform(-.60,-.30); tv=.35<a<1.35; esf(a,y,q.uniform(.0,.20)*(0 if tv else 1),q.uniform(.24,.36)*(.55 if tv else 1),G[i%3],BU,(1,1,.9),16)
        RA=[tubo([(x,.25,.3),(x+.12*s,.2,1.5),(x+.4*s,.2,2.1)],.035,mat('#6b4526',.9),BU) for x,s in((-1.7,-1),)]; HJ=[esf(x,.18,z,.2,G[i%3],BU,(1,.4,.6),12) for i,(x,z) in enumerate(((-1.9,2.1),(-1.65,1.9),(-2.15,2.2)))]
        GA=vac(0,0,-60); torno([(.30,0),(.33,.04),(.31,.09),(.01,.10)],mat('#d89a50',.8,bump=.3),GA,n=26); [esf(.17*math.cos(i*1.3),.17*math.sin(i*1.3),.09,.04,mat('#4a2a18',.5),GA,n=8) for i in range(5)]
        LU=[(esf(0,0,-60,.035,mat('#d8ff7a',.4,em=16),None,n=8),i) for i in range(14)]; TI=tiza()
    tg,tm=ev('galleta'),ev('mochila'); H_={}
    def acc():
        with vivo():
            for c,cc in(('US',2),('TV',2)):
                g=vac(0,0,.80,M.BO[c]); [esf(.5*math.cos(i*.9),.1+.35*math.sin(i*.9),.05+.12*(i%3),.24,G[i%3],g,(1,1,.8),12) for i in range(7)]
            H_['mo']=mochila(M.BO['TV']); g=vac(0,.0,.92,M.BO['GB']); H_['so']=g; m=mat('#1a1c26',.5,co=.4); torno([(.62,-.12),(.66,-.06),(.40,-.04),(.38,.55),(.02,.58)],m,g,n=44); torno([(.405,0),(.40,.14)],mat('#c0243a',.6),g,n=44)
    def anima(t):
        BU.rotation_euler=(0,.02*math.sin(t*2.2),0); BU.location.z=.03*abs(math.sin(t*3.1)); con_tiza(M.BO,TI,t); o=M.BO['GB']
        u=t-tg
        if H_ and u>-.2: H_['so'].location=(0,0,.92+.55*ss((u+.15)/.3)*(1-ss((u-1.6)/.4))); H_['so'].rotation_euler=(0,-.55*ss((u+.15)/.3)*(1-ss((u-1.6)/.4)),0)
        GA.location=(o.location.x-.1-.75*min(1,max(0,u)*1.6),o.location.y-.75,max(.05,1.9-3.6*u*u) if u>0 else -60) if not o.get('ho') else (0,0,-60); GA.rotation_euler=(1.2*(1-cl(u/.7)),u*4 if u<.7 else 0,0)
        for l,i in LU: l.location=(-4+(i*2.3)%9+.6*math.sin(t*.6+i*2),2.2+(i*1.7)%6,.9+(i*.37)%1.9+.3*math.sin(t*.9+i)); l.scale=(.035*(.4+.6*abs(math.sin(t*2+i))),)*3
    return dict(w=((-.1,-8.2,1.9),(.2,2,1.5),34),cams=dict(espia=((1.6,-4.4,2.0),(2.6,3.1,1.0),46),mochila=((2.6,-3.3,1.05),(.85,-1.0,.62),44)),anima=anima,acc=lambda:(acc(),None)[1],sol=(-.7,.6))
def mochila(p):
    g=vac(.15,.95,.05,p); m=mat('#8a5ad0',.8,bump=.3,esc=16); esf(0,.35,0,.85,m,g,(1.05,.75,1.1),24); caja(0,1.0,-.2,.9,.3,.6,mat('#a97ae0',.8),g,.12)
    MB=mat('#ffffff',.16,co=.8); torno([(.46,.55),(.50,1.35),(.44,1.35),(.42,.60)],MB,g,0,.25,0,n=32); tubo([(.46,.25,1.15),(.95,.25,1.2),(.95,.25,.72),(.46,.25,.70)],.08,MB,g); texto3('#1',0,-.26,1.02,.42,mat('#d5303a',.4),g,.01); return g
