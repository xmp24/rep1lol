"""escena.py CORTO WxHxSP out f t…   |  … r f0 f1   → jpg (y mp4 con ffmpeg si r)"""
import sys,os,time,json,subprocess
K=sys.argv[1]; sys.argv=[sys.argv[0]]+sys.argv[2:]
from props import *
import base,cara as CA
from linea import *
l=L(K); g=l.g; q0=random.Random(5); cil=lambda r,h,m,p=None,x=0,y=0,z=0,n=32: torno([(r*.96,0),(r,h*.04),(r,h*.96),(r*.96,h)],m,p,x,y,z,n=n)
# ---------------------------------------------------------------- materiales
def lava(esc=.32,brillo=2.0,estira=1.):
    m=D.materials.new('lava'); m.use_nodes=True; n=m.node_tree; N=n.nodes.new; Lk=n.links.new; o=next(x for x in n.nodes if x.type=='OUTPUT_MATERIAL')
    g_=N('ShaderNodeNewGeometry'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,estira); Lk(g_.outputs['Position'],mp.inputs[0]); nz=N('ShaderNodeTexNoise'); nz.noise_dimensions='4D'; nz.inputs['Scale'].default_value=esc*1.3; nz.inputs['Detail'].default_value=2; Lk(mp.outputs[0],nz.inputs['Vector'])
    ad=N('ShaderNodeVectorMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=(2.6,2.6,2.6); Lk(nz.outputs['Color'],ad.inputs[0]); Lk(mp.outputs[0],ad.inputs[2])
    v=N('ShaderNodeTexVoronoi'); v.voronoi_dimensions='4D'; v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=esc; Lk(ad.outputs[0],v.inputs['Vector'])
    r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.0; e[0].color=(*lin('#fff3a0'),1); e[1].position=.62; e[1].color=(*lin('#7d0f08'),1)
    for p,c in((.022,'#ffe050'),(.045,'#ffab18'),(.11,'#ff650c'),(.26,'#d63208')): k=e.new(p); k.color=(*lin(c),1)
    Lk(v.outputs['Distance'],r.inputs[0]); em=N('ShaderNodeEmission'); Lk(r.outputs[0],em.inputs[0]); lp=N('ShaderNodeLightPath'); mr=N('ShaderNodeMapRange'); mr.inputs[3].default_value=.35; mr.inputs[4].default_value=brillo; Lk(lp.outputs['Is Camera Ray'],mr.inputs[0]); Lk(mr.outputs[0],em.inputs[1]); Lk(em.outputs[0],o.inputs[0]); m['ani']=1; return m,mp,nz,v
LAV=[lava(.30,1.5),lava(.55,1.9,.35)]
ROJO=mat('#f0384a',.32,co=.5); VERDE=mat('#21b85a',.32,co=.5); BLANCO=mat('#fff6ea',.35,co=.4); OSC=mat('#2b1b3a',.6); ORO=mat('#ffc531',.3,co=.5,me=.2); ACERO=mat('#5b6488',.32,me=.65); ACER2=mat('#c9d2ea',.25,me=.8)
# ---------------------------------------------------------------- lugar
cielo('#1b1c6b','#b0408a',.75); sol(.95,-.55,2.3,(1,.93,.88),.12); sol(1.25,2.4,2.0,(1,.45,.30),.2); area(5,-16,9,0,0,5,900,9,(.78,.80,1))
malla([(-90,-30,0),(90,-30,0),(90,120,0),(-90,120,0)],[(0,1,2,3)],LAV[0][0])
R0=mat('#4b2450',.95,bump=.8,esc=2,var=.18); R1=mat('#6d3158',.95,bump=.8,esc=2,var=.18)
for x,y,r,h,s in((-15,34,15,17,1),(2,44,17,13,2),(17,36,15,19,3),(-30,58,24,26,4),(32,60,26,28,5),(6,66,24,22,6)): monte(x,y,r,h,'#5a2a5c' if y<50 else '#47286e',None,s,60)
esf(6.5,70,31,4.2,mat('#fff3c9',.8,em=1.1,bump=.3,esc=1,var=.08),None,n=32)
# cascadas de lava
for x,y,w,h in((-7.5,24,1.5,11),(8.8,22,1.8,9),(1.5,33,1.3,12)): malla([(x-w/2,y,0),(x+w/2,y,0),(x+w*.4,y+1.2,h),(x-w*.4,y+1.2,h)],[(0,1,2,3)],LAV[1][0]); piedra(x,y+1.8,w*1.4,'#4b2450',int(x*3),None,h-.3); esf(x,y-.2,0,w*.8,mat('#ffd35a',.6,em=1.8),None,(1.3,.7,.35))
for i in range(26):
    x=q0.uniform(-14,14); y=q0.uniform(3,26)
    if abs(x)<4.8 and y<5: continue
    piedra(x,y,q0.uniform(.3,1.1),'#3d1d3f',i,None,-.1)
# ---------------------------------------------------------------- objetos de los cubos (caben en ±.62)
def ob(k,p):
    q=vac(0,0,0,p); M=mat
    if k=='bate':
        w=M('#e9c48a',.45,bump=.12,esc=7,co=.2); b=vac(-.10,0,0,q); b.rotation_euler=(0,.55,0); caja(0,0,-.16,.30,.12,.80,w,b,.05); cil(.055,.42,M('#2747a8',.8,bump=.5,esc=24),b,0,0,.24,16); esf(.36,-.12,-.30,.19,M('#c81e2c',.35,co=.5),q,n=24); t=torno([(.193,-.02),(.197,0),(.193,.02)],M('#fff',.6) if 0 else M('#ffffff',.6),q,.36,-.12,-.30,n=32,tap=False); t.rotation_euler=(.6,.5,0)
    elif k=='chai':
        c=M('#d9743a',.35,co=.6); torno([(.20,-.42),(.26,-.40),(.36,.10),(.40,.24),(.36,.24),(.33,.12)],c,q,n=36,tap=False); torno([(.0,.16),(.345,.16)],M('#c98a50',.3,co=.4),q,n=36,tap=False); torno([(.34,-.02),(.375,.0),(.385,.06),(.365,.08)],M('#fff0d0',.5),q,n=36,tap=False)
        for i in(-1,0,1): tubo([(i*.13,0,.24),(i*.13+.07,0,.36),(i*.13-.05,0,.47),(i*.13+.03,0,.58)],.028,M('#ffffff',.9,em=.5),q)
        torno([(.0,-.44),(.48,-.44),(.54,-.38),(.50,-.40),(.0,-.41)],M('#fff0d0',.4,co=.4),q,n=36)
    elif k=='mango':
        a=esf(0,0,-.02,.42,M('#ffa51f',.35,co=.5),q,(1.12,.85,.92),32); a.rotation_euler=(0,-.5,0); b=esf(-.10,-.05,.10,.34,M('#f2552b',.38,co=.5),q,(1.0,.92,.8),28); b.rotation_euler=(0,-.5,0); tubo([(.20,0,.36),(.24,0,.46),(.22,0,.54)],.03,M('#5b3a22',.8),q); h=esf(.44,-.04,.44,.22,M('#3fae3f',.5,co=.3),q,(1.2,.25,.5),18); h.rotation_euler=(0,.35,0)
    elif k=='biryani':
        torno([(.0,-.44),(.30,-.44),(.50,-.28),(.54,-.02),(.50,.04),(.46,.0)],M('#d98a3e',.3,me=.55),q,n=64,tap=False); esf(0,0,-.02,.47,M('#ffdb7a',.7,bump=.5,esc=16,var=.12),q,(1,1,.50),28)
        for i in range(80): a=q0.uniform(0,6.28); r=.45*math.sqrt(q0.random()); o=esf(r*math.cos(a),r*math.sin(a),.0+.24*(1-(r/.47)**2)**.5+q0.uniform(-.01,.02),.058,M(q0.choice(['#fff3d2','#ffd05a','#ffb52e','#fff8e6']),.6),q,(1,.35,.35),8); o.rotation_euler=(q0.uniform(-.4,.4),q0.uniform(-.4,.4),q0.uniform(0,3))
        for x,y,c,r in((-.16,-.24,'#a8522a',.11),(.15,-.22,'#a8522a',.12),(.0,-.10,'#fffaf0',.10),(-.02,-.34,'#3fae3f',.05),(.28,-.12,'#3fae3f',.05)): esf(x,y,.22,r,M(c,.5),q,(1.2,.9,.8),14)
    elif k=='bus':
        a=M('#ffc42a',.3,co=.6); caja(0,0,.02,1.12,.42,.58,a,q,.09); caja(0,-.215,.10,.98,.03,.22,M('#2a3a58',.12,co=.8),q,.02); caja(0,-.216,-.12,1.10,.02,.05,M('#2e9e54',.4),q,0)
        for x in(-.30,-.06,.18): caja(x,-.232,.10,.035,.02,.23,a,q,0)
        for x in(-.32,.32): z=cil(.13,.10,M('#1c1c26',.7),q,x,-.17,-.28,24); z.rotation_euler=(math.pi/2,0,0); esf(x,-.27,-.28,.055,M('#dfe5ea',.3,me=.6),q,(1,.4,1),12)
        for i in range(3): caja(-.34+i*.30,0,.34,.24,.28,.06,M('#fff6ea',.5),q,.02)
        caja(.545,0,-.12,.05,.34,.10,M('#fff6ea',.4),q,.02)
    elif k=='helado':
        w=M('#e0a052',.6,bump=.5,esc=14,var=.12); torno([(.02,-.62),(.27,-.02),(.24,-.02)],w,q,n=26); esf(0,0,.10,.31,M('#ff8fc0',.45,co=.2,bump=.25,esc=6),q,n=28); esf(0,0,.40,.25,M('#fff2d6',.45,co=.2,bump=.25,esc=6),q,n=28); esf(.02,-.02,.67,.08,M('#e01e36',.2,co=.9),q,n=16)
        for x,z in((-.20,-.10),(.12,-.16),(.02,-.12)): esf(x,-.20,z,.065,M('#ff8fc0',.45,co=.2),q,(1,1,1.6),12)
    elif k=='nata':
        torno([(.34,-.26),(.54,.10),(.50,.12),(.46,.08)],M('#d98a35',.6,bump=.7,esc=9,var=.2),q,n=60,tap=False,on=lambda a,j:.035*math.sin(a*18)); torno([(.0,.12),(.30,.115),(.485,.07)],M('#ffd24a',.25,co=.7),q,n=44,tap=False); q.rotation_euler=(.55,0,0)
        for i in range(9): a=q0.uniform(0,6.28); r=.38*math.sqrt(q0.random()); esf(r*math.cos(a),r*math.sin(a),.118,q0.uniform(.04,.09),M('#7a3a14',.4,co=.4),q,(1.3,1,.12),12)
    elif k=='futbol':
        esf(0,0,0,.48,M('#ffffff',.35,co=.5),q,n=40); f=(1+5**.5)/2; V=[Vector(v).normalized() for a in(-1,1) for b in(-f,f) for v in((0,a,b),(a,b,0),(b,0,a))]
        for v in V:
            P=[]; u=v.cross(Vector((.3,.5,.8))).normalized(); w=v.cross(u); 
            for i in range(5): a=i*1.2566; P.append((v*.478+u*.155*math.cos(a)+w*.155*math.sin(a)).normalized()*.488)
            malla(P,[(0,1,2,3,4)],M('#17171f',.4,co=.4),q)
        q.rotation_euler=(.3,.2,.4)
    elif k=='sirope':
        a=M('#a8480e',.12,co=1); torno([(.0,-.52),(.32,-.52),(.36,-.46),(.36,-.02),(.28,.14),(.13,.24),(.12,.36)],a,q,n=36); cil(.15,.14,M('#e02a36',.4,co=.4),q,0,0,.35,28); caja(0,-.33,-.22,.52,.10,.36,M('#fff6ea',.6),q,.03)
        # hoja de arce en la etiqueta
        H=[(0,.17),(.035,.10),(.085,.12),(.07,.04),(.12,.075),(.13,.035),(.175,.03),(.15,-.03),(.09,-.075),(.10,-.10),(.012,-.09),(.012,-.16)]; H=H+[(-x,z) for x,z in H[::-1][:-1]]; malla([(x,-.392,z-.21) for x,z in H],[tuple(range(len(H)))],M('#e02a36',.5),q); tubo([(.12,0,.18),(.30,0,.24),(.36,0,.08),(.30,0,-.02)],.035,a,q)
    elif k=='termo':
        caja(0,.03,0,.44,.10,1.16,M('#fff6ea',.5,co=.3),q,.12); cil(.05,.66,M('#f6d6d6',.2,co=.6),q,0,-.05,-.22,18); cil(.055,.40,M('#ee2233',.3,em=.4),q,0,-.07,-.22,18); esf(0,-.06,-.34,.12,M('#ee2233',.25,co=.8,em=.4),q,n=22)
        for i in range(6): caja(.14,-.03,-.14+i*.115,.09 if i%2 else .05,.02,.018,OSC,q,0)
        texto3('30°',-.40,-.06,.12,.27,M('#ee2233',.4),q,.02)
    elif k=='alce':
        b=M('#7a4a2a',.85,bump=.4,esc=12,var=.12); q.scale=(.84,)*3; esf(0,0,.08,.27,b,q,(1,.9,1.05),26); esf(0,-.18,-.22,.24,M('#8d5a35',.85,bump=.3,esc=12),q,(1.1,.95,.95),26)
        for s in(-1,1):
            esf(s*.12,-.24,.17,.085,M('#ffffff',.3,em=.1),q,n=14); esf(s*.115,-.31,.17,.045,OSC,q,n=10); esf(s*.09,-.40,-.20,.04,OSC,q,n=10); o=esf(s*.28,.02,.20,.10,b,q,(1.5,.5,.8),14)
            A=M('#e6c08a',.6,bump=.2,esc=6); tubo([(s*.12,.05,.30),(s*.30,.05,.40),(s*.46,.05,.42)],.05,A,q); esf(s*.50,.05,.46,.17,A,q,(1.05,.35,.75),18)
            for d,h in((.36,.60),(.48,.66),(.60,.62)): tubo([(s*(d+.02),.05,.48),(s*d,.05,h)],.035,A,q)
    elif k=='donut':
        def ro(R,r,m,n=48,c=20,f=0,z=0):
            v=[((R+r*math.cos(b))*math.cos(a),(R+r*math.cos(b))*math.sin(a),z+r*math.sin(b)) for a in[2*math.pi*i/n for i in range(n)] for b in[2*math.pi*j/c for j in range(c)]]; malla(v,[(i*c+j,((i+1)%n)*c+j,((i+1)%n)*c+(j+1)%c,i*c+(j+1)%c) for i in range(n) for j in range(c)],m,q,True)
        ro(.33,.19,M('#dc9a4e',.6)); ro(.33,.192,M('#ff86bd',.25,co=.7),z=.035)
        for i in range(34): a=q0.uniform(0,6.28); b=q0.uniform(.5,2.4); o=caja((.33+.2*math.cos(b))*math.cos(a),(.33+.2*math.cos(b))*math.sin(a),.04+.2*math.sin(b),.07,.022,.022,M(q0.choice(['#ffffff','#ffd23f','#4aa8ff','#7ad05a']),.5),q,.01,rz=q0.uniform(0,3))
        q.rotation_euler=(1.05,0,0)
    return q
# ---------------------------------------------------------------- torres
def pilar(x):
    torno([(1.55,-.5),(1.45,.2),(1.15,.9),(1.05,1.5),(1.25,Z0-.18),(1.22,Z0)],mat('#54284f',.95,bump=1,esc=2.2,var=.2),None,x,0,0,n=22,on=lambda a,j:.05*math.sin(a*5+j)+.04*math.sin(a*9+j*2)); torno([(1.62,-.1),(1.62,.10),(1.4,.16)],mat('#ffb52e',.6,em=1.2),None,x,0,0,n=30)
class Cubo:
    def __init__(s,x,i,izq):
        k,nom=g['cubos'][i]; s.i=i; s.izq=izq; s.pl=k=='placa'; s.q=vac(x,0,Z0+CU*i); s.c=vac(0,0,.72 if s.pl else CU/2,s.q); W,H=(3.0,1.4) if s.pl else (CU-.04,CU-.06); s.M=[]
        if s.pl: s.M.append(caja(0,.1,0,W,.7,H,ROJO,s.c,.12)); s.M.append(caja(0,-.27,0,W-.28,.06,H-.28,ROJO,s.c,.06)); s.tx=texto3(nom,0,-.32,0,.62 if len(nom)<8 else .50,BLANCO,s.c,.05)
        else:
            t=.15; a=W/2-t/2; b=H/2-t/2; s.M+=[caja(-a,0,0,t,W,H,ROJO,s.c,.05),caja(a,0,0,t,W,H,ROJO,s.c,.05),caja(0,.02,b,W-2*t+.06,W-.05,t,ROJO,s.c,.03),caja(0,.02,-b,W-2*t+.06,W-.05,t,ROJO,s.c,.03)]; caja(0,W/2-.1,0,W-.1,.08,H-.1,mat('#ffe9c8',.8,em=.42),s.c,0)
            s.o=ob(k,s.c); s.o.location=(0,-.18,.12 if k!='alce' else .04); s.o.scale=[a*(.98 if k!='alce' else 1) for a in s.o.scale]; w=min(1.62,.155*len(nom)+.3); s.et=caja(0,-W/2-.05,-H/2+.21,w,.08,.33,BLANCO,s.c,.05); s.tx=texto3(nom,0,-W/2-.10,-H/2+.21,min(.27,2.55/len(nom)),OSC,s.c,.012); s.tx.data.bevel_depth=0
        # tapa con interrogación
        s.t=vac(0,-(.36 if s.pl else W/2+.03),(H/2),s.c); caja(0,0,-H/2,W-.02,.10,H-.02,ROJO,s.t,.05); texto3('?',0,-.08,-H/2,1.05,BLANCO,s.t,.05)
        # tick
        s.v=vac(W/2-.18,-(.42 if s.pl else W/2+.12),H/2-.18 if not s.pl else -H/2+.2,s.c); z=cil(.24,.08,VERDE,s.v); z.rotation_euler=(math.pi/2,0,0); tubo([(-.11,-.13,.0),(-.03,-.13,-.09),(.13,-.13,.10)],.036,BLANCO,s.v)
        s.t0=next(t for t,j in l.cur if j==i); s.t1=next(k[0] for k in l.ok if k[3]==i); s.col=None
    def pon(s,t):
        ok=t>=s.t1+(0 if s.izq else .30)
        if s.izq:
            u=(t-s.t0-.18)/.35; s.t.rotation_euler=(-2.6*eo(u),0,0) if u>0 else (0,0,0); ve(s.t,u<1.3); ve(s.o,u>0) if not s.pl else None; ve(s.tx,u>0); ve(s.et,u>0) if not s.pl else None; act=s.t0<=t<s.t1; k=1+.035*math.sin(t*9)*act+(.18*math.exp(-6*(t-s.t1))*math.cos((t-s.t1)*20) if t>s.t1 else 0); s.c.scale=(k,k,k)
            if not s.pl: s.o.rotation_euler[2]=(.35*math.sin(t*2.2) if act else 0)
        else:
            u=(t-s.t1-.22)/.40; ve(s.q,u>0); ve(s.t,False); k=max(.02,cl(u)); e=1+.25*math.sin(cl(u)*math.pi)*(u<1); s.c.scale=(e,e,k); s.c.location.z=(.72 if s.pl else CU/2)*k
        c=VERDE if ok else ROJO
        if c!=s.col:
            s.col=c
            for o in s.M: o.data.materials[0]=c
        ve(s.v,ok and (s.izq or t>s.t1+.62))
pilar(XT); pilar(XG); IZ=[Cubo(XT,i,True) for i in range(5)]; DE=[Cubo(XG,i,False) for i in range(5)]
# ---------------------------------------------------------------- garra
GA=vac(0,0,0); ES=vac(0,0,0); GP=vac(0,0,0,ES)      # ES: punto alto del péndulo
torno([(.30,1.72),(.62,1.66),(.86,1.30),(.86,1.06),(.70,.98)],ACERO,GP,n=44); torno([(.875,1.12),(.90,1.14),(.90,1.24),(.875,1.26)],ORO,GP,n=44,tap=False); esf(0,-.86,1.40,.13,mat('#ff3040',.25,co=.8,em=1.5),GP,n=16)
for i in range(10): a=i*math.pi/5+.3; o=caja(.885*math.sin(a),-.885*math.cos(a),1.19,.20,.03,.11,OSC,GP,.01,rz=a,ry=.5)
torno([(.12,1.70),(.12,2.0),(.2,2.05),(.2,2.2),(.1,2.22)],ACER2,GP,n=20); DED=[]
for a in(-1.45,1.45,math.pi):
    p=vac(.62*math.sin(a),-.62*math.cos(a),1.10,GP); p.rotation_euler=(0,0,a); r=vac(0,0,0,p); tubo([(0,0,0),(0,-.42,.02),(0,-.68,-.42),(0,-.74,-1.05),(0,-.56,-1.62),(0,-.20,-1.92)],.105,ACER2,r); esf(0,-.66,-.36,.17,ORO,r,n=18); esf(0,-.20,-1.92,.15,ROJO,r,n=18); DED.append(r)
def es(z,rz):
    c=D.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=.055; s=c.splines.new('NURBS'); P=[(.13,.0),(.13,.20),(0,.30),(-.13,.20),(-.13,-.20),(0,-.30),(.13,-.20)]; s.points.add(len(P)-1); s.use_cyclic_u=True
    for i,(x,y) in enumerate(P): s.points[i].co=(x,0,y,1)
    c.materials.append(ACER2); o=link(D.objects.new('t',c),GP); o.location=(0,0,z); o.rotation_euler=(0,0,rz)
for i in range(34): es(2.38+i*.44,(i%2)*math.pi/2+.25)
# ---------------------------------------------------------------- personajes
bolas([g['H'],g['G']]); CR={c:CA.Cara(BO[c],c) for c in(g['H'],g['G'])}; PR={}
def pieza(p,w):
    c=BO[g[w]]
    if p=='gafas': return gafas(c)
    o=vac(0,0,-60)
    if p=='mando': caja(0,0,0,.42,.22,.80,mat('#ffc531',.35,co=.5),o,.08); z=cil(.13,.10,mat('#ff3040',.3,em=.8),o,0,-.10,.18,24); z.rotation_euler=(math.pi/2,0,0); caja(0,-.13,-.12,.22,.03,.07,OSC,o,.02); tubo([(.1,0,.4),(.1,0,.75)],.022,ACER2,o); esf(.1,0,.78,.06,ROJO,o,n=12)
    else: ob({'taza':'chai'}.get(p,p),vac(0,0,0,o))
    return o
for a,b,p,w in l.pr:
    if (p,w) not in PR: PR[(p,w)]=[pieza(p,w),[]]
    PR[(p,w)][1].append((a,b))
LU=area(0,-2,.4,0,0,6,0,5,(1,.42,.10)); LU2=area(XG,-3,1,XG,0,5,140,4,(1,.5,.2)); LU3=area(XT,-3,1,XT,0,5,140,4,(1,.5,.2))
with vivo(): GO=[Part(46,mat(c,.5,em=1.0),'o') for c in('#ff8a14','#f23a0a')]; CF=[Part(34,mat(c,.6,em=.25)) for c in CB[:5]]; BR=Part(70,mat('#ffc53a',.6,em=3),'o'); BU=[esf(0,0,-50,1,mat('#ffb02e',.5,em=1.3),None,n=18) for _ in range(16)]
def pinta(t):
    for m,mp,nz,v in LAV: nz.inputs['W'].default_value=t*.16; v.inputs['W'].default_value=t*.30
    LAV[1][1].inputs['Location'].default_value=(0,0,t*1.4)
    for c in IZ+DE: c.pon(t)
    sw=l.sw(t); zc=l.zh(min(t,l.suel)) if t>=l.suel else l.zh(t); ES.location=(math.sin(sw)*4.,0,zc); ES.rotation_euler=(0,-sw*.9,0); ab=ss((t-l.suel)/.14) if t>l.suel else 0
    for r in DED: r.rotation_euler=(.75*ab,0,0)
    LU.location=(0,-2.2,.5); LU.data.energy=min(260,40+520/max(1.6,zc)**1.1)
    for w in 'HG':
        c=g[w]; o=BO[c]; x,y,z=l.cen(w,t); cu=l.cual(w,t)=='cuelga'; exl=l.exH if w=='H' else l.exG; h=l.habla(w,t); ex=CA.expr(exl,t); nom=[e for a,e in exl if a<=t+1e-6][-1]
        if cu: rot=(0,-sw*.9+(.10*math.sin(t*31) if nom=='susto' else 0),.16); sx=sz=1+.03*math.sin(t*24)*(nom=='susto'); 
        else: k=l.talla(t); sz=k*(1+.02*math.sin(t*3.2)); sx=1/math.sqrt(sz); rot=(0,.10*math.sin(t*2.1)+(.14 if nom=='duda' else 0),-.20); z=z-1+sz
        o.location=(x,y,z); o.scale=(sx,sx,sz); o.rotation_euler=rot; cam=[c_ for a,c_ in l.cam if a<=t+1e-6][-1]
        mi=(.75 if cu else -.75, (-.45 if cu else .2) if 0 else max(-1,min(1,((l.zg(t)-l.zh(t))*(1 if cu else -1))*.2)))
        if cam in('H','G','cae','caeya','C') and h>0: mi=(.25 if cu else -.25,0)
        if cam=='C' and cu: mi=(0,-.9)
        if nom=='susto' and cam!='C': mi=(mi[0]*.5,-.6 if math.sin(t*3)>0 else .1)
        CR[c].pon(ex,mi,h,CA.parpa(t,CR[c].sd))
    for (p,w),(o,L_) in PR.items():
        on=[(a,b) for a,b in L_ if a<=t<b]; ve(o,bool(on))
        if on:
            a=on[0][0]; u=t-a; x,y,z=l.cen(w,t)
            if p=='gafas': o.location=(0,0,1.6*(1-eo((u-.25)/.35)) if u<.6 else 0)
            else: k=eo(u/.3); s_=-1 if l.cual(w,t)=='torre' else 1; o.location=(x+s_*1.02,-.95,z-.55+.05*math.sin(t*4)-1.2*(1-k)); o.rotation_euler=(0,.12*math.sin(t*5)*1,0); o.scale=(.9*k+.01,)*3
    # partículas
    def gotas(j):
        def f(i):
            for n_,(a,*_) in enumerate(l.bad):
                u=t-a-.30
                if 0<u<1.5: q=random.Random(i*7+j*99+n_); an=q.uniform(0,6.28); v=q.uniform(.6,2.6); z=q.uniform(5,10.5)*u-7*u*u; return None if z<-.1 else ((math.cos(an)*v*u,-.4+math.sin(an)*v*u,z),q.uniform(.07,.20)*(1.1-u*.5),0,1.2)
            return None
        return f
    for j,p in enumerate(GO): p.pon(gotas(j))
    def conf(j):
        def f(i):
            for n_,(a,_,_,ii) in enumerate(l.ok):
                u=t-a-.30
                if 0<u<1.6:
                    q=random.Random(i*13+j*71+n_); an=q.uniform(-1.2,1.2); v=q.uniform(4,9); x=XG if i%2 else XT; z0=Z0+CU*(ii+1); d=1-math.exp(-2.2*u); return (x+math.sin(an)*v*d*.55,-1.4+q.uniform(-1,1),z0+math.cos(an)*v*d*.6-1.8*u*u),q.uniform(.08,.14),q.uniform(0,6)+t*7,t*9+i
            return None
        return f
    for j,p in enumerate(CF): p.pon(conf(j))
    def bra(i): q=random.Random(i+500); T=q.uniform(2.5,5); u=((t+q.uniform(0,9))%T)/T; return (q.uniform(-6,6)+.4*math.sin(t*2+i),q.uniform(-1.5,9),u*15),.05*(1-u)*q.uniform(.7,1.5)+.004,0,1
    BR.pon(bra)
    for i,o in enumerate(BU):
        q=random.Random(i+70); T=q.uniform(1.4,2.8); u=((t+q.uniform(0,9))%T)/T; r=q.uniform(.25,.6)*math.sin(min(1,u*1.15)*math.pi/2)*(u<.87); x,y=q.uniform(-6.5,6.5),q.uniform(-2.5,8); o.location=(x,y,-.05) if r else (0,0,-50); o.scale=(max(r,.01),)*2+(max(r,.01)*.7,)
def camara(t):
    p,o=l.cam3(t); p,o=Vector(p),Vector(o); CAM.location=p; CAM.rotation_euler=(o-p).to_track_quat('-Z','Y').to_euler(); cd.lens=l.LEN
W,H,sp=map(int,sys.argv[1].split('x')); prep(W,H,sp); cd.sensor_fit='HORIZONTAL'; S.cycles.max_bounces=3; S.cycles.diffuse_bounces=1; S.cycles.glossy_bounces=1; S.cycles.transmission_bounces=1; out=sys.argv[2]; os.makedirs(out,exist_ok=True)
fr=[float(a) for a in sys.argv[4:]] if sys.argv[3]=='f' else [i/30 for i in range(int(sys.argv[4]),int(sys.argv[5]))]
for t in fr:
    z=time.time(); pinta(t); camara(t); C.view_layer.update(); S.render.filepath=os.path.abspath(f'{out}/{round(t*30):05d}.jpg'); bpy.ops.render.render(write_still=True); print('CUADRO',round(t,2),round(time.time()-z,1),flush=True)
if sys.argv[3]=='r': a=int(sys.argv[4]); subprocess.run(f'ffmpeg -v error -y -r 30 -start_number {a} -i {out}/%05d.jpg -c:v libx264 -crf 13 -preset medium -pix_fmt yuv420p {out}/{K}_{a:05d}.mp4 && rm {out}/*.jpg',shell=True)
