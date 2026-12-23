import bpy,math,random
import numpy as np
import kit
from kit import *
from mats import *
pi=math.pi
def H(x,y):
    x=np.asarray(x,float);y=np.asarray(y,float)
    h=(fbm(x*.045+50,y*.045+50,4)-.5)*2.2*ss(6,40,np.hypot(x+4,y-2))+(fbm(x*.35,y*.35,3,3)-.5)*.16
    rd=np.exp(-((y+9)/2.0)**2);h=h*(1-rd)-.18*rd+(.05*np.sin(y*pi*1.6+1)*rd)
    h=h-3.4*(ss(58,66,y)-ss(93,100,y))+1.6*ss(97,106,y)+3*ss(112,170,y)*fbm(x*.02+9,y*.02,3)*2
    h=h+(16*ss(190,330,y)+14*ss(-60,-160,y)+14*ss(120,260,np.abs(x)))*fbm(x*.012+3,y*.012+8,3)
    tr=np.exp(-((y-103.2)/1.3)**4)*(np.abs(x-34)<24);return h-1.75*tr
def hz(x,y): return float(H(x,y))
def P(x,y,dz=0): return (x,y,hz(x,y)+dz)
def materials():
    m={}
    m['rubber']=mat('rubber','#6f7434','#5a5f2b',rough=.42,scale=1.6,bump=.35,pat='rubber',cav=.9,edge=.5,coat=.35)
    m['seam']=mat('seam','#4a4d22','#3c3f1c',rough=.5,bump=.2);m['rtrack']=mat('rtrack','#3b3c3a','#2b2c2c',rough=.5,bump=.3,coat=.2,edge=.5)
    m['steel']=mat('steel','#5b6130','#474c25',rough=.65,scale=2.5,bump=.3,cav=.95,edge=.6);m['strack']=mat('strack','#4c4640','#6b4a30',rough=.6,metal=.5,scale=5,bump=.4,edge=.7)
    m['white']=mat('white','#f3efe2','#d8d2bf',rough=.6,bump=.1,cav=.3);m['black']=mat('black','#17171c','#0f0f13',rough=.4,cav=0)
    m['red']=mat('red','#d8321f','#a8210f',rough=.4,coat=.4);m['brass']=mat('brass','#d9a441','#a97420',rough=.3,metal=.9)
    m['wood']=mat('wood','#a8703c','#7d4d26',rough=.75,pat='wood',bump=.6,edge=.5);m['woodd']=mat('woodd','#6d4526','#4f301a',rough=.8,pat='wood',bump=.7)
    m['crate']=mat('crate','#77793c','#5d5f2d',rough=.75,pat='wood',bump=.4);m['stone']=mat('stone','#c9b48c','#a78f69',rough=.9,pat='stone',ps=1.9,bump=1.0)
    m['wall']=mat('wall','#a39c92','#7f7a78',rough=.9,pat='stone',ps=2.6,bump=1.1);m['plaster']=mat('plaster','#efe0bd','#d6bf92',rough=.9,bump=.3)
    m['tile']=mat('tile','#b8532d','#8c3a20',rough=.8,scale=6,bump=.4,edge=.5);m['slate']=mat('slate','#4b5a78','#38445f',rough=.7,scale=6,bump=.4,edge=.5)
    m['shut']=mat('shut','#2f7f97','#24667c',rough=.7,pat='wood',bump=.3);m['glass']=mat('glass','#26364f','#1a2538',rough=.1,cav=0,bump=0)
    m['bark']=mat('bark','#7a5a40','#573c2a',rough=.9,pat='wood',bump=1,stretch=(3,3,.3));m['leaf']=mat('leaf','#7da32c','#4c7a1e',rough=.7,scale=1.2,bump=0,cav=0)
    m['leafd']=mat('leafd','#3f7030','#28532a',rough=.7,scale=1.2,bump=0,cav=0);m['grass']=mat('grass','#94a83a','#55761f',rough=.8,scale=.5,bump=0,cav=0)
    m['hay']=mat('hay','#e0b04a','#b9832c',rough=.9,scale=14,bump=.9,stretch=(1,1,6));m['bag']=mat('bag','#d3bd8e','#ad9464',rough=.9,pat='burlap',bump=.5,cav=.9)
    m['grey']=mat('grey','#6a7280','#535a68',rough=.6,scale=3,bump=.25,edge=.6);m['tyre']=mat('tyre','#26262b','#1b1b20',rough=.7,bump=.4)
    m['canvas']=mat('canvas','#9a8a5a','#7d6f44',rough=.9,pat='burlap',ps=4,bump=.25);m['paper']=mat('paper','#f4ead0','#e6d6b0',rough=.8,cav=.3,bump=.05);m['manila']=mat('manila','#dcb878','#c79d58',rough=.8,cav=.4,bump=.1)
    m['lamp']=glow('lamp','#ffb648',9);m['cone']=mat('cone','#23242b','#17181d',rough=.55,bump=.2,edge=.6);m['bmetal']=mat('bmetal','#e0a21e','#b97d12',rough=.55,scale=3,bump=.3,edge=.7)
    m['bike']=mat('bike','#a3202a','#7c141d',rough=.3,coat=.6,cav=.4);m['bike2']=mat('bike2','#1f5f8a','#174766',rough=.3,coat=.6,cav=.4);m['chrome']=mat('chrome','#d8dde6','#aab0bd',rough=.18,metal=1,cav=.4)
    return m
def star(b,o_bvh,m,c,ax,R,sgn):
    pts=[(math.cos(pi/2+k*pi/5)*(R if k%2==0 else R*.42),math.sin(pi/2+k*pi/5)*(R if k%2==0 else R*.42)) for k in range(10)]
    vs=[];fs=[];rings=5
    def pr(u,w):
        o=V(c)+V((u,0,w))+V((0,sgn*3,0));h=o_bvh.ray_cast(o,V((0,-sgn,0)));return tuple(h[0]+V((0,sgn*.012,0))) if h[0] else tuple(V(c)+V((u,0,w)))
    P2=[]
    for i in range(10):
        a=pts[i];d=pts[(i+1)%10]
        for t in (0,.25,.5,.75):P2.append((a[0]+(d[0]-a[0])*t,a[1]+(d[1]-a[1])*t))
    n=len(P2);vs.append(pr(0,0))
    for r in range(1,rings+1): vs+=[pr(u*r/rings,w*r/rings) for u,w in P2]
    fs+=[(0,1+i,1+(i+1)%n) for i in range(n)]
    for r in range(rings-1): fs+=[(1+r*n+i,1+(r+1)*n+i,1+(r+1)*n+(i+1)%n,1+r*n+(i+1)%n) for i in range(n)]
    b.add(vs,fs,m,True)
def tank(M,puff=True,lod=0,name='tank'):
    b=B();e=5 if puff else 11;mt=M['rubber'] if puff else M['steel'];tk=M['rtrack'] if puff else M['strack'];n=14 if not lod else 6;nz=.012 if puff else 0
    b.pillow((0,0,.95),(5.0,1.7,1.0),mt,e,n,noise=nz)
    def up(p):
        f=ss(-.4,.4,p.z);return V((p.x-f*(.75 if p.x>1.4 else 0)*ss(1.2,2.7,p.x)*1.5,p.y*(1-.06*f),p.z))
    b.pillow((-.1,0,1.52),(5.5,2.72,.78),mt,e,n,up,noise=nz)
    b.pillow((2.5,0,.98),(.95,1.75,.95),mt,3.2,n)
    b.pillow((-2.2,0,1.86),(1.3,2.0,.28),mt,e,8)
    b.pillow((.15,0,2.3),(2.55,2.1,1.0),mt,3 if puff else 3.6,n,lambda p:V((p.x*(1-.14*ss(-.3,.5,p.z)),p.y*(1-.2*ss(-.3,.5,p.z)),p.z)),noise=nz)
    b.pillow((1.38,0,2.32),(.55,1.25,.72),mt,4,10);b.pillow((-1.05,0,2.42),(.7,1.2,.5),mt,4,8)
    droop=(lambda t:-.16*t*t) if puff else (lambda t:0)
    r=.15 if puff else .1;b.tube([(1.5+2.75*t,0,2.35+.06*t+droop(t)) for t in np.linspace(0,1,14)],r,mt,16)
    ez=2.41+droop(1);b.cyl((4.0,0,ez+.01),(4.42,0,ez),r*1.35,mt,bev=.04);b.cyl((4.43,0,ez),(4.432,0,ez),r*.75,M['black'])
    b.lathe([(.0,.16),(.22,.16),(.34,.1),(.36,0),(.36,-.1)],mt,Matrix.Translation((-.25,.42,2.78)));b.lathe([(.0,.12),(.2,.12),(.3,.06),(.3,-.1)],mt,Matrix.Translation((.35,-.42,2.76)))
    b.cyl((-.25,.42,2.9),(-.25,.42,3.1),.035,mt);b.tube([(-.6,.42,3.13),(.75,.42,3.16)],.045 if puff else .03,M['seam'] if puff else M['black']);b.box((-.45,.42,3.12),(.5,.12,.14),mt,bev=.04)
    for s in (-1,1):
        pass
        # orugas
        y=s*1.12;path=[]
        L=[(-2.35,.72,.36,1),( 2.35,.78,.36,1)];pts=[]
        for t in np.linspace(pi/2,3*pi/2,12): pts.append((-2.3+math.cos(t)*.42,.72+math.sin(t)*.42))
        for t in np.linspace(0,1,14)[1:-1]: pts.append((-1.75+3.4*t,.12))
        for t in np.linspace(-pi/2,pi/2,12): pts.append((2.25+math.cos(t)*.42,.76+math.sin(t)*.42))
        for t in np.linspace(0,1,14)[1:-1]: pts.append((1.9-3.9*t,1.17-.03*math.sin(t*pi*3)))
        # remuestreo uniforme
        q=np.array(pts+[pts[0]]);d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];np_=46 if not lod else 26;u=np.linspace(0,d[-1],np_+1)[:-1];xs=np.interp(u,d,q[:,0]);zs=np.interp(u,d,q[:,1])
        globals()['TRK']=pts
        for i in range(np_ if puff else 0):
            j=(i+1)%np_;k=i-1;a=math.atan2(zs[j]-zs[k],xs[j]-xs[k]);w=d[-1]/np_
            if puff: b.pillow((xs[i],y,zs[i]),(w*1.08,.56,.17),tk,3.5,4 if not lod else 2,r=(0,-a,0))
            else:
                b.box((xs[i],y,zs[i]),(w*.9,.54,.075),tk,(0,-a,0),bev=.02);b.box((xs[i],y,zs[i]),(w*.25,.56,.13),tk,(0,-a,0),bev=.02)
        for x in np.linspace(-1.75,1.7,6):
            b.pillow((x,y,.42),(.52,.36,.52),mt,2.4,8);b.pillow((x,y+s*.17,.42),(.2,.12,.2),M['seam'],2.4,5)
        for x in (-1.45,0,1.4): b.pillow((x,y+s*.02,.74),(.55,.3,.36),mt,4,6)
        b.pillow((2.25,y,.76),(.66,.34,.66),mt,2.4,8);b.pillow((-2.3,y,.72),(.62,.34,.62),mt,2.4,8)
        if puff:
            b.tube([(x,s*1.375,1.52+.0*x) for x in np.linspace(-2.5,.35,12)],.018,M['seam'],6)
            for x in (-1.5,-.35): b.tube([(x,s*1.355,1.20),(x,s*1.38,1.5),(x,s*1.33,1.74)],.016,M['seam'],6)
    if not puff:
        for y in (-.8,.8): b.box((-1.9,y,2.08),(.9,.45,.28),M['canvas'],bev=.1)
    bv=BVHTree.FromPolygons([V(v) for v in b.v],b.f)
    for s in (-1,1): star(b,bv,M['white'],(.1,0,2.3),0,.36,s);star(b,bv,M['white'],(-1.0,0,1.5),0,.27,s)
    if puff and not lod:
        c=V((.55,-1.375,1.5));b.lathe([(.0,0),(.13,0),(.13,.03),(.085,.045),(.085,.12)],M['brass'],Matrix.Translation(c)@rot(pi/2));b.box((1.38,-1.375,1.44),(.74,.03,.40),M['canvas'],bev=.008);[b.pillow((1.38+q*.33,-1.395,1.44+r*.16),(.035,.02,.035),M['brass'],2,2) for q in(-1,1) for r in(-1,1)];
    return b.finish(name)
def plug(M):
    b=B();b.lathe([(0,.13),(.06,.12),(.075,.07),(.07,0),(.0,0)],M['red']);b.tube([(math.cos(t)*.07,0,.17+math.sin(t)*.07) for t in np.linspace(0,2*pi,14)[:-1]],.014,M['red'],8,True);return b.finish('plug')
def text(txt,m,size,name,ext=.004):
    c=bpy.data.curves.new(name,'FONT');c.body=txt;c.size=size;c.extrude=ext;c.align_x='CENTER';c.align_y='CENTER'
    import os
    f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ArchivoBlack-Regular.ttf')
    if os.path.exists(f): c.font=bpy.data.fonts.load(f,check_existing=True)
    c.materials.append(m);o=bpy.data.objects.new(name,c);bpy.context.scene.collection.objects.link(o);return o
def flat_keys(o):
    o.shape_key_add(name='B');k=o.shape_key_add(name='flat');n=len(o.data.vertices);c=np.zeros(n*3);o.data.vertices.foreach_get('co',c);c=c.reshape(-1,3)
    z=.05+c[:,2]*.10+.16*fbm(c[:,0]*1.1+20,c[:,1]*1.1+20,3)*ss(0,2.4,c[:,2])+.10*np.sin(c[:,0]*3+c[:,1]*2)*ss(.4,2,c[:,2])
    f=np.stack([c[:,0]*1.03+.15*np.sin(c[:,1]*3),c[:,1]*1.16+.12*np.sin(c[:,0]*2.2)-.25*ss(2,3,c[:,2]),np.maximum(z,.02)],1);k.data.foreach_set('co',f.ravel());return o
def wheel(b,c,r,w,M,spokes=0,hub='steel'):
    T=Matrix.Translation(c)@rot(pi/2)
    if spokes:
        b.lathe([(r-.07,-w/2),(r,-w/2),(r,w/2),(r-.07,w/2),(r-.07,-w/2)],M['strack'],T,36,False)
        for k in range(spokes):
            a=2*pi*k/spokes;b.cyl(V(c)+V((math.cos(a)*.08,0,math.sin(a)*.08)),V(c)+V((math.cos(a)*(r-.05),0,math.sin(a)*(r-.05))),.035,M['woodd'],seg=8)
        b.cyl(V(c)+V((0,-w*.9,0)),V(c)+V((0,w*.9,0)),.12,M['strack'],bev=.02)
    else:
        b.lathe([(r*.55,-w/2),(r*.9,-w/2),(r,-w*.3),(r,w*.3),(r*.9,w/2),(r*.55,w/2)],M['tyre'],T);b.lathe([(0,w*.35),(r*.2,w*.4),(r*.35,w*.25),(r*.56,w*.45)],M[hub],T);b.lathe([(0,-w*.35),(r*.2,-w*.4),(r*.35,-w*.25),(r*.56,-w*.45)],M[hub],T)
        if kit.STAGE>1:
            for k in range(22):
                a=2*pi*k/22;b.box(V(c)+V((math.cos(a)*r,0,math.sin(a)*r)),(.05,w*.85,.07),M['tyre'],(0,-a,0),bev=.01)
def truck(M):
    """Camion con altavoces. Devuelve cuerpo y conos."""
    b=B();G=M['steel'];b.box((0,0,.85),(6.0,1.0,.25),M['black']);b.pillow((2.35,0,1.45),(1.6,1.35,.95),G,7,8,lambda p:V((p.x,p.y*(1-.1*ss(-.4,.5,p.z)),p.z-.08*ss(-.8,.8,p.x))))
    for s in (-1,1):
        b.pillow((2.45,s*.95,1.25),(1.45,.5,.3),G,3,8,lambda p:V((p.x,p.y,p.z-.45*(abs(p.x)/.72)**2)));b.lathe([(0,.1),(.13,.08),(.16,0),(.1,-.12)],M['white'],Matrix.Translation((3.2,s*.72,1.55))@rot(0,pi/2))
        wheel(b,(2.45,s*.95,.52),.52,.3,M);wheel(b,(-1.0,s*.9,.52),.52,.42,M);wheel(b,(-2.15,s*.9,.52),.52,.42,M);b.box((1.1,s*.82,1.35),(1.1,.06,.8),G,bev=.03)
        b.box((-1.3,s*1.1,1.75),(3.6,.08,.7),M['crate'],bev=.02);
        for x in np.linspace(-2.9,.3,5): b.box((x,s*1.16,1.75),(.1,.08,.8),G,bev=.02)
    for k in range(7): b.box((3.17,-.42+.14*k,1.45),(.06,.045,.62),M['black'],bev=.01)
    b.box((3.4,0,.85),(.14,2.1,.24),G,bev=.05);b.box((1.1,0,2.35),(1.25,1.75,.08),M['canvas'],bev=.03);b.box((1.62,0,2.0),(.05,1.6,.55),M['glass'],(0,-.12,0),bev=.01)
    for y in (-.8,0,.8): b.box((1.64,y,2.0),(.07,.06,.62),G,(0,-.12,0),bev=.015)
    b.box((.95,0,1.35),(.8,1.6,.2),M['canvas'],bev=.08);b.box((-1.3,0,1.35),(3.7,2.2,.1),M['wood'],bev=.02)
    b.box((-.15,0,1.75),(.6,1.5,.7),M['crate'],bev=.04)
    for k in range(4): b.cyl((-.47,-.5+.33*k,1.9),(-.52,-.5+.33*k,1.9),.07,M['brass'])
    body=b.finish('truck');hs=[]
    for i,(y,z,s) in enumerate(((-.55,2.15,1),(.55,2.15,1),(-.55,3.12,1),(.55,3.12,1))):
        q=B();q.box((0,0,0),(.55,1.02,.92),M['steel'],bev=.05)
        q.lathe([(.44,.62),(.47,.60),(.45,.52),(.30,.24),(.12,.05),(.09,.0),(0,-.0)],M['cone'],rot(0,-pi/2)@Matrix.Translation((0,0,-.08)),36);q.lathe([(0,.2),(.08,.17),(.11,.08),(.11,.0)],M['brass'],rot(0,-pi/2),20)
        for a in range(8):
            t=2*pi*a/8+.4;q.cyl((-.28,math.cos(t)*.47,math.sin(t)*.42),(-.3,math.cos(t)*.47,math.sin(t)*.42),.022,M['chrome'],seg=8)
        h=q.finish('horn');h.location=(-2.3,y,z);h.parent=body;hs.append(h)
    return body,hs
def dozer(M):
    b=B();Y=M['bmetal'];b.pillow((.5,0,1.35),(1.9,.95,.85),Y,8,8);b.box((-.8,0,1.1),(1.2,1.1,.5),Y,bev=.06);b.box((-1.0,0,1.5),(.7,.8,.18),M['black'],bev=.06);b.box((-1.35,0,1.85),(.14,.8,.6),M['black'],bev=.05);b.cyl((.6,.2,1.7),(.6,.2,2.5),.07,M['black']);b.cyl((.6,.2,2.45),(.45,.2,2.62),.075,M['black'])
    for k in range(6): b.box((1.46,-.3+.12*k,1.35),(.05,.05,.65),M['black'],bev=.01)
    for s in (-1,1):
        y=s*.85;q=[(-1.2+math.cos(t)*.42,.5+math.sin(t)*.42) for t in np.linspace(pi/2,3*pi/2,9)]+[(x,.08) for x in np.linspace(-1,1,10)[1:-1]]+[(1.2+math.cos(t)*.42,.5+math.sin(t)*.42) for t in np.linspace(-pi/2,pi/2,9)]+[(x,.92) for x in np.linspace(1,-1,10)[1:-1]]
        for i,(x,z) in enumerate(q):
            a=q[i-1];c=q[(i+1)%len(q)];b.box((x,y,z),(.27,.48,.08),M['strack'],(0,-math.atan2(c[1]-a[1],c[0]-a[0]),0),bev=.02)
        for x in (-1.2,-.4,.4,1.2): b.cyl((x,y-.2,.45),(x,y+.2,.45),.3 if abs(x)>1 else .22,Y,bev=.03)
        b.box((.9,s*1.2,.55),(2.4,.12,.18),Y,bev=.03);b.cyl((.9,s*.55,1.4),(2.0,s*.75,.8),.05,M['chrome'])
    n=9
    for i in range(n):
        t=i/(n-1);a=(t-.5)*1.3;b.box((2.2+.35*(1-math.cos(a))*1.6,0,.15+1.05*t),(.09,2.9,.16),Y,(0,a,0),bev=.02)
    return b.finish('dozer')
def gun(M):
    b=B();G=M['grey'];b.cyl((0,-.75,.62),(0,.75,.62),.07,M['strack']);[wheel(b,(0,s*.78,.62),.62,.14,M,12) for s in (-1,1)]
    b.box((.25,0,1.05),(.07,1.5,1.0),G,(0,-.18,0),bev=.03)
    for s in (-1,1):
        b.cyl((-.1,s*.2,.6),(-2.7,s*.7,.12),.08,G,.06);b.box((-2.75,s*.7,.1),(.15,.4,.3),G,bev=.03)
        for z in (.75,1.35): b.cyl((.19,s*.6,z),(.32,s*.6,z),.03,M['chrome'],seg=8)
    b.cyl((-.8,0,.95),(.5,0,1.16),.16,G,bev=.02);b.cyl((.5,0,1.16),(2.6,0,1.5),.1,G,.075);b.cyl((2.5,0,1.485),(2.85,0,1.54),.13,G,bev=.03);b.cyl((-.3,0,.83),(1.2,0,1.08),.07,M['strack']);b.box((-.85,0,.94),(.35,.36,.36),G,bev=.05);b.cyl((2.85,0,1.54),(2.86,0,1.541),.07,M['black']);return b.finish('gun')
def bicycle(M,k='bike'):
    b=B();F=M[k];R=.36
    for x in (-.55,.55):
        b.tube([(x+math.cos(t)*R,0,R+math.sin(t)*R) for t in np.linspace(0,2*pi,41)[:-1]],.028,M['tyre'],8,True);b.tube([(x+math.cos(t)*(R-.035),0,R+math.sin(t)*(R-.035)) for t in np.linspace(0,2*pi,33)[:-1]],.012,M['chrome'],6,True)
        for a in range(14): b.cyl((x,0,R),(x+math.cos(a*2*pi/14)*(R-.03),0,R+math.sin(a*2*pi/14)*(R-.03)),.004,M['chrome'],seg=4,cap=False)
        b.cyl((x,-.05,R),(x,.05,R),.03,M['chrome']);b.tube([(x+math.cos(t)*(R+.05),0,R+math.sin(t)*(R+.05)) for t in np.linspace(.3,2.9,14)],.02,F,6)
    A=(-.55,0,R);Bb=(-.08,0,.34);S=(-.22,0,.82);T=(.36,0,.86);D=(.40,0,.72);W=(.55,0,R)
    for p,q in ((A,Bb),(A,S),(S,Bb),(S,T),(Bb,D),(T,D),(D,W)): b.cyl(p,q,.02,F,seg=10)
    b.cyl(T,(.33,0,1.0),.018,M['chrome']);b.tube([(.2,-.26,1.0),(.3,-.2,1.02),(.34,0,1.02),(.3,.2,1.02),(.2,.26,1.0)],.017,M['chrome'],8);b.cyl(S,(-.25,0,.93),.018,M['chrome']);b.pillow((-.28,0,.96),(.3,.18,.09),M['woodd'],3,6)
    b.cyl((-.08,-.05,.34),(-.08,.05,.34),.09,M['chrome']);b.box((.62,0,.86),(.24,.34,.2),M['hay'],bev=.03);
    b.cyl((.55,.0,.99),(.75,.06,1.03),.035,M['manila']);b.cyl((.58,-.08,.99),(.78,-.04,1.05),.035,M['manila'])
    return b.finish('bici')
def house(M,w=9,d=6,h=4.2,roof='tile',wall='stone',barn=False):
    b=B();W=M[wall];b.box((0,0,h/2-.3),(w,d,h+.6),W,bev=.06);rh=d*.55
    for s in (-1,1): b.add([(s*w/2,-d/2,h),(s*w/2,d/2,h),(s*w/2,0,h+rh)],[(0,1,2)],W)
    b.box((0,0,h+.02),(w+.1,d+.1,.12),M['woodd'],bev=.02);L=math.hypot(d/2+.45,rh*(d/2+.45)/(d/2));a=math.atan2(rh,d/2)
    rows=9 if kit.STAGE>1 else 1;cols=int(w*2.6) if kit.STAGE>1 else 1
    for s in (-1,1):
        for i in range(rows):
            t=(i+.5)/rows;y=s*(d/2+.45)*(1-t);z=h+rh*(1-abs(y)/(d/2))+.1
            for j in range(cols):
                x=-w/2-.35+(j+.5)*(w+.7)/cols;b.box((x,y+random.uniform(-.03,.03),z+random.uniform(-.015,.025)),((w+.7)/cols*.97,L/rows*1.25,.07),M[roof],(-s*(a-.075),0,random.uniform(-.02,.02)),bev=.02,seg=1)
    b.box((0,0,h+rh+.17),(w+.8,.3,.16),M[roof],bev=.05)
    if not barn:
        for x in (-w/2+.7,): b.box((x,0,h+rh+.3),(.9,.7,1.5),W,bev=.04);b.cyl((x,0,h+rh+1.0),(x,0,h+rh+1.4),.17,M['tile'])
    def win(x,z,s=-1,ww=.85,wh=1.1):
        y=s*d/2;b.box((x,y,z),(ww+.24,.2,wh+.24),M['plaster'],bev=.03);b.box((x,y+s*.08,z),(ww,.1,wh),M['glass'],bev=.01)
        b.box((x,y+s*.14,z),(.06,.05,wh),M['white'],bev=.01);b.box((x,y+s*.14,z+.1),(ww,.05,.06),M['white'],bev=.01);b.box((x,y+s*.14,z-wh/2-.12),(ww+.4,.28,.1),M['plaster'],bev=.02)
        for q in (-1,1):
            b.box((x+q*(ww/2+.33),y+s*.13,z),(.44,.07,wh+.1),M['shut'],bev=.02)
            for k in (-.3,.3): b.box((x+q*(ww/2+.33),y+s*.18,z+k),(.44,.05,.09),M['shut'],bev=.01)
    if barn:
        b.box((0,-d/2-.05,1.6),(2.9,.16,3.2),M['woodd'],bev=.03);b.box((0,-d/2-.14,1.6),(.12,.06,3.2),M['black'])
        for x in np.linspace(-w/2+.2,w/2-.2,6):
            b.box((x,-d/2-.03,h/2),(.22,.14,h),M['woodd'],bev=.02);b.box((x,d/2+.03,h/2),(.22,.14,h),M['woodd'],bev=.02)
        for z in (h*.55,h-.15): b.box((0,-d/2-.03,z),(w,.14,.2),M['woodd'],bev=.02)
    else:
        b.box((.4,-d/2,1.05),(1.35,.22,2.3),M['plaster'],bev=.03);b.box((.4,-d/2-.09,1.0),(1.05,.1,2.05),M['shut'],bev=.02);b.pillow((.75,-d/2-.17,1.0),(.09,.09,.09),M['brass'],2,3);b.box((.4,-d/2-.5,-.02),(1.7,.8,.22),M['wall'],bev=.05)
        for x in (-w*.32,w*.34): win(x,1.45)
        for x in (-w*.32,.4,w*.34): win(x,3.3,wh=.95)
        for x in (-w*.3,w*.3): win(x,1.6,1)
    return b.finish('casa')
def church(M):
    b=B();b.box((0,0,4),(14,7,8),M['stone'],bev=.05);b.box((9,0,9),(5,5,18),M['stone'],bev=.08);b.lathe([(4,18),(1.6,24),(0,33)],M['slate'],Matrix.Translation((9,0,0))@rot(0,0,pi/4),4,False)
    for s in (-1,1): b.box((0,s*2.1,9.5),(14.6,5.4,.3),M['slate'],(s*-.75,0,0),bev=.03)
    for z in (5,13): b.box((9,-2.5,z),(1.1,.2,2.4),M['glass'],bev=.05)
    for x in (-5,-1.7,1.7,5): b.box((x,-3.5,4.5),(1,.2,3),M['glass'],bev=.05)
    return b.finish('iglesia')
def blob_tree(M,leafo,h=6,r=2.4,poplar=False,k='leaf'):
    b=B();b.tube([(0,0,-.3),(.05,0,h*.3),(-.08,.05,h*.6)],.24 if not poplar else .2,M['bark'],10,rf=lambda t:1.25-.7*t)
    o=[]
    if poplar: cl=[(math.sin(i*2.1)*.35,math.cos(i*2.7)*.35,h*.2+i*h*.085,(r*.62)*math.sin(pi*(i+1.8)/12.5)+.3) for i in range(10)]
    else:
        cl=[(math.cos(i*2.4)*r*.6,math.sin(i*2.4)*r*.6,h*.62+((i*7)%5-2)*r*.16,r*random.uniform(.5,.66)) for i in range(8)]+[(0,0,h*.62+r*.62,r*.62),(0,0,h*.62,r*.8)]
        for i in range(4): b.tube([(0,0,h*.35),(cl[i][0]*.6,cl[i][1]*.6,cl[i][2])],.09,M['bark'],7,rf=lambda t:1-.6*t)
    L=[]
    for x,y,z,q in cl:
        b.pillow((x,y,z),(q*1.75,q*1.75,q*1.55),M[k],2.1,8,noise=.05)
        if kit.STAGE>1:
            for i in range(int(190*q)):
                u=V((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized();L.append((V((x,y,z))+u*q*random.uniform(.78,.98),u,random.uniform(.2,.42)))
    vs=[];fs=[]
    for p,u,s in L:
        t=u.cross(V((random.random(),random.random(),random.random()))).normalized();w=u.cross(t);n=u*.35*s;o0=len(vs)
        vs+=[tuple(p-t*s*.6),tuple(p+w*s*.42+n),tuple(p+t*s*.8+n*1.6),tuple(p-w*s*.42+n)];fs.append((o0,o0+1,o0+2,o0+3))
    if vs:b.add(vs,fs,M[k],False)
    return b.finish('arbol')
def tuft(M,n=13,h=1,s=0):
    random.seed(s);b=B();vs=[];fs=[]
    for i in range(n):
        a=random.random()*6.28;r=random.random()*.32;x,y=math.cos(a)*r,math.sin(a)*r;w=random.uniform(.03,.055);L=random.uniform(.45,1)*h;lx,ly=math.cos(a)*L*.42,math.sin(a)*L*.42;px,py=-math.sin(a)*w,math.cos(a)*w;o=len(vs)
        vs+=[(x-px,y-py,-.05),(x+px,y+py,-.05),(x+lx*.35+px*.8,y+ly*.35+py*.8,L*.6),(x+lx*.35-px*.8,y+ly*.35-py*.8,L*.6),(x+lx,y+ly,L)];fs+=[(o,o+1,o+2,o+3),(o+3,o+2,o+4)]
    b.add(vs,fs,M['grass'],True);return b.finish('mata')
def bagwall(b,M,pts,rows,sz=(.62,.34,.24),mat='bag'):
    d=0
    for r in range(rows):
        for (a,c) in zip(pts[:-1],pts[1:]):
            a=V(a);c=V(c);L=(c-a).length;n=max(1,int(L/(sz[0]*.93)));an=math.atan2(c.y-a.y,c.x-a.x)
            for i in range(n):
                p=a.lerp(c,(i+.5*(1+(r%2)*.8))/n);b.pillow((p.x,p.y+random.uniform(-.03,.03),p.z+sz[2]*.84*(r+.5)),(sz[0]*1.06,sz[1]*1.1,sz[2]*1.1),M[mat],3,7 if kit.STAGE>1 else 2,r=(random.uniform(-.06,.06),random.uniform(-.07,.07),an+random.uniform(-.08,.08)),noise=.02)
def crate(b,M,c,s=(.9,.6,.5),rz=0,m='crate'):
    T=b.M;b.M=T@Matrix.Translation(c)@rot(0,0,rz);b.box((0,0,s[2]/2),(s[0]*.96,s[1]*.94,s[2]*.96),M[m],bev=.01)
    for z in (.07,s[2]-.07):
        for q in (-1,1): b.box((0,q*s[1]/2,z),(s[0],.05,.11),M['woodd'],bev=.012);b.box((q*s[0]/2,0,z),(.05,s[1],.11),M['woodd'],bev=.012)
    for q in (-1,1): b.box((q*s[0]*.42,-s[1]/2-.005,s[2]/2),(.1,.05,s[2]),M['woodd'],bev=.012)
    b.M=T
def lantern(M):
    b=B();b.lathe([(0,0),(.11,0),(.12,.04),(.07,.07)],M['strack']);b.lathe([(.06,.07),(.085,.14),(.06,.25)],M['lamp']);b.lathe([(.07,.25),(.09,.27),(.03,.34),(0,.34)],M['strack']);b.tube([(math.cos(t)*.1,0,.27+math.sin(t)*.16) for t in np.linspace(0,pi,10)],.008,M['strack'],6)
    for a in range(4): b.cyl((math.cos(a*pi/2)*.09,math.sin(a*pi/2)*.09,.05),(math.cos(a*pi/2)*.09,math.sin(a*pi/2)*.09,.27),.007,M['strack'],seg=6)
    return b.finish('farol')
def terrain(M):
    def ax(a,b,lo,hi,d,g=1.09):
        c=list(np.arange(lo,hi,d));s=d;x=hi
        while x<b:c.append(x);s=min(s*g,9);x+=s
        x=lo;s=d
        while x>a:s=min(s*g,9);x-=s;c.append(x)
        return np.array(sorted(c))
    q=.2 if kit.STAGE>1 else 1.5
    xs=ax(-330,300,-24,54,q);ys=ax(-190,400,-15,36,q);(xs,ys)=(np.unique(np.r_[xs[(xs<-176)|(xs>-126)],np.arange(-176,-125.9,.5)]),np.unique(np.r_[ys[(ys<53)|((ys>67)&(ys<90))|(ys>108)],np.arange(53,67,.5),np.arange(90,108,.4)])) if kit.STAGE>1 else (xs,ys);X,Y=np.meshgrid(xs,ys);Z=H(X,Y)
    if kit.STAGE>1: Z=Z+(fbm(X*1.7,Y*1.7,3,11)-.5)*.10*ss(3,1,np.abs(Y+9)*0+1)
    nx,ny=len(xs),len(ys);v=np.stack([X,Y,Z],-1).reshape(-1,3);i=np.arange(nx*ny).reshape(ny,nx);f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    me=bpy.data.meshes.new('suelo');me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel());me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,4));me.update()
    me.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
    x,y=v[:,0],v[:,1];hero=np.exp(-(np.hypot(x/1.5,y)/3.6)**4);art=np.exp(-(np.hypot((x+13)/1.4,(y-4))/3.6)**4)
    road=np.clip(np.exp(-((y+9)/2.1)**4)+.62*hero+.6*art+.55*np.exp(-((y+2)/2)**4)*(x>12)*(x<62)+np.exp(-((y-103)/3.2)**4)*(np.abs(x-34)<28)+.9*np.exp(-((x+150)/4)**4),0,1)
    mud=np.clip(np.exp(-((np.abs(y+9)-.95)/.32)**2)*.8*(fbm(x*.3,y*.3,3,5)>.42)+np.exp(-((y-61)/4)**2)*.7+np.exp(-((y-97)/3)**2)*.6,0,1);sand=np.exp(-((y-62)/5)**2)*.8+np.exp(-((y-97)/4)**2)*.7
    a=me.attributes.new('mask','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.stack([road,mud,sand,np.ones_like(x)],1).ravel().astype('f'))
    me.materials.append(M['terrain']);o=bpy.data.objects.new('suelo',me);bpy.context.scene.collection.objects.link(o);return o
def folder(M):
    b=B();b.box((0,0,.012),(.62,.46,.02),M['manila'],bev=.006);b.box((.02,.015,.03),(.58,.42,.012),M['paper'],(0,0,.03),bev=.002);b.box((0,0,.046),(.62,.46,.01),M['manila'],bev=.004);b.box((-.18,.245,.03),(.18,.05,.02),M['manila'],bev=.008);return b.finish('carpeta')
def build():
    random.seed(3);W={};M=materials();M['terrain']=terrain_mat();M['water']=water_mat();W['M']=M;C=bpy.context.scene.collection
    W['ground']=terrain(M)
    b=B();b.add([(-330,55,-1.5),(300,55,-1.5),(300,102,-1.5),(-330,102,-1.5)],[(0,1,2,3)],M['water']);W['water']=b.finish('rio')
    W['tank']=tank(M);W['plug']=plug(M);W['plug'].parent=W['tank'];W['plug'].location=(.55,-1.44,1.5);W['plug'].rotation_euler=(pi/2,0,0)
    l=text('93 LBS',M['black'],.19,'peso',.0008);l.parent=W['tank'];l.location=(1.38,-1.392,1.44);l.rotation_euler=(pi/2,0,0)
    b=B();b.box((0,0,-.23),(.84,.035,.48),M['tarp'],bev=.012);b.tube([(-.42,-.012,0),(0,-.02,.008),(.42,-.012,0)],.014,M['rope'],6);[b.tube([(q*.34,-.02,-.42),(q*.34,-.03,-.50),(q*.32,-.02,-.55)],.010,M['rope'],5) for q in(-1,1)];W['flap']=b.finish('solapa');W['flap'].parent=W['tank'];W['flap'].location=(1.38,-1.405,1.67)
    for tx,x,z,sz in(('U.S.A.',-2.02,1.66,.115),('3017492',-2.02,1.53,.105)):
        l2=text(tx,M['white'],sz,'mat',.0006);l2.parent=W['tank'];l2.location=(x,-1.372,z);l2.rotation_euler=(pi/2,0,0)
    W['ptank']=inst(W['tank'],P(-13,5),rz=-.35,name='tpint')
    lo=tank(M,True,1,'tanklo');flat_keys(lo);rows=[];d2=lo.data.copy()
    for j,y in enumerate((5,15,25,36)):
        for i in range(5):
            o=bpy.data.objects.new('fila',lo.data if (j,i)!=(0,0) else lo.data);o=lo if (j,i)==(0,0) else o
            if o is not lo: o.data=lo.data.copy() if j<2 else d2;C.objects.link(o)
            o.location=P(19+i*8.6+(j%2)*2,y,-.03);o.rotation_euler[2]=pi/2+random.uniform(-.08,.08);rows.append(o)
    W['rows']=rows
    rt=tank(M,False,0,'treal');W['real']=[rt]+[inst(rt,(0,0,0),name='treal') for _ in range(5)];W['rph']=[]
    import world2
    for ph in range(4):
        c=B()
        for s in(-1,1):
            d=world2.pads(M,TRK,s*1.12,.54,M['strack'],ph/4,58,.92,.07);k=len(c.v);c.v+=d.v;c.f+=[tuple(i+k for i in f) for f in d.f];c.m+=d.m;c.sm+=d.sm;c.mats=d.mats
        W['rph'].append(c.finish('orugaR%d'%ph))
    W['rtr']=[]
    for o in W['real']: t=bpy.data.objects.new('orugaR',W['rph'][0].data);C.objects.link(t);t.parent=o;W['rtr'].append(t)
    for o in W['rph']: o.hide_render=True;o.location=(0,-520,0)
    W['truck'],W['horns']=truck(M);W['truck'].location=P(40,-1);W['truck'].rotation_euler[2]=-pi/2-.12
    W['dozer']=dozer(M);W['guns']=[gun(M)];W['guns']+=[inst(W['guns'][0],(0,0,0)) for _ in range(3)]
    for k,o in enumerate(W['guns']): o.location=P(24.5+k*7.2,106.2,0);o.rotation_euler[2]=-pi/2
    W['bikes']=[bicycle(M),bicycle(M,'bike2')]
    h=house(M);h.location=P(-21,19);h.rotation_euler[2]=.35;q=house(M,11,7,4.6,'tile','plaster',True);q.location=P(-37,9);q.rotation_euler[2]=.9
    h2=inst(h,P(70,-32),2.9);W['houses']=[h,q,h2]
    vil=house(M,8,6,4,'slate','plaster');vil.location=P(-60,150)
    for i in range(22): inst(vil if i%2 else h,P((-112+i*11.5+random.uniform(-3,3)),(136 if i%3==0 else 156 if i%3==1 else 190)+random.uniform(-3,3)),random.uniform(-.6,.6)+(0 if i%3 else 1.5),random.uniform(.9,1.3))
    ch=church(M);ch.location=P(12,174);ch.scale=(1.15,)*3
    # arboles
    T=[blob_tree(M,None,6.5,2.5),blob_tree(M,None,5.2,2.1,k='leafd'),blob_tree(M,None,13,2.6,True,'leafd'),blob_tree(M,None,11,2.4,True)]
    for t in T:t.location=(0,-400,0)
    for i in range(16): inst(T[2+i%2],P(-78+i*10.5,-17.5+random.uniform(-.6,.6)),random.random()*6,random.uniform(.85,1.15))
    for x,y,k,s in ((-29,27,0,1.1),(-12.5,25,1,1),(-31,-1,1,1.0),(-8,38,0,1.2),(5,46,1,1.1),(-24,41,0,1.3),(14,52,0,1),(-46,24,0,1.3),(-52,-3,1,1.2),(66,20,0,1.2),(72,6,1,1.1),(66,38,0,1.3),(84,-20,0,1.2),(76,48,1,1.2)): inst(T[k],P(x,y),random.random()*6,s)
    for i in range(230):
        x=random.uniform(-210,190);y=random.uniform(124,300) if i%4 else random.uniform(-130,-32)
        if abs(x-12)<16 and 150<y<186: continue
        if abs(x+150)<9: continue
        inst(T[random.randrange(4)],P(x,y),random.random()*6,random.uniform(.8,1.45))
    for i in range(26): inst(T[(i*7)%4],P(-262+i*8.5+random.uniform(-2,2),128+random.uniform(-3,9)) if abs(-262+i*8.5+150)>9 else P(-300,150),random.random()*6,random.uniform(.6,1.1))
    for i in range(24): inst(T[i%2],P(-215+i*17+random.uniform(-4,4),50+random.uniform(-3,3)) if abs(-215+i*17-34)>26 and abs(-215+i*17+150)>14 else P(-270,40+i*3),random.random()*6,random.uniform(.7,1.1))
    # muro del camino, vallas, postes
    b=B()
    for x in np.arange(-60,62,.62 if kit.STAGE>1 else 4):
        if -4<x<-1:continue
        for r in range(4):
            b.pillow((x+(r%2)*.3+random.uniform(-.05,.05),-13+random.uniform(-.05,.05),hz(x,-13)+.10+r*.23),((.66 if kit.STAGE>1 else 4)*random.uniform(.75,1.15),.5,random.uniform(.22,.33)),M['wall'],3.2,5,noise=.10,r=(0,random.uniform(-.06,.06),random.uniform(-.06,.06)))
    b.finish('muro');b=B()
    for i in range(15):
        x=-58+i*2.4;z=hz(x,-5.6);b.cyl((x,-5.6,z-.3),(x,-5.6,z+1.05),.07,M['woodd'],bev=.02)
        if i<14:
            for dz in (.45,.85): b.box((x+1.2,-5.63,(hz(x+1.2,-5.6))+dz),(2.5,.05,.13),M['wood'],(random.uniform(-.05,.05),random.uniform(-.03,.03),0),bev=.012)
    for i in range(12):
        x=-90+i*17;z=hz(x,-14.6);b.cyl((x,-14.6,z-.3),(x,-14.6,z+7),.11,M['woodd'],.08);b.box((x,-14.6,z+6.6),(.1,1.5,.12),M['woodd'],bev=.02)
        for s in (-.6,.6):
            b.cyl((x,-14.6+s,z+6.66),(x,-14.6+s,z+6.85),.045,M['white'],seg=8)
            if i<11:
                z2=hz(x+17,-14.6);b.tube([(x+17*t,-14.6+s,z+6.85+(z2-z)*t-1.0*4*t*(1-t)*.6) for t in np.linspace(0,1,12)],.012,M['black'],4)
    b.finish('postes');b=B()
    for x,y,s in ((-29,13,1),(-27,11.3,.8),(-43,17,1.2)):
        z=hz(x,y);b.lathe([(1.25*s,0),(1.45*s,.7*s),(1.3*s,1.6*s),(.75*s,2.5*s),(.12,3.1*s),(0,3.15*s)],M['hay'],Matrix.Translation((x,y,z)),28)
        rn_=np.random.RandomState(int(x*-7));vs=[];fs=[]
        for i in range(2600):
            t=rn_.rand();zz=3.1*s*t;q=np.interp(t,[0,.23,.52,.8,1],[1.25*s,1.45*s,1.3*s,.75*s,.1]);a=rn_.rand()*6.28;c=(x+math.cos(a)*q,y+math.sin(a)*q,z+zz);dx,dy,dz=rn_.normal(size=3)*.16;k=len(vs);vs+=[(c[0]-dx,c[1]-dy,c[2]-dz),(c[0]+dx+math.cos(a)*.1,c[1]+dy+math.sin(a)*.1,c[2]+dz-.05),(c[0]+dx+.012,c[1]+dy+.012,c[2]+dz)];fs.append((k,k+1,k+2))
        b.add(vs,fs,M['hay'])
    # atrezo del rodaje
    for x,y,rz,s in ((-3.9,3.4,.3,(1.1,.7,.55)),(-4.0,3.5,.5,(.8,.6,.45)),(4.9,2.9,-.4,(1.0,.6,.5)),(-16.8,1.2,.2,(1,.7,.55)),(-7.6,5.6,.6,(.9,.6,.45)),(14.6,2.0,.2,(1.1,.7,.6)),(14.8,2.1,-.2,(.8,.55,.45)),(37.0,-4.6,.3,(1,.7,.55)),(43.6,-3.5,-.3,(1,.7,.55))):
        z=hz(x,y)+(.55 if (x,y) in ((-4.0,3.5),) else .6 if (x,y)==(14.8,2.1) else 0);crate(b,M,(x,y,z),s,rz)
    import world2
    for x,y in ((-3.0,4.2),(-2.6,4.35),(-8.5,5.7),(-8.1,5.9),(-7.9,5.5),(15.6,2.7),(16.1,2.5),(36.4,-3.4),(36.0,-3.2),(12.9,3.0)): world2.jerry(b,M,(x,y,hz(x,y)-.01),random.uniform(-.6,.6))
    for x,y,k in ((-11.9,1.75,'white'),(-12.3,1.95,'pred'),(-11.6,2.0,'rubber'),(-15.9,1.9,'white'),(-15.55,1.7,'steel')):
        z=hz(x,y)-.01;T=Matrix.Translation((x,y,z));b.lathe([(0,0),(.12,0),(.135,.27),(.142,.28),(.128,.28),(.122,.20),(0,.20)],M['iron'],T,24);b.lathe([(0,.215),(.123,.215)],M[k],T,24);b.tube([(x+.137*math.cos(t),y+.02*math.sin(t),z+.26+.13*math.sin(t)) for t in np.linspace(0,pi,12)],.006,M['strack'],5)
        for q in range(5): a=random.random()*6.28;l=random.uniform(.05,.17);b.box((x+math.cos(a)*.140,y+math.sin(a)*.140,z+.27-l/2),(.012,.035,l),M[k],(0,0,a),bev=.005,seg=1)
    for x,y,r0,h0,k in((-5.6,6.2,.29,.88,'steel'),(-6.3,6.6,.29,.88,'rust'),(13.6,3.6,.29,.88,'steel'),(44.6,-4.4,.29,.88,'rust')):
        T=Matrix.Translation((x,y,hz(x,y)-.02));b.lathe([(0,.02),(r0-.02,0),(r0,.02),(r0,.28),(r0+.018,.30),(r0,.32),(r0,.58),(r0+.018,.60),(r0,.62),(r0,h0-.02),(r0-.02,h0),(r0-.03,h0-.03),(0,h0-.03)],M[k],T,30);b.cyl((x+.14,y,hz(x,y)+h0-.05),(x+.14,y,hz(x,y)+h0),.04,M['iron'],seg=12)
    # tienda de lona y red
    for x,y,rz in((-4.5,16.5,.25),(3.5,18.5,-.1),(11,17.5,.1)):
        T=b.M;b.M=Matrix.Translation(P(x,y))@rot(0,0,rz);nx,ny=16,14;vs=[];fs=[]
        for i in range(nx+1):
            for q in range(ny+1): u=q/ny*2-1;xx=-2.4+4.8*i/nx;sg=.10*math.sin(pi*i/nx)*(1-abs(u))+.05*math.sin(i*1.9)*abs(u)*(1-abs(u));vs.append((xx,u*1.75,2.35*(1-abs(u)**1.08)-sg+.02))
        fs=[(i*(ny+1)+q,i*(ny+1)+q+1,(i+1)*(ny+1)+q+1,(i+1)*(ny+1)+q) for i in range(nx) for q in range(ny)];b.add(vs,fs,M['tarp'],True)
        b.add([(2.36,-1.7,0),(2.36,-.35,0),(2.36,-.05,2.25)],[(0,1,2)],M['tarp']);b.add([(2.36,1.7,0),(2.36,.35,0),(2.36,.05,2.25)],[(0,1,2)],M['tarp']);b.add([(-2.36,-1.7,0),(-2.36,1.7,0),(-2.36,0,2.28)],[(0,1,2)],M['tarp']);b.add([(2.1,-1.6,0),(2.1,1.6,0),(2.1,0,2.2)],[(0,1,2)],M['soot'])
        for sx in(-1,1):
            b.cyl((sx*2.4,0,0),(sx*2.4,0,2.5),.035,M['woodd'])
            for sy in(-1,1): b.tube([(sx*2.4,sy*.05,2.4),(sx*3.1,sy*2.3,.05)],.010,M['rope'],4);b.cyl((sx*3.1,sy*2.3,-.1),(sx*3.15,sy*2.35,.16),.025,M['wood'],seg=6)
        b.M=T
    # caballete con plano
    z=hz(-9.4,4.6);b.box((-9.4,4.6,z+1.15),(1.25,.05,.9),M['wood'],(.18,0,-.35),bev=.02);b.box((-9.41,4.56,z+1.15),(1.1,.03,.76),M['paper'],(.18,0,-.35),bev=.004)
    T=b.M;b.M=T@Matrix.Translation((-9.41,4.535,z+1.15))@rot(.18,0,-.35);ink=mat('azul','#1f4f9a','#1f4f9a',cav=0,bump=0)
    for q in ((0,-.13,.62,.035),(0,.0,.62,.035),(-.31,-.065,.035,.16),(.31,-.065,.035,.16),(-.02,.12,.34,.03),(-.18,.065,.03,.12),(.14,.065,.03,.12),(.3,.09,.32,.03),(0,-.2,.5,.03),(-.36,.28,.2,.03),(.0,.28,.4,.03),(.36,-.28,.2,.03)): b.box((q[0],-.012,q[1]),(q[2],.01,q[3]),ink,bev=0)
    for k in range(4): b.cyl((-.21+.14*k,-.01,-.165),(-.21+.14*k,-.022,-.165),.045,ink,seg=14)
    b.M=T
    for dx in (-.4,.4): b.cyl((-9.4+dx,4.65-dx*.35,z),(-9.4+dx*.5,4.72-dx*.17,z+1.7),.03,M['woodd'])
    b.cyl((-9.3,5.4,z),(-9.4,4.75,z+1.6),.03,M['woodd'])
    # escalera del pintor
    z=hz(-12.2,2.6)
    # compresor
    z=hz(16.6,1.0);b.pillow((16.6,1.0,z+.62),(1.35,.56,.54),M['red'],3.2,12);[b.lathe([(.275,-.012),(.29,0),(.275,.012)],M['strack'],Matrix.Translation((16.6+q,1.0,z+.62))@rot(0,pi/2),26) for q in(-.42,.42)]
    b.box((16.55,1.0,z+1.05),(.55,.36,.34),M['steel'],bev=.03);[b.box((16.32+.055*q,1.0,z+1.08),(.018,.42,.36),M['iron'],bev=.004,seg=1) for q in range(9)];b.lathe([(0,0),(.20,0),(.21,.02),(.21,.05),(0,.05)],M['strack'],Matrix.Translation((16.55,.78,z+1.05))@rot(pi/2),26);b.lathe([(0,0),(.075,0),(.08,.03),(.07,.04),(0,.04)],M['white'],Matrix.Translation((17.05,.86,z+1.0))@rot(pi/2),20);b.cyl((17.05,.92,z+.8),(17.05,.90,z+.98),.015,M['brass'])
    b.cyl((15.95,.86,z+.9),(15.95,.86,z+1.02),.02,M['iron']);b.tube([(15.98,1.0,z+.70),(15.4,1.0,z+.72)],.022,M['iron'],8);wheel(b,(16.3,.6,z+.3),.3,.14,M);wheel(b,(16.3,1.4,z+.3),.3,.14,M);b.cyl((17.0,1,z+1.2),(17.0,1,z+1.6),.04,M['black'])
    b.tube([(17.2,1.0,z+.6),(17.6,1.4,z+.1),(18.2,1.6,z+.06),(18.6,2.4,z+.06),(18.9,2.6,z+.5)],.05,M['black'],8)
    b.finish('atrezo')
    # orilla alemana
    b=B();zt=hz(34,103.2);yf=100.9
    bagwall(b,M,[(16,yf,hz(16,yf)-.1),(28,yf-.3,hz(28,yf)-.1),(40,yf-.3,hz(40,yf)-.1),(52,yf,hz(52,yf)-.1)],4)
    bagwall(b,M,[(16,yf+.32,hz(16,yf)-.1),(52,yf+.32,hz(52,yf)-.1)],2)
    for x in np.arange(12,56,.42 if kit.STAGE>1 else 6): b.box((x,102.05,zt+.75),((.38 if kit.STAGE>1 else 5.5),.09,1.9),M['wood'],(random.uniform(-.03,.03),random.uniform(-.03,.03),random.uniform(-.015,.015)),bev=.012)
    for x in np.arange(12.2,56,2.1): b.cyl((x,101.96,zt-.2),(x,101.94,zt+1.95),.06,M['bark'],seg=10)
    for x in np.arange(12,56,.5 if kit.STAGE>1 else 8): b.box((x,103.2,zt+.03),((.42 if kit.STAGE>1 else 7),1.9,.07),M['woodd'],(0,0,random.uniform(-.02,.02)),bev=.012)
    for x,rz in ((29.3,.1),(39.4,-.2)): crate(b,M,(x,102.8,zt+.05),(.9,.55,.5),rz,'grey')
    for x in (22,46): b.box((x,104.5,zt+2.2),(3.2,2.4,.14),M['woodd'],(.08,0,0),bev=.03);[b.cyl((x+q,103.6,zt),(x+q,103.6,zt+2.2),.08,M['woodd']) for q in (-1.4,1.4)]
    for i in range(18): # alambrada
        x=8+i*3;z=hz(x,98.6)
        for s in (-1,1): b.cyl((x-.5*s,98.6-.3,z-.1),(x+.5*s,98.6+.3,z+1.05),.045,M['woodd'],seg=8)
        if i<17: b.tube([(x+3*t,98.6+math.cos(t*40)*.22,z+.6+math.sin(t*40)*.22) for t in np.linspace(0,1,64)],.011,M['strack'],4)
    b.box((34,102.75,zt+.72),(42,1.1,.12),M['wood'],bev=.02)
    for x in np.arange(14,55,4): b.box((x,102.75,zt+.33),(.16,1.0,.7),M['woodd'],bev=.02)
    for k in range(4): # municion junto a cada cañon
        x=26.6+k*7.2;y=107.6;crate(b,M,(x,y,hz(x,y)-.03),(.95,.42,.32),.2*k,'grey');crate(b,M,(x+.08,y+.04,hz(x,y)+.30),(.95,.42,.32),.2*k-.1,'grey')
        for q in range(5): b.lathe([(0,0),(.052,0),(.052,.34),(.045,.36),(.045,.42),(.03,.52),(0,.58)],M['brass'],Matrix.Translation((x-.95+.13*q,y+.25+.05*(q%2),hz(x,y)-.01)),14)
    b.lathe([(0,0),(.10,0),(.11,.06),(.085,.16),(.03,.17)],M['iron'],Matrix.Translation((36.7,102.45,zt+.79)),18);b.cyl((33.4,102.35,zt+.79),(33.4,102.35,zt+.92),.045,M['white'],seg=16)
    b.finish('trinchera')
    # puente de pontones
    b=B();x0=-150;zb=-.75
    for y in np.arange(60,100.5,2.35): b.pillow((x0,y,-1.3),(8.2,1.35,.95),M['canvas'],4,9,lambda p:V((p.x,p.y*(1-.35*abs(p.x/4.1)**3),p.z+.35*abs(p.x/4.1)**4)));b.tube([(x0-4.05,y,-.85),(x0,y-.7,-1.0),(x0+4.05,y,-.85)],.045,M['white'],6);b.box((x0,y,-.83),(4.6,.3,.12),M['strack'],bev=.02)
    for y in np.arange(56,104,.5 if kit.STAGE>1 else 4): b.box((x0,y,zb),(4.2,(.45 if kit.STAGE>1 else 4),.1),M['wood'],(0,random.uniform(-.01,.01),0),bev=.015)
    for s in (-1,1): b.box((x0+s*2.0,80,zb+.14),(.18,48,.18),M['steel'],bev=.02)
    for s in(-1,1):
        for y in np.arange(58,103,2.35): b.cyl((x0+s*2.12,y,zb),(x0+s*2.12,y,zb+.95),.03,M['woodd'],seg=8)
        b.tube([(x0+s*2.12,58+45*t,zb+.88-.12*abs(math.sin(t*pi*19.15))) for t in np.linspace(0,1,150)],.018,M['rope'],5);b.box((x0+s*1.12,80,zb+.075),(.62,48,.05),M['iron'],bev=.01)
    b.finish('puente');import world2;bo=world2.boatmesh(M);W['boats']=[bo]+[inst(bo,(0,0,0)) for _ in range(6)]
    # carpeta secreta sobre cajas
    dk=world2.desk(M);dk.location=P(-3.2,-3.2,-.02);dk.rotation_euler[2]=.12;W['desk']=dk;W['tampon']=world2.stamp(M);W['tampon'].parent=dk
    W['folder']=folder(M);W['folder'].location=(-3.2,-3.2,hz(-3.2,-3.2)+.772);W['folder'].rotation_euler[2]=.25
    red=mat('tinta','#c81e1e','#a51414',rough=.8,cav=0,bump=0);W['st1']=text('TOP SECRET',red,.082,'st1',.0003);W['st2']=text('OPENED 1996',M['black'],.07,'st2',.0003)
    for o,dx,dy,r in((W['st1'],-.02,.07,.12),(W['st2'],.03,-.09,-.08)): o.parent=W['folder'];o.location=(dx,dy,.0575);o.rotation_euler[2]=r
    W['lantern']=[];l0=lantern(M)
    for x,y,dz in ((15.0,2.1,1.05),(24,1.6,0),(33,1.7,0),(42.3,-3.6,.0),(43.1,2.7,0),(39.2,4.4,0),(29.4,102.8,zt+.55-hz(29.4,102.8)),(52,1.5,0)):
        o=l0 if not W['lantern'] else inst(l0,(0,0,0));o.location=P(x,y,dz);W['lantern'].append(o);L=bpy.data.lights.new('fl','POINT');L.color=(1,.55,.2);L.energy=0;L.shadow_soft_size=.12;q=bpy.data.objects.new('fl',L);q.location=V(o.location)+V((0,0,.45));C.objects.link(q);o['L']=q.name
    # rodadas del bulldozer (se destapan con la x)
    tm=M['huella'];W['ruts']=[]
    for s in (-1,1):
        b=world2.rutstrip(M,s)
        o=b.finish('rodada');o.location=(14,-1.6,0);W['ruts'].append(o)
    n=N.__new__(N);n.t=tm.node_tree;out=[q for q in n.t.nodes if q.type=='OUTPUT_MATERIAL'][0];sh=out.inputs[0].links[0].from_socket;cv=n.t.nodes.new('ShaderNodeValue');cv.name='cut';cv.outputs[0].default_value=-99;xx=n('ShaderNodeSeparateXYZ',{0:n('ShaderNodeTexCoord').outputs['Object']}).outputs[0];ms=n('ShaderNodeMixShader',{0:n.ma('LESS_THAN',xx,cv.outputs[0]),1:sh,2:n('ShaderNodeBsdfTransparent').outputs[0]});n.t.links.new(ms.outputs[0],out.inputs[0]);W['tm']=tm
    if kit.STAGE>1:
        g=[tuft(M,13,1,1),tuft(M,17,.8,2),tuft(M,9,1.3,3)];rn=np.random.RandomState(5)
        def field(n,x0,x1,y0,y1,s0,s1):
            x=rn.uniform(x0,x1,n);y=rn.uniform(y0,y1,n);k=np.ones(n,bool)
            k&=np.abs(y+9)>1.75+.5*rn.rand(n);k&=np.hypot(x/1.5,y)>2.6+1.8*rn.rand(n);k&=np.hypot((x+13)/1.4,y-4)>2.6+1.6*rn.rand(n);k&=~((np.abs(y+2)<1.9)&(x>13)&(x<62)&(rn.rand(n)<.93));k&=~((y>59)&(y<100))
            k&=~((np.abs(x-34)<30)&(y>99)&(y<108)&(rn.rand(n)<.93));k&=np.abs(x+150)>4;k&=~((np.abs(x+3.2)<1.1)&(np.abs(y+3.2)<1.0));k&=fbm(x*.25,y*.25,3,21)+rn.rand(n)*.45>.56
            x,y=x[k],y[k];return np.stack([x,y,H(x,y),rn.uniform(s0,s1,len(x)),rn.rand(len(x))*6.28],1)
        near=field(14500,-34,58,-15.5,34,.55,1.0);mid=field(9000,-40,72,30,58,.7,1.3);far=field(15000,-190,110,99,150,.7,1.4);bk=field(6000,-60,80,-34,-13.5,.6,1.2)
        for i in range(3): scatter('hierba%d'%i,g[i],np.vstack([near[i::3],bk[i::3]]).tolist())
        g2=tuft(M,15,1,9);scatter('hierbaL',g2,np.vstack([mid,far]).tolist())
        # piedras y flores
        b=B();b.pillow((0,0,.1),(1,.8,.6),M['wall'],2.6,5,noise=.12);r0=b.finish('piedra');k=rn.uniform(0,1,(420,4));scatter('piedras',r0,[(-40+a*100,-11.3+c*4.4 if i%2 else -8+c*50,hz(-40+a*100,-11.3+c*4.4 if i%2 else -8+c*50)-.02,.06+.16*d*d,e*6) for i,(a,c,d,e) in enumerate(k)])
        import world2
        cx=rn.uniform(-32,58,150);cy=rn.uniform(-15,46,150)
        for v in range(8):
            kd='p' if v<5 else 'd';f0=world2.flower(M,kd,v+1);pt=[]
            for i in range(v,150,8):
                for _ in range(rn.randint(5,13) if kd=='p' else rn.randint(8,18)):
                    x,y=cx[i]+rn.normal()*1.1,cy[i]+rn.normal()*1.1
                    if abs(y+9)<1.9 or math.hypot(x/1.5,y)<3.6 or math.hypot((x+13)/1.4,y-4)<3.4 or (abs(y+2)<2 and 13<x<62) or math.hypot(x+3.2,y+3.2)<1.2: continue
                    pt.append((x,y,hz(x,y)-.02,rn.uniform(.8,1.25),rn.rand()*6.28))
            scatter('flores%d'%v,f0,pt)
    for o in W['real']+W['bikes']+W['boats']+[W['dozer']]: o.location=(0,-500,0)
    for o in W['rows']: o.data.shape_keys.key_blocks['flat'].value=0
    return W
