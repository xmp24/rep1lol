import bpy,math,sys,os,random,time
from mathutils import Vector
D=bpy.data;C=bpy.context
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;pi=math.pi;sin=math.sin;cos=math.cos
MT={}
def mat(g,ro=.5,me=0,bump=0,esc=20,var=0,em=0):
    k=(g,ro,me,bump,esc,var,em)
    if k in MT:return MT[k]
    m=D.materials.new('m');m.use_nodes=True;n=m.node_tree;b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED');c=(g,g,g,1)
    b.inputs['Base Color'].default_value=c;b.inputs['Roughness'].default_value=ro;b.inputs['Metallic'].default_value=me
    if em:b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=em
    if bump or var:
        t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=esc;t.inputs['Detail'].default_value=7;q=n.nodes.new('ShaderNodeTexCoord');n.links.new(q.outputs['Object'],t.inputs['Vector'])
        if bump:p=n.nodes.new('ShaderNodeBump');p.inputs['Strength'].default_value=bump;p.inputs['Distance'].default_value=.04;n.links.new(t.outputs[0],p.inputs['Height']);n.links.new(p.outputs[0],b.inputs['Normal'])
        if var:
            r=n.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.3;r.inputs[2].default_value=.7;r.inputs[3].default_value=max(0,g*(1-var));r.inputs[4].default_value=min(1,g*(1+var));n.links.new(t.outputs[0],r.inputs[0]);n.links.new(r.outputs[0],b.inputs['Base Color'])
    MT[k]=m;return m
def link(o,p=None):
    S.collection.objects.link(o)
    if p:o.parent=p
    return o
def vac(x=0,y=0,z=0,p=None,r=(0,0,0),s=1):o=link(D.objects.new('v',None),p);o.location=(x,y,z);o.rotation_euler=r;o.scale=(s,s,s);return o
def malla(v,f,m,p=None,liso=False,bis=0,sub=0,sol=0):
    me=D.meshes.new('x');me.from_pydata([tuple(map(float,a)) for a in v],[],f);me.materials.append(m);me.update();o=link(D.objects.new('x',me),p)
    if liso or bis:
        for q in me.polygons:q.use_smooth=True
    if sol:s=o.modifiers.new('g','SOLIDIFY');s.thickness=sol
    if sub:s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=sub
    if bis:b=o.modifiers.new('b','BEVEL');b.width=bis;b.segments=3;b.limit_method='ANGLE';b.harden_normals=True
    return o
def caja(x,y,z,a,b,c,m,p=None,bis=.02,r=(0,0,0)):
    v=[(i*a/2,j*b/2,k*c/2) for i in(-1,1) for j in(-1,1) for k in(-1,1)];o=malla(v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,p,bis=min(bis,.4*min(a,b,c)));o.location=(x,y,z);o.rotation_euler=r;return o
def torno(per,m,p=None,x=0,y=0,z=0,n=64,r=(0,0,0),on=None,tap=True,liso=True):
    v,f=[],[]
    for j,(R,h) in enumerate(per):
        for i in range(n):a=2*pi*i/n;q=R*(1+(on(a,j) if on else 0));v.append((q*cos(a),q*sin(a),h))
    for j in range(len(per)-1):
        for i in range(n):k=(i+1)%n;f.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i))
    if tap:f+=[tuple(range(n))[::-1],tuple((len(per)-1)*n+i for i in range(n))]
    o=malla(v,f,m,p,liso)
    if liso:
        e=o.modifiers.new('e','EDGE_SPLIT');e.split_angle=.7
    o.location=(x,y,z);o.rotation_euler=r;return o
def cil(x,y,z,R,h,m,p=None,r=(0,0,0),n=40):b=min(R,h)*.12;return torno([(R-b,-h/2),(R,-h/2+b),(R,h/2-b),(R-b,h/2)],m,p,x,y,z,n,r)
def esf(x,y,z,r,m,p=None,s=(1,1,1),n=40):
    o=torno([(max(1e-4,r*sin(pi*i/20)),-r*cos(pi*i/20)) for i in range(21)],m,p,x,y,z,n,tap=False);o.modifiers.clear();o.scale=s;return o
def toro(R,r,m,p=None,x=0,y=0,z=0,rot=(0,0,0),n=72,k=14):
    v=[((R+r*cos(2*pi*j/k))*cos(2*pi*i/n),(R+r*cos(2*pi*j/k))*sin(2*pi*i/n),r*sin(2*pi*j/k)) for i in range(n) for j in range(k)]
    o=malla(v,[(i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n) for j in range(k)],m,p,True);o.location=(x,y,z);o.rotation_euler=rot;return o
def tubo(P,r,m,p=None,cic=False):
    c=D.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=5;s=c.splines.new('NURBS' if len(P)>3 else 'POLY');s.points.add(len(P)-1);s.use_cyclic_u=cic;s.use_endpoint_u=not cic
    for i,a in enumerate(P):s.points[i].co=(*a,1)
    c.materials.append(m);return link(D.objects.new('t',c),p)
def copia(o,p=None,x=0,y=0,z=0,r=(0,0,0),s=1):
    """instancia de un vacío con hijos"""
    q=vac(x,y,z,p,r,s)
    def rec(a,b):
        for h in a.children:
            n=D.objects.new('i',h.data);link(n,b);n.location=h.location;n.rotation_euler=h.rotation_euler;n.scale=h.scale
            for md in h.modifiers:
                w=n.modifiers.new(md.name,md.type)
                for pr in md.bl_rna.properties:
                    if not pr.is_readonly:
                        try:setattr(w,pr.identifier,getattr(md,pr.identifier))
                        except Exception:pass
            rec(h,n)
    rec(o,q);return q
def luz(x,y,z,tx,ty,tz,e,s):
    l=D.lights.new('a','AREA');l.energy=e;l.size=s;o=link(D.objects.new('a',l));o.location=(x,y,z);o.rotation_euler=(Vector((tx,ty,tz))-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler();return o
def sol(rx,rz,e,an=.03):l=D.lights.new('s','SUN');l.energy=e;l.angle=an;o=link(D.objects.new('s',l));o.rotation_euler=(rx,0,rz);return o
def mundo(hor,cen,e=1):
    w=D.worlds.new('w');S.world=w;w.use_nodes=True;n=w.node_tree;b=next(q for q in n.nodes if q.type=='BACKGROUND');g=n.nodes.new('ShaderNodeTexCoord');s=n.nodes.new('ShaderNodeSeparateXYZ');r=n.nodes.new('ShaderNodeValToRGB');n.links.new(g.outputs['Generated'],s.inputs[0]);n.links.new(s.outputs[2],r.inputs[0]);n.links.new(r.outputs[0],b.inputs[0]);a=r.color_ramp.elements;a[0].position=0;a[0].color=(hor,)*3+(1,);a[1].position=.45;a[1].color=(cen,)*3+(1,);b.inputs[1].default_value=e
def humo(d=9):
    m=D.materials.new('h');m.use_nodes=True;n=m.node_tree;n.nodes.clear();o=n.nodes.new('ShaderNodeOutputMaterial');v=n.nodes.new('ShaderNodeVolumeScatter');v.inputs['Color'].default_value=(.95,.95,.95,1);t=n.nodes.new('ShaderNodeTexCoord');z=n.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=2.2;z.inputs['Detail'].default_value=5
    l=n.nodes.new('ShaderNodeVectorMath');l.operation='LENGTH';a=n.nodes.new('ShaderNodeMath');a.operation='SUBTRACT';b=n.nodes.new('ShaderNodeMath');b.operation='MULTIPLY_ADD';b.inputs[1].default_value=2.4;b.inputs[2].default_value=-.55;c=n.nodes.new('ShaderNodeMath');c.operation='MULTIPLY';c.use_clamp=False;c.inputs[1].default_value=d;x=n.nodes.new('ShaderNodeMath');x.operation='MAXIMUM';x.inputs[1].default_value=0
    k=n.links.new;k(t.outputs['Object'],l.inputs[0]);k(t.outputs['Object'],z.inputs['Vector']);k(z.outputs[0],b.inputs[0]);k(b.outputs[0],a.inputs[0]);k(l.outputs['Value'],a.inputs[1]);k(a.outputs[0],x.inputs[0]);k(x.outputs[0],c.inputs[0]);k(c.outputs[0],v.inputs['Density']);k(v.outputs[0],o.inputs['Volume']);return m
def niebla(d,g=.8):
    m=D.materials.new('n');m.use_nodes=True;n=m.node_tree;n.nodes.clear();o=n.nodes.new('ShaderNodeOutputMaterial');v=n.nodes.new('ShaderNodeVolumeScatter');v.inputs['Density'].default_value=d;v.inputs['Color'].default_value=(g,g,g,1);n.links.new(v.outputs[0],o.inputs['Volume']);return caja(0,30,8,200,140,30,m,None,0)
cd=D.cameras.new('c');CAM=link(D.objects.new('c',cd));S.camera=CAM;cd.clip_end=600
def cam(p,o,l=45,rol=0):
    p,o=Vector(p),Vector(o);CAM.location=p;q=(o-p).to_track_quat('-Z','Y').to_euler();CAM.rotation_euler=q;cd.lens=l
    if rol:CAM.rotation_euler.rotate_axis('Z',rol)
ORO=lambda:mat(.75,.25,1,.08,30);HIE=lambda:mat(.6,.22,1,.02,10,.12);BRO=lambda:mat(.42,.35,1,.2,14,.3);MAD=lambda:mat(.16,.7,0,.6,7,.4);PIE=lambda:mat(.55,.9,0,.7,6,.25);TELA=lambda:mat(.7,.9,0,.3,10,.1);NEG=lambda:mat(.04,.5,0,.2,12)
# ---------- objetos (centrados, altura ~2, miran a -Y) ----------
def escudo_sol(p=None):
    q=vac(p=p);torno([(1,-.06),(1.02,0),(.97,.07),(.9,.05),(.86,.10),(.5,.24),(0.001,.30)],BRO(),q,n=96,r=(pi/2,0,0));o=ORO()
    h=lambda r:.10+.20*(1-(r/.86)**2)
    for i in range(16):
        a=2*pi*i/16;R=.80 if i%2==0 else .62;w=.075
        P=[(r*cos(a)-s*w*(1-(r-.25)/(R-.25))*sin(a),r*sin(a)+s*w*(1-(r-.25)/(R-.25))*cos(a),h(r)+.02) for s in(1,-1) for r in(.25,(.25+R)/2,R)];P+=[(r*cos(a),r*sin(a),h(r)+.06) for r in(.25,(.25+R)/2,R)]
        malla(P,[(0,1,7,6),(1,2,8,7),(6,7,4,3),(7,8,5,4)],o,q).rotation_euler=(pi/2,0,0)
    torno([(.2,.26),(.2,.33),(.12,.36),(.001,.38)],o,q,r=(pi/2,0,0));toro(.93,.03,o,q,0,-.07,0,(pi/2,0,0),96);return q
def casco(p=None):
    q=vac(p=p);b=BRO();n=72;v=[];f=[];H=34
    for j in range(H):
        u=j/(H-1);z=-1+1.75*u
        R=.58+.05*sin(u*pi) if z<.1 else .62*math.sqrt(max(0,1-((z-.1)/.68)**2))+.0
        if u<.18:R+=.10*(1-u/.18)
        for i in range(n):a=2*pi*i/n;v.append((R*sin(a),-R*1.18*cos(a),z))
    def abre(i,j):
        a=((i+.5)/n*360+180)%360-180;z=-1+1.75*(j+.5)/(H-1);A=abs(a)
        if z<.0 and A<7+ (0-z)*3:return True
        if -.02<z<.22 and 9<A<44-(abs(z-.1)*90):return True
        return False
    for j in range(H-1):
        for i in range(n):
            if not abre(i,j):f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    malla(v,f,b,q,True,sol=.05,sub=1)
    # cresta
    R=random.Random(2);m=mat(.8,.8,0,.4,40,.2);k=60;v=[];f=[]
    for i in range(k):
        a=math.radians(38+165*i/(k-1));l=.45+.05*R.random();c,s=cos(a),sin(a);y=-.0-.72*c;z=.12+.66*s
        for x,e in((-.05,0),(.05,0),(.07,l),(-.07,l)):v.append((x,-(.0)+y-e*c*.9,z+e*s))
    for i in range(k-1):
        for j in range(4):f.append((i*4+j,i*4+(j+1)%4,i*4+4+(j+1)%4,i*4+4+j))
    malla(v,f,m,q);return q
def espada(p=None,L=2.2,w=.13,tipo='xi'):
    q=vac(p=p);h=HIE()
    if tipo=='xi':pr=lambda u:w*(.75+.35*sin(pi*min(1,u*1.05))**2)*(1 if u<.78 else (1-u)/.22)
    elif tipo=='gl':pr=lambda u:w*(1.0 if u<.8 else (1-u)/.2)
    else:pr=lambda u:w*(1-.35*u)*(1 if u<.94 else (1-u)/.06)
    k=26;v=[];f=[]
    for i in range(k):
        u=i/(k-1);z=u*L;a=max(.001,pr(u));v+=[(-a,0,z),(0,-.028,z),(a,0,z),(0,.028,z)]
    for i in range(k-1):
        for j in range(4):f.append((i*4+j,i*4+(j+1)%4,i*4+4+(j+1)%4,i*4+4+j))
    malla(v,f,h,q);o=ORO()
    if tipo=='ro':
        torno([(.3,-.02),(.32,.02),(.24,-.1),(.10,-.2)],o,q,tap=False,n=48);cil(0,0,.03,.03,.9,o,q,(0,pi/2,0));toro(.26,.022,o,q,.12,0,-.28,(pi/2,0,0));cil(0,0,-.35,.05,.5,MAD(),q);esf(0,0,-.66,.1,o,q)
    else:
        caja(0,0,-.02,.5 if tipo=='xi' else .36,.14,.1,o,q,.04)
        for i in range(5):cil(0,0,-.12-.085*i,.065+.012*(i%2),.085,MAD(),q)
        esf(0,0,-.6,.12,o,q,(1.2,.8,.9))
    return q
def corona(p=None):
    q=vac(p=p);o=ORO();torno([(.86,-.75),(.9,-.72),(.9,-.42),(.86,-.38),(.82,-.38),(.82,-.75)],o,q,n=96);g=mat(.95,.05,.2)
    for i in range(12):a=2*pi*i/12;esf(.91*sin(a),-.91*cos(a),-.57,.085 if i%2 else .06,g,q,(1,1,1.2),20)
    for i in range(48):a=2*pi*i/48;[esf(.905*sin(a),-.905*cos(a),z,.026,mat(.95,.2),q,n=12) for z in(-.70,-.44)]
    for i in range(8):
        a=2*pi*i/8;e=vac(0,0,0,q,(0,0,a))
        for x,z,r in((0,-.22,.11),(-.11,-.28,.08),(.11,-.28,.08),(0,-.07,.09)):esf(x,-.87,z,r,o,e,(1,.35,1),20)
    for a in(0,pi/2):tubo([(.86*cos(t)*cos(a),.86*cos(t)*sin(a),-.4+1.0*max(0,sin(t))**.8) for t in[pi*i/20 for i in range(21)]],.055,o,q)
    for a in(0,pi/2):
        for i in range(3,18):t=pi*i/20;esf(.90*cos(t)*cos(a),.90*cos(t)*sin(a),-.4+1.06*sin(t)**.8,.04,mat(.95,.2),q,n=12)
    esf(0,0,-.05,.76,mat(.10,.9,0,.4,14),q,(1,1,.88));esf(0,0,.75,.15,o,q);caja(0,0,1.05,.08,.08,.42,o,q);caja(0,0,1.1,.30,.08,.08,o,q);return q
def orbe(p=None):
    q=vac(p=p);o=ORO();esf(0,0,-.25,.8,mat(.5,.15,1,.05,20),q,n=80);toro(.8,.06,o,q,0,0,-.25);tubo([(.82*cos(t),0,-.25+.82*sin(t)) for t in[pi*i/20 for i in range(21)]],.05,o,q);tubo([(0,.82*cos(t),-.25+.82*sin(t)) for t in[pi*i/20 for i in range(21)]],.05,o,q)
    for i in range(16):a=2*pi*i/16;esf(.86*cos(a),.86*sin(a),-.25,.06,mat(.95,.08),q,n=16)
    esf(0,0,.6,.12,o,q);caja(0,0,.98,.11,.1,.62,o,q,.03);caja(0,0,1.06,.44,.1,.11,o,q,.03)
    for x,z in((-.22,1.06),(.22,1.06),(0,1.29)):esf(x,0,z,.085,o,q)
    return q
def barco(p=None,cruz=True):
    q=vac(p=p);m=MAD();n=30;k=13;v=[];f=[]
    for i in range(n):
        u=i/(n-1);x=-1.5+3*u;w=.42*math.sqrt(max(0,1-(2*u-1)**4))*(1 if u<.6 else 1-.75*((u-.6)/.4)**1.6);top=.08+.62*max(0,.35-u)**1.0*1.6+.55*max(0,u-.62)**1.1*1.1;bot=-.45+.40*max(0,u-.8)*2
        for j in range(k):
            a=pi*j/(k-1);y=-w*cos(a);z=top+(bot-top)*sin(a)**.7;v.append((x,y*(1.0 if 0<j<k-1 else .92),z))
    for i in range(n-1):
        for j in range(k-1):f.append((i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j))
        f.append((i*k+k-1,i*k,(i+1)*k,(i+1)*k+k-1))
    f+=[tuple(range(k)),tuple((n-1)*k+j for j in range(k))[::-1]];malla(v,f,m,q,True)
    lt=mat(.5,.6,0,.3,10)
    for z0 in(-.02,-.14,-.27):
        for s in(-1,1):tubo([(-1.45+2.7*i/18,s*(.44*math.sqrt(max(0,1-(1.9*i/18-.97)**4))*(1 if i<11 else 1-.7*((i-11)/7)**1.6)+.01),z0+.28*max(0,.35-i/18)*1.8+.3*max(0,i/18-.6)) for i in range(19)],.014,lt,q)
    caja(-1.2,0,.42,.62,.60,.44,m,q);caja(-1.28,0,.72,.44,.54,.2,lt,q)
    for i in range(3):caja(-1.52,-.18+.18*i,.46,.03,.1,.14,mat(.9,.3,0,em=1.5),q,0)
    tubo([(.95,0,.08),(1.6,0,.5),(2.15,0,.86)],.035,m,q);caja(1.15,0,.22,.42,.36,.2,lt,q)
    te=TELA();ne=NEG()
    def vela(x,z,a,h,c):
        N,M=14,10;v=[(x+.05+.20*a*sin(pi*(j+.0)/(M-1))**.8*(.65+.35*cos((2*i/(N-1)-1)*1.2)),(2*i/(N-1)-1)*a*(.5+.05*(1-j/(M-1))),z+h/2-h*j/(M-1)) for j in range(M) for i in range(N)]
        malla(v,[(j*N+i,j*N+i+1,(j+1)*N+i+1,(j+1)*N+i) for j in range(M-1) for i in range(N-1)],te,q,True,sol=.012)
        if c:
            for s in(1,-1):
                g=[];K=8
                for i in range(K):
                    t=i/(K-1)*2-1;yy=t*a*.33;zz=t*s*h*.36
                    U=lambda y,z_:x+.075+.20*a*sin(pi*(.5-z_/h))**.8*(.65+.35*cos(2*y/a*1.2))
                    g+=[(U(yy,zz+.045*a)+.0,yy,z+zz+.045*a),(U(yy,zz-.045*a),yy,z+zz-.045*a)]
                malla(g,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(K-1)],ne,q,sol=.01)
    for x,h,L in((-.85,1.75,((.95,.75,.6),)),(0,2.5,((.95,1.25,.85),(1.85,.9,.6))),(.85,2.1,((.95,1.0,.75),(1.62,.7,.45)))):
        cil(x,0,h/2+.05,.035,h,m,q,n=14)
        for z,a,hh in L:cil(x+.03,0,z+hh/2+.02,.022,a*1.12,m,q,(pi/2,0,0),10);vela(x+.03,z,a,hh,cruz and z<1)
        malla([(x,0,h+.06),(x+.42,.03,h+.02),(x+.36,-.02,h-.06),(x,0,h-.10)],[(0,1,2,3)],te,q)
        for s in(-1,1):
            for dx in(-.22,0,.22):tubo([(x+dx,s*.40,.12),(x,0,h*.82)],.006,ne,q)
    tubo([(2.1,0,.84),(.85,0,1.95)],.007,ne,q);return q
def canon(p=None):
    q=vac(p=p);b=BRO();m=MAD();h=NEG();G=vac(0,0,.25,q,(0,pi/2-.16,0));torno([(.001,-.78),(.07,-.76),(.09,-.68),(.05,-.62),(.24,-.58),(.27,-.52),(.27,-.45),(.235,-.42),(.225,.0),(.25,.02),(.25,.08),(.205,.1),(.17,.95),(.19,.98),(.19,1.03),(.17,1.05),(.2,1.2),(.22,1.24),(.2,1.28),(.11,1.28),(.11,.7)],b,G,n=56,tap=False);cil(0,0,.05,.06,.7,b,G,(pi/2,0,0))
    for s in(-1,1):
        w=vac(0,s*.45,0,q,(pi/2,0,0));toro(.62,.06,m,w);toro(.67,.022,HIE(),w);cil(0,0,0,.13,.22,b,w)
        for i in range(12):a=2*pi*i/12;o=caja(.36*cos(a),.36*sin(a),0,.56,.06,.05,m,w,.015,(0,0,a))
        caja(-.45,s*.22,-.05,1.7,.09,.2,m,q,.03,(0,-.28,0))
    cil(0,0,0,.05,.95,HIE(),q,(pi/2,0,0));caja(-1.15,0,-.27,.12,.5,.14,m,q);return q
def balas(p=None):
    q=vac(p=p);m=mat(.12,.35,.8,.25,10)
    for k,n in enumerate((3,2,1)):
        for i in range(n):
            for j in range(n-0 if k==9 else n):esf((i-(n-1)/2)*.52,(j-(n-1)/2)*.52,-.6+.37*k,.26,m,q)
    return q
def tambor(p=None):
    q=vac(p=p);torno([(.7,-.55),(.7,.55)],mat(.3,.35,.6,.1,20),q,n=80)
    for z in(-.55,.55):torno([(.74,z-.09),(.76,z),(.74,z+.09),(.69,z+.09),(.69,z-.09)],mat(.7,.5,0,.1),q,n=80,tap=False)
    cil(0,0,.6,.69,.02,mat(.85,.8,0,.1,30),q,n=80)
    for i in range(16):
        a=2*pi*i/16;b=a+pi/16;c=b+pi/16;tubo([(.78*cos(a),.78*sin(a),.5),(.76*cos(b),.76*sin(b),-.5),(.78*cos(c),.78*sin(c),.5)],.014,mat(.9,.8),q)
    for r in(-.35,.4):
        s=vac(.05,-.1,.72,q,(0,pi/2,r));cil(0,0,0,.035,1.3,MAD(),s);esf(0,0,.68,.07,MAD(),s)
    o=ORO()
    # emblema de laurel
    for s in(-1,1):
        for i in range(8):
            t=-1.2+i*.32;R=.3;x=s*R*cos(t);z=R*sin(t);A=x/.72;esf(.72*sin(A),-.72*cos(A),z,.06,o,q,(.5,.35,1.1),14).rotation_euler=(0,-s*(t)*1.0,A)
    return q
def scutum(p=None):
    q=vac(p=p);N,M=26,2;R=.95;A=.72;v=[(R*sin(-A+2*A*i/(N-1)),R-R*cos(-A+2*A*i/(N-1)),z) for z in(-1,1) for i in range(N)];malla(v,[(i,i+1,N+i+1,N+i) for i in range(N-1)],mat(.17,.55,0,.25,8,.3),q,True,sol=.05);o=ORO()
    P=lambda a,z,d=.05:((R+d)*sin(a),R-(R+d)*cos(a),z)
    L=[P(-A+2*A*i/20,-1) for i in range(21)]+[P(A,-1+2*i/10) for i in range(11)]+[P(A-2*A*i/20,1) for i in range(21)]+[P(-A,1-2*i/10) for i in range(11)]
    tubo(L,.03,o,q,True);torno([(.26,0),(.24,.05),(.19,.08),(.13,.19),(.001,.24)],o,q,0,-.04,0,r=(pi/2,0,0))
    for s in(-1,1):
        for t in(-1,1):
            tubo([P(s*.30,t*.18),P(s*.42,t*.5),P(s*.30,t*.52),P(s*.50,t*.86)],.026,o,q)
            for i in range(5):tubo([P(s*(.30+.02*i),t*(.10+.05*i)*.6),P(s*.62,t*(.05+.11*i))],.016,o,q)
    return q
def estandarte(p=None):
    q=vac(p=p);o=ORO();cil(0,0,-.1,.035,3,MAD(),q);cil(0,0,.78,.03,1.15,o,q,(0,pi/2,0));N,M=16,14
    malla([((i/(N-1)-.5)*1.0,-.06-.05*sin(i*.9+j*.35)*(j/M),.76-.95*j/(M-1)) for j in range(M) for i in range(N)],[(j*N+i,j*N+i+1,(j+1)*N+i+1,(j+1)*N+i) for j in range(M-1) for i in range(N-1)],mat(.13,.85,0,.3,30),q,True,sol=.015)
    c=D.curves.new('t','FONT');c.body='SPQR';c.font=D.fonts.load(os.path.abspath('ro.ttf'));c.size=.40;c.extrude=.012;c.align_x='CENTER';c.align_y='CENTER';c.materials.append(mat(.95,.4,0,em=.55));t=link(D.objects.new('t',c),q);t.location=(0,-.17,.32);t.rotation_euler=(pi/2,0,0)
    for i in range(11):cil(-.5+i*.1,-.08,-.25,.018,.13,o,q,n=10)
    # aguila
    a=vac(0,0,1.42,q);esf(0,0,.05,.13,o,a,(1,.9,1.5));esf(0,-.05,.30,.075,o,a);torno([(.035,0),(.001,.1)],o,a,0,-.11,.30,r=(pi/2+.3,0,0),n=12);malla([(-.09,0,-.1),(.09,0,-.1),(.14,.02,-.32),(-.14,.02,-.32)],[(0,1,2,3)],o,a,sol=.03)
    for s in(-1,1):
        for i in range(7):t=.25+i*.17;L=.62-.03*i;w=vac(s*.08,.02,.12,a,(0,0,0));tubo([(0,0,0),(s*L*.5*cos(t),.02,L*.55*sin(t)),(s*L*cos(t),.03,L*sin(t)-.05)],.036,o,w)
    toro(.2,.03,o,q,0,0,1.12,(pi/2,0,0));return q
def ancla(p=None):
    q=vac(p=p);m=mat(.3,.4,.9,.35,9,.3);cil(0,0,.05,.075,1.7,m,q);toro(.17,.04,m,q,0,0,1.05,(pi/2,0,0));cil(0,0,.72,.06,1.15,m,q,(0,pi/2,0))
    for s in(-1,1):esf(s*.6,0,.72,.09,m,q)
    tubo([(.78*sin(t),0,-.05-.80*cos(t)) for t in[-1.35+2.7*i/20 for i in range(21)]],.08,m,q)
    for s in(-1,1):
        o=torno([(.24,-.12),(.20,.05),(.001,.42)],m,q,s*.76,0,-.24,n=4,r=(0,s*.32,0),liso=False);o.scale=(1,.35,1)
    tubo([(.0,0,1.2),(.3,-.1,1.15),(.5,-.15,.8),(.2,-.18,.4),(-.25,-.18,.2),(-.3,-.16,-.2),(.1,-.18,-.45),(.45,-.2,-.6)],.035,mat(.7,.9,0,.6,30),q);return q
def brujula(p=None):
    q=vac(p=p);o=ORO();torno([(1,-.12),(1.04,0),(1.0,.12),(.92,.12),(.90,.0),(.001,0)],o,q,n=96);cil(0,0,.01,.9,.02,mat(.8,.7,0,.1,20,.1),q,n=96);d=NEG()
    for i in range(72):a=2*pi*i/72;L=.10 if i%6==0 else .05;caja((.86-L/2)*cos(a),(.86-L/2)*sin(a),.03,L,.012,.006,d,q,0,(0,0,a))
    for k,(R,w,n) in enumerate(((.5,.09,4),(.72,.13,4))):
        for i in range(n):
            a=2*pi*i/n+(pi/4 if k==0 else 0)
            for s,m in((1,d),(-1,mat(.45,.5))):malla([(0,0,.035+.01*k),(R*cos(a),R*sin(a),.035+.01*k),(w*1.4*cos(a+s*pi/4),w*1.4*sin(a+s*pi/4),.06+.01*k)],[(0,1,2)],m,q)
    N=vac(0,0,.12,q);malla([(-.07,0,0),(0,.7,0),(.07,0,0),(0,0,.04)],[(0,1,3),(1,2,3),(0,2,1)],mat(.95,.2,.5),N);malla([(-.07,0,0),(0,-.7,0),(.07,0,0),(0,0,.04)],[(0,3,1),(1,3,2),(0,1,2)],mat(.03,.3,.5),N);esf(0,0,.03,.06,o,N);q['n']=1;q.name='BR';N.name='AGUJA'
    toro(.12,.035,o,q,0,1.18,0);return q
def piramide(p=None):
    q=vac(p=p);m=PIE();b=[(4.2,3.6,.75),(3.6,3.0,.75),(3.0,2.4,.75),(2.4,1.85,.75)];z=0
    for a,c,h in b:caja(0,.0,z+h/2,a,c,h,m,q,.03);caja(0,0,z+h-.05,a+.08,c+.08,.09,mat(.75,.9,0,.5,6),q,.02);z+=h
    for s in(-1,1):
        for i in range(26):caja(s*.52,-2.05+i*.047,i*.115+.05,.72,.5,.12,mat(.68,.9,0,.4,8),q,.005)
        for d in(-.42,.42):malla([(s*.52+d-.06,-2.3,0),(s*.52+d+.06,-2.3,0),(s*.52+d+.06,-1.0,3.1),(s*.52+d-.06,-1.0,3.1),(s*.52+d-.06,-1.0,0),(s*.52+d+.06,-1.0,0)],[(0,1,2,3),(0,3,4),(1,5,2),(0,4,5,1)],m,q)
        caja(s*.58,.25,z+.4,.9,.9,.8,m,q,.02);caja(s*.58,-.21,z+.32,.36,.04,.62,NEG(),q,0);caja(s*.58,.25,z+1.05,.8,.8,.5,mat(.8,.9,0,.4,7),q,.03);caja(s*.58,.25,z+1.42,.6,.6,.26,m,q,.02)
        for i in range(4):caja(s*.58-.33+i*.22,-.15,z+1.38,.1,.08,.18,m,q,.02)
    return q
def suelo(m,am=.0,T=120,n=120,f=None,sub=0):
    f=f or (lambda x,y:am*sin(x*.6)*cos(y*.5));v=[(-T/2+T*i/(n-1),-20+T*j/(n-1),f(-T/2+T*i/(n-1),-20+T*j/(n-1))) for j in range(n) for i in range(n)];return malla(v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],m,None,True,sub=sub)
def mar(res=14,esc=2.4,tam=60,viento=14):
    bpy.ops.mesh.primitive_plane_add();o=C.object;o.data.materials.append(mat(.02,.06,.0));m=o.modifiers.new('o','OCEAN');m.resolution=res;m.spatial_size=tam;m.size=1;m.repeat_x=m.repeat_y=4;m.wave_scale=esc;m.wind_velocity=viento;m.choppiness=1.1;o.location=(-tam*2,-tam*.6,0)
    if hasattr(m,'geometry_mode'):m.geometry_mode='GENERATE'
    for q in o.data.polygons:q.use_smooth=True
    return m
def part(n,zx,zy,zz,r,m,sd=1,vel=(0,0,0)):
    R=random.Random(sd);b=esf(0,0,-90,1,m,n=8);L=[]
    for i in range(n):o=link(D.objects.new('p',b.data));P=(R.uniform(*zx),R.uniform(*zy),R.uniform(*zz));s=r*R.uniform(.4,1.4);o.scale=(s,)*3;o.location=P;L.append((o,P,R.uniform(.6,1.4)))
    def up(t):
        for o,P,k in L:o.location=[P[i]+vel[i]*t*k for i in range(3)]
    return up
# ---------- clips: devuelven f(t) con t en segundos (0..0.75) ----------
def c_falange():
    mundo(.30,.04,.6);sol(1.15,-1.2,6);suelo(mat(.38,1,0,.8,3,.3),.10);E=vac(0,0,-50);escudo_sol(E).scale=(.55,)*3
    H=vac(0,0,-60);cil(0,0,0,.022,6.0,MAD(),H,n=8);torno([(.05,3.0),(.075,3.1),(.001,3.5)],HIE(),H,n=8);K=vac(0,0,-70);casco(K).scale=(.30,)*3;R=random.Random(1);F=[]
    for j in range(9):
        for i in range(13):
            x=(i-6)*1.02+.0;y=j*1.05;a=R.uniform(-.05,.05);e=copia(E,None,x,y,.95,(0,0,a));k=copia(K,None,x-.05,y+.3,1.72,(0,0,a));h=copia(H,None,x+.33,y+.1,2.2,(.0,0,0));F.append((e,k,h,x,y,j,R.random()*6))
    niebla(.012);p=part(260,(-9,9),(-4,10),(0,1.4),.02,mat(.8,1),3,(1.5,-2,.6))
    def f(t):
        for e,k,h,x,y,j,g in F:
            b=.05*abs(sin(6*t*pi/1.3+(j%2)*1.2));dy=-1.6*t;e.location=(x,y+dy,.95+b);k.location=(x-.05,y+dy+.3,1.72+b);an=1.42 if j<4 else .55;u=min(1,max(0,(t-.05-.03*j)/.28));u=u*u*(3-2*u);h.location=(x+.33,y+dy+.1-(1.6*u if j<4 else .6*u),1.45+(1-u)*1.1+b);h.rotation_euler=(an*u,0,.01*sin(g))
        p(t);cam((-3.4+1.2*t,-7.6+.9*t,1.5+.25*t),(.5,1,1.5),30)
    return f
def c_nudo():
    mundo(.05,.02,.5);luz(-4,-4,6,0,0,1,900,2);luz(5,2,3,0,0,1,500,1.5);luz(0,5,4,0,0,1,700,2);suelo(MAD(),0,60,10);r=mat(.62,.95,0,1,26,.25);Q=[]
    for s in(-1,1):
        g=vac(0,0,1.0);Q.append((g,s));P=[]
        for i in range(121):
            t=2*pi*i/120;R=.62+.24*cos(5*t);x,y,z=R*cos(3*t),.5*sin(5*t),R*sin(3*t);P.append((x,y,z))
        L=[];cur=[]
        for a in P:
            if a[0]*s>-.02:cur.append(a)
            else:
                if len(cur)>2:L.append(cur)
                cur=[]
        if len(cur)>2:L.append(cur)
        for l in L:tubo(l,.095,r,g)
        for k in range(3):tubo([(s*(.7+.1*i),.1*sin(i+k*2),-.3-.12*i*(i<6)+.02*k) for i in range(22)],.05,r,g)
    caja(0,.35,.9,.35,.35,1.9,MAD(),None,.04);E=vac(0,-.1,3);w=espada(E,2.6,.17);w.rotation_euler=(pi,0,0);w.location=(0,0,2.4);ch=part(140,(-.05,.05),(-.7,-.5),(.8,1.4),.013,mat(1,.5,em=25),2);R=random.Random(5);V=[(R.uniform(-4,4),R.uniform(-4,1),R.uniform(-.5,5)) for _ in range(140)]
    pr=[o for o in S.collection.objects if o.name.startswith('p')]
    def f(t):
        c=.22;u=t/c;E.location=(0,-.65,2.9-2.1*min(1.25,u**2.2) if t<c*1.1 else .27);k=max(0,t-c)
        for g,s in Q:g.location=(s*min(1.4,k*2.6),0,1.0-1.2*k*k);g.rotation_euler=(0,s*k*1.1,0)
        for o,v in zip(pr,V):o.location=(v[0]*k,-.6+v[1]*k,1.1+v[2]*k-4*k*k) if k>0 else (0,0,-50)
        cam((.9-.5*t,-4.6+.5*t,1.55),(0,0,1.05),40)
    return f
def c_faro():
    mundo(.24,.02,.7);sol(1.15,-1.15,6.5);mar(12,1.0,50);q=vac(0,14,0);m=PIE();suelo_=torno([(9,-1),(8,.35),(5,.6),(.01,.7)],m,q,n=40,on=lambda a,j:.12*sin(3*a)+.05*sin(7*a));z=.5;caja(0,0,z+.4,5,5,.8,m,q)
    for i,(a,h) in enumerate(((3,4.6),)):caja(0,0,z+.8+h/2,a,a,h,m,q,.05);caja(0,0,z+.8+h,a+.3,a+.3,.18,m,q)
    for k in range(5):
        for x in(-.9,0,.9):caja(x,-1.5,z+1.6+k*.8,.26,.06,.36,NEG(),q,0)
    torno([(1.15,6),(1.0,8.7),(1.15,8.75),(1.15,8.9)],m,q,n=8,liso=False);torno([(.6,8.9),(.55,10.1),(.75,10.2),(.75,10.3)],m,q,n=24)
    for i in range(8):a=2*pi*i/8;cil(.55*cos(a),.55*sin(a),10.8,.07,1.0,m,q,n=10)
    torno([(.8,11.3),(.7,11.45),(.001,12.0)],m,q,n=24);esf(0,0,10.8,.38,mat(1,.5,em=40),q);niebla(.02);B=vac(0,14,10.8)
    l=D.lights.new('s','SPOT');l.energy=1600000;l.spot_size=.11;l.spot_blend=.3;l.shadow_soft_size=.3;H=link(D.objects.new('s',l),B);H.rotation_euler=(pi/2+.12,0,0);l2=D.lights.new('p','POINT');l2.energy=2500;p=link(D.objects.new('p2',l2),q);p.location=(0,0,10.8)
    b=barco();b.location=(-5.5,3,.25);b.scale=(.8,)*3
    def f(t):B.rotation_euler=(0,0,-.75+1.9*t);b.location=(-5.0+1.0*t,3,.28);b.rotation_euler=(.06*sin(5*t),0,.15);cam((-4+2.2*t,-7,1.7+.4*t),(-.6,14,6.0),26)
    return f
def c_corona():
    mundo(.02,.01,.4);c=corona();c.location=(0,0,.9);torno([(1.25,-.6),(1.3,0),(1.15,.12),(.001,.16)],mat(.1,.95,0,.5,12),None,n=80);k=luz(-3,-3,3,0,0,1,700,.8);luz(3,3,3,0,0,1,700,1.2);luz(0,-4,-.5,0,0,1,90,3);p=part(170,(-2.5,2.5),(-2,2),(0,2.6),.008,mat(1,.5,em=6),4,(.1,0,.2))
    def f(t):c.rotation_euler=(0,0,-.4+1.3*t);k.location=(-3+7*t,-3.2,2.6);p(t);cam((.2,-4.1+1.1*t,1.55-.2*t),(0,0,.98),46)
    return f
def c_galeon(n=1):
    mundo(.5,.12,.55);sol(1.32,2.75,3.2,.02);o=mar(15,3.2 if n==1 else 1.6,50,15 if n==1 else 9);L=[];R=random.Random(3)
    P=[(0,2,1.5,1)] if n==1 else [(-3.6,2.0,1.0,1),(1.6,4.6,1,1),(6.2,7.4,1,1),(-7.5,8,1,1),(-1.6,11,1,1),(4.4,14,1,1),(10.5,14,1,1),(-11,15,1,1),(-5.5,18,1,1),(1.2,21,1,1),(8,22,1,1)]
    for x,y,s,_ in P:b=barco();b.scale=(s*1.35,)*3;L.append((b,x,y,R.random()*6))
    niebla(.01);p=part(200 if n==1 else 0,(-6,6),(-4,4),(0,3),.018,mat(.9,.5),6,(-4,-1,.6)) if n==1 else None
    def f(t):
        o.time=2+t*1.6
        for b,x,y,g in L:b.location=(x+(1.5 if n==1 else .9)*t,y,(.75 if n==1 else .55)+.22*sin(3.6*t+g));b.rotation_euler=((.17 if n==1 else .05)*sin(3*t+g+1),(.13 if n==1 else .04)*sin(3.4*t+g),-.45 if n==1 else -.35)
        if p:p(t);cam((3.6-1.0*t,-7.2,1.35+.2*t),(.4,2,1.9),32,.05*sin(4*t))
        else:cam((2.5-1.5*t,-7.5+1.2*t,3.3+.3*t),(0,8,1.4),28)
    return f
def c_globo():
    mundo(.0,.0,0);N=vac(0,0,0,None,(0,0,0));bpy.ops.mesh.primitive_uv_sphere_add(segments=160,ring_count=80,radius=1.5);o=C.object;o.parent=N
    for q in o.data.polygons:q.use_smooth=True
    m=D.materials.new('g');m.use_nodes=True;n=m.node_tree;b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED');i=n.nodes.new('ShaderNodeTexImage');i.image=D.images.load(os.path.abspath('globo.png'));e=n.nodes.new('ShaderNodeTexImage');e.image=D.images.load(os.path.abspath('luces.png'));n.links.new(i.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.75;n.links.new(e.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.5;o.data.materials.append(m)
    bm=n.nodes.new('ShaderNodeBump');bm.inputs['Strength'].default_value=.5;bm.inputs['Distance'].default_value=.02;n.links.new(i.outputs[0],bm.inputs['Height']);n.links.new(bm.outputs[0],b.inputs['Normal'])
    s=sol(pi/2-.15,-.75,9,.01);bpy.ops.object.select_all(action='DESELECT');esf(5.6,9,2.3,.42,mat(1,.5,em=30));p=part(300,(-14,14),(14,18),(-9,9),.022,mat(1,.5,em=5),7)
    def f(t):N.rotation_euler=(.42,0,math.radians(-90+32)-.72+1.25*t);cam((0,-5.6+.7*t,.1),(0,0,0),50)
    return f
def c_canones():
    mundo(.24,.03,.5);sol(1.2,-1.5,5);suelo(mat(.22,1,0,.9,3,.35),.08);Q=[];hum=humo();fg=mat(1,.5,em=60)
    for i in range(6):
        c=canon();c.location=(-3.2+i*2.2,.0+i*1.5,.70);c.rotation_euler=(0,0,-.62);hs=[]
        R=random.Random(i)
        for k in range(7):hs.append((esf(0,0,-50,1,hum,None,n=20),R.uniform(.2,1),R.uniform(-.35,.35),R.uniform(-.1,.5),R.uniform(.16,.42)))
        fl=vac(0,0,-50);[setattr(esf(R.uniform(-.05,.05),R.uniform(-.05,.05),.16+.11*z_,.17-.017*z_,fg,fl,(1,1,1.3),16),'name','fg') for z_ in range(9)];[setattr(esf(R.uniform(-.4,.4),R.uniform(-.4,.4),R.uniform(.3,1.7),.02,fg,fl,n=8),'name','fs') for z_ in range(40)];l=D.lights.new('p','POINT');l.shadow_soft_size=.3;L=link(D.objects.new('p',l));Q.append((c,hs,fl,l,L,.10+.075*i))
    niebla(.014);dr=Vector((cos(-.62),sin(-.62),.16)).normalized()
    def f(t):
        for c,hs,fl,l,L,t0 in Q:
            k=t-t0;b=c.location.copy();b0=Vector(c.get('b',tuple(b)));c['b']=tuple(b0);rc=.35*math.exp(-6*k) if k>0 else 0;c.location=b0-dr*rc;M=b0+Vector((0,0,.28))+dr*1.32
            on=0<=k<.075;fl.location=M if on else (0,0,-50);fl.rotation_euler=dr.to_track_quat('Z','Y').to_euler();fl.scale=(1.3,)*3;l.energy=2600 if on else (500*math.exp(-14*k) if k>0 else 0);L.location=M+dr*.4
            for h,a,x,z,r in hs:
                if k>0:e=1-math.exp(-5*k);h.location=M+dr*(2.2*a*e)+Vector((x*e*1.2,x*e*.6,z*e+.3*k));s=r*(.6+2.6*e);h.scale=(s,)*3
                else:h.location=(0,0,-50)
        cam((1.6-.6*t,-4.9+.3*t,1.25),(1.3,2.0,.95),30)
    return f
def c_nieve():
    mundo(.42,.12,.6);sol(1.25,-1.2,2.6,.1);suelo(mat(.88,1,0,.4,2,.06),.14);F=[];H=vac(0,0,-60);cil(0,0,0,.03,1.5,MAD(),H,n=8);cil(0,0,.55,.018,1.0,HIE(),H,n=8);malla([(-.012,0,1.0),(.012,0,1.0),(.0,0,1.65),(0,.02,1.1)],[(0,1,2),(0,2,3),(1,3,2)],HIE(),H);K=vac(0,0,-70)
    cil(0,0,0,.17,.30,mat(.05,.6),K,n=20);cil(0,0,.15,.19,.04,mat(.1,.4),K,n=20);cil(0,-.08,-.14,.2,.03,NEG(),K,n=20);torno([(.07,0),(.07,.02),(.001,.03)],ORO(),K,0,-.17,.02,r=(pi/2,0,0),n=14);torno([(.02,.15),(.05,.24),(.001,.36)],mat(.9,.8),K,0,-.12,0,n=12)
    T=vac(0,0,-80);torno([(.16,.9),(.24,1.12),(.13,1.30),(.10,1.38)],mat(.05,.8,0,.3,20),T,n=16);caja(0,.25,1.02,.36,.2,.36,mat(.3,.9),T);cil(0,.25,1.26,.09,.42,mat(.6,.9),T,(0,pi/2,0),16);esf(0,0,1.40,.115,mat(.04,.9),T);suelo(mat(.9,1,0,.35,2,.05),0,60,140,lambda x,y:max(-.6,1.18*math.exp(-((y+1.9)/.9)**2)+.10*sin(x*1.1)+.05*sin(x*2.7+1)-.02));R=random.Random(2)
    for j in range(16):
        for i in range(8):x=(i-3.5)*.72+R.uniform(-.06,.06);y=j*1.15;F.append((copia(T,None,x,y,0),copia(K,None,x,y,1.52),copia(H,None,x+.27,y,1.35),x,y,R.random()*6))
    P=vac(0,0,0);cil(0,0,1.8,.035,3.6,MAD(),P);bl=[]
    for k,g in enumerate((.12,.85,.35)):
        N=6;bl.append((malla([(0,0,0)]*(N*2),[(i*2,i*2+1,i*2+3,i*2+2) for i in range(N-1)],mat(g,.9),P,sol=.01),k))
    niebla(.02,.95);p=part(900,(-9,9),(-6,16),(-1,8),.022,mat(1,1,em=.6),8,(-5,-1.5,-3.2));q=part(60,(-3,3),(-6.2,-3.5),(0,5),.02,mat(1,1,em=.6),9,(-5,-.5,-3))
    def f(t):
        for a,b,c,x,y,g in F:h=.045*abs(sin(5*t+g));yy=y-1.1*t;a.location=(x,yy,h-.06);b.location=(x,yy,1.44+h);c.location=(x+.27,yy,1.35+h);c.rotation_euler=(.10+.03*sin(g+4*t),0,.03*sin(g))
        P.location=(-1.8,1.2-1.1*t,0)
        for o,k in bl:
            for i in range(6):
                for s in(0,1):o.data.vertices[i*2+s].co=(.04+(k+i/5)*.52,.16*sin(7*t-(k+i/5)*2.2)*(k+i/5)*.6,3.5-s*1.0+.05*sin(6*t-(k+i/5)*2))
            o.data.update()
        p(t);q(t);cam((2.4-.6*t,-6.0+.5*t,1.62),(-.3,3,1.95),30)
    return f
def c_arco():
    mundo(.16,.015,.7);sol(1.05,-.85,6,.01);suelo(mat(.12,.35,0,.3,2,.2),0,160,30);m=PIE();q=vac(0,8,0);c=mat(.72,.85,0,.5,7)
    # macizo con vano central: perfil con arco extruido
    W,H,w,h0,De=9,10,2.9,4.6,4.4;pr=[(-W/2,0),(-w/2,0)]+[(-w/2*cos(pi*i/24),h0+w/2*sin(pi*i/24)) for i in range(25)]+[(w/2,0),(W/2,0),(W/2,H),(-W/2,H)];n=len(pr);v=[(x,-De/2,z) for x,z in pr]+[(x,De/2,z) for x,z in pr]
    fr=[]
    def cara(o,inv):
        L=[(0,1,2),(0,2,n-1)]
        for i in range(2,26):L.append((i,i+1,n-1 if i<14 else n-2))
        L+=[(14,n-2,n-1),(26,27,n-2),(27,28,n-2)] if 0 else []
        return [tuple(o+a for a in (t[::-1] if inv else t)) for t in L]
    me=caja(0,0,0,1,1,1,m,q);D.objects.remove(me)
    for s in(-1,1):caja(s*(w/2+(W-w)/4),0,H/2,(W-w)/2,De,H,m,q,.06)
    k=24;v=[];f=[]
    for i in range(k+1):a=pi*i/k;v+=[(-w/2*cos(a),-De/2,h0+w/2*sin(a)),(-w/2*cos(a),De/2,h0+w/2*sin(a)),(-w/2*cos(a),-De/2,H),(-w/2*cos(a),De/2,H)]
    for i in range(k):a=i*4;b=a+4;f+=[(a,a+1,b+1,b),(a,b,b+2,a+2),(a+1,a+3,b+3,b+1)]
    malla(v,f,m,q)
    caja(0,0,H+.15,W+.7,De+.7,.35,c,q);caja(0,0,H+1.0,W-.1,De-.1,1.5,m,q);caja(0,0,H+1.8,W+.4,De+.4,.25,c,q);caja(0,0,6.75,W+.35,De+.35,.25,c,q) if 0 else None
    tubo([(-(w/2+.18)*cos(pi*i/24),-De/2-.02,h0+(w/2+.18)*sin(pi*i/24)) for i in range(25)],.16,c,q)
    for s in(-1,1):
        caja(s*(w/2+(W-w)/4),-De/2-.05,h0-.1,(W-w)/2+.1,.2,.24,c,q);caja(s*(w/2+(W-w)/4),-De/2-.25,.7,2.6,.6,1.4,c,q);x=s*(w/2+(W-w)/4);caja(x,-De/2-.05,7.6,2.4,.12,1.6,c,q,.03);R=random.Random(4+s)
        for i in range(34):esf(x+R.uniform(-.95,.95),-De/2-.2,1.6+R.random()*2.5*(1-.2*abs(R.random())),R.uniform(.14,.30),c,q,(1,.6,1.4),12)
        for i in range(16):esf(x+R.uniform(-1.0,1.0),-De/2-.15,7.1+R.random()*1.0,R.uniform(.09,.18),m,q,(1,.5,1.5),10)
    for i in range(20):cil(-W/2+.2+i*(W-.4)/19,-De/2-.02,H+1.0,.16,.14,c,q,(pi/2,0,0),14)
    L=vac(0,0,0,q)
    for i in range(14):caja(0,-De/2-3-i*.0,0,.01,.01,.01,c,L,0)
    for s in(-1,1):
        for j in range(7):cil(s*(7+j*.4),2+j*7,1.6,.06,3.2,NEG(),None,n=8);esf(s*(7+j*.4),2+j*7,3.3,.2,mat(1,.5,em=6),None,n=12)
    niebla(.006);p=part(120,(-6,6),(-6,6),(0,7),.02,mat(1,1,em=.5),3,(1,.4,-.8))
    def f(t):p(t);cam((-3.2+2.2*t,-11+3.8*t,.9+.3*t),(0,8,5.4),24)
    return f
def c_testudo():
    mundo(.28,.03,.6);sol(1.0,-1.25,6,.02);suelo(mat(.34,1,0,.8,3,.3),.10);E=vac(0,0,-50);s=scutum(E);s.scale=(.66,.66,.72);F=[];R=random.Random(1)
    for k in range(5):
        for i in range(9):F.append((copia(E,None),(i-4)*.86,k*1.15,1.55+.05*k,(-pi/2+.18+R.uniform(-.04,.04),0,R.uniform(-.04,.04)),R.random()*6))
    for i in range(9):F.append((copia(E,None),(i-4)*.86,-.75,.85,(R.uniform(-.03,.03),0,R.uniform(-.04,.04)),R.random()*6))
    for k in range(5):F.append((copia(E,None),-4.05,k*1.0,.85,(0,0,-pi/2+R.uniform(-.04,.04)),R.random()*6))
    G=[estandarte() for _ in range(3)]
    for i,g in enumerate(G):g.scale=(1.0,)*3
    niebla(.012);p=part(260,(-8,8),(-5,8),(0,1.2),.022,mat(.8,1),5,(2,.3,.5))
    def f(t):
        for o,x,y,z,r,g in F:h=.035*abs(sin(6.5*t+g));o.location=(x,y-1.0*t,z+h);o.rotation_euler=r
        for i,g in enumerate(G):g.location=(-2.4+2.5*i,3.2-1.0*t+.5*(i%2),3.1+.04*sin(6*t+i));g.rotation_euler=(.04*sin(4*t+i),.03*sin(5*t+i),0)
        p(t);cam((-4.8+1.4*t,-7.0+.6*t,1.25),(-.3,.4,1.75),30)
    return f
def c_dado():
    mundo(.04,.02,.5);luz(-4,-3,5,0,0,.5,800,1.4);luz(4,4,3,0,0,.5,700,1.2);suelo(mat(.12,.35,0,.35,3,.7),0,60,10);Q=[];h=mat(.82,.35,0,.12,16,.08)
    def dado():
        q=vac();caja(0,0,0,1,1,1,h,q,.09);d=NEG();c={1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,1),(-1,1),(1,-1)],5:[(-1,-1),(1,1),(-1,1),(1,-1),(0,0)],6:[(-1,-1),(-1,0),(-1,1),(1,-1),(1,0),(1,1)]}
        for n,ax,s in((1,2,1),(6,2,-1),(2,1,-1),(5,1,1),(3,0,1),(4,0,-1)):
            for a,b in c[n]:P=[0,0,0];P[ax]=s*.495;P[(ax+1)%3]=a*.25;P[(ax+2)%3]=b*.25;sc=[1,1,1];sc[ax]=.22;esf(*P,.095,d,q,sc,18)
        return q
    a,b=dado(),dado();p=part(80,(-3,3),(-3,3),(0,3),.008,mat(1,.5,em=5),2,(.2,0,.1))
    def f(t):
        T=.5;u=min(1,t/T);e=1-(1-u)**2.4;k=1-e;bo=abs(sin(3*pi*e))*(1-e)*1.3
        a.location=(-.45-3.2*k,-.2+1.4*k,.5+bo+.20*abs(sin(6*pi*e))*k);a.rotation_euler=(k*9.42,k*6.28,.5+k*2)
        b.location=(.85-3.8*k,.45+2.2*k,.5+bo*.8+.20*abs(sin(6*pi*e+1))*k);b.rotation_euler=(pi/2+k*6.28,k*9.42,-.35-k*3);p(t);cam((.4,-4.3+.9*t,2.35-.35*t),(.1,.1,.45),45)
    return f
def c_columnas():
    mundo(.22,.03,.6);sol(.95,-1.1,6.5,.01);suelo(mat(.5,.5,0,.25,2,.2),0,160,30);m=PIE();c=mat(.7,.8,0,.45,8);q0=vac(0,0,-90);torno([(.62,0),(.62,.12),(.5,.2),(.5,.3)],c,q0,n=40);torno([(.44,.3),(.45,2),(.36,6.2)],m,q0,n=80,on=lambda a,j:-.05*abs(sin(10*a)));torno([(.38,6.2),(.42,6.4),(.62,6.9)],c,q0,n=24,on=lambda a,j:.10*abs(sin(4*a))*(j>0));caja(0,0,7.0,1.35,1.35,.22,c,q0)
    for s in(-1,1):
        for j in range(12):copia(q0,None,s*2.6,j*2.6-2,0)
        caja(s*2.6,12,7.5,1.3,34,.8,m);caja(s*2.6,12,8.0,1.6,34.4,.22,c)
    g=estandarte();g.scale=(1.35,)*3;g.location=(0,9,2.4);torno([(1.0,0),(1.0,.3),(.8,.35),(.8,.7),(.001,.7)],c,None,0,9,0,n=40);niebla(.01);p=part(160,(-3,3),(-4,14),(0,6),.012,mat(1,1,em=2),4,(.2,-.4,.1))
    def f(t):g.rotation_euler=(0,0,.12*sin(3*t));p(t);cam((-.9+.5*t,-3.6+3.6*t,1.5),(0,9,3.6),30)
    return f
def c_templo():
    mundo(.26,.03,.6);sol(1.12,-1.1,6,.01);o=mar(10,.10,40,3);q=piramide();q.location=(0,14,.35);q.scale=(1.75,)*3;m=PIE();caja(0,15,.05,26,18,.7,mat(.6,.9,0,.4,3,.1),None,.05);R=random.Random(6)
    for i in range(70):
        x,y=R.uniform(-12.5,12.5),R.uniform(7,23)
        if abs(x)<5 and 9<y<19 or abs(x)<1.5:continue
        a,h=R.uniform(.7,1.5),R.uniform(.5,1.5);caja(x,y,.4+h/2,a,a*R.uniform(.8,1.3),h,mat(.72,.9,0,.4,6),None,.02);caja(x,y,.4+h,a*.6,a*.6,.4,m,None,.02)
    caja(0,-6,.14,1.7,26,.5,mat(.62,.9,0,.6,4,.15),None,.03)
    for i in range(3):
        x=-20+i*20;v=[];n=26
        torno([(9,0),(5,3.4),(1.8,6.2),(.8,6.4),(.01,6.1)],mat(.42,1,0,.6,2,.2),None,x,58+4*(i%2),0,n=60,on=lambda a,j:.08*sin(7*a+i)+.05*sin(13*a))
    C_=[]
    for i in range(7):
        k=vac(R.choice((-1,1))*R.uniform(2.2,6),R.uniform(-3,5.5),.12);v=[(-1,0,.14),(-.6,-.16,.05),(.6,-.16,.05),(1,0,.14),(.6,.16,.05),(-.6,.16,.05)];malla(v,[(0,1,2,3,4,5)],MAD(),k,sol=.12);C_.append((k,k.location.copy()))
    for i in range(4):x=(-1.9,1.9)[i%2]*1.5;z=[];h=[esf(x+.1*j,11.4+.02*j,.9+.45*j,.12+.07*j,mat(.8,1),None,n=12) for j in range(0)]
    niebla(.006)
    def f(t):
        o.time=1+t
        for k,l in C_:k.location=(l[0]+.5*t,l[1],l[2]);k.rotation_euler=(0,0,.3)
        cam((-2.6+1.9*t,-10+3*t,2.2+.5*t),(0,14,4.6),28)
    return f
def c_hunde():
    mundo(.42,.05,.5);sol(1.36,2.9,3.4,.02);o=mar(14,2.2,46,11);b=barco();b.scale=(1.6,)*3;R=random.Random(1);re=[(caja(R.uniform(-4,4),R.uniform(-2,2),0,R.uniform(.3,.9),.12,.08,MAD(),None,.01),R.random()*6) for _ in range(12)];b2=barco();b2.scale=(1.3,)*3;niebla(.012)
    def f(t):
        o.time=5+t*1.5;u=t/.75;b.location=(.2,1.8,.35-1.1*u);b.rotation_euler=(.32+.22*u,.42+.32*u,-.3);b2.location=(8.5,13,-.1-.3*u);b2.rotation_euler=(-.5-.1*u,.25,.4)
        for k,g in re:k.location[2]=.25+.18*sin(4*t+g);k.rotation_euler=(.2*sin(3*t+g),.2*sin(2*t+g),g)
        cam((-3.4+.9*t,-6.6+.4*t,1.5),(.5,2,1.25),31,-.04)
    return f
def c_brujula():
    mundo(.04,.02,.5);b=brujula();b.location=(0,0,.12);luz(-3,-2,4,0,0,0,420,1);luz(3,3,2.5,0,0,0,420,1);suelo(mat(.13,.9,0,.5,5,.5),0,60,10);N=D.objects['AGUJA'];tubo([(-3,1.4,.08),(-1.5,1.2,.12),(-.5,1.9,.1),(1.6,1.5,.1),(3,2.2,.08)],.05,mat(.7,.9,0,.6,30));e=espada(None,3.2,.07,'ro');e.location=(1.75,-2.0,.12);e.rotation_euler=(pi/2,.0,.18)
    def f(t):u=min(1,t/.6);N.rotation_euler=(0,0,.35+7*(1-u)**2.2+.25*sin(22*t)*(1-u));cam((-.9+.5*t,-2.9+.5*t,2.7-.6*t),(0,.02,.1),42,.12-.25*t)
    return f
OB=dict(escudo=(escudo_sol,(.0,0,.35)),casco=(casco,(0,0,-.5)),xifos=(lambda:espada(None,2.2,.15),(0,0,0)),corona=(corona,(.12,0,.2)),orbe=(orbe,(0,0,.3)),barco=(barco,(0,0,-.35)),canon=(canon,(0,0,-.55)),balas=(balas,(0,0,.4)),tambor=(tambor,(.18,0,0)),scutum=(scutum,(0,0,-.4)),spqr=(estandarte,(0,0,.15)),gladius=(lambda:espada(None,1.9,.15,'gl'),(0,0,0)),ancla=(ancla,(0,0,-.3)),brujula=(brujula,(1.15,0,.2)),ropera=(lambda:espada(None,2.6,.06,'ro'),(0,0,.3)))
CL=dict(falange=c_falange,nudo=c_nudo,faro=c_faro,globo=c_globo,corona=c_corona,galeon=c_galeon,canones=c_canones,nieve=c_nieve,arco=c_arco,testudo=c_testudo,dado=c_dado,columnas=c_columnas,flota=lambda:c_galeon(11),templo=c_templo,hunde=c_hunde,brujula=c_brujula)
def prep(w,h,sp,tr):
    S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.samples=sp;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=3;c.volume_bounces=3 if len(sys.argv)>2 and sys.argv[2]=='canones' else 0
    r=S.render;r.resolution_x,r.resolution_y=w,h;r.resolution_percentage=100;r.film_transparent=tr
    try:S.view_settings.view_transform='AgX';S.view_settings.look='AgX - High Contrast'
    except Exception:
        try:S.view_settings.look='High Contrast'
        except Exception as e:print(e)
    r.image_settings.file_format='PNG' if tr else 'JPEG';r.image_settings.quality=93
    if tr:r.image_settings.color_mode='RGBA'
    r.use_motion_blur=not tr;r.motion_blur_shutter=.5
def rn(f):S.render.filepath=os.path.abspath(f);z=time.time();bpy.ops.render.render(write_still=True);print('CUADRO',f,round(time.time()-z,1),flush=True)
os.makedirs('fr',exist_ok=True);k=sys.argv[1]
if k=='o':
    n=sys.argv[2];fn,ro=OB[n];q=fn();q.rotation_euler=ro;mundo(.25,.12,.8);luz(-4,-4,4,0,0,0,650,1.5);luz(4,2,3,0,0,0,900,1);luz(3,-4,-1,0,0,0,120,3);C.view_layer.update()
    P=[o.matrix_world@Vector(c) for o in S.objects if o.type in('MESH','CURVE','FONT') for c in o.bound_box];mn=[min(p[i] for p in P) for i in range(3)];mx=[max(p[i] for p in P) for i in range(3)];w,h=mx[0]-mn[0],mx[2]-mn[2];cd.type='ORTHO';e=float(sys.argv[3]);H=1100;W=min(1500,int(H*w/h*1.04));cd.sensor_fit='VERTICAL';cd.ortho_scale=h*1.04;prep(int(W*e),int(H*e),96,True);c=((mn[0]+mx[0])/2,-20,(mn[2]+mx[2])/2);cam(c,(c[0],0,c[2]));rn(f'fr/o_{n}.png')
else:
    n=sys.argv[2];e=float(sys.argv[3]);f=CL[n]();prep(int(1080*e),int(900*e),int(sys.argv[4]),False);fs=[int(x) for x in sys.argv[5].split(',')] if ',' in sys.argv[5] or len(sys.argv)<7 else range(int(sys.argv[5]),int(sys.argv[6]))
    S.render.use_motion_blur=False
    for i in fs:f(i/60);C.view_layer.update();rn(f'fr/c_{n}_{i:03d}.jpg')
