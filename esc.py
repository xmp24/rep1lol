"""los sitios. Cada S_x() construye el decorado y devuelve cámaras, animación y ajustes"""
from props import *
import util
ev=evs=T0=T1=S0=None
Q=random.Random(5); hy=math.hypot
PUBL=['BR','DE','IT','GR','SE','PL','KR','PK','ZA','EG','TR','NZ','VN','NG','TH','ID','PH','CO','AR','CL','PE','IE','BE','NL','PT','DK','UY','MX']
MADERA=lambda a='#d99a55':mat(a,.42,co=.35,bump=.12,esc=6,var=.08)
def dentro(t,a,b): return a<=t<b
def golpes(n): return [(a,) for a in evs(n)]
def pizarra(x,y,rz=-.16):
    PZ=vac(x,y,0); PZ.rotation_euler=(0,0,rz); caja(0,0,1.45,2.15,.10,1.45,mat('#8a5a2e',.6,bump=.3,esc=9),PZ,.04); caja(0,-.055,1.45,1.92,.03,1.22,mat('#23473a',.85,bump=.15,esc=20,var=.08),PZ,.01); [tubo([(s*.85,-.10,0),(s*.72,0,.8),(s*.60,.05,2.1)],.05,mat('#8a5a2e',.6),PZ) for s in(-1,1)]; return PZ
def tiza_tv():
    """la tiza que acompaña a Tuvalu"""
    from mo import BO
def con_tiza(BO,TI,t,oculta=False,lado=-1):
    o=BO.get('TV')
    if o is None or o.get('ho') or oculta or __import__('os').environ.get('LIMPIO'): TI.location=(0,0,-60); return
    import __main__ as M; u,w=M.marcador(t)[:2]; N,c=TZN[TI.name]
    for L,v in zip(N,(u,w)):
        for k,q in enumerate(L): q.hide_render=k!=v
    x,y,z=o.location; TI.location=(x+lado*.60,y-.34,z-.10+.02*math.sin(t*3)); TI['ex']=.05*math.sin(t*1.9); TI.rotation_euler=(0,.05*math.sin(t*2.3),0); TI.scale=(.80,.80,.80)
    ult=M.marcador(t)[2]; e=math.sin((t-ult)*26)*.05 if 0<t-ult<1.1 else 0; g_=ss((t-ult)/.18)*(1-ss((t-ult-1.0)/.25)); c.location=(-.37+.10*g_+e,-.10,.41-.24*g_+.012*math.sin(t*2.7))
# ================================================================= ARENA
def arena(noche=False,taza_=True,podio=True,publico=True,gradas=True):
    q=random.Random(5); G=[]; n=60; hg=lambda x,y:1.5*ss((hy(x,y-1)-17)/16)*(1+.5*math.sin(x*.19+y*.13))
    for j in range(n):
        for i in range(n): x,y=-60+120*i/(n-1),-34+110*j/(n-1); G.append((x,y,-.06+hg(x,y)))
    malla(G,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],mat('#5fae3c' if not noche else '#3f7a4a',.95,bump=.8,esc=7,var=.2),None,True)
    for i in range(34): a=math.radians(q.uniform(8,172)); R=q.uniform(18,29); x,y=R*math.cos(a),1+R*math.sin(a); arbol(x,y,q.uniform(4,6.6),q.choice(['#3f8f3a','#4fa23c','#2f7d44','#7bb03a']),None,i,hg(x,y)-.1)
    for i in range(9): esf(-52+i*13,62+q.uniform(-4,4),-3,q.uniform(11,17),mat(q.choice(['#6fae5a','#5f9e62','#84bd6c']),1),None,(1.5,.6,.85),32)
    if not noche:
        for i,(x,y,z,s) in enumerate(((-22,48,17,4),(16,52,21,5),(34,50,14,3.6),(-40,50,23,4.6),(2,56,29,4.4),(6,12,15,1.7),(-3,14,20,2.0),(5.9,15,27,2.2),(-2.6,14,33,2.0))): nube(x,y,z,s,None,i)
    else:
        for i in range(90): esf(q.uniform(-60,60),70+q.uniform(0,8),q.uniform(8,48),q.uniform(.07,.2),mat('#fff6d8',.5,em=9),n=6)
        esf(-16,66,27,3.2,mat('#fff3cf',.6,em=2.6),n=32)
    ROJO=mat('#d5303a',.38,co=.5); AZU=mat('#2456b8',.38,co=.5); ORO=mat('#f2b632',.22,me=.9); CRE=mat('#fff4dc',.5,co=.2); OSC=mat('#23262f',.5,co=.3); MET=mat('#c9d0da',.28,me=.9); M1,M2=MADERA(),MADERA('#c5823f')
    torno([(7.6,-.05),(7.6,.0)],ROJO,n=96)
    with suelo():
        torno([(7.25,0),(7.25,.012)],M2,n=96)
        for i in range(29): x=-7+i*.5; w=math.sqrt(max(.1,7.15**2-x*x)); caja(x,0,.012,.485,2*w,.03,M1 if i%2 else M2,None,.008)
        torno([(3.5,.028),(3.5,.034)],AZU,None,0,-.6,0,n=80); torno([(3.2,.034),(3.2,.038)],CRE,None,0,-.6,0,n=80)
        es=[(((2.9 if k%2==0 else 1.2)*math.sin(k*math.pi/5)),-.6+((2.9 if k%2==0 else 1.2)*math.cos(k*math.pi/5)),.043) for k in range(10)]; malla(es+[(0,-.6,.043)],[(10,(k+1)%10,k) for k in range(10)],ROJO)
    def arco(R0,R1,z0,z1,m,a0=22,a1=158,n=48):
        v,f=[],[]
        for i in range(n+1): a=math.radians(a0+(a1-a0)*i/n); c,s=math.cos(a),math.sin(a); v+=[(R0*c,1+R0*s*.78,z0),(R1*c,1+R1*s*.78,z0),(R1*c,1+R1*s*.78,z1),(R0*c,1+R0*s*.78,z1)]
        for i in range(n): 
            for k in range(4): f.append((4*i+k,4*i+(k+1)%4,4*i+4+(k+1)%4,4*i+4+k)[::-1])
        f+=[(0,1,2,3),(4*n+3,4*n+2,4*n+1,4*n)]; return malla(v,f,m,bis=.04)
    if gradas:
        for k,(R,z) in enumerate(((8.6,.75),(9.9,1.55),(11.2,2.35))):
            with (suelo() if publico else capa('set')): arco(R-.68,R+.66,0,z,(AZU,CRE,ROJO)[k])
            arco(R-.72,R-.60,z-.12,z+.02,ORO)
        arco(11.95,12.1,2.3,3.15,AZU)
    BOM=mat('#fff0c0',.4,em=5 if not noche else 12); PP=[]
    for i in range(8):
        a=math.radians(14+152*i/7); hp=4.75 if i in(3,4) else 6.0; x,y=13.1*math.cos(a),1+12.6*math.sin(a)*.82; torno([(.12,0),(.09,hp)],CRE,None,x,y,0,n=14); esf(x,y,hp+.1,.2,ORO); PP.append((x,y,hp-.1))
    for a,b in zip(PP,PP[1:]):
        m_=[tuple(a[k]+(b[k]-a[k])*u-(1.0*4*u*(1-u) if k==2 else 0) for k in range(3)) for u in [i/8 for i in range(9)]]; tubo(m_,.025,OSC)
        for i in range(1,8):
            p=m_[i]
            if noche: esf(p[0],p[1],p[2]-.12,.11,BOM,n=10)
            else: malla([(p[0]-.26,p[1]-.02,p[2]),(p[0]+.26,p[1]-.02,p[2]),(p[0],p[1]-.02,p[2]-.62)],[(0,2,1)],mat(CB[(i+int(a[0]))%6],.7))
    Z=6.95; caja(0,12.75,Z,9.4,.35,3.5,OSC,None,.12); caja(0,12.72,Z,9.7,.22,3.8,ORO,None,.12); [torno([(.2,0),(.2,Z)],MET,None,s*3.6,12.95,0,n=16) for s in(-1,1)]
    for i in range(24): u=i/23; [esf(-4.62+9.24*u,12.5,Z+s*1.66,.085,BOM,None,(1,1,1),10) for s in(-1,1)]
    WH=mat('#ffffff',.4,em=.7); texto3('USA',-2.35,12.5,Z+.95,.95,WH); texto3('WORLD',2.35,12.5,Z+.95,.95,WH); caja(0,12.5,Z-.1,.10,.08,2.7,ORO,None,.02)
    H=1.10
    if podio:
        with suelo(): torno([(1.75,0),(1.75,.42),(1.66,.46)],CRE,None,0,1.5,.02,n=64); torno([(1.40,.44),(1.40,H-.10),(1.30,H-.02)],ORO,None,0,1.5,.02,n=64); torno([(1.22,0),(1.22,.02)],ROJO,None,0,1.5,H-.01,n=48)
        texto3('1',0,.085,.74,.52,ROJO,None,.03)
    pedestal(-2.75,1.55)
    if noche: cielo('#0a1038','#3a2f72',.55); sol(.8,.75,.8,(.6,.7,1),.1); area(-5,-10,7,0,0,1,560,6,(1,.80,.55)); area(6,-9,5,0,0,1,240,5,(.6,.7,1))
    else: cielo('#3f9be8','#ffe7c4',.95); sol(.88,-.62,3.7,(1,.90,.74),.035); area(2,-13,6,0,0,1.6,520,7,(.78,.87,1)); area(-9,3,6,0,1.5,1.5,260,4,(1,.8,.55))
    D_={}
    with vivo():
        DM=mat('#ffce3a',.4,em=2.6); import json as j_; MA=j_.load(open(__import__('os').environ.get('MARCF','marcador.json'))); D_['num']=[[texto3(str(k),s*2.35,12.48,Z-.55,2.0,DM) for k in range(8)] for s in(-1,1)]
        if taza_: D_['tz']=taza(None,-2.75,1.55,.98); D_['tz'].rotation_euler=(0,0,-.12)
        D_['ti']=tiza()
    def num(t):
        import __main__ as M_; u,w=M_.marcador(t)[:2]
        for L,v in zip(D_['num'],(u,w)):
            for k,o in enumerate(L): o.hide_render=k!=v
    D_['pon']=num; return D_
def grada(i,t,exc=0):
    f=i%3; n=[9,10,9][f]; j=i//3; a=math.radians(28+124*(j+.5)/n)+.05*(f-1); R=(8.6,9.9,11.2)[f]; z=(.75,1.55,2.35)[f]; r=.60+.05*((i*5)%3); b=i*.13%.5
    h=.5*abs(math.sin((t+b)*6.2))*exc if exc else .0; k=1+.022*math.sin(t*2.6+i); return [[R*math.cos(a),1.0+R*math.sin(a)*.78,z+r*k+h],[r,r,r*k],[0,.04*math.sin(t*1.7+i),(math.pi/2-a)*-.55+.12*math.sin(t*.6+i*1.7)]]
class Publico:
    """la grada reacciona: ríe, corea, aplaude, calla"""
    DU=dict(rie=2.6,corea=3.4,uh=1.8,frio=9.,calla=60.,fiesta=7.,regala=9.,palma=1.2)
    CA_=dict(rie='euforia',corea='euforia',uh='sorpresa',frio='miedo',calla='pena',fiesta='euforia',regala='ilusion',palma='ternura')
    def __init__(s): s.E=sorted((a,k) for k in s.DU for a in evs(k))
    def ahora(s,t,c):
        r=.05*(sum(map(ord,c))%9); L=[(a,k) for a,k in s.E if a+r<=t]; 
        if not L or t>L[-1][0]+s.DU[L[-1][1]]: return None,9
        return L[-1][1],t-L[-1][0]
    def pose(s,c,t,exc=0):
        k,u=s.ahora(t,c); e=dict(rie=.30,corea=1.,fiesta=1.25,regala=1.35).get(k,0); o=grada(PUBL.index(c),t,max(exc,e))
        if k=='palma' and c not in('SE','EG'): o=grada(PUBL.index(c),t,0)
        if k=='rie': o[2][1]+=.16*math.sin(t*13+len(c)*3+ord(c[0]))
        return o
    def coro(s,c,t):
        k,u=s.ahora(t,c)
        if k in('rie','fiesta','regala'): return .35+.55*abs(math.sin(t*(11 if k=='rie' else 5.3)+ord(c[1]))),0.
        if k=='corea': return max(0,math.sin(t*math.pi*2/.62))**.6,.5
        return 0.,0.
    def gestos(s,c): 
        L=[]
        for a,k in s.E: L+=[(a+.05*(sum(map(ord,c))%9),s.CA_[k]),(a+s.DU[k],'feliz')]
        q=[a for a,_ in s.E]; return [g for g in L if not(g[1]=='feliz' and any(a<=g[0]<a+s.DU[k]-.01 for a,k in s.E))]
class S_grada:
    def __new__(cls):
        import __main__ as M; A=arena(podio=False); PU=Publico()
        def pose(c,t,o): return PU.pose(c,t) if c in PUBL else o
        return dict(espejo=(.11,.03,6),w=((.2,-7.8,2.0),(.2,1.5,1.85),32),anima=lambda t:(A['pon'](t),con_tiza(M.BO,A['ti'],t))[0],pose=pose,extra=PUBL,rad={c:.62 for c in PUBL},gestos=lambda c:PU.gestos(c) if c in PUBL else [],coro=PU.coro,sol=(.9,.6))
def luces_de(t,frio=False):
    """cuántas horas lleva encendidas cada país: (Rusia, EE. UU., Francia)"""
    if S0['k']=='00': return 11,11,11
    n=lambda e,a,b,p:a+min(b-a,max(0,int((t-ev(e))/p)+1)) if t>=ev(e) else 0
    r=n('r',0,11,.16); u=max(n('u4',0,4,.62),n('u6',4,6,.62),n('u9',6,9,.55),n('u10',9,10,.1),n('u11',10,11,.1)); f=max(n('f6',0,6,.52),n('f9',6,9,.60),n('f10',9,10,.1),n('f11',10,11,.1),n('f12',11,12,.1)); return r,u,f
class S_zonas:
    def __new__(cls):
        import __main__ as M; A=arena(noche=True,podio=False); PU=Publico(); area(0,-12,7,0,0,1.2,1150,7,(1,.93,.86)); OSC=mat('#141830',.55,co=.2); ORO=mat('#f2b632',.25,me=.9); CRE=mat('#fff4dc',.5,em=.5); APA=mat('#3a4060',.4,co=.5)
        caja(.55,3.75,3.17,9.9,.25,3.5,OSC,None,.10); caja(.55,3.80,3.17,10.2,.18,3.8,ORO,None,.12); [torno([(.14,0),(.14,1.5)],ORO,None,x,3.85,0,n=14) for x in(-3.4,4.5)]
        texto3('TIME ZONES',.55,3.60,4.57,.34,CRE,None,.004).data.__setattr__('bevel_depth',.004); texto3('OVERSEAS TERRITORIES INCLUDED',.55,3.60,4.24,.20,mat('#9fc4ff',.5,em=.9),None,.002).data.__setattr__('bevel_depth',.001)
        X=lambda i:-1.55+.47*i; Z=dict(RUSSIA=3.73,USA=2.93,FRANCE=2.13)
        for n,z in Z.items(): texto3(n,-3.05,3.60,z,.44,CRE,None,.004).data.__setattr__('bevel_depth',.004); [esf(X(i),3.60,z,.165,APA,None,(1,.6,1),18) for i in range(12)]
        texto3('WALLIS & FUTUNA',X(11)-.12,3.60,1.76,.15,CRE,None,.002).data.__setattr__('bevel_depth',.0012); texto3('NEXT TO TUVALU',X(11)-.12,3.60,1.60,.085,mat('#9fc4ff',.5,em=.9),None,.001).data.__setattr__('bevel_depth',.0006)
        with vivo():
            LU={n:[esf(X(i),3.56,z,.18,mat(c,.4,em=1.5),None,(1,.6,1),20) for i in range(12)] for (n,z),c in zip(Z.items(),('#ffcf4a','#6fc3ff','#ff7a8a'))}; NU={n:[texto3(str(k),4.78,3.58,z,.52,mat('#ffcf4a',.4,em=2.2),None,.004) for k in range(13)] for n,z in Z.items()}; LG={}
        for L in NU.values():
            for o in L: o.data.bevel_depth=.004; o.data.space_character=1.22
        def acc():
            with vivo(): LG['US']=Lagrima(M.BO['US'],1); LG['TV']=Lagrima(M.BO['TV'],-1)
        def pose(c,t,o): return PU.pose(c,t) if c in PUBL else o
        Ti=ev('frio'); P0=ev('lagus') if S0['k']!='00' else 1e9; T_=ev('lagtv') if S0['k']!='00' else T0-1.2
        def anima(t):
            A['pon'](t); con_tiza(M.BO,A['ti'],t); N=luces_de(t)
            for (n,L),v in zip(LU.items(),N):
                for i,o in enumerate(L): o.hide_render=not i<v; b=.18*(1.+.05*math.sin(t*5+i)); o.scale=(b,b*.6,b)
                for k,o in enumerate(NU[n]): o.hide_render=k!=v
            if LG: LG['US'].pon(t,P0); LG['TV'].pon(t,T_)
        lag=((-.45,-6.5,1.15),(-.42,-1.8,.88),46); oj=((-1.0,-5.0,1.12),(-1.46,-1.3,.98),64)
        def tabla(t): u=ss((t-T0)/90); return (.55,-7.6+.6*math.sin(t*.12),2.75),(.55,3.6,2.42),35
        return dict(espejo=(.12,.03,6),quita=dict(doce=('FR','RU','US'),ojos=('TV','GB'),tabla=('FR',)),w=((.1,-10.8,2.6),(.2,2.5,2.25),32),cams=dict(tabla=((.55,-7.8,3.25),(.55,3.6,3.05),35),lagri=lag,ojos=oj,doce=((2.75,-.6,2.25),(3.5,3.6,2.00),62)),anima=anima,pose=pose,acc=lambda:(acc(),None)[1],extra=PUBL,rad={c:.62 for c in PUBL},gestos=lambda c:PU.gestos(c) if c in PUBL else [],coro=PU.coro,sol=(.5,.6))
class S_arena:
    def __new__(cls):
        pri=S0['k']=='01'; A=arena(); import __main__ as M; HB=1.25; LB=3.25; BY=-1.0; H=1.10
        tp=ev('pesa'); tl=ev('lanza'); tc=ev('clava'); tb=ev('balanza'); tr=next((m[0] for m in S0['M'] if m[1]=='vuela' and m[2]=='RU'),1e9); LZ=tr+.9; TU=next((m[0] for m in S0['M'] if m[1]=='vuela' and m[2]=='US'),1e9)+.75
        with vivo():
            FU=[Part(46,mat(c,.4,em=14),'o') for c in('#ffd23f','#ff5a6e','#7fd4ff')]; CF=Confeti(46); UNO=Part(1,mat('#ff7ad0',.6,em=.2)); PO=Polvo()
            if not pri:
                AZU=mat('#2456b8',.38,co=.5); ORO=mat('#f2b632',.22,me=.9); ROJO=mat('#d5303a',.38,co=.5); MET=mat('#c9d0da',.28,me=.9); CRE=mat('#fff4dc',.5,co=.2); OSC=mat('#23262f',.5,co=.3)
                BA=vac(0,BY,0); [tubo([(s*.95,k*.45,0),(s*.45,k*.45,.7),(0,k*.45,HB)],.09,AZU,BA) for s in(-1,1) for k in(-1,1)]; torno([(.14,-.62),(.14,.62)],ORO,BA,0,0,HB,n=28).rotation_euler=(math.pi/2,0,0)
                VI=vac(0,0,HB,BA); caja(0,0,.02,2*LB+1.7,.85,.13,ROJO,VI,.05); [caja(x,0,.022,.22,.87,.135,ORO,VI,.03) for x in(-2.1,-1.05,1.05,2.1)]; [torno([(.95,.05),(1.02,.09),(1.02,.13),(.9,.10)],MET,VI,s*LB,0,0,n=48) for s in(-1,1)]
                torno([(.09,HB),(.09,2.5)],MET,BA,0,.35,0,n=16); DI=vac(0,.12,3.35,BA); torno([(1.18,0),(1.18,.16),(1.08,.20)],ORO,DI,n=72).rotation_euler=(math.pi/2,0,0); torno([(1.06,.18),(1.06,.205)],CRE,DI,n=72).rotation_euler=(math.pi/2,0,0)
                for i in range(11): a=math.radians(210-24*i); caja(.93*math.cos(a),-.215,.93*math.sin(a),.16 if i%5==0 else .10,.02,.035,OSC,DI,.005,ry=-a)
                for i,s in((0,'0'),(5,'10'),(10,'20')): a=math.radians(210-24*i); texto3(s,.68*math.cos(a),-.215,.68*math.sin(a),.24,OSC,DI,.01)
                AG=vac(0,-.24,0,DI); caja(.38,0,0,.86,.03,.07,ROJO,AG,.02); esf(0,-.26,0,.10,OSC,DI,(1,.5,1),20)
                NM=[(T0-1,texto3('0',0,-.225,-.34,.36,OSC,DI,.012)),(tp+.15,texto3('9.8',0,-.225,-.34,.36,ROJO,DI,.012)),(LZ+.12,texto3('17.1',0,-.225,-.34,.36,ROJO,DI,.012))]; texto3('MILLION KM²',0,-.22,-.66,.20,OSC,DI,.004).data.bevel_depth=0
                AGU=torno([(1.15,.045),(1.15,.05)],mat('#2b1a10',1),None,1.9,-2.1,-60,n=40); GR=[]; m1,m2=MADERA(),MADERA('#c5823f')
                for i in range(9): a=-.30+i*.47; GR.append(caja(1.9+1.18*math.cos(a),-2.1+1.18*math.sin(a),-60,.62,.24,.05,m1 if i%2 else m2,None,.01,rz=a,ry=-.75))
        def angb(t):
            a=.17*M.mue(t-TU,1.8,5) if t>TU else 0.
            if t>LZ: a=.17-.50*min(1.04,1.18*eo((t-LZ)/.10)-.18*ss((t-LZ-.1)/.25))
            return a
        def pose(c,t,o):
            if c in PUBL: return PU.pose(c,t,1 if (not pri and LZ+.1<t<LZ+2.4) else 0)
            if c=='US':
                if pri and t<S0['C'][-3][0]+99 and o[0][1]>1 and abs(o[0][0])<.3: o[0][2]+=H
                if not pri and TU<=t:
                    a=angb(min(t,LZ)); X,Z_=LB*math.cos(a),HB-LB*math.sin(a)+.10; r=.9
                    if t<LZ: g=1+.16*ss((t-tp)/.5); o[0]=[X,BY,Z_+o[1][2]*g+salto(t,tp,.2,.3)]; o[1]=[v*g for v in o[1]]; o[2][1]+=a
                    elif t<tc:
                        q=t-LZ; o=[[X-.3*q,BY+1.2*q,2.6+19*q-1.1*q*q],[r,r,r],[1.2*q,q*5.2,0]]
                        if tc-.75<t<tc: o=[[1.9,-2.1,.4+34*((tc-t)/.75)**1.2],[r*.86,r*.86,r*1.25],[3.14,t*3,0]]
                    else: u=t-tc; o=[[1.9,-2.1,.34+.05*math.sin(t*22)*math.exp(-3*u)],[r*1.05,r*1.05,r*.95],[-.22,.10*math.sin(t*3),.22]]
            if c=='RU' and not pri and t>=LZ: a=angb(t); o[0]=[-LB*math.cos(a),BY,HB+LB*math.sin(a)+.10+o[1][2]]; o[2][1]=a*.6; o[2][2]=.3
            return o
        PU=Publico()
        def fuego(j,i,t):
            Tf,x,y,z=[(0,-4.2,10,8.6),(.5,4.6,10,9.6),(1.1,-1.2,11,10.4)][j]; u=t-ev('fuegos')-Tf+.4
            if not 0<u<1.5: return None
            q=random.Random(j*77+i); a=q.uniform(0,6.283); c=q.uniform(-1,1); s=math.sqrt(1-c*c); R=3.4*(1-math.exp(-3.4*u))*q.uniform(.85,1.05); return (x+R*s*math.cos(a),y+R*s*math.sin(a)*.6,z+R*c-1.1*u*u),.11*(1-ss((u-.7)/.8)),0,1.4
        def anima(t):
            A['pon'](t); con_tiza(M.BO,A['ti'],t); PO.pon(t,[(LZ,-LB,BY,.9,1.7),(tc,1.9,-2.1,.05,1.1)] if not pri else [(T0+.5,0,1.5,H,.9)])
            if pri:
                for j,p in enumerate(FU): p.pon(lambda i:fuego(j,i,t))
                CF.pon(t if t<ev('papel')+9 else 0,T0-.5); 
                def uno(i):
                    u=(t-ev('papel'))/1.0; o=M.BO['US']; zt=o.location.z+o.scale[2]+.02
                    if u<0 or u>5: return None
                    return ((.42*math.sin(t*4.2)*(1-u),1.28,zt+2.4*(1-u)),.13,t*2.5,.5*math.sin(t*6)) if u<1 else ((0,1.32,zt-.02),.13,.6,.12)
                UNO.pon(uno)
            else:
                [p.pon(lambda i:None) for p in FU]; CF.pon(0,1e9); UNO.pon(lambda i:None)
                s=ss((t-tb)/1.2); BA.location=(0,BY,-5.2*(1-s)); VI.rotation_euler=(0,angb(t),0)
                v=9.8*mue(t-tp-.1,1.5,5) if t>tp+.1 else 0; v=17.1+(9.8-17.1)*(1-mue(t-LZ-.08,1.6,5)) if t>LZ+.08 else v; AG.rotation_euler=(0,-math.radians(210-12*max(0,min(20.5,v))),0)
                for j,(a,o) in enumerate(NM): o.hide_render=not(t>=a and (j==2 or t<NM[j+1][0]))
                AGU.location=(1.9,-2.1,0 if t>tc-1 else -60); s=max(.05,ss((t-tc+1)/.9)); AGU.scale=(s,s,1)
                for g in GR: g.location=(g.location[0],g.location[1],.22 if t>=tc else -60)
        def sig(t):
            o=M.pose('US',t); z,x=o[0][2],o[0][0]; q=t-LZ; return (1.6,-15,2.0+.06*z),(x,BY+1.2*q,z-1.0-.8*q),40
        X=dict(sigue_US=sig)
        # antes de aterrizar se ve la balanza desde lejos
        gest=lambda c:([(LZ+.05,'susto'),(tc,'mareo')] if c=='US' else [(LZ+.05*(ord(c[0])%5),'sorpresa'),(LZ+1.6,'feliz')]+PU.gestos(c) if c in PUBL else []) if not pri else ([(T0,'euforia'),(ev('papel'),'plano')] if c=='US' else PU.gestos(c) if c in PUBL else [])
        return dict(tity=0 if pri else 600,espejo=(.11,.03,6),w=((0,-8.8,3.1),(0,4,2.35),30) if pri else ((0,-11.6,2.3),(0,0,2.25),32),cams=X,anima=anima,pose=pose,extra=PUBL,rad={c:.62 for c in PUBL},gestos=gest,coro=PU.coro,sol=(.9,.6))
# ================================================================= MUSEO DE LA TAZA
def sala(pared='#7a2738',noche=False):
    with suelo(): caja(0,2,-.1,22,16,.2,mat('#5a3a2a',.16,co=.8,bump=.1,esc=5,var=.12))
    P=mat(pared,.8,bump=.15,esc=18,var=.05); caja(0,6.2,3.4,22,.3,7,P); [caja(s*9.5,1,3.4,.3,12,7,P) for s in(-1,1)]; O=mat('#d9a441',.3,me=.8)
    caja(0,6.0,1.15,22,.08,.12,O,None,.02); caja(0,6.0,.25,22,.10,.5,mat('#3a2018',.5,co=.3),None,.02)
    for i,x in enumerate((-6.6,-3.6,.4,4.6,7.2)):                    # retratos de la taza
        caja(x,6.0,3.1,1.7,.14,2.0,O,None,.05); caja(x,5.92,3.1,1.45,.05,1.75,mat(['#cfe3f2','#f5dcb0','#e8c9d8','#cfe8cf','#f2d0c0'][i],.8),None,.01); g=taza(None,x-.1,5.86,2.62); g.scale=(.85,.12,.85); g.rotation_euler=(0,[.0,.12,0,-.1,.0][i],0)
        punto(x,5.0,4.9,40 if noche else 70,(1,.85,.6),.2)
    with suelo(): caja(2.0,1.7,.32,1.9,1.9,.64,mat('#2a2f45',.3,co=.6),None,.06)
    caja(2.0,1.7,.68,1.5,1.5,.08,O,None,.03)
    for s in(-1,1):                                                     # cordón
        for y in(-.2,1.9): torno([(.20,0),(.17,.05),(.04,.10),(.04,.95)],O,None,2.0+s*1.75,y-.1,0,n=20); esf(2.0+s*1.75,y-.1,1.0,.09,O,n=14)
    tubo([(.25,-.3,.9),(1.1,-.42,.55),(2.0,-.45,.50),(2.9,-.42,.55),(3.75,-.3,.9)],.045,mat('#c0243a',.6),None) if not noche else 0
def S_museo(noche=False):
    import __main__ as M; sala('#7a2738' if not noche else '#40304a',noche)
    if noche: cielo('#1a2250','#2a3468',.6); area(-3,-9,6,1,0,1,620,5,(.66,.76,1)); punto(2.0,-.4,4.2,330,(1,.82,.5),.25)
    else: cielo('#6a5a6a','#8a7a7a',.8); area(-3,-10,6,0,0,1.2,1150,6,(1,.95,.88)); punto(2.0,-.4,4.2,260,(1,.85,.6),.3)
    with vivo():
        tz=taza(None,2.0,1.7,.72); vi=caja(2.0,1.7,1.36,1.35,1.35,1.28,vidrio(),None,.02); GA=Ganso(3.55,1.5,0,-.35,1.25); L=[tubo([(1.0,y,z),(3.0,y,z+.02)],.010,mat('#ff2b3a',.4,em=16)) for y,z in((.95,1.0),(.95,1.5),(.95,1.9))]; TI=tiza()
    def anima(t):
        tz.rotation_euler=(0,0,-.10+.42*math.sin(t*.7)); GA.pon(t,evs('honk'),evs('ganso2')); con_tiza(M.BO,TI,t)
        for i,l in enumerate(L): l.location=(0,0,.06*math.sin(t*1.6+i*2))
    return dict(w=((.15,-9.8,2.5),(.30,1.4,1.35),35),anima=anima,sol=(.1,.5),alt=.05) if 0 else dict(w=((.15,-9.8,2.5),(.30,1.4,1.35),35),anima=anima,sol=(.1,.5),alt=.05,lado=.24,espejo=(.30,0,4))
def S_museo2(): return S_museo(True)
def S_interrog():
    import __main__ as M
    with suelo(): caja(0,2,-.1,18,14,.2,mat('#4a4f5c',.6,bump=.3,esc=5,var=.12))
    P=mat('#4d5a66',.9,bump=.4,esc=7,var=.12); caja(0,4.6,3.2,18,.3,6.6,P); [caja(s*7,1,3.2,.3,10,6.6,P) for s in(-1,1)]
    for i in range(9): caja(-7+i*1.75,4.42,3.2,.04,.05,6.6,mat('#3b4650',.9),None,0)
    caja(4.2,4.4,2.6,2.4,.12,1.5,mat('#11151c',.08,co=1)); caja(4.2,4.38,2.6,2.6,.06,1.7,mat('#23272e',.5),None,.02)
    with suelo(): mesa(.1,-.2,2.0,1.0,.72,'#7a6a58')
    caja(-6.0,3.9,1.3,1.0,.8,2.6,mat('#5d6a52',.5,me=.4)); [caja(-6.0,3.48,.6+.62*i,.86,.04,.52,mat('#6d7a60',.5,me=.4),None,.02) for i in range(4)]
    cielo('#1c2436','#2a3448',.8); punto(-.2,-.4,3.6,620,(1,.86,.62),.12); area(1,-9,4.5,.6,0,1,760,5,(.78,.86,1)); texto3('MISSING:',4.2,4.32,2.95,.30,mat('#ff5a5a',.4,em=2.2)); texto3('ONE MUG',4.2,4.32,2.42,.40,mat('#ffffff',.4,em=1.6))
    with vivo():
        LA=vac(0,.0,4.9); tubo([(0,0,0),(0,0,-1.0)],.02,mat('#15171c',.6),LA); torno([(.5,-1.42),(.46,-1.40),(.12,-1.02),(.05,-.98)],mat('#1f6a4a',.4,co=.5),LA,n=36); esf(0,0,-1.32,.16,mat('#ffe2a0',.4,em=22),LA,n=14)
        GA=Ganso(-1.3,.2,.0,.35,1.3); VA=Vaca(-9,.8,0,0,.92); TI=tiza(); va=vac(.2,-.35,.77); torno([(.12,0),(.15,.34),(.14,.34),(.11,.03)],vidrio(),va,n=26); torno([(.11,.03),(.135,.26),(.01,.27)],mat('#ffffff',.4),va,n=24)
        esf(-1.3,.2,-60,.01,mat('#ffffff'),None)
    tv=ev('vacai')
    def anima(t):
        LA.rotation_euler=(.10*math.sin(t*1.3),.16*math.sin(t*1.7),0); GA.pon(t,evs('honk'),evs('ganso2')); GA.g.location.x=-1.3-7*ss((t-tv+.6)/.7); u=cl((t-tv)/1.0); VA.pon(t,-9+6.0*eo(u),.5,0,0,0<u<1); va.location.z=.77 if t>tv else -60; con_tiza(M.BO,TI,t)
    return dict(w=((.4,-8.4,2.4),(.3,.4,1.35),36),anima=anima,sol=(.1,.4),alt=.05,lado=.4)
# ================================================================= MONTAÑA
def nieve_suelo(): 
    with suelo(): return ter(lambda x,y:.10*rui(x,y,.7)*(1 if hy(x,y)>4 else .3)+(1.6*ss((y-9)/26)*(1+.6*rui(x,y,.09)) if y>9 else 0),'#eef4ff',bump=.35,esc=5,var=.04,ro=.6)
def S_cumbre():
    import __main__ as M; nieve_suelo(); luz((.95,-.75),3.4,(1,.93,.86),'#4a8fd8','#dbe9f7',.9)
    monte(6,64,46,52,'#6f7787','#ffffff',3,150,1.35); monte(-34,58,30,26,'#76808f','#ffffff',5); monte(44,52,24,20,'#7d8796','#ffffff',8); monte(-8,40,16,10,'#8a93a2','#ffffff',11)
    for i in range(16): piedra(Q.uniform(-13,13),Q.uniform(4,12),Q.uniform(.3,.9),'#7c8490',i)
    with suelo(): torno([(.62,0),(.60,.5),(.56,.54)],mat('#8a5a34',.6,bump=.3),None,.1,1.4,0,n=24)
    # el aparcamiento
    for i in range(4): c=vac(-6.2+i*2.6 if i<2 else 3.6+(i-2)*2.9,5.6,0); c.rotation_euler=(0,0,.05); caja(0,0,.55,1.7,2.6,.7,mat(['#e0483a','#ffd23f','#3f8fd0','#58b05a'][i],.3,co=.8),c,.18); caja(0,.1,1.1,1.45,1.5,.55,mat('#bfe0f5',.1,co=1),c,.16); caja(0,0,1.42,1.5,1.6,.12,mat('#ffffff',.8),c,.05); [torno([(.30,-.1),(.30,.1)],mat('#1c1c22',.8),c,a*.8,b*.8,.3,n=18).__setattr__('rotation_euler',(0,1.57,0)) for a in(-1,1) for b in(-1,1)]
    cartel3('PARKING',-3.6,3.9,2.1,.5,'#2456b8'); torno([(.05,0),(.05,1.8)],mat('#c9d0da',.3,me=.8),None,-3.6,4.0,0,n=10)
    for i in range(7): x=-9+3*i; torno([(.03,0),(.03,3.0)],mat('#8a5a34',.7),None,x,3.4,0,n=8)
    for i in range(6):
        for k in range(6): u=(k+.5)/6; x=-9+3*i+3*u; z=3.0-.5*4*u*(1-u)*.6; malla([(x-.18,3.38,z),(x+.18,3.38,z),(x+.18,3.38,z-.42),(x-.18,3.38,z-.42)],[(0,3,2,1)],mat(['#3f7fe0','#ffffff','#e8353d','#36b56a','#ffc83a'][k%5],.8))
    LD=vac(60,0,0); s_=ter(lambda x,y:0,'#eef4ff',x=(59,60),y=(0,1),n=(2,2)) if 0 else None
    # ladera para los tres resbalones
    with suelo(): lad=malla([(16+i*2,-22+j*2,(16+i*2-30)*.575+.10*rui(i*1.7,j*1.7,.7)) for j in range(20) for i in range(26)],[(j*26+i,j*26+i+1,(j+1)*26+i+1,(j+1)*26+i) for j in range(19) for i in range(25)],mat('#eef4ff',.6,bump=.35,esc=3,var=.04))
    for i in range(8): piedra(32+i*1.7,8+Q.uniform(-1,2),Q.uniform(.4,.9),'#7c8490',i,None,(i*1.7+2)*.575)
    with vivo():
        NV=Nieve(150); H_={}; TI=tiza(); te=vac(0,0,-60); torno([(.13,0),(.17,.2),(.16,.22)],mat('#c0452f',.3,co=.7),te,n=24); torno([(.15,.18),(.01,.19)],mat('#8a4a1a',.2),te,n=20); VP=[esf(0,0,-60,.08,mat('#ffffff',1,em=.3),None,n=10) for _ in range(5)]
    sb=[ev('sube1'),ev('sube2'),ev('sube3')]; fin=ev('fin_sube')
    def pose(c,t,o):
        if sb[0]<=t<fin:
            i=2 if t>=sb[2] else 1 if t>=sb[1] else 0; u=t-sb[i]; b=(sb[i+1] if i<2 else fin)-sb[i]; w=cl(u/b); top=[.45,.62,.85][i]; s=top*eo(w/.62) if w<.62 else top*(1-((w-.62)/.38)**2)
            P=lambda s,r:[30.6+14.5*s,5,(.6+14.5*s)*.575+r]
            if c=='US': r=.9; k=1+.05*math.sin(t*20); return [[*P(s,r)][:2]+[P(s,r)[2]+.04*abs(math.sin(t*12))],[r,r,r*k],[0,(.35 if w<.62 else -9*(w-.62)*b),.1]]
            if c=='NP': r=.8; s2=.18+.27*i+.34*w; s2+=.20; return [[P(s2,r)[0],7.0,P(s2,r)[2]+.12+.04*math.sin(t*3)],[r]*3,[0,-.05,.1]]
            return [[0,0,-90],[.4]*3,[0,0,0]]
        return o
    def acc():
        with vivo(): H_['g']=gorro(M.BO['US']); H_['b']=bufanda(M.BO['US']); H_['g2']=gorro(M.BO['NP'],'#e08a2a')
    def anima(t):
        NV.pon(t); con_tiza(M.BO,TI,t); o=M.BO['NP']; x,y,z=o.location; te.location=(x-.95,y-.3,z-.1+.03*math.sin(t*2)) if not o.get('ho') else (0,0,-60)
        for i,v in enumerate(VP): u=(t*.6+i*.2)%1; v.location=(te.location.x+.05*math.sin(t*3+i*2),te.location.y,te.location.z+.25+.7*u); v.scale=(.05+.09*u,)*3; v.hide_render=False
    def cima(t): u=ss((t-ev('cima'))/1.5); return (-1.6+.5,-7.5,1.4),(-1.2+3.6*u,6,1.5+9.5*u),30
    return dict(w=((0,-9.2,2.1),(0,1.5,1.75),32),cams=dict(cima=cima,ladera=((36.0,-6.5,6.6),(38,5,5.0),30)),anima=anima,pose=pose,acc=lambda:(acc(),None)[1],sol=(.95,.8))
# ================================================================= MAR DE HAWÁI
def S_mar():
    import __main__ as M; luz((.8,-.6),3.8,(1,.93,.80),'#2f8fe0','#cfeefa',1.0); ar='#e9cf98'
    with suelo(): ter(lambda x,y:.04*rui(x,y,.8)*(1-ss((y-1.6)/1.4))-(4.5*ss((y-2.6)/7) if y>2.6 else 0),ar,x=(-30,30),y=(-9,14),n=(200,170),bump=.4,esc=10,var=.07,ro=.9)
    palmera(-6.4,1.8,5.2,2); palmera(6.6,2.4,5.8,5); [piedra(x,y,r,'#5d5450',i) for i,(x,y,r) in enumerate(((-5,2.6,.6),(5.0,2.9,.7),(7.2,.8,.5)))]
    ter(lambda x,y:-16+1.2*rui(x,y,.12),'#9a8458',x=(-90,90),y=(12,150),n=(70,60),bump=.7,esc=2,var=.15)
    MK=monte(0,84,62,41,'#6a5a50','#f4f6fa',4,150,1.15); MK.location.z=-17; [esf(-60+i*20,150,-8,12,mat('#8fb6d8',1),None,(1.5,.4,.8),20) for i in range(7)]
    nubes(120,30,8,6)
    with vivo():
        AG=caja(0,77.4,-.03,190,150,.05,mat('#1a86b8',.06,bump=.5,esc=.8,co=.5),None,0); ES=[caja(Q.uniform(-40,40),9+i*3.0,.03,Q.uniform(2,5),.10,.03,mat('#ffffff',.7),None,.01) for i in range(16)]
        TP=vac(-.6,.6,0); torno([(.55,0),(.52,.16),(.44,.20)],mat('#26262c',.5,co=.4),TP,n=40); tubo([(math.cos(a)*.16,0,.34+math.sin(a)*.16) for a in [i*.63 for i in range(11)]],.03,mat('#c9d0da',.2,me=1),TP); CD=[esf(0,0,-60,.075,mat('#c9d0da',.2,me=1),None,(1.3,.6,1),10) for _ in range(9)]
        PE=[]; 
        for k in range(3):
            g=vac(-4.4+k*.55,1.6-.3*k,0); m=mat(['#ff8a2a','#ffd23f','#4ab8ff'][k],.3,co=.7); esf(0,0,0,.26,m,g,(1.35,.55,.85),20); malla([(-.30,0,0),(-.62,.02,.22),(-.62,.02,-.22)],[(0,1,2)],m,g); malla([(-.05,0,.2),(.12,0,.2),(-.1,0,.40)],[(0,1,2)],m,g); ojo(g,.18,-.12,.06,.075); PE.append(g)
        TI=tiza(); REM=[esf(0,0,-60,.3,mat('#cfeefa',.2,co=.8),None,(1,1,.3),12) for _ in range(12)]
    tt,tv=ev('tapon'),ev('vacia')
    def anima(t):
        u=ss((t-tv)/2.6); AG.location.z=-.03-18.5*u; 
        for i,e in enumerate(ES): e.location.z=.03-18.5*u; e.location.y=9+i*3.0+.5*math.sin(t*.9+i); e.hide_render=u>.9
        s=ss((t-tt)/.35); TP.location=(-.6-2.0*s*(1),.6-.2*s,.02+.7*s*(1-s)*4+.25*s); TP.rotation_euler=(0,-1.1*s,0); o=M.BO['US']; ux,uy,uz=o.location
        for i,c in enumerate(CD): w=(i+.5)/9; a=(TP.location.x,TP.location.y,TP.location.z+.45); b=(ux+.6,uy-.5,uz-.1); c.location=[a[k]+(b[k]-a[k])*w-(.12*4*w*(1-w) if k==2 else 0) for k in range(3)] if not o.get('ho') else (0,0,-60); c.rotation_euler=(1.57*(i%2),0,0)
        for i,g in enumerate(PE): h=abs(math.sin(t*5.5+i*1.3)); vis=t>tv+1.5; g.location.z=(.24+.38*h) if vis else -60; g.rotation_euler=(.3*math.sin(t*9+i),.35*math.sin(t*5.5+i),.4*math.sin(t*1.5+i))
        for i,r in enumerate(REM): v=t-tt; q_=(v*1.6+i/12)%1; r.location=(-.6+(1-q_)*1.1*math.cos(i*.52+q_*5),.6+(1-q_)*1.1*math.sin(i*.52+q_*5),.02) if 0<v<3.2 else (0,0,-60); r.scale=(.12*(1.2-q_),.12*(1.2-q_),.02)
        con_tiza(M.BO,TI,t)
    def vac_(t): u=ss((t-tv)/2.7); return (0,-10.5,3.0+1.6*u),(0,20,2.0-1.0*u),24
    return dict(w=((0,-10.2,2.2),(0,4,1.9),30),cams=dict(vacia=vac_),anima=anima,sol=(.7,.5))
# ================================================================= TRENES
def tren(col,punta,x,y,n=3,L=7.,logo=None,p=None):
    g=vac(x,y,0,p); m=mat(col,.22,co=1); V=mat('#1c2a3c',.08,co=1); R=mat('#d5303a',.35,co=.5); PER=[(-.95,.35),(-1.12,.9),(-1.05,1.9),(-.75,2.5),(-.3,2.72),(.3,2.72),(.75,2.5),(1.05,1.9),(1.12,.9),(.95,.35)]
    def tubo_(z0,z1,f): 
        N=24; v=[];fc=[]
        for j in range(N+1):
            u=j/N; yy=z0+(z1-z0)*u; s,h=f(u); v+=[(a*s,yy,.35+(b-.35)*h) for a,b in PER]
        k=len(PER)
        for j in range(N): fc+=[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i)[::-1] for i in range(k)]
        fc+=[tuple(range(k)),tuple(N*k+i for i in range(k))[::-1]]; return malla(v,fc,m,g,True)
    tubo_(0,punta,lambda u:(.30+.70*math.sin(u*1.57)**.8,.28+.72*ss(u)**.85))
    for i in range(n):
        y0=punta+i*(L+.25); tubo_(y0,y0+L,lambda u:(1,1)); [caja(s*1.10,y0+L*.5,1.75,.05,L*.86,.55,V,g,.02) for s in(-1,1)]; [caja(s*1.13,y0+L*.5,1.12,.04,L*.98,.14,R if col!='#dfe6ee' else mat('#2456b8',.35,co=.5),g,.01) for s in(-1,1)]
        [caja(0,y0+L*k,.22,1.5,1.2,.36,mat('#23262e',.6),g,.05) for k in(.18,.82)]
    f=malla([(-.62,punta*.55,1.62),(.62,punta*.55,1.62),(.55,punta*.86,2.38),(-.55,punta*.86,2.38)],[(0,1,2,3)],V,g); f.location.z=.10; f.location.y=-.10
    for s in(-1,1): esf(s*.42,punta*.10+.12,.95,.12,mat('#fff3c0',.3,em=8),g,(1.3,.5,.7),14)
    return g
def via(x,y0=-8,y1=70):
    for s in(-.7,.7): caja(x+s,(y0+y1)/2,.12,.10,y1-y0,.14,mat('#b8bec8',.25,me=.9),None,.02)
    v,f=[],[]
    for i in range(int((y1-y0)/.85)): k=len(v); y=y0+i*.85; v+=[(x-1.15,y,.05),(x+1.15,y,.05),(x+1.15,y+.3,.05),(x-1.15,y+.3,.05)]; f.append((k,k+1,k+2,k+3))
    malla(v,f,mat('#6b4a32',.8,bump=.3,esc=6)); caja(x,(y0+y1)/2,.0,3.2,y1-y0,.06,mat('#9a948c',.95,bump=1.2,esc=12,var=.25),None,0)
def S_vias():
    import __main__ as M; luz((1.05,-.85),3.6,(1,.85,.66),'#5aa0e6','#ffd9ae',.95)
    with suelo(): ter(lambda x,y:.03*rui(x,y,.8)+(3.2*ss((abs(x)-9)/16)*(1+.5*rui(x,y,.1)) if abs(x)>9 else 0)-.02,'#79b84a',x=(-60,60),y=(-9,130),n=(110,80),bump=.6,esc=6,var=.18)
    via(-2.6,-9,100); via(2.6,-9,100)
    with suelo(): caja(0,-1.6,.02,14,3.2,.06,mat('#c9c2b6',.8,bump=.2,esc=9,var=.06),None,.02); caja(0,-.1,.06,14,.16,.02,mat('#ffd23f',.6),None,0)
    for i in range(20): s=(-1)**i; arbol(s*Q.uniform(8,20),6+i*4,Q.uniform(3.5,6),Q.choice(['#4fa23c','#3f8f3a','#8ab84a']),None,i,.8)
    nubes(95,24,8,5); monte(-40,110,40,22,'#7c93b8','#f4f8ff',2,60); monte(36,118,46,28,'#7c93b8','#f4f8ff',6,60)
    for x in(-6.3,6.3): torno([(.10,0),(.08,4.2)],mat('#23262e',.4,me=.6),None,x,-.6,0,n=12)
    # paisaje de vaca, 60 m a la derecha
    with vivo():
        import bpy as _b; _n=set(_b.data.objects); cartel3('START',0,.9,4.6,.7,'#2456b8'); caja(0,.95,4.6,12.8,.1,.12,mat('#23262e',.4,me=.6),None,.02); SG=[o for o in _b.data.objects if o not in _n and not o.parent]; SZ=[o.location.z for o in SG]
        A=tren('#dfe6ee',3.0,-2.6,1.4,3); B=tren('#ffffff',5.4,2.6,1.4,3); VA=Vaca(40,3,0,0,1.0); TI=tiza()
        MS=mesa(0,-.55,2.6,.6,.95,'#efe6d8'); T1=[vac(-.6,-.62,1.0),vac(.6,-.62,1.0)]
        for g,c in zip(T1,('#d5303a','#ffffff')): torno([(.17,0),(.21,.36),(.20,.38),(.18,.36),(.16,.03)],mat(c,.2,co=.8),g,n=30); torno([(.185,.30),(.01,.305)],mat('#4a2a18',.15,co=.8),g,n=28); tubo([(.20,0,.30),(.34,0,.28),(.34,0,.10),(.19,0,.07)],.03,mat(c,.2,co=.8),g)
        GO=[esf(0,0,-60,.03,mat('#4a2a18',.2,co=.8),None,n=8) for _ in range(9)]; ES=Part(40,mat('#ffffff',.6,em=.4)); GR=gorra(None); DU=vac(0,0,-60); torno([(.30,0),(.34,.10),(.28,.12)],mat('#c89a5a',.7,bump=.4,esc=9),DU,n=28); esf(0,0,.24,.17,mat('#fff6e6',.5),DU,(1.1,1,.8),18)
    te,ts,tz,tc,tf,tva,tvu=ev('tazas'),ev('salen'),ev('zas'),ev('cabina'),ev('freno'),ev('vaca'),ev('vuelve')
    def ux(t): return 0. if t<tc else 26*ss((t-tc)/(tf-tc)*1.0) if t<tf else 26+1.2*(1-math.exp(-5*(t-tf)))
    def anima(t):
        B.location.y=1.4 if t<tz else 1.4+240*(t-tz)**1.5 if t<tvu-.1 else 1.4+80*max(0,1-(t-tvu+.1)/.7)**2
        for o,z0 in zip(SG,SZ): o.location.z=z0-(80 if tc<=t<tvu else 0)
        A.location.y=1.4+ux(t); A.location.z=.02*math.sin(t*40) if tc<t<tf else 0; A.rotation_euler=(-.03*math.exp(-5*max(0,t-tf))*math.sin((t-tf)*18) if t>tf else 0,0,0)
        u=cl((t-tva+.2)/6); VA.pon(t,-6.2+.0*u,A.location.y-9+15*u,.45,1.2,t>tva-.3,1.0) if t>tva-.4 else VA.pon(t,40,3,0,0)
        T1[0].location=(-.6+.05*math.sin(t*47),-.62,1.0+.03*abs(math.sin(t*39))); T1[0].rotation_euler=(0,.10*math.sin(t*43),0)
        on=te-.4<t<ts; 
        for o in(MS,*T1): o.location.z=(0 if o is MS else o.location.z if o is T1[0] else 1.0) if on else -60
        for i,g in enumerate(GO): k=(t*2.2+i/9)%1; g.location=(-.6+.5*math.sin(i*2.3)*k,-.62+.1*math.cos(i*3),1.4+.7*k-1.4*k*k) if on else (0,0,-60)
        ES.pon(lambda i:((2.6+math.sin(i*7.)*1.3,6+(i*1.7)%26,.4+(i*.37)%2.4),.5*(1-(t-tz)/.8)*(.4+(i%3)*.3),1.57,.0) if 0<t-tz<.8 else None)
        con_tiza(M.BO,TI,t,False,1 if tc<=t<tvu else -1); o=M.BO['US']; k=t>=tvu
        if k: a,b=M.BO['CN'].location,o.location; w=ss((t-tvu-1.8)/1.0); DU.scale=(1-ss((t-tvu-6)/.6)*.999,)*3; DU.location=(a[0]*(1-w)+(b[0]+.18)*w-.5*(1-w),-1.9-.42*w,(.75-.38*w)+.5*math.sin(w*3.1)) if not M.BO['CN'].get('ho') else (0,0,-60)
        else: DU.location=(0,0,-60)
    H_={}
    def pose(c,t,o):
        if tc<=t<tvu:
            if c=='US': r=.9; y=A.location.y if 0 else 1.4+ux(t); return [[-2.6,y+4.0,3.45+.05*math.sin(t*31)*(t<tf)],[r,r,r*(1+.03*math.sin(t*5))],[-.10,.06*math.sin(t*9)*(t<tf),.12]]
            if c=='TV': y=1.4+ux(t); return [[-1.72,y+2.9,2.95+.04*abs(math.sin(t*7))],[.42]*3,[0,.05*math.sin(t*5),-.1]]
            if c=='CN': return [[0,0,-90],[.8]*3,[0,0,0]]
        return o
    def acc():
        with vivo(): g=gorra(M.BO['US'])
    def cab(t): y=1.4+ux(t); return (-.9,y-3.6,4.6),(-2.45,y+3.6,3.3),36
    def vaq(t): y=1.4+ux(t); return (-1.2,y-3.0,3.1),(-3.9,y+3.6,2.2),30
    def cerca(c):
        def f(t):
            y=1.4+ux(t); o=(-2.6,y+4.0,3.45) if c=='US' else (-1.72,y+2.9,2.95); d=5.4 if c=='US' else 3.0; return (o[0]+.18*d,o[1]-d,o[2]+.35),(o[0]+.25*(c=='US'),o[1],o[2]),44
        return f
    X=dict(tazas=((0,-3.3,1.7),(0,-.6,1.2),42),cabina=cab,vaca=vaq,w2=((0,-10.8,2.4),(0,3,1.8),32))
    # las frases dichas en marcha se ven desde la cabina
    return dict(tity=600,col_s=(.25,.30,.12),cerca=cerca,w=((0,-11.2,2.5),(0,3,2.0),32),cams=X,anima=anima,pose=pose,acc=lambda:(acc(),None)[1],sol=(1.2,.8),tren=(tc,tvu,cab))
def gorra(p):
    if p is None: return None
    g=vac(0,0,.62,p); m=mat('#23407a',.7,bump=.2); torno([(.78,-.04),(.80,.10),(.92,.26),(.80,.36),(.02,.40)],m,g,n=44); torno([(.79,-.02),(.81,.08)],mat('#f2b632',.3,me=.8),g,n=44); esf(0,-.72,-.02,.42,mat('#15151d',.2,co=1),g,(1.05,.75,.12),20); return g
