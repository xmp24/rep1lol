"""Decorados del mapache."""
import bpy,math,random,numpy as np
import kit,mats
from kit import *
import world as w
import world2
from world2 import mat
from mats import N,hexc,glow
import chars,fauna
pi=math.pi
OR=dict(tienda=(0,0),refugio=(100,0),dojo=(200,0),dmv=(300,0),calle=(0,200))
def hz(x,y): return 0.
w.H=lambda x,y:np.zeros_like(np.asarray(x,float));w.hz=hz;w.P=lambda x,y,dz=0:(x,y,dz)
world2.hz=hz;world2.H=w.H;world2.P=w.P
def tiles(name,c1,c2,size,mort='#8f8a80',rough=.25,ms=.012,coat=.3):
    m=bpy.data.materials.new(name);mats._c[name]=m;n=N(m);pos=n('ShaderNodeTexCoord').outputs['Object'];g=n('ShaderNodeNewGeometry').outputs['Normal'];sp=n('ShaderNodeSeparateXYZ',{0:pos});ab=n('ShaderNodeSeparateXYZ',{0:n('ShaderNodeVectorMath',{0:g},operation='ABSOLUTE').outputs[0]})
    up=n.ma('GREATER_THAN',ab.outputs[2],.6);sx=n.ma('GREATER_THAN',ab.outputs[0],.6)
    a=n.mix(up,n.mix(sx,n('ShaderNodeCombineXYZ',{0:sp.outputs[0],1:sp.outputs[2]}).outputs[0],n('ShaderNodeCombineXYZ',{0:sp.outputs[1],1:sp.outputs[2]}).outputs[0]),n('ShaderNodeCombineXYZ',{0:sp.outputs[0],1:sp.outputs[1]}).outputs[0])
    b=n('ShaderNodeTexBrick',{'Vector':a,'Color1':(0,0,0,1),'Color2':(1,1,1,1),'Mortar':(.5,.5,.5,1),'Scale':1.,'Mortar Size':ms,'Mortar Smooth':.2,'Brick Width':size,'Row Height':size});b.offset=0
    ch=n('ShaderNodeTexChecker',{'Vector':a,'Color1':(0,0,0,1),'Color2':(1,1,1,1),'Scale':1/size}).outputs[1];ns=n('ShaderNodeTexNoise',{'Vector':pos,'Scale':2.2,'Detail':5}).outputs[0];nf=n('ShaderNodeTexNoise',{'Vector':pos,'Scale':38.,'Detail':2}).outputs[0]
    c=n.mix(ch,hexc(c1),hexc(c2));c=n('ShaderNodeHueSaturation',{'Color':c,'Value':n.ma('ADD',.86,n.ma('ADD',n.ma('MULTIPLY',b.outputs[0],.10),n.ma('MULTIPLY',ns,.16)))}).outputs[0];c=n.mix(b.outputs[1],c,hexc(mort));c=n.mix(n.ma('MULTIPLY',n.ramp(ns,(.55,0),(.75,1)),.22),c,hexc('#6d5a44'));P=n('ShaderNodeNewGeometry').outputs['Pointiness']
    bs=n('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':n.ma('ADD',rough,n.ma('MULTIPLY',nf,.18)),'Normal':n('ShaderNodeBump',{'Height':n.ma('SUBTRACT',1,b.outputs[1]),'Strength':.5,'Distance':.008}).outputs[0]});bs.inputs['Coat Weight'].default_value=coat;n('ShaderNodeOutputMaterial',{'Surface':bs.outputs[0]});return m
def pic(name,a,bg=None,emit=0,rough=.5):
    """imagen (RGBA uint8) como material"""
    h,wd=a.shape[:2]
    if bg is not None: k=a[...,3:].astype('f')/255;a=np.dstack([(a[...,:3]*k+np.array(bg)*(1-k)).astype(np.uint8),np.full((h,wd),255,np.uint8)])
    im=bpy.data.images.new(name,wd,h,alpha=True);im.pixels.foreach_set((a[::-1].astype('f')/255).ravel());im.pack();m=bpy.data.materials.new(name);n=N(m);t=n('ShaderNodeTexImage');t.image=im
    if emit: sh=n('ShaderNodeEmission',{'Color':t.outputs[0],'Strength':emit}).outputs[0]
    else: sh=n('ShaderNodeBsdfPrincipled',{'Base Color':t.outputs[0],'Roughness':rough}).outputs[0]
    if bg is None: sh=n('ShaderNodeMixShader',{0:t.outputs[1],1:n('ShaderNodeBsdfTransparent').outputs[0],2:sh}).outputs[0]
    n('ShaderNodeOutputMaterial',{'Surface':sh});return m
def plane(m,wd,ht,name='foto',loc=(0,0,0),rot_=(0,0,0),cloth=0):
    n=1 if not cloth else 14;vs=[];uv=[];fs=[]
    for j in range(n+1):
        for i in range(n+1): u,v=i/n,j/n;vs.append(((u-.5)*wd,cloth*math.sin(u*9+v*2)*(1-v*.6)*.5,(v-.5)*ht));uv.append((u,v))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i;fs.append((a,a+1,a+n+2,a+n+1))
    me=bpy.data.meshes.new(name);me.from_pydata(vs,[],fs);l=me.uv_layers.new();l.data.foreach_set('uv',[c for f in fs for q in f for c in uv[q]]);me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(fs));o=bpy.data.objects.new(name,me);o.location=loc;o.rotation_euler=rot_;bpy.context.scene.collection.objects.link(o);return o
def crop(a,x0,y0,x1,y1): h,wd=a.shape[:2];return a[int(y0*h):int(y1*h),int(x0*wd):int(x1*wd)].copy()
def letras(txt,m,size,loc,ext=.02,rz=0,back=None):
    o=w.text(txt,m,size,'txt_'+txt[:8],ext);o.location=loc;o.rotation_euler=(pi/2,0,rz);return o
BOT=[]
def botellas(M):
    global BOT
    lq=['#b5601c','#7a3410','#d99a3a','#2f6b3a','#d8e4e6','#6a1f2c','#24324e','#c9a24a'];S=[[(0,0),(.040,0),(.043,.01),(.043,.17),(.030,.205),(.015,.225),(.0145,.285),(0,.285)],[(0,0),(.047,0),(.050,.01),(.046,.14),(.020,.175),(.016,.25),(0,.25)],[(0,0),(.034,0),(.036,.01),(.036,.20),(.014,.25),(.013,.315),(0,.315)],[(0,0),(.052,0),(.055,.02),(.050,.10),(.056,.13),(.030,.165),(.017,.185),(.017,.225),(0,.225)]]
    lab=['#f4ead0','#1f1a1c','#e8d6a8','#c23a2c','#f7f4ec','#d8b04a','#2d4a7a','#efe0c0'];R=[]
    for i in range(8):
        b=B();pr=S[i%4];g=M['vid%d'%i]=mat('vid%d'%i,lq[i],tuple2(lq[i]),rough=.08,coat=.8,bump=0,cav=0,scale=1.5);b.lathe(pr,g,None,18);top=pr[-2];b.lathe([(top[0]+.004,top[1]-.035),(top[0]+.005,top[1]+.012),(0,top[1]+.014)],mat('tapon%d'%(i%3),('#22181a','#b8892e','#8a2a22')[i%3],'#120c0c',rough=.35,bump=0),None,14)
        rl=pr[2][0]+.0012;z0,z1=(.045,.125) if i%4!=3 else(.035,.095);b.lathe([(rl,z0),(rl,z1)],mat('etiq%d'%i,lab[i],lab[i],rough=.7,bump=.05,cav=0),None,18);b.lathe([(rl+.0006,(z0+z1)/2-.007),(rl+.0006,(z0+z1)/2+.009)],mat('etiq%d'%((i+3)%8),lab[(i+3)%8],lab[(i+3)%8],rough=.7,bump=.05,cav=0),None,18);o=b.finish('botella%d'%i);o.location=(0,-60,0);R.append(o)
    BOT=R;return R
def tuple2(h): c=hexc(h);return '#%02x%02x%02x'%tuple(int(max(0,min(1,(x*.45)**(1/2.2)))*255) for x in c[:3])
def estante(M,L_,H_=2.15,lev=5,dep=.34):
    """mueble a lo largo de x, frente en -y"""
    b=B();c=M['made'];b.box((0,dep/2,H_/2),(L_,.03,H_),M['madeo'],bev=.005);b.box((0,0,.06),(L_,dep,.12),M['madeo'],bev=.01);b.box((0,0,H_),(L_+.06,dep+.06,.05),c,bev=.012)
    for s in(-1,1): b.box((s*L_/2,0,H_/2),(.05,dep,H_),c,bev=.01)
    for k in range(1,int(L_//1.6)+1): x=-L_/2+k*L_/(int(L_//1.6)+1);b.box((x,0,H_/2),(.035,dep,H_),c,bev=.008)
    for i in range(lev):
        z=.14+i*(H_-.16)/lev;b.box((0,0,z),(L_-.02,dep-.01,.03),c,bev=.006);b.box((0,-dep/2-.004,z),(L_-.04,.012,.045),M['crema'],bev=.003)
        for q in np.arange(-L_/2+.2,L_/2-.1,.34): b.box((q,-dep/2-.012,z),(.12,.006,.035),M['rojo'] if int(q*7)%3==0 else M['blanco'],bev=.001)
    return b.finish('estante'),[.14+i*(H_-.16)/lev+.017 for i in range(lev)]
def sala(M,x0,x1,y0,y1,H_,suelo,pared,zoc,techo=None,hueco=None):
    b=B();b.box(((x0+x1)/2,(y0+y1)/2,-.05),(x1-x0,y1-y0,.1),suelo,bev=0);T=.14
    def muro(ax,c,a0,a1,m=pared):
        L=[(a0,a1,0,H_)]
        if hueco and hueco[0]==(ax,c): h0,h1,hz_=hueco[1:];L=[(a0,h0,0,H_),(h1,a1,0,H_),(h0,h1,hz_,H_)]
        for p,q,z0,z1 in L:
            if ax=='y': b.box(((p+q)/2,c,(z0+z1)/2),(q-p,T,z1-z0),m,bev=0);z0==0 and b.box(((p+q)/2,c-T/2-.012,.07),(q-p,.025,.14),zoc,bev=.006)
            else: b.box((c,(p+q)/2,(z0+z1)/2),(T,q-p,z1-z0),m,bev=0);s=1 if c<(x0+x1)/2 else -1;z0==0 and b.box((c+s*(T/2+.012),(p+q)/2,.07),(.025,q-p,.14),zoc,bev=.006)
    muro('y',y1,x0,x1);muro('x',x0,y0,y1);muro('x',x1,y0,y1)
    return b,muro
def techo_reg(M,x0,x1,y0,y1,H_,hoyo=None,luz=()):
    b=B();s=.9;nx,ny=int(round((x1-x0)/s)),int(round((y1-y0)/s));sx,sy=(x1-x0)/nx,(y1-y0)/ny
    for i in range(nx):
        for j in range(ny):
            c=(x0+(i+.5)*sx,y0+(j+.5)*sy)
            if hoyo and abs(c[0]-hoyo[0])<sx/2 and abs(c[1]-hoyo[1])<sy/2: W_=(c,sx,sy);continue
            m=M['fluor'] if (i,j) in luz else M['placa'];b.box((c[0],c[1],H_+.02),(sx-.03,sy-.03,.03),m,bev=.004,seg=1)
    for i in range(nx+1): b.box((x0+i*sx,(y0+y1)/2,H_),(.03,y1-y0,.03),M['blanco'],bev=0)
    for j in range(ny+1): b.box(((x0+x1)/2,y0+j*sy,H_),(x1-x0,.03,.03),M['blanco'],bev=0)
    b.box(((x0+x1)/2,(y0+y1)/2,H_+1.0),(x1-x0,y1-y0,.05),M['negro'],bev=0)
    if hoyo:
        for q in range(4): b.tube([(hoyo[0]-1.2,hoyo[1]-.4+.25*q,H_+.45+.1*q),(hoyo[0],hoyo[1]-.3+.2*q,H_+.25+.13*q),(hoyo[0]+1.2,hoyo[1]-.4+.25*q,H_+.5)],.02,M[('rojo','negro','azul','crema')[q]],6)
        b.box((hoyo[0]+.1,hoyo[1]+.35,H_+.55),(2.5,.3,.3),M['chapa'],bev=.02)
    return b.finish('techo'),(sx,sy)
HX,HY=-.6071,5.4769 # por donde cae
def tienda(M,W):
    b,muro=sala(M,-5.4,6.8,-3,8.6,3.3,M['s_tienda'],M['p_tienda'],M['madeo'],hueco=(('y',8.6),3.6,4.75,2.25))
    # marco y puerta del bano
    for x in(3.56,4.79): b.box((x,8.52,1.14),(.09,.22,2.30),M['crema'],bev=.01)
    b.box((4.175,8.52,2.30),(1.32,.22,.09),M['crema'],bev=.01)
    # bano
    for c,s in(((2.55,10.55,1.4),(.12,3.9,2.8)),((6.65,10.55,1.4),(.12,3.9,2.8)),((4.6,12.5,1.4),(4.2,.12,2.8))): b.box(c,s,M['t_bano'],bev=0)
    b.box((4.6,10.55,-.045),(4.1,3.9,.1),M['s_bano'],bev=0);b.box((4.6,10.55,2.85),(4.2,4.0,.08),M['placa'],bev=0)
    for x,y,sx,sy in((4.6,12.41,4.0,.03),(2.63,10.55,.03,3.8),(6.57,10.55,.03,3.8)): b.box((x,y,1.5),(sx,sy,.07),M['azul'],bev=.008)
    # vater
    Q=Matrix.Translation((5.35,11.55,0));po=M['porce'];b.M=Q;b.lathe([(0,0),(.17,0),(.165,.06),(.12,.14),(.13,.26),(.205,.38),(.215,.41),(.17,.415),(.15,.36),(.08,.26),(0,.24)],po,Matrix.Diagonal((1,1.28,1,1)),32);b.tube([(.185*math.cos(a),.24*math.sin(a)-.01,.435) for a in np.linspace(0,2*pi,33)[:-1]],.032,po,8,True);b.pillow((0,.42,.62),(.50,.22,.42),po,5,8);b.pillow((0,.42,.85),(.54,.26,.06),po,5,6);b.cyl((-.16,.30,.76),(-.16,.27,.76),.018,M['cromo']);b.box((-.19,.265,.758),(.09,.015,.02),M['cromo'],bev=.005);b.pillow((0,.25,.66),(.42,.05,.44),po,3,7,r=(-.18,0,0));b.M=Matrix.Identity(4)
    b.cyl((6.50,11.35,.80),(6.38,11.35,.80),.015,M['cromo']);b.lathe([(.022,-.06),(.062,-.06),(.062,.06),(.022,.06)],M['blanco'],Matrix.Translation((6.42,11.22,.80))@rot(pi/2),20);b.box((6.40,11.16,.70),(.005,.11,.22),M['blanco'],bev=0)
    # lavabo y espejo
    b.pillow((3.25,12.10,.86),(.72,.52,.16),po,4,9);b.pillow((3.25,12.05,.95),(.50,.34,.05),M['gris'],3,7);b.cyl((3.25,12.2,0),(3.25,12.2,.8),.10,po,.13);b.tube([(3.25,12.30,.94),(3.25,12.30,1.12),(3.25,12.20,1.17),(3.25,12.10,1.12)],.018,M['cromo'],8);[b.cyl((3.25+s*.12,12.3,.94),(3.25+s*.12,12.3,1.01),.022,M['cromo']) for s in(-1,1)];b.box((3.25,12.42,1.75),(.80,.04,.95),M['cromo'],bev=.01);b.box((3.25,12.395,1.75),(.72,.01,.87),M['espejo'],bev=0);b.box((3.25,12.36,2.35),(.6,.09,.09),M['fluor'],bev=.02)
    # cubo, fregona, papelera
    b.lathe([(0,0),(.17,0),(.21,.32),(.19,.32),(.155,.03),(0,.03)],M['ama'],Matrix.Translation((2.95,10.6,0)),22);b.cyl((2.95,10.62,.1),(2.75,10.9,1.55),.016,M['made']);[b.tube([(2.95,10.6,.25),(2.95+.10*math.cos(a),10.6+.10*math.sin(a),.14),(2.95+.15*math.cos(a),10.6+.15*math.sin(a),.05)],.012,M['crema'],5) for a in np.linspace(0,6.2,14)]
    b.lathe([(0,0),(.13,0),(.16,.40),(.145,.40),(.12,.02),(0,.02)],M['chapa'],Matrix.Translation((6.3,10.4,0)),20);[b.pillow((6.3+random.uniform(-.08,.08),10.4+random.uniform(-.08,.08),.38+.05*k),(.11,.10,.09),M['blanco'],3,4,noise=.3) for k in range(4)]
    # mostrador y caja
    b.box((5.2,2.6,.5),(1.0,2.6,1.0),M['made'],bev=.02);b.box((5.2,2.6,1.03),(1.12,2.75,.07),M['madeo'],bev=.02);b.pillow((5.15,3.1,1.17),(.46,.42,.22),M['negro'],5,6);b.box((5.0,3.1,1.40),(.05,.36,.26),M['negro'],(0,-.25,0),bev=.02);b.box((4.97,3.1,1.40),(.02,.30,.20),M['pant'],(0,-.25,0),bev=0);[b.box((5.0+.05*i,2.96+.07*j,1.29),(.035,.05,.02),M['blanco'],bev=.004) for i in range(3) for j in range(4)]
    b.lathe([(0,0),(.09,0),(.10,.16),(.0,.16)],M['cristal'],Matrix.Translation((5.0,2.0,1.065)),16);b.box((5.65,2.4,1.6),(.08,1.6,1.0),M['madeo'],bev=.01)
    # cajas de carton en pila
    for x,y,z,a in((-4.6,1.0,.25,.1),(-4.55,1.05,.75,-.12),(-4.0,.7,.25,.3),(2.6,7.9,.25,.05),(2.62,7.95,.75,.2)): b.box((x,y,z),(.62,.5,.48),M['carton'],(0,0,a),bev=.015);b.box((x,y,z+.242),(.10,.5,.004),M['crema'],(0,0,a),bev=0)
    b.finish('tienda')
    _,(sx,sy)=techo_reg(M,-5.4,6.8,-3,8.6,3.3,(HX,HY),((3,3),(3,9),(9,6),(9,2)))
    pl=B();pl.box((0,0,0),(sx-.03,sy-.03,.035),M['placa'],bev=.006);W['placa']=pl.finish('placa');W['hoyo']=(HX,HY,3.32)
    # estanterias y botellas
    rs=np.random.RandomState(4);W['bot']=[]
    def llena(x0,y0,a,L_,niv,seed,fal=0):
        c,s=math.cos(a),math.sin(a)
        for z in niv:
            k=int(rs.randint(8));q=-L_/2+.10
            while q<L_/2-.08:
                if rs.rand()<.30: k=rs.randint(8)
                y=-.06+rs.uniform(-.02,.02);o=inst(BOT[k],(x0+c*q-s*y,y0+s*q+c*y,z),rs.rand()*6,rs.uniform(.95,1.08));W['bot'].append((o,rs.rand()));q+=.128+.02*rs.rand()
    for x,a,L_ in((-2.75,pi/2,5.6),(1.35,-pi/2,5.6)):
        o,nv=estante(M,L_);o.location=(x,4.6,0);o.rotation_euler[2]=a;llena(x,4.6,a,L_,nv,1);q=inst(o,(x+(-.36 if x<0 else .36),4.6,0),a+pi)
    o,nv=estante(M,8.6,2.3);o.location=(-1.05,8.30,0);llena(-1.05,8.30,0,8.6,nv,2)
    o2,nv=estante(M,3.6,2.1);o2.location=(-5.15,5.2,0);o2.rotation_euler[2]=pi/2;llena(-5.15,5.2,pi/2,3.6,nv,3)
    # carteles
    b=B()
    for x in(-1.55,-.05): b.cyl((x,3.0,2.75),(x,3.0,3.3),.008,M['cromo'],seg=6)
    b.box((HX,3.0,2.55),(1.9,.05,.46),M['madeo'],bev=.02);b.box((HX,2.97,2.55),(1.80,.02,.38),M['rojo'],bev=.01);b.box((4.175,8.47,2.62),(.95,.05,.30),M['verdeo'],bev=.02);b.finish('letreros')
    letras('WHISKEY',M['crema'],.30,(HX,2.95,2.55),.008);letras('RESTROOM',M['letv'],.15,(4.175,8.43,2.62),.005);letras('SPIRITS',M['neon'],.62,(-1.05,8.42,2.78),.03)
    # puerta del bano
    q=B();q.box((.56,0,1.09),(1.10,.05,2.16),M['azulp'],bev=.012);q.box((.56,-.03,1.62),(.7,.02,.75),M['azul'],bev=.01);q.box((.56,-.03,.55),(.7,.02,.75),M['azul'],bev=.01);q.pillow((1.0,-.07,1.05),(.07,.07,.07),M['laton'],2,5);W['pbano']=q.finish('puertabano');W['pbano'].location=(3.62,8.62,0)
    # pila de cajas de whisky donde aterriza
    W['caja']=[]
    q=B();q.box((0,0,.17),(.48,.40,.34),M['carton'],bev=.012);q.box((0,-.202,.18),(.34,.004,.15),M['crema'],bev=0);q.box((0,-.205,.18),(.28,.004,.03),M['rojo'],bev=0);k0=q.finish('cajaw');k0.location=(0,-60,0)
    for k,(dx,dy,z) in enumerate(((-.52,0,0),(0,.02,0),(.52,0,0),(-.26,.0,.345),(.26,.02,.345),(0,0,.69))): W['caja'].append((inst(k0,(HX+dx,HY+dy,z),.04*(k%3-1)),(HX+dx,HY+dy,z)))
    W['pil']=[]
    for k in range(34): i=k%8;W['pil'].append(inst(BOT[(k*3)%8],(0,-60,0)))
    # el desastre
    b=B();r=random.Random(8)
    for x,y,s in((HX,HY-.4,1.0),(-1.6,3.3,.62),(.3,2.2,.55),(-.4,6.7,.5),(1.9,7.6,.5),(3.6,7.5,.45),(4.4,9.7,.32)):
        n=22;P=[(x+s*(1+.25*math.sin(3*a+x)+.12*math.sin(7*a+y))*math.cos(a),y+s*.62*(1+.22*math.sin(4*a+y))*math.sin(a),.006) for a in np.linspace(0,2*pi,n+1)[:-1]];b.add(P,[tuple(range(n))],M['charco'])
    for i in range(210):
        c=r.choice(((HX,HY-.3,1.3),(-1.4,3.4,.9),(.3,2.4,.8),(1.9,7.4,.7)));x,y=c[0]+r.gauss(0,.5)*c[2],c[1]+r.gauss(0,.45)*c[2];a=r.random()*6;s=r.uniform(.02,.07);z=.012+r.random()*.02;b.add([(x+s*math.cos(a),y+s*math.sin(a),z),(x+s*math.cos(a+2.2),y+s*math.sin(a+2.2),z+.01),(x+s*.7*math.cos(a+4),y+s*.7*math.sin(a+4),z+.03*r.random())],[(0,1,2)],M['vid%d'%r.choice((0,1,3))])
    for i in range(26): x,y=HX+r.gauss(0,.6),HY+r.gauss(0,.5);b.box((x,y,.02),(r.uniform(.05,.22),r.uniform(.05,.18),.03),M['placa'],(r.uniform(-.2,.2),r.uniform(-.2,.2),r.random()*3),bev=.003,seg=1)
    W['lio']=[b.finish('desastre')]
    for i in range(26):
        c=((HX,HY-.6,1.2),(-1.3,3.2,.9),(.3,2.0,.8),(2.6,7.5,.8),(4.3,9.9,.3))[i%5];o=inst(BOT[(i*5)%8],(c[0]+r.gauss(0,.45)*c[2],c[1]+r.gauss(0,.4)*c[2],.045));o.rotation_euler=(pi/2,0,r.random()*6);W['lio'].append(o)
    # cinta policial
    b=B();
    for z,a in((.75,.10),(1.25,-.12),(1.75,.06)): b.box((4.175,8.36,z),(1.55,.006,.10),M['ama'],(0,a,0),bev=0)
    W['cinta']=[b.finish('cinta')];[W['cinta'].append(letras('CRIME SCENE',M['negro'],.080,(4.175,8.355,z),.001)) for z in(.75,1.25,1.75)]
    for o,a in zip(W['cinta'][1:],(.10,-.12,.06)): o.rotation_euler=(pi/2,a,0)
def calle(M,W):
    X,Y=OR['calle'];b=B();b.M=Matrix.Translation((X,Y,0));b.box((0,-10,-.06),(160,44,.1),M['asfalto'],bev=0);b.box((0,5.2,.05),(44,3.4,.16),M['acera'],bev=.03);b.box((0,40,-.05),(160,60,.1),M['cesped'],bev=0)
    for i in range(12): b.box((-16.5+3*i,-.6,.0),(.12,5.2,.012),M['blanco'],bev=0)
    b.box((0,-9.5,.0),(90,.16,.012),M['ama'],bev=0);b.box((0,-9.9,.0),(90,.16,.012),M['ama'],bev=0)
    H_=4.7;b.box((0,13.4,H_/2),(40,8.0,H_),M['ladri'],bev=.02);b.box((0,8.2,(H_+3.0)/2),(40,2.44,H_-3.0),M['ladri'],bev=.02);b.box((0,8.2,.10),(40,2.44,.22),M['s_dmv'],bev=0)
    for x,wd_ in((-16.8,6.4),(-4.8,1.6),(4.8,1.6),(16.8,6.4)): b.box((x,8.2,1.5),(wd_,2.44,3.0),M['ladri'],bev=.02);[(b.box((-18.75+2.5*i,6.95,H_+.12),(2.46,.6,.46),M['corni'],bev=.04),b.box((-18.75+2.5*i,6.93,H_+.38),(2.52,.72,.09),M['blanco'],bev=.03)) for i in range(16)];b.box((0,12.2,H_-.02),(39,10,.1),M['negro'],bev=0)
    for k in range(3):
        x=(k-1)*9.6;em=M['esc%d'%k];b.box((x,9.36,1.6),(8.0,.04,2.8),em,bev=0);b.box((x,8.2,2.97),(8.0,2.4,.06),M['fluor'],bev=0)
        for i in range(4):
            if k==0: b.cyl((x-3+2*i,8.4,1.0),(x-3+2*i,8.4,2.3),.22,M['rojo']);b.cyl((x-3+2*i,8.4,2.3),(x-3+2*i,8.4,3),.012,M['chapa'])
            if k==2: b.box((x-3+2*i,8.6,.75),(1.5,.6,1.1),M['gris'],bev=.03);b.box((x-3+2*i,8.6,1.6),(.6,.05,.45),M['negro'],bev=.02);b.box((x-3+2*i,8.7,2.4),(1.2,.05,.35),M['azul'],bev=.02)
        for i in range(5): b.box((x-4+2.0*i,6.84,1.55),(.09,.10,2.7),M['chapa'],bev=.01)
        b.box((x,6.84,.33),(8.0,.10,.10),M['chapa'],bev=.01);b.box((x,6.84,2.88),(8.0,.10,.10),M['chapa'],bev=.01)
        b.box((x+1.0,6.80,1.5),(.07,.06,2.55),M['chapa'],bev=.01);[b.cyl((x+1.0+s*.14,6.74,1.1),(x+1.0+s*.14,6.74,1.7),.018,M['cromo']) for s in(-1,1)]
        # toldo
        tc=(M['azulp'],M['rojo'],M['verdeo'])[k]
        for i in range(16): u=-4.1+8.2*i/16;b.add([(x+u,6.85,3.45),(x+u+.5125,6.85,3.45),(x+u+.5125,5.65,2.98),(x+u,5.65,2.98),(x+u,5.65,2.78),(x+u+.5125,5.65,2.78)],[(0,1,2,3),(3,2,5,4)],tc if i%2 else M['blanco'])
        b.box((x,6.82,3.98),(6.4,.18,.86),M['madeo'],bev=.04)
    b.box((-1.1,6.80,2.35),(1.75,.05,.52),M['negro'],bev=.05)
    for x,h in((-14.6,1.1),(14.6,1.3)): b.box((x,5.9,h/2+.1),(1.2,.7,h),M['chapa'],bev=.04)
    # contenedor y cubos
    b.box((17.6,4.6,.75),(2.4,1.5,1.2),M['verdeo'],bev=.05);b.box((17.6,4.6,1.42),(2.5,1.6,.10),M['negro'],(.10,0,0),bev=.03);[b.cyl((17.6+s*1.0,3.9,.0),(17.6+s*1.0,3.9,.18),.09,M['negro']) for s in(-1,1)]
    # farolas
    for x in(-12,2.5,15): b.cyl((x,-5.6,0),(x,-5.6,6.2),.08,M['chapa'],.05);b.tube([(x,-5.6,6.1),(x,-5.3,6.5),(x,-4.4,6.6)],.045,M['chapa'],8);b.pillow((x,-4.1,6.55),(.35,.8,.14),M['chapa'],3,5);b.box((x,-4.1,6.46),(.24,.6,.04),M['lamp'],bev=0)
    # unidades de aire del tejado
    for x in(-6,4.4): b.box((x,10,H_+.55),(1.6,1.4,1.0),M['chapa'],bev=.04);b.lathe([(0,.0),(.5,0),(.5,.08),(0,.08)],M['negro'],Matrix.Translation((x,10,H_+1.05)),20)
    # coche
    for cx,cy,cm in((-7.8,-.9,'azulp'),(7.2,-.7,'blanco')):
        T=b.M;b.M=T@Matrix.Translation((cx,cy,0));cr=M['pcoche_'+cm];b.pillow((0,0,.62),(1.9,4.3,.72),cr,5,10);b.pillow((0,.25,1.12),(1.62,2.3,.78),M['luna'],4,10);b.pillow((0,.3,1.44),(1.45,1.7,.16),cr,4,7);[b.lathe([(.12,-.12),(.33,-.12),(.35,-.06),(.35,.06),(.33,.12),(.12,.12)],M['negro'],Matrix.Translation((s*.86,y,.35))@rot(0,pi/2),24) for s in(-1,1) for y in(-1.35,1.35)];[b.lathe([(0,.125),(.19,.125),(.2,.10)],M['cromo'],Matrix.Translation((s*.86,y,.35))@rot(0,s*pi/2),16) for s in(-1,1) for y in(-1.35,1.35)];[b.pillow((s*.66,-2.08,.72),(.36,.16,.18),M['lamp2'],3,5) for s in(-1,1)];b.box((0,-2.14,.52),(1.1,.06,.14),M['negro'],bev=.02);b.M=T
    b.finish('callec');W['rot']=[];o,nv=estante(M,3.7,2.1);o.location=(X-2.0,Y+8.9,.2);o2=inst(o,(X+2.0,Y+8.9,.2));o3=inst(o,(X-2.6,Y+7.75,.2),0,(.7,1,.52));rr=random.Random(4)
    for cx in(-2.0,2.0):
        for z in nv:
            for q in np.arange(-1.72,1.75,.15): inst(BOT[rr.randrange(8)],(X+cx+q,Y+8.84,z+.2),rr.random()*6)
    for z in nv:
        for q in np.arange(-1.2,1.25,.17): inst(BOT[rr.randrange(8)],(X-2.6+q,Y+7.70,z*.52+.21),rr.random()*6)
    for k,t in enumerate(('KARATE','LIQUOR','DMV')): letras(t,M['nK%d'%k],.66,(X+(k-1)*9.6,Y+6.70,3.98),.05)
    W['closed']=[letras('OPEN',M['neonv'],.36,(X-1.1,Y+6.76,2.35),.02),letras('CLOSED',M['neon'],.36,(X-1.1,Y+6.76,2.35),.02)]
    tr=[world2.blob_tree(M,None,6.0,2.4),world2.blob_tree(M,None,8.0,3.0,k='leafd')];r=random.Random(2)
    for t in tr:t.location=(0,-60,0)
    for i in range(26): inst(tr[i%2],(X-46+i*3.7+r.uniform(-1,1),Y+23+r.uniform(-1,9),0),r.random()*6,r.uniform(.9,1.4))
    for x in(-24,24.5): inst(tr[0],(X+x,Y+6,0),x,.9)
def refugio(M,W):
    X,Y=OR['refugio'];b,_=sala(M,X-7.5,X+17,-3,4.6,3.2,M['s_ref'],M['p_ref'],M['blanco'])
    b.box((X+4.75,4.51,.62),(24.4,.03,1.0),M['ref2'],bev=0);b.box((X+4.75,4.49,1.14),(24.4,.05,.06),M['blanco'],bev=.01)
    # camita, ventana
    b.pillow((X-4.6,2.5,.20),(2.3,1.7,.36),M['cama'],4,12,noise=.02);b.pillow((X-4.6,2.45,.33),(1.8,1.25,.16),M['crema'],3,9)
    b.tube([(X-4.6+1.05*math.cos(a),2.5+.78*math.sin(a),.36) for a in np.linspace(0,2*pi,29)[:-1]],.16,M['cama'],10,True)
    b.box((X-4.6,4.50,2.05),(2.3,.08,1.5),M['blanco'],bev=.02);b.box((X-4.6,4.455,2.05),(2.1,.02,1.3),M['ventana'],bev=0);b.box((X-4.6,4.43,2.05),(.06,.05,1.3),M['blanco'],bev=.01);b.box((X-4.6,4.43,2.05),(2.1,.05,.06),M['blanco'],bev=.01)
    for s in(-1,1): b.pillow((X-4.6+s*1.25,4.38,2.0),(.42,.12,1.75),M['cortina'],3,8,noise=.05)
    b.lathe([(0,0),(.16,0),(.20,.09),(.17,.09),(.14,.03),(0,.03)],M['rojo'],Matrix.Translation((X-3.0,1.6,0)),22);b.lathe([(0,.05),(.15,.06),(0,.085)],M['azulc'],Matrix.Translation((X-3.0,1.6,0)),18)
    # tablon
    b.box((X+.2,4.47,1.95),(3.5,.07,1.75),M['made'],bev=.02);b.box((X+.2,4.425,1.95),(3.3,.02,1.55),M['corcho'],bev=0)
    [b.box((X-.95+1.15*k,4.40,1.45+(.05 if k==1 else 0)),(.80,.012,.21),M['ama'],bev=0) for k in range(3)];P=[(X-.95,4.38,1.95),(X+.2,4.38,2.0),(X+1.35,4.38,1.95)];b.tube([P[0][:2]+(2.38,),P[1][:2]+(2.44,),P[2][:2]+(2.38,)],.008,M['rojo'],5);[b.pillow((p[0],4.36,p[2]+.44),(.06,.05,.06),M['rojo'],2,4) for p in P]
    # perchero de camisetas
    b.cyl((X+4.0,2.9,1.95),(X+7.6,2.9,1.95),.025,M['cromo']);[b.cyl((X+x,2.9,0),(X+x,2.9,1.97),.03,M['cromo']) for x in(4.0,7.6)];[b.box((X+x,2.9,.05),(.10,.9,.07),M['cromo'],bev=.02) for x in(4.0,7.6)]
    # jaulas del fondo con barrotes
    for k in range(3):
        x=X+10.3+1.55*(k-1);b.box((x,4.2,1.0),(1.5,.5,1.9),M['gris'],bev=.02);b.box((x,3.945,1.0),(1.34,.02,1.72),M['negro'],bev=0)
    # marco pared de la fama
    b.box((X+14.3,4.50,1.95),(1.75,.07,2.05),M['laton'],bev=.03);b.box((X+14.3,4.46,1.95),(1.58,.03,1.88),M['crema'],bev=.0);b.pillow((X+14.3,4.44,3.05),(.9,.10,.34),M['laton'],3,6);b.lathe([(0,0),(.34,0),(.36,.03),(.36,.86),(.38,.90),(0,.90)],M['made'],Matrix.Translation((X+15.75,3.4,0)),24);b.lathe([(0,0),(.12,0),(.10,.03),(.03,.06),(.03,.14),(.13,.24),(.14,.36),(.12,.36),(.0,.2)],M['laton'],Matrix.Translation((X+15.75,3.4,.90)),22)
    b.finish('refugio');_,(sx,sy)=techo_reg(M,X-7.5,X+17,-3,4.6,3.2,(X+12.917,2.225),((4,5),(10,5),(16,5),(21,5)));W['placa2']=inst(W['placa'],(0,-60,0));W['hoyo2']=(X+12.917,2.225,3.22)
    letras('EMPLOYEE',M['madeo'],.20,(X+14.3,4.435,2.70),.004);letras('OF THE MONTH',M['madeo'],.14,(X+14.3,4.435,2.50),.004)
    # fotos: ficha policial x3, camisetas, movil, marco
    dr=lambda q,S=420:fauna.draw_ani('map',q,S)
    fz=[(.10,.10,.90,.72)]
    def ficha(q,tx,fondo):
        import cairocffi as C
        a=dr(q,460);a=crop(a,.22,.30,.78,.74);h,wd=a.shape[:2];sf=C.ImageSurface(C.FORMAT_ARGB32,wd,h);g=C.Context(sf);g.set_source_rgb(*fondo);g.paint();g.set_line_width(2)
        for i in range(7): g.set_source_rgba(0,0,0,.35);g.move_to(0,h*i/7);g.line_to(wd,h*i/7);g.stroke()
        bg=np.frombuffer(sf.get_data(),np.uint8).reshape(h,-1,4)[:,:wd,2::-1].copy();k=a[...,3:]/255.;return np.dstack([(a[...,:3]*k+bg*(1-k)).astype(np.uint8),np.full((h,wd),255,np.uint8)])
    Q=[dict(eye='sly',mouth='smirk',banda=1,turn=-.2),dict(eye='spiral',mouth='wob',pink=1,lengua=1,tilt=.2),dict(eye='wide',mouth='puff',pink=.6,turn=.2)]
    for k,(q,tx) in enumerate(zip(Q,('KARATE','LIQUOR','DMV'))):
        a=ficha(q,tx,(.80,.82,.80));plane(pic('ficha%d'%k,a),.86,.86*a.shape[0]/a.shape[1],'ficha',(P[k][0],4.395,P[k][2]+.03),(0,(-.05,.03,.06)[k],0));letras(tx,M['negro'],.15,(P[k][0],4.378,P[k][2]-.52),.002)
    sp=fauna.draw_sploot(dict(t=1.4,bot=1,zzz=0),520);s_=crop(sp,.12,.60,.92,.97);W['spl']=s_=crop(sp,.23,.62,.81,.95)
    import cv2
    def cami(col,img,sz=(620,680)):
        import cairocffi as C
        wd,h=sz;d=chars.D(wd,h,wd/2,h*.98,h*.96);d.poly([(-.20,.97),(-.45,.80),(-.36,.62),(-.255,.70),(-.27,.02),(.27,.02),(.255,.70),(.36,.62),(.45,.80),(.20,.97),(.09,.90),(-.09,.90)],False);d.fs(chars.grad(-.3,0,.3,0,(0,chars.mixc(chars.hx(col),(1,1,1),.16)),(1,chars.mixc(chars.hx(col),(0,0,0),.18))),.022);[d.line([(x,.10),(x*1.05,.45)],.006,chars.mixc(chars.hx(col),(0,0,0),.3)) for x in(-.2,.19)];a=fauna.fin(d,wd,h);k=img.shape[0]/img.shape[1];iw=int(wd*.56);ih=int(iw*k);im=cv2.resize(img,(iw,ih),interpolation=cv2.INTER_AREA);x0=(wd-iw)//2;y0=int(h*.30);al=im[...,3:]/255.;a[y0:y0+ih,x0:x0+iw,:3]=(im[...,:3]*al+a[y0:y0+ih,x0:x0+iw,:3]*(1-al)).astype(np.uint8);return a
    W['tee']=[]
    for k,c in enumerate(('#c23a55','#2d5a8a','#4a7a52','#e0a030','#6a4a8a')):
        m=pic('cami%d'%k,cami(c,s_),rough=.9);W['tee'].append(m)
    for k in range(7): o=plane(W['tee'][k%5],1.05,1.15,'camiseta',(X+4.35+.48*k,2.88-.02*k,1.36),(0,0,.95-.10*(k%2)),.05)
    W['teeG']=plane(W['tee'][0],1.9,2.08,'camisetaG',(X+5.8,1.2,-50),(0,0,0),.06)
    # movil gigante y foto viral
    b=B();b.pillow((0,0,0),(1.25,.10,2.35),M['negro'],9,8);b.finish('movil');W['movil']=bpy.data.objects['movil'];ph=np.zeros((900,480,4),np.uint8);ph[...]=(250,250,252,255);ph[:90]=(214,60,90,255);ph[170:560]=(196,214,205,255);sm=cv2.resize(s_,(460,int(460*s_.shape[0]/s_.shape[1])));y0=555-sm.shape[0];al=sm[...,3:]/255.;ph[y0:y0+sm.shape[0],10:470,:3]=(sm[...,:3]*al+ph[y0:y0+sm.shape[0],10:470,:3]*(1-al)).astype(np.uint8);cv2.circle(ph,(50,130),26,(120,120,130,255),-1,cv2.LINE_AA);cv2.rectangle(ph,(90,115),(290,127),(90,90,100,255),-1);cv2.rectangle(ph,(90,138),(220,146),(170,170,180,255),-1);cv2.rectangle(ph,(20,660),(420,672),(120,120,130,255),-1);cv2.rectangle(ph,(20,690),(330,702),(170,170,180,255),-1)
    for cx in(48,): cv2.circle(ph,(cx-11,600),15,(226,48,72,255),-1,cv2.LINE_AA);cv2.circle(ph,(cx+11,600),15,(226,48,72,255),-1,cv2.LINE_AA);cv2.fillPoly(ph,[np.array([[cx-26,606],[cx+26,606],[cx,634]])],(226,48,72,255),cv2.LINE_AA)
    o=plane(pic('pantm',ph,emit=.95),1.10,2.12,'pantalla',(0,-.055,0));o.parent=W['movil'];W['movil'].location=(0,-60,0)
    W['likes']=letras('0',M['rojoe'],.17,(0,0,0),.004);W['likes'].parent=W['movil'];W['likes'].location=(.08,-.07,-.37)
    a=dr(dict(gorra=1,camiseta='#4a7a52',eye='happy',mouth='laugh',aL=(-.2,.4),aR=(.2,.4)),520);a=crop(a,.18,.26,.82,.80);plane(pic('marco',a,(176,208,224)),1.36,1.36*a.shape[0]/a.shape[1],'marco',(X+14.3,4.43,1.78))
    # barrotes que caen
    b=B();[b.cyl((-1.5+.25*i,0,0),(-1.5+.25*i,0,3.0),.035,M['chapa'],seg=12) for i in range(13)];[b.box((0,0,z),(3.2,.09,.10),M['chapa'],bev=.02) for z in(.08,1.5,2.95)];W['barr']=b.finish('barrotes');W['barr'].location=(0,-60,0)
    W['cifra']=letras('$0',M['oroe'],.62,(0,-60,0),.06)
    b=B();b.box((0,0,0),(.30,.13,.004),M['billete'],bev=0);b.box((0,0,.0025),(.27,.10,.001),M['billete2'],bev=0);b.pillow((0,0,.003),(.075,.075,.003),M['billete'],2,4);k0=b.finish('billete');k0.location=(0,-60,0);W['bill']=[inst(k0,(0,-60,0)) for _ in range(110)]
def dojo(M,W):
    X,Y=OR['dojo'];b,_=sala(M,X-5,X+5,-3,5.4,3.6,M['tatami'],M['p_dojo'],M['madeo'])
    for i in range(5): b.box((X-4+2*i,5.30,1.8),(.16,.08,3.6),M['madeo'],bev=.01)
    for z in(1.2,2.75): b.box((X,5.30,z),(10,.07,.12),M['madeo'],bev=.01)
    for i in range(4): b.box((X-3+2*i,5.33,1.97),(1.8,.03,1.42),M['papel'],bev=0);[b.box((X-3+2*i+q,5.30,1.97),(.03,.03,1.42),M['madeo'],bev=0) for q in(-.45,0,.45)];b.box((X-3+2*i,5.30,1.97),(1.8,.03,.03),M['madeo'],bev=0)
    b.cyl((X-3.6,3.9,2.75),(X-3.6,3.9,3.6),.015,M['chapa']);b.lathe([(0,0),(.20,0),(.23,.05),(.23,1.4),(.20,1.45),(0,1.45)],M['rojo'],Matrix.Translation((X-3.6,3.9,1.3)),24);[b.lathe([(.232,0),(.232,.06)],M['blanco'],Matrix.Translation((X-3.6,3.9,z)),24) for z in(1.6,2.3)]
    b.box((X+3.6,5.2,1.9),(1.2,.06,2.4),M['crema'],bev=.01);b.lathe([(0,.0),(.40,0),(.40,.02),(0,.02)],M['rojo'],Matrix.Translation((X+3.6,5.16,2.35))@rot(pi/2),30);[b.box((X+3.6+random.uniform(-.1,.1),5.15,1.75-.22*k),(.5-.07*k,.02,.07),M['negro'],(0,random.uniform(-.3,.3),0),bev=.01) for k in range(4)]
    for k,c in enumerate(('blanco','ama','verdeo','azulp','rojo','negro')): b.box((X-1.9+.55*k,5.22,3.1),(.42,.05,.09),M[c],bev=.01)
    b.finish('dojo');techo_reg(M,X-5,X+5,-3,5.4,3.6,None,((3,6),(7,6)))
    W['tabla']=[]
    for s in(-1,1): q=B();q.box((s*.17,0,0),(.34,.05,.62),M['tablac'],bev=.006);W['tabla'].append(q.finish('tabla'))
def dmv(M,W):
    X,Y=OR['dmv'];b,_=sala(M,X-6,X+6,-3,6.0,3.2,M['s_dmv'],M['p_dmv'],M['gris'])
    b.box((X,5.0,.55),(12,.7,1.1),M['gris'],bev=.02);b.box((X,4.95,1.13),(12,.9,.07),M['madeo'],bev=.02)
    for i in range(4):
        x=X-4.5+3*i;b.box((x+1.5,5.0,1.75),(.07,.8,1.25),M['gris'],bev=.01);b.box((x,4.62,2.72),(1.5,.08,.46),M['negro'],bev=.02);b.box((x-.55,5.15,1.36),(.5,.05,.38),M['negro'],bev=.02);b.box((x-.55,5.15,1.2),(.08,.08,.1),M['negro'],bev=0)
    b.box((X,5.90,2.62),(5.6,.06,.62),M['azul'],bev=.02)
    for x in(-3.6,-1.2,1.2,3.6): b.cyl((X+x,2.6,0),(X+x,2.6,.95),.03,M['cromo']);b.lathe([(0,0),(.17,0),(.15,.03),(.03,.05)],M['cromo'],Matrix.Translation((X+x,2.6,0)),20)
    for x in(-3.6,-1.2,1.2): b.tube([(X+x,2.6,.9),(X+x+1.2,2.6,.80),(X+x+2.4,2.6,.9)],.03,M['rojo'],8)
    # maquina de snacks
    b.box((X+4.7,3.4,1.0),(1.25,.9,2.0),M['rojo'],bev=.04);b.box((X+4.55,2.94,1.15),(.80,.03,1.45),M['vitr'],bev=0);b.box((X+5.13,2.94,1.25),(.22,.04,.5),M['negro'],bev=.01);b.box((X+4.55,2.93,.30),(.8,.04,.2),M['negro'],bev=.01)
    for i in range(5):
        for j in range(4): b.pillow((X+4.25+.2*j,2.915,.62+.27*i),(.13,.05,.19),M[('ama','naranja','azulc','rojoe2','verdeo')[(i+j)%5]],4,4)
    b.box((X-5.2,3.2,.9),(.6,.6,1.8),M['blanco'],bev=.03)
    b.finish('dmv');techo_reg(M,X-6,X+6,-3,6,3.2,None,((3,6),(9,6),(6,3)))
    letras('DEPARTMENT OF MOTOR VEHICLES',M['blanco'],.235,(X,5.86,2.62),.004);W['turno']=letras('NOW SERVING 0004',M['rojoe'],.135,(X-1.5,4.57,2.72),.003)
    for i in(0,2,3): letras('CLOSED',M['rojoe'],.15,(X-4.5+3*i,4.57,2.72),.003)
def mets():
    M=world2.materials();m=mat
    M['made']=m('made','#b98550','#8a5c32',rough=.55,pat='wood',bump=.3,edge=.2,coat=.2);M['madeo']=m('madeo','#5e3a26','#3f2517',rough=.5,pat='wood',bump=.3,coat=.2);M['crema']=m('crema','#f3e8cc','#dccba4',rough=.7,bump=.1,cav=.4);M['blanco']=m('blanco','#f4f2ec','#dedad0',rough=.5,bump=.08,cav=.5);M['negro']=m('negro','#1d1c22','#101014',rough=.45,bump=.1);M['gris']=m('gris','#aab0b6','#8b9198',rough=.6,bump=.1)
    M['rojo']=m('rojo','#c9382f','#97241f',rough=.45,bump=.1,coat=.2);M['azul']=m('azul','#3a6f9e','#274e73',rough=.5,bump=.1);M['azulp']=m('azulp','#5b93b8','#41708f',rough=.55,bump=.12,wear=.15);M['azulc']=m('azulc','#7fc4e6','#58a4cc',rough=.3,bump=.05);M['ama']=m('ama','#f2c230','#cf9c18',rough=.5,bump=.08,cav=.4);M['naranja']=m('naranja','#ee8427','#c4641a',rough=.5,bump=.1);M['verdeo']=m('verdeo','#2f6b4a','#1f4c34',rough=.5,bump=.1);M['laton']=m('laton','#d6a540','#9c6f1e',rough=.28,metal=.9,scale=6)
    M['cromo']=m('cromo','#c9ced4','#9aa1a8',rough=.22,metal=.9,bump=.05);M['chapa']=m('chapa','#8d949b','#676e75',rough=.45,metal=.6,wear=.3,bump=.15);M['carton']=m('carton','#c39a66','#a07a48',rough=.9,bump=.15,cav=.7);M['porce']=m('porce','#f8f8f5','#e4e6e6',rough=.12,coat=.7,bump=0,cav=.6,edge=0);M['espejo']=m('espejo','#dfe9ee','#dfe9ee',rough=.03,metal=1,bump=0,cav=0);M['cristal']=m('cristal','#d8e6ea','#c0d4da',rough=.08,coat=.6,bump=0,cav=0)
    M['placa']=m('placa','#e6e3da','#cfcabd',rough=.95,bump=.6,scale=22,cav=.5);M['corcho']=m('corcho','#c79a62','#9c7040',rough=.95,bump=.6,scale=30,cav=0);M['cama']=m('cama','#5f8fbf','#44709c',rough=.95,pat='cloth',bump=.5);M['cortina']=m('cortina','#f0c65a','#cfa03a',rough=.9,pat='cloth',bump=.5);M['tablac']=m('tablac','#e2bd84','#c39a5e',rough=.7,pat='wood',bump=.4)
    M['charco']=m('charco','#8a4a18','#6a3410',rough=.03,coat=1,bump=.03,cav=0);M['asfalto']=m('asfalto','#4b4c52','#37383e',rough=.85,bump=.5,scale=1.2,cav=0);M['acera']=m('acera','#a9a59c','#8a867d',rough=.9,bump=.4);M['cesped']=m('cesped','#4a6a2c','#33491e',rough=.95,bump=.6,cav=0);M['ladri']=m('ladri','#a8573e','#8a4230',rough=.85,pat='stone',ps=1.5,bump=.6);M['luna']=m('luna','#1f2a34','#141c24',rough=.06,coat=.9,bump=0,cav=0)
    for c,h in(('azulp','#2f6fa8'),('blanco','#e8e4da')): M['pcoche_'+c]=m('pcoche_'+c,h,tuple2(h),rough=.25,coat=.8,bump=.02,cav=.6)
    M['p_tienda']=m('p_tienda','#cdb48a','#b89c70',rough=.85,bump=.12,cav=0);M['p_ref']=m('p_ref','#f2e6c8','#e6d6b0',rough=.9,bump=.1,cav=0);M['ref2']=m('ref2','#8fbfae','#74a896',rough=.7,bump=.08,cav=0);M['p_dojo']=m('p_dojo','#efe2c6','#dccba6',rough=.9,bump=.12,cav=0);M['p_dmv']=m('p_dmv','#c9ccb8','#b4b8a0',rough=.9,bump=.1,cav=0);M['billete']=m('billete','#8fc08a','#6da068',rough=.8,bump=0,cav=0);M['billete2']=m('billete2','#cfe6c0','#b6d2a4',rough=.8,bump=0,cav=0)
    M['s_tienda']=tiles('s_tienda','#d9cdb4','#8a5a48',.6,'#6d6458');M['s_bano']=tiles('s_bano','#dfe7ea','#9cc0cc',.22,'#8a9498',ms=.008);M['t_bano']=tiles('t_bano','#eef4f4','#e2ecee',.20,'#9fb0b4',rough=.12,ms=.006,coat=.6);M['s_ref']=tiles('s_ref','#d8c8a4','#c9b68e',.7,'#9c8c6a');M['s_dmv']=tiles('s_dmv','#b9bcb4','#a4a89e',.6,'#80847a');M['tatami']=tiles('tatami','#c9c07a','#b8ae66',1.5,'#5a3a2a',rough=.8,ms=.03,coat=0)
    G=glow;M['corni']=G('corni','#9a6a58',.55);M['fluor']=G('fluor','#f6fbff',1.0);M['neon']=G('neon','#ff4a78',2.2);M['neonv']=G('neonv','#5aff8a',2.0);M['lamp']=G('lampf','#ffdca0',2.6);M['lamp2']=G('lamp2','#fff0c8',1.0);M['letv']=G('letv','#d8ffe4',1.4);M['pant']=G('pant','#8fd0f0',.7);M['ventana']=G('ventana','#cfeaff',1.05);M['papel']=G('papel','#fff3d6',.85);M['vitr']=G('vitr','#fdfbe8',.55);M['rojoe']=G('rojoe','#ff3b30',1.5);M['rojoe2']=m('rojoe2','#d8372c','#a8241f',rough=.4,bump=0);M['oroe']=G('oroe','#ffc93a',1.25)
    for k,(a,e) in enumerate((('#ffd98a',.75),('#ffb866',.85),('#d6ecff',.6))): M['esc%d'%k]=G('esc%d'%k,a,e)
    for k,a in enumerate(('#ff8a3a','#ff4a5a','#6ac8ff')): M['nK%d'%k]=G('nK%d'%k,a,1.9)
    return M
def build():
    random.seed(3);W={};M=mets();W['M']=M;D_=bpy.data.objects;W['sets']={};botellas(M)
    for n,f in(('tienda',tienda),('refugio',refugio),('dojo',dojo),('dmv',dmv),('calle',calle)):
        a=set(D_);f(M,W);W['sets'][n]=[o for o in D_ if o not in a]
    return W
