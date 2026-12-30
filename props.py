"""piezas 3D: taza, ganso, vaca, koala, marcador, accesorios, partículas"""
from util import *
import base
class capa:
    def __init__(s,n): s.n=n
    def __enter__(s): s.a=base.CAPA[0]; base.CAPA[0]=s.n
    def __exit__(s,*a): base.CAPA[0]=s.a
vivo=lambda:capa('vivo'); suelo=lambda:capa('suelo'); tapa=lambda:capa('tapa')
def ve(o,si):
    """muestra u oculta un objeto con todos sus hijos"""
    if o.get('ho')==(not si): return
    o['ho']=not si; o.hide_render=not si
    for h in o.children: ve2(h,si)
def ve2(o,si):
    o.hide_render=not si; o['ho']=not si
    for h in o.children: ve2(h,si)
AC=[]      # piezas que siempre dan la cara a la cámara (giro extra en o['ex'])
_ft=[None]
def curvo(s,tam,z,r,m,p):
    """texto pegado a un cilindro, con el ancho real de cada letra"""
    if _ft[0] is None: from PIL import ImageFont; _ft[0]=ImageFont.truetype('lilita.ttf',200)
    w=[(_ft[0].getlength(c)/200+.035)*tam for c in s]; tot=sum(w); x=-tot/2; R=[]
    for c,a in zip(s,w):
        an=(x+a/2)/r; x+=a
        if c!=' ': o=texto3(c,(r+.008)*math.sin(an),-(r+.008)*math.cos(an),z,tam,m,p,.010); o.rotation_euler=(math.pi/2,0,an); R.append(o)
    return R
def taza(p=None,x=0,y=0,z=0,cacao=False):
    g=vac(x,y,z,p); MB=mat('#ffffff',.16,co=.8); torno([(.40,0),(.47,.03),(.49,.10),(.49,1.02),(.47,1.06),(.43,1.02),(.42,.18),(.05,.16)],MB,g,n=56); tubo([(.46,0,.86),(.86,0,.90),(.88,0,.24),(.46,0,.22)],.065,MB,g)
    AC.append(g) if p is None else 0; curvo('#1',.40,.72,.492,mat('#d5303a',.38,co=.5),g); curvo('COUNTRY',.178,.41,.492,mat('#2456b8',.38,co=.5),g); return g
def amigo(g):
    """la taza corregida con tiza: COUNTRY tachado y FRIEND debajo; el agujero y su parche"""
    M_=mat('#ff8a1f',.9,bump=.3,esc=40); F=curvo('FRIEND',.205,.185,.492,M_,g); T=[tubo([(.510*math.sin(a),-.510*math.cos(a),.41+.02*math.sin(a*9)) for a in[-.72+i*.144 for i in range(11)]],.016,M_,g)]
    a=-.95; H=esf(.487*math.sin(a),-.487*math.cos(a),.66,.050,mat('#1a1418',.9),g,(1,.5,1),14); H.rotation_euler=(0,0,a); P=esf(.492*math.sin(a),-.492*math.cos(a),.66,.085,mat('#f6f6ee',.95,bump=.6,esc=30),g,(1.15,.40,1),16); P.rotation_euler=(0,0,a); return F+T,H,P
class Lagrima:
    """lagrima de dibujo pegada a la esfera: nace bajo el ojo, resbala por la mejilla y se seca"""
    def __init__(s,p,lado=1):
        import cara as K; s.l=lado; s.kk=None; s.ne=K.Tira(p,K.NEG,1,25,6); s.az=K.Tira(p,mat('#7fd0ff',.25,em=.35),1,25,6); s.br=K.Tira(p,K.BRI,1,17,5); s.pon(-1,0)
    def pon(s,t,t0,dur=0):
        u=t-t0
        if u>0 and dur: u=u%4.4 if u<dur-3.2 or u%4.4>u-dur else -1
        on=0<u<3.2; k=ss((u-.55)/1.9); e=min(1,max(0,u)/.40)*(1-ss((u-2.6)/.6)) if on else 0; kb=(round(k,3),round(e,3))
        if kb==s.kk or (e<.02 and s.kk and s.kk[1]<.02): return
        s.kk=kb; q=__import__('cara')._c
        def gota(w,h,r,c,cap):
            x=s.l*(.315+.085*k)+w*c; z=-.215-.345*k; v=np.sqrt(np.maximum(0,1-c*c)); a=z+h*(1-np.abs(c))**1.5*.75+r*v*.45; b=z-r*v; return (x,a,b,cap,0.) if e>.02 else (x,b,b,.9,0.)
        s.ne.pon([gota(.077*e,.185*e,.092*e,q(25),1.027)]); s.az.pon([gota(.056*e,.140*e,.070*e,q(25),1.033)])
        c=q(17); v=np.sqrt(np.maximum(0,1-c*c)); x=s.l*(.315+.085*k)-.020*e+.014*e*c; z=-.232-.345*k; s.br.pon([(x,z+.024*e*v,z-.024*e*v,1.039,0.) if e>.02 else (x,z+0*v,z+0*v,.9,0.)])
def pedestal(x,y): torno([(.72,0),(.70,.08),(.48,.14),(.44,.70),(.62,.80),(.62,.88)],mat('#efe9e0',.35,co=.4,var=.05,esc=4),None,x,y,.02,n=48); caja(x,y,.93,1.0,1.0,.10,mat('#d5303a',.38,co=.5),None,.05)
def ojo(g,x,y,z,r): esf(x,y,z,r,mat('#ffffff',.12,co=.8),g,(1,.7,1.1),16); esf(x,y-r*.62,z,r*.5,mat('#14131c',.25,co=.6),g,(1,.5,1.15),12); esf(x+r*.18,y-r*.86,z+r*.2,r*.15,mat('#ffffff',.3,em=3),g,n=8)
class Ganso:
    def __init__(s,x,y,z=0,rz=0,e=1.):
        s.g=vac(x,y,z); s.g.rotation_euler=(0,0,rz); s.g.scale=(e,)*3; B=mat('#fbfaf4',.7,bump=.35,esc=14); N=mat('#f28a1d',.45,co=.4); s.z=z
        esf(0,.12,.62,.48,B,s.g,(.86,1.25,.82),28); esf(0,.78,.80,.20,B,s.g,(.8,1.3,.6),16); [esf(k*.40,.16,.66,.36,B,s.g,(.30,1.15,.66),18) for k in(-1,1)]
        for k in(-1,1): tubo([(k*.18,0,.30),(k*.18,0,.05)],.045,N,s.g); esf(k*.18,-.10,.03,.15,N,s.g,(.9,1.25,.22),12)
        s.n=vac(0,-.32,.80,s.g); tubo([(0,.05,0),(0,-.14,.28),(0,-.02,.62),(0,-.04,.86)],.125,B,s.n); esf(0,-.06,.95,.215,B,s.n,(.95,1.15,.95),20)
        s.p1=vac(0,-.26,.94,s.n); esf(0,-.12,0,.16,N,s.p1,(.62,1.35,.34),16); s.p2=vac(0,-.26,.90,s.n); esf(0,-.10,-.02,.14,N,s.p2,(.58,1.2,.26),14)
        for k in(-1,1): ojo(s.n,k*.10,-.21,1.02,.062); c=caja(k*.10,-.27,1.10,.13,.03,.035,mat('#1b1822',.6),s.n,.01,ry=k*.42); s.cej=getattr(s,'cej',[])+[(c,k)]
    def pon(s,t,honk=(),bueno=()):
        h=max([math.sin(math.pi*cl((t-a)/.34)) for a in honk]+[math.sin(math.pi*cl((t-a-.42)/.3)) for a in honk]+[0]); b=max([ss((t-a)/.3)*(1-ss((t-a-1.6)/.5)) for a in bueno]+[0])
        s.p1.rotation_euler=(-.30*h,0,0); s.p2.rotation_euler=(.62*h,0,0); s.n.rotation_euler=(.10*math.sin(t*1.7)+.30*h+.18*b,.05*math.sin(t*1.1)+.35*b,.18*math.sin(t*.9)); s.g.location.z=s.z+.10*h
        for c,k in s.cej: c.rotation_euler=(0,k*(.42-.75*b),0); c.location.z=1.10+.05*b
class Vaca:
    def __init__(s,x=0,y=0,z=0,rz=0,e=1.,casco=False,gafas=False):
        s.g=vac(x,y,z); s.g.scale=(e,)*3; s.g.rotation_euler=(0,0,rz); W=mat('#fffdf8',.75,bump=.15,esc=12); K=mat('#26222a',.7); R=mat('#f4a3a8',.55,co=.2); s.e=e
        s.c=vac(0,0,1.18,s.g); esf(0,0,0,.72,W,s.c,(1.45,.86,.84),32)
        for a,b,c,r in((.45,-.52,.22,.34),(-.42,-.56,.0,.30),(-.85,-.28,.30,.26),(.1,-.60,-.18,.20),(.0,.0,.52,.40)): esf(a,b*.93,c*.98,r,K,s.c,(1,.30 if c<.5 else 1,.8 if c<.5 else .25),18)
        s.P=[]
        for a,b in((-.70,-.30),(-.70,.30),(.66,-.30),(.66,.30)): q=vac(a,b,.95,s.g); torno([(.15,0),(.12,-.55),(.12,-.80)][::-1],W,q,n=18); torno([(.13,-.95),(.14,-.78)],K,q,n=18); s.P.append(q)
        esf(.35,-.05,.62,.26,R,s.g,(1,.9,.6),16); s.k=vac(1.02,-.06,1.55,s.g); esf(.10,-.02,.0,.40,W,s.k,(.95,.86,1.),26); esf(.30,-.14,-.22,.27,R,s.k,(1.05,1.0,.72),22)
        for k in(-1,1): esf(.44,-.18+k*.11,-.16,.035,K,s.k,n=8); esf(-.02,k*.42,.16,.17,K if k<0 else W,s.k,(.5,1.25,.7),14); torno([(.055,0),(.01,.26)],mat('#e8dcc0',.4),s.k,.02,k*.2,.34,n=10)
        ojo(s.k,.16,-.34,.12,.10); esf(-.02,-.30,.18,.20,K,s.k,(.8,.35,.9),14); s.b=caja(.33,-.36,-.33,.22,.03,.025,K,s.k,.01); s.cola=vac(-1.0,0,1.45,s.g); tubo([(0,0,0),(-.22,0,-.1),(-.30,0,-.6)],.035,W,s.cola); esf(-.30,0,-.68,.09,K,s.cola,(1,1,1.5),10)
        if casco: esf(.14,-.05,.05,.74,vidrio(),s.k,n=32); torno([(.50,0),(.54,.05),(.50,.10)],mat('#dfe5ea',.3,me=.6),s.k,.08,-.02,-.66,n=36)
        if gafas: 
            for k in(0,1): torno([(.12,0),(.15,.01),(.15,.03),(.12,.03)],K,s.k,.10+.28*k,-.44,.12,n=20).rotation_euler=(math.pi/2,0,0)
    def pon(s,t,x=None,y=0,z=0,rz=None,anda=0,trot=1.):
        if x is not None: s.g.location=(x,y,z+(.05*abs(math.sin(t*9*trot)) if anda else 0))
        if rz is not None: s.g.rotation_euler=(0,0,rz) if not isinstance(rz,tuple) else rz
        for i,p in enumerate(s.P): p.rotation_euler=(0,(.55*math.sin(t*9*trot+(0,math.pi,math.pi,0)[i]) if anda else 0),0)
        s.k.rotation_euler=(0,.07*math.sin(t*1.8),.06*math.sin(t*1.1)); s.cola.rotation_euler=(.4*math.sin(t*3),0,0); s.b.scale=(1+.25*math.sin(t*7),1,1); s.c.scale=(1,1,1+.015*math.sin(t*2.4))
def vidrio():
    if 'VID' in MT: return MT['VID']
    m=D.materials.new('vid'); m.use_nodes=True; n=m.node_tree; o=next(q for q in n.nodes if q.type=='OUTPUT_MATERIAL'); mx=n.nodes.new('ShaderNodeMixShader'); tr=n.nodes.new('ShaderNodeBsdfTransparent'); g=n.nodes.new('ShaderNodeBsdfGlossy'); f=n.nodes.new('ShaderNodeFresnel'); f.inputs[0].default_value=1.22; g.inputs['Roughness'].default_value=.03; tr.inputs[0].default_value=(.93,.97,1,1)
    n.links.new(f.outputs[0],mx.inputs[0]); n.links.new(tr.outputs[0],mx.inputs[1]); n.links.new(g.outputs[0],mx.inputs[2]); n.links.new(mx.outputs[0],o.inputs[0]); MT['VID']=m; return m
def koala(p):
    g=vac(.04,.02,.98,p); G=mat('#9aa0a8',.9,bump=.6,esc=16,var=.08); C=mat('#e9e6e2',.9); K=mat('#22202a',.4,co=.4)
    esf(0,.1,.12,.34,G,g,(1.15,.95,.75),22); esf(0,-.20,.24,.27,G,g,(1.1,.9,.95),22); [ (esf(k*.27,-.16,.42,.14,G,g,(1,.55,1),14),esf(k*.27,-.22,.42,.09,C,g,(1,.5,1),12)) for k in(-1,1)]; esf(0,-.44,.22,.075,K,g,(.8,.7,1.25),14)
    for k in(-1,1): caja(k*.11,-.43,.30,.09,.02,.016,K,g,.006,ry=k*.2); tubo([(k*.28,-.05,.08),(k*.42,-.22,-.05),(k*.44,-.38,-.24)],.075,G,g)
    return g
def casco(p): g=vac(0,0,0,p); esf(0,0,0,1.22,vidrio(),g,n=48); torno([(.72,-1.06),(.78,-1.02),(.78,-.90),(.72,-.86)],mat('#dfe5ea',.3,me=.6),g,n=48); return g
def gorro(p,c='#d5303a'): g=vac(0,.02,.60,p); m=mat(c,.95,bump=.9,esc=22); torno([(.80,-.08),(.86,0),(.86,.16),(.80,.20)],mat('#fff4e8',.95,bump=.9,esc=26),g,n=44); torno([(.80*math.cos(a*.157)+.004,.14+.50*math.sin(a*.157)) for a in range(11)],m,g,n=56); esf(0,0,.70,.15,mat('#fff4e8',.95,bump=1,esc=20),g,n=16); return g
def bufanda(p,c='#2456b8'): g=vac(0,0,-.62,p); torno([(.80,-.13),(.92,-.08),(.94,.04),(.84,.12)],mat(c,.95,bump=.9,esc=20),g,n=44); caja(.42,-.86,-.10,.24,.10,.52,mat(c,.95,bump=.9,esc=20),g,.04,ry=.15); return g
def gafas(p): g=vac(0,0,0,p); m=mat('#15151d',.08,co=1); [esf(k*.33,-1.045,.17,.29,m,g,(1.08,.26,.95),24) for k in(-1,1)]; caja(0,-1.07,.24,.24,.05,.05,m,g,.02); return g
def cinta(p,z=.52): g=vac(0,0,z,p); r=math.sqrt(1-z*z)+.02; torno([(r+.03,-.10),(r+.045,-.06),(r-.02,.09),(r-.06,.12)],mat('#e0303c',.9,bump=.5,esc=20),g,n=48); torno([(r+.042,-.035),(r+.012,.045)],mat('#ffffff',.9),g,n=48); return g
TZN={}
def tiza(p=None):
    """la pizarrita del marcador de Tuvalu, con su tiza"""
    g=vac(0,0,0,p); MW=mat('#b8763a',.55,bump=.2,esc=9,co=.2); PZ=mat('#1f4a3c',.85,bump=.10,esc=20,var=.06); BL=mat('#fbfbf4',.9,em=.10); AM=mat('#ffd23f',.8,em=.12)
    caja(0,.02,0,.70,.05,.54,MW,g,.025); caja(0,-.012,0,.61,.03,.45,PZ,g,.008); caja(0,-.030,-.055,.012,.006,.26,BL,g,0)
    for s,x in(('USA',-.155),('WORLD',.155)): texto3(s,x,-.030,.145,.105 if s=='USA' else .088,BL,g,.003).data.bevel_depth=.001
    N=[]
    for k in(-1,1):
        L=[]
        for n in range(8): o=texto3(str(n),k*.155,-.030,-.055,.27,AM,g,.004); o.data.bevel_depth=.002; L.append(o)
        N.append(L)
    t=vac(-.37,-.10,.41,g); t.rotation_euler=(.35,-.65,0); torno([(.012,-.21),(.045,-.15),(.05,-.13),(.05,.17),(.043,.19)],mat('#ffffff',.95,bump=.2,esc=30),t,n=22)
    g['tv']=1; AC.append(g); TZN[g.name]=(N,t); return g
def globo(p,c,x,y,z,r=.42): g=vac(x,y,z,p); esf(0,0,0,r,mat(c,.18,co=.9),g,(.9,.9,1.12),24); torno([(.05,-.03),(.0,.03)],mat(c,.3),g,0,0,-r*1.14,n=8); tubo([(0,0,-r*1.15),(.04,0,-r*1.9),(-.03,0,-r*2.9)],.008,mat('#ffffff',.6),g); return g
class Part:
    """n piezas (q=papelito, o=octaedro) colocadas cuadro a cuadro"""
    def __init__(s,n,m,forma='q'):
        s.n=n; s.k=4 if forma=='q' else 6; f=[]
        for i in range(n):
            b=i*s.k; f+= [(b,b+1,b+2,b+3)] if s.k==4 else [(b,b+2,b+4),(b+2,b+1,b+4),(b+1,b+3,b+4),(b+3,b,b+4),(b+2,b,b+5),(b+1,b+2,b+5),(b+3,b+1,b+5),(b,b+3,b+5)]
        with vivo(): s.o=malla([(0,0,-60)]*(n*s.k),f,m)
        s.o['np']=1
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
CB=['#e8353d','#ffc83a','#2f7fe0','#36b56a','#ff7ad0','#fff4dc']
class Nieve:
    def __init__(s,n=170,v=1.4,viento=-1.2,col='#ffffff',X=9,Y=(-6,8),H=8,r=.035): s.p=Part(n,mat(col,.8,em=.5),'o'); s.a=(n,v,viento,X,Y,H,r)
    def pon(s,t,vis=True):
        n,v,w,X,Y,H,r=s.a
        def f(i):
            if not vis: return None
            q=random.Random(i); y=q.uniform(*Y); z=(q.uniform(0,H)-t*v*q.uniform(.7,1.3))%H; x=(q.uniform(-X,X)+t*w*q.uniform(.7,1.3)+.3*math.sin(t*1.3+i)+X)%(2*X)-X; return (x,y,z),r*q.uniform(.6,1.3),0,1
        s.p.pon(f)
class Confeti:
    def __init__(s,n=52): s.P=[Part(n,mat(c,.6,em=.15)) for c in CB[:5]]
    def pon(s,t,T,X=8,H=9,Y=(-3,4)):
        for j,p in enumerate(s.P):
            def f(i):
                q=random.Random(j*1000+i); u=t-T-q.uniform(0,2.2)
                if u<0: return None
                x=q.uniform(-X,X)+.4*math.sin(u*2+i); y=q.uniform(*Y); z=H-u*q.uniform(1.6,2.6)
                if z<.05: return ((x-.4*math.sin(u*2+i),y,.06),.085,i,.05) if u<9 else None
                return (x,y,z),.09,u*3+i,u*(4+i%5)
            p.pon(f)
class Polvo:
    """nubecillas de aterrizaje"""
    def __init__(s,col='#efd9b4',n=18):
        with vivo(): s.o=[(esf(0,0,-60,1,mat(col,.95),None,n=14),random.Random(i).uniform(0,6.283),random.Random(i+50).uniform(.45,1)) for i in range(n)]
    def pon(s,t,G):
        g=next((g for g in G[::-1] if g[0]<t<g[0]+1),None)
        for o,a,k in s.o:
            if not g: o.location=(0,0,-60); o.hide_render=True; continue
            u=t-g[0]; T,x,y,z,e=g; o.hide_render=False; o.location=(x+math.cos(a)*(.5+1.7*eo(u)*k)*e,y+math.sin(a)*(.4+1.3*eo(u)*k)*e,z+(.10+.6*eo(u)*k)*e); o.scale=((.17*k*(.4+eo(u))*(1-ss((u-.3)/.7))+.001)*e**.7,)*3
