import ritmo
from ritmo import tau,m as mt_
import bpy,math,random,numpy as np
from mathutils import Vector as V, Matrix, Euler
import kit,world,world2,chars
from world import P,hz,H
from mats import *
from mats2 import set_world
pi=math.pi;FPS=30
BL=dict(A=(0,23.30,'day'),B=(22.90,39.00,'night'),C=(38.60,46.20,'dawn'),D=(45.80,ritmo.TEND,'gold'))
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
FX=-144.6;FY=next(y for y in np.arange(92,103,.05) if hz(-144.6,y)>-1.38)
CAM=dict(
A=[(0,(5.7,-6.2,.95),(.70,-.5,2.45),66),(1.9,(3.5,-7.0,.95),(.50,-.4,2.5),64),(3.0,(3.0,-6.6,1.05),(.9,-.8,2.3),60),(3.55,(2.9,-5.0,1.35),(1.62,-1.75,1.85),52),(4.45,(2.75,-4.7,1.4),(1.62,-1.75,1.8),48),
 (5.30,(6.4,-5.7,1.55),(-1.2,-8.9,1.75),58),(6.6,(5.6,-6.2,1.45),(-.6,-8.95,1.6),52),(7.45,(5.3,-6.5,1.35),(1.2,-8.8,1.55),48),(8.2,(4.9,-6.8,1.35),(1.6,-8.6,1.5),44),(8.55,(5.6,-8.2,1.6),(1.6,-7.0,1.6),54),(8.95,(4.4,-12.0,2.1),(.9,-1,2.15),58),(9.5,(3.6,-9.4,1.8),(1.4,-1.7,1.9),54),
 (10.1,(2.9,-5.4,1.45),(1.72,-1.75,1.85),49),(11.4,(2.5,-4.75,1.45),(1.70,-1.75,1.78),46),(12.2,(2.45,-4.7,1.5),(1.66,-1.75,1.8),46),(12.65,(2.3,-4.4,2.3),(1.5,-1.4,2.75),50),(13.1,(2.0,-3.5,3.0),(1.62,-1.3,3.02),48),(14.05,(1.85,-3.15,2.98),(1.64,-1.3,3.03),44),(14.6,(3.7,-6.6,1.2),(.95,-.8,2.15),60),(15.75,(3.2,-6.9,1.15),(.8,-.7,2.25),60),(16.1,(3.1,-7.6,1.3),(.5,-.5,2.6),62),(16.8,(2.4,-9.0,1.4),(.2,0,2.0),60),
 (17.45,(-3.6,-4.8,1.9),(-10.6,3.0,1.7),58),(17.95,(-7.4,-.9,1.65),(-11.0,3.0,1.6),52),(18.45,(-9.4,-1.6,1.6),(-13.2,3.2,1.7),50),(18.95,(-10.4,-1.4,1.6),(-14.0,3.4,1.75),50),(19.5,(-8.9,-.9,1.55),(-9.95,3.5,1.6),50),(21.1,(-9.0,-.2,1.5),(-9.9,3.5,1.55),46),(21.7,(-5.5,-6,4.5),(10,8,1.2),62),(23.4,(8.5,-9.0,6.4),(28,12,.6),62)],
B=[(22.8,(13.6,-3.6,1.15),(16.0,2.6,1.75),58),(23.7,(15.0,-3.4,1.2),(18.6,3.4,1.85),58),(24.6,(18.2,-3.2,1.2),(23.6,3.6,1.8),56),(25.6,(22.2,-3.9,1.25),(29.4,1.2,1.8),56),(26.4,(23.6,-4.9,1.3),(31.0,-.8,1.7),54),(27.2,(24.8,-5.0,1.35),(27.8,-1.4,1.75),56),(27.85,(32.6,-4.4,2.5),(38.0,.4,2.4),58),(28.45,(35.4,2.4,4.7),(39.9,.6,2.3),60),(28.8,(37.0,6.6,4.2),(40.4,1.2,2.3),60),(29.2,(41.0,9.4,2.2),(41.0,1.6,2.3),58),(30.7,(41.4,8.7,1.7),(41.05,1.6,2.25),54),
 (31.25,(41.9,14,5.2),(41.8,6.5,4.2),62),(31.8,(43,34,9.5),(52,42,8.0),64),(32.4,(39,74,6.0),(36.2,94,2.6),60),(32.95,(35.9,96.0,2.45),(33.8,102.6,2.15),52),(34.2,(34.9,96.9,2.35),(33.7,102.6,2.15),46),(35.05,(34.6,97.3,2.3),(33.9,102.6,2.1),44),(35.5,(33.6,97.9,2.3),(32.5,102.6,2.05),42),(36.4,(33.2,98.3,2.3),(32.45,102.6,2.05),36),(36.8,(37.9,97.2,2.6),(37.4,103,2.05),44),(37.9,(38.0,97.7,2.6),(37.6,103,2.0),40),(39.1,(39.0,95.8,3.8),(37.0,104.5,2.1),52)],
C=[(38.5,(34.9,107.6,3.5),(34.3,94,1.75),56),(39.3,(34.8,106.6,3.4),(34.1,80,1.7),50),(40.9,(34.6,104.9,3.2),(33.6,30,.8),19),(41.35,(33,101,5.0),(20,40,.8),44),(41.8,(8,92,8),(-40,76,3),62),(42.4,(-96,80,8),(-135,79,1.6),64),(42.9,(-134.0,68,3.6),(-149,78,.6),58),(43.8,(-138.8,78,1.1),(-149.5,86,.9),54),(44.4,(-139.9,FY-4.3,.05),(FX-.5,FY+.2,.05),50),(46.3,(-140.9,FY-3.2,-.25),(FX-.2,FY+.1,.0),44)],
D=[(45.7,(22.6,-6.2,1.4),(28,3,1.9),62),(46.9,(26.6,-7.2,1.9),(29.5,4,1.8),62),(48.3,(24.4,-11.8,5.6),(29,8,1.4),60),(48.8,(12,-10.4,4.6),(2,-3,1.4),58),(49.4,(-2.75,-4.45,1.98),(-3.18,-3.2,.86),46),(51.0,(-2.95,-4.20,1.86),(-3.2,-3.2,.86),42),(51.7,(.4,-9.4,1.5),(-4.6,-.9,2.2),60),(53.6,(4.1,-9.2,1.15),(.3,-.8,2.2),60),
 (54.6,(2.6,-5.2,2.5),(.45,-1.4,2.95),50),(55.08,(1.2,-3.6,2.85),(.25,-1.4,2.98),42),(55.40,(3.9,-9.8,1.2),(.4,-.6,3.2),62),(56.1,(3.9,-10.4,1.1),(-.3,1.5,6.0),64),(57.0,(3.8,-10.5,1.1),(-.4,1.8,5.6),62)])
_ck={}
def birds(S,b,t):
    if not hasattr(S,'bd'):
        S.bd=[]
        for i in range(9):
            q=kit.B();q.add([(0,.16,0),(0,-.16,0),(.42,.02,0),(.75,-.12,0),(-.42,.02,0),(-.75,-.12,0),(0,.30,0),(.08,-.34,0),(-.08,-.34,0)],[(0,1,2),(0,2,3),(1,0,4),(0,4,5),(6,0,1),(1,7,8)],S.W['M']['soot']);o=q.finish('pajaro');o.shape_key_add(name='B');k=o.shape_key_add(name='up')
            for j,z in((2,.22),(3,.55),(4,.22),(5,.55)): k.data[j].co.z=z
            S.bd.append(o)
    r=random.Random(2)
    for i,o in enumerate(S.bd):
        x0,y0,z0=dict(A=(-34,58,17),B=(0,-900,0),C=(-196,104,15),D=(-8,60,19))[b];o.location=(x0+i*3.1+r.uniform(-2,2)+3.2*(t%25),y0+r.uniform(-5,5)+abs(i-4)*1.8,z0+r.uniform(-1.5,1.5)+.5*math.sin(t*2+i));o.rotation_euler=(0,0,-pi/2);o.data.shape_keys.key_blocks['up'].value=.5+.5*math.sin(t*13+i*1.7);o.scale=(1.1,)*3
def cam_at(b,t):
    if b not in _ck:
        K=CAM[b];T=[k[0] for k in K];ps=np.array([k[1] for k in K],float);d=np.array([np.array(k[2],float)-np.array(k[1],float) for k in K]);yaw=np.unwrap(np.arctan2(d[:,1],d[:,0]));pit=np.arctan2(d[:,2],np.hypot(d[:,0],d[:,1]));_ck[b]=(T,ps,yaw,pit,np.array([k[3] for k in K],float))
    T,ps,yaw,pit,fv=_ck[b];w=np.array([-.12,-.08,-.04,0,.04,.08,.12]);g=np.exp(-(w/.07)**2);g/=g.sum();q=t+w;f=lambda y:float((pchip(T,y,q)*g).sum())
    p=V([f(ps[:,i]) for i in range(3)]);y=f(yaw)+.006*math.sin(t*1.3)+.003*math.sin(t*2.9+1);z=f(pit)+.005*math.sin(t*1.7+2);p+=V((.03*math.sin(t*1.1),.03*math.cos(t*.9),.02*math.sin(t*1.6)))
    return p,V((math.cos(z)*math.cos(y),math.cos(z)*math.sin(y),math.sin(z))),f(fv)
# ------------------------------------------------ actuacion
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
UP=dict(aL=(-.235,.50),aR=(.235,.50),bL=.10,bR=-.10,armsfront=1,legs='wide',gL=1,gR=1)
# ------------------------------------------------ estado del mundo en t
def tankA(t):
    lift=1.26+.24*back(.25,.9,t)+.02*math.sin(t*5);yaw=-.10+.16*es(0,4.5,t)+.10*es(9,16,t);sq=1;x=0
    if t>15.95:
        u=t-15.95;lift=1.5+4.2*u-9.0*u*u if u<.70 else 0
        lift=max(0,lift);t1=15.95+.703
        if t>=t1: a=t-t1;sq=1-.22*math.exp(-3.2*a)*math.cos(a*15);lift=.30*abs(math.sin(a*6))*math.exp(-2.6*a)
        elif u<.12: sq=1-.10*math.sin(u/.12*pi)
        else: sq=1.06
    return x,lift,yaw,sq
POPT=55.14
def tankD(t):
    x=-8.2+7.8*es(50.6,54.6,t);lift=1.42+.04*abs(math.sin(t*6.2));yaw=.05;sq=1+(.05*math.sin(t*46)*es(54.6,55.1,t))
    if t<POPT: return V((x,0,lift)),(0,0,yaw),sq
    u=t-POPT;r=2.6*min(1,u*1.6);a=u*7.5;return V((x-1.6*u+r*math.sin(a)*.8,3.0*u+r*(1-math.cos(a))*.35,lift+5.2*u+1.0*math.sin(a*1.3)*min(1,u))),(math.sin(u*9)*.7,-.5-.5*math.sin(u*6),yaw+u*5.5),1-.30*es(0,2.2,u)
def bikeX(t,k): 
    s=(1.9,3.5)[k];t0=(8.0,8.12)[k];u=max(0,t0-t);return s-(3.9*u-0*u if u>.45 else 3.9*u*u/.9+(.0) ) - (0 if u<=.45 else -.0) if u<=.45 else s-3.9*(u-.225)
def actors(b,t):
    """lista de (look, pos, param, flip, escala)"""
    A=[];ap=A.append
    def hold(pr,T,lx,ly,a=1,b_=1):
        g=1 if ly>0 else -1;pr['WL']=T@V((lx-.40,g*1.42,.16));pr['WR']=T@V((lx+.40,g*1.42,.16));pr['grip']=1;return pr
    if b=='A':
        x,lift,yaw,sq=tankA(t);R=Matrix.Rotation(yaw,3,'Z');sl=lambda lx,ly:tuple(R@V((lx,ly,0)));TT=Matrix.Translation((x,0,hz(0,0)+lift))@Matrix.Rotation(yaw,4,'Z')
        fr=dict(gL=0,gR=0,armsfront=0,legs='stand',sweat=0,red=0,purple=0,blue=0,brow=0,hs=(1,1),bulge=0)
        fall=[(15.92,dict(aL=(-.17,.56),aR=(.17,.56),bL=.05,bR=-.05,gL=0,gR=0,eye='happy',mouth='laugh',brow=0,sweat=0,armsfront=0,red=0,blue=0,purple=0,hs=(.95,1.08))),(16.55,dict(aL=(-.22,.10),aR=(.22,.10),bL=.07,bR=-.07,hs=(1.05,.95),pink=.5)),(16.9,dict(hs=(1,1)))]
        for i,(lk,lx,ly) in enumerate((('al',-1.80,-1.75),('bo',1.62,-1.75),('cy',-.75,1.75),('di',2.35,1.75))):
            q=sl(lx,ly);bk=es(16.1,16.6,t)*1.3;px,py=q[0]+(.5*bk if lx>0 else -.5*bk),q[1]+(-1 if ly<0 else 1)*bk*.75
            if lk=='bo': c=[(0,dict(UP,eye='squeeze',mouth='grit',brow=1.3,sweat=2,red=.80,hs=(1.07,.94),turn=-.3)),(1.55,dict(eye='wide',mouth='rage',red=1,hs=(1.0,1.05),bulge=.2)),(2.45,dict(eye='squeeze',mouth='grit',hs=(1.09,.92))),(3.3,dict(eye='bulge',mouth='rage',red=1,bulge=.6,hs=(.96,1.10),look=(0,0),turn=.1)),(4.6,dict(eye='half',mouth='flat',sweat=0,brow=0,red=.25,bulge=0,hs=(1,1),turn=.3)),(9.55,dict(eye='half',mouth='smirk',look=(.5,-.2),red=0,pink=.7,gR=0,aR=(.235,.22),bR=.07,bh=1,one=1,tilt=.12,turn=.45)),(10.7,dict(mouth='e',aR=(.255,.30),tilt=-.06,turn=.25)),(11.45,dict(eye='happy',mouth='laugh',aR=(.23,.20),tilt=.1,pink=1)),(12.2,dict(eye='sly',mouth='smirk',turn=-.4,look=(-.8,.6)))]+[(14.40,dict(eye='half',mouth='smirk',gL=1,gR=0,aR=(.12,.10),bR=-.10,look=(0,0),bh=1,one=1,turn=.3,tilt=.1)),(15.1,dict(eye='happy',mouth='grin',tilt=-.08,pink=1))]+fall
            elif lk=='al': c=[(0,dict(UP,mouth='puff',eye='wide',purple=.75,sweat=2,hs=(1.10,.97),turn=.4,brow=.5)),(1.3,dict(eye='squeeze',mouth='grit',purple=.3,red=.9,brow=1.2,hs=(1.08,.93))),(2.6,dict(mouth='puff',eye='bulge',purple=1,red=0,bulge=.3,hs=(1.12,1.0))),(4.6,dict(eye='n',mouth='wob',look=(.8,0),turn=.4,purple=0,blue=.4,hs=(1,1),bulge=0)),(9.2,dict(eye='half',mouth='smile',blue=0)),(14.2,dict(fr,aL=(-.20,.03),aR=(.14,.30),bR=-.10,pR='mug',eye='n',mouth='smile',turn=.4)),(14.9,dict(aR=(.075,.35),bR=-.14,eye='happy',pink=.6)),(15.9,dict(pR=None))]+fall
            elif lk=='cy': c=[(0,dict(UP,eye='squeeze',mouth='rage',red=.9,brow=1.2,sweat=2,turn=.2)),(2.0,dict(eye='wide',mouth='grit',brow=-1)),(5,dict(eye='half',mouth='smile',red=.2)),(14.2,dict(fr,aL=(-.19,.12),bL=.09,aR=(.19,.12),bR=-.09,eye='happy',mouth='grin'))]+fall
            else: c=[(0,dict(UP,eye='wide',mouth='wob',blue=.75,brow=-1.2,sweat=2,turn=-.4)),(2.3,dict(eye='squeeze',mouth='grit',blue=.2,red=.6,brow=1)),(5,dict(eye='half',mouth='smile',blue=0,red=0)),(14.2,dict(fr,aL=(-.17,.55),aR=(.17,.55),eye='happy',mouth='laugh'))]+fall
            pr=act(c,t,i*3+1,(10.72,12.16) if lk=='bo' else None);hold(pr,TT,lx,ly);ap((lk,P(px,py),pr,1,1.8))
        for k,(lk,y) in enumerate((('fr1',-8.55),('fr2',-9.6))):
            if t>4.2 and t<17.4:
                bx=bikeX(t,k);ts=(8.0,8.12)[k];mv=t<ts;ph=(bx)*2.0+k;gz=hz(bx,y)+.02
                c=[(0,dict(legs='pedal',hip=.545,gL=1,gR=1,bL=.07,bR=.05,lean=.10,eye='happy' if k==0 else 'half',mouth='smile' if k==0 else 'flat',turn=.6,pink=.4)),(5.9+.35*k,dict(eye='happy',mouth='laugh') if k==0 else dict(eye='sly',mouth='smirk')),(6.95+k*.12,dict(eye='wide',mouth='o',look=(.2,.6),turn=.1,pink=0)),(7.5+k*.1,dict(eye='bulge',mouth='scream',bh=1.4,lean=-.10,turn=0,look=(.1,.5),hatup=.07,hatr=.15,blue=.55,bulge=.7,hs=(.92,1.14))),(8.1,dict(hatup=.02,hatr=0,blue=.9,mouth='O' if k==0 else 'wob',tilt=.12*(1-2*k),hs=(1,1),bulge=.3))]
                q=act(c,t,20+k,ph=ph);q['back']=1 if 8.66<t<9.75 else 0;tl=-.10*math.exp(-6*max(0,t-ts))*(t>7.6)
                q['WL']=V((bx+.12,y+.27,gz+.99));q['WR']=V((bx+.12,y-.27,gz+.99))
                for kk,s_ in(('WFL',1),('WFR',-1)): q[kk]=V((bx-.08+s_*.17*math.cos(-ph),y+s_*.12,gz+.36+s_*.17*math.sin(-ph))) if (mv or s_>0) else V((bx-.05,y-.34,gz+.02))
                ap((lk,(bx-.27,y,gz),q,-1,1.75))
        if t>16.6:
            Rp=Matrix.Rotation(-.35,3,'Z');q=Rp@V((-1.75,-2.0,0));w=math.sin(t*13)*.05;st=Rp@V((-1.0,-1.40,0));zt=hz(-13,5)+1.5
            pr=act([(0,dict(pR='brush',gR=1,paR=.35,bR=-.1,pL='palette',aL=(-.17,.13),eye='half',mouth='tiny',turn=.6,look=(.6,.2))),(18.50,dict(eye='happy',mouth='laugh',turn=.0,tilt=-.1,pink=.9,hs=(1.05,.96))),(19.6,dict(eye='half',mouth='tiny',turn=.6,tilt=.1))],t,31);pr['WR']=V((-13+st.x-.36,5+st.y-.1,zt-.12+w));ap(('pint',P(-13+q.x,5+q.y),pr,1,1.8))
            ap(('arte',P(-11.15,2.55),act([(0,dict(pR='brush',aR=(.22,.3),paR=.8+w*6,aL=(-.2,.12),bL=.1,eye='n',mouth='smile')),(17.75,dict(eye='happy',mouth='laugh',aR=(.19,.55),paR=1.2,bR=-.06,tilt=.12,pink=.8)),(18.75,dict(eye='sly',mouth='smirk',aR=(.2,.3),turn=-.4))],t,32),1,1.72))
            pr=act([(0,dict(pL='plan',aL=(-.19,.15),gR=1,bR=-.03,eye='n',mouth='smile',turn=.4)),(19.2,dict(mouth='a',eye='n',bh=1,turn=.35)),(20.05,dict(eye='sly',mouth='grin',gR=0,aR=(.15,.38),bR=-.12,look=(0,.2),brow=1.0,tilt=-.10,pink=.4,turn=-.2)),(20.8,dict(eye='bulge',mouth='laugh',aR=(.2,.62),aL=(-.2,.30),red=.45,brow=1.4,hs=(1.06,1.03),bulge=.3))],t,33,(19.3,19.95));pr['WR']=V((-9.72,4.42,hz(-9.4,4.6)+1.22+.05*math.sin(t*9)));ap(('dise',P(-10.15,3.05),pr,1,1.84))
    if b=='B':
        a=abs(math.sin(t*8));pr=act([(0,dict(gL=1,gR=1,bL=.03,bR=-.03,lean=.10+.10*a,eye='squeeze' if a<.5 else 'bulge',mouth='puff',purple=.55+.4*a,sweat=2,legs='split',turn=.5,hs=(1.06+.08*a,1.0)))],t,41);z=hz(16.6,1)+.72+.16*a;pr['WL']=V((15.45,1.0,z));pr['WR']=V((15.62,1.0,z));ap(('cy',P(14.95,.70),pr,1,1.8))
        ap(('di',P(20.4+1.3*(min(t,27)-23),1.15),act([(0,dict(legs='walk',ph=-(t*6.4),aR=(.24,.12),pR='farol',aL=(-.16,.06),eye='n',mouth='smile',turn=.6)),(24.6,dict(eye='wide',mouth='O',turn=-.5,look=(-.6,.7),bh=1)),(25.5,dict(eye='happy',mouth='grin',turn=.5,pink=.5))],t,42),1,1.8))
        ap(('so1',P(29.9,1.0),act([(0,dict(eye='n',mouth='flat',look=(0,.7),aL=(-.17,.34),bL=-.10)),(24.9,dict(eye='bulge',mouth='O',aL=(-.18,.52),aR=(.18,.52),bL=.05,bR=-.05,bulge=.4)),(25.6,dict(eye='happy',mouth='laugh',bulge=0,pink=.7))],t,43),1,1.8))
        dx=dozX(t);gz=hz(dx+1,-1.6);pr=act([(0,dict(legs='sit',hip=.345,gL=1,gR=1,bL=.03,bR=.03,eye='wide',mouth='laugh',turn=.4,brow=1.2,pink=.9,tilt=.06*math.sin(t*20),dy=.012*math.sin(t*37)))],t,44);pr['WL']=V((dx+.63,-1.42,gz+2.02));pr['WR']=V((dx+.63,-1.80,gz+2.02));ap(('doz',(dx+1.02,-1.6,gz+1.02),pr,-1,1.7))
        pr=act([(0,dict(gL=1,aR=(.17,.45),bR=.11,eye='closed',mouth='smile',tilt=.12*math.sin(t*13.2),pink=.5,turn=-.2)),(29.55,dict(eye='happy',mouth='laugh',pink=.9)),(30.4,dict(eye='bulge',mouth='grin',hs=(1.05,1.05),bulge=.3))],t,45);pr['WL']=V((42.62,2.55,hz(42.1,2.5)+.78));ap(('son',P(42.35,1.95),pr,1,1.8))
        z=hz(34,103.2)+.8;ZN=dict(legs='stand')
        ap(('ge1',(32.4,102.75,z),act([(0,dict(aR=(.215,.44),bR=.08,eye='half',mouth='tiny',look=(.4,0),tilt=.15,turn=.4)),(33.75,dict(eye='wide',mouth='O',look=(0,0),bh=1,tilt=.22,blue=.35,hs=(.96,1.08))),(35.3,dict(aR=(.27,.40),bR=-.02,eye='wide',mouth='e',tilt=0,look=(-.4,0),turn=-.2,blue=.45,hs=(1,1))),(35.6,dict(aR=(.24,.44),mouth='o',look=(0,0))),(35.85,dict(aR=(.28,.42),mouth='a',look=(.4,0))),(36.05,dict(aR=(.18,.56),aL=(-.18,.56),mouth='scream',eye='bulge',blue=.95,bulge=.7,hs=(.92,1.14),hatup=.05))],t,46),1,1.8))
        ap(('ge2',(34.9,102.75,z),act([(0,dict(eye='half',mouth='flat',look=(-.5,0),turn=-.5)),(34.05,dict(aL=(-.215,.44),bL=-.08,eye='wide',mouth='wob',brow=-1.3,sweat=2,turn=0,look=(0,.3),blue=.85)),(35.9,dict(eye='bulge',mouth='scream',aL=(-.18,.55),aR=(.18,.55),bulge=.5,blue=1,hs=(.94,1.10)))],t,47),1,1.74))
        ap(('ofi',(37.6,102.75,z),act([(0,dict(pR='bino',aR=(.0,.425),bR=-.13,aL=(-.02,.41),bL=.13,armsfront=1,mouth='flat')),(36.55,dict(pR=None,armsfront=0,aR=(.29,.40),bR=-.02,aL=(-.19,.12),bL=.09,brow=1.6,eye='n',mouth='rage',red=.9,hs=(1.08,1.02),turn=.3)),(37.25,dict(aR=(.20,.60),mouth='scream',eye='bulge',red=1,bulge=.4,hs=(1.0,1.10))),(37.85,dict(aR=(.30,.38),mouth='rage',eye='squeeze',hs=(1.10,.96)))],t,48),1,1.88))
        for k in range(4): ap((('ge3','ge4','ge2','ge3')[k],P(24.5+k*7.2+1.55,107.3,0),act([(0,dict(eye=('sly','closed','half','n')[k],mouth=('flat','o','tiny','flat')[k],turn=.5-.4*k)),(36.7+.05*k,dict(aL=(-.24,.24),aR=(-.14,.2),lean=-.2,eye='squeeze',mouth='grit',legs='split',red=.8,brow=1,sweat=1))],t,50+k),1,1.78))
    if b=='C':
        z=hz(34,103.2)+.8
        for i,(lk,x) in enumerate((('ge1',32.9),('ge2',35.5),('ofi',38.0))): ap((lk,(x,102.75,z),act([(0,dict(back=1,aL=(-.18,.05),aR=(.18,.05))),(39.6+.1*i,dict(aR=(.2,.45),bR=.10))],t,60+i),1,1.8))
        ap(('ge4',(FX,FY,hz(FX,FY)),act([(0,dict(pR='rod',aR=(.19,.17),bR=-.05,aL=(.05,.12),eye='half',mouth='flat',turn=-.3)),(44.30,dict(eye='n',look=(-.9,.3),mouth='tiny',turn=-.6)),(44.70,dict(eye='bulge',mouth='wob',look=(-.4,.2),sweat=2,brow=-1.3,turn=-.2,blue=.7,bulge=.7,hs=(.93,1.12))),(45.20,dict(pR=None,aL=(-.18,.60),aR=(.18,.60),bL=.05,bR=-.05,mouth='scream',eye='bulge',blue=1,hatup=.09,hs=(.92,1.15)))],t,64),-1,1.8))
        for i in range(5):
            bx,by=boat(i,t);bo_=.05*math.sin(t*3+i)
            for j_ in range(2): ap(((('al','so1'),('cy','so3'),('di','so2'),('bo','so4'),('so1','al'))[i][j_],(bx+.12,by-1.3+1.75*j_,-1.84+bo_),act([(0,dict(legs='none',eye=('n','squeeze','wide')[(i+j_)%3],mouth=('grit','flat','O')[(i+j_)%3],brow=.8,aR=(.21,.12+.06*math.sin(t*8+i)),turn=.4-.8*j_))],t,66+i*2+j_),1,1.7))
    if b=='D':
        if t<49.4:
            LK=('al','so1','cy','so4','pint','di','arte','so3','dise','son','so2','bo');FC=(dict(eye='happy',mouth='laugh',pink=.7),dict(eye='n',mouth='grin',brow=.5),dict(eye='wide',mouth='O',bh=1),dict(eye='sly',mouth='smirk'),dict(eye='happy',mouth='smile',pink=.9),dict(eye='bulge',mouth='scream',red=.6,bulge=.3),dict(eye='half',mouth='tiny',one=1,bh=1))
            AR_=((dict(aL=(-.19,.55),aR=(.19,.55),bL=.05,bR=-.05)),dict(aR=(.20,.58),bR=-.05),dict(aL=(-.21,.16),aR=(.21,.16),bL=.09,bR=-.09),dict(aL=(-.19,.52),bL=.05,aR=(.22,.1)),dict(aL=(.06,.14),aR=(-.05,.17),bL=-.07,bR=.07),dict())
            for i,(x,y) in enumerate(CROWD):
                j=abs(math.sin(t*(5.2+1.3*(i%4))+i*1.7))**(1.5 if i%2 else .8);lk=LK[i%12];ap((lk,P(x,y),act([(0,dict(FC[(i*5+i//7)%7],**AR_[(i*3+i//5)%6],dy=(.06*j if i%5 in(0,2) else 0),lean=(.08*math.sin(t*4+i) if i%5==1 else 0),pR='brush' if lk in('pint','arte') else None))],t,70+i),1 if i%2 else -1,1.68+.05*(i%5)))
        if t>49.9:
            p0,e,sq=tankD(t);tx=p0.x if t<POPT else tankD(POPT-.001)[0].x;wk=t<54.45;TT=Matrix.Translation(p0+V((0,0,hz(0,0) if t<POPT else 0)))@Euler(e).to_matrix().to_4x4()
            for i,(lk,lx,ly) in enumerate((('al',-1.80,-1.75),('bo',1.62,-1.75),('cy',-.75,1.75),('di',2.35,1.75))):
                c=[(0,dict(UP,legs='walk' if wk else 'wide',ph=-(t*7.4+i*1.3),eye='happy',mouth=('smile','grin','smile','laugh')[i],pink=.4,turn=.45)),(52.8,dict(eye='half',mouth='smirk')),(54.65+.05*i,dict(eye='wide',mouth='flat',look=(.3,.6),pink=0)),(POPT+.02,dict(eye='bulge',mouth='scream',look=(-.2,1),gL=0,gR=0,armsfront=0,aL=(-.22,.30),aR=(.22,.30),hatup=.10,hatr=.2*(1-i%2*2),blue=.6,bulge=.7,hs=(.92,1.15))),(55.75+.08*i,(dict(mouth='wob',eye='wide',hatup=0,hatr=0,look=(-.3,1),tilt=.18,blue=.9,hs=(1,1),bulge=.2),dict(eye='closed',mouth='flat',aR=(.06,.40),bR=-.13,armsfront=1,hatup=0,hatr=0,blue=0,red=.55,hs=(1,1),bulge=0),dict(),dict(eye='happy',mouth='laugh',aL=(-.05,.12),aR=(.05,.12),hatup=0,hatr=0,blue=0,pink=1,hs=(1.04,.96),bulge=0))[i])]
                if lk=='cy' and t>POPT:
                    q=TT@V((3.75,0,2.28));pr=act([(0,dict(UP,legs='hang',ph=t*18,eye='bulge',mouth='scream',sweat=2,blue=.9,bulge=.8,hs=(.92,1.14)))],t,90);pr['WL']=q+V((-.12,0,0));pr['WR']=q+V((.12,0,0));ap((lk,(q.x,q.y-.05,q.z-1.98),pr,1,1.8));continue
                pr=act(c,t,80+i);hold(pr,TT,lx,ly);ap((lk,P(tx+lx,ly),pr,1,1.8))
            for k,(lk,x,y) in enumerate((('fr1',3.5,-3.7),('fr2',4.75,-3.3))):
                ap((lk,P(x-.4,y),act([(0,dict(eye='n',mouth='smile',turn=-.5,aL=(-.21,.16),bL=.09,look=(-.8,.2))),(52.9,dict(eye='half',mouth='smirk',bh=1,one=1,aR=(.13,.40),bR=-.12,pink=.4)),(POPT+.05,dict(eye='bulge',mouth='scream',look=(-.5,1),hatup=.13,hatr=.2,aL=(-.19,.55),aR=(.19,.55),bR=-.05,blue=.6,pink=0,bulge=.8,hs=(.92,1.15))),(55.75+.1*k,dict(hatup=0,hatr=0,eye='happy',mouth='laugh',tilt=-.12,blue=0,pink=1,bulge=0,hs=(1.05,.96),aL=(-.06,.12),aR=(.06,.12)) if k==0 else dict(hatup=0,hatr=0,eye='closed',mouth='flat',aR=(.05,.42),bR=-.13,aL=(-.2,.05),armsfront=1,blue=0,hs=(1,1),bulge=0))],t,95+k),1,1.76))
    return A
def _crowd():
    r=random.Random(11);o=[]
    for z in range(4000):
        x=r.uniform(20,41);y=r.choice((r.uniform(-1.4,1.2),r.uniform(1.5,8.5),r.uniform(10.5,12)));tk=min(abs(x-(19+8.6*k)) for k in range(4))
        if 1.4<y<9 and tk<2.1: continue
        if all(math.hypot(x-a,(y-c)*.9)>1.05 for a,c in o): o.append((x,y))
        if len(o)>=58:break
    return o
CROWD=_crowd()
def dozX(t): return 36.5-5.6*max(0,t-25.35)
def boat(i,t): return (-138-i*3.6-(26 if i>1 else 0)+.4*math.sin(t+i),66+((i*7)%4)*4+2.6*(t-42))
class Stage:
    def __init__(s,st=7):
        s.trash=[];s.st=st;s.sc=bpy.context.scene;s.W=world.build();s.pool=[];s.fx=[];s.block=None;C=s.sc.collection
        if st>=6: s.mkfx()
        s.rings=[]
        b=kit.B();b.tube([(math.cos(a)*1,0,math.sin(a)*1) for a in np.linspace(0,2*pi,65)[:-1]],.016,glow('ring','#ffb85a',1.5),8,True);r=b.finish('onda');s.rings=[r]+[kit.inst(r,(0,0,0)) for _ in range(5)]
        for q in s.rings: q.visible_shadow=False;q.visible_diffuse=False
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
        for o in s.W['lantern']: bpy.data.objects[o['L']].data.energy=230 if s.mood=='night' else 0
        s.tint=dict(day=(1,.985,.95),night=(.66,.74,1.0),dawn=(1.0,.86,.74),gold=(1,.94,.84))[s.mood]
        if s.fog:
            c,d=dict(day=('#b4d0e8',700),night=('#2a4478',420),dawn=('#f0b58a',1150),gold=('#f3dcb8',640))[s.mood];s.fog.nodes['E'].inputs[0].default_value=hexc(c);s.fog.nodes['D'].outputs[0].default_value=1/d
    def update(s,b,t,res=(1080,1920)):
        s.set_block(b);W=s.W;far=(0,-600,0);birds(s,b,t)
        for o in W['bikes']+W['boats']+W['real']+[W['dozer']]+s.rings: o.location=far
        import world2 as w2;w2.w.REC.location=P(42.05,2.6,-.01) if b!='D' else far;w2.w.REC.rotation_euler=(0,0,pi+.1);W['REC']=1
        for o in w2.w.REELS: o.rotation_euler=(0,0,t*7)
        F_=W['flap'];F_.hide_render=b=='D';F_.rotation_euler=(-2.9*back(12.95,13.25,t)+.10*math.sin(t*9)*math.exp(-3*max(0,t-13.2))*(t>13.2),0,0)
        for L_ in[q for q in bpy.data.objects if q.name.startswith('peso')]: L_.hide_render=(b=='A' and t<12.9)
        p,d,fov=cam_at(b,t);gz=max(hz(p.x,p.y)+.35,-1.2 if 60<p.y<98 else -9);p.z=max(p.z,gz)
        cam=s.sc.camera;cam.location=p;cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler();cam.data.angle=math.radians(fov)
        T=W['tank'];T.rotation_mode='XYZ';W['plug'].hide_render=False
        if b=='A':
            x,l,yaw,sq=tankA(t);T.location=(x,0,hz(0,0)+l);T.rotation_euler=(.015*math.sin(t*4),.02*math.sin(t*3.3),yaw);T.scale=(1/math.sqrt(sq),1/math.sqrt(sq),sq)
            for k,o in enumerate(W['bikes']): bx=bikeX(t,k);y=(-8.55,-9.55)[k];o.location=(bx,y+.02,hz(bx,y)+.02);o.rotation_euler=(0,-.10*math.exp(-6*max(0,t-8))*(t>7.6),0);wh,cr=w2.w.BK[o.name];[setattr(q,'rotation_euler',(0,bx/.36,0)) for q in wh];cr.rotation_euler=(0,(bx*2.0+k),0)
        elif b=='D':
            q,e,sq=tankD(t);T.location=q+V((0,0,hz(0,0) if t<POPT else 0));T.rotation_euler=e;T.scale=(1/math.sqrt(sq),1/math.sqrt(sq),sq) if t<POPT else (sq,)*3
            if t>POPT: W['plug'].hide_render=True
            for k,o in enumerate(W['bikes']): o.location=P((3.6,5.0)[k]+.5,(-2.75,-2.45)[k]);o.rotation_euler=(.10,0,.12)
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
        cut=99.0 if b=='A' else -99.0
        if b=='B':
            dx=dozX(t);W['dozer'].location=(dx,-1.6,hz(dx,-1.6)+.03*math.sin(t*31));W['dozer'].rotation_euler=(.008*math.sin(t*27),.01*math.sin(t*23),pi);cut=dx-14+.6;ph=int((-dx/.247)%1*4)
            for q,tr in enumerate(w2.w.DTR): tr.hide_render=q!=ph
            be=(t*2.1)%1;k=1+.055*math.exp(-6*be)*(t>28);[setattr(h,'scale',(k,k,k)) for h in W['horns']];W['truck'].scale=(1,1,1+.012*math.exp(-6*be)*math.sin(be*30)*(t>28))
            for i,o in enumerate(s.rings):
                n=math.floor((t-29.3)*2.1)-i;tb=29.3+n/2.1
                if n>=0 and t<32.35:
                    u=t-tb;sp=7*u+11*u*u;o.location=(40.29+.12*sp,1.95+sp,2.52+hz(40,-1)+.01*sp);k=.5+1.5*u+.8*u*u;o.scale=(k,1+k*.4,k);o.rotation_euler=(0,0,.12);o.location=far if abs(o.location.y-p.y)<2.6 else o.location
        W['tm'].node_tree.nodes['cut'].outputs[0].default_value=cut
        for k,o in enumerate(W['guns']):
            a=pi if b=='B' else 1.5*pi
            if b=='B': a=pi+.5*pi*back(36.75+.07*k,37.75+.07*k,t)
            o.rotation_euler[2]=a
        if b=='C':
            for i,o in enumerate(W['real']): y=101.5-i*8.8+2.3*(t-43.2);o.location=(-150,y,-.69 if 58<y<101 else hz(-150,y));o.rotation_euler=(.006*math.sin(t*22+i),.01*math.sin(t*19+i),pi/2);W['rtr'][i].data=W['rph'][int((y/.2107)%1*4)].data
            for i,o in enumerate(W['boats'][:5]): bx,by=boat(i,t);o.location=(bx,by,-1.72+.05*math.sin(t*3+i));o.rotation_euler=(.04*math.sin(t*2.3+i),-.05,pi/2)
        for q,t0 in((W['st1'],49.95),(W['st2'],50.72)): u=eo(t0-.14,t0,t);k=3.2-2.2*u;q.scale=(k,k,k);q.hide_render=t<t0-.14;q.location.z=.0575;q.scale=(1,1,1);q.hide_render=t<t0-.01
        W['folder'].location.z=hz(-3.2,-3.2)+.768
        K_=W['tampon'];u1=t-49.95;u2=t-50.72;zz=lambda u:.62*min(1,abs(u)/.16)**1.4 if u<0 else .62*min(1,u/.20)**.6;q=min((abs(u1),0),(abs(u2),1))[1];x_,y_=((-.02,.10),(.03,-.06))[q];z_=zz((u1,u2)[q]);K_.location=(x_+.25*es(50.95,51.25,t),y_-.1*es(50.95,51.25,t),.85+z_*.8);K_.rotation_euler=(0,0,.25+(.0 if q==0 else -.1));K_.hide_render=t<49.4 or t>51.32
        for q in(W['desk'],W['folder']): q.hide_render=(b=='D' and t>51.32)
        if t>51.32: W['st1'].hide_render=W['st2'].hide_render=True
        # personajes
        A=actors(b,t) if s.st>=5 else [];pf=res[1]/2/math.tan(math.radians(fov)/2);i=-1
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
            im=chars.draw(lk,par,S,fl);s.nimg=getattr(s,'nimg',0)+1;Z=bpy.data.images.new('t%d'%s.nimg,im.shape[1],im.shape[0],alpha=True);Z.pixels.foreach_set((im[::-1].astype('f')/255).ravel());Z.update()
            T_=m.node_tree.nodes['T'];old=T_.image;T_.image=Z;m.node_tree.update_tag();m.update_tag()
            kk=s.tint;ex=1.0
            if s.mood=='night':
                ex=1;g_=0
                for q in W['lantern']: g_+=1/(1+((V(q.location)-V(pos)).length/2.4)**2)
                w=cl(g_*.9);kk=tuple(x+(y-x)*w for x,y in zip(kk,(1.0,.82,.58)))
            tn=m.node_tree.nodes['TINT'];tn.inputs[7].default_value=(kk[0],kk[1],kk[2],1)
            for o in(a,c): o.location=pos;o.scale=(hm,)*3;o.hide_render=False
            yaw=yw
            a.rotation_euler=(tilt,0,yaw);sa=math.atan2(s.sun.y,s.sun.x)+pi/2;df=(sa-yaw+pi)%(2*pi)-pi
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
        for i in range(16):
            v=V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.6,.8)))*5;c=V(((v.x+t*.25+p.x*-1)%10-5,(v.y+t*.15-p.y)%10-5,(v.z+.2*math.sin(t+i)-p.z)%7-3.5));w=p+c
            if w.z>hz(w.x,w.y)+.1: 
                if M=='night': puff(w,.065,(1.8,1.7,.6),.8*max(0,math.sin(t*2.2+i*1.9)),2)
                else: puff(w,.022,(1.1,1.0,.75),.45,2)
        # humo lejano
        for j,(x,y) in enumerate(((95,230),)):
            for i in range(6): u=((i+t*.18)%6)/6;puff((x+26*u*u,y,6+46*u),7+22*u,tuple(c*(.45 if M=='night' else .9) for c in (.62,.60,.70)),.42*(1-u),i%2)
        if b=='A':
            burst(.35,(0,-1.2,.05),14,2.6,.9);burst(16.65,(0,0,.05),22,4.6,1.5);burst(17.0,(0,0,.05),10,3,1)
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
            if t>36.5:
                z=hz(34,103.2)+.8+1.36
                for sd in(-1,1):
                    for i in range(7): u=(t*2.6+i/7)%1;puff((37.6+sd*(.34+1.0*u),102.7,z+.10+.65*u+.05*math.sin(i*4)),.16+.50*u,(1.0,1.02,1.1),.85*(1-u),i%2)
            if t>36.6:
                for k in range(4): burst(36.8+.07*k,P(24.5+k*7.2,106.2),8,2.4,1.1,1,col=(.36,.36,.5),al=.6,sd=k)
            for i in range(12): puff((8+i*5+2*math.sin(t*.3+i),78+9*math.sin(i*4),-.1),(20,1,2.7),(.34,.44,.72),.05,2)
        if b=='C':
            for i in range(16): puff((-175+i*14+3*math.sin(t*.4+i),78+9*math.sin(i*4),-.1),(26,1,2.7),(1.0,.82,.70),.05,2)
            for i in range(6):
                y=101.5-i*8.8+2.3*(t-43.2)
                for q in range(3): u=(t*1.5+q/3+i*.2)%1;puff((-150+.3*math.sin(q*9),y-2.9-1.6*u,.9+.8*u),.4+1.2*u,(.55,.46,.44),.55*(1-u),q%2)
            for i in range(5):
                bx,by=boat(i,t)
                for q in range(4): u=(t*1.8+q/4)%1;puff((bx+.5*math.sin(q*7)*u,by-2.6-2.0*u,-1.35+.25*u*(1-u)*4),.3+.9*u,(1.1,1.05,1.0),.6*(1-u),q%2)
        if b=='D':
            burst(49.95,(-3.2,-3.2,hz(-3.2,-3.2)+.78),6,.45,.07,.3,al=.25,up=.02);burst(50.72,(-3.2,-3.2,hz(-3.2,-3.2)+.78),6,.45,.07,.3,al=.25,up=.02)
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
