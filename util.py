from motor import *
def cuarto(w,d,h,muro,suelo_,zoc='#7a4a2a',y0=3.6,mad=True,luz_=(1,.92,.80),e=520,rayas=None):
    """habitación: fondo en y=y0, abierta por delante"""
    if mad:
        q=random.Random(int(w*7+h)); 
        for i in range(int(w/.62)+1): x=-w/2+.31+i*.62; caja(x,y0-d/2,-.05,.60,d,.1,mat(suelo_,.35,co=.4,bump=.12,esc=6,var=.10+.05*q.random()),None,.008)
    else:
        n=int(w/1.05)
        for i in range(n):
            for j in range(int(d/1.05)): caja(-w/2+.52+i*1.05,y0-.52-j*1.05,-.05,1.035,1.035,.1,mat(suelo_ if (i+j)%2 else '#f4ecdc',.18,co=.7,var=.04),None,.01)
    caja(0,y0-d/2,-.13,w+.6,d+.6,.12,mat(suelo_,.8),None,0); H=h; h=h+3.6
    caja(0,y0+.15,h/2,w+.6,.3,h,mat(muro,.85,bump=.10,esc=18,var=.05),None,.01)
    for s in(-1,1): caja(s*(w/2+.15),y0-d/2,h/2,.3,d+.3,h,mat(muro,.85,bump=.10,esc=18,var=.05),None,.01)
    if rayas: [caja(-w/2+.4+i*.9,y0-.012,h/2,.40,.02,h,mat(rayas,.85),None,0) for i in range(int(w/.9))]
    h=H; caja(0,y0-.05,.22,w,.10,.44,mat(zoc,.5,co=.3),None,.03); caja(0,y0-.06,h-.12,w,.16,.24,mat('#fff6e6',.6),None,.04)
    cielo('#cfe2ff','#fff2e0',.35); area(-3.5,-7,5.5,0,0,1,e,5,luz_); area(4.5,-6,4.2,0,0,1,e*.45,4,(.78,.88,1)); area(0,1.5,h+.8,0,0,0,e*.6,4,(1,.95,.88))
def ventana(x,z,w=1.5,h=1.9,y=3.55,col='#9fd4ff',e=2.4,marco='#fff6e6'):
    caja(x,y,z,w+.24,.12,h+.24,mat(marco,.5,co=.3),None,.03); caja(x,y-.05,z,w,.05,h,mat(col,.4,em=e),None,.01); caja(x,y-.09,z,.07,.05,h,mat(marco,.5),None,0); caja(x,y-.084,z,w,.05,.07,mat(marco,.5),None,0); caja(x,y-.14,z-h/2-.12,w+.4,.24,.08,mat(marco,.5),None,.02)
def cuadro(x,z,w,h,bandera_=None,col='#3f7ab8',y=3.52,marco='#c99a3a'):
    caja(x,y,z,w+.2,.1,h+.2,mat(marco,.35,me=.6),None,.03); caja(x,y-.06,z,w,.03,h,mat(col,.7),None,.0)
def silla_(x,y,rz=0,col='#a3242f',p=None,m='#8f5a30',s=1.):
    g=vac(x,y,0,p); g.rotation_euler=(0,0,rz); g.scale=(s,)*3; a=mat(m,.5,co=.3,bump=.15,esc=8); caja(0,0,.42,.95,.85,.10,mat(col,.8),g,.04); caja(0,.42,1.0,.95,.10,1.2,a,g,.05); [caja(i*.40,b*.34,.19,.08,.08,.40,a,g,.01) for i in(-1,1) for b in(-1,1)]; return g
def lampara(x,y,z,col='#ffd98a',r=.42,e=260):
    caja(x,y,z+3.1,.03,.03,6.0,mat('#2a2630',.5),None,0); torno([(.10,.30),(r,-.12),(r-.04,-.12),(.06,.26)],mat('#2f6a5a',.4,co=.6),None,x,y,z,n=36); esf(x,y,z-.10,.13,mat(col,.4,em=18),None,n=14); punto(x,y,z-.35,e,(1,.80,.52),.2)
def taza3(g,col='#e8604c'): torno([(.16,0),(.19,.02)],mat('#ffffff',.2,co=.8),g,n=24); torno([(.055,.02),(.10,.08),(.105,.17),(.092,.17),(.085,.10)],mat(col,.25,co=.7),g,n=24); torno([(.09,.145),(.09,.15)],mat('#8a5020',.3),g,n=20); tubo([(.10,0,.14),(.16,0,.13),(.15,0,.07),(.09,0,.07)],.014,mat(col,.25,co=.7),g)
def libreta(g,s=1.):
    k=vac(0,0,0,g); k.scale=(s,)*3; caja(0,0,0,.56,.05,.70,mat('#a3282d',.5,co=.3),k,.02); caja(0,-.035,0,.50,.05,.64,mat('#fffdf4',.8),k,.01); [caja(-.02,-.064,.22-.085*i,.36,.006,.022,mat('#2b3a6b',.6),k,0) for i in range(6)]
def lapiz(g,s=1.):
    k=vac(0,0,0,g); k.scale=(s,)*3; torno([(.032,0),(.032,.42)],mat('#ffd23f',.4,co=.4),k,n=6,liso=False); torno([(.002,-.09),(.032,0)],mat('#e9c79a',.6),k,n=6); torno([(.034,.42),(.034,.50)],mat('#ff7fa6',.6),k,n=12)
def globo_t(x,y,z,r,p=None,conf=False):
    """globo terráqueo con el mapa real (con o sin fronteras)"""
    m=D.materials.new('gt'); m.use_nodes=True; n=m.node_tree; b=next(q for q in n.nodes if q.type=='BSDF_PRINCIPLED'); i=n.nodes.new('ShaderNodeTexImage'); i.image=D.images.load(os.path.abspath('fl/_ga.png' if conf else 'fl/_gb.png')); tc=n.nodes.new('ShaderNodeTexCoord'); n.links.new(tc.outputs['UV'],i.inputs[0]); n.links.new(i.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.4; b.inputs['Coat Weight'].default_value=.4
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=r); o=C.object; o.data.materials.append(m); [setattr(q,'use_smooth',True) for q in o.data.polygons]; o.parent=p; o.location=(x,y,z); return o
def humo(a=.30):
    m=mat('#ffffff',1,em=.25).copy(); m.name='humo%d'%len(D.materials); m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=a; return m
def estrella(r,m,p=None,g=.06):
    v=[(r*(1 if i%2==0 else .45)*math.sin(i*math.pi/5),y,r*(1 if i%2==0 else .45)*math.cos(i*math.pi/5)) for y in(-g/2,g/2) for i in range(10)]; o=malla(v,[tuple(range(10)),tuple(range(19,9,-1))]+[(i,10+i,10+(i+1)%10,(i+1)%10) for i in range(10)],m,p,bis=.01); return o
def llama(o):
    """material que solo emite (no lo lavan las luces)"""
    m=o.active_material.node_tree.nodes['Principled BSDF']; m.inputs['Base Color'].default_value=(0,0,0,1); m.inputs['Coat Weight'].default_value=0; return o
def confeti(n,cols,ex=(-5,5),ey=(-1.5,3),r=.07,sd=3):
    q=random.Random(sd); return [(caja(0,0,-90,r*1.6,.012,r,mat(q.choice(cols),.6),None,0),q.uniform(*ex),q.uniform(*ey),q.uniform(0,6.28),q.uniform(.7,1.4),q.random()) for _ in range(n)]
def llueve(CO,t,t0,t1=1e9,alto=5.5):
    for o,x,y,a,v,f in CO:
        g=t-t0-f*1.6
        if g<0: lejos(o); continue
        u=(g*v*.42)%1 if t<t1 else min(1,(g*v*.42)); o.location=(x+.35*math.sin(t*2+a),y,max(.03,alto*(1-u))); o.rotation_euler=(t*3*v+a,t*2+a,a)
def cartel_(s,x,y,z,tam,fondo,col='#ffffff',p=None,an=None): return cartel3(s,x,y,z,tam,fondo,col,an,p,False)
