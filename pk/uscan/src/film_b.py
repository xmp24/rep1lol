"""CAMERA + final animation, second half: render(t) for 25.2 <= t < 64.2 (scenes H-Q). Pure function of t."""
import numpy as np,cv2
from functools import lru_cache
from scipy.interpolate import PchipInterpolator
from core import *
import colour,clay,sun,air,people as pp,cam_b_assets as cb,art_b as ab
from flagchar import FlagChar
from shapes import poly
USA,RED=colour.USA,colour.CANADA; USA_S,RED_S=(10,150,225),(20,30,190)
_fc={}
def FC(c):
    if c not in _fc: _fc[c]=FlagChar(c)
    return _fc[c]
mix=lambda a,b,k:a+(b-a)*k
hit=lambda t,t0,k=9:float(np.exp(-k*(t-t0))) if t>=t0 else 0.
Pw=lambda lo,la:np.array([float(v) for v in ll2w(lo,la)])
QC,MTL,TICO,BOS,TROIS=Pw(-71.2,46.8),Pw(-73.6,45.5),Pw(-73.4,43.8),Pw(-71.1,42.4),Pw(-72.5,46.35)
DOOR=np.array([1640.,345.])
# ------------------------------------------------------------------ camera
FIX=np.array([-0.755777, -1.710688, 0.00091, -0.015621, 0.024226]) # film_a ends exactly here
class Track:
    """keys (t,cx,cy,w,tilt,roll): monotone splines + short time average (no corners in the speed) + a slow hand-held drift"""
    def __init__(s,keys,soft=.10,drift=1.,d0=None):
        k=np.array(keys,float); s.t0,s.t1=k[0,0],k[-1,0]; q=k[:,1:].copy(); q[:,2]=np.log(q[:,2]); s.f=PchipInterpolator(k[:,0],q,axis=0,extrapolate=True); s.o=np.linspace(-1,1,9)*soft*1.6; s.g=np.exp(-(s.o/soft)**2); s.g/=s.g.sum(); s.dr=drift; s.d0=d0
    def at(s,t):
        v=(s.f(np.clip(t+s.o,s.t0,s.t1))*s.g[:,None]).sum(0)
        if s.d0 and t<25.8: v=v+(FIX if FIX is not None else 0)*(1-ease(t,25.2,25.8))
        w=float(np.exp(v[2])); d=s.dr*(ease(t,s.d0,s.d0+1.2) if s.d0 else 1.)
        return Cam(v[0]+d*w*.0045*np.sin(t*1.13+.4),v[1]+d*w*.0035*np.sin(t*.87+2),w*(1+.004*d*np.sin(t*.71)),v[3],v[4]+d*.25*np.sin(t*.63+1))
S1=Track([(24.0,-160,116,7500,40,.3),(24.6,-120,108,7560,39,.1),(25.2,-100,100,7600,38,0.),(26.2,-90,400,6250,45,-3.2),(26.95,130,260,5950,45,3.),(27.28,90,-40,6900,37,1.2),(27.62,20,-40,5500,44,-1.2),(28.2,-120,-170,5250,43,-2.6),(29.0,-820,-900,4550,33,-3.),(29.85,420,-960,4350,39,2.6),(30.4,900,-760,4700,34,.8),(31.1,1500,-300,4000,34,0.)],.1,1.,25.25)
S2=Track([(30.2,1150,640,3700,28,2.6),(31.0,1400,540,3150,33,1.6),(31.78,1590,330,2300,45,-1.4),(32.35,1400,400,2480,41,-2.4),(33.4,1770,190,2300,41,2.4),(34.1,1770,220,2520,40,1.2),(34.95,1670,150,2020,47,-1.8),(35.7,1625,140,1750,45,1.4),(36.5,1640,72,1150,40,.6),(37.25,1642,62,560,37,0.)],.1)
S3=Track([(36.9,1650,980,4300,18,-3.),(37.85,1850,760,3050,36,-1.),(38.5,1930,620,2450,42,1.6),(39.5,1930,650,3000,34,-1.4),(40.85,2230,500,2650,41,2.6),(41.4,2200,540,2700,38,1.6),(42.3,1880,400,2050,43,-2.2),(43.6,1862,190,1400,45,-1.),(44.35,1845,190,1230,48,2.4),(45.05,1850,250,1650,37,.8),(45.85,1800,300,1290,45,-2.),(46.75,1775,280,1130,49,1.2),(47.4,1690,170,1090,46,2.2),(48.0,1690,180,1080,46,1.),(48.5,1722,210,1300,36,-1.6),(48.98,1722,160,780,47,-2.),(50.4,1716,147,725,50,2.8),(51.0,1610,-70,1750,30,-3.4),(51.75,1795,10,960,50,2.8),(52.6,1836,14,720,56,-3.4),(53.8,1846,22,760,55,3.),(54.9,1834,44,650,50,.8),(55.6,1850,28,625,55,-1.6),(56.25,1862,48,540,53,-2.6),(57.1,1838,46,640,54,1.8),(58.2,1836,60,800,47,0.),(58.95,1780,190,900,48,2.),(59.6,1715,290,900,49,-2.2),(60.5,1600,440,960,45,1.6),(61.15,1662,210,1420,38,-1.8),(62.0,1648,142,1130,44,2.),(62.9,1640,112,930,42,-1.2),(64.3,1642,106,500,37,.3)],.12)
def cam(t):
    """camera in use at film_b time t"""
    return (S1 if t<30.7 else S2 if t<37.2 else S3).at(t)
def mblur(f,tr,t,cam,n=11):
    """camera motion blur of everything already painted on the ground plane"""
    c2=tr.at(t+1/60); xs=[(200,140),(1720,140),(960,540),(200,960),(1720,960)]; Hi=np.linalg.inv(cam.P[:,[0,1,3]]); q=cv2.perspectiveTransform(np.float32([xs]),c2.P[:,[0,1,3]]@Hi)[0]; v=float(np.median(np.hypot(*(q-np.float32(xs)).T)))
    if v<12: return f
    k=clamp((v-12)/14); acc=np.zeros_like(f,np.float32)
    for u in np.linspace(-.5,.5,n)*k*.95: cv2.accumulate(cv2.warpPerspective(f,tr.at(t+u/60).P[:,[0,1,3]]@Hi,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),acc)
    return (acc/n).astype(np.uint8)
def shake(f,a,t):
    if a<.02: return f
    dx,dy=9*a*np.sin(t*83),11*a*np.sin(t*97+1); z=1+.018*a
    return cv2.warpAffine(f,np.float32([[z,0,dx+(1-z)*W/2],[0,z,dy+(1-z)*H/2]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def blob(f,sx,sy,w,h,a=.33):
    """soft contact shadow under a standing sticker"""
    X0,Y0,X1,Y1=max(0,int(sx-w)),max(0,int(sy-h)),min(W,int(sx+w)),min(H,int(sy+h))
    if X1<=X0 or Y1<=Y0: return
    yy,xx=np.ogrid[Y0:Y1,X0:X1]; m=np.clip(1-((xx-sx)/w)**2-((yy-sy)/h)**2,0,1)[...,None]*a; d=f[Y0:Y1,X0:X1]; d[:]=(d*(1-m)).astype(np.uint8)
def pt(cam,p,z=0.): x,y,k=cam.project(float(p[0]),float(p[1]),z); return float(x),float(y),float(k)
def path_at(pts):
    p=np.array(pts,float); u=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; return PchipInterpolator(u,p,axis=0),float(u[-1])
def slab(f,cam,name,h,col,side):
    if h<3: return
    sun.slab_shadow(f,cam,name,h,.5); clay.slab(f,cam,name,h,colour.slab_top(cam,name,h,col),side,shadow=0.)
def landmask(cam):
    from shapes import mask
    pl='east' if cam.w<2900 and colour._cover(cam,'east') else 'full'; return warp(cam,pl,mask(pl,'land'),('fb',pl,'land'))
@lru_cache(40)
def _nlut(q): k=q/100.; x=np.arange(256)/255.; g=x**1.55*1.12; return np.stack([np.clip((x*(1-k)+k*(g*c+o))*255,0,255) for c,o in((.60,.080),(.43,.040),(.30,.028))],-1).astype(np.uint8)[None]
def night(f,k):
    """deep blue moonlight, k 0..1"""
    if k<=.01: return
    q=.62*k; w=np.array([[.18,.50,.32]]); cv2.transform(f,(np.eye(3)*(1-q)+np.repeat(w,3,0)*q).astype(np.float32),dst=f); cv2.LUT(f,_nlut(int(round(k*100))),dst=f)
@lru_cache(60)
def tx(s,look='plate',size=120): return pp.text(s,look,size)
@lru_cache(20)
def lab(s,size=70,c=0): return pp.label(s,size,(('#1f8fc4','#0d5a8c'),('#e8503a','#a01c12'),('#2f5fb8','#173a7c'))[c])
def pin(f,im,x,y,h,t,t0,t1=None,up=90,rot=0.):
    """name plate on a needle whose tip is at (x,y)"""
    if t<t0 or(t1 and t>t1+.18): return
    k=min(1,outback(t,t0,.26))*(1-(clamp((t-t1)/.18) if t1 else 0)); q=lambda a,b:(int(a*16),int(b*16)); up=min(up,max(12.,y-h*.42-72))*max(0.,k)
    for w,c in((13,(255,255,255)),(6,(40,30,60))): cv2.line(f,q(x,y),q(x,y-up),c,w,cv2.LINE_AA,4)
    cv2.circle(f,q(x,y),q(11,0)[0],(255,255,255),-1,cv2.LINE_AA,4); cv2.circle(f,q(x,y),q(7,0)[0],(36,40,225),-1,cv2.LINE_AA,4); pp.pop(f,im,x,y-up-h*.42,h,t,t0,t1,'swing',rot=rot)
def dashes(f,cam,P,grow,t,col=(40,52,150),w=9,step=30.,a=1.):
    """inked plan: dashed route drawn along a world path with a white underlay"""
    fn,Ln=P; n=int(Ln/step); lay=[]
    for i in range(n):
        s0=i*step; s1=min(s0+step*.58,Ln*grow)
        if s1-s0<step*.08: break
        q=fn(np.linspace(s0,s1,5)); x,y,_=cam.project(q[:,0],q[:,1],0); lay.append(np.round(np.stack([x,y],1)*16).astype(np.int32))
    if not lay: return None
    d=f if a>=1 else f.copy(); cv2.polylines(d,lay,False,(236,248,255),w+8,cv2.LINE_AA,4); cv2.polylines(d,lay,False,col,w,cv2.LINE_AA,4)
    if a<1: cv2.addWeighted(d,a,f,1-a,0,f)
    p=fn(Ln*grow); return pt(cam,p)
def troop(f,cam,t,P,t0,v,n,gap,h,seed=0,side=16.,tend=None,back=False,hzk=1.,lean=0.,dusty=False,maxs=None,a=1.):
    """soldiers walking along a world path, each with its own step, height and tempo; feet speed matches the ground speed"""
    fn,Ln=P; L=[]
    for i in range(n):
        r=np.random.default_rng(seed+i); vi=v*(1+r.uniform(-.09,.09)); s=vi*(t-t0)-i*gap-r.uniform(0,gap*.35)
        if s<0: continue
        lim=(maxs if maxs else Ln)-i*gap*.55
        stop=s>lim; s=min(s,lim)
        if s<0: continue
        p=fn(s); q=fn(min(s+5,Ln))-fn(max(s-5,0)); q=q/(np.hypot(*q)+1e-9); o=side*(1 if i%2 else -1)*(.7+.6*r.random()); x,y,k=pt(cam,p+np.array([-q[1],q[0]])*o); x2,y2,_=pt(cam,p+q*10); x1,y1,_=pt(cam,p)
        L.append((y,x,h*(.93+.14*r.random()),r.random(),x2<x1,vi*np.hypot(x2-x1,y2-y1)/10,stop,i,t-t0-(i*gap)/vi))
    for y,x,hh,ph,fl,sp,stop,i,age in sorted(L):
        if not(-60<x<W+60 and -40<y<H+hh): continue
        k=min(1.,outback(t,t-age,.26)) if age<.26 else 1.; hz=max(.8,min(3.4,sp/(hh*.62)))*hzk; hz=.0 if stop else hz
        hop=-abs(np.sin(t*(4.2+1.3*ph)+ph*6))*hh*.13 if stop else 0
        blob(f,x,y,hh*.30*k,hh*.08*k,.36*a); ab.draw_cont(f,x,y+hop,hh*k,t,phase=ph,flip=fl,hz=hz if hz else .5,a=a,rot=(lean if not fl else -lean)+2.5*np.sin(t*hz*6.28+ph*6))
        if dusty and i%2==0:
            z=(t*2.2+ph)%1; air.dust(f,x+(18 if fl else -18),y,t-z*.7,t,.20,a=.75*a,seed=i)
def door(f,cam,t,t0,open_,hkm=520.):
    """the door standing on the border; returns (centre of the opening, impact)"""
    x,y,k=pt(cam,DOOR); h=hkm*k; q=clamp((t-t0+.20)/.20)
    if q<=0: return (x,y),0.
    dy=-(1-q*q)*900; e=hit(t,t0,8); sq=1.-.07*e*np.cos((t-t0)*30)*(t>=t0); blob(f,x,y,h*.42*q,h*.07*q,.5*q)
    if open_>0:
        m=np.zeros((H//4,W//4),np.uint8); P=np.float32([[x-h*.27,y],[x+h*.27,y],[x+h*(.27+.75*open_),y+h*.62*open_],[x-h*(.27+.55*open_),y+h*.62*open_]])/4; cv2.fillPoly(m,[np.round(P*16).astype(np.int32)],int(150*min(1,open_*1.4)),cv2.LINE_AA,4); m=cv2.GaussianBlur(m,(0,0),7); m=cv2.resize(m,(W,H)); g=np.linspace(1.25,.0,H)[:,None] if 0 else None
        v=np.clip(1-(np.arange(H)-y)/(h*.62*open_+1),0,1).astype(np.float32)[:,None]; m=(m*v).astype(np.uint8); cv2.add(f,cv2.merge([cv2.convertScaleAbs(m,alpha=c) for c in(.34,.66,1.)]),dst=f)
    c=pp.draw_door(f,x,y+dy,h*sq,open_,t); return (float(c[0]),float(c[1])),e
def motes(f,sx,sy,t,a,n=60,r=700,seed=0):
    """golden dust carried out of the door by the draught"""
    if a<=0: return
    R=np.random.default_rng(seed); an=R.uniform(-.35,np.pi+.35,n); sp=R.uniform(.22,.6,n); ph=R.random(n); z=(t*sp+ph)%1; d=60+r*z**1.2; x=sx+np.cos(an)*d*1.25+22*np.sin(t*2+ph*9); y=sy+np.sin(an)*d*.62+26*np.sin(t*1.7+ph*20); al=np.sin(np.pi*z)*a; s=R.uniform(2.2,6.5,n)*(1+.6*z)
    m=np.zeros((H//2,W//2),np.uint8)
    for i in range(n): cv2.circle(m,(int(x[i]*8),int(y[i]*8)),int(s[i]*8),int(255*al[i]),-1,cv2.LINE_AA,4)
    g=cv2.max(m,cv2.convertScaleAbs(cv2.GaussianBlur(m,(0,0),5),alpha=1.5)); g=cv2.resize(g,(W,H)); cv2.add(f,cv2.merge([cv2.convertScaleAbs(g,alpha=c) for c in(.42,.82,1.)]),dst=f)
# ------------------------------------------------------------------ H I : today
def h_can(t): return max(14.,60+70*ease(t,25.9,26.6)*(1-ease(t,26.9,27.0))-(46+70*ease(t,25.9,26.6)*0)*spring(t,27.05,1.6,6.)) if t>27.05 else 60+70*ease(t,25.9,26.6)
def h_usa(t): return 600+430*(spring(t,26.08,1.3,5.) if t<29 else 1)-650*ease(t,28.3,29.3)
def scene_hi(t):
    cam=S1.at(t); f=np.array(colour.ground(cam,'today')); air.clouds(f,cam,t,.35,3,part='shadow',shadow=.32)
    hc,hu=h_can(t),h_usa(t); ux,uy,_=pt(cam,(-60,1050),hu); q=ease(t,25.8,26.5)*(1-ease(t,28.1,28.6))
    if q>0: air.rays(f,ux,uy-60,t,air.GOLD,.75*q,15,1500,60)
    slab(f,cam,'canada',hc,RED,RED_S); 
    if 28.35<t<31.1:
        m=clay.slab_shapes(cam,'canada',hc)[0]; bl=ease(t,30.25,30.95); air.frost(f,m,ease(t,28.45,29.6),t,cam,blow=bl)
    slab(f,cam,'usa_lower48',hu,USA,USA_S); f=mblur(f,S1,t,cam)
    air.clouds(f,cam,t,.35,3,part='cloud',a=1-.6*ease(t,28.4,29.2))
    imp=max(hit(t,26.2)*.7,hit(t,27.2)*.5,hit(t,27.45)*1.,hit(t,29.98)*.8)
    # characters
    if 25.35<t<28.7:
        k=ease(t,28.2,28.55); x,y,_=pt(cam,(-1500,1150),0); FC('usa').draw(f,315-620*k*k,mix(y,760,ease(t,25.6,26.6)),205,t,[(-9,'marching'),(26.15,'proud'),(27.5,'curious')],scale=outback(t,25.38,.34),look=(.2,-.3) if t<27.4 else (.8,-.5))
    if 26.6<t<30.6:
        x,y,_=pt(cam,(-420,-1150),hc); y+=26*hit(t,27.2,5)*np.sin((t-27.2)*24)*(t>27.2)
        k=ease(t,28.45,28.95); x2,y2=mix(x,430,k),mix(y,400,k); o=ease(t,30.3,30.58); FC('canada').draw(f,x2-1100*o*o,y2+60*o,200,t,[(-9,'curious'),(27.1,'sad'),(28.75,'cold'),(29.98,'proud')],look=(0,.6) if t<27.1 else (.3,.1),scale=outback(t,26.62,.34),talk=False)
    if 25.95<t<28.0: pp.pop(f,tx('SUPERPOWER','word',150),1030,uy+40,178,t,26.07,27.3,'drop',rot=-2+1.3*np.sin(t*2.1))
    if 26.85<t<28.3:
        x,y,_=pt(cam,(-420,-1150),hc)
        for i,(dx,dy,s) in enumerate(((-330,-20,120),(330,-30,140))): pp.pop(f,qp(),x+dx,y+dy+9*np.sin(t*3+i*2),s,t,26.95+i*.12,27.32+i*.05,'spin',rot=(-9,8)[i]+6*np.sin(t*2.7+i))
    if t>27.2 and t<28.75:
        k=ease(t,28.3,28.62); 
        if t<27.9: air.speed_lines(f,t,.55*(1-ease(t,27.5,27.9))*ease(t,27.35,27.45),960,560,520)
        pp.draw_stamp(f,why(),960-60*k,600-1000*k*k,430,t,27.32,rot=2.2*np.sin(t*2.4)+14*k); air.sparks(f,960,600,27.45,t,1.5,seed=2)
    # I: not just the cold
    if 28.3<t<31.2:
        air.snow(f,t,ease(t,28.35,29.0)*(1-ease(t,30.4,30.8)),.45)
        if t<30.75:
            k=ease(t,30.3,30.62); x,y=1330+1100*k*k,560-120*k+8*np.sin(t*2); pp.pop(f,pp.img('snowflake'),x,y,430,t,28.95,None,'spin',rot=10*np.sin(t*1.2)*(1-ease(t,29.7,29.9))+90*k)
            if t>29.85: pp.draw_stamp(f,pp.img('red_x'),x,y,430,t,29.85,rot=60*k); air.sparks(f,x,y,29.98,t,1.2,(120,130,255),seed=5)
        air.snow_blast(f,30.2,t,.95)
    f=shake(f,imp,t); colour.grade(f,'today'); air.vignette(f,.5); return f
@lru_cache(1)
def qp(): return pp.qplate(220)
@lru_cache(1)
def why(): return pp.stamp('WHY?',300)
# ------------------------------------------------------------------ J : 1777, the invitation and the door
def old_map(cam,t,us=.62,br=.62,rim=.8):
    f=np.array(colour.ground(cam,'sepia')); colour.tint(f,cam,'colonies',USA,us,.75,rim); colour.tint(f,cam,'bna_1812',RED,br,.75,rim); return f
def scene_j(t):
    cam=S2.at(t); f=old_map(cam,t); air.clouds(f,cam,t,.32,5,part='shadow',shadow=.3); f=mblur(f,S2,t,cam); imp=0.; air.clouds(f,cam,t,.32,5,part='cloud',edge=.4,a=1-ease(t,35.6,36.2))
    op=ease(t,35.02,36.25)**.85*(t>35.02); c,e=door(f,cam,t,31.75,op); imp=e*.9 if t>31.75 else 0
    if t<32.9:
        x,y,_=pt(cam,DOOR); air.dust(f,x,y,31.75,t,1.15,seed=2)
    # year
    if t<32.75: k=ease(t,32.35,32.68); imp=max(imp,pp.year_reel(f,1777,t,31.4,360,200-430*k*k,225,roll=.75)); (air.dust(f,360,315,31.4,t,.62,seed=4) if t>31.4 else None)
    # hosts
    out=ease(t,35.25,35.7)
    if t>31.95: x,y,_=pt(cam,(1500,1000)); FC('usa1812').draw(f,560-900*out**2,848,205,t,[(-9,'curious'),(32.2,'point'),(33.5,'proud'),(34.6,'wave')],look=(.7,-.7),scale=outback(t,31.95,.34),talk=32.3<t<33.4)
    if t>32.55: FC('canada').draw(f,1545+900*out**2,300,220,t,[(-9,'curious'),(33.45,'shocked'),(34.2,'curious')],look=(-.7,.5) if t<33.4 else (-.8,.1),scale=outback(t,32.55,.36))
    # winged letter: from the US hand over the border into Canadian hands, then it opens
    if 32.3<t<33.5:
        k=ease(t,32.35,33.42); x=mix(700,1290,k); y=mix(760,330,k)-230*np.sin(np.pi*k); v=np.pi*(1-2*k); pp.draw_invite(f,x,y,300,t,rot=-10+16*k,hz=4.2,scale=outback(t,32.3,.25)*(1-ease(t,33.38,33.5)))
        for i in range(5):
            kk=k-.035*(i+1)
            if kk>0: air.ring(f,mix(700,1290,kk),mix(760,330,kk)-230*np.sin(np.pi*kk),7-i,(190,240,255),4,.5*(1-i/5))
    if 33.36<t<35.5:
        k=ease(t,35.0,35.4); s=outback(t,33.38,.34); pp.draw_letter(f,330-800*k*k,400,mix(20,600,min(1.06,s)),clamp((t-33.5)/1.0),rot=-4+1.5*np.sin(t*1.8)-20*k,kind='invite',seal=ease(t,34.55,34.7)); imp=max(imp,hit(t,34.68)*.35)
        if t<34.2: air.sparks(f,330,400,33.4,t,.8,seed=8)
    if op>0:
        a=ease(t,35.05,36.2)*.75+1.35*ease(t,36.35,37.15); motes(f,*c,t,ease(t,35.1,35.7)*(1-ease(t,36.7,37.1)),70,900); air.light_bloom(f,c[0],c[1],a,.55+.75*ease(t,35.4,37.1),t)
    f=shake(f,imp,t); colour.grade(f,'sepia'); air.vignette(f,.55*(1-ease(t,36.4,37.0))); air.film_dust(f,t,.5*(1-ease(t,36.3,36.9))); return white(f,ease(t,36.75,37.18))
def white(f,k): return f if k<=0 else cv2.addWeighted(f,1-k,np.full_like(f,(214,244,255)),k,0)
# ------------------------------------------------------------------ K-Q : 1775
R1=path_at([TICO+(6,240),TICO,TICO+(-20,-90),MTL+(25,30)]); R2=path_at([BOS,(2070,390),(2010,215),(1935,130),QC+(12,30)]); R3=path_at([MTL+(10,-5),(1752,170),TROIS+(8,14),(1812,86),QC+(-8,10)])
HOME=path_at([QC+(-14,24),(1765,140),(1700,280),(1640,430),(1570,590),(1490,760)])
def snowk(t): return ease(t,50.5,52.6)
def nightk(t): return ease(t,50.35,51.5)*(1-ease(t,58.15,59.1))
def quebec(f,cam,t,t0=42.2,t1=59.0):
    """the walled town, always standing on its place"""
    if t<t0: return
    x,y,k=pt(cam,QC); h=clamp(k*110,205,330)*(1+.38*ease(t,50.6,54.5)*(1-ease(t,58.2,59.2))); w=nightk(t); s=outback(t,t0,.34) if t<48.5 else outback(t,50.95,.34); s*=1-ease(t,48.15,48.4)*(t<49); a=1-ease(t,60.7,60.95)
    if s<.02: return
    blob(f,x,y,h*.62*s,h*.10,.45*a); sq=1+.10*hit(t,43.6,7)*np.sin((t-43.6)*28)*(t>43.6)
    if w<1: sprite(f,cb.town(False),x,y+h*.10,h*s,squash=sq,a=a,anchor=(.5,.93))
    if w>0: sprite(f,cb.town(True),x,y+h*.10,h*s,squash=sq,a=w*a,anchor=(.5,.93))
    return x,y,h
def arrow_k(t):
    """first it aims over the Atlantic at Britain, then it swings round to Quebec"""
    A=np.array([(1720,1010),(1900,760),(2180,560),(2560,420),(2950,330)],float); B=np.array([(1560,1000),(1690,760),(1800,520),(1850,300),(1853,120)],float); k=ease(t,41.35,42.35)+.05*np.exp(-max(0,t-42.35)*5)*np.sin(max(0,t-42.35)*16)*(t>42.35); return A+(B-A)*k
def scene_kq(t):
    cam=S3.at(t); nk,sk=nightk(t),snowk(t); imp=0.
    f=old_map(cam,t,.62,.62+.10*np.sin((t-43.6)*7)*ease(t,43.4,43.8)*(1-ease(t,44.2,44.6))); sm=sk*(1-ease(t,59.3,59.9))
    if sm>0: air.frost(f,landmask(cam),mix(.25,.74,sk)*ease(t,50.5,50.8),t,cam,blow=ease(t,58.35,59.5),scale=.42)
    air.clouds(f,cam,t,.24,5,part='shadow',shadow=.3*(1-nk)); f=mblur(f,S3,t,cam)
    air.clouds(f,cam,t,.24,5,part='cloud',edge=.5,a=.92*(1-ease(t,50.3,50.9)*(1-ease(t,58.8,59.5))))
    if nk>0: night(f,nk)
    # ---------------- plan
    if 44.5<t<48.6:
        pp.pop(f,tx('THE *PLAN*'),1580,870,145,t,44.7,46.75,'swing',rot=-3+1.6*np.sin(t*2.3))
        a=1-ease(t,48.1,48.5); dashes(f,cam,R1,ease(t,44.62,45.2),t,a=a); p=dashes(f,cam,R3,ease(t,45.1,45.7),t,a=a); dashes(f,cam,R2,ease(t,44.75,45.7),t,(150,92,30),a=a)
        x,y,_=pt(cam,QC)
        if 45.62<t<46.4: q=(t-45.62)/.6; air.ring(f,x,y,30+190*q,(120,140,255),10,max(0,1-q),.55)
    # ---------------- K: arrow
    x,y,k=pt(cam,QC)
    if 39.75<t<44.75:
        g=ease(t,39.8,40.7)*(1-ease(t,44.35,44.72)); g=max(g,.02); P=arrow_k(t); wd=mix(150,96,ease(t,41.35,43.4)); pr=ease(t,43.35,43.6)*(1-ease(t,43.6,43.9))
        P=P+np.array([0,-26.])*pr; air.arrow(f,cam,P,g,0,1-ease(t,44.5,44.72),width=wd,color=USA,t=t,lift=60,thick=26)
    if 43.45<t<44.9:
        for i in range(3):
            q=clamp((t-43.6-i*.16)/.62)
            if 0<q<1: air.ring_world(f,cam,QC[0],QC[1],30+230*(1-(1-q)**2),(120,130,255),14,1-q)
    s=quebec(f,cam,t) if t>42.2 and t<60.95 else None
    if s and 43.6<t<48.0: pin(f,lab('QUEBEC CITY' if t>44.9 else 'QUEBEC',70,1),x+s[2]*.05,y-s[2]*.95,92,t,43.6,47.8,46,rot=1.5*np.sin(t*2)); 
    if 43.6<t<44.5: air.sparks(f,x,y-40,43.6,t,1.2,(110,140,255),seed=3); imp=max(imp,hit(t,43.6)*.9)
    # ---------------- K: actors
    if 38.2<t<39.9:
        bx,by,_=pt(cam,BOS); air.sparks(f,bx,by,38.3,t,1.3,seed=21); air.sparks(f,bx-30,by+20,38.62,t,1.,seed=22); pp.glow(f,bx,by,330,(70,170,255),.8*hit(t,38.3,4)+.6*hit(t,38.62,5))
        for i in range(2): q=(t-38.3-.3*i)/.6; air.ring(f,bx,by,30+200*q,(140,220,255),10,max(0,1-q)*(q>0),.55)
        pp.pop(f,lab('THE 13 COLONIES',70,2),1330,700,100,t,38.45,39.62,'slide',rot=-1.5+1.2*np.sin(t*2)); air.draw_flame(f,bx,by+10,130*outback(t,38.32,.3)*(1-ease(t,39.6,39.85))+1,t,4,.95)
    if 37.2<t<41.6:
        k_=ease(t,41.15,41.5); q=pp.year_reel(f,1775,t,37.9,350,200-440*k_*k_,225,roll=.75); imp=max(imp,q); (air.dust(f,350,315,37.9,t,.62,seed=4) if 37.9<t<39 else None)
    if 38.85<t<44.6:
        o=ease(t,44.15,44.5); m=ease(t,41.35,42.3); FC('usa1812').draw(f,mix(400,330,m)-700*o*o,mix(690,740,m),mixr(250),t,[(-9,'marching'),(39.7,'point'),(41.0,'curious'),(41.5,'confident'),(43.6,'proud')],look=(.8,-.3),scale=outback(t,38.9,.36),talk=39.0<t<39.8 or 42.3<t<43.5)
    if 39.85<t<41.75:
        o=ease(t,41.4,41.7); FC('britain').draw(f,1590+600*o*o,300,215,t,[(-9,'bored'),(41.0,'proud')],look=(-.7,.5),scale=outback(t,39.95,.34)); pp.pop(f,lab('BRITAIN',70,2),1590+600*o*o,455,86,t,40.1,None,'swing',rot=1.5*np.sin(t*2)); 
        if t>40.83: pp.draw_stamp(f,pp.img('red_x'),1590+600*o*o,310,330,t,40.85); imp=max(imp,hit(t,40.98)*.7); air.sparks(f,1590,310,40.98,t,1.,(120,130,255),seed=6)
    # ---------------- L: march north
    if 45.7<t<49.0: troop(f,cam,t,R1,45.72,185,7,62,158,seed=20,side=24,maxs=R1[1]-40,a=1-ease(t,48.75,49.0))
    if 46.8<t<48.7:
        for i,(k_,p,t0,fl) in enumerate(((0,(1545.,232.),46.90,False),(5,(1622.,206.),47.07,True),(7,(1700.,186.),47.24,True))):
            px,py,_=pt(cam,p); s_=outback(t,t0,.32)*(1-ease(t,48.2+i*.05,48.4+i*.05))
            if s_>.03:
                sh=max(0,np.sin((t-t0-.5)*(4.4+i*.7)))*(t>t0+.5); px,py=float(px),float(py); blob(f,px,py,40*s_,10*s_,.4); pp.draw_civilian(f,k_,px,py-14*sh,205,t,scale=s_,rot=(5-3*i)*sh,flip=fl); pp.pop(f,qp(),px+(-30,10,34)[i],py-262-8*np.sin(t*4+i),84+8*i,t,t0+.28,48.1+i*.04,'spin',rot=10*np.sin(t*3+i*2))
    # ---------------- M: Montreal
    if 48.1<t<51.0:
        px,py,kk=pt(cam,MTL); h=clamp(kk*140,200,330); o=1-ease(t,50.55,50.9); s_=outback(t,48.2,.32)
        blob(f,px,py,h*.7*s_,h*.09,.4*o); sprite(f,cb.village(),px,py+h*.08,h*s_,a=o,anchor=(.5,.9)); q=clamp((t-48.72)/.18)
        if q>0: e=hit(t,48.9,7); im=cb.pole_flag(t); sprite(f,im,px+h*.34,py+h*.10-(1-q*q)*760,520,rot=5*e*np.sin((t-48.9)*30)+(1-q)*-14,a=min(1,q*3)*o,anchor=cb.POLE); imp=max(imp,e*.95 if t>=48.9 else 0)
        air.dust(f,px+h*.3,py+10,48.9,t,1.1,seed=7)
        if t<49.6 and t>48.9: q=(t-48.9)/.6; air.ring(f,px+h*.3,py,30+330*q,(150,225,255),12,max(0,1-q),.5)
        pp.pop(f,lab('MONTREAL',80,0),px-10,py+h*.36,112,t,49.05,50.55,'swing',rot=-1.5+1.5*np.sin(t*2));
        pp.pop(f,tx('NOV *1775*'),1510,190,185,t,49.45,50.5,'slide',rot=2.5+1.3*np.sin(t*2))
        for i,(dx,dy,t0,fl) in enumerate(((-470,110,49.0,False),(-330,215,49.12,False),(360,235,49.06,True),(510,130,49.2,True))):
            s_=outback(t,t0,.3)
            if s_>.03: hop=abs(np.sin(t*(5+.7*i)+i))*34; blob(f,px+dx,py+dy,46,12,.35*o); ab.draw_cont(f,px+dx,py+dy-hop,205*s_,t,phase=i*.23,flip=fl,hz=1.5+.2*i,a=o,rot=(-5 if fl else 5)*np.sin(t*4+i))
    # ---------------- N O: the storm
    if 52.6<t<58.6: storm(f,cam,t)
    if t>50.5 and nk>0:
        night(f,.30*nk)
        if s:
            fl=1+.06*np.sin(t*13)*np.sin(t*7.3); pp.glow(f,s[0],s[1]-s[2]*.32,s[2]*1.15,(40,130,235),.42*nk*fl); pp.glow(f,s[0],s[1]-s[2]*.05,s[2]*.35,(80,190,255),.40*nk*fl)
    if 51.9<t<58.7: imp=max(imp,front(f,cam,t))
    if t>50.3 and t<59.9: air.snow(f,t,mix(.35,1.5,ease(t,50.6,53.5))*ease(t,50.35,50.9)*(1-ease(t,58.2,59.3)),.62 if t<99 else 0)
    if 52<t<56.5: air.snow_blast(f,52.15,t,1.2,.5,3); air.snow_blast(f,54.3,t,1.2,.5,5)
    if 58.2<t<59.8: air.snow_blast(f,58.35,t,1.0)
    if 55.5<t<58.4: pp.pop(f,tx('GENERAL *MONTGOMERY*'),1375,118,118,t,55.5,58.2,'slide',rot=-1.5+1.2*np.sin(t*2))
    if 50.75<t<53.7:
        pp.pop(f,tx('DEC 31 *1775*'),960,190,210,t,51.1,53.4,'drop',rot=-1.5+1.1*np.sin(t*1.8)); imp=max(imp,hit(t,51.3)*.7)
    if s and 51.6<t<55.4: pin(f,lab('QUEBEC CITY',70,1),x+s[2]*.05,y-s[2]*.95,92,t,53.75,55.3,40,rot=1.5*np.sin(t*2))
    # ---------------- P: run home
    if t>58.7 and t<61.6:
        a=1-ease(t,61.1,61.35); troop(f,cam,t,HOME,58.95,390,9,58,172,seed=60,side=34,hzk=1.,lean=9,dusty=True,a=a)
        pp.pop(f,tx('SPRING *1776*'),430,190,185,t,58.95,60.95,'swing',rot=-2+1.3*np.sin(t*2)); 
    # ---------------- Q: the door again
    if t>60.9:
        op=.50*ease(t,61.75,63.0)+.10*ease(t,63.0,64.4); c,e=door(f,cam,t,61.25,op,360.); hh=360*pt(cam,DOOR)[2]; c=(c[0]+hh*.19*(1-op),c[1]); imp=max(imp,e*.8 if t>=61.25 else 0); dx,dy,_=pt(cam,DOOR); air.dust(f,dx,dy,61.25,t,1.0,seed=3)
        if op>0: motes(f,c[0]+20,c[1]+60,t,ease(t,61.9,62.6),90,1000,3); air.light_bloom(f,c[0],c[1],.62*ease(t,61.9,63.2)+.25*ease(t,63.2,64.3),.42+.3*ease(t,62.2,64.3),t)
    f=shake(f,imp,t); colour.grade(f,'sepia'); air.vignette(f,.55+.15*nk); air.film_dust(f,t,.5*(1-nk*.6))
    return white(f,1-ease(t,37.18,37.72))
mixr=lambda h:int(h)
ATT=[(1712,226),(1735,170),(1778,118),(1828,68)]
SOL=[(-90,800,0.,215),(-215,905,.21,258),(-370,785,.43,208),(-470,935,.62,268),(-640,850,.8,232)]
def storm(f,cam,t):
    """the attack arrow in the snow and its end"""
    if t<53.45 or t>58.4: return
    g=max(.03,ease(t,53.5,54.7)*(.97+.03*np.sin(t*5))); br=clamp((t-57.12)/.62); jit=3*np.sin(t*70)*ease(t,56.9,57.12)*(t<57.2)
    P=[(x+jit*.4,y) for x,y in ATT]
    if br<1: air.arrow(f,cam,P,g,0,1.,width=34,color=USA,t=t,lift=12,thick=8,broken=br)
def ghost(f,x,y,h,t,rot,gray,a=1.):
    im=ab.general_img(t*.9 if gray<=0 else .24)
    if gray>0: im=im.copy(); c=im[...,:3].astype(np.float32); g=c@np.array([.114,.587,.299],np.float32); im[...,:3]=np.clip(c*(1-gray)+(g[...,None]*np.array([1.06,1.,.95],np.float32)*.92+14)*gray,0,255)
    sprite(f,im,x,y,h*im.shape[0]/ab.GEN_K,rot=rot,a=a,anchor=(.5,ab.GEN_FOOT))
def front(f,cam,t):
    imp=max(hit(t,56.2,8),hit(t,57.15)*.8)
    x,y,_=pt(cam,QC)
    if t>57.1: air.crumble(f,air.arrow_points(cam,ATT,.97,0,width=34,lift=12,thick=8),57.12,t,USA,20,stagger=.5,floor=230); tx_,ty_=air.arrow_points(cam,ATT,.97,0,width=34,lift=12,thick=8)[8]; air.sparks(f,float(tx_),float(ty_),57.12,t,1.3,seed=9)
    # the column fighting the wind
    for i,(dx,fy,ph,h) in sorted(enumerate(SOL),key=lambda q:q[1][1]):
        v=150*(1+.03*i); tt=t-51.9; s=v*min(tt,56.6-51.9)-14*np.sin(tt*2.2+i); bk=max(0,t-57.2-i*.05); X=dx+s-700*bk*min(1,bk/.3); fl=bk>0
        if not -150<X<W+100: continue
        wind=5*np.sin(t*1.9+i*.8); blob(f,X,fy,h*.3,h*.08,.4); ab.draw_cont(f,X,fy-abs(np.sin(tt*3+i))*5,h,t,phase=ph,flip=fl,hz=2.8 if fl else (1.18+.07*i if t<56.6 else .15),rot=(9 if fl else 13)+wind if not fl else -10+wind)
        if not fl and i%2: z=(t*1.6+ph)%1; air.dust(f,X-14,fy,t-z*.7,t,.24,air.POWDER,.7,seed=i)
    # the general
    if 55.1<t<58.75:
        gx,gy=1290,935; ein=outback(t,55.15,.36); q=clamp((t-56.22)/.42); fall=q*q; b=hit(t,56.64,7)*abs(np.sin((t-56.64)*13)) if t>56.64 else 0; rot=-84*fall+16*b+(3*np.sin(t*4) if q<=0 else 0); gr=ease(t,56.25,57.0); a=1-ease(t,58.35,58.7)
        blob(f,gx-130*fall,gy,150+110*fall,30,.45*a); ghost(f,gx,gy-24*fall,400*ein,t-55 if q<=0 else 0,rot,gr,a)
        if t>56.6: air.dust(f,gx-170,gy,56.6,t,1.1,air.POWDER,seed=11)
    if 56.05<t<57.3: # one flash on the wall
        fx,fy=x+95,y-95; pp.glow(f,fx,fy,420,(90,200,255),.95*hit(t,56.12,11)*(t>=56.12)); air.sparks(f,fx,fy,56.12,t,1.,seed=12); air.dust(f,fx,fy+30,56.12,t,.7,seed=13,flat=.8)
    return imp
def render(t):
    if t<30.3: return scene_hi(t)
    if t<31.05:
        p=clamp((t-30.42)/.56)
        if p<=0: return scene_hi(t)
        if p>=1: return scene_j(t)
        return air.map_wipe(scene_hi(t),scene_j(t),p,glow=(255,246,232))
    if t<37.2: return scene_j(t)
    return scene_kq(t)

# ------------------------------------------------------------------ sound: film_b time (film_p0 maps it with audio/remap.json)
WHOOSH=[(25.75,1.3,.55,-.2,.2),(26.6,1.1,.5,-.5,.5),(27.12,.8,.45,0,0),(27.45,.8,.7,0,0),(28.65,1.4,.6,.3,-.6),(29.45,1.5,.65,-.8,.7),(30.65,1.2,.75,-.8,.8),(31.4,1.1,.5,0,.2),(32.05,1.,.45,.4,-.3),(32.9,1.4,.65,-.7,.7),(34.55,1.1,.45,.3,-.1),(36.95,1.8,.8,0,0),
 (37.45,1.3,.6,-.3,.1),(38.2,.9,.45,0,.3),(39.0,1.,.4,.2,-.1),(40.2,1.5,.6,-.5,.8),(41.9,1.3,.65,.8,-.2),(43.0,1.4,.6,0,0),(44.75,1.,.45,0,.1),(45.5,1.1,.5,.2,-.2),(47.1,1.1,.45,.3,-.4),(48.75,.8,.7,0,0),(49.6,1.3,.4,-.4,.4),(50.7,1.,.65,0,-.4),(51.4,1.4,.8,-.5,.2),(52.1,1.3,.5,.4,-.3),(53.2,1.5,.5,-.6,.6),(54.4,1.3,.4,.3,-.1),(55.95,.9,.5,0,0),(56.7,1.1,.4,0,-.2),(57.75,1.3,.4,0,0),(58.65,1.3,.65,-.7,.7),(59.3,1.,.45,.4,-.2),(60.1,1.3,.5,.5,-.5),(60.85,1.,.55,-.3,.2),(61.6,1.1,.45,0,0),(63.5,1.8,.7,0,0)]
SFX=[('pop-medium-in',25.4,-24,-.6,None),('pop-small-in',26.65,-24,0,None),('pop-small-in',26.98,-25,-.2,None),('pop-small-in',27.1,-25,.3,None),('pop-small-in',32.0,-24,-.4,None),('pop-small-in',32.6,-24,.6,None),
 ('impact-light-firm',38.3,-20,0,None),('fire',38.32,-25,0,1.4),('foley-card-slide',38.47,-23,.3,None),('pop-small-in',39.98,-23,.6,None),('writing-marker-draw' if 0 else 'impact-light-firm',40.98,-20,.6,None),('pop-medium-in',44.72,-23,.5,None),
 ('pop-small-in',51.0,-24,0,None),('pop-medium-in',55.18,-23,.3,None),('foley-card-slide',55.55,-23,.4,None),('boom-hit-soft',56.13,-19,.1,None),('impact-medium-soft',56.66,-20,.2,None),('pop-small-in',58.97,-24,-.5,None)]
