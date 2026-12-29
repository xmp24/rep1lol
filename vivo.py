"""países vivos en 3D: cabeza con bandera, ojos, cejas y boca de verdad (geometría)"""
import json
from base import *
TL=json.load(open('tl.json')); LN=TL['L']; ENV=TL['ENV']
def env(q,t,a=.034): 
    e=ENV.get(q)
    if not e: return 0
    f=lambda x:(lambda i,u:e[i]*(1-u)+e[min(i+1,len(e)-1)]*u)(int(x),x-int(x)); n=len(e)-2; return max(0,.6*f(cl(t*30,0,n))+.4*f(cl((t-a)*30,0,n)))
NEG=lambda:mat('#141019',.35,co=.4)
def sup(x,z,o=0): y=max(.05,1-x*x-z*z)**.5; k=1+o; return (x*k,-y*k,z*k)
NU,NV=37,7
class Boca:
    def __init__(s,p):
        f=[(j*NU+i,j*NU+i+1,(j+1)*NU+i+1,(j+1)*NU+i) for j in range(NV-1) for i in range(NU-1)]; v=[(i*.01,0,j*.01) for j in range(NV) for i in range(NU)]
        s.bo=malla(v,f,NEG(),p,True); s.in_=malla(v,f,mat('#7a1524',.55),p,True); s.le=malla(v,f,mat('#f2707c',.45,co=.4),p,True); s.di=malla(v,f,mat('#fffdf6',.3,co=.5),p,True)
        for o in(s.bo,s.in_,s.le,s.di): o['din']=1
    def pon(s,op,sm,w=.33,zc=-.24,lado=0):
        c=lambda u:zc+sm*.13*(u*u-.35)+lado*u*.05
        T=lambda u:c(u)+op*.07*(1-u*u); B=lambda u:c(u)-op*.36*max(0,1-u*u)**.62
        def g(o,off,ft,fb,ww,gr=0):
            co=[]
            for j in range(NV):
                for i in range(NU): u=-1+2*i/(NU-1); a,b=ft(u)+gr,fb(u)-gr; z=a+(b-a)*j/(NV-1); co+=sup(u*(ww+gr),z,off)
            o.data.vertices.foreach_set('co',co); o.data.update()
        e=lambda u:max(0,1-u**4)**.5
        g(s.bo,.006,lambda u:T(u)+.026*e(u),lambda u:B(u)-.026*e(u),w+.022); ab=op>.05
        for o in(s.in_,s.le,s.di): o.hide_render=not ab
        if ab:
            g(s.in_,.012,T,B,w*.97); g(s.di,.017,T,lambda u:max(B(u),T(u)-.075*min(1,op*3)*max(0,1-u*u)**.4),w*.86)
            g(s.le,.016,lambda u:max(B(u),min(T(u),B(0)+.13*op+.05*op*(1-(u/.8)**2) if abs(u)<.8 else B(u))),B,w*.70)
class Pais:
    def __init__(s,c,r,gorro=None,m=None,esc=1.):
        s.c,s.r=c,r; s.g=vac(0,0,-60); s.h=vac(0,0,0,s.g); s.cu=esf(0,0,0,1,m or bandera(f'fl/{c}.png'),s.h,n=96); s.cara=vac(0,0,0,s.h); s.ojo=[]; ne=NEG(); bl=mat('#ffffff',.25,co=.6)
        for k in(-1,1):
            o=vac(0,0,0,s.cara); a=k*.30; el=.24; d=Vector((math.sin(a)*math.cos(el),-math.cos(a)*math.cos(el),math.sin(el))); o.location=d*.955; o.rotation_euler=(-el*.6,0,a*.8)
            e=vac(0,0,0,o); esf(0,.012,0,1,ne,e,(.248,.085,.318),72); esf(0,0,0,1,bl,e,(.222,.10,.290),72); p=esf(0,-.1,0,1,ne,e,(.118,.03,.150),56); q=esf(0,-.1,0,1,mat('#ffffff',.2,em=1.5),e,(.040,.014,.046),14)
            b=vac(0,0,0,o); esf(0,0,0,1,ne,b,(.215,.055,.052),36); s.ojo.append((e,p,q,b,k))
        s.b=Boca(s.cara)
        if gorro: s.gorro=gorro(s.h)
    def pon(s,P,t,z0=0,salta=0,incl=0,gira=0,cab=0,mira=(0,0),op=None,sm=.5,cej=(0,0),ojo=1.,w=.33,fase=0,lado=0,apl=0,tl=0):
        """P=(x,y) apoyado en z0; gira=hacia dónde mira la cabeza; cej=(altura,ángulo)"""
        k=1+.018*math.sin(t*3.1+fase)-apl; h=salta; q=k*(1+.12*min(1,h/.35)) if h>0 else k; a=1/max(.4,q)**.5
        s.g.location=(P[0],P[1],z0+s.r*q+h); s.g.scale=(s.r*a,s.r*a,s.r*q); s.g.rotation_euler=(0,incl,0); s.h.rotation_euler=(cab,tl,gira)
        o=env(s.c,t)*1.15 if op is None else op; par=(t*.9+fase*1.7)%3.7; ci=1-.93*max(0,1-abs(par-.09)/.09); mx,mz=[cl(v,-1,1) for v in mira]
        for e,p,q_,b,k_ in s.ojo:
            oz=max(.07,ojo*ci); e.scale=(1+.06*(ojo-1),1,oz); x,z=mx*.090,mz*.115; y=-.10*math.sqrt(max(.1,1-(x/.222)**2-(z/.29)**2)); p.location=(x,y,z); q_.location=(x-.035,y-.026,z+.055); b.location=(0,-.075,.355+cej[0]*.13+.05*(ojo-1)-.10*(1-min(1,ojo))+.02*o); b.rotation_euler=(0,-k_*cej[1],0)
        s.b.pon(cl(o),sm,w*(1-.16*cl(o)),lado=lado)
    def fuera(s): s.g.location=(0,0,-60)
# gorros (radio 1)
def gorra(col='#24407a'):
    def f(p):
        q=vac(0,.12,.10,p); q.rotation_euler=(-.16,0,0); m=mat(col,.6,co=.2); torno([(.80,.62),(.84,.78),(.90,.98),(.70,1.10),(.02,1.13)],m,q,n=48); torno([(.825,.62),(.845,.76)],mat('#e0b050',.3,me=.9),q,n=48); v=esf(0,-.72,.66,1,mat('#141019',.25,co=.6),q,(.46,.26,.045),32); v.rotation_euler=(.10,0,0); esf(0,-.90,.90,.09,mat('#e0b050',.25,me=1),q); return q
    return f
def chistera(p): q=vac(-.18,0,.02,p); m=mat('#17171f',.4,co=.3); torno([(.92,.76),(.95,.80),(.92,.84),(.62,.84),(.58,1.0),(.64,1.62),(.60,1.66),(.02,1.66)],m,q,n=56); torno([(.60,.85),(.595,1.04)],mat('#b0263a',.5),q,n=56); q.rotation_euler=(0,-.16,0); return q
def boina(p): q=vac(.16,.02,.0,p); torno([(.66,.76),(.90,.84),(.98,.97),(.72,1.12),(.10,1.17),(.06,1.27),(.01,1.28)],mat('#1d2440',.9,bump=.4,esc=30),q,n=56); q.rotation_euler=(0,.20,0); return q
def gafas(p):
    q=vac(0,0,0,p); m=mat('#20202a',.3,me=.4)
    for k in(-1,1): C0=Vector((k*.30,-1.06,.245)); tubo([(C0.x+.30*math.cos(a),C0.y+.05*abs(math.cos(a))+(.10 if k*math.cos(a)>.5 else 0),C0.z+.345*math.sin(a)) for a in [i*2*math.pi/24 for i in range(26)]],.022,m,q)
    return q
def rampa(t,P):
    """interpola [(t,(...))] suave"""
    if t<=P[0][0]: return P[0][1]
    for (a,x),(b,y) in zip(P,P[1:]):
        if a<=t<b: u=ss((t-a)/(b-a)); return tuple(m+(n-m)*u for m,n in zip(x,y)) if isinstance(x,tuple) else x+(y-x)*u
    return P[-1][1]
def camara(p,o,l,t,sac=0,dof=None):
    w=lambda k:.010*math.sin(t*1.25+k)+.006*math.sin(t*2.9+k*2); p=Vector(p)+Vector((w(0),0,w(2)+sac)); o=Vector(o)+Vector((0,0,sac*.6)); CAM.location=p; CAM.rotation_euler=(o-p).to_track_quat('-Z','Y').to_euler(); cd.lens=l; cd.dof.use_dof=dof is not None
    if dof: cd.dof.focus_distance=(Vector(dof)-p).length; cd.dof.aperture_fstop=1.1
def maleta(col,p=None):
    q=vac(0,0,0,p); m=mat(col,.45,co=.3,bump=.1,esc=20); caja(0,0,.36,.62,.26,.60,m,q,.06); [caja(s*.17,0,.36,.05,.275,.61,mat('#5a3a22',.6),q,.01) for s in(-1,1)]; tubo([(-.13,0,.66),(-.12,0,.78),(.12,0,.78),(.13,0,.66)],.022,mat('#2a2a33',.4),q); [esf(s*.22,0,.04,.045,mat('#1a1a20',.5),q,n=12) for s in(-1,1)]; return q
def rapido():
    if os.environ.get('RAP'): S.cycles.max_bounces=2; S.cycles.diffuse_bounces=1; S.cycles.glossy_bounces=1; S.cycles.light_sampling_threshold=.05; S.cycles.adaptive_threshold=.12; S.cycles.adaptive_min_samples=3
def corre(pinta):
    """WxHxSP out f t…  |  WxHxSP out r f0 f1"""
    import time; W,H,sp=map(int,sys.argv[1].split('x')); prep(W,H,sp); rapido(); out=sys.argv[2]; os.makedirs(out,exist_ok=True); fr=[float(a) for a in sys.argv[4:]] if sys.argv[3]=='f' else [i/30 for i in range(int(sys.argv[4]),int(sys.argv[5]))]
    for t in fr: z=time.time(); pinta(t); C.view_layer.update(); S.render.filepath=os.path.abspath(f'{out}/{round(t*30):05d}.jpg'); bpy.ops.render.render(write_still=True); print('CUADRO',round(t,2),round(time.time()-z,1),flush=True)
