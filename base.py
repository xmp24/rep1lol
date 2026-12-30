import bpy,math,sys,os,random,numpy as np
from mathutils import Vector,Matrix,Euler
from mates import *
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
CAPA=['set']
def link(o,p=None):
    S.collection.objects.link(o); o['c']=CAPA[0]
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
def torno(per,m,p=None,x=0,y=0,z=0,n=40,liso=True,on=None,tap=True):
    v,f=[],[]
    for j,(r,h) in enumerate(per):
        for i in range(n): a=2*math.pi*i/n; q=r*(1+(on(a,j) if on else 0)); v.append((q*math.cos(a),q*math.sin(a),h))
    for j in range(len(per)-1):
        for i in range(n): k=(i+1)%n; f.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i))
    if tap: f+=[tuple(range(n))[::-1],tuple((len(per)-1)*n+i for i in range(n))]
    o=malla(v,f,m,p,liso); o.location=(x,y,z); return o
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
    s=h/w/2.0; mp.inputs['Rotation'].default_value=(math.radians(-90),0,0); mp.inputs['Scale'].default_value=(s*(.92 if 'us.png' in f else 1),1,.5); mp.inputs['Location'].default_value=(.43 if 'us.png' in f else .5,.5,0); mp.inputs['Rotation'].default_value=(0,0,0)
    if 'pk.png' in f: mp.inputs['Location'].default_value=(.45,.5,0); s*=1.12; mp.inputs['Scale'].default_value=(s,1,.5)
    sp=n.nodes.new('ShaderNodeSeparateXYZ'); cb=n.nodes.new('ShaderNodeCombineXYZ'); n.links.new(g.outputs['Object'],sp.inputs[0]); n.links.new(sp.outputs[0],cb.inputs[0]); n.links.new(sp.outputs[2],cb.inputs[1]); mp.inputs['Scale'].default_value=(mp.inputs['Scale'].default_value[0],.5,1); n.links.new(cb.outputs[0],mp.inputs[0]); n.links.new(mp.outputs[0],im.inputs[0]); n.links.new(im.outputs[0],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.38; b.inputs['Coat Weight'].default_value=.35; b.inputs['Coat Roughness'].default_value=.18; b.inputs['Subsurface Weight'].default_value=.0; return m
if 1: pass
def pino(x,y,h,m,p=None,nieve=None,sd=1,capas=6,z=0):
    q=vac(x,y,z,p); torno([(.09*h/2,0),(.07*h/2,h*.2)],mat('#5b3a22',.8,bump=.4),q); r=random.Random(sd)
    for i in range(capas):
        u=i/capas; R0=h*.34*(1-u*.80); z0=h*(.14+.80*u); H=h*.30*(1-.45*u); fa=r.random()*6; pn=11+(i%3)*2
        def on(a,j,fa=fa,pn=pn): return (.13*math.sin(pn*a+fa)+.05*math.sin(23*a+fa))*(1 if j<2 else .4)
        torno([(R0*.72,z0+H*.10),(R0,z0-H*.06),(R0*.93,z0+H*.03),(R0*.60,z0+H*.42),(R0*.26,z0+H*.82),(.012*h,z0+H*1.08)],m,q,n=80,on=on)
        if nieve: torno([(R0*.70,z0+H*.30),(R0*.86,z0+H*.10),(R0*.80,z0+H*.20),(R0*.58,z0+H*.47),(R0*.27,z0+H*.86),(.012*h,z0+H*1.12)],nieve,q,n=80,on=on)
    return q
CO=['#ff3b3b','#ffc83a','#3fd06a','#4aa8ff','#ff7ad0']

BO={}
def bolas(L):
    for c in L: BO[c]=esf(0,0,-50,1,bandera(f'fl/{c.lower()}.png') if c not in('MO','JD') else mat('#f3eccd',.85,em=.35,bump=.35,esc=3,var=.10) if c=='MO' else mat('#f2d9b8',.5,co=.2),n=96)
def area(x,y,z,tx,ty,tz,e,s,col,p=None):
    l=D.lights.new('a','AREA'); l.energy=e; l.size=s; l.color=col; o=link(D.objects.new('a',l),p); o.location=(x,y,z); o.rotation_euler=(Vector((tx,ty,tz))-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler(); return o
def punto(x,y,z,e,col,r=.25,p=None):
    l=D.lights.new('p','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=r; o=link(D.objects.new('p',l),p); o.location=(x,y,z); return o
def sol(rx,rz,e,col,an=.05):
    l=D.lights.new('s','SUN'); l.energy=e; l.color=col; l.angle=an; o=link(D.objects.new('s',l)); o.rotation_euler=(rx,0,rz); return o
_f=[None]
def texto3(s,x,y,z,tam,m,p=None,ex=.05,rx=math.pi/2,rz=0):
    if _f[0] is None: _f[0]=D.fonts.load(os.path.abspath('lilita.ttf'))
    c=D.curves.new('t','FONT'); c.body=s; c.font=_f[0]; c.size=tam; c.extrude=ex; c.bevel_depth=.012; c.align_x='CENTER'; c.align_y='CENTER'; c.materials.append(m); o=link(D.objects.new('t',c),p); o.location=(x,y,z); o.rotation_euler=(rx,0,rz); return o
def cielo(arr,aba,fu=1.):
    w=D.worlds.new('w'); S.world=w; w.use_nodes=True; n=w.node_tree; b=next(q for q in n.nodes if q.type=='BACKGROUND'); g=n.nodes.new('ShaderNodeTexCoord'); sp=n.nodes.new('ShaderNodeSeparateXYZ'); r=n.nodes.new('ShaderNodeValToRGB'); n.links.new(g.outputs['Generated'],sp.inputs[0]); n.links.new(sp.outputs[2],r.inputs[0]); n.links.new(r.outputs[0],b.inputs[0]); e=r.color_ramp.elements; e[0].position=.0; e[0].color=(*lin(aba),1); e[1].position=.45; e[1].color=(*lin(arr),1); b.inputs[1].default_value=fu; return b
cd=D.cameras.new('c'); CAM=link(D.objects.new('c',cd)); S.camera=CAM; cd.sensor_width=36; cd.sensor_fit='HORIZONTAL'; cd.clip_end=400
def copa(x,y,z,r,col,p=None,sd=1,n=9):
    q=random.Random(sd); m=mat(col,.9,bump=.8,esc=9,var=.22)
    for i in range(n): a=q.uniform(0,6.28); k=q.uniform(.15,.62); esf(x+math.cos(a)*r*k,y+math.sin(a)*r*k,z+q.uniform(-.35,.45)*r,r*q.uniform(.45,.68),m,p,(1,1,.88),28)
def arbol(x,y,h,col,p=None,sd=1,z=0): 
    torno([(.11*h/2,0),(.07*h/2,h*.12),(.055*h/2,h*.6)],mat('#6b4526',.85,bump=.6,esc=9,var=.15),p,x,y,z,n=18); copa(x,y,z+h*.72,h*.36,col,p,sd)
def nube(x,y,z,s,p=None,sd=1):
    q=random.Random(sd); m=mat('#ffffff',1,em=.25); return [esf(x+(i-2.5)*.62*s,y,z+q.uniform(-.1,.25)*s,s*q.uniform(.45,.8)*(1-.10*abs(i-2.5)),m,p,(1.15,.7,.8),20) for i in range(6)]
def jardin(cerca=True,sd=3,verde='#58a83a'):
    """suelo con hierba y fondo de árboles y colinas"""
    J=vac(); n=80; v=[]; hg=lambda x,y:.05*math.sin(x*.9+1)*math.cos(y*.7)+(1.1*ss((y-9)/16)*(1+.6*math.sin(x*.21)) if y>9 else 0)
    for j in range(n):
        for i in range(n): x,y=-34+68*i/(n-1),-10+50*j/(n-1); v.append((x,y,hg(x,y)))
    malla(v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],mat(verde,.95,bump=1.,esc=9,var=.22),J,True,sub=1)
    q=random.Random(sd); g=mat('#6cc044',.9,var=.25,esc=3)
    vv,ff=[],[]
    for _ in range(5200):
        x,y=q.uniform(-9,9),q.uniform(-8.5,9); a=q.uniform(0,3.14); h=q.uniform(.05,.13); w=.012; k=len(vv); z=hg(x,y); dx,dy=math.cos(a)*w,math.sin(a)*w; vv+= [(x-dx,y-dy,z),(x+dx,y+dy,z),(x+q.uniform(-.05,.05),y+q.uniform(-.05,.05),z+h)]; ff.append((k,k+1,k+2))
    malla(vv,ff,g,J)
    for i in range(26): x=-26+i*2.1+q.uniform(-.6,.6); y=q.uniform(11,17); arbol(x,y,q.uniform(3.4,5.4),q.choice(['#3f8f3a','#4fa23c','#2f7d44','#6aa83a']),J,i,hg(x,y)-.1)
    for i in range(8): esf(-34+i*9.5,44+q.uniform(-3,3),-2,q.uniform(7,10),mat(q.choice(['#6fae5a','#5f9e62','#7fb868']),1),J,(1.5,.6,.9),32)
    if cerca:
        w=mat('#f4efe4',.55,co=.2)
        for i in range(44): x=-11+i*.51; caja(x,8.2,.48,.30,.07,.95,w,J,.03); m_=caja(x,8.2,1.0,.21,.07,.21,w,J,.02,ry=math.pi/4)
        for z in(.3,.72): caja(0,8.27,z,22.6,.06,.12,w,J,.02)
    return J
def flores(q,zx,zy,n,p=None,evita=lambda x,y:False):
    for i in range(n):
        x,y=q.uniform(*zx),q.uniform(*zy)
        if evita(x,y): continue
        h=q.uniform(.12,.22); caja(x,y,h/2,.012,.012,h,mat('#3f8f3a',.9),p,0); c=mat(q.choice(['#ff5a6e','#ffd23f','#ffffff','#b56bff']),.6)
        for k in range(5): a=k*1.2566; esf(x+.035*math.cos(a),y+.035*math.sin(a),h,.026,c,p,(1,1,.5),8)
        esf(x,y,h+.01,.02,mat('#ffb52e',.6),p,(1,1,1),8)
def prep(w,h,sp,transp=False):
    S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=sp; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.03; S.cycles.use_denoising=True; S.cycles.denoiser='OPENIMAGEDENOISE'; S.cycles.max_bounces=5; S.cycles.diffuse_bounces=2; S.cycles.glossy_bounces=2; S.cycles.transmission_bounces=2; S.cycles.transparent_max_bounces=4; S.cycles.caustics_reflective=S.cycles.caustics_refractive=False; S.cycles.sample_clamp_indirect=4; S.render.use_persistent_data=True; S.cycles.seed=7
    S.render.resolution_x,S.render.resolution_y=w,h; S.render.resolution_percentage=100; S.render.film_transparent=transp
    for v in('Khronos PBR Neutral','AgX','Standard'):
        try: S.view_settings.view_transform=v; break
        except Exception: pass
    S.render.image_settings.file_format='PNG' if transp else 'JPEG'
    if transp: S.render.image_settings.color_mode='RGBA'
    S.render.image_settings.quality=95
def pon_bolas(E,t):
    for c,o in BO.items(): o.location=(0,0,-50)
    for c,(P,Sx,rot) in E.CH(t).items(): BO[c].location=P; BO[c].scale=Sx; BO[c].rotation_euler=rot if isinstance(rot,tuple) else (0,rot,0)
    p,o,l=E.cam(t); p,o=Vector(p),Vector(o); CAM.location=p; CAM.rotation_euler=(o-p).to_track_quat('-Z','Y').to_euler(); cd.lens=l
def corre(E,pinta):
    """main: WxHxSP out f t…  |  WxHxSP out r f0 f1 (a 30 fps)"""
    import time; W,H,sp=map(int,sys.argv[1].split('x')); prep(W,H,sp); out=sys.argv[2]; os.makedirs(out,exist_ok=True); fr=[float(a) for a in sys.argv[4:]] if sys.argv[3]=='f' else [i/30 for i in range(int(sys.argv[4]),int(sys.argv[5]))]
    for t in fr: z=time.time(); pon_bolas(E,t); pinta(t); C.view_layer.update(); S.render.filepath=os.path.abspath(f'{out}/{round(t*30):05d}.jpg'); bpy.ops.render.render(write_still=True); print('CUADRO',round(t,2),round(time.time()-z,1),flush=True)

def etiqueta(txt,s,p=None,col='#ffd23f'):
    """etiqueta de precio que cuelga de su origen"""
    q=vac(0,0,0,p); k=vac(0,0,0,q); m=mat(col,.45,co=.3); malla([(-.5*s,-.03,-.95*s),(.5*s,-.03,-.95*s),(.5*s,-.03,-.35*s),(.22*s,-.03,-.10*s),(-.22*s,-.03,-.10*s),(-.5*s,-.03,-.35*s),(-.5*s,.03,-.95*s),(.5*s,.03,-.95*s),(.5*s,.03,-.35*s),(.22*s,.03,-.10*s),(-.22*s,.03,-.10*s),(-.5*s,.03,-.35*s)],[(0,1,2,3,4,5),(11,10,9,8,7,6)]+[(i,i+6,(i+1)%6+6,(i+1)%6) for i in range(6)],m,k,bis=.02*s)
    texto3(txt,0,-.05,-.62*s,.36*s,mat('#7a1d12',.5),k,.012); tubo([(0,0,.02),(.03*s,0,-.08*s),(0,0,-.20*s)],.016*s,mat('#fff8ea',.7),k); return q
def peluca(o_r):
    """peluca de juez alrededor de una bola de radio o_r (hija de un vacío en su centro)"""
    q=vac(); m=mat('#f7f5ee',.85,bump=.25,esc=22)
    for i in range(9): a=math.pi*(i/8); esf(o_r*1.0*math.cos(a),-.05*o_r,o_r*(.30+.80*math.sin(a)),o_r*.24,m,q)
    for s in(-1,1):
        for j in range(4): esf(s*o_r*(1.06+.03*j),-.12*o_r,o_r*(.22-.27*j),o_r*(.21-.01*j),m,q)
    for i in range(7): a=math.pi*(i/6); esf(o_r*.8*math.cos(a),.35*o_r,o_r*(.35+.72*math.sin(a)),o_r*.34,m,q)
    return q
def mazo(p=None):
    q=vac(0,0,0,p); w=mat('#8a4b25',.4,co=.4,bump=.15,esc=8); g=mat('#e0b050',.25,me=1); torno([(.03,0),(.035,.3),(.028,.62)],w,q,0,0,0,n=16); k=torno([(.10,-.17),(.115,-.15),(.115,.15),(.10,.17)],w,q,0,0,.66,n=28); k.rotation_euler=(0,math.pi/2,0)
    for s in(-1,1): z=torno([(.12,-.02),(.12,.02)],g,q,s*.11,0,.66,n=28); z.rotation_euler=(0,math.pi/2,0)
    return q
