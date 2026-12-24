import bpy,math,random,numpy as np
from mathutils import Vector as V, Matrix, Euler
import kit,mundo,world2,chars,fauna,mats
from mats import *
from mats2 import set_world
pi=math.pi;FPS=30;TEND=42.6;FR=1278
hz=mundo.hz
BL=dict(A=(0,5.75,'noche'),B=(5.65,9.65,'calle'),C=(9.55,17.25,'noche'),D=(17.15,20.95,'noche'),E=(20.85,23.15,'alba'),F=(23.05,27.45,'refu'),G=(27.35,29.5,'dojo'),H=(29.4,31.9,'dmv'),I=(31.8,TEND,'refu'))
def fr(b): a,z=BL[b][:2];return int(math.floor(a*30+1e-6)),FR if b=='I' else int(math.ceil(z*30-1e-6))
def cl(x,a=0,b=1): return max(a,min(b,x))
def es(a,b,t): x=cl((t-a)/(b-a));return x*x*(3-2*x)
def eo(a,b,t): return 1-(1-cl((t-a)/(b-a)))**3
def back(a,b,t):
    x=cl((t-a)/(b-a))-1;return 1+2.4*x**3+1.4*x*x
def spring(t0,t,f=3.2,d=5): return 0 if t<t0 else 1-math.exp(-d*(t-t0))*math.cos(2*pi*f*(t-t0))
def pchip(x,y,q):
    x=np.array(x,float);y=np.array(y,float);h=np.diff(x);d=np.diff(y)/h;n=len(x);m=np.zeros(n)
    for i in range(1,n-1):
        if d[i-1]*d[i]>0: w1=2*h[i]+h[i-1];w2=h[i]+2*h[i-1];m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])
    m[0]=d[0]*.5;m[-1]=d[-1]*.5;q=np.clip(q,x[0],x[-1]);i=np.clip(np.searchsorted(x,q)-1,0,n-2);t=(q-x[i])/h[i]
    return (2*t**3-3*t*t+1)*y[i]+(t**3-2*t*t+t)*h[i]*m[i]+(-2*t**3+3*t*t)*y[i+1]+(t**3-t*t)*h[i]*m[i+1]
CARX,CARY=-21.5,-1.2
RR=np.random.RandomState(17).rand(400,8);RN=np.random.RandomState(18).normal(size=(400,3))
HX,HY=mundo.HX,mundo.HY
CAM=dict(
A=[(-.1,(3.55,3.3,.55),(3.15,6.2,1.25),58),(.5,(3.45,3.7,.8),(3.1,6.4,1.25),54),(1.2,(3.5,4.4,1.0),(3.25,7.0,1.22),52),(1.65,(3.8,5.2,1.1),(3.9,8.4,1.1),54),(2.05,(4.17,7.7,1.02),(4.35,10.6,.7),58),(2.45,(4.2,8.75,.85),(4.7,11.1,.42),56),(3.3,(4.22,8.85,.72),(4.72,11.0,.38),52),(3.72,(4.2,8.85,.95),(4.12,11.0,.98),62),(4.25,(4.2,9.0,.75),(4.6,10.95,.38),52),(4.7,(4.45,9.15,.55),(4.68,10.95,.33),50),(5.2,(4.55,9.5,.46),(4.68,10.95,.32),50),(5.9,(4.58,9.62,.44),(4.68,10.95,.32),50)],
B=[(5.5,(-13,174,12),(0,206,2.4),56),(6.2,(-7.5,183,7),(0,206,2.6),55),(7.0,(-3.0,191.5,2.9),(0,206,2.8),54),(7.8,(-.7,197.6,1.75),(-.40,206,1.95),52),(8.5,(-.55,199.0,1.8),(-.40,206,1.98),48),(8.85,(-.4,199.0,3.4),(-.4,207,4.6),46),(9.3,(-.35,200.6,4.9),(-.4,207,5.2),38),(9.8,(-.35,201.0,5.0),(-.4,207,5.25),36)],
C=[(9.4,(-.6,1.0,1.4),(HX,5.3,2.2),58),(10.0,(-.65,1.7,1.3),(HX,5.3,2.75),58),(10.45,(-.70,2.4,1.5),(HX,5.3,2.6),58),(10.95,(-.75,3.25,2.35),(HX,5.3,2.72),52),(11.7,(-.8,3.45,2.45),(HX,5.3,2.66),46),(12.1,(-.8,3.2,2.3),(HX,5.3,2.5),52),(12.65,(-.7,1.7,1.3),(HX,5.3,1.3),58),(12.95,(-.65,1.0,1.1),(HX,5.2,.9),60),(13.5,(-.75,.35,1.35),(HX,5.0,1.45),58),(14.05,(-.7,.6,1.3),(-.9,5.0,1.3),56),(14.45,(.55,2.3,1.15),(-2.0,5.2,.85),52),(15.15,(.45,1.35,1.0),(-2.0,3.6,.80),54),(15.6,(.3,.1,.9),(-1.4,2.6,.7),56),(15.95,(-.75,.55,.95),(-.72,3.1,.68),50),(16.6,(-.35,.75,.85),(-.72,3.1,.66),46),(17.4,(.1,1.1,.8),(-.72,3.1,.64),44)],
D=[(17.0,(3.25,11.5,.95),(4.2,7.6,.9),58),(17.6,(3.05,11.3,.85),(4.2,7.9,.75),56),(18.0,(2.95,11.2,.85),(4.1,8.5,.72),58),(18.2,(2.9,10.9,.85),(4.1,9.1,.70),60),(18.35,(2.85,10.5,.85),(4.05,9.5,.68),62),(18.5,(2.85,10.0,.85),(4.2,9.95,.66),62),(18.75,(3.1,9.3,.85),(4.65,10.6,.62),60),(19.2,(3.8,8.95,.85),(4.80,10.95,.55),56),(19.8,(4.3,8.95,.75),(4.75,10.95,.42),54),(20.4,(4.5,9.4,.52),(4.70,10.95,.34),50),(21.1,(4.55,9.6,.46),(4.68,10.95,.32),50)],
E=[(20.7,(4.9,8.9,.8),(4.3,10.7,1.0),58),(21.2,(4.5,8.55,1.0),(4.2,10.7,1.1),56),(21.9,(4.2,7.9,1.05),(4.24,10.7,.95),56),(22.5,(4.15,8.1,1.15),(4.25,10.7,1.0),54),(23.3,(4.15,8.3,1.15),(4.25,10.7,1.02),54)],
F=[(22.9,(95.6,-1.5,1.2),(95.4,2.5,1.0),56),(23.4,(95.5,-1.2,1.1),(95.4,2.5,.85),54),(23.95,(95.4,-.6,1.05),(95.4,2.5,.80),52),(24.5,(95.2,.0,1.0),(95.4,2.5,.80),48),(24.95,(95.5,-.2,1.2),(95.7,2.6,.95),50),(25.35,(98.1,-.3,1.5),(98.35,3.4,1.4),54),(26.0,(98.5,.0,1.5),(98.6,3.6,1.45),52),(26.35,(99.5,-1.2,1.75),(99.8,4.4,1.8),55),(26.8,(100.1,-1.0,1.85),(100.2,4.4,1.88),53),(27.6,(100.25,-.7,1.88),(100.2,4.4,1.88),51)],
G=[(27.2,(199.2,-3.3,1.1),(199.4,1.8,1.05),58),(27.8,(199.4,-3.2,1.0),(199.6,1.8,1.05),57),(28.25,(199.9,-2.6,.95),(200.05,1.8,1.05),56),(28.8,(199.8,-2.3,1.05),(199.85,1.8,.98),56),(29.6,(199.6,-2.6,1.15),(199.7,1.8,1.0),55)],
H=[(29.2,(297.9,-2.4,1.5),(298.7,3.0,1.4),58),(29.8,(299.0,-2.1,1.35),(299.4,2.6,1.2),57),(30.3,(300.6,-1.8,1.2),(301.4,2.6,1.0),56),(30.75,(303.2,-.9,1.05),(304.1,2.5,.75),54),(31.3,(304.0,-.4,.85),(304.25,2.4,.66),50),(32.0,(304.3,-.1,.80),(304.25,2.4,.64),48)],
I=[(31.65,(101.9,-2.3,1.5),(102.3,1.4,1.4),58),(32.2,(102.3,-2.0,1.5),(102.4,1.4,1.4),54),(33.2,(102.6,-1.7,1.55),(102.4,1.4,1.45),52),(33.6,(104.0,-2.2,1.5),(104.4,2.0,1.4),56),(34.0,(105.6,-2.9,1.45),(105.8,2.0,1.38),58),(34.9,(106.0,-2.6,1.4),(106.0,2.0,1.32),56),(35.35,(107.8,-2.6,1.5),(108.2,2.6,1.5),58),(35.8,(110.0,-2.7,1.3),(110.3,2.6,1.55),60),(36.9,(110.5,-2.5,1.2),(110.3,2.6,1.6),58),(38.2,(110.7,-2.1,1.25),(110.3,2.6,1.6),56),(38.6,(112.0,-2.2,1.5),(112.92,2.2,1.9),58),(39.05,(112.9,-1.8,1.4),(112.92,2.2,1.4),58),(39.6,(112.95,-1.0,1.0),(112.92,2.2,.85),54),(40.0,(113.2,-.9,1.1),(113.1,2.7,.95),54),(40.45,(114.0,-2.4,1.45),(114.2,4.0,1.45),56),(41.2,(114.15,-2.1,1.45),(114.22,4.0,1.45),55),(42.8,(114.2,-1.5,1.42),(114.24,4.0,1.42),53)],
)
_ck={}
def cam_at(b,t):
    if b not in _ck:
        K=CAM[b];T=[k[0] for k in K];ps=np.array([k[1] for k in K],float);d=np.array([np.array(k[2],float)-np.array(k[1],float) for k in K]);yaw=np.unwrap(np.arctan2(d[:,1],d[:,0]));pit=np.arctan2(d[:,2],np.hypot(d[:,0],d[:,1]));_ck[b]=(T,ps,yaw,pit,np.array([k[3] for k in K],float))
    T,ps,yaw,pit,fv=_ck[b];w=np.array([-.12,-.08,-.04,0,.04,.08,.12]);g=np.exp(-(w/.07)**2);g/=g.sum();q=t+w;f=lambda y:float((pchip(T,y,q)*g).sum())
    p=V([f(ps[:,i]) for i in range(3)]);y=f(yaw)+.006*math.sin(t*1.3)+.003*math.sin(t*2.9+1);z=f(pit)+.005*math.sin(t*1.7+2);p+=V((.03*math.sin(t*1.1),.03*math.cos(t*.9),.02*math.sin(t*1.6)))
    return p,V((math.cos(z)*math.cos(y),math.cos(z)*math.sin(y),math.sin(z))),f(fv)
NUM=('look','aL','aR','bL','bR','tilt','lean','turn','brow','dy','hip','bh','hx','hatup','hatr','paL','paR','gL','gR','red','blue','green','purple','pink','bulge','hs')
def act(cues,t,seed=0,talk=None,**base):
    p=dict(base);cur=None;prev=dict(base);tc=-9
    for c in cues:
        if t>=c[0]: prev=dict(p);p={**p,**c[1]};tc=c[0] if c[0] else -9
    q=dict(p);k=back(tc,tc+.26,t)
    for n in NUM:
        a=prev.get(n,DEF[n]);b=p.get(n,DEF[n]);q[n]=tuple(u+(v-u)*k for u,v in zip(a,b)) if isinstance(b,tuple) else a+(b-a)*k
    for n in('red','blue','green','purple','pink'): q[n]=max(0,min(1,prev.get(n,0)+(p.get(n,0)-prev.get(n,0))*es(0,.45,t-tc)))
    q['turn']+=(.34 if seed%2 else -.34)*(1-min(1,abs(q['turn'])*2.2))+.10*math.sin(t*.7+seed)
    if q.get('red',0)>.5 or q.get('mouth') in('scream','rage'): j=.012*q.get('red',.6)+.006;q['hx']+=j*math.sin(t*61+seed);q['tilt']+=j*1.6*math.sin(t*53)
    if q.get('mouth')=='laugh': q['dy']+=.014*abs(math.sin(t*15+seed));q['tilt']+=.05*math.sin(t*15+seed)
    if q.get('blue',0)>.5: q['hx']+=.005*math.sin(t*78)
    r=random.Random(seed);per=2.1+r.random()*1.6;o=r.random()*per
    if ((t+o)%per)<.10 or 0<=t-tc<.075: q['blink']=1
    q['sq']=q.get('sq',1)*(1+.010*math.sin(t*3.1+seed));q['tilt']+=.025*math.sin(t*1.7+seed*2);q['lean']+=.008*math.sin(t*1.3+seed)
    if talk and talk[0]<=t<=talk[1]: q['mouth']=('a','e','o','laugh','a','flat','e')[int(t*11+seed)%7];q['tilt']+=.04*math.sin(t*9)
    q['sp']=t*1.1+seed;return q
DEF=dict(look=(0,0),aL=(-.17,.02),aR=(.17,.02),bL=.05,bR=-.05,tilt=0,lean=0,turn=0,brow=0,dy=0,hip=.345,bh=0,hx=0,hatup=0,hatr=0,paL=0,paR=0,gL=0,gR=0,red=0,blue=0,green=0,purple=0,pink=0,bulge=0,hs=(1,1))
def salta(t0,t,a=.12,f=3): u=t-t0;return a*abs(math.sin(u*f*pi)) if u>0 else 0
TN={'noche':(.90,.90,1.0),'calle':(.86,.88,1.0),'alba':(1,.97,.92),'refu':(1,.985,.95),'dojo':(1,.97,.92),'dmv':(.97,.99,.97)}
MH=1.42
def sello(t): return 14.38+(5.7-0)*0
def yrun(t): return 5.6-3.0*cl((t-14.25)/1.25)
def tcae(y): return 14.25+1.25*cl((5.6-y)/3.0)
def actors(b,t):
    A=[];ap=A.append;mp=lambda pos,pr,fl=1,hm=MH:ap(('map',pos,pr,fl,hm));AG=1.74
    if b=='A':
        q=es(.3,1.7,t);x,y=3.0+.45*q,5.9+1.5*q
        pr=act([(0,dict(eye='bulge',mouth='O',pR='torch',aR=(.21,.20),paR=-.35,aL=(-.21,.34),blue=.65,bulge=.8,hs=(.95,1.1),legs='walk',look=(.5,-.6),turn=.4,sweat=1)),(.55,dict(eye='wide',mouth='wob',look=(-.8,-.5),turn=-.4,aL=(-.17,.10),paR=-.6,hs=(1,1))),(1.05,dict(eye='bulge',mouth='grit',look=(.8,0),turn=.6,paR=0,aR=(.24,.24)))],t,3);pr['ph']=t*9;ap(('agt',(x,y,0),pr,1,AG))
        k=es(4.42,4.6,t);d=.012+.988*k;pp=dict(t=t,tint=(d*.9,d*.92,min(1,d*1.12)),mouth='o',ear=.5*math.exp(-8*max(0,t-4.6))*math.sin(30*(t-4.6)) if t>4.6 else 0)
        ap(('SPL',(4.70,10.95,0),pp,1,1.5))
        if t>3.2:
            xx=3.05+.55*back(3.35,3.65,t);pr=act([(0,dict(eye='bulge',mouth='O',pR='torch',aR=(.23,.26),paR=-.1,blue=.6,bulge=.7,look=(.8,-.3),turn=.6,lean=.12,legs='stand')),(4.5,dict(eye='wide',mouth='flat',blue=0,bulge=0,look=(.7,-.7))),(5.1,dict(eye='half',mouth='flat',tilt=.1))],t,5);ap(('agt',(xx,10.4,0),pr,1,AG))
    if b=='B':
        c=[(0,dict(legs='walk',eye='half',mouth='smile',aR=(.16,.03),turn=-.3)),(7.75,dict(legs='stand',eye='closed',mouth='O',aR=(.10,.44),armsfront=1)),(8.25,dict(eye='happy',mouth='smile',aR=(.24,.50),armsfront=0)),(8.75,dict(eye='half',mouth='smirk',legs='walk',aR=(.17,.03),turn=.6))]
        pr=act(c,t,11);pr['ph']=t*9;x=1.2-1.0*es(6.6,7.7,t)+3.2*cl((t-8.75)/1.4);ap(('dep',(x-.0,204.4,.13),pr,1,1.76))
        u=es(8.72,9.02,t);w=t-9.0
        pr=act([(0,dict(eye='wide',mouth='flat',look=(0,-.8),aL=(-.17,.18),aR=(.17,.18),armsfront=1,legs='sit')),(9.12,dict(eye='sly',mouth='smirk',look=(0,-.2),brow=1)),(9.35,dict(eye='sly',mouth='grin',one=1,bh=1))],t,12);pr['t']=t;mp((-.40,207.35,4.95-.95*(1-u)),pr,1,1.5)
    if b=='C':
        if 10.5<t<12.92:
            dr=back(10.62,10.9,t);fall=max(0,t-12.18);z=2.27+1.1*(1-dr)-4.6*fall**2;rot=pi+(pi*es(0,.74,fall))+.10*math.sin(t*3.4)*(fall==0)
            pr=act([(0,dict(eye='wide',mouth='flat',legs='stand',look=(0,.3),aL=(-.20,.26),aR=(.20,.26))),(11.1,dict(eye='sly',mouth='smirk',look=(.7,.2),turn=.4,brow=1.2)),(11.5,dict(look=(-.7,.2),turn=-.4)),(11.8,dict(eye='sly',mouth='grin',look=(0,0),turn=0,one=1,bh=1)),(12.05,dict(eye='bulge',mouth='O',blue=.4,bulge=.6,one=0)),(12.2,dict(eye='bulge',mouth='scream',blue=.9,bulge=1,aL=(-.24,.40),aR=(.24,.40),hs=(.95,1.12),legs='fly'))],t,1)
            pr['rot']=rot;pr['t']=t;pr['ph']=t*16;mp((HX,HY,max(z,.95)),pr)
        elif 12.92<=t<14.22:
            k=t-12.92;up=back(13.12,13.4,t)
            pr=act([(12.9,dict(eye='squeeze',mouth='wob',legs='sit',aL=(-.24,.10),aR=(.24,.10),blue=0,tilt=.2)),(13.14,dict(eye='star',mouth='grin',aL=(-.22,.40),aR=(.22,.40),tilt=0,pink=.8,legs='wide',hs=(1.05,1.05),ear=.5)),(13.75,dict(look=(.6,0),turn=.5,mouth='laugh',aL=(-.06,.14),aR=(.06,.14),armsfront=1))],t,2);pr['sq']=1-.45*math.exp(-9*k)*math.cos(k*26);pr['t']=t;mp((HX,HY-.55,.30*up+.10+.10*salta(13.2,t,1,2.4)),pr)
        elif 14.2<t<15.55:
            y=yrun(t);pr=act([(14.2,dict(eye='squeeze',mouth='laugh',legs='run',aL=(-.30,.34),aR=(.22,.40),lean=-.12,red=.3,brow=.6)),(14.75,dict(eye='star',mouth='scream')),(15.2,dict(eye='squeeze',mouth='laugh'))],t,3);pr['ph']=t*17;pr['dy']=.05*abs(math.sin(t*17));pr['t']=t;pr['aL']=(-.30,.34+.08*math.sin(t*20));mp((-2.02+.25*math.sin(t*9),y,0),pr,1)
        elif t>15.55:
            i=int(cl((t-15.68)/.27,0,5));E_=[('squeeze','puff',dict(red=.5)),('bulge','O',dict(green=.75,bulge=.5)),('squeeze','wob',dict(red=1)),('star','grin',dict(blue=.6)),('sick','wob',dict(green=.95)),('spiral','laugh',dict(pink=1,red=.45,lengua=1))]
            bb=[]
            for j,(e,m,x) in enumerate(E_): bb.append((15.5 if j==0 else 15.68+.27*j,dict(dict(red=0,blue=0,green=0,bulge=0,lengua=0,pink=.5),eye=e,mouth=m,legs='sit',pL='bot',pR='bot',**x,aR=(.09,.30) if j%2==0 else (.27,.30),paR=2.2 if j%2==0 else .2,aL=(-.09,.30) if j%2 else (-.27,.28),paL=-2.2 if j%2 else -.2,armsfront=1,tilt=(-.12,.14,-.1,.1,-.2,.24)[j])))
            bb[-1][1].update(aR=(.27,.40),aL=(-.27,.36),paR=.3,paL=-.3);pr=act(bb,t,4);pr['t']=t;pr['hx']+=.03*math.sin(t*7);mp((-.72,3.1,.0),pr,1,1.62)
    if b=='D':
        if t<19.42:
            u=cl((t-17.0)/1.85);P_=[(0,4.75,6.2),(.35,4.45,7.6),(.55,4.15,8.6),(.75,4.0,9.6),(1,4.92,10.95)];x=float(np.interp(u,[p[0] for p in P_],[p[1] for p in P_]));y=float(np.interp(u,[p[0] for p in P_],[p[2] for p in P_]))
            pr=act([(17,dict(eye='spiral',mouth='wob',lengua=1,legs='walk',pR='bot',aR=(.27,.30),aL=(-.27,.26),pink=1,red=.35)),(17.75,dict(eye='sick',mouth='o',green=.6,red=0)),(18.2,dict(eye='wide',mouth='grin',green=0,pink=1,look=(.8,0),turn=.6)),(18.8,dict(eye='half',mouth='smile',legs='stand',aL=(.02,.18),aR=(.26,.20),pR=None,turn=.5,tilt=.25)),(19.08,dict(eye='closed',mouth='smile',tilt=.42))],t,6)
            pr['ph']=t*9;pr['t']=t;pr['lean']=pr.get('lean',0)+(.20*math.sin(t*6.5) if t<18.8 else 1.15*es(19.05,19.42,t)**2);pr['hx']+=.03*math.sin(t*6.5+1);mp((x+(.18*math.sin(t*6.5) if t<18.6 else 0),y,0),pr)
        else: k=t-19.42;ap(('SPL',(4.70,10.95,0),dict(t=t,sq=1-.35*math.exp(-9*k)*math.cos(k*24),zzz=t>19.75),1,1.5))
    if b=='E':
        up=back(21.75,22.1,t);pr=act([(0,dict(eye='half',mouth='flat',aL=(-.10,-.04),aR=(.10,-.04),armsfront=1,lean=.0,look=(0,-.9))),(21.2,dict(eye='wide',mouth='O',look=(0,-.9),bh=1)),(21.75,dict(aL=(-.38,.23),aR=(-.22,.21),bR=.09,eye='wide',mouth='wob',bh=.5,look=(-.8,-.2),turn=-.5)),(22.25,dict(eye='half',mouth='flat',look=(-.8,-.2),bh=0)),(22.65,dict(eye='squeeze',mouth='sad',tilt=.20,green=.45,turn=.4,look=(.8,0)))],t,20);ap(('agt',(4.2+.32*es(21.75,22.1,t),10.75,0),pr,1,AG))
        if t<21.75: ap(('SPL',(4.35,10.35,0),dict(t=t,bot=1),1,1.5))
        else:
            pr=act([(21.7,dict(eye='closed',mouth='o',legs='hang',aL=(-.20,.25),aR=(.20,.25),pink=1,tilt=.3)),(22.45,dict(eye='half',mouth='puff',tilt=.15,pink=1)),(22.72,dict(eye='sick',mouth='wob',green=.5,lengua=1))],t,21);pr['ph']=t*4;pr['t']=t;pr['hx']+=.03*math.sin(t*4);pr['cola']=.4*math.sin(t*3);mp((3.93+.03*math.sin(t*4),10.55,.52*up),pr,1,1.25)
    if b=='F':
        if t<24.12: pr=act([(0,dict(eye='wide',mouth='sad',legs='sit',tears=1,aL=(-.13,.26),aR=(.13,.26),armsfront=1,manta=0)),(23.32,dict(eye='bulge',mouth='scream',blue=.9,bulge=.9,tears=0,aL=(-.14,.34),aR=(.14,.34))),(23.75,dict(eye='wide',mouth='flat',blue=.2,bulge=0,look=(0,.9)))],t,30);pr['t']=t;mp((95.4,2.3,.42),pr)
        else: pr=act([(24.1,dict(eye='wide',mouth='flat',hielo=1,manta=1,legs='sit',aL=(-.10,.12),aR=(.10,.12),armsfront=1)),(24.3,dict(eye='sick',mouth='puff',green=.55,tilt=.15)),(24.75,dict(eye='half',mouth='smile',green=.1,pink=.7))],t,31);pr['t']=t;pr['sq']=1-.2*math.exp(-9*(t-24.12))*math.cos((t-24.12)*24);mp((95.4,2.3,.42),pr)
        ap(('gat2',(93.75+.0,3.1,0),act([(0,dict(eye='half',mouth='flat',look=(.8,0),turn=.5)),(24.2,dict(eye='wide',mouth='O'))],t,32),1,1.2))
        pr=act([(0,dict(eye='n',mouth='flat',pL='clip',aL=(-.10,.16),armsfront=1,aR=(.17,.03))),(25.3,dict(eye='wide',mouth='flat',look=(0,0),turn=0)),(25.95,dict(eye='bulge',mouth='O',aR=(.27,.42),bR=.02,look=(.8,.3),turn=.6,bulge=.3,armsfront=0))],t,33,talk=(25.35,27.4));ap(('agt',(98.45,3.35,0),pr,1,AG))
        if t>25.6: pr=act([(0,dict(eye='wide',mouth='flat',look=(-.8,.3),turn=-.5)),(26.62,dict(eye='sly',mouth='smirk',look=(0,0),turn=.2,aL=(-.27,.26),aR=(.27,.26),one=1,bh=1)),(27.0,dict(eye='happy',mouth='laugh',aL=(-.24,.16),aR=(.24,.16),pink=.6))],t,34);pr['t']=t;mp((100.2,3.0,0),pr,1,1.32)
    if b=='G':
        j=cl((t-27.72)/.55);x=198.55+1.35*j;z=.75*math.sin(pi*min(1,j*.62)) if t<28.28 else .75*math.sin(pi*.62)*max(0,1-((t-28.28)/.28)**2)
        c=[(0,dict(banda=1,cinturon=1,legs='wide',eye='sly',mouth='flat',brow=1.3,aL=(-.24,.26),aR=(.20,.32))),(27.72,dict(eye='squeeze',mouth='rage',red=.6,legs='kick',aL=(-.22,.30),aR=(.10,.26),lean=-.30)),(28.56,dict(eye='sly',mouth='smirk',red=0,legs='wide',lean=0,aL=(-.26,.40),aR=(.26,.18),one=1,bh=1)),(29.0,dict(eye='happy',mouth='grin',aL=(-.05,.18),aR=(.05,.18),armsfront=1,tilt=.12))]
        pr=act(c,t,40);pr['t']=t;mp((x,1.6,z),pr,1,1.5)
        ap(('ka1',(200.98,1.8,0),act([(0,dict(eye='squeeze',mouth='grit',aL=(-.23,.17),aR=(-.06,.17),armsfront=1,legs='wide',blue=.4,sweat=1)),(28.28,dict(eye='bulge',mouth='scream',blue=.9,bulge=.9,aL=(-.25,.30),aR=(.10,.34),hs=(.93,1.14)))],t,41),1,1.72))
        ap(('sen',(199.0,3.9,0),act([(0,dict(eye='half',mouth='flat',aL=(-.05,.15),aR=(.05,.15),armsfront=1,brow=1)),(28.35,dict(eye='bulge',mouth='O',aL=(-.2,.42),aR=(.2,.42),armsfront=0,bulge=.8)),(28.95,dict(eye='happy',mouth='smile',tears=1,aL=(-.04,.2),aR=(.04,.2),armsfront=1))],t,42),1,1.74))
        ap(('ka2',(200.2,4.3,0),act([(0,dict(eye='wide',mouth='o',legs='wide')),(28.35,dict(eye='happy',mouth='laugh',aL=(-.22,.52),aR=(.22,.52)))],t,43),1,1.6))
    if b=='H':
        ap(('fun',(298.35,5.75,.10),act([(0,dict(eye='half',mouth='flat',aL=(-.08,.42),bL=.1)),(30.0,dict(eye='wide',mouth='flat',look=(.9,0),turn=.5))],t,50),1,1.8))
        for i,(lk,x) in enumerate((('q1',297.7),('q2',298.95),('q3',301.6))):
            pr=act([(0,dict(eye='half',mouth=('flat','sad','flat')[i],look=(0,.6),aR=(.17,.03) if i<2 else (.12,.24),pR=None if i<2 else 'phone')),(29.95+.1*i,dict(eye='bulge',mouth='O',look=(.9 if i<2 else -.9,-.6),turn=.6 if i<2 else -.6,bulge=.5)),(30.6,dict(look=(.9,-.4),turn=.6))],t,51+i);ap((lk,(x,2.0+.15*(i%2),0),pr,1,1.76))
        if t<30.52: pr=act([(0,dict(eye='half',mouth='flat',look=(0,.6),aL=(-.17,.04),aR=(.17,.04))),(29.95,dict(eye='sly',mouth='smirk',look=(.9,0),turn=.6,brow=1)),(30.2,dict(legs='run',eye='star',mouth='grin'))],t,55);pr['ph']=t*17;pr['t']=t;mp((300.0+3.6*cl((t-30.2)/.45)**1.5,2.0,0),pr,1,1.5)
        else:
            ch_=.5+.5*math.sin(t*22);pr=act([(30.5,dict(eye='star',mouth='grin',pL='chips',pR='chips',aL=(-.21,.20),aR=(.21,.20),legs='wide',armsfront=1,pink=.5)),(31.05,dict(eye='happy',mouth='puff',aL=(-.07,.20),aR=(.24,.26),pink=1)),(31.5,dict(eye='wide',mouth='puff',look=(-.9,0),turn=-.5,pink=1))],t,56);pr['t']=t;pr['hs']=(1+.05*ch_,1-.03*ch_);mp((304.15,2.35,0),pr,1,1.55)
    if b=='I':
        for i,(lk,x,y,h_) in enumerate((('q3',101.35,2.3,1.76),('per',103.45,2.0,1.45),('gat',101.7,.75,1.25))): 
            if t<34.2: pr=act([(0,dict(eye='wide',mouth='O',pR='phone',aR=(.20,.28) if i==0 else (.19,.22),look=(.4,0))),(32.15+.1*i,dict(eye=('happy','star','happy')[i],mouth='laugh',lengua=i==1,aL=(-.2,.46 if i==0 else .40),turn=(.4,-.4,.4)[i]))],t,60+i);pr['t']=t;ap((lk,(x,y,0),pr,1,h_))
        if 33.3<t<35.9:
            ap(('dep',(104.35,1.9,0),act([(0,dict(eye='happy',mouth='grin',aR=(.25,.42),aL=(-.17,.05),pink=.4)),(34.2,dict(mouth='laugh',aR=(.25,.52),aL=(-.22,.40)))],t,64),1,1.76))
            pr=act([(0,dict(gafas=1,mouth='flat',camiseta='#c23a55',aL=(-.17,.08),aR=(.17,.08))),(34.35,dict(mouth='smirk',aR=(.22,.36),tilt=-.12,brow=.6)),(34.75,dict(mouth='grin',aL=(-.22,.36),aR=(.12,.10),tilt=.12))],t,65);pr['t']=t;mp((106.72,.70,0),pr,1,1.45)
        if 35.2<t<38.9:
            for i,(lk,x,y,h_) in enumerate((('agt',109.35,3.2,AG),('dep',111.4,3.3,1.76),('per2',109.1,1.6,1.4),('gat',111.6,1.7,1.25))):
                pr=act([(0,dict(eye='wide',mouth='O',look=(0,.8),aL=(-.17,.05),aR=(.17,.05))),(36.3+.07*i,dict(eye='bulge',mouth='O',look=(0,.9),bulge=.4)),(36.95+.05*i,dict(eye='star' if i>1 else 'happy',mouth='laugh',aL=(-.22,.52 if i<2 else .40),aR=(.22,.52 if i<2 else .40),pink=.7,lengua=i==2))],t,70+i);pr['dy']=pr.get('dy',0)+salta(36.95+.05*i,t,.10,2.6);pr['t']=t;ap((lk,(x,y,0),pr,1,h_))
            pr=act([(0,dict(eye='wide',mouth='flat',camiseta='#c23a55',look=(0,.8),legs='wide')),(36.3,dict(eye='bulge',mouth='O',bulge=.6)),(36.95,dict(gafas=1,mouth='grin',aL=(-.25,.40),aR=(.25,.40)))],t,75);pr['t']=t;pr['dy']=salta(36.95,t,.08,2.6);mp((110.3,2.0,.30*es(36.6,37.2,t)),pr,1,1.55)
        if 38.62<t<40.21:
            f=max(0,t-38.7);z=3.4-4.9*f*f;hit_=38.7+math.sqrt(3.3/4.9)
            if t<hit_: pr=act([(0,dict(eye='bulge',mouth='scream',legs='fly',blue=.8,bulge=1,aL=(-.24,.42),aR=(.24,.42),hs=(.94,1.12)))],t,80);pr['ph']=t*16;pr['rot']=.35*math.sin(t*8)
            else: k=t-hit_;pr=act([(39,dict(eye='squeeze',mouth='grit',legs='sit',aL=(-.24,.06),aR=(.24,.06))),(39.72,dict(eye='wide',mouth='flat',look=(.8,0),turn=.4)),(39.95,dict(eye='half',mouth='smile',look=(0,0),turn=0,aR=(.22,.40),pink=.8))],t,81);pr['sq']=1-.5*math.exp(-8*k)*math.cos(k*24)
            pr['t']=t;mp((112.92,2.2,max(0,z)),pr,1,1.5)
        if t>=40.2:
            pr=act([(0,dict(gorra=1,camiseta='#4a7a52',eye='n',mouth='smile',legs='wide',turn=-.3,aL=(-.17,.05),aR=(.17,.05))),(40.75,dict(eye='happy',mouth='grin',aR=(.14,.45),bR=-.1,armsfront=1)),(41.5,dict(eye='sly',mouth='smirk',aR=(.24,.40),look=(-.9,.2),turn=-.5,armsfront=0,one=1,bh=1)),(41.95,dict(pR='bot',eye='happy',mouth='laugh'))],t,82);pr['t']=t;mp((115.0,2.5,0),pr,1,1.45)
            ap(('agt',(113.45,2.7,0),act([(0,dict(eye='happy',mouth='smile',aL=(-.09,.24),aR=(-.03,.24),armsfront=1)),(41.95,dict(eye='half',mouth='flat',look=(.9,-.3),turn=.6,aL=(-.17,.05),aR=(.17,.05)))],t,83),1,AG))
    return A
LUZ={ # bloque: (tipo, pos, objetivo, tamano, energia, color)
'noche':[('A',(-.7,2.6,3.15),(-.7,2.8,0),2.6,162,'#8fb4ff'),('A',(-.7,6.6,3.15),(-.7,6.4,0),2.0,114,'#8fb4ff'),('A',(3.4,5.2,3.15),(3.4,5.4,0),2.6,175,'#7fa6ff'),('A',(-.7,-1.6,2.4),(-.7,4,1.0),2.2,121,'#ffd0a0'),('P',(-1.05,7.7,2.6),None,.25,38,'#ff4a78'),('A',(4.6,10.4,2.75),(4.6,10.8,0),1.6,62,'#a8d8ff'),('A',(3.3,.6,2.6),(3.4,6,1),1.8,81,'#ffc890')],
'calle':[('S',(-12,195.5,6.3),(-12,200,0),2.2,2600,'#ffc070'),('S',(2.5,195.6,6.3),(1.5,202,0),2.2,3600,'#ffc070'),('S',(15,195.5,6.3),(14,200,0),2.2,2600,'#ffc070'),('A',(0,203.4,2.7),(0,206,1.2),4,150,'#ffb870'),('P',(0,205.2,4.3),None,.3,110,'#ff5a68'),('P',(-9.6,205.2,4.3),None,.3,90,'#ff9a4a'),('P',(9.6,205.2,4.3),None,.3,90,'#6ac8ff'),('A',(-1,200.5,7.4),(-1,207,4.9),2,130,'#bcd0ff'),('P',(-.4,204.2,5.3),None,.3,70,'#a8c0ff')],
'alba':[('A',(4.6,10.4,2.75),(4.6,10.9,0),1.8,95,'#fff2dc'),('A',(3.6,7.0,2.7),(4.3,11,.8),1.4,120,'#ffd9a0'),('A',(3.4,5.0,3.15),(3.4,5,0),2.6,160,'#fff0d8')],
'refu':[('A',(95.4,1.0,3.1),(95.4,2.6,0),2.6,266,'#fff1d8'),('A',(100.2,.6,3.1),(100.2,3.5,.8),3,322,'#fff4e2'),('A',(105.8,.4,3.1),(105.8,2.8,.6),3,336,'#fff1d8'),('A',(110.4,.2,3.1),(110.4,2.8,.6),3,336,'#fff4e2'),('A',(114.6,.4,3.1),(114.4,3.4,.8),2.6,308,'#ffeccc'),('A',(93.0,1.5,2.4),(96,3,.4),1.2,60,'#ffc987')],
'dojo':[('A',(198.6,.2,3.5),(199.6,2.4,0),2.6,260,'#ffe2b4'),('A',(202.4,.4,3.5),(200.6,2.6,.4),2,150,'#ffd39a'),('A',(200,4.7,2.4),(200,1,.3),3,70,'#fff0d0')],
'dmv':[('A',(298.4,.6,3.1),(298.4,3.2,0),2.6,300,'#fff8ea'),('A',(303.6,.4,3.1),(304.0,2.8,0),2.4,300,'#fff8ea'),('A',(300.8,3.8,3.1),(300.8,4.8,0),2.4,150,'#fff4e0')]}
SETDE=dict(A='tienda',B='calle',C='tienda',D='tienda',E='tienda',F='refugio',G='dojo',H='dmv',I='refugio')
class Stage:
    def __init__(s,st=7):
        global mundo_W
        s.st=st;s.sc=bpy.context.scene;s.W=mundo_W=mundo.build();s.pool=[];s.fx=[];s.block=None;s.mkfx();s.luces();s.fog=fog_all();s.trash=[]
    def mkfx(s):
        import cv2
        ims=[]
        for k in range(3):
            n=256;Y,X=np.mgrid[0:n,0:n]/n-.5;r=np.hypot(X,Y);nz=kit.fbm(X*5+9*k,Y*5+3,4,k);a=np.clip((.40+.26*(nz-.5)*2-r)*5.5,0,1) if k<2 else np.clip(1-r*2,0,1)**2.2
            sh=np.clip(.80+.5*(-Y*1.0-X*.5)+(nz-.5)*.5,0,1) if k<2 else np.ones_like(r);im=bpy.data.images.new('fx%d'%k,n,n,alpha=True);im.pixels.foreach_set(np.dstack([sh,sh,sh,a])[::-1].astype('f').ravel());im.pack();ims.append(im)
        me=[]
        for k,im in enumerate(ims):
            m=bpy.data.materials.new('card_fx%d'%k);n=N(m);tx=n('ShaderNodeTexImage');tx.image=im;oi=n('ShaderNodeObjectInfo');e=n('ShaderNodeEmission',{'Color':n.mix(1,oi.outputs['Color'],tx.outputs[0],'MULTIPLY')})
            n('ShaderNodeOutputMaterial',{'Surface':n('ShaderNodeMixShader',{0:n.ma('MULTIPLY',tx.outputs[1],oi.outputs['Alpha']),1:n('ShaderNodeBsdfTransparent').outputs[0],2:e.outputs[0]}).outputs[0]})
            q=bpy.data.meshes.new('fxq%d'%k);q.from_pydata([(-.5,0,-.5),(.5,0,-.5),(.5,0,.5),(-.5,0,.5)],[],[(0,1,2,3)]);uv=q.uv_layers.new();uv.data.foreach_set('uv',[0,0,1,0,1,1,0,1]);q.materials.append(m);me.append(q)
        s.fxm=me
        for i in range(190):
            o=bpy.data.objects.new('fx',me[0]);s.sc.collection.objects.link(o);o.visible_shadow=False;o.visible_diffuse=False;o.hide_render=True;s.fx.append(o)
    def card(s,i):
        while len(s.pool)<=i:
            r=[]
            for sh in(0,1):
                me=bpy.data.meshes.new('c');me.from_pydata([(-.85,0,-.10),(.85,0,-.10),(.85,0,1.52),(-.85,0,1.52)],[],[(0,1,2,3)]);uv=me.uv_layers.new();uv.data.foreach_set('uv',[0,0,1,0,1,1,0,1]);o=bpy.data.objects.new('card',me);s.sc.collection.objects.link(o);r.append(o)
            m=bpy.data.materials.new('card');n=N(m);tx=n('ShaderNodeTexImage',name='T');em=n('ShaderNodeEmission',{'Color':n.mix(1,tx.outputs[0],(1,1,1,1),'MULTIPLY')},name='E')
            tn=[q for q in m.node_tree.nodes if q.type=='MIX'][0];tn.name='TINT';n('ShaderNodeOutputMaterial',{'Surface':n('ShaderNodeMixShader',{0:tx.outputs[1],1:n('ShaderNodeBsdfTransparent').outputs[0],2:em.outputs[0]}).outputs[0]})
            for o in r:o.data.materials.append(m)
            a,b=r;a.visible_shadow=False;a.visible_diffuse=False;b.visible_camera=False;b.visible_diffuse=False;b.visible_glossy=False;b.visible_transmission=False;s.pool.append((a,b,m))
        return s.pool[i]
    def luces(s):
        s.lz={}
        for k,Q in LUZ.items():
            s.lz[k]=[]
            for i,(ty,p,q,sz,e,c) in enumerate(Q):
                l=bpy.data.lights.new('l%s%d'%(k,i),dict(A='AREA',P='POINT',S='SPOT')[ty]);l.energy=e;l.color=hexc(c)[:3]
                if ty=='A': l.size=sz
                elif ty=='S': l.spot_size=sz;l.spot_blend=.6;l.shadow_soft_size=.15
                else: l.shadow_soft_size=sz
                o=bpy.data.objects.new(l.name,l);o.location=p;s.sc.collection.objects.link(o);o.visible_glossy=ty!='A' or True;s.lz[k].append(o)
                if q: o.rotation_euler=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler()
        l=bpy.data.lights.new('linterna','SPOT');l.energy=420;l.color=(1,.93,.72);l.spot_size=.62;l.spot_blend=.35;l.shadow_soft_size=.04;s.lin=bpy.data.objects.new('linterna',l);s.sc.collection.objects.link(s.lin)
        m=bpy.data.materials.new('card_cono');n=N(m);z=n('ShaderNodeSeparateXYZ',{0:n('ShaderNodeTexCoord').outputs['Object']}).outputs[2];fa=n.ma('MULTIPLY',n.ma('POWER',n.ma('ADD',1,n.ma('MULTIPLY',z,.30),clamp=True),2),.055)
        n('ShaderNodeOutputMaterial',{'Surface':n('ShaderNodeMixShader',{0:fa,1:n('ShaderNodeBsdfTransparent').outputs[0],2:n('ShaderNodeEmission',{'Color':(1,.94,.70,1),'Strength':1.1}).outputs[0]}).outputs[0]})
        me=bpy.data.meshes.new('cono');k=28;v=[(.035*math.cos(2*pi*i/k),.035*math.sin(2*pi*i/k),0) for i in range(k)]+[(.95*math.cos(2*pi*i/k),.95*math.sin(2*pi*i/k),-3.3) for i in range(k)];me.from_pydata(v,[],[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]);me.materials.append(m);s.cono=bpy.data.objects.new('cono',me);s.sc.collection.objects.link(s.cono);s.cono.visible_shadow=False;s.cono.visible_diffuse=False;s.cono.visible_glossy=False
    def set_block(s,b):
        if s.block==b:return
        s.block=b;s.mood=mo=BL[b][2];o=mats.MOOD['night'];L=set_world(s.sc,'night' if mo in('noche','calle') else 'day');SU=bpy.data.objects['SUN']
        SU.data.energy=.35 if mo=='calle' else 0.0;SU.data.color=(.6,.72,1);s.sun=V((-.35,-.7,.62)).normalized();SU.rotation_euler=s.sun.to_track_quat('Z','Y').to_euler()
        s.tint=TN[mo];s.fog.nodes['E'].inputs[0].default_value=hexc('#26365c');s.fog.nodes['D'].outputs[0].default_value=1/260 if mo=='calle' else 1e-6
        for n_,q in s.W['sets'].items():
            for x in q: x.hide_render=n_!=SETDE[b]
        for k,q in s.lz.items():
            for x in q: x.hide_render=k!=mo
        for x in s.W['bot']: x[0]['z0']=x[0].get('z0',x[0].location.z);x[0]['x0']=x[0].get('x0',x[0].location.x)
    def cosas(s,b,t):
        W=s.W;far=(0,-60,0);hid=lambda o,v:setattr(o,'hide_render',not v)
        if SETDE[b]=='tienda':
            des=b!='C';pl=W['placa'];hx,hy,hz_=W['hoyo']
            if b!='C': pl.location=(hx+.9,hy-1.5,.06);pl.rotation_euler=(.06,.04,.7)
            elif t<10.38: sh=max(0,t-9.75);pl.location=(hx,hy,hz_+.012*math.sin(t*60)*min(1,sh*3));pl.rotation_euler=(.02*math.sin(t*47)*min(1,sh*3),0,0)
            else: u=t-10.38;z=hz_-4.9*u*u;pl.location=(hx+.55*min(u,.8),hy-1.2*min(u,.8),max(.06,z));pl.rotation_euler=(2.6*min(u,.79),1.1*min(u,.79),.4*min(u,.79)) if z>.06 else (.06,.04,.7)
            u=9 if des else max(0,t-12.92)
            for k,(o,p0) in enumerate(W['caja']):
                vx,vy,vz=((-1.5,-.9,2.6),(.3,-1.7,2.9),(1.6,-.7,2.4),(-1.1,.7,3.2),(1.2,.6,3.0),(.9,1.2,3.8))[k];T_=(vz+math.sqrt(vz*vz+19.6*p0[2]))/9.8;w=min(u,T_);o.location=(p0[0]+vx*w*.75,p0[1]+vy*w*.75,max(0,p0[2]+vz*w-4.9*w*w));q=w/T_;o.rotation_euler=(0,0,.05*(k%3-1)+vx*q*.8) if u>=T_ else (vy*2*math.sin(pi*q)*.5,vx*math.sin(pi*q)*.6,vx*q*.8+.05*(k%3-1))
            for k,o in enumerate(W['pil']):
                r=RR[k];a=r[0]*2*pi;v=1.1+2.0*r[1];vz=2.6+3.2*r[2];z0=.55;T_=(vz+math.sqrt(vz*vz+19.6*z0))/9.8
                if u<=0: o.location=far;continue
                w=min(u,T_);sl=max(0,min(u-T_,.4))*.5;d_=v*(w+sl);x=HX+math.cos(a)*d_;y=HY-.1+math.sin(a)*d_*.9;x=min(max(x,-2.35),.95);o.location=(x,y,max(.045,z0+vz*w-4.9*w*w));o.rotation_euler=(pi/2,0,a*3) if u>=T_ else (pi/2+w*9*(r[3]-.3),w*7,a*3)
            for o,r in W['bot']:
                x,z=o['x0'],o['z0']
                if -2.8<x<-2.5 and .75<z<1.75 and 2.3<o.location.y<5.75:
                    tc=tcae(o.location.y)+.05*r;u=9 if des else t-tc
                    if u<=0: o.location.x=x;o.location.z=z;o.rotation_euler=(0,0,r*6);o.hide_render=False
                    else:
                        zz=z+.6*u-4.9*u*u;o.hide_render=zz<.03
                        if zz>=.03: o.location.x=x+(1.0+r)*u;o.location.z=zz;o.rotation_euler=(u*7*(r-.5),u*8,r*6)
            for o in W['lio']: hid(o,b!='C' or t>15.5)
            for o in W['cinta']: hid(o,b=='A')
            W['pbano'].rotation_euler=(0,0,pi*.95)
        if b=='B': hid(W['closed'][0],t<8.22);hid(W['closed'][1],t>=8.22 and not(8.30<t<8.38))
        if SETDE[b]=='refugio':
            u=t-38.62;p=W['placa2'];X,Y,Z=W['hoyo2']
            if u<0: p.location=(X,Y,Z);p.rotation_euler=(0,0,0)
            else: z=Z-4.9*u*u;p.location=(X-.75*min(u,.8),Y-.5*min(u,.8),max(.06,z));p.rotation_euler=(2*min(u,.8),1.4*min(u,.8),0) if z>.06 else (0,.05,.5)
            z=3.4*(1-min(1,max(0,(t-23.12)/.20))**2) if t<23.85 else 3.4*es(23.85,24.12,t);W['barr'].location=(95.4,1.45,z+(.06*math.exp(-14*(t-23.32))*abs(math.sin(50*(t-23.32))) if 23.32<t<23.85 else 0));hid(W['barr'],b=='F' and z<3.2)
            k=back(31.95,32.25,t);W['movil'].location=(102.4,1.5,1.5-2.6*(1-k)) if b=='I' and t<34.2 else far;W['movil'].rotation_euler=(.0,.05*math.sin(t*2.2)+.04*math.sin(t*37)*math.exp(-5*abs(t-32.7)),.14*math.sin(t*1.5));W['movil'].scale=(1,)*3
            tx='VIRAL!' if t>32.72 else '';W['likes'].data.body=tx;W['likes'].scale=(1+.25*math.exp(-7*max(0,t-32.72))*abs(math.cos(18*(t-32.72))),)*3 if t>32.72 else (.01,)*3
            k=es(33.95,34.12,t);g=W['teeG'];g.location=(105.75,1.35,3.4-1.95*back(33.92,34.22,t)) if b=='I' and 33.8<t<36 else (105.8,1.2,-50);g.rotation_euler=(0,.05*math.sin(t*2.6),.05*math.sin(t*1.9))
            v=int(250000*es(35.5,37.15,t));c=W['cifra'];c.data.body='${:,}'.format(v)+('+' if v>=250000 else '');c.data.size=.50;q=1+.22*math.exp(-6*max(0,t-37.15))*abs(math.cos(16*(t-37.15))) if t>37.15 else 1;c.scale=(q,)*3;c.location=(110.3,1.9,2.42) if b=='I' and 35.2<t<38.95 else far
            for k,o in enumerate(W['bill']):
                r=RR[k];t0=36.35+1.7*r[0];u=t-t0
                if b!='I' or u<0 or t>39.2: o.location=far;continue
                x=110.3+(r[1]*2-1)*1.9;y=2.1+2.2*r[2];z=max(.02+.10*r[4]*max(0,1-abs(x-110.3)),3.3-1.55*u);o.location=(x+(.18*math.sin(u*4+r[3]*6) if z>.15 else .1*r[3]),y,z);o.rotation_euler=(.7*math.sin(u*5+r[4]*6),.7*math.cos(u*4+r[5]*6),r[6]*6+u) if z>.15 else (.1*r[3],.1*r[4],r[6]*6)
        if b=='G':
            u=t-28.28
            for k,o in enumerate(W['tabla']):
                sg=-1 if k==0 else 1
                if u<0: o.location=(200.60,1.55,1.02);o.rotation_euler=(0,.0,.12)
                else: o.location=(200.60+sg*(.5+1.6*u)*min(1,u*6)*.9,1.55+(1.6 if k==0 else -.8)*u,max(.05,1.02+1.6*u-4.9*u*u));o.rotation_euler=(u*5,sg*9*min(u,.75),.12+u*3) if 1.02+1.6*u-4.9*u*u>.05 else (pi/2,0,sg*.7)
        if b=='H': W['turno'].data.body='NOW SERVING 0004'
        lk=b=='A';s.lin.hide_render=s.cono.hide_render=not lk
        if lk:
            if t<1.9: q=es(.3,1.7,t);a=V((3.0+.45*q+.42,5.75+1.5*q,1.02));K=[(-1,4.5,4.0,0),(.35,4.6,4.6,0),(.8,4.6,5.8,0),(1.3,4.1,8.4,.9),(2,4.2,9,.9)]
            else: a=V((3.95 if t>3.5 else 4.0,10.2 if t>3.5 else 8.4,1.02));K=[(1.9,3.2,10.6,.1),(2.4,5.4,11.4,.3),(2.85,5.6,11.6,.9),(3.3,3.2,11.9,1.0),(3.9,2.95,11.6,.6),(4.2,5.6,12.2,1.0),(4.52,4.72,10.95,.25),(9,4.72,10.95,.25)]
            f=lambda i:float(np.interp(t,[k[0] for k in K],[k[i] for k in K]));q=V((f(1),f(2),f(3)));e=(q-a).to_track_quat('-Z','Y').to_euler()
            for o in(s.lin,s.cono): o.location=a;o.rotation_euler=e
            s.cono.hide_render=t>1.75
    def update(s,b,t,res=(1080,1920)):
        s.set_block(b);p,d,fov=cam_at(b,t)
        cam=s.sc.camera;cam.location=p;cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler();cam.data.angle=math.radians(fov);s.cosas(b,t)
        A=actors(b,t);pf=res[1]/2/math.tan(math.radians(fov)/2);i=-1
        f=V((d.x,d.y,0)).normalized();rgt=V((f.y,-f.x,0))
        for lk,pos,par,fl,hm in A:
            v=V(pos)+V((0,0,hm*.6))-p;dep=v.dot(d)
            if dep<.35: continue
            if abs(v.dot(rgt))>dep*math.tan(math.radians(fov)/2)*res[0]/res[1]*1.05+1.7*hm*.6: continue
            yw=math.atan2(p.y-pos[1],p.x-pos[0])+pi/2 if dep>1.5 else math.atan2(-f.y,-f.x)+pi/2;cr_=V((math.cos(yw),math.sin(yw),0));cn=V((math.sin(yw),-math.cos(yw),0));tilt=-min(.55,max(0,-d.z-.12)*.9)
            for wk_,lk_ in(('WL','AL'),('WR','AR'),('WFL','FL'),('WFR','FR')):
                if par.get(wk_) is not None:
                    q=V(par[wk_]);dv=q-p;den=dv.dot(cn);hp=p+dv*((V(pos)-p).dot(cn)/den) if abs(den)>1e-3 else q;hp-=V(pos);ax_=hp.dot(cr_)/hm;az_=hp.z/hm
                    if par.get('grip') and lk_ in('AL','AR'): sg=(-1 if lk_=='AL' else 1);ax_=sg*min(.33,max(.228,sg*ax_));az_=min(1.02,max(.70,az_))
                    par[lk_]=(ax_,az_)
            i+=1;a,c,m=s.card(i);S=int(min(1250,max(70,pf*hm/dep*1.08))/32+1)*32
            im=fauna.draw_sploot(par,S,fl) if lk=='SPL' else fauna.draw_ani(lk,par,S,fl) if lk in fauna.ESP else chars.draw(lk,par,S,fl);s.nimg=getattr(s,'nimg',0)+1;Z=bpy.data.images.new('t%d'%s.nimg,im.shape[1],im.shape[0],alpha=True);Z.pixels.foreach_set((im[::-1].astype('f')/255).ravel());Z.update()
            T_=m.node_tree.nodes['T'];old=T_.image;T_.image=Z;m.node_tree.update_tag();m.update_tag()
            kk=par.get('tint') or s.tint;ex=1.0
            tn=m.node_tree.nodes['TINT'];tn.inputs[7].default_value=(kk[0],kk[1],kk[2],1)
            for o in(a,c): o.location=pos;o.scale=(hm,)*3;o.hide_render=False
            yaw=yw
            a.rotation_euler=(tilt,0,yaw);sa=math.atan2(s.sun.y,s.sun.x)+pi/2;df=(sa-yaw+pi)%(2*pi)-pi
            c.rotation_euler=(0,0,sa+(pi if abs(df)>pi/2 else 0))
        for a,c,m in s.pool[i+1:]: a.hide_render=c.hide_render=True
        s.air(b,t,p,d)
    def air(s,b,t,p,d):
        out=[];du=(.80,.80,.86) if s.mood in('noche','calle') else (1,.96,.88);AM=(1.0,.62,.22)
        def puff(pos,sz,col,a,k=0): out.append((pos,sz,col,a,k))
        def burst(t0,c,n,spd,sz,life=.9,col=du,al=.75,up=.8,sd=0,k=None):
            u=t-t0
            if not 0<=u<life:return
            r=random.Random(sd+int(t0*100))
            for i in range(n): a=2*pi*(i+r.random()*.6)/n;v=spd*(.6+.6*r.random());q=1-math.exp(-3.2*u);puff((c[0]+math.cos(a)*v*q,c[1]+math.sin(a)*v*q,c[2]+.15+up*q*r.random()),sz*(.5+1.1*q)*(.7+.6*r.random()),col,al*(1-u/life)**1.3,i%2 if k is None else k)
        def gotas(t0,c,n,spd,up,col=AM,sz=.05,life=.8,sd=0):
            u=t-t0
            if not 0<=u<life:return
            r=random.Random(sd+int(t0*100))
            for i in range(n):
                a=2*pi*r.random();v=spd*r.random();z=c[2]+up*(.4+.8*r.random())*u-4.9*u*u
                if z>.02: puff((c[0]+math.cos(a)*v*u,c[1]+math.sin(a)*v*u,z),sz*(.5+r.random()),col,.95,2 if i%3 else 1)
        for i in range(16):
            v=V((RR[i][0]*8-4,RR[i][1]*8-4,RR[i][2]*4-2));c=V(((v.x+t*.10-p.x)%8-4,(v.y+t*.07-p.y)%8-4,(v.z+.12*math.sin(t+i)-p.z)%4-2));w=p+c
            if w.z>.05: puff(w,.014,(1.0,.95,.8),.5,2)
        if b=='C':
            burst(10.38,(HX,HY,3.0),14,1.3,.6,.75,up=-.8,al=.55);burst(11.18,(HX+.45,HY-1.0,0),12,1.3,.6,.8)
            if 10.38<t<11.6:
                for i in range(26): u=t-10.38-.02*i;z=3.2-4.9*u*u*.8;u>0 and z>0 and puff((HX+RN[i][0]*.3,HY+RN[i][1]*.25,z),.05+.05*RR[i][3],(.9,.88,.84),.95,1)
            burst(12.92,(HX,HY-.1,.1),18,2.6,.7,.55,al=.6);gotas(12.92,(HX,HY-.2,.6),46,3.0,5.5);gotas(12.96,(HX,HY-.2,.6),30,2.6,4.4,(.85,.95,1.1),.045)
            if 14.2<t<16.3:
                for k in range(10): y=5.5-.33*k;t0=tcae(y)+.46;gotas(t0,(-2.1,y,.05),12,1.6,2.8,sd=k);burst(t0,(-2.1,y,0),5,.8,.4,.5,sd=k)
            if t>15.6:
                for k in range(6): gotas(15.70+.27*k,(-.72+.12*(-1)**k,3.05,.92),9,.8,2.2,sz=.035,sd=k)
        if b=='D':
            burst(19.42,(4.7,11.1,0),10,1.3,.4,.45,al=.45)
            if t<18.9:
                for i in range(6): u=(t*1.3+i/6)%1;pr=V((4.1,9.2,1.0));puff((pr.x+.3*math.sin(i*2+t),pr.y,.9+.5*u),.10+.05*u,(1.0,.75,.9),.25*(1-u),2)
        if b=='E': burst(21.75,(4.25,10.4,0),8,.8,.4,.5,al=.45)
        if b=='F':
            burst(23.32,(95.4,1.4,0),16,1.8,.6,.6,al=.7);burst(24.12,(95.4,2.2,.4),8,.9,.3,.35,al=.4)
        if b=='G':
            burst(28.28,(200.6,1.5,1.0),14,1.5,.5,.5,al=.8);gotas(28.28,(200.6,1.5,1.0),30,3.0,3.5,(.95,.78,.5),.05,.9);burst(28.56,(199.9,1.6,0),10,1.0,.45,.5,al=.6)
            if 27.72<t<28.28:
                for i in range(8): puff((198.7+(t-27.72)*2.2-.10*i,1.62,.75+.06*(i%3)),.30-.025*i,(1,.97,.9),.35,i%2)
        if b=='H':
            if 30.2<t<30.9: [puff((300.3+.33*i,2.05,.12+.1*(i%2)),.45,(.95,.95,.92),.5*(1-(t-30.2)/.7),i%2) for i in range(9)]
            if t>30.95:
                for k in range(5): gotas(30.95+.18*k,(304.15,2.25,.85),7,.8,1.6,(1.0,.78,.25),.04,.6,sd=k)
        if b=='I':
            burst(31.98,(102.4,1.4,.2),12,1.4,.6,.6,al=.6)
            if 32.3<t<34:
                for i in range(20): u=((t-32.3)*.9+RR[i][0])%1;puff((102.4+(RR[i][1]*2-1)*1.1,1.2,.5+2.2*u),.09+.05*RR[i][2],(1.0,.22,.35),.9*(1-u),2)
            burst(34.18,(105.75,1.3,.5),12,1.2,.5,.5,al=.5)
            if 34.2<t<35.2: [puff((106.6+1.0*RR[i][0],.8,.3+1.3*RR[i][1]),.10*abs(math.sin(t*6+i*2)),(1.3,1.25,.9),.95,2) for i in range(12)]
            if 37.1<t<38.7: [puff((108.9+2.8*RR[i][0],1.8,.6+2.3*RR[i][1]),.13*abs(math.sin(t*5+i*2)),(1.4,1.2,.6),.95,2) for i in range(22)]
            burst(38.62,(112.92,2.2,3.0),12,1.0,.7,1.0,up=-.6,al=.6);burst(39.52,(112.92,2.3,0),12,1.8,.45,.42,al=.55)
            if t>40.6: [puff((113.3+1.9*RR[i][0],4.2,1.0+2.1*RR[i][1]),.12*abs(math.sin(t*4+i*2)),(1.4,1.2,.7),.9,2) for i in range(16)]
        ro=d.to_track_quat('-Z','Y')@Euler((-pi/2,0,0)).to_quaternion();ro=ro.to_euler();out=[o for o in out if (V(o[0])-p).dot(d)>.4][:len(s.fx)]
        for o,(pos,sz,col,a,k) in zip(s.fx,out): o.data=s.fxm[k];o.location=pos;o.scale=(sz,)*3;o.rotation_euler=ro;o.color=(*col,cl(a));o.hide_render=False
        for o in s.fx[len(out):]: o.hide_render=True
