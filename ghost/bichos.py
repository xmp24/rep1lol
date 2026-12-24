"""Conejos y caballos 3D con pelo, por poses."""
import math,random,bpy,numpy as np
import kit
from kit import B,V,rot,Matrix,ss
import mats
from mats import N,hexc,INK
from mats2 import mat
pi=math.pi
def furmat(name,alt=False):
    """color por objeto (o.color) + barriga clara + manchas segun el conejo"""
    m=bpy.data.materials.new(name);n=N(m);oi=n('ShaderNodeObjectInfo');co=n('ShaderNodeTexCoord').outputs['Object'];sp=n('ShaderNodeSeparateXYZ',{0:co});rd=oi.outputs['Random'];rp=n('ShaderNodeNewGeometry').outputs['Random Per Island']
    off=n('ShaderNodeCombineXYZ',{0:n.ma('MULTIPLY',rd,37.),1:n.ma('MULTIPLY',rd,11.),2:n.ma('MULTIPLY',rd,23.)}).outputs[0];q=n('ShaderNodeVectorMath',{0:co,1:off}).outputs[0]
    p=n('ShaderNodeTexNoise',{'Vector':q,'Scale':5.,'Detail':1}).outputs[0];patch=n.ma('MULTIPLY',n.ramp(p,(.54,0),(.57,1)),n.ma('GREATER_THAN',n.ma('FRACT',n.ma('MULTIPLY',rd,7.3)),.55))
    c=n.mix(patch,oi.outputs['Color'],(.86,.82,.76,1));belly=n('ShaderNodeMapRange',{0:sp.outputs[2],1:.16,2:.04}).outputs[0];c=n.mix(n.ma('MULTIPLY',belly,.75),c,(.88,.84,.78,1))
    f=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeMapping',{'Vector':co,'Scale':(.35,1.6,1.6)}).outputs[0],'Scale':70.,'Detail':2}).outputs[0];c=n('ShaderNodeHueSaturation',{'Color':c,'Value':n.ma('ADD',n.ma('MULTIPLY',f,.55),n.ma('ADD',.52,n.ma('MULTIPLY',rp,.42)))}).outputs[0]
    P=n('ShaderNodeNewGeometry').outputs['Pointiness'];c=n.mix(n.ma('MULTIPLY',n.ramp(P,(.42,1),(.49,0)),.45),c,(.10,.06,.06,1));bp=n('ShaderNodeBump',{'Height':f,'Strength':.6,'Distance':.012}).outputs[0]
    b=n('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':.9,'Normal':bp});b.inputs['Sheen Weight'].default_value=.35;n('ShaderNodeOutputMaterial',{'Surface':b.outputs[0]});return m
_M={}
def M_():
    if not _M:
        _M.update(fur=furmat('pelo'),ink=mat('ojo','#120c10','#0a0608',rough=.08,cav=0,bump=0,coat=1),wh=mats.glow('brillo','#ffffff',1.1),pink=mat('rosa','#e59a94','#c96f6c',rough=.8,cav=.3,bump=.2),brow=mat('ceja','#1a1012','#1a1012',rough=.9,cav=0,bump=0),tooth=mat('diente','#fbf6e6','#e6dcc0',rough=.4,cav=.3,bump=0),
          hfur=furmat('pelo_c'),hoof=mat('casco','#2a2224','#191416',rough=.5),mane=mat('crin','#2a1c18','#120c0a',rough=.8,cav=0,bump=.5),lea=mat('cuero','#3a2018','#241210',rough=.45,bump=.4,wear=.3,wearc='#8a6040'),gold=mat('oro','#d6a540','#9c6f1e',rough=.28,metal=.95,scale=6))
    return _M
def furry(b,base,n,L,seed,m):
    """mechones sobre las caras ya creadas"""
    if kit.STAGE<2: return
    r=np.random.RandomState(seed);v=np.array(b.v);T=[]
    for f,k in zip(b.f,b.m):
        if b.mats[k] is m:
            for i in range(1,len(f)-1): T.append((f[0],f[i],f[i+1]))
    T=np.array(T);a,q,c=v[T[:,0]],v[T[:,1]],v[T[:,2]];nn=np.cross(q-a,c-a);ar=np.linalg.norm(nn,axis=1);nn/=ar[:,None]+1e-9;i=r.choice(len(T),n,p=ar/ar.sum());u,w=r.rand(n),r.rand(n);s=u+w>1;u[s]=1-u[s];w[s]=1-w[s]
    p=a[i]+(q[i]-a[i])*u[:,None]+(c[i]-a[i])*w[:,None];no=nn[i];d=no*.55+np.array([-.85,0,-.15])+r.normal(size=(n,3))*.22;d/=np.linalg.norm(d,axis=1)[:,None];sd=np.cross(no,d);sd/=np.linalg.norm(sd,axis=1)[:,None]+1e-9;l=(L*r.uniform(.6,1.3,n))[:,None];w_=l*.13
    vs=np.stack([p-sd*w_-no*.004,p+sd*w_-no*.004,p+d*l],1).reshape(-1,3);T_=b.M;b.M=Matrix.Identity(4);b.add(vs.tolist(),np.arange(n*3).reshape(-1,3).tolist(),m,False);b.M=T_
def leg(b,pts,rs,m,seg=10):
    b.tube(pts,1,m,seg,rf=lambda t:float(np.interp(t,np.linspace(0,1,len(rs)),rs)))
def smooth(pts,k=4):
    P=[np.array(p,float) for p in pts];o=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]
        for j in range(k): t=j/k;o.append(tuple(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3)))
    return o+[tuple(P[-1])]
def rabbit(pose='sit',ph=0,brow=False,fat=1,name='conejo',nf=4200,mouth=None,hero=False):
    """mira a +x; alto ~.5 (sin orejas .34). ph 0..1 ciclo del salto"""
    m=M_();F=m['fur'];b=B();a=2*pi*ph;T0=b.M;e=10 if hero else 7
    if pose=='run':
        st=math.cos(a);bend=.5-.5*st   # estirado / recogido
        pit=.22*math.sin(a);Lb=.40+.10*st;T=Matrix.Translation((0,0,.17+.03*bend))@rot(0,-pit,0);b.M=T
        b.pillow((-.03,0,0),(Lb,.23*fat,.21*fat),F,2.3,e,lambda p:V((p.x,p.y*(1-.25*ss(0,.2,p.x)),p.z+.05*bend*(1-(p.x/.2)**2))));b.pillow((-.13,0,.0),(.24,.25*fat,.23*fat),F,2.2,e)
        hx,hz=.22+.05*st,.09
        for s in(-1,1):
            fx=.13+.17*st;b.pillow((-.15-.02*st,s*.095,-.02),(.17,.09,.17),F,2.2,5);leg(b,smooth([(-.14,s*.105,-.05),(-.17-.10*st,s*.11,-.12),(-.08-.20*st+.12*bend,s*.11,-.15)]),[.045,.030,.022,.026][:3],F,8)
            leg(b,smooth([(.10,s*.06,-.05),(.12+.06*st,s*.065,-.10),(.10+.17*st-.10*bend,s*.065,-.14+.02*st)]),[.035,.024,.022],F,8)
        ear=1.05-.25*st;eb=-1.
    elif pose=='stand':
        b.pillow((-.02,0,.23),(.24*fat,.24*fat,.40),F,2.3,e,lambda p:V((p.x*(1-.25*ss(-.05,.2,p.z)),p.y*(1-.30*ss(-.05,.2,p.z)),p.z)));hx,hz=.05,.47
        for s in(-1,1):
            b.pillow((.0,s*.10,.10),(.20,.10,.19),F,2.2,5);b.pillow((.08,s*.10,.025),(.22,.075,.05),F,2.5,5);leg(b,smooth([(.05,s*.08,.33),(.13,s*.075,.28),(.15,s*.05,.24)]),[.034,.026,.024],F,8)
        ear=.12;eb=0
    else:
        b.pillow((-.05,0,.155),(.36,.25*fat,.28*fat),F,2.2,e,lambda p:V((p.x,p.y*(1-.22*ss(0,.16,p.x)),p.z+.02*math.cos(p.x*8))));hx,hz=.14,.27
        for s in(-1,1): b.pillow((-.08,s*.105*fat,.10),(.21,.09,.19),F,2.2,5);b.pillow((.0,s*.11*fat,.022),(.20,.07,.045),F,2.5,4);leg(b,[(.10,s*.05,.14),(.13,s*.05,.05),(.155,s*.05,.018)],[.036,.024,.028],F,8)
        ear=.55 if pose=='sit' else .05;eb=-.4 if pose=='sit' else 0
    b.pillow((-.25 if pose!='stand' else -.13,0,.20 if pose!='run' else .06),(.11,.11,.11),F,2,4);furry(b,None,nf,.031,int(ph*50)+3,F)
    # cabeza
    H=b.M@Matrix.Translation((hx,0,hz));b.M=H;k=len(b.v);q=B();q.M=H
    q.pillow((.02,0,.02),(.21,.18,.175),F,2.15,e,lambda p:V((p.x,p.y*(1-.30*ss(.0,.11,p.x)),p.z-.02*ss(.02,.11,p.x))));q.pillow((.095,0,-.012),(.085,.115,.075),F,2.2,5)
    for s in(-1,1):
        P=smooth([(-.03,s*.040,.085),(-.045-.05*ear,s*(.055+.01),.17-.02*ear),(-.05-.17*ear,s*(.060+.02),.285-.11*ear)],5);n=len(P);b_=q
        vs=[];fs=[];nb=8
        for i,p in enumerate(P):
            t=i/(n-1);w=.036*math.sin(pi*min(1,.16+.84*t)**.8)**.7+.004;dirv=V(P[min(i+1,n-1)])-V(P[max(i-1,0)]);dirv.normalize();sd=V((0,1,0));no=dirv.cross(sd).normalized()
            for j in range(nb): an=2*pi*j/nb;vs.append(tuple(V(p)+sd*math.cos(an)*w+no*math.sin(an)*w*.30))
        for i in range(n-1): fs+=[(i*nb+j,i*nb+(j+1)%nb,(i+1)*nb+(j+1)%nb,(i+1)*nb+j) for j in range(nb)]
        fs.append(tuple((n-1)*nb+j for j in range(nb)));b_.add(vs,fs,F,True)
        vs=[];fs=[]
        for i,p in enumerate(P[1:-1]):
            t=(i+1)/(n-1);w=(.036*math.sin(pi*min(1,.16+.84*t)**.8)**.7+.004)*.62;dirv=(V(P[i+2])-V(P[i])).normalized();no=dirv.cross(V((0,1,0))).normalized();c=V(p)+no*(w*.55+.0035)*(1 if no.x>0 else -1);vs+=[tuple(c+V((0,w,0))),tuple(c-V((0,w,0)))]
        fs=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(vs)//2-1)];b_.add(vs,fs,m['pink'],True)
    furry(q,None,nf//3,.022,int(ph*50)+9,F)
    for s in(-1,1):
        q.pillow((.062,s*.074,.045),(.056,.034,.066),m['ink'],2,6,r=(0,0,s*.35));q.pillow((.084,s*.088,.063),(.017,.012,.018),m['wh'],2,3);q.pillow((.078,s*.092,.030),(.008,.007,.009),m['wh'],2,2)
        if brow: q.box((.080,s*.060,.094),(.034,.066,.019),m['brow'],(s*-.55,0,s*.25),bev=.006)
        for z in(-.4,0,.4): q.tube([(.125,s*.030,-.01+z*.012),(.135,s*.09,-.012+z*.05),(.120,s*.15,-.02+z*.09)],.0016,m['wh'],3)
    q.pillow((.136,0,.012),(.026,.034,.020),m['pink'],2,4)
    if mouth or brow or pose=='stand': q.box((.128,0,-.050),(.014,.030,.030),m['tooth'],bev=.004);q.box((.1355,0,-.050),(.002,.0022,.028),m['ink'],bev=0)
    if mouth=='open': q.pillow((.108,0,-.052),(.05,.060,.05),m['ink'],2,4)
    b.M=Matrix.Identity(4);o0=len(b.v);b.v+=q.v;b.f+=[tuple(i+o0 for i in f) for f in q.f];mp=[b.mi(x) for x in q.mats];b.m+=[mp[i] for i in q.m];b.sm+=q.sm;b.M=T0
    o=b.finish(name);return o
def horse(ph=0,gallop=True,name='caballo'):
    """mira a +x, alto 1.6 a la cruz"""
    m=M_();F=m['hfur'];b=B();a=2*pi*ph;bob=.07*math.sin(a) if gallop else 0;pit=.06*math.sin(a+.8) if gallop else 0;T=Matrix.Translation((0,0,1.22+bob))@rot(0,-pit,0);b.M=T
    b.pillow((0,0,0),(1.75,.66,.74),F,2.4,12,lambda p:V((p.x,p.y*(1-.12*math.cos(p.x*3.2)),p.z-.04*math.cos(p.x*3.5))));b.pillow((-.62,0,.05),(.80,.68,.76),F,2.2,8);b.pillow((.62,0,-.02),(.66,.62,.76),F,2.2,8)
    nk=smooth([(.62,0,.12),(.95,0,.42),(1.13,0,.76),(1.16,0,.92)],4);leg(b,nk,[.34,.31,.29,.27,.25,.23,.22,.21,.20,.19,.18,.17,.17],F,14)
    H=b.M@Matrix.Translation((1.20,0,.95))@rot(0,.62+.10*math.sin(a+1)*gallop,0);T2=b.M;b.M=H
    b.pillow((.10,0,0),(.50,.30,.34),F,2.4,8);b.pillow((.38,0,-.03),(.46,.21,.23),F,2.6,8);b.pillow((.56,0,-.03),(.18,.22,.22),F,2.3,6);furry(b,None,2600,.045,4,F)
    for s in(-1,1):
        b.pillow((-.06,s*.085,.23),(.09,.07,.22),F,2,5,r=(s*.15,.0,0));b.pillow((.17,s*.145,.06),(.105,.05,.11),m['ink'],2,6);b.pillow((.205,s*.165,.09),(.026,.016,.028),m['wh'],2,3);b.pillow((.62,s*.075,.005),(.05,.035,.045),m['ink'],2,4)
        b.tube([(.30,s*.115,.10),(.33,s*.12,-.0),(.30,s*.10,-.14)],.014,m['lea'],5);b.tube([(.10,s*.155,.10),(.32,s*.12,.02),(.52,s*.115,-.06)],.013,m['lea'],5);b.cyl((.52,s*.115,-.06),(.52,s*.135,-.06),.03,m['gold'],seg=10)
        b.box((.17,s*.185,.06),(.12,.02,.13),m['lea'],bev=.01)
    b.M=T2
    vs=[];fs=[];r=np.random.RandomState(3)
    for i in range(520): # crin
        t=r.rand();p=np.array([np.interp(t,np.linspace(0,1,len(nk)),[q[j] for q in nk]) for j in range(3)])+np.array([-.16-.02*r.rand(),r.normal()*.03,.10]);L=r.uniform(.16,.34);w=.012;d=np.array([-.6-(.5 if gallop else 0)+.2*r.normal(),r.normal()*.35,-.5+(.5 if gallop else 0)]);d/=np.linalg.norm(d);k=len(vs);vs+=[tuple(p+[0,0,w]),tuple(p-[0,0,w]),tuple(p+d*L)];fs.append((k,k+1,k+2))
    for i in range(420): # cola
        p=np.array([-1.02+r.normal()*.02,r.normal()*.03,.16+r.normal()*.03]);L=r.uniform(.5,.95);y=r.normal()*.10;sw=.12*math.sin(a+1);g=.35 if gallop else -.15;k=len(vs);mid=p+[-L*(.45 if gallop else .22),y*.5+sw*.4,L*.05*g-.05];en=p+[-L*(.95 if gallop else .30),y+sw,-L*(.35 if gallop else .85)];w=.012;vs+=[tuple(p+[0,w,0]),tuple(p-[0,w,0]),tuple(mid-[0,w,0]),tuple(mid+[0,w,0]),tuple(en)];fs+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
    b.add(vs,fs,m['mane'])
    for j,(x,s,o_) in enumerate(((.62,-1,0),(.62,1,.12),(-.68,-1,.52),(-.68,1,.64))):
        an=a+2*pi*o_;sw=math.sin(an) if gallop else 0;lf=max(0,math.cos(an)) if gallop else 0;back=x<0;kx=x+.30*sw+(.0 if not back else -.10+.06*lf);kz=-.52+.16*lf;fx=x+.58*sw-(.34*lf if not back else .20*lf);fz=-1.18-bob+.30*lf+.10*abs(sw)*gallop
        P=[(x,s*.20,-.10),(kx,s*.19,kz),(fx,s*.18,fz+.08)];leg(b,smooth(P,4),[.20,.17,.13,.10,.092,.072,.062,.060,.062],F,10);b.lathe([(0,.10),(.075,.10),(.10,-.0),(0,-.0)],m['hoof'],Matrix.Translation((fx+.02,s*.18,fz)),12)
    # arreos
    b.tube([(.50+.05*math.cos(t),.36*math.sin(t),.02+.42*math.cos(t)) for t in np.linspace(0,2*pi,24)[:-1]],.06,m['lea'],8,True);b.tube([(-.10,.36*math.sin(t),-.01+.40*math.cos(t)) for t in np.linspace(0,2*pi,24)[:-1]],.022,m['lea'],6,True)
    for s in(-1,1): b.tube([(.52,s*.36,.02),(-.2,s*.37,.0),(-1.1,s*.36,-.05)],.02,m['lea'],6);b.cyl((.52,s*.36,.06),(.52,s*.41,.06),.05,m['gold'],seg=12)
    b.lathe([(0,.0),(.03,.02),(.05,.12),(.0,.30)],mats._c.get('red') or m['gold'],Matrix.Translation((1.04,0,1.16)),10);b.M=Matrix.Identity(4);return b.finish(name)
