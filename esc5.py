"""pruebas de países: población, presupuesto militar, cine, turismo y comida"""
from esc4 import *
import esc,inspect
ev=lambda *a:esc.ev(*a); evs=lambda n:esc.evs(n)
class _Sx:
    def __getitem__(s,k): return esc.S0[k]
    def get(s,k,d=None): return esc.S0.get(k,d)
S0=_Sx()
def mini(f,r=.27):
    """bolita con ojos: molde y copias que comparten malla"""
    g=vac(0,0,-60); esf(0,0,0,1,bandera(f'fl/{f}.png'),g,n=24)
    B=mat('#ffffff',.3,em=.1); K=mat('#0a090d',.4)
    for s in(-1,1): esf(s*.32,-.86,.16,.27,B,g,(1,.45,1.25),14); esf(s*.30,-.985,.17,.14,K,g,(1,.45,1.25),12)
    g.scale=(r,)*3; return g
class Gente:
    def __init__(s,f,n,dest,sale,r=.27,sd=1):
        q=random.Random(sd); s.G=[mini(f,r*q.uniform(.85,1.15)) for _ in range(n)]; s.D=[dest(q,i) for i in range(n)]; s.S=[sale(q,i) for i in range(n)]; s.q=[(q.uniform(0,6.28),q.uniform(5,8),q.uniform(-.4,.4),q.uniform(0,1)) for _ in range(n)]
    def pon(s,t,t0,dur,ex=0.,mov=lambda i,t:(0,0,0)):
        for i,g in enumerate(s.G):
            f,w,rz,u0=s.q[i]; u=(t-t0-u0*dur)/.75; r=g.scale[0]
            if u<0: g.location=(0,0,-60); continue
            u=min(1,u); a,b=s.S[i],s.D[i]; m=mov(i,t); x,y=a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u; z=a[2]*(1-u)+b[2]*u+4*.7*u*(1-u)
            h=(.05+.22*ex)*abs(math.sin(t*w*(.7+.5*ex)+f)); g.location=(x+m[0],y+m[1],z+r+h+m[2]); g.rotation_euler=(0,.10*math.sin(t*w*.5+f),rz+.25*math.sin(t*.8+f))
def S_estacion():
    import __main__ as M; luz((1.05,-.85),3.6,(1,.85,.66),'#5aa0e6','#ffd9ae',.95)
    with suelo(): ter(lambda x,y:.03*rui(x,y,.8)+(3.2*ss((abs(x)-12)/16)*(1+.5*rui(x,y,.1)) if abs(x)>12 else 0)-.02,'#79b84a',x=(-60,60),y=(-9,130),n=(110,80),bump=.6,esc=6,var=.18)
    XT=3.7; via(-XT,-9,100); via(XT,-9,100); via(0,-.2,100)
    with suelo(): caja(0,-1.6,.02,19,3.4,.06,mat('#c9c2b6',.8,bump=.2,esc=9,var=.06),None,.02); caja(0,.0,.06,19,.16,.02,mat('#ffd23f',.6),None,0)
    for i in range(20): s=(-1)**i; arbol(s*Q.uniform(11,22),6+i*4,Q.uniform(3.5,6),Q.choice(['#4fa23c','#3f8f3a','#8ab84a']),None,i,.8)
    nubes(95,24,8,5); monte(-40,110,40,22,'#7c93b8','#f4f8ff',2,60); monte(36,118,46,28,'#7c93b8','#f4f8ff',6,60)
    tg,tc,tb,to,tv,tr=ev('gus'),ev('gcn'),ev('gin'),ev('ola'),ev('vacac'),ev('vuelta')
    with vivo():
        A=tren('#dfe6ee',3.0,-XT,2.0,2); B=tren('#ffffff',5.4,XT,2.0,2); C_=tren('#ff9a3a',3.4,0,2.4,3); VA=Vaca(40,3,0,0,.95); TI=tiza()
        DU=vac(0,0,-60); torno([(.30,0),(.34,.10),(.28,.12)],mat('#c89a5a',.7,bump=.4,esc=9),DU,n=28); esf(0,0,.24,.17,mat('#fff6e6',.5),DU,(1.1,1,.8),18)
        def lado(s):
            def f(q,i):
                if i%3==0: return (s*q.uniform(4.6,8.3),q.uniform(-2.9,.2),.08)
                return (s*q.uniform(1.1,7.6),q.uniform(-.25,1.5),.08)
            return f
        U=Gente('us',26,lado(-1),lambda q,i:(-XT+1.2*(-1)**i,3+q.uniform(0,3),1.6),.27,1); N=Gente('cn',44,lado(1),lambda q,i:(XT+1.2*(-1)**i,3+q.uniform(0,4),1.6),.25,2)
        def dest(q,i):
            if i<12: return (q.uniform(-.75,.75),3.6+i*.9,3.02)
            if i<34: return (q.uniform(-7.5,7.5),-3.05-q.uniform(0,.35),.02)
            return (q.uniform(-8.2,8.2),q.uniform(-2.9,1.3),.08)
        I_=Gente('in',96,dest,lambda q,i:(q.uniform(-1.1,1.1),2.6+q.uniform(0,5),2.4),.26,3)
        PO=Polvo()
    # nadie pisa a los protagonistas
    P0=[(-2.4,-1.2,1.15),(2.3,-1.0,1.1),(0,-2.3,.6),(2.35,-2.1,1.1),(4.9,-1.3,1.1),(-1.5,-1.2,1.1),(2.0,-1.2,1.1),(.45,-2.2,.6)]
    for G in(U,N,I_):
        for i,(x,y,z) in enumerate(G.D):
            if z>1: continue
            for a,b,r in P0:
                d=hy(x-a,y-b)
                if d<r+.28: x,y=a+(x-a)/max(d,.01)*(r+.30),b+(y-b)/max(d,.01)*(r+.30)
                if abs(x-a)<.75*r and y<b: y=1.0+.05*i%1.2          # ni tapan la cara desde la cámara
            G.D[i]=(x,y,z)
    def anima(t):
        k=cl((t-tb)/1.3); C_.location=(0,2.4+70*(1-eo(k)) if t>tb-.2 else 200,0)
        A.location.y=2.0; B.location.y=2.0; olea=ss((t-to)/.5)*(1-ss((t-tr+.05)/.05))
        mv=lambda i,t:(-.9*olea*((t-to)*1.1+.3*math.sin(t*7+i)) if t<tr else 0,.10*olea*math.sin(t*9+i*2),0)
        ex=.5+.5*olea; U.pon(t,tg-.6,.9,.45); N.pon(t,tc,1.6,.45); I_.pon(t,tb+1.2,2.6,ex,lambda i,t:(0,0,.10*olea*abs(math.sin(t*11+i))))
        if tv-.1<t<tr: VA.pon(t,-4.35,.35,.45,-.55,0)
        else: VA.pon(t,40,3,0,0)
        con_tiza(M.BO,TI,t); w=ss((t-tr-2.6)/1.0)
        if t>=tr and not M.BO['CN'].get('ho'): a,b=M.BO['CN'].location,M.BO['US'].location; DU.scale=(1-ss((t-tr-6.2)/.6)*.999,)*3; DU.location=(a[0]*(1-w)+(b[0]+.18)*w-.75*(1-w),-2.15-.17*w,(.75-.38*w)+.5*math.sin(w*3.1))
        else: DU.location=(0,0,-60)
        PO.pon(t,[(next((m[0]+m[5] for m in S0['M'] if m[1]=='cae'),1e9),2.35,-2.1,.05,1.1)])
    def pose(c,t,o):
        if c=='US' and to<=t<tr:
            u=t-to; o[0]=[-2.4-1.15*min(u,2.6)*ss(u/.6),-1.0+.3*ss(u/.8),.9+.62*ss(u/.35)+.10*math.sin(t*9)]; o[2][1]=.16*math.sin(t*6.1); o[2][0]=-.12
            if t>=tv: o[0]=[-6.1,-.35,1.45+.06*math.sin(t*7)]; o[2][2]=.35
        return o
    X=dict(wcn=((1.6,-8.6,3.0),(2.6,.6,1.2),36),wtren=((.2,-9.6,1.5),(0,3.2,1.9),33),wmar=((0,-11.6,4.6),(0,.4,1.35),36),vacac=((-5.1,-5.6,2.0),(-5.2,-.1,1.35),40))
    return dict(tity=560,w=((0,-10.8,2.7),(0,2.4,1.75),36),cams=X,anima=anima,pose=pose,sol=(1.2,.8))
# ================================================================= LA BALANZA, OTRA VEZ
class S_escala:
    def __new__(cls):
        A=arena(); import __main__ as M; HB=1.25; LB=3.25; BY=-1.0; PU=Publico()
        TU=next((m[0] for m in S0['M'] if m[1]=='vuela' and m[2]=='US'),1e9)+1.1; tb=ev('balanza'); LZ=ev('lanza'); TC=ev('caen5'); TT=next((l[0] for l in S0['L'] if l[5].startswith('Nine hundred')),1e9)
        LL=dict(CN=ev('p1')+.8,RU=ev('p2')+.8,DE=ev('p3')+.8,IN=ev('p3')+1.0,GB=ev('p4')+1.0)
        with vivo():
            PO=Polvo(); AZU=mat('#2456b8',.38,co=.5); ORO=mat('#f2b632',.22,me=.9); ROJO=mat('#d5303a',.38,co=.5); MET=mat('#c9d0da',.28,me=.9); CRE=mat('#fff4dc',.5,co=.2); OSC=mat('#23262f',.5,co=.3)
            BA=vac(0,BY,0); [tubo([(s*.95,k*.45,0),(s*.45,k*.45,.7),(0,k*.45,HB)],.09,AZU,BA) for s in(-1,1) for k in(-1,1)]; torno([(.14,-.62),(.14,.62)],ORO,BA,0,0,HB,n=28).rotation_euler=(math.pi/2,0,0)
            VI=vac(0,0,HB,BA); caja(0,0,.02,2*LB+1.7,.85,.13,ROJO,VI,.05); [caja(x,0,.022,.22,.87,.135,ORO,VI,.03) for x in(-2.1,-1.05,1.05,2.1)]; [torno([(.95,.05),(1.02,.09),(1.02,.13),(.9,.10)],MET,VI,s*LB,0,0,n=48) for s in(-1,1)]
            torno([(.09,HB),(.09,2.5)],MET,BA,0,.35,0,n=16); DI=vac(0,.12,3.35,BA); torno([(1.18,0),(1.18,.16),(1.08,.20)],ORO,DI,n=72).rotation_euler=(math.pi/2,0,0); torno([(1.06,.18),(1.06,.205)],CRE,DI,n=72).rotation_euler=(math.pi/2,0,0)
            for i in range(11): a=math.radians(210-24*i); caja(.93*math.cos(a),-.215,.93*math.sin(a),.16 if i%5==0 else .10,.02,.035,OSC,DI,.005,ry=-a)
            AG=vac(0,-.24,0,DI); caja(.38,0,0,.86,.03,.07,ROJO,AG,.02); esf(0,-.26,0,.10,OSC,DI,(1,.5,1),20); NM=[(-1e9,texto3('$0',0,-.225,-.34,.36,OSC,DI,.012)),(TT+.2,texto3('$954',0,-.225,-.34,.36,ROJO,DI,.012))]; texto3('BILLION',0,-.22,-.66,.24,OSC,DI,.004).data.bevel_depth=0
            FU=Part(70,mat('#ffd23f',.4,em=8),'o')
        def angb(t):
            if t<TU: return 0.
            a=.17*M.mue(t-TU,1.8,5)
            for c,x in LL.items():
                if t>x: a-=(.05 if c!='RU' else .09)*math.exp(-5*(t-x))*math.sin((t-x)*16)
            if t>LZ: a=.17+.20*min(1.04,1.15*eo((t-LZ)/.10)-.15*ss((t-LZ-.1)/.3))
            return a
        VU=dict(RU=(-.55,11.5,.2,1.),CN=(-1.9,14.,-.3,1.7),IN=(1.2,15.,.2,.5),DE=(-3.0,13.,.4,2.1),GB=(.4,16.5,-.2,2.6)); SU=dict(RU=(-5.2,-1.0),CN=(-3.1,-2.0),IN=(-1.2,-2.4),DE=(-7.3,-1.8),GB=(-.2,-3.0))
        def pila(c,t):
            """sitio de cada uno en la torre de la izquierda"""
            a=angb(t); X,Z=-LB*math.cos(a),HB+LB*math.sin(a)+.10; r=M.Rr(c); ru=ss((t-LL['RU']+.05)/.18); gb=1 if t>LL['GB'] else 0
            sx=.05*math.sin(t*2.3)*(1+(t>LL['GB'])*1.2)
            if c=='RU': return [X+sx*.3,BY,Z+r],a*.4
            top=2*1.55*ru
            if c=='CN': return [X+sx,BY,Z+top+r-.03],sx
            if c=='DE': return [X-1.45+sx,BY-.05,Z+top-.30+r],-.10+sx
            if c=='IN': return [X+1.45+sx,BY-.05,Z+top-.34+r],.10+sx
            return [X+sx*1.6,BY,Z+top+1.68+r],sx*2
        def pose(c,t,o):
            if c in LL and t>=LL[c]:
                r=M.Rr(c); u=t-LL[c]; e=PU.pose(c,t) if o is None else o; k=M.ap(u)
                if t<LZ: P,ry=pila(c,t); z=.10*sum(math.exp(-6*(t-x))*abs(math.sin((t-x)*13)) for d,x in LL.items() if t>x and d!=c); return [[P[0],P[1],P[2]+z-(1-k)*r],[r/max(.5,k)**.5]*2+[r*k],[0,ry,.12*math.sin(t+ord(c[0]))]]
                P,_=pila(c,LZ); q=t-LZ; vx,vz,vy,gi=VU[c]
                if t<TC: return [[P[0]+vx*q,BY-vy*q,P[2]+vz*q-5.2*q*q],[r]*3,[0,gi*3.1*q,.2*math.sin(q*3)]]
                x,y=SU[c]; w=(t-TC-.05*list(LL).index(c))/.7; z=11*(1-min(1,w)**2) if w<1 else 0; k=1.1 if w<1 else M.ap(t-TC-.05*list(LL).index(c)-.7); return [[x,y,r*k+max(0,z)],[r/k**.5]*2+[r*k],[0,.35*math.sin(t*4+ord(c[0]))*math.exp(-.9*max(0,t-TC-.7)),.1]]
            if c in PUBL: return PU.pose(c,t,1 if LZ+.1<t<LZ+2 else 0)
            if c=='US' and t>=TU: 
                a=angb(t); r=.9; z=salto(t,LZ-.46,1.15,.46); k=o[1][2]/r; o[0]=[LB*math.cos(a),BY,HB-LB*math.sin(a)+.10+r*k+z]; o[2][1]+=a*.6
            return o
        def anima(t):
            A['pon'](t); con_tiza(M.BO,A['ti'],t); s=ss((t-tb)/1.); BA.location=(0,BY,-5.2*(1-s)); VI.rotation_euler=(0,angb(t),0)
            v=19.1*mue(t-TT-.2,1.5,5) if t>TT+.2 else 0; AG.rotation_euler=(0,-math.radians(210-12*max(0,min(20.5,v))),0); NM[0][1].hide_render=t>=TT+.2; NM[1][1].hide_render=t<TT+.2
            PO.pon(t,[(TU,LB,BY,.7,1.2)]+[(x,-LB,BY,1.8 if c in('CN','RU') else 4.6,1.4 if c=='RU' else .8) for c,x in LL.items()]+[(LZ,LB,BY,.3,1.6),(TC+.72,-4.2,-1.4,.05,1.8)])
            def f(i): u=(t-LZ-.02*(i%9))/1.1; a=i*2.4; return None if not 0<u<1 else ((-LB+math.cos(a)*2.6*u,BY,2+7*u*(.5+.5*((i*7)%10)/10)-3*u*u),.09*(1-u),a,1.3)
            FU.pon(f)
        def vuelo(t): q=max(0,t-LZ); z=5+11*q-3.6*q*q; return (-1.2,-15.5,3.4+.25*z),(-3.4,-1,max(2.6,z)),40
        X=dict(izq=((-1.6,-13.6,3.2),(-2.9,-1,3.9),38),vuelo=vuelo)
        ge=lambda c:([(LL['DE'],'plano'),(LZ,'susto'),(TC+.7,'mareo')] if c=='DE' else PU.gestos(c)) if c in PUBL else ([(LZ,'susto' if c!='IN' else 'feliz'),(TC+.7,'mareo' if c!='IN' else 'feliz')] if c in LL else [(TU-.3,'miedo')] if c=='US' else [])
        return dict(tity=600,espejo=(.11,.03,6),w=((0,-13.6,3.3),(0,0,3.35),32),cams=X,anima=anima,pose=pose,extra=PUBL,rad={**{c:.62 for c in PUBL},'DE':.80},gestos=ge,coro=PU.coro,sol=(.9,.6),lado=.3)
# ================================================================= CINE
def S_cine():
    import __main__ as M; cielo('#140c1c','#2a1626',.55); area(0,-9,7,0,2,2,520,6,(1,.86,.74)); area(0,3.6,5.5,0,-3,.6,420,5,(.72,.84,1))
    P=mat('#6a1626',.85,bump=.2,esc=18,var=.06); O=mat('#d9a441',.3,me=.8)
    with suelo(): caja(0,2,-.1,26,18,.2,mat('#4a1420',.7,bump=.4,esc=30,var=.1))
    caja(0,7.2,4.4,26,.3,9,P); [caja(s*11,1.5,4.4,.3,12,9,P) for s in(-1,1)]; caja(0,6.9,.25,26,.10,.5,mat('#2a0c14',.5,co=.3),None,.02)
    caja(0,6.95,4.2,12.2,.2,5.5,O,None,.10); caja(0,6.82,4.2,11.6,.10,4.95,mat('#dfe9f5',.7,em=.85),None,.03)
    CU=mat('#b01e30',.7,bump=.15)
    for s in(-1,1): [torno([(.36,.5),(.30,3.8),(.36,7.6)],CU,None,s*(6.6+i*.52),6.5-.12*(i%2),0,n=16) for i in range(6)]
    [torno([(.34,0),(.30,.5),(.0,.75)],CU,None,-8.8+i*.8,6.2,7.0,n=14).rotation_euler.__setitem__(0,math.pi) for i in range(23)]
    for x in(-9.4,9.4): torno([(.05,2.6),(.24,3.1),(.26,3.2)],O,None,x,4.4,0,n=20); punto(x*.96,4.0,3.7,90,(1,.8,.5),.2)
    FI=mat('#8a1a2a',.6,bump=.3,esc=14)
    for i in range(9): x=-7.2+i*1.8; caja(x,3.3,.85,1.35,.35,1.5,FI,None,.16); caja(x,2.85,.45,1.35,.85,.35,FI,None,.14)
    c1,c2,c3,tv=ev('c1'),ev('c2'),ev('c3'),ev('vacap'); TA=[c1+.25+.36*i for i in range(7)]+[c2+.15,c3+.10,c3+.45]
    with vivo():
        ME=[]; NU=mat('#23262f',.5); FN=mat('#2f3a66',.4,co=.4)
        for i in range(10):
            x,z=-4.4+(i%5)*2.2,5.25-(i//5)*2.25; g=vac(x,6.62,z); a=esf(0,0,0,1,bandera('fl/cn.png' if i==7 else 'fl/us.png'),g,(.80,.10,.80),40); b=esf(0,.02,0,1,FN,g,(.80,.10,.80),40); n=texto3(str(i+1),0,-.12,0,.95,mat('#ffd23f',.4,em=.8),g,.03); torno([(.80,-.05),(.90,-.02),(.90,.05),(.80,.07)],O,g,n=48).rotation_euler=(math.pi/2,0,0); ME.append((g,a,b,n,TA[i]))
        VA=Vaca(40,3,0,0,1.05); TI=tiza(); CB_=vac(-.55,-1.55,0); R1,R2=mat('#d5303a',.5),mat('#fff4e2',.6)
        for i in range(12): a0,a1=i*math.pi/6,(i+1)*math.pi/6; malla([(.26*math.cos(a0),.26*math.sin(a0),0),(.26*math.cos(a1),.26*math.sin(a1),0),(.36*math.cos(a1),.36*math.sin(a1),.62),(.36*math.cos(a0),.36*math.sin(a0),.62)],[(0,1,2,3)],R1 if i%2 else R2,CB_)
        q=random.Random(4); [esf(q.uniform(-.26,.26),q.uniform(-.26,.26),.62+q.uniform(0,.14),q.uniform(.06,.10),mat('#fff1c4',.8),CB_,n=8) for _ in range(46)]
        PC=[esf(0,0,-60,.07,mat('#fff1c4',.8),None,n=8) for _ in range(8)]; PO=Polvo()
    def anima(t):
        for g,a,b,n,ta in ME:
            u=t-ta; k=1 if u<0 else abs(math.cos(min(1,u/.30)*math.pi)); f=u>.15; a.hide_render=not f; b.hide_render=f; n.hide_render=f; p=1+.28*math.exp(-6*max(0,u-.3))*(u>.3)*abs(math.cos((u-.3)*14)); g.scale=(max(.03,k)*p,1,p); g.rotation_euler=(0,.03*math.sin(t*1.3+g.location[0]),0)
        u=t-tv
        if u>-.05: y=6.2-6.0*ss(u/1.35); VA.pon(t,.1,y,1.9*(1-ss((u-.35)/.5))+ (.5*math.sin(cl((u-.35)/.5)*3.14)),-1.15,u<1.4,1.1)
        else: VA.pon(t,40,3,0,0)
        PO.pon(t,[(tv+.85,.1,2.2,.05,1.2)]); o=M.BO['US'].location
        for i,p in enumerate(PC): k=(t*1.1+i/8)%1; p.location=(-.55+(o[0]+.35+.55)*k,-1.5+.05*math.sin(i),.75+1.1*k+.9*k*(1-k)) if t<c1 and i%2==0 else (0,0,-60)
        con_tiza(M.BO,TI,t)
    return dict(tity=600,w=((0,-9.6,2.4),(0,3,2.7),34),cams=dict(panta=((0,-4.2,2.5),(0,6.8,3.95),33),pvaca=((.2,-6.4,1.7),(.1,1.2,1.75),40)),anima=anima,espejo=(.05,.02,8),sol=(.1,.5),alt=.05,lado=.24,reb=1.6)
# ================================================================= YELLOWSTONE, ahora con turistas
def S_canon2():
    D_=S_canon(); D_['tity']=600; return D_
# ================================================================= LA COCINA DEL MERCADO
_src=inspect.getsource(__import__('esc2').S_mercado).replace('def S_mercado','def _merc').split('    def acc():')[0]+"    return anima\n"
_ns=dict(__import__('esc2').__dict__); exec(_src,_ns)
def S_cocina():
    import __main__ as M; an0=_ns['_merc'](); tp,tc,tb=ev('plato'),ev('come'),ev('burger')
    with vivo():
        MS=mesa(.15,-1.25,1.5,.8,.74,'#8a5a34','#fff8ee'); PL=vac(.15,-1.25,.80); torno([(.02,.0),(.46,.02),(.56,.07),(.57,.09),(.45,.05),(.02,.04)],mat('#ffffff',.15,co=1),PL,n=60); GU=esf(0,0,.10,.075,mat('#5aa83a',.3,co=.6),PL,n=18); HO=esf(.09,0,.075,.05,mat('#2f7d44',.6),PL,(1.4,.5,.25),12)
        CA=vac(0,0,.05,PL); MT_=mat('#d5dbe2',.12,me=1); torno([(.50,0),(.48,.20),(.36,.38),(.16,.47),(.01,.49)],MT_,CA,n=48); esf(0,0,.54,.06,MT_,CA,n=14)
        BU=vac(0,0,-60); PA=mat('#d98a3a',.55,co=.3,bump=.15,esc=10,var=.1); CR=mat('#5a2f1c',.8,bump=.8,esc=12); QE=mat('#ffc22e',.45,co=.3); LE=mat('#5fb03a',.6,co=.2); TO=mat('#d8362a',.35,co=.5)
        torno([(.02,0),(1.10,.02),(1.22,.18),(1.16,.34),(.02,.36)],PA,BU,n=56); torno([(.02,.34),(1.24,.36),(1.30,.50),(1.24,.64),(.02,.66)],CR,BU,n=56,on=lambda a,j:.03*math.sin(9*a+j)); caja(0,0,.69,2.1,2.1,.05,QE,BU,.02,rz=.4); torno([(.02,.72),(1.36,.74),(1.42,.80),(1.30,.86),(.02,.86)],LE,BU,n=72,on=lambda a,j:.09*math.sin(13*a+j*2)); torno([(.02,.86),(1.10,.87),(1.12,.97),(.02,.98)],TO,BU,n=48); torno([(.02,.98),(1.20,.98),(1.26,1.14),(1.12,1.50),(.78,1.78),(.35,1.92),(.01,1.95)],PA,BU,n=60)
        q=random.Random(8)
        for i in range(46): a=q.uniform(0,6.28); r=q.uniform(.1,.95); z=1.95-.62*r*r; esf(r*math.cos(a),r*math.sin(a),z,.05,mat('#fff1cf',.6),BU,(1.3,.8,.5),8)
        PO=Polvo(); H_={}
    def anima(t):
        an0(t); u=t-tp; k=ss((u-.15)/.45); CA.location=(.0+.9*k,.35*k,.05+.75*math.sin(k*2.4)); CA.rotation_euler=(0,.9*k,0); 
        if u>1.4: CA.location=(0,0,-60)
        for o in(MS,PL): o.location.z=((0 if o is MS else .80) if t>tp-6 else -60)
        w=cl((t-tc)/.35); a=M.BO['US'].location; g=(.15,-1.25,.90); GU.location=((a[0]+.35-g[0])*w,(a[1]-.85-g[1])*w,.10+(a[2]-.25-.9)*w+.5*w*(1-w)) if t<tc+.36 else (0,0,-60)
        v=t-tb; BU.scale=(1.05,)*3
        if v>-.05: z=1.02; h=max(z,9-26*v*v) if v>0 else 9; BU.location=(1.7,.42,h); k=M.ap(v-.55) if v>.55 else 1; BU.scale=(1.05/k**.5,1.05/k**.5,1.05*k); BU.rotation_euler=(0,.05*math.sin(t*2),.3)
        else: BU.location=(0,0,-60)
        PO.pon(t,[(tb+.55,1.7,.3,.05,1.5)])
    def pose(c,t,o):
        if c=='FR' and t>tb+.53: k=.62+.03*math.sin(t*5); r=.8; o[0][2]=r*k; o[1]=[r*1.22,r*1.12,r*k]
        return o
    def acc():
        with vivo(): 
            g=vac(0,.05,.70,M.BO['FR']); W=mat('#ffffff',.85,bump=.15); torno([(.62,-.04),(.64,.0),(.62,.42),(.02,.44)],W,g,n=44); [esf(.42*math.cos(a),.42*math.sin(a),.62,.34,W,g,n=18) for a in[i*1.047 for i in range(6)]]; esf(0,0,.74,.44,W,g,(1,1,.8),20); H_['g']=g
    def ax():
        acc()
        def f(t): ve(H_['g'],t<tb+.53 and not M.BO['FR'].get('ho'))
        return f
    return dict(tity=600,w=((0,-9.4,2.2),(0,2,1.75),32),cams=dict(mesa=((.15,-3.9,1.95),(.15,-1.2,.95),42)),anima=anima,pose=pose,acc=ax,gestos=lambda c:[(tb+.1,'susto'),(tb+.6,'mareo')] if c=='FR' else [],sol=(.6,.5))
