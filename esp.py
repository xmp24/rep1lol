import sys
from vivo import *
def tierra():
    m=D.materials.new('tierra'); m.use_nodes=True; n=m.node_tree; b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED'); N=n.nodes.new; tc=N('ShaderNodeTexCoord'); im=[]
    for f in('_ga','_gb','_gl'): i=N('ShaderNodeTexImage'); i.image=D.images.load(os.path.abspath(f'fl/{f}.png')); n.links.new(tc.outputs['UV'],i.inputs[0]); im.append(i)
    im[2].image.colorspace_settings.name='Non-Color'; sp=N('ShaderNodeSeparateXYZ'); n.links.new(tc.outputs['UV'],sp.inputs[0]); g=N('ShaderNodeMath'); g.operation='SUBTRACT'; g.inputs[1].default_value=0; n.links.new(sp.outputs[0],g.inputs[0])
    k=N('ShaderNodeMapRange'); k.inputs[1].default_value=-.012; k.inputs[2].default_value=.012; n.links.new(g.outputs[0],k.inputs[0])   # 0 = ya borrado, 1 = aún con fronteras
    mx=N('ShaderNodeMix'); mx.data_type='RGBA'; n.links.new(k.outputs[0],mx.inputs[0]); n.links.new(im[1].outputs[0],mx.inputs[6]); n.links.new(im[0].outputs[0],mx.inputs[7]); n.links.new(mx.outputs[2],b.inputs['Base Color'])
    l=N('ShaderNodeMath'); l.operation='MULTIPLY'; n.links.new(k.outputs[0],l.inputs[0]); n.links.new(im[2].outputs[0],l.inputs[1]); l2=N('ShaderNodeMath'); l2.operation='MULTIPLY'; n.links.new(l.outputs[0],l2.inputs[0]); l2.inputs[1].default_value=3.2; b.inputs['Emission Color'].default_value=(1,.97,.80,1); n.links.new(l2.outputs[0],b.inputs['Emission Strength'])
    b.inputs['Roughness'].default_value=.45; b.inputs['Coat Weight'].default_value=.25; return m,g.inputs[1]
MTI,UM=tierra()
class Tie(Pais):
    def __init__(s,r):
        super().__init__('tierra',r,None,mat('#ffffff')); D.objects.remove(s.cu); bpy.ops.mesh.primitive_uv_sphere_add(segments=128,ring_count=64,radius=1); s.cu=C.object; s.cu.data.materials.append(MTI); [setattr(p,'use_smooth',True) for p in s.cu.data.polygons]; s.cu.parent=s.h
TI=Tie(1.6); NB=[]; q=random.Random(4)
for i in range(16):
    a,e=q.uniform(0,6.28),q.choice([q.uniform(.80,1.15),q.uniform(-1.15,-.72)]); o=vac(0,0,0,TI.h); k=[esf((j-1.5)*.10,0,0,q.uniform(.055,.095),mat('#ffffff',1,em=.12),o,(1.2,.9,.45),14) for j in range(4)]; NB.append((o,a,e))
LU=esf(4.6,5.5,3.0,.62,mat('#cfd3df',.9,bump=.6,esc=4,var=.12),None,n=48); r=random.Random(3)
[esf(math.cos(a)*math.cos(e)*70,abs(math.sin(a)*math.cos(e))*70,math.sin(e)*70,r.uniform(.05,.17),mat(r.choice(['#ffffff','#ffe9b8','#bcd4ff']),1,em=6),None,n=6) for a,e in [(r.uniform(0,3.14),r.uniform(-.8,.8)) for _ in range(420)]]
cielo('#060a24','#1b1550',.9); sol(1.05,-.7,4.4,(1,.95,.86)); area(5,-3,-1,0,0,0,260,4,(.45,.55,1)); area(-3,-6,3,0,0,0,170,3,(1,.95,.9)); area(0,5,4,0,0,0,500,4,(.5,.7,1))
GO=vac(); ro=mat('#ff7fa6',.62,co=.15,bump=.12,esc=26); caja(-.62,0,0,1.9,1.25,.95,ro,GO,.20); caja(1.02,0,0,1.42,1.27,.97,mat('#f7f7f2',.85),GO,.14); caja(.25,0,0,.95,1.30,1.0,mat('#3c74d8',.45,co=.4),GO,.05)
PSS=[]; 
for i in range(26): o=caja(0,0,0,.24,.32,.045,mat(q.choice(['#7a1f2b','#23407a','#2c6b45','#2a2a33','#a3282d']),.55,co=.2),None,.01); PSS.append((o,q.uniform(0,6.28),q.uniform(2.05,3.0),q.choice([-1,1])*q.uniform(1.25,1.9),q.uniform(.15,.4)))
RE=[(texto3(s,0,0,0,1.0,mat(c,.35,co=.5,em=.25),None,.12)) for s,c in(('193','#ffffff'),('1','#ffd23f'))]; SI7=texto3('7 DÍAS',0,0,0,1.25,mat('#ffd23f',.35,co=.5,em=.25),None,.14)
MI=[esf(0,0,-90,q.uniform(.03,.07),mat('#ff7fa6',.7),None,(1.7,.8,.7),10) for _ in range(70)]
CZ=0
def pinta(t):
    # borrado: barrido de la goma por delante del globo
    u=cl((t-11.05)/1.0); lon=-.02+u*.62 if t<12.2 else 1.2; UM.default_value=lon if t>11.0 else -1
    vis=t>=12.62; TI.cara.scale=(1,1,1) if vis else (.001,)*3; k=mue(t-12.62,2,6) if vis else 1
    rot=.10*math.sin(t*.5)
    kw=dict(op=0,sm=.9,cej=(.4,-.1),mira=(.3*math.sin(t*1.4),.1),ojo=1.05)
    if 12.6<=t<17.0: kw.update(sm=1.,mira=(.75*math.sin((t-12.6)*1.7),.15),op=.22*max(0,math.sin((t-12.6)*3))) 
    elif 17.0<=t<19.05: kw.update(sm=1.,cej=(.7,-.05),ojo=.92,mira=(-.3,.4))
    elif 19.05<=t<21.45: w=ss((t-19.6)/.5); kw.update(sm=1-1.6*w,cej=(.6+.4*w,-.1-.45*w),ojo=1+.22*w,mira=(.2-.2*w,-.1),op=.18*w)
    elif t>=21.45: kw.update(sm=-.15,cej=(-.1,.05),ojo=.72,mira=(0,0),lado=.6)
    TI.pon((0,0),t,z0=-1.6,gira=rot,cab=.04*math.sin(t*.8),tl=.06*math.sin(t*.9)+(.07*math.sin(t*40)*math.exp(-3*max(0,t-19.7))*(t>19.7)),**kw); TI.cu.rotation_euler=(.18,0,-.62-.10*(t-9.3)+(3.2*ss((t-12.0)/.9) if t>12.0 else 0)*1.0)
    for o,a,e in NB: aa=a+t*.07; rr=1.06; o.location=(rr*math.cos(aa)*math.cos(e),rr*math.sin(aa)*math.cos(e),rr*math.sin(e)); o.rotation_euler=(0,0,aa+math.pi/2)
    if 10.9<t<12.3: s=math.sin(t*22); GO.location=(-2.1+4.6*u+.25*s,-1.95,.15+.35*math.sin(u*3.1)); GO.rotation_euler=(.1*s,.5+.15*s,.1*s); GO.scale=(.78,)*3
    else: GO.location=(0,0,-90)
    for i,o in enumerate(MI): g=t-11.05-i/70.; x0=-2.1+4.6*i/70; r_=random.Random(i); o.location=(x0+r_.uniform(-.7,.7)*g,-1.75-.5*g*r_.random(),.1+r_.uniform(-.9,.9)*(.3+g)-.35*g*g) if 0<g<2.2 and t<12.6 else (0,0,-90)
    # números en 3D
    z1=t-9.75; z2=t-11.62
    RE[0].location=(-2.30,-1.7,-.05) if 0<z1 and t<12.6 else (0,0,-90); RE[0].scale=(max(.01,mue(z1,2.2,7)*.88) if z2<0 else max(.01,1-cl(z2/.15)),)*3
    RE[1].location=(2.35,-1.7,-.05) if z2>0 and t<12.6 else (0,0,-90); RE[1].scale=(max(.01,1.45*mue(z2,2.2,6)),)*3
    for j,(o,a,rr,z,v) in enumerate(PSS):
        g=t-13.2-j*.03; aa=a+t*v*2.2; k_=ss(g/.5)*(1-ss((t-16.5)/.5)); o.location=(rr*math.cos(aa),rr*math.sin(aa),z) if k_>.01 else (0,0,-90); o.scale=(k_,)*3; o.rotation_euler=(t*1.3+j,t*.9,t+j)
    z=t-22.35; SI7.location=(0,-2.35,-.98) if z>0 else (0,0,-90); SI7.scale=(max(.01,.62*mue(z,2.4,7)),)*3; SI7.rotation_euler=(math.pi/2-.10,0,.05*math.sin(t*3))
    if t<12.6: a=(t-9.3)/3.3; camara((-.6+.9*a,-8.2+.5*a,.5),(0,0,.0),38,t)
    elif t<17.0: a=ss((t-12.6)/4.4); camara((1.5-2.6*a,-7.0-.4*a,.7-.5*a),(0,0,.05),39,t)
    elif t<21.45: a=ss((t-17.0)/4.2); camara((0,-6.7+1.9*a,.25),(0,0,.02),40,t,.012*math.sin(t*37)*(19.9<t<20.5))
    else: a=(t-21.45)/2.2; camara((0,-6.9-.2*a,-.12),(0,0,-.22),35,t)
if __name__=='__main__': corre(pinta)
