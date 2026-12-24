"""El mundo de los conejos: finca, palacio, jaulas, carruaje, granja e interior."""
import bpy,math,random,numpy as np
import kit
from kit import *
import world as w
pi=math.pi
def H(x,y):
    x=np.asarray(x,float);y=np.asarray(y,float);r=np.hypot((x+4)/1.6,y)
    h=(fbm(x*.045+50,y*.045+50,4)-.5)*1.9*ss(14,46,r)+(fbm(x*.35,y*.35,3,3)-.5)*.10
    rd=np.exp(-((y+1.2)/2.0)**4)*ss(-16,-21,x);h=h*(1-rd)-.10*rd
    pal=ss(60,50,np.abs(x-22))*ss(40,46,y)*ss(82,74,y);h=h*(1-pal)+.55*pal
    return h+(17*ss(120,300,y)+13*ss(-50,-150,y)+15*ss(95,250,np.abs(x)))*fbm(x*.012+3,y*.012+8,3)
def hz(x,y): return float(H(x,y))
def P(x,y,dz=0): return (x,y,hz(x,y)+dz)
w.H=H;w.hz=hz;w.P=P
import world2
from world2 import mat,leafy
world2.hz=hz;world2.H=H;world2.P=P
import bichos
CX=15.0 # zona de jaulas
def terrain(M):
    def ax(a,b,lo,hi,d,g=1.09):
        c=list(np.arange(lo,hi,d));s=d;x=hi
        while x<b:c.append(x);s=min(s*g,9);x+=s
        x=lo;s=d
        while x>a:s=min(s*g,9);x-=s;c.append(x)
        return np.array(sorted(c))
    xs=ax(-330,330,-46,36,.22);ys=ax(-220,420,-16,24,.22);X,Y=np.meshgrid(xs,ys);Z=H(X,Y)+(fbm(X*1.7,Y*1.7,3,11)-.5)*.07
    nx,ny=len(xs),len(ys);v=np.stack([X,Y,Z],-1).reshape(-1,3);i=np.arange(nx*ny).reshape(ny,nx);f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    me=bpy.data.meshes.new('suelo');me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel());me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,4));me.update();me.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
    x,y=v[:,0],v[:,1];rd=roadm(x,y);cg=.75*np.exp(-(np.hypot((x-19)/1.2,(y-4)/1.6)/5.2)**4)
    road=np.clip(rd+cg+.6*np.exp(-(np.hypot(x-60,y+40)/7)**4),0,1);mud=np.clip(np.exp(-((np.abs(y+1.2)-.8)/.28)**2)*.6*(x<-18),0,1);sand=np.clip(np.exp(-((np.abs(x-22)-0)/3.0)**4)*(y>16)*(y<48)*.9+np.exp(-((y-47)/4.0)**4)*(np.abs(x-22)<30),0,1)
    a=me.attributes.new('mask','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.stack([road,mud,sand,np.ones_like(x)],1).ravel().astype('f'));me.materials.append(M['terrain']);o=bpy.data.objects.new('suelo',me);bpy.context.scene.collection.objects.link(o);return o
def roadm(x,y): return np.exp(-((y+1.2)/2.1)**4)*ss(-15.5,-19,x)
def palace(M):
    b=B();S=M['quoin'];PL=M['plaster'];W_,D_,Hh=44,11,9.2;b.box((0,0,Hh/2-.6),(W_,D_,Hh+1.2),PL,bev=.05)
    def win(x,y,z,ww,wh,arch=False):
        b.box((x,y-.02,z),(ww+.42,.24,wh+.42),S,bev=.04);b.box((x,y-.13,z),(ww,.08,wh),M['glass'],bev=.01)
        for q in np.linspace(-ww/2,ww/2,4): b.box((x+q,y-.18,z),(.06,.05,wh),M['white'],bev=.01,seg=1)
        for q in np.linspace(-wh/2,wh/2,6 if wh>2 else 4): b.box((x,y-.18,z+q),(ww,.05,.05),M['white'],bev=.01,seg=1)
        b.box((x,y-.16,z-wh/2-.26),(ww+.6,.42,.14),S,bev=.03);b.pillow((x,y-.2,z+wh/2+.30),(.34,.24,.40),S,3,5)
    ys=-D_/2
    for i in range(13):
        x=-19.8+i*3.3
        if abs(x)<5: continue
        win(x,ys,2.55,1.5,3.0);win(x,ys,6.75,1.4,2.2)
    for x in(-21.6,-11.6,11.6,21.6):
        for k in range(20): b.box((x,ys-.05,.05+.46*k),(.9 if k%2 else .7,.22,.43),S,bev=.03,seg=1)
    b.box((0,ys-.9,Hh/2-.6),(11,2.0,Hh+1.2),PL,bev=.05);yc=ys-1.9
    for x in(-3.3,0,3.3): win(x,yc,6.75,1.4,2.2)
    for x in(-3.3,3.3): win(x,yc,2.55,1.5,3.0)
    b.box((0,yc-.05,2.1),(2.3,.3,4.4),S,bev=.05);b.box((0,yc-.2,1.95),(1.7,.12,3.8),M['shut'],bev=.03);b.box((0,yc-.28,1.95),(.06,.05,3.8),M['black'],bev=.01)
    for x in(-5,-1.7,1.7,5): b.lathe([(.42,0),(.42,.3),(.32,.4),(.30,4.2),(.27,8.0),(.36,8.2),(.44,8.55)],S,Matrix.Translation((x,yc-.45,0)),20)
    b.box((0,yc-.35,8.85),(11.6,1.3,.6),S,bev=.05);b.add([(-5.9,yc-.9,9.15),(5.9,yc-.9,9.15),(0,yc-.9,12.0),(-5.9,yc+3,9.15),(5.9,yc+3,9.15),(0,yc+3,12.0)],[(0,1,2),(1,4,5,2),(3,0,2,5)],S);b.pillow((0,yc-.95,10.1),(1.9,.35,1.5),PL,3,7);b.pillow((0,yc-1.1,10.1),(1.0,.3,1.1),M['brass'],2,6)
    for z in(4.75,8.75): b.box((0,ys-.02,z),(W_+.3,.5,.26),S,bev=.05)
    b.box((0,0,Hh+.12),(W_+1,D_+1,.34),S,bev=.06);sl=M['slate'];n=10
    for k in range(n): # mansarda
        t=k/n;q=1.7*t**1.4;b.box((0,0,Hh+.3+3.6*(k+.5)/n),(W_+.5-2*q,D_+.5-2*q,3.6/n*1.08),sl,bev=.03,seg=1)
    b.box((0,0,Hh+4.05),(W_-3.2,D_-3.2,.25),M['iron'],bev=.05)
    for i in range(12):
        x=-18.2+i*3.3
        if abs(x)<6: continue
        b.box((x,ys+.35,Hh+1.55),(1.25,1.5,1.8),S,bev=.04);b.box((x,ys-.43,Hh+1.5),(.8,.08,1.2),M['glass'],bev=.01);b.box((x,ys-.47,Hh+1.5),(.05,.05,1.2),M['white'],bev=.005);b.pillow((x,ys+.25,Hh+2.55),(1.6,1.7,.55),sl,3,5)
    for x in(-17,-7.5,7.5,17):
        b.box((x,1.5,Hh+4.6),(1.7,1.0,2.6),M['tile'],bev=.04);b.box((x,1.5,Hh+5.9),(1.95,1.25,.22),S,bev=.04)
        for q in(-.5,0,.5): b.cyl((x+q,1.5,Hh+5.9),(x+q,1.5,Hh+6.45),.15,M['tile'],.12,seg=12)
    for k in range(5): b.box((0,yc-1.2-.38*k,.36-.15*k),(5.4+.5*k,.44,.16+.02),S,bev=.03)
    # bandera
    b.cyl((0,0,Hh+4),(0,0,Hh+9),.06,M['white'])
    for k,cn in enumerate(('fa','fw','fr')):
        vs=[];nx=8
        for i in range(nx+1):
            for z in(0,1): u=(k+i/nx)*.85;vs.append((u,.18*math.sin(u*3.1)*u*.5,Hh+7.2+1.7*z+.08*math.sin(u*2)))
        b.add(vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(nx)],M[cn],True)
    return b.finish('palacio')
def topiary(M,kind,s=0):
    b=B();r=np.random.RandomState(s)
    if kind=='cone': b.lathe([(.85,.35),(.62,1.1),(.38,1.9),(.10,2.7),(0,2.75)],M['core'],None,16);f=lambda t:(.92*(1-t)+.05,.3+2.5*t)
    else: b.pillow((0,0,1.0),(1.55,1.55,1.5),M['core'],2,8);f=lambda t:(.86*math.sin(pi*(.04+.92*t)),1.0-.80*math.cos(pi*t))
    n=5200;vs=[];fs=[]
    for i in range(n):
        t=r.rand()**(1.3 if kind=='cone' else 1);q,z=f(t);a=r.rand()*6.28;c=V((math.cos(a)*q,math.sin(a)*q,z));u=V((math.cos(a),math.sin(a),.3))+V(r.normal(size=3)*.45);u.normalize();t1=u.cross(V(r.normal(size=3))).normalized();t2=u.cross(t1);k=.045+.03*r.rand();j=len(vs);vs+=[tuple(c-t1*k),tuple(c+t2*k*.5+u*k*.4),tuple(c+t1*k),tuple(c-t2*k*.5+u*k*.4)];fs.append((j,j+1,j+2,j+3))
    b.add(vs,fs,M['leafd']);b.box((0,0,.17),(.9,.9,.42),M['crate'],bev=.03)
    for s_ in(-1,1): b.box((s_*.4,0,.17),(.06,.94,.5),M['woodd'],bev=.01)
    return b.finish('topiario')
def cage(M,door=False):
    """jaula 1.0x.75x.7 con frente en -x. La puerta es aparte"""
    b=B();c=M['tablon'];d=M['wood']
    if door:
        for z in(.06,.60): b.box((0,0,z),(.035,.70,.05),c,bev=.008)
        for y in np.linspace(-.32,.32,8): b.cyl((0,y,.06),(0,y,.60),.011,M['iron'],seg=6)
        for y in(-.335,.335): b.box((0,y,.33),(.035,.05,.56),c,bev=.008)
        b.box((-.03,.0,.60),(.04,.12,.05),M['strack'],bev=.01);return b.finish('puerta')
    for i in range(5): b.box((0,-.30+.15*i,.02),(1.0,.14,.035),c,bev=.006,seg=1);b.box((0,-.30+.15*i,.70),(1.02,.142,.035),c,bev=.006,seg=1)
    for x in(-.48,.48):
        for y in(-.355,.355): b.box((x,y,.35),(.05,.05,.72),d,bev=.008)
    for y in(-.36,.36):
        for x in np.linspace(-.40,.40,9): b.cyl((x,y,.03),(x,y,.69),.008,M['iron'],seg=6)
    for i in range(4): b.box((.49,0,.10+.17*i),(.03,.70,.14),c,bev=.006,seg=1)
    r=random.Random(3)
    for i in range(90): x,y=r.uniform(-.45,.45),r.uniform(-.33,.33);a=r.random()*6.28;b.tube([(x,y,.045),(x+.10*math.cos(a),y+.10*math.sin(a),.05+.04*r.random())],.005,M['hay'],3)
    return b.finish('jaula')
def carriage(M):
    """frente en -x. Devuelve raiz, ruedas y puerta (lado -y)"""
    b=B();L_=M['laca'];G=M['brass'];x0,x1,z0,z1=-1.05,1.05,1.02,2.75;yy=.80
    # suelo, techo, paneles con ventana
    b.pillow((0,0,.98),(2.15,1.62,.46),L_,3.4,9);b.pillow((0,0,2.86),(2.35,1.85,.34),M['black'],3.4,9);b.box((0,0,2.72),(2.26,1.76,.08),G,bev=.02)
    def panel(ax,c,hx_,skip=False):
        for a,z,wa,wz in((0,1.42,2*hx_,.66),(0,2.60,2*hx_,.24),(-hx_+.09,2.1,.18,.82),(hx_-.09,2.1,.18,.82)):
            if ax=='x': b.box((a,c,z),(wa,.08,wz),L_,bev=.02)
            else: b.box((c,a,z),(.08,wa,wz),L_,bev=.02)
        g_=.016
        P=[(-hx_+.18,1.75),(hx_-.18,1.75),(hx_-.18,2.48),(-hx_+.18,2.48)];sg=.05*(1 if c>0 else -1);b.tube([((a,c+sg,z) if ax=='x' else(c+sg,a,z)) for a,z in P],g_,G,6,True);P=[(-hx_+.08,1.16),(hx_-.08,1.16),(hx_-.08,1.68),(-hx_+.08,1.68)];b.tube([((a,c+sg,z) if ax=='x' else(c+sg,a,z)) for a,z in P],g_*.8,G,6,True)
    T=b.M
    for s in(-1,1):
        b.M=T@Matrix.Translation((-.72,0,0));panel('x',s*yy,.33);b.M=T@Matrix.Translation((.72,0,0));panel('x',s*yy,.33);b.M=T
    b.M=T@Matrix.Translation((0,0,0));panel('x',yy,.40);b.M=T
    for s in(-1,1): panel('y',s*1.05,.80)
    b.box((0,0,1.32),(2.0,1.5,.08),M['tela'],bev=.02);b.box((.82,0,1.62),(.42,1.45,.5),M['tela'],bev=.08);b.box((1.0,0,2.1),(.12,1.45,.8),M['tela'],bev=.05);b.box((-.82,0,1.55),(.36,1.45,.36),M['tela'],bev=.06)
    for sy in(-1,1): # cortinas y farol
        for x in(-.95,-.52,.52,.95): b.pillow((x,sy*.74,2.12),(.13,.05,.74),M['cort'],3,5,noise=.05)
        b.box((-1.0,sy*.97,2.2),(.20,.18,.30),G,bev=.03);b.box((-1.0,sy*.97,2.2),(.15,.20,.22),M['lamp'],bev=.02);b.lathe([(.12,0),(.05,.10),(.0,.16)],G,Matrix.Translation((-1.0,sy*.97,2.35)),10)
    for x in(-1.05,1.05):
        for y in(-.8,.8): b.lathe([(.05,0),(.07,.05),(.03,.10),(.06,.17),(.0,.28)],G,Matrix.Translation((x,y,2.95)),12)
    # corona y laurel de la puerta trasera
    b.lathe([(.18,0),(.20,.04),(.17,.10),(.05,.24),(.07,.28),(0,.34)],G,Matrix.Translation((0,0,3.02)),18)
    # chasis, pescante, ballestas
    b.box((-.2,0,.62),(4.1,.16,.14),M['oroj'],bev=.03);b.pillow((-1.85,0,1.55),(.75,1.35,.20),M['tela'],3,6);b.box((-1.85,0,1.36),(.80,1.4,.22),L_,bev=.05);b.box((-2.15,0,1.0),(.10,1.3,.75),L_,(0,-.25,0),bev=.03);b.box((-2.35,0,.72),(.55,1.2,.07),M['woodd'],(0,.3,0),bev=.02)
    for s in(-1,1): b.tube([(-1.75,s*.58,.62),(-1.95,s*.58,.95),(-1.55,s*.58,1.25),(-1.05,s*.60,1.02)],.04,G,8);b.tube([(1.6,s*.58,.66),(1.9,s*.58,1.0),(1.5,s*.58,1.3),(1.05,s*.60,1.02)],.045,G,8);b.box((-1.85,s*.62,1.0),(.08,.08,.8),M['oroj'],bev=.02)
    b.cyl((-1.75,-.98,.48),(-1.75,.98,.48),.055,M['strack']);b.cyl((1.55,-.98,.66),(1.55,.98,.66),.06,M['strack']);b.cyl((-2.1,0,.62),(-5.3,0,.86),.045,M['oroj'],.035);b.cyl((-2.5,-.75,.64),(-2.5,.75,.64),.035,M['oroj'])
    b.box((1.95,0,1.05),(.6,1.2,.06),M['woodd'],bev=.02);b.pillow((1.98,0,1.32),(.55,1.05,.48),M['cuero2'],4,6);[b.box((1.98,s*.28,1.32),(.58,.06,.51),G,bev=.01) for s in(-1,1)]
    root=b.finish('carruaje');wh=[]
    for x,r in((-1.75,.48),(1.55,.66)):
        q=B();T=rot(pi/2);q.lathe([(r-.075,-.045),(r,-.05),(r+.012,0),(r,.05),(r-.075,.045),(r-.075,-.045)],M['oroj'],T,40);q.lathe([(r+.004,-.05),(r+.022,0),(r+.004,.05)],M['strack'],T,40)
        for k in range(12): a=2*pi*k/12;q.cyl((math.cos(a)*.08,0,math.sin(a)*.08),(math.cos(a)*(r-.05),0,math.sin(a)*(r-.05)),.030,M['oroj'],.022,seg=8)
        q.cyl((0,-.10,0),(0,.10,0),.10,G,bev=.02,seg=20);m0=q.finish('rueda')
        for s in(-1,1): o=m0 if s<0 else inst(m0,(0,0,0));o.parent=root;o.location=(x,s*.95,r);wh.append((o,r))
    q=B();b=q;hx_=.37 # puerta con bisagra en x=+.40
    for a,z,wa,wz in((0,1.42,2*hx_,.66),(0,2.60,2*hx_,.24),(-hx_+.07,2.1,.14,.82),(hx_-.07,2.1,.14,.82)): q.box((a-.40,0,z),(wa,.07,wz),L_,bev=.02)
    for P_ in([(-.26,1.75),(.26,1.75),(.26,2.48),(-.26,2.48)],[(-.30,1.16),(.30,1.16),(.30,1.68),(-.30,1.68)]): q.tube([(a-.40,-.045,z) for a,z in P_],.014,G,6,True)
    for i in range(16): a=pi*.62+i*(pi*1.76)/15;q.pillow((-.40+math.cos(a)*.19,-.05,1.42+math.sin(a)*.19),(.075,.02,.035),G,2,3,r=(0,-a-.9,0))
    q.box((-.72,-.07,1.85),(.10,.05,.03),G,bev=.01);D_=q.finish('portezuela');D_.parent=root;D_.location=(.40,-.80,0)
    n=w.text('N',G,.24,'letraN',.006);n.parent=D_;n.location=(-.40,-.05,1.42);n.rotation_euler=(pi/2,0,0);return root,wh,D_
def cabin(M):
    """interior: asiento mirando a camara (-y)"""
    b=B();T=M['tela'];G=M['brass'];b.box((0,.95,1.0),(2.6,.12,2.6),M['laca'],bev=.02)
    for i in range(9):
        for j in range(5): b.pillow((-1.12+.28*i+(.14 if j%2 else 0)-.07,.80,.78+.27*j),(.31,.20,.30),T,2.2,6)
    for i in range(8):
        for j in range(4): b.pillow((-.98+.28*i+(.14 if j%2 else 0)-.07,.715,.915+.27*j),(.035,.03,.035),G,2,2)
    b.pillow((0,.42,.44),(2.5,.95,.34),T,4,12,noise=.015);b.box((0,.0,.18),(2.5,.10,.5),M['laca'],bev=.03);b.tube([(-1.2,-.055,.36),(1.2,-.055,.36)],.016,G,6);b.box((0,.3,-.10),(2.6,2.2,.08),M['oroj'],bev=.01);b.box((0,.3,2.30),(2.6,2.2,.12),M['tela'],bev=.02)
    for s in(-1,1):
        x=s*1.28
        for y,z,wy,wz in((.35,.45,1.3,1.0),(.35,2.05,1.3,.5),(-.18,1.35,.24,.95),(.88,1.35,.24,.95)): b.box((x,y,z),(.08,wy,wz),M['laca'],bev=.02)
        b.tube([(x-s*.05,-.05,.96),(x-s*.05,.75,.96),(x-s*.05,.75,1.79),(x-s*.05,-.05,1.79)],.016,G,6,True)
        for y,k in((-.02,1),(.72,-1)):
            for q in range(3): b.pillow((x-s*(.09+.02*(q%2)),y+k*.06*q,1.42),(.07,.085,.92),M['cort'],3,6,noise=.06)
        b.tube([(x-s*.09,-.15,1.86),(x-s*.09,.85,1.86)],.02,G,8)
    b.tube([(-1.1,.66,2.12),(-.5,.64,2.02),(0,.64,2.10),(.5,.64,2.02),(1.1,.66,2.12)],.03,G,8);return b.finish('cabina')
def table(M):
    b=B();b.box((0,0,.78),(3.4,1.15,.05),M['mantel'],bev=.02);nx=60
    for s in(-1,1): # faldon con pliegues
        vs=[]
        for i in range(nx+1):
            x=-1.72+3.44*i/nx;vs+=[(x,s*.585,.79),(x,s*(.60+.035*math.sin(i*1.05)),.12+.02*math.sin(i*.7))]
        b.add(vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(nx)],M['mantel'],True);vs=[]
        for i in range(21): y=-.585+1.17*i/20;vs+=[(s*1.72,y,.79),(s*(1.74+.03*math.sin(i*1.1)),y,.12)]
        b.add(vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(20)],M['mantel'],True)
    z=.81
    for x,y in((-1.3,-.3),(-.5,-.32),(.4,-.3),(1.2,-.3),(-.9,.32),(.2,.33),(1.0,.3)):
        b.lathe([(0,.012),(.10,.012),(.155,.03),(.16,.026),(.105,.002),(0,0)],M['white'],Matrix.Translation((x,y,z)),26);b.tube([(x+.12*math.cos(t),y+.12*math.sin(t),z+.020) for t in np.linspace(0,2*pi,21)[:-1]],.004,M['brass'],4,True);b.pillow((x,y,z+.045),(.17,.09,.07),M['loaf'],2.4,5,r=(0,0,x*3))
        b.lathe([(.035,0),(.006,.008),(.006,.09),(.030,.12),(.036,.20),(.033,.20),(.026,.13),(0,.11)],M['cristal'],Matrix.Translation((x+.22,y+.06,z)),14)
    for x,y in((-.1,.02),(.75,.06)): b.lathe([(0,0),(.052,0),(.054,.20),(.022,.29),(.020,.38),(.026,.385),(.026,.41),(0,.41)],M['botella'],Matrix.Translation((x,y,z)),18);b.box((x,y-.053,z+.11),(.07,.006,.09),M['paper'],bev=.001)
    b.lathe([(0,.0),(.15,0),(.05,.03),(.04,.12),(.22,.18),(.24,.22),(.0,.20)],M['brass'],Matrix.Translation((-.95,0,z)),24)
    for i in range(16): a=i*2.4;q=.05+.035*i**.5*1.2;b.pillow((-.95+math.cos(a)*q,math.sin(a)*q,z+.27+.05*(1-q*4)),(.095,.095,.09),M['red'] if i%3 else M['uva'],2,4)
    b.lathe([(0,.0),(.10,0),(.03,.03),(.025,.30),(.05,.33),(.0,.34)],M['brass'],Matrix.Translation((.35,.0,z)),16)
    for q in(-1,0,1): b.tube([(.35,0,z+.26),(.35+q*.11,0,z+.28),(.35+q*.13,0,z+.40)],.013,M['brass'],7);b.cyl((.35+q*.13,0,z+.40),(.35+q*.13,0,z+.56),.016,M['white'],seg=10)
    for x in(-1.2,-.35,.5,1.3): # sillas detras
        y=.98;b.box((x,y,.47),(.48,.46,.07),M['tela'],bev=.03);b.box((x,y+.24,.98),(.46,.05,.55),M['tela'],bev=.04);b.tube([(x-.24,y+.25,.0),(x-.24,y+.26,1.25),(x,y+.27,1.36),(x+.24,y+.26,1.25),(x+.24,y+.25,0)],.025,M['oroj'],8);[b.cyl((x+q*.21,y-.2,0),(x+q*.21,y-.2,.45),.022,M['oroj'],seg=8) for q in(-1,1)]
    return b.finish('mesa')
def pen(M):
    b=B()
    for i in range(15):
        a=pi*.08+pi*.84*i/14*1.0;x,y=5.2*math.cos(a),3.6*math.sin(a);b.cyl((x,y,-.2),(x,y,1.0),.06,M['woodd'],bev=.015)
        if i<14:
            a2=a+pi*.84/14;x2,y2=5.2*math.cos(a2),3.6*math.sin(a2)
            for z in(.35,.75): b.cyl((x,y,z),(x2,y2,z+random.uniform(-.04,.04)),.035,M['wood'],seg=8)
    b.box((0,.35,.17),(1.9,.55,.06),M['wood'],bev=.02)
    for s in(-1,1): b.box((0,.35+s*.27,.30),(1.9,.06,.30),M['wood'],bev=.015);b.box((s*.95,.35,.28),(.06,.60,.36),M['wood'],bev=.015);b.box((s*.7,.35,.06),(.10,.66,.12),M['woodd'],bev=.01)
    for x in np.linspace(-.6,.7,5): b.tube([(x,.30,.205),(x+.08,.42,.21)],.004,M['hay'],3)
    # telaraña del comedero
    for r_ in(.05,.09,.13,.17): b.tube([(-.92+r_*math.cos(t),.08,.44-r_*math.sin(t)) for t in np.linspace(0,pi/2,7)],.0022,M['white'],3)
    for t in np.linspace(0,pi/2,4): b.tube([(-.92,.08,.44),(-.92+.2*math.cos(t),.08,.44-.2*math.sin(t))],.0022,M['white'],3)
    o=b.finish('corral');n=w.text('FOOD',M['paper'],.20,'comida',.002);n.parent=o;n.location=(0,.045,.30);n.rotation_euler=(pi/2,0,0);return o
def arrow(M,pts,wd,name):
    """flecha de mapa de guerra pegada al suelo; se dibuja con el material (corte por UV en x local)"""
    Pn=np.array(pts,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(Pn,axis=0).T))];n=70;u=np.linspace(0,d[-1],n);x=np.interp(u,d,Pn[:,0]);y=np.interp(u,d,Pn[:,1])
    for _ in range(70): x[1:-1]=(x[:-2]+x[2:]+2*x[1:-1])/4;y[1:-1]=(y[:-2]+y[2:]+2*y[1:-1])/4
    tx,ty=np.gradient(x),np.gradient(y);l=np.hypot(tx,ty);nx_,ny_=-ty/l,tx/l;return x,y,nx_,ny_,wd
def grass_field(M):
    g=[world2.tuft(M,13,1,1),world2.tuft(M,17,.8,2),world2.tuft(M,9,1.3,3)];rn=np.random.RandomState(5)
    def field(n,x0,x1,y0,y1,s0,s1):
        x=rn.uniform(x0,x1,n);y=rn.uniform(y0,y1,n);k=np.ones(n,bool);k&=~((roadm(x,y)>.2)&(rn.rand(n)<.97));k&=np.hypot((x-19)/1.2,(y-4)/1.6)>4.6+1.4*rn.rand(n);k&=~((np.abs(x-22)<3.4)&(y>16)&(y<48));k&=~((np.abs(x-22)<31)&(y>42)&(y<72));k&=np.hypot(x-60,y+40)>4.5+3*rn.rand(n);k&=~((np.abs(x+7)<2.0)&(np.abs(y-8)<1.1));k&=fbm(x*.25,y*.25,3,21)+rn.rand(n)*.45>.50
        x,y=x[k],y[k];return np.stack([x,y,H(x,y),rn.uniform(s0,s1,len(x)),rn.rand(len(x))*6.28],1)
    near=field(19000,-52,42,-15,26,.38,.68);mid=np.vstack([field(9000,-80,72,26,60,.6,1.0),field(6000,-75,90,-48,-15,.5,.95),field(3500,42,80,-52,20,.45,.8),field(3000,-95,-52,-25,30,.5,.8)]);far=field(9000,-160,150,60,150,.8,1.4)
    for i in range(3): scatter('hierba%d'%i,g[i],near[i::3].tolist())
    g2=world2.tuft(M,15,1,9);scatter('hierbaL',g2,np.vstack([mid,far]).tolist())
    cx=rn.uniform(-50,40,120);cy=rn.uniform(-14,34,120)
    for v in range(8):
        kd='p' if v<3 else 'd';f0=world2.flower(M,kd,v+1);pt=[]
        for i in range(v,120,8):
            for _ in range(rn.randint(4,9) if kd=='p' else rn.randint(8,18)):
                x,y=cx[i]+rn.normal()*1.1,cy[i]+rn.normal()*1.1
                if roadm(x,y)>.1 or math.hypot((x-19)/1.2,(y-4)/1.6)<5.4 or(abs(x+7)<2.2 and abs(y-8)<1.3): continue
                pt.append((x,y,hz(x,y)-.02,rn.uniform(.6,.95),rn.rand()*6.28))
        scatter('flores%d'%v,f0,pt)
COLS=['#9a6238','#e2d8c8','#77716c','#c98f4e','#41363a','#c2ab90','#8a5a34','#f0e9dc']
NR=720
def build():
    random.seed(3);W={};M=world2.materials();M['terrain']=world2.terrain_mat() if hasattr(world2,'terrain_mat') else w.terrain_mat();W['M']=M;C=bpy.context.scene.collection
    M['laca']=mat('laca','#1f4a3a','#143327',rough=.22,coat=.8,bump=.05,cav=.5);M['tela']=mat('tela','#8e2430','#64161f',rough=.8,pat='cloth',bump=.35);M['cort']=mat('cort','#c79a3e','#96701f',rough=.85,pat='cloth',bump=.5);M['oroj']=mat('oroj','#8e2a22','#5e1814',rough=.4,coat=.4,wear=.4,bump=.15);M['cuero2']=mat('cuero2','#6d4226','#452813',rough=.55,bump=.4,wear=.5,wearc='#b08860')
    M['tablon']=mat('tablon','#c79a62','#a5763f',rough=.8,pat='wood',bump=.6,edge=.2,rnd=.22)
    M['mantel']=mat('mantel','#f3efe6','#dcd5c6',rough=.9,pat='cloth',bump=.2,cav=.4);M['botella']=mat('botella','#1f3a22','#12240f',rough=.1,coat=.6,cav=0,bump=0);M['uva']=mat('uva','#5a2a5e','#3a183e',rough=.35,cav=.3);M['cristal']=mat('cristal','#f0e2b0','#e6cf8a',rough=.08,cav=0,bump=0,coat=.6);M['fa']=mat('fa','#2d4fa0','#223c7c',rough=.8,bump=.1);M['fw']=mat('fw','#f5f1e8','#e0dacb',rough=.8,bump=.1);M['fr']=mat('fr','#c92f2a','#96201d',rough=.8,bump=.1);M['mapaR']=mats_glow('mapaR','#e0261c',1.0)
    terrain(M);pa=palace(M);pa.location=(22,62,.5)
    # setos y topiarios del paseo
    tc=topiary(M,'cone',1);tb=topiary(M,'ball',2);tc.location=tb.location=(0,-400,0)
    for i in range(9):
        for s in(-1,1): inst(tc if i%2 else tb,P(22+s*4.6,17+i*3.5),i)
    for x in np.arange(-6,51,3.8):
        if abs(x-22)>8: inst(tb if int(x)%2 else tc,P(x,50.5),x)
    T=[world2.blob_tree(M,None,6.5,2.5),world2.blob_tree(M,None,5.2,2.1,k='leafd'),world2.blob_tree(M,None,13,2.6,True,'leafd'),world2.blob_tree(M,None,8.5,3.2)]
    for t in T:t.location=(0,-400,0)
    for x,y,k,s in((-14,30,3,1.1),(-24,24,0,1.2),(-36,28,3,1),(-46,20,1,1.2),(4,36,0,1.2),(42,30,3,1.1),(50,18,0,1.3),(46,4,1,1.2),(56,-8,3,1.2),(43,-16,0,1.2),(30,-24,1,1.3),(-20,-24,3,1),(-40,-20,0,1.2),(-60,14,3,1.2),(-62,-14,0,1.3),(10,-28,3,1.),(76,-34,0,1.2),(70,-52,3,1.1),(48,-50,1,1.3)): inst(T[k],P(x,y),random.random()*6,s)
    for i in range(16): inst(T[2],P(-90+i*8.5 if i<13 else 60+i,16+3.0*math.sin(i)) if False else P(-150+i*7.2,8+1.2*math.sin(i*2)),random.random()*6,random.uniform(.8,1.1))
    for i in range(300):
        x=random.uniform(-230,230);y=random.uniform(84,300) if i%3 else random.uniform(-160,-55)
        if abs(x-22)<14 and y<100: continue
        inst(T[random.randrange(4)],P(x,y),random.random()*6,random.uniform(.9,1.6))
    for i in range(46):
        a=i/46*2*pi;x,y=100*math.cos(a)+random.uniform(-8,8),72*math.sin(a)+random.uniform(-5,5)
        if y>38 and -25<x<70 or(x<-60 and abs(y)<14): continue
        inst(T[(i*7)%4],P(x,y),random.random()*6,random.uniform(.9,1.4))
    # valla y camino
    b=B()
    for i in range(34):
        x=-22-i*3.4;y=3.6
        z=hz(x,y);b.box((x,y,z+.45),(.13,.13,1.2),M['white'],bev=.02);[b.box((x-1.7,y-.05,(hz(x-1.7,y))+q),(3.45,.05,.13),M['white'],bev=.01) for q in(.45,.85)]
    b.finish('valla')
    # jaulas
    jc=cage(M);jd=cage(M,True);jc.location=jd.location=(0,-420,0);W['cages']=[];r=random.Random(5)
    for row in range(13):
        for h in range(5 if 2<row<10 else 4 if row in(1,2,10,11) else 2):
            for d_ in range(2):
                x=16.5+d_*1.25+r.uniform(-.05,.05);y=-6.0+row*.92*1.02+r.uniform(-.03,.03);z=hz(16.5,y)+.02+h*.735;a=r.uniform(-.05,.05);o=inst(jc,(x,y,z),a);q=None
                if d_==0: q=inst(jd,(x-.50,y,z),a);
                W['cages'].append((o,q,(x,y,z),a,h,row,d_))
    c0,wh,dr=carriage(M);W['car'],W['wheels'],W['door']=c0,wh,dr;W['horseG']=[bichos.horse(k/8,True,'cabG') for k in range(8)];W['horseS']=bichos.horse(0,False,'cabS')
    for o in W['horseG']+[W['horseS']]: o.location=(0,-430,0)
    W['horses']=[inst(W['horseS'],(0,0,0),name='cab') for _ in range(2)];W['horses'][0].color=(.30,.12,.05,1);W['horses'][1].color=(.62,.56,.49,1)
    cb=cabin(M);cb.location=(0,-300,0);W['cabin']=cb;W['table']=table(M);W['table'].location=P(-7,8);pn=pen(M);pn.location=P(60,-40);W['pen']=pn
    # carretilla y paja junto al corral, sombrero 3D
    b=B()
    for x,y,s in((64.5,-37,.8),(56.0,-36.3,.65)):
        z=hz(x,y);b.pillow((x,y,z+.45*s),(1.5*s,1.0*s,.9*s),M['hay'],5,8,noise=.02);[b.tube([(x+q*s,y+.51*s*math.cos(t),z+.45*s+.46*s*math.sin(t)) for t in np.linspace(0,2*pi,17)[:-1]],.02,M['rope'],5,True) for q in(-.4,.4)]
    b.finish('pacas');h=w.house(M,8,6,3.6,'tile','plaster',True);h.location=P(63,-27);h.rotation_euler[2]=.12
    b=B();b.pillow((0,0,.030),(.17,.42,.035),M['black'],2.4,8)
    pr=[(-.25,.02),(-.24,.07),(-.13,.13),(-.07,.20),(0,.225),(.07,.20),(.13,.13),(.24,.07),(.25,.02)];n=len(pr);fe=mat('fieltro','#20202a','#121218',rough=.9,pat='cloth',bump=.3)
    for s in(-1,1): vs=[(y,s*(.075*(1-abs(y)/.27)+.012),z) for y,z in pr];vs=[(s_[1],s_[0],s_[2]) for s_ in vs];b.add(vs+[(v[0]*.7,v[1]*.97,v[2]*.96) for v in vs],[(i,i+1,n+i+1,n+i) for i in range(n-1)]+[tuple(range(n))],fe,True)
    b.tube([(.05*(1-abs(y)/.27)+.03,y,z) for y,z in pr],.009,M['brass'],6);[b.lathe([(0,h_),(r_*.9,h_),(r_,h_-.004),(r_,0)],M[k_],Matrix.Translation((.074,.085,.105))@rot(0,pi/2),20) for r_,h_,k_ in((.034,.006,'fr'),(.024,.009,'fw'),(.014,.012,'fa'))];b.box((.076,.085,.062),(.006,.018,.05),M['brass'],bev=.002);W['hat']=b.finish('bicornio');W['hat'].location=(0,-430,0)
    b=B();b.cyl((0,0,0),(0,0,2.0),.022,M['woodd'],seg=10);vs=[];nx=14
    for i in range(nx+1):
        for z in(0,1): u=i/nx;vs.append((-.95*u,.09*math.sin(u*7)*u,1.25+.65*z))
    b.add(vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(nx)],M['fw'],True);za=mat('zanahoria','#ee7f1c','#c85c10',rough=.6,cav=.3,bump=.3)
    for s in(-1,1): b.pillow((-.47,s*.055+.02,1.53),(.42,.02,.17),za,2.2,5,lambda p:V((p.x,p.y,p.z*(1-.55*ss(-.2,.2,-p.x)))));b.pillow((-.20,s*.045+.01,1.60),(.16,.02,.08),M['leaf'],2,4,r=(0,.5,0));b.pillow((-.20,s*.045+.01,1.52),(.17,.02,.07),M['leaf'],2,4)
    W['flag']=b.finish('bandera');W['flag'].location=(0,-430,0)
    # zanahoria premio del conejo
    grass_field(M)
    # conejos
    Q=bichos.rabbit;W['rm']=dict(run=[Q('run',k/8,False).data for k in range(8)],runb=[Q('run',k/8,True).data for k in range(8)],sit=Q('sit').data,up=Q('up').data,stand=Q('stand',0,False).data,standb=Q('stand',0,True).data,fat=Q('sit',0,False,1.45).data,fatu=Q('up',0,False,1.45).data,upb=Q('up',0,True).data,sitb=Q('sit',0,True).data)
    for o in list(bpy.data.objects):
        if o.name.startswith('conejo'): bpy.data.objects.remove(o)
    W['rab']=[]
    for i in range(NR):
        o=bpy.data.objects.new('r%d'%i,W['rm']['sit']);C.objects.link(o);o.color=mats.hexc(COLS[(i*5+i//7)%8]);W['rab'].append(o)
    # flechas del plano de batalla
    W['arr']=[]
    for s in(-1,1): W['arr'].append(arrow(M,[(9,s*1.0),(4,s*3.6),(-2,s*6.0),(-7,s*5.6),(-10.2,s*2.6),(-9.6,s*.9)],.42,'fl'))
    m=M['mapaR'];W['arro']=[]
    for x,y,nx_,ny_,wd in W['arr']:
        n=len(x);me=bpy.data.meshes.new('flecha');vs=[];fs=[]
        for i in range(n): vs+=[(x[i]+nx_[i]*wd,y[i]+ny_[i]*wd,1.0),(x[i]-nx_[i]*wd,y[i]-ny_[i]*wd,1.0)]
        vs+=[(0,0,1)]*3;fs=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)]+[(2*n,2*n+1,2*n+2)];me.from_pydata(vs,[],fs);me.materials.append(m);o=bpy.data.objects.new('flecha',me);C.objects.link(o);o.hide_render=True;o.visible_shadow=False;W['arro'].append(o)
    return W
import mats
def mats_glow(n,c,k): return mats.glow(n,c,k)
