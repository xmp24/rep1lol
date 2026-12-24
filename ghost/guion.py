import bpy,math,random,numpy as np
from mathutils import Vector as V, Matrix, Euler
import kit,mundo,world2,chars,mats
from mundo import P,hz,H,NR
from mats import *
from mats2 import set_world
pi=math.pi;FPS=30;TEND=44.9;FR=1347
BL=dict(A=(0,4.80,'gold'),B=(4.70,17.72,'day'),C=(17.62,22.62,'day'),D=(22.52,35.70,'day'),E=(35.60,37.50,'day'),F=(37.40,TEND,'gold'))
def fr(b): a,z=BL[b][:2];return int(math.floor(a*30+1e-6)),FR if b=='F' else int(math.ceil(z*30-1e-6))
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
def xA(t): return 5-5.6*t
def nap_run(t):
    """carrera hasta el carruaje en el bloque D"""
    u=max(0,t-32.95);s=min(u,2.02);x=-6-(7.45*s if u>.25 else 7.45*s*s/.5+0)+(0 if u>.25 else 0)
    if u>.25: x=-6-7.45*(s-.125)
    y=-2.75*es(.2,1.7,u);z=0
    if t>34.72: q=cl((t-34.72)/.42);x=x*(1-es(0,1,q))+(CARX)*es(0,1,q);y=y*(1-es(0,1,q))+(CARY-.35)*es(0,1,q);z=.55*math.sin(pi*min(1,q*.75))+.50*es(.3,1,q)
    return x,y,z
def carF(t): return -34-7.8*(t-39.6) if t>39.0 else -34-7.8*(-.6)
def N_(t,dx,dy,z,tx=0,ty=0,tz=1.25,f=58,fn=None): q=(xA(t),0,0) if fn is None else fn(t);return (t,(q[0]+dx,q[1]+dy,z),(q[0]+tx,q[1]+ty,tz),f)
c3=lambda t:(carF(t),CARY,0)
CAM=dict(
A=[N_(-.1,-2.3,-.55,1.05,tz=1.35,f=60),N_(.7,-2.6,-.7,.95,tz=1.32,f=60),N_(1.5,-3.3,-1.1,.85,tz=1.25,f=60),N_(2.1,-4.2,-2.4,1.25,tx=.2,ty=.7,tz=1.25,f=58),N_(2.7,-4.4,-2.7,1.35,tx=.2,ty=1.0,tz=1.25,f=57),N_(3.25,-4.6,-2.4,1.5,tx=.4,ty=.4,tz=1.2,f=58),N_(3.75,-5.6,-1.7,2.7,tx=1.6,tz=.8,f=62),N_(4.3,-6.6,-1.5,3.7,tx=3.6,tz=.5,f=64),N_(4.95,-7.4,-1.3,4.3,tx=4.4,tz=.3,f=64)],
B=[(4.6,(15.5,15,8.2),(21.5,60,8.0),60),(5.05,(14.0,12.5,7.2),(20.5,60,7.6),60),(5.5,(3.5,4.2,3.6),(-2.5,12.5,2.4),58),(5.8,(-5.2,.9,1.95),(-5.55,8.0,1.30),56),(6.35,(-5.2,1.7,1.7),(-5.35,7.5,1.32),52),(6.8,(-1.7,2.1,1.5),(-1.35,6.2,1.36),48),(7.75,(-1.1,2.4,1.5),(-1.18,6.2,1.36),45),(8.35,(8.6,-3.0,1.5),(16.0,-1.8,1.5),52),(8.85,(12.4,-4.4,1.5),(16.4,-1.6,1.6),52),(9.85,(9.6,-7.4,3.2),(17.0,.6,1.6),56),
 (10.3,(13.2,-2.4,1.25),(16.4,.2,1.35),52),(11.1,(12.9,-2.2,1.05),(16.2,.2,1.1),54),(11.5,(-4.4,-3.9,1.5),(-5.62,0,1.32),46),(12.6,(-4.7,-3.4,1.42),(-5.70,0,1.34),43),(13.05,(2.8,-3.0,1.35),(11.5,.4,.45),50),(13.55,(4.6,-2.2,.80),(10.5,.1,.42),46),(14.35,(5.75,-1.55,.52),(7.35,-.55,.40),42),
 (14.72,(4.2,-1.2,.80),(8.5,.0,.20),50),(15.02,(1.5,-.9,1.05),(6.0,.1,.10),52),(15.3,(-1.1,-1.3,1.15),(3.6,.2,.15),54),(15.62,(-3.4,-3.2,1.2),(-5.5,0,1.30),52),(16.0,(-3.6,-2.6,1.35),(-5.9,0,1.42),44),(16.4,(-1.5,2.5,1.5),(-1.25,6.2,1.45),46),(17.9,(-1.15,3.2,1.5),(-1.15,6.2,1.45),40)],
C=[(17.5,(58.9,-47.8,1.5),(59.2,-41,.70),47),(18.3,(59.3,-47.5,1.35),(60.2,-41,.60),46),(19.1,(59.6,-46.6,1.2),(60.8,-41,.62),47),(19.8,(59.0,-43.6,.70),(59.6,-41.0,.36),46),(20.8,(59.5,-43.4,.62),(60.1,-41.0,.36),42),(21.25,(60.1,-43.4,1.75),(60.3,-39.6,.62),50),(22.75,(60.4,-43.1,1.65),(60.75,-39.6,.66),48)],
D=[(22.4,(.9,-.55,.55),(-6,0,.95),46),(23.3,(.3,-.45,.55),(-6,0,.98),44),(24.3,(-1.2,-.35,.62),(-6,0,1.02),40),(25.15,(-1.7,-.35,.70),(-6,0,1.08),36),(25.5,(-4.3,-3.1,1.05),(-5.95,0,1.12),50),(26.6,(-4.8,-2.9,1.15),(-6.0,0,1.15),47),(27.0,(-2.4,-1.7,2.3),(-1.5,4.4,1.25),54),(28.65,(-1.0,-1.3,2.15),(-.9,4.4,1.2),52),(29.15,(-2.6,-8.8,15),(-3.6,.0,0),58),(29.9,(-4.6,-6.0,19.5),(-4.9,.0,0),56),(31.05,(-5.3,-5.0,18.5),(-5.5,.0,0),54),
 (31.5,(-5.3,-3.2,1.55),(-6,0,1.40),44),(32.75,(-5.5,-2.8,1.50),(-6,0,1.42),38),N_(33.25,-2.9,-2.8,1.15,tz=1.12,f=48,fn=nap_run),N_(33.7,-3.3,-2.9,1.15,tx=.35,tz=1.05,f=50,fn=nap_run),N_(34.2,-3.2,-3.8,1.3,tx=.1,tz=1.1,f=52,fn=nap_run),(34.75,(-21.6,-8.0,1.7),(-20.9,-1.6,1.45),56),(35.25,(-21.8,-7.9,1.65),(-21.3,-1.5,1.55),54),(35.85,(-21.9,-7.6,1.6),(-21.4,-1.5,1.6),52)],
E=[(35.5,(-.35,-303.0,1.30),(-.42,-299.5,1.25),46),(36.2,(-.25,-303.0,1.30),(-.35,-299.5,1.22),46),(36.65,(.22,-303.05,1.28),(.22,-299.5,1.15),49),(37.6,(.16,-302.75,1.28),(.12,-299.5,1.18),48)],
F=[(37.3,(-7.0,3.0,1.85),(-8.3,8.0,1.2),52),(38.4,(-7.9,3.6,1.65),(-8.75,8.0,1.24),48),(39.5,(-8.3,3.9,1.55),(-8.95,8.0,1.27),44),N_(40.05,-3.6,-8.6,1.9,tx=-.9,tz=1.6,f=56,fn=c3),N_(40.6,-4.6,-8.0,1.6,tx=-1.0,tz=1.6,f=55,fn=c3),N_(41.15,-5.2,-7.6,1.5,tx=-1.1,tz=1.6,f=54,fn=c3),(41.6,(-29.4,-2.0,.50),(-32.0,-1.45,.60),46),(42.6,(-29.7,-1.9,.46),(-32.0,-1.45,.62),42),(43.4,(-28.6,-2.2,1.15),(-33.0,-1.4,.60),48),(44.3,(-26.4,-2.9,2.7),(-35.0,-1.3,.7),54),(45.0,(-25.6,-3.1,3.2),(-36,-1.3,.8),55)])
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
def actors(b,t):
    A=[];ap=A.append
    if b=='A':
        x=xA(t);pr=act([(0,dict(legs='run',lean=-.10,eye='bulge',mouth='scream',blue=.75,bulge=.8,hs=(.93,1.14),sweat=2,aL=(-.25,.46),aR=(.25,.40),bL=.06,bR=-.06,hatup=.03)),(.95,dict(eye='squeeze',mouth='rage',red=.85,blue=0,hs=(1.05,.96),aL=(-.27,.34),aR=(.24,.50))),(1.75,dict(eye='wide',mouth='O',red=.2,blue=.35,look=(.8,.1),turn=.5,hs=(1,1))),(2.35,dict(eye='n',mouth='flat',look=(.9,.1),turn=.6,blue=0,aR=(.26,.36),tilt=.08)),(2.95,dict(eye='half',mouth='wob',look=(-.6,.3),turn=-.3)),(3.45,dict(eye='bulge',mouth='scream',blue=.95,bulge=1,hs=(.90,1.18),turn=.2,look=(.5,.2),hatup=.10,hatr=.12))],t,3)
        pr['ph']=-(t*13.5);pr['dy']=.05*abs(math.sin(t*13.5));sw=math.sin(t*13.5);pr['aL']=(pr['aL'][0],pr['aL'][1]+.05*sw);pr['aR']=(pr['aR'][0],pr['aR'][1]-.05*sw);ap(('nap',P(x,0),pr,-1,1.75))
        for i in range(9): # la fila de soldados que mira pasar
            sx=-5.4-i*1.55;c=[(0,dict(eye='n',mouth='flat',aR=(.10,.43),bR=-.12,armsfront=0,look=(.6,0))),(max(.1,(5-sx-3.0)/5.6),dict(eye='wide',mouth='o',look=(.7,0),turn=.4)),((5-sx+.6)/5.6,dict(eye=('half','wide','sly')[i%3],mouth=('tiny','O','flat')[i%3],look=(-.8,0),turn=-.5,aR=(.15,.04),bR=-.05,one=1,bh=1)),((5-sx)/5.6+1.35,dict(eye='bulge',mouth='scream',blue=.8,look=(.7,-.2),aL=(-.2,.55),aR=(.2,.55),hatup=.07,bulge=.5))]
            ap((('of2','of3')[i%2],P(sx,3.35),act(c,t,20+i),1,1.75))
    if b=='B':
        g=es(15.3,15.7,t)
        c=[(0,dict(legs='stand',eye='half',mouth='smirk',aR=(.03,.16),bR=-.09,aL=(-.16,.04),turn=-.2,pink=.5)),(5.95,dict(eye='happy',mouth='grin',tilt=.10,aL=(-.21,.30),bL=.08)),(6.5,dict(eye='sly',mouth='smirk',turn=.5,look=(.8,0),tilt=0))]
        if t<11.25: ap(('nap',P(-5.35,6.35),act(c,t,1),1,1.72))
        else:
            rc=max(0,1-(t-12.9)/.3)*(t>12.9)
            c=[(0,dict(pR='gun',aR=(.10,.225),aL=(-.01,.205),bL=.06,bR=-.05,armsfront=1,paR=.04,eye='half',mouth='smirk',turn=.6,look=(.8,0),brow=.6)),(11.75,dict(eye='squeeze',mouth='tiny',tilt=.12,hs=(1.03,.98),brow=1.1)),(12.25,dict(eye='sly',mouth='tiny',one=1,bh=.8)),(14.2,dict(eye='half',mouth='flat',tilt=0,paR=-.10)),(15.05,dict(eye='wide',mouth='flat',paR=-.35,one=0,bh=1)),(15.55,dict(eye='bulge',mouth='O',pR=None,aR=(.20,.40),aL=(-.20,.40),blue=.5,bulge=.6,hatup=.05,hs=(.95,1.1))),(15.95,dict(mouth='scream',blue=.9,aL=(-.2,.58),aR=(.2,.58),bulge=1,hs=(.92,1.16),hatup=.10))]
            ap(('nap',P(-6,0),act(c,t,2),1,1.75))
        c=[(0,dict(eye='happy',mouth='grin',pL='list',aL=(-.20,.24),bL=.07,aR=(.17,.03),pink=.4)),(6.6,dict(aR=(.20,.40),bR=.02,eye='half',mouth='smile',turn=.3,brow=.5)),(7.55,dict(eye='happy',mouth='laugh',aR=(.24,.52),pink=1,tilt=-.1)),(12,dict(eye='wide',mouth='wob',pL=None,aL=(-.17,.04),aR=(.17,.04),bh=1,pink=0,look=(.4,0),blue=.3)),(16.3,dict(eye='bulge',mouth='flat',blue=.7,sweat=2,bulge=.4,look=(-.7,0),turn=-.4)),(16.75,dict(mouth='wob',look=(.7,0),turn=.4,blue=1)),(17.15,dict(eye='squeeze',mouth='grin',aL=(-.16,.60),aR=(.16,.60),bL=.10,bR=-.10,armsfront=1,tilt=.1,blue=.2,red=.75))]
        ap(('ber',P(-1.2,6.2),act(c,t,4),1,1.78))
        for i,(lk,x,y) in enumerate((('of1',-3.35,8.7),('of4',-7.8,9.35),('of3',-4.15,7.2),('gen',-6.55,9.4),('of2',.55,7.1))):
            jj=salta(5.5+.1*i,t,.10,2.2)*(t<6.9);c=[(0,dict(pR='glass' if lk!='of2' else None,aR=(.20,.50),bR=-.04,eye='happy',mouth=('laugh','smile','grin','laugh','smile')[i],pink=.7,turn=.3)),(6.6,dict(aR=(.19,.30),eye='half',mouth='smile')),(12,dict(eye='wide',mouth='O',look=(.8,0),turn=.4,aR=(.19,.22),pink=0)),(16.35+.08*i,dict(eye=('half','sly','half','half','n')[i],mouth='flat',look=(.8 if x<-1 else -.8,0),turn=.7 if x<-1 else -.7,red=.55,brow=1.3))]
            pr=act(c,t,30+i);pr['dy']=jj;ap((lk,P(x,y),pr,1,1.78))
        for i,(x,y) in enumerate(((14.6,-7.4),(14.9,7.2))):
            c=[(0,dict(eye='half',mouth='smile',turn=.4,aL=(-.17,.03))),(10.2,dict(aR=(.24,.50),eye='happy',mouth='grin',bR=-.04)),(10.8,dict(aR=(.2,.2)))];ap((('of3','of2')[i],P(x,y),act(c,t,40+i),1,1.75))
    if b=='C':
        c=[(0,dict(eye='wide',mouth='O',look=(-.7,-.3),aL=(-.24,.30),aR=(.24,.30),bh=1)),(18.75,dict(eye='half',mouth='flat',look=(.9,0),turn=.5)),(19.4,dict(eye='happy',mouth='smile',aL=(-.20,.10),aR=(.20,.10),bL=.09,bR=-.09,turn=0,pink=.6)),(21.15,dict(eye='half',mouth='tiny',look=(0,-.8))),(21.65,dict(eye='bulge',mouth='O',aR=(.10,.50),bR=-.12,armsfront=1,red=.7,bulge=.4,look=(0,-.7)))];ap(('gra',P(61.25,-38.35),act(c,t,50),1,1.75))
    if b=='D':
        if t<33.0 or True:
            x,y,z=nap_run(t);k=(t-24.42);TOP=es(28.92,29.15,t)*(1-es(31.08,31.28,t))
            c=[(0,dict(eye='half',mouth='smirk',aL=(-.22,.22),aR=(.22,.22),bL=-.06,bR=.06,bh=1,one=1)),(23.2,dict(eye='n',mouth='flat',tilt=.12)),(23.9,dict(eye='wide',mouth='wob',look=(0,-.5),tilt=0)),(25.35,dict(eye='bulge',mouth='scream',red=.95,bulge=.7,aL=(-.24,.52),aR=(.24,.52),hs=(.95,1.12),look=(0,-.6),legs='wide')),(26.0,dict(eye='squeeze',mouth='rage',red=1,hs=(1.08,.95),aL=(-.26,.30),aR=(.26,.55))),(26.5,dict(eye='wide',mouth='grit',red=.8)),(29,dict(eye='wide',mouth='O',red=0,blue=.4,aL=(-.2,.1),aR=(.2,.1),legs='stand',hs=(1,1))),(31.2,dict(eye='wide',mouth='o',look=(-.9,0),turn=-.5,blue=.2,bulge=0)),(31.65,dict(look=(.9,0),turn=.5)),(32.0,dict(eye='n',mouth='smile',look=(.2,.5),turn=.1,aR=(.03,.17),bR=-.09,tears=1,brow=-1.1,blue=0,pink=.5)),(32.5,dict(eye='bulge',mouth='scream',brow=0,tears=0,blue=.95,bulge=1,hs=(.92,1.16),aL=(-.22,.56),aR=(.22,.56),hatup=.10,pink=0,armsfront=0)),(32.95,dict(legs='run',lean=-.12,aL=(-.26,.42),aR=(.25,.46),hatup=.03,turn=-.3)),(34.70,dict(aL=(-.12,.62),aR=(.12,.62),lean=-.55,mouth='scream'))]
            pr=act(c,t,2)
            if t<25.32 and k>0: # zanahoria
                q=act([(0,dict(eye='wide',mouth='smile',aL=(-.30,.42),aR=(.30,.42))),(24.42,dict(eye='wide',mouth='O',look=(0,-.3))),(24.85,dict(eye='happy',mouth='grin',pink=1,tilt=.08))],t,7);q['sq']=1+.45*math.exp(-6*k)*math.cos(k*22);ap(('CARROT',P(-6,0),q,1,1.75))
            elif t<35.18:
                if t>32.95: pr['ph']=-(t*15);pr['dy']=pr.get('dy',0)+.05*abs(math.sin(t*15))
                if 25.35<t<27: pr['dy']=.05*abs(math.sin(t*17));pr['hx']+=.01*math.sin(t*40)
                p=P(x,y,z);ap(('nap',p,pr,-1 if t>32.95 else 1,1.75+1.5*TOP))
        for i,(lk,x,y,pr_) in enumerate((('of1',-2.55,4.1,'whip'),('of2',-1.15,4.9,'stick'),('of4',.25,4.2,'stick'),('of3',-9.6,4.9,'stick'),('ber',2.9,6.0,None))):
            sw=math.sin(t*(8.5+i)+i*2)
            if pr_: c=[(0,dict(pR=pr_,eye=('wide','squeeze','bulge','squeeze')[i],mouth=('rage','grit','scream','rage')[i],red=.8,brow=1.2,legs='split',sweat=1)),(27.8,dict(eye=('squeeze','bulge','squeeze','wide')[i],mouth=('grit','O','rage','grit')[i]))];pr=act(c,t,60+i);pr['aR']=(.24+.10*sw,.66+.09*math.cos(t*(8.5+i)+i*2));pr['paR']=.7-.9*sw;pr['aL']=(-.22,.32-.08*sw);pr['tilt']+=.10*sw;pr['bR']=-.05
            else: pr=act([(0,dict(eye='squeeze',mouth='wob',blue=.9,aL=(-.08,.50),aR=(.08,.50),bL=.12,bR=-.12,armsfront=1,sweat=2))],t,60+i)
            ap((lk,P(x,y),pr,1,1.78+.9*TOP))
        coch(ap,CARX,CARY,0,t,act([(0,dict(legs='sit',eye='closed',mouth='o',tilt=.18,aL=(-.08,.12),aR=(.08,.12),armsfront=1)),(33.9,dict(eye='wide',mouth='O',tilt=0,look=(.8,-.2),hatup=.06)),(34.6,dict(eye='bulge',mouth='scream',pR='whip',aR=(.22,.48),blue=.6,hatup=.02)),(35.3,dict(eye='squeeze',mouth='grit'))],t,70))
    if b=='E':
        j=.012*math.sin(t*23);c=[(0,dict(legs='none',eye='closed',mouth='o',aL=(-.10,.13),aR=(.05,.42),bR=-.13,armsfront=1,hatup=.02,red=.45,sweat=1)),(36.05,dict(eye='happy',mouth='smile',aR=(.10,.12),pink=.6,red=.1,tilt=.10)),(36.55,dict(eye='n',mouth='flat',look=(.9,-.1),turn=.6,tilt=0,pink=0)),(36.88,dict(eye='bulge',mouth='scream',blue=1,bulge=1,look=(.8,-.1),turn=.4,hs=(.90,1.18),aL=(-.2,.56),aR=(.12,.58),hatup=.12,hatr=-.15))];pr=act(c,t,80);ap(('nap',(-.42,-299.62,.06+j),pr,1,1.55))
    if b=='F':
        if t<40.2:
            c=[(0,dict(pL='book',aL=(-.05,.14),pR='quill',aR=(.09,.18),armsfront=1,eye='half',mouth='smirk',look=(-.2,-.8),pink=.4)),(38.2,dict(eye='happy',mouth='laugh',pink=1,tilt=.12)),(39.0,dict(eye='sly',mouth='grin',tilt=-.06)),(39.4,dict(eye='happy',mouth='laugh',tilt=.10))];pr=act(c,t,90);pr['aR']=(pr['aR'][0]+.012*math.sin(t*19),pr['aR'][1]+.006*math.sin(t*31));ap(('gen',P(-9.15,7.6),pr,1,1.78))
            ap(('of1',P(-10.6,9.2),act([(0,dict(eye='closed',mouth='flat',aR=(.05,.42),bR=-.13,armsfront=1,red=.4))],t,91),1,1.78));ap(('ber',P(-4.9,9.7),act([(0,dict(eye='sick',mouth='wob',blue=.8,aL=(-.17,.03)))],t,92),1,1.78))
        x=carF(t);jj=.05*math.sin(t*19)
        coch(ap,x,CARY,jj,t,act([(0,dict(legs='sit',eye='bulge',mouth='scream',pR='whip',aR=(.20+.05*math.sin(t*12),.48),aL=(-.16,.16),blue=.5,hatup=.05+.03*math.sin(t*21)))],t,93))
        if t>39.4: pr=act([(0,dict(legs='none',eye='bulge',mouth='scream',blue=.8,bulge=.9,aL=(-.24,.44),aR=(.24,.50),hs=(.93,1.14),look=(.6,0),nohat=1,red=0)),(40.7,dict(eye='squeeze',mouth='rage',blue=0,red=1))],t,94);ap(('nap',(x+.02,CARY-1.0,hz(x,CARY)+.86+jj),pr,1,1.50))
    return A
def coch(ap,x,y,z,t,pr): pr['WL']=None;ap(('coc',(x-1.80,y-.05,hz(x,y)+1.10+z),pr,-1,1.55))
RR=np.random.RandomState(17).rand(NR,8);RN=np.random.RandomState(18).normal(size=(NR,3))
def runk(ph): return int(ph*8)%8
def rabbits(b,t):
    """por conejo: (x,y,z,giro z,cabeceo,malla,escala) o None"""
    o=[None]*NR;r=RR
    def put(i,x,y,yaw,key,z=0,pit=0,sc=1,ab=False,roll=0): o[i]=(x,y,(0 if ab else hz(x,y))+z,yaw,pit,key,sc*(.98+.30*r[i][7]),roll)
    def runner(i,x,y,yaw,ph,br=True,sc=1,z=0):
        ph%=1
        if b=='B' and t>16.12: y=min(y,1.3-.8*r[i][6]);z=min(z,.2)
        put(i,x,y,yaw,('runb' if br else 'run',runk(ph)),z=.13*(.5+.5*math.cos(2*pi*ph))+z,sc=sc)
    if b=='A':
        x0=xA(t);gap=8.5-5.6*es(3.1,4.0,t)
        for i in range(700):
            q=i/700.;dx=gap+34*q**1.15+.7*r[i][0];w=1.3+7.2*min(1,q*2.2)+2*q;y=(r[i][1]*2-1)*w+.35*math.sin(t*1.7+i);x=x0+dx+.5*math.sin(t*2.3+i*1.3)
            runner(i,x,y,pi+.10*math.sin(t*2+i),t*(3.2+.5*r[i][2])+r[i][3],z=(.35 if r[i][4]>.86 else 0)*max(0,math.sin(t*4+i)))
    if b=='B':
        cg=[c for c in mundo_W['cages']];n=len(cg)
        for i in range(NR):
            u=t-(10.75+.9*r[i][0]);xs=7.2+14.5*r[i][1]**.85;ys=(r[i][2]*2-1)*(2.6+4.4*min(1,(xs-6)/7)) # sitio en la pradera
            if t<10.75+.9*r[i][0] or (i<n and t<10.6):
                if i<n: (cx,cy,cz),a=cg[i][2],cg[i][3];pk=es(10.45,10.75,t);jit=.02*math.sin(t*9+i*2)*(r[i][3]>.6);put(i,cx-.20-.14*pk,cy+jit,pi+(r[i][5]-.5)*1.1*(1-pk),('up' if (r[i][3]>.5 or pk>.5) else 'sit',),z=cz+.05,ab=True,sc=.86)
                continue
            if t<14.45+.55*r[i][4]*(xs/14):
                if t<12.75:
                    k=cl(u/1.6);xa=16.0;ya=(r[i][5]*2-1)*5.5;x=xa+(xs-xa)*k;y=ya+(ys-ya)*k
                    if k<1: runner(i,x,y,math.atan2(ys-ya,xs-xa),t*3+r[i][3],br=False);continue
                ears=13.22+.30*(xs-7)/14+.12*r[i][5];kk=('up',) if t>ears else ('sit',)
                if i==0: xs,ys=7.35,-.55;kk=('upb',) if t>13.75 else ('up',) if t>13.2 else('sit',)
                pop=.05*math.exp(-8*max(0,t-ears))*(t>ears);yw=pi+(r[i][6]-.5)*2.6*(1-es(ears-.1,ears+.15,t));put(i,xs,ys,yw,kk,z=pop)
            else:
                t0=14.45+.55*r[i][4]*(xs/14);u=t-t0;v=8.8+1.6*r[i][5];s=v*(u-.12) if u>.24 else v*u*u/.48;x=(7.35 if i==0 else xs)-s;y=(-.55 if i==0 else ys)*(1-.25*es(0,1.4,u))
                if x<-7.5: x=-5.2+(((-x)*3.1)%4)*.5;a=i*2.4;q=1.0+2.4*r[i][3];x,y=-6+math.cos(a)*q,math.sin(a)*q;runner(i,x,y,math.atan2(-y,-6-x),t*3+r[i][3])if t<17.8 else None;continue
                runner(i,x,y,pi,t*(3.4+.5*r[i][2])+r[i][3],z=(1.15 if r[i][4]>.86 else .15)*max(0,math.sin(u*5.0+i)))
    if b=='C':
        fx=[(58.0,-41.1),(58.55,-41.5),(59.05,-41.0),(59.55,-41.45),(60.1,-41.05),(60.6,-41.5),(61.15,-41.1),(58.9,-40.2),(61.5,-40.3),(58.3,-40.1),(62.1,-41.0),(57.5,-40.5)]
        for i,(x,y) in enumerate(fx):
            sh=.012*math.sin(t*46+i) if t>21.0 and i%2==0 else 0;ch=.018*abs(math.sin(t*6+i))
            if t>20.95:
                a=i/12*pi*1.15-.25;x=60+1.45*math.cos(pi+a);y=-39.75+.78*math.sin(pi+a)-.05;yw=math.atan2(-39.6-y,60-x);put(i,x+sh,y,yw,('fatu' if i%3 else 'fat',),z=.0)
            else: put(i,x,y,-pi/2+.5*math.sin(i*2.2)+(.9 if 18.35<t<19.1 else 0)*es(18.3,18.5,t),('fat' if (int(t*2+i)%4) else 'fatu',),z=ch)
        u=(t-17.85)/1.15 # el salvaje se escapa
        if 0<u<1.05: x=56.4+8.6*u;y=-43.0+.35*math.sin(u*9);runner(40,x,y,math.atan2(3.1*math.cos(u*9),10.5),t*4.2,br=False,sc=1.10,z=.35*abs(math.sin(u*pi*3)));o[40]=o[40][:6]+(1.55,0)
    if b=='D':
        if t<25.32:
            L=[(-1.95,-.62),(-2.1,.55),(-2.6,-.02),(-1.5,-.95),(-1.6,.95),(-2.9,.62),(-2.8,-.75)]
            for i,(x,y) in enumerate(L): put(i,x-1.0*es(24.4,25.2,t),y,pi+.12*math.sin(t*1.3+i),('up',) if i%2 or t>23.4 else('sit',),z=(.05*abs(math.sin(t*13+i)) if t>24.5 else 0))
            for i in range(7,130): a=(r[i][0]-.5)*pi*1.6;q=2.6+5*r[i][1];x=-6-math.cos(a)*q*.9-(1.2);y=math.sin(a)*q*1.3;put(i,x-1,y,math.atan2(-y,-6-x),('up',))
        elif t<29.0:
            K=[(-.13,-.16,.18,-1.2,0),(.16,-.17,.42,-1.2,0),(-.10,-.20,.60,-1.25,.2),(-.26,-.12,1.02,-1.0,.5),(.02,-.10,1.80,0,0),(.30,-.2,.10,-1.0,-.4),(-.32,-.18,.08,-1.0,.4)]
            for i,(dx,dy,dz,pt,rl) in enumerate(K):
                k=es(25.35+.13*i,25.62+.13*i,t);x=-6+dx+(.9 if dx>0 else -.9)*(1-k);sh=.025*math.sin(t*37+i*2)
                if k>0: put(i,x+sh,dy-.3*(1-k),(pi/2 if pt else -pi/2)+rl,('upb',) if not pt else('runb',int(t*14+i)%8),z=dz*k+.4*math.sin(pi*k),pit=pt*k,sc=.70)
            for i in range(8,470):
                a=2*pi*r[i][0];q=.95+(5.5*r[i][1]**.7 if i<260 else 3.5+8*r[i][1]);x,y=-6+math.cos(a)*q*1.35,math.sin(a)*q
                if i>=260: x=-6+13*(r[i][0]);y=2.2+5.0*r[i][1]
                if min(math.hypot(x-c,y-d) for c,d in((-2.55,4.1),(-1.15,4.9),(.25,4.2),(2.9,6.0)))<.42: y-=.9
                if t<26.75 and y<-.55 and x>-7.2: y=abs(y)*1.2+.5
                if i>=260 and y<3.1 and r[i][6]<.45: continue
                h=.62*abs(math.sin(t*(4.2+1.3*r[i][2])+i))**1.3*(r[i][3]>.45);yw=math.atan2(-y,-6-x)+.4*math.sin(t*3+i) if i<260 else 6.28*r[i][4]+t*(.8 if i%2 else -.8);runner(i,x+.25*math.sin(t*2.2+i),y+.2*math.cos(t*1.9+i*1.7),yw,t*3.3+r[i][5],z=h)
            i=470;s=.10*math.sin(t*9.5+2);put(i,-.40+s,4.65,pi-.2,('runb',int(t*11)%8),z=1.10+.10*math.sin(t*9.5+2),pit=.5,sc=.85) # el que muerde el palo
        elif t<31.25:
            k=.10+.90*es(28.80,30.85,t)
            for i in range(560):
                s=1 if i%2 else -1;q=r[i][0];lag=.55*q;kk=cl((k*1.55-lag)/1.0);X=mundo_W['arr'][0 if s<0 else 1];lat=(r[i][1]*2-1)*1.15
                x0,y0=-1.0+7.5*q,s*(.4+3.4*r[i][2]);n=len(X[0]);f=kk*(.30+.70*(1-q*.85))*(n-1);j=min(n-2,int(f));w=f-j;xx=X[0][j]*(1-w)+X[0][j+1]*w+X[2][j]*lat;yy=X[1][j]*(1-w)+X[1][j+1]*w+X[3][j]*lat;m=es(0,.25,kk);x=x0+(xx-x0)*m;y=y0+(yy-y0)*m
                tx=X[0][j+1]-X[0][j];ty=X[1][j+1]-X[1][j];yw=pi if kk<.03 else math.atan2(ty,tx)
                if math.hypot(x+6,y)<1.6: a=math.atan2(y,x+6);x,y=-6+1.7*math.cos(a),1.7*math.sin(a)
                runner(i,x,y,yw,t*3.6+r[i][3],sc=1.12) if 0<kk<1 else put(i,x,y,pi if kk<=0 else math.atan2(-y,-6-x),('upb',),sc=1.12)
        else:
            for i in range(620):
                a=2*pi*((i*.618)%1);q=1.35+6.0*r[i][0]**.8;hx_,hy=-6+math.cos(a)*q*1.1,math.sin(a)*q
                if t<32.95+.10*r[i][1]: put(i,hx_,hy-.0,math.atan2(-hy,-6-hx_),('upb' if i%3 else 'standb',),z=.03*abs(math.sin(t*9+i))*(t>32.4))
                else:
                    x,y,_=nap_run(min(t,35.0));w=min(1,(t-32.95)/.55);dx=1.5+15*(i/620.)**1.1+.5*r[i][0];ly=(r[i][1]*2-1)*(1.0+2.8*min(1,i/200.));X_=x+dx;Y_=-2.75*es(-6,-16,X_)*.9+ly
                    if t>34.7: X_=min(X_,0);X_=max(X_-3.5*(t-34.7),-22.8+1.0*(i%9)*.45);Y_=min(Y_,-2.35-.25*r[i][2]) if X_<-18.8 else Y_
                    xx=hx_+(X_-hx_)*es(0,1,w);yy=hy+(Y_-hy)*es(0,1,w);runner(i,xx,yy,math.atan2(-.3 if t<34.7 else .15,-1)+.1*math.sin(i+t*2),t*3.5+r[i][3],z=(.7 if t>34.8 and X_<-18.8 and i%4==0 else .1)*max(0,math.sin(t*6+i)))
    if b=='E':
        for i,(x,y,z,s) in enumerate(((.28,-299.62,.61,.86),(.66,-299.58,.61,.95),(1.0,-299.6,.61,.82))):
            j=.012*math.sin(t*23);tr=es(36.35,36.55,t);put(i,x,y,-pi/2+(-.9 if i<3 else .3)*tr*(t<36.9),('up' if t<36.85 else 'upb',),z=z+j+.05*abs(math.sin(t*12+i))*(t>36.9),ab=True,sc=s);o[i]=o[i][:6]+(s,0)
        j=.012*math.sin(t*23);ht=.12 if t>36.9 else .02;o[5]=(-.42,-299.80,1.55+.06+j+ht*1.55-.02,-pi/2,0,('up',),.62,0)
    if b=='F':
        if t<40.0:
            for i,(x,y,z) in enumerate(((-8.3,8.1,.81),(-6.0,8.2,.81),(-5.75,7.75,.81),(-7.9,7.75,.81),(-8.9,6.5,0),(-6.6,6.6,0),(-5.2,6.9,0),(-7.6,6.3,0),(-9.95,6.9,0))): put(i,x,y,(-1.2,-2.0,-2.6,-.7)[i%4],('up' if int(t*3+i)%5 else 'sit',),z=z+.02*abs(math.sin(t*8+i)),sc=.95)
        x0=carF(t)
        if t<=41.401:
            for i in range(20,330): dx=2.6+20*r[i][0]**1.2;runner(i,x0+dx+.4*math.sin(t*2+i),CARY+(r[i][1]*2-1)*(1.2+2.0*r[i][0]),pi,t*3.8+r[i][2],z=(.6 if r[i][3]>.85 else 0)*max(0,math.sin(t*5+i)))
            for k,(dx,dy) in enumerate(((-.5,-.3),(.1,.2),(.6,-.35),(1.9,0),(.85,.4))): i=340+k;j=.05*math.sin(t*19)+.06*abs(math.sin(t*13+k));put(i,x0+dx,CARY+dy,(-pi/2 if k!=2 else pi),('upb',),z=(3.05 if k!=3 else 1.58)+j)
        else:
            i=600;o[i]=(-32,-1.45,hz(-32,-1.45),(.38+.05*math.sin(t*3)),0,('standb',),1.12,0)
            for i in range(560):
                x=-33.1-13*r[i][0]**1.1;y=-1.4+(r[i][1]*2-1)*(1.4+4.6*r[i][0]);j=.07*abs(math.sin(t*6.5+i))**2*(r[i][2]>.35)
                if math.hypot(x+33.3,y+.35)<.4: continue
                put(i,x,y,(r[i][3]-.5)*.5,(('upb','standb','up','stand')[i%4],),z=j)
    return o
mundo_W=None
class Stage:
    def __init__(s,st=7):
        global mundo_W
        s.st=st;s.sc=bpy.context.scene;s.W=mundo_W=mundo.build();s.pool=[];s.fx=[];s.block=None;s.mkfx();s.fog=fog_all();s.trash=[]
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
        for i in range(170):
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
    def set_block(s,b):
        if s.block==b:return
        s.block=b;s.mood=BL[b][2]
        if b=='F': o=mats.MOOD['gold'];mats.MOOD['gold']=o[:8]+(-52,33);s.sun=set_world(s.sc,'gold');mats.MOOD['gold']=o
        else: s.sun=set_world(s.sc,s.mood)
        if b=='E': L=bpy.data.objects['SUN'];e,a=math.radians(30),math.radians(-112);s.sun=V((math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e)));L.rotation_euler=s.sun.to_track_quat('Z','Y').to_euler()
        s.tint=dict(day=(1,.985,.95),gold=(1,.94,.84))[s.mood];c,d=dict(day=('#b4d0e8',620),gold=('#f3dcb8',520))[s.mood];s.fog.nodes['E'].inputs[0].default_value=hexc(c);s.fog.nodes['D'].outputs[0].default_value=1/d
    def carro(s,x,y,t,mv,open_=0,vis=True):
        W=s.W;c=W['car'];z=hz(x,y) if vis else 0;x=x if vis else 0;y=y if vis else -470;j=.05*math.sin(t*19) if mv else .015*math.sin(t*3);c.location=(x,y,z+j);c.rotation_euler=((.03*math.sin(t*13) if mv else 0),(.02*math.sin(t*17) if mv else 0),0)
        for o,r in W['wheels']: o.rotation_euler=(0,(x/r),0)
        W['door'].rotation_euler=(0,0,open_)
        for k,o in enumerate(W['horses']):
            ph=(t*2.6+.18*k)%1;o.data=(W['horseG'][int(ph*8)%8] if mv else W['horseS']).data;hx_=x-4.1-.15*k;hy=y+(-.52 if k==0 else .52);o.location=(hx_,hy,hz(hx_,hy) if vis else 0);o.rotation_euler=(0,0,pi)
    def update(s,b,t,res=(1080,1920)):
        s.set_block(b);W=s.W;p,d,fov=cam_at(b,t)
        if b!='E': p.z=max(p.z,hz(p.x,p.y)+.28)
        cam=s.sc.camera;cam.location=p;cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler();cam.data.angle=math.radians(fov)
        if b=='D': s.carro(CARX,CARY,t,False,open_=-1.95*(1-back(35.12,35.32,t)))
        elif b=='F': s.carro(carF(t),CARY,t,True)
        elif b=='B': s.carro(CARX,CARY,t,False)
        else: s.carro(0,0,0,False,vis=False)
        for i,(o,q,c,a,h_,row,d_) in enumerate(W['cages']):
            if q:
                t0=10.36+.018*row+.025*h_;k=back(t0,t0+.22,t) if b=='B' else 1;q.rotation_euler=(0,-1.62*k if b!='B' or t<t0+.22 else -1.62-.10*math.exp(-9*(t-t0-.22))*math.sin(40*(t-t0)),a)
        R_=rabbits(b,t);RM=W['rm']
        for o,q in zip(W['rab'],R_):
            if q is None: o.hide_render=True;continue
            x,y,z,yw,pit,k,sc,rl=q;o.hide_render=False;o.data=RM[k[0]][k[1]] if len(k)>1 else RM[k[0]];o.location=(x,y,z);o.rotation_euler=(rl,pit,yw);o.scale=(sc,)*3
        if b=='F' and t>41.4:
            q=R_[600];W['hat'].location=(q[0]+.075,q[1],q[2]+.640);W['hat'].rotation_euler=(.10,-.16,q[3]);W['hat'].scale=(1.15,)*3;W['flag'].location=(-33.3,-.35,hz(-33.3,-.35));W['flag'].rotation_euler=(0,.04*math.sin(t*5),pi/2+.3)
        else: W['hat'].location=W['flag'].location=(0,-430,0)
        for k,o in enumerate(W['arro']):
            o.hide_render=not(b=='D' and 29.0<t<31.2)
            if not o.hide_render:
                x,y,nx,ny,wd=W['arr'][k];n=len(x);f=es(28.95,30.45,t)*(n-8)+.01;co=np.zeros((2*n+3,3))
                for i in range(n): u=min(i,f);j=min(n-2,int(u));w=u-j;xx=x[j]*(1-w)+x[j+1]*w;yy=y[j]*(1-w)+y[j+1]*w;co[2*i]=(xx+nx[j]*wd,yy+ny[j]*wd,.85);co[2*i+1]=(xx-nx[j]*wd,yy-ny[j]*wd,.85)
                j=min(n-2,int(f));w=f-j;xx=x[j]*(1-w)+x[j+1]*w;yy=y[j]*(1-w)+y[j+1]*w;tx,ty=x[j+1]-x[j],y[j+1]-y[j];l=math.hypot(tx,ty);tx/=l;ty/=l;co[2*n]=(xx+nx[j]*wd*2.3,yy+ny[j]*wd*2.3,.86);co[2*n+1]=(xx-nx[j]*wd*2.3,yy-ny[j]*wd*2.3,.86);co[2*n+2]=(xx+tx*1.5,yy+ty*1.5,.86);o.data.vertices.foreach_set('co',co.ravel());o.data.update()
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
            im=chars.draw_carrot(par,S,fl) if lk=='CARROT' else chars.draw(lk,par,S,fl);s.nimg=getattr(s,'nimg',0)+1;Z=bpy.data.images.new('t%d'%s.nimg,im.shape[1],im.shape[0],alpha=True);Z.pixels.foreach_set((im[::-1].astype('f')/255).ravel());Z.update()
            T_=m.node_tree.nodes['T'];old=T_.image;T_.image=Z;m.node_tree.update_tag();m.update_tag()
            kk=s.tint;ex=1.0
            tn=m.node_tree.nodes['TINT'];tn.inputs[7].default_value=(kk[0],kk[1],kk[2],1)
            for o in(a,c): o.location=pos;o.scale=(hm,)*3;o.hide_render=False
            yaw=yw
            a.rotation_euler=(tilt,0,yaw);sa=math.atan2(s.sun.y,s.sun.x)+pi/2;df=(sa-yaw+pi)%(2*pi)-pi
            c.rotation_euler=(0,0,sa+(pi if abs(df)>pi/2 else 0))
        for a,c,m in s.pool[i+1:]: a.hide_render=c.hide_render=True
        global rabbits_last;rabbits_last=R_;s.air(b,t,p,d)
    def air(s,b,t,p,d):
        out=[];M=s.mood;du=dict(day=(.86,.74,.55),gold=(.98,.82,.58))[M]
        def puff(pos,sz,col,a,k=0): out.append((pos,sz,col,a,k))
        def burst(t0,c,n,spd,sz,life=.9,col=du,al=.75,up=.8,sd=0):
            u=t-t0
            if not 0<=u<life:return
            r=random.Random(sd+int(t0*100))
            for i in range(n): a=2*pi*(i+r.random()*.6)/n;v=spd*(.6+.6*r.random());q=1-math.exp(-3.2*u);puff((c[0]+math.cos(a)*v*q,c[1]+math.sin(a)*v*q,c[2]+.15+up*q*r.random()),sz*(.5+1.1*q)*(.7+.6*r.random()),col,al*(1-u/life)**1.3,i%2)
        def estela(xf,n,sz,al,wy=.3,life=.8,back_=1): # polvo que deja quien corre hacia -x
            for i in range(n):
                u=((t*2.4+i/n)%1)*life;q=xf(t-u)
                if q: puff((q[0]+.2+.5*u*back_,q[1]+wy*math.sin(i*2.4),hz(q[0],q[1])+.12+.75*u),sz*(.35+1.5*u),du,al*(1-u/life),i%2)
        if b!='E':
            for i in range(14):
                v=V((RR[i][0]*10-5,RR[i][1]*10-5,RR[i][2]*7-3.5));c=V(((v.x+t*.25-p.x)%10-5,(v.y+t*.15-p.y)%10-5,(v.z+.2*math.sin(t+i)-p.z)%7-3.5));w=p+c
                if w.z>hz(w.x,w.y)+.1: puff(w,.022,(1.1,1.0,.75),.45,2)
        if b=='A':
            estela(lambda q:(xA(q)+.3,0),16,1.0,.75,.35,.9);k=1-es(3.2,3.9,t)
            for i in range(46): # muro de polvo que esconde a los conejos
                x=xA(t)+4.6+5.2*RR[i][0]+2.0*(1-k);y=(RR[i][1]*2-1)*5.2;puff((x,y,hz(x,y)+.3+2.3*RR[i][2]*(.6+.4*k)),2.3+1.9*RR[i][3],du,(.80*k+.12)*(1-.5*RR[i][2]),i%2)
            for i in range(40): u=(t*1.7+RR[i][4])%1;x=xA(t)+4+26*RR[i][0];y=(RR[i][1]*2-1)*7;puff((x+u,y,hz(x,y)+.15+.9*u),.7+1.6*u,du,.34*(1-u),i%2)
        if b=='B':
            for c in s.W['cages']:
                if c[1] and c[5]%2==0 and c[4]<3: burst(10.55+.018*c[5]+.025*c[4],(c[2][0]-1.0,c[2][1],c[2][2]),4,.9,.35,.6,al=.5,sd=c[5]*7+c[4])
            if 11.2<t<12.7: burst(12.62,(-4.95,-.1,1.42),7,.5,.25,.5,col=(1,1,1),al=.6)
            if t>14.5:
                for i in range(56): u=(t*1.9+RR[i][4])%1;x=14-9.0*(t-14.9)*RR[i][0]-3*RR[i][5];y=(RR[i][1]*2-1)*5.5;puff((x+u,y,hz(x,y)+.12+.8*u),.6+1.5*u,du,.42*(1-u)*es(14.5,15,t),i%2)
        if b=='C':
            def wild(q):
                u=(q-17.85)/1.15;return (56.4+8.6*u,-43.0+.35*math.sin(u*9)) if 0<u<1.05 else None
            for i in range(14):
                u=((t*2.4+i/14)%1)*.6;q=wild(t-u)
                if q: puff((q[0]-.3,q[1],hz(*q)+.1+.5*u),.3+1.0*u,du,.6*(1-u/.6),i%2)
            if t>21.1:
                for i in range(3): u=((t-21.1)*.9+i/3)%1;puff((59.2+i*.75+.05*math.sin(t*5+i),-41.0,.75+.5*u),.07,(1.0,.95,.8),.0,2)
        if b=='D':
            burst(24.42,(-6,-.25,.8),14,2.0,.7,.42,col=(1.7,1.65,1.5),al=.95);burst(25.32,(-6,-.25,.8),12,1.5,.7,.4,col=(1.7,1.65,1.5),al=.9)
            if 24.5<t<25.3:
                for i in range(10): a=i*.63+t*1.2;puff((-6.1+0*a,math.cos(a)*.95,1.0+math.sin(a)*.95),.07+.05*math.sin(t*12+i*2),(2.2,2.0,1.0),.95,2)
            if 25.3<t<29:
                for i in range(30): u=(t*1.6+RR[i][4])%1;x=-6+(RR[i][0]*2-.6)*5;y=-1+RR[i][1]*7;puff((x,y,hz(x,y)+.12+.7*u),.5+1.2*u,du,.32*(1-u),i%2)
            if 29.1<t<31.1:
                for i in range(50): q=rabbits_last[int(RR[i][0]*500)];u=(t*2+RR[i][3])%1;puff((q[0]+.4*u,q[1],.2+.5*u),.8+1.2*u,du,.30*(1-u),i%2) if q else None
            if t>33: estela(lambda q:(nap_run(q)[0]+.3,nap_run(q)[1]) if q>33 else None,14,.9,.7)
            if t>33.2:
                for i in range(40): x=nap_run(min(t,35))[0]+2+13*RR[i][0];u=(t*1.8+RR[i][4])%1;y=-1.5+(RR[i][1]*2-1)*3.5;puff((x,y,hz(x,y)+.12+.8*u),.6+1.4*u,du,.35*(1-u),i%2)
            burst(35.30,(CARX,CARY-1.0,1.7),12,1.2,.6,.6,al=.7)
        if b=='F' and 39.4<t:
            x=carF(t)
            for i in range(46): u=(t*1.7+i/46)%1;z0=carF(t-u*.8);puff((z0+1.5+.5*math.sin(i*3)+(-4 if i%3==0 else 0),CARY+(RR[i][1]*2-1)*1.3,hz(z0,CARY)+.15+1.3*u),.6+2.2*u,du,.50*(1-u),i%2)
        ro=d.to_track_quat('-Z','Y')@Euler((-pi/2,0,0)).to_quaternion();ro=ro.to_euler();out=[o for o in out if (V(o[0])-p).dot(d)>.4][:len(s.fx)]
        for o,(pos,sz,col,a,k) in zip(s.fx,out): o.data=s.fxm[k];o.location=pos;o.scale=(sz,)*3;o.rotation_euler=ro;o.color=(*col,cl(a));o.hide_render=False
        for o in s.fx[len(out):]: o.hide_render=True
