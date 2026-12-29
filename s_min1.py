from cara import *
import e_min1 as E
q=random.Random(5)
bolas(['US','TV','GB']+E.RIV+E.PUB)
K={c:Cara(BO[c],c) for c in BO}
# ---------- terreno, colinas, árboles ----------
G=[];n=60
hg=lambda x,y:1.5*ss((math.hypot(x,y-1)-17)/16)*(1+.5*math.sin(x*.19+y*.13))
for j in range(n):
    for i in range(n): x,y=-60+120*i/(n-1),-34+110*j/(n-1); G.append((x,y,-.06+hg(x,y)))
malla(G,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],mat('#5fae3c',.95,bump=.8,esc=7,var=.2),None,True)
for i in range(34):
    a=math.radians(q.uniform(8,172)); R=q.uniform(18,29); x,y=R*math.cos(a),1+R*math.sin(a); arbol(x,y,q.uniform(4,6.6),q.choice(['#3f8f3a','#4fa23c','#2f7d44','#7bb03a']),None,i,hg(x,y)-.1)
for i in range(9): esf(-52+i*13,62+q.uniform(-4,4),-3,q.uniform(11,17),mat(q.choice(['#6fae5a','#5f9e62','#84bd6c']),1),None,(1.5,.6,.85),32)
for i,(x,y,z,s) in enumerate(((-22,48,17,4),(16,52,21,5),(34,50,14,3.6),(-40,50,23,4.6),(2,56,29,4.4))): nube(x,y,z,s,None,i)
# nubes que atraviesa USA
for i,(x,y,z,s) in enumerate(((5.6,5,15,1.7),(-1.8,7,20,2.0),(4.9,8,27,2.2),(-2.6,8,33,2.0),(6.4,10,39,2.6),(-1,12,47,3))): nube(x,y,z,s,None,40+i)
# ---------- escenario ----------
MA1=mat('#d99a55',.42,co=.35,bump=.12,esc=6,var=.08); MA2=mat('#c5823f',.42,co=.35,bump=.12,esc=6,var=.08); ROJO=mat('#d5303a',.38,co=.5); AZU=mat('#2456b8',.38,co=.5); ORO=mat('#f2b632',.22,me=.9); CRE=mat('#fff4dc',.5,co=.2); OSC=mat('#23262f',.5,co=.3); MET=mat('#c9d0da',.28,me=.9)
torno([(7.6,-.05),(7.6,.0)],ROJO,None,0,0,0,n=96); torno([(7.25,0),(7.25,.012)],MA2,None,0,0,0,n=96)
for i in range(29):                                    # tablas
    x=-7+i*.5; w=math.sqrt(max(.1,7.15**2-x*x)); caja(x,0,.012,.485,2*w,.03,MA1 if i%2 else MA2,None,.008)
torno([(3.5,.028),(3.5,.034)],AZU,None,0,-.6,0,n=80); torno([(3.2,.034),(3.2,.038)],CRE,None,0,-.6,0,n=80)
es=[(((2.9 if k%2==0 else 1.2)*math.sin(k*math.pi/5)),-.6+((2.9 if k%2==0 else 1.2)*math.cos(k*math.pi/5)),.043) for k in range(10)]; malla(es+[(0,-.6,.043)],[(10,(k+1)%10,k) for k in range(10)],ROJO)
# ---------- gradas ----------
def arco(R0,R1,z0,z1,m,a0=22,a1=158,n=48):
    v,f=[],[]
    for i in range(n+1):
        a=math.radians(a0+(a1-a0)*i/n); c,s=math.cos(a),math.sin(a); v+=[(R0*c,1+R0*s*.78,z0),(R1*c,1+R1*s*.78,z0),(R1*c,1+R1*s*.78,z1),(R0*c,1+R0*s*.78,z1)]
    for i in range(n): 
        for k in range(4): f.append((4*i+k,4*i+(k+1)%4,4*i+4+(k+1)%4,4*i+4+k)[::-1])
    f+=[(0,1,2,3),(4*n+3,4*n+2,4*n+1,4*n)]; return malla(v,f,m,bis=.04)
for k,(R,z) in enumerate(((8.6,.75),(9.9,1.55),(11.2,2.35))): arco(R-.68,R+.66,0,z,(AZU,CRE,ROJO)[k]); arco(R-.72,R-.60,z-.12,z+.02,ORO)
arco(11.95,12.1,2.3,3.15,AZU)
# postes con banderines y bombillas
PP=[]
for i in range(8):
    a=math.radians(14+152*i/7); hp=4.75 if i in(3,4) else 6.0; x,y=13.1*math.cos(a),1+12.6*math.sin(a)*.82; torno([(.12,0),(.09,hp)],CRE,None,x,y,0,n=14); esf(x,y,hp+.1,.2,ORO); PP.append((x,y,hp-.1))
CB=['#e8353d','#ffc83a','#2f7fe0','#36b56a','#ff7ad0','#fff4dc']
for a,b in zip(PP,PP[1:]):
    m_=[tuple(a[k]+(b[k]-a[k])*u-(1.0*4*u*(1-u) if k==2 else 0) for k in range(3)) for u in [i/8 for i in range(9)]]; tubo(m_,.025,OSC)
    for i in range(1,8): p=m_[i]; malla([(p[0]-.26,p[1]-.02,p[2]),(p[0]+.26,p[1]-.02,p[2]),(p[0],p[1]-.02,p[2]-.62)],[(0,2,1)],mat(CB[(i+int(a[0]))%6],.7))
# ---------- marcador ----------
Z=6.95; caja(0,12.75,Z,9.4,.35,3.5,OSC,None,.12); caja(0,12.72,Z,9.7,.22,3.8,ORO,None,.12); [torno([(.2,0),(.2,Z)],MET,None,s*3.6,12.95,0,n=16) for s in(-1,1)]
BOM=mat('#fff0c0',.4,em=5)
for i in range(24): u=i/23; [esf(-4.62+9.24*u,12.5,Z+s*1.66,.085,BOM,None,(1,1,1),10) for s in(-1,1)]
for i in range(9): [esf(s*4.66,12.5,Z-1.4+i*.35,.085,BOM,None,(1,1,1),10) for s in(-1,1)]
texto3('USA',-2.35,12.5,Z+.95,.95,mat('#ffffff',.4,em=.7)); texto3('WORLD',2.35,12.5,Z+.95,.95,mat('#ffffff',.4,em=.7)); caja(0,12.5,Z-.1,.10,.08,2.7,ORO,None,.02)
DM=mat('#ffce3a',.4,em=2.6); DU=texto3('0',-2.35,12.48,Z-.55,2.0,DM); DW0=texto3('0',2.35,12.48,Z-.55,2.0,DM); DW1=texto3('1',2.35,12.48,Z-.55,2.0,DM)
# ---------- podio ----------
H=E.PODZ; torno([(1.75,0),(1.75,.42),(1.66,.46)],CRE,None,0,1.5,.02,n=64); torno([(1.40,.44),(1.40,H-.10),(1.30,H-.02)],ORO,None,0,1.5,.02,n=64); torno([(1.22,0),(1.22,.02)],ROJO,None,0,1.5,H-.01,n=48); texto3('1',0,.085,.74,.52,ROJO,None,.03); [esf(1.77*math.sin(a),1.5-1.77*math.cos(a),.25,.06,BOM,None,(1,1,1),10) for a in [i*.349 for i in range(-8,9)]]
# ---------- taza ----------
mx,my=E.MUG; torno([(.72,0),(.70,.08),(.48,.14),(.44,.70),(.62,.80),(.62,.88)],mat('#efe9e0',.35,co=.4,var=.05,esc=4),None,mx,my,.02,n=48); caja(mx,my,.93,1.0,1.0,.10,ROJO,None,.05)
TZ=vac(mx,my,.98); MB=mat('#ffffff',.16,co=.8); torno([(.40,0),(.47,.03),(.49,.10),(.49,1.02),(.47,1.06),(.43,1.02),(.42,.18),(.05,.16)],MB,TZ,n=56); torno([(.42,.80),(.01,.80)],mat('#4a2a18',.2,co=.6),TZ,n=40)
tubo([(.46,0,.86),(.86,0,.90),(.88,0,.24),(.46,0,.22)],.065,MB,TZ); TZ.rotation_euler=(0,0,-.12)
_f=D.fonts.load(os.path.abspath('lilita.ttf'))
def curvo(s,tam,z,r,m,p):                              # letras pegadas a la taza
    w=[(.62 if c not in 'I1 ' else .36)*tam for c in s]; tot=sum(w); x=-tot/2
    for c,a in zip(s,w):
        an=(x+a/2)/r; x+=a
        if c!=' ': o=texto3(c,r*math.sin(an),-r*math.cos(an),z,tam,m,p,.012); o.rotation_euler=(math.pi/2,0,an)
curvo('#1',.42,.72,.492,ROJO,TZ); curvo('COUNTRY',.215,.40,.492,AZU,TZ)
# ---------- balanza con esfera ----------
BA=vac(0,E.BY,0); [tubo([(s*.95,k*.45,0),(s*.45,k*.45,.7),(0,k*.45,E.HB)],.09,AZU,BA) for s in(-1,1) for k in(-1,1)]; e_=torno([(.14,-.62),(.14,.62)],ORO,BA,0,0,E.HB,n=28); e_.rotation_euler=(math.pi/2,0,0)
VI=vac(0,0,E.HB,BA); caja(0,0,.02,2*E.LB+1.7,.85,.13,ROJO,VI,.05); [caja(x,0,.022,.22,.87,.135,ORO,VI,.03) for x in(-2.1,-1.05,1.05,2.1)]; [torno([(.95,.05),(1.02,.09),(1.02,.13),(.9,.10)],MET,VI,s*E.LB,0,0,n=48) for s in(-1,1)]
torno([(.09,E.HB),(.09,2.5)],MET,BA,0,.35,0,n=16); DI=vac(0,.12,3.35,BA); d_=torno([(1.18,0),(1.18,.16),(1.08,.20)],ORO,DI,n=72); d_.rotation_euler=(math.pi/2,0,0); d_=torno([(1.06,.18),(1.06,.205)],CRE,DI,n=72); d_.rotation_euler=(math.pi/2,0,0)
for i in range(11):
    a=math.radians(210-24*i); caja(.93*math.cos(a),-.215,.93*math.sin(a),.16 if i%5==0 else .10,.02,.035,OSC,DI,.005,ry=-a)
for i,s in((0,'0'),(5,'10'),(10,'20')): a=math.radians(210-24*i); texto3(s,.68*math.cos(a),-.215,.68*math.sin(a),.24,OSC,DI,.01)
AG=vac(0,-.24,0,DI); caja(.38,0,0,.86,.03,.07,ROJO,AG,.02); esf(0,-.26,0,.10,OSC,DI,(1,.5,1),20)
NM=[(t0,texto3(s,0,-.225,-.34,.36,m_,DI,.012)) for t0,s,m_ in((41.4,'0',OSC),(45.72,'9.8',ROJO),(E.LANZ+.12,'17.1',ROJO))]; km=texto3('MILLION KM²',0,-.22,-.66,.20,OSC,DI,.004); km.data.bevel_depth=.0
def aguja(t): v=9.8*mue(t-45.62,1.5,5) if t>45.62 else 0; v=17.1+(9.8-17.1)*(1-mue(t-E.LANZ-.08,1.6,5)) if t>E.LANZ+.08 else v; return math.radians(210-12*max(0,min(20.5,v)))
# ---------- rótulo 3D de la prueba ----------
RT=[(texto3('TEST 1',-3.55,-1.4,3.85,.95,CRE,None,.10),39.85),(texto3('SIZE',-3.55,-1.4,2.70,1.45,ROJO,None,.14),40.75)]
# ---------- pizarra y tiza de Tuvalu ----------
PZ=vac(5.55,1.75,0); PZ.rotation_euler=(0,0,-.16); caja(0,0,1.45,2.15,.10,1.45,mat('#8a5a2e',.6,bump=.3,esc=9),PZ,.04); caja(0,-.055,1.45,1.92,.03,1.22,mat('#23473a',.85,bump=.15,esc=20,var=.08),PZ,.01); [tubo([(s*.85,-.10,0),(s*.72,0,.8),(s*.60,.05,2.1)],.05,mat('#8a5a2e',.6),PZ) for s in(-1,1)]
TZM=mat('#f6f6ee',.95); PZT=[(texto3('USA    0',0,-.085,1.70,.40,TZM,PZ,.004),20),(texto3('WORLD  0',0,-.085,1.22,.40,TZM,PZ,.004),20),(texto3('WORLD  1',0,-.085,1.22,.40,TZM,PZ,.004),52.95)]
TI=vac(); t_=torno([(.085,-.50),(.10,-.47),(.10,.47),(.085,.50)],TZM,TI,n=20); esf(0,0,.5,.085,TZM,TI,(1,1,.4),14)
# ---------- partículas ----------
class Part:
    def __init__(s,n,m,forma='q'):
        s.n=n; s.k=4 if forma=='q' else 6; f=[]
        for i in range(n):
            b=i*s.k; f+= [(b,b+1,b+2,b+3)] if s.k==4 else [(b,b+2,b+4),(b+2,b+1,b+4),(b+1,b+3,b+4),(b+3,b,b+4),(b+2,b,b+5),(b+1,b+2,b+5),(b+3,b+1,b+5),(b,b+3,b+5)]
        s.o=malla([(0,0,-60)]*(n*s.k),f,m)
    def pon(s,fn):
        co=np.full((s.n*s.k,3),(0.,0.,-60.)); vis=False
        for i in range(s.n):
            r=fn(i)
            if r is None: continue
            vis=True; (x,y,z),h,a,b=r
            if s.k==4:
                u=np.array((math.cos(a),math.sin(a),0))*h; w=np.array((-math.sin(a)*math.cos(b),math.cos(a)*math.cos(b),math.sin(b)))*h*.62; P=np.array((x,y,z)); co[i*4:i*4+4]=(P-u-w,P+u-w,P+u+w,P-u+w)
            else: co[i*6:i*6+6]=((x-h,y,z),(x+h,y,z),(x,y-h,z),(x,y+h,z),(x,y,z-h*b),(x,y,z+h*b))
        s.o.hide_render=not vis
        if vis: s.o.data.vertices.foreach_set('co',co.ravel()); s.o.data.update()
CF=[Part(64,mat(c,.6,em=.15)) for c in CB[:5]]
def confeti(j):
    def f(i):
        r=random.Random(j*1000+i); return r
    return f
def conf(j,i,t):
    r=random.Random(j*1000+i); sg=r.choice((-1,1)); u=t-.38-r.uniform(0,.12)
    if t>17.1: return None                               # barrido entre planos
    if u<0: return None
    vx,vy,vz=-sg*r.uniform(-.8,3.2),r.uniform(-2.2,2.4),r.uniform(5.5,11); k=1.5; m_=(1-math.exp(-k*u))/k; x=sg*2.6+vx*m_; y=1.0+vy*m_; z=.6+(vz+5.2)*m_-1.15*u-0
    x+=.25*math.sin(u*2.4+i); piso=.05+.004*(i%7)
    if z<piso: return (x-.25*math.sin(u*2.4+i)+.25*math.sin(i),y,piso),.085,i*1.3,.05
    return (x,y,z),.085,u*3+i,u*(4+i%5)
UNO=Part(1,mat('#ff7ad0',.6,em=.2))                       # el papelito que cae en la cabeza
FU=[Part(46,mat(c,.4,em=14),'o') for c in('#ffd23f','#ff5a6e','#7fd4ff')]
FT=[(.0,-4.2,10,8.6),(.55,4.6,10,9.6),(1.15,-1.2,11,10.4)]
def fuego(j,i,t):
    T,x,y,z=FT[j]; u=t-T+(.18 if j==0 else 0)
    if not 0<u<1.5: return None
    r=random.Random(j*77+i); a=r.uniform(0,6.283); c=r.uniform(-1,1); s=math.sqrt(1-c*c); R=3.4*(1-math.exp(-3.4*u))*r.uniform(.85,1.05); return (x+R*s*math.cos(a),y+R*s*math.sin(a)*.6,z+R*c-1.1*u*u),.11*(1-ss((u-.7)/.8)),0,1.4
PO=[(esf(0,0,-60,1,mat('#efd9b4',.95),None,n=14),random.Random(i).uniform(0,6.283),random.Random(i+50).uniform(.45,1)) for i in range(30)]
GOL=[(.42,0,1.5,H,.9),(10.45,2.75,4.0,.05,1.2),(E.LANZ+.02,-E.LB,E.BY,.9,1.7),(58.5,1.9,-.9,.05,1.1)]
ST=vac(0,0,-60); ES_=[malla([(0,0,1.6),(.12,0,.12),(1.6,0,0),(.12,0,-.12),(0,0,-1.6),(-.12,0,-.12),(-1.6,0,0),(-.12,0,.12)],[(0,1,2,3,4,5,6,7)],mat('#fffbe0',.5,em=16),ST)]
AGU=torno([(1.15,.045),(1.15,.05)],mat('#2b1a10',1),None,1.9,-2.1,-60,n=40); GR=[]
for i in range(9):
    a=-.30+i*.47; GR.append(caja(1.9+1.18*math.cos(a),-2.1+1.18*math.sin(a),-60,.62,.24,.05,MA1 if i%2 else MA2,None,.01,rz=a,ry=-.75))
cielo('#3f9be8','#ffe7c4',.95); sol(.88,-.62,3.7,(1,.90,.74),.035); area(2,-13,6,0,0,1.6,520,7,(.78,.87,1)); area(-9,3,6,0,1.5,1.5,260,4,(1,.8,.55))
SOM=[None]
def coloca(c,P,Sx,rot): o=BO[c]; o.location=P; o.scale=Sx; o.rotation_euler=rot
def pinta(t):
    for c,o in BO.items(): o.location=(0,0,-90)
    W={'US':E.US(t),'RU':E.RUS(t),'TV':E.TUV(t),'GB':E.GBR(t)}
    for i,c in enumerate(E.RIV):
        r=E.riv(i,t)
        if r and not(c=='RU' and W['RU']): W[c]=r
    for i,c in enumerate(E.PUB): W[c]=E.grada(i,t)
    if not W['GB']: W['GB']=E.grada(28,t)
    # los rivales también están en la grada cuando no salen en primer plano
    camx=CAM.location
    for i,(c,P) in enumerate(W.items()):
        if not P:
            for ch in (): pass
            continue
        coloca(c,*P); ex=expr(E.gesto(c,t,i),t); m=E.mirada(c,t,P[0]); K[c].pon(ex,m,E.habla(c,t),parpa(t,i+1) if not(c=='US' and (t<3 or 48.8<t<52)) else 0)
    # marcador, balanza, rótulos
    on=t>=21.95; DU.hide_render=not on; DW0.hide_render=not on or t>=53.05; DW1.hide_render=t<53.05
    s=E.sube(t); BA.location=(0,E.BY,-5.2*(1-s)-(60 if t<39.62 else 0)); BA.rotation_euler=(0,0,.02*math.sin(t*40)*(39.7<t<41.4)); VI.rotation_euler=(0,E.angb(t),0); AG.rotation_euler=(0,-aguja(t),0)
    for j,(a,o) in enumerate(NM): o.hide_render=not(t>=a and (j==len(NM)-1 or t<NM[j+1][0]))
    for o,a in RT:
        u=t-a; vis=0<=u and t<42.2; o.hide_render=not vis
        if vis: k=mue(u,2.2,7); o.scale=(k,k,k); o.rotation_euler=(math.pi/2,.06*math.sin(t*3),0)
    for j,(o,a) in enumerate(PZT): o.hide_render=t<a or (j==1 and t>=52.95)
    PZ.location=(5.55,1.75,0 if t>30.9 else -60)
    tv=W['TV']
    if tv: x,y,z=tv[0]; esc=52.4<t<53.0; TI.location=(x-.52,y-.12,.58+max(0,z-.45)) if not(52.3<t<53.1) else (5.35+.35*math.sin(t*16),1.55,1.25+.1*math.sin(t*23)); TI.rotation_euler=(.10,.16+.12*math.sin(t*5),0) if not(52.3<t<53.1) else (.6,.5,0)
    else: TI.location=(0,0,-60)
    TZ.scale=(1,1,1+.05*math.exp(-6*max(0,t-29.75))*math.cos((t-29.75)*22)*(t>29.75))
    # partículas
    for j,p in enumerate(CF): p.pon(lambda i:conf(j,i,t))
    def uno(i):
        if not 3.1<t<9.45: return None
        u=(t-3.1)/1.15; zt=H+1.86; 
        if u<1: return (.42*math.sin(t*4.2)*(1-u),1.28,zt+2.0*(1-u)),.13,t*2.5,.5*math.sin(t*6)
        P=W['US'][0]; return (0,1.32,P[2]+W['US'][1][2]*.985+.01),.13,.6,.12
    UNO.pon(uno)
    for j,p in enumerate(FU): p.pon(lambda i:fuego(j,i,t))
    for j,(o,a,s) in enumerate(PO):
        Tg=next((g for g in GOL[::-1] if t>g[0]),None); u=(t-Tg[0])/1.0 if Tg else 9
        if 0<u<1: o.location=(Tg[1]+math.cos(a)*(.5+1.7*eo(u)*s)*Tg[4],Tg[2]+math.sin(a)*(.4+1.3*eo(u)*s)*Tg[4],Tg[3]+(.10+.6*eo(u)*s)*Tg[4]); o.scale=((.17*s*(.4+eo(u))*(1-ss((u-.3)/.7))+.001)*Tg[4]**.7,)*3
        else: o.location=(0,0,-60)
    if 51.35<t<52.05: P=E.US(t)[0]; k=math.sin((t-51.35)/.7*math.pi); ST.location=(P[0],P[1]-1.2,P[2]); ST.scale=(k*1.5,)*3; ST.rotation_euler=(0,t*2.4,0); BO['US'].location=(0,0,-90) if t>51.55 else BO['US'].location
    else: ST.location=(0,0,-60)
    cr=t>=58.5; so=ss((t-57.3)/1.2); AGU.location=(1.9,-2.1,0 if t>57.3 else -60); AGU.scale=(max(.05,so),max(.05,so),1)
    for i,g in enumerate(GR): g.location=(g.location[0],g.location[1],.22 if cr else -60)
if __name__=='__main__': corre(E,pinta)
