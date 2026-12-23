import bpy,math,random,numpy as np
from mathutils import Vector as V, Matrix, Euler
import kit,world,chars
from world import P,hz,H
from mats import *
pi=math.pi;FPS=30
BL=dict(A=(0,23.30,'day'),B=(22.90,39.00,'night'),C=(38.60,46.20,'dawn'),D=(45.80,57.40,'gold'))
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
# ------------------------------------------------ camara: (t, pos, mira, fov)
CAM=dict(
A=[(0,(5.5,-5.9,.62),(.55,-.3,2.25),66),(2.5,(3.0,-7.5,.75),(.45,-.3,2.3),64),(3.4,(3.0,-7.2,.95),(.8,-.6,2.15),59),(4.25,(3.1,-5.6,1.5),(1.75,-1.5,1.65),50),(4.6,(3.5,-5.5,1.6),(1.6,-2.2,1.6),52),
 (5.45,(6.6,-5.9,1.75),(-1.0,-8.9,1.35),60),(7.55,(6.0,-6.1,1.55),(.6,-8.9,1.35),56),(8.25,(5.6,-6.4,1.5),(1.8,-8.9,1.35),50),(8.55,(5.8,-7.8,1.6),(1.6,-7.0,1.4),54),(9.05,(4.4,-12.1,2.0),(.9,-1,1.75),58),(9.45,(3.5,-9.0,1.7),(1.5,-1.5,1.65),52),
 (10.1,(2.7,-5.0,1.5),(1.65,-1.5,1.55),50),(12.2,(2.35,-4.55,1.5),(1.65,-1.5,1.55),47),(12.6,(2.4,-4.7,1.9),(1.4,-1.4,2.1),50),(13.4,(1.95,-3.35,2.75),(1.62,-1.3,2.74),46),(14.15,(1.85,-3.1,2.72),(1.62,-1.3,2.75),45),(14.75,(3.9,-6.9,1.35),(.75,-.8,1.95),58),(15.75,(3.3,-7.1,1.3),(.6,-.7,2.0),58),(16.15,(3.2,-7.6,1.3),(.4,-.5,2.4),62),(17.0,(2.6,-9.4,1.4),(.2,0,1.9),62),
 (17.55,(-2.0,-6.5,1.9),(-10,2.5,1.6),60),(18.15,(-7.9,-.4,1.7),(-10.8,3.6,1.45),54),(18.75,(-10.6,-1.4,1.65),(-13.6,3.4,1.6),54),(19.35,(-9.4,-.3,1.6),(-9.9,3.8,1.45),52),(21.2,(-9.0,.1,1.6),(-9.7,3.9,1.45),50),(21.75,(-6.0,-6,4.5),(10,8,1.2),62),(23.4,(8.0,-9.6,7.2),(28,13,.4),64)],
B=[(22.8,(13.4,-3.6,1.2),(17.6,3.6,1.2),62),(24.4,(17.2,-3.6,1.25),(23.6,4.4,1.1),62),(25.9,(21.0,-5.4,1.35),(30.5,-.6,1.2),60),(27.25,(24.6,-5.6,1.45),(27.6,-1.5,1.25),58),(27.95,(33.0,-4.2,2.3),(38.0,.4,1.9),60),(28.45,(35.6,2.6,4.6),(39.9,.6,2.2),60),(28.75,(37.0,6.0,4.3),(40.2,1.0,2.3),62),(29.2,(40.4,8.0,2.3),(40.5,1.2,2.5),60),(30.75,(41.2,8.0,1.7),(40.6,1.3,2.5),57),
 (31.35,(41.8,13.5,5.0),(41.6,6.5,3.6),64),(31.95,(43,32,9.5),(52,40,7.6),66),(32.6,(39,72,6.5),(36,92,2.5),62),(33.1,(35.6,95.6,2.95),(33.9,102.6,1.95),52),(35.1,(34.8,96.4,2.85),(33.7,102.6,1.95),48),(35.5,(34.0,97.2,2.75),(32.6,102.6,1.95),44),(36.4,(33.6,97.6,2.7),(32.5,102.6,1.95),42),(36.85,(37.6,96.4,3.3),(37.1,104,2.1),50),(39.1,(39.2,95.6,4.0),(37.2,105,2.1),52)],
C=[(38.5,(35.2,106.6,3.35),(34.2,60,.6),58),(39.4,(35.0,105.6,3.2),(34.0,50,.6),52),(40.9,(34.8,104.8,3.05),(33.6,30,.4),20),(41.4,(33,101,5.0),(20,40,.6),44),(41.9,(8,92,10),(-40,74,3),62),(42.55,(-92,78,11),(-135,78,2),64),(43.1,(-131.5,66,4.6),(-149,76,.4),60),(44.1,(-138.5,79,2.3),(-150,86,.8),58),(44.55,(-140.6,95.2,2.0),(-145.3,99.5,1.25),54),(46.3,(-141.0,97.2,1.75),(-145.3,99.7,1.2),50)],
D=[(45.7,(23.0,-4.6,1.5),(28,3,1.4),60),(47.2,(27.0,-6.6,2.0),(29.5,4,1.4),62),(48.7,(24.0,-11.8,6.0),(29,8,1.2),62),(49.15,(12,-10.4,4.6),(2,-3,1.2),60),(49.65,(-2.7,-4.55,1.95),(-3.18,-3.2,.86),50),(51.6,(-2.95,-4.25,1.85),(-3.2,-3.2,.86),46),(52.1,(1.2,-9.6,1.9),(-2.2,-.8,1.7),58),(54.2,(4.2,-9.4,1.2),(.2,-.6,1.75),62),
 (54.75,(1.6,-4.4,2.1),(.35,-1.4,2.28),50),(55.12,(1.1,-3.5,2.25),(.25,-1.4,2.3),44),(55.5,(3.8,-10.4,1.3),(.2,-.6,3.0),64),(56.3,(3.9,-11.0,1.2),(-1.0,2,6.5),66),(57.5,(3.7,-11.2,1.2),(-1.0,3,6.8),64)])
_ck={}
def cam_at(b,t):
    if b not in _ck:
        K=CAM[b];T=[k[0] for k in K];ps=np.array([k[1] for k in K],float);d=np.array([np.array(k[2],float)-np.array(k[1],float) for k in K]);yaw=np.unwrap(np.arctan2(d[:,1],d[:,0]));pit=np.arctan2(d[:,2],np.hypot(d[:,0],d[:,1]));_ck[b]=(T,ps,yaw,pit,np.array([k[3] for k in K],float))
    T,ps,yaw,pit,fv=_ck[b];w=np.array([-.12,-.08,-.04,0,.04,.08,.12]);g=np.exp(-(w/.07)**2);g/=g.sum();q=t+w;f=lambda y:float((pchip(T,y,q)*g).sum())
    p=V([f(ps[:,i]) for i in range(3)]);y=f(yaw)+.006*math.sin(t*1.3)+.003*math.sin(t*2.9+1);z=f(pit)+.005*math.sin(t*1.7+2);p+=V((.03*math.sin(t*1.1),.03*math.cos(t*.9),.02*math.sin(t*1.6)))
    return p,V((math.cos(z)*math.cos(y),math.cos(z)*math.sin(y),math.sin(z))),f(fv)
# ------------------------------------------------ actuacion
NUM=('look','aL','aR','bL','bR','tilt','lean','turn','brow','dy','hip','bh','hx','hatup','hatr','paL','paR')
def act(cues,t,seed=0,talk=None,**base):
    p=dict(base);cur=None;prev=dict(base);tc=-9
    for c in cues:
        if t>=c[0]: prev=dict(p);p={**p,**c[1]};tc=c[0]
    q=dict(p);k=back(tc,tc+.26,t)
    for n in NUM:
        a=prev.get(n,DEF[n]);b=p.get(n,DEF[n]);q[n]=tuple(u+(v-u)*k for u,v in zip(a,b)) if isinstance(b,tuple) else a+(b-a)*k
    r=random.Random(seed);per=2.1+r.random()*1.6;o=r.random()*per
    if ((t+o)%per)<.10 or 0<=t-tc<.075: q['blink']=1
    q['sq']=q.get('sq',1)*(1+.010*math.sin(t*3.1+seed));q['tilt']+=.025*math.sin(t*1.7+seed*2);q['lean']+=.008*math.sin(t*1.3+seed)
    if talk and talk[0]<=t<=talk[1]: q['mouth']=('a','e','o','smile','a','flat','e')[int(t*11+seed)%7];q['tilt']+=.04*math.sin(t*9)
    q['sp']=t*1.1+seed;return q
DEF=dict(look=(0,0),aL=(-.17,.02),aR=(.17,.02),bL=.05,bR=-.05,tilt=0,lean=0,turn=0,brow=0,dy=0,hip=.345,bh=0,hx=0,hatup=0,hatr=0,paL=0,paR=0)
UP=dict(aL=(-.13,.62),aR=(.13,.62),bL=.10,bR=-.10,armsfront=1,legs='wide')
# ------------------------------------------------ estado del mundo en t
def tankA(t):
    lift=.98+.22*back(.25,.9,t)+.02*math.sin(t*5);yaw=-.10+.16*es(0,4.5,t)+.10*es(9,16,t);sq=1;x=0
    if t>15.95:
        u=t-15.95;lift=1.2+4.6*u-9.8*u*u/2 if u<1.13 else 0
        lift=max(0,lift);t1=15.95+1.152
        if t>=t1: a=t-t1;sq=1-.22*math.exp(-3.2*a)*math.cos(a*15);lift=.30*abs(math.sin(a*6))*math.exp(-2.6*a)
        elif u<.12: sq=1-.10*math.sin(u/.12*pi)
        else: sq=1.06
    return x,lift,yaw,sq
POPT=55.14
def tankD(t):
    x=-8.2+7.8*es(50.6,54.6,t);lift=.72+.03*abs(math.sin(t*6.2));yaw=.05;sq=1+(.05*math.sin(t*46)*es(54.6,55.1,t))
    if t<POPT: return V((x,0,lift)),(0,0,yaw),sq
    u=t-POPT;r=2.6*min(1,u*1.6);a=u*7.5;return V((x-1.6*u+r*math.sin(a)*.8,3.0*u+r*(1-math.cos(a))*.35,lift+5.2*u+1.0*math.sin(a*1.3)*min(1,u))),(math.sin(u*9)*.7,-.5-.5*math.sin(u*6),yaw+u*5.5),1-.30*es(0,2.2,u)
def bikeX(t,k): 
    s=(1.9,3.5)[k];t0=(8.0,8.12)[k];u=max(0,t0-t);return s-(3.9*u-0*u if u>.45 else 3.9*u*u/.9+(.0) ) - (0 if u<=.45 else -.0) if u<=.45 else s-3.9*(u-.225)
def actors(b,t):
    """lista de (look, pos, param, flip, escala)"""
    A=[];ap=A.append
    if b=='A':
        x,lift,yaw,sq=tankA(t);R=Matrix.Rotation(yaw,3,'Z');st=t<15.95;sl=lambda lx,ly:tuple(R@V((lx,ly,0)))
        up=.60+.03*math.sin(t*5);b4=dict(UP,aL=(-.13,up),aR=(.13,up))
        g=dict(eye='squeeze',mouth='grit',brow=1,sweat=2)
        fall=[(15.95,dict(aL=(-.15,.50),aR=(.15,.50),eye='happy',mouth='grin',brow=0,sweat=0,armsfront=0)),(16.55,dict(aL=(-.2,.05),aR=(.2,.05)))]
        for i,(lk,lx,ly) in enumerate((('al',-1.75,-1.72),('bo',1.65,-1.72),('cy',-1.75,1.72),('di',1.7,1.72))):
            q=sl(lx,ly);bk=es(16.2,16.9,t)*1.3;px,py=q[0]+(.5*bk if lx>0 else -.5*bk),q[1]+(-1 if ly<0 else 1)*bk*.75
            if lk=='bo': c=[(0,dict(b4,**g)),(2.9,dict(eye='wide',mouth='grit')),(4.5,dict(eye='half',mouth='flat',sweat=0,brow=0,turn=.2)),(9.7,dict(eye='half',mouth='smirk',look=(.3,-.2),aR=(.215,.20),bR=.09,bh=1,one=1,tilt=.12)),(10.7,dict(mouth='e',aR=(.23,.26),tilt=-.06)),(11.5,dict(eye='happy',mouth='grin',aR=(.21,.18),tilt=.1)),(12.2,dict(eye='sly',mouth='smirk')),(14.45,dict(eye='half',mouth='smile',aL=(-.10,.63),aR=(.17,.03),bR=-.05,look=(0,0),bh=1,one=1)),(15.2,dict(eye='happy',mouth='grin',tilt=.08))]+fall
            elif lk=='al': c=[(0,dict(b4,**g)),(1.6,dict(eye='closed',mouth='grit')),(2.6,dict(eye='squeeze',mouth='grit')),(4.6,dict(eye='n',mouth='wob',look=(.8,0),turn=.4)),(9.2,dict(eye='half',mouth='smile')),(14.3,dict(armsfront=0,legs='stand',aL=(-.17,.03),aR=(.13,.30),bR=-.10,pR='mug',eye='n',mouth='smile')),(15.0,dict(aR=(.045,.35),bR=-.14,eye='closed'))]+[(15.95,dict(pR=None))]+fall
            else: c=[(0,dict(b4,**g)),(1.9+i*.3,dict(eye='wide',mouth='grit',brow=-1)),(5,dict(eye='half',mouth='smile')),(14.3,dict(armsfront=0,legs='stand',aL=(-.19,.12),bL=.09,aR=(.19,.12),bR=-.09,eye='happy',mouth='grin'))]+fall
            pr=act(c,t,i*3+1,(10.72,12.16) if lk=='bo' else None);pr['bR']=pr['bR'];ap((lk,P(px,py),pr,1,1.8))
        for k,(lk,y) in enumerate((('fr1',-8.55),('fr2',-9.55))):
            if t>4.2 and t<17.4:
                bx=bikeX(t,k);mv=t<(8.0,8.12)[k];ph=-(bx)*2.2
                c=[(0,dict(legs='pedal',hip=.56,aL=(.24,.10),aR=(.27,.10),bL=-.05,bR=-.05,lean=.10,eye='happy' if k==0 else 'n',mouth='smile',turn=.6)),(7.05+k*.12,dict(eye='n',mouth='o',look=(.2,.6),turn=.1)),(7.55+k*.1,dict(eye='wide',mouth='O',bh=1.4,lean=-.06,turn=0,look=(.1,.7),hatup=.03)),(8.2,dict(hatup=0,mouth='O' if k==0 else 'wob',tilt=.12*(1-2*k)))]
                q=act(c,t,20+k,ph=ph);q['back']=1 if 8.72<t<9.75 else 0
                ap((lk,(bx-.33,y-.03,hz(bx,y)+.02),q,1,1.75))
        if t>16.6:
            Rp=Matrix.Rotation(-.35,3,'Z');q=Rp@V((-1.55,-2.0,0));w=math.sin(t*13)*.035
            ap(('pint',P(-13+q.x,5+q.y),act([(0,dict(pR='brush',aR=(.20+w,.42),paR=.35,bR=-.1,pL='palette',aL=(-.16,.13),eye='half',mouth='smirk',turn=.5,look=(.5,.3))),(18.55,dict(eye='happy',mouth='grin',turn=.0,tilt=-.1)),(19.6,dict(eye='half',mouth='flat',turn=.6,tilt=.1))],t,31),1,1.8))
            ap(('arte',P(-11.35,2.7),act([(0,dict(pR='brush',aR=(.2,.3),paR=.8+w*6,aL=(-.2,.12),bL=.1,eye='n',mouth='smile')),(18.05,dict(eye='happy',mouth='grin',aR=(.17,.55),paR=1.2,bR=-.06,tilt=.12)),(18.9,dict(eye='sly',mouth='smirk',aR=(.2,.3),turn=-.4))],t,32),1,1.72))
            ap(('dise',P(-10.15,3.55),act([(0,dict(pL='plan',aL=(-.17,.17),aR=(.2,.3),bR=-.03,eye='n',mouth='smile',turn=.3)),(19.25,dict(mouth='a',eye='n',aR=(.24,.36),bh=1,turn=.0)),(20.4,dict(eye='half',mouth='smirk',aR=(.13,.42),bR=-.12,look=(0,.2),brow=.5,tilt=-.08)),(21.0,dict(eye='wide',mouth='grin',aR=(.2,.6),aL=(-.18,.24)))],t,33),1,1.84))
    if b=='B':
        a=abs(math.sin(t*7));ap(('cy',P(15.8,.55),act([(0,dict(aL=(.13,.16+.10*a),aR=(.19,.16+.10*a),lean=.12+.08*a,eye='squeeze',mouth='grit',sweat=1,legs='split'))],t,41),1,1.8))
        ap(('di',P(20.9+.9*(t-23)*(t<27),1.2),act([(0,dict(legs='walk',ph=-(t*5.6),aR=(.2,.05),aL=(-.15,.06),eye='n',mouth='smile',turn=.6))],t,42),1,1.8))
        ap(('al',P(26.9,.9),act([(0,dict(eye='n',mouth='flat',look=(0,.7),aL=(-.15,.34),bL=-.12)),(25.0,dict(eye='happy',mouth='grin',aL=(-.16,.55),aR=(.16,.55),bL=.05,bR=-.05))],t,43),1,1.8))
        dx=dozX(t);ap(('doz',(dx+1.0,-1.62,hz(dx+1,-1.6)+1.0),act([(0,dict(legs='sit',hip=.345,aL=(.16,.10),aR=(.2,.13),eye='half',mouth='grin',turn=.5,tilt=.05*math.sin(t*20)))],t,44),-1,1.7))
        ap(('son',P(42.2,1.35),act([(0,dict(aR=(.15,.45),bR=.11,aL=(-.17,.05),eye='closed',mouth='smile',tilt=.12*math.sin(t*12.6))),(29.7,dict(eye='happy',mouth='grin',aL=(-.2,.36)))],t,45),1,1.8))
        z=hz(34,103.2)+.8;bob=.02*math.sin(t*12.6)
        ap(('ge1',(32.4,102.75,z),act([(0,dict(aR=(.17,.44),bR=.10,eye='half',mouth='flat',look=(.4,0),tilt=.15,turn=.2)),(34.1,dict(eye='wide',mouth='o',look=(0,0),bh=1,tilt=.22)),(35.4,dict(aR=(.24,.36),bR=-.02,eye='n',mouth='a',tilt=0,look=(-.3,0),turn=-.2)),(35.65,dict(aR=(.19,.38),mouth='e')),(35.9,dict(aR=(.25,.36),mouth='a',look=(.2,0))),(36.15,dict(aR=(.2,.39),mouth='O',eye='wide'))],t,46),1,1.8))
        ap(('ge2',(34.9,102.75,z),act([(0,dict(eye='n',mouth='flat',look=(-.5,0),turn=-.4)),(34.3,dict(aL=(-.17,.44),bL=-.10,eye='n',mouth='sad',brow=-1,sweat=1,turn=0,look=(0,.3))),(36.1,dict(eye='wide',mouth='O',aL=(-.16,.52),aR=(.16,.52),sweat=2))],t,47),1,1.74))
        ap(('ofi',(37.6,102.75,z),act([(0,dict(pR='bino',aR=(.0,.425),bR=-.13,aL=(-.02,.41),bL=.13,armsfront=1,mouth='flat')),(36.75,dict(pR=None,armsfront=0,aR=(.27,.36),bR=-.02,aL=(-.15,.10),bL=.09,brow=1.2,eye='n',mouth='O')),(37.5,dict(aR=(.22,.55),mouth='grit'))],t,48,(36.8,37.45)),1,1.88))
        for k in range(4): ap((('ge1','ge2')[k%2],P(24.5+k*7.2+1.35,107.3,0),act([(0,dict(eye='n',mouth='flat')),(36.8+.05*k,dict(aL=(-.2,.24),aR=(-.12,.2),lean=-.2,eye='squeeze',mouth='grit',legs='split'))],t,50+k),1,1.78))
    if b=='C':
        z=hz(34,103.2)+.8
        for i,(lk,x) in enumerate((('ge1',32.4),('ge2',35.7),('ofi',38.3))): ap((lk,(x,102.75,z),act([(0,dict(back=1,aL=(-.16,.05),aR=(.16,.05)))],t,60+i),1,1.8))
        ap(('ge1',(-145.2,99.6,hz(-145.2,99.6)),act([(0,dict(pR='rod',aR=(.17,.17),bR=-.05,aL=(-.1,.12),eye='half',mouth='flat',turn=-.2)),(44.55,dict(eye='n',look=(-.9,0),mouth='flat',turn=-.5)),(44.95,dict(eye='wide',mouth='wob',look=(-.4,.2),sweat=1,brow=-1,turn=0)),(45.35,dict(pR=None,aL=(-.15,.60),aR=(.15,.60),bL=.05,bR=-.05,mouth='wob',sweat=2,hatup=.012))],t,64),-1,1.8))
        for i in range(5): # hombres en las barcas
            bx,by=boat(i,t);ap((('al','cy','di','bo')[i%4],(bx+.3,by-.1,-1.12),act([(0,dict(legs='sit',eye='n',mouth='grit' if i%2 else 'smile',aR=(.2,.1+.05*math.sin(t*8+i)),turn=.4))],t,66+i),1,1.7))
    if b=='D':
        if t<49.6:
            for i in range(46):
                x=20.0+(i*.618%1)*19+.4*math.sin(i*5);y=(-1.3+3.0*((i*7)%5)/4) if i<26 else 9.2+3.4*((i*3)%7)/6;j=abs(math.sin(t*(6+i%3)+i*1.7))
                lk=('al','bo','cy','di','pint','arte','dise','son')[i%8];ap((lk,P(x,y),act([(0,dict(eye=('happy','n','wide')[i%3],mouth=('grin','smile','O')[i%3],aL=(-.16,.55) if i%2 else (-.19,.1),aR=(.16,.55+.05*j) if i%3 else (.2,.16),dy=.05*j*(i%4!=0),pR='brush' if lk in('pint','arte') else None))],t,70+i),1 if i%2 else -1,1.74+.03*(i%4)))
        if t>49.9:
            p0,e,sq=tankD(t);tx=p0.x if t<POPT else tankD(POPT-.001)[0].x;wk=t<54.55;up=.50
            for i,(lk,lx,ly) in enumerate((('al',-1.75,-1.72),('bo',1.65,-1.72),('cy',-1.75,1.72),('di',1.7,1.72))):
                base=dict(UP,aL=(-.13,up),aR=(.13,up),legs='walk' if wk else 'wide',ph=-(t*7+i),eye='happy',mouth='smile')
                c=[(0,base),(52.9,dict(eye='half',mouth='smirk')),(54.75+.05*i,dict(eye='n',mouth='flat',look=(.3,.6))),(POPT+.02,dict(eye='wide',mouth='O',look=(-.2,1),armsfront=0,aL=(-.19,.30),aR=(.19,.30),hatup=.05)),(55.7,dict(mouth=('wob','grit','O','wob')[i],hatup=0,look=(-.3,1),tilt=.18))]
                if lk=='cy' and t>POPT: # se queda colgado
                    M=Matrix.Translation(p0)@Euler(e).to_matrix().to_4x4();q=M@V((3.4,0,1.9));ap((lk,(q.x,q.y,q.z-1.62),act([(0,dict(UP,legs='hang',ph=t*16,eye='wide',mouth='O',aL=(-.05,.64),aR=(.06,.64),sweat=2))],t,90),1,1.8));continue
                ap((lk,P(tx+lx,ly),act(c,t,80+i),1,1.8))
            for k,(lk,x,y) in enumerate((('fr1',3.7,-3.3),('fr2',4.9,-3.0))):
                ap((lk,P(x-.6,y-.4),act([(0,dict(eye='n',mouth='smile',turn=-.5,aL=(-.2,.2),bL=-.05)),(53.0,dict(eye='half',mouth='smirk',bh=1,one=1,aR=(.13,.40),bR=-.12)),(POPT+.05,dict(eye='wide',mouth='O',look=(-.5,1),hatup=.09,aL=(-.18,.5),aR=(.18,.5),bR=-.05)),(55.8,dict(hatup=0,mouth='O' if k else 'grin',tilt=-.15))],t,95+k),1,1.76))
    return A
def dozX(t): return 36.5-5.2*max(0,t-25.5)
def boat(i,t): return (-139-i*5.5-(26 if i>2 else 0)+.4*math.sin(t+i),66+((i*7)%4)*4+2.6*(t-42))
class Stage:
    def __init__(s,st=7):
        s.trash=[];s.st=st;s.sc=bpy.context.scene;s.W=world.build();s.pool=[];s.fx=[];s.block=None;C=s.sc.collection
        if st>=6: s.mkfx()
        s.rings=[]
        b=kit.B();b.tube([(math.cos(a)*1,0,math.sin(a)*1) for a in np.linspace(0,2*pi,65)[:-1]],.016,glow('ring','#ffb85a',1.5),8,True);r=b.finish('onda');s.rings=[r]+[kit.inst(r,(0,0,0)) for _ in range(5)]
        s.fog=fog_all() if st>=6 else None
        s.par0=s.W['tank'].data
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
        s.block=b;s.mood=BL[b][2];s.sun=set_world(s.sc,s.mood,0,plain=s.st<3);L=bpy.data.objects['SUN'];L.hide_render=s.st<3
        if s.st<4: s.sc.view_layers[0].material_override=clay_mat(.5 if s.st==1 else .62,s.st==1)
        for o in s.W['lantern']: bpy.data.objects[o['L']].data.energy=170 if s.mood=='night' else 0
        s.tint=dict(day=(1,.985,.95),night=(.66,.74,1.0),dawn=(1.0,.86,.74),gold=(1,.94,.84))[s.mood]
        if s.fog:
            c,d=dict(day=('#a9cdec',520),night=('#2a4478',300),dawn=('#f0b58a',640),gold=('#f3d7ac',430))[s.mood];s.fog.nodes['E'].inputs[0].default_value=hexc(c);s.fog.nodes['D'].outputs[0].default_value=1/d
    def update(s,b,t,res=(1080,1920)):
        s.set_block(b);W=s.W;far=(0,-600,0)
        for o in W['bikes']+W['boats']+W['real']+[W['dozer']]+s.rings: o.location=far
        p,d,fov=cam_at(b,t);gz=max(hz(p.x,p.y)+.35,-1.2 if 60<p.y<98 else -9);p.z=max(p.z,gz)
        cam=s.sc.camera;cam.location=p;cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler();cam.data.angle=math.radians(fov)
        T=W['tank'];T.rotation_mode='XYZ';W['plug'].hide_render=False
        if b=='A':
            x,l,yaw,sq=tankA(t);T.location=(x,0,hz(0,0)+l);T.rotation_euler=(.015*math.sin(t*4),.02*math.sin(t*3.3),yaw);T.scale=(1/math.sqrt(sq),1/math.sqrt(sq),sq)
            for k,o in enumerate(W['bikes']): bx=bikeX(t,k);y=(-8.55,-9.55)[k];o.location=(bx,y+.02,hz(bx,y)+.02);o.rotation_euler=(0,-.10*math.exp(-6*max(0,t-8))*(t>7.6),0)
        elif b=='D':
            q,e,sq=tankD(t);T.location=q+V((0,0,hz(0,0) if t<POPT else 0));T.rotation_euler=e;T.scale=(1/math.sqrt(sq),1/math.sqrt(sq),sq) if t<POPT else (sq,)*3
            if t>POPT: W['plug'].hide_render=True
            for k,o in enumerate(W['bikes']): o.location=P((3.7,4.9)[k]+.5,(-3.3,-3.0)[k]);o.rotation_euler=(.0,0,.1)
        else: T.location=P(0,0);T.rotation_euler=(0,0,0);T.scale=(1,1,1)
        for i,o in enumerate(W['rows']):
            j,k=divmod(i,5)
            if b=='A': t0=21.55+.045*(k*2+j*3);
            elif b=='B': t0=23.45+.5*k if j==0 else 23.3+((i*37)%17)/17*3
            else: t0=-9
            o.hide_render=(b=='A' and t<21.4)
            u=spring(t0,t,2.4,4.2) if b=='B' else spring(t0,t,2.8,5);kb=o.data.shape_keys.key_blocks['flat'] if o.data.shape_keys else None
            if b=='A' or j>=2: o.scale=(max(.02,.6+.4*u),max(.02,.6+.4*u),max(.02,u)) if t0>0 else (1,1,1)
            if kb and (j<2 or i==10): kb.value=cl(1-u,-.10,1) if t0>0 and j<2 and b=='B' else 0;o.scale=o.scale if b=='A' else (1,1,1 if j<2 else o.scale[2])
            if b=='D' and j==0: o.scale=(1,1,1+.05*math.sin(t*9+k))
        cut=-99.0
        if b=='B':
            dx=dozX(t);W['dozer'].location=(dx,-1.6,hz(dx,-1.6)+.03*math.sin(t*31));W['dozer'].rotation_euler=(.008*math.sin(t*27),.01*math.sin(t*23),pi);cut=dx-14+.6
            be=(t*2.1)%1;k=1+.055*math.exp(-6*be)*(t>28);[setattr(h,'scale',(k,k,k)) for h in W['horns']];W['truck'].scale=(1,1,1+.012*math.exp(-6*be)*math.sin(be*30)*(t>28))
            for i,o in enumerate(s.rings):
                n=math.floor((t-29.3)*2.1)-i;tb=29.3+n/2.1
                if n>=0 and t<32.95:
                    u=t-tb;sp=7*u+11*u*u;o.location=(40.4+.1*sp*.3,2.0+sp,2.75+.02*sp);k=.5+1.5*u+.8*u*u;o.scale=(k,1+k*.4,k);o.rotation_euler=(0,0,.12);o.location=far if abs(o.location.y-p.y)<2.6 else o.location
        W['tm'].node_tree.nodes['cut'].outputs[0].default_value=cut
        for k,o in enumerate(W['guns']):
            a=pi if b=='B' else 1.5*pi
            if b=='B': a=pi+.5*pi*back(36.75+.07*k,37.75+.07*k,t)
            o.rotation_euler[2]=a
        if b=='C':
            for i,o in enumerate(W['real']): y=101.5-i*8.8+2.3*(t-43.2);o.location=(-150,y,-.69 if 58<y<101 else hz(-150,y));o.rotation_euler=(.006*math.sin(t*22+i),.01*math.sin(t*19+i),pi/2)
            for i,o in enumerate(W['boats'][:5]): bx,by=boat(i,t);o.location=(bx,by,-1.62+.05*math.sin(t*3+i));o.rotation_euler=(.04*math.sin(t*2.3+i),-.05,pi/2)
        for q,t0 in((W['st1'],49.95),(W['st2'],50.72)): u=eo(t0-.14,t0,t);k=3.2-2.2*u;q.scale=(k,k,k);q.hide_render=t<t0-.14;q.location.z=.053+.5*(1-u)
        W['folder'].location.z=hz(-3.2,-3.2)+.765
        # personajes
        A=actors(b,t) if s.st>=5 else [];pf=res[1]/2/math.tan(math.radians(fov)/2);i=-1
        f=V((d.x,d.y,0)).normalized();rgt=V((f.y,-f.x,0))
        for lk,pos,par,fl,hm in A:
            v=V(pos)+V((0,0,hm*.6))-p;dep=v.dot(d)
            if dep<.35: continue
            if abs(v.dot(rgt))>dep*math.tan(math.radians(fov)/2)*res[0]/res[1]*1.05+1.7*hm*.6: continue
            i+=1;a,c,m=s.card(i);S=int(min(1250,max(70,pf*hm/dep*1.08))/32+1)*32
            im=chars.draw(lk,par,S,fl);s.nimg=getattr(s,'nimg',0)+1;Z=bpy.data.images.new('t%d'%s.nimg,im.shape[1],im.shape[0],alpha=True);Z.pixels.foreach_set((im[::-1].astype('f')/255).ravel());Z.update()
            T_=m.node_tree.nodes['T'];old=T_.image;T_.image=Z;m.node_tree.update_tag();m.update_tag()
            kk=s.tint;ex=1.0
            if s.mood=='night':
                ex=1;g_=0
                for q in W['lantern']: g_+=1/(1+((V(q.location)-V(pos)).length/2.4)**2)
                w=cl(g_*.9);kk=tuple(x+(y-x)*w for x,y in zip(kk,(1.0,.82,.58)))
            tn=m.node_tree.nodes['TINT'];tn.inputs[7].default_value=(kk[0],kk[1],kk[2],1)
            for o in(a,c): o.location=pos;o.scale=(hm,)*3;o.hide_render=False
            yaw=math.atan2(p.y-pos[1],p.x-pos[0])+pi/2 if dep>1.5 else math.atan2(-f.y,-f.x)+pi/2
            a.rotation_euler=(0,0,yaw);sa=math.atan2(s.sun.y,s.sun.x)+pi/2;df=(sa-yaw+pi)%(2*pi)-pi
            c.rotation_euler=(0,0,sa+(pi if abs(df)>pi/2 else 0))
        for a,c,m in s.pool[i+1:]: a.hide_render=c.hide_render=True
        if s.st>=6: s.air(b,t,p,d)
    def air(s,b,t,p,d):
        out=[];M=s.mood;du=dict(day=(.80,.62,.42),night=(.20,.22,.36),dawn=(.95,.68,.46),gold=(.95,.76,.50))[M]
        def puff(pos,sz,col,a,k=0): out.append((pos,sz,col,a,k))
        def burst(t0,c,n,spd,sz,life=.9,col=du,al=.75,up=.8,sd=0):
            u=t-t0
            if not 0<=u<life:return
            r=random.Random(sd+int(t0*100))
            for i in range(n):
                a=2*pi*(i+r.random()*.6)/n;v=spd*(.6+.6*r.random());q=1-math.exp(-3.2*u);puff((c[0]+math.cos(a)*v*q,c[1]+math.sin(a)*v*q,c[2]+.15+up*q*r.random()),sz*(.5+1.1*q)*(.7+.6*r.random()),col,al*(1-u/life)**1.3,i%2)
        # motas flotando
        r=random.Random(5)
        for i in range(34):
            v=V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.6,.8)))*5;c=V(((v.x+t*.25+p.x*-1)%10-5,(v.y+t*.15-p.y)%10-5,(v.z+.2*math.sin(t+i)-p.z)%7-3.5));w=p+c
            if w.z>hz(w.x,w.y)+.1: 
                if M=='night': puff(w,.11,(1.8,1.7,.6),.9*max(0,math.sin(t*2.2+i*1.9)),2)
                else: puff(w,.05,(1.15,1.05,.8),.65,2)
        # humo lejano
        for j,(x,y) in enumerate(((-58,190),(20,215),(95,180),(-190,150))):
            for i in range(6): u=((i+t*.18)%6)/6;puff((x+26*u*u,y,6+46*u),7+22*u,tuple(c*(.45 if M=='night' else .9) for c in (.62,.60,.70)),.42*(1-u),i%2)
        if b=='A':
            burst(.35,(0,-1.2,.05),14,2.6,.9);burst(17.10,(0,0,.05),22,4.6,1.5);burst(17.45,(0,0,.05),10,3,1)
            for k in(0,1):
                bx=bikeX(t,k);y=(-8.55,-9.55)[k]
                for i in range(6):
                    u=((t*2.2+i/6)%1);tb=t-u/2.2
                    if 4.3<tb<8.05: xx=bikeX(tb,k)-.6;puff((xx,y+.1*math.sin(i*9),hz(xx,y)+.1+.45*u),.25+.7*u,du,.5*(1-u)*(2.0 if tb>7.4 else .8),i%2)
            for i in range(20):
                if t>21.4: j,k=divmod(i,5);o=s.W['rows'][i];burst(21.55+.045*(k*2+j*3),tuple(o.location),5,3.0,1.6,.8,sd=i)
        if b=='B':
            for o in s.W['lantern']: puff(V(o.location)+V((0,0,.16)),1.9+.12*math.sin(t*17+o.location.x),(2.2,1.15,.4),.55,2);puff(V(o.location)+V((0,0,.16)),5,(1.3,.6,.22),.18,2)
            for k in range(5): o=s.W['rows'][k];burst(23.45+.5*k,tuple(o.location),7,2.8,1.2,.9,col=(.34,.34,.46),al=.6,sd=k)
            dx=dozX(t)
            for i in range(7): u=(t*1.6+i/7)%1;puff((dx-.6+2.6*u,-1.8+.2*math.sin(i*5),2.7+1.6*u),.3+1.1*u,(.10,.10,.15),.7*(1-u),i%2);puff((dx-2.3-.5*u,-1.6+1.2*math.sin(i*2.4),.2+.5*u),.5+.8*u,(.30,.25,.27),.5*(1-u),i%2)
            puff((dx-1.7,-1.9,1.6),2.0,(1.6,1.3,.8),.35,2)
            if t>36.6:
                for k in range(4): burst(36.8+.07*k,P(24.5+k*7.2,106.2),8,2.4,1.1,1,col=(.36,.36,.5),al=.6,sd=k)
            for i in range(12): puff((8+i*5+2*math.sin(t*.3+i),78+9*math.sin(i*4),-.1),(20,1,2.7),(.34,.44,.72),.22,2)
        if b=='C':
            for i in range(16): puff((-175+i*14+3*math.sin(t*.4+i),78+9*math.sin(i*4),-.1),(26,1,2.7),(1.0,.82,.70),.26,2)
            for i in range(6):
                y=101.5-i*8.8+2.3*(t-43.2)
                for q in range(3): u=(t*1.5+q/3+i*.2)%1;puff((-150+.3*math.sin(q*9),y-2.9-1.6*u,.9+.8*u),.4+1.2*u,(.55,.46,.44),.55*(1-u),q%2)
            for i in range(5):
                bx,by=boat(i,t)
                for q in range(4): u=(t*1.8+q/4)%1;puff((bx+.5*math.sin(q*7)*u,by-2.6-2.0*u,-1.35+.25*u*(1-u)*4),.3+.9*u,(1.1,1.05,1.0),.6*(1-u),q%2)
        if b=='D':
            burst(49.95,(-3.2,-3.2,hz(-3.2,-3.2)+.78),8,.5,.10,.4,al=.35,up=.03);burst(50.72,(-3.2,-3.2,hz(-3.2,-3.2)+.78),8,.5,.10,.4,al=.35,up=.03)
            if t>POPT:
                burst(POPT,(0,-1.6,2.2),14,2.2,.7,.7,col=(1.1,1.08,1.0),al=.9)
                for i in range(26):
                    tb=t-i*.032
                    if tb<POPT: break
                    q,e,_=tankD(tb);u=i*.032;M_=Matrix.Translation(q)@Euler(e).to_matrix().to_4x4();w=M_@V((.55,-1.7-1.5*u,1.5));puff((w.x,w.y,w.z-.6*u),.35+2.0*u,(1.1,1.06,.98),.85*(1-u/.85),i%2)
        ro=d.to_track_quat('-Z','Y')@Euler((-pi/2,0,0)).to_quaternion();ro=ro.to_euler()
        out=[o for o in out if (V(o[0])-p).dot(d)>.4][:len(s.fx)]
        for o,(pos,sz,col,a,k) in zip(s.fx,out): o.data=s.fxm[k];o.location=pos;o.scale=sz if hasattr(sz,'__len__') else (sz,)*3;o.rotation_euler=(0,0,ro.z) if hasattr(sz,'__len__') else ro;o.color=(*col,cl(a));o.hide_render=False
        for o in s.fx[len(out):]: o.hide_render=True
