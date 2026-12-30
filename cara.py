"""cara 3D de verdad: ojos, párpados, cejas y boca con malla propia (hija de la bola, en radio 1)"""
from base import *
import json
COL=json.load(open('col.json'))
NEG=mat('#0a090d',.55); BLA=mat('#ffffff',.42,em=.10); BRI=mat('#ffffff',.5,em=1.6); ROJ=mat('#7a1020',.7); LEN=mat('#f2607c',.6); DIE=mat('#ffffff',.5,em=.06)
#        ojo abierto, inclinación (+ triste, − enfado), párpado de abajo, ceja alto, ceja giro, tamaño, pupila, sonrisa, boca abierta, ancho, torcida, dientes, asimetría
EX=dict(
 feliz  =(1.0, 0,.16, .03, .06,1.00,1.05,  .90,.12,.30,0,1,0),
 euforia=(1.0, 0,.10, .10, .10,1.08,1.12, 1.00,.70,.36,0,1,0),
 orgullo=(.78, 0,.20, .08, .04,1.00,1.00,  .95,.06,.31,.10,1,.05),
 listo  =(.74, 0,.10, .05,-.06,1.00,1.00,  .70,.03,.27,.45,0,.08),
 meh    =(.66, 0,.04, .00, .00,1.00, .95, -.22,.0,.19,.10,0,0),
 plano  =(.80, 0,.03, .01, .00,1.00, .95,  .16,.0,.15,0,0,0),
 duda   =(.86, 0,.10, .04,-.04,1.00, .92, -.30,.0,.20,.45,0,.12),
 enfado =(.76,-.42,.14, -.02,-.50,1.02, .86, -.80,.10,.27,0,1,0),
 sorpresa=(1.0,0,0, .14, .14,1.12, .78, -.10,.46,.16,0,0,0),
 miedo  =(1.0, 0,0, .10, .42,1.08, .62, -.70,.22,.27,0,1,0),
 susto  =(1.0, 0,0, .17, .26,1.20, .50, -.45,.90,.27,0,1,0),
 verguenza=(.84,.24,.10, .06, .38,1.00, .98, -.35,.05,.19,.25,0,0),
 pena   =(.78, .40,.08, .07, .52,1.02,1.12, -.85,.04,.21,0,0,0),
 ternura=(1.0, 0,.14, .08, .22,1.08,1.28,  .75,.08,.23,0,0,0),
 ilusion=(1.0, 0,.12, .11, .20,1.12,1.30,  .95,.34,.29,0,1,0),
 decidido=(.80,-.24,.10, .00,-.34,1.02,1.02, .35,.0,.22,.12,0,0),
 mareo  =(.66, .20,.12, .04, .26,1.04, .60, -.45,.12,.22,.4,0,.08),
 agridulce=(1.0, 0,.10, .09, .46,1.05,1.22, .30,.0,.19,0,0,0))
OX,OZ,OA,OB=.224,.115,.208,.300          # centro y medio tamaño del ojo
_c=lambda n:-np.cos(np.linspace(0,np.pi,n))
class Tira:
    """mallas que se pegan a la esfera: columnas entre dos curvas"""
    def __init__(s,o,m,n,c=33,f=6):
        s.n,s.c,s.f=n,c,f; F=[]
        for k in range(n):
            b=k*c*f
            for j in range(f-1):
                for i in range(c-1): F.append((b+j*c+i,b+j*c+i+1,b+(j+1)*c+i+1,b+(j+1)*c+i))
        s.o=malla([(0,0,0)]*(n*c*f),F,m,o,True); s.o['din']=1; s.o['cara']=1
    def pon(s,L):
        """L: (x[], arriba[], abajo[], capa, relieve)"""
        T=[]
        for x,a,b,cap,re in L:
            a=np.maximum(a,b); w=np.linspace(0,1,s.f)[:,None]; z=a*(1-w)+b*w; X=np.broadcast_to(x,z.shape); y=-np.sqrt(np.maximum(.04,1-X*X-z*z)); u=np.linspace(-1,1,s.c)[None]; r=cap+re*(1-_c(s.c)[None]**2)*(1-(2*w-1)**2); T.append(np.stack([X*r,y*r,z*r],2).reshape(-1,3))
        s.o.data.vertices.foreach_set('co',np.concatenate(T).ravel()); s.o.data.update(); s.o['ver']=s.o.get('ver',0)+1
class Cara:
    def __init__(s,o,c,r=1,simple=False):
        s.o=o; s.sd=sum(map(ord,c)); s.neg=Tira(o,NEG,2); s.bla=Tira(o,BLA,2); s.pup=Tira(o,NEG,2); s.bri=Tira(o,BRI,4,17,5); s.cej=Tira(o,NEG,2,25,5); s.bo=Tira(o,NEG,1,41,5); s.ro=Tira(o,ROJ,1,41,5); s.le=Tira(o,LEN,1,41,5); s.di=Tira(o,DIE,1,41,5); s.kk=None
    def pon(s,ex,mira=(0,0),habla=0.,cierra=0.):
        op,inc,lo,ch,ci,to,pp,so,ab,an,tor,die,asi=ex; habla,red=habla if isinstance(habla,(tuple,list)) else (habla,0)
        ab=max(ab*.35,habla*.72) if habla>.03 else (ab if ab>.3 else 0.) ; an=an*(1+.06*habla-.40*red*min(1,habla*3)); mx,mz=max(-1,min(1,mira[0])),max(-1,min(1,mira[1]))
        kb=tuple(round(float(v),3) for v in(op,inc,lo,ch,ci,to,pp,so,ab,an,tor,die,asi,cierra,mx,mz))
        if kb==s.kk: return
        s.kk=kb; u=_c(33); q=np.sqrt(np.maximum(0,1-u*u)); NE,BL,PU,BR,CE=[],[],[],[],[]
        for sg in(-1,1):
            o_=(op-(asi if sg<0 else 0))*(1-cierra); A,B=OA*to,OB*to; cx=OX*(1+(to-1)*.9)*sg
            def forma(x,e):
                """borde de arriba y de abajo del ojo a la altura x (e: grosor extra del contorno)"""
                v=np.clip((x-cx)/(A+e),-1,1); el=(B+e)*np.sqrt(np.maximum(0,1-v*v)); pa=-B+2*B*o_+(-inc*sg*(x-cx)*min(1,o_*1.3) if o_<.97 else 0)-.30*B*((x-cx)/A)**2*(o_<.97)+.07*B*(o_<.97); ba=-B+2*B*lo*.55-.0*x
                if o_>=.97: pa=np.full_like(x,9.)
                su=np.minimum(el,pa+e*1.25); de=np.maximum(-el,ba+.25*B*(((x-cx)/A)**2)*(lo>.02)*-1-e if lo>.02 else -el)
                if cierra>.78 or o_<.20: m=-B*.35+.10*B*((x-cx)/A)**2; return OZ+m+np.minimum(e*1.1,el),OZ+m-np.minimum(e*1.1,el)
                return OZ+np.maximum(su,de),OZ+de
            E=.027; x=cx+(A+E)*u; a,b=forma(x,E); NE.append((x,a,b,1.006,.0)); x=cx+A*u; a,b=forma(x,0.)
            if cierra>.78 or o_<.20: a=b
            BL.append((x,a,b,1.012,0.))
            P,H=.116*pp*to,.158*pp*to; px=cx+mx*.070-sg*.034; pz=OZ-.012+mz*.095; x=px+P*u; a,b=forma(x,0.); a2=np.minimum(pz+H*q,a); b2=np.maximum(pz-H*q,b); nul=(np.abs(x-cx)>A*.995)|(a2<=b2)|(cierra>.78)|(o_<.20); m_=(a2+b2)/2; a2=np.where(nul,m_,a2); b2=np.where(nul,m_,b2); PU.append((x,a2,b2,1.018,0.))
            w=_c(17); k=np.sqrt(np.maximum(0,1-w*w))
            for dx,dz,r in((-.036,.058,.043),(.040,-.060,.021)):
                r=r*min(1.25,.35+.65*pp)*to; x=px+dx*pp*to+r*w; z=pz+dz*pp*to; a,b=forma(x,0.); a2=np.minimum(z+r*1.15*k,a-.004); b2=np.maximum(z-r*1.15*k,b+.004); nul=(a2<=b2)|(cierra>.6)|(o_<.3); m_=(a2+b2)/2; BR.append((x,np.where(nul,m_,a2),np.where(nul,m_,b2),1.024,0.))
            w=_c(25); k=np.maximum(0,1-w**6)**.5; t_=OZ+(min(B,-B+2*B*(op-(asi if sg<0 else -asi*.1)) if op<.97 else B)+.070+ch*.75+(asi*.10 if sg>0 else 0)); x=cx*1.02+.172*w; z=t_-ci*sg*(x-cx)*.85-.032*w*w; g=.037*k*(1-.12*w*sg); CE.append((x,z+g,z-g,1.012,.028))
        s.neg.pon(NE); s.bla.pon(BL); s.pup.pon(PU); s.bri.pon(BR); s.cej.pon(CE)
        # boca
        u=_c(41); q=np.sqrt(np.maximum(0,1-u*u)); x=an*u; zc=-.375-.02*so; med=zc+so*.135*(u*u-.45)+tor*.075*u
        if ab<.03: g=.0235*np.maximum(0,1-u**8)**.5; s.bo.pon([(x*1.0,med+g,med-g,1.010,.010)]); [t.pon([(x,med,med,.9,0)]) for t in(s.ro,s.le,s.di)]; return
        D=.42*ab+.03; su=med+(.030+.05*ab*(1-max(0,so)))*q; ba=med-D*q**(.78 if so>.2 else 1.); E=.024; X=x*(1+E/an); s.bo.pon([(X,su+E*np.maximum(0,1-u**8)**.5,ba-E*np.maximum(0,1-u**8)**.5,1.006,0.)]); s.ro.pon([(x,su,ba,1.012,0.)])
        t=ba+min(.13,.36*D)*np.sqrt(np.maximum(0,1-(u/.72)**2)); t=np.where(np.abs(u)<.72,np.minimum(t,su),ba); s.le.pon([(x,t if D>.11 else ba,ba,1.016,.004)])
        d=np.maximum(ba,su-min(.075,.34*D)*np.minimum(1,q*1.6)); s.di.pon([(x,su,d if die else su,1.018,.004)])
def mez(a,b,u): return tuple(x+(y-x)*u for x,y in zip(EX[a],EX[b]))
def expr(L,t):
    i=max([k for k,(a,_) in enumerate(L) if a<=t] or [0]); a=L[i-1][1] if i else L[0][1]; return mez(a,L[i][1],ss((t-L[i][0])/.16) if i else 1)
def parpa(t,sd,cada=3.1):
    n=int(t/cada+sd*.37); q=random.Random(n*131+sd).uniform(.2,.8)*cada; u=(t+sd*.37*cada)%cada-q; return max(0,min(1,1.35*(1-abs(u-.075)/.075))) if 0<u<.15 else 0
