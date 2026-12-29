"""cara 3D de verdad: ojos, párpados, cejas y boca con malla propia (hija de la bola, en radio 1)"""
from base import *
import json
COL=json.load(open('col.json'))
NEG=mat('#14131c',.25,co=.6); BLA=mat('#ffffff',.12,co=.8); BRI=mat('#ffffff',.3,em=3); IRI=mat('#5a4636',.3,co=.6); CEJ=mat('#1b1822',.6); ROJ=mat('#7c1524',.55); LEN=mat('#f0647a',.45,co=.4); DIE=mat('#fffdf6',.25,co=.5)
#       op párpado, inclin, lower, ceja h, ceja incl, tam ojo, pupila, sonrisa, abre, ancho, torcida, dientes
EX=dict(
 feliz  =(.92, 0,.18, .05, .05,1.00,1.05, .85,.10,.36,0,1),
 euforia=(1.10,0,.10, .13, .10,1.08,1.05, 1.0,.55,.42,0,1),
 listo  =(.58, .10,.12, .04,-.18,1.0,1.0, .55,.02,.32,.35,0),
 meh    =(.50, 0,.05, -.02,.0,1.0,.95, -.12,.0,.26,0,0),
 plano  =(.74, 0,.0, .02,.0,1.0,.9, 0,.0,.22,0,0),
 duda   =(.70, .05,.16, .04,-.30,1.0,.85, -.25,.0,.24,.3,0),
 enfado =(.66,-.38,.16, -.05,-.42,1.0,.85, -.65,.05,.32,0,1),
 sorpresa=(1.18,0,0, .20,.12,1.14,.70, -.1,.42,.20,0,0),
 miedo  =(1.12,.22,.0, .15,.38,1.10,.55, -.55,.20,.34,0,1),
 susto  =(1.22,.10,0, .24,.25,1.24,.42, -.35,.85,.34,0,1),
 verguenza=(.72,.25,.10, .08,.36,1.0,.9, -.15,.04,.24,.2,1),
 ternura=(1.05,.10,.12, .12,.22,1.12,1.25, .6,.06,.26,0,0),
 mareo  =(.66,.12,.12, .06,.20,1.05,.60, -.3,.12,.28,.3,0))
def _semi(m,sg,p):
    v,f=[],[]; n=20; k=8
    for j in range(k+1):
        a=j/k*math.pi/2
        for i in range(n): b=2*math.pi*i/n; v.append((math.cos(a)*math.cos(b),math.cos(a)*math.sin(b),sg*math.sin(a)))
    for j in range(k):
        for i in range(n): q=(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i); f.append(q if sg>0 else q[::-1])
    return malla(v,f,m,p,True)
NX,NZ=17,5
class Cara:
    def __init__(s,o,c,r=1,simple=False):
        s.o=o; s.simple=simple; s.sd=sum(map(ord,c)); s.mp=mat(COL[c.lower()],.62); s.E=[]
        for sg in(-1,1):
            az,el=sg*.345,.17; d=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el))); e=vac(*(d*.93),p=o); e.rotation_mode='QUATERNION'; e.rotation_quaternion=(-d).to_track_quat('Y','Z')
            b=vac(0,0,0,e); w=esf(0,0,0,1,BLA,b,(.225,.125,.285),24); pu=esf(0,-.115,0,1,NEG,b,(.105,.032,.135),20); br=esf(.03,-.142,.045,1,BRI,b,(.034,.012,.042),12); b2=esf(-.6,-.62,-.5,1,BRI,pu,(.17,.20,.15),8); ir=esf(0,.10,0,1,IRI,pu,(1.28,.95,1.24),20); kk=vac(0,0,0,b); kk.scale=(.236,.138,.298)
            su=_semi(s.mp,1,kk); inf=_semi(s.mp,-1,kk); su.rotation_mode=inf.rotation_mode='YXZ'
            cq=vac(0,-.075,.36,e); cj=esf(0,0,0,1,CEJ,cq,(.185,.045,.046),16); s.E.append((sg,b,pu,br,su,inf,cq))
        s.M=[]
        for m,dy,ex in((NEG,1.006,.022),(ROJ,1.014,0),(LEN,1.022,0),(DIE,1.028,0)):
            ob=malla([(0,0,0)]*(NX*NZ),[(j*NX+i,j*NX+i+1,(j+1)*NX+i+1,(j+1)*NX+i) for j in range(NZ-1) for i in range(NX-1)],m,o,True); ob['din']=1; s.M.append((ob,dy,ex))
    def pon(s,ex,mira=(0,0),habla=0.,cierra=0.):
        op,inc,lo,ch,ci,to,pp,so,ab,an,tor,die=ex; habla,red=habla if isinstance(habla,tuple) or isinstance(habla,list) else (habla,0); ab=max(ab*.35,habla*.66) if habla>.02 else ab*(1 if not die or ab>.3 else 1); an=an*(1-.10*habla-.42*red*min(1,habla*3)); op=op*(1-cierra)
        for sg,b,pu,br,su,inf,cq in s.E:
            b.scale=(to,1,to); mx,mz=max(-1,min(1,mira[0])),max(-1,min(1,mira[1])); X,Z=mx*.095,mz*.115; Y=-.112*math.sqrt(max(.2,1-(X/.24)**2-(Z/.31)**2))
            pu.location=(X,Y,Z); pu.scale=(.105*pp,.032,.135*pp); br.location=(X+.032*pp,Y-.026,Z+.048*pp)
            # párpado: 0 cerrado, 1 abierto normal, >1 muy abierto
            su.rotation_euler=(math.radians(-58+op*78)*-1,sg*inc,0); inf.rotation_euler=(math.radians(64-lo*110),0,0); su.hide_render=op>1.15
            cq.location=(0,-.07,(.33+ch)*to); cq.rotation_euler=(0,sg*ci,0)
        w=an; zc=-.30-.02*so
        def gx(u): return w*u
        def med(u): return zc+so*.17*u*u-so*.05+tor*.10*u
        kb=tuple(round(float(v),3) for v in(w,so,ab,tor,die))
        if getattr(s,'kb',None)==kb: return
        s.kb=kb
        H=math.sqrt
        for n,(ob,dy,e) in enumerate(s.M):
            co=np.zeros((NX*NZ,3)); 
            for i in range(NX):
                u=-1+2*i/(NX-1); q=H(max(0,1-u*u)); top=med(u)+(.03+.10*ab)*q*(ab>.01)+.012; bot=med(u)-(.32*ab)*q-.012
                if n==0: top+=e; bot-=e; uu=u*1.05
                else: uu=u
                if n==2:   # lengua
                    t2=bot+min(.10,.30*ab)*max(0,1-(u/.62)**2)**.5; top=max(bot,t2) if ab>.12 else bot; 
                if n==3:   # dientes de arriba
                    bot=max(bot,top-min(.085,.40*ab)*(q>.25)) if die and ab>.05 else top
                for j in range(NZ):
                    z=top+(bot-top)*j/(NZ-1); x=gx(uu); y=-H(max(.05,1-x*x-z*z)); co[j*NX+i]=(x*dy,y*dy,z*dy)
            ob.hide_render=(n==1 and ab<.03) or (n==2 and ab<=.12) or (n==3 and not(die and ab>.05)); ob.data.vertices.foreach_set('co',co.ravel()); ob.data.update(); ob['ver']=ob.get('ver',0)+1
def mez(a,b,u): return tuple(x+(y-x)*u for x,y in zip(EX[a],EX[b]))
def expr(L,t):
    i=max([k for k,(a,_) in enumerate(L) if a<=t] or [0]); a=L[i-1][1] if i else L[0][1]; return mez(a,L[i][1],ss((t-L[i][0])/.16) if i else 1)
def parpa(t,sd,cada=3.1):
    n=int(t/cada+sd*.37); q=random.Random(n*131+sd).uniform(.2,.8)*cada; u=(t+sd*.37*cada)%cada-q; return max(0,1-abs(u-.07)/.07) if 0<u<.14 else 0
