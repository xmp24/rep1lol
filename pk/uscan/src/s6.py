"""Section 6 (461.72-556.75): the navy nobody knows, the bomb it did not build, the house with the strong neighbour, the bill, Suez and the medal."""
import os,numpy as np,cv2
from functools import lru_cache
from core import *
import rig,colour,clay,sun,air,people as pp,art_s6 as A
from rig import Track
from flagchar import FlagChar
from film_b import FC,slab,night,shake,blob,pt,tx,lab,pin,hit,mix,qp,path_at
try: import globe
except Exception: globe=None
T0,T1=461.72,556.75
USA,RED=colour.USA,colour.CANADA; USA_S,RED_S=(10,150,225),(20,30,190)
I,MS=A.img,A.ms
# ================================================================ camera
M1=Track([(461.3,-300,-300,5600,24,-3),(462.5,-250,-450,4300,36,-1),(463.7,-100,-350,3600,44,2.5),(464.6,-50,200,5900,40,.5),(465.7,-30,330,5700,47,-2),(466.65,0,260,4700,51,1.),(467.25,250,210,4500,50,1.5),
 (467.95,2720,300,1500,40,-3),(469.5,2800,360,1180,50,1.5),(471.3,2900,410,1060,54,3),(472.3,3000,540,1750,49,-1),(473.3,3080,700,3300,43,1.5),(474.9,3000,620,3700,40,-2.5),(476.4,2600,330,3300,38,0),(477.2,1700,-60,2700,30,-4),(479.0,250,-160,2550,22,3.5),
 (479.7,-1500,-380,2500,36,1),(481.2,-800,-300,2900,43,-2),(482.8,-80,-120,3500,45,1.5),(483.45,-820,-1650,1900,40,3),(484.75,-960,-1830,1050,52,-2.5),(485.35,1350,80,1800,42,2),(486.7,1640,180,1250,48,-1.5),(488.7,1720,230,1480,44,2),(490.0,1480,240,1700,40,-1),
 (490.8,150,380,2700,40,2),(492.4,250,360,2350,48,-1.5),(493.6,260,400,2150,51,1),(495.1,-50,620,2700,44,2.5),(495.9,-250,-450,3500,38,-2),(497.4,-330,-560,2500,45,1.5)],soft=.08)
M2=Track([(504.4,-300,900,2300,38,3),(505.4,-350,820,2700,54,-1),(506.6,-250,250,4000,54,2),(507.9,-150,-50,4900,51,-2),(508.6,-60,300,5200,34,-1),(509.5,-50,330,4300,48,3.5),(510.6,0,300,4600,52,-3),(511.6,100,-300,4900,40,-1),(512.4,350,-1650,4300,34,2.5),(513.6,150,-1500,3700,44,-1.5),(514.5,50,-650,4300,44,1),(515.3,0,60,4300,49,-2),(516.4,-50,50,3500,52,1)],soft=.09)
M3=Track([(523.9,-200,-200,5200,32,3),(525.2,-250,-420,3700,42,1),(526.3,-200,-560,2900,49,-2),(527.2,-50,-300,6200,24,0)],soft=.08)
M4=Track([(550.2,-260,1250,2300,40,3),(551.9,-80,860,2700,50,-1.5),(553.2,0,900,3200,47,1),(554.2,-250,-750,3000,40,-3),(555.2,-300,-1080,2700,46,1.5),(556.1,-60,120,5300,40,-.5),(557.2,0,260,4300,45,1)],soft=.08)
SZ=Track([(528.0,-60,-120,3700,26,0),(529.0,-330,-360,2550,38,-2.5),(529.9,-90,-230,1950,43,1.5),(531.0,-20,-40,1250,47,-1.5),(532.2,0,-20,1080,50,1.5),(533.2,0,-60,1750,43,-2.5),(535.3,60,-40,2350,38,2),(536.2,130,20,1850,34,0),(537.8,60,60,1550,40,-2),(539.6,-60,40,1750,43,1.5),(541.2,-160,40,1550,45,-1),(543.0,-190,35,1200,50,2),(545.0,-90,12,1070,53,-1.5),(546.6,10,-5,1220,49,1),(547.7,45,-20,1800,38,-2),(549.2,20,-20,1350,42,2),(550.9,0,0,1000,46,-1)],soft=.09)
GT=globe.GTrack([(526.4,-96,46,.30,8,0),(527.0,-70,46,.42,6,-3),(527.7,-10,40,.40,8,3),(528.5,31.9,31.6,.155,26,0),(529.,31.9,31.6,.14,28,0)]) if globe else None
class Cam2:
    """camera over a painted stage: centre (cx,cy) in stage px, zoom, roll"""
    def __init__(s,cx,cy,z,r):
        a=np.radians(r); s.z=z; s.r=r; s.R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])*z; s.o=np.array([960,540.])-s.R@[cx,cy]; s.M=np.hstack([s.R,s.o[:,None]])
    def p(s,x,y): v=s.R@[x,y]+s.o; return float(v[0]),float(v[1])
class Track2:
    def __init__(s,k,soft=.08):
        from scipy.interpolate import PchipInterpolator
        k=np.array(k,float); s.t0,s.t1=k[0,0],k[-1,0]; q=k[:,1:].copy(); q[:,2]=np.log(q[:,2]); s.f=PchipInterpolator(k[:,0],q,axis=0); s.o=np.linspace(-1,1,9)*soft*1.6; s.g=np.exp(-(s.o/soft)**2); s.g/=s.g.sum()
    def at(s,t): v=(s.f(np.clip(t+s.o,s.t0,s.t1))*s.g[:,None]).sum(0); z=np.exp(v[2]); return Cam2(v[0]+7/z*np.sin(t*1.1),v[1]+6/z*np.sin(t*.9+1),z*(1+.005*np.sin(t*.8)),v[3]+.3*np.sin(t*.7))
HS=Track2([(496.8,1800,1230,1.55,-2),(497.6,1700,1240,1.28,1),(498.4,980,1480,1.0,-2.2),(499.1,1750,1440,.92,0),(499.9,2620,1470,1.0,2.2),(500.75,1800,900,1.0,-1.5),(501.4,1800,1250,1.18,1),(502.2,1800,1790,1.2,-1.2),(503.5,1800,1790,1.40,1.4),(504.3,1800,1470,.68,-.5),(505.0,1800,1420,.64,0)])
DN=Track2([(515.7,1450,820,.74,1.5),(516.9,960,720,1.08,-1.5),(517.6,1060,740,1.12,1),(518.6,1180,1120,1.22,2),(519.35,2040,690,1.2,-1.4),(520.2,2090,660,1.34,1.2),(520.95,930,640,1.12,-1),(521.9,800,600,1.42,1.6),(522.5,980,880,1.06,-1.4),(523.3,1940,930,1.1,1.4),(523.85,2090,710,1.36,-1.6),(524.6,1450,790,.76,0)])
TRANS=[(497.12,'in'),(504.68,'up'),(516.12,'left'),(524.3,'in'),(550.6,'in')]; TH=.2
def _tr(T):
    if T<497.12: return M1
    if T<504.68: return None
    if T<516.12: return M2
    if T<524.3: return None
    if T<526.95: return M3
    if T<528.35: return None
    if T<550.6: return SZ
    return M4
def cam(T): tr=_tr(T); return tr.at(T) if tr else None
# ================================================================ helpers
def base(cam,T,seed=3,dens=.3,us=.55,ca=.62): f=np.array(colour.ground(cam,'today')); us>0 and colour.tint(f,cam,'usa',USA,us,.7,.8); ca>0 and colour.tint(f,cam,'canada',RED,ca,.7,.8); air.clouds(f,cam,T,dens,seed,part='shadow',shadow=.3); return f
def end(f,T,imp=0.,v=.5): f=shake(f,imp,T); colour.grade(f,'today'); air.vignette(f,round(v*20)/20); return f
def io(T,a,b,d=.32): return outback(T,a,d)*(1-ease(T,b,b+.22)) if T<b+.22 else 0.
def spr(f,im,x,y,h,rot=0,k=1.,a=1.,anchor=(.5,.5),flip=False,sq=1.):
    if k>.02 and a>.01: sprite(f,im,x,y,h*k,rot=rot,a=a,anchor=anchor,flip=flip,squash=sq)
def spot(f,x,y,r,k):
    """everything goes to night except a soft beam"""
    if k<=.01: return
    d=f.copy(); night(d,k); d=cv2.convertScaleAbs(d,alpha=1-.35*k); yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32); m=np.clip(1.25-np.hypot((xx*4-x),(yy*4-y)*1.25)/r,0,1); m=(m*m*(3-2*m)*255).astype(np.uint8); m=cv2.merge([cv2.resize(m,(W,H))]*3); f[:]=cv2.add(cv2.multiply(f,m,scale=1/255.),cv2.multiply(d,255-m,scale=1/255.)); cv2.add(f,cv2.convertScaleAbs(m,alpha=.10*k),dst=f)
@lru_cache(300)
def _small(name,h,flip=False): im=I(name); q=cv2.resize(im,(max(2,int(im.shape[1]*h/im.shape[0])),h),interpolation=cv2.INTER_AREA); return q[:,::-1].copy() if flip else q
CANW=(-420,-900)
# ================================================================ A  almost nobody knows / right there
def scene_a(T,cam):
    f=np.array(colour.ground(cam,'today')); air.clouds(f,cam,T,.3,3,part='shadow',shadow=.3); hu=430*ease(T,464.5,465.3); hc=26+404*spring(T,466.42,1.3,5.5)
    if hc>45 or hu<20: slab(f,cam,'canada',hc,RED,RED_S); hu>3 and slab(f,cam,'usa_lower48',hu,USA,USA_S)
    else: slab(f,cam,'canada',hc,RED,RED_S); slab(f,cam,'usa_lower48',hu,USA,USA_S)
    f=rig.mblur(f,M1.at,T); air.clouds(f,cam,T,.3,3,part='cloud',a=.9); x,y,_=pt(cam,CANW,hc); dk=1-ease(T,464.2,465.0)
    if dk>0: sw=(1-ease(T,462.0,462.75))*(1 if T<462.75 else 0); spot(f,x+900*np.sin((T-461.3)*3.1)*sw,y+60+260*sw,430+110*ease(T,462.7,463.4),dk)
    imp=hit(T,466.62)*.9
    if 462.0<T<464.7: pp.pop(f,tx('ALMOST *NOBODY* KNOWS'),960,900,150,T,462.75,464.35,'swing',rot=-1.5+1.2*np.sin(T*2))
    if T>462.25: 
        q=ease(T,464.4,465.2); FC('canada').draw(f,x+60,y+30,mix(270,235,q),T,[(-9,'curious'),(464.2,'confident'),(466.5,'proud')],look=(np.sin(T*2.2)*.9,.1) if T<464.3 else (.2,.6 if T<466.4 else -.2),scale=outback(T,462.28,.34),talk=462.6<T<464.0)
    if T>464.7:
        x2,y2,_=pt(cam,(-60,1000),hu); FC('usa').draw(f,x2,y2,235,T,[(-9,'confident'),(466.6,'shocked')],look=(-.1,-.9) if T>465.8 else (.3,0),scale=outback(T,464.8,.34))
    if 466.5<T<467.6: pp.pop(f,tx('*RIGHT* THERE'),1480,250,150,T,466.62,467.3,'drop',rot=3+1.3*np.sin(T*2)); air.sparks(f,x+60,y+150,466.62,T,1.4,seed=4)
    return end(f,T,imp)
# ================================================================ B  the navy
SEA0=np.array([(2700,330),(2890,250),(2810,480),(3040,420),(2960,620),(3200,560)],float)
@lru_cache(1)
def fleet():
    from shapes import mask
    r=np.random.default_rng(12); m=cv2.dilate(np.asarray(mask('full','land'))[::4,::4],np.ones((25,25),np.uint8)); L=[tuple(p) for p in SEA0]
    for j,y in enumerate(np.arange(-900,2100,112)):
        for i in range(26): 
            p=(1650+i*150+(75 if j%2 else 0)+r.uniform(-34,34),y+r.uniform(-30,30)); u,v=int((p[0]+6000)/6),int((p[1]+4300)/6)
            if m[v,u]<20 and min(np.hypot(p[0]-a,p[1]-b) for a,b in SEA0)>105: L.append(p)
    q=np.array(L); d=np.hypot(q[:,0]-2950,q[:,1]-500); d[:6]=0; return q[np.argsort(d,kind='stable')]
def ships(f,cam,T):
    P=fleet(); n=len(P); g=ease(T,471.95,474.6); hk=mix(80,60,ease(T,471.9,473.4)); t0=np.where(np.arange(n)<6,468.55+.24*np.arange(n),472.0+2.4*(np.arange(n)/n)**.6); D=[]
    X,Y,K=cam.project(P[:,0]+(T-470)*11,P[:,1]-(T-470)*2.5,0)
    ok=(T>t0)&(X>-160)&(X<W+160)&(Y>-60)&(Y<H+120)
    for i in np.where(ok)[0][np.argsort(Y[ok])]:
        h=hk*K[i]; s=min(1.12,outback(T,t0[i],.34)); b=np.sin(T*(2.1+.5*(i%5)/5)+i*1.7); x,y=X[i],Y[i]+b*h*.045; hh=int(h*s)
        if hh<6: continue
        w=hh*2.15; pts=np.int32([[x+w*.44,y+hh*.33],[x-w*.30,y+hh*.30],[x-w*(.95+.06*b),y+hh*.46],[x-w*.42,y+hh*.47],[x-w*.8,y+hh*.66],[x-w*.1,y+hh*.50],[x+w*.42,y+hh*.40]])*8; cv2.fillPoly(f,[pts],(248,236,206),cv2.LINE_AA,3)
        if hh>75: sprite(f,I('ship'),x,y,hh,rot=2.6*b); 
        else: over(f,_small('ship',hh//2*2),x-w/2,y-hh/2)
FL=ROOT+'/work/fleet/'
def insert(T):
    k=int(round((T-473.3)*60)); fn=f'{FL}f_{k:03d}.png'
    if 0<=T-473.3<=3.5 and os.path.exists(FL+'f_209.png') and os.path.exists(fn):
        import seq; im=seq.frame(FL+'f_%03d.png',(T-473.3)*60,210); return im if im.shape[1]==W else cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC)
def scene_b(T,cam):
    im=insert(T); ka=ease(T,473.3,473.5)*(1-ease(T,476.55,476.79)) if im is not None else 0; imp=0.
    if ka<1:
        f=base(cam,T,4,.24); f=rig.mblur(f,M1.at,T); ships(f,cam,T); air.clouds(f,cam,T,.24,4,part='cloud',a=.85,edge=.5); f=end(f,T,hit(T,473.75)*.5)
        if ka>0: f=cv2.addWeighted(f,1-ka,im,ka,0)
    else: f=im
    if T<471.6: hx,hy,_=pt(cam,(2476,55)); 60<hx<W-60 and hy>200 and pin(f,lab('HALIFAX',70,1),hx,hy,92,T,468.0,471.3,60,rot=1.5*np.sin(T*2))
    o=ease(T,471.35,471.6); 
    if 467.4<T<471.65: imp=pp.year_reel(f,1939,T,468.4,1570+700*o,190,215,roll=.75)
    if T>471.4: o2=ease(T,473.0,473.25); imp=max(imp,pp.year_reel(f,1945,T,472.15,1570+760*o2,190,215,roll=.6)) if T<473.3 else 0
    if 469.9<T<471.7: pp.pop(f,tx('A *HANDFUL*'),420,900,140,T,470.25,471.45,'slide',rot=-2+1.4*np.sin(T*2))
    if 471.8<T<476.2: pp.counter(f,400,T,471.95,1.8,720 if T<473 else mix(720,960,ease(T,473.,473.5)),150,150,'+ SHIPS',13)
    if T>475.4: pp.pop(f,tx('*TOP* NAVY'),960,880,150,T,476.0,476.95,'drop',rot=1.5*np.sin(T*2))
    if 473.7<T<474.7: air.sparks(f,960,150,473.77,T,1.3,seed=7)
    return f
# ================================================================ C  the air force
VEE=[(0,0)]+[(s*i,i*.80) for i in(1,2,3) for s in(-1,1)]
def scene_c(T,cam):
    f=base(cam,T,6,.34); f=rig.mblur(f,M1.at,T); air.clouds(f,cam,T,.34,6,part='cloud',a=.8); a=np.radians(-68); R_=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]); e=1-ease(T,476.6,477.45); o=ease(T,478.95,479.75); J=[]
    for v,(cx,cy,s,ph) in enumerate(((560,560,1.,0.),(1240,250,.72,1.3),(1290,830,.86,2.4))):
        for i,(ux,uy) in enumerate(VEE):
            q=R_@np.array([ux*175*s,uy*175*s]); J.append((cx+q[0]+1700*e*(1+.2*v)-2100*o**1.6+16*np.sin(T*1.1+ph+i)+(T-478)*-60*s,cy+q[1]+260*e-500*o**1.6+12*np.sin(T*1.7+i*1.3+ph),190*s,np.sin(T*1.3+i+ph)*2.5))
    sh=np.zeros((H//4,W//4),np.uint8)
    for x,y,h,r in J:
        c=np.array([x+95,y+150]); b=np.radians(-68+r); M=np.array([[np.cos(b),-np.sin(b)],[np.sin(b),np.cos(b)]])*h*.8/600
        for P in([(-280,60),(280,60),(280,95),(-280,95)],[(-30,-170),(30,-170),(20,300),(-20,300)],[(-85,275),(85,275),(85,300),(-85,300)]): cv2.fillPoly(sh,[np.int32((np.array(P)@M.T+c)/4*8)],255,cv2.LINE_AA,3)
    sh=cv2.resize(cv2.GaussianBlur(sh,(0,0),1.6),(W,H)); f[:]=cv2.multiply(f,cv2.merge([255-cv2.convertScaleAbs(sh,alpha=.42)]*3),scale=1/255.)
    for k,(x,y,h,r) in enumerate(J):
        if -200<x<W+200:
            sprite(f,I('plane'),x,y,h,rot=-68+r); b=np.radians(-68+r); M=np.array([[np.cos(b),-np.sin(b)],[np.sin(b),np.cos(b)]])*h/702
            for px in(-170,-88,88,170): c=M@[px,-52]+[x,y]; z=T*70+px+k; d=M@[36*np.cos(z),0]; cv2.line(f,tuple(np.int32((c-d)*8)),tuple(np.int32((c+d)*8)),(225,235,240),3,cv2.LINE_AA,3)
    air.speed_lines(f,T,.25*ease(T,477,477.5)*(1-o),900,540,760); imp=hit(T,478.12)*.5; f=end(f,T,imp)
    if T<477.2: pp.pop(f,tx('*TOP* NAVY'),960,880,150,T,476.0,476.95,'drop',rot=1.5*np.sin(T*2))
    pp.pop(f,tx('*4TH* AIR FORCE'),960,900,160,T,477.7,479.1,'drop',rot=-1.5+1.3*np.sin(T*2)); return f
# ================================================================ D  one in eleven
ROW=[(-1520+i*288,-60+36*np.sin(i*2.1)) for i in range(11)]; KIND=[0,6,5,2,8,3,1,4,7,0,6]
def scene_d(T,cam):
    f=base(cam,T,3,.26); f=rig.mblur(f,M1.at,T); air.clouds(f,cam,T,.26,3,part='cloud',a=.6,edge=.6); o=ease(T,482.95,483.25)
    for i,p in enumerate(ROW):
        t0=479.95+.085*i; x,y,_=pt(cam,p); y+=150; s=outback(T,t0,.32); 
        if s<.03 or not -120<x<W+120: continue
        me=i==5; j=max(0,np.sin((T-481.05)*9))*46*(T>481.05)*(T<481.75) if me else abs(np.sin(T*(3+.4*(i%4))+i))*7; g=1-.45*ease(T,482.0,482.3)*(not me); h=250*(1+.16*ease(T,481.0,481.3)*me)
        me and T>481 and pp.glow(f,x,y-140,260*ease(T,481,481.3),(70,205,255),.75); blob(f,x,y,54,13,.4); pp.draw_civilian(f,KIND[i],x,y-j+500*o,h,T,scale=s,a=g,flip=i%2>0)
        if me and T>480.95: k=clamp((T-480.98)/.16); spr(f,I('ghelm'),x+2,y-j-h*.90-(1-k*k)*420+500*o,h*.34,rot=-3+22*hit(T,481.14,6)*np.sin((T-481.14)*26)*(T>481.14))
    pp.counter(f,1000000,T,479.72,.75,960,150-400*o,150,'+ SERVED'); imp=hit(T,480.47)*.35
    pp.pop(f,tx('*1* IN 11'),960,905,170,T,482.05,482.95,'drop',rot=1.5*np.sin(T*2)); return end(f,T,max(imp,hit(T,482.25)*.5))
# ================================================================ E  uranium, blackboard, blueprint
GB=(-981,-1939)
def scene_e(T,cam):
    f=base(cam,T,5,.22); f=rig.mblur(f,M1.at,T); air.clouds(f,cam,T,.22,5,part='cloud',a=.7,edge=.6); imp=0.
    if T<485.6:
        x,y,_=pt(cam,GB); x,y=x,y+40; q=ease(T,484.7,484.95); s=1-q; p=.5+.5*np.sin(T*9)
        if T>483.85:
            for i in range(3):
                z=((T-484.05)*.9+i/3)%1
                if T>484.05+i*.2: air.ring(f,x,y+90,90+430*z,(70,255,170),13,(1-z)*s,.55)
            pp.glow(f,x,y-70,470,(60,240,130),(.55+.25*p)*ease(T,483.9,484.2)*s); pp.pop(f,I('rock'),x,y-60,430,T,483.92,484.78,'drop',rot=2*np.sin(T*2.2)); imp=hit(T,484.12)*.7; air.dust(f,x,y+110,484.12,T,.9,seed=3); pp.glow(f,x,y-90,230,(90,255,190),.45*p*s*ease(T,484.1,484.3))
            pp.pop(f,I('rock'),x,y-60,430,T,483.92,484.78,'drop',rot=2*np.sin(T*2.2))
            pp.pop(f,MS('Radioactive',9),x+430,y-230,210,T,484.3,484.72,'spin',rot=8*np.sin(T*3)); pp.pop(f,tx('*URANIUM*'),x-20,y+280,135,T,484.18,484.75,'swing',rot=-2+1.5*np.sin(T*2))
    if 485.0<T<487.9:
        o=ease(T,487.45,487.8); bx,by=960,430-1000*o*o; k=outback(T,485.2,.36)
        if k>.02:
            r=1.2*np.sin(T*1.7); spr(f,I('chalk'),bx,by,640,r,k); g=ease(T,486.15,486.9); b=I('bombchalk'); c=int(b.shape[1]*(.52+.46*g))
            if g>0: z=b.copy(); z[:,c:]=0; spr(f,z,bx,by,640,r,k)
        for i,(kd,px,t0,fl) in enumerate(((1,340,485.25,False),(3,1590,485.42,True),(8,560,485.6,False))):
            s=outback(T,t0,.3)*(1-ease(T,487.35+i*.05,487.55+i*.05)); hop=abs(np.sin(T*(5+i)+i))*18*(486.4<T<487.2); blob(f,px,955,70*s,16*s,.4) if s>.05 else None; s>.03 and pp.draw_civilian(f,kd,px,955-hop,(400,390,330)[i],T,scale=s,flip=fl)
        if 486.4<T: pp.pop(f,MS('Atom symbol',8),1390,820,170,T,486.42,487.35,'spin',rot=10*np.sin(T*3))
        imp=max(imp,hit(T,485.4)*.35)
    if T>487.05:
        o=ease(T,490.0,490.35); FC('canada').draw(f,480-700*o,560,300,T,[(-9,'curious'),(488.0,'proud'),(489.25,'bored'),(489.75,'proud')],look=(.9,-.1) if T<490 else (.5,.6),scale=outback(T,487.1,.36),talk=487.3<T<488.6)
        k=int(clamp((T-489.28)/.30)*11.99); q=ease(T,489.68,490.08); bx,by=mix(1240,1610,q),mix(470,790,q)-330*np.sin(np.pi*q); un=ease(T,487.75,488.15); s=outback(T,487.7,.3)
        if T<489.28 and s>.02: im=I('blue'); w=max(40,int(im.shape[1]*un)); z=im[:,(im.shape[1]-w)//2:(im.shape[1]+w)//2]; spr(f,z,1240,470,600,2+1.2*np.sin(T*2),min(1,s)); cxs=(-1,1); [cv2.circle(f,(int(1240+c*w*.43),int(470+c*8)),1,(255,255,255),1) for c in cxs]
        spr(f,MS('Wastebasket',9),1620,830+400*ease(T,490.0,490.3),300,2*hit(T,490.05,5)*np.sin(T*40),outback(T,488.95,.3))
        if 489.28<=T<490.1: im=A.crumple(k) if k<11 else I('ball'); spr(f,im,bx,by,600 if k<11 else mix(250,170,q),rot=mix(2,420,q)+4*np.sin(T*60)*(q<=0))
        imp=max(imp,hit(T,489.3)*.35)
        pp.pop(f,tx("IT *DIDN'T*"),1240,170,150,T,489.5,490.12,'drop',rot=-2)
    return end(f,T,imp)
# ================================================================ F  warheads go home / why would it need them
RT=path_at([(-1900,1150),(-900,820),(100,520),(850,300),(1330,150)])
def scene_f(T,cam):
    f=base(cam,T,3,.26); f=rig.mblur(f,M1.at,T); air.clouds(f,cam,T,.26,3,part='cloud',a=.6,edge=.6); fn,Ln=RT; imp=0.
    if T<495.7:
        for i in(2,1,0):
            u=ease(T,489.9+i*.12,491.9+i*.12)*(1-.18*i-.02)-(ease(T,493.9+(2-i)*.10,495.5+(2-i)*.1))*(1.0-.17*i+.1); 
            if u<=0: continue
            p=fn(u*Ln); x,y,k=pt(cam,p); mv=T<492.3 or T>494.0; bk=T>494.0; h=195*(1+.0*k); b=abs(np.sin(T*17+i*2))*(5 if mv else 0); blob(f,x,y+16,h*1.1,20,.4); spr(f,I('truck'),x,y-h*.32-b,h,rot=(-5 if not bk else -5)+.8*np.sin(T*13+i),flip=bk)
            if mv: z=(T*2.6+i*.4)%1; air.dust(f,x+(190 if bk else -190),y+10,T-z*.6,T,.30,a=.6,seed=i)
        o=ease(T,494.9,495.25); FC('canada').draw(f,1180,215-600*o,200,T,[(-9,'curious'),(492.3,'bored'),(494.05,'wave')],look=(-.7,.6),scale=outback(T,490.9,.34)); FC('usa').draw(f,330,890+500*o,195,T,[(-9,'point'),(492.4,'proud'),(494.2,'wave')],look=(.8,-.4),scale=outback(T,490.45,.34),talk=490.6<T<491.6)
        if T>492.5: k=ease(T,494.75,495.05); imp=pp.year_reel(f,1984,T,493.4,350,190-430*k,220,roll=.75)
        pp.pop(f,tx('AMERICAN *WARHEADS*'),1180,925,130,T,491.45,492.55,'swing',rot=-1+1.2*np.sin(T*2))
    else:
        x,y,_=pt(cam,CANW); FC('canada').draw(f,x,y+40,310,T,[(-9,'curious'),(496.5,'proud')],look=(np.sin(T*3),-.4),scale=outback(T,495.62,.34),talk=495.85<T<496.9)
        for i,(dx,dy,s) in enumerate(((-430,-120,190),(420,-170,230),(520,170,150))): pp.pop(f,qp(),x+dx,y+dy+12*np.sin(T*3+i*2),s,T,496.05+i*.17,None,'spin',rot=(-9,8,14)[i]+6*np.sin(T*2.7+i))
        spr(f,I('truck'),x-480,y+230,190,-4+2*np.sin(T*4),outback(T,496.5,.3))
    return end(f,T,imp)
# ================================================================ G  the house
def stage(name,c): return cv2.warpAffine(I(name)[...,:3],c.M,(W,H),flags=cv2.INTER_AREA if c.z<.75 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def water(f,c,x0,x1,lv,T,ph):
    """a slab of sea cut open: wavy top, darker with depth"""
    bot=A.GR+75; 
    if lv>bot-25: return
    x=np.linspace(x0,x1,70); lay=((0,(236,214,120)),(26,(214,164,44)),(150,(188,126,22)),(330,(152,92,14)),(560,(112,62,10))); d=f.copy()
    for j,(dy,col) in enumerate(lay):
        y=lv+dy+(20-3*j)*np.sin(x*.012+T*(3.2-.4*j)+ph+j)+9*np.sin(x*.031-T*4.1+j*2)
        if (y>bot).all(): continue
        P=np.vstack([np.stack([x,np.minimum(y,bot)],1),[[x1,bot],[x0,bot]]]); q=P@c.R.T+c.o; cv2.fillPoly(d,[np.int32(np.round(q*8))],col,cv2.LINE_AA,3)
        if j==0: top=q[:70]
    cv2.addWeighted(d,.90,f,.10,0,f); cv2.polylines(f,[np.int32(np.round(top*8))],False,(255,255,255),max(3,int(12*c.z)),cv2.LINE_AA,3)
def scene_g(T):
    c=HS.at(T); im2=hit(T,503.62,7) if T>=503.62 else 0; ice=clamp((T-500.08)/.24); f=stage('stage',c); z=c.z; P=lambda x,y:c.p(x,y); sr=c.r; S_=lambda im,x,y,h,r=0,k=1.,**kw:spr(f,im,*P(x,y),h*z,r+sr,k,**kw)
    lvL=mix(A.GR+90,1010,outback(T,497.75,.62,1.1)) if T>497.75 else 9e3; lvR=mix(A.GR+90,1010,outback(T,499.12,.6,1.1)) if T>499.12 else 9e3
    water(f,c,-400,A.HX0-106,lvL,T,0.); water(f,c,A.HX1+106,4000,lvR,T,2.)
    if T>498.0:
        S_(MS('Tropical fish',8),560+90*np.sin(T*.8),1660+20*np.sin(T*3),150,5*np.sin(T*4),outback(T,498.2,.3)); S_(MS('Spouting whale',8),760,1000+22*np.sin(T*2.4),250,4*np.sin(T*2),outback(T,498.3,.34)); S_(pp.label('PACIFIC',80),640,1330,150,1.5*np.sin(T*2),outback(T,498.02,.3))
    if T>499.3:
        S_(MS('Sailboat',8),2800+40*np.sin(T),930+20*np.sin(T*2.2),270,6*np.sin(T*2.2),outback(T,499.55,.34)); S_(MS('Octopus',8),3010,1690+18*np.sin(T*2.7),190,7*np.sin(T*2),outback(T,499.7,.3)); S_(pp.label('ATLANTIC',80),2880,1330,150,1.5*np.sin(T*2+1),outback(T,499.36,.3))
    # upstairs
    j=im2*30*abs(np.sin((T-503.62)*14)); S_(MS('Couch and lamp',8),1480,1352-j*.5,290); S_(MS('Potted plant',8),2250,1380-j*.7,220,2*np.sin(T*1.5)); cx,cy=P(1800,1275-j)
    h=FC('canada').draw(f,cx,cy,235*z,T,[(-9,'proud'),(498.2,'curious'),(500.3,'shocked'),(500.95,'proud'),(503.6,'shocked')],look=(-.9,0) if 497.9<T<498.8 else (.9,0) if 499.1<T<500 else (0,-.9) if 500<T<500.8 else (0,.9) if T>501.4 else (.2,.2),hands={'R':(.62,.10,10.,'hold')})
    if 'handR' in h: a,b=h['handR']; spr(f,MS('Teacup without handle',7),a+20*z,b-52*z-j*z*1.6,120*z,6*np.sin(T*2)+30*im2)
    # downstairs
    lift=(.5-.5*np.cos((T-501.6)*2*np.pi*1.25)); drop=clamp((T-503.42)/.2); by=mix(mix(1735,1590,lift),2045,drop*drop); hh=(by-1845)/265.; hx=.62; q=T<503.42
    if by<1850 or not q: pass
    u=FC('usa').draw(f,*P(1800,1862+14*lift*q),265*z,T,[(-9,'confident'),(503.4,'proud')],look=(0,-.8) if q else (.2,-.7),hands={'L':(-hx,max(-1.05,hh),0.,'fist'),'R':(hx,max(-1.05,hh),0.,'fist')} if q else None)
    S_(I('barbell'),1800,by,300,2.5*np.sin(T*5)*q+3*im2*np.sin(T*50)); S_(MS('Flexed biceps',8),1420,1935,185,8*np.sin(T*5),outback(T,502.75,.3)); S_(MS('Trophy',8),2235,1965,200,3*np.sin(T*3),outback(T,502.95,.3))
    if im2>0: a,b=P(1800,2070); air.dust(f,a,b,503.62,T,1.1,seed=5)
    # roof of ice
    if ice>0:
        y=A.ROOF-78-(1-ice*ice)*1300; S_(I('iceroof'),1800,y,640,0,1.,sq=1-.10*hit(T,500.32,7)*np.cos((T-500.32)*26)*(T>500.32)); a,b=P(1800,A.ROOF-20); air.dust(f,a,b,500.32,T,1.5*z,air.POWDER,seed=9); S_(MS('Snowman',8),1530,650,260,4*np.sin(T*2.5),outback(T,500.72,.32)); air.snow(f,T,.55*ease(T,500.1,500.5)*(1-ease(T,501.2,501.7)),.45)
    if 502.0<T<504.1: pp.pop(f,tx('STRONGEST *MILITARY*'),960,915,140,T,502.2,503.35,'slide',rot=-1.5+1.2*np.sin(T*2))
    if T>503.9: pp.pop(f,tx('*NICE* ADDRESS'),960,960,120,T,504.0,None,'swing')if 0 else None
    return end(f,T,max(im2*1.,hit(T,500.32)*.8 if T>=500.32 else 0),.4)
# ================================================================ H  bars and the pie
def poly3(f,cam,P,z,col,edge=None,ew=3):
    P=np.asarray(P,float); x,y,_=cam.project(P[:,0],P[:,1],z); q=np.int32(np.round(np.clip(np.stack([x,y],1),-6000,8000)*8)); cv2.fillPoly(f,[q],col,cv2.LINE_AA,3); edge and cv2.polylines(f,[q],True,edge,ew,cv2.LINE_AA,3)
def box(f,cam,x,y,w,h,c):
    if h<6: return
    a=w/2; lt_=tuple(int(min(255,v*1.18+18)) for v in c); dk_=tuple(int(v*.55) for v in c); Q=[(x-a,y-a),(x+a,y-a),(x+a,y+a),(x-a,y+a)]; sx,sy,_=cam.project(np.array([x-a,x+a]),np.array([y+a,y+a]),0)
    def face(p,q,col): X=np.array([p[0],q[0],q[0],p[0]]); Y=np.array([p[1],q[1],q[1],p[1]]); u,v,_=cam.project(X,Y,np.array([0,0,h,h])); g=np.int32(np.round(np.stack([u,v],1)*8)); cv2.fillPoly(f,[g],col,cv2.LINE_AA,3); cv2.polylines(f,[g],True,(255,255,255),3,cv2.LINE_AA,3)
    d=f.copy(); poly3(d,cam,[(x+a,y-a),(x+a+min(900,h*.5),y-a+min(700,h*.36)),(x+a+min(900,h*.5),y+a+min(700,h*.36)),(x-a,y+a)],0,(10,14,20)); cv2.addWeighted(d,.32,f,.68,0,f)
    side=cam.project(x,y,h)[0]; 
    if side<W/2: face(Q[1],Q[2],dk_)
    else: face(Q[3],Q[0],dk_)
    face(Q[3],Q[2],c)
    for i in range(1,int(h//150)+1): u,v,_=cam.project(np.array([x-a,x+a]),np.array([y+a]*2),i*150.-20); cv2.line(f,(int(u[0]*8),int(v[0]*8)),(int(u[1]*8),int(v[1]*8)),dk_,2,cv2.LINE_AA,3)
    poly3(f,cam,Q,h,lt_,(255,255,255),4)
BARS=[('china',336,(52,58,206)),('russia',190,(176,120,70)),('germany',114,(96,96,104)),('india',92.1,(70,150,70))]
@lru_cache(1)
def planet():
    fn=ROOT+'/assets/s6_planet.png'
    if not os.path.exists(fn):
        c=globe.GCam(-40,28,1.,0,0); g=globe.draw(c); r=int(H*.425); im=g[540-r:540+r,960-r:960+r]; cv2.imwrite(fn,cv2.resize(im,(900,900),interpolation=cv2.INTER_AREA))
    return cv2.imread(fn)
PC=np.array([-60.,330.]); PR=1380.
def pie(f,cam,T):
    s=outback(T,508.42,.5,1.2)*(1-ease(T,511.35,511.65)); 
    if s<.03: return
    r=PR*s; h=270*s; up=430*(spring(T,509.3,1.5,5.) if T>509.3 else 0); a0=np.radians(-62+10*(T-508.4)); span=2*np.pi/3; arc=lambda a,b,R_,c:np.stack([c[0]+R_*np.cos(np.linspace(a,b,60)),c[1]+R_*np.sin(np.linspace(a,b,60))],1); al=np.linspace(0,2*np.pi,90)
    d=f.copy(); poly3(d,cam,np.stack([PC[0]+260+r*1.04*np.cos(al),PC[1]+190+r*1.04*np.sin(al)],1),0,(16,14,12)); cv2.addWeighted(cv2.blur(d,(31,31)) if 0 else d,.38,f,.62,0,f)
    def wedge(a,b,c,z0,z1,side,top=None):
        P=arc(a,b,r,c); full=np.vstack([[c],P]); n=len(full); 
        for i in sorted(range(n),key=lambda i:(full[i][1]+full[(i+1)%n][1])):
            p,q=full[i],full[(i+1)%n]; m=q-p; nn=np.array([m[1],-m[0]]); 
            u,v,_=cam.project(np.array([p[0],q[0],q[0],p[0]]),np.array([p[1],q[1],q[1],p[1]]),np.array([z0,z0,z1,z1])); g=np.stack([u,v],1); 
            sh=.62+.38*abs(np.clip((-.6*nn[0]+.2*nn[1])/(np.hypot(*nn)+1e-6),-1,1)); cv2.fillPoly(f,[np.int32(np.round(g*8))],tuple(int(k*sh) for k in side),cv2.LINE_AA,3)
        return full
    # the planet part
    wedge(a0+span,a0+2*np.pi,PC,0,h,(150,92,40)); pl=planet(); X0,Y0=PC-r; k=2*r/900; HH=cam.P@np.array([[k,0,X0],[0,k,Y0],[0,0,h],[0,0,1.]]); m=np.zeros((H,W),np.uint8); P=np.vstack([[PC],arc(a0+span,a0+2*np.pi,r,PC)]); x,y,_=cam.project(P[:,0],P[:,1],h); q=np.int32(np.round(np.stack([x,y],1)*8)); cv2.fillPoly(m,[q],255,cv2.LINE_AA,3); w=cv2.warpPerspective(pl,HH,(W,H),flags=cv2.INTER_LINEAR); m3=cv2.merge([m]*3); f[:]=cv2.add(cv2.multiply(f,255-m3,scale=1/255.),cv2.multiply(w,m3,scale=1/255.)); cv2.polylines(f,[q],True,(255,255,255),6,cv2.LINE_AA,3)
    for i in range(1,7): b=a0+span+i*(2*np.pi-span)/7*(1+.06*np.sin(i*3)); u,v,_=cam.project(np.array([PC[0],PC[0]+r*np.cos(b)]),np.array([PC[1],PC[1]+r*np.sin(b)]),h); cv2.line(f,(int(u[0]*8),int(v[0]*8)),(int(u[1]*8),int(v[1]*8)),(255,255,255),3,cv2.LINE_AA,3)
    # the golden third
    mid=a0+span/2; g=ease(T,509.1,509.35); c=PC+np.array([np.cos(mid),np.sin(mid)])*190*g*s; F_=wedge(a0,a0+span,c,up,up+h,(8,120,205)); poly3(f,cam,F_,up+h,(40,196,255),(255,255,255),7); G_=np.vstack([[c],arc(a0,a0+span,r*.86,c)]); poly3(f,cam,(G_-c)*.88+c+np.array([np.cos(mid),np.sin(mid)])*r*.05,up+h,(70,214,255),(16,150,225),5)
    lx,ly,_=pt(cam,c+np.array([np.cos(mid),np.sin(mid)])*r*.58,up+h); return lx,ly
def scene_h(T,cam):
    f=base(cam,T,3,.26); f=rig.mblur(f,M2.at,T); air.clouds(f,cam,T,.26,3,part='cloud',a=.45,edge=.7); imp=0.; k=1-ease(T,508.2,508.5)
    if k>0:
        for i,(n,v,c) in list(enumerate(BARS))[::-1]:
            t0=504.75+.13*i; hh=v*1.45*outback(T,t0,.4)*k; X=-330+i*500; box(f,cam,X,900,330,hh,c); x,y,_=pt(cam,(X,1065),0); spr(f,I('fl_'+n),x,y+52,130,2*np.sin(T*2+i),outback(T,t0+.1,.3)*k)
        g=ease(T,505.55,507.35); hh=(260*outback(T,504.65,.4)+1123*g)*k; bx,by,_=pt(cam,(-1000,900),hh); g>0 and air.rays(f,bx,by,T,air.GOLD,.55*g*k,13,900,80); box(f,cam,-1000,900,390,hh,(24,176,250)); x,y,kk=pt(cam,(-1000,900),hh); FC('usa').draw(f,x,y-120,210,T,[(-9,'marching'),(506.6,'proud')],look=(.8,.7),scale=outback(T,504.85,.34)*k); imp=.35*np.sin(np.pi*g)*(g<1)
        if k>.9: pp.pop(f,tx('*#1* BY FAR'),1450,190,160,T,507.2,508.15,'drop',rot=2+1.2*np.sin(T*2))
    r=pie(f,cam,T) if T>508.4 else None
    if r:
        lx,ly=r; imp=max(imp,hit(T,509.35)*.7 if T>=509.35 else 0); pp.pop(f,tx('1/3','word',190),lx,ly-20,250,T,509.4,511.3,'spin',rot=4*np.sin(T*2)); air.sparks(f,lx,ly,509.4,T,1.7,seed=4)
        for i in range(16):
            z=(T-509.45-i*.05)/1.15
            if 0<z<1: a=i*2.4; spr(f,pp.img('coin'),lx+np.cos(a)*560*z,ly-60+np.sin(a)*190*z-560*z*(1-z)*1.6,92,rot=a*50+400*z,a=min(1,(1-z)*5))
    pp.pop(f,tx('OF THE WHOLE *PLANET*'),960,930,135,T,510.4,511.35,'slide',rot=1.2*np.sin(T*2)); return end(f,T,imp)
# ================================================================ I  the attacker meets the neighbour
ATK=[(1900,-3300),(1250,-2650),(620,-1950),(120,-1330)]
def scene_i(T,cam):
    f=np.array(colour.ground(cam,'today')); air.clouds(f,cam,T,.26,3,part='shadow',shadow=.3); hu=20+420*(spring(T,514.7,1.3,5.) if T>514.7 else 0); slab(f,cam,'canada',60,RED,RED_S); slab(f,cam,'usa_lower48',hu,USA,USA_S); f=rig.mblur(f,M2.at,T); air.clouds(f,cam,T,.26,3,part='cloud',a=.5,edge=.7); dk=ease(T,512.4,513.)*(1-ease(T,514.8,515.2))
    if dk>0: night(f,.45*dk)
    br=clamp((T-515.12)/.5); g=max(.02,ease(T,512.45,513.6)*(.93+.03*np.sin(T*9)))
    if T>512.4 and br<1: air.arrow(f,cam,ATK,g,0,1.,width=330,color=(74,52,60),t=T,lift=130,thick=50,broken=br)
    if br>0: tp=air.arrow_points(cam,ATK,.95,0,width=330,lift=130,thick=50); air.crumble(f,tp,515.12,T,(74,52,60),26,stagger=.4,floor=300)
    x,y,_=pt(cam,(-560,-900),60); s=ease(T,514.5,515.0)
    FC('canada').draw(f,x-240*s,y+130*s,250,T,[(-9,'curious'),(512.95,'shocked'),(515.1,'proud')],look=(.7,-.9),scale=outback(T,512.0,.34))
    ex,ey,_=pt(cam,ATK[-1]); 512.8<T<515 and pp.pop(f,MS('Anxious face with sweat'),0,0,1,T,0) if 0 else None
    pp.pop(f,qp(),*(lambda q:(q[0]+120,q[1]-60))(pt(cam,(850,-2250),150)),190,T,513.0,514.9,'spin',rot=8*np.sin(T*3))
    if T>514.45:
        q=outback(T,514.5,.42,1.5); ux,uy=mix(1100,1010,q),mix(1500,640,q); FC('usa').draw(f,ux+80,uy,390,T,[(-9,'marching'),(515.4,'proud')],look=(.3,-1.),talk=514.9<T<515.6); spr(f,I('shieldus'),ux+330,uy-70-30*hit(T,515.12,5),370,rot=8+8*hit(T,515.12,6)*np.sin(T*40))
        if T>515.1: z=(T-515.12)/.6; 0<z<1 and air.ring(f,ex,ey,60+420*z,(170,230,255),16,1-z,.7); air.sparks(f,ex,ey,515.12,T,2.,seed=8)
    return end(f,T,max(hit(T,515.12)*1. if T>=515.12 else 0,.0),.55)
# ================================================================ J  the bill
def scene_j(T):
    c=DN.at(T); f=stage('diner',c); z=c.z; sr=c.r; S_=lambda im,x,y,h,r=0,k=1.,**kw:spr(f,im,*c.p(x,y),h*z,r+sr,k,**kw); imp=0.
    idea=T>521.35; q=ease(T,522.42,523.28)
    hU=FC('usa').draw(f,*c.p(2130,735),330*z,T,[(-9,'confident'),(523.25,'shocked')],look=(-.9,.5) if T>522.4 else (.1,.7),talk=519<T<520.4)
    FC('canada').draw(f,*c.p(760,740),320*z,T,[(-9,'curious'),(517.45,'shocked'),(519.2,'curious'),(521.35,'proud'),(522.4,'point'),(523.3,'proud')],look=(.9,.5) if T<518.9 else (1.,-.05) if T<521.3 else (.0,-.9) if T<521.9 else (1.,.4),talk=521.9<T<522.4)
    # table top hides the lower part of both characters
    y0=A.TY; P=np.float32([[-900,y0],[3800,y0],[3800,1700],[-900,1700]])@c.R.T+c.o; m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(np.round(P*8))],255,cv2.LINE_AA,3); g=stage('diner',c); f[:]=cv2.copyTo(g,m,f)
    S_(MS('Hamburger',8),2290,1130,230,0,1.); S_(MS('Cup with straw',8),1890,1080,270,2*np.sin(T)); S_(MS('Teacup without handle',8),520,1130,200); 
    a=6*np.sin(T*1.6); S_(I('lamp'),1450,170,340,a,anchor=(.5,.05)); x,y=c.p(1450+0,400); pp.glow(f,x,y+40,520*z,(70,170,255),.33)
    # the endless receipt
    u=ease(T,517.0,518.35)*(1-ease(T,520.75,521.15))
    if T>516.6 and u>0:
        im=I('receipt'); n=int(im.shape[0]*max(.04,u)); X,Y=1215,(300+1.5*np.sin(T*3)); hh=1000*n/im.shape[0]; S_(im[:n],X,Y,hh,0,1.,anchor=(.5,0)); w=im.shape[1]*1000/im.shape[0]
        a_,b_=c.p(X-w*.52,Y+hh),c.p(X+w*.52,Y+hh); th=int(mix(54,24,u)*z)
        for w_,cc in((th+12,(255,255,255)),(th,(196,214,226)),(max(2,th//3),(240,250,255))): cv2.line(f,(int(a_[0]*8),int(a_[1]*8)),(int(b_[0]*8),int(b_[1]*8)),cc,w_,cv2.LINE_AA,3)
        a_=c.p(X,Y); S_(MS('Pushpin',7),X,Y,90)
        if 518.2<T<519.2: p=c.p(X,1230); air.ring(f,*p,(150+260*((T-518.25)%.45)),(90,110,255),9,.8*(1-((T-518.25)%.45)/.45),.5)
    if idea and T<522.4: S_(MS('Light bulb',9),760,415,250,5*np.sin(T*5),outback(T,521.38,.3)*(1-ease(T,522.2,522.4))); p=c.p(760,400); pp.glow(f,*p,420*z,(80,220,255),.7*ease(T,521.4,521.6)*(1-ease(T,522.2,522.4))); air.sparks(f,*p,521.42,T,1.4,seed=2)
    if T>521.2:
        X=mix(1010,2060,q); k=outback(T,521.55,.32); r=-7*np.sin(np.pi*q); v=np.sin(np.pi*q)
        if v>.2:
            for i in range(5): p=c.p(X-230-i*46,1160+i*34); p2=c.p(X-230-i*46-260*v,1160+i*34); cv2.line(f,(int(p[0]),int(p[1])),(int(p2[0]),int(p2[1])),(235,245,255),max(2,int(7*z)),cv2.LINE_AA)
        S_(I('tray'),X,1240,300,r,k); 
    if T>523.3:
        imp=hit(T,523.32)*.6
        for i in range(7):
            e=(T-523.45-i*.07)
            if e>0: S_(MS('Money with wings',7),2130+(i-3)*165*min(1,e*2.2),560-330*e+40*np.sin(i*2),150,12*np.sin(T*7+i),min(1,e*6)*(1 if e<1.2 else 0))
    f=end(f,T,imp,.5)
    if T<518.6: pp.pop(f,tx('*PRICE* OF POWER'),1330,130,130,T,516.95,517.5,'swing') if 0 else None
    if 523.4<T: pp.pop(f,tx('*THANKS*, NEIGHBOR'),960,945,130,T,523.55,None,'slide',rot=-1.5+np.sin(T*2))
    return f
# ================================================================ K  a different kind of power
def scene_k(T,cam):
    f=np.array(colour.ground(cam,'today')); colour.tint(f,cam,'usa',USA,.4,.7,.7); air.clouds(f,cam,T,.28,3,part='shadow',shadow=.3); hc=40+260*(spring(T,525.0,1.2,5.) if T>525. else 0)*(1-ease(T,526.6,527.)); x,y,_=pt(cam,(-420,-900),hc); k=ease(T,525.8,526.3)*(1-ease(T,526.6,526.95)); air.rays(f,x,y,T,(255,220,130),.75*k,15,1300,80); slab(f,cam,'canada',hc,RED,RED_S); f=rig.mblur(f,M3.at,T); air.clouds(f,cam,T,.28,3,part='cloud',a=.35,edge=.7); out=1-ease(T,526.65,526.9)
    L=[(MS(n,8),i) for i,n in enumerate(('Dove','Handshake','Light bulb','Glowing star'))]; J=[]
    for im,i in L: a=T*1.5+i*np.pi/2; J.append((np.sin(a),x+470*np.cos(a),y+20+150*np.sin(a),im,i))
    fc=False
    for s,px,py,im,i in sorted(J,key=lambda q:q[0])+[(9,)*5]:
        if s>0 and not fc: FC('canada').draw(f,x,y,300,T,[(-9,'curious'),(525.9,'proud')],look=(np.cos(T*1.5)*.8,-.2),scale=outback(T,524.55,.34)*max(.01,out)); fc=True
        if s<9: spr(f,im,px,py,170+36*s,8*np.sin(T*3+i),outback(T,524.95+i*.16,.32)*out)
    pp.pop(f,tx('A DIFFERENT *POWER*'),960,925,150,T,526.0,526.7,'swing',rot=-1.5+1.2*np.sin(T*2)); return end(f,T,0)
# ================================================================ L  over the ocean to Egypt
def scene_l(T):
    if not globe: return scene_m(max(T,528.),SZ.at(max(T,528.)))
    c=GT.at(T); f=np.array(globe.draw(c)); globe.tint(f,c,'CAN',RED,.62); globe.tint(f,c,'USA',USA,.5); globe.tint(f,c,'EGY',(70,160,90),.45); globe.path(f,c,[(-72,46),(-40,52),(-8,48),(12,40),(32.4,31)],ease(T,526.95,528.1),(255,255,255),6,160,T); colour.grade(f,'today'); air.vignette(f,.5); return f
def reel56(f,T):
    if 526.9<T<532.3: k=ease(T,531.7,532.1); return pp.year_reel(f,1956,T,527.95,1560,865+400*k,215,roll=.8)
    return 0.
# ================================================================ M N  Suez
@lru_cache(4)
def szr(k): return A.suez()[k]
CAN=np.array([A.S(a,b) for a,b in((32.31,31.27),(32.33,30.85),(32.31,30.58),(32.39,30.36),(32.55,30.2),(32.56,29.93))])
AR=[('uk','BRITAIN',[(-1130,-690),(-760,-480),(-430,-270),(-150,-110)],528.45,(170,80,40),125),('france','FRANCE',[(-330,-930),(-230,-620),(-130,-340),(-35,-125)],529.1,(190,110,60),125),('israel','ISRAEL',[(420,-250),(330,-60),(200,20),(45,25)],529.66,(214,150,80),110)]
LINE=path_at([(-900,35),(-420,15),(-160,60),(60,120),(210,235)]); NS=9
def tintm(f,cam,k,col,a,rim=.5):
    m=warp(cam,'suez',szr(k),('sz',k)); m3=cv2.merge([cv2.convertScaleAbs(m,alpha=a)]*3); g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY); s=cv2.merge([cv2.convertScaleAbs(g,alpha=v/150.) for v in col]); f[:]=cv2.add(cv2.multiply(f,255-m3,scale=1/255.),cv2.multiply(s,m3,scale=1/255.)); e=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8)),np.ones((3,3),np.uint8)); w=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(e,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),3),(W,H)),alpha=1.4*rim); cv2.add(f,cv2.merge([cv2.max(w,cv2.convertScaleAbs(e,alpha=.85*rim))]*3),dst=f)
def un(f,x,y,h,T,i,walk,flip=False,a=1.):
    k=int((T*1.35*8+i*3)%8) if walk else 0; im=I(f'un_{k}'); blob(f,x,y,h*.28,h*.07,.4*a); sprite(f,im,x,y,h*im.shape[0]/365.,a=a,anchor=(.5,(470*.9+32)/im.shape[0]),flip=flip,rot=1.6*np.sin(T*5+i) if walk else .8*np.sin(T*1.7+i))
def scene_m(T,cam):
    f=np.array(warp(cam,'suez',szr('bgr'),'sz_bgr',border=1)); bad=ease(T,532.5,533.3)*(1-ease(T,535.6,536.1)); calm=ease(T,546.8,547.5); imp=0.
    tintm(f,cam,'egypt',(70,190,110),mix(.30,.52,.5+.5*np.sin(T*6) if 530.5<T<532 else .3)+.15*calm); T>529.5 and tintm(f,cam,'israel',(230,170,90),.42*ease(T,529.55,529.9)); air.clouds(f,cam,T,.2,7,part='shadow',shadow=.25)
    g=ease(T,531.05,531.6)
    if g>0:
        x,y,_=cam.project(CAN[:,0],CAN[:,1],0); air.glow_path(f,np.stack([x,y],1),(255,225,110),6,.7*(1-.6*ease(T,535.5,536.)),False,g,None)
    f=rig.mblur(f,SZ.at,T); air.clouds(f,cam,T,.2,7,part='cloud',a=.7,edge=.65)
    if bad>0: night(f,.72*bad); r=cv2.merge([np.zeros((H,W),np.uint8)]*2+[np.full((H,W),int(34*bad*(1+.4*np.sin(T*7))),np.uint8)]); cv2.add(f,r,dst=f)
    # the three attackers
    stop=ease(T,544.9,545.7); mans=ease(T,535.8,536.2)*(1-ease(T,541.0,541.5))
    for i,(k,n,P,t0,col,w) in enumerate(AR):
        g=ease(T,t0,t0+1.15); g*=(1+.035*np.sin(T*8+i*2)*(530.3<T<545)); g=g*(1-.36*stop)*(1-calm); ds=mans*.55
        if g>.14: air.arrow(f,cam,P,min(1,g),0,1-ds,width=w,color=col,t=T,lift=40,thick=16)
        if T>t0:
            q=air_pt(cam,P,.05); x=clamp(q[0],170,W-170); y=clamp(q[1]-10,130,H-190); s=outback(T,t0,.32)*(1-ease(T,547.0+i*.06,547.3+i*.06)); al=1-ds*1.8; al>0 and spr(f,I('fl_'+k),x,y,165,3*np.sin(T*2.2+i),s,al)
            T<533 and pp.pop(f,lab(n,70,2),x,y+112,78,T,t0+.12,532.4,'swing')
    # Egypt under attack
    if 530.4<T<533: x,y,_=pt(cam,(-190,190)); pp.pop(f,I('fl_egypt'),x-40,y+30,190,T,530.6,532.5,'drop',rot=3*np.sin(T*3)); pp.pop(f,lab('EGYPT',70,1),x-40,y+150,86,T,530.68,532.5,'swing'); imp=max(imp,hit(T,530.75)*.5); a,b,_=pt(cam,(0,-60)); air.sparks(f,a,b,530.5,T,1.3,seed=2); air.sparks(f,a+40,b+30,530.95,T,1.1,seed=3)
    if 531<T<533: x,y,_=pt(cam,CAN[4]); pin(f,lab('SUEZ CANAL',70,0),x,y,100,T,531.25,532.45,-1+70,rot=1.5*np.sin(T*2)) if 0 else pp.pop(f,lab('SUEZ CANAL',80,0),x+330,y+20,105,T,531.25,532.45,'slide',rot=1.5*np.sin(T*2))
    if bad>0: imp=max(imp,edge(f,T,bad))
    if T>540.9: imp=max(imp,un_scene(f,cam,T,calm))
    if mans>0: spot(f,1010,520,900,.55*mans)
    f=end(f,T,imp,.5+.1*bad)
    if 535.8<T<541.7: man(f,T)
    if 541.9<T<543.9: pp.pop(f,tx('*UN* SOLDIERS'),480,900,150,T,542.0,543.6,'swing',rot=-2+1.3*np.sin(T*2))
    if 543.6<T<545.3: x,y=1270,195; k=1-ease(T,544.95,545.15); pp.pop(f,MS('Crossed swords',9),x,y,270,T,543.75,544.95,'spin',rot=5*np.sin(T*3)); pp.draw_stamp(f,pp.img('red_x'),x,y,300*max(.02,k),T,544.33)
    if 545.2<T<547: pp.pop(f,tx('IN THE *MIDDLE*'),960,930,140,T,545.65,546.7,'drop',rot=1.3*np.sin(T*2))
    if T>547.5: nobel(f,T)
    return f
def air_pt(cam,P,u): fn,L=path_at(P); return pt(cam,fn(L*u))
def edge(f,T,k):
    """the world rolls to the lip of a cliff, over something much bigger"""
    s=outback(T,532.65,.45,1.1)*(1-ease(T,535.55,535.85)); ox=-900*(1-s); r=ease(T,532.95,533.75); w=(np.sin((T-533.75)*5.2)*17 if T>533.75 else 0); gx=mix(120,590,r)+ox+w*.9; gy=520+abs(w)*.5
    b=ease(T,534.3,534.75)*(1-ease(T,535.55,535.8)); x,y=1430,1040-330*b
    if b>0:
        pp.glow(f,x,y,820,(30,70,255),.8*b*(.8+.2*np.sin(T*11))); im=MS('Bomb',10); spr(f,im,x+4*np.sin(T*50)*b,y,520*b,rot=3*np.sin(T*4)); air.sparks(f,x+165*b,y-212*b,T-(T*3%1)*.4,T,.9,seed=int(T*3)); pp.glow(f,x+165*b,y-212*b,130,(90,210,255),.9*b)
    air.embers(f,T,.8*k,90,(500,0,W,H)); spr(f,I('cliff'),300+ox,960,760,0,1.); spr(f,MS('Globe showing europe-africa',10),gx,gy,330,rot=360*r-360+w*1.6)
    if T>533.7:
        for i in range(7):
            z=((T-533.7)*.8+i*.143)%1; spr(f,pp.img('stone'),655+ox+i*13,690+520*z*z,34+10*(i%3),rot=z*500+i*40)
    return .25*k*abs(np.sin(T*9))
def man(f,T):
    """hat and bow tie: a man without a face"""
    o=ease(T,541.25,541.6); k=outback(T,535.95,.42,1.2); x,y=1200,760+1000*(1-k)+1000*o*o; b=5*np.sin(T*2.1); x=float(x+6*np.sin(T*1.3)); b=float(b)
    air.rays(f,x,y-170,T,air.WARM,.5*ease(T,538.4,538.9)*(1-o),13,1100,90); spr(f,I('suit'),x,y+b,820,1.2*np.sin(T*1.6))
    if T>536.9: q=clamp((T-536.95)/.16); e=hit(T,537.11,7)*np.sin((T-537.11)*34)*(T>537.11); spr(f,I('bow'),x+(1-q)*900,y-6+b,200,12*e,sq=1+.12*e)
    if T>538.0: q=clamp((T-538.32)/.2); e=hit(T,538.52,7)*np.cos((T-538.52)*26)*(T>538.52); T>538.32 and spr(f,I('hat'),x-6,y-192+b-(1-q*q)*800,390,-5+3*np.sin(T*1.9)-(1-q)*30,sq=1-.13*e)
    if T>537.3: FC('canada').draw(f,430-900*o,470,260,T,[(-9,'proud'),(538.5,'point'),(540.2,'shocked')],look=(.9,.1),scale=outback(T,537.55,.34))
    if T>538.4: pp.pop(f,tx('LESTER *PEARSON*'),430,760,125,T,538.55,541.1,'swing',rot=-2+1.2*np.sin(T*2)); air.dust(f,x,y-80,538.52,T,.5,seed=2)
    if T>540.1: p=(x,y-480+b); pp.glow(f,*p,330,(80,220,255),.85*ease(T,540.3,540.5)*(1-o)); pp.pop(f,MS('Light bulb',9),p[0],p[1],250,T,540.28,541.2,'pop',rot=6*np.sin(T*4)); air.sparks(f,*p,540.4,T,1.3,seed=6)
def un_scene(f,cam,T,calm):
    fn,Ln=LINE; on=ease(T,545.3,545.8)
    if on*(1-calm)>.02: q=fn(np.linspace(260,Ln-20,40)); x,y,_=cam.project(q[:,0],q[:,1],0); air.glow_path(f,np.stack([x,y],1),(255,190,70),13,on*(1-calm),False,1.,T)
    L=[]; out=ease(T,547.35,547.7)
    for i in range(NS):
        S1=Ln-30-i*76; s=min(S1,(T-541.55)*430-i*76); 
        if s<0: continue
        x,y,_=pt(cam,fn(s)); L.append((y,x,i,s<S1-1))
    for y,x,i,w in sorted(L): hop=(abs(np.sin((T-545.62)*9))*22*hit(T,545.62,3) if T>545.62 else 0); un(f,x,y-hop+1300*out*out,205,T,i,w)
    if T>544.9:
        for i,(k,n,P,t0,c,w) in enumerate(AR): x,y=air_pt(cam,P,.72)[:2]; air.sparks(f,x,y,545.45+.1*i,T,1.1,(255,220,150),seed=20+i)
    if 546.8<T<548.6: u=(T-546.85)/1.6; spr(f,MS('Dove',9),-150+2250*u,430-150*np.sin(u*3),240*(1+.06*np.sin(T*16)),rot=6*np.sin(T*7),flip=True)
    return hit(T,545.5)*.6 if T>=545.5 else 0
def nobel(f,T):
    imp=pp.year_reel(f,1957,T,548.35,350,190,215,roll=.65); x,y=1130,500; k=ease(T,549.0,549.5)
    air.rays(f,x,y+60,T,air.GOLD,.85*k,15,1300,120); T>548.55 and FC('canada').draw(f,440,650,290,T,[(-9,'curious'),(549.3,'proud')],look=(.9,-.2),scale=outback(T,548.6,.34))
    if T>549.0: e=(T-549.05); spr(f,I('medal'),x,-60-(1-clamp(e/.22)**2)*900,900,14*np.exp(-e*1.6)*np.cos(e*6.5)+2*np.sin(T*1.5),anchor=(.5,.02)); air.sparks(f,x,y+90,549.27,T,2.,seed=3)
    pp.pop(f,tx('NOBEL *PEACE* PRIZE'),1000,945,135,T,549.68,None,'slide',rot=-1+1.*np.sin(T*2))
# ================================================================ O  win a war / stop one
def scene_o(T,cam):
    f=np.array(colour.ground(cam,'today')); air.clouds(f,cam,T,.26,3,part='shadow',shadow=.3); hu=60+420*(spring(T,551.35,1.2,5.) if T>551.35 else 0); hc=60+260*(spring(T,554.35,1.2,5.) if T>554.35 else 0); x,y,_=pt(cam,(-60,900),hu); x2,y2,_=pt(cam,(-420,-900),hc)
    air.rays(f,x,y,T,air.GOLD,.55*ease(T,552.6,553.),13,1100,80); air.rays(f,x2,y2,T,(255,215,120),.6*ease(T,555.3,555.7),13,1100,80); slab(f,cam,'canada',hc,RED,RED_S); slab(f,cam,'usa_lower48',hu,USA,USA_S); f=rig.mblur(f,M4.at,T); air.clouds(f,cam,T,.26,3,part='cloud',a=.5,edge=.7); z=clamp(2700/cam.w,.55,1.1)
    if -200<y<H+300:
        FC('usa').draw(f,x-40,y,300*z,T,[(-9,'confident'),(552.6,'proud')],look=(.3,-.2) if T<554 else (0,-.8),scale=outback(T,550.95,.34)); spr(f,MS('Crossed swords',9),x-430*z,y-30*z,230*z,6*np.sin(T*3),outback(T,551.9,.32)); spr(f,MS('Trophy',9),x+400*z,y-40*z,260*z,5*np.sin(T*2.6),outback(T,552.2,.32)); spr(f,tx('WIN *A WAR*'),x,y+290*z,mix(165,200,1-z)*max(z,.75),1.5*np.sin(T*2),outback(T,552.75,.3))
    if T>553.4 and -300<y2<H+300:
        q=clamp((T-554.62)/.16); e=hit(T,554.78,7)*np.cos((T-554.78)*28)*(T>554.78); FC('canada').draw(f,x2,y2,300*z,T,[(-9,'curious'),(554.75,'proud')],look=(0,-.9) if T<554.8 else (.2,.2),scale=outback(T,553.95,.34)); T>554.62 and spr(f,I('helmet'),x2,y2-190*z-(1-q*q)*700,230*z,-3+2*np.sin(T*2.4),sq=1-.14*e); spr(f,MS('Dove',9),x2+430*z,y2-60*z+20*np.sin(T*3),240*z,6*np.sin(T*4),outback(T,555.15,.32)); spr(f,tx('*STOP* ONE'),x2,y2+280*z,mix(165,200,1-z)*max(z,.75),-1.5+1.3*np.sin(T*2),outback(T,555.8,.28))
    return end(f,T,max(hit(T,551.5)*.4 if T>551.5 else 0,hit(T,554.78)*.4 if T>554.78 else 0))
# ================================================================ the cut
def _scene(T):
    if T<467.62: return scene_a(T,M1.at(T))
    if T<476.8: return scene_b(T,M1.at(T))
    if T<479.52: return scene_c(T,M1.at(T))
    if T<483.25: return scene_d(T,M1.at(T))
    if T<490.35: return scene_e(T,M1.at(T))
    if T<497.12: return scene_f(T,M1.at(T))
    if T<504.68: return scene_g(T)
    if T<511.65: return scene_h(T,M2.at(T))
    if T<516.12: return scene_i(T,M2.at(T))
    if T<524.3: return scene_j(T)
    if T<527.05:
        f=scene_k(T,M3.at(T)); k=ease(T,526.8,527.05)
        if k>0: f=cv2.addWeighted(f,1-k,scene_l(T),k,0)
        reel56(f,T); return f
    if T<528.25: f=scene_l(T); return shake(f,reel56(f,T)*.8,T)
    if T<550.6:
        f=scene_m(T,SZ.at(T)); k=1-ease(T,528.25,528.5)
        if k>0: f=cv2.addWeighted(f,1-k,scene_l(T),k,0)
        return shake(f,reel56(f,T)*.6,T)
    return scene_o(T,M4.at(T))
CUTS=[(467.62,.12,scene_a,M1),(476.8,.14,scene_b,M1),(479.52,.14,scene_c,M1),(483.25,.12,scene_d,M1),(490.35,.2,scene_e,M1),(511.65,.3,scene_h,M2)]
def render(T):
    f=_scene(T)
    for c,d,fn,tr in CUTS: # same camera on both sides: the map stays, the paint dissolves
        if c<=T<c+d: f=cv2.addWeighted(fn(T,tr.at(T)),1-(T-c)/d,f,(T-c)/d,0)
    for b,k in TRANS:
        if abs(T-b)<TH: f=rig.whip(f,(T-b)/TH+(1e-6 if T>=b else -1e-6),k)
    return f
# ================================================================ sound
WHOOSH=[(463.1,1.4,.45,-.3,.2),(464.2,1.2,.6,0,0),(466.4,1.0,.6,-.2,.2),(467.6,1.1,1.,-.8,.7),(470.4,1.5,.4,.2,-.2),(472.8,1.5,.85,0,0),(475.6,1.4,.4,.3,-.3),(476.9,1.2,.8,.8,-.6),(478.2,1.6,.5,.6,-.6),(479.45,1.0,.95,.7,-.7),(481.9,1.5,.5,-.5,.4),(483.15,1.1,.9,.4,-.5),(485.05,1.0,1.,-.7,.8),(487.6,1.2,.4,-.2,.3),(490.45,1.2,.8,.6,-.5),(492.9,1.4,.4,-.2,.2),(494.5,1.4,.5,.4,-.4),(495.5,1.0,.75,0,0),(497.12,.9,.9,0,0),
 (498.0,1.0,.75,.4,-.8),(499.45,1.3,.85,-.8,.8),(500.35,1.0,.7,.5,0),(501.8,1.1,.75,0,0),(503.95,1.1,.8,0,0),(504.7,.9,.9,0,0),(506.4,1.7,.7,-.3,0),(508.25,1.0,.7,-.2,.2),(510.1,1.6,.45,-.4,.4),(511.9,1.2,.75,0,.3),(514.1,1.1,.65,0,0),(516.12,.9,.95,.8,-.8),(516.6,1.1,.5,.3,-.4),(518.1,1.2,.5,0,0),(519.0,1.0,.9,-.7,.8),(520.6,1.0,.9,.8,-.7),(521.5,1.0,.4,0,-.2),(522.9,1.2,.85,-.7,.7),(524.3,1.0,.8,0,0),(526.7,1.3,.75,0,0),(527.5,1.7,.85,-.8,.7),(528.4,1.2,.7,.2,0),
 (530.5,1.4,.6,-.3,.1),(532.8,1.2,.7,0,0),(535.9,1.2,.7,-.3,.3),(538.0,1.4,.35,-.2,.2),(540.6,1.4,.45,.2,-.2),(542.3,1.5,.5,-.5,.2),(544.4,1.5,.35,0,0),(547.2,1.3,.7,0,0),(548.6,1.4,.4,-.2,.2),(550.6,1.0,.85,0,0),(551.3,1.3,.45,0,0),(553.7,1.2,.9,0,-.2),(555.75,1.2,.8,0,0)]
SFX=[('digital-power-up',462.0,-26,0,None),('pop-medium-in',462.3,-22,-.1,None),('riser-1s-soft',465.6,-24,0,None),('impact-deep-firm',466.62,-18,0,None),('mechanical-ratchet-light',467.75,-24,-.6,None),('mechanical-lock-heavy',468.4,-20,-.6,None),('waves',468.3,-27,.2,4.),('pop-small-in',468.6,-24,-.2,None),('pop-small-in',468.95,-24,.1,None),('pop-small-in',469.35,-24,.3,None),('pop-medium-in',470.27,-22,.4,None),
 ('mechanical-lock-heavy',472.15,-20,-.6,None),('data-countup-medium',471.98,-23,.2,1.8),('data-number-land',473.75,-19,0,None),('impact-deep-soft',476.05,-20,0,None),('bass-rumble-medium',476.9,-25,0,None),('pop-medium-in',477.75,-22,0,None),('data-countup-short',479.72,-23,0,None),('data-number-land',480.47,-21,0,None),*[('pop-small-bubble',479.97+.085*i,-27,-.7+.14*i,None) for i in range(0,11,2)],('impact-light-firm',481.14,-21,0,None),('tone-ding-mid',482.1,-20,0,None),
 ('impact-heavy-soft',484.12,-19,0,None),('shimmer-short-bright',484.2,-22,0,None),('digital-static',484.35,-29,0,.5),('pop-large-in',485.25,-21,0,None),('writing-chalk-draw',486.15,-21,.2,.8),('foley-paper-slide',487.75,-19,.3,None),('foley-paper-touch',489.3,-17,.3,None),('foley-paper-slide',489.4,-20,.3,None),('impact-light-soft',490.06,-21,.6,None),
 ('bass-rumble-short',490.6,-25,-.4,None),('pop-medium-in',491.47,-23,0,None),('mechanical-ratchet-light',492.7,-24,-.6,None),('mechanical-lock-heavy',493.4,-20,-.6,None),('bass-rumble-short',494.2,-25,.2,None),('pop-small-in',496.05,-23,-.4,None),('pop-small-in',496.22,-23,.4,None),('pop-small-in',496.39,-23,.5,None),
 ('props-splash',498.0,-20,-.7,None),('props-splash',499.3,-20,.7,None),('waves',498.0,-28,0,3.),('impact-heavy-firm',500.32,-19,0,None),('shimmer-short-soft',500.4,-24,0,None),('mechanical-latch-heavy',502.0,-23,0,None),('mechanical-latch-heavy',502.8,-23,0,None),('impact-deep-hard',503.62,-17,0,None),('foley-glass-touch',503.75,-22,.1,None),
 ('data-bar-grow',505.6,-21,-.4,None),('pop-medium-in',507.25,-21,.4,None),('transform-inflate',508.45,-23,0,None),('impact-medium-firm',509.35,-19,0,None),('money-coins-pour',509.5,-22,.2,1.4),('pop-medium-in',510.45,-23,0,None),('bass-sub-drop-short',512.7,-22,.3,None),('move-spring',514.55,-22,0,None),('cinematic-metal-big',515.12,-20,.2,None),
 ('foley-paper-slide',517.05,-18,.1,None),('foley-paper-slide',517.6,-20,.1,None),('money-register',518.3,-20,.1,None),('tone-ding-high',521.4,-20,-.1,None),('foley-wood-slide',522.45,-17,0,None),('foley-wood-touch',523.3,-19,.4,None),('money-notes',523.5,-20,.3,None),('pop-medium-in',523.6,-23,0,None),('pop-small-in',524.95,-24,-.3,None),('shimmer-medium-soft',526.0,-22,0,None),
 ('mechanical-ratchet-light',527.2,-24,-.6,None),('mechanical-lock-heavy',527.95,-20,-.6,None),('pop-medium-in',528.5,-22,-.5,None),('pop-medium-in',529.13,-22,-.1,None),('pop-medium-in',529.7,-22,.5,None),('impact-medium-firm',530.75,-19,0,None),('shimmer-short-bright',531.25,-23,.1,None),('foley-wood-slide',533.0,-22,-.5,None),('riser-1s-soft',533.7,-24,0,None),('impact-deep-soft',534.6,-19,.4,None),('time-clock-fast',533.7,-26,0,1.8),
 ('foley-fabric-slide',535.98,-20,.1,None),('foley-fabric-touch',537.1,-19,.1,None),('impact-light-firm',538.52,-20,.1,None),('pop-medium-in',538.6,-23,-.5,None),('tone-ding-high',540.32,-19,.1,None),('pop-medium-in',542.03,-22,-.6,None),*[('foley-wood-touch',542.2+.37*i,-27,-.4+.1*i,None) for i in range(6)],('impact-medium-hard',544.46,-20,.5,None),('impact-deep-firm',545.6,-19,0,None),('shimmer-medium-soft',546.9,-21,0,None),
 ('mechanical-lock-heavy',548.35,-20,-.6,None),('impact-medium-soft',549.27,-20,.1,None),('shimmer-long-bright',549.3,-21,.1,None),('impact-deep-soft',551.5,-20,0,None),('pop-small-in',551.95,-24,-.4,None),('pop-small-in',552.25,-24,.4,None),('pop-large-in',552.8,-21,0,None),('impact-light-firm',554.78,-20,0,None),('pop-small-in',555.18,-23,.4,None),('tone-ding-mid',555.83,-20,0,None)]
