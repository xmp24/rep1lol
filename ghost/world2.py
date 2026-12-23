"""Objetos v2: sustituye y amplia los de world.py"""
import world as w, kit
from world import *
import mats2
from mats2 import mat,leafy,glow
R=random
def materials():
    m={}
    m['rubber']=mat('rubber','#75783a','#5c602d',rough=.50,scale=1.4,bump=.45,pat='rubber',cav=.9,edge=.3,coat=.18,dirt=.55);m['seam']=mat('seam','#53562a','#414420',rough=.7,bump=.3,pat='cloth')
    m['rtrack']=mat('rtrack','#454440','#33322f',rough=.62,bump=.35,pat='rubber',coat=.1,edge=.3,dirt=.45,rnd=.12);m['steel']=mat('steel','#5f6434','#4a4e27',rough=.62,scale=2.2,bump=.35,cav=.95,edge=.2,dirt=.8,wear=.75,rnd=.05)
    m['strack']=mat('strack','#57504a','#6b4a30',rough=.55,metal=.55,scale=5,bump=.5,edge=.3,wear=.8,wearc='#a8a39a',dirt=.35,rnd=.12);m['white']=mat('white','#efe9d8','#cfc7b0',rough=.7,bump=.2,cav=.3,fine=1.4);m['black']=mat('black','#1b1b20','#0f0f13',rough=.45,cav=0)
    m['red']=mat('red','#c92f1f','#8f1f12',rough=.42,coat=.4,wear=.4);m['brass']=mat('brass','#c9973c','#8f6420',rough=.32,metal=.95,scale=6);m['wood']=mat('wood','#a57848','#7d5530',rough=.78,pat='wood',bump=.7,edge=.2,rnd=.22,dirt=.18)
    m['woodd']=mat('woodd','#6d4c30','#4d3420',rough=.82,pat='wood',bump=.8,edge=.15,rnd=.2);m['crate']=mat('crate','#7a7440','#5c572e',rough=.8,pat='wood',bump=.6,edge=.2,rnd=.18,wear=.35,wearc='#a58a5a');m['stone']=mat('stone','#b9a888','#93836a',rough=.93,pat='stone',ps=1.35,bump=1.0,dirt=1.1)
    m['wall']=mat('wall','#989287','#6f6b62',rough=.93,bump=.9,scale=4,rnd=.30,cav=.9);m['plaster']=mat('plaster','#dccfb0','#b9a682',rough=.93,bump=.6,scale=2.5,dirt=1.4);m['quoin']=mat('quoin','#d2c4a4','#ab9a78',rough=.9,bump=.6,scale=6,rnd=.12,dirt=.8)
    m['tile']=mat('tile','#a5532f','#71331f',rough=.86,scale=9,bump=.7,edge=.2,rnd=.36,cav=.6);m['slate']=mat('slate','#566073','#3a4355',rough=.7,scale=9,bump=.6,edge=.2,rnd=.25);m['shut']=mat('shut','#3a7d8c','#28606d',rough=.75,pat='wood',bump=.5,rnd=.08,wear=.45,wearc='#b9ad92')
    m['glass']=mat('glass','#1d2a3c','#121b29',rough=.06,cav=0,bump=.03,scale=1);m['bark']=mat('bark','#6f5a45','#43352a',rough=.95,pat='wood',bump=1.2,stretch=(3,3,.3));m['leaf']=leafy('leaf','#3f5c18','#7f9c36','#a9ab46',7);m['leafd']=leafy('leafd','#27441a','#4f7434','#7c8a3a',11)
    m['core']=mat('core','#22330f','#1a270c',rough=1,cav=0,bump=0);m['grass']=leafy('grass','#2f4212','#93a548','#c3ae62',.62,.32);m['hay']=mat('hay','#d2a850','#9c7630',rough=.95,scale=9,bump=1.,stretch=(1,1,5),fine=2)
    m['bag']=mat('bag','#b9a67e','#8e7d59',rough=.95,pat='cloth',bump=.55,cav=.9,rnd=.18,dirt=0,scale=2);m['grey']=mat('grey','#6f7164','#50544a',rough=.6,scale=1.6,bump=.35,edge=.3,wear=.7,dirt=.5);m['tyre']=mat('tyre','#2c2b2d','#1f1e20',rough=.82,bump=.5,scale=6,dirt=.5)
    m['canvas']=mat('canvas','#8c7f56','#6d6240',rough=.95,pat='cloth',bump=.6,rnd=.05);m['tarp']=mat('tarp','#666a34','#4e5228',rough=.9,pat='cloth',bump=.6);m['paper']=mat('paper','#eee4c9','#d6c79f',rough=.85,cav=.3,bump=.12,scale=5);m['manila']=mat('manila','#cfa96a','#ac8347',rough=.85,cav=.5,bump=.2,scale=5,fine=1.5)
    m['lamp']=glow('lamp','#ffb648',9);m['head']=glow('head','#ffe2a0',7);m['cone']=mat('cone','#8d7a52','#6b5a3a',rough=.7,bump=.4,edge=.2,scale=9);m['bmetal']=mat('bmetal','#c98f22','#9a6a12',rough=.55,scale=2.4,bump=.4,edge=.2,wear=1.,wearc='#77736a',dirt=.6)
    m['iron']=mat('iron','#7b7770','#5a4a3c',rough=.38,metal=.85,scale=3,bump=.35,wear=.5,dirt=.3,stretch=(1,6,1));m['bike']=mat('bike','#8d2229','#5d1218',rough=.35,coat=.5,cav=.4,wear=.6);m['bike2']=mat('bike2','#24587c','#173b55',rough=.35,coat=.5,cav=.4,wear=.6);m['chrome']=mat('chrome','#c4c8ce','#8f949c',rough=.24,metal=1,cav=.4,scale=6)
    m['petal']=leafy('petal','#a81812','#e4392a','#f0603a',.62,.15,.45);m['pwhite']=leafy('pwhite','#d8d4c0','#f7f4e6','#fff6d0',.5,.08,.4);m['soot']=mat('soot','#2a2a2c','#1a1a1c',rough=.9,bump=.5);m['rope']=mat('rope','#b09a6c','#85714a',rough=.95,bump=.9,scale=20);m['felt']=mat('felt','#4d6b46','#3a5235',rough=1,pat='cloth',ps=2,bump=.4);m['loaf']=mat('loaf','#c98a45','#8f5522',rough=.8,bump=.7,scale=7);m['mapa']=mat('mapa','#e2d6b0','#b8c49a',rough=.9,bump=.1,scale=2.2,fine=.5);m['foto']=mat('foto','#8a8a84','#3c3c3a',rough=.4,scale=14,bump=0,cav=0);m['mudb']=mat('mudb','#6a4a30','#47301e',rough=.95,bump=1,scale=6);m['pred']=mat('pred','#c8301f','#a42214',rough=.3,coat=.6,bump=.05,cav=0);m['rust']=mat('rust','#7d4a2c','#4b2c1d',rough=.85,scale=4,bump=.7,wear=.5);m['huella']=mat('huella','#4c321f','#2f1e13',rough=.62,scale=7,bump=.9,fine=1.5);return m
def ray(bv,o,d): 
    h=bv.ray_cast(V(o),V(d).normalized());return (h[0],h[1]) if h[0] else (V(o),V(d)*-1)
_tank=w.tank
def tank(M,puff=True,lod=0,name='tank',phase=0):
    """Chasis original + faros, rejillas, herramientas, dientes, tornillos."""
    hold={};fin=B.finish
    def cap(s,*a,**k): hold['b']=s;return None
    w.WHITE_SKIP=True;B.finish=cap
    try: _tank(M,puff,lod,name)
    finally: B.finish=fin
    b=hold['b'];mt=M['rubber'] if puff else M['steel'];sm=M['seam'] if puff else M['strack']
    bv=BVHTree.FromPolygons([V(v) for v in b.v],b.f);e=3 if puff else 7
    for s in (-1,1): # faros pegados al frontal con proteccion
        p,nr=ray(bv,(5,s*.98,1.58),(-1,0,0));T=Matrix.Translation(p+V((.05,0,.03)))@rot(0,pi/2);b.lathe([(0,-.06),(.12,-.06),(.135,.02),(.13,.14),(.105,.15)],mt,T,16);b.lathe([(.105,.145),(.08,.165),(0,.175)],M['white'],T,16)
        if not lod: b.tube([p+V((.02,s*.17*math.cos(a),.17*math.sin(a))) if 0 else p+V((.20*math.sin(max(0,a)),s*0+.17*math.cos(a),.17*math.sin(a)+.0)) for a in np.linspace(0,pi,9)],.018,sm,6)
        p,_=ray(bv,(1.18,s*.62,4),(0,0,-1));b.lathe([(0,.07),(.20,.06),(.25,.0),(.25,-.10)],mt,Matrix.Translation(p),18)
        if not lod: b.box(p+V((.12,0,.10)),(.09,.18,.10),mt,bev=.02);b.box(p+V((.17,0,.11)),(.02,.13,.05),M['glass'],bev=.005)
        # herramientas y enganches
        if not lod:
            y=s*1.37
            for k,(x0,x1,z,r) in enumerate(((-2.35,-1.3,1.80,.022),(-.9,.25,1.79,.02))):
                q0,_=ray(bv,(x0,s*4,z),(0,-s,0));q1,_=ray(bv,(x1,s*4,z),(0,-s,0));q0=q0+V((0,s*.03,0));q1=q1+V((0,s*.03,0));b.cyl(q0,q1,r,M['wood'],seg=8);b.pillow(q1+V((.10,0,0)),(.26,.05,.17 if k==0 else .11),M['strack'],3,5);[b.box(q0.lerp(q1,t)+V((0,s*.01,0)),(.04,.05,.09),sm,bev=.01) for t in(.2,.8)]
            for x in (2.93,-2.68): b.lathe([(.05,-.02),(.075,0),(.05,.02),(.025,0),(.05,-.02)],sm,Matrix.Translation((x,s*.55,.92))@rot(pi/2,0,0),14)
            for x in np.linspace(-1.75,1.7,6): # bujes y tornillos
                b.lathe([(0,.05),(.07,.04),(.085,0)],mt,Matrix.Translation((x,s*1.36,.42))@rot(-s*pi/2),12)
                for a in range(6): b.pillow((x+math.cos(a*pi/3)*.14,s*1.335,.42+math.sin(a*pi/3)*.14),(.045,.04,.045),sm,2,1)
            for x,z,r_ in((2.25,.76,.36),(-2.3,.72,.34)):
                for a in range(13): t=a*2*pi/13;b.box((x+math.cos(t)*r_,s*1.30,z+math.sin(t)*r_),(.11,.06,.07),sm,(0,-t,0),bev=.02,seg=1)
                for a in range(8): t=a*pi/4;b.pillow((x+math.cos(t)*.19,s*1.32,z+math.sin(t)*.19),(.055,.05,.055),sm,2,1)
                b.lathe([(0,.07),(.09,.06),(.12,0)],mt,Matrix.Translation((x,s*1.33,z))@rot(-s*pi/2),14)
            for x in (np.linspace(-2.45,.3,12) if not puff else ()): p,_=ray(bv,(x,s*4,1.22),(0,-s,0));b.pillow(p,(.05,.05,.05),sm,2,1)
    # trasera: compuertas, escape y luces
    for s in (-1,1):
        p,_=ray(bv,(-6,s*.42,1.55),(1,0,0));b.box(p+V((-.01,0,0)),(.05,.74,.46),mt,bev=.03);b.box(p+V((-.05,s*-.28,0)),(.03,.05,.16),sm,bev=.01)
        p,_=ray(bv,(-6,s*1.1,1.62),(1,0,0));b.pillow(p,(.09,.15,.10),M['red'],2.5,3)
        p,_=ray(bv,(-6,s*.5,1.02),(1,0,0));b.cyl(p+V((.05,0,0)),p+V((-.22,0,.03)),.085,M['strack'],seg=12);b.cyl(p+V((-.215,0,.03)),p+V((-.222,0,.03)),.065,M['black'],seg=12)
        if not lod:
            for k in range(8): p,_=ray(bv,(-2.65+k*.13,s*.45,4),(0,0,-1));b.box(p+V((0,0,.01)),(.05,.7,.05),mt,(0,.35,0),bev=.01)
    if not lod:
        p,_=ray(bv,(-1.05,-.5,4),(0,0,-1));b.tube([p+V((-.02*k*k*.25,0,.30*k)) for k in range(9)],.012,M['black'],5);b.tube([p+V((-.32,0,2.4)),p+V((-.55,.03,2.33)),p+V((-.8,-.02,2.38))],.05,M['red'],4,rf=lambda t:1-.8*t)
        for a in (np.linspace(.2,2*pi+.2,15)[:-1] if not puff else ()): # costura de la torreta
            q0,_=ray(bv,(.15+3*math.cos(a),3*math.sin(a),2.12),(-math.cos(a),-math.sin(a),0));b.pillow(q0,(.06,.06,.06),sm,2,1)
        if not puff:
            for k in range(5): p,_=ray(bv,(4,-.55+k*.27,1.75),(-1,0,0));b.box(p+V((.03,0,0)),(.10,.22,.16),M['strack'],(0,.9,0),bev=.02)
            for y in(-.45,.0,.45): b.pillow((-1.9,y,2.12),(.95,.36,.34),M['tarp'],3,7,noise=.05);[b.tube([(-1.9+dx,y-.19,2.0),(-1.9+dx,y,2.31),(-1.9+dx,y+.19,2.0)],.014,M['rope'],5) for dx in(-.25,.25)]
            for s in(-1,1): jerry(b,M,(-2.45,s*1.05,2.02),0,.42)
    return b.finish(name)
def jerry(b,M,c,rz=0,h=.5):
    T=b.M;b.M=T@Matrix.Translation(c)@rot(0,0,rz);k=h/.5;b.box((0,0,.235*k),(.35*k,.16*k,.47*k),M['steel'],bev=.045*k,seg=3)
    for s in(-1,1):
        b.box((0,s*.083*k,.23*k),(.40*k,.012,.03),M['steel'],(0,.92,0),bev=.004,seg=1);b.box((0,s*.083*k,.23*k),(.40*k,.012,.03),M['steel'],(0,-.92,0),bev=.004,seg=1)
    for y in(-.045,0,.045): b.tube([(-.10*k,y*k,.47*k),(-.09*k,y*k,.525*k),(.05*k,y*k,.525*k),(.06*k,y*k,.47*k)],.011*k,M['steel'],6)
    b.cyl((.12*k,0,.46*k),(.15*k,0,.535*k),.035*k,M['steel'],seg=10);b.M=T
def pads(M,q,y,wd,mt,phase,N,w_=.9,h=.075):
    """oruga por fases: lista de cajas a lo largo del bucle"""
    b=B();q=np.array(q+[q[0]]);d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];u=((np.arange(N)+phase)/N*d[-1])%d[-1];xs=np.interp(u,d,q[:,0]);zs=np.interp(u,d,q[:,1]);e=d[-1]/N*.5;x2=np.interp((u+e)%d[-1],d,q[:,0]);z2=np.interp((u+e)%d[-1],d,q[:,1]);x1=np.interp((u-e)%d[-1],d,q[:,0]);z1=np.interp((u-e)%d[-1],d,q[:,1])
    for i in range(N):
        a=math.atan2(z2[i]-z1[i],x2[i]-x1[i]);b.box((xs[i],y,zs[i]),(d[-1]/N*w_,wd,h),mt,(0,-a,0),bev=.02,seg=1);b.box((xs[i],y,zs[i]),(d[-1]/N*.22,wd*1.04,h*1.9),mt,(0,-a,0),bev=.015,seg=1)
    return b
def truck(M):
    b=B();G=M['steel'];b.box((0,0,.85),(6.0,1.0,.25),M['soot']);b.pillow((2.35,0,1.45),(1.6,1.35,.95),G,7,10,lambda p:V((p.x,p.y*(1-.1*ss(-.4,.5,p.z)),p.z-.08*ss(-.8,.8,p.x))))
    for s in(-1,1):
        b.pillow((2.45,s*.95,1.25),(1.45,.5,.3),G,3,10,lambda p:V((p.x,p.y,p.z-.45*(abs(p.x)/.72)**2)));T=Matrix.Translation((3.2,s*.72,1.55))@rot(0,pi/2);b.lathe([(0,-.12),(.13,-.08),(.16,.02),(.15,.06)],G,T,20);b.lathe([(.15,.05),(.1,.09),(0,.1)],M['white'],T,20)
        for k in range(4): b.box((3.30,s*.72-.12+.08*k,1.55),(.02,.02,.34),G,bev=.005,seg=1)
        wheel(b,(2.45,s*.95,.52),.52,.3,M);wheel(b,(-1.0,s*.9,.52),.52,.44,M);wheel(b,(-2.15,s*.9,.52),.52,.44,M);b.box((1.1,s*.82,1.35),(1.1,.06,.8),G,bev=.04);b.box((.95,s*.87,1.45),(.12,.03,.03),M['chrome'],bev=.01)
        for k in range(5): b.box((-1.3,s*1.12,1.40+.17*k),(3.6,.05,.13),M['crate'],bev=.012)
        for x in np.linspace(-2.95,.35,7): b.box((x,s*1.17,1.78),(.09,.07,.95),G,bev=.02);[b.pillow((x,s*1.215,z),(.04,.03,.04),M['strack'],2,1) for z in(1.45,1.8,2.1)]
        b.pillow((-1.6,s*1.0,1.02),(2.4,.5,.10),G,4,6);b.box((-3.0,s*.95,1.05),(.05,.42,.5),M['tyre'],bev=.02);b.pillow((-3.08,s*.98,1.32),(.06,.14,.10),M['red'],2.5,3)
    for k in range(9): b.box((3.17,-.48+.12*k,1.45),(.06,.045,.62),M['soot'],bev=.01)
    b.box((3.45,0,.85),(.14,2.1,.24),G,bev=.05);b.pillow((1.1,0,2.38),(1.35,1.8,.16),M['tarp'],5,8,noise=.03);b.box((1.62,0,2.0),(.05,1.6,.55),M['glass'],(0,-.12,0),bev=.01)
    for y in(-.8,0,.8): b.box((1.64,y,2.0),(.07,.06,.62),G,(0,-.12,0),bev=.015)
    b.box((.95,0,1.35),(.8,1.6,.2),M['canvas'],bev=.08);[b.box((-1.3,-1.0+.2*k+.1-.0,1.35),(3.7,.19,.08),M['wood'],bev=.012) for k in range(10)]
    b.box((-3.12,0,1.26),(.08,2.2,.20),G,bev=.02);b.tube([(-3.2,-.9,1.1),(-3.25,-.5,.85),(-3.25,.5,.85),(-3.2,.9,1.1)],.02,M['strack'],6)
    crate(b,M,(-.3,-.45,1.40),(.8,.6,.45),.05);crate(b,M,(-.25,.45,1.40),(.8,.6,.45),-.08);jerry(b,M,(.35,.6,1.4),.3)
    for q in(-1,1): b.tube([(-1.95,q*.3,1.45),(-1.5,q*.45,1.42),(-1.0,q*.1,1.45),(-.5,q*.3,1.9)],.03,M['black'],8)
    body=b.finish('truck');hs=[]
    for i,(y,z) in enumerate(((-.55,2.0),(.55,2.0),(-.55,3.04),(.55,3.04))):
        q=B();q.box((0,0,0),(.62,1.04,1.0),M['steel'],bev=.05,seg=3);O=rot(0,-pi/2)
        for a in((-1,-1),(-1,1),(1,-1),(1,1)): q.box((-.29,a[0]*.47,a[1]*.45),(.09,.13,.13),M['strack'],bev=.03);q.pillow((-.345,a[0]*.47,a[1]*.45),(.04,.05,.05),M['chrome'],2,2)
        q.lathe([(.43,.64),(.462,.65),(.465,.69),(.44,.70),(.425,.66)],M['tyre'],O,40)
        q.lathe([(.435,.66),(.415,.66),(.40,.60),(.36,.52),(.30,.46),(.23,.415),(.17,.385),(.13,.375)],M['cone'],O,40);q.lathe([(.445,.655),(.42,.60),(.375,.52),(.31,.45),(.20,.38),(.19,.30)],M['steel'],O,40);q.lathe([(.14,.37),(.12,.44),(.07,.48),(0,.49)],M['brass'],O,28)
        for a in range(12): t=2*pi*a/12;q.cyl((-.66,math.cos(t)*.447,math.sin(t)*.447),(-.705,math.cos(t)*.447,math.sin(t)*.447),.014,M['chrome'],seg=6)
        for r_ in(.20,.33): q.tube([(-.68,math.cos(t)*r_,math.sin(t)*r_) for t in np.linspace(0,2*pi,29)[:-1]],.007,M['strack'],5,True)
        for a in range(3): t=a*pi/3;q.cyl((-.68,math.cos(t)*.44,math.sin(t)*.44),(-.68,-math.cos(t)*.44,-math.sin(t)*.44),.008,M['strack'],seg=5)
        q.tube([(.31,-.2,.1),(.40,-.15,.1),(.40,.15,.1),(.31,.2,.1)],.025,M['strack'],6);h=q.finish('horn');h.location=(-2.45,y,z);h.parent=body;hs.append(h)
    # grabadora de hilo con dos bobinas, sobre cajas junto al camion
    b=B();crate(b,M,(0,0,0),(1.0,.62,.55));b.box((0,0,.72),(.86,.50,.34),M['steel'],bev=.03);b.box((0,-.26,.72),(.78,.02,.26),M['cone'],bev=.01)
    for x in(-.28,-.14,0): b.cyl((x,-.27,.65),(x,-.31,.65),.035,M['black'],seg=14);b.cyl((x,-.27,.78),(x,-.285,.78),.022,M['red'] if x==0 else M['chrome'],seg=10)
    b.cyl((.22,-.27,.73),(.22,-.285,.73),.09,M['paper'],seg=24);b.box((.24,-.292,.755),(.012,.008,.09),M['black'],(0,.5,0),bev=.001);b.tube([(.4,.1,.7),(.7,.3,.2),(1.0,.1,.04),(1.6,-.5,.04),(1.9,-.9,.4),(1.8,-1.2,1.3)],.028,M['black'],8);w.REC=b.finish('grabadora');w.REELS=[]
    for x in(-.21,.21):
        q=B();q.lathe([(0,.05),(.05,.05),(.05,.02),(.17,.02),(.17,.0),(0,0)],M['chrome'],None,28);q.lathe([(.12,.02),(.12,.045),(.05,.045)],M['black'],None,28)
        for a in range(3): t=a*2*pi/3;q.cyl((math.cos(t)*.10,math.sin(t)*.10,.047),(math.cos(t)*.10,math.sin(t)*.10,.052),.026,M['black'],seg=12)
        o=q.finish('bobina');o.parent=w.REC;o.location=(x,.0,.895);w.REELS.append(o)
    return body,hs
def loopq(xa,xb,r,z,n=10):
    return [(xa+math.cos(t)*r,z+math.sin(t)*r) for t in np.linspace(pi/2,3*pi/2,9)]+[(x,z-r) for x in np.linspace(xa,xb,n)[1:-1]]+[(xb+math.cos(t)*r,z+math.sin(t)*r) for t in np.linspace(-pi/2,pi/2,9)]+[(x,z+r) for x in np.linspace(xb,xa,n)[1:-1]]
def dozer(M):
    b=B();Y=M['bmetal'];b.pillow((.55,0,1.38),(1.8,.95,.85),Y,8,10);b.box((-.8,0,1.1),(1.2,1.1,.5),Y,bev=.06)
    for s in(-1,1):
        for k in range(6): b.box((.25+.13*k,s*.475,1.45),(.05,.03,.40),M['soot'],(0,.2,0),bev=.008,seg=1)
        T=Matrix.Translation((1.42,s*.33,1.98))@rot(0,pi/2);b.lathe([(0,-.12),(.09,-.1),(.13,.02),(.13,.05)],Y,T,18);b.lathe([(.125,.045),(.08,.07),(0,.075)],M['head'],T,18);b.cyl((1.38,s*.33,1.75),(1.40,s*.33,1.9),.03,M['strack'])
    b.box((1.47,0,1.38),(.06,.86,.76),M['strack'],bev=.03);[b.box((1.51,0,1.08+.075*k),(.03,.74,.035),M['soot'],bev=.006,seg=1) for k in range(9)]
    b.pillow((-1.0,0,1.48),(.62,.72,.20),M['black'],4,8);b.pillow((-1.30,0,1.86),(.18,.72,.62),M['black'],4,8);b.box((-.5,0,1.55),(.12,.9,.42),Y,bev=.03)
    for y in(-.32,-.18,.18,.32): b.cyl((-.42,y,1.6),(-.62,y*1.05,2.02),.016,M['strack']);b.pillow((-.63,y*1.05,2.05),(.07,.07,.09),M['black'],2,3)
    b.cyl((.6,.2,1.75),(.6,.2,2.35),.06,M['strack']);b.lathe([(.06,0),(.09,.03),(.09,.34),(.06,.38)],M['soot'],Matrix.Translation((.6,.2,1.95)),16);b.tube([(.6,.2,2.33),(.6,.2,2.50),(.52,.2,2.60),(.40,.2,2.62)],.06,M['soot'],12)
    for s in(-1,1):
        y=s*.85
        for x in(-1.2,1.2):
            b.cyl((x,y-.18,.5),(x,y+.18,.5),.34,Y,bev=.03,seg=26);b.cyl((x,y+s*.18,.5),(x,y+s*.24,.5),.12,M['strack'],seg=14);[b.pillow((x+math.cos(a*pi/3)*.22,y+s*.19,.5+math.sin(a*pi/3)*.22),(.05,.05,.05),M['strack'],2,1) for a in range(6)]
        for x in(-.7,-.25,.2,.65): b.cyl((x,y-.2,.27),(x,y+.2,.27),.14,M['strack'],bev=.02);b.lathe([(0,.04),(.06,.03),(.07,0)],Y,Matrix.Translation((x,y+s*.2,.27))@rot(-s*pi/2),12)
        b.box((0,y+s*.03,.48),(1.8,.30,.16),Y,bev=.03);b.cyl((1.5,s*1.15,.42),(-.4,s*1.15,.55),.075,Y);b.cyl((1.95,s*1.12,.40),(1.5,s*1.15,.42),.09,Y);b.cyl((.9,s*.52,1.45),(1.45,s*.62,1.12),.06,Y,seg=14);b.cyl((1.45,s*.62,1.12),(1.98,s*.72,.80),.032,M['iron'],seg=12)
    # pala: chapa curva con canto de acero, refuerzos y costados
    ny,nz=26,12;vs=[];fs=[]
    for side in(0,1):
        for j in range(nz+1):
            t=j/nz;a=(t-.42)*1.5;x=1.98+.50*(1-math.cos(a))+(.06 if side else 0);z=.06+1.12*t
            vs+=[(x,-1.45+2.9*i/ny,z) for i in range(ny+1)]
    n1=(nz+1)*(ny+1);g=lambda s,j,i:s*n1+j*(ny+1)+i
    for s in(0,1):
        for j in range(nz):
            for i in range(ny): f=(g(s,j,i),g(s,j,i+1),g(s,j+1,i+1),g(s,j+1,i));fs.append(f if s else f[::-1])
    for i in range(ny): fs+=[(g(0,nz,i),g(0,nz,i+1),g(1,nz,i+1),g(1,nz,i)),(g(0,0,i+1),g(0,0,i),g(1,0,i),g(1,0,i+1))]
    b.add(vs,fs,Y,True);b.box((2.05,0,.10),(.07,2.94,.18),M['iron'],(0,-.35,0),bev=.02);[b.pillow((2.10,-1.3+.29*k,.13),(.04,.06,.06),M['strack'],2,1) for k in range(10)]
    for s in(-1,1): b.box((2.12,s*1.46,.60),(.30,.05,1.1),Y,bev=.03)
    for y in(-.8,0,.8): b.box((1.93,y,.6),(.12,.08,.9),Y,bev=.03)
    o=b.finish('dozer');q=loopq(-1.2,1.2,.42,.5);o['ph']=0;w.DTR=[]
    for ph in range(4):
        c=pads(M,q,-.85,.48,M['strack'],ph/4,30);d=pads(M,q,.85,.48,M['strack'],ph/4,30);k=len(c.v);c.v+=d.v;c.f+=[tuple(i+k for i in f) for f in d.f];c.m+=d.m;c.sm+=d.sm;t=c.finish('orugaD%d'%ph);t.parent=o;t.hide_render=ph>0;w.DTR.append(t)
    return o
def gun(M):
    b=B();G=M['grey'];b.cyl((0,-.80,.62),(0,.80,.62),.07,M['strack']);[wheel(b,(0,s*.80,.62),.62,.13,M,12) for s in(-1,1)];b.box((.25,0,1.08),(.05,1.6,1.05),G,(0,-.18,0),bev=.02)
    b.box((.30,0,1.62),(.05,1.1,.18),G,(0,-.5,0),bev=.02);[b.box((.285,s*.45,1.05),(.05,.05,.95),M['strack'],(0,-.18,0),bev=.01) for s in(-1,1)]
    for s in(-1,1):
        b.box((-1.4,s*.44,.36),(2.75,.12,.15),G,(0,-.18,s*-.18),bev=.03);b.box((-2.78,s*.70,.14),(.20,.44,.34),M['iron'],(0,.3,0),bev=.03);b.pillow((-2.95,s*.72,.02),(.7,.75,.28),M['mudb'] if 'mudb' in M else M['strack'],2.4,6,noise=.12)
        for z in(.72,1.05,1.40): b.pillow((.24,s*.66,z),(.05,.06,.06),M['chrome'],2,1)
        b.lathe([(.12,-.015),(.14,0),(.12,.015),(.105,0),(.12,-.015)],M['strack'],Matrix.Translation((-.35,s*.32,.95))@rot(pi/2),20);[b.cyl((-.35,s*.32,.95),(-.35+math.cos(a)*.12,s*.32,.95+math.sin(a)*.12),.01,M['strack'],seg=5) for a in(0,2.1,4.2)]
    b.cyl((-.7,0,.96),(.5,0,1.16),.15,G,bev=.02,seg=24);b.cyl((.5,0,1.16),(2.6,0,1.5),.098,G,.072,seg=24);b.lathe([(.07,0),(.12,.03),(.13,.18),(.12,.32),(.07,.35)],G,Matrix.Translation((2.52,0,1.487))@rot(0,pi/2-.16),20);[b.lathe([(.13,-.02),(.145,0),(.13,.02)],G,Matrix.Translation((x,0,1.0+x*.163+.08))@rot(0,pi/2-.16),20) for x in(.55,.9,1.6)]
    b.cyl((-.3,0,.83),(1.3,0,1.10),.075,G,seg=16);b.box((-.85,0,.94),(.36,.36,.38),M['iron'],bev=.04);b.box((-.95,.22,.98),(.14,.10,.07),M['iron'],bev=.02);b.cyl((-1.03,0,.92),(-1.04,0,.92),.09,M['black']);b.cyl((2.87,0,1.545),(2.875,0,1.546),.07,M['black']);b.cyl((-.1,.26,1.25),(-.35,.26,1.27),.035,M['black'],seg=12)
    return b.finish('gun')
def bicycle(M,k='bike'):
    b=B();F=M[k];Q=.36
    for x in(-.55,.55): b.tube([(x+math.cos(t)*(Q+.045),0,Q+math.sin(t)*(Q+.045)) for t in np.linspace(.2,3.0,16)],.022,F,8);[b.cyl((x,s*.05,Q),(x+(.12 if x<0 else -.12),s*.05,Q+.38),.006,M['chrome'],seg=5) for s in(-1,1)]
    A=(-.55,0,Q);Bb=(-.08,0,.34);S=(-.22,0,.82);T=(.36,0,.86);W_=(.55,0,Q)
    for p,q in((A,Bb),(A,S),(S,Bb),(S,T),(Bb,(.40,0,.72)),(T,(.40,0,.72))): b.cyl(p,q,.021,F,seg=12)
    for s in(-1,1): b.tube([(.40,s*.03,.72),(.44,s*.055,.60),(.52,s*.055,.44),W_[:1]+(s*.05,Q)],.014,F,8)
    b.cyl(T,(.33,0,1.0),.018,M['chrome']);b.tube([(.16,-.27,.99),(.27,-.25,1.01),(.33,-.12,1.03),(.34,0,1.02),(.33,.12,1.03),(.27,.25,1.01),(.16,.27,.99)],.016,M['chrome'],10)
    for s in(-1,1): b.cyl((.21,s*.262,1.0),(.10,s*.275,.98),.026,M['tyre'],seg=12);b.tube([(.26,s*.24,.985),(.18,s*.255,.945),(.12,s*.26,.94)],.009,M['chrome'],6)
    b.cyl(S,(-.25,0,.93),.018,M['chrome']);b.pillow((-.28,0,.965),(.32,.20,.085),M['woodd'],3,8,lambda p:V((p.x,p.y*(1-.55*ss(-.05,.16,p.x)),p.z)));[b.tube([(-.36+.05*math.cos(t*4),s*.06,.90+.012*t) for t in np.linspace(0,4,20)],.007,M['chrome'],5) for s in(-1,1)]
    T_=Matrix.Translation((.42,0,1.08))@rot(0,pi/2);b.lathe([(.0,-.05),(.045,-.04),(.055,.03)],M['chrome'],T_,14);b.lathe([(.054,.03),(.03,.05),(0,.055)],M['white'],T_,14)
    # cesta de mimbre delantera
    for z in np.linspace(.80,1.0,7): b.tube([(.62+.15*math.cos(t)*(1+.4*(z-.8)),.19*math.sin(t)*(1+.4*(z-.8)),z) for t in np.linspace(0,2*pi,21)[:-1]],.012,M['hay'],5,True)
    for t in np.linspace(0,2*pi,15)[:-1]: b.cyl((.62+.15*math.cos(t),.19*math.sin(t),.79),(.62+.165*math.cos(t),.205*math.sin(t),1.02),.009,M['hay'],seg=5)
    b.cyl((.62,0,.79),(.62,0,.80),.15,M['hay'],seg=16);[b.pillow((.60+.05*i,-.08+.08*i,1.04+.03*i),(.075,.075,.42),M['loaf'],2.6,8,r=(.5-.3*i,.35,0)) for i in range(3)]
    b.cyl((-.08,-.045,.34),(-.08,.045,.34),.05,M['chrome'],seg=14);b.tube([(-.08,.05,.44),(-.55,.05,.405)],.007,M['strack'],5);b.tube([(-.08,.05,.24),(-.55,.05,.315)],.007,M['strack'],5);root=b.finish('bici');wh=[]
    for x in(-.55,.55):
        q=B();q.tube([(math.cos(t)*Q,0,math.sin(t)*Q) for t in np.linspace(0,2*pi,49)[:-1]],.026,M['tyre'],10,True);q.tube([(math.cos(t)*(Q-.036),0,math.sin(t)*(Q-.036)) for t in np.linspace(0,2*pi,49)[:-1]],.012,M['chrome'],6,True)
        for a in range(20): t=a*2*pi/20;s=1 if a%2 else -1;q.cyl((math.cos(t+.5*s)*.03,s*.035,math.sin(t+.5*s)*.03),(math.cos(t)*(Q-.04),0,math.sin(t)*(Q-.04)),.0035,M['chrome'],seg=4,cap=False)
        q.cyl((0,-.05,0),(0,.05,0),.028,M['chrome'],seg=12)
        if x<0: q.cyl((0,.04,0),(0,.055,0),.05,M['strack'],seg=16)
        o=q.finish('rueda');o.parent=root;o.location=(x,0,Q);wh.append(o)
    q=B();q.lathe([(.075,-.004),(.105,-.004),(.105,.004),(.075,.004),(.075,-.004)],M['strack'],Matrix.Translation((0,.05,0))@rot(pi/2),26);[q.cyl((0,.05,0),(math.cos(a)*.09,.05,math.sin(a)*.09),.008,M['strack'],seg=5) for a in np.arange(5)*2*pi/5]
    for s in(-1,1): q.cyl((0,s*.06,0),(s*.17,s*.075,0),.013,M['chrome'],seg=8);q.box((s*.17,s*.12,0),(.10,.09,.028),M['tyre'],bev=.008)
    c=q.finish('bielas');c.parent=root;c.location=(-.08,0,.34);root['n']=1;w.BK=getattr(w,'BK',{});w.BK[root.name]=(wh,c);return root
_house=w.house
def house(M,wd=9,d=6,h=4.2,roof='tile',wall='stone',barn=False,**k):
    hold={};fin=B.finish;B.finish=lambda s,*a,**q:hold.__setitem__('b',s)
    try: _house(M,wd,d,h,roof,wall,barn)
    finally: B.finish=fin
    b=hold['b']
    for sx in(-1,1):
        for sy in(-1,1):
            for i in range(int(h/.34)): L=.62 if i%2 else .38;b.box((sx*(wd/2-L/2+.03),sy*(d/2+.005),.17+.34*i),(L,.10,.32),M['quoin'],bev=.02);b.box((sx*(wd/2+.005),sy*(d/2-(1.0-L)/2+.03),.17+.34*i),(.10,1.0-L,.32),M['quoin'],bev=.02)
    for s in(-1,1):
        y=s*(d/2+.52);b.tube([(-wd/2-.35,y,h-.28),(wd/2+.35,y,h-.30)],.065,M['strack'],8);b.tube([(wd/2+.1,y,h-.33),(wd/2+.08,s*(d/2+.12),h-.7),(wd/2+.08,s*(d/2+.12),.1)],.045,M['strack'],8)
        for x in np.linspace(-wd/2,wd/2,int(wd*1.7)): b.box((x,s*(d/2+.30),h-.16),(.09,.5,.10),M['woodd'],(-s*.83,0,0),bev=.01,seg=1)
    for sx in(-1,1): # ventanas en los hastiales
        for yy,zz,ww,wh in((-d*.22,1.55,.75,1.0),(d*.22,1.55,.75,1.0),(-d*.22,3.25,.7,.85),(d*.22,3.25,.7,.85),(0,h+.95,.6,.7)):
            x=sx*wd/2;b.box((x,yy,zz),(.18,ww+.22,wh+.22),M['quoin'],bev=.02);b.box((x+sx*.07,yy,zz),(.08,ww,wh),M['glass'],bev=.01);b.box((x+sx*.12,yy,zz),(.04,.05,wh),M['white'],bev=.005);b.box((x+sx*.12,yy,zz+.08),(.04,ww,.05),M['white'],bev=.005);b.box((x+sx*.13,yy,zz-wh/2-.1),(.26,ww+.3,.08),M['quoin'],bev=.02)
            if zz<h:
                for q in(-1,1): b.box((x+sx*.11,yy+q*(ww/2+.27),zz),(.06,.36,wh+.08),M['shut'],bev=.012)
    if not barn:
        for z in np.arange(.1,2.0,.18): b.box((.4,-d/2-.145,z+.06),(1.02,.02,.012),M['black'],bev=0)
        for x in(-wd*.32,wd*.34):
            b.box((x,-d/2-.24,.80),(1.0,.22,.20),M['wood'],bev=.02)
            for i in range(16): p=V((x+R.uniform(-.45,.45),-d/2-.24+R.uniform(-.09,.09),.92+R.uniform(0,.16)));b.pillow(p,(.10,.10,.09),M['petal'] if i%3 else M['pwhite'],2,2);b.pillow(p-V((0,0,.07)),(.13,.13,.12),M['leaf'],2,2)
        b.tube([(.95,-d/2-.05,2.2),(.95,-d/2-.32,2.28),(.95,-d/2-.35,2.15)],.018,M['strack'],6);b.lathe([(0,0),(.08,.02),(.09,.2),(.03,.26)],M['glass'],Matrix.Translation((.95,-d/2-.35,1.9)),10)
        vs=[];fs=[]
        for i in range(2600): # hiedra
            u=R.random();x=-wd/2+.1+2.6*R.random()**1.6;z=R.random()**.8*(h*.95-(x+wd/2)*1.0+R.uniform(-.3,.3));z=max(.05,z);y=-d/2-.06-R.random()*.14;s=R.uniform(.07,.14);a=R.uniform(-.7,.7);k_=len(vs);vs+=[(x,y,z+s),(x-s*.8,y-.03,z+s*.2),(x+math.sin(a)*s*.4,y-.05,z-s*.8),(x+s*.8,y-.02,z+s*.2)];fs.append((k_,k_+1,k_+2,k_+3))
        b.add(vs,fs,M['leafd'])
    return b.finish('casa')
def blob_tree(M,leafo,h=6,r=2.4,poplar=False,k='leaf'):
    """Tronco ramificado + ramilletes de hojas sueltas."""
    b=B();rr=.26 if not poplar else .22;top=h*(.72 if not poplar else .95);b.tube([(.10*math.sin(t*5+h),.10*math.cos(t*4),-.3+t*top) for t in np.linspace(0,1,12)],rr,M['bark'],12,rf=lambda t:1.5-.55*min(1,t*7)-.80*t+.02)
    for a in range(5): t=a*2*pi/5+.3;b.tube([(0,0,.25),(math.cos(t)*.3,math.sin(t)*.3,.05),(math.cos(t)*.65,math.sin(t)*.65,-.15)],.11,M['bark'],7,rf=lambda q:1-.7*q)
    cl=[]
    if poplar:
        for i in range(46): z=h*(.13+.85*i/45);q=(r*.40)*math.sin(pi*min(1,(i+4)/49)**.75)**.8+.10;a=i*2.4;cl.append((math.cos(a)*q*.62,math.sin(a)*q*.62,z,.36+.30*q))
    else:
        for i in range(44):
            u=V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1)*.8+.18)).normalized();q=r*R.uniform(.62,.98);c=V((0,0,h*.62))+V((u.x*q,u.y*q,u.z*q*.80));cl.append((c.x,c.y,c.z,R.uniform(.42,.70)*r/2.4))
            if i%3==0: b.tube([(0,0,h*.34+R.random()*h*.16),(c.x*.45,c.y*.45,h*.45+(c.z-h*.45)*.45),tuple(c)],.075,M['bark'],6,rf=lambda t:1-.8*t)
        b.pillow((0,0,h*.62),(r*1.25,r*1.25,r*1.0),M['core'],2,6)
    if kit.STAGE>1:
        P_=[];N_=[];S_=[];rn=np.random.RandomState(int(h*10+r*3))
        for x,y,z,q in cl:
            n=int((430 if not poplar else 330)*q/.55);u=rn.normal(size=(n,3));u/=np.linalg.norm(u,axis=1)[:,None];d=q*rn.uniform(.45,1.12,n)[:,None];P_.append(np.array([x,y,z])+u*d*[1,1,.78]);N_.append(u);S_.append(rn.uniform(.07,.135,n))
            if poplar and z<h*.93: b.pillow((x*.3,y*.3,z),(q*.7,q*.7,q*.9),M['core'],2,2)
        p=np.vstack(P_);nn=np.vstack(N_);s=np.concatenate(S_)[:,None];t=np.cross(nn,rn.normal(size=nn.shape));t/=np.linalg.norm(t,axis=1)[:,None]+1e-6;v_=np.cross(nn,t);up=nn*.5*s
        A=p-t*s;Bq=p+v_*s*.55+up*.4;Cq=p+t*s*1.15-up*.3;Dq=p-v_*s*.55+up*.4;vs=np.stack([A,Bq,Cq,Dq],1).reshape(-1,3);b.add(vs.tolist(),np.arange(len(vs)).reshape(-1,4).tolist(),M[k],False)
    else: [b.pillow(c[:3],(c[3]*2,)*3,M['core'],2,2) for c in cl[::4]]
    return b.finish('arbol')
def tuft(M,n=13,h=1,s=0):
    """Mancha de hierba de ~1 m con briznas curvas finas y espigas."""
    rn=np.random.RandomState(s+3);b=B();vs=[];fs=[]
    for i in range(150):
        a=rn.rand()*6.28;q=.56*rn.rand()**.55;x,y=math.cos(a)*q,math.sin(a)*q;L=h*rn.uniform(.20,.50)*(1.15-.6*q);w_=rn.uniform(.007,.0125);d=rn.rand()*6.28;ln=L*rn.uniform(.15,.75);dx,dy=math.cos(d),math.sin(d);px,py=-dy*w_,dx*w_;k=len(vs)
        for t,ww in((0,1),(.38,.95),(.74,.62)): u=ln*t*t;zz=L*(t-.18*t*t);vs+=[(x+dx*u-px*ww,y+dy*u-py*ww,zz-.03),(x+dx*u+px*ww,y+dy*u+py*ww,zz-.03)]
        vs.append((x+dx*ln,y+dy*ln,L*.84-.03));fs+=[(k,k+1,k+3,k+2),(k+2,k+3,k+5,k+4),(k+4,k+5,k+6)]
    b.add(vs,fs,M['grass'],True)
    for i in range(2):
        a=rn.rand()*6.28;q=.5*rn.rand();x,y=math.cos(a)*q,math.sin(a)*q;L=h*rn.uniform(.36,.52);dx,dy=rn.uniform(-.12,.12,2);b.tube([(x,y,0),(x+dx*.4,y+dy*.4,L*.55),(x+dx,y+dy,L)],.005,M['grass'],3);b.pillow((x+dx*1.1,y+dy*1.1,L+.03),(.013,.013,.075),M['hay'],2,1)
    return b.finish('mata')
def flower(M,kind,s):
    R.seed(s);b=B();H_=R.uniform(.34,.52);lx,ly=R.uniform(-.09,.09),R.uniform(-.09,.09);b.tube([(0,0,0),(lx*.4,ly*.4,H_*.6),(lx,ly,H_)],.006,M['grass'],5);n,c,rr=(5,'petal',.075) if kind=='p' else(11,'pwhite',.055);vs=[];fs=[]
    for i in range(n):
        a=2*pi*i/n+R.random()*.2;w_=(1.35 if kind=='p' else .5)*pi/n;k=len(vs)
        for t,z in((.12,0),(.55,.030 if kind=='p' else .006),(1,.062 if kind=='p' else .0)):
            for q in(-1,0,1): f=.35 if t<.2 else 1 if t<.9 else .8;vs.append((lx+math.cos(a+q*w_*f)*rr*t,ly+math.sin(a+q*w_*f)*rr*t,H_+z*(1+.3*(q!=0))))
        for j in range(2):
            for q in range(2): o=k+j*3+q;fs.append((o,o+1,o+4,o+3))
    b.add(vs,fs,M[c],True);b.pillow((lx,ly,H_+.012),(.034,.034,.026),M['black'] if kind=='p' else M['brass'],2,3)
    for i in range(3): a=R.random()*6;b.add([(0,0,.02+.05*i),(math.cos(a)*.06-.01,math.sin(a)*.06,.10+.05*i),(math.cos(a)*.13,math.sin(a)*.13,.13+.05*i),(math.cos(a)*.06+.012,math.sin(a)*.06,.09+.05*i)],[(0,1,2,3)],M['grass'])
    return b.finish('flor')
def bagwall(b,M,pts,rows,sz=(.62,.34,.24),mat='bag'):
    for r in range(rows):
        for a,c in zip(pts[:-1],pts[1:]):
            a=V(a);c=V(c);L=(c-a).length;n=max(1,int(L/(sz[0]*.90)));an=math.atan2(c.y-a.y,c.x-a.x)
            for i in range(n):
                p=a.lerp(c,(i+.5*(1+(r%2)*.8))/n);z=hz(p.x,p.y)-.05+sz[2]*.78*(r+.5);T=b.M;b.M=T@Matrix.Translation((p.x,p.y+R.uniform(-.04,.04),z))@rot(R.uniform(-.09,.09),R.uniform(-.09,.09),an+R.uniform(-.12,.12)+(pi if R.random()<.5 else 0));sg=R.uniform(.02,.05);ph=R.random()*9
                b.pillow((0,0,0),(sz[0]*1.05,sz[1]*1.12,sz[2]*1.12),M[mat],2.9,9 if kit.STAGE>1 else 2,lambda p:V((p.x,p.y,p.z-sg*math.cos(p.x*5)+.012*math.sin(p.x*21+ph)*math.cos(p.y*17))))
                if kit.STAGE>1: b.tube([(-.29,0,.0),(-.15,-.005,sz[2]*.55-sg),(.1,.0,sz[2]*.56-sg),(.28,0,.02)],.008,M['rope'],4);b.pillow((.335,0,.0),(.11,.13,.09),M[mat],2.2,4);b.tube([(.285,.045*math.cos(t),.045*math.sin(t)) for t in np.linspace(0,2*pi,9)[:-1]],.011,M['rope'],4,True)
                b.M=T
def crate(b,M,c,s=(.9,.6,.5),rz=0,m='crate'):
    T=b.M;b.M=T@Matrix.Translation(c)@rot(0,0,rz);n=max(2,int(round(s[2]/.15)));b.box((0,0,s[2]/2),(s[0]*.93,s[1]*.90,s[2]*.94),M['woodd'],bev=.005)
    for i in range(n):
        z=(i+.5)*s[2]/n
        for q in(-1,1): b.box((0,q*(s[1]/2-.012),z),(s[0]*.985,.03,s[2]/n*.93),M[m],bev=.007,seg=1);b.box((q*(s[0]/2-.012),0,z),(.03,s[1]*.95,s[2]/n*.93),M[m],bev=.007,seg=1)
    k=max(2,int(round(s[1]/.17)));[b.box((0,-s[1]/2+(i+.5)*s[1]/k,s[2]),(s[0]*1.01,s[1]/k*.94,.03),M[m],(0,0,R.uniform(-.008,.008)),bev=.007,seg=1) for i in range(k)]
    for q in(-1,1):
        for r in(-1,1): b.box((q*s[0]*.40,r*(s[1]/2+.012),s[2]/2),(.09,.03,s[2]*.98),M['woodd'],bev=.008,seg=1);[b.pillow((q*s[0]*.40,r*(s[1]/2+.030),z),(.022,.014,.022),M['strack'],2,1) for z in(s[2]*.15,s[2]*.5,s[2]*.85)]
        b.tube([(q*(s[0]/2+.01),-.09,s[2]*.62),(q*(s[0]/2+.05),-.05,s[2]*.55),(q*(s[0]/2+.05),.05,s[2]*.55),(q*(s[0]/2+.01),.09,s[2]*.62)],.013,M['rope'],6)
    b.M=T
def rutstrip(M,s):
    """rodada continua con el dibujo de la oruga hundido en barro"""
    b=B();nx,ny=1500,9;xs=np.linspace(0,46,nx);ys=np.linspace(-.30,.30,ny);X,Y=np.meshgrid(xs,ys);u=(X/.15+np.abs(Y)*2.2)%1;Zt=H(14+X,-1.6+s*.85+Y);e=ss(.30,.20,np.abs(Y));z=Zt+.012+e*(.050*ss(.25,.4,u)*ss(.95,.8,u)-.022)+.055*np.exp(-((np.abs(Y)-.27)/.035)**2)*(.5+vn(X*3,Y*3+s))-ss(.27,.30,np.abs(Y))*.09
    v=np.stack([X,Y+s*.85,z],-1).reshape(-1,3);i=np.arange(nx*ny).reshape(ny,nx);f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);b.add(v.tolist(),f.tolist(),M['huella'],True);return b
def boatmesh(M):
    b=B();n=15;pr=[(1.0,.72),(.98,.45),(.80,.12),(.0,.02)];rows=[]
    for i in range(n):
        t=i/(n-1);x=-2.6+5.2*t;wd=.98*(1-ss(.55,1.0,t)*.80)*(.92+.08*ss(0,.15,t));up=.42*ss(.60,1,t);rows.append([(x+.25*ss(.8,1,t)*q[1],s*q[0]*wd,q[1]+up*(.35+.65*q[1])) for s,q in [(-1,p) for p in pr]+[(1,p) for p in pr[::-1][1:]]])
    m_=len(rows[0]);vs=[p for r in rows for p in r];fs=[(i*m_+j,i*m_+j+1,(i+1)*m_+j+1,(i+1)*m_+j) for i in range(n-1) for j in range(m_-1)];b.add(vs,fs,M['steel'],True);b.add([(x*.985+.0,y*.95,z+.035) for x,y,z in vs],[f[::-1] for f in fs],M['wood'],True)
    for j in(0,m_-1): b.tube([rows[i][j] for i in range(n)],.045,M['wood'],8)
    b.box((-2.6,0,.40),(.10,1.75,.68),M['wood'],bev=.02);[b.box((x,0,.40),(.26,1.75*(1 if x<1 else .8),.05),M['wood'],bev=.012) for x in(-1.7,-.6,.5,1.4)]
    b.pillow((-2.78,0,.92),(.34,.30,.44),M['steel'],4,7);b.cyl((-2.78,0,.75),(-2.80,0,.0),.06,M['strack']);b.cyl((-2.65,0,.95),(-2.2,.05,1.02),.02,M['strack']);b.lathe([(.05,-.02),(.10,0),(.05,.02)],M['strack'],Matrix.Translation((-2.78,0,1.16)),14)
    for s in(-1,1): b.cyl((-.3,s*.95,.80),(-2.2,s*1.35,.35),.025,M['wood'],seg=8)
    b.box((2.05,0,.75),(.5,.6,.05),M['wood'],(0,-.2,0),bev=.01);return b.finish('barca')
def desk(M):
    b=B()
    for i in range(7): b.box((0,-.54+.18*i,.76),(1.9,.172,.045),M['wood'],(0,0,R.uniform(-.004,.004)),bev=.008)
    for sx in(-1,1):
        b.box((sx*.86,0,.68),(.07,1.2,.12),M['woodd'],bev=.012)
        for sy in(-1,1): b.box((sx*.84,sy*.50,.34),(.08,.08,.70),M['woodd'],bev=.012)
    b.box((0,.0,.30),(1.65,.06,.07),M['woodd'],bev=.01);z=.785
    b.box((.02,.0,z),(1.35,.92,.004),M['mapa'],(0,0,-.10),bev=0)
    b.lathe([(0,.01),(.045,0),(.05,.01),(.05,.10),(.044,.10),(.044,.02),(0,.02)],M['white'],Matrix.Translation((.62,.32,z)),24);b.lathe([(0,.085),(.044,.085)],M['bark'],Matrix.Translation((.62,.32,z)),20);b.tube([(.665,.32,z+.085),(.70,.32,z+.07),(.70,.32,z+.035),(.665,.32,z+.02)],.007,M['white'],8)
    b.tube([(.62+.056*math.cos(t),.05+.056*math.sin(t),z+.002) for t in np.linspace(0,2*pi,25)[:-1]],.003,M['bark'],4,True)
    b.cyl((-.62,-.18,z+.008),(-.45,-.33,z+.008),.0075,M['red'],seg=6);b.cyl((-.45,-.33,z+.008),(-.435,-.343,z+.008),.0065,M['hay'],.001,seg=6);b.lathe([(0,0),(.055,0),(.055,.022),(.05,.022),(.05,.006),(0,.006)],M['chrome'],Matrix.Translation((-.62,.30,z)),24);b.box((-.62,.30,z+.012),(.085,.085,.008),M['black'],bev=.002)
    for i in range(3): b.cyl((-.80+.035*i,.06,z+.013),(-.80+.035*i,-.02,z+.013),.011,M['brass'],seg=12)
    return b.finish('mesa')
def stamp(M):
    b=B();b.box((0,0,.014),(.30,.085,.028),M['tyre'],bev=.004);b.box((0,0,.040),(.31,.095,.03),M['wood'],bev=.008);b.lathe([(.022,.05),(.018,.08),(.030,.12),(.034,.15),(.022,.175),(0,.18)],M['woodd'],None,20);return b.finish('tampon')
def folder(M):
    b=B();b.box((0,0,.012),(.62,.46,.02),M['manila'],bev=.004)
    for i in range(6): b.box((.012*R.uniform(-1,1),.012*R.uniform(-1,1),.024+.004*i),(.585,.425,.0035),M['paper'],(0,0,R.uniform(-.035,.035)),bev=0)
    b.box((0,0,.052),(.62,.46,.006),M['manila'],bev=.002);b.box((-.18,.245,.03),(.18,.05,.012),M['manila'],bev=.004);b.box((0,-.231,.032),(.62,.004,.04),M['manila'],bev=.001)
    b.tube([(-.215,-.215,.057),(-.215,-.10,.057),(-.232,-.10,.057),(-.232,-.205,.057),(-.222,-.205,.057),(-.222,-.115,.057)],.0022,M['chrome'],5);b.box((-.235,-.135,.0565),(.115,.095,.002),M['white'],(0,0,.10),bev=0);b.box((-.235,-.133,.058),(.098,.074,.001),M['foto'],(0,0,.10),bev=0)
    b.tube([(-.31,.02,.057),(0,.024,.0575),(.31,.02,.057)],.003,M['red'],4);return b.finish('carpeta')
for f in(materials,tank,truck,dozer,gun,bicycle,house,blob_tree,tuft,bagwall,crate,folder): setattr(w,f.__name__,f)
w.terrain_mat=mats2.terrain_mat;w.water_mat=mats2.water_mat;w.mat=mats2.mat
