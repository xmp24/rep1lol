"""Materiales v2: mas detalle, suciedad, variacion por pieza."""
import bpy,os,math
import mats
from mats import N,hexc,INK,glow,clay_mat,_c
HERE=os.path.dirname(os.path.abspath(__file__))
def mat(name,col,col2=None,rough=.7,metal=0,scale=3,bump=.25,pat=None,ps=1,cav=.8,edge=.35,coat=0,emit=0,axis='Object',stretch=(1,1,1),rnd=.0,dirt=0,wear=0,wearc='#8d8a80',fine=1):
    if name in _c:return _c[name]
    m=bpy.data.materials.new(name);_c[name]=m;n=N(m);col=hexc(col);col2=hexc(col2) if col2 else tuple(x*.6 for x in col[:3])+(1,)
    tc=n('ShaderNodeTexCoord').outputs[axis];mp=n('ShaderNodeMapping',{'Vector':tc,'Scale':stretch}).outputs[0];geo=n('ShaderNodeNewGeometry');rp=geo.outputs['Random Per Island']
    ns=n('ShaderNodeTexNoise',{'Vector':mp,'Scale':scale,'Detail':5,'Roughness':.62}).outputs[0];nf=n('ShaderNodeTexNoise',{'Vector':mp,'Scale':scale*9,'Detail':3,'Roughness':.7}).outputs[0]
    c=n.mix(n.ramp(ns,(.36,0),(.64,1)),col2,col);h=n.ma('MULTIPLY_ADD',nf,.35*fine,ns)
    if pat=='wood':
        rv=n('ShaderNodeCombineXYZ',{0:n.ma('MULTIPLY',rp,7.),1:n.ma('MULTIPLY',rp,13.),2:n.ma('MULTIPLY',rp,3.)}).outputs[0];v2=n('ShaderNodeVectorMath',{0:mp,1:rv}).outputs[0]
        w=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeMapping',{'Vector':v2,'Scale':(.9*ps,11*ps,11*ps)}).outputs[0],'Scale':1.6,'Detail':5,'Distortion':.6}).outputs[0]
        g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeMapping',{'Vector':v2,'Scale':(3*ps,70*ps,70*ps)}).outputs[0],'Scale':1.2,'Detail':2}).outputs[0]
        c=n.mix(n.ramp(w,(.40,.80),(.52,0)),c,tuple(x*.30 for x in col[:3])+(1,));c=n.mix(n.ramp(g,(.36,.55),(.50,0)),c,tuple(x*.38 for x in col[:3])+(1,));h=n.ma('MULTIPLY_ADD',g,.6,w)
    if pat in('stone','rubble'):
        sp=n('ShaderNodeSeparateXYZ',{0:mp});wob=n('ShaderNodeTexNoise',{'Vector':mp,'Scale':2.4,'Detail':3}).outputs[1];u=n('ShaderNodeCombineXYZ',{0:n.ma('ADD',sp.outputs[0],sp.outputs[1]),1:sp.outputs[2]}).outputs[0]
        u=n('ShaderNodeVectorMath',{0:u,1:n('ShaderNodeVectorMath',{0:wob,1:(.16,.16,.16)},operation='MULTIPLY').outputs[0]}).outputs[0]
        b=n('ShaderNodeTexBrick',{'Vector':u,'Color1':(0,0,0,1),'Color2':(1,1,1,1),'Mortar':(.5,.5,.5,1),'Scale':ps,'Mortar Size':.030,'Mortar Smooth':.35,'Brick Width':.62,'Row Height':.27});b.offset=.42;b.squash=.72;b.squash_frequency=3
        c=n.mix(b.outputs[0],c,n.mix(ns,tuple(x*.62 for x in col[:3])+(1,),tuple(min(1,x*1.35) for x in col[:3])+(1,)));c=n.mix(n.ma('MULTIPLY',n.ramp(ns,(.55,0),(.7,1)),.35),c,hexc('#6f7a4a'));c=n.mix(b.outputs[1],c,hexc('#8b7f6c'))
        h=n.ma('MULTIPLY_ADD',n.ma('SUBTRACT',1,b.outputs[1]),1.5,n.ma('MULTIPLY',n.ma('ADD',ns,nf),.55))
    if pat=='rubber':
        w=n('ShaderNodeTexNoise',{'Vector':mp,'Scale':2.6,'Detail':4,'Roughness':.55,'Distortion':.25}).outputs[0];cr=n.ma('POWER',n.ma('SUBTRACT',1,n.ma('ABSOLUTE',n.ma('MULTIPLY',n.ma('SUBTRACT',w,.5),3.2)),clamp=True),5.)
        wv=n('ShaderNodeTexNoise',{'Vector':mp,'Scale':130,'Detail':1}).outputs[0];h=n.ma('ADD',n.ma('MULTIPLY',cr,.55),n.ma('ADD',n.ma('MULTIPLY',ns,.6),n.ma('MULTIPLY',wv,.05)));c=n.mix(n.ma('MULTIPLY',cr,.22),c,tuple(x*.45 for x in col[:3])+(1,))
    if pat=='cloth':
        wv=n('ShaderNodeTexNoise',{'Vector':mp,'Scale':95*ps,'Detail':2}).outputs[0];w2=n('ShaderNodeTexNoise',{'Vector':mp,'Scale':4*ps,'Detail':3,'Distortion':.8}).outputs[0];h=n.ma('ADD',n.ma('MULTIPLY',wv,.22),n.ma('MULTIPLY',w2,1.1));c=n.mix(n.ramp(wv,(.35,.35),(.6,0)),c,col2)
    if rnd:
        k=n('ShaderNodeMapRange',{0:rp,3:1-rnd,4:1+rnd*.8}).outputs[0];hs=n('ShaderNodeHueSaturation',{'Color':c,'Value':k,'Hue':n('ShaderNodeMapRange',{0:rp,3:.5-rnd*.035,4:.5+rnd*.035}).outputs[0]});c=hs.outputs[0]
    p=geo.outputs['Pointiness']
    if wear:
        e=n.ma('ADD',p,n.ma('MULTIPLY',n.ma('SUBTRACT',nf,.5),.16));c=n.mix(n.ma('MULTIPLY',n.ramp(e,(.54,0),(.60,1)),wear),c,hexc(wearc));c=n.mix(n.ma('MULTIPLY',n.ramp(n.ma('ADD',ns,n.ma('MULTIPLY',nf,.4)),(.80,0),(.86,1)),wear*.8),c,hexc('#5e3720'))
    if cav:
        c=n.mix(n.ma('MULTIPLY',n.ramp(p,(.40,1),(.487,0)),cav*.85),c,INK)
        if edge: c=n.mix(n.ma('MULTIPLY',n.ramp(p,(.53,0),(.62,1)),edge*.20),c,(.9,.85,.7,1))
    if dirt:
        z=n('ShaderNodeSeparateXYZ',{0:tc}).outputs[2];d=n.ma('ADD',n.ma('MULTIPLY',n.ma('SUBTRACT',1,n.ma('DIVIDE',z,dirt)),1.0),n.ma('MULTIPLY',n.ma('SUBTRACT',ns,.5),2.4));c=n.mix(n.ma('MULTIPLY',n.ramp(d,(.1,0),(.75,1)),.78),c,n.mix(nf,hexc('#5b4029'),hexc('#8a6a47')))
    bp=n('ShaderNodeBump',{'Height':h,'Strength':bump,'Distance':.05}).outputs[0];rg=n.ma('ADD',rough,n.ma('MULTIPLY',n.ma('SUBTRACT',nf,.5),.30),clamp=True)
    bs=n('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':rg,'Metallic':metal,'Normal':bp})
    if coat: bs.inputs['Coat Weight'].default_value=coat;bs.inputs['Coat Roughness'].default_value=.3
    if emit: bs.inputs['Emission Color'].default_value=col;bs.inputs['Emission Strength'].default_value=emit
    n('ShaderNodeOutputMaterial',{'Surface':bs.outputs[0]});return m
def leafy(name,root,tip,var,H=1.0,rnd=.35,trans=.35):
    """Hojas y briznas: degradado raiz-punta, cada una de un tono, dejan pasar luz."""
    if name in _c:return _c[name]
    m=bpy.data.materials.new(name);_c[name]=m;n=N(m);g=n('ShaderNodeNewGeometry');rp=g.outputs['Random Per Island'];oi=n('ShaderNodeObjectInfo').outputs['Random'];z=n('ShaderNodeSeparateXYZ',{0:n('ShaderNodeTexCoord').outputs['Object']}).outputs[2]
    c=n.mix(n.ma('DIVIDE',z,H,clamp=True),hexc(root),hexc(tip));c=n.mix(n.ramp(rp,(.70,0),(.92,.8)),c,hexc(var));k=n('ShaderNodeMapRange',{0:n.ma('FRACT',n.ma('ADD',n.ma('MULTIPLY',rp,5.3),oi)),3:1-rnd,4:1+rnd*.7}).outputs[0]
    c=n('ShaderNodeHueSaturation',{'Color':c,'Value':k}).outputs[0]
    n('ShaderNodeOutputMaterial',{'Surface':n('ShaderNodeMixShader',{0:trans,1:n('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':.62,'Specular IOR Level':.3}).outputs[0],2:n('ShaderNodeBsdfTranslucent',{'Color':n('ShaderNodeHueSaturation',{'Color':c,'Value':1.35,'Saturation':1.1}).outputs[0]}).outputs[0]}).outputs[0]});return m
def terrain_mat():
    m=bpy.data.materials.new('terrain');n=N(m);a=n('ShaderNodeVertexColor',layer_name='mask').outputs[0];road,mud,sand=n('ShaderNodeSeparateColor',{0:a}).outputs[:3];pos=n('ShaderNodeTexCoord').outputs['Object'];sp=n('ShaderNodeSeparateXYZ',{0:pos})
    nz=lambda s,d=4,r=.6:n('ShaderNodeTexNoise',{'Vector':pos,'Scale':s,'Detail':d,'Roughness':r}).outputs[0]
    n1,n2,n3=nz(.22,5),nz(3.2,5,.68),nz(26,3,.7);vo=n('ShaderNodeTexVoronoi',{'Vector':pos,'Scale':5.5,'Randomness':1.}).outputs[0];vs=n('ShaderNodeTexVoronoi',{'Vector':pos,'Scale':17.}).outputs[0]
    g=n.mix(n.ramp(n1,(.36,0),(.62,1)),hexc('#3a4a16'),hexc('#66732a'));g=n.mix(n.ramp(n2,(.42,.8),(.62,0)),g,hexc('#2c3813'));g=n.mix(n.ramp(n3,(.5,0),(.68,.55)),g,hexc('#8c8443'));g=n.mix(n.ramp(n2,(.60,0),(.72,.7)),g,hexc('#6d5534'))
    # campos de cultivo lejanos
    fv=n('ShaderNodeTexVoronoi',{'Vector':n('ShaderNodeMapping',{'Vector':pos,'Scale':(.014,.022,0),'Rotation':(0,0,.35)}).outputs[0],'Scale':1.},distance='CHEBYCHEV');fc=n('ShaderNodeSeparateColor',{0:fv.outputs['Color']}).outputs[0]
    fr=n.ramp(fc,(0,hexc('#7d8f35')),(.22,hexc('#c9a94f')),(.42,hexc('#5f7a2c')),(.60,hexc('#96773f')),(.78,hexc('#a9b04a')),interp='CONSTANT');rw=n('ShaderNodeTexWave',{'Vector':n('ShaderNodeMapping',{'Vector':pos,'Rotation':(0,0,.35)}).outputs[0],'Scale':.55,'Distortion':.6}).outputs[1];fr=n.mix(n.ma('MULTIPLY',rw,.28),fr,hexc('#3d4a1c'));fr=n.mix(n.ramp(n2,(.4,.35),(.6,0)),fr,hexc('#3d4a1c'))
    far=n.ma('MAXIMUM',n.ma('MAXIMUM',n('ShaderNodeMapRange',{0:sp.outputs[1],1:128,2:140}).outputs[0],n('ShaderNodeMapRange',{0:sp.outputs[1],1:-26,2:-34}).outputs[0]),n('ShaderNodeMapRange',{0:n.ma('ABSOLUTE',n.ma('SUBTRACT',sp.outputs[0],10)),1:78,2:92}).outputs[0]);g=n.mix(far,g,fr)
    e=n.mix(n.ramp(n2,(.32,0),(.66,1)),hexc('#5d4128'),hexc('#a07c52'));e=n.mix(n.ramp(n3,(.38,.55),(.55,0)),e,hexc('#432c1a'));peb=n.ramp(vs,(.10,1),(.24,0));e=n.mix(n.ma('MULTIPLY',peb,n.ramp(nz(1.4),(.46,0),(.56,.9))),e,n.mix(n3,hexc('#8e8272'),hexc('#cfc2a8')))
    s=n.mix(n.ramp(n2,(.3,0),(.7,1)),hexc('#8a7a5a'),hexc('#c2b088'));jag=n.ma('MULTIPLY',n.ma('ADD',n.ma('SUBTRACT',n2,.5),n.ma('MULTIPLY',n.ma('SUBTRACT',n3,.5),.5)),1.0)
    f=n.ramp(n.ma('ADD',road,jag),(.36,0),(.60,1));c=n.mix(f,g,e);c=n.mix(n.ramp(n.ma('ADD',sand,jag),(.36,0),(.62,1)),c,s);md=n.ramp(n.ma('ADD',mud,n.ma('MULTIPLY',jag,.6)),(.34,0),(.6,1));c=n.mix(n.ma('MULTIPLY',md,.88),c,hexc('#2e1e13'))
    P=n('ShaderNodeNewGeometry').outputs['Pointiness'];c=n.mix(n.ma('MULTIPLY',n.ramp(P,(.44,1),(.494,0)),.5),c,INK)
    h=n.ma('ADD',n.ma('ADD',n2,n.ma('MULTIPLY',n3,.35)),n.ma('ADD',n.ma('MULTIPLY',n.ramp(vo,(.0,1),(.20,0)),n.ma('MULTIPLY',f,.35)),n.ma('MULTIPLY',peb,n.ma('MULTIPLY',f,.35))))
    bp=n('ShaderNodeBump',{'Height':h,'Strength':.8,'Distance':.10}).outputs[0]
    n('ShaderNodeOutputMaterial',{'Surface':n('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':n.ma('SUBTRACT',.94,n.ma("MULTIPLY",md,.40)),'Normal':bp}).outputs[0]});return m
def water_mat():
    m=bpy.data.materials.new('water');n=N(m);pos=n('ShaderNodeTexCoord').outputs['Object'];mp=n('ShaderNodeMapping',{'Vector':pos,'Scale':(.75,1.15,1)},name='flow').outputs[0]
    a=n('ShaderNodeTexNoise',{'Vector':mp,'Scale':.9,'Detail':6,'Roughness':.62,'Distortion':.35},name='N1').outputs[0];b=n('ShaderNodeTexNoise',{'Vector':mp,'Scale':5.5,'Detail':3,'Roughness':.6}).outputs[0]
    sp=n('ShaderNodeSeparateXYZ',{0:pos});ed=n.ma('MINIMUM',n.ma('SUBTRACT',sp.outputs[1],61.8),n.ma('SUBTRACT',97.6,sp.outputs[1]));sh=n('ShaderNodeMapRange',{0:ed,1:7,2:0}).outputs[0]
    c=n.mix(sh,hexc('#1a5262'),hexc('#6d6a48'));fo=n.ramp(n.ma('ADD',n.ma('MULTIPLY',a,.8),n.ma('MULTIPLY',b,.3)),(.74,0),(.82,1));fe=n.ramp(n.ma('ADD',n('ShaderNodeMapRange',{0:ed,1:1.3,2:0}).outputs[0],n.ma('MULTIPLY',n.ma('SUBTRACT',b,.5),1.4)),(.60,0),(.72,1));c=n.mix(n.ma('MAXIMUM',n.ma('MULTIPLY',fo,.18),n.ma('MULTIPLY',fe,.75)),c,hexc('#d6e6e4'))
    bp=n('ShaderNodeBump',{'Height':n.ma('ADD',a,n.ma('MULTIPLY',b,.22)),'Strength':.30,'Distance':.16}).outputs[0]
    n('ShaderNodeOutputMaterial',{'Surface':n('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':.05,'IOR':1.45,'Normal':bp}).outputs[0]});return m
def set_world(sc,mood,t=0,plain=False):
    from mathutils import Vector
    if plain: return mats.set_world(sc,mood,t,plain)
    _,_,_,_,_,k,sc_,se,az,el=mats.MOOD[mood];w=sc.world or bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;n=N(w)
    d=n('ShaderNodeSeparateXYZ',{0:n('ShaderNodeTexCoord').outputs['Generated']});u=n.ma('ADD',n.ma('DIVIDE',n.ma('ARCTAN2',d.outputs[1],d.outputs[0]),2*math.pi),.5);e=n.ma('DIVIDE',n.ma('ARCSINE',d.outputs[2]),math.pi/2);v=n.ma('DIVIDE',n.ma('ADD',e,.125),1.125,clamp=True)
    tx=n('ShaderNodeTexImage',{0:n('ShaderNodeCombineXYZ',{0:u,1:n.ma('MAXIMUM',v,.002)}).outputs[0]});tx.extension='EXTEND';tx.image=bpy.data.images.load(os.path.join(HERE,'sky',mood+'.jpg'),check_existing=True)
    lp=n('ShaderNodeLightPath').outputs[0];n('ShaderNodeOutputWorld',{'Surface':n('ShaderNodeBackground',{'Color':tx.outputs[0],'Strength':n.ma('ADD',n.ma('MULTIPLY',lp,.96-k),k)}).outputs[0]});w.cycles.sampling_method='MANUAL';w.cycles.sample_map_resolution=256
    L=bpy.data.objects.get('SUN')
    if not L: L=bpy.data.objects.new('SUN',bpy.data.lights.new('SUN','SUN'));sc.collection.objects.link(L)
    L.data.color=hexc(sc_)[:3];L.data.energy=se;L.data.angle=.012;e=math.radians(el);a=math.radians(az);dv=Vector((math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e)));L.rotation_euler=dv.to_track_quat('Z','Y').to_euler();return dv
