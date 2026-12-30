"""países vivos en 3D: cabeza con bandera, ojos, cejas y boca de verdad (geometría)"""
import json
from base import *
TL=json.load(open('tl.json')); LN=TL['L']; ENV=TL['ENV']
def env(q,t,a=.034): 
    e=ENV.get(q)
    if not e: return 0
    f=lambda x:(lambda i,u:e[i]*(1-u)+e[min(i+1,len(e)-1)]*u)(int(x),x-int(x)); n=len(e)-2; return max(0,.6*f(cl(t*30,0,n))+.4*f(cl((t-a)*30,0,n)))
BU=bool(os.environ.get('BUCLE')); WR=(2*math.pi*.5) if BU else 3.1; KP=.74 if BU else .9; W1,W2=(2*math.pi*.2,2*math.pi*.5) if BU else (1.25,2.9)
NEG=lambda:mat('#141019',.35,co=.4)
def sup(x,z,o=0): y=max(.05,1-x*x-z*z)**.5; k=1+o; return (x*k,-y*k,z*k)
NU,NV=37,7
class Boca:
    def __init__(s,p):
        f=[(j*NU+i,j*NU+i+1,(j+1)*NU+i+1,(j+1)*NU+i) for j in range(NV-1) for i in range(NU-1)]; v=[(i*.01,0,j*.01) for j in range(NV) for i in range(NU)]
        s.bo=malla(v,f,NEG(),p,True); s.in_=malla(v,f,mat('#7a1524',.55),p,True); s.le=malla(v,f,mat('#f2707c',.45,co=.4),p,True); s.di=malla(v,f,mat('#fffdf6',.3,co=.5),p,True)
        for o in(s.bo,s.in_,s.le,s.di): o['din']=1
    def pon(s,op,sm,w=.33,zc=-.315,lado=0):
        c=lambda u:zc+sm*.13*(u*u-.35)+lado*u*.05
        T=lambda u:c(u)+op*.07*(1-u*u); B=lambda u:c(u)-op*.36*max(0,1-u*u)**.62
        def g(o,off,ft,fb,ww,gr=0):
            co=[]
            for j in range(NV):
                for i in range(NU): u=-1+2*i/(NU-1); a,b=ft(u)+gr,fb(u)-gr; z=a+(b-a)*j/(NV-1); co+=sup(u*(ww+gr),z,off)
            o.data.vertices.foreach_set('co',co); o.data.update()
        e=lambda u:max(0,1-u**4)**.5
        g(s.bo,.006,lambda u:T(u)+.030*e(u),lambda u:B(u)-.030*e(u),w+.026); ab=op>.05
        for o in(s.in_,s.le,s.di): o.hide_render=not ab
        if ab:
            g(s.in_,.012,T,B,w*.97); g(s.di,.017,T,lambda u:max(B(u),T(u)-.075*min(1,op*3)*max(0,1-u*u)**.4),w*.86)
            g(s.le,.016,lambda u:max(B(u),min(T(u),B(0)+.13*op+.05*op*(1-(u/.8)**2) if abs(u)<.8 else B(u))),B,w*.70)
# ---- ojos y cejas pegados a la bola
_np=__import__('numpy'); NA,NR_=40,5
_AN=_np.arange(NA)*2*math.pi/NA; _RR=_np.concatenate([[0.],_np.repeat((_np.arange(NR_)+1)/NR_,NA)]); _CU=_np.concatenate([[0.],_np.tile(_np.cos(_AN),NR_)]); _CV=_np.concatenate([[0.],_np.tile(_np.sin(_AN),NR_)]); _DU,_DV=_RR*_CU,_RR*_CV
_FD=[(0,1+i,1+(i+1)%NA) for i in range(NA)]+[(1+r*NA+i,1+(r+1)*NA+i,1+(r+1)*NA+(i+1)%NA,1+r*NA+(i+1)%NA) for r in range(NR_-1) for i in range(NA)]
AZ,EL,EW,EH,BOR=.262,.175,.222,.292,.032
def base_ojo(k,az=AZ,el=EL):
    a=k*az; d=_np.array((math.sin(a)*math.cos(el),-math.cos(a)*math.cos(el),math.sin(el))); r=_np.array((math.cos(a),math.sin(a),0.)); return d,r,_np.cross(d,r)*-1. if _np.cross(d,r)[2]<0 else _np.cross(d,r)
def pega(B,u,v,o):
    """puntos (u,v) del plano del ojo llevados a la superficie de la bola, a altura o"""
    d,r,up=B; p=d[None]+u[:,None]*r[None]+v[:,None]*up[None]; p/=_np.linalg.norm(p,axis=1,keepdims=True); return p*(1+(o if _np.isscalar(o) else o[:,None]))
class Disco:
    def __init__(s,p,m): s.o=malla([(float(u),0.,float(v)) for u,v in zip(_DU,_DV)],_FD,m,p,True); s.o['din']=1
    def pon(s,B,cx,cz,a,b,o,vt=9.,vb=-9.,dome=0.,sv=1.,mg=0.):
        u=cx+_DU*a; v=_np.clip(cz+_DV*b,vb,vt); v=v*sv+_DV*mg*(1-sv); s.o.data.vertices.foreach_set('co',pega(B,u,v,o+dome*(1-_RR**2)).astype('f4').ravel()); s.o.data.update()
class Ceja:
    N=17
    def __init__(s,p,m): n=s.N; s.o=malla([(i*.01,0,j*.01) for j in range(4) for i in range(n)],[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(3) for i in range(n-1)],m,p,True); s.o['din']=1; s.u=_np.linspace(-1,1,n)
    def pon(s,B,v0,an,la=.205,gr=.060):
        u=s.u; ce=v0+math.tan(an)*u*la+.030*(1-u*u); h=gr*_np.sqrt(_np.maximum(0,1-_np.abs(u)**3.2)); P=[pega(B,u*la,ce+h*q,o) for q,o in((-1,.006),(-.5,.034),(.5,.034),(1,.006))]; s.o.data.vertices.foreach_set('co',_np.concatenate(P).astype('f4').ravel()); s.o.data.update()
class Ojo:
    def __init__(s,p,k,ceja=True,cc='#0c0a10'):
        s.k=k; s.B=base_ojo(k); ne=NEG(); bl=mat('#ffffff',.22,co=.5); s.n,s.w,s.p=Disco(p,ne),Disco(p,bl),Disco(p,ne); s.q,s.q2=Disco(p,mat('#ffffff',.2,em=1.5)),Disco(p,mat('#ffffff',.2,em=1.5)); s.c=Ceja(p,mat(cc,.75,co=0.)) if ceja else None
    def pon(s,mx,mz,ojo,ci,cej,op=0.,tope=9.):
        g=1+.45*max(0,min(.35,ojo-1)); a,b=EW*(1+.25*(g-1)),EH*g; L=max(0,(.84-ojo)/.84); vt=b*(1-1.5*L); vb=-b
        if vt-vb<.030: m=(vt+vb)/2; vt,vb=m+.015,m-.015
        q=max(1.,math.hypot(mx,mz)); px,pz=mx/q*.078,mz/q*.105; pa,pb=.122,.158
        ci=max(.03,ci); s.n.pon(s.B,0,0,a+BOR,b+BOR,.008,vt+BOR,vb-BOR,sv=ci,mg=BOR); s.w.pon(s.B,0,0,a,b,.016,vt,vb,.006,sv=ci); s.p.pon(s.B,px,pz,pa,pb,.025,vt,vb,sv=ci); s.q.pon(s.B,px-.042,pz+.064,.044,.050,.030,vt,vb,sv=ci); s.q2.pon(s.B,px+.045,pz-.066,.020,.023,.030,vt,vb,sv=ci)
        if s.c:
            an=s.k*cej[1]*.95; al=max(vt,b*.55)+BOR+.074+cej[0]*.075+.02*op+.55*abs(math.tan(an))*.205*(1 if cej[1]>0 else .35); s.c.pon(s.B,min(al,tope),an)
def ojos_fijos(p,r,z,n=1):
    """cara sencilla pegada para el público"""
    g=vac(0,0,z,p); g.scale=(r,)*3
    for k in(-1,1):
        e=Ojo(g,k,False); e.pon(0,-.1,1.,1.,(0,0))
        for q in(e.n,e.w,e.p,e.q,e.q2): del q.o['din']
    b=Boca(g); b.pon(0,.7)
    for o in(b.bo,b.in_,b.le,b.di): del o['din']
    return g
class Pais:
    def __init__(s,c,r,gorro=None,m=None,esc=1.):
        s.c,s.r=c,r; s.g=vac(0,0,-60); s.h=vac(0,0,0,s.g); s.cu=esf(0,0,0,1,m or bandera(f'fl/{c}.png'),s.h,n=96); s.cara=vac(0,0,0,s.h); s.tope=.455 if gorro and gorro is not gafas else 9.
        s.ojo=[Ojo(s.cara,k,cc='#a9a9b4' if c=='de' else '#0c0a10') for k in(-1,1)]; s.b=Boca(s.cara)
        if gorro: s.gorro=gorro(s.h)
    def pon(s,P,t,z0=0,salta=0,incl=0,gira=0,cab=0,mira=(0,0),op=None,sm=.5,cej=(0,0),ojo=1.,w=.33,fase=0,lado=0,apl=0,tl=0):
        """P=(x,y) apoyado en z0; gira=hacia dónde mira la cabeza; cej=(altura,ángulo)"""
        k=1+.018*math.sin(t*WR+fase)-apl; h=salta; q=k*(1+.12*min(1,h/.35)) if h>0 else k; a=1/max(.4,q)**.5
        s.g.location=(P[0],P[1],z0+s.r*q+h); s.g.scale=(s.r*a,s.r*a,s.r*q); s.g.rotation_euler=(0,incl,0); s.h.rotation_euler=(cab,tl,gira)
        o=env(s.c,t)*1.15 if op is None else op; par=(t*KP+fase*1.7)%3.7; ci=1-.97*max(0,1-abs(par-.09)/.09); mx,mz=[cl(v,-1,1) for v in mira]
        for e in s.ojo: e.pon(mx,mz,ojo,ci,cej,o,s.tope)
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
    for k in(-1,1):
        B=base_ojo(k); an=_np.arange(30)*2*math.pi/28; P=pega(B,(EW+BOR+.006)*_np.cos(an),(EH+BOR+.028)*_np.sin(an),.045); tubo([tuple(map(float,v)) for v in P],.021,m,q)
        tubo([(1.035*math.sin(k*a)*math.cos(.19),-1.035*math.cos(a)*math.cos(.19),1.035*math.sin(.19)) for a in [.53+.13*i for i in range(9)]],.019,m,q)
    return q
def rampa(t,P):
    """interpola [(t,(...))] suave"""
    if t<=P[0][0]: return P[0][1]
    for (a,x),(b,y) in zip(P,P[1:]):
        if a<=t<b: u=ss((t-a)/(b-a)); return tuple(m+(n-m)*u for m,n in zip(x,y)) if isinstance(x,tuple) else x+(y-x)*u
    return P[-1][1]
def camara(p,o,l,t,sac=0,dof=None):
    w=lambda k:.010*math.sin(t*W1+k)+.006*math.sin(t*W2+k*2); p=Vector(p)+Vector((w(0),0,w(2)+sac)); o=Vector(o)+Vector((0,0,sac*.6)); CAM.location=p; CAM.rotation_euler=(o-p).to_track_quat('-Z','Y').to_euler(); cd.lens=l; cd.dof.use_dof=dof is not None
    if dof: cd.dof.focus_distance=(Vector(dof)-p).length; cd.dof.aperture_fstop=1.1
def maleta(col,p=None):
    q=vac(0,0,0,p); m=mat(col,.45,co=.3,bump=.1,esc=20); caja(0,0,.36,.62,.26,.60,m,q,.06); [caja(s*.17,0,.36,.05,.275,.61,mat('#5a3a22',.6),q,.01) for s in(-1,1)]; tubo([(-.13,0,.66),(-.12,0,.78),(.12,0,.78),(.13,0,.66)],.022,mat('#2a2a33',.4),q); [esf(s*.22,0,.04,.045,mat('#1a1a20',.5),q,n=12) for s in(-1,1)]; return q
def rapido():
    if os.environ.get('RAP'): S.cycles.max_bounces=2; S.cycles.diffuse_bounces=1; S.cycles.glossy_bounces=1; S.cycles.light_sampling_threshold=.05; S.cycles.adaptive_threshold=.06; S.cycles.adaptive_min_samples=4
FPS=int(os.environ.get('FPS','60'))
def corre(pinta):
    """WxHxSP out f t…  |  WxHxSP out r f0 f1 (cuadros a FPS)"""
    import time; W,H,sp=map(int,sys.argv[1].split('x')); prep(W,H,sp); rapido(); out=sys.argv[2]; os.makedirs(out,exist_ok=True); L=[(round(float(a)*FPS),float(a)) for a in sys.argv[4:]] if sys.argv[3]=='f' else [(i,i/FPS) for i in range(int(sys.argv[4]),int(sys.argv[5]))]
    for i,t in L: z=time.time(); pinta(t); C.view_layer.update(); S.render.filepath=os.path.abspath(f'{out}/{i:05d}.jpg'); bpy.ops.render.render(write_still=True); print('CUADRO',i,round(t,2),round(time.time()-z,1),flush=True)
