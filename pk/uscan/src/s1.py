"""Section 1, film time 68.08-139.0: article XI, the split, the loyalists, two ideas, Louisiana, the river, the wheat boat."""
import numpy as np,cv2
from functools import lru_cache
from scipy.interpolate import PchipInterpolator
from core import *
import rig,colour,clay,sun,air,people as pp,art_s1 as A
from art_s1 import st,LL
from shapes import poly
from film_b import pt,blob,hit,mix,tx,lab,pin,shake,door,motes,path_at,slab,landmask,DOOR,FC,USA,RED,USA_S,RED_S
T0,T1=68.08,139.0
# ================================================================== camera (with a heading, for the ride behind the boat)
class YCam(Cam):
    def __init__(s,cx,cy,w,tilt=0,roll=0,yaw=0.):
        super().__init__(cx,cy,w,tilt,roll); s.yaw=yaw
        if yaw:
            a=np.radians(yaw); c,z=np.cos(a),np.sin(a); Z=np.array([[c,-z,0],[z,c,0],[0,0,1.]]); s.r,s.u,s.fw=Z@s.r,Z@s.u,Z@s.fw; s.pos=np.array([cx,cy,0.])-s.d*s.fw; s.P=np.array([[s.f,0,W/2],[0,-s.f,H/2],[0,0,1.]])@np.vstack([s.r,s.u,s.fw])@np.hstack([np.eye(3),-s.pos[:,None]])
K=np.array([(67.4,1560,430,3600,24,2.5),(68.1,1540,450,3400,25,2.),(69.0,1660,600,2650,30,.6),(70.0,1720,680,2250,33,-1.),(71.1,1740,640,1950,34,-2.),(72.2,1700,600,1750,31,-1.),(73.4,1640,700,1700,28,1.),(74.6,1600,900,1900,28,2.),
 (75.6,1480,1130,3050,29,1.),(76.9,1470,1120,2750,33,-1.8),(77.35,1540,960,2350,37,-1.),(78.0,1830,250,1280,42,.6),(78.7,1850,230,1120,44,1.6),(79.5,1780,280,900,47,.4),(80.2,1720,290,800,48,-1.),(80.9,1860,240,980,46,-1.8),(81.7,1760,330,1500,40,.2),(82.6,1300,500,2900,34,2.6),(83.4,900,330,4400,30,1.),(84.2,560,230,5900,24,-2.6),(84.75,800,330,5000,27,-1.),
 (85.5,2060,700,2050,38,.8),(86.3,1920,690,1500,44,1.6),(87.4,1800,700,1230,49,-1.6),(88.6,1900,610,1230,45,1.8),(89.5,1830,590,1150,50,0.),(90.2,1880,430,1400,46,1.6),(91.0,1880,240,1900,40,.6),(91.9,1560,640,3300,34,-1.2),(93.2,1230,960,2450,46,-2.8),(94.1,1370,960,2550,43,.8),(94.9,1560,520,2550,41,2.),(95.8,1760,170,2050,45,1.),(96.8,1790,20,1720,47,-1.6),(97.9,1830,60,1600,48,.6),(98.7,1740,120,2050,44,1.8),
 (99.4,1380,560,3500,32,.6),(100.4,1130,700,2750,41,-2.8),(101.6,1500,480,2950,40,2.8),(102.6,1330,600,3500,33,-.4),(103.6,1280,560,4000,27,-4.),(104.4,1300,570,3500,30,1.),(105.3,1220,780,2700,38,1.6),(106.6,1060,1040,2000,44,-2.2),(107.8,1210,980,1550,50,2.4),(108.6,1130,1010,1850,45,-1.4),(109.4,1120,1010,1750,48,-1.),
 (110.3,560,1120,1700,52,1.6),(111.2,-150,1100,2600,45,-1.),(112.1,150,1080,3900,34,-2.),(113.2,20,1080,3000,43,1.8),(114.2,150,1140,3200,41,1.6),(115.5,-350,1060,3300,41,-1.6),(116.3,150,1020,4700,31,.6),(117.3,260,1150,4900,29,2.),
 (118.3,560,1950,2100,46,.4),(119.2,560,2080,1020,54,-1.4),(120.2,500,1500,1500,51,1.),(121.4,60,980,3300,38,2.),(122.5,160,1060,4100,33,-1.6),(123.6,-40,980,3300,41,-2.8),(124.5,60,900,1900,48,.4),(125.4,-20,860,1420,54,1.8),(126.2,180,1180,1750,50,.4),(127.1,520,1880,1500,51,-1.6),(128.1,510,1330,1200,53,.8),(128.9,900,1140,940,53,1.6),(130.0,1000,1125,700,54,-.6),(131.2,985,1140,680,55,.8),(132,985,1140,690,55,.8),(141,985,1140,690,55,.8)],float)
TR=rig.Track(K,soft=.10)
RTE=A.rivers()[1]; RL=(len(RTE)-1)*4.; _ex=np.concatenate([RTE,RTE[-1]+np.outer(np.arange(1,120)*4.,[.42,.91])]); _g=np.exp(-(np.arange(-60,61)/26.)**2); _g/=_g.sum()
_sm=np.stack([np.convolve(np.pad(_ex[:,k],60,'reflect',reflect_type='odd'),_g,'valid') for k in(0,1)],1)
rp=lambda s,q=_ex:np.array([np.interp(s/4.,np.arange(len(q)),q[:,k]) for k in(0,1)])
BS=PchipInterpolator([131.3,131.9,132.6,133.7,135.8,137.0,138.0,139.6],[0,70,300,690,1450,1850,RL+90,RL+330])
bs=lambda T:float(BS(clamp(T,131.3,139.6)))
def _yaw(T): return -float(PchipInterpolator([130.6,131.4,132.6,133.8,135.0,136.4,137.3,138.0,139.6],[0,6,70,128,160,178,176,160,70])(clamp(T,130.6,139.6)))
_rw=PchipInterpolator([130,131.2,132.4,133.6,134.8,136,137.1,138.0,139.6],np.log([700,680,760,840,760,860,980,1900,4200])); _rt=PchipInterpolator([130,131.2,132.6,134.2,135.4,136.6,137.4,138.4,139.6],[54,55,56,54,58,54,52,42,30]); _rr=PchipInterpolator([130,131.4,132.8,134.2,135.6,136.8,138,139.6],[0,-1,2.4,-2.2,2.2,-1.6,1,0.])
def cam(T):
    q=ease(T,130.7,132.1)
    if q<=0: return TR.at(T)
    s=bs(T); p=rp(s+95*ease(T,131.4,133)-0*s,_sm); pq=ease(T,137.7,139.3); p=p+np.array([60,-650])*pq; w=float(np.exp(_rw(min(T,139.6)))); v=np.array([p[0],p[1],np.log(w),float(_rt(min(T,139.6))),float(_rr(min(T,139.6)))])
    if q<1: v=TR.raw(T)*(1-q)+v*q
    return YCam(v[0]+3*np.sin(T*1.13),v[1]+3*np.sin(T*.87),float(np.exp(v[2])),v[3],v[4]+.3*np.sin(T*.63+1),_yaw(T))
# ================================================================== ground
def old(cm,us='colonies',a=.62,br=.62,mixk=0.):
    f=np.array(colour.ground(cm,'sepia'))
    if mixk>0: colour.tint(f,cm,'s1_us1783',USA,a*mixk,.75,.8*mixk)
    if mixk<1: colour.tint(f,cm,'colonies',USA,a*(1-mixk*.9),.75,.8*(1-mixk))
    if br>0: colour.tint(f,cm,'bna_1812',RED,br,.75,.8)
    return f
@lru_cache(1)
def _mf():
    h,w=A.miss().shape[:2]; q=np.zeros((h//20,w//20),np.uint8); q[7:-7,7:-7]=255; return cv2.GaussianBlur(q,(0,0),3.)
def today(cm,T):
    f=np.array(colour.ground(cm,'today')); a=1-ease(cm.w,1700,2600)
    if a>.02 and T>117:
        x0,y0,_,_,k=A.MISS; im=A.miss(); lv=int(cm.w/W/k>1.25); m=mip('s1miss',im)[lv]; S=np.array([[k,0,x0+k/2],[0,k,y0+k/2],[0,0,1.]]); P3=cm.P[:,[0,1,3]]
        e=cv2.warpPerspective(m,P3@S@np.diag([im.shape[1]/m.shape[1],im.shape[0]/m.shape[0],1.]),(W,H),flags=cv2.INTER_LINEAR); al=cv2.warpPerspective(_mf(),P3@S@np.diag([20.,20.,1.]),(W//2,H//2) if 0 else (W,H),flags=cv2.INTER_LINEAR); al=cv2.merge([cv2.convertScaleAbs(al,alpha=a)]*3); f=cv2.add(cv2.multiply(f,255-al,scale=1/255.),cv2.multiply(e,al,scale=1/255.))
    return f
def lines(f,cm,P,col,w,a=1.,z=0.):
    x,y,k=cm.project(P[:,0],P[:,1],z); d=(k>0)&(x>-3000)&(x<5000)&(y>-3000)&(y<4000)
    if d.sum()<2: return
    cv2.polylines(f,[np.round(np.stack([x[d],y[d]],1)*16).astype(np.int32)],False,col,max(1,int(round(w))),cv2.LINE_AA,4)
def network(f,cm,T,D,z=0.,a=1.,front=True):
    """the lit river system: everything nearer to the mouth than D km of water"""
    L=np.zeros((H//2,W//2),np.uint8); C_=np.zeros((H//2,W//2),np.uint8); tips=[]; kk=W/cm.w
    for p,d,r in A.rivers()[0]:
        s=d<D
        if s.sum()<2: continue
        q=p[s][::2] if len(p)>8 else p[s]; x,y,k=cm.project(q[:,0],q[:,1],z); ok=(k>0)&(abs(x)<6000)&(abs(y)<6000)
        if ok.sum()<2: continue
        x,y=x[ok],y[ok]; w=clamp((22-2.2*r)*kk,2.,36-3.3*r)/2; I=[np.round(np.stack([x,y],1)*8).astype(np.int32)]; cv2.polylines(L,I,False,255,max(1,int(round(w*2.0))),cv2.LINE_AA,4); cv2.polylines(C_,I,False,255,max(1,int(round(w))),cv2.LINE_AA,4)
        if front and s.sum()<len(s): i=int(np.argmax(np.where(s,d,-1))); tips.append(p[i])
    g=cv2.resize(cv2.GaussianBlur(L,(0,0),7),(W,H)); L=cv2.resize(L,(W,H)); C_=cv2.resize(C_,(W,H))
    f[:]=cv2.subtract(f,cv2.merge([cv2.convertScaleAbs(L,alpha=c*a) for c in(.25,.45,.75)])); cv2.add(f,cv2.merge([cv2.convertScaleAbs(g,alpha=c*a) for c in(1.5,1.05,.35)]),dst=f)
    m=C_[...,None].astype(np.float32)*(a/255.); ys=np.flatnonzero(C_.max(1)); 
    if len(ys): y0,y1=ys[0],ys[-1]+1; f[y0:y1]=(f[y0:y1]*(1-m[y0:y1])+np.array([255,232,150],np.float32)*m[y0:y1]).astype(np.uint8)
    for p in tips[:14]:
        x,y,_=pt(cm,p,z)
        if -50<x<W+50 and -50<y<H+50: pp.glow(f,x,y,46,(255,240,190),.8*a)
def ribbon(f,cm,T,a,push=0.):
    """the Ohio-Mississippi as a real wide river with moving glints"""
    s=np.arange(0,RL,16.); q=rp(s); q=q.T if q.shape[0]==2 else q; x,y,k=cm.project(q[:,0],q[:,1]); g=f if a>=1 else f.copy(); n=len(s); seg=8
    for off,col in((9,(120,196,214)),(0,(176,98,22)),(-9,(222,146,44))):
        for i in range(0,n-1,seg):
            j=slice(i,min(n,i+seg+1))
            if k[j].min()<=0 or x[j].max()<-200 or x[j].min()>W+200 or y[j].max()<-200 or y[j].min()>H+200: continue
            w=max(2,clamp((15+9*s[i]/RL)*k[j].mean(),5,90)+off*min(1.4,k[j].mean()/2.)); cv2.polylines(g,[np.round(np.stack([x[j],y[j]],1)*16).astype(np.int32)],False,col,int(round(w)),cv2.LINE_AA,4)
    sp=170+260*push
    for i in range(int(RL/17)):  # little curved glints, each with its own lane, length and life
        h1=(i*.618)%1; u=(i*17+T*sp*(.8+.4*h1))%RL; o=(h1*2-1)*(4.2+3.*u/RL); ln=7+9*((i*.377)%1)+8*push; q=rp(np.linspace(u,u+ln,5)); d=rp(u+8)-rp(u); d/=np.hypot(*d)+1e-9; q=q.T+np.array([-d[1],d[0]])*(o+.9*np.sin(np.linspace(0,np.pi,5)))[:,None]; X,Y,k_=cm.project(q[:,0],q[:,1])
        if k_.min()>0 and -50<X[0]<W+50 and -50<Y[0]<H+50: cv2.polylines(g,[np.round(np.stack([X,Y],1)*16).astype(np.int32)],False,(255,214,140) if i%3 else (255,244,214),max(1,int(.8*k_[0])),cv2.LINE_AA,4)
    if a<1: cv2.addWeighted(g,a,f,1-a,0,f)
# ================================================================== small helpers
def folk(f,k,x,y,h,t,scale=1.,rot=0.,flip=False):
    im=st(f'folk{k%9}'); q=k*1.7; sprite(f,im,x,y,h*1.18*scale,rot=rot+2.*np.sin(t*(1.7+.23*(k%5))+q),squash=1+.022*np.sin(t*(3.1+.3*(k%4))+q),anchor=(.5,.93),flip=flip)
def bn(f,im,x,y,h,t,t0,t1=None,style='pop',rot=0.,**k):
    """plate that never leaves the frame"""
    m=im.shape[1]*h/im.shape[0]/2+24; pp.pop(f,im,clamp(x,m,W-m) if m<960 else 960,y,h,t,t0,t1,style,rot=rot,**k)
def person(f,cm,k,p,h,t,t0,t1=None,hop=0.,rot=0.,flip=False,z=0.):
    s=outback(t,t0,.32,2.2)*(1-(ease(t,t1,t1+.2) if t1 else 0))
    if s<.03: return
    x,y,_=pt(cm,p,z)
    if not(-120<x<W+120 and 40<y<H+h): return
    blob(f,x,y,h*.24*s,h*.065*s,.4); folk(f,k,x,y-hop,h,t,s,rot,flip); return x,y
def burst(f,x,y,t,t0,r=260,col=(150,225,255),d=.55,w=12):
    q=(t-t0)/d
    if 0<q<1: air.ring(f,x,y,30+r*(1-(1-q)**2),col,w,1-q,.6)
def bubble(f,s,x,y,h,t,t0,t1,rot=0.,mir=False): pp.pop(f,_bub(s,mir),x,y,h,t,t0,t1,'swing',rot=rot+1.6*np.sin(t*2.3),anchor=(.7 if mir else .3,.95))
@lru_cache(8)
def _bub(s,mir=False):
    from artkit import finish
    m=pp._mask(s,'fun',110); h,w=m.shape; Hh,Ww=h+110,w+120; k=2; q=np.zeros((Hh*k+90,Ww*k),np.uint8); cv2.ellipse(q,(Ww*k//2,Hh*k//2),(Ww*k//2-6,Hh*k//2-6),0,0,360,255,-1,cv2.LINE_AA); cv2.fillPoly(q,[np.array([(Ww*k*.24,Hh*k*.80),(Ww*k*.20,Hh*k+80),(Ww*k*.44,Hh*k*.92)],np.int32)],255,cv2.LINE_AA); q=cv2.resize(q,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
    if mir: q=q[:,::-1]
    im=np.zeros((*q.shape,4),np.uint8); im[...,:3]=(250,253,255); im[...,3]=q; y,x=(Hh-h)//2,(Ww-w)//2; a=m[...,None]/255.; im[y:y+h,x:x+w,:3]=im[y:y+h,x:x+w,:3]*(1-a)+np.array([84,40,24])*a; return finish(im,outline=7,col=(120,70,40))
# ================================================================== A: the sheet
@lru_cache(1)
def _sheets(): return st('sheet'),st('sheet0')
@lru_cache(1)
def _hl():
    f=pp.font('ink',72); w=lambda s:f.getlength(s); y=lambda i:764+30+i*82; L=A.ARTX; o=56
    def box(i,a,b): s=L[i]; j=s.index(a); return (175+w(s[:j])+o-10,y(i)+o-38,175+w(s[:j]+a)+o+10,y(i)+o+42)
    return dict(art=(175+o-14,y(0)+o-42,175+w('Art. XI.')+o+12,y(0)+o+44),can=box(0,'Canada',0),oc0=box(4,'but no',0),oc=box(5,'other colony',0),nine=box(7,'nine States',0))
def sheet(f,T):
    if not 69.2<T<75.9: return None
    a,b=_sheets(); pr=ease(T,70.0,72.0); im=a
    marks=[('art',72.43,(60,214,255)),('can',73.35,(90,110,255)),('oc0',74.42,(60,214,255)),('oc',74.55,(60,214,255)),('nine',75.12,(120,220,150))]
    if pr<1:
        im=a.copy(); y=int(120+1700*pr); im[y+60:]=b[y+60:]; x=int(60+1500*((T*3.3)%1)); im[y:y+60,x:]=b[y:y+60,x:]
    elif T>72.4:
        im=a.copy()
        for n,t0,c in marks:
            q=ease(T,t0,t0+.28)
            if q>0: x0,y0,x1,y1=map(int,_hl()[n]); x1=int(x0+(x1-x0)*q); d=im[y0:y1,x0:x1,:3]; d[:]=(d*(np.array(c,np.float32)/255.*.92+.08)*1.05).clip(0,255).astype(np.uint8)
    ih,iw=im.shape[:2]; z=PchipInterpolator([69.2,69.9,71.8,72.6,73.4,74.3,75.2,75.9],[860,880,930,1450,2150,2250,2150,1900])(T); fx=PchipInterpolator([69.2,71.9,72.9,73.9,74.8,75.3,75.9],[1230,1240,1130,1010,960,930,900])(T); k=z/ih
    foc=PchipInterpolator([69.2,72.0,73.3,74.3,75.05,75.9],[ih*.5,ih*.5,890,900,1290,1330])(T); cy=PchipInterpolator([69.2,72,73.3,75.9],[545,540,500,500])(T)
    en=1-outback(T,69.25,.5,1.1); ex=ease(T,75.42,75.8)**1.5; sy=cy+(ih/2-foc)*k+en*1150-ex*1900; ro=2.5*np.sin(T*1.1)*(1-ease(T,72,73.2)*.6)+en*9-ex*16
    sprite(f,im,fx,sy,z,rot=ro); 
    if pr<1 and T>69.9: r=np.radians(ro); dx,dy=(60+1500*((T*3.3)%1)-iw/2)*k,(150+1700*pr-ih/2)*k; return fx+dx*np.cos(r)-dy*np.sin(r),sy+dx*np.sin(r)+dy*np.cos(r)
NINE=[('NH',-71.6,43.9),('MA',-72.4,42.2),('NY',-75.3,42.9),('NJ',-74.0,39.6),('PA',-78.0,40.8),('VA',-78.8,37.5),('NC',-79.0,35.4),('SC',-81.2,33.7),('GA',-83.6,32.2)]
NXY=LL([(b,c) for _,b,c in NINE]); 
@lru_cache(1)
def yes(): return pp.stamp('YES',230,('#35b35a','#14703a'),'#ffffff',-8.)
CARP,_cl=path_at([(2330,40),(2180,250),(1960,400),(1760,420),(1652,372)])
def carpet(f,cm,T):
    g=ease(T,78.45,79.15)-1.*ease(T,81.35,81.9)
    if g<=.01: return
    s=np.linspace(0,_cl*g,40); c=CARP(s); d=CARP(np.minimum(s+4,_cl))-CARP(np.maximum(s-4,0)); d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-9; n=np.stack([-d[:,1],d[:,0]],1); P=lambda o:np.stack(cm.project(*(c+n*o).T)[:2],1)
    pl=lambda a,b,col:cv2.fillPoly(f,[np.round(np.r_[P(a),P(b)[::-1]]*16).astype(np.int32)],col,cv2.LINE_AA,4)
    m=np.zeros((H//4,W//4),np.uint8); cv2.fillPoly(m,[np.round((np.r_[P(-52),P(52)[::-1]]+[14,20])*4).astype(np.int32)],120,cv2.LINE_AA,4); m=cv2.resize(cv2.GaussianBlur(m,(0,0),3),(W,H)); f[:]=cv2.multiply(f,cv2.merge([255-m]*3),scale=1/255.)
    pl(-50,50,(245,250,255)); pl(-46,46,(34,22,196)); pl(-42,-36,(70,196,250)); pl(36,42,(70,196,250)); pl(-14,14,(48,34,214))
    a,b=P(-54)[-1],P(54)[-1]; k=W/cm.w; r=(16+46*(1-g))*k*.5+7; I=lambda q:tuple(int(v*16) for v in q); up=np.array([0,-r*.55])
    for ww,col in((2*r+10,(245,250,255)),(2*r,(24,14,140)),(1.3*r,(40,26,205)),(.4*r,(120,110,250))): cv2.line(f,I(a+up*(1.3 if ww<r else 1)),I(b+up*(1.3 if ww<r else 1)),col,max(2,int(ww)),cv2.LINE_AA,4)
    return g
def steps(f,cm,T):
    """ghost footsteps that walk straight in"""
    for i in range(11):
        t0=79.35+i*.075
        if T<t0: break
        a=min(1,(T-t0)/.08)*(1-ease(T,80.9,81.3)); s=_cl*(.36+.60*i/10); p=CARP(s); d=CARP(min(_cl,s+4))-CARP(s-4); d/=np.hypot(*d); p=p+np.array([-d[1],d[0]])*(17 if i%2 else -17); x,y,k=pt(cm,p); x2,y2,_=pt(cm,p+d*20); sprite(f,st('foot'),x,y,46*k,rot=np.degrees(np.arctan2(x2-x,-(y2-y))),a=a)
def part1(T):
    cm=cam(T); f=old(cm); air.clouds(f,cm,T,.3,5,part='shadow',shadow=.3); imp=0.
    g=carpet(f,cm,T) if 78.4<T<82 else None
    if 79.3<T<81.3: steps(f,cm,T)
    f=rig.mblur(f,cam,T); air.clouds(f,cm,T,.3,5,part='cloud',edge=.6,a=1-.5*ease(T,77.4,78.)*(1-ease(T,81,82)))
    # year + sheet
    if T<71.4: k=ease(T,70.95,71.3); imp=max(imp,pp.year_reel(f,1777,T,68.95,360,200-430*k*k,225,roll=.75)); air.dust(f,360,315,68.95,T,.62,seed=4)
    if 69.2<T<75.9:
        pen=sheet(f,T); o=ease(T,72.25,72.7)
        if T<72.75: FC('usa1812').draw(f,mix(480,-300,o*o),690,280,T,[(-9,'proud'),(69.9,'writing'),(71.95,'point')],scale=outback(T,69.35,.36),quill_at=pen if pen and T>69.95 else None,talk=False)
        if 72.4<T<73.2: air.sparks(f,520,430,72.45,T,.9,seed=2)
        if T>73.4: pp.pop(f,_leaf(),1640,300,250,T,73.5,74.35,'spin',rot=8*np.sin(T*3)); air.sparks(f,1640,300,73.62,T,.8,(90,110,255),seed=5)
    # nine states
    if 75.5<T<77.75:
        n=0
        for i,(p,q) in enumerate(zip(NXY,NINE)):
            t0=75.74+i*.128
            if T<t0-.13: continue
            x,y,_=pt(cm,p); e=pp.draw_stamp(f,yes(),x,y,150,T,t0-.13,a=1-ease(T,77.35,77.6),rot=(i*37%17)-8); n+=T>=t0; imp=max(imp,e*.35); air.sparks(f,x,y,t0,T,.45,(140,240,170),14,seed=i)
        if T>75.7: bn(f,tx(f'*{n}* / 9 STATES'),1560,860,150,T,75.72,77.35,'drop',rot=-2+1.2*np.sin(T*2.2))
        x,y=330,800; s=outback(T,75.55,.34)*(1-ease(T,77.35,77.6))
        if s>.03: blob(f,x,y,75*s,20*s,.4); folk(f,4,x,y-abs(np.sin(T*9))*10,330,T,s,3*np.sin(T*9)); sprite(f,st('trunk'),x+125,y-60,150*s,rot=4*np.sin(T*5)); pp.pop(f,lab('ANY OTHER COLONY',70,2),330,885,82,T,75.6,77.35,'swing',rot=1.5*np.sin(T*2))
    # the open door
    if 77.7<T<84.2:
        op=.06+.94*ease(T,78.75,79.6); fa=clamp((T-83.36)/.6)
        if fa<=0:
            c,e=door(f,cm,T,78.2,op if T>78.7 else 0.,340.); imp=max(imp,e*.7 if T>78.2 else 0); x,y,_=pt(cm,DOOR); air.dust(f,x,y,78.2,T,1.,seed=3); h=340*pt(cm,DOOR)[2]
            if T>78.8: motes(f,*c,T,ease(T,78.9,79.5)*(1-ease(T,81.6,82.2)),60,800); air.light_bloom(f,c[0],c[1],.62*ease(T,79.0,79.7)*(1-ease(T,81.3,82.2)),.6*clamp(h/900,.3,1),T)
    if 77.5<T<82.2:
        gx=mix(2240,2330,ease(T,81.2,81.8)); x,y,k=pt(cm,(gx,70)); x=min(x,1650) if T<81.3 else mix(min(x,1650),2250,ease(T,81.45,81.9)); y=max(y,285); sh=np.sin((T-81.0)*24)*ease(T,81.0,81.1)*(1-ease(T,81.5,81.7))
        FC('canada').draw(f,x+34*sh,y,235,T,[(-9,'shocked'),(78.45,'curious'),(80.0,'proud'),(80.85,'bored')],look=(-.8,.4) if T<80.8 else (.7*np.sin(T*20),.1),scale=outback(T,77.55,.34),talk=80.95<T<81.5)
        if T<78.7: 
            for i,(dx,dy) in enumerate(((-215,-60),(0,-205),(205,-70))): pp.pop(f,_qm(),x+dx,max(80,y+dy),105,T,77.62+i*.07,78.45,'spin',rot=10*np.sin(T*3+i))
        bubble(f,'NO THANKS!',x-250,y-5,165,T,81.12,81.66,mir=True)
    f=shake(f,imp,T); return f
@lru_cache(1)
def _qm(): return pp.qplate(220)
@lru_cache(1)
def _leaf(): return st('Maple leaf')
# ================================================================== B: the continent cracks
_cr=np.random.default_rng(12)
CR=LL([(-128,48.8),(-120,49),(-112,49),(-104,49),(-97,49),(-94.6,48.8),(-92,48.2),(-89.6,48),(-88.4,47.9),(-86.5,47.2),(-84.8,46.6),(-83.6,45.9),(-82.6,45.2),(-82.2,43.8),(-82.5,42.6),(-81.2,42.2),(-79.3,42.7),(-78.8,43.5),(-76.6,44.0),(-75,44.9),(-73,45),(-71.3,45.2),(-70.2,46.3),(-69,47.3),(-67.9,46.9),(-67.6,45.5),(-67,44.6),(-65.5,42.9),(-60,41)])
CR=np.r_[[(-9000,-700),(-3600,60)],CR,[(3900,560),(9000,900)]]
def _jag(P):
    o=[]; 
    for a,b in zip(P[:-1],P[1:]):
        d=np.hypot(*(b-a)); n=max(1,int(d/55)) if d<2500 else 24; u=np.arange(n)/n; q=a+(b-a)*u[:,None]; nn=np.array([-(b-a)[1],(b-a)[0]])/d; o.append(q+nn*_cr.normal(0,15,n)[:,None]*(u>0)[:,None])
    return np.r_[np.concatenate(o),P[-1:]]
CRJ=_jag(CR)
def crack(f,cm,T):
    th=.040*ease(T,83.28,83.95)*(1-ease(T,84.75,85.25)); d=(70*ease(T,83.28,83.9)+240*outback(T,84.0,.42,1.4))*(1-ease(T,84.72,85.2))
    if d<1: return f,0.
    P3=cm.P[:,[0,1,3]]; Pi=np.linalg.inv(P3); px=np.array([3300.,500.])
    def M(sg):
        a=th*sg; c,s=np.cos(a),np.sin(a); R_=np.array([[c,-s],[s,c]]); o=px-R_@px+np.array([-.12*d,-d*.5])*sg; return np.array([[c,-s,o[0]],[s,c,o[1]],[0,0,1.]])
    Mn,Ms=M(1.),M(-1.); far=np.array([(9000,-7000),(-9000,-7000)]); hm=lambda M_,p:np.c_[p,np.ones(len(p))]@M_.T
    def scr(M_): q=hm(M_,CRJ)[:,:2]; x,y,k=cm.project(q[:,0],q[:,1]); return np.stack([x,y],1).clip(-9000,11000)
    en,es=scr(Mn),scr(Ms); lo=es[es[:,0].argsort()]
    def half(M_,e,north):
        g=cv2.warpPerspective(f,P3@M_@Pi,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); m=np.zeros((H,W),np.uint8); Y=-4000 if north else 6000; o=np.r_[e,[(e[-1][0],Y),(e[0][0],Y)]]; cv2.fillPoly(m,[np.round(o*16).astype(np.int32)],255,cv2.LINE_AA,4); return g,m
    gn,mn=half(Mn,en,True); gs,ms=half(Ms,es,False); k=W/cm.w; dep=clamp((d+500*th)*k*.9,4,150); N=9
    out=np.empty_like(f); g=np.linspace(0,1,H)[:,None]; out[:]=(10,12,24); pp.glow(out,W/2,H/2,1500,(20,70,190),.55)
    cols=[(66,92,128),(52,74,112),(74,104,140),(40,58,92),(58,80,112),(34,48,80),(26,36,62),(20,28,50),(14,20,38)]
    for i in range(N,0,-1):
        o=dep*i/N; mm=cv2.warpAffine(mn,np.float32([[1,0,0],[0,1,o]]),(W,H),borderMode=cv2.BORDER_REPLICATE); out[mm>127]=cols[i-1]
    for g_,m in((gn,mn),(gs,ms)): a=cv2.merge([m]*3); out=cv2.add(cv2.multiply(out,255-a,scale=1/255.),cv2.multiply(g_,a,scale=1/255.))
    for e in(en,es): I=[np.round(e*16).astype(np.int32)]; cv2.polylines(out,I,False,(120,190,245),9,cv2.LINE_AA,4); cv2.polylines(out,I,False,(240,250,255),4,cv2.LINE_AA,4)
    if T<85: air.crumble(out,en[(en[:,0]>0)&(en[:,0]<W)][::3],83.35,T,(60,86,124),17,stagger=.7,floor=dep+80,seed=4)
    return out,max(hit(T,83.3,4)*.9,hit(T,84.05,5)*1.)
WAR=LL([(-73.4,44.6),(-79.0,43.0),(-71.3,46.6),(-83,42.3),(-76,44.3),(-70.4,43.6),(-75.2,45.4),(-87.5,46.5),(-68,46)])
def part2(T):
    cm=cam(T); f=old(cm); 
    x,y,_=pt(cm,DOOR)
    if T<83.35: carpet(f,cm,T)
    f=rig.mblur(f,cam,T,thr=16); f,imp=crack(f,cm,T); f=np.ascontiguousarray(f); air.clouds(f,cm,T,.26,5,part='cloud',edge=.7,a=.9)
    for i,p in enumerate(WAR):
        t0=82.27+i*.12; a,b,_=pt(cm,p); e=hit(T,t0,7)
        if e>.02: pp.glow(f,a,b,300,(70,170,255),e); air.sparks(f,a,b,t0,T,.8,seed=30+i)
        if t0<T<t0+1: air.dust(f,a,b,t0,T,.5,seed=i); imp=max(imp,hit(T,t0,9)*.35)
    q=clamp((T-83.36)/.55); h=340*pt(cm,DOOR)[2]
    if q<1: pp.draw_door(f,x,y+150*q*q,h*(1-q)**.7+1,1.,T,a=1-q*q) if q>0 else door(f,cm,T,78.2,1.,340.)
    if T>82.2: pp.pop(f,_split(),960,205,230,T,83.28,84.5,'drop',rot=-3+1.6*np.sin(T*2.6))
    return shake(f,imp,T)
@lru_cache(1)
def _split(): return pp.text('SPLIT','word',170)
# ================================================================== C: the loyalists
NYC=LL([(-74,40.8)])[0]
CROWD=[(0,1700,700),(5,1770,650),(3,1640,790),(7,1850,665),(1,1735,800),(8,1580,700),(2,1665,900),(6,1790,890),(4,1560,850)]
LAND=[path_at([(1740,760),(1760,600),(1735,420),(1700,250),(1560,90)]),path_at([(1660,800),(1600,640),(1520,470),(1420,330),(1330,200)])]
SEA=path_at([(2010,860),(2240,720),(2420,480),(2520,230),(2400,60)])
def trav(P,s): fn,L_=P; s=clamp(s,0,L_); p=fn(s); d=fn(min(L_,s+6))-fn(max(0,s-6)); return p,d/(np.hypot(*d)+1e-9)
def cart(f,cm,p,h,T,s,flip,a=1.):
    x,y,k=pt(cm,p)
    if not(-250<x<W+250 and 0<y<H+200): return
    im=st('cart'); b=5*abs(np.sin(T*9)); u=1 if flip else -1; blob(f,x,y,h*.8,h*.13,.4); ox=st('Ox'); sprite(f,ox,x-u*-1*h*.98 if 0 else x+u*h*.95,y-h*.24-4*abs(np.sin(T*8+1)),h*.62,rot=2.5*np.sin(T*8),flip=flip,a=a)
    sprite(f,im,x,y-h*.52-b,h,rot=1.6*np.sin(T*9),flip=flip,a=a)
    for o in(-.40,.40): sprite(f,st('wheel'),x+o*h,y-h*.16,h*.40,rot=np.degrees(s*k/(h*.2))*u%360,a=a)
def part3(T):
    cm=cam(T); f=old(cm,mixk=ease(T,85.6,86.6)); air.clouds(f,cm,T,.26,5,part='shadow',shadow=.3*ease(T,84.8,85.4)); f=rig.mblur(f,cam,T); imp=0.
    if T<85.3: f,_=crack(f,cm,T); f=np.ascontiguousarray(f)
    air.clouds(f,cm,T,.26,5,part='cloud',edge=.7,a=.85)
    # Britain loses its crown
    if 84.85<T<87.5:
        o=ease(T,86.9,87.4); x,y=1440+700*o*o,400; FC('britain').draw(f,x,y,280,T,[(-9,'proud'),(85.5,'shocked'),(86.05,'sad')],look=(-.6,.4),scale=outback(T,84.95,.36)); q=T-85.6
        cx,cy,cr=(x-10,y-205,-6) if q<0 else (x-10-190*q-60*q*q,min(790,y-205+1500*q*q) if q<.51 else 790-abs(np.sin((q-.51)*7.5))*130*np.exp(-2.6*(q-.51)),-6-420*q*min(1,1.1-.4*min(q,1)))
        s=outback(T,85.0,.36)*(1-ease(T,86.75,87.05)); s>.03 and sprite(f,pp.img('crown'),cx,cy,185*s,rot=cr); imp=max(imp,hit(T,86.11)*.6); air.dust(f,cx,860,86.11,T,.6,seed=3)
    bn(f,tx('BRITAIN *LOST*'),440,890,170,T,85.6,87.0,'drop',rot=-2+1.2*np.sin(T*2))
    go=89.75; L=[]
    for i,(k,x,y) in enumerate(CROWD):
        t0=86.15+i*.125; p=np.array([x,y],float); hop=26*abs(np.sin((T-87.9)*(6+.4*i)))*(87.95+.04*i<T<88.95); r=0.
        if T>go+i*.05:
            P=LAND[i%2]; s=(T-go-i*.05); s=330*s*s/(s+.35)+(120,220,20,300,60,250,0,150,40)[i]; q,d=trav(P,s); o=((i*3)%5-2)*62; w=ease(T,go+i*.05,go+.5+i*.05); p=p*(1-w)+(q+np.array([-d[1],d[0]])*o)*w; hop=30*abs(np.sin(T*(8+.7*i)+i)); r=5*np.sin(T*(8+.7*i)+i)
        L.append((p[1],i,k,p,t0,hop,r))
    a1=91.8
    for _,i,k,p,t0,hop,r in sorted(L,key=lambda q:q[0]):
        if i in(1,4) and T>89.15:  # carts ahead of them
            s=T-go; s=330*s*s/(s+.35) if s>0 else 0; q,d=trav(LAND[i%2],s+150); 
            sc=outback(T,89.2+.12*(i==4),.3)*(1-ease(T,a1-.3,a1)); 
            if sc>.03: cart(f,cm,q,200*sc,T,s,d[0]>.15)
        x=person(f,cm,k,p,215 if T<91 else mix(215,150,ease(T,91,91.8)),T,t0,a1-.4+.03*i,hop,r)
        if x and T>89.2+.04*i: z=outback(T,89.23+.04*i,.28)*(1-ease(T,a1-.4,a1-.2)); z>.03 and sprite(f,st('trunk'),x[0]+66,x[1]-hop-46,92*z,rot=8*np.sin(T*9+i))
    for j in range(2):  # ships
        t0=88.95+.25*j; sc=outback(T,t0,.34)*(1-ease(T,91.6,91.9))
        if sc>.03:
            s=max(0,T-t0-.2); q,d=trav(SEA,390*s*s/(s+.7)-j*190+190); x,y,_=pt(cm,q); x+=j*0; blob(f,x,y+8,150*sc,24,.35); sprite(f,st('ship'),x,y-100-6*np.sin(T*3+j),270*sc,rot=4*np.sin(T*2.3+j*2),flip=d[0]<-.1)
    bn(f,tx('TENS OF *THOUSANDS*'),440,110,140,T,87.05,88.4,'slide',rot=-1.5+1.2*np.sin(T*2)); bn(f,tx('THE *LOYALISTS*'),420,110,150,T,88.5,91.6,'swing',rot=1.5+1.2*np.sin(T*2))
    # the king's crown: shines, then rolls after them
    if 88.45<T<92.2:
        s=max(0,T-90.0); q,d=trav(LAND[0],330*s*s/(s+.6)-60); rx,ry,_=pt(cm,q+np.array([60,90])); w=ease(T,89.7,90.2); bx=mix(1290,rx,w); by=mix(250,ry-70,w)-110*abs(np.sin(s*6))*(s>0)*np.exp(-s*.6)
        if w<1: air.rays(f,1290,250,T,air.GOLD,.75*ease(T,88.6,88.8)*(1-w),r=520,inner=50)
        sc=outback(T,88.6,.34)*(1-ease(T,91.6,91.9)); sc>.03 and sprite(f,pp.img('crown'),bx,by,mix(230,170,w)*sc,rot=400*s+5*np.sin(T*2)*(1-w))
        if s>0 and int(T*3)!=0: z=(T*2.6)%1; air.dust(f,bx-30,by+80,T-z*.7,T,.22,a=.7,seed=int(T*2.6)); 
    return shake(f,imp,T)
# ================================================================== D: two countries, two ideas
def h_us(T): return 230*spring(T,92.55,1.5,5.)*(1-ease(T,108.75,109.4)) if T<100 else 230*(1-ease(T,108.75,109.4))
def h_ca(T): return 230*spring(T,95.98,1.5,5.)*(1-ease(T,108.3,109.0)) if T<104 else 230*(1-ease(T,108.3,109.0))
CIT=[(0,800,1720),(7,1060,1620),(1,1520,1230),(3,1640,900)]
LOY=[(3,1480,150),(1,1650,-20),(8,1980,-60),(2,2100,60),(6,1560,260)]
HOMES=[(1690,560),(1880,480),(1960,330)]
def part4(T):
    cm=cam(T); hu,hc=h_us(T),h_ca(T); f=old(cm,mixk=1.,br=.62*(1-ease(T,95.9,96.1)) if T<108.9 else .62*ease(T,108.9,109.1),a=.62); air.clouds(f,cm,T,.26,5,part='shadow',shadow=.3); imp=0.
    if hc>4: slab(f,cm,'bna_1812',hc,RED,RED_S)
    if hu>4: slab(f,cm,'s1_us1783',hu,USA,USA_S)
    f=rig.mblur(f,cam,T); air.clouds(f,cm,T,.26,5,part='cloud',edge=.7,a=.85); imp=max(hit(T,92.65)*.7,hit(T,96.05)*.7,hit(T,94.42)*.6)
    if T<95.3:
        for i,(k,x,y) in enumerate(CIT): person(f,cm,k,(x,y),215,T,93.55+i*.09,94.98+i*.03,34*abs(np.sin(T*(5+i)))*(T>94.4),6*np.sin(T*(5+i))*(T>94.4),z=hu)
        k=clamp((T-94.12)/.2); lean=np.sin(np.pi*k)*22; ux,uy,_=pt(cm,(1080,1120),hu); FC('usa1812').draw(f,ux-190+lean*3,uy-40,250,T,[(-9,'curious'),(93.2,'marching'),(94.3,'proud')],look=(.8,-.4),scale=outback(T,92.7,.34)*(1-ease(T,94.95,95.2)),talk=93.0<T<94)
    # the crown is kicked over the border
    cA,cB=np.array([1230.,1090.]),np.array([1800.,70.]); k=clamp((T-94.36)/1.55); p=cA+(cB-cA)*k; z=mix(hu,max(hc,0),k)+95+430*np.sin(np.pi*k)
    if 92.0<T<99.0:
        q=max(0,T-95.91); z+=150*abs(np.sin(q*7.5))*np.exp(-3.2*q)*(q>0); x,y,_=pt(cm,p,z); rot=720*k+(8*np.sin(T*2.2) if k<=0 or k>=1 else 0); x0,y0,_=pt(cm,p,mix(hu,hc,k)); s=outback(T,92.1,.3)*(1-ease(T,98.75,98.98))
        blob(f,x0,y0,85,20,.4*s); 
        if T>98.2: air.rays(f,x,y,T,air.GOLD,.8*ease(T,98.3,98.6)*(1-ease(T,98.75,98.98)),r=560,inner=60)
        if 0<k<1:
            for i in range(6):
                kk=k-.03*(i+1)
                if kk>0: q_=cA+(cB-cA)*kk; a,b,_=pt(cm,q_,mix(hu,hc,kk)+95+430*np.sin(np.pi*kk)); air.ring(f,a,b,22-3*i,(110,215,255),7,.55*(1-i/6))
        s>.03 and sprite(f,pp.img('crown'),x,y,185*s*(1+.25*np.sin(np.pi*k)),rot=rot); 
        if 94.36<T<95: air.sparks(f,*pt(cm,cA,hu+90)[:2],94.36,T,1.2,seed=3); burst(f,*pt(cm,cA,hu+90)[:2],T,94.36)
        air.dust(f,x0,y0,95.95,T,.8,seed=9) if T>95.95 else None
    bn(f,tx('THREW THE KING *OUT*'),1400,890,150,T,94.05,95.35,'slide',rot=2+1.2*np.sin(T*2))
    # who lost everything
    if 95.6<T<99.0:
        for i,(x,y) in enumerate(HOMES):
            t0=97.36+i*.17; u=clamp((T-t0)/.45); a_=1-u; X,Y,_=pt(cm,(x,y),hu); s=outback(T,96.1+i*.09,.3)
            if s>.03 and a_>0: blob(f,X,Y,80*s,18,.4*a_); im=st('house'); im=im if u<=0 else _grey('house'); sprite(f,im,X,Y-66,165*s,rot=26*u*(1 if i%2 else -1),a=a_,squash=1-.35*u)
            air.dust(f,X,Y,t0,T,.55,seed=i)
        for i,(k,x,y) in enumerate(LOY): person(f,cm,k,(x,y),205,T,96.35+i*.11,98.72+i*.02,0,-4*ease(T,97.4,97.8)*(-1)**i,z=hc)
    bn(f,tx('LOST *EVERYTHING*'),430,890,165,T,97.4,98.7,'drop',rot=-2+1.2*np.sin(T*2))
    # face to face
    if T>98.9: imp=max(imp,face(f,cm,T,hu,hc))
    return shake(f,imp,T)
@lru_cache(4)
def _grey(n): im=st(n).copy(); g=cv2.cvtColor(im[...,:3],cv2.COLOR_BGR2GRAY)[...,None]; im[...,:3]=np.clip(g*.8+30,0,255).astype(np.uint8); return im
def face(f,cm,T,hu,hc):
    imp=0.; op=ease(T,102.7,103.4); ou=ease(T,106.4,106.9); oc=ease(T,105.3,105.7)
    ux,uy=mix(430,400,op)-0,mix(700,690,op); cx,cy=mix(1490,1530,op)+800*oc*oc,mix(410,430,op)
    FC('usa1812').draw(f,ux-760*ou*ou,uy,270,T,[(-9,'proud'),(100.0,'wave'),(101.2,'curious'),(102.95,'marching'),(104.3,'confident'),(105.6,'proud')],look=(.8,-.5) if T<102.9 else (-.8,0),scale=outback(T,98.98,.36),talk=100.15<T<101)
    if T<105.75: FC('canada').draw(f,cx,cy,270,T,[(-9,'confident'),(100.3,'wave'),(101.4,'curious'),(102.95,'bored'),(104.3,'proud')],look=(-.8,.5) if T<102.9 else (.8,0),scale=outback(T,99.1,.36),talk=100.5<T<101.2)
    bn(f,tx('SAME *LAND*'),740,120,150,T,99.24,100.12,'drop',rot=-2+1.2*np.sin(T*2.2)); bn(f,tx('SAME *LANGUAGE*'),740,120,150,T,100.2,101.24,'slide',rot=2+1.2*np.sin(T*2.2)); bn(f,tx('SAME *ANCESTORS*'),740,120,150,T,101.32,102.6,'swing',rot=-1.5+1.2*np.sin(T*2.2))
    if 99.2<T<100.3:  # one glowing coast around both
        a=ease(T,99.25,99.5)*(1-ease(T,100.0,100.25)); 
        for n,z in(('s1_us1783',hu),('bna_1812',hc)): L=[np.stack(cm.project(r[:,0],r[:,1],z)[:2],1) for r in poly(n,8.,holes=False)[:4]]; air.glow_path(f,L,(190,240,255),3,a*.7,grow=ease(T,99.25,99.8),t=T)
    bubble(f,'HELLO!',ux+175,uy-90,170,T,100.24,101.3); bubble(f,'HELLO!',cx-250,cy-10,170,T,100.5,101.36,mir=True)
    if 101.3<T<102.75:  # the same old couple in a frame, with a ribbon to each of them
        s=1-ease(T,102.5,102.7); g=ease(T,101.6,101.95)*s; X,Y=960,560
        if g>0: pp.ribbon(f,(X-120,Y+40),(ux+215,uy-20),T,g,30,.2,(40,190,250)); pp.ribbon(f,(X+120,Y-20),(cx-215,cy+40),T+1,g,30,.2)
        pp.pop(f,_frame(),X,Y,380,T,101.38,102.55,'spin',rot=3*np.sin(T*2)); 
        z=outback(T,101.55,.3)*s
        if z>.03: folk(f,4,X-56,Y+116,190,T,z); folk(f,5,X+56,Y+116,190,T+1,z)
    if T>103.0:
        z=hit(T,103.76,8); imp=max(imp,z*.9 if T>103.74 else 0); pp.pop(f,_opp(),740,170,220,T,103.58,104.95,'drop',rot=-3+1.5*np.sin(T*2))
        if 103.05<T<105.3: # a bolt of light between them
            a=ease(T,103.05,103.3)*(1-ease(T,105.0,105.3)); r=np.random.default_rng(int(T*24)); P0,P1=np.array([1180.,300.]),np.array([740.,900.]); u=np.linspace(0,1,12); q=P0+(P1-P0)*u[:,None]+r.normal(0,26,(12,2))*np.sin(np.pi*u)[:,None]; air.glow_path(f,q,(150,220,255),8,a,closed=False)
        # ideas
        o=ease(T,105.35,106.7); bx,by=mix(ux+275,960,o),mix(uy-190,520,o); bh=mix(210,430,o)*(1+.05*np.sin(T*5)); s=outback(T,104.3,.34)*(1-ease(T,108.95,109.3))
        if s>.03:
            pp.glow(f,bx,by,bh*1.5,(70,200,255),.55*s*(1+.25*np.sin(T*7))); 
            if T>106.6: air.rays(f,bx,by,T,air.GOLD,.55*ease(T,106.6,108.4)*s,r=1100,inner=120)
            sprite(f,st('Light bulb'),bx,by,bh*s,rot=5*np.sin(T*2.4))
        s2=outback(T,104.42,.34)*(1-ease(T,105.3,105.6))
        if s2>.03: X,Y=cx-265,cy+190; pp.glow(f,X,Y,260,(70,90,255),.4*s2); sprite(f,_redbulb(),X,Y,200*s2,rot=-5*np.sin(T*2.1))
        # luck
        for i,(t0,x,y,h) in enumerate(((107.16,560,430,230),(107.88,1370,410,280),(108.36,960,540,560))):
            if T>t0-.05:
                pp.pop(f,st('Four leaf clover'),x,y,h,T,t0,109.0,'spin',rot=9*np.sin(T*2+i)); air.sparks(f,x,y,t0+.1,T,.8+.5*i,(120,240,160) if i<2 else air.GOLD,seed=i); burst(f,x,y,T,t0+.08,220+140*i,(150,250,190)); imp=max(imp,hit(T,t0+.1)*(.3+.3*i))
        pp.pop(f,_lucky(),960,880,190,T,108.38,109.05,'drop',rot=-2)
        if T>108.35: conf(f,T,108.38)
    return imp
@lru_cache(1)
def _opp(): return pp.text('OPPOSITE','word',150)
@lru_cache(1)
def _lucky(): return pp.text('LUCKY!','word',150)
@lru_cache(1)
def _redbulb(): im=st('Light bulb').copy(); c=im[...,:3].astype(np.float32); y=(c[...,2]-c[...,0]>70); r=c.copy(); r[...,0]=c[...,0]*.7+20; r[...,1]=c[...,1]*.42; im[...,:3]=np.where(y[...,None],r,c).clip(0,255).astype(np.uint8); return im
@lru_cache(1)
def _frame():
    from artkit import paint,finish,P
    return finish(paint([P('M0,0 H380 V400 H0Z M44,44 V356 H336 V44Z','#c08a35','#5a3710',5,'fill-rule="evenodd"'),(P('M48,48 H332 V352 H48Z','#ecdcb4','#5a3710',4),dict(bevel=0,sh=0))][::-1],380,400,1.4),outline=9)
def conf(f,T,t0):
    q=T-t0
    if not 0<q<1.6: return
    r=np.random.default_rng(5)
    for i in range(70):
        a=r.uniform(0,6.28); v=r.uniform(500,1500); x=960+np.cos(a)*v*(1-np.exp(-2.2*q))/2.2*1.6; y=540+np.sin(a)*v*(1-np.exp(-2.2*q))/2.2+420*q*q; c=((60,200,255),(120,230,140),(245,250,255),(60,60,235))[i%4]; w=16*r.uniform(.7,1.3); an=r.uniform(0,6)+q*9; h=9*abs(np.cos(q*8+i))+2; b=cv2.boxPoints(((x*16,y*16),(w*16,h*16),np.degrees(an))); cv2.fillPoly(f,[b.astype(np.int32)],c,cv2.LINE_AA,4)
# ================================================================== E: Louisiana
_lx=np.concatenate(poly('s1_louis',8.,holes=False)); LX0,LX1=float(_lx[:,0].min()),float(_lx[:,0].max())
@lru_cache(1)
def _lext():
    r=poly('s1_louis',3.,holes=False)[0]; q=np.r_[r,r[:1]]; xs=np.linspace(LX0,LX1,90); lo,hi=[],[]
    for x in xs:
        a,b=q[:-1],q[1:]; m=(a[:,0]-x)*(b[:,0]-x)<=0; m&=a[:,0]!=b[:,0]; y=a[m,1]+(x-a[m,0])/(b[m,0]-a[m,0])*(b[m,1]-a[m,1]); lo.append(y.min() if len(y) else 900); hi.append(y.max() if len(y) else 900)
    return xs,np.array(lo),np.array(hi)
def h_l(T): return 200*spring(T,116.1,1.5,5.)*(1-ease(T,117.2,118.0)) if T>116.1 else 0.
def part5(T):
    cm=cam(T); f=today(cm,T); h=h_l(T); g=ease(T,113.95,115.6); a=.66*(1-ease(T,118.0,118.9)); air.clouds(f,cm,T,.26,7,part='shadow',shadow=.3); imp=0.
    if h<4: colour.tint(f,cm,'s1_us1783',USA,a,.6,.9*a)
    if 109.9<T<114.2:   # what was waiting
        q=ease(T,109.9,110.6)*(1-ease(T,113.8,114.2)); pu=.5+.5*np.sin((T-110)*6.3); colour.tint(f,cm,'s1_louis',(235,240,250) if T>112.8 else (150,235,255),(.16+.12*pu)*q+.28*ease(T,112.9,113.3)*q,.4,.9*q)
    if g>0 and h<4:
        if g>=1: colour.tint(f,cm,'s1_louis',USA,a,.6,.9*a)
        else:
            x=LX1+30-(LX1-LX0+60)*g; n=f.copy(); colour.tint(n,cm,'s1_louis',USA,.9,.6,1.); X,Y,_=cm.project(np.array([x,x,9000,9000]),np.array([-2500,4000,4000,-2500])); m=np.zeros((H,W),np.uint8); p=np.stack([X,Y],1); cv2.fillPoly(m,[np.round(p.clip(-60000,60000)*16).astype(np.int32)],255,cv2.LINE_AA,4); f=np.where(m[...,None]>127,n,f)
            xs,lo,hi=_lext(); y0,y1=np.interp(x,xs,lo)-30,np.interp(x,xs,hi)+30; r=(26+74*(1-g)); A0=pt(cm,(x,y0),r); B0=pt(cm,(x,y1),r); k=W/cm.w; I=lambda q,d=0:(int(q[0]*16),int((q[1]+d)*16))
            cv2.line(f,I(A0,r*k*1.1+8),I(B0,r*k*1.1+8),(30,44,40),int(2*r*k),cv2.LINE_AA,4)
            for ww,c,d in((2*r*k+12,(250,253,255),0),(2*r*k,(10,130,205),0),(1.35*r*k,(24,190,250),-.12*r*k),(.4*r*k,(170,240,255),-.3*r*k)): cv2.line(f,I(A0,d),I(B0,d),c,max(2,int(ww)),cv2.LINE_AA,4)
            for e in(A0,B0): [cv2.circle(f,I(e),int(q*r*k*16),c,-1,cv2.LINE_AA,4) for q,c in((1.,(250,253,255)),(.85,(10,130,205)),(.55,(120,225,255)),(.3,(10,120,195)))]
            for i in range(3): z=(T*3+i/3)%1; e=pt(cm,(x,mix(y0,y1,.2+.3*i))); air.dust(f,e[0]-30,e[1]+20,T-z*.7,T,.3,a=.7,seed=i)
    elif h>=4: slab(f,cm,'s1_us1783',h,USA,USA_S); slab(f,cm,'s1_louis',h,(20,214,255),USA_S)
    if 117.4<T: network(f,cm,T,4800*ease(T,118.95,122.) if T<118.95 else 60+5000*ease(T,118.95,121.9)) if T>118.9 else None
    f=rig.mblur(f,cam,T); air.clouds(f,cm,T,.26,7,part='cloud',edge=.7,a=.9)
    imp=max(hit(T,116.22)*.9,hit(T,112.4)*.5)
    if 109.9<T<112.0:
        x,y,_=pt(cm,(-300,1000)); air.light_bloom(f,x,y,.5*ease(T,110.1,110.7)*(1-ease(T,111.4,111.9)),.9,T)
        for i,p in enumerate(((-900,560),(-200,900),(180,1500),(-520,1250),(330,620))): X,Y,_=pt(cm,p); s=170; (120<Y<1000) and pp.pop(f,_qm(),X,Y-80+10*np.sin(T*3+i),s,T,110.3+i*.12,111.55+i*.04,'spin',rot=9*np.sin(T*2.5+i))
    if T<114.0 and T>111.5: k=ease(T,113.55,113.9); imp=max(imp,pp.year_reel(f,1803,T,112.4,360,200-430*k*k,225,roll=.75)); air.dust(f,360,315,112.4,T,.62,seed=4)
    if 112.9<T<116.1:
        o=ease(T,115.75,116.05); FC('usa1812').draw(f,1560+700*o*o,640,250,T,[(-9,'confident'),(113.9,'wave'),(114.8,'proud')],look=(-.8,.1),scale=outback(T,113.0,.34),talk=113.1<T<113.9)
        FC('france').draw(f,360-700*o*o,650,250,T,[(-9,'confident'),(114.0,'shocked'),(114.6,'wave'),(115.4,'proud')],look=(.8,0),scale=outback(T,113.2,.34)); pp.pop(f,lab('FRANCE',70,2),360,850,95,T,115.02,115.75,'swing',rot=1.5*np.sin(T*2))
        # money goes one way
        for i in range(9):
            t0=114.15+i*.09; q=(T-t0)/.6
            if 0<q<1: sprite(f,pp.img('coin'),mix(1400,520,q),mix(600,620,q)-330*np.sin(np.pi*q),105,rot=500*q)
        pp.pop(f,st('tag'),960,200,185,T,113.94,115.75,'swing',rot=-4+3*np.sin(T*3),anchor=(.5,.5)); imp=max(imp,hit(T,114.05)*.3)
    pp.pop(f,_x2(),1000,240,250,T,116.12,117.3,'drop',rot=-3+1.5*np.sin(T*2)); 
    if 117.5<T<119.2: o=ease(T,118.85,119.15); FC('usa1812').draw(f,330-700*o*o,800,230,T,[(-9,'curious'),(118.7,'shocked')],look=(.8,-.2),scale=outback(T,117.55,.34))
    if 118.6<T<120.3: x,y,_=pt(cm,(620,2235)); burst(f,x,y,T,119.17,420,(255,240,190)); burst(f,x,y,T,119.4,420,(255,240,190))
    pp.pop(f,_riv(),960,215,215,T,119.12,120.0,'drop',rot=-2+1.5*np.sin(T*2)); bn(f,tx('THE *MISSISSIPPI*'),1400,860,160,T,120.1,121.5,'slide',rot=2+1.2*np.sin(T*2))
    return shake(f,imp,T)
@lru_cache(1)
def _x2(): return pp.text('ALMOST x2','word',160)
@lru_cache(1)
def _riv(): return pp.text('A RIVER','word',160)
# ================================================================== F: the basin
def h_b(T): return 210*spring(T,121.95,1.4,4.6)*(1-ease(T,123.75,124.5)) if T>121.95 else 0.
GR=[(x+60*((i*7+j*3)%5-2)/2,y+50*((i*5+j)%5-2)/2) for j,y in enumerate(range(480,2000,170)) for i,x in enumerate(range(-900,900,190))]
def part6(T):
    cm=cam(T); f=today(cm,T); h=h_b(T); imp=hit(T,122.13)*.7; b=ease(T,121.5,121.9)*(1-ease(T,124.3,125.2)); air.clouds(f,cm,T,.26,7,part='shadow',shadow=.3*(1-ease(T,128.2,128.8)))
    if T<124.7: q=ease(T,122.9,123.4)*(1-ease(T,124.2,124.6)); colour.tint(f,cm,'usa_lower48',(170,215,235),.30*q,.5,.95*q)
    if T>124.6 and T<128.8: fe=ease(T,125.5,126.0)*(1-ease(T,127.9,128.6)); colour.tint(f,cm,'s1_basin',(60,200,110),.30*fe,.5,0)
    if h>4: slab(f,cm,'s1_basin',h,(215,150,40),(150,86,20))
    elif b>0: colour.tint(f,cm,'s1_basin',(215,150,40),.62*b,.6,.8*b)
    network(f,cm,T,6000,h,1-.66*ease(T,128.3,128.85),False); f=rig.mblur(f,cam,T); air.clouds(f,cm,T,.26,7,part='cloud',edge=.7,a=.9*(1-ease(T,128.2,128.8)))
    pp.pop(f,_pc(),1010,230,270,T,122.06,123.45,'drop',rot=-3+1.5*np.sin(T*2)); bn(f,tx('OF THE *LOWER 48*'),1010,190,165,T,123.5,124.5,'slide',rot=1.5+1.2*np.sin(T*2))
    if T<122.2: bn(f,tx('THE *MISSISSIPPI*'),1400,860,160,T,120.1,121.5,'slide',rot=2+1.2*np.sin(T*2))
    # flat
    if 124.5<T<125.9:
        q=ease(T,124.62,125.5); Y=mix(-140,1190,q); r=150; pa=np.zeros((H//4,W//4),np.uint8); y1=int(clamp(Y/4,0,H//4)); pa[:y1,56:-56]=110; pa=cv2.resize(cv2.GaussianBlur(pa,(0,0),5),(W,H)); pa=cv2.convertScaleAbs(pa,alpha=float(1-ease(T,125.45,125.85))); cv2.add(f,cv2.merge([cv2.convertScaleAbs(pa,alpha=c) for c in(.12,.30,.28)]),dst=f)
        blob(f,960,Y+70,1000,50,.45); im=_roll(int((T*2.2%1)*12)); sprite(f,im,960+20*np.sin(T*9),Y,330,rot=1.2*np.sin(T*7))
    pp.pop(f,_flat(),960,330,260,T,124.86,125.55,'drop',rot=1.5*np.sin(T*2))
    # fertile
    if 125.4<T<128.9:
        for i,p in sorted(enumerate(GR),key=lambda q:q[1][1]):
            t0=125.58+.45*np.hypot(p[0]+20,p[1]-860)/900+.02*(i%5); s=outback(T,t0,.32,2.6)*(1-ease(T,127.6+.01*i,127.9+.01*i)); x,y,_=pt(cm,p)
            if s>.03 and -80<x<W+80 and 60<y<H+130: hh=(165,185,150)[i%3]; sprite(f,st('sheaf') if i%4 else st('Ear of corn'),x,y,hh*s,rot=6*np.sin(T*2.6+i*.9),anchor=(.5,.95))
    pp.pop(f,_fert(),960,230,240,T,125.68,126.4,'swing',rot=-2+1.5*np.sin(T*2))
    # boats deep into the heart
    if 126.2<T<129.0:
        for j in range(4):
            t0=126.35+j*.1; s=RL*.84+j*190-1060*ease(T,126.4,128.5); p=rp(s) if s>560 else None
            sc=outback(T,t0,.3)*(1-ease(T,128.55,128.8))
            if sc<.03 or p is None: continue
            x,y,_=pt(cm,p); d=rp(s-10)-p; blob(f,x,y,85*sc,16,.35); sprite(f,st('boat1'),x,y-48-5*abs(np.sin(T*5+j)),170*sc,rot=3*np.sin(T*4+j),flip=d[0]>0)
        x,y,_=pt(cm,(505,1200)); be=abs(np.sin((T-128.1)*5.2))**6*(T>128.1); s=outback(T,127.85,.34)*(1-ease(T,128.5,128.78)); 
        if s>.03: pp.glow(f,x,y-60,420,(120,80,255),.55*s*(.6+.6*be)); sprite(f,st('Red heart'),x,y-60,260*s*(1+.16*be)); burst(f,x,y-60,T,128.12,380,(170,150,255))
    return shake(f,imp,T)
@lru_cache(1)
def _pc(): return pp.text('40%','word',190)
@lru_cache(1)
def _flat(): return pp.text('FLAT','word',170)
@lru_cache(1)
def _fert(): return pp.text('FERTILE','word',160)
@lru_cache(12)
def _roll(k):
    im=st('rollpin').copy(); h,w=im.shape[:2]; r=np.random.default_rng(2); c=im[...,:3].astype(np.float32); yy=np.arange(h); th=np.arcsin(np.clip((yy-h/2)/(h*.36),-1,1)); q=np.zeros((h,w),np.float32)
    for _ in range(26): a,x0,l=r.uniform(0,6.28),r.uniform(.14,.8)*w,r.uniform(40,170); d=(th+k/12*6.283-a+np.pi)%(2*np.pi)-np.pi; q[:,int(x0):int(x0+l)]+=np.exp(-(d/.07)**2)[:,None]
    m=(c[...,2]>c[...,0]+40)&(c.min(-1)<235); im[...,:3]=np.where(m[...,None],c*(1-.35*np.clip(q,0,1))[...,None],c).astype(np.uint8); return im
# ================================================================== G: the wheat boat, one long ride
_r=np.random.default_rng(8); TREES=[]
for _i in range(330):
    _s=_r.uniform(-60,RL-120); _p=rp(max(0,_s)); _d=rp(max(0,_s)+9)-_p; _d/=np.hypot(*_d); _o=_r.choice([-1,1])*(34+300*_r.random()**1.5); _q=_p+np.array([-_d[1],_d[0]])*_o
    if np.hypot(*(RTE[::4]-_q).T).min()>46 and np.hypot(*(_q-RTE[0]))>95: TREES.append((_q[0],_q[1],_r.random(),'Evergreen tree' if _r.random()<.3 else 'Deciduous tree'))
CITY=[('LOUISVILLE',-85.76,38.25,170,-1),('MEMPHIS',-90.05,35.15,870,1),('NEW ORLEANS',-90.1,30.0,1790,1)]
def bankpt(s,o): p=rp(s); d=rp(s+9)-p; d/=np.hypot(*d); return p+np.array([-d[1],d[0]])*o
DOCK=RTE[0]
def part7(T):
    cm=cam(T); f=today(cm,T); push=ease(T,136.5,137.0)*(1-ease(T,137.5,137.9)); air.clouds(f,cm,T,.16,7,part='shadow',shadow=.28*ease(T,128.85,129.5)); network(f,cm,T,6000,0,.34,False); ribbon(f,cm,T,ease(T,128.85,129.35),push); f=rig.mblur(f,cam,T,thr=15)
    if T>136.6: # ripples in the Gulf
        m=cv2.bitwise_not(landmask(cm)); air.wave_rings(f,cm,700,2420,T,900,4,a=ease(T,136.9,137.8),sea_mask=m)
    s=bs(T); imp=0.; L=[]; add=lambda y,fn:L.append((y,fn)); ta=T>131.3
    for x,y,r,n in TREES:
        X,Y,k=cm.project(x,y); X,Y,k=float(X),float(Y),float(k)
        if k<=.55 or not(-60<X<W+60 and 0<Y<H+110): continue
        sc=outback(T,128.87+.6*r,.35)*(1-ease(cm.w,1300,1800)); hh=(38+16*r)*k
        if sc>.03 and hh>14: add(Y,lambda X=X,Y=Y,hh=hh,sc=sc,n=n,r=r:sprite(f,st(n),X,Y,min(150,hh)*sc,rot=2*np.sin(T*1.7+r*9),anchor=(.5,.95)))
    for n,lo,la,cs,sd in CITY:
        p=bankpt(cs,135*sd); X,Y,k=pt(cm,p); t0=float(T-1) if k>0 else 0
        if s>cs-560 and T>131.7 and (n!='NEW ORLEANS' or T>136.75) and k>0 and -100<X<W+100 and 170<Y<H+60:
            q=ease(s,cs-560,cs-400)*(1-ease(cm.w,1500,2100))*(1-ease(T,137.3,137.5))
            if q>.03: add(Y,lambda X=X,Y=Y,q=q:[sprite(f,st('house'),X+dx,Y+dy,hh*q,anchor=(.5,.93)) for dx,dy,hh in((-66,-14,120),(70,-8,112),(0,10,148))]); add(Y+400,lambda X=X,Y=Y,q=q,n=n:q>.5 and sprite(f,lab(n,70,0),clamp(X,250,W-250),max(70,Y-190),88*q,rot=1.5*np.sin(T*2)))
    # no roads, no railways
    for txt,icon,cs,sd,t0 in(('NO ROADS','cartx',980,-1,133.98),('NO RAILWAYS','Locomotive',1330,1,134.92)):
        if t0-.55<T<t0+1.0:
            X,Y=(430,470) if sd<0 else (1490,430); dy=260*(T-t0)*.35; o=ease(T,t0+.72,t0+.95); X+=(-900 if sd<0 else 900)*o*o; z=outback(T,t0-.5,.32)
            def go(X=X,Y=Y+dy,z=z,icon=icon,txt=txt,t0=t0,sd=sd):
                blob(f,X,Y+110,170*z,30,.4)
                if icon=='cartx': sprite(f,st('cart2'),X,Y,240*z,rot=2*np.sin(T*5)); [sprite(f,st('wheel'),X+u,Y+78,100*z,rot=T*200) for u in(-92,92)]
                else: sprite(f,st(icon),X,Y,260*z,rot=2*np.sin(T*6))
                if T>t0-.13: pp.draw_stamp(f,pp.img('red_x'),X,Y,300,T,t0-.13)
                bn(f,tx(txt),X,Y+185,115,T,t0-.1,None,'drop')
            add(9000,go); imp=max(imp,hit(T,t0)*.4)
    # the boat
    p=rp(s); X,Y,k=pt(cm,p); X2,Y2,_=pt(cm,rp(s+14)); bh=clamp(150*k,250,330)*(1-.45*ease(T,137.7,138.9)); sc=outback(T,129.0,.34); rock=2.5*np.sin(T*2.7)+(3*np.sin(T*7) if push else 0); lo='boat0' if T<130.97 else 'boatw' if T<131.42 else 'boat1'; fl=ta and X2-X>6
    dip=10*hit(T,131.0,8)+10*hit(T,131.44,8)
    def boat():
        blob(f,X,Y+6,bh*.72*sc,bh*.12*sc,.38)
        if ta:
            for sd in(-1,1):  # V of foam behind the hull
                for a0 in(0,55): q=np.array([bankpt(max(0,s-8-a0-u*52),sd*(7+(a0+u*52)*.17)) for u in np.linspace(0,1,5)]); lines(f,cm,q,(255,247,228),(5-a0*.035)*max(.6,k*.8))
        if push>0: a,b,_=pt(cm,rp(max(0,s-46))); sprite(f,st('Water wave'),a,b-60,190*push,rot=5*np.sin(T*6),flip=X2<X)
        sprite(f,st(lo),X,Y-bh*.30+dip-5*abs(np.sin(T*3)),bh*sc,rot=rock,flip=fl)
    add(Y+30,boat)
    for _,fn in sorted(L,key=lambda q:q[0]): fn()
    # loading
    if T<131.5:
        fx,fy,_=pt(cm,DOCK+np.array([96,52])); 
        if T<131.05: hop=18*abs(np.sin(T*10))*(130.0<T<131.0); z=outback(T,128.9,.34); blob(f,fx,fy,62*z,16,.4); sprite(f,st('farmer'),fx,fy-hop,330*z,rot=3*np.sin(T*3)+5*np.sin(T*10)*(130<T<131),anchor=(.5,.95))
        else: q=clamp((T-131.05)/.37); sprite(f,st('farmer'),mix(fx,X,q),mix(fy,Y-40,q)-260*np.sin(np.pi*q),mix(330,205,q),rot=-14*np.sin(np.pi*q),anchor=(.5,.95))
        for i in range(5):
            t0=130.02+i*.15; q=clamp((T-t0)/.42); a,b=fx+130+(i%3)*78,fy+8-(i//3)*95; z=outback(T,129.35+i*.08,.3)
            if z>.03 and T<131.0: x_,y_=mix(a,X+48+20*(i%3),q),mix(b,Y-60,q)-280*np.sin(np.pi*q); q<=0 and blob(f,a,b,50*z,12,.35); sprite(f,st('sheaf'),x_,y_,mix(175,105,q)*z,rot=-360*q+3*np.sin(T*3+i),anchor=(.5,.95) if q<=0 else (.5,.7)) if q<1 else None
        ox,oy,_=pt(cm,(1060,1050)); pp.pop(f,lab('OHIO',90,0),1500,220,130,T,129.36,131.2,'drop',rot=-2+1.5*np.sin(T*2)); bn(f,tx('*WHEAT*'),430,210,170,T,130.42,131.4,'swing',rot=2+1.4*np.sin(T*2))
    if T>131.4: air.sparks(f,X,Y,131.44,T,.7,(255,235,190),20,seed=4)
    bn(f,tx('ALL THE WAY *TO THE SEA*'),960,170,150,T,132.18,133.4,'slide',rot=-1.5+1.2*np.sin(T*2)); pp.pop(f,_water(),960,200,220,T,135.98,136.72,'swing',rot=-2+1.5*np.sin(T*2)); air.clouds(f,cm,T,.16,7,part='cloud',edge=1.,a=.7*ease(T,128.85,129.5))
    if T>136.9: # sails waiting at sea
        for i,(x,y,sd) in enumerate(((980,2560,0),(420,2560,1),(760,2790,1))):
            a,b,kk=pt(cm,(x+25*(T-138),y)); z=outback(T,137.05+i*.16,.34)
            if kk>0 and z>.03: sprite(f,st('Sailboat') if i==1 else st('ship2'),a,b-60,(200,150,180)[i]*z,rot=4*np.sin(T*2+i),flip=bool(sd))
    if T>137.4: air.sparks(f,500,790,137.7,T,1.6,seed=8); imp=max(imp,pp.draw_stamp(f,_free(),500,790,320,T,137.57,rot=2*np.sin(T*2.4))); T>137.7 and conf(f,T,137.7)
    return shake(f,imp,T)
@lru_cache(1)
def _water(): return pp.text('JUST WATER','word',150)
@lru_cache(1)
def _free(): return pp.stamp('FREE!',300,('#35b35a','#14703a'))
# ================================================================== 
def _sep(T): return part1(T) if T<82.25 else part2(T) if T<84.8 else part3(T) if T<92.0 else part4(T)
def render(T):
    if T<110.1:
        f=_sep(T); colour.grade(f,'sepia'); air.vignette(f,.55); air.film_dust(f,T,.45)
        if T<=109.42: return f
        g=part5(T); colour.grade(g,'today'); air.vignette(g,.5); return air.map_wipe(f,g,clamp((T-109.42)/.68),origin=(960.,560.))
    f=part5(T) if T<121.5 else part6(T) if T<128.85 else part7(T); colour.grade(f,'today'); air.vignette(f,.5); return f
WHOOSH=[(68.6, 1.2, 0.5, -0.3, 0.3), (72.8, 1.4, 0.7, 0.3, 0), (74.8, 1.0, 0.45, 0, 0.2), (75.55, 1.0, 0.7, 0, 0), (77.7, 1.1, 0.9, -0.4, 0.5), (79.75, 1.3, 0.5, 0.4, 0), (80.5, 1.0, 0.4, -0.2, 0.3), (82.05, 1.6, 0.9, 0.3, -0.4), (83.9, 1.2, 0.6, 0.2, -0.3), (85.2, 1.3, 1.0, -0.5, 0.5), (87.0, 1.4, 0.4, 0.2, -0.1), (89.9, 1.5, 0.75, -0.2, 0.2), (91.4, 1.6, 0.8, 0.3, -0.4), (93.5, 1.2, 0.45, -0.3, 0.1), (94.6, 1.6, 0.9, -0.5, 0.6), (96.4, 1.2, 0.4, 0.4, 0.1), (99.0, 1.3, 0.85, 0.4, -0.4), (101.0, 1.4, 0.5, -0.4, 0.4), (103.0, 1.4, 0.7, 0.4, -0.4), (104.95, 1.4, 0.6, 0.2, -0.3), (107.25, 1.5, 0.45, -0.2, 0.2), (110.55, 1.6, 1.0, 0.5, -0.6), (111.6, 1.4, 0.7, -0.4, 0.3), (113.7, 1.3, 0.4, 0.2, -0.2), (114.85, 1.4, 0.6, 0.4, -0.5), (115.85, 1.2, 0.8, -0.3, 0.3), (117.9, 1.6, 1.0, -0.2, 0.3), (119.75, 1.4, 0.7, 0.2, -0.2), (120.55, 1.5, 0.8, 0.3, -0.4), (122.9, 1.4, 0.4, -0.3, 0.3), (124.05, 1.3, 0.8, 0.3, -0.2), (126.6, 1.5, 0.85, -0.3, 0.4), (127.7, 1.3, 0.6, 0.3, 0), (128.55, 1.2, 0.7, -0.3, 0.4), (130.0, 1.3, 0.4, 0.3, 0), (132.2, 1.7, 0.8, 0.5, -0.4), (133.8, 1.6, 0.6, -0.4, 0.4), (135.3, 1.6, 0.6, 0.4, -0.3), (136.8, 1.5, 0.6, -0.3, 0.2), (138.15, 1.7, 0.95, 0.4, -0.5)]
SFX=[('mechanical-ratchet-light',68.35,-24,-.5,.6),('impact-medium-soft',68.95,-19,-.5,None),('foley-paper-slide',69.3,-20,.3,None),('writing-pen-write',70.05,-20,.2,1.8),('writing-highlighter',72.43,-21,0,None),('writing-highlighter',73.5,-21,0,None),('pop-medium-in',73.55,-21,.5,None),('writing-highlighter',74.8,-22,0,None),('foley-paper-slide',75.5,-21,0,None)]+[('mechanical-switch-heavy',75.74+i*.128,-22+i*.35,(-.3,.3,0)[i%3],None) for i in range(9)]+[('notification-success-soft',76.95,-23,.4,None),('pop-small-bubble',77.6,-20,.5,None),('impact-deep-soft',78.2,-18,0,None),('foley-fabric-slide',78.5,-19,.3,None),('door',78.8,-19,0,None),('shimmer-long-soft',79.2,-22,0,None),('click-tap-soft',79.4,-24,.3,None),('click-tap-soft',79.6,-24,.1,None),('click-tap-soft',79.8,-24,0,None),('pop-medium-bubble',81.14,-20,.4,None),('foley-fabric-slide',81.4,-22,.4,None),('boom-hit-soft',82.28,-22,-.3,None),('boom-hit-soft',82.63,-22,.3,None),('boom-hit-soft',82.99,-22,-.1,None),('cinematic-slam-big',83.3,-17,0,None),('bass-rumble-short',83.4,-18,0,None),('impact-heavy-soft',84.05,-17,0,None),('impact-medium-soft',85.6,-20,-.4,None),('money-coin-drop',86.1,-20,.2,None)]+[('pop-small-in',86.18+i*.25,-24,-.2+.1*i,None) for i in range(4)]+[('swipe-medium-soft',87.05,-22,-.4,None),('shimmer-medium-bright',88.65,-22,.2,None),('mechanical-latch-light',89.2,-20,0,None),('waves',89.1,-25,.5,2.5),('foley-wood-slide',89.8,-22,-.1,None),('money-coin-spin',90.2,-22,0,None),('impact-deep-soft',92.65,-18,-.2,None),('pop-medium-in',93.6,-22,-.2,None),('punch',94.36,-19,-.2,None),('swipe-medium-soft',94.4,-22,0,None),('money-coin-drop',95.92,-18,.3,None),('impact-deep-soft',96.05,-18,.3,None),('appear-poof',97.38,-20,.1,None),('appear-poof',97.55,-21,.3,None),('appear-poof',97.72,-22,.4,None),('shimmer-medium-soft',98.35,-22,.3,None),('impact-light-soft',99.4,-19,0,None),('swipe-fast-soft',100.22,-20,0,None),('pop-small-bubble',100.26,-20,-.4,None),('pop-small-bubble',100.52,-20,.4,None),('pop-large-in',101.4,-21,0,None),('foley-fabric-slide',101.65,-23,0,None),('digital-static',103.1,-28,0,.5),('cinematic-slam-big',103.76,-19,0,None),('click-toggle-on-medium',104.32,-19,-.3,None),('click-toggle-on-medium',104.45,-20,.3,None),('notification-success-pluck',107.2,-21,-.3,None),('notification-success-pluck',107.92,-20,.3,None),('notification-success-sparkle',108.4,-18,0,None),('celebration-popper',108.4,-20,0,None),('shimmer-long-soft',110.2,-22,-.2,None),('pop-small-bubble',110.35,-22,-.2,None),('mechanical-ratchet-light',111.75,-24,-.5,.6),('impact-medium-soft',112.4,-19,-.5,None),('money-card-tap',113.96,-19,0,None),('foley-fabric-slide',114.1,-18,.2,1.5),('money-coins-pour',114.3,-22,-.2,1.2),('impact-heavy-soft',116.22,-17,0,None),('props-splash',119.15,-19,0,None),('shimmer-long-bright',119.4,-23,0,None),('impact-deep-soft',122.05,-18,0,None),('swipe-medium-soft',123.5,-23,.2,None),('foley-wood-slide',124.65,-19,0,1.),('impact-light-soft',125.0,-20,0,None),('transform-grow',125.62,-21,0,None),('waves',126.4,-24,0,2.),('bass-808-short',128.12,-21,0,None),('bass-808-short',128.6,-23,0,None),('pop-medium-in',128.92,-21,.2,None)]+[('swish-soft',130.05+i*.15,-23,0,None) for i in range(5)]+[('foley-wood-touch',131.0,-19,0,None),('props-splash',131.44,-20,0,None),('waves',131.6,-23,0,7.),('notification-error-soft',133.98,-22,-.4,None),('notification-error-soft',134.92,-22,.4,None),('props-splash',135.98,-20,0,None),('waves',136.8,-21,0,2.),('money-register',137.68,-19,0,None),('celebration-popper',137.72,-21,0,None)]
