import bpy
INK=(.012,.014,.045,1)
def hexc(h,a=1):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in (0,2,4)];return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(a,)
class N:
    def __init__(s,m): m.use_nodes=True;s.t=m.node_tree;s.t.nodes.clear()
    def __call__(s,ty,inp=None,**kw):
        n=s.t.nodes.new(ty)
        for k,v in kw.items(): setattr(n,k,v)
        for k,v in (inp or {}).items():
            i=n.inputs[k]
            if isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,i)
            else: i.default_value=v
        return n
    def mix(s,f,a,b,mode='MIX'):
        n=s.t.nodes.new('ShaderNodeMix');n.data_type='RGBA';n.blend_type=mode;n.clamp_factor=True
        for i,v in ((0,f),(6,a),(7,b)):
            if isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,n.inputs[i])
            else:n.inputs[i].default_value=v
        return n.outputs[2]
    def ma(s,op,a,b=0,c=0,clamp=False):
        n=s.t.nodes.new('ShaderNodeMath');n.operation=op;n.use_clamp=clamp
        for i,v in enumerate((a,b,c)):
            if isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,n.inputs[i])
            else:n.inputs[i].default_value=v
        return n.outputs[0]
    def ramp(s,f,*st,interp='LINEAR'):
        n=s.t.nodes.new('ShaderNodeValToRGB');n.color_ramp.interpolation=interp;e=n.color_ramp.elements
        while len(e)<len(st): e.new(.5)
        for q,(p,c) in zip(e,st): q.position=p;q.color=c if hasattr(c,'__len__') else (c,c,c,1)
        s.t.links.new(f,n.inputs[0]);return n.outputs[0]
_c={}
def mat(name,col,col2=None,rough=.7,metal=0,scale=3,bump=.25,pat=None,ps=1,cav=.8,edge=.35,coat=0,emit=0,axis='Object',stretch=(1,1,1),alpha=None):
    if name in _c: return _c[name]
    m=bpy.data.materials.new(name);_c[name]=m;n=N(m);col=hexc(col);col2=hexc(col2) if col2 else tuple(x*.6 for x in col[:3])+(1,)
    tc=n('ShaderNodeTexCoord').outputs[axis];mp=n('ShaderNodeMapping',{'Vector':tc,'Scale':stretch}).outputs[0]
    ns=n('ShaderNodeTexNoise',{'Vector':mp,'Scale':scale,'Detail':4,'Roughness':.6}).outputs[0]
    c=n.mix(n.ramp(ns,(.38,0),(.64,1)),col2,col);h=ns
    if pat=='wood':
        w=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeMapping',{'Vector':mp,'Scale':(1*ps,14*ps,14*ps)}).outputs[0],'Scale':1.6,'Detail':3}).outputs[0]
        c=n.mix(n.ramp(w,(.42,.75),(.5,0)),c,tuple(x*.28 for x in col[:3])+(1,));h=w
    if pat=='stone':
        vo=n('ShaderNodeTexVoronoi',{'Vector':mp,'Scale':ps},feature='DISTANCE_TO_EDGE').outputs[0]
        ce=n('ShaderNodeTexVoronoi',{'Vector':mp,'Scale':ps}).outputs['Color']
        c=n.mix(.35,c,ce,'SOFT_LIGHT');g=n.ramp(vo,(.02,0),(.09,1));c=n.mix(g,(.07,.06,.09,1),c);h=n.ma('ADD',n.ma('MULTIPLY',g,1.2),n.ma('MULTIPLY',ns,.4))
    if pat=='burlap':
        w1=n('ShaderNodeTexWave',{'Vector':mp,'Scale':ps*14}).outputs[1];w2=n('ShaderNodeTexWave',{'Vector':mp,'Scale':ps*14},bands_direction='Z').outputs[1]
        h=n.ma('ADD',n.ma('MULTIPLY',w1,w2),ns);c=n.mix(n.ma('MULTIPLY',w1,.25),c,col2)
    if pat=='rubber':
        w=n('ShaderNodeTexNoise',{'Vector':mp,'Scale':4.2,'Detail':3,'Distortion':.55}).outputs[0]
        h=n.ma('ADD',n.ma('MULTIPLY',n.ma('ABSOLUTE',n.ma('SUBTRACT',w,.5)),2.2),n.ma('MULTIPLY',ns,.3))
    geo=n('ShaderNodeNewGeometry')
    if cav:
        p=geo.outputs['Pointiness'];c=n.mix(n.ma('MULTIPLY',n.ramp(p,(.40,1),(.485,0)),cav),c,INK)
        c=n.mix(n.ma('MULTIPLY',n.ramp(p,(.52,0),(.60,1)),edge*.22),c,(.9,.85,.7,1))
    bp=n('ShaderNodeBump',{'Height':h,'Strength':bump,'Distance':.06}).outputs[0]
    bs=n('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':rough,'Metallic':metal,'Normal':bp})
    if coat: bs.inputs['Coat Weight'].default_value=coat;bs.inputs['Coat Roughness'].default_value=.25
    if emit: bs.inputs['Emission Color'].default_value=col;bs.inputs['Emission Strength'].default_value=emit
    out=n('ShaderNodeOutputMaterial',{'Surface':bs.outputs[0]});return m
def glow(name,col,k):
    if name in _c:return _c[name]
    m=bpy.data.materials.new(name);_c[name]=m;n=N(m);n('ShaderNodeOutputMaterial',{'Surface':n('ShaderNodeEmission',{'Color':hexc(col),'Strength':k}).outputs[0]});return m
def terrain_mat():
    m=bpy.data.materials.new('terrain');n=N(m)
    a=n('ShaderNodeVertexColor',layer_name='mask').outputs[0];sp=n('ShaderNodeSeparateColor',{0:a});road,mud,sand=sp.outputs[:3]
    pos=n('ShaderNodeTexCoord').outputs['Object']
    n1=n('ShaderNodeTexNoise',{'Vector':pos,'Scale':.35,'Detail':5}).outputs[0];n2=n('ShaderNodeTexNoise',{'Vector':pos,'Scale':6,'Detail':4,'Roughness':.7}).outputs[0]
    vo=n('ShaderNodeTexVoronoi',{'Vector':pos,'Scale':3.2}).outputs[0]
    g=n.mix(n.ramp(n1,(.36,0),(.62,1)),hexc('#4f6b1c'),hexc('#8fa03a'));g=n.mix(n.ramp(n2,(.4,.55),(.6,0)),g,hexc('#33481a'))
    e=n.mix(n.ramp(n2,(.35,0),(.65,1)),hexc('#6b4426'),hexc('#b07b48'));e=n.mix(n.ramp(vo,(.03,.7),(.12,0)),e,hexc('#d8bd94'))
    s=n.mix(n.ramp(n2,(.3,0),(.7,1)),hexc('#9a8a6a'),hexc('#cdbd95'))
    jag=n.ma('MULTIPLY_ADD',n.ma('SUBTRACT',n2,.5),1.1,0)
    f=n.ramp(n.ma('ADD',road,jag),(.42,0),(.55,1));c=n.mix(f,g,e)
    c=n.mix(n.ramp(n.ma('ADD',sand,jag),(.4,0),(.6,1)),c,s);c=n.mix(n.ma('MULTIPLY',mud,.85),c,hexc('#3a2417'))
    ps=n('ShaderNodeNewGeometry').outputs['Pointiness'];c=n.mix(n.ma('MULTIPLY',n.ramp(ps,(.44,1),(.492,0)),.55),c,INK)
    h=n.ma('ADD',n2,n.ma('MULTIPLY',n.ramp(vo,(.0,1),(.16,0)),n.ma('MULTIPLY',f,.6)))
    bp=n('ShaderNodeBump',{'Height':h,'Strength':.55,'Distance':.09}).outputs[0]
    r=n.ma('SUBTRACT',.92,n.ma('MULTIPLY',mud,.55))
    n('ShaderNodeOutputMaterial',{'Surface':n('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':r,'Normal':bp}).outputs[0]});return m
def water_mat():
    m=bpy.data.materials.new('water');n=N(m);pos=n('ShaderNodeTexCoord').outputs['Object'];v=n('ShaderNodeMapping',{'Vector':pos,'Scale':(.5,1.3,1)},name='flow').outputs[0]
    a=n('ShaderNodeTexNoise',{'Vector':v,'Scale':1.1,'Detail':4,'Distortion':.8}).outputs[0]
    fo=n.ramp(a,(.60,0),(.66,1));c=n.mix(n.ma('MULTIPLY',fo,.35),hexc('#1d5a78'),hexc('#a9d7de'))
    bp=n('ShaderNodeBump',{'Height':a,'Strength':.45,'Distance':.25}).outputs[0]
    n('ShaderNodeOutputMaterial',{'Surface':n('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':.12,'Normal':bp}).outputs[0]});return m
def clay_mat(c=.62,flat=False):
    m=bpy.data.materials.new('clay');n=N(m);col=(c,c*.97,c*.93,1)
    if not flat:
        p=n('ShaderNodeNewGeometry').outputs['Pointiness'];col=n.mix(n.ramp(p,(.42,.75),(.49,0)),col,(.10,.09,.12,1))
    n('ShaderNodeOutputMaterial',{'Surface':n('ShaderNodeBsdfPrincipled',{'Base Color':col,'Roughness':.85}).outputs[0]});return m
MOOD={ # zenit, horizonte, nube luz, nube sombra, cobertura, fuerza cielo, sol color, sol fuerza, azimut, elevacion
 'day':('#0d5fd6','#a8d4f2','#ffffff','#8d92c9',.50,.80,'#ffe2b4',5.2,-128,34),
 'night':('#0a1a4a','#335a92','#6f86bb','#1f2c5c',.50,1.25,'#b4c9ff',4.4,-48,40),
 'dawn':('#4a6fc4','#ffb877','#ffe3b8','#a77fb0',.52,.80,'#ffb468',4.8,62,17),
 'gold':('#2f74d8','#ffe0ae','#fff4d6','#a493c8',.48,.82,'#ffd093',5.4,-125,36)}
def set_world(sc,mood,t=0,plain=False):
    import math
    w=sc.world or bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;n=N(w);z,ho,cl,cs,cov,k,sc_,se,az,el=MOOD[mood]
    if plain:
        n('ShaderNodeOutputWorld',{'Surface':n('ShaderNodeBackground',{'Color':(.62,.66,.72,1),'Strength':1.0}).outputs[0]})
    else:
        d=n('ShaderNodeTexCoord').outputs['Generated'];sp=n('ShaderNodeSeparateXYZ',{0:d});zz=sp.outputs[2]
        dn=n.ma('MAXIMUM',n.ma('ADD',zz,.16),.05);u=n.ma('DIVIDE',sp.outputs[0],dn);v=n.ma('DIVIDE',sp.outputs[1],dn)
        p=n('ShaderNodeCombineXYZ',{0:n.ma('ADD',u,t*.012),1:v,2:t*.01}).outputs[0]
        a=n('ShaderNodeTexNoise',{'Vector':p,'Scale':.85,'Detail':5,'Roughness':.52,'Distortion':1.3}).outputs[0]
        b=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeMapping',{'Vector':p,'Location':(.10,.16,.1)}).outputs[0],'Scale':.85,'Detail':5,'Roughness':.52,'Distortion':1.3}).outputs[0]
        sky=n.mix(n.ramp(zz,(0,0),(.12,.35),(.55,1)),hexc(ho),hexc(z))
        lit=n.ramp(n.ma('ADD',n.ma('SUBTRACT',a,b),.5),(.44,0),(.56,1));cc=n.mix(lit,hexc(cs),hexc(cl))
        f=n.ma('MULTIPLY',n.ramp(a,(cov-.02,0),(cov+.05,1)),n.ramp(zz,(.0,.25),(.12,1)))
        c=n.mix(f,sky,cc)
        if mood=='night':
            st=n('ShaderNodeTexVoronoi',{'Vector':d,'Scale':95}).outputs[0];s=n.ma('MULTIPLY',n.ramp(st,(.03,1),(.07,0)),n.ma('SUBTRACT',1,f));c=n.mix(s,c,(3,3.2,4,1))
        lp=n('ShaderNodeLightPath').outputs[0]
        n('ShaderNodeOutputWorld',{'Surface':n('ShaderNodeBackground',{'Color':c,'Strength':n.ma('ADD',n.ma('MULTIPLY',lp,.25),k)}).outputs[0]})
    L=bpy.data.objects.get('SUN')
    if not L: L=bpy.data.objects.new('SUN',bpy.data.lights.new('SUN','SUN'));sc.collection.objects.link(L)
    L.data.color=hexc(sc_)[:3];L.data.energy=se;L.data.angle=.012;e=math.radians(el);a=math.radians(az)
    from mathutils import Vector
    dv=Vector((math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e)));L.rotation_euler=dv.to_track_quat('Z','Y').to_euler();return dv

def fog_all(objs=None):
    g=bpy.data.node_groups.new('niebla','ShaderNodeTree');g.interface.new_socket('S',in_out='INPUT',socket_type='NodeSocketShader');g.interface.new_socket('S',in_out='OUTPUT',socket_type='NodeSocketShader')
    n=N.__new__(N);n.t=g;i=n('NodeGroupInput');o=n('NodeGroupOutput');d=n('ShaderNodeCameraData').outputs['View Distance'];k=n('ShaderNodeValue',name='D');k.outputs[0].default_value=1/420
    f=n.ma('SUBTRACT',1,n.ma('EXPONENT',n.ma('MULTIPLY',n.ma('MULTIPLY',d,k.outputs[0]),-1)));e=n('ShaderNodeEmission',{'Color':(.6,.75,.9,1)},name='E');lp=n('ShaderNodeLightPath').outputs[0]
    m=n('ShaderNodeMixShader',{0:n.ma('MULTIPLY',f,lp),1:i.outputs[0],2:e.outputs[0]});g.links.new(m.outputs[0],o.inputs[0])
    for mt in bpy.data.materials:
        if not mt.use_nodes or mt.name.startswith('card') or mt.name in('lamp','fxm'): continue
        t=mt.node_tree;ou=[q for q in t.nodes if q.type=='OUTPUT_MATERIAL']
        if not ou or not ou[0].inputs[0].links: continue
        s=ou[0].inputs[0].links[0].from_socket;q=t.nodes.new('ShaderNodeGroup');q.node_tree=g;t.links.new(s,q.inputs[0]);t.links.new(q.outputs[0],ou[0].inputs[0])
    return g
