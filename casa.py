import bpy,math,sys,os,random,numpy as np
from mathutils import Vector,Matrix,Euler
from tiempo import *
R=random.Random(4); C=bpy.context; D=bpy.data
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
def lin(h): return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in [int(h[i:i+2],16)/255 for i in(1,3,5)])
MT={}
def mat(h,ro=.6,em=0,me=0,co=0,bump=0,esc=30,var=.0,tr=0):
    k=(h,ro,em,me,co,bump,esc,var,tr)
    if k in MT: return MT[k]
    m=D.materials.new('m'); m.use_nodes=True; n=m.node_tree; b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED'); c=(*lin(h),1); b.inputs['Base Color'].default_value=c; b.inputs['Roughness'].default_value=ro; b.inputs['Metallic'].default_value=me; b.inputs['Coat Weight'].default_value=co
    if em: b.inputs['Emission Color'].default_value=c; b.inputs['Emission Strength'].default_value=em
    if bump or var:
        t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=esc; t.inputs['Detail'].default_value=5; g=n.nodes.new('ShaderNodeTexCoord'); n.links.new(g.outputs['Object'],t.inputs['Vector'])
        if bump: p=n.nodes.new('ShaderNodeBump'); p.inputs['Strength'].default_value=bump; p.inputs['Distance'].default_value=.05; n.links.new(t.outputs[0],p.inputs['Height']); n.links.new(p.outputs[0],b.inputs['Normal'])
        if var:
            q=n.nodes.new('ShaderNodeHueSaturation'); q.inputs['Color'].default_value=c; r=n.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=.3; r.inputs[2].default_value=.7; r.inputs[3].default_value=1-var; r.inputs[4].default_value=1+var; n.links.new(t.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],q.inputs['Value']); n.links.new(q.outputs[0],b.inputs['Base Color'])
    MT[k]=m; return m
def link(o,p=None):
    S.collection.objects.link(o)
    if p: o.parent=p
    return o
def vac(x=0,y=0,z=0,p=None): o=D.objects.new('v',None); o.location=(x,y,z); return link(o,p)
def malla(v,f,m,p=None,liso=False,bis=0,seg=3,sub=0):
    me=D.meshes.new('x'); me.from_pydata([tuple(map(float,a)) for a in v],[],f); me.materials.append(m); me.update(); o=D.objects.new('x',me); link(o,p)
    if liso or bis: 
        for q in me.polygons: q.use_smooth=True
    if sub: s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=sub
    if bis: b=o.modifiers.new('b','BEVEL'); b.width=bis; b.segments=seg; b.limit_method='ANGLE'; b.harden_normals=True
    return o
def caja(x,y,z,a,b,c,m,p=None,bis=.03,rz=0,rx=0,ry=0):
    v=[(sx*a/2,sy*b/2,sz*c/2) for sx in(-1,1) for sy in(-1,1) for sz in(-1,1)]; f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; o=malla(v,f,m,p,bis=min(bis,.45*min(a,b,c))); o.location=(x,y,z); o.rotation_euler=(rx,ry,rz); return o
def torno(per,m,p=None,x=0,y=0,z=0,n=40,liso=True,on=None):
    v,f=[],[]
    for j,(r,h) in enumerate(per):
        for i in range(n): a=2*math.pi*i/n; q=r*(1+(on(a,j) if on else 0)); v.append((q*math.cos(a),q*math.sin(a),h))
    for j in range(len(per)-1):
        for i in range(n): k=(i+1)%n; f.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i))
    f+=[tuple(range(n))[::-1],tuple((len(per)-1)*n+i for i in range(n))]; o=malla(v,f,m,p,liso); o.location=(x,y,z); return o
_e={}
def esf(x,y,z,r,m,p=None,s=(1,1,1),n=24):
    k=(m.name,n)
    if k not in _e: 
        bpy.ops.mesh.primitive_uv_sphere_add(segments=n,ring_count=n//2,radius=1); o=C.object; o.data.materials.append(m); [setattr(q,'use_smooth',True) for q in o.data.polygons]; _e[k]=o.data; D.objects.remove(o)
    o=D.objects.new('e',_e[k]); o.location=(x,y,z); o.scale=[r*a for a in s]; return link(o,p)
def tubo(P,r,m,p=None):
    c=D.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=4; s=c.splines.new('NURBS'); s.points.add(len(P)-1); s.use_endpoint_u=True
    for i,a in enumerate(P): s.points[i].co=(*a,1)
    c.materials.append(m); return link(D.objects.new('t',c),p)
def bandera(f):
    m=D.materials.new('b'); m.use_nodes=True; n=m.node_tree; b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED'); g=n.nodes.new('ShaderNodeTexCoord'); mp=n.nodes.new('ShaderNodeMapping'); im=n.nodes.new('ShaderNodeTexImage'); im.image=D.images.load(os.path.abspath(f)); im.extension='EXTEND'; w,h=im.image.size
    s=h/w/2.0; mp.inputs['Rotation'].default_value=(math.radians(-90),0,0); mp.inputs['Scale'].default_value=(s if f!='fus.png' else s*.92,1,.5); mp.inputs['Location'].default_value=(.5 if f!='fus.png' else .43,.5,0); mp.inputs['Rotation'].default_value=(0,0,0); sp=n.nodes.new('ShaderNodeSeparateXYZ'); cb=n.nodes.new('ShaderNodeCombineXYZ'); n.links.new(g.outputs['Object'],sp.inputs[0]); n.links.new(sp.outputs[0],cb.inputs[0]); n.links.new(sp.outputs[2],cb.inputs[1]); mp.inputs['Scale'].default_value=(mp.inputs['Scale'].default_value[0],.5,1); n.links.new(cb.outputs[0],mp.inputs[0]); n.links.new(mp.outputs[0],im.inputs[0]); n.links.new(im.outputs[0],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.38; b.inputs['Coat Weight'].default_value=.35; b.inputs['Coat Roughness'].default_value=.18; b.inputs['Subsurface Weight'].default_value=.0; return m
FI,FU=bandera('fin.png'),bandera('fus.png'); IND=esf(0,0,0,1,FI,n=96); USA=esf(0,0,0,1,FU,n=96)
def pino(x,y,h,m,p=None,nieve=None,sd=1,capas=6,z=0):
    q=vac(x,y,z,p); torno([(.09*h/2,0),(.07*h/2,h*.2)],mat('#5b3a22',.8,bump=.4),q); r=random.Random(sd)
    for i in range(capas):
        u=i/capas; R0=h*.34*(1-u*.80); z0=h*(.14+.80*u); H=h*.30*(1-.45*u); fa=r.random()*6; pn=11+(i%3)*2
        def on(a,j,fa=fa,pn=pn): return (.13*math.sin(pn*a+fa)+.05*math.sin(23*a+fa))*(1 if j<2 else .4)
        torno([(R0*.72,z0+H*.10),(R0,z0-H*.06),(R0*.93,z0+H*.03),(R0*.60,z0+H*.42),(R0*.26,z0+H*.82),(.012*h,z0+H*1.08)],m,q,n=80,on=on)
        if nieve: torno([(R0*.70,z0+H*.30),(R0*.86,z0+H*.10),(R0*.80,z0+H*.20),(R0*.58,z0+H*.47),(R0*.27,z0+H*.86),(.012*h,z0+H*1.12)],nieve,q,n=80,on=on)
    return q
CO=['#ff3b3b','#ffc83a','#3fd06a','#4aa8ff','#ff7ad0']
# ============================== SALÓN
SA=vac(); L_,A_,H_=3.95,5.2,3.4
mad=['#a8683a','#9b5d32','#b47443','#8f5530']
for i in range(20): caja(0,-1.3+i*.34+.17,-.05,8.2,.33,.1,mat(R.choice(mad),.42,co=.15,bump=.12,esc=9,var=.10),SA,.012)
PA=mat('#2f6d78',.85,bump=.06,esc=60); PB=mat('#3a7f8a',.85,bump=.06,esc=60); ZO=mat('#f3e6cf',.55,co=.1); FO=[]
FON=vac(0,0,0,SA)
for i in range(20): caja(-L_+.2+i*.4,A_+.06,2.15,.4,.12,2.6,PA if i%2 else PB,FON,.004)
caja(0,A_-.02,.5,8,.1,1.0,ZO,FON,.01); caja(0,A_-.08,1.02,8,.16,.09,ZO,FON,.03); caja(0,A_-.08,.09,8,.14,.18,ZO,FON,.03); caja(0,A_-.08,3.30,8,.18,.16,ZO,FON,.05)
for i in range(9): caja(-3.55+i*.89,A_-.085,.55,.68,.05,.56,ZO,FON,.025)
PI_,PD=vac(-L_,0,0,SA),vac(L_,0,0,SA)
for q,s in((PI_,-1),(PD,1)):
    for i in range(16): caja(s*.06,-1.2+i*.4+.2,2.15,.12,.4,2.6,PA if i%2 else PB,q,.004)
    caja(-s*.02,2,.5,.1,6.6,1.0,ZO,q,.01); caja(-s*.06,2,1.02,.14,6.6,.09,ZO,q,.03); caja(-s*.06,2,.09,.12,6.6,.18,ZO,q,.03)
TEC=vac(0,0,H_,SA); caja(0,2,.12,8.4,6.8,.2,mat('#efe2cc',.9,bump=.1,esc=20),TEC,.01)
for i in range(5): caja(0,-.9+i*1.45,-.04,8,.2,.2,mat('#6d4124',.6,bump=.3,esc=8,var=.12),TEC,.03)
# ventana con nieve
V=vac(1.55,A_-.02,2.05,FON); NO=mat('#0f2a63',1,em=.9); caja(0,.01,0,1.7,.02,1.55,NO,V,0)
for i in range(7): torno([(.30,0),(.16,.33),(.02,.62)],mat('#1d4a63' if i%2 else '#28607a',1,em=.35),V,-.8+i*.27,-.01+.0*i,-.78+.05*(i%3),n=9).scale=(1,.03,1)
esf(.42,-.012,.40,.16,mat('#fff3c4',1,em=5),V,(1,.05,1))
CN=[esf(0,0,0,.016,mat('#ffffff',1,em=1.6),V,(1,.3,1),8) for _ in range(70)]
W_=mat('#fbf4e6',.4,co=.2)
for a,b,c,d in((0,.82,1.9,.12),(0,-.82,1.9,.12),(-.89,0,.12,1.7),(.89,0,.12,1.7),(0,0,.06,1.6),(0,.05,1.7,.06)): caja(a,-.06,b,c,.12,d,W_,V,.02)
caja(0,-.14,-.92,2.1,.3,.08,W_,V,.03)
for i in range(9): esf(-.8+i*.2,-.09,-.76,.13,mat('#f4f8ff',.7),V,(1.2,.5,.5+.2*(i%2)),16)
CU=mat('#c2272d',.8,bump=.05,esc=40)
for s in(-1,1):
    v,f=[],[]; n=60
    for j in range(9):
        z=1.05-j*.265; an=.42 if j<5 else .42-.0*j; ci=.30*math.exp(-((j-5.2)/1.2)**2)
        for i in range(n+1): u=i/n; v.append((s*(1.18-ci*.35*0+(-.62+u*.62*(1-ci*1.4))*1.0),-.20+.05*math.sin(u*34),z))
    for j in range(8):
        for i in range(n): f.append((j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i))
    malla(v,f,CU,V,True)
tubo([(-1.35,-.2,1.1),(0,-.2,1.1),(1.35,-.2,1.1)],.03,mat('#d9a441',.3,me=1),V)
# chimenea
Q=vac(-1.75,A_-.1,0,FON); PIE=['#b9543f','#a84836','#c4624a','#9d4131']
for f in range(16):
    for i in range(10):
        x=-1.0+i*.222+(.11 if f%2 else 0); z=.07+f*.135
        if x>1.02 or(abs(x)<.60 and z<1.08): continue
        caja(x,-.25,z,.205,.5,.118,mat(R.choice(PIE),.85,bump=.5,esc=14,var=.12),Q,.02)
caja(0,-.21,1.07,2.2,.40,2.1,mat('#d8c6ae',.95),Q,0).scale=(1,.9,1); caja(0,-.33,.56,1.18,.36,1.05,mat('#1a0f0c',1),Q,0)
for f in range(12): caja(0,-.2,2.28+f*.1,1.3,.42,.095,mat(PIE[f%4],.85,bump=.5,esc=14,var=.15),Q,.02)
caja(0,-.36,2.2,2.5,.62,.13,mat('#7a4526',.45,co=.25,bump=.25,esc=7,var=.12),Q,.04); caja(0,-.6,.05,2.4,.8,.1,mat('#8d8077',.8,bump=.4,esc=12),Q,.03)
for i in range(3): tubo([(-.34+.1*i,-.52,.19+.09*(i==1)),(.34-.1*i,-.48,.21+.09*(i==1))],.075,mat('#4a2a18',.9,bump=.6,esc=20),Q)
FU_=[(esf(-.3+i*.1,-.52,.35,.10,mat(['#ff7a18','#ffb52e','#ffe27a'][i%3],1,em=[7,9,12][i%3]),Q,n=16),i) for i in range(7)]
LF=D.lights.new('f','POINT'); LF.color=(1,.42,.12); LF.shadow_soft_size=.3; lf=link(D.objects.new('f',LF),Q); lf.location=(0,-1.0,.6)
for i,c in enumerate(('#d0282e','#2e9b52','#d0282e')): # calcetines
    x=-.72+i*.72; torno([(.10,.0),(.105,-.30),(.10,-.36)],mat(c,.95,bump=.25,esc=60),Q,x,-.70,2.10,n=20); esf(x+.06,-.70,1.72,.115,mat(c,.95,bump=.25,esc=60),Q,(1.35,.9,.85)); torno([(.125,0),(.135,-.04),(.125,-.10)],mat('#ffffff',1,bump=.5,esc=50),Q,x,-.70,2.14,n=20)
VE=mat('#1f6b3a',.9,bump=.6,esc=40)
def guirnalda(P,p,n=90,r=.055,luz=True):
    for i in range(n):
        u=i/(n-1)*(len(P)-1); k=min(int(u),len(P)-2); a=Vector(P[k]).lerp(Vector(P[k+1]),u-k); esf(a.x+R.uniform(-.03,.03),a.y+R.uniform(-.03,.03),a.z+R.uniform(-.03,.03),r*R.uniform(.8,1.3),VE,p,n=8)
        if luz and i%5==2: esf(a.x,a.y-r*1.3,a.z+R.uniform(-.03,.03),.034,mat(CO[(i//5)%5],.4,em=7),p,n=12)
guirnalda([(-1.2,-.64,2.30),(-.6,-.66,2.27),(0,-.66,2.31),(.6,-.66,2.27),(1.2,-.64,2.30)],Q)
# corona + cuadro
for i in range(46): a=i/46*2*math.pi; esf(.36*math.cos(a),-.46,2.92+.36*math.sin(a),.075*R.uniform(.8,1.2),VE,Q,n=8); (i%8==0) and esf(.36*math.cos(a),-.55,2.92+.36*math.sin(a),.05,mat('#e02f35',.25,co=.6),Q,n=16)
for s in(-1,1): esf(s*.12,-.56,2.56,.11,mat('#d0282e',.5),Q,(1.2,.5,.75))
# árbol
AR_=vac(3.0,4.0,0,SA); pino(0,0,3.15,mat('#1e7a42',.85,bump=.35,esc=26,var=.18),AR_,sd=3,capas=7)
r=random.Random(8)
for i in range(70):
    u=r.random()**.8*.86; a=r.uniform(math.pi*.95,math.pi*2.05); k=int(u*7)/7; q=(u-k)*7; R0=3.15*.34*(1-u*.84)*(1.0-.22*q); z=3.15*(.13+.80*u)
    (esf(R0*math.cos(a),R0*math.sin(a),z,.075,mat(['#e02f35','#f1b52c','#3f8fe0','#e8e8f2','#b048d8'][i%5],.18,co=.8,me=.35),AR_,n=20) if i%2 else esf(R0*1.02*math.cos(a),R0*1.02*math.sin(a),z,.036,mat(CO[i%5],.4,em=9),AR_,n=10))
v=[]; 
for i in range(10): a=math.pi/2+i*math.pi/5; q=.26 if i%2==0 else .11; v.append((q*math.cos(a),0,q*math.sin(a)))
ES=malla(v+[(0,-.09,0),(0,.09,0)],[(i,(i+1)%10,10) for i in range(10)]+[((i+1)%10,i,11) for i in range(10)],mat('#ffd34a',.3,em=3.2),AR_); ES.location=(0,0,3.2)
# alfombra, sillón, mesa
AL=torno([(1.9,0),(1.93,.02),(1.9,.045),(1.55,.05)],mat('#b3242c',1,bump=.5,esc=90),SA,-.1,1.5,.0,n=72); AL.scale=(1.25,.85,1); q=torno([(1.62,0),(1.62,.055),(1.42,.055)],mat('#f1e2c4',1,bump=.5,esc=90),SA,-.1,1.5,.0,n=72); q.scale=(1.25,.85,1); q=torno([(1.42,0),(1.42,.06),(.1,.062)],mat('#2f6b4c',1,bump=.5,esc=90),SA,-.1,1.5,.0,n=72); q.scale=(1.25,.85,1)
SI=vac(-3.05,3.3,0,SA); SI.rotation_euler=(0,0,.5); T_=mat('#d98a2b',.9,bump=.2,esc=70); caja(0,0,.36,1.05,.95,.34,T_,SI,.12); caja(0,.42,.86,1.1,.26,1.05,T_,SI,.13)
for s in(-1,1): caja(s*.52,-.02,.55,.24,1.0,.62,T_,SI,.11); [caja(s*.42,k*.36,.09,.09,.09,.18,mat('#5a3219',.5),SI,.02) for k in(-1,1)]
caja(.05,.22,.72,.46,.16,.44,mat('#c2272d',.95,bump=.3,esc=60),SI,.08,rx=-.3)
# regalos
GI=[]; g=[(1.35,2.9,.62,.55,.5,'#d9303a','#ffd76a'),(2.15,2.7,.72,.6,.42,'#2f7fd6','#ffffff'),(2.75,2.35,.5,.5,.62,'#8b43c9','#ffd76a'),(1.75,2.15,.42,.42,.34,'#29a35a','#e8343c'),(3.35,1.9,.6,.5,.5,'#f0a62a','#c2272d'),(2.45,1.7,.46,.4,.32,'#e8e4da','#d9303a'),(-3.35,1.95,.5,.46,.42,'#29a35a','#ffd76a')]
for x,y,a,b,c,h1,h2 in g:
    q=vac(x,y,0,SA); q.rotation_euler=(0,0,R.uniform(-.35,.35)); k=vac(0,0,c/2,q); m2=mat(h2,.35,co=.4); caja(0,0,0,a,b,c,mat(h1,.4,co=.3),k,.025); caja(0,0,c*.40,a*1.06,b*1.06,c*.24,mat(h1,.4,co=.3),k,.02); caja(0,0,.01,a*.16,b*1.085,c*1.03,m2,k,.008); caja(0,0,.01,a*1.085,b*.16,c*1.03,m2,k,.008)
    for s in(-1,1): z=esf(s*.085,0,c/2+.075,.095,m2,k,(1.15,.55,.62)); z.rotation_euler=(0,s*-.5,0)
    GI.append((q,k,x,y,a,b,c))
# luces colgantes del techo
for j,y0 in enumerate((.6,3.3)):
    for i in range(33): u=i/32; w=(u*4)%1; esf(-3.8+7.6*u,y0,-.30-.26*(4*w*(1-w)),.045,mat(CO[(i+j)%5],.4,em=9),TEC,n=12)
    tubo([(-3.8+7.6*i/64,y0,-.24-.26*(4*((i/16)%1)*(1-(i/16)%1))) for i in range(65)],.008,mat('#20382a',.8),TEC)
# bandera de la casa de USA (cuadro)
mu=D.materials.new('cu'); mu.use_nodes=True; b=next(x for x in mu.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); im=mu.node_tree.nodes.new('ShaderNodeTexImage'); im.image=D.images.load(os.path.abspath('fus.png')); mu.node_tree.links.new(im.outputs[0],b.inputs['Base Color'])
me=D.meshes.new('q'); me.from_pydata([(-.42,0,-.23),(.42,0,-.23),(.42,0,.23),(-.42,0,.23)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); [setattr(uv.data[i],'uv',a) for i,a in enumerate(((0,0),(1,0),(1,1),(0,1)))]; me.materials.append(mu); o=link(D.objects.new('q',me),FON); o.location=(-3.35,A_-.09,2.25)
for a,b,c,d in((0,.27,1.0,.08),(0,-.27,1.0,.08),(-.46,0,.08,.6),(.46,0,.08,.6)): caja(-3.35+a,A_-.08,2.25+b,c,.07,d,mat('#d9a441',.3,me=.8),FON,.02)
# yeso que cae
YE=[(caja(0,0,-9,R.uniform(.06,.2),R.uniform(.06,.18),R.uniform(.03,.07),mat('#efe2cc',.9),SA,.01),RK[4+i%5][0]+R.uniform(0,.35),R.uniform(-2.4,3),R.uniform(-.2,2.2),R.uniform(-5,5)) for i in range(60)]
def area(x,y,z,tx,ty,tz,e,s,col,p):
    l=D.lights.new('a','AREA'); l.energy=e; l.size=s; l.color=col; o=link(D.objects.new('a',l),p); o.location=(x,y,z); o.rotation_euler=(Vector((tx,ty,tz))-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler(); return o
area(-3.2,-5,4.6,0,2,1,360,2.6,(1,.86,.68),SA); area(4.5,-4.5,2.6,.5,2,1.2,120,3,(.72,.84,1),SA); area(0,3.4,3.2,0,2.5,0,70,2.2,(1,.78,.5),SA)
# ============================== EXTERIOR (x+100)
EX=vac(100,0,0); NV=mat('#e9f1ff',.65,bump=.25,esc=5); n=90; v,f=[],[]
hg=lambda x,y:.16*math.sin(x*.5+1)*math.cos(y*.4)+.10*math.sin(x*1.1+y*.9)+(.9*ss((y-7)/14)*(1+.6*math.sin(x*.25)) if y>7 else 0)-(.16*math.exp(-(x*x+(y-2)**2)/16))
for j in range(n):
    for i in range(n): x,y=-34+68*i/(n-1),-9+48*j/(n-1); v.append((x,y,hg(x,y)))
malla(v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],NV,EX,True,sub=1)
r=random.Random(5); PV,PN=mat('#1c5b4d',.9,bump=.4,esc=20,var=.2),mat('#dfeaff',.75,bump=.2,esc=12)
for i in range(46):
    y=r.uniform(6.5,20); x=r.uniform(-15,15)*(1+y*.03)
    if abs(x)<4 and y<9: x+=7*(1 if x>0 else -1)
    pino(x,y,r.uniform(3,5.6),PV,EX,PN,i,5,hg(x,y)-.1)
for x,y,h in((-7.4,1.2,4.6),(7.6,.8,5.0),(-10,4,5.4),(10.4,4.2,5.6)): pino(x,y,h,PV,EX,PN,int(x*7+99),6,hg(x,y)-.1)
for i in range(9): # montañas
    x=-32+i*8; h=r.uniform(8,14); torno([(h*1.0,0),(h*.55,h*.42),(h*.2,h*.82),(0.05,h)],mat('#38538f',1,em=.12),EX,x,46+r.uniform(-3,3),-1,n=7,liso=False); torno([(h*.42,h*.56),(h*.2,h*.82),(.05,h*1.02)],mat('#c9d8ff',1,em=.25),EX,x,45.7,-1,n=7,liso=False)
esf(-13,60,24,3.0,mat('#fff2c8',1,em=2.6),EX)
r=random.Random(6); [esf(r.uniform(-60,60),70,r.uniform(9,80),r.uniform(.05,.16),mat('#ffffff',1,em=4),EX,n=6) for _ in range(420)]
# casa: 4 paredes y tejado que se sueltan
HX,HY,HZ=5.2,4.2,2.9; PW={}; TR=['#a35d34','#94522c','#b06a3e']
def troncos(q,l,eje,hu=()):
    for i in range(10):
        z=.15+i*.29; tr=[(-l/2-.18,l/2+.18)]
        for a,b,c,d in hu:
            if c<z<d: tr=[t for s in tr for t in(((s[0],a),(b,s[1])) if s[0]<a<b<s[1] else (s,)) if t[1]-t[0]>.05]
        for a,b in tr:
            o=tubo([(a,0,z),((a+b)/2,0,z),(b,0,z)] ,.155,mat(R.choice(TR),.6,bump=.5,esc=6,var=.14),q); o.data.use_fill_caps=True
VI=mat('#ffc861',.6,em=3.4)
for k,(x,y,rz,l) in dict(f=(0,-HY/2,0,HX),b=(0,HY/2,math.pi,HX),i=(-HX/2,0,-math.pi/2,HY),d=(HX/2,0,math.pi/2,HY)).items():
    q=vac(x,y,0,EX); e=vac(0,0,0,q); q.rotation_euler=(0,0,rz); PW[k]=(q,e,rz); vs=[(-1.95,-.75,1.0,2.2),(.75,1.95,1.0,2.2)] if k in 'fb' else [(-.7,.7,1.0,2.2)]; pu=[(-.55,.55,0,2.15)] if k=='f' else []
    troncos(e,l,0,vs+pu)
    for a,b,c,d in vs:
        caja((a+b)/2,.04,(c+d)/2,b-a,.06,d-c,VI,e,0)
        for m_,n_,w,h in(((a+b)/2,c-.02,b-a+.2,.13),((a+b)/2,d,b-a+.2,.13),(a,(c+d)/2,.13,d-c+.1),(b,(c+d)/2,.13,d-c+.1),((a+b)/2,(c+d)/2,.06,d-c),((a+b)/2,(c+d)/2,b-a,.06)): caja(m_,-.12,n_,w,.14,h,W_,e,.02)
        for i in range(6): esf(a+(i+.5)*(b-a)/6,-.22,c+.09,.13,mat('#f4f8ff',.7),e,(1.1,.8,.6),14)
    if pu:
        caja(0,-.02,1.05,1.06,.14,2.1,mat('#b3262c',.45,co=.4),e,.02); [caja(s*.25,-.10,z,.36,.05,.72,mat('#8d1c22',.5),e,.02) for s in(-1,1) for z in(.55,1.5)]; esf(.40,-.16,1.02,.06,mat('#f1c34a',.2,me=1),e)
        for i in range(30): a=i/30*6.283; esf(.27*math.cos(a),-.17,1.45+.27*math.sin(a),.07,VE,e,n=8); (i%6==0) and esf(.27*math.cos(a),-.24,1.45+.27*math.sin(a),.045,mat('#ffd34a',.3,em=4),e,n=10)
TJ=vac(0,0,HZ,EX); TK=vac(0,0,0,TJ); an=.66; lg_=3.55
for s in(-1,1):
    caja(s*1.42,0,.93,lg_,HY+1.1,.16,mat('#6b3c22',.7,bump=.3,esc=7),TK,.03,ry=s*an); o=caja(s*1.45,0,1.10,lg_-.05,HY+1.15,.26,mat('#eef4ff',.7,bump=.25,esc=4),TK,.12,ry=s*an)
    for y in(-HY/2-.45,HY/2+.45):
        for i in range(11): u=i/10; x=s*(.05+2.85*u); esf(x,y-.12*(1 if y<0 else -1),1.98-u*2.22,.06,mat(CO[i%5],.4,em=9),TK,n=10)
        for i in range(13): u=i/12; x=s*(.1+2.7*u); torno([(.045,0),(.03,-.12),(.004,-.24-.12*(i%3))],mat('#d7ebff',.12,co=.8),TK,x,y,1.86-u*2.12,n=8)
for y in(-HY/2,HY/2): malla([(-2.45,y-.06,-.05),(2.45,y-.06,-.05),(0,y-.06,1.85),(-2.45,y+.06,-.05),(2.45,y+.06,-.05),(0,y+.06,1.85)],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)],mat('#94522c',.6,bump=.5,esc=6,var=.14),TK)
torno([(.38,0),(.38,.05),(.34,.05)],W_,TK,0,-HY/2-.06,.85,n=30).rotation_euler=(math.pi/2,0,0); torno([(.30,0),(.30,.08)],VI,TK,0,-HY/2-.05,.85,n=30).rotation_euler=(math.pi/2,0,0)
for i in range(7): caja(1.35,.6,1.0+i*.2,.62,.62,.19,mat(PIE[i%4],.85,bump=.5,esc=14,var=.15),TK,.03)
caja(1.35,.6,2.42,.78,.78,.18,mat('#f2f6ff',.7),TK,.08)
ta=[(caja(0,0,-9,R.uniform(.5,1.3),.14,.16,mat(R.choice(TR),.6,bump=.4,esc=8),EX,.03),R.uniform(-1,1),R.uniform(0,2*math.pi),R.uniform(3.5,9),R.uniform(4,9.5),R.uniform(-9,9)) for _ in range(44)]
PO=[(esf(0,0,-9,1,mat('#f3f7ff',.9),EX,n=28),R.uniform(0,6.283),R.uniform(2.5,7.5),R.uniform(.10,.42),R.uniform(.1,1.3)) for _ in range(190)]
COP=[(esf(0,0,-9,R.uniform(.03,.062),mat('#ffffff',.9,em=.5),EX,n=8),R.uniform(-13,13),R.uniform(3.4,10),R.uniform(0,11),R.uniform(1.0,2.2),R.random()*6) for _ in range(420)]
SO=esf(0,0,-9,.5,mat('#f4f8ff',.75,bump=.3,esc=6),EX,(1,1,.4)) # nieve en la cabeza de USA
fa=vac(4.6,-1.7,0,EX); torno([(.17,0),(.13,.12),(.06,.2),(.05,2.9)],mat('#23293a',.4,me=.7),fa,n=16); torno([(.10,2.85),(.24,3.0),(.27,3.42),(.12,3.5)],mat('#ffd58a',.5,em=9),fa,n=6,liso=False); torno([(.36,3.44),(.1,3.72),(.02,3.8)],mat('#23293a',.4,me=.7),fa,n=6,liso=False); esf(0,0,3.68,.24,NV,fa,(1,1,.5))
ll=D.lights.new('p','POINT'); ll.energy=170; ll.color=(1,.66,.3); ll.shadow_soft_size=.25; lo=link(D.objects.new('p',ll),fa); lo.location=(-.1,-.55,3.1)
LC=D.lights.new('c','POINT'); LC.color=(1,.62,.25); LC.shadow_soft_size=1; lc=link(D.objects.new('c',LC),EX); lc.location=(0,-.4,1.5)
area(-8,-9,9,0,0,2,1250,5,(.62,.75,1),EX); area(6,-9,4,0,0,2,420,4,(1,.72,.48),EX); area(0,9,9,0,0,2,900,5,(.45,.62,1),EX)
wo=D.worlds.new('w'); S.world=wo; wo.use_nodes=True; bg=next(x for x in wo.node_tree.nodes if x.type=='BACKGROUND')
cd=D.cameras.new('c'); CAM=link(D.objects.new('c',cd)); S.camera=CAM; cd.sensor_width=36; cd.clip_end=400
# ============================== animación
def tiembla(t): return sum(k*math.exp(-6*(t-b))*math.sin((t-b)*52) for b,k in SH+[(B,.16)] if 0<t-b<1)
def camara(t):
    s=tiembla(t); w=lambda k:.012*math.sin(t*1.3+k)
    if t<T1: u=t/T1; p,o,l=(-.75+.25*u,-3.55-.55*u,1.18+.05*u),(-.52+.12*u,1.7,.86+.06*u),36
    elif t<T2: u=(t-T1)/(T2-T1); p,o,l=(-1.75-.05*u,-1.62-.10*u,1.02),(-.98,1.7,.93+.06*u),34
    elif t<T3: u=ss((t-T2)/(T3-T2)); p,o,l=(-.25+.25*u,-4.7-2.3*u,1.35+.35*u),(-.1+.1*u,2,1.15+.50*u),34
    elif t<T4: u=(t-T3)/(T4-T3); p,o,l=(-2.35-.1*u,-2.75+.35*u,1.02),(-2.72,1.05,1.0),35
    else:
        u=eo((t-T4)/1.7); z=ss((t-FIN+.42)/.42); v=mue(t-B,.9,4.2) if t>B else 0; p,o,l=(100-.9+.5*u,-11.4-6.4*v,1.55+.35*v),(100.0-.35*v,0,2.35+1.75*v+30*z*z),33
    return Vector(p)+Vector((w(0)+s*.6,0,w(2)+s)),Vector(o)+Vector((s*.4,0,s*.6)),l
def ext(t):
    """India y USA fuera, tejado"""
    u=t-B; r=1.55+1.35*mue(u,1.9,4.6)+.10*ss(u/1.6) if u>0 else 1.5+.05*(t-T4)/.28; z=r*.97; k=1+.10*math.exp(-5*max(u,0))*math.sin(max(u,0)*20); q=max(0,u); xu=-2.9-1.2*eo(q/.7); zu=.62+max(0,2.6*q-4.9*q*q*1.15) if q>0 else -5
    if q>0: q2=max(0,q-.46); zu=.62+max(0,(2.6*q-5.65*q*q)) + max(0,(1.3*q2-5.6*q2*q2))
    return r,z,k,xu,zu
def anima(t):
    den=t<T4; bg.inputs[0].default_value=(*lin('#33406a' if den else '#1a2f72'),1); bg.inputs[1].default_value=.35 if den else .55
    p,o,l=camara(t); CAM.location=p; CAM.rotation_euler=(o-p).to_track_quat('-Z','Y').to_euler(); cd.lens=l
    if den:
        x,y,z,a,b,c=india(t); IND.location=(x,y,z); IND.scale=(a,b,c); IND.rotation_euler=(0,.05*math.sin(t*4)*(t<6),0); X,Y,Z_,a2,b2,c2=usa(t); USA.location=(X,Y,Z_); USA.scale=(a2,b2,c2); USA.rotation_euler=(0,.05*math.sin(t*5+1),0)
        LF.energy=95*(1+.25*math.sin(t*17)+.15*math.sin(t*29+1))
        for f_,i in FU_: h=.8+.45*math.sin(t*(9+i)+i*2); f_.scale=(.085,.07,.17*h); f_.location.z=.30+.13*h
        for i,c_ in enumerate(CN): c_.location=((math.sin(i*78.233)*43758.5453)%1.6-.8+.05*math.sin(t*2+i),-.02,.76-((t*(.22+.12*((i*.37)%1))+(math.sin(i*12.9898)*43758.5453)%1)%1)*1.5)
        for i,(q,k,gx,gy,ga,gb,gc) in enumerate(GI):
            e=1-((gy-y)/b)**2; bo=x+a*math.sqrt(max(0,e)) if e>0 else -9; bi=x-a*math.sqrt(max(0,e)) if e>0 else 9
            if gx>0: d=max(0,bo+ga*.55-gx); nx=min(L_-.35,gx+d); ny=gy-max(0,gx+d-nx)*.7; q.location=(nx,ny,.38*ss(max(0,gx+d-nx)/1.2)); k.rotation_euler=(0,min(1.2,d*.55)*(1 if i%2 else .6),d*.5)
        e=max(0,x+a*.93-2.35); AR_.rotation_euler=(-.10*ss(e),min(.42,e*.36),0); AR_.location=(min(3.35,3.0+e*.3),4.0+.35*ss(e),0)
        g=ss((a-1.9)/1.4); TEC.location.z=H_+.05*g+tiembla(t)*.35; PD.rotation_euler=(0,.03*g,0); SI.location.x=-3.05-.0*g
        for o_,t0,yx,yy,w in YE: q=t-t0; o_.location=(yx,yy-1.2,max(.05,H_-.1-4.9*q*q)) if q>0 else (0,0,-9); o_.rotation_euler=(w*min(q,.8),w*.7*min(q,.8),0)
    else:
        r,z,k,xu,zu=ext(t); u=t-B; IND.location=(100,0,z if u>0 else 1.5); IND.scale=(r/k**.5,r/k**.5,r*k) if u>0 else (.1,.1,.1); IND.rotation_euler=(0,0,0); USA.location=(100+xu,-3.7,zu); USA.scale=(.62,)*3; USA.rotation_euler=(0,-2*math.pi*(1-eo(u/.75)) if u>0 else 0,0); LC.energy=260 if u<=0 else 60
        tem=.05*math.sin(t*95)*(u<0); hin=.10*ss((t-T4)/.28)
        for k_,(q,e,rz) in PW.items():
            if u<=0: e.rotation_euler=(-hin+tem,0,0) if 0 else (hin*.9+tem,0,0); e.scale=(1+hin,1,1+hin*.3)
            else: an_=min(math.pi/2,.1+8.5*u*u+1.6*u); an_=an_ if an_<math.pi/2 else math.pi/2-.10*math.exp(-6*(u-.36))*abs(math.sin((u-.36)*16)); e.rotation_euler=(an_,0,0); e.location=(0,-1.3*eo(u/.5),.1)
        if u<=0: TJ.location=(tem,0,HZ+.22*ss((t-T4)/.28)); TK.scale=(1,1,1); TJ.rotation_euler=(0,tem*.6,0)
        else:
            top=z+r*k; y0=HZ+.22; zt=max(top-1.05,y0+13.*u-15*u*u) if u<.9 else top-1.05; zt=max(zt,top-1.05); TJ.location=(.25*eo(u),0,zt); TJ.rotation_euler=(.05,.20*mue(u-.35,2.2,4) if u>.35 else -.5*u,.1); TK.scale=(.88,)*3
        for i,(o_,a,b_,vr,vz,w) in enumerate(ta): q=max(0,u); o_.location=(a*2+math.cos(b_)*vr*q,-1.2+math.sin(b_)*vr*q*.8,max(.1,1.6+vz*q-9.5*q*q)) if u>0 else (0,0,-9); w_=min(q,(vz+math.sqrt(vz*vz+60))/19); o_.rotation_euler=(w*w_,w*.6*w_,w*.8*w_)
        for o_,a,v_,s_,h in PO: q=u; e=eo(q/1.1); o_.location=(math.cos(a)*(2.2+v_*e),math.sin(a)*(1.8+v_*e*.7)-.5,h*.6+1.0*e*h) if 0<u<.95 else (0,0,-9); o_.scale=(s_*(.5+1.0*e)*(1-ss((q-.18)/.72))+.001,)*3
        for i,(o_,cx,cy,cz,vv,ph) in enumerate(COP): o_.location=(cx+.4*math.sin(t*1.4+ph),cy,(cz-t*vv)%11)
        SO.location=(xu,-3.7,zu+.55) if u>.62 else (0,0,-9)
    C.view_layer.update()
def prep(w,h,sp):
    S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=sp; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.04; S.cycles.use_denoising=True; S.cycles.denoiser='OPENIMAGEDENOISE'; S.cycles.max_bounces=5; S.cycles.diffuse_bounces=3; S.cycles.glossy_bounces=2; S.cycles.transmission_bounces=2; S.cycles.caustics_reflective=S.cycles.caustics_refractive=False; S.cycles.sample_clamp_indirect=4; S.render.use_persistent_data=True; S.cycles.seed=7
    S.render.resolution_x,S.render.resolution_y=w,h; S.render.resolution_percentage=100
    for v in('Khronos PBR Neutral','AgX','Standard'):
        try: S.view_settings.view_transform=v; break
        except Exception: pass
    S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=97
if __name__=='__main__':
    import time; W,H,sp=map(int,sys.argv[1].split('x')); prep(W,H,sp); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
    fr=[float(a) for a in sys.argv[4:]] if sys.argv[3]=='f' else [i/60 for i in range(int(sys.argv[4]),int(sys.argv[5]),int(os.environ.get('PASO','1')))]
    for t in fr: z=time.time(); anima(t); S.render.filepath=os.path.abspath(f'{out}/{round(t*60):05d}.jpg'); bpy.ops.render.render(write_still=True); print('CUADRO',round(t,2),round(time.time()-z,1),flush=True)
