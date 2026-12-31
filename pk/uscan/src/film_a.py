"""CAMERA + final animation, first half: render(t) for 0 <= t < 25.2 (scenes A-G). Pure function of t."""
import os,glob,numpy as np,cv2
from functools import lru_cache
from scipy.interpolate import PchipInterpolator
from core import *
import colour,clay,sun,air,people as pp
from flagchar import FlagChar
from shapes import poly
USA,RED=colour.USA,colour.CANADA; USA_S,RED_S=(10,150,225),(20,30,190)
_fc={}
def FC(c):
    if c not in _fc: _fc[c]=FlagChar(c)
    return _fc[c]
P=lambda lo,la:tuple(float(v) for v in ll2w(lo,la))
WDC=P(-77.04,38.9)
mix=lambda a,b,k:a+(b-a)*k
# ------------------------------------------------------------------ camera
class Track:
    """keys (t,cx,cy,w,tilt,roll): monotone splines, then a short time average so the speed has no corners"""
    def __init__(s,keys,soft=.10,end=None):
        k=np.array(keys,float); s.t0,s.t1=k[0,0],k[-1,0]; q=k[:,1:].copy(); q[:,2]=np.log(q[:,2]); s.f=PchipInterpolator(k[:,0],q,axis=0,extrapolate=True); s.o=np.linspace(-1,1,9)*soft*1.6; s.g=np.exp(-(s.o/soft)**2); s.g/=s.g.sum()
        s.fix=0.; s.fix=0. if end is None else np.array(end)-s.vec(s.t1)
    def vec(s,t): return (s.f(np.clip(t+s.o,s.t0,s.t1))*s.g[:,None]).sum(0)+s.fix*ease(t,s.t1-.8,s.t1)
    def at(s,t): v=s.vec(t); return Cam(v[0],v[1],float(np.exp(v[2])),v[3],v[4])
S=Track([(-.6,1180,1010,3250,14,-1.8),(0,1190,985,3150,16,-1.4),(.9,1230,940,2850,22,-.4),(2.1,1290,880,2750,24,.4),(3.0,1230,900,1600,42,2.6),(4.0,1480,640,1500,45,-1.2),(4.8,1440,560,1900,38,-.4),(5.9,1520,430,1650,40,2.2),(6.7,1400,470,2000,36,.4),(7.5,1380,330,1550,51,-3.2),(8.15,1480,520,1750,38,-.6),(8.5,1590,850,1250,20,1.2),(8.8,1625,1015,560,8,3.),(9.2,1629,1032,120,0,8.)],.08)
T=Track([(10.2,1500,900,1500,4,-5.),(10.5,1350,720,2300,8,-3.5),(10.95,650,-20,5600,20,-2.),(11.4,180,-560,7600,26,-2.5),(12.15,60,-640,6700,44,3.2),(13.1,60,-1100,8700,24,.2),(13.7,20,-1000,7900,30,-1.2),(14.5,-60,-820,7000,38,-2.2),(15.1,-20,-650,7700,34,-.8),(15.7,-20,-150,9300,24,.8),(16.15,-700,20,8300,28,-.4),(16.75,-2050,250,6100,34,-2.2),(17.72,1950,450,6100,34,2.2),(18.3,1100,100,7600,30,1.),(19.0,500,150,7000,36,-1.6),(19.75,300,300,7600,32,-.6),(20.45,-50,1000,5900,54,1.8),(21.0,-150,950,6000,52,1.),(21.5,-200,100,7500,40,-.6),(22.5,-200,440,5900,45,-1.8),(23.1,0,380,6500,41,-.4),(24.0,260,520,5650,46,2.2),(24.35,275,525,5600,46,2.),(24.85,-90,130,7450,39,.3),(25.2,-100,100,7600,38,0.)],.10,end=(-100.889447849, 100.31717096, 8.93569522, 38.041225303, 0.003809071)) # end = the pose film_b starts from
class Lens:
    """second camera layer, in base-screen px: (t,cx,cy,zoom). Moves the map AND the stickers together, so a push-in on a letter is a real push-in (redrawn sharp)"""
    def __init__(s,keys,soft=.09): s.tr=Track([(k[0],k[1],k[2],k[3],0,0) for k in keys],soft)
    def at(s,t): v=s.tr.vec(t); return float(v[0]),float(v[1]),float(np.exp(v[2]))
LA=Lens([(-.6,960,540,1.),(0,930,520,1.02),(.62,640,440,1.30),(.85,665,450,1.32),(1.55,1080,590,1.34),(1.95,1105,612,1.38),(2.5,960,540,1.),(4.0,960,540,1.),(4.75,800,400,1.24),(5.2,805,402,1.25),(5.85,960,540,1.),(6.2,960,540,1.),(6.75,620,380,1.24),(7.0,680,370,1.25),(7.65,1120,330,1.42),(8.1,1128,332,1.44),(8.45,960,540,1.05),(8.8,960,540,1.),(9.2,960,540,1.)])
LT=Lens([(10.2,960,540,1.),(12.9,960,540,1.),(13.9,950,640,1.09),(14.6,950,645,1.11),(15.1,960,540,1.),(25.2,960,540,1.)])
def lensed(c,l):
    """apply the lens to a Cam (exact: a 2D zoom after the projection)"""
    x,y,z=l; c.P=np.array([[z,0,W/2-z*x],[0,z,H/2-z*y],[0,0,1.]])@c.P; c.f=c.f*z; c.w=c.w/z; return c
def camS(t): return lensed(S.at(t),LA.at(t))
def camT(t): return lensed(T.at(t),LT.at(t))
CUT1,CUT2=8.86,10.48
def cam(t): return camS(t) if t<CUT1 else None if t<CUT2 else camT(t)
def on(l,x,y): return W/2+l[2]*(x-l[0]),H/2+l[2]*(y-l[1])
_dv1=PchipInterpolator([8.6,8.83,8.89,9.12],[0,.31,.69,1.]); _dv2=PchipInterpolator([10.24,10.45,10.51,10.74],[0,.31,.69,1.])
def smoke(f,t):
    """dark smoke across both cuts; the frame is fully covered only for a few frames"""
    if 8.6<t<9.12: air.cloud_dive(f,float(_dv1(t)),True,3)
    elif 10.24<t<10.74: air.cloud_dive(f,float(_dv2(t)),True,8)
def mblur(f,cf,t,cam,thr=12):
    """camera motion blur of everything already painted on the ground plane"""
    a,b=(t-1/60,t) if t+1/60>=(9.2 if cf is camS else 25.2) else (t,t+1/60); xs=np.float32([[(200,140),(1720,140),(960,540),(200,960),(1720,960)]]); Hi=np.linalg.inv(cam.P[:,[0,1,3]]); q=cv2.perspectiveTransform(xs,cf(b).P[:,[0,1,3]]@np.linalg.inv(cf(a).P[:,[0,1,3]]))[0]; v=float(np.median(np.hypot(*(q-xs[0]).T)))
    if v<thr: return f
    k=clamp((v-thr)/16); n=int(clamp(v*k/4,3,15)); acc=np.zeros_like(f,np.float32)
    for u in np.linspace(-.5,.5,n)*k*.95: cv2.accumulate(cv2.warpPerspective(f,cf(t+u/60).P[:,[0,1,3]]@Hi,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),acc)
    return (acc/n).astype(np.uint8)
def shake(f,a,t):
    if a<.02: return f
    dx,dy=9*a*np.sin(t*83),11*a*np.sin(t*97+1); z=1+.018*a
    return cv2.warpAffine(f,np.float32([[z,0,dx+(1-z)*W/2],[0,z,dy+(1-z)*H/2]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
hit=lambda t,t0,k=9:np.exp(-k*(t-t0)) if t>=t0 else 0.
def path_at(pts,n=200):
    p=np.array(pts,float); u=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; f=PchipInterpolator(u,p,axis=0); return f,u[-1]
def blob(f,sx,sy,w,h,a=.33):
    """soft contact shadow under a standing sticker"""
    x0,y0,x1,y1=int(sx-w),int(sy-h),int(sx+w),int(sy+h); X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if X1<=X0 or Y1<=Y0: return
    yy,xx=np.ogrid[Y0:Y1,X0:X1]; m=np.clip(1-((xx-sx)/w)**2-((yy-sy)/h)**2,0,1)[...,None]*a; d=f[Y0:Y1,X0:X1]; d[:]=(d*(1-m)).astype(np.uint8)
# ------------------------------------------------------------------ A B C : sepia 1812-1814
ARW=[(900,1200),(1180,1010),(1450,740),(1620,470),(1690,250),(1720,20)]
_ap,_al=path_at(ARW)
def soldiers(f,cam,t):
    L=[]
    for i in range(14):
        r=np.random.default_rng(40+i); side=-1 if i%2 else 1; s0=330-i*62-side*12+r.uniform(-14,14); hz=1.55+r.uniform(-.13,.13); t0=2.45+i*.055; tb=7.0+r.uniform(0,.35)+i*.02
        v=150+r.uniform(-7,7); run=min(t,tb)-t0; s=s0+v*max(0,run)*.92; back=max(0,t-tb-.12); s-=back*330*min(1,back/.25)
        if s<-150 or t<t0: continue
        ss=clamp(s,0,_al); p=_ap(ss); q=_ap(min(ss+4,_al))-_ap(max(ss-4,0)); q=q/np.hypot(*q); off=122*side+8; x,y=p+np.array([-q[1],q[0]])*off
        if s<0: x,y=x+s*q[0],y+s*q[1]
        sx,sy,k=cam.project(x,y); L.append((sy,sx,t0,r.uniform(0,1),hz*(1 if back<=0 else 2.1),back>0,i,back,tb,float(k)))
    for sy,sx,t0,ph,hz,fl,i,back,tb,ks in sorted(L):
        a=1-clamp((back-1.0)/.25)
        if a<=0 or not(-80<sx<W+80): continue
        h=(128+5*(i%3))*clamp(ks/.88,.8,2.)*outback(t,t0,.28); hop=-26*np.sin(np.pi*clamp((t-tb)/.22))
        if h<8: continue
        blob(f,sx,sy,h*.30,h*.085,.36*a); pp.draw_soldier(f,sx,sy+hop,h,t if not fl else tb+(t-tb),phase=ph,flip=fl,hz=hz,a=a)
        if fl and back<.8 and i%3==0: air.dust(f,sx+20,sy,tb,t,.30,a=.8,seed=i)
def sepia_map(cam,t):
    f=np.array(colour.ground(cam,'sepia')); u=ease(t,-.8,.5); c=ease(t,6.35,6.7); fade=1-ease(t,10.6,10.9)*0
    pul=.5+.5*np.sin((t-6.4)*2*np.pi*1.25) if t>6.4 else 0
    colour.tint(f,cam,'usa_1812',USA,.36*u*fade,.75,.55*u)
    colour.tint(f,cam,'bna_1812',RED,(mix(.40,.80,c)+.10*pul*c)*u*fade,.75,mix(.55,.95+.6*pul,c)*u)
    return f
# ------------------------------------------------------------------ sound cues, film_a time
WHOOSH=[(.30,.9,.45,-.2,-.5),(1.20,1.1,.7,-.5,.4),(2.25,1.0,.5,.3,-.1),(2.85,1.1,.6,-.3,.1),(3.6,1.4,.5,-.3,.4),(4.42,1.2,.55,.2,-.4),(5.5,1.3,.5,-.3,.3),(6.48,.9,.6,.3,-.5),(7.28,1.2,.8,-.5,.4),(8.28,1.0,.7,.3,.1),(8.80,.8,1.,0,0),(10.65,1.2,.9,0,-.2),
 (11.75,1.6,.6,-.5,.5),(12.65,1.5,.65,.4,-.1),(13.5,1.2,.45,-.2,.2),(14.85,1.2,.55,.3,-.1),(15.42,1.2,.5,0,0),(16.45,1.0,.65,.4,-.6),(17.22,1.6,.95,-.8,.8),(18.0,1.2,.55,.6,0),(18.75,1.3,.4,.3,-.3),(20.05,1.3,.85,-.2,.2),(21.25,1.1,.55,.1,-.1),(22.0,1.3,.55,-.2,.2),(23.55,1.3,.6,-.4,.4),(24.6,1.0,.65,.3,-.1)]
SFX=[('transform-grow',2.55,-26,-.3,None),('swish-soft',5.88,-25,-.4,None),('pop-medium-in',6.87,-24,.2,None),('swipe-fast-soft',7.15,-26,-.4,None),('fire',7.6,-28,.2,1.0),('swipe-medium-soft',14.5,-25,0,None),('pop-small-in',18.38,-24,-.2,None),('pop-small-in',18.58,-24,0,None),('swish-soft',19.82,-25,.5,None),('impact-deep-soft',20.25,-20,0,None),('pop-large-in',20.38,-23,0,None),('pop-small-in',20.57,-24,-.3,None),('impact-light-firm',21.5,-21,-.5,None),('appear-flip-quick',23.0,-26,0,None),('pop-medium-in',23.37,-23,.5,None),('pop-small-in',23.57,-24,-.1,None),('notification-failure-minor',24.08,-27,-.1,None),('appear-poof',24.76,-26,0,None)]
def scene_abc(t):
    cam=camS(t); l=LA.at(t); z=l[2]; f=sepia_map(cam,t); air.clouds(f,cam,t,.26,5,part='shadow',shadow=.26,edge=.75)
    wx,wy,_=cam.project(*WDC); wx,wy=float(wx),float(wy); fg=ease(t,7.5,8.3)
    if t<8.45 and t>2.45: # the arrow, then its defeat
        g=(.62*ease(t,2.42,3.7)+.34*ease(t,3.2,5.8))+.0*t; b=0.; br=0.
        if t>5.9: k=t-6.3; g=.96+.05*np.exp(-max(0,k)*8)*np.sin(max(0,k)*30); b=70*spring(t,6.3,2.2,4.5); br=clamp((t-7.2)/.75)
        if br<1: air.arrow(f,cam,ARW,max(.13,g),b,ease(t,2.46,2.6),width=125,color=USA,t=t,lift=62,thick=30,broken=br)
        if t>7.15: air.crumble(f,air.arrow_points(cam,ARW,.96,70,width=125,lift=62,thick=30),7.15,t,USA,20,stagger=.6)
        if 6.3<t<7.1:
            tx,ty=air.arrow_points(cam,ARW,.96,0,width=125,lift=62,thick=30)[0]; air.sparks(f,tx,ty,6.3,t,.9); p=(t-6.3)/.55
            if p<1: air.ring(f,tx,ty,40+260*(1-(1-p)**3),(150,160,255),12,1-p,.55)
    if fg>0 and t>7.5:
        air.draw_flame(f,wx,wy+6,96*fg*(cam.w and min(6,1900/cam.w)),t,3,a=min(1,fg*2)); air.smoke_plume(f,wx,wy-26*fg,330*fg,t,.9*fg,fire_lit=.9,seed=2)
    f=mblur(f,camS,t,cam)
    if t>2.4: air.clouds(f,cam,t,.26,5,a=1-ease(t,8.3,8.6),part='cloud',edge=.75); soldiers(f,cam,t)
    imp=0.
    if t<=2.4: air.clouds(f,cam,t,.26,5,a=1-ease(t,8.3,8.6),part='cloud',edge=.75)
    # --- A: Jefferson's letter
    out=ease(t,2.28,2.62)
    if t<2.7:
        lx,ly=1265+16*np.sin(t*1.3)-10*t,575+10*np.sin(t*1.9); q=out*out; lx+=q*1100; ly-=q*160; lr=4+1.6*np.sin(t*1.7)+q*34; lh=690*mix(.80,1,ease(t,-.45,.12))
        pen=pp.draw_letter(f,*on(l,lx,ly),lh*z,clamp(.16+.84*(t-.1)/2.15),rot=lr); fx,fy=mix(655,232,ease(t,2.2,2.75)),mix(640,478,ease(t,2.2,2.75)); 
        fx,fy=on(l,fx,fy); FC('usa1812').draw(f,fx,fy,round(mix(330,190,ease(t,2.2,2.75))*z),t,[(-9,'writing'),(2.2,'point')],quill_at=(mix(pen[0],fx+300*z,ease(t,2.14,2.3)),mix(pen[1],fy-10,ease(t,2.14,2.3))) if t<2.3 else None,scale=mix(.8,1,outback(t,-.38,.4)))
    elif t<6.2: 
        k=ease(t,5.9,6.18); FC('usa1812').draw(f,*on(l,232-560*k*k,478-30*np.sin(np.pi*k)),190*z,t,[(-9,'point'),(4.0,'proud'),(5.75,'shocked')],talk=2.7<t<5.7)
    # --- B: the quote
    if 3.6<t<6.15: k=ease(t,5.82,6.12); pp.draw_marching(f,*on(l,590,218-450*k*k),900*z,t,4.0,[4.0,4.28,4.62],a=1-k*.3); 
    if .62<t<1.6: air.dust(f,*on(l,345,290),.62,t,.8*z,seed=4)
    if t<1.45: k=ease(t,1.0,1.38); imp=max(imp,pp.year_reel(f,1812,t,.62,*on(l,345,190-520*k*k),215*z,roll=1.25))
    # --- C: 1814
    if 6.72<t<7.7: air.dust(f,*on(l,350,290),6.72,t,.8*z,seed=5)
    if 5.95<t<7.6: k=ease(t,7.15,7.55); imp=max(imp,pp.year_reel(f,1814,t,6.72,*on(l,350,190-500*k*k),215*z,roll=.72))
    if 6.85<t<8.75: k=ease(t,8.32,8.62); FC('britain').draw(f,*on(l,1185+760*k*k,212-120*k),235*z,t,[(-9,'bored'),(7.75,'proud')],look=(-.7,.5) if t<7.7 else (0,0),scale=outback(t,6.85,.34))
    if t>8.4: air.speed_lines(f,t,.55*ease(t,8.4,8.7),wx,wy,300,(190,225,255))
    f=shake(f,max(imp*.9,hit(t,6.3)*.8),t); colour.grade(f,'sepia'); air.vignette(f,.55); air.film_dust(f,t,.55)
    smoke(f,t); return f
# ------------------------------------------------------------------ D : the White House burns
@lru_cache(4)
def _wh(i):
    for d in range(114):
        for j in (i-d,i+d):
            p=f'{ROOT}/work/wh/f_{j:03d}.png'
            if os.path.exists(p): return cv2.imread(p)
    return None
def scene_wh(t):
    import seq; f=seq.frame(ROOT+'/work/wh/f_%03d.png',(t-8.78)*60,114); q=t-8.9
    zz=1.05+.075*ease(t,8.8,10.6)+.02*(t-8.9); M=cv2.getRotationMatrix2D((960,600),1.3*np.sin((t-9.6)*1.7),zz); f=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    air.embers(f,t,.8,110,(0,120,W,H),110,4)
    pp.glow(f,250,980,420,(40,120,255),.22+.05*np.sin(t*23)); pp.glow(f,1680,990,360,(40,110,255),.16+.04*np.sin(t*19+2))
    # four men, each with his own step: they walk in and plant themselves while the camera pushes
    for x0,x1,y0,h,kd,fl,fz,ph,te in ((1330,1395,955,370,'torch',True,2.3,1.,9.95),(640,560,965,360,'musket',False,1.9,0.,9.8),(80,268,1046,570,'torch',False,1.6,.5,9.75),(1850,1655,1050,545,'musket',True,1.75,2.,10.0)):
        u=ease(t,8.7,te); st=1-ease(t,te-.15,te+.1); pp.draw_redcoat(f,mix(x0,x1,u)+(x1-960)*.07*q+4*np.sin(t*2.1+ph),y0+14*q-15*abs(np.sin(np.pi*fz*t+ph))*st,h*(1+.07*q),t+ph*2,kd,flip=fl)
    colour.grade(f,'today'); air.vignette(f,.5)
    smoke(f,t); return f
# ------------------------------------------------------------------ E F G : today
def h_can(t): return 300*(spring(t,11.4,1.5,5.5) if t<15 else 1)-240*ease(t,15.1,15.8)
def h_usa(t): return 600*spring(t,20.1,1.25,4.6) if t<24.6 else 600.
def slab(f,cam,name,h,col,side):
    if h<3: return
    sun.slab_shadow(f,cam,name,h,.5); clay.slab(f,cam,name,h,colour.slab_top(cam,name,h,col),side,shadow=0.)
def compare(f,cam,t):
    """true-size US outline (equal-area map) flies onto Canada; Alaska goes along as its own piece"""
    k=ease(t,12.25,13.05); b=ease(t,14.45,15.1); m=k*(1-b); a=min(ease(t,12.1,12.35),1-ease(t,14.85,15.15))
    if a<=0: return
    z=h_can(t)*m+420*np.sin(np.pi*m)*(m<1)+25; L=[]
    for r in poly('usa',8.,holes=False):
        A=abs(np.sum(r[:,0]*np.roll(r[:,1],1)-r[:,1]*np.roll(r[:,0],1)))/2
        if A<9000: continue
        ak=r[:,0].mean()<-1500 and r[:,1].mean()<-1200; c=r.mean(0) if not ak else np.array([-2400,-2550.]); d,ro=((330,-1950),-4*m) if not ak else ((2620,-420),-62*m)
        ro=np.radians(ro); q=(r-c)@np.array([[np.cos(ro),np.sin(ro)],[-np.sin(ro),np.cos(ro)]])+c+np.array(d)*m; x,y,_=cam.project(q[:,0],q[:,1],z); L.append(np.stack([x,y],1))
    o=f.copy(); I=[np.round(p*16).astype(np.int32) for p in L]; sh=[p+np.array([30*16*m+80,24*16*m+60]).astype(np.int32) for p in I]
    s=np.zeros((H,W),np.uint8); [cv2.fillPoly(s,[p],255,cv2.LINE_AA,4) for p in sh]; s=cv2.GaussianBlur(cv2.resize(s,(W//4,H//4)),(0,0),4); s=cv2.resize(s,(W,H)); f[:]=cv2.multiply(f,cv2.merge([(255-s*(.42*a)).astype(np.uint8)]*3),scale=1/255.)
    o=f.copy(); [cv2.fillPoly(o,[p],USA,cv2.LINE_AA,4) for p in I]; cv2.addWeighted(o,.62*a,f,1-.62*a,0,f); air.glow_path(f,L,(200,250,255),2.5,a*.8,t=t)
CIVS=[(-1950,900),(-1480,1480),(-880,980),(-430,1640),(130,1060),(560,1700),(980,1180),(1420,1560)]
def people(f,cam,t):
    if not 21.2<t<23.45: return
    z=h_usa(t)
    x,y,k=cam.project(-350,-760,h_can(t)); L=[(float(y),float(x),4,21.32,22.95,float(k))]
    for i,(wx,wy) in enumerate(CIVS): x,y,k=cam.project(wx,wy+130,z); L.append((float(y),float(x),(0,1,2,3,5,6,7,8)[i],21.62+i*.085,22.98+i*.035,float(k)*.93))
    for sy,sx,k,t0,t1,ks in sorted(L):
        s=outback(t,t0,.32,2.2)*(1-ease(t,t1,t1+.2)); 
        if s<.03: continue
        kk=float(ks)/.253; s*=1.; dy=-54*kk*np.sin(np.pi*clamp((t-t0)/.3)); blob(f,sx,sy,58*s*kk,15*s*kk,.4); pp.draw_civilian(f,k,sx,sy+dy,215*kk,t,scale=s)
def money(f,cam,t):
    if t<23.1: return
    e=lambda i:1-ease(t,24.72+i*.05,24.98+i*.03); u=1-ease(t,24.7,24.92)
    x,y,q=cam.project(-720,-610,h_can(t)); x,y,q=float(x),float(y),float(q)/.253
    if 23.3<t<24.98: blob(f,x,y,100*q*e(0),24*q*e(0),.4*ease(t,23.3,23.42)); pp.draw_coin_tower(f,x,y+14*q,1,175*q*max(.02,e(0)),t,23.3,.06,a=min(1,e(0)*2))
    k=outback(t,23.72,.3)*u; k>.02 and FC('canada').draw(f,x+215*q,y-35*q,135*q,t,[(-9,'curious'),(24.05,'sad')],look=(-.6,.6),scale=k)
    x,y,q=cam.project(900,1640,h_usa(t)); x,y,q=float(x),float(y),float(q)/.29
    if 23.42<t<25.02: blob(f,x,y,125*q*e(1),32*q*e(1),.4*ease(t,23.42,23.5)); pp.draw_coin_tower(f,x,y+18*q,13,185*q*max(.02,e(1)),t,23.42,.05,a=min(1,e(1)*2))
    k=outback(t,23.55,.32,2.4)*u; k>.02 and FC('usa').draw(f,x-330*q,y-125*q,200*q,t,[(-9,'proud'),(24.1,'confident')],look=(.7,-.5),scale=k)
    if 24.05<t<24.85: air.sparks(f,x,y-330*q,24.07,t,.8,seed=3)
def today_map(cam,t):
    f=np.array(colour.ground(cam,'today')); a=ease(t,10.9,11.6)
    if a>0: colour.tint(f,cam,'usa',USA,.62*a*(1-ease(t,24.0,25.0)),.75,.7*a*(1-ease(t,24.0,25.0)))
    if 19.8<t<20.2: colour.tint(f,cam,'usa_lower48',USA,ease(t,19.85,20.1),.7,0)
    if t<11.45: colour.tint(f,cam,'canada',RED,ease(t,10.95,11.38),.7,ease(t,10.95,11.4))
    return f
_cont=lru_cache(1)(lambda:[r for r in poly('continent',8.,holes=False)][:9])
def scene_efg(t):
    cam=camT(t); l=LT.at(t); z=l[2]; w=clamp((t-10.62)/.72)
    f=today_map(cam,t) if w>0 else None
    if w<1:
        o=np.array(colour.ground(cam,'sepia')); colour.tint(o,cam,'usa_1812',USA,.36,.75,.55); colour.tint(o,cam,'bna_1812',RED,.6,.75,.8)
        wx,wy,_=cam.project(*WDC); f=o if w<=0 else air.map_wipe(o,f,w,origin=(float(wx),float(wy)))
    air.clouds(f,cam,t,.35,3,part='shadow',shadow=.32*(1-ease(t,11.1,11.37)+ease(t,11.6,12.2))*(1-ease(t,19.8,20.1)+ease(t,20.4,21.)))
    if 16.3<t<20.2:
        a=ease(t,16.4,16.8)*(1-ease(t,19.7,20.1))
        q=cv2.bitwise_not(landmask(cam)); air.wave_rings(f,cam,-3650,350,t,1500,5,a=a,sea_mask=q); air.wave_rings(f,cam,3500,750,t+.9,1500,5,a=a,sea_mask=q)
    f=mblur(f,camT,t,cam)
    slab(f,cam,'canada',h_can(t),RED,RED_S)
    hu=h_usa(t)
    if hu>3:
        slab(f,cam,'usa_lower48',hu,USA,USA_S)
        if t<21.4:
            for i,(x,y) in enumerate([(-2250,1000),(-1500,1900),(-300,2150),(900,2050),(1700,1500)]): sx,sy,_=cam.project(x,y); air.dust(f,float(sx),float(sy),20.14+i*.03,t,.55,seed=i)
    compare(f,cam,t)
    if 15.55<t<18.1:
        a=ease(t,15.55,15.8)*(1-ease(t,17.4,18.0)); L=[]
        for r in _cont(): x,y,_=cam.project(r[:,0],r[:,1]); L.append(np.stack([x,y],1))
        air.glow_path(f,L,(190,240,255),4,a*.9,grow=ease(t,15.6,16.6),t=t)
    air.clouds(f,cam,t,.35,3,part='cloud')
    imp=max(hit(t,11.5)*.5,hit(t,20.32)*.8)
    # stickers
    if 11.6<t<15.3: k=ease(t,14.95,15.25); FC('canada').draw(f,*on(l,345-640*k*k,640),225*z,t,[(-9,'wave'),(12.4,'curious'),(13.5,'proud')],look=(0,0) if t<12.3 else (.6,.1),scale=outback(t,11.62,.36),talk=11.9<t<12.4)
    if 13.2<t<15.4: k=ease(t,15.0,15.35); pp.counter(f,9984670,t,13.4,1.15,*on(l,960,895+320*k*k),150*z)
    if 16.4<t<20.1:
        for s,x,y,wx,wy,t0 in (('PACIFIC',0,0,-3650,900,16.62),('ATLANTIC',0,0,3450,1050,17.22)): x,y,k=cam.project(wx,wy); pp.pop(f,_lab(s),float(x)+8*np.sin(t*1.1+wx),float(y)+7*np.sin(t*1.6+wx),100*clamp(float(k)/.25,.9,1.5),t,t0,18.5 if wx<0 else 18.5,'swing',rot=2.5*np.sin(t*1.3+wx))
    if 17.5<t<20.2:
        k=ease(t,19.8,20.12); cx,cy=1590+5*np.sin(t*1.4),250+7*np.sin(t*2.1)-520*k*k; g1,g2=ease(t,17.95,18.45),ease(t,18.1,18.65)
        c1=cam.project(-150,-330,h_can(t)); c2=cam.project(250,1130); p1=(float(c1[0])+150,float(c1[1])-10); p2=(float(c2[0])+150,float(c2[1])-10); s=1-k
        if s>0 and t>17.95: pp.ribbon(f,(cx-88,cy+92),p1,t,g1*s,32,.16,(40,190,250)); pp.ribbon(f,(cx-20,cy+100),p2,t+1.3,g2*s,30,.2,(190,90,30))
        if t<20.1: air.rays(f,cx,cy,t,air.GOLD,.55*ease(t,17.9,18.2)*s,r=520,inner=60); pp.pop(f,pp.img('crown'),cx,cy,300,t,17.68,None,'drop',rot=5*np.sin(t*1.7)); imp=max(imp,hit(t,17.9)*.7)
        if t>18.3: FC('canada').draw(f,p1[0]-150,p1[1],176,t,[(-9,'proud'),(19.2,'wave')],look=(.8,-.5),scale=outback(t,18.36,.32)*(1-ease(t,19.8,20.02)))
        if t>18.5: FC('usa').draw(f,p2[0]-150,p2[1],176,t,[(-9,'confident'),(19.4,'proud')],look=(.8,-.7),scale=outback(t,18.56,.32)*(1-ease(t,19.86,20.08)))
    if 20.3<t<21.5:
        x,y,_=cam.project(-150,1900,hu); s1=outback(t,20.34,.34,2.4)*(1-ease(t,21.28,21.46)); FC('usa').draw(f,float(x),float(y)-90*np.sin(np.pi*clamp((t-20.34)/.42)),245,t,[(-9,'proud'),(20.95,'wave')],scale=max(.02,s1))
        x,y,_=cam.project(-1150,-1150,h_can(t)); s2=outback(t,20.55,.3)*(1-ease(t,21.08,21.26)); s2>.02 and FC('canada').draw(f,float(x),float(y),175,t,[(-9,'shocked')],look=(.3,.8),scale=s2)
    people(f,cam,t); money(f,cam,t)
    if t>21: pp.pop(f,pp.text('x8 *PEOPLE*','plate',120),410,190,175,t,21.3,23.05,'drop',rot=-3+1.2*np.sin(t*1.8)); pp.pop(f,pp.text('x13 *ECONOMY*','plate',120),1465,880,165,t,23.35,24.95,'pop',rot=-2.5+1.2*np.sin(t*1.8))
    f=shake(f,imp,t); 
    colour.grade(f,'today')
    air.vignette(f,.5)
    smoke(f,t); return f
@lru_cache(8)
def _lab(s): return pp.label(s,80)
def landmask(cam):
    from shapes import mask
    return warp(cam,'full',mask('full','land'),('fa','land'))
def render(t):
    return scene_abc(t) if t<CUT1 else scene_wh(t) if t<CUT2 else scene_efg(t)
