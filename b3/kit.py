"""piezas para los escenarios de la historia de India (1 u = radio de bola ~1.4)"""
from base import *
_torno=torno
def torno(per,m,p=None,x=0,y=0,z=0,n=40,liso=True,on=None):
    if tuple(per[0])!=tuple(per[-1]): return _torno(per,m,p,x,y,z,n,liso,on)
    v=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),h) for r,h in per[:-1] for i in range(n)]; c=len(per)-1; o=malla(v,[(j*n+i,j*n+(i+1)%n,((j+1)%c)*n+(i+1)%n,((j+1)%c)*n+i) for j in range(c) for i in range(n)],m,p,liso); o.location=(x,y,z); return o
def rgb(h): return (*lin(h),1)
def mladr(a,b,m='#cdbfa5',esc=2.2,ro=.85,alto=.25,ancho=.5):
    M=D.materials.new('l'); M.use_nodes=True; n=M.node_tree; p=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED'); t=n.nodes.new('ShaderNodeTexBrick'); g=n.nodes.new('ShaderNodeTexCoord'); mp=n.nodes.new('ShaderNodeMapping'); 
    # coordenada: usa (x+y, z)
    s=n.nodes.new('ShaderNodeSeparateXYZ'); c=n.nodes.new('ShaderNodeCombineXYZ'); a_=n.nodes.new('ShaderNodeMath'); a_.operation='ADD'; n.links.new(g.outputs['Object'],s.inputs[0]); n.links.new(s.outputs[0],a_.inputs[0]); n.links.new(s.outputs[1],a_.inputs[1]); n.links.new(a_.outputs[0],c.inputs[0]); n.links.new(s.outputs[2],c.inputs[1]); n.links.new(c.outputs[0],t.inputs['Vector'])
    t.inputs['Color1'].default_value=rgb(a); t.inputs['Color2'].default_value=rgb(b); t.inputs['Mortar'].default_value=rgb(m); t.inputs['Scale'].default_value=esc; t.inputs['Mortar Size'].default_value=.018; t.inputs['Brick Width'].default_value=ancho; t.inputs['Row Height'].default_value=alto; p.inputs['Roughness'].default_value=ro
    q=n.nodes.new('ShaderNodeBump'); q.inputs['Strength'].default_value=.5; q.inputs['Distance'].default_value=.03; q.invert=True; n.links.new(t.outputs['Fac'],q.inputs['Height']); n.links.new(q.outputs[0],p.inputs['Normal']); n.links.new(t.outputs['Color'],p.inputs['Base Color']); return M
def magua(h='#1f7f9c',ro=.08,esc=1.3,bump=.35):
    M=D.materials.new('w'); M.use_nodes=True; n=M.node_tree; p=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED'); p.inputs['Base Color'].default_value=rgb(h); p.inputs['Roughness'].default_value=ro; p.inputs['Specular IOR Level'].default_value=.6
    g=n.nodes.new('ShaderNodeTexCoord'); t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=esc; t.inputs['Detail'].default_value=6; mp=n.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,2.6,1); n.links.new(g.outputs['Object'],mp.inputs[0]); n.links.new(mp.outputs[0],t.inputs['Vector']); q=n.nodes.new('ShaderNodeBump'); q.inputs['Strength'].default_value=bump; q.inputs['Distance'].default_value=.12; n.links.new(t.outputs[0],q.inputs['Height']); n.links.new(q.outputs[0],p.inputs['Normal']); return M
def suelo(m,x0=-40,x1=40,y0=-12,y1=70,z=0): return malla([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m)
def ruido(x,y,s=1.,sd=0): return (math.sin(x*.7*s+sd)*math.cos(y*.9*s+sd*1.7)+.5*math.sin(x*1.7*s+y*1.3*s+sd*2.1)+.25*math.sin(x*3.9*s-y*3.1*s+sd))/1.75
def terreno(h,m,x0=-45,x1=45,y0=-12,y1=80,n=110,k=None):
    v=[(x0+(x1-x0)*i/(n-1),y0+(y1-y0)*(j/(n-1))**1.3) for j in range(n) for i in range(n)]; return malla([(x,y,h(x,y)) for x,y in v],[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],m,k,True)
def sierra(y,al,m,an=14,x0=-90,x1=90,sd=1,prof=22,nieve=None,n=200,nn=26):
    q=random.Random(sd); P=[(q.uniform(x0,x1),q.uniform(.5,1),q.uniform(.6,1.4)) for _ in range(int((x1-x0)/an*1.8))]
    def h(x,v): return max(al*a*max(0,1-abs(x-p)/(an*w))**1.15 for p,a,w in P)*(1-abs(v)**1.3)
    V=[(x0+(x1-x0)*i/(n-1),y+prof*(2*j/(nn-1)-1)*.5,h(x0+(x1-x0)*i/(n-1)+1.2*math.sin(j*1.9+i*.7),2*j/(nn-1)-1)+al*.05*ruido(i*.9,j*2.2,1,sd)) for j in range(nn) for i in range(n)]; o=malla(V,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(nn-1) for i in range(n-1)],m)
    if nieve:
        o.data.materials.append(nieve)
        for p in o.data.polygons:
            if p.center.z>al*(.42+.10*math.sin(p.center.x*1.7)): p.material_index=1
    return o
def roca(x,y,z,r,m,sd=1,s=(1,1,1),p=None,sub=3):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub+1,radius=1); o=C.object; q=random.Random(sd); a=[q.uniform(0,9) for _ in range(6)]
    for v in o.data.vertices:
        c=v.co; k=1+.22*math.sin(c.x*2.3+a[0])*math.cos(c.y*2.7+a[1])+.12*math.sin(c.z*4.1+a[2]+c.x*3)+.06*math.sin(c.y*9+a[3])*math.sin(c.z*8+a[4]); v.co=c*k
    for g in o.data.polygons: g.use_smooth=sub>2
    o.data.materials.append(m); o.location=(x,y,z); o.scale=[r*t for t in s]; o.rotation_euler=(0,0,q.uniform(0,6)); 
    if p: o.parent=p
    return o
def cil(x,y,z,r,h,m,p=None,n=32,r2=None): return torno([(r,0),(r if r2 is None else r2,h)],m,p,x,y,z,n)
def col_(x,y,z,h,r,m,p=None,n=24): 
    q=vac(x,y,z,p); caja(0,0,.12*h/3,r*3,r*3,.24*h/3,m,q,.03); torno([(r*1.25,.08*h),(r*1.3,.11*h),(r,.14*h),(r*.9,.80*h),(r*1.25,.84*h),(r*1.1,.87*h),(r*1.7,.95*h),(r*1.7,h)],m,q,n=n); return q
def arco(x,y,z,w,h,e,ap,ah,m,p=None,punta=.35,rz=0,n=14,m2=None):
    """muro w x h, espesor e, con vano ap x ah acabado en arco apuntado"""
    q=vac(x,y,z,p); q.rotation_euler=(0,0,rz); a=ap/2; hs=ah-a*(1+punta)
    A=[(-a,0),(-a,hs)]+[(-a*math.cos(u*math.pi/2/n)**(1-.25*punta),hs+a*(1+punta)*math.sin(u*math.pi/2/n)**(1+.45*punta)) for u in range(1,n)]+[(0,ah)]; A=A+[(-u,v) for u,v in A[-2::-1]]
    # tiras verticales por encima del arco + jambas
    V,F=[],[]
    def pris(P):
        k=len(V); c=len(P); V.extend([(u,-e/2,v) for u,v in P]+[(u,e/2,v) for u,v in P]); F.append(tuple(range(k,k+c))); F.append(tuple(range(k+2*c-1,k+c-1,-1))); F.extend([(k+(i+1)%c,k+i,k+c+i,k+c+(i+1)%c) for i in range(c)])
    pris([(-w/2,0),(-a,0),(-a,h),(-w/2,h)]); pris([(a,0),(w/2,0),(w/2,h),(a,h)])
    for (u0,v0),(u1,v1) in zip(A[1:-1],A[2:-1]): 
        if u1>u0+1e-6: pris([(u0,v0),(u1,v1),(u1,h),(u0,h)])
    malla(V,F,m,q)
    if m2: caja(0,e*.45,ah/2,ap*1.05,e*.12,ah,m2,q,0)
    return q
def cupula(x,y,z,r,m,p=None,bulbo=1.12,alto=1.25,pin=None,n=48):
    P=[(r*.95,0)]+[(r*(math.cos(a)**.8)*(1+(bulbo-1)*math.sin(2*a)),r*alto*math.sin(a)**.92) for a in [i/18*math.pi/2 for i in range(1,18)]]+[(r*.03,r*alto*1.06)]; torno(P,m,p,x,y,z,n)
    g=pin or mat('#e3b34d',.25,me=1); torno([(r*.10,0),(r*.03,r*.08),(r*.09,r*.16),(r*.02,r*.24),(r*.06,r*.30),(.004,r*.5)],g,p,x,y,z+r*alto*1.04,n=16)
def minar(x,y,z,h,r,m,p=None,pisos=3,cup=None):
    q=vac(x,y,z,p)
    for i in range(pisos):
        a,b=i/pisos,(i+1)/pisos; ra=r*(1-.32*a); rb=r*(1-.32*b); torno([(ra,h*a),(rb*1.02,h*b-.04*h),(rb*1.5,h*b-.015*h),(rb*1.5,h*b),(rb,h*b)],m,q,n=28,on=(lambda t,j:.04*math.cos(16*t)))
    [cil(.8*r*math.cos(k*math.pi/3),.8*r*math.sin(k*math.pi/3),h,.10*r,.7*r,m,q,8) for k in range(6)]; cupula(0,0,h+.7*r,.95*r,cup or m,q,n=24); return q
def escal(x,y,z,w,n,h,f,m,p=None,rz=0,bis=.02):
    q=vac(x,y,z,p); q.rotation_euler=(0,0,rz); [caja(0,i*f+f*(n-i)/2,h*(i+.5),w,f*(n-i),h,m,q,bis) for i in range(n)]; return q
def palmera(x,y,h,p=None,sd=1,z=0,inc=.12):
    q=random.Random(sd); k=vac(x,y,z,p); a0=q.uniform(0,6); P=[(inc*h*(i/8)**2*math.cos(a0),inc*h*(i/8)**2*math.sin(a0),h*i/8) for i in range(9)]; tubo(P,.035*h**.6+.05,mat('#8a6a48',.9,bump=.6,esc=14,var=.15),k); tx,ty,tz=P[-1]; g=mat(q.choice(['#3e8a34','#4f9c3a','#357a38']),.55,var=.2,esc=5,co=.2)
    V,F=[],[]
    for i in range(13):
        a=i*2.399+a0; L=h*.42*q.uniform(.85,1.1); up=q.uniform(.15,.75); ca,sa=math.cos(a),math.sin(a); N=9; pr=None
        for j in range(N):
            u=j/(N-1); r=L*u; zz=tz+L*(up*u-1.05*u*u); w=.13*L*math.sin(math.pi*min(1,u*.93+.06))**.7; k0=len(V); V+= [(tx+ca*r-sa*w,ty+sa*r+ca*w,zz-.35*w),(tx+ca*r,ty+sa*r,zz),(tx+ca*r+sa*w,ty+sa*r-ca*w,zz-.35*w)]
            if pr is not None: F+=[(pr,pr+1,k0+1,k0),(pr+1,pr+2,k0+2,k0+1)]
            pr=k0
    malla(V,F,g,k,True); [esf(tx+.13*math.cos(i*2.1),ty+.13*math.sin(i*2.1),tz-.12,.10,mat('#7a5a30',.6),k,n=12) for i in range(3)]; return k
def baniano(x,y,h,p=None,sd=1,z=0):
    k=vac(x,y,z,p); q=random.Random(sd); m=mat('#7a5c40',.9,bump=.8,esc=7,var=.18); torno([(.20*h,0),(.13*h,.10*h),(.10*h,.30*h),(.12*h,.46*h)],m,k,n=22,on=lambda t,j:.16*math.sin(5*t+j)+.08*math.sin(11*t))
    for i in range(7): a=i*.9; r=h*.46; tubo([(0,0,.36*h),(.35*r*math.cos(a),.35*r*math.sin(a),.52*h),(r*math.cos(a),r*math.sin(a),.60*h)],.035*h,m,k); rr=q.uniform(.5,.95)*r; tubo([(rr*math.cos(a),rr*math.sin(a),.60*h),(rr*math.cos(a)*1.02,rr*math.sin(a),.3*h),(rr*math.cos(a),rr*math.sin(a),0)],.012*h,m,k)
    for i in range(11): a=i*2.4; r=h*.46*math.sqrt((i+.5)/11); copa(r*math.cos(a),r*math.sin(a),h*(.72+.10*q.random()),h*.24,q.choice(['#3f8a37','#4d9a3c','#37793a']),k,sd+i,7)
    return k
def vasija(x,y,z,s,col='#b8653a',p=None): return torno([(.20*s,0),(.36*s,.16*s),(.42*s,.38*s),(.34*s,.60*s),(.17*s,.72*s),(.17*s,.80*s),(.25*s,.88*s),(.20*s,.86*s),(.12*s,.70*s)],mat(col,.7,bump=.1,esc=20,var=.08),p,x,y,z,n=30)
def saco(x,y,z,s,col,cont,p=None,sd=1): torno([(.40*s,0),(.50*s,.10*s),(.48*s,.45*s),(.42*s,.62*s),(.47*s,.70*s),(.40*s,.68*s)],mat(col,.95,bump=.5,esc=26),p,x,y,z,n=26,on=lambda a,j:.04*math.sin(7*a+j+sd)); torno([(.40*s,.60*s),(.30*s,.74*s),(.12*s,.86*s),(.01,.90*s)],mat(cont,.7,bump=1.,esc=40/s),p,x,y,z,n=26)
def tienda(x,y,s,c1,c2,p=None,rz=0,z=0):
    q=vac(x,y,z,p); q.rotation_euler=(0,0,rz); n=16
    for i in range(n):
        a,b=2*math.pi*i/n,2*math.pi*(i+1)/n; f=lambda a,r,h:(r*math.cos(a)*s,r*math.sin(a)*s,h*s); 
        if 10<=i<=13 and i in(11,12): pass
        else: malla([f(a,1,0),f(b,1,0),f(b,1,.8),f(a,1,.8)],[(0,1,2,3)],mat(c1 if i%2 else c2,.9),q)
        malla([f(a,1.12,.74),f(b,1.12,.74),f(b,.05,1.7),f(a,.05,1.7)],[(0,1,2,3)],mat(c1 if i%2 else c2,.9),q)
    cil(0,0,1.65*s,.03*s,.5*s,mat('#6b4526',.7),q,8); malla([(0,0,2.1*s),(.5*s,0,1.98*s),(0,0,1.84*s)],[(0,1,2)],mat(c1,.8),q); return q
def elefante(x,y,s,p=None,rz=0,torre=False,z=0,gala=None):
    q=vac(x,y,z,p); q.rotation_euler=(0,0,rz); q.scale=(s,s,s); g=mat('#7d7f88',.85,bump=.35,esc=9,var=.10); gc=mat('#8f8f98',.85,bump=.3,esc=9); cl=mat('#efe6d0',.4)
    esf(0,0,1.75,1.0,g,q,(1.35,.92,.95),36)
    for sx in(-.8,.75):
        for sy in(-.45,.45): torno([(.30,0),(.31,.08),(.25,.25),(.27,.9),(.36,1.5)],g,q,sx,sy,0,20); [esf(sx+.24*math.cos(k),sy+.24*math.sin(k),.09,.075,cl,q,n=8) for k in(-.9,-.3,.3)]
    esf(1.55,0,2.25,.66,g,q,(.95,.95,1.0),32); esf(1.62,0,2.68,.40,g,q,(.8,1.25,.7),24)
    for sy in(-1,1): esf(1.28,sy*.80,2.25,.58,gc,q,(.22,.85,1.05),24).rotation_euler=(sy*.25,0,sy*.5); tubo([(1.95,sy*.27,1.95),(2.35,sy*.32,1.72),(2.75,sy*.28,1.92)],.075,cl,q); esf(2.02,sy*.40,2.42,.075,mat('#14131c',.2,co=.6),q,n=12); esf(2.07,sy*.40,2.45,.025,mat('#ffffff',.3,em=3),q,n=8)
    tubo([(2.1,0,2.2),(2.5,0,1.8),(2.55,0,1.1),(2.6,0,.55),(2.9,0,.35),(3.05,0,.55)],.17,g,q); tubo([(-1.3,0,2.0),(-1.55,0,1.6),(-1.5,0,1.0)],.05,g,q)
    if gala or torre:
        c=mat(gala or '#c4282f',.8,var=.05); esf(-.05,0,1.80,1.03,c,q,(1.0,.95,.95),32); torno([(1.0,0),(1.02,.10)],mat('#e8b93f',.35,me=.8),q,-.05,0,1.72,36).scale=(1.03,.97,1); esf(1.72,0,2.55,.36,c,q,(.9,1.0,.7),20); esf(2.10,0,2.55,.10,mat('#e8b93f',.3,me=1),q,n=12)
    if torre:
        w=mat('#8a5a30',.7,bump=.3,esc=8,var=.12); caja(-.05,0,2.80,1.5,1.3,.12,w,q); [caja(-.05+a*.68,b*.58,3.25,.10,.10,.9,w,q) for a in(-1,1) for b in(-1,1)]
        for zz in(3.05,3.35,3.62): [caja(-.05,b*.60,zz,1.5,.06,.16,w,q) for b in(-1,1)]; [caja(-.05+a*.70,0,zz,.06,1.2,.16,w,q) for a in(-1,1)]
        caja(-.05,0,4.35,.06,.06,1.3,w,q); malla([(-.05,0,4.95),(.8,0,4.75),(-.05,0,4.5)],[(0,1,2)],mat('#e8b93f',.8),q)
    return q
def buey(x,y,s,p=None,rz=0,col='#efe8dc',z=0):
    q=vac(x,y,z,p); q.rotation_euler=(0,0,rz); q.scale=(s,s,s); g=mat(col,.85,var=.05); esf(0,0,1.0,.55,g,q,(1.5,.8,.85),28); esf(.45,0,1.45,.26,g,q,(1.1,.8,1.0),20); esf(1.05,0,1.35,.30,g,q,(1.15,.8,.9),24); esf(1.36,0,1.24,.17,mat('#c9b7a4',.8),q,(1,1,.85),18)
    for a in(-.6,.55):
        for b in(-.28,.28): torno([(.11,0),(.09,.1),(.08,.5),(.14,.9)],g,q,a,b,0,14); torno([(.12,0),(.10,.09)],mat('#4a3a30',.7),q,a,b,0,14)
    for b in(-1,1): tubo([(1.0,b*.14,1.55),(1.02,b*.34,1.72),(1.08,b*.30,2.05)],.045,mat('#5a4636',.5),q); esf(1.24,b*.21,1.42,.05,mat('#14131c',.2,co=.6),q,n=10); esf(.88,b*.34,1.42,.13,g,q,(.6,1.2,.5),12)
    tubo([(-.8,0,1.3),(-1.0,0,1.0),(-.98,0,.45)],.03,g,q); esf(-.98,0,.42,.07,mat('#3b2d24',.9),q,n=8); return q
def rueda(x,y,z,r,m,p=None,rad=10,e=.10,mh=None):
    q=vac(x,y,z,p); 
    o=torno([(r*.86,-e/2),(r,-e/2),(r,e/2),(r*.86,e/2),(r*.86,-e/2)],mh or m,q,n=40); o.rotation_euler=(math.pi/2,0,0); a=torno([(r*.2,-e*.8),(r*.2,e*.8)],m,q,n=20); a.rotation_euler=(math.pi/2,0,0)
    for i in range(rad): b=caja(0,0,0,r*1.75,e*.6,r*.08,m,q,.01); b.rotation_euler=(0,math.pi*i/rad,0)
    return q
def carro(x,y,s,p=None,rz=0,carga=True,z=0):
    q=vac(x,y,z,p); q.rotation_euler=(0,0,rz); q.scale=(s,s,s); w=mat('#8a5a30',.8,bump=.3,esc=8,var=.14); caja(0,0,.85,2.2,1.3,.12,w,q); [caja(0,b*.62,1.1,2.2,.06,.4,w,q) for b in(-1,1)]; [rueda(0,b*.80,.6,.6,w,q) for b in(-1,1)]; [caja(1.9,b*.30,.85,1.9,.09,.09,w,q) for b in(-1,1)]
    if carga: [saco(-.7+.7*i,-.2+.35*(i%2),.92,.9,'#cdb68a','#e8d9a8',q,i) for i in range(3)]
    return q
def barco(x,y,s,p=None,rz=0,c='#8a5a30',vela='#f2ead6',z=0,mast=1,franja=None,proa=None):
    q=vac(x,y,z,p); q.rotation_euler=(0,0,rz); q.scale=(s,s,s); w=mat(c,.75,bump=.35,esc=6,var=.14); N=18; M_=9; V=[]
    for i in range(N):
        u=-1+2*i/(N-1); w_=.95*(1-abs(u)**2.6)**.7+.02; sh=.9+.75*abs(u)**2.5
        for j in range(M_): a=math.pi*j/(M_-1); V.append((u*3.0,-math.cos(a)*w_,sh-(sh+.35*(1-u*u)**.5)*math.sin(a)**.8))
    malla(V,[(i*M_+j,i*M_+j+1,(i+1)*M_+j+1,(i+1)*M_+j) for i in range(N-1) for j in range(M_-1)],w,q,True)
    malla([(u*2.7,b*.85*(1-abs(u)**2.6)**.7,.72) for u in[-1+2*i/11 for i in range(12)] for b in(-1,1)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(11)],mat('#b07a45',.8,bump=.2,esc=9),q)
    for b in(-1,1): tubo([(-3+6*i/16,b*(.95*(1-abs(-1+2*i/16)**2.6)**.7+.03),.92+.75*abs(-1+2*i/16)**2.5) for i in range(17)],.06,mat(franja or '#5e3a1c',.6),q)
    for k in range(mast):
        mx=0 if mast==1 else (-1.3+2.6*k/(mast-1)); H=4.6 if mast==1 or k==1 or mast==2 else 3.6; cil(mx,0,.6,.09,H,mat('#6b4526',.7),q,14,.05); tubo([(mx,-1.5,.6+H*.88),(mx,1.5,.6+H*.88)],.05,mat('#6b4526',.7),q)
        P=[];n=10
        for a in range(n):
            for b in range(n): u,v=a/(n-1),b/(n-1); P.append((mx+.62*math.sin(math.pi*u)*math.sin(math.pi*(.15+.7*v)),(-1.45+2.9*v)*(1-.06*math.sin(math.pi*u)),.6+H*(.86-.62*u)))
        o=malla(P,[(a*n+b,a*n+b+1,(a+1)*n+b+1,(a+1)*n+b) for a in range(n-1) for b in range(n-1)],mat(vela,.9,var=.04,esc=2),q,True)
        if franja: 
            o.data.materials.append(mat(franja,.9))
            for i,g in enumerate(o.data.polygons): g.material_index=1 if (i//(n-1)) in(3,4,5) and 1<=i%(n-1)<=7 else 0
    if proa: esf(3.05,0,1.75,.26,mat(proa,.3,me=.9),q,n=18)
    return q
def bandereta(x,y,z,h,c,p=None,m=None,l=1.0): cil(x,y,z,.03,h,m or mat('#6b4526',.7),p,8); malla([(x,y,z+h),(x+l*.5,y+.05,z+h-.12),(x+l,y,z+h-.05),(x+l,y,z+h-.45),(x+l*.5,y+.05,z+h-.52),(x,y,z+h-.42)],[(0,1,4,5),(1,2,3,4)],mat(c,.85),p)
def antorcha(x,y,z=0,p=None,e=40): cil(x,y,z,.04,1.3,mat('#4a3420',.8),p,8); torno([(.03,0),(.10,.08),(.07,.24),(.005,.42)],mat('#ff9a2a',.5,em=5),p,x,y,z+1.28,12); punto(x,y-.05,z+1.6,e,(1,.62,.28),.12,p)
def casa_(x,y,w,d,h,m,p=None,puerta='#5e3a22',vent=True,rz=0,z=0,techo=None,sd=1):
    q=vac(x,y,z,p); q.rotation_euler=(0,0,rz); caja(0,0,h/2,w,d,h,m,q,.05); t=techo or m; caja(0,0,h+.06,w+.16,d+.16,.12,t,q,.03); [caja(a*(w/2-.02),0,h+.22,.12,d+.1,.24,t,q,.03) for a in(-1,1)]; [caja(0,a*(d/2-.02),h+.22,w+.1,.12,.24,t,q,.03) for a in(-1,1)]
    caja(-.18*w,-d/2-.01,.75,.72,.06,1.5,mat(puerta,.8,bump=.2),q,.02); 
    if vent: [caja(a*w,-d/2-.01,h*.68,.36,.06,.36,mat('#2a1d18',.9),q,.01) for a in(-.32,.08,.32) if w>2.2 or a>0]
    return q
def luzdia(rx=.85,rz=-.6,e=3.4,col=(1,.93,.80),arr='#4aa3e6',aba='#fbe6c6',fu=.85): cielo(arr,aba,fu); return sol(rx,rz,e,col,.04)
def noche(fu=.5,arr='#070d2c',aba='#2a356f',luna=(1,.6)): cielo(arr,aba,fu); return sol(.9,luna[1],.55*luna[0],(.62,.74,1),.02)
def estrellas(n=300,y=90,sd=3): q=random.Random(sd); m=mat('#ffffff',1,em=5); [esf(q.uniform(-85,85),y,q.uniform(8,75),q.uniform(.07,.20),m,None,n=6) for _ in range(n)]
def hierba(n,zx,zy,hf=lambda x,y:0,col='#6cae3f',sd=3,alt=(.08,.22),p=None):
    q=random.Random(sd); vv,ff=[],[]
    for _ in range(n):
        x,y=q.uniform(*zx),q.uniform(*zy); a=q.uniform(0,3.14); h=q.uniform(*alt); w=.018; k=len(vv); z=hf(x,y); dx,dy=math.cos(a)*w,math.sin(a)*w; vv+=[(x-dx,y-dy,z),(x+dx,y+dy,z),(x+q.uniform(-.06,.06),y+q.uniform(-.06,.06),z+h)]; ff.append((k,k+1,k+2))
    malla(vv,ff,mat(col,.9,var=.25,esc=3),p)
def niebla(d=.012,col=(.9,.92,1)): 
    w=S.world.node_tree; o=next(x for x in w.nodes if x.type=='OUTPUT_WORLD'); v=w.nodes.new('ShaderNodeVolumeScatter'); v.inputs['Density'].default_value=d; v.inputs['Color'].default_value=(*col,1); w.links.new(v.outputs[0],o.inputs['Volume'])
