"""la sala del botón rojo y sus objetos"""
from props import *
H=8.0; RP=7.2; LZ={}
def anillo(R0,R1,z0,z1,m,a0,a1,n=40,bis=.03):
    v,f=[],[]
    for i in range(n+1): a=math.radians(a0+(a1-a0)*i/n); c,s=math.cos(a),math.sin(a); v+=[(R0*c,R0*s,z0),(R1*c,R1*s,z0),(R1*c,R1*s,z1),(R0*c,R0*s,z1)]
    for i in range(n):
        for k in range(4): f.append((4*i+k,4*i+(k+1)%4,4*i+4+(k+1)%4,4*i+4+k)[::-1])
    f+=[(0,1,2,3),(4*n+3,4*n+2,4*n+1,4*n)]; return malla(v,f,m,bis=bis)
PU=None
def sala():
    global PU
    A,B_=mat('#3b4fa0',.45,co=.25,bump=.05,esc=20),mat('#4a62bd',.45,co=.25,bump=.05,esc=20); OS=mat('#1c2348',.5,co=.3); LU=mat('#8fe9ff',.4,em=5); AM=mat('#ffc928',.45,co=.4); NE=mat('#1b1d2a',.5,co=.3); ME=mat('#c5cde2',.28,me=.85)
    N=17; a0,a1=-28,208; da=(a1-a0)/N
    for i in range(N):
        a=a0+i*da
        if i in(3,4): continue
        for k,(z0,z1) in enumerate(((.55,2.75),(2.9,5.3),(5.45,7.35))): anillo(RP,RP+.25,z0,z1,A if (i+k)%2 else B_,a+.45,a+da-.45,6,.06)
    anillo(RP+.18,RP+.5,0,H,OS,a0,a0+3*da,24); anillo(RP+.18,RP+.5,0,H,OS,a0+5*da,a1,50); anillo(RP+.18,RP+.5,4.6,H,OS,a0+3*da,a0+5*da,12)
    anillo(RP-.05,RP+.2,.30,.44,LU,a0,a0+3*da,20,.01); anillo(RP-.05,RP+.2,.30,.44,LU,a0+5*da,a1,50,.01); anillo(RP-.1,RP+.2,0,.24,OS,a0,a0+3*da,20); anillo(RP-.1,RP+.2,0,.24,OS,a0+5*da,a1,50)
    anillo(RP-.35,RP+.1,7.45,7.62,LU,a0,a1,70,.01)
    anillo(RP-.02,RP+.2,4.8,7.35,A,a0+3*da+.5,a0+5*da-.5,10,.06)
    am=math.radians(a0+4*da); PU=(RP*math.cos(am),RP*math.sin(am),am)
    q=vac(PU[0],PU[1],0); q.rotation_euler=(0,0,am-math.pi/2)
    for s in(-1,1): caja(s*1.62,.0,2.25,.34,.7,4.5,AM,q,.05); [caja(s*1.62,-.37,.35+j*.62,.36,.02,.20,NE,q,.0,ry=.6) for j in range(7)]
    caja(0,.0,4.55,3.6,.7,.34,AM,q,.05); caja(0,-.40,5.15,1.5,.12,.5,NE,q,.05); texto3('EXIT',0,-.48,5.15,.42,mat('#ff4b4b',.4,em=2.5),q,.01)
    caja(0,1.1,2.3,4.2,.1,5.2,mat('#dff4ff',.5,em=2.2),q,0); [caja(s*2.0,.7,2.3,.1,.9,5.2,OS,q,0) for s in(-1,1)]
    with suelo(): torno([(11,-.3),(11,0)],mat('#a9b4d8',.22,co=.5),n=90)
    anillo(4.55,4.75,0,.012,OS,0,360,90,0); torno([(2.05,0),(2.05,.02)],NE,n=72)
    for i in range(20): anillo(1.62,2.02,.018,.03,AM,i*18,i*18+9,4,0)
    anillo(1.5,11,H,H+.3,mat('#8c99c9',.6),0,360,90,0); anillo(1.45,1.75,H-.12,H+.05,AM,0,360,60); anillo(3.4,3.6,H-.05,H+.02,LU,0,360,80,0)
    [caja(6.3*math.cos(a),6.3*math.sin(a),H-.08,8.8-3.6,.16,.16,OS,None,.02,rz=a) for a in[i*math.pi/6+.26 for i in range(12)]]
    caja(0,6.55,5.35,5.6,.3,2.7,NE,None,.12); caja(0,6.52,5.35,5.8,.2,2.9,AM,None,.12); caja(0,6.38,5.35,5.2,.04,2.35,mat('#0a0d1e',1.),None,.02)
    caja(0,6.35,2.55,6.4,.9,.16,ME,None,.05); caja(0,5.88,2.55,6.44,.05,.07,LU,None,.0)
    torno([(1.25,0),(1.25,.12),(1.05,.20),(.92,.75),(1.02,.86),(1.02,.96),(.94,1.0),(.80,1.0),(.80,.9)],ME,n=72); torno([(1.03,.30),(1.03,.42),(.98,.60)],NE,n=60)
    for i in range(16): a=i*math.pi/8; caja(1.02*math.cos(a),1.02*math.sin(a),.91,.012,.17,.09,AM if i%2 else NE,None,0,rz=a)
    cielo('#3a4378','#2a3058',.55); LZ['k']=area(1.5,-6.5,7.6,0,.6,.8,900,3.2,(1,.93,.84)); LZ['f']=area(-6,-8,4,0,0,1.5,300,6,(.72,.82,1)); LZ['b']=area(0,4.5,7.4,0,0,.5,420,4,(.75,.88,1)); LZ['c']=area(0,-1,7.8,0,0,0,260,3,(1,1,1))
EST=dict(n=dict(k=(900,(1,.93,.84)),f=(300,(.72,.82,1)),b=(420,(.75,.88,1)),c=(260,(1,1,1)),w=.55),
 r=dict(k=(520,(1,.22,.16)),f=(190,(1,.20,.25)),b=(620,(1,.10,.10)),c=(420,(1,.25,.2)),w=.30),
 o=dict(k=(16,(.35,.5,1)),f=(14,(.3,.45,1)),b=(34,(.35,.5,1)),c=(4,(.4,.5,1)),w=.05),
 u=dict(k=(120,(.42,.14,1)),f=(90,(.35,.15,1)),b=(300,(.55,.2,1)),c=(90,(.4,.2,1)),w=.16),
 b=dict(k=(560,(.35,.62,1)),f=(260,(.3,.5,1)),b=(560,(.25,.6,1)),c=(300,(.5,.7,1)),w=.45))
def pon_luz(a,b,k):
    A,B=EST[a],EST[b]
    for n,o in LZ.items(): o.data.energy=A[n][0]*(1-k)+B[n][0]*k; o.data.color=[x*(1-k)+y*k for x,y in zip(A[n][1],B[n][1])]
    w=next(q for q in S.world.node_tree.nodes if q.type=='BACKGROUND'); w.inputs[1].default_value=A['w']*(1-k)+B['w']*k
RO=lambda:mat('#e8202a',.18,co=1.,em=.12); AZ=lambda:mat('#1f6bff',.18,co=1.,em=.12); VE=lambda:mat('#23c04a',.18,co=1.,em=.12)
def tapon(m,r=.78,p=None): g=vac(0,0,0,p); torno([(r,-.25),(r,.10),(r*.95,.20),(r*.80,.27),(r*.45,.32),(.01,.335)],m,g,n=64); return g
def boina(p=None):
    g=vac(0,.05,.80,p); g.rotation_euler=(-.08,.22,0); m=mat('#20264d',.95,bump=.5,esc=26); torno([(.60,-.06),(.66,-.02),(.98,.10),(1.02,.20),(.80,.34),(.40,.42),(.01,.43)],m,g,n=56); torno([(.61,-.10),(.63,-.02)],mat('#c22b35',.9),g,n=56); torno([(.04,.40),(.03,.56)],m,g,n=12); return g
def chistera(p=None):
    g=vac(.0,.06,.86,p); g.rotation_euler=(-.06,-.12,0); m=mat('#17171f',.35,co=.5); torno([(.88,.05),(.92,.0),(.86,-.02),(.55,-.03),(.55,.02),(.50,.10),(.52,.70),(.56,.80),(.50,.83),(.01,.83)],m,g,n=56); torno([(.525,.08),(.53,.24)],mat('#c21f33',.6),g,n=56); return g
def reloj(p=None):
    g=vac(0,0,0,p); O=mat('#e6b445',.22,me=.95); torno([(.26,-.05),(.29,0),(.26,.05)],O,g,n=40).rotation_euler=(math.pi/2,0,0); torno([(.235,.0),(.235,.056)],mat('#fff8e6',.5,em=.1),g,n=40).rotation_euler=(math.pi/2,0,0); K=mat('#22202a',.5); caja(0,-.065,.07,.022,.01,.15,K,g,0); caja(.05,-.065,0,.11,.01,.022,K,g,0); torno([(.05,.27),(.05,.35)],O,g,n=14); tubo([(-.06,0,.36),(0,0,.45),(.06,0,.36)],.016,O,g); return g
def cadena(p):
    g=vac(.50,-.90,-.50,p); g.rotation_euler=(-.25,0,.52); r=reloj(g); r.scale=(.8,)*3; O=mat('#e6b445',.22,me=.95); tubo([(-.55,-.02,.35),(-.30,-.04,.10),(-.05,-.03,.30)],.022,O,g); return g
def campana(p=None):
    g=vac(0,0,0,p); O=mat('#e0a838',.22,me=.95); torno([(.24,-.24),(.255,-.20),(.18,-.05),(.15,.08),(.08,.14),(.01,.15)],O,g,n=36); esf(0,0,-.25,.06,mat('#5a4320',.4,me=.6),g,n=12); tubo([(-.05,0,.14),(0,0,.23),(.05,0,.14)],.02,O,g); return g
def cencerro(p):
    g=vac(0,-.98,-.66,p); g.rotation_euler=(.35,0,0); c=campana(g); c.scale=(.95,)*3; h=vac(0,0,-.60,p); r=.80; torno([(r+.03,-.05),(r+.05,0),(r-.02,.07)],mat('#7a3d1d',.7),h,n=48); return c
def balon(p=None,r=.42):
    g=vac(0,0,0,p); esf(0,0,0,r,mat('#fbfbf7',.35,co=.5),g,n=40); K=mat('#16161e',.4,co=.4); fi=(1+5**.5)/2
    for a in [Vector(v).normalized() for v in [(0,s*1,t*fi) for s in(-1,1) for t in(-1,1)]+[(s*1,t*fi,0) for s in(-1,1) for t in(-1,1)]+[(t*fi,0,s*1) for s in(-1,1) for t in(-1,1)]]:
        o=torno([(r*.36,0),(r*.33,r*.05),(.01,r*.075)],K,g,*(a*r*.945),n=5,liso=False); o.rotation_euler=a.to_track_quat('Z','Y').to_euler()
    return g
def lupa(p=None):
    g=vac(0,0,0,p); O=mat('#d9a53a',.25,me=.9); t=[(.34*math.cos(a),0,.34*math.sin(a)) for a in[i*math.pi/12 for i in range(25)]]; tubo(t,.05,O,g); esf(0,0,0,.33,vidrio(),g,(1,.12,1),30); tubo([(.24,0,-.26),(.62,0,-.66)],.065,mat('#6b3a1e',.45,co=.4),g); return g
def croissant(p=None):
    g=vac(0,0,0,p); m=mat('#d98a35',.45,co=.45,bump=.3,esc=7,var=.18)
    for i in range(9): u=(i-4)/4; a=u*1.25; r=.36*(1-.62*abs(u)**1.5); o=esf(.72*math.sin(a),.0,.55-.72*math.cos(a),r,m,g,(.62,1.,1.),22); o.rotation_euler=(0,-a,0)
    return g
def caja_r(p=None):
    g=vac(0,0,0,p); m=mat('#e3a35a',.8,bump=.2,esc=9,var=.06); RJ=mat('#d8323e',.4,co=.4); caja(0,0,.55,1.3,1.2,1.1,m,g,.03); caja(0,0,.55,.22,1.24,1.14,RJ,g,.01); caja(0,0,.55,1.34,.22,1.14,RJ,g,.01); [esf(s*.22,0,1.22,.2,RJ,g,(1.2,.6,.7),18) for s in(-1,1)]; return g
def martillo(p=None):
    g=vac(0,0,0,p); w=mat('#a5622f',.45,co=.4,bump=.15,esc=8); me=mat('#59647e',.3,me=.8); torno([(.07,0),(.08,.6),(.065,1.5)],w,g,n=18); o=torno([(.30,-.50),(.34,-.44),(.34,.44),(.30,.50)],me,g,0,0,1.55,n=30); o.rotation_euler=(0,math.pi/2,0); return g
def cupula(p=None): g=vac(0,0,0,p); torno([(1.25,0),(1.25,1.2),(1.15,1.75),(.85,2.15),(.4,2.35),(.01,2.4)],vidrio(),g,n=60); torno([(1.32,0),(1.32,.12),(1.22,.14)],mat('#c5cde2',.28,me=.85),g,n=60); esf(0,0,2.48,.14,mat('#c5cde2',.28,me=.85),g); return g
def burger(p=None):
    g=vac(0,0,0,p); P=mat('#d98a3a',.45,co=.4); torno([(.42,0),(.46,.05),(.44,.16),(.38,.18)],P,g,n=40); torno([(.47,.17),(.49,.23),(.47,.29)],mat('#5a2d1a',.8,bump=.6,esc=14),g,n=40); torno([(.50,.29),(.52,.31),(.50,.34)],mat('#ffc32e',.5),g,n=4); torno([(.49,.33),(.54,.36),(.48,.40)],mat('#63b53a',.7),g,n=40,on=lambda a,j:.06*math.sin(a*11)); torno([(.45,.38),(.47,.45),(.40,.60),(.22,.70),(.01,.73)],P,g,n=40); q=random.Random(2)
    for i in range(22): a,k=q.uniform(0,6.28),q.uniform(.05,.34); esf(k*math.cos(a),k*math.sin(a),.715-.62*k*k,.022,mat('#fff2cf',.6),g,(1.3,.8,.7),6)
    return g
def cartel(tx,p=None):
    g=vac(0,0,0,p); caja(0,0,1.25,2.1,.08,1.0,mat('#ffd02c',.5,co=.3),g,.04); caja(0,-.02,1.25,1.95,.07,.86,mat('#1b1d2a',.5),g,.03); L=tx.split('|'); [texto3(l,0,-.08,1.25+(len(L)-1)*.2-.40*i,.36,mat('#ffd02c',.5,em=.4),g,.01) for i,l in enumerate(L)]; caja(0,.03,.4,.10,.06,.9,mat('#c5cde2',.28,me=.85),g,.01); return g
def ojazo(p=None):
    g=vac(0,0,0,p); esf(0,0,0,1.75,mat('#fbf7ee',.25,co=.8,em=.25),g,n=64); q=vac(0,0,0,g); esf(0,0,-1.18,.78,mat('#e0a21e',.3,co=.8,em=.5),q,(1,1,.75),40); esf(0,0,-1.55,.42,mat('#0a090d',.2,co=1),q,(1,1,.65),32); esf(.18,-.18,-1.80,.10,mat('#ffffff',.3,em=5),q); return g
def trampilla():
    m=mat('#d3373f',.4,co=.4); Y=mat('#ffc928',.45,co=.4); R=[]
    for s in(-1,1):
        g=vac(s*1.48,0,H+.02); n=24; pt=[(-s*1.48+s*1.46*math.sin(a),1.46*math.cos(a)) for a in[math.pi*i/n for i in range(n+1)]]; v=[(x,y,z) for z in(-.06,.06) for x,y in pt]; k=n+1; f=[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,(i+1)%k,(i+1)%k+k,i+k) for i in range(k)]; malla(v,f,m,g); caja(-s*.75,0,-.09,.9,.2,.05,Y,g,.01); R.append(g)
    return R
def puerta():
    x,y,a=PU; g=vac(x,y,0); g.rotation_euler=(0,0,a-math.pi/2); q=vac(0,.12,0,g); m=mat('#7d8bb8',.35,me=.5); caja(0,0,2.2,2.95,.26,4.4,m,q,.06); [caja(0,-.15,.7+i*1.0,2.5,.06,.7,mat('#5c6a9a',.4,me=.5),q,.05) for i in range(4)]; esf(0,-.2,2.2,.28,mat('#ff3b3b',.3,em=3),q,(1,.4,1)); return q

def gafas_p(p,el=.80,sep=.27,a=.235,b=.165,r=1.045):
    """gafas planas pegadas a la esfera (r=1); el: altura en radianes"""
    g=vac(0,0,0,p); N=mat('#15161f',.10,co=1.); O=mat('#e9b83f',.22,me=.95); ce=[]
    for s in(-1,1):
        az=s*sep/max(.35,math.cos(el)); n=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el))); q=vac(*(n*r),g); q.rotation_euler=n.to_track_quat('Z','Y').to_euler()
        o=torno([(1,-.02),(1,.02),(.86,.05),(.01,.065)],N,q,n=40); o.scale=(a,b,1); tubo([(a*1.02*math.cos(t),b*1.03*math.sin(t),.012) for t in[i*math.pi/12 for i in range(25)]],.022,O,q)
        az2=az+s*a*.98/max(.35,math.cos(el)); ce.append((az,az2))
    P=lambda az,e,k=1.05:tuple(Vector((math.sin(az)*math.cos(e),-math.cos(az)*math.cos(e),math.sin(e)))*k)
    w=ce[1][0]-a*.95/max(.35,math.cos(el)); tubo([P(-w,el+.03),P(0,el+.07,1.075),P(w,el+.03)],.024,O,g)
    for s in(-1,1): z=ce[1][1]; tubo([P(s*(z+i*.22),el-.02*i,1.045) for i in range(5)],.022,O,g)
    return g
